# Keyword Dataset Documentation

## 1. Dataset Overview

This dataset is prepared for the AI-powered Student IT Support Portal developed as part of the ATW306 project.

It contains 40 keywords and key phrases distributed equally across four IT support categories: ACCOUNT, SOFTWARE, NETWORK, and AUDIO.

The dataset is intended to support keyword-based classification of student IT support requests by associating relevant terms with predefined categories.

All keywords are selected based on common IT support issues and do not contain personal information.

## 2. Category Definitions

### ACCOUNT
- Definition: Issues related to user accounts, authentication, passwords, and access permissions.
- Examples: password, login, authentication, credentials.

### SOFTWARE
- Definition: Issues related to installing, launching, updating, or using applications.
- Examples: installation, crash, freeze, compatibility.

### NETWORK
- Definition: Issues related to internet access, Wi-Fi, and network connectivity.
- Examples: Wi-Fi, router, DNS, ethernet.

### AUDIO
- Definition: Issues related to sound input, output, and audio devices.
- Examples: microphone, speaker, headset, volume.

### Category Boundaries

Keywords are assigned according to their primary association with a particular type of IT issue.

- ACCOUNT: Authentication, login, account recovery, and access permissions.
- SOFTWARE: Application installation, execution, updates, and malfunctions.
- NETWORK: Internet access, network connections, and connectivity problems.
- AUDIO: Sound input, output, and audio equipment issues.

Some terms may appear in multiple contexts. Classification should consider the overall request description rather than relying on a single keyword when ambiguity exists.

## 3. Dataset Structure

The dataset is stored in CSV (Comma-Separated Values) format with three attributes:

- id: Unique identifier for each keyword entry.
- keyword: A word or phrase associated with an IT support category.
- category: The corresponding classification label.

The category field accepts only four values: ACCOUNT, SOFTWARE, NETWORK, and AUDIO.

### Dataset File

- category_keywords.csv
  - Purpose: Provide predefined keywords for category identification.
  - Records: 40 (10 per category).

## 4. Data Preparation and Quality

The dataset contains an equal number of keywords for each category.

The following principles are applied during preparation:

- Select keywords commonly associated with student IT support issues.
- Include both individual words and short phrases.
- Maintain consistent category labels.
- Avoid duplicate entries.
- Minimise ambiguous terms that could belong to multiple categories.
- Exclude personal or sensitive information.

## 5. Dataset Limitations

The dataset has several limitations:

- Keyword-based classification may fail when students use unfamiliar expressions or synonyms.
- Some keywords may have different meanings depending on context.
- Requests involving multiple issues may be difficult to classify accurately.
- A limited keyword list cannot cover every possible IT support issue.
- Keyword matching alone may not fully understand the meaning or intent of a student's request.

These limitations should be considered when evaluating classification performance.