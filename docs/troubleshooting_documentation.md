# Troubleshooting Guide Documentation

## 1. Overview

This document describes the troubleshooting guides prepared for the AI-powered Student IT Support Portal as part of ATW306 Sprint 4.1.

Four troubleshooting guides have been prepared, covering the following categories:

- ACCOUNT
- SOFTWARE
- NETWORK
- AUDIO

Each category contains one guide with five troubleshooting steps.

The guides are intended to help students resolve common IT issues before escalating their requests to IT support.

## 2. Guide Design Principles

The troubleshooting guides were prepared using the following principles:

- Use clear and accessible language for students with limited technical knowledge.
- Cover common issues within each support category.
- Present simple and low-risk troubleshooting steps first.
- Avoid procedures requiring administrative privileges.
- Use general guidance where possible rather than platform-specific instructions.
- Allow students to escalate unresolved issues through the existing ticket system.

## 3. Data Structure

File: `data/troubleshooting_guides.csv`

The CSV file contains four guide records with the following attributes:

- `category`: The corresponding IT support category.
- `title`: The troubleshooting guide title.
- `troubleshooting_steps`: Five numbered troubleshooting steps.
- `source_reference`: Reference identifiers corresponding to the sources listed in this document.

Each troubleshooting step is separated by a line break to improve readability.

## 4. Sources and References

The guides are informed by official technical support documentation from Microsoft and Apple.

The original instructions have been adapted into general troubleshooting guidance suitable for the student support portal.

### ACCOUNT

REF01 - Microsoft Support. Get back into your work or school account.

https://support.microsoft.com/en-au/accounts-billing/work-school/work-school-password-tips

REF02 - Microsoft Support. Troubleshoot verification code issues for work or school accounts.

https://support.microsoft.com/en-au/accounts-billing/work-school/troubleshoot-verification-codes-for-a-work-or-school-account

### SOFTWARE

REF03 - Microsoft Support. Fix problems with apps from Microsoft Store.

https://support.microsoft.com/en-au/accounts-billing/fix-problems-with-apps-from-microsoft-store

REF04 - Apple Support. If an app freezes or quits unexpectedly on Mac.

https://support.apple.com/en-au/guide/mac-help/mchlp2579/mac

### NETWORK

REF05 - Microsoft Support. Fix Wi-Fi connection issues in Windows.

https://support.microsoft.com/en-au/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows

### AUDIO

REF06 - Microsoft Support. Fix microphone problems.

https://support.microsoft.com/en-au/windows/hardware/drivers/fix-microphone-problems

REF07 - Microsoft Support. Fix sound or audio problems in Windows.

https://support.microsoft.com/en-us/windows/hardware/audio/fix-sound-or-audio-problems-in-windows

REF08 - Microsoft Support. Fix app audio not working while system sounds work in Windows.

https://support.microsoft.com/en-au/windows/hardware/audio/fix-app-audio-not-working-while-system-sounds-work-in-windows

## 5. Limitations

- Each guide provides general troubleshooting guidance rather than solutions for every possible issue.
- Some procedures may vary depending on the operating system, device or application.
- Additional general troubleshooting suggestions are included where the references do not directly cover every step.
- University-specific policies, VPN requirements and access permissions may require further confirmation.
- The effectiveness of the guides depends partly on the accuracy of the suggested classification.
- Unresolved issues may require further assistance from IT support.
- Source references support the general troubleshooting approach; they do not directly substantiate every adapted instruction. Storage, licensing and university-specific advice are supplementary team guidance.
- University VPN requirements and service-outage information must be checked against the institution’s official IT guidance.

## 6. Review and Approval

| Category | Reviewer | Status | Approval Date |
|---|---|---|---|
| ACCOUNT | Abdul Subhaan Hashmi Syed | Approved for prototype use | 30 November 2026 |
| SOFTWARE | Abdul Subhaan Hashmi Syed | Approved for prototype use | 30 November 2026 |
| NETWORK | Abdul Subhaan Hashmi Syed | Approved for prototype use | 30 November 2026 |
| AUDIO | Abdul Subhaan Hashmi Syed | Approved for prototype use | 30 November 2026 |

### Reviewer Feedback

Review conducted by Abdul Subhaan Hashmi Syed with AI-Assistance.

The integrated build passed all 11 automated tests. Browser checks confirmed matching guide content for ACCOUNT, SOFTWARE, NETWORK and AUDIO, including numbered steps and source references. Resolution and escalation were exercised, and escalated ticket details were verified in the database after stopping the application.

Repeated database initialisation retained one guide per category. Updating the SOFTWARE source reference preserved its existing guide ID.

The listed sources broadly support the general troubleshooting approach. Supplementary advice and university-specific assumptions are identified in the limitations.

Multiple-guide importer behaviour was verified successfully using a temporary database. The importer updates the lowest-ID guide in each category and preserves additional guides unchanged.

### Corrections and Updates

- Preserved main’s guide-title, source-reference and general-advice display during integration.
- Removed leading whitespace from the SOFTWARE source reference.
- Made guide updates deterministic using ORDER BY guide_id LIMIT 1, matching the portal’s retrieval order.
- Verified in a temporary database that the lowest-ID guide updates from CSV, additional guides remain unchanged, and repeated initialisation creates no duplicates.
