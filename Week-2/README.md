# Week 2 – Supervised Learning (Regression & Classification)

This folder contains the Week 2 assignment notebooks and datasets.

## Assignment coverage

### 1. House Price Prediction – Linear Regression
- Load and explore the housing dataset.
- Split data into training and testing sets.
- Train a Linear Regression model.
- Predict house prices.
- Evaluate the model using MSE, RMSE and R².
- Plot predicted versus actual values.

### 2. Titanic Survival Prediction – Classification
- Train Logistic Regression.
- Create a confusion matrix and calculate accuracy.
- Compare Decision Tree and KNN accuracy.
- Tune Decision Tree `max_depth` and compare results.

## Files
- `01_House_Price_Linear_Regression.ipynb`
- `02_Titanic_Classification_Models.ipynb`
- `housing_practice_dataset.csv`
- `titanic_practice_dataset.csv`

## Install requirements
```bash
pip install pandas numpy matplotlib seaborn scikit-learn jupyter
```

## Run
Open the notebooks in Jupyter Notebook or VS Code and run all cells from top to bottom. Keep the CSV files in the same folder as the notebooks.

## Dataset transparency
The included CSVs are deterministic synthetic practice datasets, generated for offline execution and reproducible testing. They are not the Kaggle House Prices or Titanic datasets. If the course evaluator explicitly requires Kaggle datasets, download the official datasets and replace the included CSVs, then rerun the notebooks.
