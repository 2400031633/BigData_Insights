
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------------
# 1. Load Customer Segmentation Data
# ----------------------------------

df = pd.read_csv(
    "data/processed/customer_segments.csv"
)

print("\nCUSTOMER SEGMENT DATA:")
print(df.head())

# Create output folder
os.makedirs("reports", exist_ok=True)

sns.set_theme(style="whitegrid")

# ----------------------------------
# 2. Customer Cluster Scatter Plot
# ----------------------------------

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="Recency",
    y="Monetary",
    hue="Cluster",
    palette="Set2",
    alpha=0.7
)

plt.title("Customer Segmentation - KMeans")
plt.xlabel("Recency (Days)")
plt.ylabel("Monetary Value")
plt.tight_layout()

plt.savefig(
    "reports/customer_clusters.png",
    dpi=300
)

plt.show()
plt.close()

# ----------------------------------
# 3. Customer Distribution Chart
# ----------------------------------

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Cluster",
    hue="Cluster",
    palette="Set2",
    legend=False
)

plt.title("Number of Customers in Each Cluster")
plt.xlabel("Customer Cluster")
plt.ylabel("Number of Customers")
plt.tight_layout()

plt.savefig(
    "reports/cluster_distribution.png",
    dpi=300
)

plt.show()
plt.close()

# ----------------------------------
# 4. RFM Box Plots
# ----------------------------------

fig, axes = plt.subplots(1, 3, figsize=(16, 5))

sns.boxplot(
    data=df,
    x="Cluster",
    y="Recency",
    hue="Cluster",
    legend=False,
    ax=axes[0]
)

axes[0].set_title("Recency by Cluster")

sns.boxplot(
    data=df,
    x="Cluster",
    y="Frequency",
    hue="Cluster",
    legend=False,
    ax=axes[1]
)

axes[1].set_title("Frequency by Cluster")

sns.boxplot(
    data=df,
    x="Cluster",
    y="Monetary",
    hue="Cluster",
    legend=False,
    ax=axes[2]
)

axes[2].set_title("Monetary by Cluster")

plt.tight_layout()

plt.savefig(
    "reports/rfm_boxplots.png",
    dpi=300
)

plt.show()
plt.close()

# ----------------------------------
# 5. RFM Heatmap
# ----------------------------------

cluster_summary = df.groupby("Cluster")[
    ["Recency", "Frequency", "Monetary"]
].mean()

plt.figure(figsize=(9, 5))

sns.heatmap(
    cluster_summary,
    annot=True,
    fmt=".2f",
    cmap="YlGnBu"
)

plt.title("Average RFM Values by Customer Cluster")
plt.tight_layout()

plt.savefig(
    "reports/rfm_heatmap.png",
    dpi=300
)

plt.show()
plt.close()

# ----------------------------------
# 6. Completion Message
# ----------------------------------

print("\nALL CUSTOMER VISUALIZATIONS CREATED!")

print("\nCHECK THE REPORTS FOLDER:")
print("customer_clusters.png")
print("cluster_distribution.png")
print("rfm_boxplots.png")
print("rfm_heatmap.png")
