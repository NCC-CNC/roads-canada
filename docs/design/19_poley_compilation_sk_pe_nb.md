# Saskatchewan, PEI and New Brunswick from the Poley compilation (issues #4, #31)

Run 2026-12-01 locally. The compilation holds provincial and resource-road
layers that have no public copy (note 17). `src/roadless/poley.py` extracts
chosen `SOURCE_DS` values from `roads_merge` to local GeoParquet in
`data/raw/poley2022/`. Same method as note 12 (1 km buffer, StatCan 2016 land
mask, EPSG:3347). Nothing is checked against imagery.

## Status of the results

The compilation is private and its licence is unresolved (issue #32), so the
figures from these runs are withheld from this public repository until the
licence is settled. They exist only in the local, git-ignored outputs. Table 4
of the paper has no SK, PEI or NB provincial rows, so none of the runs can be
checked against the paper.

## What each run holds

- **SK** (`sk_roadless.py`). The paper's baseline merged NRN, STATSCAN, OSM and
  a Saskatchewan Human Footprint layer. Lower-priority sources were erased
  inside a buffer around higher ones, so the compilation holds the lower three
  as remainders. We union our current NRN with all three. The OSM copy is
  from 2021, not a current extract. The Human Footprint layer has no class or
  status field, so there is no strict variant. It accounts for most of the
  difference from the public-source result in note 15.
- **PEI** (`pe_roadless.py`). NRN plus the PEI forest roads layer. No class or
  status field, so no strict variant. The forest roads cut the roadless share
  substantially. Superseded as the default by the province's 2020 layer (note
  20); this run is now `pe_roadless.py --poley`.
- **NB** (`nb_roadless.py --strict`). The compilation keeps a class field on
  the Forest Roads that the public layer lacks (note 13). The strict variant
  keeps only the higher classes (the primary to limited-access forest roads)
  and drops logging roads inside harvest blocks and the hand-digitized
  additions. The class definitions come from the private compilation metadata
  and are withheld here.

## Reading the NB range

The NB result depends heavily on whether logging roads inside harvest blocks
count as roads. That is a definitional choice, not a data gap. Report NB as a
range, as ADR 0004 does for lower-confidence jurisdictions, and do not quote
the strict end as an estimate. The request to NB Natural Resources (note 16)
asks whether those roads are in use.

## Caveats

- The compilation's licence is unconfirmed (issue #32). Every output from
  these runs stays gated. `data/raw/` and `data/processed/` are ignored by git.
- Compilation sources are remainders after erasing, so any of them used alone
  understates road length. Use them only unioned with the sources they were
  erased against.
- BEAD and the Manitoba MLI layer in the compilation are not rebuilt yet.
