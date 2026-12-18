from kneed import KneeLocator
from sklearn.cluster import KMeans


def get_optimum_k(df):
    wcss = []
    k_values = range(1, 11)
    for k in k_values:
        model = KMeans(n_clusters=k)
        model.fit(df)
        wcss.append(model.inertia_)

    knee_locator = KneeLocator(k_values, wcss, curve="convex", direction="decreasing")
    return knee_locator.elbow
    