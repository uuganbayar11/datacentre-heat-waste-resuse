import pandas as pd 

folder= "C:\\Users\\yukik\\Documents\\College related\\4th year\\Final Year Project"

heat_demand= pd.read_csv(folder + "\\dublin_heat_demand.csv", dtype=str)
small_areas= pd.read_csv(folder + "\\dublin_small_areas_2022.csv", dtype=str)


print(small_areas["SA_PUB2022"].head())
print(heat_demand["Census 2022 Small Area"].head())

merged_on_small_area_codes = small_areas.merge(heat_demand, left_on="SA_PUB2022", right_on="Census 2022 Small Area", how="left")
print("matched:", merged_on_small_area_codes["Census 2022 Small Area"].notna().sum(), "of", len(small_areas), "small areas")

merged_on_small_area_codes.to_csv(folder + "\\dublin_sa_heat_demand.csv", index=False)

merged = merged_on_small_area_codes.drop(columns=["SA_PUB2022", "OBJECTID"])
merged.to_csv(folder + "\\dublin_sa_heat_demand.csv", index=False)
