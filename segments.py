from pathlib import Path

import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler


def analyze():
    data = pd.read_csv(Path(__file__).with_name("Mall_Customers.csv"),
                       dtype={"CustomerID": str})
    data = data.rename(columns={"Annual Income (k$)": "Income", "Spending Score (1-100)": "Score"})
    features = ["Income", "Score"]
    data = data.dropna(subset=features).copy()
    x = StandardScaler().fit_transform(data[features])
    models = {}
    rows = []
    for k in range(1, 11):
        model = KMeans(n_clusters=k, n_init=10, random_state=42).fit(x)
        score = silhouette_score(x, model.labels_) if k > 1 else None
        rows.append((k, model.inertia_, score))
        if k == 1:
            continue
        df = data.assign(Group=model.labels_)
        stats = df.groupby("Group").agg(Customers=("Score", "size"),
                                         Income=("Income", "mean"), Score=("Score", "mean"))
        stats = stats.sort_values(["Income", "Score"])
        names = dict(zip(stats.index, list("ABCDEFGHI") + ["J"]))
        df["Group"] = df.Group.map(names)
        models[k] = (df, stats.rename(index=names))
    return models, pd.DataFrame(rows, columns=["K", "Inertia", "Silhouette"]).set_index("K")
