# datacentre-heat-waste-resuse
Data science final project analysing how waste heat from Dublin data centres could be reused for district heating.

Student: Uuganbayar Enkhbaatar, BSc (Hons) Data Science, National College of Ireland

## Folders
- `notebooks/` - code for the project
  - `midpoint_analysis.ipynb` - main notebook with the exploratory results for the midpoint report
  - `dublin small areas.py` - picks out the Dublin small areas from the CSO 2022 boundaries
  - `dublin heat demand.py` - loads the SEAI small area heat demand data for Dublin
  - `dublin data centres.py` - loads the Dublin data centre locations
  - `data centre energy consumption.py` - CSO MEC02 data centre electricity use
  - `merged on small areas.py` - joins heat demand and data centres on small areas
  - `Untitled-1.ipynb` - first look at the SEAI BER public search data
- `data/processed/` - small CSV files made by the code

## Data
The raw datasets are too large for GitHub, so they are kept in the OneDrive project folder. Main sources:
- SEAI small area heat demand (2021 and 2023)
- CSO small area boundaries 2022 and MEC02 data centre electricity consumption
- SEAI BER public search
- Danish district heating demand data (for the forecasting models)

The code reads files from local paths, so change the file paths at the top of each script to match your own folder.
