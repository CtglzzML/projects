# Practise Regression 

This folder contains a collection of exercises and examples focused on learning regression techniques using Python and scikit-learn.

The goal is to practice how different regression models work, starting from the basics and building up step by step.

## What you'll find here

- **Simple Linear Regression**
- **Polynomial Regression**
- **Error comparison using SSE (Sum of Squared Errors)**
- Use of `PolynomialFeatures` for non-linear patterns
- Clean, commented code for learning and revisiting

## Folder Structure

Each script is independent. Every exercise was made as part of my learning journey.

## Tools used

- Python 3.13
- NumPy
- scikit-learn

**Note:** These are training exercises, not production-ready projects.

## Results & Conclusion

After comparing both models on the same data:

- Linear Regression SSE: 377.23  
- Polynomial Regression SSE: 68.74 ✅

## Visual Comparison

This chart shows how both models fit the data:

![Skiing Injuries Comparison](skiing_injuries_comparison.png)

As we can see, the polynomial regression (green curve) adjusts better to the shape of the data than the linear model (red line).

**Conclusion:** 
- Polynomial regression performed better in this case, likely because the data doesn't follow a straight-line pattern. The curve from the polynomial model adjusts better to the variations in injury numbers across months.
