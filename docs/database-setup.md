# Database Setup

Database implementation: Joseph Norman Ikatanyi.
Setup documentation revised by Abdul Subhaan Hashmi Syed.

## Requirements

- Python 3.13
- The project repository on your computer
- A terminal opened in the project root, beside app.py

The commands below work in Windows CMD and PowerShell.

## 1. Create the Virtual Environment

Skip this step if `.venv` already exists and works.

```console
py -3.13 -m venv .venv
```

## 2. Install Dependencies

```console
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 3. Initialise the Database

Ensure `schema.sql` and `init_db.py` are in the project root.

```console
.\.venv\Scripts\python.exe init_db.py
```

Expected message:

```text
Database initialized successfully!
```

The script creates `instance/support_portal.db` if it does not exist,
creates missing schema objects and adds missing demonstration accounts.
It does not reset existing data or migrate existing table definitions.

## 4. Demonstration Accounts

| Role | Email | Password |
|---|---|---|
| Student | student@example.com | DemoPass123! |
| Staff | staff@example.com | DemoPass123! |
| IT Support | support@example.com | DemoPass123! |

These are local demonstration credentials. Passwords are stored as hashes.

Account creation does not mean login or access controls are implemented.
Those features must be developed and tested separately.

## 5. Run the Starter Application

```console
.\.venv\Scripts\python.exe -m flask --app app run
```

Open http://127.0.0.1:5000 in your browser.
Keep the terminal running; press Ctrl + C to stop Flask.

The starter page confirms Flask runs. It does not demonstrate database
integration, ticket submission or staff dashboard functionality.

## Database Structure

- `users`: demonstration accounts and roles.
- `tickets`: original descriptions, suggested/corrected categories,
  ownership, statuses and timestamps.
- `knowledge_guides`: categorised troubleshooting steps and sources.
- `ticket_history`: records of classification corrections and status changes.

See [Database ERD](database-erd.drawio.png).

## Implementation Follow-up

- Enable SQLite foreign keys on every application database connection.
- Save ticket changes and corresponding history entries in one transaction.
- Validate the suggested category before creating an escalated ticket.
- Enforce user ownership and role restrictions in backend routes.

## Troubleshooting

- Missing Python executable: check that the project virtual environment exists.
- Missing module: install dependencies using Step 2.
- Missing schema file: ensure `schema.sql` is beside `init_db.py`.
- Connection refused: start Flask and keep its terminal running.
- Existing database: back it up before any deliberate reset or schema migration.

## Version Control

Commit source files, schema and documentation.
Do not commit `.venv`, generated databases, caches or real credentials.