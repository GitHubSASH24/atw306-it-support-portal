# ATW306 IT Support Portal

An integrated student IT support prototype using Flask and SQLite. Open this folder (the one containing `app.py`) in VS Code.

## Start on Windows — Command Prompt terminal

Clone the repository or extract its ZIP into a new folder. Recreate the virtual environment locally:

```cmd
py -3.13 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe init_db.py
.venv\Scripts\python.exe -m flask --app app run
```

Visit http://127.0.0.1:5000. Stop with Ctrl+C.
These commands also work from PowerShell when invoked as written, without activating the environment.

`init_db.py` creates the schema and demonstration accounts if missing; it does not clear existing tickets. Do not assume an existing local database is empty.

For the sign-in flow, demonstration accounts and personal ticket instructions, see [setup and integration notes](docs/student-staff-login/SETUP.md).

## Current functionality

- Students can sign in, submit issues, view troubleshooting guidance, escalate unresolved requests and track their own tickets through My Tickets.
- Student requests are associated with the authenticated student account.
- Escalation creates a stored ticket; initial submission alone does not create one.
- Students can view ticket updates and printable receipts.
- Authorised `IT_SUPPORT` users can view the dashboard and ticket details, correct categories, update statuses and review audit history.
- Category corrections are stored separately from the original suggested category. Updates preserve the original ticket information and record the authenticated staff identity and timestamp in audit history.
- Server-side authentication, role checks and CSRF protection restrict staff operations. Request clients must sign in and supply valid CSRF tokens where required.
- Light and dark themes are available. Internal source reference IDs are hidden from student-facing troubleshooting suggestions.

## Checks

Run the automated suite:

```cmd
.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The discovered suite includes tests using temporary databases and synthetic training data. Test counts depend on the checked-out build. Fixture tests check implementation behaviour, not classifier accuracy.

The original storage checks can also be run separately:

```cmd
.venv\Scripts\python.exe -m unittest test_ticket_storage -v
```

The original storage checks add a test ticket to the working SQLite database. Run them in a disposable copy if you want to keep the working database clean.

Simulated database-failure and rollback tests deliberately log errors; inspect the final test result to determine whether their assertions passed.

## Classifier and guidance

The portal supports ACCOUNT, SOFTWARE, NETWORK and AUDIO categories. The keyword baseline is the default; AI mode requires a trained model and configuration. See [Sprint 3.2 notes](docs/sprint-3-2.md) for training and enabling AI mode using the approved training split. Never train on the held-out test split.

Keep the classifier mode and model fixed between suggestions and escalation because the server calculates the category at both stages. Keyword classification remains available if the AI model cannot load or produce a valid prediction.

The knowledge base supplies category-specific troubleshooting guidance. When matching guidance is unavailable, the portal displays clearly labelled general advice.

## Fresh-copy validation

On 2 December 2026, Abdul validated the README startup commands in a fresh clone of `main` at commit `a52f131aca1ce55a8d2c7cf107ce9b2d65bd76ba` on Windows. Installation, database initialisation and Flask startup succeeded. Manual checks confirmed:

- Student sign-in and issue submission.
- Troubleshooting guidance and escalation into a ticket.
- IT support sign-in and ticket updates.
- Student visibility of the staff update.

This record applies to that tested commit. Record the final submission commit separately after any subsequent changes.

## Historical integration records

The initial combined copy was assembled on 21 November 2026 from three uploaded archives. It combined:

- The classifier, TF-IDF/logistic regression trainer, keyword default and model fallback.
- Newer request, suggestions, confirmation and resolved pages and responsive styling from the 15 November UI archive.
- A JSON hidden form field preserving original description whitespace and newlines.
- Guidance lookup supplying the generic-guidance flag required by the newer template.
- Windows SQLite connection cleanup from the classifier tests.
- Original database setup instructions and screenshots under `docs/original-database-testing`.

See [merge verification](docs/merge-verification.md) for the original integration validation and environment details. Historical records describe their recorded builds rather than the current feature set.

## Original database snapshots

If retained locally, `backups/classifier-build-support_portal.db` and `backups/dated-ui-build-support_portal.db` are separate snapshots, not a merged ticket history. Ticket IDs can overlap. The backups are ignored by Git and should not be assumed to be included in a fresh clone.

To use one snapshot, stop Flask, save a copy of your current `instance/support_portal.db`, then copy the chosen backup to that path. Do not combine snapshot rows by overwriting IDs. Use synthetic records for shared demonstrations.
