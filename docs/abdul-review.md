# Sprint 4.1 — Integration Review

- Reviewer: Abdul Subhaan Hashmi Syed
- Review date: 30 November 2026
- Branch: feature/sprint-4-1-troubleshooting-guides
- Pull request: #6
- Review assistance: ChatGPT assisted with code comparison, source checking and test preparation.

## Scope

Review Wei-Chi Shen’s troubleshooting guides and their integration
with the existing classifier, guidance display and ticket workflow.

## Integration and Corrections

- Merged the current main branch into the Sprint 4.1 feature branch.
- Preserved the existing guide-title, source-reference and
  general-advice display.
- Retained the signed-off classifier datasets.
- Removed leading whitespace from the SOFTWARE source reference.
- Added ORDER BY guide_id LIMIT 1 to the importer’s existing-guide
  query, matching the portal’s guide retrieval order.

## Verification Results

| Check | Result | Evidence |
|---|---|---|
| Automated regression suite | PASS — 11 tests, 0 failures | Final terminal run: 0.787 seconds |
| Initial guide import | PASS | Four guide records, one per category |
| Repeated initialisation | PASS | One record per category after repeat run |
| Existing guide update | PASS | SOFTWARE retained ID 2 with corrected reference |
| Multiple-guide handling | PASS | Temporary-database check |
| Additional guide preservation | PASS | Additional test guide remained unchanged |
| ACCOUNT display | PASS | Browser page exported to PDF |
| SOFTWARE display | PASS | Browser screenshot |
| NETWORK display | PASS | Browser screenshot |
| AUDIO display | PASS | Browser screenshot |
| Browser resolution action | PASS | Issue Resolved page displayed |
| Browser escalation action | PASS | Ticket 2 confirmation displayed |
| Ticket persistence after application stop | PASS | Direct SQLite query |
| Missing-guide fallback | PASS — automated | Existing regression tests |

The four category pages displayed the original request, matching
category, guide title, numbered troubleshooting steps and source
references. Resolve and escalate actions were exercised separately.

The automated resolution test also confirmed that resolving an
issue does not create a ticket.

### Saved Ticket Verification

The database query returned:

    (2, 'NETWORK', 'My Wi-Fi connection keeps disconnecting.', 'OPEN')

This matched the browser confirmation after the application stopped.

### Multiple-Guide Verification

A temporary database was used to verify:

- The lowest-ID guide is updated from the CSV.
- Additional guides remain unchanged.
- Repeated initialisation creates no duplicates.

The working project database was not used by this test.

### Test Warning

The regression run produced a NumPy/joblib deprecation warning.
All 11 tests completed successfully.

## Source Review and Limitations

Official Microsoft and Apple references broadly support the
general troubleshooting approach.

- Some instructions are supplementary team guidance rather than
  directly supported by every cited article.
- University VPN requirements, account policies and outage
  information require institution-specific confirmation.
- These are general prototype guides, not validated solutions
  for every possible support request.
- Source identifiers map to URLs in
  docs/troubleshooting_documentation.md.

## Importer Behaviour

For an existing category, initialisation updates the guide with
the lowest guide_id. The portal retrieves that same record.

Additional guides are retained unchanged. This behaviour is
deterministic but does not select the most relevant guide
within a category.

## Evidence Location

Retain the browser captures and terminal output alongside this
document in docs/sprint-4-1-testing/.

## Review Decision

Technical verification completed successfully.

Formal guide approval must be recorded by Abdul in the approval
table in docs/troubleshooting_documentation.md and on PR #6.

The overall Sprint 4.4 review remains open for the other integrated
features.