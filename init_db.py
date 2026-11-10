
import sqlite3
from pathlib import Path
from werkzeug.security import generate_password_hash

BASE_DIR = Path(__file__).resolve().parent
DB_DIR = BASE_DIR / "instance"
DB_PATH = DB_DIR / "support_portal.db"

DB_DIR.mkdir(exist_ok=True)

with sqlite3.connect(DB_PATH) as conn:
    conn.execute("PRAGMA foreign_keys = ON")

    schema = (BASE_DIR / "schema.sql").read_text(
        encoding="utf-8"
    )
    conn.executescript(schema)

    demo_users = [
        ("Demo Student", "student@example.com", "STUDENT"),
        ("Demo Staff", "staff@example.com", "STAFF"),
        ("Demo IT Support", "support@example.com", "IT_SUPPORT")
    ]

    for name, email, role in demo_users:
        conn.execute(
            """
            INSERT OR IGNORE INTO users
            (full_name, email, password_hash, role)
            VALUES (?, ?, ?, ?)
            """,
            (
                name,
                email,
                generate_password_hash("DemoPass123!"),
                role
            )
        )

    conn.commit()

print("Database initialized successfully!")
print(f"Database location: {DB_PATH}")
