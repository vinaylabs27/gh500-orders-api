(c) 2026 vinaylabs.com | Vinay | Licensed to enrolled Udemy students for personal study only | Not for redistribution

# Lab notes for orders-api

## Vulnerable dependency (supply chain labs)

- Package: **Jinja2 3.1.5** (pip ecosystem), pinned in requirements.txt.
- Advisory: **GHSA-cpwx-vrp4-4pq7** (CVE-2025-27516), "Jinja2 vulnerable to sandbox breakout through attr filter selecting format method".
- Severity: Moderate. Weakness: CWE-1336.
- Affected: 3.1.5 and earlier. Patched: **3.1.6**.
- Source: https://github.com/advisories/GHSA-cpwx-vrp4-4pq7 (checked 17 Dec 2026).
- Flask 3.1.3 accepts Jinja2 3.1.2 or later, so the Dependabot security update to 3.1.6 does not break the app.

In the SBOM and Dependabot lab, Dependabot opens a security update pull request that moves Jinja2 to 3.1.6. Merging it closes the alert.

Tip for the dependency review lab: add `requests==2.31.0` to requirements.txt in a pull request. That version has public advisories (for example GHSA-9wx4-h78v-vm56), so the dependency review check fails.

## Code scanning targets (code security labs)

- `/orders/search` in app.py builds SQL from a request argument with an f-string. This is the one real SQL injection (CWE-89). CodeQL reports it with a data flow path from `request.args` to `execute`.
- `/orders/count` formats a constant table name into SQL. It is not exploitable. A pattern-based scanner such as Bandit may still flag it (B608). Use it to practice dismissing an alert as a false positive with a comment.

## Secret scanning

- No secrets are stored in this project.
- Do not add `config/` to secret_scanning.yml paths-ignore. Excluded paths are also skipped by push protection, and the push protection lab relies on `config/`.
