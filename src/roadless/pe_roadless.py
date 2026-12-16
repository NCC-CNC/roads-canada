"""Roadless-area metrics for Prince Edward Island: NRN plus PEI forest roads.

Default source: Forest_Roads_Conditions_INFO_2020, photo-interpreted forest
roads on 2020 orthophotos with condition fields updated to 2026, supplied by
the PEI Dept. of Environment, Energy and Climate Action, Forests, Fish &
Wildlife Division under a distribution agreement (note 20). Not public: save
the zip in data/raw/pei_forest_roads_2020/. No redistribution of the data or
value-added products without a further agreement; credit the Division (#32).

Default keeps every feature. `--strict` drops LABEL classes IMPASSABLE, WALKING
TRAIL and ATV, as an upper bound on roadless area. `--poley` runs the paper's
edition instead: PEI_FORESTROADS from the Poley compilation (`poley.py`), which
has no class field.
Usage: uv run python src/roadless/pe_roadless.py [--strict | --poley]
Output: data/processed/pe[_strict|2021]/prince-edward-island/
"""
import sys
from pathlib import Path

import geopandas as gpd
import pandas as pd

from fetch_inputs import fetch_nrn
from nrn_roadless import load_roads as load_nrn
from osm_roadless import CRS
from single_dataset import run

PEI_ZIP = Path("data/raw/pei_forest_roads_2020/Forest_Roads_Conditions_INFO_2020.zip")
STRICT_DROP_LABELS = ["IMPASSABLE", "WALKING TRAIL", "ATV"]
MIN_LENGTH_M = 5  # a few slivers under 5 m in the 2020 layer


def load_pei_forest(path: Path = PEI_ZIP, strict: bool = False) -> gpd.GeoDataFrame:
    if not path.exists():
        sys.exit(f"missing {path}: the PEI layer is supplied on request, not downloadable (note 20)")
    roads = gpd.read_file(path, engine="pyogrio", columns=["LABEL"])
    roads = roads[roads.geometry.notna() & ~roads.geometry.is_empty]
    roads = roads[roads.geometry.length >= MIN_LENGTH_M]  # native CRS is metres (EPSG:2954)
    roads = roads[~roads.geometry.to_wkb().duplicated()]
    if strict:
        roads = roads[~roads["LABEL"].isin(STRICT_DROP_LABELS)]
    return roads[["geometry"]].to_crs(CRS)


def load_roads(forest: gpd.GeoDataFrame) -> gpd.GeoDataFrame:
    parts = [load_nrn(fetch_nrn("PE"))[["geometry"]].assign(source="nrn"),
             forest.assign(source="pei_forest")]
    return gpd.GeoDataFrame(pd.concat(parts, ignore_index=True), crs=CRS)


def main(strict: bool, poley: bool) -> None:
    if poley:
        from poley import load
        run("pe2021", "Prince Edward Island", "prince-edward-island",
            lambda: load_roads(load("PEI_FORESTROADS", columns=["geometry"])))
    else:
        run("pe_strict" if strict else "pe", "Prince Edward Island", "prince-edward-island",
            lambda: load_roads(load_pei_forest(strict=strict)), strict=strict)


if __name__ == "__main__":
    main("--strict" in sys.argv, "--poley" in sys.argv)
