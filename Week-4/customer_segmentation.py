"""Customer segmentation using K-Means. Run: python customer_segmentation.py"""
from pathlib import Path
import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

BASE = Path(__file__).resolve().parent
DATA = BASE / "data" / "mall_customers.csv"
OUT = BASE / "outputs"
MODELS = BASE / "models"
OUT.mkdir(exist_ok=True)
MODELS.mkdir(exist_ok=True)
FEATURES = ["Annual Income (k$)", "Spending Score (1-100)"]

def main():
    df = pd.read_csv(DATA)
    print("Dataset shape:", df.shape)
    print("Missing values:\n", df.isnull().sum())
    # Basic cleaning: remove duplicates and rows missing required feature values.
    df = df.drop_duplicates().dropna(subset=FEATURES).copy()
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(df[FEATURES])

    # Compare candidate cluster counts using silhouette score.
    scores = {}
    for k in range(2, 8):
        candidate = KMeans(n_clusters=k, random_state=42, n_init=10)
        labels = candidate.fit_predict(X_scaled)
        scores[k] = silhouette_score(X_scaled, labels)
    best_k = max(scores, key=scores.get)
    print("Silhouette scores:", {k: round(v, 3) for k, v in scores.items()})
    print("Selected number of clusters:", best_k)

    model = KMeans(n_clusters=best_k, random_state=42, n_init=10)
    df["Cluster"] = model.fit_predict(X_scaled)
    # Interpret each group from its average spending score.
    means = df.groupby("Cluster")["Spending Score (1-100)"].mean()
    ordered = means.sort_values().index.tolist()
    names = {cluster: ("Low Spenders" if rank == 0 else "High Spenders" if rank == len(ordered)-1 else "Medium Spenders")
             for rank, cluster in enumerate(ordered)}
    df["Segment"] = df["Cluster"].map(names)
    df.to_csv(OUT / "customer_segments.csv", index=False)

    # Save fitted preprocessing and clustering objects together.
    joblib.dump({"scaler": scaler, "model": model, "features": FEATURES, "segment_names": names}, MODELS / "customer_segmentation.joblib")

    # Cluster scatter plot in original feature units.
    plt.figure(figsize=(9, 6))
    for cluster in sorted(df["Cluster"].unique()):
        part = df[df["Cluster"] == cluster]
        plt.scatter(part[FEATURES[0]], part[FEATURES[1]], label=names[cluster], alpha=0.75)
    centers = scaler.inverse_transform(model.cluster_centers_)
    plt.scatter(centers[:, 0], centers[:, 1], marker="X", s=220, edgecolor="black", label="Centroids")
    plt.title("Customer Segments: Annual Income vs Spending Score")
    plt.xlabel("Annual Income (k$)"); plt.ylabel("Spending Score (1-100)")
    plt.legend(); plt.grid(alpha=0.2); plt.tight_layout()
    plt.savefig(OUT / "customer_segments.png", dpi=160); plt.close()

    plt.figure(figsize=(7, 4))
    plt.plot(list(scores.keys()), list(scores.values()), marker="o")
    plt.title("Silhouette Score for Different K Values")
    plt.xlabel("Number of clusters (K)"); plt.ylabel("Silhouette score")
    plt.xticks(list(scores.keys())); plt.grid(alpha=0.3); plt.tight_layout()
    plt.savefig(OUT / "silhouette_scores.png", dpi=160); plt.close()

    print("\nSegment summary:")
    print(df.groupby("Segment")[FEATURES].mean().round(2).to_string())
    print("\nSaved outputs/customer_segments.csv and plots; model saved in models/.")

if __name__ == "__main__":
    main()
