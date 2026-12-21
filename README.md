# IBM SpaceX Data Science Capstone

**Project:** SpaceX Falcon 9 First-Stage Landing Prediction  
**Course:** IBM Applied Data Science Capstone

## Objective
Explore historical Falcon 9 launch data and build a machine-learning model to predict first-stage landing outcomes.

## Project workflow
1. Data collection using the SpaceX API
2. Web scraping of historical launch information
3. Data wrangling and cleaning
4. Exploratory data analysis with Python
5. Exploratory data analysis with SQL
6. Launch-site analysis and mapping with Folium
7. Interactive dashboard with Plotly Dash
8. Classification models and evaluation

## Tools
Python, Pandas, NumPy, Matplotlib, Seaborn, SQL, Folium, Plotly Dash and scikit-learn.

## Project status
Six IBM SpaceX capstone notebooks have been uploaded: API data collection, web scraping, Python EDA/visualization, SQL EDA, Folium launch-site analysis, and machine-learning prediction. The notebooks are currently source files; they still need to be reviewed and run, and some contain unfinished TODO sections. The data-wrangling notebook, dashboard source, datasets, and verified final results still need to be added.

**Important:** No model accuracy, chart findings or SQL results are claimed here until they have been produced by executing the project notebooks. The report currently available is a draft and contains placeholders; it is not a final IBM submission.

## Planned structure
```
IBM-SpaceX-Data-Science-Capstone/
├── notebooks/
│   ├── data_collection_api.ipynb
│   ├── web_scraping.ipynb
│   ├── data_wrangling.ipynb
│   ├── eda_visualization.ipynb
│   ├── eda_sql.ipynb
│   ├── launch_site_folium.ipynb
│   └── machine_learning_prediction.ipynb
├── dashboard/
│   └── spacex_dash_app.py
├── data/
├── reports/
└── README.md
```

## How to run
Create and activate a Python virtual environment, install the packages used in the notebooks, then run the notebooks in sequence. Keep source datasets and generated outputs in the corresponding folders.

## References
- [SpaceX API](https://api.spacexdata.com/)
- [Wikipedia: List of Falcon 9 and Falcon Heavy launches](https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches)
- [IBM Skills Network](https://skills.network/)


## Additional project assets

- `notebooks/05_spaceX_data_wrangling_completed.ipynb` — completes the IBM data-wrangling tasks and exports `dataset_part_2.csv` when executed.
- `notebooks/06_spaceX_eda_sql_completed.ipynb` — SQL query cells for the ten IBM SQLite tasks.
- `notebooks/07_spaceX_folium_analysis_completed.ipynb` — launch-site circles and clustered outcome markers. Coastline/proximity distances require coordinates measured interactively; no distances are fabricated.
- `dashboard/spacex_dash_app.py` — Plotly Dash launch-site dropdown, payload range slider, outcomes pie chart and payload/outcome scatter plot.
- `requirements.txt` — Python dependencies.

### Important execution status

These assets have been added as source code. They have **not** been executed end-to-end in this GitHub session. Run the notebooks locally, verify outputs, and save the generated CSVs/maps/screenshots before treating the project or report as submission-ready. The dashboard downloads the IBM-provided launch CSV when a local copy is not present.
