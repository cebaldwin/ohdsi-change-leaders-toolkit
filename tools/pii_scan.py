#!/usr/bin/env python3
"""Flag possible personal or sensitive information (PII) for a human to review.

This script only reports. It never changes, deletes or rewrites anything.

What it looks for: email addresses, phone numbers, Dutch BSN numbers, IBANs,
home addresses, dates of birth, names of private individuals, patient-level
details and internal or confidential notes. Anything listed in
pii-allowlist.yml (reviewed and meant to be public) is skipped.

Modes (pick one; default is the tracked files of the current tree):
  --staged    only the files staged for commit (used by the pre-commit hook)
  --history   every line ever added in any commit (run once, and after a scare)

Output:
  --public    file, line and category only, never the value. Safe for a
              public GitHub issue.
  (default)   full report with the flagged value and context, written to
              reports/pii-report-<date>.md (git-ignored), path printed.

Exit code is 0 unless --fail is given and something was found.
Standard library only (Python 3.8+).
"""
import argparse
import datetime
import fnmatch
import io
import os
import re
import subprocess
import sys
import zipfile

ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True,
                      text=True, check=True).stdout.strip()
ALLOWLIST = os.path.join(ROOT, "pii-allowlist.yml")
FIRST_NAMES = os.path.join(ROOT, "tools", "pii_first_names.txt")

TEXT_EXT = {".md", ".txt", ".html", ".htm", ".json", ".yml", ".yaml", ".py", ".js",
            ".css", ".csv", ".tsv", ".sh", ".toml", ".cfg", ".ini", ".xml", ""}
ZIP_EXT = {".pptx", ".docx", ".xlsx"}  # Office files: scan the XML text inside
SKIP_EXT = {".png", ".jpg", ".jpeg", ".gif", ".ico", ".svg", ".pdf", ".woff", ".woff2"}

# ---------------------------------------------------------------- allowlist

def load_allowlist(path):
    """Read the small YAML subset we use: top-level keys holding lists of strings."""
    data = {"values": [], "names": [], "paths": []}
    if not os.path.exists(path):
        return data
    key = None
    with open(path, encoding="utf-8") as f:
        for raw in f:
            line = raw.split(" #")[0].rstrip() if not raw.lstrip().startswith("#") else ""
            if not line.strip():
                continue
            m = re.match(r"^([A-Za-z_]+):\s*$", line)
            if m:
                key = m.group(1)
                data.setdefault(key, [])
                continue
            m = re.match(r"^\s*-\s*(.+?)\s*$", line)
            if m and key:
                val = m.group(1)
                if len(val) >= 2 and val[0] == val[-1] and val[0] in "'\"":
                    val = val[1:-1]
                data[key].append(val)
    return data

# ---------------------------------------------------------------- checks

def _bsn_ok(s):
    """Dutch 11-test: 9*d1 + 8*d2 + ... + 2*d8 - d9 is divisible by 11."""
    d = [int(c) for c in s]
    return d[0] != 0 and (sum(w * x for w, x in zip(range(9, 1, -1), d[:8])) - d[8]) % 11 == 0

def _iban_ok(s):
    s = s.replace(" ", "")
    if len(s) < 15 or len(s) > 34:
        return False
    r = s[4:] + s[:4]
    num = "".join(str(int(c, 36)) for c in r)
    try:
        return int(num) % 97 == 1
    except ValueError:
        return False

