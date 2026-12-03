import pandas

sales_data = pandas.read_csv("sample_sales_data.csv")
sales_df = pandas.DataFrame(sales_data)

total_sales = sales_df["Sales_Amount_INR"].sum()
print("Total Sales: ₹", total_sales)
print("Total Sales: ₹", round(total_sales, 2))

region_sales = sales_df.groupby("Region")["Sales_Amount_INR"].sum()
print(region_sales)

region_sales = region_sales.sort_values(ascending=False)
print(region_sales)

product_sales = sales_df.groupby("Product")["Quantity"].sum()
print(product_sales.sort_values(ascending=False))

product_revenue = sales_df.groupby("Product")["Sales_Amount_INR"].sum()
print(product_revenue.sort_values(ascending=False))

payment_analysis = sales_df["Payment_Method"].value_counts()
print(payment_analysis)

salesperson_performance = sales_df.groupby("Salesperson")["Sales_Amount_INR"].sum()
print(salesperson_performance.sort_values(ascending=False))