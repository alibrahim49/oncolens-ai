# OncoLens AI — Data Dictionary

## 1. Dataset Overview

### 1.1 Dataset Dimensions

| Component | Count |
|---|---:|
| Samples | 569 |
| Total Columns | 32 |
| Candidate Features | 30 |
| Target Variables | 1 |
| Identifier Columns | 1 |
| Total Data Cells | 18,208 |

### 1.2 Dimensionality Considerations

The dataset contains 569 samples and 30 candidate predictive features.

Dataset adequacy cannot be established solely from the number of samples or features. It shall be assessed during model development using validation performance, generalization, model complexity, and learning curves where appropriate.

The final feature set has not yet been established.

## 2. Feature Types and Variable Roles

| Variable | Conceptual Type | Role | Count |
|---|---|---|---:|
| id | Identifier | Sample identification | 1 |
| diagnosis | Binary categorical (nominal) | Target variable | 1 |
| Measurement variables | Numerical | Candidate predictive features | 30 |

### 2.1 Identifier

The identifier represents a sample reference rather than a meaningful numerical measurement. It shall not be used as a predictive feature.

### 2.2 Target Variable

The diagnosis variable represents two mutually exclusive categories: benign (B) and malignant (M).

### 2.3 Numerical Features

The 30 candidate predictive features represent numerical measurements and derived statistics describing cell nuclei characteristics.

### 2.4 Feature Selection

The final predictive feature set shall be determined during subsequent analysis and feature engineering.


## 3. Data Types

### 3.1 Observed Data Types

| Variable | Data Type | Count | Validation Status |
|---|---|---:|---|
| id | int64 | 1 | Passed |
| diagnosis | str | 1 | Passed |
| Numerical measurement features | float64 | 30 | Passed |

### 3.2 Data Type Assessment

All observed column data types are consistent with their expected variable roles.

No unexpected non-numerical data types were detected among the candidate predictive features.

### 3.3 Required Transformations

- No numerical data type conversion is currently required.
- The diagnostic labels shall be encoded during preprocessing.
- The identifier shall be excluded from the predictive feature set.

### 3.4 Status

Data type inspection completed successfully. No data transformations were performed.

## 4. Missing Values Assessment

### 4.1 Detection Method

Missing values were assessed using Pandas `isna()` and `sum()` methods.

### 4.2 Results

| Metric | Result |
|---|---:|
| Total data cells | 18,208 |
| Total missing values | 0 |
| Columns containing missing values | 0 |
| Missing value percentage | 0% |
| Observed data completeness | 100% |

### 4.3 Assessment

No missing values were detected across the 32 columns using the implemented detection method.

### 4.4 Engineering Decision

No missing value imputation or sample removal is currently required.

### 4.5 Limitations

The absence of detected missing values does not guarantee the validity or accuracy of all recorded values. Non-standard missing value indicators shall be considered during subsequent data quality checks.

No data transformations were performed.

## 5. Duplicate Values Assessment

### 5.1 Detection Method

Duplicate records were assessed using the Pandas `duplicated()` method at three levels:

- Full row duplication.
- Identifier duplication.
- Predictive feature duplication, excluding the identifier and target variable.

### 5.2 Results

| Validation Check | Duplicate Count | Status |
|---|---:|---|
| Full row duplicates | 0 | Passed |
| Duplicate identifiers | 0 | Passed |
| Duplicate feature rows | 0 | Passed |

### 5.3 Engineering Decision

No duplicate removal is currently required. All 569 samples shall be retained at this stage.

### 5.4 Limitations

Exact duplicate detection does not guarantee the absence of near-duplicate samples or multiple records associated with the same patient.

No data transformations were performed.


## 6. Invalid Values Assessment

### 6.1 Detection Methods

The dataset was assessed using the following validation checks:

- Negative value detection.
- Zero value detection.
- Infinite value detection.
- Domain constraint validation.
- Logical consistency validation.

### 6.2 Validation Results

| Validation Check | Result | Status |
|---|---:|---|
| Negative values | 0 | Passed |
| Zero values | 78 | Retained |
| Samples containing zero values | 13 | Reviewed |
| Features containing zero values | 6 | Reviewed |
| Infinite values | 0 | Passed |
| Domain constraint violations | 0 | Passed |
| Logical consistency violations | 0 | Passed |

### 6.3 Zero Values Assessment

The 78 zero values are distributed across 13 samples and the following six features:

