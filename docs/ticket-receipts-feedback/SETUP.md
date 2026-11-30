# Ticket receipts and action feedback

## Apply after login commit b176723

Stay on `sprint-4-3/staff-access`, using the existing PR. This patch is based on the login extension that was committed as `b176723` in your Windows repository. It adds on-page feedback and an owner-only printable receipt. It does not require database initialisation or a schema change.

Extract the delivery ZIP outside the project. Copy only `ATW306-Ticket-Receipts-Feedback.patch` into the project root. From that root:

```bat
git apply --check ATW306-Ticket-Receipts-Feedback.patch
git apply ATW306-Ticket-Receipts-Feedback.patch
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe check_guide_import.py
```

Run the second command only if the first finishes without errors. Do not reapply either older login patch. The `updated-files` directory provides the same changes for inspection; use one application method.

Stop and restart the app, then refresh the page to reload the stylesheet:

```bat
.\.venv\Scripts\python.exe app.py
```

## Resulting behaviour

- After a staff status update commits, a green success notice appears on the ticket list.
- Saving an unchanged status produces a blue No change notice and no extra history record.
- Failed transactions show a red error and retain a 503 response. Rejected forms, missing CSRF tokens, forbidden access and missing tickets use a styled error page with the original HTTP status.
- Existing credential and request-form validation messages remain visible beside their forms.
- Notices remain visible until dismissed. Success and information notices have a Dismiss button when JavaScript is enabled. Error pages retain their message and a Return to portal link. No operating-system notification permission is needed.
- Confirmation pages and student ticket details link to View / Print Ticket Receipt.
- The receipt is available at GET `/student/tickets/<ticket_id>/receipt`. It checks the signed-in student's ownership against the database. Foreign and missing tickets return the same 404; signed-out visitors must sign in; other roles receive 403.
- Print / Save as PDF opens the browser's print dialog. Select Save as PDF to export. The print stylesheet removes navigation and action buttons, with a white receipt containing the ticket number, student name, UTC dates, current status, original and corrected categories when present, and original description.
- The receipt reads current saved data. A downloaded or printed copy is static. Printing does not change the ticket.

## Verification

48 tests passed in the provided Linux/Python 3.12 environment, including all previous 38 tests and 10 receipt/feedback checks. The guide importer check also passed using a disposable database. See the adjacent test logs. No browser layout or print-dialog pass is claimed in this environment; complete these local checks before peer review:

1. As support@example.com, change Ticket 3 to a different valid status and save. Confirm the green notice and saved status. Refresh: the success notice should not repeat.
2. Save the same status again. Confirm the blue No change notice. Check the student's history has no extra change for that save.
3. Sign in as the owning student. Open My Tickets, Ticket 3 and View / Print Ticket Receipt. Confirm the original description and current status.
4. Open Print / Save as PDF. Inspect the preview: white receipt, readable text, no navigation or action buttons. Save a local PDF and inspect it. Long descriptions may occupy multiple pages.
5. Sign in as student2@example.com. Confirm the first student's receipt URL returns 404 and contains no ticket description. Sign out and confirm the URL redirects to student sign-in.
6. As a student, request `/staff/tickets`: confirm a styled 403 page. Return to the portal.
7. Try an incorrect login password: confirm the existing credential error remains visible and access is denied.
8. Dismiss a success notice using the keyboard. Confirm the page remains usable. Messages must also remain readable with JavaScript disabled.

Synthetic automated tests exercise invalid CSRF and forced database failures without modifying the working database. Do not damage the working database to reproduce these failures manually.

## Review status

This extension is implemented and automatically checked, with local browser checks and Joseph's peer review still pending. It does not complete Joseph's full Sprint 4.2 dashboard or the shared Task 4.4 review.
