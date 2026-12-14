# PEI forest roads 2020 (issue #4)

Received 2026-12-14 in reply to the data request in note 16. Replaces the Poley
compilation's PEI_FORESTROADS as the default PEI provincial source.
Figures are withheld here until the licence question below is settled (#32).

## Source

- Supplier: PEI Dept. of Environment, Energy and Climate Action, Forests,
  Fish & Wildlife Division.
- File: `Forest_Roads_Conditions_INFO_2020.zip` (ESRI shapefile, no metadata,
  no .cpg). Save it in `data/raw/pei_forest_roads_2020/` (ignored). It cannot
  be downloaded; it is supplied on request.
- Description from the supplier: photo-interpreted forest roads based on 2020
  orthophotography. Condition fields carry dates up to 2026.
- CRS: NAD83(CSRS) PEI Double Stereographic (EPSG:2954), metres.

## Fields

| Field | Content |
| --- | --- |
| `LABEL` | Access class: TRUCK, TRACTOR TRAILER, ATV, WALKING TRAIL, IMPASSABLE, N/A |
| `TYPE` | C1 to C5, mostly null; lines up with `LABEL` (C1 tractor trailer, C2 truck, C3 ATV, C4 walking trail) |
| `MAINT_TYPE`, `MAINT_REQD`, `DESCRIPTIO` | Maintenance done, whether more is needed, free-text notes |
| `DATE` | Survey or edit date; 1899-12-30 is the ArcGIS null date |
| `OBJECTID`, `LENGTHMETE` | Not reliable: OBJECTID is not unique (many zeros), LENGTHMETE is stale for some rows |

No definitions came with the file. Open questions for the supplier: what
`TYPE` C1 to C5 and `LABEL` N/A mean, and the "Data Sheet" the agreement cites
in clause 1.2, which was not attached.

## Loader (`pe_roadless.py`)

- Drops null geometries, segments under 5 m and exact duplicate geometries;
  lengths come from the geometry, not `LENGTHMETE`.
- Default: NRN plus every forest road feature.
- `--strict`: drops `LABEL` IMPASSABLE, WALKING TRAIL and ATV, as an upper
  bound on roadless area, in line with the other strict variants (ADR 0004).
  N/A is kept because its meaning is unknown.
- `--poley`: the paper's edition (compilation PEI_FORESTROADS), written to
  `data/processed/pe2021/`; `summary_table.py` shows it as the paper-edition run.

## Comparison with the compilation

The 2020 layer is several times longer than the compilation's PEI layer and
contains nearly all of it (checked with a 10 m buffer), so it is a superset.
PEI's roadless share falls well below the compilation-based result. Under ADR
0004, PEI now has a best-source figure with a strict range instead of an OSM
ceiling; the ADR text still lists PE as OSM and NRN only and needs updating
when figures can be published.

## Licence (Digital Geographic Data Distribution Agreement, signed 2026-12-14)

- Unlimited, non-exclusive use, including value-added products (2.3, 2.4);
  the right does not extend to affiliates of the user.
- No giving or selling the data, in original form (2.5) or as part of a
  value-added product (2.6), without a further licensing agreement.
- Use only for the stated purpose: updating a national estimate of how much
  of Canada is more than 1 km from a road (2.7).
- All documents generated from the data must credit the Dept. of Environment,
  Energy and Climate Action, Forests, Fish & Wildlife Division (9.1).

Reading (not legal advice): 9.1 expects documents built from the data, so
published summary statistics with credit look allowed; a published roadless
layer or map file may count as a value-added product under 2.6. Ask the
Division to confirm before releasing PEI outputs. The signed agreement holds
personal contact details and stays out of the repo with the data.
