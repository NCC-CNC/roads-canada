# 04 The Poley 2021 Baseline, Province by Province

Per-jurisdiction breakdown of the merged roads layer described in
`03_poley_baseline_dataset.md`, compiled 2026-11-17 locally. The tables of
merged length and source length by jurisdiction are withheld from this public
repository, because they derive from the private compilation whose licence is
unresolved (issue #32). Only the qualitative findings are kept. Paper figures
are from Table 2 and Table 4 of Poley et al. (2022). Nothing here has been
checked against imagery.

## Findings

1. **NRN is the base layer wherever it was highest priority.** Its length in
   the merged layer matches the paper's NRN total closely in most
   jurisdictions. It does not match in NT or NU. Cause unknown: a different
   NRN download, or cleanup. Needs a closer look before NRN is used as a
   reference there.
2. **The merged layer holds provincial data the paper never compared.** The
   paper names provincial datasets only for BC, AB, ON, QC and NS. The merge
   also includes Manitoba MLI 20K, a Saskatchewan human footprint layer, NB
   Forest Roads, PEI Forest Roads, NL resource access roads and Yukon forest
   resource roads. Where these matter, the merged layer is much longer than the
   paper's best dataset (NB, MB, SK and NL most). These are candidate sources
   for issue #4, and none appear in the paper's Table 2 or Table 4.
3. **OSM fills a small share of the merged length almost everywhere.** It is
   large only where the network is small or the other sources are thin: NL,
   YT, NU and NT. PE has none.
4. **The merged layer is shorter than the paper's best dataset in a few
   jurisdictions** (BC, ON, PE, YT, NU). The merge erased duplicates, and in
   PE and YT the paper's best dataset was OSM, which the merge largely dropped.
   It is not known whether the shortfall in BC and ON is duplicate removal or a
   different download.
5. **Class quality varies by jurisdiction.** About half of BC has no usable
   `GEN_CLASS`; use the DRA's own `ORIG_CLASS` there. `track` dominates the
   provincial and resource-road layers.
6. **BEAD layers are weak data.** BEAD (Boreal Ecosystem Anthropogenic
   Disturbance, Environment and Climate Change Canada) was digitized by hand
   from Landsat imagery (2008 to 2010 and 2015, 30 m). The authors added only
   its `road` features to MB and NT where resource roads were missing, after
   visual checks, and labelled them all resource/recreation. That is
   lower-precision, single-date data.
7. **The authors' manual additions can be isolated** for NB, where the roads
   digitized from imagery are tagged separately. It is the only place the
   manual step is tagged.

## Implications for the pipeline

- **Validation scope.** Table 4 covers only BC, AB, ON, QC and NS, and the
  authors' roadless layers are not published, so each jurisdiction needs its
  own check. For the other eight, compare against the merged layer's source
  mix, not against Table 4.
- **Update effort differs by jurisdiction.** BC and NS are one dominant
  source. AB, SK, MB, ON and QC need two to six. A scripted update should be
  built per jurisdiction around a source list, as the metadata's priority
  table already is.
- **Candidate OSM test region.** NL has a large OSM share, a small network and
  a close NRN match, so it is a cheap place to test an OSM plus NRN pipeline
  end to end. It is not in Table 4.

## Open questions

- Why NRN in NT and NU does not match the paper's NRN totals.
- Whether the BC and ON shortfalls against the paper come from the merge or
  from a different download of the source.
- Three Table 4 cells (AB OSM and ABHFP roadless area, ON GRIP roadless area)
  are missing leading digits in the PDF itself. Reconstructed values are in
  `07_osm_prototype_four_provinces.md`.
