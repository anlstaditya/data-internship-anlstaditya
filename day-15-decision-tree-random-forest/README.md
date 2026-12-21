# Day 15: Decision Trees & Random Forest (Classification)

## Objective
Train, evaluate, and compare a single **Decision Tree** and an ensemble **Random Forest** classifier to predict loan approval (`0` = Rejected, `1` = Approved), and inspect feature importance.

## Deliverable
- `Day15_DecisionTree_RandomForest.ipynb` — Google Colab notebook with model training, comparison metrics, tree visualization, feature importance plot, and confusion matrix.

## Key Steps Covered
1. **Data Preparation** — Created a synthetic loan approval dataset with `Monthly_Income`, `Credit_Score`, and `Loan_Amount`.
2. **Train-Test Split** — Stratified 75/25 split using `train_test_split`.
3. **Decision Tree** — Fitted `DecisionTreeClassifier(max_depth=4)` and visualized the split rules using `plot_tree`.
4. **Random Forest** — Fitted `RandomForestClassifier(n_estimators=100, max_depth=5)` and compared accuracy and classification reports.
5. **Feature Importance & Evaluation** — Plotted feature importances and a confusion matrix heatmap for the Random Forest model.

## Tools & Libraries Used
- Python 3
- NumPy, Pandas, Matplotlib, Seaborn
- Scikit-Learn (`tree`, `ensemble`, `model_selection`, `metrics`)
- Google Colab
