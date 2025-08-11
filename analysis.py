import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load the data
data = pd.read_csv('data.csv')

# Step 2: Calculate total sales for each product
data['Total Sales'] = data['Units Sold'] * data['Price']

# Step 3: Display total sales
print("Total Sales for all products: R", data['Total Sales'].sum())

# Step 4: Find top-selling product
top_product = data.loc[data['Total Sales'].idxmax()]
print(f"Top product: {top_product['Product']} (R{top_product['Total Sales']})")

# Step 5: Create a bar chart
plt.bar(data['Product'], data['Total Sales'], color='skyblue')
plt.xlabel('Product')
plt.ylabel('Total Sales (R)')
plt.title('Sales by Product')
plt.savefig('sales_chart.png')  # Save chart as image
plt.show()
