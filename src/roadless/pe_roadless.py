"""Roadless-area metrics for Prince Edward Island: NRN plus PEI forest roads.

PEI_FORESTROADS is the paper's only provincial source for PEI (note 17), held
in the Poley compilation (`poley.py`); 921 km, no class or status field, so
there is no strict variant. It is the part not already covered by the NRN. Not
for public release (issue #32).
Usage: uv run python src/roadless/pe_roadless.py
Output: data/processed/pe/prince-edward-island/
"""
import geopandas as gpd
import pandas as pd

from fetch_inputs import fetch_nrn
from nrn_roadless import load_roads as load_nrn
from osm_roadless import CRS
from poley import load
from single_dataset import run


def load_roads() -> gpd.GeoDataFrame:
    parts = [load_nrn(fetch_nrn("PE"))[["geometry"]].assign(source="nrn"),
             load("PEI_FORESTROADS", columns=["geometry"]).assign(source="pei_forest")]
    return gpd.GeoDataFrame(pd.concat(parts, ignore_index=True), crs=CRS)


if __name__ == "__main__":
    run("pe", "Prince Edward Island", "prince-edward-island", load_roads)
