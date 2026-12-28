(c) 2026 vinaylabs.com | Vinay | Licensed to enrolled Udemy students for personal study only | Not for redistribution

# orders-api (practice app for the GH-500 labs)

**This code is intentionally vulnerable.** It exists only so the course labs have real findings to work with.

- Use it only in a **public practice repository** that you create for the labs.
- **Never deploy it**, never run it on a shared or internet-facing server, and never copy its code into a real project.
- It contains no real secrets. The push protection lab has you create a throwaway token with no permissions and a 1-day expiry, then revoke it.

## What is inside

| File | Purpose in the labs |
|---|---|
| app.py | A tiny Flask and SQLite orders service with one SQL injection on purpose (`/orders/search`). Code scanning finds it. |
| requirements.txt | Flask (current) and one old package with a public advisory (Jinja2 3.1.5). Dependabot finds it. |
| config/settings.example.env | Example settings with no secrets. |
| tests/fixtures/ | Empty folder used as the paths-ignore example for secret scanning. |
| NOTES.md | The advisory used, and which line each lab targets. |

## Run it locally (optional)

The labs do not need you to run the app. If you want to:

```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000/orders. The app listens on your own machine only.
