import csv
import shutil
import sqlite3
import subprocess
import sys
import tempfile

from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def initialise(folder):
    subprocess.run(
        [sys.executable, str(folder / "init_db.py")],
        cwd=folder,
        check=True,
        capture_output=True,
        text=True,
    )


with tempfile.TemporaryDirectory() as temporary:
    folder = Path(temporary)
    (folder / "data").mkdir()

    for filename in ("init_db.py", "schema.sql"):
        shutil.copy2(ROOT / filename, folder / filename)

    shutil.copy2(
        ROOT / "data" / "troubleshooting_guides.csv",
        folder / "data" / "troubleshooting_guides.csv",
    )

    initialise(folder)
    database = folder / "instance" / "support_portal.db"

    with (folder / "data" / "troubleshooting_guides.csv").open(
        encoding="utf-8-sig", newline=""
    ) as handle:
        expected = next(
            row for row in csv.DictReader(handle)
            if row["category"] == "ACCOUNT"
        )

    with closing(sqlite3.connect(database)) as connection, connection:
        first_id = connection.execute(
            """
            SELECT guide_id FROM knowledge_guides
            WHERE category = 'ACCOUNT'
            ORDER BY guide_id LIMIT 1
            """
        ).fetchone()[0]

        connection.execute(
            """
            UPDATE knowledge_guides
            SET troubleshooting_steps = 'OUTDATED TEST CONTENT'
            WHERE guide_id = ?
            """,
            (first_id,),
        )

        extra_id = connection.execute(
            """
            INSERT INTO knowledge_guides
                (category, title, troubleshooting_steps, source_reference)
            VALUES (?, ?, ?, ?)
            """,
            (
                "ACCOUNT",
                "Additional test guide",
                "KEEP THIS ADDITIONAL GUIDE",
                "TEST ONLY",
            ),
        ).lastrowid

    # Update the existing primary guide, then repeat to check duplicates.
    initialise(folder)
    initialise(folder)

    with closing(sqlite3.connect(database)) as connection, connection:
        primary = connection.execute(
            """
            SELECT guide_id, title, troubleshooting_steps, source_reference
            FROM knowledge_guides
            WHERE category = 'ACCOUNT'
            ORDER BY guide_id LIMIT 1
            """
        ).fetchone()

        extra = connection.execute(
            """
            SELECT title, troubleshooting_steps, source_reference
            FROM knowledge_guides WHERE guide_id = ?
            """,
            (extra_id,),
        ).fetchone()

        total = connection.execute(
            "SELECT COUNT(*) FROM knowledge_guides"
        ).fetchone()[0]

    if primary != (
        first_id,
        expected["title"],
        expected["troubleshooting_steps"],
        expected["source_reference"],
    ):
        raise AssertionError("Primary guide was not updated correctly.")

    if extra != (
        "Additional test guide",
        "KEEP THIS ADDITIONAL GUIDE",
        "TEST ONLY",
    ):
        raise AssertionError("Additional guide was unexpectedly changed.")

    if total != 5:
        raise AssertionError(f"Expected 5 guides, found {total}.")

    print("PASS: Lowest-ID guide updated from CSV.")
    print("PASS: Additional guide preserved unchanged.")
    print("PASS: Repeated initialisation created no duplicates.")
    print("Working project database was not used.")