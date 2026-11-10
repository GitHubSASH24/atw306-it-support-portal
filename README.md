# AI-Assisted IT Support Portal

ATW306 group project prototype for a hypothetical educational organisation.

## Team
- Abdul Subhaan Hashmi Syed
- Joseph Ikatanyi
- Wei-Chi Shen

## Planned Features
- Classify requests into account, software, network and audio categories.
- Retrieve pre-approved troubleshooting guides.
- Create OPEN tickets for unresolved issues.
- Allow IT staff to review tickets, correct categories and update statuses.

## Planned Technologies
Python, Flask, HTML, CSS, JavaScript, SQLite and scikit-learn.

## Current Status
Sprint 1: interface design, database design and project setup.

## Local Setup — Terminal Command

Requires Python 3.13 and Git. Run these commands from the cloned repository folder.

1. Create a virtual environment:
   ```cmd
   py -3.13 -m venv .venv
   ```

2. Install dependencies:
   ```cmd
   python.exe -m pip install -r requirements.txt
   ```

3. Start the application:
   ```cmd
   python.exe -m flask --app app run
   ```

4. Open http://127.0.0.1:5000 in your browser.

Press Ctrl + C in the terminal to stop the server.

## Data
Development and testing will use synthetic requests and demonstration accounts.

## Database Documentation

See [Database Setup](docs/database-setup.md) for initialisation instructions,
demonstration accounts and implementation follow-up.

See [Database ERD](docs/database-erd.drawio.png) for the database design.