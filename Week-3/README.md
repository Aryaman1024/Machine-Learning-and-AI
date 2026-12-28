# Week 3 – Unsupervised Learning & Model Evaluation

This folder contains the Iris Flower Clustering assignment and mini-project.

## Topics covered
- K-Means clustering with k=3
- Cluster centers and cluster visualization
- Comparison of clusters with true Iris species
- PCA dimensionality reduction to 2D
- Explained variance ratio
- Saving and loading a model with joblib and pickle

## Files
- `01_Iris_Flower_Clustering_Project.ipynb` – complete assignment and mini-project
- `iris_dataset.csv` – Iris dataset
- `requirements.txt` – required Python libraries

## Run locally
Keep the notebook and CSV in the same folder. Install dependencies:

```bash
pip install pandas numpy matplotlib scikit-learn joblib jupyter
```

Open the notebook in Jupyter and select **Kernel → Restart & Run All**.

## Notes
K-Means cluster numbers are arbitrary labels and do not inherently match the true species numbers. The comparison uses a cross-tabulation and Adjusted Rand Index, which accounts for arbitrary cluster numbering. StandardScaler is applied before K-Means and PCA because the input features have different scales.
