# Copyright 2026 Chris Baldwin and contributors
#
# This file is part of the OHDSI Change Leaders Toolkit
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Shared helpers for the research tools: read and write region files without changing their format.

Used by collect_publications.py, load_publications.py and score_items.py (keep this file next to them).
Not a command of its own.

- read_json(path) returns (value, fmt): fmt records the file's indent, separators, ensure_ascii, trailing
  newline and its text, so write_json(path, value, fmt) writes it back the way it was: values that did not
  change keep their exact text (hand layout included), changed ones get the file's indent. A rerun that
  changes no value therefore changes no byte.
- write_text(path, text) writes only when the text differs, so unchanged files keep their date.
- read_research(region) reads the region's research.json (the country settings of the research tools).
- fmt_date(d) gives "19 Dec 2026", the date style of the map files, on every platform.
"""
import datetime as _dt
import json
import re
from pathlib import Path

DEFAULT_FMT = {"indent": 1, "separators": (",", ": "), "ensure_ascii": False, "newline": True}


def detect_format(text):
    """Work out how a JSON text was written: indent (int, a string such as a tab, or None for one line),
    separators, ensure_ascii and whether it ends with a newline."""
    fmt = dict(DEFAULT_FMT)
    fmt["newline"] = text.endswith("\n")
    body = text.strip()
    m = re.match(r'[\[{]\r?\n([ \t]*)\S', body)
    if m:
        ws = m.group(1)
        fmt["indent"] = ws if "\t" in ws else len(ws)
        item = ","
    else:
        fmt["indent"] = None
        item = ", " if re.search(r'[\]}"\d el],\s', body[:2000]) else ","
    key = ": " if re.search(r'":\s', body[:2000]) or not re.search(r'":', body[:2000]) else ":"
    fmt["separators"] = (item, key)
    if re.search(r'[^\x00-\x7f]', text):
        fmt["ensure_ascii"] = False
    elif re.search(r'\\u(?:00[89a-fA-F]|0[1-9a-fA-F]|[1-9a-fA-F])[0-9a-fA-F]{2}', text):
        fmt["ensure_ascii"] = True
    return fmt


def _spans(s):
    """Where each value of a JSON text starts and ends: {path: (start, end)}, path a tuple of keys and indexes."""
    spans, dec, ws = {}, json.JSONDecoder(), re.compile(r"[ \t\n\r]*")

    def skip(i):
        return ws.match(s, i).end()

    def val(i, path):
        i = skip(i)
        if s[i] in "{[":
            close, n, j = "}" if s[i] == "{" else "]", 0, skip(i + 1)
            while s[j] != close:
                if close == "}":
                    k, j = dec.raw_decode(s, j)
                    j = skip(j) + 1  # the colon
                    j = val(j, path + (k,))
                else:
                    j = val(j, path + (n,))
                    n += 1
                j = skip(j)
                if s[j] == ",":
                    j = skip(j + 1)
            end = j + 1
        else:
            end = dec.raw_decode(s, i)[1]
        spans[path] = (i, end)
        return end

    val(0, ())
    return spans


_MISSING = object()


def _at(v, path):
    for k in path:
        try:
            v = v[k]
        except (KeyError, IndexError, TypeError):
            return _MISSING
    return v


def _same(a, b):
    return a is not _MISSING and type(a) is type(b) and json.dumps(a) == json.dumps(b)


def dumps(value, fmt=None):
    """JSON text in the given format. With fmt from read_json, every value that did not change is copied
    from the original text as it was, so hand layout (such as short lists kept on one line) survives and
    only the parts that changed are laid out anew."""
    fmt = fmt or DEFAULT_FMT
    seps, asc, ind = fmt["separators"], fmt["ensure_ascii"], fmt["indent"]
    orig = fmt.get("_text")
    if orig is None:
        out = json.dumps(value, indent=ind, separators=seps, ensure_ascii=asc)
        return out + ("\n" if fmt["newline"] else "")
    old, spans = json.loads(orig), _spans(orig)
    step = ind if isinstance(ind, str) else " " * (ind or 0)

    def emit(v, path, level):
        if path in spans and _same(_at(old, path), v):
            a, b = spans[path]
            return orig[a:b]
        if ind is None and isinstance(v, (dict, list)):
            if isinstance(v, dict):
                return "{" + seps[0].join(json.dumps(k, ensure_ascii=asc) + seps[1] + emit(x, path + (k,), level)
                                          for k, x in v.items()) + "}"
            return "[" + seps[0].join(emit(x, path + (n,), level) for n, x in enumerate(v)) + "]"
        if isinstance(v, dict) and v:
            inner = (seps[0] + "\n").join(step * (level + 1) + json.dumps(k, ensure_ascii=asc) + seps[1]
                                           + emit(x, path + (k,), level + 1) for k, x in v.items())
            return "{\n" + inner + "\n" + step * level + "}"
        if isinstance(v, list) and v:
            inner = (seps[0] + "\n").join(step * (level + 1) + emit(x, path + (n,), level + 1) for n, x in enumerate(v))
            return "[\n" + inner + "\n" + step * level + "]"
        return json.dumps(v, ensure_ascii=asc)

    return emit(value, (), 0) + ("\n" if fmt["newline"] else "")


def read_json(path):
    text = Path(path).read_text(encoding="utf-8")
    fmt = detect_format(text)
    fmt["_text"] = text
    return json.loads(text), fmt


def write_text(path, text):
    """Write text only when it differs from what is there. Returns True when the file changed."""
    p = Path(path)
    if p.exists() and p.read_text(encoding="utf-8") == text:
        return False
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return True


def write_json(path, value, fmt=None):
    return write_text(path, dumps(value, fmt))


def fmt_date(d=None):
    d = d or _dt.date.today()
    return f"{d.day} {d:%b %Y}"


def parse_date(s):
    """Accept 2026-12-19 or 19 Dec 2026."""
    for f in ("%Y-%m-%d", "%d %b %Y"):
        try:
            return _dt.datetime.strptime(s, f).date()
        except ValueError:
            pass
    raise ValueError(f"not a date: {s!r} (use 2026-12-19 or '19 Dec 2026')")


RESEARCH_KEYS = {
    "country": str, "pubmedAffiliation": str, "dashboardAffiliation": list, "nationalDomains": list,
    "officialSources": list, "databaseNames": list, "language": str,
}


def read_research(region, need=()):
    """Read REGION/research.json and check its shape. need: keys that must be set."""
    f = Path(region) / "research.json"
    if not f.exists():
        raise SystemExit(f"{f} is missing. Copy the one in regional-map/regions/_full-example and fill it in.")
    cfg = json.loads(f.read_text(encoding="utf-8"))
    errs = [f"research.json: '{k}' must be a {t.__name__}" for k, t in RESEARCH_KEYS.items()
            if k in cfg and not isinstance(cfg[k], t)]
    errs += [f"research.json: '{k}' is missing" for k in need if not cfg.get(k)]
    if errs:
        raise SystemExit("\n".join(errs))
    return cfg
