# OncoLens AI — Project Requirements

## 1. Business Understanding

### 1.1 Problem Understanding

**Problem Statement**

Investigate the feasibility of using machine learning to classify breast tumors as benign or malignant based on previously extracted numerical features.

**Target Users**

Medical researchers and machine learning researchers.

**Potential Business Value**

- Support research into breast tumor classification.
- Identify patterns associated with benign and malignant tumors.
- Investigate the reliability of automated classification.

**Critical Risk**

Misclassifying malignant tumors as benign.

**Project Scope**

The project is intended for educational and research purposes only. It is not designed for independent clinical diagnosis or treatment decisions.

**Input**

Previously extracted numerical features describing breast tumor samples.

**Output**

A predicted classification of each tumor sample as benign or malignant.

**Error Prioritization**

False negatives are considered more critical than false positives in the context of this research. However, both error types must be considered when evaluating model performance.

**Research Context**

This project is an independent educational and research initiative. Its potential clinical benefits have not been established through clinical validation.

### 1.2 Project Objectives

#### 1.2.1 Primary Objective

Develop and evaluate a machine learning model that classifies breast tumor samples as benign or malignant based on previously extracted numerical features.

#### 1.2.2 Secondary Objectives

**Explainability**

Investigate and interpret the contribution of individual features to the model's predictions, identify potentially misleading patterns, and improve understanding of model behavior.

**Generalization**

Develop a model capable of performing reliably on unseen data while minimizing overfitting.

**Reproducibility**

Ensure that experiments can be reproduced under consistent conditions by documenting dataset versions, dependencies, random seeds, preprocessing steps, model configurations, and code versions.

**Comparative Analysis**

Evaluate and compare multiple machine learning algorithms under consistent and fair experimental conditions to identify the most suitable model based on predictive performance, generalization, interpretability, and computational efficiency.

**Model Performance**

Develop a model that achieves reliable and stable predictive performance across different validation splits, with particular attention to minimizing false negatives while maintaining an acceptable overall classification performance.

### 1.3 Requirements

#### 1.3.1 Functional Requirements

- **FR-01 — Data Loading:** Load the breast cancer dataset from a documented data source.
- **FR-02 — Data Validation:** Validate dataset structure, feature types, missing values, and invalid values.
- **FR-03 — Data Splitting:** Partition the dataset into appropriate development and independent testing sets.
- **FR-04 — Exploratory Data Analysis:** Analyze and visualize dataset characteristics, distributions, and relationships.
- **FR-05 — Data Preprocessing:** Apply appropriate preprocessing techniques without introducing data leakage.
- **FR-06 — Feature Engineering:** Support feature transformation, selection, and extraction when justified.
- **FR-07 — Model Training:** Train baseline and candidate machine learning models.
- **FR-08 — Model Optimization:** Optimize model hyperparameters and evaluate decision thresholds.
- **FR-09 — Model Selection:** Compare candidate models and select the most suitable model according to predefined evaluation criteria.
- **FR-10 — Model Evaluation:** Evaluate predictive performance and generate classification metrics and reports.
- **FR-11 — Model Interpretation:** Analyze feature contributions and model behavior.
- **FR-12 — Input Validation:** Validate new samples and handle missing or invalid values according to established rules.
- **FR-13 — Prediction:** Classify new breast tumor samples as benign or malignant.
- **FR-14 — Probability Estimation:** Provide estimated class probabilities for research and analysis.
- **FR-15 — Model Persistence:** Save and restore the trained model together with its fitted preprocessing pipeline without requiring retraining.

#### 1.3.2 Non-Functional Requirements

- **NFR-01 — Reliability:** The model shall demonstrate reliable and consistent predictive performance within the defined research scope.

- **NFR-02 — Robustness:** The model shall be evaluated for its ability to maintain acceptable performance under reasonable input perturbations and measurement variations.

- **NFR-03 — Reproducibility:** Experiments shall be reproducible under documented and consistent environmental, data, and configuration conditions.

