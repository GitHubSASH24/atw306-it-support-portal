# Sprint 4.1 - Troubleshooting Guide Test Results

## 1. Test Overview

- Test Date: 24 November 2026
- Environment: Local Flask application with SQLite
- Feature Branch: feature/sprint-4-1-troubleshooting-guides
- Objective: Verify troubleshooting guide integration, category-based retrieval, fallback behaviour, and request resolution and escalation.

## 2. Database Initialisation Tests

| Test | Expected Result | Result |
|---|---|---|
| Initial guide import | All four guides are imported successfully | PASS |
| Repeated initialisation | No duplicate guides are created | PASS |
| Guide content formatting | Line breaks are preserved in the database | PASS |
| Existing guide update | Guide content is updated without creating a duplicate | PASS |

Evidence:
- sprint4-1_db_import_verification.png
- sprint4-1_db_update_verification.png

## 3. Category-Based Guide Tests

| Category | Test Input | Result |
|---|---|---|
| ACCOUNT | I forgot my password and cannot login. | PASS |
| SOFTWARE | My application keeps crashing after an update. | PASS |
| NETWORK | My Wi-Fi connection keeps disconnecting. | PASS |
| AUDIO | My microphone and speakers are not working. | PASS |

All four categories displayed the corresponding troubleshooting guide, original issue description, and resolution and escalation options.

Evidence:
- sprint4-1_guide_account.png
- sprint4-1_guide_software.png
- sprint4-1_guide_network.png
- sprint4-1_guide_audio.png

## 4. Fallback Behaviour Test

The ACCOUNT guide was temporarily removed from the local database to test the system's behaviour when no matching guide was available.

Expected behaviour:
- The suggested category remains ACCOUNT.
- General troubleshooting advice is displayed.
- The original description and action buttons remain available.

Result: PASS

The ACCOUNT guide was restored by running init_db.py.

Evidence:
- sprint4-1_guide_fallback.png

## 5. Resolution and Escalation Tests

| Test | Expected Result | Result |
|---|---|---|
| Issue resolution | No support ticket is created | PASS |
| Issue escalation | A new support ticket is created | PASS |
| Description retention | Original description is preserved | PASS |
| Category retention | Suggested category is preserved | PASS |
| Ticket status | Newly created ticket has OPEN status | PASS |
| Database verification | Ticket details match the confirmation page | PASS |

Evidence:
- sprint4-1_issue_resolved.png
- sprint4-1_issue_escalated.png
- sprint4-1_ticket_db_verification.png

## 6. Issues Identified and Resolved

Issue:
Troubleshooting steps were displayed as a single paragraph despite line breaks being preserved in the database.

Cause:
HTML collapsed the whitespace and line breaks.

Solution:
Added the CSS property `white-space: pre-line;` to the guidance paragraph.

Retest Result: PASS

## 7. Conclusion

All recorded functional tests passed. The troubleshooting guides can be imported, updated, retrieved, and displayed successfully. The existing resolution and escalation workflow remains functional.

The guides and implementation are pending reviewer approval.
