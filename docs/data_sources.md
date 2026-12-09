# OncoLens AI — Data Sources

## 1. Dataset Identification

- **Dataset Name:** Breast Cancer Wisconsin (Diagnostic)
- **Abbreviation:** WDBC
- **Repository:** UCI Machine Learning Repository
- **Dataset ID:** 17
- **DOI:** 10.24432/C5DW2B
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Source URL:** https://archive.ics.uci.edu/dataset/17/breast-cancer-wisconsin-data-set

## 2. Dataset Selection Rationale

The dataset was selected based on the following criteria:

- Academic source credibility.
- Relevance to the project objectives.
- Availability of diagnostic labels.
- Documented feature definitions.
- Clearly defined licensing conditions.
- Suitability for supervised binary classification.

## 3. Citation

Wolberg, W., Mangasarian, O., Street, N., & Street, W. (1993). Breast Cancer Wisconsin (Diagnostic) [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5DW2B.

## 4. Preliminary Limitations

The dataset has a limited sample size. Its representativeness across different populations and medical institutions has not been established for this project.

Dataset integrity and quality must be independently verified before model development.

## 5. Data Acquisition

### 5.1 Acquisition Method

The original WDBC dataset was manually downloaded from the UCI Machine Learning Repository.

### 5.2 Raw Data Files

| File | Location | Purpose |
|---|---|---|
| wdbc.data | data/raw/ | Original dataset |
| wdbc.names | data/raw/ | Original dataset documentation |

### 5.3 Data Preservation

The original data files are preserved without modification. All subsequent transformations shall be performed programmatically to ensure reproducibility and traceability.

### 5.4 Data Loading

A dedicated data loading function was implemented in `src/data_loader.py` using Pandas.

The dataset is loaded without a header, and column names are assigned according to the original documented feature order.

### 5.5 Initial Loading Results

- Loading status: Successful.
- Number of samples: 569.
- Number of columns: 32.
- Original diagnostic labels: B and M.
- Preprocessing: Not applied.

The observed dataset dimensions match the expected dimensions. Further data integrity and quality checks are required.


## 6. Data Reliability and Integrity

### 6.1 Validation Results

| Validation Check | Expected Result | Status |
|---|---|---|
| Data Loading | Successful | Passed |
| Sample Count | 569 | Passed |
| Column Count | 32 | Passed |
| Column Names and Order | Expected DataFrame schema | Passed |
| Target Labels | B, M | Passed |
| SHA-256 Fingerprinting | Successful calculation | Passed |

### 6.2 Dataset Fingerprint

- **File:** data/raw/wdbc.data
- **Algorithm:** SHA-256
- **Fingerprint:** `d606af411f3e5be8a317a5a8b652b425aaf0ff38ca683d5327ffff94c3695f4a`

The fingerprint shall serve as a reference for detecting future modifications to the acquired raw dataset.

### 6.3 Validation Implementation

The following functions were implemented in `src/data_validation.py`:

- `validate_shape()`
- `validate_columns()`
- `validate_target()`
- `calculate_file_hash()`

Validation failures raise exceptions to prevent subsequent processing of nonconforming data.

### 6.4 Validation Limitations

Successful structural validation does not guarantee complete data quality or clinical label accuracy.

The SHA-256 fingerprint identifies the acquired local file but has not been compared against an independently verified source checksum.

Detailed data quality assessment shall be performed during the Data Understanding stage.

### 6.5 Final Status

Data collection and initial structural validation have been completed. The dataset is ready for the Data Understanding stage.