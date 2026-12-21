# Day 17: Principal Component Analysis (PCA)

## Objective
Apply Principal Component Analysis (PCA) to reduce high-dimensional numeric data into two principal components while retaining the maximum possible variance, and visualize the resulting 2D projection.

## Deliverable
- `Day17_PCA_Dimensionality_Reduction.ipynb` — Google Colab notebook with feature scaling, explained variance analysis, scree plot, 2D PCA reduction, and scatter plot visualization.

## Key Steps Covered
1. **Data Loading** — Loaded the Iris dataset (4 features, 3 classes).
2. **Feature Scaling** — Standardized features with `StandardScaler` so PCA treats all dimensions equally.
3. **Explained Variance & Scree Plot** — Computed individual and cumulative variance ratios for each principal component.
4. **Dimensionality Reduction** — Reduced the dataset from 4D to 2D using `PCA(n_components=2)`.
5. **Visualization** — Plotted `PC1` vs `PC2` color-coded by species.

## Tools & Libraries Used
- Python 3
- NumPy, Pandas, Matplotlib, Seaborn
- Scikit-Learn (`datasets`, `preprocessing`, `decomposition`)
- Google Colab
