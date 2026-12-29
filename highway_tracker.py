"""
Highway Asset & Adoption Tracker  —  Milestone 1 (Python analysis + interactive map)
-----------------------------------------------------------------------------------
What this does, in plain terms:
  1. Loads a list of highway assets (drainage, culverts, signs, barriers, lights).
  2. Summarises them: how many per district, how many in poor condition, etc.
  3. Does a real bit of spatial analysis: converts lat/lon to the British National
     Grid (metres), buffers every POOR asset by 100 m, and flags any other asset
     that falls inside one of those buffers (i.e. clustered problem areas).
  4. Builds an interactive map (highway_tracker_map.html) you can open in a browser.

You already know this problem from your council work — here you're just doing it in
Python. Read each section, then start changing things (the buffer distance, the
colours, add a column) — that's how the tool stops feeling like a 5-year-old's.

HOW TO RUN (one time, in a terminal / PowerShell):
    pip install pandas pyproj shapely folium
    python highway_tracker.py

Then open the file 'highway_tracker_map.html' it creates.
"""

import pandas as pd
from pyproj import Transformer
from shapely.geometry import Point
from shapely.ops import unary_union
import folium

# ---------------------------------------------------------------------------
# 1. LOAD THE DATA
# ---------------------------------------------------------------------------
assets = pd.read_csv("sample_highway_assets.csv")
print(f"Loaded {len(assets)} highway assets.\n")

# ---------------------------------------------------------------------------
# 2. QUICK SUMMARY  (this is your 'reporting' muscle, same as Excel/SQL)
# ---------------------------------------------------------------------------
print("Assets per district:")
print(assets["district"].value_counts().to_string(), "\n")

print("Assets per condition:")
print(assets["condition"].value_counts().to_string(), "\n")

poor = assets[assets["condition"] == "Poor"]
print(f"{len(poor)} of {len(assets)} assets are in POOR condition "
      f"({len(poor) / len(assets):.0%}) — these need attention first.\n")

# ---------------------------------------------------------------------------
# 3. SPATIAL ANALYSIS  (the GIS bit)
#    Lat/lon is in degrees, which is useless for measuring metres. So we convert
#    to the British National Grid (EPSG:27700), which is in metres, then buffer.
# ---------------------------------------------------------------------------
to_bng = Transformer.from_crs("EPSG:4326", "EPSG:27700", always_xy=True)

# Give every asset a point in metres (easting, northing)
def to_point(row):
    easting, northing = to_bng.transform(row["lon"], row["lat"])
    return Point(easting, northing)

assets["geom_bng"] = assets.apply(to_point, axis=1)

# Buffer each POOR asset by 100 m and merge the buffers into one shape
BUFFER_M = 100
poor_buffers = [assets.loc[i, "geom_bng"].buffer(BUFFER_M) for i in poor.index]
problem_zone = unary_union(poor_buffers) if poor_buffers else None

# Flag any asset sitting inside a problem zone (near a poor asset)
def in_problem_zone(geom):
    return bool(problem_zone and geom.within(problem_zone))

assets["near_poor_asset"] = assets["geom_bng"].apply(in_problem_zone)
flagged = assets[assets["near_poor_asset"]]
print(f"{len(flagged)} assets fall within {BUFFER_M} m of a poor asset "
      f"(possible clustered problem areas):")
print(flagged[["asset_id", "asset_name", "district", "condition"]].to_string(index=False), "\n")

# ---------------------------------------------------------------------------
# 4. INTERACTIVE MAP
# ---------------------------------------------------------------------------
colour = {"Good": "green", "Fair": "orange", "Poor": "red"}

# Centre the map on the average location of all assets
m = folium.Map(location=[assets["lat"].mean(), assets["lon"].mean()],
               zoom_start=10, tiles="OpenStreetMap")

for _, a in assets.iterrows():
    popup = (f"<b>{a['asset_name']}</b><br>"
             f"Type: {a['asset_type']}<br>"
             f"District: {a['district']}<br>"
             f"Condition: {a['condition']}<br>"
             f"Adoption: {a['adoption_status']}")
    folium.CircleMarker(
        location=[a["lat"], a["lon"]],
        radius=8,
        color=colour.get(a["condition"], "gray"),
        fill=True,
        fill_opacity=0.85,
        popup=folium.Popup(popup, max_width=250),
        tooltip=a["asset_id"],
    ).add_to(m)

m.save("highway_tracker_map.html")
print("Map saved as highway_tracker_map.html — open it in your browser.\n")

# ---------------------------------------------------------------------------
# 5. NEXT (Milestone 2 — the ArcGIS part):
#     Once your ArcGIS Location Platform API key is ready, we'll add a step here
#     that publishes these assets as a HOSTED FEATURE LAYER in your ArcGIS portal
#     and builds an ArcGIS web map from Python — that's the Esri-branded piece
#     employers look for. Keep your key private; it'll go in a separate config,
#     never pasted into chat. We'll wire this up together.
# ---------------------------------------------------------------------------
