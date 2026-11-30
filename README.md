# ATW306 IT Support Portal — combined working copy

Combined on 21 November 2026 from the three uploaded archives.
Open this folder (the one containing app.py) in VS Code.

## Start on Windows — Command Prompt terminal

Extract the ZIP into a NEW folder first. Recreate the virtual environment locally:

```cmd
py -3.13 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe init_db.py
.venv\Scripts\python.exe -m flask --app app run
```

Visit http://127.0.0.1:5000. Stop with Ctrl+C.
These commands also work from PowerShell when invoked as written, without activating the environment.

A clean demo database is included with three demonstration accounts and zero tickets.
init_db.py creates the schema/demo accounts if missing; it does not clear existing tickets.
The portal currently assigns student requests to student@example.com on the server.
Staff login, dashboard and updates remain future Sprint 4 work.

## Checks

```cmd
.venv\Scripts\python.exe -m unittest discover -s tests -v
.venv\Scripts\python.exe -m unittest test_ticket_storage -v
```

The first command uses temporary databases and synthetic training data (4 tests).
The second runs the original six storage checks and ADDS a test ticket to your working
SQLite database. Run it in a disposable copy if you want to keep the working database clean.
The simulated database-failure test deliberately logs an error; its assertion should pass.

## What was combined

- Classifier, TF-IDF/logistic regression trainer, keyword default and model fallback from (3).
- Newer request, suggestions, confirmation and resolved pages and responsive styling
  from the 15 November UI archive, including styled action links and labelled placeholders.
- JSON hidden form field retained to preserve original description whitespace/newlines.
- Guidance lookup now supplies the generic-guidance flag required by the newer template.
- Windows SQLite connection cleanup from the classifier tests retained.
- Database setup instructions and screenshots retained under docs/original-database-testing.
- Uploaded database files kept unchanged under backups, separate from the working database.

## Original records

backups/classifier-build-support_portal.db and backups/dated-ui-build-support_portal.db
are separate snapshots, NOT a merged ticket history. Ticket IDs can overlap.
To use one snapshot: stop Flask, copy your current instance/support_portal.db somewhere
safe, then COPY the chosen backup to instance/support_portal.db. Do not combine their
rows by overwriting IDs. No uploaded database was changed.
The backups are ignored by Git; use synthetic records for shared demonstrations.

## Classifier and current limits

The keyword baseline is the default. No official training dataset or trained model is
included. See docs/sprint-3-2.md for training and enabling AI mode using the approved
training split. Never train on the held-out test split. Fixture tests check wiring,
not classification accuracy. Keep classifier mode/model fixed between suggestions
and escalation because the server calculates the category at both stages.

No approved troubleshooting guides are seeded in the clean database, so suggestions
show clearly labelled general advice until the team adds approved guides.
My Tickets is labelled Coming Soon. Authentication and staff ticket management are
not implemented in this combined copy.

See docs/merge-verification.md for validation and environment details.


## Student and staff sign-in extension

See [setup and integration notes](docs/student-staff-login/SETUP.md) for the new sign-in flow, demonstration accounts, personal tickets and the handover to Sprint 4.2. Existing unauthenticated request clients must now sign in and supply CSRF tokens.
