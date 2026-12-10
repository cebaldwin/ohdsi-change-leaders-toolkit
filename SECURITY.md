# Reporting a problem privately

This repository is public. Some problems should not be reported in a public issue, because the
issue itself would spread them further:

- a personal detail that should not be here (a private person's name, email address, phone number,
  or anything about a patient)
- a password, key or token that was committed by mistake
- a security weakness in the scripts (`regional-map/`, `battle-cards/skill/`, `tools/`)

## How to report

1. **Preferred:** use GitHub's private reporting. Go to the **Security** tab of this repository and
   click **Report a vulnerability**. Only the maintainer can see the report.
2. **Or email** the maintainer at Baldwin_ce@iCloud.com.

Please say where the problem is (file and line, or a link) and what it is. You don't need to quote the
sensitive value itself.

## What happens next

- You get a reply within a week, usually sooner.
- A wrongly published detail is removed in a normal commit. If it is truly sensitive and was already
  published, we also decide whether to rewrite the repository history, and a leaked secret is revoked
  or rotated first.
- We let you know when it is fixed, and credit you if you wish.

## How we try to prevent this

Every commit is checked for secrets (gitleaks) and for possible personal data, and a weekly scan
lists anything that needs a human review. See `CLAUDE.md` under "Checks".
