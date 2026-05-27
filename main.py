import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

df = pd.read_excel("data/superstore.xls")

print(df.head())

print(df.info())

print(df.describe())

print(df.isnull().sum())

df = df.drop_duplicates()

df = df.dropna()

df['Order Date'] = pd.to_datetime(df['Order Date'])

df['Month'] = df['Order Date'].dt.month

print(df.head())

monthly_sales = df.groupby('Month')['Sales'].sum()

monthly_sales.plot(kind='bar')

plt.title("Monthly Sales")

plt.xlabel("Month")

plt.ylabel("Sales")

plt.savefig("charts/monthly_sales.png")

plt.show()

top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)

top_products.plot(kind='bar')

plt.title("Top 10 Products")

plt.xlabel("Products")

plt.ylabel("Sales")

plt.show()

category_sales = df.groupby('Category')['Sales'].sum()

category_sales.plot(kind='pie', autopct='%1.1f%%')

plt.title("Category Sales")

plt.ylabel("")

plt.show()