# Possum Regression Analysis

This project explores **linear**, **multiple**, and **logistic regression** models using the *Possum* dataset (Lindmayer et al. 1995). The task focuses on predicting total body length and classifying possums based on physical characteristics.

## Dataset

The dataset includes biological measurements of possums such as:

- Head length (`hdlngth`)
- Skull width (`skullw`)
- Tail length (`taill`)
- Chest and belly circumference (`chest`, `belly`)
- Population (`Pop`) – the target variable for classification

Source: [Kaggle - Possum Regression Dataset](https://www.kaggle.com/datasets/abrambeyer/openintro-possum)

## Objectives

1. **Linear Regression (Model A)**  
   Predict total body length (`totlngth`) using only head length (`hdlngth`).

2. **Multiple Linear Regression (Model B)**  
   Predict total body length using both head length and tail length.

3. **Logistic Regression (Model C)**  
   Classify the possum's population origin (`Pop`) as `Victoria` or `Other` using multiple features.

## Structure

- Data is split into **training (80%)** and **test (20%)** sets using `train_test_split`.
- SSE (Sum of Squared Errors) is calculated for both regression models to evaluate prediction performance.
- Logistic regression model is evaluated using:
  - Accuracy
  - Confusion matrix
  - Classification report

## Results

- **Model A (Linear Regression)**  
  SSE: 161.26

- **Model B (Multiple Regression)**  
  SSE: 192.58

- **Model C (Logistic Regression)**  
  Accuracy: 85.71%  
  Confusion Matrix:  
  ```
  [[ 8  0]
   [ 3 10]]
  ```
  The logistic model shows strong performance but slightly underpredicts class 1.

## Conclusion

- **Model A** (simple linear regression) outperformed Model B in this case, likely due to overfitting or noise introduced by the additional variable.
- **Model C** provided a reliable classification accuracy, showing that physical characteristics can reasonably predict possum origin.


