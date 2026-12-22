# Repository Guidelines

## 1. Project Overview

Spendly is a personal expense tracker in development. The landing page demonstrates monthly spending, remaining budget, transaction counts, and category bars using hardcoded examples. The video dialog and draft legal pages work. Accounts, expense tracking, filters, and personal reports are unfinished.

The stack is Python, Flask, Werkzeug, Jinja, HTML, CSS, and vanilla JavaScript. SQLite is planned. No frontend build is required.

## 2. Architecture

A single Flask app matches each request to a view in `app.py`. Page views call `render_template()`. Jinja combines the page with `base.html` and Flask returns HTML. The browser requests static assets separately. Opening the demo loads a YouTube iframe. Closing it removes the iframe and restores focus.

There is no active database connection or persistence layer. Forms submit directly to Flask, which currently rejects POST requests. The dashboard reads no user data.

## 3. Where Things Belong

| Path | Responsibility |
| --- | --- |
| `app.py` | Register routes and handle HTTP input and responses. Keep reusable business rules in focused Python helpers outside views. |
| `database/db.py` | Planned home for SQLite connections, initialization, seeding, and queries. Only comments exist today. |
| `templates/base.html` | Shared navigation, footer, asset links, and Jinja blocks. |
| `templates/` | Extend the base for new pages. Edit `landing.html` for the hero, demo URL, and footer links. |
| `static/css/style.css` | Design tokens, component styles, and responsive rules. |
| `static/js/main.js` | Browser interactions, including video dialog handling. |
| `requirements.txt` | Pinned application and test dependencies. |

## 4. Commands

Always use Windows PowerShell-compatible commands from the repository root. Use the Python launcher only to bootstrap a missing environment. Run all project Python commands with `.\venv\Scripts\python.exe`, even after activation.

```powershell
if (-not (Test-Path .\venv\Scripts\python.exe)) { py -m venv venv }
.\venv\Scripts\Activate.ps1
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m flask --app app routes
.\venv\Scripts\python.exe app.py
```

Open `http://127.0.0.1:5001/`. Keep debug mode local. Stop Flask with Ctrl+C or use another PowerShell window for checks.

```powershell
.\venv\Scripts\python.exe -m pytest
git status --short
git diff
git diff --cached
```

## 5. Constraints

- Ask for clarification when requirements are ambiguous. Preserve unrelated functionality and leave stubs untouched unless explicitly assigned.
- Keep the existing stack unless explicitly asked to change it. Avoid unnecessary dependencies.
- Preserve Spendly’s colors, typography, spacing, and responsive layouts. Check mobile, tablet, and desktop widths around the 600px and 900px breakpoints.
- Never commit secrets, `.env`, local databases, or virtual environment files. Check staged changes for session exports. Obtain explicit user permission for each commit and push.
- Keep commit messages short and lowercase. Include a summary, checks, relevant issues, and UI screenshots where applicable in pull requests.

## 6. Code Style

Use four spaces, Python snake_case, kebab-case CSS classes and HTML IDs, and camelCase JavaScript variables. Reuse Jinja blocks, components, and `:root` variables. Generate internal URLs with `url_for()`. Scope CSS to components and guard page-specific JavaScript against missing elements.

Keep validation in Python. For form errors, reuse the existing `error` template blocks. Avoid exposing exceptions or sensitive input.

Test every change. Verify documentation against the code. No tests are committed yet. Use pytest and pytest-flask under `tests/`, with names like `test_routes.py` and `test_landing_links`. Check status codes and response content with Flask’s test client. For dialog changes, verify playback, Escape, backdrop and close-button dismissal, playback cleanup, and focus restoration.

## 7. Implemented vs Stub Routes

All routes support GET plus Flask’s automatic HEAD and OPTIONS. No route accepts POST. A 200 response alone does not establish feature completeness.

| Route | Method | Status | Current behavior |
| --- | --- | --- | --- |
| `/` | GET | Implemented | Landing page, sample dashboard, and video dialog |
| `/terms` | GET | Implemented | Draft Terms and Conditions |
| `/privacy` | GET | Implemented | Draft Privacy Policy |
| `/static/<path:filename>` | GET | Implemented | Flask serves static files |
| `/register` | GET | Partial | Displays registration form. POST returns 405. |
| `/login` | GET | Partial | Displays sign-in form. POST returns 405. |
| `/logout` | GET | Stub | Step 3 message. No session changes. |
| `/profile` | GET | Stub | Step 4 message. No profile data. |
| `/expenses/add` | GET | Stub | Step 7 message. No creation. |
| `/expenses/<int:id>/edit` | GET | Stub | Step 8 message. No update. |
| `/expenses/<int:id>/delete` | GET | Stub | Step 9 message. No deletion. |
