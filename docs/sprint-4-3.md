# Sprint 4.3 handover — 21 November 2026

## Scope and checklist evidence

1. Staff sign-in flow and routes: proposed in README; Joseph agreement PENDING.
2. Password hash: werkzeug check_password_hash; tested valid/wrong passwords.
3. Session: signed Flask session stores user_id, clears pre-login identity on sign-in.
4. Server role: decorator reloads users.role for every protected request; revocation tested.
5. Signed-out and non-support access: redirect on protected GET when signed out;
   mutation 401 when signed out; 403 for non-support. Tested.
6. Browser identity/role: login allowlist and mutation field validation reject overrides.
   Database role overrides a forged session role. Tested.
7. CSRF: login, status changes and logout require random session-bound form token.
8. Logout: POST only, clears session; subsequent mutations rejected. Tested.
9. Rejected updates: tests compare complete ticket/history rows before/after rejection;
   failed history insert rolls back the ticket update. Tested.
10. Code link, Joseph feedback and corrections: PENDING real PR and team review.

## Verification

16/16 tests in tests/ passed: 12 staff checks plus 4 combined-build regression checks.
Original six storage checks also run separately on a disposable working database.
Executed on Linux using runtime sklearn 1.8.0 and Flask dependencies extracted from
the supplied environment. Fresh Windows installation and browser visual checks still
need to be repeated on the team's machines. No accuracy evaluation was performed.

## Implementation files

Added staff_access.py; templates/staff_base.html, staff_login.html, staff_tickets.html;
tests/test_staff_access.py. Updated app.py registration, .gitignore, README and this note.
Student descriptions and original student flow retained. Existing schema used unchanged.
The minimal status page demonstrates authorisation/CSRF/history; Joseph's full dashboard,
category correction UI and additional routes remain his integration work.

## Suggested review request

Joseph: please confirm the proposed /staff routes and sign-in flow, review the access
checks, and apply support_required plus CSRF tokens to all new dashboard/update routes.
Run the tests and record feedback in the PR. Wei: please check the student flow still
works when your guide integration is added. Team sign-off is not recorded by this package.
