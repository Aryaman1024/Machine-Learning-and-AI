<div align="center">

<img src="./assets/header.svg" alt="Machine Learning &amp; AI" width="100%"/>

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=22&duration=3000&pause=800&color=58A6FF&center=true&vCenter=true&width=650&lines=Exploring+Artificial+Intelligence;Building+Machine+Learning+Projects;Turning+Data+into+Insights;Learning+by+Building+%26+Experimenting)](#-learning-roadmap)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)

[**Week 1**](./Week-1/) • [**Week 2**](./Week-2/) • [**Week 3**](./Week-3/) • [**Week 4**](./Week-4/)

</div>

---

## 👨‍💻 About

Hands-on implementations, experiments and projects in Artificial Intelligence, Machine Learning and Data Science. The approach is simple: **learn the concept, implement the algorithm, experiment with data, build a practical solution.**

## 🧭 Learning Roadmap

```mermaid
flowchart LR
    A["Week 1<br/>Preprocessing"] --> B["Week 2<br/>Regression & Classification"]
    B --> C["Week 3<br/>Clustering & PCA"]
    C --> D["Week 4<br/>Evaluation & Optimization"]
    classDef s fill:#1f6feb,stroke:#79c0ff,color:#fff
    class A,B,C,D s
```

## 🚀 Projects

| Week | Project | Highlights | Code |
|:---:|---|---|:---:|
| 01 | **Titanic Data Cleaning** | Missing values, encoding, visualization, export | [📁](./Week-1/) |
| 02 | **House Price Prediction** | Linear Regression, MSE, R², actual vs predicted | [📁](./Week-2/) |
| 03 | **Iris Flower Clustering** | K-Means (K=3), PCA, explained variance | [📁](./Week-3/) |
| 04 | ⭐ **Customer Segmentation** | Elbow method, K-Means, Silhouette score | [📁](./Week-4/) |

<details>
<summary><b>📘 Week 1: ML Fundamentals & Data Preprocessing</b></summary>

- Introduction to ML; supervised, unsupervised and reinforcement learning
- Data cleaning and handling missing values
- Label and one-hot encoding
- Feature scaling and train-test split

</details>

<details>
<summary><b>📗 Week 2: Regression & Classification</b></summary>

- Linear and Logistic Regression
- Decision Tree, Random Forest, KNN
- Practice: confusion matrix, accuracy, hyperparameter tuning

</details>

<details>
<summary><b>📙 Week 3: Unsupervised Learning & PCA</b></summary>

- K-Means clustering and the Elbow method
- Principal Component Analysis and feature scaling
- Model persistence with Joblib and Pickle
- Cluster assignments compared with actual Iris labels

</details>

<details>
<summary><b>📕 Week 4: Model Evaluation & Optimization</b></summary>

- Cross-validation and GridSearchCV
- Support Vector Machine (SVM)
- Saving, loading and predicting on new data

</details>

## ⭐ Featured: Customer Segmentation

**Objective:** identify meaningful customer groups from annual income and spending behaviour.

```mermaid
flowchart LR
    A[Load data] --> B[EDA] --> C[Preprocess & scale] --> D[Elbow method]
    D --> E[Train K-Means] --> F[Silhouette score] --> G[Visualize] --> H[Save model]
```

## 📈 Charts

```mermaid
xychart-beta
    title "Core topics per week"
    x-axis ["Week 1", "Week 2", "Week 3", "Week 4"]
    y-axis "Topics" 0 --> 8
    bar [6, 5, 5, 5]
```

```mermaid
pie showData
    title Algorithms explored, by type
    "Supervised" : 6
    "Unsupervised" : 1
    "Dimensionality reduction" : 1
```

## 🧊 3D View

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

## 🛠️ Tools

<div align="center">

![Tools](https://skillicons.dev/icons?i=python,sklearn,vscode,git,github&theme=dark)

</div>

## 📊 GitHub Activity

<div align="center">

<img height="165" src="https://github-readme-stats.vercel.app/api?username=Aryaman1024&show_icons=true&theme=tokyonight&hide_border=true" alt="GitHub stats"/>
<img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Aryaman1024&layout=compact&theme=tokyonight&hide_border=true" alt="Top languages"/>

<img src="https://streak-stats.demolab.com?user=Aryaman1024&theme=tokyonight&hide_border=true" alt="GitHub streak"/>

</div>

## 🌱 What’s Next

Deeper work in AI, Machine Learning, Deep Learning and Data Science through more practical projects.

---

<div align="center">

### ✨ Explore • Learn • Build • Innovate

![Profile Views](https://komarev.com/ghpvc/?username=Aryaman1024&label=Repository%20Visitors&color=blueviolet&style=flat-square)

</div>
