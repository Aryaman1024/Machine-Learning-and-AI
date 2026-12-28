# Week 4 – Model Evaluation & Optimization + Major ML Project

## Included work
1. **Major project:** Customer Segmentation using K-Means clustering.
2. **Practice set:** 5-fold `cross_val_score`, SVM `GridSearchCV`, Joblib model saving/loading, and prediction on unseen records.

## Dataset note
`data/mall_customers.csv` is a clearly labelled **synthetic, Mall Customers-style sample dataset** created for a reproducible demonstration. It is not the original Kaggle dataset. Replace it with the authorized Kaggle Mall Customer Segmentation dataset to reproduce results on the real source data. Keep the five column names used by the script (or update the feature/column references).

## Setup
Python 3.10+ is recommended. From this folder run:
```bash
pip install -r requirements.txt
python customer_segmentation.py
python practice_set.py
```

## Major project workflow
- Load and inspect customer records.
- Remove duplicate rows and rows missing the selected features.
- Standardize annual income and spending score.
- Compare K=2 through K=7 with silhouette score and select the best-scoring K.
- Train K-Means, assign cluster IDs, and interpret segments by average spending score.
- Export labelled CSV, two plots, and a reusable Joblib artifact containing scaler + model.

## Practice set mapping
- Q1: `cross_val_score(..., cv=5, scoring="accuracy")`
- Q2: `GridSearchCV` tunes SVM C, kernel, and gamma. Scaling is inside a Pipeline to avoid data leakage during cross-validation.
- Q3: `joblib.dump()` saves the fitted best estimator.
- Q4: `joblib.load()` reloads it and predicts three unseen test rows.

## Outputs
- `outputs/customer_segments.csv` – customer records with cluster and segment labels
- `outputs/customer_segments.png` – cluster visualization
- `outputs/silhouette_scores.png` – K selection comparison
- `models/customer_segmentation.joblib` – fitted scaler and K-Means model
- `models/best_svm_model.joblib` – tuned SVM pipeline

**Important:** This is an educational demonstration, not a production customer analytics or credit/health decision system. Cluster names are descriptive labels based on spending-score averages, not ground-truth categories.
