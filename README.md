<div align="center">

<img src="./assets/header.svg" alt="Machine Learning &amp; AI" width="100%"/>

![Python](https://img.shields.io/badge/Python-30363D?style=flat-square&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-30363D?style=flat-square&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-30363D?style=flat-square&logo=pandas&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--Learn-30363D?style=flat-square&logo=scikitlearn&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-30363D?style=flat-square&logo=jupyter&logoColor=white)

[**Week 1**](./Week-1/) • [**Week 2**](./Week-2/) • [**Week 3**](./Week-3/) • [**Week 4**](./Week-4/)

</div>

---

## ‍About

Hands-on implementations, experiments and projects in Artificial Intelligence, Machine Learning and Data Science. The approach is simple: **learn the concept, implement the algorithm, experiment with data, build a practical solution.**

## Learning Roadmap

```mermaid
%%{init: {"theme":"neutral"}}%%
flowchart LR
    A["Week 1<br/>Preprocessing"] --> B["Week 2<br/>Regression & Classification"]
    B --> C["Week 3<br/>Clustering & PCA"]
    C --> D["Week 4<br/>Evaluation & Optimization"]
    classDef s fill:#161b22,stroke:#8b949e,color:#f0f6fc
    class A,B,C,D s
```

## Projects

| Week | Project | Type | Code |
|:---:|---|---|:---:|
| 01 | Titanic Data Cleaning | Data preprocessing | [View](./Week-1/) |
| 02 | House Price Prediction | Regression | [View](./Week-2/) |
| 03 | Iris Flower Clustering | Clustering | [View](./Week-3/) |
| 04 | Customer Segmentation | Clustering (major project) | [View](./Week-4/) |

### 1. Titanic Survival Data Cleaning

**Problem.** Raw data usually has gaps and text values that a model cannot use directly. This project turns the Titanic passenger dataset into a clean, model-ready file.

**Approach**
1. Load and explore the dataset to find missing values and data types.
2. Handle the missing values.
3. Convert categorical columns to numbers using label and one-hot encoding.
4. Visualize the data to understand it.
5. Export the processed dataset.

**What it teaches.** A model is only as good as its input, so cleaning comes before training. Related concepts covered this week: feature scaling and train-test split.

### 2. House Price Prediction

**Problem.** Estimate the price of a house from its available features. Price is a continuous number, so this is a regression task.

**Approach**
1. Prepare the features and target.
2. Train a Linear Regression model.
3. Predict house prices.
4. Compare actual and predicted values.

**Evaluation.** Mean Squared Error (MSE) measures the average squared prediction error, where lower is better. R² shows how much of the variation in price the model explains, where closer to 1 is better.

**Also practised.** Logistic Regression, Decision Tree, Random Forest, KNN, confusion matrix, accuracy and hyperparameter tuning.

### 3. Iris Flower Clustering

**Problem.** Check whether flowers can be grouped by their measurements without giving the model the species labels.

**Approach**
1. Apply K-Means with K = 3.
2. Visualize the clusters.
3. Compare the cluster assignments with the actual Iris labels.
4. Reduce the dimensions with PCA and analyze the explained variance.

**What it teaches.** Unsupervised learning finds structure on its own. PCA makes multi-feature data easier to plot while keeping as much variation as possible.

### 4. Customer Segmentation (Major Project)

**Problem.** Businesses serve customers better when they know which groups exist. This project groups customers by annual income and spending behaviour.

**Pipeline**

```mermaid
%%{init: {"theme":"neutral"}}%%
flowchart LR
    A[Load data] --> B[EDA] --> C[Preprocess & scale] --> D[Elbow method]
    D --> E[Train K-Means] --> F[Silhouette score] --> G[Visualize] --> H[Save model]
```

**Key decisions**
- **Scaling:** K-Means is distance based, so features are scaled to stop one from dominating.
- **Number of clusters:** chosen with the Elbow method.
- **Quality check:** the Silhouette score measures how well separated the clusters are.
- **Reuse:** the trained model is saved for later use.

**Use.** Segments like these can guide targeted marketing and offers.

**Week 4 practice.** Cross-validation, GridSearchCV, SVM, and saving and loading models with Joblib for predictions on new data.

## Getting Started

1. Download or clone this repository.
2. Install the libraries: `pip install numpy pandas matplotlib seaborn scikit-learn jupyter`
3. Open a week’s folder and run its notebook or script.

## Charts

```mermaid
%%{init: {"theme":"neutral"}}%%
xychart-beta
    title "Core topics per week"
    x-axis ["Week 1", "Week 2", "Week 3", "Week 4"]
    y-axis "Topics" 0 --> 8
    bar [6, 5, 5, 5]
```

```mermaid
%%{init: {"theme":"neutral"}}%%
pie showData
    title Algorithms explored, by type
    "Supervised" : 6
    "Unsupervised" : 1
    "Dimensionality reduction" : 1
```

## 3D View

Drag to rotate. The four towers show topics covered in Weeks 1 to 4.

```stl
solid weeks
facet normal 0 0 0
outer loop
vertex 0 0 0
vertex 0 0 2
vertex 0 30 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0 0 0
vertex 0 30 2
vertex 0 30 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 90 0 0
vertex 90 30 0
vertex 90 30 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 90 0 0
vertex 90 30 2
vertex 90 0 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0 0 0
vertex 90 0 0
vertex 90 0 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0 0 0
vertex 90 0 2
vertex 0 0 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0 30 0
vertex 0 30 2
vertex 90 30 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0 30 0
vertex 90 30 2
vertex 90 30 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0 0 0
vertex 0 30 0
vertex 90 30 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0 0 0
vertex 90 30 0
vertex 90 0 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0 0 2
vertex 90 0 2
vertex 90 30 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0 0 2
vertex 90 30 2
vertex 0 30 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6 7 2
vertex 6 7 38
vertex 6 23 38
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6 7 2
vertex 6 23 38
vertex 6 23 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 20 7 2
vertex 20 23 2
vertex 20 23 38
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 20 7 2
vertex 20 23 38
vertex 20 7 38
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6 7 2
vertex 20 7 2
vertex 20 7 38
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6 7 2
vertex 20 7 38
vertex 6 7 38
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6 23 2
vertex 6 23 38
vertex 20 23 38
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6 23 2
vertex 20 23 38
vertex 20 23 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6 7 2
vertex 6 23 2
vertex 20 23 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6 7 2
vertex 20 23 2
vertex 20 7 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6 7 38
vertex 20 7 38
vertex 20 23 38
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6 7 38
vertex 20 23 38
vertex 6 23 38
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28 7 2
vertex 28 7 32
vertex 28 23 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28 7 2
vertex 28 23 32
vertex 28 23 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 7 2
vertex 42 23 2
vertex 42 23 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 7 2
vertex 42 23 32
vertex 42 7 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28 7 2
vertex 42 7 2
vertex 42 7 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28 7 2
vertex 42 7 32
vertex 28 7 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28 23 2
vertex 28 23 32
vertex 42 23 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28 23 2
vertex 42 23 32
vertex 42 23 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28 7 2
vertex 28 23 2
vertex 42 23 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28 7 2
vertex 42 23 2
vertex 42 7 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28 7 32
vertex 42 7 32
vertex 42 23 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28 7 32
vertex 42 23 32
vertex 28 23 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 50 7 2
vertex 50 7 32
vertex 50 23 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 50 7 2
vertex 50 23 32
vertex 50 23 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 64 7 2
vertex 64 23 2
vertex 64 23 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 64 7 2
vertex 64 23 32
vertex 64 7 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 50 7 2
vertex 64 7 2
vertex 64 7 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 50 7 2
vertex 64 7 32
vertex 50 7 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 50 23 2
vertex 50 23 32
vertex 64 23 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 50 23 2
vertex 64 23 32
vertex 64 23 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 50 7 2
vertex 50 23 2
vertex 64 23 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 50 7 2
vertex 64 23 2
vertex 64 7 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 50 7 32
vertex 64 7 32
vertex 64 23 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 50 7 32
vertex 64 23 32
vertex 50 23 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 72 7 2
vertex 72 7 32
vertex 72 23 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 72 7 2
vertex 72 23 32
vertex 72 23 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 86 7 2
vertex 86 23 2
vertex 86 23 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 86 7 2
vertex 86 23 32
vertex 86 7 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 72 7 2
vertex 86 7 2
vertex 86 7 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 72 7 2
vertex 86 7 32
vertex 72 7 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 72 23 2
vertex 72 23 32
vertex 86 23 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 72 23 2
vertex 86 23 32
vertex 86 23 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 72 7 2
vertex 72 23 2
vertex 86 23 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 72 7 2
vertex 86 23 2
vertex 86 7 2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 72 7 32
vertex 86 7 32
vertex 86 23 32
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 72 7 32
vertex 86 23 32
vertex 72 23 32
endloop
endfacet
endsolid weeks
```

## Tools & Technologies

| Category | Tools | Used for |
|---|---|---|
| Language | Python | All implementations |
| Data handling | NumPy, Pandas | Loading, cleaning and transforming data |
| Visualization | Matplotlib, Seaborn | Exploring data and presenting results |
| Machine Learning | Scikit-learn | Training, tuning and evaluating models |
| Model persistence | Joblib, Pickle | Saving and reloading trained models |
| Development | Jupyter, VS Code | Writing and running code |
| Version control | Git, GitHub | Tracking and sharing work |

## Skills Demonstrated

| Area | Skills |
|---|---|
| Preprocessing | Missing values, encoding, scaling, train-test split |
| Supervised learning | Regression and classification |
| Unsupervised learning | K-Means clustering, PCA |
| Evaluation | MSE, R², confusion matrix, cross-validation, Silhouette score |
| Optimization | GridSearchCV and hyperparameter tuning |

## GitHub Activity

<div align="center">


<img src="https://streak-stats.demolab.com?user=Aryaman1024&theme=github-dark-blue&hide_border=true" alt="GitHub streak"/>

</div>

## What’s Next

- **Deep Learning:** move from classical algorithms to neural networks.
- **Artificial Intelligence and Data Science:** explore new areas and techniques.
- **Practical projects:** apply each new concept to a real problem.

---

<div align="center">

**Aryaman Raj**

[GitHub Profile](https://github.com/Aryaman1024)

![Profile Views](https://komarev.com/ghpvc/?username=Aryaman1024&label=Repository%20Visitors&color=30363D&style=flat-square)

</div>
