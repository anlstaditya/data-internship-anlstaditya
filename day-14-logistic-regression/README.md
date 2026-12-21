# Day 14: Logistic Regression (Binary Classification)

## Objective
Build, scale, train, and evaluate a Logistic Regression classifier to predict customer purchase behavior (`0` = Not Purchased, `1` = Purchased).

## Deliverable
- `Day14_Logistic_Regression.ipynb` — Google Colab notebook with feature scaling, model training, evaluation metrics, and confusion matrix heatmap.

## Key Steps Covered
1. **Data Preparation** — Created a synthetic dataset with `Age`, `Estimated_Salary`, and binary target `Purchased`.
2. **Train-Test Split** — Stratified 75/25 split using `train_test_split`.
3. **Feature Scaling** — Standardized numeric features with `StandardScaler` so both inputs are on the same scale.
4. **Model Training** — Fitted `LogisticRegression()` on scaled training data.
5. **Evaluation** — Computed Accuracy, Classification Report (Precision, Recall, F1-score), and plotted a Confusion Matrix heatmap.

## Tools & Libraries Used
- Python 3
- NumPy, Pandas, Matplotlib, Seaborn
- Scikit-Learn (`preprocessing`, `linear_model`, `model_selection`, `metrics`)
- Google Colab