- **NFR-04 — Maintainability:** The codebase shall follow a modular, readable, and documented architecture that facilitates maintenance and future improvements.

- **NFR-05 — Interpretability:** The project shall provide meaningful explanations of model behavior and feature contributions.

- **NFR-06 — Computational Efficiency:** Model training and inference shall use computational resources efficiently without unnecessarily compromising predictive performance.

- **NFR-07 — Testability:** Critical project components shall be testable to verify their correctness and detect implementation errors and data leakage.

- **NFR-08 — Data Privacy:** The project shall use authorized research data, protect sensitive information, exclude unnecessary personal identifiers from model inputs, and prevent unauthorized disclosure of patient information.

#### 1.3.3 Constraints

- **CON-01 — Data Availability:** The project is limited by the quantity, quality, diversity, and representativeness of available research data.

- **CON-02 — Computational Resources:** Model development and experimentation shall initially be conducted using available local computational resources.

- **CON-03 — Clinical Usage:** The project is restricted to educational and research purposes and shall not be used for independent clinical diagnosis or treatment decisions.

- **CON-04 — Data Privacy and Licensing:** All data usage shall comply with applicable privacy requirements and dataset licensing conditions.

- **CON-05 — Input Domain:** The project is limited to previously extracted numerical features and does not process raw medical images or patient medical histories.

- **CON-06 — External Validation:** Generalizability across different medical institutions and populations cannot be established without appropriate independent external validation.

#### 1.3.4 Deliverables

- **DEL-01 — Source Code:** Complete, modular, and documented Python source code.
- **DEL-02 — Data Documentation:** Dataset sources, licensing information, and feature descriptions.
- **DEL-03 — Exploratory Data Analysis:** A documented EDA notebook containing statistical analysis and visualizations.
- **DEL-04 — Experiment Documentation:** Records of model configurations, experiments, results, and engineering decisions.
- **DEL-05 — Trained Model:** The selected trained model together with its fitted preprocessing pipeline and decision threshold.
- **DEL-06 — Evaluation Reports:** Classification metrics, visualizations, and error analysis.
- **DEL-07 — Model Interpretation:** Analysis of feature contributions, model behavior, and robustness.
- **DEL-08 — Model Card:** Documentation of intended use, performance, limitations, and potential risks.
- **DEL-09 — Automated Tests:** Tests covering critical project components.
- **DEL-10 — Project Documentation:** Installation instructions, dependencies, project workflow, and usage instructions.
- **DEL-11 — Version Control:** An organized GitHub repository containing the project source code, documentation, and development history.

### 1.4 Success Criteria

- **SC-01 — Predictive Performance:** Evaluate model performance using Accuracy, Recall, Precision, Specificity, F1-Score, ROC-AUC, and PR-AUC, with priority given to malignant-class Recall while maintaining acceptable performance across complementary metrics.

- **SC-02 — Baseline Improvement:** Demonstrate meaningful improvement over an appropriate baseline according to predefined evaluation criteria.

- **SC-03 — Generalization:** Demonstrate acceptable predictive performance on an independent test set that has not been used for model development or optimization.

- **SC-04 — Stability:** Demonstrate consistent performance across cross-validation folds.

- **SC-05 — Robustness:** Evaluate model performance under reasonable and justified input perturbations.

- **SC-06 — Reproducibility:** Enable the reproduction of experiments under documented and consistent conditions.

- **SC-07 — Data Integrity:** Ensure that data splitting, preprocessing, feature engineering, and model evaluation are conducted without data leakage.

- **SC-08 — Explainability:** Provide meaningful explanations of model behavior and feature contributions.

- **SC-09 — Software Quality:** Successfully pass the automated tests covering critical project components.

- **SC-10 — Model Persistence:** Successfully restore the trained model and its fitted preprocessing pipeline and generate predictions without retraining.

