import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.preprocessing import LabelEncoder, PolynomialFeatures
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix

# Load the dataset
data = pd.read_csv('possum.csv')
print(data.head(5))
print(data.columns)

# Split the dataset
train, test = train_test_split(data, test_size=0.2, random_state=8)

#--------------- MODEL a ---------------

# Create training data for model a
model_a_x_train = train['hdlngth'].to_numpy().reshape(-1, 1)
model_a_b_y_train = train['totlngth']   # Both models (a and b) predict the same

# Create test data for model a
model_a_x_test = test['hdlngth'].to_numpy().reshape(-1, 1)
model_a_b_y_test = test['totlngth']

# Create the model
model_a = LinearRegression()

# Training the model
model_a.fit(model_a_x_train, model_a_b_y_train)

# Predictions
model_a_y_pred = model_a.predict(model_a_x_test)

# Calculating SSE
model_a_SSE = np.sum((model_a_b_y_test - model_a_y_pred) ** 2)
print(f'\nModel a SSE (Linear regression): {model_a_SSE}')

#--------------- MODEL b ---------------

# Create training data for model b
model_b_x_train = np.hstack((
    train["hdlngth"].to_numpy().reshape(-1, 1),
    train["taill"].to_numpy().reshape(-1, 1)))
model_b_y_train = model_a_b_y_train

# Creating test data for model b
model_b_x_test = np.hstack((
    test["hdlngth"].to_numpy().reshape(-1, 1),
    test["taill"].to_numpy().reshape(-1, 1)))
model_b_y_test = model_a_b_y_test

# Create the model b
model_b = LinearRegression()

# Training the model b
model_b.fit(model_b_x_train, model_b_y_train)

# Predict
model_b_y_pred = model_b.predict(model_b_x_test)

# Evaluate the model b
model_b_SSE = np.sum((model_b_y_test - model_b_y_pred) ** 2)
print(f'Model b SSE (Multiple regression): {model_b_SSE}')

#--------------- MODEL c ---------------

# Create training data for model C
model_c_x_train = np.hstack((
    train["hdlngth"].to_numpy().reshape(-1, 1),
    train["skullw"].to_numpy().reshape(-1, 1),
    train["totlngth"].to_numpy().reshape(-1, 1),
    train["taill"].to_numpy().reshape(-1, 1),
    train["chest"].to_numpy().reshape(-1, 1),
    train["belly"].to_numpy().reshape(-1, 1)))
    # For y_train and y_test, we need to use the Label encoder
encoder = LabelEncoder().fit(train["Pop"])
model_c_y_train = encoder.transform(train['Pop'])

# Create test data for model c
model_c_x_test = np.hstack((
    test["hdlngth"].to_numpy().reshape(-1, 1),
    test["skullw"].to_numpy().reshape(-1, 1),
    test["totlngth"].to_numpy().reshape(-1, 1),
    test["taill"].to_numpy().reshape(-1, 1),
    test["chest"].to_numpy().reshape(-1, 1),
    test["belly"].to_numpy().reshape(-1, 1)))
model_c_y_test = encoder.transform(test['Pop'])

# Create the model c
model_c = LogisticRegression()

# Train the model
model_c.fit(model_c_x_train, model_c_y_train)

# Predict using test data
model_c_y_pred = model_c.predict(model_c_x_test)

# Evaluate the model
print(f'\nModel c accuracy: {model_c.score(model_c_x_test, model_c_y_test)}')
print('\nConfusion matrix: ')
print(confusion_matrix(model_c_y_test,  model_c_y_pred))
print('\nClassification report:')
print(classification_report(model_c_y_test, model_c_y_pred))
