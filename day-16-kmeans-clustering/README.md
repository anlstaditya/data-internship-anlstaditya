# Day 16: K-Means Clustering (Unsupervised Learning)

## Objective
Segment customers into distinct groups based on annual income and spending score using K-Means clustering, determine the optimal number of clusters with the Elbow Method, and evaluate cluster quality using Silhouette Score.

## Deliverable
- `Day16_KMeans_Clustering.ipynb` — Google Colab notebook with scaling, Elbow Method plot, K-Means modeling, cluster summary, and scatter plot with centroids.

## Key Steps Covered
1. **Data Preparation** — Generated a synthetic customer dataset with `Annual_Income` and `Spending_Score`.
2. **Feature Scaling** — Standardized features using `StandardScaler` so distance calculations are balanced.
3. **Elbow Method** — Plotted inertia (WCSS) for $K = 1$ to $8$ to identify the optimal cluster count.
4. **K-Means Clustering** — Fitted `KMeans(n_clusters=3)` and computed the Silhouette Score.
5. **Visualization** — Plotted color-coded customer segments with red centroid markers.

## Tools & Libraries Used
- Python 3
- NumPy, Pandas, Matplotlib, Seaborn
- Scikit-Learn (`preprocessing`, `cluster`, `metrics`)
- Google Colab