- concavity_mean
- concavity_se
- concavity_worst
- concave_points_mean
- concave_points_se
- concave_points_worst

These values are consistent with the documented definitions of concavity-related measurements and shall be retained.

### 6.4 Domain Constraints

The mean and worst measurements of radius, perimeter, and area were verified to be strictly positive.

No violations were detected.

### 6.5 Logical Consistency

For each of the ten base features, the worst measurement was verified to be greater than or equal to the corresponding mean measurement.

No violations were detected.

### 6.6 Engineering Decision

- Retain all 569 samples.
- Retain the observed zero values.
- No invalid value replacement is currently required.
- No data transformations were performed.

### 6.7 Limitations

The implemented checks do not guarantee complete measurement accuracy or clinical validity.

Statistical outlier analysis shall be performed during exploratory data analysis using development data.


## 7. Data Leakage Assessment

### 7.1 Identified Risks and Prevention Measures

| Leakage Risk | Prevention Measure |
|---|---|
| Target leakage | Exclude diagnosis from predictive features. |
| Identifier-related leakage | Exclude id from predictive features. |
| Duplicate contamination | Inspect duplicate records and prevent related samples from crossing dataset partitions where identifiable. |
| Preprocessing leakage | Fit preprocessing transformations exclusively on training data. |
| Feature selection leakage | Perform feature selection using training data within the validation procedure. |
| Temporal leakage | Ensure that predictive features are available at the intended prediction time. |
| Test set contamination | Reserve the independent test set for final evaluation. |

### 7.2 Preliminary Assessment

No exact duplicate records, identifiers, or feature rows were detected during the initial inspection.

The identifier and target variable have been identified as excluded predictive inputs.

### 7.3 Prevention Strategy

- Split the dataset before data-driven feature selection and preprocessing.
- Use consistent fitted transformations during validation, testing, and inference.
- Use pipelines during cross-validation.
- Prevent independent test data from influencing model development.

### 7.4 Limitations

The absence of exact duplicates does not guarantee the absence of all forms of data leakage.

Leakage prevention shall be verified throughout subsequent model development stages.


## 8. Feature Definitions

### 8.1 Feature Origin

The predictive features are derived from digitized images of fine needle aspirate (FNA) samples of breast masses. They describe morphological characteristics of cell nuclei.

### 8.2 Base Features

| Feature | Description |
|---|---|
| radius | Average distance between the nuclear center and its boundary. |
| texture | Variation in grayscale intensity, measured using standard deviation. |
| perimeter | Length of the nuclear boundary. |
| area | Area enclosed by the nuclear boundary. |
| smoothness | Local variability in radial measurements. |
| compactness | Shape compactness, defined as perimeter² / area − 1. |
| concavity | Severity of inward curvature along the nuclear contour. |
| concave_points | Count of concave portions along the contour. |
| symmetry | Degree of nuclear shape symmetry. |
| fractal_dimension | Boundary complexity based on the coastline approximation minus one. |

### 8.3 Statistical Representations

Each base feature is represented by three statistical measurements:

| Suffix | Description |
|---|---|
| _mean | Arithmetic mean of the measurements. |
| _se | Standard error of the measurements. |
| _worst | Arithmetic mean of the three largest measurements. |

The ten base features produce a total of 30 candidate predictive features.

### 8.4 Feature Availability

All candidate features are extracted measurements rather than raw medical images. Their availability at the intended prediction time must be established before practical deployment.

### 8.5 Engineering Decision

All 30 candidate features shall be retained for subsequent analysis. Feature selection shall be performed using development data only.

### 8.6 Reference

UCI Machine Learning Repository — Breast Cancer Wisconsin (Diagnostic).

https://doi.org/10.24432/C5DW2B

## 9. Data Understanding Summary

| Assessment | Result |
|---|---|
| Dataset dimensions | 569 × 32 |
| Candidate features | 30 |
| Missing values | 0 |
| Duplicate rows | 0 |
| Duplicate identifiers | 0 |
| Duplicate feature rows | 0 |
| Negative feature values | 0 |
| Zero values | 78 — retained |
| Infinite values | 0 |
| Domain constraint violations | 0 |
| Logical consistency violations | 0 |
| Removed samples | 0 |
| Modified values | 0 |

The initial data understanding assessment has been completed successfully.

All samples are retained for subsequent dataset splitting. Identified data leakage risks shall be addressed throughout model development.

The completed checks do not establish clinical validity or guarantee the absence of statistical outliers or all forms of data leakage.