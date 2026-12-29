"""
Highway Asset Tracker  —  Milestone 2
Push your assets INTO ArcGIS as a live hosted feature layer, straight from Python.
--------------------------------------------------------------------------------
This is the Esri-branded piece for your CV: Python -> ArcGIS Online, automated.

SETUP (one time):
  1. Install the ArcGIS Python library. It's a BIG download, so be patient
     (a few minutes). In Anaconda Prompt, in this folder:

         conda install -c esri arcgis -y
     (if that stalls for too long, cancel with Ctrl+C and instead run:
         pip install arcgis )

  2. Put your API key in a file called  arcgis_key.txt  IN THIS SAME FOLDER.
     Just the key, nothing else. Never share it or upload it to GitHub.

RUN:
         python highway_tracker_arcgis.py

It connects to your ArcGIS account, uploads the 15 assets as a hosted feature
layer, and prints a link you can open to see them on an Esri map.
"""

import os
import pandas as pd
from arcgis.gis import GIS
from arcgis.features import GeoAccessor  # switches on the .spatial dataframe tools

# ---------------------------------------------------------------------------
# 1. YOUR DETAILS
# ---------------------------------------------------------------------------
PORTAL = "https://isaksammaps.maps.arcgis.com"      # your ArcGIS portal

here = os.path.dirname(os.path.abspath(__file__))
key_file = os.path.join(here, "arcgis_key.txt")

API_KEY = os.environ.get("ARCGIS_API_KEY")
if not API_KEY and os.path.exists(key_file):
    with open(key_file) as f:
        API_KEY = f.read().strip()

if not API_KEY:
    raise SystemExit(
        "No API key found.\n"
        "Create a file called 'arcgis_key.txt' in this folder and paste your "
        "ArcGIS API key into it (just the key, nothing else)."
    )

# ---------------------------------------------------------------------------
# 2. CONNECT TO ARCGIS
# ---------------------------------------------------------------------------
print("Connecting to ArcGIS ...")
gis = GIS(PORTAL, api_key=API_KEY)
print("Connected to:", gis.url)

# If this line errors with a permissions/token problem, your API key route needs
# a login instead. Comment out the GIS(...) line above and use these two instead
# (it will pop up a browser to sign in — no password stored in this file):
#     from getpass import getpass
#     gis = GIS(PORTAL, username="YOUR_ARCGIS_USERNAME", password=getpass())

# ---------------------------------------------------------------------------
# 3. LOAD THE ASSETS AND TURN THEM INTO MAP POINTS
# ---------------------------------------------------------------------------
df = pd.read_csv(os.path.join(here, "sample_highway_assets.csv"))

# ArcGIS packages the data as a shapefile during upload, and shapefiles don't
# allow column names longer than 10 characters. 'adoption_status' is too long,
# so we shorten it here.
df = df.rename(columns={"adoption_status": "adoption"})

sdf = pd.DataFrame.spatial.from_xy(df, x_column="lon", y_column="lat", sr=4326)
print(f"Prepared {len(sdf)} assets as spatial points.")

# ---------------------------------------------------------------------------
# 4. PUBLISH AS A HOSTED FEATURE LAYER IN YOUR ARCGIS ACCOUNT
# ---------------------------------------------------------------------------
print("Uploading to ArcGIS (this can take a minute) ...")
layer_item = sdf.spatial.to_featurelayer(
    title="Highway Assets - Isak (from Python)",
    gis=gis,
    tags=["highways", "python", "portfolio"],
)

print("\nDone! Your assets are now a live hosted layer in ArcGIS.")
print("Open this link to see them on an Esri map:")
print(layer_item.homepage)
