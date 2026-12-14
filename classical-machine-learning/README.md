# Classical Machine Learning

An experimental notebook covering from-scratch and library-based classification, data preparation, feature engineering and model evaluation.

| Experiment | Methods |
|---|---|
| Message classification / spam filtering | Custom decision tree, Gaussian Naive Bayes, random forest |
| Wellness-state classification | Custom softmax regression, scikit-learn logistic regression |
| Expedition safety classification | Decision tree, feature engineering |
| Music preference classification | K-nearest neighbors, scaling and neighbor-count experiments |

[Original notebook](CA4.ipynb)

## Selected Archived Results

| Experiment | Reported accuracy |
|---|---:|
| Custom softmax regression | 82% |
| scikit-learn logistic regression comparison | 81% |
| Expedition safety baseline / engineered features | 85.33% / 86.50% |
| KNN (k = 5) | 71.50% |

Values are read from saved notebook output, not independently replicated. They are task-specific and are not directly comparable across datasets.

## Reproduction

Use Jupyter with pandas, NumPy, scikit-learn and Matplotlib. The notebook expects `daneshchat_logs.csv`, `student_burnout.csv`, `student_music_taste.csv` and `trekking_expedition.csv` in its working directory. The CSV datasets are not included in this public package because provenance, privacy and redistribution terms were not verified. Supply authorized copies locally. Archived aggregate outputs are retained; raw data previews were removed; code cells are unchanged.
