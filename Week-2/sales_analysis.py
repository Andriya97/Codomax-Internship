import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


df = pd.read_csv("dataset/Sales.csv")
print(df.head())

print("Dataset Shape:", df.shape)
df.info()
print("\nMissing Values:")
print(df.isnull().sum())
print("\nStatistical Summary:")
print(df.describe())

df.dropna(how='all', inplace=True)
df = df[df['Order ID'] != 'Order ID']
df.dropna(inplace=True)
df['Quantity Ordered'] = pd.to_numeric(df['Quantity Ordered'])
df['Price Each'] = pd.to_numeric(df['Price Each'])

df['Order Date'] = pd.to_datetime(df['Order Date'], format='%m/%d/%y %H:%M')
print("\nCleaned Dataset Information:")
print(df.info())

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nFirst Five Cleaned Records:")
print(df.head())


df['Sales'] = df['Quantity Ordered'] * df['Price Each']

df['Month'] = df['Order Date'].dt.month
df['City'] = df['Purchase Address'].apply(
    lambda address: address.split(',')[1].strip()
)
print("\nUpdated Dataset:")
print(df[['Product', 'Quantity Ordered', 'Price Each', 'Sales', 'Month', 'City']].head())

monthly_sales = df.groupby('Month')['Sales'].sum()

print("\nMonthly Sales:")
print(monthly_sales)

best_month = monthly_sales.idxmax()
highest_sales = monthly_sales.max()

print("\nHighest Sales Month:", best_month)
print("Highest Revenue:", highest_sales)

lowest_month = monthly_sales.idxmin()
lowest_sales = monthly_sales.min()

print("\nLowest Sales Month:", lowest_month)
print("Lowest Revenue:", lowest_sales)

plt.figure(figsize=(10, 5))

monthly_sales.plot(kind='bar')

plt.title('Monthly Sales Analysis - 2019')
plt.xlabel('Month')
plt.ylabel('Total Revenue ($)')
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig('visualization/monthly_sales.png')
plt.show()

product_sales = df.groupby('Product')['Sales'].sum()

product_sales = product_sales.sort_values(ascending=False)

print("\nTop 10 Products by Revenue:")
print(product_sales.head(10))

product_quantity = df.groupby('Product')['Quantity Ordered'].sum()

product_quantity = product_quantity.sort_values(ascending=False)

print("\nTop 10 Products by Quantity Sold:")
print(product_quantity.head(10))

plt.figure(figsize=(12, 6))

product_sales.head(10).plot(kind='bar')

plt.title('Top 10 Products by Revenue')
plt.xlabel('Product')
plt.ylabel('Total Revenue ($)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()

plt.savefig('visualization/top_products.png')
plt.show()


city_sales = df.groupby('City')['Sales'].sum()

city_sales = city_sales.sort_values(ascending=False)

print("\nSales by City:")
print(city_sales)
best_city = city_sales.idxmax()
highest_city_sales = city_sales.max()

print("\nHighest Sales City:", best_city)
print("Revenue:", highest_city_sales)

plt.figure(figsize=(12, 6))

city_sales.plot(kind='bar')

plt.title('Sales Revenue by City')
plt.xlabel('City')
plt.ylabel('Total Revenue ($)')
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig('visualization/city_sales.png')
plt.show()


print("\n========== FINAL BUSINESS INSIGHTS ==========")

print(f"Total Revenue: ${df['Sales'].sum():,.2f}")

print(f"Total Orders: {df['Order ID'].nunique()}")

print(f"Total Products: {df['Product'].nunique()}")

print(f"Best Sales Month: {monthly_sales.idxmax()}")

print(f"Best Selling City: {city_sales.idxmax()}")

print(f"Top Revenue Product: {product_sales.idxmax()}")

print(f"Most Purchased Product: {product_quantity.idxmax()}")

print("==============================================")