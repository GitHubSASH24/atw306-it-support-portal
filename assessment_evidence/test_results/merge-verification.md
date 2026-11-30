# Combined build verification — 21 November 2026

Sources: atw306-it-support-portal(3).zip; atw306-it-support-portal - 2026-11-15_2000.zip;
Database Initialisation and testing.zip. This is a combined development baseline.

Passed: three original classifier-flow tests and one added guidance-template integration
check (4/4); six original ticket-storage checks (6/6).
Checks cover synthetic training/model loading, fallback, category display before
escalation, no automatic ticket creation, exact original-description storage including
newlines/whitespace, OPEN ticket confirmation, invalid input, simulated write failure,
server-controlled identity, and generic versus saved-guide labelling.

Executed on Linux using the runtime's Python/scikit-learn 1.8.0/joblib 1.5.3 and
pure Python Flask dependency files extracted from the uploaded virtual environment.
A fresh Windows pip installation and browser visual review were not performed here.
Re-run the README checks on Windows. No model-accuracy claim is made.

The verification-created working database was discarded and recreated clean after
testing. Uploaded database backups are unchanged. Virtual environments, caches,
obsolete button patch and trained fixture models are excluded from the ZIP.

The original database-testing markdown/screenshots are retained as historical evidence;
use the root README for current commands (the older markdown has escaped formatting).
