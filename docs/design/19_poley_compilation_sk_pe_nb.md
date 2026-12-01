# Saskatchewan, PEI and New Brunswick from the Poley compilation (issues #4, #31)

Run 2026-12-01. The compilation holds provincial and resource-road layers that
have no public copy (note 17). `src/roadless/poley.py` extracts chosen
`SOURCE_DS` values from `roads_merge` to local GeoParquet in
`data/raw/poley2022/` (the geodatabase has 7.1M features and takes minutes to
read from OneDrive). Same method as note 12 (1 km buffer, StatCan 2016 land
mask, EPSG:3347). Nothing is checked against imagery.

## Results

| Run | Road km | Roadless % | Patches | Roadless % without the compilation |
| --- | --- | --- | --- | --- |
| SK: NRN + STATSCAN + OSM + SK_HFP (`sk_roadless.py`) | 348,469 | 45.9 | 9,400 | 56.8 (NRN), 56.3 (OSM 2021) |
| PE: NRN + PEI forest roads (`pe_roadless.py`) | 8,011 | 3.0 | 351 | 6.0 (NRN), 5.8 (OSM 2021) |
| NB strict: NBRN + Forest Roads F1 to F3 (`nb_roadless.py --strict`) | 37,846 | 42.4 | 1,947 | 3.4 (NBRN + all Forest Roads) |

Table 4 of the paper has no SK, PEI or NB provincial rows, and the Supporting
Information does not mention them, so none of these can be checked against the
paper. Table 2 agrees with our NRN lengths: SK 249,477 km against our 249,914,
PEI 6,980 km against our 7,090 (about 1.6% more, probably a newer NRN edition).

## What each run holds

- **SK.** The paper's baseline merged NRN, STATSCAN, OSM and SK_HFP. Each
  lower-priority source was erased inside a buffer around the higher ones, so
  the compilation holds STATSCAN, OSM and SK_HFP as the remainders. We union
  our current NRN with all three. The national STATSCAN and OSM layers are
  filtered to features that touch the province, not clipped (road beyond the
  border cannot change roadless area inside the land mask). The OSM is the
  compilation's April 2021 copy. SK_HFP has seismic lines removed and all
  features are roads, but no class or status field, so there is no strict
  variant. SK_HFP is the northern resource-road source and accounts for most
  of the drop from 56.8% to 45.9%.
- **PEI.** NRN plus PEI_FORESTROADS (921 km, no class or status field). No
  strict variant. The forest roads halve the roadless share.
- **NB.** The compilation keeps the Forest Roads `CODE` class, which the public
  Socrata layer lacks (note 13). Per the compilation metadata: F1 primary
  forest road, F2 secondary, F3 tertiary or limited access, F4 logging roads
  built within harvest blocks, F5 hand-digitized by the paper's authors, type
  unknown. Strict keeps F1 to F3 only. Class counts: F4 111,778 features, F3
  11,307, F2 16, F1 8 (plus 16,013 F5 in `NB_FORESTROADS_ADDED`).

## Reading the NB range

NB roadless share is 3.4% with every forest road and 42.4% with F1 to F3 only.
The whole difference is F4, the logging roads inside harvest blocks. Whether
those count as roads for this purpose is a definitional choice, not a data
gap: many are likely seasonal or overgrown. Report NB as a range, as ADR 0004
does for lower-confidence jurisdictions, and do not quote the strict figure as
an estimate. The F4 and F5 split also means the old request to NB Natural
Resources for a status field (note 17, item 3) is replaced by a narrower one:
whether F4 roads are in use.

## Caveats

- The compilation's licence is unconfirmed (issue #32): "private share only".
  Every output from these runs stays gated. `data/raw/` and `data/processed/`
  are ignored by git.
- Compilation sources are remainders after erasing, so any of them used
  alone understates road length. Use them only unioned with the sources they
  were erased against.
- BEAD and the Manitoba MLI layer in the compilation are not rebuilt yet.
