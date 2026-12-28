# Major Project Report: Customer Segmentation using K-Means

## 1. Abstract
Customer segmentation groups customers with similar purchasing patterns. This project applies K-Means clustering to annual income and spending score to discover groups that can help a business understand broad customer behaviours.

## 2. Problem statement
A business may treat all customers similarly even though customers differ in income and spending behaviour. The objective is to group customers into meaningful segments using an unsupervised learning algorithm.

## 3. Objectives
- Prepare and inspect customer data.
- Scale numeric features before distance-based clustering.
- Select a suitable cluster count using silhouette score.
- Visualize and interpret customer groups.
- Save the trained model for later reuse.

## 4. Dataset
The included reproducible CSV contains 200 synthetic Mall Customers-style records with CustomerID, Gender, Age, Annual Income (k$), and Spending Score (1-100). The clustering uses Annual Income and Spending Score. It is synthetic and should not be represented as the original Kaggle dataset.

## 5. Methodology
1. Load CSV with Pandas and inspect shape and missing values.
2. Remove duplicate records and rows missing selected features.
3. Apply StandardScaler so income and score contribute on comparable scales.
4. Fit K-Means for K values 2–7 and compare silhouette scores.
5. Select the K with the highest silhouette score, fit the final model, and assign cluster IDs.
6. Name groups Low, Medium, or High Spenders based on each cluster's average spending score.
7. Save the output CSV, plots, and fitted preprocessing/model objects.

## 6. Algorithm
K-Means initializes K centroids, assigns each record to its nearest centroid, recalculates centroids as the mean of assigned records, and repeats until assignments stabilize or the iteration limit is reached.

## 7. Evaluation
The silhouette score measures how well each point fits its own cluster compared with neighbouring clusters. A higher score generally indicates better-separated, more cohesive clusters. The script prints the scores for K=2 to K=7 and selects the maximum. This is an internal clustering metric, not classification accuracy.

## 8. Results and outputs
Run `python customer_segmentation.py`. The program prints the selected K and average income/spending score for each interpreted segment. It generates `outputs/customer_segments.png`, `outputs/silhouette_scores.png`, and `outputs/customer_segments.csv`. Exact numerical results are generated at runtime from the included dataset.

## 9. Conclusion
K-Means provides a simple way to explore customer groups using income and spending behaviour. The resulting segments can support exploratory marketing analysis, such as designing different engagement strategies. The groups should be validated with real business data before decisions are made.

## 10. Limitations and future scope
- The supplied data is synthetic; results are for demonstration only.
- K-Means is sensitive to scaling, initialization, and outliers.
- Future work can use the original Kaggle dataset, test other clustering methods, include additional behavioural features, and validate segment usefulness with business stakeholders.
