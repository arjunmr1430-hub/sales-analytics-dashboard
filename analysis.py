import pandas as pd

df = pd.read_csv(
    "data/Sample-Superstore.csv",
    encoding="latin1"
)
print(" OVERALL BUSINESS METRICS ")

print("\nTOTAL REVENUE")
print(round(df["Sales"].sum(), 2))

print("\nTOTAL PROFIT")
print(round(df["Profit"].sum(), 2))

print("\nTOTAL ORDERS")
print(df["Order ID"].nunique())

print("\nTOTAL CUSTOMERS")
print(df["Customer ID"].nunique())

print("\nAVERAGE ORDERS PER CUSTOMER")
print(round(
    df["Order ID"].nunique() /
    df["Customer ID"].nunique(),
    2
))


print("\nTOP 10 PRODUCTS")

top_products = (
    df.groupby("Product Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print(top_products)


print("\nSALES BY REGION")

region_sales = (
    df.groupby("Region")["Sales"]
      .sum()
      .sort_values(ascending=False)
)

print(region_sales)


print("\nTOP CUSTOMERS")

top_customers = (
    df.groupby("Customer Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print(top_customers)


state_customers = (
    df.groupby("State")["Customer ID"]
      .nunique()
      .sort_values(ascending=False)
      .head(5)
)

print(state_customers)

#monthly sales trend #
df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly_sales = (
    df.groupby(df["Order Date"].dt.month)["Sales"]
      .sum()
      .sort_index()
)

print("\nMONTHLY SALES")
print(monthly_sales)


#Top 5 Profitable States#
top_profit_states = (
    df.groupby("State")["Profit"]
      .sum()
      .sort_values(ascending=False)
      .head(5)
)

print("\nTOP PROFIT STATES")
print(top_profit_states)

#Most Sold Categories#
category_sales = (
    df.groupby("Category")["Sales"]
      .sum()
      .sort_values(ascending=False)
)

print("\nCATEGORY SALES")
print(category_sales)


#Loss Making States#
loss_states = (
    df.groupby("State")["Profit"]
      .sum()
      .sort_values()
      .head(5)
)

print("\nLOSS MAKING STATES")
print(loss_states)