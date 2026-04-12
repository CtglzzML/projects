# Logistic Regression: Predicting Exam Result

This project demonstrates a basic example of binary classification using logistic regression with scikit-learn.

We train a model to predict whether a student will pass or fail based on their exam score percentage.

## Objective

Given historical data of student results (`Passed` or `Failed`) based on their percentage score, we build a logistic regression model to:
- Learn the relationship between score and outcome.
- Predict the result for new, unseen percentages.

## Dataset

**Training data:**

| Percentage | Result |
|------------|--------|
| 33         | Failed |
| 57         | Passed |
| 32         | Failed |
| 90         | Passed |
| 67         | Passed |
| 23         | Failed |
| 55         | Passed |
| 76         | Passed |
| 73         | Passed |
| 38         | Failed |
| 47         | Passed |
| 89         | Passed |

**Test data:**
[34, 94, 39, 45, 68]

## Method

- Model: `LogisticRegression` from `sklearn.linear_model`
- Solver: `liblinear` (suitable for small datasets)
- Parameter: `C=10.0` to increase trust in the training data

## Results

The model predicts whether a student is likely to pass or fail based on the test score. Predictions are made and printed clearly, and the decision curve is visualized.

## Plot

The following graph shows:
- Blue: training data points
- Red: logistic regression curve
- Green Xs: model predictions on test data

![Logistic Regression Curve](student_pass_prediction.png)
