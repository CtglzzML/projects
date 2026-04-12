# =================================================
# ACTIVITY: Compare Linear vs Polynomial Regression
# =================================================
  
# Goal: Train both a linear and a polynomial regression model.
# Then compare their SSE to determine which model fits the data better.

import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

# Input data: month number (1 to 12)
X = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]).reshape(-1, 1)

# Output data: number of skiing injuries
y = np.array([20, 18, 12, 7, 6, 6, 12, 15, 16, 18, 24, 25])

# ============================
# LINEAR REGRESSION MODEL
# ============================

model_lin = LinearRegression()
model_lin.fit(X, y)
y_lin_predict = model_lin.predict(X)

# ============================
# POLYNOMIAL REGRESSION MODEL
# ============================

transformer = PolynomialFeatures(degree=2, include_bias=False)
X_trans = transformer.fit_transform(X)

model_poly = LinearRegression()
model_poly.fit(X_trans, y)
y_poly_predict = model_poly.predict(X_trans)

# ============================
# ERROR COMPARISON
# ============================

SSE_linear = np.sum((y - y_lin_predict) ** 2)
SSE_poly = np.sum((y - y_poly_predict) ** 2)

print(f'Linear SSE: {SSE_linear}')
print(f'Polynomial SSE: {SSE_poly}')

if SSE_linear < SSE_poly:
    print('Linear regression is the better model.')
else:
    print('Polynomial regression is the better model.')
