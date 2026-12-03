import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans, MeanShift
from sklearn.metrics import adjusted_rand_score

# 1. Generate two elongated Gaussian clusters
rng = np.random.default_rng(42)
n = 1000

cluster1 = rng.normal(
    loc=[0, -2],
    scale=[4.5, 0.25],
    size=(n, 2)
)

cluster2 = rng.normal(
    loc=[0, 2],
    scale=[4.5, 0.25],
    size=(n, 2)
)

X = np.vstack([cluster1, cluster2])
y_true = np.repeat([0, 1], n)

# 2. Apply K-means
kmeans = KMeans(n_clusters=2, n_init=20, random_state=42)
kmeans.fit(X)

# 3. Apply Mean Shift
meanshift = MeanShift(bandwidth=2.5, bin_seeding=True)
meanshift.fit(X)

# 4. Visualize results
fig, axes = plt.subplots(3, 1, figsize=(12, 10))

results = [
    ("Original Data", None, None),
    ("K-means", kmeans.labels_, kmeans.cluster_centers_),
    ("Mean Shift", meanshift.labels_, meanshift.cluster_centers_)
]

for ax, (title, labels, centers) in zip(axes, results):
    ax.scatter(X[:, 0], X[:, 1], c=labels, s=10, alpha=0.6)

    if centers is not None:
        ax.scatter(
            centers[:, 0], centers[:, 1],
            c="red", marker="X", s=200,
            label="Centers"
        )
        ax.legend()

    ax.set_title(title)
    ax.set_xlim(-18, 18)
    ax.set_ylim(-5, 5)
    ax.set_aspect("equal")
    ax.grid(alpha=0.2)

plt.tight_layout()
plt.show()

# 5. Quantitative evaluation
for name, model in [("K-means", kmeans), ("Mean Shift", meanshift)]:
    print(name)
    print("Centers:", model.cluster_centers_)
    print("ARI:", adjusted_rand_score(y_true, model.labels_))