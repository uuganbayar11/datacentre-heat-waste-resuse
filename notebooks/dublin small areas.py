import pandas as pd 


import geopandas as gpd

sa = gpd.read_file("C:/Users/yukik/Documents/College related/4th year/Final Year Project/data/Small_Area_National_Statistical_Boundaries_2022_Ungeneralised_view_2857408791430598864.geojson")

print(sa.columns)                  
print(sa["COUNTY_ENGLISH"].unique())   
dublin_councils = ["DUBLIN CITY", "SOUTH DUBLIN", "FINGAL", "DUN LAOGHAIRE/RATHDOWN"]

dublin = sa[sa["COUNTY_ENGLISH"].isin(dublin_councils)].copy()
print(dublin["COUNTY_ENGLISH"].value_counts())


print(len(dublin), "Dublin Small Areas")

#Irish Transverse Mercator in metres
dublin = dublin.to_crs(2157)
#metres to km2
dublin["area_km2"] = dublin.geometry.area / 1_000_000

#center of each small area in lat/lon 
centres = dublin.geometry.centroid.to_crs(4326)
dublin["lat"] = centres.y
dublin["lon"] = centres.x


dublin.drop(columns="geometry").to_csv(
    "C:/Users/yukik/Documents/College related/4th year/Final Year Project/dublin_small_areas_2022.csv",
    index=False
)

dublin = pd.read_csv("C:/Users/yukik/Documents/College related/4th year/Final Year Project/dublin_small_areas_2022.csv", dtype=str) 

drop = ["OBJECTID", "SA_GUID_2016", "SA_PUB2016", "SA_URBAN_AREA_FLAG",
        "SA_NUTS1", "SA_NUTS1_NAME", "SA_NUTS2", "SA_NUTS2_NAME", "SA_NUTS3", "SA_NUTS3_NAME",
        "ED_GUID", "ED_OFFICIAL", "ED_GAEILGE", "ED_ID_STR", "ED_PART_COUNT",
        "COUNTY_CODE", "COUNTY_GAEILGE", "SA_PUB2011","SA_CHANGE_CODE"]

dublin = dublin.drop(columns=drop)
dublin.to_csv("C:/Users/yukik/Documents/College related/4th year/Final Year Project/dublin_small_areas_2022.csv", index=False)
print(dublin.shape)