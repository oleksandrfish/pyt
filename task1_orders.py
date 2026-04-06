import pandas as pd


data = {
    'OrderID': [1001, 1002, 1003],
    'Customer': ['Alice', 'Bob', 'Alice'],
    'Product': ['Laptop', 'Chair', 'Mouse'],
    'Category': ['Electronics', 'Furniture', 'Electronics'],
    'Quantity': [1, 2, 3],
    'Price': [1500, 180, 25],
    'OrderDate': ['2023-06-01', '2023-06-03', '2023-06-05']
}

# DataFrame
df = pd.DataFrame(data)
df['OrderDate'] = pd.to_datetime(df['OrderDate'])
df['TotalAmount'] = df['Quantity'] * df['Price']  # computed column

print('DataFrame:')
print(df)

# summary statistics
total_revenue = df['TotalAmount'].sum()
average_total = df['TotalAmount'].mean()
orders_per_customer = df['Customer'].value_counts()

print('\nTotal revenue:')
print(total_revenue)

print('\nAverage TotalAmount:')
print(average_total)

print('\nOrders per customer:')
print(orders_per_customer)

# filters and sorting
expensive_orders = df[df['TotalAmount'] > 500]
sorted_df = df.sort_values(by='OrderDate', ascending=False)
date_filtered = df[(df['OrderDate'] >= '2023-06-05') & (df['OrderDate'] <= '2023-06-10')]

print('\nOrders with TotalAmount > 500:')
print(expensive_orders)

print('\nSorted by OrderDate desc:')
print(sorted_df)

print('\nOrders from 2023-06-05 to 2023-06-10:')
print(date_filtered)

# groupby
category_summary = df.groupby('Category').agg({
    'Quantity': 'sum',
    'TotalAmount': 'sum'
})
print('\nCategory summary:')
print(category_summary)

# top customers
top_customers = df.groupby('Customer')['TotalAmount'].sum().sort_values(ascending=False).head(3)
print('\nTOP-3 customers:')
print(top_customers)
