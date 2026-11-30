# Task 4.2 staff dashboard integration

## Branch and baseline

Apply on `integration/sprint-4-2-dashboard`, created from `sprint-4-3/staff-access` after commit `0a1f606`. That baseline includes student/staff login, personal ticket tracking, receipts, action feedback and the button styling.

Joseph's supplied ZIP calls its dashboard work Sprint 5. This delivery maps the dashboard functionality to Task 4.2 in the team's agreed plan. It does not mark Sprint 5 or any peer-review task complete.

## Apply

Extract this ZIP outside your project and copy only `ATW306-Sprint-4-2-Dashboard.patch` into the project root. Run:

```bat
git apply --check ATW306-Sprint-4-2-Dashboard.patch
git apply ATW306-Sprint-4-2-Dashboard.patch
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe check_guide_import.py
```

The check must finish without errors before applying. Do not copy Joseph's entire ZIP over this branch. No schema migration or database initialisation is required. The existing guide importer, classifier, datasets and account seed are preserved. The delivery excludes databases, local keys, models and virtual environments.

Stop the running app with Ctrl+C and restart:

```bat
.\.venv\Scripts\python.exe app.py
```

Refresh with Ctrl+F5. Sign in using `support@example.com` and the existing prototype password, `DemoPass123!`. Existing account passwords are not reset by this patch.

## Integrated behaviour

- Staff sign-in leads to the full dashboard at `/staff/tickets`; `/staff/dashboard` opens the same dashboard.
- Dashboard summaries show ticket totals by status, original descriptions, original and corrected categories, dates and Manage buttons.
- Manage opens `/staff/tickets/<ticket_id>` with original information, a category/status form and audit history identifying the staff member.
- POST `/staff/tickets/<ticket_id>/update` validates both values, rejects unexpected fields, and commits ticket and audit changes together.
- Clearing the corrected category stores NULL. Original descriptions, suggested categories, owners and creation dates remain unchanged.
- Unchanged values produce an information notice without duplicate history.
- The original POST `/staff/tickets/<ticket_id>/status` route remains available for compatibility and retains its existing tests.
- Students see corrections and status changes in their own ticket detail, history and receipt. Another student cannot access those pages.
- Shared navigation, purple button styling, notifications and print controls remain in use.

## Access policy and adaptation

The integration uses `session['user_id']`, the shared `staff_access.support_required` guard and the same CSRF token helper as the student portal. It does not register another staff login or logout handler.

Only stored IT_SUPPORT accounts can view or update staff tickets. Joseph's original ZIP also accepted the general STAFF role; that broader permission has not been carried into this build because it conflicts with the existing Task 4.3 boundary. Joseph and the team should confirm the intended role policy during review before any change to it.

Signed-out GETs redirect to staff login. Signed-out POSTs return 401; wrong roles return 403. Missing tickets return 404. Form and CSRF failures return 400. Database failures use styled 503 responses and failed transactions roll back.

## Attribution

Joseph's dashboard overview, ticket management, category/status update logic and 22 dashboard tests form the basis of this integration. They were adapted to the existing authentication modules, templates and review policy. Five combined-flow tests were added. Source archive and selected source-file hashes are recorded in `SOURCE-PROVENANCE.txt`.

The 22 adapted tests retain Joseph's business assertions while aligning login text, IT_SUPPORT-only access, signed-out POST status and rejection of forged/unknown fields. His original tests expected general STAFF access and ignored extra fields; the adaptation is explicit rather than a claim that those policies matched.

## Verification and manual review

The adjacent automated log records the local Linux/Python 3.12 combined test run. The separate disposable guide importer check also passed. Existing 48 tests are retained alongside the 22 adapted dashboard tests and five combined-flow tests. Windows and browser verification for this integration are still pending.

On Windows, confirm:

1. Support sign-in opens the dashboard. Compare displayed totals and ticket rows with your existing stored tickets.
2. Open Manage for Ticket 3. Confirm its existing original description, suggested category and earlier history remain present.
3. Set a corrected category different from the suggested one and change the status. Save and confirm success, both stored values, two appropriate history entries and the authenticated staff identity.
4. Save the same values again. Confirm the No change notice and no extra history.
5. Sign in as the owning student. Confirm the corrected category, current status and history in My Tickets/detail, and the corrected category in the receipt. Print preview should remain clean.
6. As Student 2, confirm the first student's ticket and receipt return 404. Confirm a student cannot access the dashboard, staff detail or staff update.
7. Sign out, stop/restart Flask, sign back in and verify the correction, status and history persist.
8. Have Wei-Chi review the Task 4.2 dashboard checks and Joseph review the shared access boundary. Record defects and retest corrections before sign-off.

Synthetic tests cover invalid category/status values, forged fields, CSRF and failed audit insertion without altering the working project database.

## Pull request arrangement

Keep the existing Task 4.3 PR open for Joseph's review. While Task 4.3 is unmerged, a dashboard PR may target `sprint-4-3/staff-access` so it shows only this integration. Explain that dependency in the PR. After Task 4.3 is merged into main, update the integration branch/base to main and rerun the combined checks before merging. Do not merge a dependent dashboard PR while assuming it also approves Task 4.3.
