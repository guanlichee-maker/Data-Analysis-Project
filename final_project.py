import pandas as pd
import numpy as np

# TASK 1 - UNDERSTAND THE DATA
# Read the Excel file.
df = pd.read_excel('Topic 6.0/sales_raw.xlsx')
# Display the first 5 rows.
print(df.head(5))

print('= = = = = = = = = = = =')

# TASK 2 - CLEAN THE DATA
# A. Duplicate Data
# Check duplicated records.
print(df.duplicated())
print(df.duplicated().sum())
# Display duplicated records.
duplicated_data = df[df.duplicated(keep=False)]
print(duplicated_data)
# Remove duplicated records.
df = df.drop_duplicates()
print(df)

print('= = = = = = = = = = = =')

# B. Data Type Conversion
# Use errors='coerce' where appropriate.
# Convert Age to numeric
df['Age'] = pd.to_numeric(df['Age'], errors='coerce').astype('Int64')
# Quantity to integer
df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce').astype('Int64')
# Unit_Price to float
df['Unit_Price'] = pd.to_numeric(df['Unit_Price'], errors='coerce').astype(float)
# List_Price to float
df['List_Price'] = pd.to_numeric(df['List_Price'], errors='coerce').astype(float)
# Cost_Price to float
df['Cost_Price'] = pd.to_numeric(df['Cost_Price'], errors='coerce').astype(float)
# Discount_Pct to float
df['Discount_Pct'] = pd.to_numeric(df['Discount_Pct'], errors='coerce').astype(float)
# Order_Date to datetime
df['Order_Date'] = pd.to_datetime(df['Order_Date'], errors='coerce')

print(df.info())

print('= = = = = = = = = = = =')

# C. Missing Values
# Fill missing Age using the mean Age.
mean_age = round(np.mean(df['Age']), 0)
print(mean_age)
df.fillna({'Age': mean_age}, inplace=True)
# Fill missing Membership with "Regular".
df['Membership'] = df['Membership'].fillna('Regular')
# Fill missing Discount_Pct with 0.
df['Discount_Pct'] = df['Discount_Pct'].fillna(0.0)
# Drop records with missing:
# - Order_Date
# - Quantity
# - Customer_Name
# - Product_Name
df.dropna(subset=['Order_Date', 'Quantity', 'Customer_Name', 'Product_Name'], inplace=True)

print(df)

print('= = = = = = = = = = = =')

# D. Data Filtering
# Keep only records where Quantity is greater than 0.
df = df[df['Quantity'] > 0]
print(df)

# E. Sort and Reset Index
# Sort the cleaned data by Order_Date.
df.sort_values(by='Order_Date', inplace=True)
# Reset the index number.
df.reset_index(drop=True, inplace=True)
print(df)

# TASK 3 - CREATE NEW COLUMNS
# Create: Gross_Amount = Quantity × Unit_Price
df['Gross_Amount'] = (df['Quantity'] * df['Unit_Price']).round(2)
# Revenue = Gross_Amount × (1 - Discount_Pct)
df['Revenue'] = (df['Gross_Amount'] * (1 - df['Discount_Pct'])).round(2)
# Cost = Quantity × Cost_Price
df['Cost'] = (df['Quantity'] * df['Cost_Price']).round(2)
# Profit = Revenue - Cost
df['Profit'] = (df['Revenue'] - df['Cost']).round(2)
# Order_Month = Month from Order_Date
df['Order_Month'] = df['Order_Date'].dt.strftime('%Y-%m')

print(df[[
    'Quantity',
    'Unit_Price',
    'Discount_Pct',
    'Gross_Amount',
    'Revenue',
    'Cost',
    'Profit',
    'Order_Month'
]])

# TASK 4 - EXPORT CLEANED DATA
df.to_excel('Topic 6.0/sales_cleaned.xlsx', index=False)