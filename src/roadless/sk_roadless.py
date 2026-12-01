"""Roadless-area metrics for Saskatchewan: the paper's baseline from the Poley compilation.

The paper's Saskatchewan baseline (note 17) merged four sources: the NRN,
Statistics Canada roads (STATSCAN), OSM and the Saskatchewan Human Footprint
roads (SK_HFP; Saskatchewan Ministry of Environment, Cumulative Impacts and
Science Branch, supplied privately). Each lower-priority source was erased
inside a buffer around the higher ones, so the compilation (`poley.py`) holds
STATSCAN, OSM and SK_HFP as the parts the NRN and earlier sources missed. This
run unions our current NRN with all three, keeping the national STATSCAN and
OSM features that touch the province. SK_HFP has seismic lines removed and all features
are roads, but no class or status field, so there is no strict variant. The
OSM here is the compilation's April 2021 copy, not a current extract. Not for
public release (issue #32).
Usage: uv run python src/roadless/sk_roadless.py
Output: data/processed/sk/saskatchewan/
"""
import geopandas as gpd
import pandas as pd

from fetch_inputs import fetch_boundary, fetch_nrn
from nrn_roadless import load_roads as load_nrn
from osm_roadless import CRS, load_boundary
from poley import load
from single_dataset import run


def in_province(g: gpd.GeoDataFrame, boundary: gpd.GeoDataFrame) -> gpd.GeoDataFrame:
    """Features of a national layer that intersect the province.

    Not clipped: road beyond the border cannot change roadless area inside the land mask.
    """
    return g.iloc[g.sindex.query(boundary.geometry.union_all(), predicate="intersects")]


def load_roads() -> gpd.GeoDataFrame:
    boundary = load_boundary(fetch_boundary("Saskatchewan"))
    parts = [load_nrn(fetch_nrn("SK"))[["geometry"]].assign(source="nrn"),
             load("SK_HFP", columns=["geometry"]).assign(source="sk_hfp")]
    for src in ("STATSCAN", "OSM"):
        parts.append(in_province(load(src, columns=["geometry"]), boundary).assign(source=src.lower()))
    return gpd.GeoDataFrame(pd.concat(parts, ignore_index=True), crs=CRS)


if __name__ == "__main__":
    run("sk", "Saskatchewan", "saskatchewan", load_roads)
