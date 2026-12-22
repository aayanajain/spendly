# Spendly database setup

## 1. Overview

Replace the stub in `database/db.py` with a working SQLite implementation.
Authentication, profiles, and expense tracking will all use this data layer.

## 2. Depends on

Nothing. This is the first step.

## 3. Routes

- Add no new routes.
- Leave existing placeholder routes in `app.py` unchanged.

## 4. Database schema

### A. `users`

| Column | Type | Constraints |
| --- | --- | --- |
| `id` | INTEGER | Primary key, autoincrement |
| `name` | TEXT | Not null |
| `email` | TEXT | Unique, not null |
| `password_hash` | TEXT | Not null |
| `created_at` | TEXT | Default `datetime('now')` |

### B. `expenses`

| Column | Type | Constraints |
| --- | --- | --- |
| `id` | INTEGER | Primary key, autoincrement |
| `user_id` | INTEGER | Foreign key referencing `users.id`, not null |
| `amount` | REAL | Not null |
| `category` | TEXT | Not null |
| `date` | TEXT | Not null, format `YYYY-MM-DD` |
| `description` | TEXT | Nullable |
| `created_at` | TEXT | Default `datetime('now')` |

## 5. Functions to implement in `database/db.py`

### A. `get_db()`

1. Open a connection to `spendly.db` (or `expense_tracker.db`) in the project root.
2. Set `row_factory = sqlite3.Row`.
3. Execute `PRAGMA foreign_keys = ON`.
4. Return the connection.

### B. `init_db()`

- Create both tables using `CREATE TABLE IF NOT EXISTS`.
- Ensure repeated calls are safe.
- Prepare the schema before the app uses the database.

### C. `seed_db()`

1. Return early if the `users` table already contains data to prevent duplicates.
2. Insert one demo user.
   - **Name** — Demo User
   - **Email** — `demo@spendly.com`
   - **Password** — `demo123` (store only the Werkzeug hash)
3. Insert 8 sample expenses.
   - Link all expenses to the demo user.
   - Include at least one expense in each category.
   - Spread the dates across the current month.

## 6. Changes to `app.py`

1. Import `get_db`, `init_db`, and `seed_db` from `database.db`.
2. On startup, call `init_db()` and then `seed_db()` inside `app.app_context()`.
3. Ensure the database is ready before routes are used.

## 7. Files to change

- `database/db.py` — Implement all three functions.
- `app.py` — Add imports and startup calls.

## 8. Files to create

None.

## 9. Dependencies

No new pip packages are required.

- `sqlite3` (Python standard library)
- `werkzeug.security` (already installed)

## 10. Categories (fixed list)

Use exactly these values.

- `Food`
- `Transport`
- `Bills`
- `Health`
- `Entertainment`
- `Shopping`
- `Other`

## 11. Rules for implementation

- Avoid ORMs, including SQLAlchemy.
- Use parameterized queries only. Never use string formatting in SQL.
- Enable `PRAGMA foreign_keys = ON` on every connection.
- Store `amount` as `REAL` (float). Do not use `INTEGER`.
- Hash passwords using `werkzeug.security`.
- Prevent duplicate inserts in `seed_db()`.
- Use `YYYY-MM-DD` consistently for dates.

## 12. Expected behavior

| Component | Expected behavior |
| --- | --- |
| `get_db()` | Returns a working connection with dictionary-like row access and foreign key enforcement enabled. |
| `init_db()` | Creates both tables safely and succeeds on repeated runs. |
| `seed_db()` | Inserts demo data only once, even on repeated runs. |
| Database | Enforces unique email addresses and valid foreign key relationships. |

## 13. Error handling expectations

| Operation | Expected result |
| --- | --- |
| Insert a duplicate email | Fails the `UNIQUE` constraint. |
| Insert an expense with an invalid `user_id` | Fails the foreign key constraint. |
| Execute an invalid query | Raises a clear error for debugging. |

## 14. Definition of done

- [ ] The database file is created on app startup.
- [ ] Both tables have the correct schema and constraints.
- [ ] The demo user exists with a hashed password.
- [ ] The 8 sample expenses cover all categories.
- [ ] Repeated runs do not duplicate seed data.
- [ ] The app starts without errors.
- [ ] Foreign key enforcement works.
- [ ] All queries use parameterized SQL.
