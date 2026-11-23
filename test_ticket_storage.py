
import sqlite3
import unittest
from pathlib import Path
from unittest.mock import patch

import app as portal


class TicketStorageTests(unittest.TestCase):

    def setUp(self):
        """Prepare Flask test client and database path."""
        self.client = portal.app.test_client()
        self.db_path = portal.DATABASE

        self.assertTrue(
            self.db_path.is_file(),
            "Database file does not exist."
        )

    def count_tickets(self):
        """Count tickets currently stored in SQLite."""
        with sqlite3.connect(self.db_path) as conn:
            return conn.execute(
                "SELECT COUNT(*) FROM tickets"
            ).fetchone()[0]

    def test_01_demo_user_exists(self):
        """Verify the server-controlled student exists."""
        with sqlite3.connect(self.db_path) as conn:
            user = conn.execute(
                """
                SELECT user_id
                FROM users
                WHERE email = ?
                AND role = 'STUDENT'
                """,
                (portal.DEMO_EMAIL,)
            ).fetchone()

        self.assertIsNotNone(user)
        print("PASS: Demonstration user exists")

    def test_02_empty_description_rejected(self):
        """Reject whitespace-only descriptions."""
        before = self.count_tickets()

        response = self.client.post(
            "/escalate",
            data={"description": "   "}
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(self.count_tickets(), before)

        print("PASS: Empty description rejected")

    def test_03_no_ticket_without_escalation(self):
        """Viewing suggestions must not create a ticket."""
        before = self.count_tickets()

        response = self.client.post(
            "/suggestions",
            data={
                "description": "Wi-Fi is not working"
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.count_tickets(), before)

        print("PASS: No ticket created without escalation")

    def test_04_ticket_saved_correctly(self):
        """Verify ticket storage and server identity."""
        before = self.count_tickets()

        response = self.client.post(
            "/escalate",
            data={
                "description": "Wi-Fi connection failed",
                "user_id": "999999",
                "category": "ACCOUNT"
            }
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(
            self.count_tickets(),
            before + 1
        )

        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row

            ticket = conn.execute(
                """
                SELECT *
                FROM tickets
                ORDER BY ticket_id DESC
                LIMIT 1
                """
            ).fetchone()

            user = conn.execute(
                """
                SELECT user_id
                FROM users
                WHERE email = ?
                """,
                (portal.DEMO_EMAIL,)
            ).fetchone()

            self.assertIsNotNone(ticket)
            self.assertIsNotNone(user)

            self.assertEqual(
                ticket["user_id"],
                user["user_id"]
            )

            self.assertEqual(
                ticket["original_description"],
                "Wi-Fi connection failed"
            )

            self.assertEqual(
                ticket["suggested_category"],
                "NETWORK"
            )

            self.assertEqual(
                ticket["status"],
                "OPEN"
            )

            self.assertIsNotNone(
                ticket["created_at"]
            )

            self.assertIn(
                str(ticket["ticket_id"]).encode(),
                response.data
            )

        print("PASS: Ticket saved successfully")
        print("PASS: Server-controlled user assigned")
        print("PASS: Category, status and timestamp saved")
        print("PASS: Confirmation contains ticket ID")

    def test_05_database_failure_handled(self):
        """Simulate database unavailability."""
        before = self.count_tickets()

        missing_database = Path(
            "__missing_test_database__.db"
        )

        with patch.object(
            portal,
            "DATABASE",
            missing_database
        ):
            response = self.client.post(
                "/escalate",
                data={
                    "description": "Database failure test"
                }
            )

        self.assertEqual(
            response.status_code,
            503
        )

        self.assertEqual(
            self.count_tickets(),
            before
        )

        self.assertIn(
            b"Unable to save",
            response.data
        )

        print("PASS: Database failure handled correctly")

    def test_06_saved_tickets_readable(self):
        """Verify saved tickets can be read from SQLite."""
        with sqlite3.connect(self.db_path) as conn:
            count = conn.execute(
                "SELECT COUNT(*) FROM tickets"
            ).fetchone()[0]

        self.assertGreater(count, 0)

        print("PASS: Tickets readable from SQLite")


if __name__ == "__main__":
    unittest.main(verbosity=2)
