import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("coffee_orders.csv") 
print(df) 
print()

print(df.head())      # gives the first 5 rows
print()

print(df.describe())  # gives me a quick statistical summary of the data
print()

print(df.info())      # checks the structure of the data
print()

print(df.tail())      # gives the last 5 rows
print()


# Cleaning the data
print(df.groupby("quantity")["price"].mean())         # gives the average price of each quantity
print()
print(df.groupby("quantity")["price"].sum())          # gives the sum of the price of each quantity
print()


print("Price")
print(f"the highest price is: {df["price"].max()}")
print(f"The lowest price is: {df["price"].min()}")
print(f"The average price is: {round(df["price"].mean(), 2)}")
print()

# returns the product name that appears in the most rows / bought the most
print(f"The product most sold is: {df["product"].value_counts().idxmax()}")
print()

# counts how many times each unique value appears in the product column, and returns them sorted from most to least common
print(df["product"].value_counts())
print()

# returns the product that appears in the least rows / bought the least
print(f"The product least sold is: {df["product"].value_counts().idxmin()}")
print() 



# Plotting the graph
x = df["date"]
y = df["price"]
plt.plot(df["date"], df["price"], marker = "*", color = "cyan")
plt.xlabel("Date")
plt.ylabel("Price")
plt.title("Price Paid Over Time")
plt.grid(axis='y', color='gray', linestyle='--', linewidth=0.5)  # horizontal lines only on the y-axis
plt.xticks(rotation = 45)                                        # tilts date labels so they don't overlap
plt.tight_layout()
plt.show() 