PATTERNS = [
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}"), None),
    ("phone", re.compile(r"(?<![\w+])(?:\+|00)\d{1,3}[\s.-]?\(?\d{1,4}\)?(?:[\s.-]?\d){6,10}(?!\w)"), None),
    ("phone", re.compile(r"(?<![\w/.-])0(?:6|[1-9]\d)[\s-]?\d{3,4}[\s-]?\d{3,4}(?![\w/-])"),
     lambda v: len(re.sub(r"\D", "", v)) == 10),
    ("bsn", re.compile(r"(?<![\w/.:=#-])\d{9}(?![\w/.-])"), _bsn_ok),
    ("iban", re.compile(r"\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){2,7}(?: ?[A-Z0-9]{1,3})?\b"), _iban_ok),
    ("address", re.compile(r"\b[1-9]\d{3} ?(?!SA|SD|SS)[A-Z]{2}\b(?=[ ,]+[A-Z][a-z])"), None),
    ("address", re.compile(r"\b[A-Z][a-z]+(?:straat|laan|weg|plein|gracht|kade|singel|dijk|steeg|hof)\s+\d+[a-zA-Z]?\b"), None),
    ("date-of-birth", re.compile(r"(?i)\b(?:born|geboren|date of birth|d\.o\.b\.?|dob|geboortedatum|birthday|verjaardag)\b\W{0,3}[^\n]{0,20}\d"), None),
    ("health", re.compile(r"(?i)\b(?:patient|patiënt|pt\.?)\s*(?:id|nr|no\.?|number|nummer|#)\s*[:#]?\s*\d{3,}"), None),
    ("health", re.compile(r"(?i)\b(?:MRN|medical record number|ziekenhuisnummer|patiëntnummer|patientnummer)\b"), None),
    ("internal-note", re.compile(r"(?i)\b(?:confidential|vertrouwelijk|internal only|intern gebruik|do not share|niet delen|niet verspreiden|not for publication|not for distribution)\b"), None),
]

TUSSEN = r"(?:(?:van|de|der|den|ter|ten|te|het|'t|van 't|in 't|op|von|di|da|du|le|la)\s+){0,3}"

def load_first_names(path):
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        names = {l.strip() for l in f if l.strip() and not l.startswith("#")}
    alt = "|".join(sorted((re.escape(n) for n in names), key=len, reverse=True))
    return re.compile(r"\b(?:" + alt + r")\s+" + TUSSEN + r"[A-Z][a-zà-ÿ'’-]{1,}(?:-[A-Z][a-zà-ÿ]+)?\b")

DATA_URI = re.compile(r"data:[a-z]+/[a-z0-9.+-]+;base64,[A-Za-z0-9+/=]+")

class Scanner:
    def __init__(self, allow):
        self.allow_values = {v.lower() for v in allow.get("values", [])}
        self.allow_names = {v.lower() for v in allow.get("names", [])}
        self.allow_paths = allow.get("paths", [])
        self.names_re = load_first_names(FIRST_NAMES)

    def path_skipped(self, path):
        return any(fnmatch.fnmatch(path, p) for p in self.allow_paths)

    def allowed(self, cat, val):
        v = val.strip().lower()
        if v in self.allow_values:
            return True
        if cat == "email":
            dom = v.rsplit("@", 1)[-1]
            if dom.endswith("example.com") or dom.endswith("example.org") or \
               dom.endswith("users.noreply.github.com") or v in self.allow_values:
                return True
            if "@" + dom in self.allow_values:  # whole domain allowlisted, e.g. "@ohdsi.org"
                return True
        if cat == "name":
            return v in self.allow_names or any(v.startswith(n + " ") or v == n for n in self.allow_names)
        return False

    def scan_line(self, text):
        text = DATA_URI.sub(" ", text)
        out = []
        for cat, rx, ok in PATTERNS:
            for m in rx.finditer(text):
                val = m.group(0)
                if ok and not ok(re.sub(r"\D", "", val) if cat == "bsn" else val):
                    continue
                if not self.allowed(cat, val):
                    out.append((cat, val))
        if self.names_re:
            for m in self.names_re.finditer(text):
                val = re.sub(r"\s+", " ", m.group(0))
                if not self.allowed("name", val):
                    out.append(("name", val))
        return out

# ---------------------------------------------------------------- inputs

def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, check=True).stdout

def file_lines(path, data):
    """Yield (line label, text) for a file's bytes, or nothing if it isn't text."""
    ext = os.path.splitext(path)[1].lower()
    if ext in SKIP_EXT:
        return
    if ext in ZIP_EXT:
        try:
            z = zipfile.ZipFile(io.BytesIO(data))
        except zipfile.BadZipFile:
            return
        for n in sorted(z.namelist()):
            if n.endswith(".xml") and ("/slides/slide" in n or "word/document" in n or "sharedStrings" in n or "/notesSlides/" in n):
                txt = re.sub(r"<[^>]+>", " ", z.read(n).decode("utf-8", "replace"))
                yield n.rsplit("/", 1)[-1], re.sub(r"\s+", " ", txt)
        return
    if ext not in TEXT_EXT or b"\0" in data[:4096]:
        return
    for i, line in enumerate(data.decode("utf-8", "replace").splitlines(), 1):
        yield str(i), line

