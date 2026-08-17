# Credit Card Fraud Detection

## Project Overview

This project develops a machine learning system for detecting fraudulent credit card transactions. The system analyzes transaction-level information and classifies each transaction as either legitimate or fraudulent.

The project includes exploratory data analysis, data preprocessing, machine learning model development, hyperparameter tuning, final evaluation, and a Streamlit-based prediction application.

## Dataset

The project uses a synthetic dataset containing 10,000 credit card transactions.

- **Total Records:** 10,000
- **Target Variable:** `is_fraud`
- **Fraud Class:** 1
- **Legitimate Class:** 0
- **Data Type:** Synthetic and privacy-safe

### Features

- `amount` — Transaction amount
- `transaction_hour` — Hour of the transaction
- `merchant_category` — Merchant category
- `foreign_transaction` — Whether the transaction is international
- `location_mismatch` — Whether billing and transaction locations differ
- `device_trust_score` — Device trust score
- `velocity_last_24h` — Number of transactions in the previous 24 hours
- `cardholder_age` — Age of the cardholder

## Methodology

The project follows the following workflow:

1. Exploratory Data Analysis
2. Data Preprocessing
3. Baseline Model Training
4. Hyperparameter Tuning
5. Final Model Evaluation
6. Model Saving
7. Streamlit Application

## Models

The following classification models were evaluated:

- Logistic Regression
- Decision Tree
- Random Forest

Decision Tree and Random Forest were further optimized using hyperparameter tuning.

## Evaluation Metrics

Because fraud detection is an imbalanced classification problem, the project evaluates models using:

- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC
- PR-AUC
- Confusion Matrix

## Final Model

The tuned Decision Tree was selected as the final model based on its overall performance during model comparison and evaluation.

### Final Evaluation Results

| Metric | Score |
|---|---:|
| Accuracy | 99.95% |
| Precision | 99.33% |
| Recall | 97.35% |
| F1-Score | 98.33% |
| ROC-AUC | 98.60% |

These results were obtained using the synthetic dataset. Performance on real-world financial data may differ.

## Streamlit Application

A Streamlit application was developed to provide an interactive interface for fraud prediction.

Users can enter transaction details and receive:

- Predicted transaction class
- Fraud probability

### Run the Application

Install the required dependencies:

```bash
pip install -r requirements.txt