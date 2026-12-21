import pandas as pd
df = pd.read_csv("data/raw/ponzi_annual.csv")

print (df)

total = df["schemes_discovered"].sum()
average = df ["schemes_discovered"].mean()
highest = df["schemes_discovered"].max()
lowest = df["schemes_discovered"].min()

print("Total schemes:", total)
print("Average schemes:", average)
print("Highest schemes:", highest)
print("Lowest schemes:", lowest)

df = df.sort_values("year")

df["yoy_change"] = df["schemes_discovered"].pct_change() * 100

df["yoy_change"] = df["yoy_change"].round(2)

print(df)

df.to_csv("data/processed/ponzi_annual_processed.csv", index=False)

print("Processed data saved successfully.")