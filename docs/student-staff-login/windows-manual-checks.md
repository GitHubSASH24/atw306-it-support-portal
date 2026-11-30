# Login extension: reported Windows checks

Tester: Abdul Subhaan Hashmi Syed
Date: 30 November 2026
Branch: sprint-4-3/staff-access
Saved as commit: b176723

This record transcribes the user's terminal results and browser checks reported in the review conversation. The assistant did not execute these Windows checks. Screenshots were supplied for several checks; this Markdown record is a summary rather than a raw terminal log.

| Check | Reported result |
|---|---|
| Post-merge baseline | 23 tests passed in 10.896 seconds |
| Login extension suite | 38 tests passed in 26.739 seconds, OK |
| Disposable guide importer | Primary updated; additional guide preserved; repeat initialisation created no duplicates; working database not used |
| Public page | Student sign-in and Staff sign-in visible |
| Student login | Request navigation, My Tickets and Sign out visible |
| Request escalation | Ticket 3 visible in My Tickets: OPEN, NETWORK, My Wi-Fi connection keeps disconnecting. |
| Owner ticket detail | Original description, category, timestamps and no staff updates initially visible |
| Student 2 list | Ticket 3 absent |
| Student 2 direct ticket access | Not Found page shown |
| Staff update and owner history | User confirmed the status update and student history check worked |
| Student credentials on staff login | Rejected, as reported by user |
| Support credentials on student login | Rejected, as reported by user |

Signed-out direct access was requested as a manual check but not separately confirmed in the conversation. Automated tests cover that boundary. The later receipt/feedback extension requires its own manual checks and peer review.
