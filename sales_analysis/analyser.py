#%%

import os
import pandas as pd


print("current working directory: ", os.getcwd())

data_path =  "sales_analysis/data/sales.csv"

if os.path.exists(data_path):
    print(f"{data_path} is found")
else:
    print(f"{data_path} can not found")
    print("make sure you're in the right directory")


df = pd.read_csv("data/sales.csv")
print("csv data: ")
print(df)
print(f"\n shape: {df.shape[0]} rows, {df.shape[1]} columns")

df["totals"] = df["quantity"] * df["price"]
print("\n df with totals: ")
print(df)

# make directory to save the output
os.makedirs("output", exist_ok=True)

# save as different file formats

df.to_csv("output/sales_data.csv")
df.to_json("output/sales_data.json", orient="records")
df.to_excel("output/sales_data.xlsx", index=False)






























# %%
