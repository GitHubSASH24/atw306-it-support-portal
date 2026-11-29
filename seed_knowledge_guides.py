import sqlite3
from pathlib import Path

DATABASE = Path(__file__).resolve().parent / "instance" / "support_portal.db"

SOURCE = "Internal demonstration knowledge base - pending team approval"

GUIDES = [
    (
        "ACCOUNT",
        "Account Access Troubleshooting",
        "1. Confirm your username is correct.\n"
        "2. Check your keyboard and Caps Lock settings.\n"
        "3. Use the official account recovery service.\n"
        "4. Contact IT support if access remains unavailable.",
        SOURCE
    ),
    (
        "ACCOUNT",
        "Password and Authentication Troubleshooting",
        "1. Confirm your account credentials.\n"
        "2. Check your registered authentication device.\n"
        "3. Follow the official password recovery procedure.\n"
        "4. Contact IT support if authentication fails.",
        SOURCE
    ),
    (
        "SOFTWARE",
        "Application Troubleshooting",
        "1. Save your work where possible.\n"
        "2. Close and reopen the affected application.\n"
        "3. Check for approved software updates.\n"
        "4. Record any error messages and contact IT support.",
        SOURCE
    ),
    (
        "SOFTWARE",
        "Software Installation Troubleshooting",
        "1. Confirm the software is approved.\n"
        "2. Check available storage space.\n"
        "3. Confirm system compatibility.\n"
        "4. Contact IT support if installation fails.",
        SOURCE
    ),
    (
        "NETWORK",
        "Network Connectivity Troubleshooting",
        "1. Confirm Wi-Fi or Ethernet is enabled.\n"
        "2. Check that the correct network is selected.\n"
        "3. Disconnect and reconnect to the network.\n"
        "4. Restart your device if appropriate.\n"
        "5. Contact IT support if connectivity is not restored.",
        SOURCE
    ),
    (
        "NETWORK",
        "Internet Connection Troubleshooting",
        "1. Check whether other websites are accessible.\n"
        "2. Confirm your network connection is active.\n"
        "3. Check for reported service interruptions.\n"
        "4. Contact IT support if the issue continues.",
        SOURCE
    ),
    (
        "AUDIO",
        "Audio Device Troubleshooting",
        "1. Check the volume and mute settings.\n"
        "2. Confirm the correct audio device is selected.\n"
        "3. Check microphone and speaker connections.\n"
        "4. Test audio using another application.\n"
        "5. Contact IT support if the issue continues.",
        SOURCE
    ),
    (
        "AUDIO",
        "Speaker and Headphone Troubleshooting",
        "1. Confirm headphones or speakers are connected.\n"
        "2. Select the correct audio output device.\n"
        "3. Check application volume settings.\n"
        "4. Test the device and contact IT support if needed.",
        SOURCE
    )
]

if not DATABASE.is_file():
    raise RuntimeError("Database not found.")

conn = sqlite3.connect(DATABASE)

try:
    inserted = 0

    with conn:
        for category, title, steps, source in GUIDES:
            cursor = conn.execute("""
                INSERT INTO knowledge_guides (
                    category,
                    title,
                    troubleshooting_steps,
                    source_reference
                )
                SELECT ?, ?, ?, ?
                WHERE NOT EXISTS (
                    SELECT 1 FROM knowledge_guides
                    WHERE category = ? AND title = ?
                )
            """, (
                category, title, steps, source,
                category, title
            ))

            inserted += cursor.rowcount

    print("KNOWLEDGE BASE INITIALISATION")
    print("=" * 60)
    print("New guides inserted:", inserted)

    for category, count in conn.execute("""
        SELECT category, COUNT(*)
        FROM knowledge_guides
        GROUP BY category
        ORDER BY category
    """):
        print(category, ":", count)

    total = conn.execute(
        "SELECT COUNT(*) FROM knowledge_guides"
    ).fetchone()[0]

    print("Total knowledge guides:", total)

finally:
    conn.close()
