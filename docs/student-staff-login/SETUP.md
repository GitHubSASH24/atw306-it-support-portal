# Student and staff sign-in — setup and handover

## Change scope

This extension is based on the uploaded Sprint 4.3 branch after merging current main. It adds a public choice of student/staff sign-in, authenticated student requests and personal ticket tracking. Joseph's full Sprint 4.2 dashboard is not included. Existing staff ticket listing and status updates from Sprint 4.3 are retained for integration testing.

## Apply to the existing Sprint 4.3 branch

This package is adapted to the uploaded `ATW306-merged-staff-access.zip`, exported after merge commit `1f02ea6`. Stay on `sprint-4-3/staff-access` and use the existing PR. The user reported 23 tests passing on this baseline on Windows.

Extract this new delivery ZIP outside the project. Copy only `ATW306-Login-After-Staff-Merge.patch` into the project root. Confirm `git status` has no unrelated changes, then:

```powershell
git apply --check ATW306-Login-After-Staff-Merge.patch
git apply ATW306-Login-After-Staff-Merge.patch
```

The first command must finish without errors before running the second. If it fails, stop and retain the output. Do not apply the older main-based login patch. The ZIP also contains changed/new files under `updated-files` for inspection; use one application method. Existing staff tests, session-secret ignore rule and unrelated review documentation are preserved. No database, secret key, model or environment is included.

Back up the local database while the portal is stopped, then run:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe init_db.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe check_guide_import.py
.\.venv\Scripts\python.exe app.py
```

The schema is unchanged. Initialisation preserves existing accounts and tickets; its existing guide importer updates the primary guide from the CSV. It adds a second demonstration student if missing. It does not reset an existing account's password. Earlier tickets remain attached to their existing user_id; new tickets use the authenticated student's identity.

Open http://127.0.0.1:5000/. Signed-out visitors see two sign-in choices. Signed-in visitors are sent to their portal.

## Prototype accounts

New accounts created by init_db.py use `DemoPass123!`:

| Sign-in | Email | Stored role |
|---|---|---|
| Student | student@example.com | STUDENT |
| Student | student2@example.com | STUDENT |
| Staff | support@example.com | IT_SUPPORT |

The separately seeded staff@example.com account has role STAFF and is intentionally denied IT support access. Selecting a sign-in option never changes an account's stored role. Use only demonstration accounts for the local prototype; no public registration, password recovery or institutional SSO is added.

## User flow

Student: sign in → submit request → guide → resolve or escalate → My Tickets → ticket detail and updates → sign out.

Staff: sign in → ticket list → status update → sign out. Student owners can subsequently see the changed status and history on their personal ticket page.

## Joseph's integration contract

| Route | Access / responsibility |
|---|---|
| GET / | Public sign-in choice (redirects authenticated users) |
| GET/POST /student/login | Student credentials and CSRF |
| GET /requests | STUDENT request form |
| GET/POST /suggestions | STUDENT guidance; POST requires CSRF |
| POST /escalate | STUDENT ticket creation; CSRF; owner from session/database |
| GET /resolved | STUDENT resolution confirmation |
| GET /student/tickets | Current student's tickets only |
| GET /student/tickets/<ticket_id> | Current student's ticket and history; other/missing IDs return 404 |
| POST /student/logout | CSRF-protected session clear |
| GET/POST /staff/login | IT_SUPPORT sign-in |
| GET /staff/tickets | Existing minimal staff list |
| POST /staff/tickets/<ticket_id>/status | Existing minimal status update and history |
| POST /staff/logout | Existing protected staff logout |

The actual retained staff update endpoint is `/status`, not the earlier proposed `/update`. Coordinate any replacement with Joseph; do not register duplicate paths or blueprint names.

Use `staff_access.support_required` on all new staff view/update endpoints. It reloads the user role from the database and validates CSRF on POST. Staff forms must send csrf_token using the shared template helper. Use the same get_db and tickets/ticket_history tables. Preserve original_description and suggested_category; write corrections to corrected_category, with history using g.staff_user['user_id']. Category-edit UI is Joseph's remaining dashboard work.

Session identity: `session['user_id']` only; roles are never trusted from the browser or cached session role fields. Student guards are in student_access.py. Failed signed-out POSTs return 401; signed-out GETs redirect to the appropriate login; wrong roles return 403. Student pages use Cache-Control: no-store. Cookie settings retain the existing HttpOnly and SameSite=Lax configuration; PORTAL_HTTPS=1 sets Secure for HTTPS deployments. Default local startup has debug disabled; PORTAL_DEBUG=1 explicitly enables it.

## Verification

38 automated tests passed in the provided Linux/Python 3.12 environment (see automated-tests.txt). The 11 original classifier/guidance tests now create authenticated student fixture sessions and send CSRF tokens. Their business assertions remain; separate new tests exercise real password login, forbidden requests and ownership. The 12 existing staff boundary tests are retained; 15 student tests are added. The separate importer check passed.

Automated HTTP/template checks succeeded. A browser smoke run was attempted but could not launch because this environment has no working Chromium executable. No browser pass or screenshots are claimed for this extension. Run these local manual checks before approval:

1. Confirm both sign-in choices and responsive layout.
2. Sign in as student@example.com; submit, resolve and escalate requests; inspect My Tickets and detail.
3. Sign out and confirm protected pages require login.
4. Sign in as student2@example.com; confirm the first student's ticket is absent and its direct URL returns 404.
5. Sign in as support@example.com; change the first student's ticket status.
6. Sign back in as the ticket owner and confirm the new status and history appear.
7. Confirm student credentials fail on staff sign-in, and staff credentials fail on student sign-in.
8. Repeat the combined checks after Joseph integrates Sprint 4.2.

## Review status

This is a new scope extension and has not been peer-approved or merged. Existing Sprint 4.1 review records remain historical evidence; they do not approve this authentication extension. Record the scope change in the plan and request Joseph's access-control review under Task 4.4. This package does not mark Sprint 4.2, 4.3, 4.4 or Sprint 5 complete.
