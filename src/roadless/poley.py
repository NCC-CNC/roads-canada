"""Road layers from the Poley et al. (2022) compilation, as local GeoParquet.

The compilation (`roads_merge` in data/external/poley2022/.../roads.gdb) holds
the provincial and resource-road layers the paper used and that have no public
copy. Reading the geodatabase takes minutes (7M features, on OneDrive), so
`convert()` extracts chosen `SOURCE_DS` values once to
data/raw/poley2022/<source>.parquet (EPSG:3347, 2D). Each source there was
erased inside a buffer around higher-priority sources, so it holds only the
parts the NRN and others did not cover (note 17).

Licence: the metadata says "private share only" and names no terms (issue #32).
Keep anything derived from these files out of public outputs.
"""
from pathlib import Path

import geopandas as gpd
import pyogrio

from fetch_inputs import RAW

GDB = Path("data/external/poley2022/canada_linear_features/roads.gdb")
OUT = RAW / "poley2022"


def convert(sources: list[str]) -> None:
    where = "SOURCE_DS IN (%s)" % ",".join(f"'{s}'" for s in sources)
    g = pyogrio.read_dataframe(GDB, layer="roads_merge", where=where, force_2d=True)
    OUT.mkdir(parents=True, exist_ok=True)
    for s in sources:
        g[g.SOURCE_DS == s].to_parquet(OUT / f"{s.lower()}.parquet")


def load(source: str, columns: list[str] | None = None) -> gpd.GeoDataFrame:
    """One compilation source as a GeoDataFrame in EPSG:3347."""
    p = OUT / f"{source.lower()}.parquet"
    if not p.exists():
        convert([source])
    return gpd.read_parquet(p, columns=columns)
