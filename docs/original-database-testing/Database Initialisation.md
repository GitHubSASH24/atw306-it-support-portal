**Database Initialisation**

The AI-Assisted IT Support Portal uses SQLite to store users, support tickets, ticket history and troubleshooting guides. Follow these steps to set up and run the application.

**1. Open the project**

Open VS Code and navigate to the project folder as per your computer

cd C:\\Users\\josep\\Downloads\\ATW306\\atw306-it-support-portal



**2. Set up the virtual environment**

Create the environment if it does not exist

python -m venv .venv

Activate it

.\\.venv\\Scripts\\Activate.ps1

If activation is blocked, run:

Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned

.\\.venv\\Scripts\\Activate.ps1

**3. Install dependencies**

python -m pip install -r requirements.txt

**4. Initialise the database**

For first-time setup, run

python init\_db.py

This creates instance/support\_portal.db with four tables **users**, **tickets**, **ticket\_history** and **knowledge\_guides**. It also prepares demonstration accounts for **STUDENT**, **STAFF** and **IT\_SUPPORT** roles.

**Note:**

Do not reinitialise an existing database unless the script is confirmed to preserve saved data.

5\. **Verify the database**

Run:

@'

import sqlite3

conn = sqlite3.connect("instance/support\_portal.db")

tables = conn.execute(

&#x20;   "SELECT name FROM sqlite\_master WHERE type='table'"

).fetchall()

for table in tables:

&#x20;   print(table\[0])

conn.close()

'@ | python -

Confirm that all four application tables are listed.

6\. **Start the application**

python app.py

Open http://127.0.0.1:5000 in your browser. Users can submit IT issues, receive troubleshooting suggestions and escalate unresolved issues. Escalation creates a ticket with an initial OPEN status.

7\. **Run automated tests**

In a second terminal with the virtual environment activated, run:

python -m unittest test\_ticket\_storage -v

The six tests verify demonstration-user identity, input validation, escalation-only ticket creation, correct ticket storage, database error handling and ticket retrieval. Successful tests finish with Ran 6 tests and OK.

8\. **Verify ticket persistence**

Run:

@'

import sqlite3

conn = sqlite3.connect("instance/support\_portal.db")

rows = conn.execute("""

&#x20;   SELECT ticket\_id, original\_description,

&#x20;          suggested\_category, status, created\_at

&#x20;   FROM tickets ORDER BY ticket\_id DESC LIMIT 5

""").fetchall()

for row in rows:

&#x20;   print(row)

conn.close()

'@ | python -

Restart Flask and repeat the query to confirm saved tickets remain available.

9\. **Database management**

Keep schema.sql updated when modifying the database structure. Exclude .venv/, \_\_pycache\_\_/ and instance/\*.db from Git using .gitignore. The prototype uses demonstration accounts; production deployment requires secure authentication and access controls.

10\. **Commit documentation changes**

After saving README.md, run:

git add README.md

git commit -m "Update database initialisation instructions"

git push