def scan_tree(sc, staged):
    if staged:
        files = git("diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z").decode().split("\0")
    else:
        files = git("ls-files", "-z").decode().split("\0")
    for path in filter(None, files):
        if sc.path_skipped(path):
            continue
        try:
            data = git("show", ":" + path) if staged else open(os.path.join(ROOT, path), "rb").read()
        except (OSError, subprocess.CalledProcessError):
            continue
        for label, text in file_lines(path, data):
            for cat, val in sc.scan_line(text):
                yield {"file": path, "line": label, "cat": cat, "value": val, "context": text.strip()[:200]}

def scan_history(sc):
    """Every added line in every commit; Office files are scanned per blob."""
    seen = set()
    log = git("log", "--all", "-p", "--no-color", "--no-ext-diff", "-U0", "--format=@@@COMMIT %h").decode("utf-8", "replace")
    commit = path = None
    lineno = 0
    for line in log.splitlines():
        if line.startswith("@@@COMMIT "):
            commit = line.split()[1]
        elif line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else None
        elif line.startswith("@@ "):
            m = re.search(r"\+(\d+)", line)
            lineno = int(m.group(1)) if m else 0
        elif line.startswith("+") and path and not sc.path_skipped(path):
            ext = os.path.splitext(path)[1].lower()
            if ext in TEXT_EXT:
                for cat, val in sc.scan_line(line[1:]):
                    key = (path, cat, val)
                    if key not in seen:
                        seen.add(key)
                        yield {"file": path, "line": str(lineno), "commit": commit, "cat": cat,
                               "value": val, "context": line[1:].strip()[:200]}
            lineno += 1
    # Office files: every version of each one
    for entry in git("rev-list", "--all", "--objects").decode().splitlines():
        parts = entry.split(" ", 1)
        if len(parts) == 2 and os.path.splitext(parts[1])[1].lower() in ZIP_EXT and not sc.path_skipped(parts[1]):
            data = git("cat-file", "-p", parts[0])
            for label, text in file_lines(parts[1], data):
                for cat, val in sc.scan_line(text):
                    key = (parts[1], cat, val)
                    if key not in seen:
                        seen.add(key)
                        yield {"file": parts[1], "line": label, "commit": "blob " + parts[0][:7],
                               "cat": cat, "value": val, "context": text.strip()[:200]}

# ---------------------------------------------------------------- output

def where(f):
    return f"{f['file']} line {f['line']}" + (f" (commit {f['commit']})" if f.get("commit") else "")

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--staged", action="store_true")
    g.add_argument("--history", action="store_true")
    ap.add_argument("--public", action="store_true", help="file, line and category only")
    ap.add_argument("--fail", action="store_true", help="exit 1 when something is found")
    a = ap.parse_args()

    sc = Scanner(load_allowlist(ALLOWLIST))
    findings = list(scan_history(sc) if a.history else scan_tree(sc, a.staged))
    scope = "full history" if a.history else ("staged files" if a.staged else "current files")

    if a.public:
        for f in findings:
            print(f"- `{where(f)}`: possible {f['cat']}")
    elif a.staged:
        if findings:
            print(f"pii-scan: {len(findings)} possible personal detail(s) in the staged files:", file=sys.stderr)
            for f in findings:
                print(f"  {where(f)}: {f['cat']}: {f['value']}", file=sys.stderr)
            print("Review them: remove, or add to pii-allowlist.yml if meant to be public.", file=sys.stderr)
    else:
        os.makedirs(os.path.join(ROOT, "reports"), exist_ok=True)
        out = os.path.join(ROOT, "reports", f"pii-report-{datetime.date.today()}{'-history' if a.history else ''}.md")
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(f"# PII review: {scope}, {datetime.date.today()}\n\n")
            fh.write(f"{len(findings)} finding(s). For each: approve (add to pii-allowlist.yml) or remove.\n\n")
            cur = None
            for f in sorted(findings, key=lambda f: (f["cat"], f["file"])):
                if f["cat"] != cur:
                    cur = f["cat"]
                    fh.write(f"\n## {cur}\n\n")
                fh.write(f"- **{f['value']}**: `{where(f)}`\n  > {f['context']}\n")
        print(f"{len(findings)} finding(s) in {scope}; report: {os.path.relpath(out, ROOT)}")
    sys.exit(1 if (a.fail and findings) else 0)

if __name__ == "__main__":
    main()
