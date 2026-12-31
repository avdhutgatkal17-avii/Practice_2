import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read dataset
df = pd.read_csv("shopping.csv")

# 1. Extract arrays
purchase = df["PurchaseAmount"].to_numpy()
discount = df["Discount"].to_numpy()

print("Purchase Array:", purchase)
print("Discount Array:", discount)

# 2. Detect missing values
print("Missing Purchase:", df["PurchaseAmount"].isnull().sum())
print("Missing Discount:", df["Discount"].isnull().sum())

# 3. Fill missing discount with median
median_discount = df["Discount"].median()
df["Discount"] = df["Discount"].fillna(median_discount)

print("Updated Discount:")
print(df["Discount"])

# 4. Rank customers by purchase amount
df["Rank"] = df["PurchaseAmount"].rank(
    ascending=False, method="dense"
)

print(df.sort_values("Rank"))

# 5. Scatter plot
plt.scatter(df["PurchaseAmount"], df["Discount"])
plt.xlabel("Purchase Amount")
plt.ylabel("Discount")
plt.title("Purchase vs Discount")
plt.grid()
plt.show()
