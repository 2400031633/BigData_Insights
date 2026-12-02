
import os
import pandas as pd

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# ----------------------------------
# 1. Load RFM Dataset
# ----------------------------------

df = pd.read_csv("data/processed/customer_rfm.csv")

print("\nRFM DATASET:")
print(df.head())

# ----------------------------------
# 2. Select RFM Features
# ----------------------------------

features = ["Recency", "Frequency", "Monetary"]

X = df[features].copy()

# ----------------------------------
# 3. Handle Invalid Values
# ----------------------------------

X = X.fillna(0)

# Log transform skewed values
import numpy as np

X["Recency"] = np.log1p(X["Recency"])
X["Frequency"] = np.log1p(X["Frequency"])
X["Monetary"] = np.log1p(X["Monetary"])

# ----------------------------------
# 4. Standardize Data
# ----------------------------------

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

print("\nDATA STANDARDIZATION COMPLETED!")

# ----------------------------------
# 5. Apply K-Means Clustering
# ----------------------------------

kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

df["Cluster"] = kmeans.fit_predict(X_scaled)

print("\nK-MEANS CLUSTERING COMPLETED!")

# ----------------------------------
# 6. Evaluate Clustering
# ----------------------------------

score = silhouette_score(
    X_scaled,
    df["Cluster"]
)

print("\nSILHOUETTE SCORE:")
print(round(score, 4))

# ----------------------------------
# 7. Display Cluster Counts
# ----------------------------------

print("\nCUSTOMERS IN EACH CLUSTER:")
print(df["Cluster"].value_counts().sort_index())

# ----------------------------------
# 8. Calculate Cluster Summary
# ----------------------------------

cluster_summary = df.groupby("Cluster")[features].mean().round(2)

print("\nCLUSTER SUMMARY:")
print(cluster_summary)

# ----------------------------------
# 9. Save Results
# ----------------------------------

os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    "data/processed/customer_segments.csv",
    index=False
)

cluster_summary.to_csv(
    "data/processed/cluster_summary.csv"
)

print("\nCUSTOMER SEGMENTATION RESULTS SAVED!")

print("\nMACHINE LEARNING COMPLETED!")
