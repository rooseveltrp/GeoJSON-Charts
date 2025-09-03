import io
import matplotlib.pyplot as plt
import pandas as pd
import geopandas as gpd

from fastapi import FastAPI, Body, Query
from fastapi.responses import StreamingResponse, JSONResponse
from pyproj import Geod

app = FastAPI(title="GeoJSON to Charts")

def geojson_to_gdf(geojson: dict) -> gpd.GeoDataFrame:
    if not geojson or "features" not in geojson:
        raise ValueError("Expected a GeoJSON FeatureCollection with a 'features' array.")
    return gpd.GeoDataFrame.from_features(geojson["features"], crs="EPSG:4326")

def png_response(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    buf.seek(0)
    return StreamingResponse(buf, media_type="image/png")

@app.post("/charts/categorical.png")
def categorical_chart(
    geojson: dict = Body(...),
    prop: str = Query(..., description="Feature property to count (categorical)")
):
    try:
        gdf = geojson_to_gdf(geojson)
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=400)

    if prop not in gdf.columns:
        return JSONResponse({"error": f"Property '{prop}' not found."}, status_code=400)

    counts = (
        gdf[prop]
        .fillna("null")
        .astype(str)
        .value_counts()
        .sort_values(ascending=False)
    ).head(25)  # keep top 25 to avoid unreadable plots

    fig, ax = plt.subplots(figsize=(10, 5))
    counts.plot(kind="bar", ax=ax)
    ax.set_title(f"Counts by {prop}")
    ax.set_xlabel(prop)
    ax.set_ylabel("Count")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    return png_response(fig)

@app.post("/charts/hist.png")
def numeric_hist(
    geojson: dict = Body(...),
    prop: str = Query(..., description="Numeric feature property"),
    bins: int = Query(20, ge=5, le=200)
):
    try:
        gdf = geojson_to_gdf(geojson)
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=400)
    if prop not in gdf.columns:
        return JSONResponse({"error": f"Property '{prop}' not found."}, status_code=400)

    s = pd.to_numeric(gdf[prop], errors="coerce").dropna()
    if s.empty:
        return JSONResponse({"error": f"Property '{prop}' has no numeric data."}, status_code=400)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(s, bins=bins)
    ax.set_title(f"Histogram of {prop}")
    ax.set_xlabel(prop)
    ax.set_ylabel("Frequency")
    plt.tight_layout()
    return png_response(fig)

@app.post("/charts/time.png")
def time_series(
    geojson: dict = Body(...),
    prop: str = Query("timestamp", description="Datetime-like property"),
    freq: str = Query("D", description="Pandas offset alias, e.g. D, W, M")
):
    try:
        gdf = geojson_to_gdf(geojson)
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=400)
    if prop not in gdf.columns:
        return JSONResponse({"error": f"Property '{prop}' not found."}, status_code=400)

    s = pd.to_datetime(gdf[prop], errors="coerce", utc=True).dropna()
    if s.empty:
        return JSONResponse({"error": f"Property '{prop}' has no parseable datetimes."}, status_code=400)

    # Count features per period
    ts = s.dt.tz_convert(None).groupby(s.dt.to_period(freq)).size()
    ts.index = ts.index.to_timestamp()

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(ts.index, ts.values, marker="o", linewidth=1)
    ax.set_title(f"Feature counts over time ({prop}, {freq})")
    ax.set_xlabel("Time")
    ax.set_ylabel("Count")
    ax.grid(True, linewidth=0.3)
    plt.tight_layout()
    return png_response(fig)

@app.post("/charts/area.png")
def area_hist(
    geojson: dict = Body(...),
    units: str = Query("km2", pattern="^(m2|km2)$"),
    bins: int = Query(20, ge=5, le=200)
):
    try:
        gdf = geojson_to_gdf(geojson)
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=400)

    geod = Geod(ellps="WGS84")

    def polygon_area_m2(geom):
        if geom is None or geom.is_empty:
            return None
        # geod.geometry_area_perimeter returns (area, perimeter)
        try:
            area, _ = geod.geometry_area_perimeter(geom)
            return abs(area)
        except Exception:
            return None

    areas_m2 = gdf.geometry.apply(polygon_area_m2).dropna()
    if areas_m2.empty:
        return JSONResponse({"error": "No polygon areas could be computed."}, status_code=400)

    values = areas_m2 / 1e6 if units == "km2" else areas_m2
    label = "Area (km²)" if units == "km2" else "Area (m²)"

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(values, bins=bins)
    ax.set_title("Polygon Area Distribution")
    ax.set_xlabel(label)
    ax.set_ylabel("Frequency")
    plt.tight_layout()
    return png_response(fig)
