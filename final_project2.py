import pandas as pd
import numpy as np

# TASK 5 - BUSINESS ANALYSIS
# For business analysis, use only: Status == "Completed" dataset to answer:
df = pd.read_excel('Topic 6.0/sales_cleaned.xlsx')
print(df)

completed_df = df[df['Status'] == 'Completed']
print(completed_df)

# Q1. What are the total completed orders, total revenue, and total profit?
print(completed_df[['Order_ID']].count())
print(completed_df[['Revenue', 'Profit']].sum())
print('-----')

# Q2. Which state generates the highest revenue?
print(completed_df.groupby('State')['Revenue'].sum().sort_values(ascending=False).head(1))
print('-----')

# Q3. Which category generates the highest profit?
print(completed_df.groupby('Category')['Profit'].sum().sort_values(ascending=False).head(1))
print('-----')

# Q4. What are the Top 5 products by revenue?
print(completed_df.groupby('Product_Name')['Revenue'].sum().sort_values(ascending=False).head(5))
print('-----')

# Q5. Which membership type has the highest revenue per customer?
print(completed_df.groupby('Membership')['Revenue'].sum().sort_values(ascending=False).head(1))
print('-----')

# Q6. Which month has the highest revenue?
print(completed_df.groupby('Order_Month')['Revenue'].sum().sort_values(ascending=False).head(1))
print('-----')

# Q7. Which sales channel generates the highest revenue?
print(completed_df.groupby('Sales_Channel')['Revenue'].sum().sort_values(ascending=False).head(1))


# TASK 6 - VISUALIZATION
# Create at least 3 charts:

import seaborn as sns
import matplotlib.pyplot as plt

# 1. Revenue by State
sns.barplot(data=completed_df, x='State', y='Revenue')
plt.show()

# 2. Profit by Category
sns.barplot(data=completed_df, x='Category', y='Profit')
plt.show()

# 3. Monthly Revenue Trend
sns.lineplot(data=completed_df, x='Order_Month', y='Revenue')
plt.show()

