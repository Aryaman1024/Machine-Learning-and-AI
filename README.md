# Machine Learning & AI

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-2563EB?style=for-the-badge)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Status](https://img.shields.io/badge/Repository-Active-238636?style=for-the-badge)

> **Explore • Learn • Build • Improve**
>
> A practical collection of Python implementations, machine learning experiments, coding practice, and projects in Artificial Intelligence and Data Science.

---

## About

Welcome to my **Machine Learning & AI** repository.

This is where I document concepts by implementing them, experiment with datasets, practise machine learning workflows, and build projects that help turn data into useful insights.

The repository is organised week by week so that the learning path and practical work are easy to explore.

## Quick Navigation

| Section | Main focus | Open folder |
|---|---|---|
| **Week 1** | ML fundamentals and data preprocessing | [Explore Week 1](./Week-1/) |
| **Week 2** | Regression and classification | [Explore Week 2](./Week-2/) |
| **Week 3** | Unsupervised learning and PCA | [Explore Week 3](./Week-3/) |
| **Week 4** | Model evaluation and optimisation | [Explore Week 4](./Week-4/) |

## Learning Roadmap

```mermaid
flowchart LR
    A["Week 1<br/>ML Fundamentals<br/>Data Preprocessing"] --> B["Week 2<br/>Regression<br/>Classification"]
    B --> C["Week 3<br/>Clustering<br/>PCA"]
    C --> D["Week 4<br/>Evaluation<br/>Optimisation"]

    classDef week fill:#172554,stroke:#60a5fa,color:#ffffff,stroke-width:1.5px
    class A,B,C,D week
```

## Projects & Practical Work

### Week 1 — ML Fundamentals & Data Preprocessing

**Focus:** Understanding core machine learning ideas and preparing raw data for analysis.

**Topics**
- Introduction to Machine Learning.
- Supervised, unsupervised, and reinforcement learning.
- Data exploration and cleaning with Pandas.
- Handling missing values.
- Label encoding and one-hot encoding.
- Feature scaling and train-test splitting.

**Mini project: Titanic Survival — Data Cleaning**
- Inspecting and cleaning the dataset.
- Handling missing values.
- Encoding categorical features.
- Exploring and visualising data.
- Exporting the processed dataset.

[**Open Week 1 →**](./Week-1/)

### Week 2 — Regression & Classification

**Focus:** Building predictive models with supervised learning.

**Algorithms**
- Linear Regression.
- Logistic Regression.
- Decision Tree.
- Random Forest.
- K-Nearest Neighbours (KNN).

**Mini project: House Price Prediction**
- Preparing features for model training.
- Training a Linear Regression model.
- Predicting house prices.
- Evaluating results using Mean Squared Error (MSE) and R².
- Comparing actual and predicted values.

**Additional practice:** Classification, confusion matrix, accuracy evaluation, and hyperparameter tuning.

[**Open Week 2 →**](./Week-2/)

### Week 3 — Unsupervised Learning & Dimensionality Reduction

**Focus:** Finding patterns in unlabelled data and representing data with fewer dimensions.

**Topics**
- K-Means clustering.
- Principal Component Analysis (PCA).
- Elbow method.
- Feature scaling.
- Saving and loading models with Joblib and Pickle.

**Mini project: Iris Flower Clustering**
- Applying K-Means with three clusters.
- Visualising cluster assignments.
- Comparing clusters with the known Iris labels.
- Applying PCA to project the data into two dimensions.
- Reviewing explained variance.

[**Open Week 3 →**](./Week-3/)

### Week 4 — Model Evaluation & Optimisation

**Focus:** Evaluating models, tuning parameters, and creating a complete machine learning workflow.

**Topics**
- Cross-validation.
- GridSearchCV.
- Support Vector Machine (SVM).
- Saving and loading models with Joblib.
- Predicting on new data.

**Major project: Customer Segmentation using K-Means**

**Objective:** Group customers based on annual income and spending score.

**Workflow**
```mermaid
flowchart TD
    A["Load customer dataset"] --> B["Explore the data"]
    B --> C["Prepare and scale features"]
    C --> D["Select cluster count<br/>Elbow method"]
    D --> E["Train K-Means"]
    E --> F["Evaluate clusters<br/>Silhouette score"]
    F --> G["Visualise customer segments"]
    G --> H["Save trained model"]
```

**Practice work:** Cross-validation, SVM hyperparameter tuning with GridSearchCV, model persistence, and predictions on new data.

[**Open Week 4 →**](./Week-4/)

---

## Technology Stack

| Area | Tools and technologies |
|---|---|
| Programming | Python |
| Data handling | NumPy, Pandas |
| Visualisation | Matplotlib, Seaborn |
| Machine learning | Scikit-learn |
| Model evaluation | MSE, R², cross-validation, silhouette score |
| Model tuning | GridSearchCV |
| Model persistence | Joblib, Pickle |
| Development | Jupyter Notebook, VS Code |
| Version control | Git, GitHub |

### Tool badges

![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0?style=flat-square)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white)

---

## Skills in Practice

- Python programming for data and machine learning.
- Data cleaning, preprocessing, and feature preparation.
- Exploratory Data Analysis (EDA).
- Regression and classification.
- Clustering and dimensionality reduction.
- Model evaluation and hyperparameter optimisation.
- Visualising results and communicating findings.
- Organising code and documenting projects.

## Repository Structure

```text
Machine-Learning-and-AI/
├── Week-1/
├── Week-2/
├── Week-3/
├── Week-4/
└── README.md
```

Each weekly folder contains its corresponding exercises, practice work, and project files.

## What I'm Working Towards

I want to strengthen my foundations in Artificial Intelligence, Machine Learning, and Data Science by consistently practising, understanding the reasoning behind algorithms, and building useful projects.

---

### Thanks for visiting!

**Keep learning. Keep building.**
