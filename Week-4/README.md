# Week 4 – Machine Learning Pipeline

## Overview
This repository contains the Week 4 Machine Learning assignment, covering a complete Machine Learning pipeline and practical exercises using Python and Scikit-learn.

## Major Project: Customer Segmentation Using K-Means Clustering

### Objective
To group customers into different segments based on their Annual Income and Spending Score using the K-Means Clustering algorithm.

### Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib

### Project Workflow
1. Data Collection and Loading
2. Exploratory Data Analysis (EDA)
3. Data Preprocessing
4. Feature Selection and Scaling
5. Finding Optimal Clusters using Elbow Method
6. Model Training using K-Means
7. Model Evaluation using Silhouette Score
8. Customer Segmentation Visualization
9. Saving the Trained Model

## Practice Set

The following machine learning exercises are included:

1. Implementing Cross-Validation.
2. Hyperparameter Tuning using GridSearchCV with SVM.
3. Saving and Loading Machine Learning Models using Joblib.
4. Making Predictions on New Data using a Saved Model.

## Project Structure

```text
Week-4/
│
├── customer_segmentation.py
├── practice_set.py
├── mall_customers.csv
├── requirements.txt
├── REPORT.md
├── PRESENTATION_OUTLINE.md
├── README.md
│
├── models/
├── outputs/
└── RUN_LOG.txt
```

## Installation

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

## How to Run

Run the Major Project:

```bash
python customer_segmentation.py
```

Run the Practice Set:

```bash
python practice_set.py
```

## Results

- Customer segmentation performed using K-Means Clustering.
- Optimal cluster selection using the Elbow Method.
- Model evaluated using Silhouette Score.
- SVM model optimized using GridSearchCV.
- Cross-validation performed to evaluate model performance.
- Model saved and loaded using Joblib.
- Predictions generated on new data.

## Conclusion

This assignment provided practical experience in building a complete Machine Learning pipeline, performing clustering, evaluating models, tuning hyperparameters, and deploying saved models for predictions.

**Status:** Completed – Week 4 Machine Learning Assignment.
