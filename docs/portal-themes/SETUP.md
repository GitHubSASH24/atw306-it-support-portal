# Portal themes and account sign-in

Adds an account dropdown on the first page, separate student and staff login cards, and light/dark themes across the portal. Light mode uses navy and white; dark mode uses the existing purple palette. The project uses its own ATW306 identity. These are existing local accounts; no university single sign-on is added.

## Before applying

This patch builds on the Sprint 4.2 dashboard integration on integration/sprint-4-2-dashboard. Commit that tested dashboard work first. Then create a separate feature branch for this visual update. Do not replace the project folder with updated-files; use the patch.

From the project root in PowerShell, after extracting this ZIP:

```powershell
git switch -c feature/portal-themes-sign-in
git apply --check "C:\path\to\ATW306-Portal-Themes-Sign-In.patch"
git apply "C:\path\to\ATW306-Portal-Themes-Sign-In.patch"
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe check_guide_import.py
```

Replace the example patch path with its actual extracted location. A successful git apply normally produces no output. If the check reports an error, stop before applying. This patch does not edit style.css, so the small Manage-button width fix can remain as it is.

Stop the running Flask process and start the app again using your normal command. Hard-refresh the browser with Ctrl+F5. Open the portal while signed out; signed-in users still go to their own workspace.

## Behaviour

- Choose STUDENT ACCOUNT or STAFF ACCOUNT, then Continue to sign in.
- Credentials, authorisation, CSRF protection and ticket ownership checks continue to use the existing implementation. The chooser only navigates to a whitelisted login route; it does not create a signed-in identity.
- The header toggle switches between light and dark. The initial theme follows the operating-system preference unless a theme was previously selected. Browser local storage remembers a selection and synchronises it across tabs on the same origin.
- If browser storage is blocked, switching still works on the current page, but persistence may be unavailable. With JavaScript disabled, light mode remains usable and the inactive toggle is hidden.
- Themes apply to sign-in, student requests/tickets, feedback/error pages, the staff dashboard and the on-screen receipt. The existing receipt print stylesheet keeps printed/PDF receipts white.
- No working database, session key, model, training data or existing test file is included in this update.

## Verification

77 automated tests passed locally on Linux (14.551 seconds); the full output is included. This covers the original 75 tests plus approved/rejected account chooser destinations. The guide importer check also uses its own disposable database. JavaScript syntax was checked with node --check.

Visual browser verification is pending. Check these before committing the UI update:

1. Signed-out first page shows the account dropdown; both options reach the appropriate login form.
2. Invalid credentials show feedback; valid student and IT_SUPPORT accounts still work.
3. Toggle the theme, navigate between pages, refresh, and check that the selection persists.
4. Check the request form, suggestions, confirmation, My Tickets, detail, receipt, staff dashboard, ticket management and an error page in both themes.
5. At a narrow mobile width, check chooser stacking, form controls and header controls.
6. Open Print / Save as PDF from a receipt in dark mode; confirm the printed receipt has a white background and readable text.
7. Recheck student denial of staff routes and foreign-ticket receipt access.

The reference layout is adapted for this project; a university logo or external account provider is not embedded.
