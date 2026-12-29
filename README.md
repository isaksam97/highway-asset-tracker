# Highway Asset & Adoption Tracker

A small, real GIS + Python project you can run today and grow into an ArcGIS portfolio piece.

## What's in here
- `highway_tracker.py` — the script (read the comments; they explain each step)
- `sample_highway_assets.csv` — 15 made-up Gloucestershire highway assets to play with

## Run it (first time)
Open a terminal / PowerShell in this folder, then:

```
pip install pandas pyproj shapely folium
python highway_tracker.py
```

It prints a summary, flags clustered problem areas, and creates
`highway_tracker_map.html`. Double-click that file to see your interactive map.

## What it teaches
- Reading and summarising data (your Excel/SQL skills, in Python)
- A genuine GIS step: converting lat/lon to the British National Grid (metres),
  buffering poor-condition assets by 100 m, and finding nearby assets
- Building an interactive web map with colour-coded condition

## Make it yours (learn by editing)
- Change `BUFFER_M = 100` to 250 and re-run — see how the flagged list grows.
- Swap the colours, or colour by `adoption_status` instead of `condition`.
- Replace the sample CSV with your own columns.

## Milestone 2 — the ArcGIS part (next)
Once your **ArcGIS Location Platform API key** is ready, we'll add a step that
publishes these assets as a **hosted feature layer** in your ArcGIS portal and
builds an ArcGIS web map from Python — the Esri-branded result employers look for.
Keep the key private (it goes in its own config file, never pasted into chat).
