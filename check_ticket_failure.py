import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

import app as portal

original = Path(portal.DATABASE).resolve()

with TemporaryDirectory() as folder:
    copy = Path(folder) / "test.db"

    with closing(sqlite3.connect(original.as_uri() + "?mode=ro", uri=True)) as source:
        with closing(sqlite3.connect(copy)) as db:
            source.backup(db)
            before = db.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
            db.executescript("""
                CREATE TRIGGER force_ticket_failure
                BEFORE INSERT ON tickets
                BEGIN
                    SELECT RAISE(ABORT, 'Simulated ticket write failure');
                END;
            """)

    portal.DATABASE = copy
    portal.app.config["PROPAGATE_EXCEPTIONS"] = False

    with portal.app.test_client() as client:
        response = client.post(
            "/escalate",
            data={"description": "My laptop cannot connect to Wi-Fi."},
        )

    with closing(sqlite3.connect(copy)) as db:
        after = db.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]

    print("HTTP status:", response.status_code)
    print("Ticket count:", before, "->", after)
    print("Page shown to the user:")
    print(response.get_data(as_text=True))