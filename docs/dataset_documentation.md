# Dataset Documentation

## 1. Dataset Overview

This dataset is prepared for the AI-powered Student IT Support Portal developed as part of the ATW306 project.

It consists of two separate datasets covering four IT support categories: ACCOUNT, SOFTWARE, NETWORK, and AUDIO.

- **Training Dataset:** 80 keywords and key phrases, with 20 entries per category.
- **Held-out Test Dataset:** 40 complete issue descriptions, with 10 requests per category.

Following the team's Sprint 3 discussion, the training dataset uses keywords and short phrases rather than full issue descriptions. The held-out test dataset contains complete student IT support requests for classifier evaluation.

All entries are synthetic and do not contain personal information.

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

Entries are assigned according to their primary association with a particular type of IT issue.

- ACCOUNT: Authentication, login, account recovery, and access permissions.
- SOFTWARE: Application installation, execution, updates, and malfunctions.
- NETWORK: Internet access, network connections, and connectivity problems.
- AUDIO: Sound input, output, and audio equipment issues.

Some terms may appear in multiple contexts. Classification should consider the overall request description rather than relying on a single keyword when ambiguity exists.

The following category boundaries were clarified during the Sprint 3.4 review:

- **Network authentication:** NETWORK for connectivity problems; ACCOUNT for issues involving credentials or account access.
- **Microphone permission:** AUDIO for application or device-level microphone permissions; ACCOUNT for account-level access permissions.
- **Repeated application activation:** SOFTWARE for application licensing and activation issues, including held-out test request 18.

## 3. Dataset Structure

### Training Dataset

**File:** `training_keywords.csv`

The training dataset contains 80 keywords and key phrases, distributed equally across four categories.

The CSV contains three attributes:

- `id`: Unique identifier for each entry.
- `keyword`: A word or phrase associated with an IT support category.
- `category`: The corresponding classification label.

Each category contains 20 entries.

### Trainer-Compatible Training Dataset

**File:** `training_formatted.csv`

A trainer-compatible copy of the original training dataset has been prepared for the existing machine learning training script.

The CSV contains two attributes:

- `description`: The original word or phrase mapped from the `keyword` attribute.
- `category`: The corresponding classification label.

The formatted dataset retains all 80 training entries and their original category labels. The `id` attribute is excluded to meet the trainer's required CSV format.

The original `training_keywords.csv` is retained for reference and traceability. No held-out test entries are included in the formatted training dataset.

### Held-out Test Dataset

**File:** `held_out_test.csv`

The held-out test dataset contains 40 complete student IT support request descriptions.

The CSV contains three attributes:

- `id`: Unique identifier for each test request.
- `text`: The complete issue description.
- `category`: The expected classification label.

Each category contains 10 test requests.

Both datasets use the same four classification labels: ACCOUNT, SOFTWARE, NETWORK, and AUDIO.

## 4. Data Preparation and Separation

The datasets were prepared using the following principles:

- Maintain balanced category representation within each dataset.
- Use keywords and short phrases for the Sprint 3 training dataset.
- Use complete issue descriptions for the held-out test dataset.
- Maintain consistent category labels and definitions.
- Avoid duplicate entries and closely similar examples across datasets.
- Minimise ambiguous descriptions and classification labels.
- Exclude personal or sensitive information.

The held-out test dataset must remain separate from the training process and must not be used to train or tune the classifier.

The category labels and dataset separation will be reviewed before the final classifier evaluation.

## 5. Dataset Limitations

The datasets have several limitations:

- Keyword-based training may not capture the full context of natural-language requests.
- Some keywords may have different meanings depending on context.
- Requests involving multiple issues may be difficult to classify accurately.
- A limited keyword list cannot cover every possible IT support issue.
- Synthetic test descriptions may not fully represent the variety of real student requests.
- Classification performance cannot be established without evaluation against the held-out test dataset.

These limitations should be considered when reviewing the dataset and interpreting classifier evaluation results.

## 6. Review and Evaluation

The datasets are prepared for review under Sprint 3.4.

The review will confirm:

- Consistency of category definitions.
- Correctness of test request labels.
- Ten test requests per category.
- Training coverage across all four categories.
- Absence of duplicates or closely paraphrased examples.
- Resolution of ambiguous labels before evaluation.
- Documentation of review findings and corrections.

The final dataset versions will be confirmed before classifier accuracy evaluation.

### Sprint 3.4 Review Findings

**Review Date:** 28 November 2026

The initial dataset review confirmed the following:

- 80 labelled training entries, with 20 entries per category.
- 40 held-out test requests, with 10 requests per category.
- Category labels appear consistent with the category definitions.
- No duplicate IDs, blank descriptions, or normalised exact duplicates were identified.
- Category boundaries for network authentication, microphone permissions, and repeated application activation were clarified.
- A trainer-compatible CSV copy is required by the existing machine learning training script.

The clarified category boundaries are documented in Section 2.

No classifier training, tuning, or accuracy evaluation was performed as part of this review.

Final reviewer confirmation remains pending.