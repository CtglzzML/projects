# Online Sales Analysis by Region, Product, and Category.

This project performs a complete data analysis pipeline on real-world e-commerce sales data. The focus is on cleaning, preparing, and analyzing online transactions to extract valuable insights about revenue, product performance, and regional trends.

---

## Dataset

The dataset comes from [Kaggle: Online Sales Dataset](https://www.kaggle.com/datasets/shreyanshverma27/online-sales-dataset-popular-marketplace-data) and includes:
- Transaction ID
- Date
- Product Name and Category
- Unit Price and Units Sold
- Total Revenue
- Region and Payment Method

---

## What the script does

- Loads the dataset and inspects the structure.
- Cleans the data: handles duplicates, formats dates, and standardizes text.
- Creates new columns such as `Year-Month` and recalculates revenue for validation.
- Performs analysis using `groupby()` to:
  - Calculate total revenue by region and month
  - Identify the top 10 best-selling products
  - Summarize total revenue by product category
- Saves the results into separate CSV files for further use or visualization.



