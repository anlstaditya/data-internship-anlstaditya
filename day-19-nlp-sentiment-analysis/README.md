# Day 19: NLP & Sentiment Analysis

## Objective
Build a text classification pipeline using TF-IDF vectorization and Multinomial Naive Bayes to classify customer reviews as `Positive` or `Negative`.

## Deliverable
- `Day19_NLP_Sentiment_Analysis.ipynb` — Google Colab notebook with text vectorization, model training, evaluation, new-review predictions, and a confusion matrix heatmap.

## Key Steps Covered
1. **Text Dataset** — Prepared labeled customer product reviews (`Positive` / `Negative`).
2. **TF-IDF Vectorization** — Converted raw text into numerical features while removing English stop words.
3. **Model Training** — Trained a `MultinomialNB` classifier on the vectorized training set.
4. **Evaluation & Inference** — Evaluated accuracy, classification report, confusion matrix, and tested predictions on unseen reviews.

## Tools & Libraries Used
- Python 3
- Pandas, Matplotlib, Seaborn
- Scikit-Learn (`feature_extraction.text`, `naive_bayes`, `model_selection`, `metrics`)
- Google Colab
