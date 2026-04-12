import numpy as np
from sklearn.linear_model import LogisticRegression

# Data
X = np.array([33, 57, 32, 90, 67, 23, 55, 76, 73, 38, 47, 89]).reshape(-1, 1)
y = np.array([0, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1])    # 0 means Failed, 1 means Passed
X_test = np.array([34, 94, 39, 45, 68]).reshape(-1, 1)

# Create the Logistic Regression object
model = LogisticRegression(solver='liblinear', random_state=0, C=10.0)

# Train the model
model.fit(X, y)

# Predict
y_test_pred = model.predict(X_test)

# Print results
for score, pred in zip(X_test, y_test_pred):
    print(f"{score[0]:>3}% → {'Passed' if pred == 1 else 'Failed'}")
