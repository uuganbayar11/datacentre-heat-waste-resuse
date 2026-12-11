import pandas as pd

df1 = pd.read_csv("C:/Users/yukik/Documents/College related/4th year/Final Year Project/notebooks/Heat Demand Density.csv")
df2 = pd.read_csv("C:/Users/yukik/Documents/College related/4th year/Final Year Project/notebooks/Heat Demand Absolute.csv")

merged = df1.set_index("Census 2022 Small Area").combine_first(df2.set_index("Census 2022 Small Area")).reset_index()

merged.to_csv("merged_heat_demand.csv", index=False)


df = pd.read_csv("C:/Users/yukik/Documents/College related/4th year/Final Year Project/merged_heat_demand.csv")

dublin = df[df["County"] == "DUBLIN"]
dublin.to_csv("dublin_heat_demand.csv", index=False)

print(len(dublin))