# 01 — Database setup implementation plan

Branch `feature/database-setup` · [Database specification](../specs/01-database-setup.md)

## Objective

Initialize SQLite automatically when Flask starts. Preserve existing data, routes,
templates and dependencies. Leave authentication, expense management, dashboard
integration and migrations for later steps.

## Implementation

1. In `database/db.py`, resolve the ignored `expense_tracker.db` from the project
   root using the module path. Have `get_db()` return a new SQLite connection
   with `sqlite3.Row` and foreign keys enabled. Callers close their connections.
2. In `init_db()`, create users before expenses with `CREATE TABLE IF NOT EXISTS`
   using the exact schema in section 4 of the specification. Use autoincrement
   keys, unique emails, required user references, REAL amounts, nullable
   descriptions and SQLite timestamp defaults. Commit both tables together.
3. In `seed_db()`, begin an immediate transaction before checking for users.
   Skip seeding if any user exists. Otherwise insert Demo User
   (`demo@spendly.com`) with a Werkzeug hash of `demo123`. Use the generated ID
   and parameterized `executemany()` for the eight expenses below. Format dates
   as YYYY-MM-DD in the current local month. Roll back on failure, propagate
   SQLite errors and close connections on every exit.
4. In `app.py`, import all three helpers. Immediately after creating Flask,
   call `init_db()` then `seed_db()` inside `app.app_context()` so both CLI
   and script startup initialize the database before requests.

## Sample expenses

| Day | Category | Amount | Description |
| --- | --- | ---: | --- |
| 2 | Food | 350.00 | Groceries |
| 5 | Transport | 120.00 | Metro recharge |
| 8 | Bills | 1500.00 | Electricity bill |
| 11 | Health | 450.00 | Pharmacy |
| 14 | Entertainment | 300.00 | Movie tickets |
| 18 | Shopping | 1200.00 | Clothing |
| 22 | Other | 200.00 | Miscellaneous |
| 26 | Food | 500.00 | Dinner |

## Verification and completion

Use temporary pytest tests and isolated database paths before importing Flask.

- [ ] Verify startup creates both tables with the specified schema and defaults.
- [ ] Check named row access and foreign key enforcement on new connections.
- [ ] Verify one hashed demo user and eight linked expenses covering seven categories in the current month.
- [ ] Repeat initialization and seeding. Confirm existing records remain unchanged, including a non-demo user.
- [ ] Reject duplicate emails and invalid user references. Force an expense insert failure and verify complete rollback.
- [ ] Confirm Flask starts, routes and responses remain unchanged, and form POST requests still return 405.
- [ ] Review parameterized SQL, Git status and staged changes. Exclude databases and session exports.

Run project commands from the repository root in PowerShell.

```powershell
.\venv\Scripts\python.exe -m pytest
.\venv\Scripts\python.exe -m flask --app app routes
.\venv\Scripts\python.exe app.py
git status --short
git diff
git diff --cached
```