- **SC-11 — Delivery Completeness:** Complete all defined project deliverables and document model limitations and potential risks.

#### Acceptance Thresholds

Numerical acceptance thresholds shall be established after data understanding and baseline evaluation, using development data only. These thresholds shall be finalized before final model optimization and independent test evaluation.

Meeting these criteria does not establish clinical validity or suitability for clinical deployment.

## 2. Problem Definition

### 2.1 Learning Paradigm

**Supervised Learning**

The project adopts a supervised learning approach, as the intended dataset contains numerical input features associated with known diagnostic labels (benign or malignant).

The model will learn the relationship between input features and their corresponding labels to predict the classification of previously unseen breast tumor samples.

### 2.2 Problem Type

**Binary Classification**

The project is formulated as a supervised binary classification problem, where each breast tumor sample belongs to one of two mutually exclusive classes:

- Benign
- Malignant

Although the input features are numerical, the target variable is categorical.

The model may provide estimated class probabilities in addition to the predicted class. Probability estimation does not change the classification nature of the problem.

### 2.3 Target Definition

**Target Variable**

The target variable represents the known diagnostic classification of each breast tumor sample.

**Target Type**

Binary categorical variable.

**Target Encoding**

| Class | Encoded Value |
|---|---:|
| Benign | 0 |
| Malignant | 1 |

**Positive Class**

Malignant (1) is designated as the positive class because detecting malignant tumors is the primary predictive priority of the project.

**Negative Class**

Benign (0) is designated as the negative class.

**Encoding Consistency**

The original dataset encoding shall be verified before applying any transformations. The adopted class mapping must remain consistent throughout training, evaluation, model persistence, and inference.


### 2.4 Inputs and Outputs

**Input Features (X)**

Numerical features extracted from breast tumor samples, potentially including radius, texture, perimeter, area, smoothness, and other relevant measurements.

The final feature set shall be determined after data understanding, exploratory data analysis, and feature engineering.

**Target Variable (y)**

The diagnostic classification of each breast tumor sample:

- 0 — Benign
- 1 — Malignant

**Excluded Features**

- Personal and sample identifiers that are not appropriate for prediction.
- The target variable.
- Features that introduce data leakage or contain information unavailable at inference time.

**Model Outputs**

- Predicted class: Benign (0) or Malignant (1).
- Estimated class probabilities for research and analysis.

**Input Consistency**

New samples must conform to the expected feature schema and undergo the same fitted preprocessing transformations used during model development.

**Data Leakage Prevention**

The target variable must remain separate from the input features throughout model training, validation, testing, and inference.


### 2.5 Evaluation Metrics

The model shall be evaluated using the following binary classification metrics, with malignant (1) designated as the positive class:

| Metric | Purpose | Priority |
|---|---|---|
| Recall (Sensitivity) | Measure the proportion of correctly identified malignant samples. | Primary |
| Specificity | Measure the proportion of correctly identified benign samples. | High |
| Precision | Measure the proportion of correct malignant predictions. | High |
| ROC-AUC | Evaluate the model's discrimination ability across decision thresholds. | High |
| PR-AUC | Evaluate the precision-recall trade-off across decision thresholds. | High |
| F1-Score | Measure the harmonic mean of precision and recall. | Supporting |
| Accuracy | Measure the overall proportion of correct predictions. | Supporting |
| Confusion Matrix | Analyze true positives, true negatives, false positives, and false negatives. | Essential |

**Evaluation Strategy**

- Prioritize malignant-class recall while maintaining acceptable specificity and precision.
- Evaluate all candidate models under consistent experimental conditions.
- Analyze both false negatives and false positives.
- Use cross-validation during model development and selection.
- Reserve the independent test set for final evaluation.
- Establish numerical acceptance thresholds using development data before final model optimization and independent testing.

**Model Selection Principle**

The final model shall not be selected solely on accuracy. Selection shall consider predictive performance, error severity, generalization, stability, interpretability, and computational efficiency.