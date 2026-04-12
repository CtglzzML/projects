import pandas as pd

# Load the CSV into a DataFrame
df = pd.read_csv('/Users/carlostorres/Desktop/Online_Sales_Data.csv')

# Visualize the Dataset
print(df.head())
print(df.columns)

# Convert real dates into DateTime format
df['Date'] = pd.to_datetime(df['Date'])

# Dealing null values
print(df.isnull().sum()) # There is not null values

# Dealing with duplicates
df.drop_duplicates(inplace=True)

# Add a Year-Month column
df['Year-Month'] = df['Date'].to_period('M')

# Verify that Total Revenue is correct
df['Checking Total Revenue'] = df['Units Sold'] * df['Unit Price']

# Analysis
    # Total revenue by region and month
revenue_region_month = df.groupby(['Region', 'Year-Month'])['Total Revenue'].sum().sort_values(ascending=False)

    # Most selled products by units
productos_top = df.groupby('Product Name')['Units Sold'].sum().sort_values(ascending=False).head(10)

    # Category with most revenues
revenue_category = df.groupby('Product Category')['Total Revenue'].sum().sort_values(ascending=False)

# Saving analysis into a CSV files
revenue_region_month.to_csv('revenue_region_month.csv')
productos_top.to_csv('productos_top.csv')
revenue_category.to_csv('revenue_category.csv')
