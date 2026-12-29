# Highway Asset & Adoption Tracker

One of my first hands-on ArcGIS projects — built recently to move from my QGIS / SQL / Power BI background into the Esri ecosystem. A small end-to-end GIS + Python workflow that scores highway assets by condition, finds clustered problem areas, and publishes the data to ArcGIS Online as a hosted feature layer, automated from Python.

Sample data, but the workflow mirrors the real highway-asset work I did on contract with a county council.

## What it does
- Loads highway assets (drainage, culverts, signs, barriers, lighting) with pandas
- Reprojects coordinates to the British National Grid (EPSG:27700) with pyproj, so distances are in true metres
- Buffers poor-condition assets by 100 m with shapely and flags nearby assets as clusters
- Builds an interactive web map with folium
- Publishes the assets to ArcGIS Online as a hosted feature layer using the ArcGIS API for Python

## A few insights from the sample run
- 5 of 15 assets (33%) scored Poor — roughly a third of the network needs attention first
- Every Poor asset fell within 100 m of another flagged asset, so the problems cluster: inspecting by cluster beats checking assets one by one
- Working in metres (British National Grid) rather than raw lat/lon is what makes the 100 m buffers trustworthy
- Automating the publish step means the same layer rebuilds in seconds when the data changes — the real advantage over clicking through a GUI

## Tech
Python, pandas, pyproj, shapely, folium, ArcGIS API for Python

## Run it
Milestone 1 — analysis and interactive map:

    pip install pandas pyproj shapely folium
    python highway_tracker.py

Milestone 2 — publish to ArcGIS Online:

    pip install arcgis
    python highway_tracker_arcgis.py

The ArcGIS step reads your API key from a local arcgis_key.txt file, which is kept out of this repo.

## Note
Built with sample / synthetic data for demonstration; the workflow mirrors real council highway-asset management.

## About me
GIS & Data Analyst — MSc Data Science. Background in QGIS, SQL, Power BI and Python; building out the ArcGIS / Esri side of my toolkit through projects like this one.
