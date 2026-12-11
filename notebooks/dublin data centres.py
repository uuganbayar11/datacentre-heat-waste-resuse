
import geopandas as gpd
import pandas as pd

url = ("https://services5.arcgis.com/X7SKTtMDjjnXEgJU/arcgis/rest/services/"
       "Potential_Sources_of_Waste_Heat/FeatureServer/84/query"
       "?where=1%3D1&outFields=*&outSR=4326&f=geojson")

datacentres = gpd.read_file(url)
print(len(datacentres))         
datacentres.to_csv("data_centres.csv", index=False)


df = pd.read_csv("data_centres.csv")

# 1. Separating latitude and longitude
xy = df["geometry"].str.extract(r"POINT \(([-\d.]+) ([-\d.]+)\)")
#o and 1 are strings, so convert to float
df["longitude"] = xy[0].astype(float)
df["latitude"] = xy[1].astype(float)

# 2. Removing sites outside County Dublin and the 2 power stations
not_dublin = [36, 37, 83, 84, 85, 56, 57, 122, 123, 124, 58, 60, 61, 121, 81, 82]
dublin = df[~df["OBJECTID"].isin(not_dublin)]

# 3. Saving without the geometry column, because it is not needed for the analysis
dublin = dublin.drop(columns="geometry")
dublin.to_csv("dublin_data_centres.csv", index=False)

# 4. Checking the number of sites
print(len(df), "->", len(dublin))   