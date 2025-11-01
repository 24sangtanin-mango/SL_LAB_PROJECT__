# car_analysis.py
# --- Covers: Basics, Variables, Operators, Flow Control, Collections, Functions ---

# Import libraries
import pandas as pd
import numpy as np

# ----- Basics and Variables -----
# ----- Basics and Variables -----
total_months = 2
project_name = "Car Sales Data Analysis System"
print(f"\nWelcome to {project_name}")
print(f"Data covers {total_months} months\n")


# ----- Flow control -----
def check_sales(units):
    if units > 150:
        return "Excellent Sales"
    elif units >= 100:
        return "Good Sales"
    else:
        return "Low Sales"

# ----- Read CSV file using Pandas -----
df = pd.read_csv("car_data.csv")
print("Car Data Preview:\n", df.head())

# ----- Collections (Lists, Tuples, Dicts, Sets) -----
brands = list(df["Brand"])
unique_brands = set(brands)
car_tuples = list(zip(df["Car"], df["Price"]))
price_dict = dict(zip(df["Car"], df["Price"]))

print("\nUnique Brands:", unique_brands)
print("Car & Price Tuple Example:", car_tuples[:3])
print("Dictionary Example:", list(price_dict.items())[:3])

# ----- User-defined function -----
def calculate_revenue(price, units):
    """Calculates total revenue for a car"""
    return price * units

# ----- Apply function -----
df["Revenue"] = df.apply(lambda row: calculate_revenue(row["Price"], row["Units_Sold"]), axis=1)
df["Sales_Status"] = df["Units_Sold"].apply(check_sales)

print("\nData after analysis:\n", df)
