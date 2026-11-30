# Receipt and feedback checks reported on Windows

Tester: Abdul Subhaan Hashmi Syed
Recorded: 1 December 2026
Baseline commit: 0a1f606

This summary records the user's terminal output, screenshots and confirmations from the review conversation. It is not a raw terminal log and does not claim that the assistant operated the Windows browser.

| Check | Reported or shown result |
|---|---|
| Automated regression | 48 tests passed in 41.176 seconds, OK |
| Staff status save | Green success notice naming Ticket 3 and its saved status |
| Unchanged save | Blue No change notice |
| Forbidden staff access as student | Styled 403 page with permission message |
| Existing ticket history | Previous status changes remained visible |
| Receipt | Owner could open the receipt |
| Printing / Save as PDF | User confirmed it worked |
| Page-action buttons | User confirmed button styling after Flask restart and refresh |
| Student 2 receipt access | Styled 404 with no ticket details shown |
| Signed-out receipt access | User confirmed redirect to student sign-in |

These results apply to the baseline before Joseph's dashboard integration. The new Task 4.2 build needs its own combined browser review and peer sign-off. Notification keyboard dismissal, JavaScript-disabled behaviour and a long multi-page receipt were not separately confirmed in the conversation.
