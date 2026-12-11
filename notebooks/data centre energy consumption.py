import pandas as pd

df = pd.read_csv("C:/Users/yukik/Documents/College related/4th year/Final Year Project/data/MEC02.20261015T111025.csv")

# using pivot to reshape the data so that we have one row per quarter, and columns for each type of electricity consumption
data= df.pivot(index="Quarter", columns="Electricity Consumption", values="VALUE")

# renaming the columns to be more descriptive
data = data.rename(columns={ "Data centres": "data_centres_GWh", "Customers other than data centres": "other_GWh","All metered electricity consumption": "total_GWh",})

data = data[["data_centres_GWh", "other_GWh", "total_GWh"]]

# share of electricity consumption by data centres
data["dc_share"] = (data["data_centres_GWh"] / data["total_GWh"] * 100).round(1)


print(data.shape)   
print(data.head())
data.to_csv("mec02_share.csv")