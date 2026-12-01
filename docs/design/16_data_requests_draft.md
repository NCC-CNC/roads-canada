# Data requests: SK, PEI, NB and MB forestry

Status: the SK, PEI and NB requests below were emailed by the project owner on
2026-12-01; no replies yet. The NB text below is summarized: class codes and
figures from the private compilation are withheld (issue #32). These cover the jurisdictions
where we have only OSM and the NRN, or where a class field is unexplained (see
note 15). All contacts are unverified: SK is from note 17; PEI is the general
Forests inbox found by web search on 2026-12-01 (phone 902-368-6450; the
department name differs between pages, so the email does not use it); NB is the
open data address on the Forest Roads page at `donnees.iriu.ca`.

Common opening for all three:

> My name is [name], [title] at the Nature Conservancy of Canada. We are
> updating a national estimate of how much of Canada is more than 1 km from a
> road, which conservation planners use. The method was first published in
> Poley et al. 2022 (Conservation Science and Practice), and we are making it
> easier to refresh.

## Saskatchewan (sent 2026-12-01 to `egis@gov.sk.ca`)

Subject: Request for Saskatchewan forest access and resource road data (roadless area mapping)

Body, after the common opening: For Saskatchewan we used the public ROADSEG
layer and OpenStreetMap. Both miss forestry and resource roads in the north.
The earlier study used a Saskatchewan roads layer from the provincial human
footprint work, built from a "State of the Forest" linear feature file, and we
found no public copy. Is a current version, or another forest access or
resource road layer, available for research use? Information on its licence,
its edition date and whether it carries a class or status field would help.
We would credit the source and share the finished figures. If this is the
wrong contact, please point us to the right group.

## Prince Edward Island (sent 2026-12-01 to `forests@gov.pe.ca`)

Subject: Request for PEI forest roads data (roadless area mapping)

Sent with a request to route it to the Resource Inventory and Modelling Section
of Forests, Fish and Wildlife.

Body, after the common opening: For PEI we used the NRN, the provincial
centreline layer and OpenStreetMap. They miss forest and woodlot roads. The
earlier study used a PEI forest roads layer from the provincial environment
department, and we found no public copy. Is a current version available for
research use? Information on its licence, its edition date and whether it
carries a class or status field would help. We would credit the source and
share the finished figures.

## New Brunswick (sent 2026-12-01 to `opendatadonneesouvertes@snb.ca`)

Subject: Question about the Forest Roads dataset: class codes and logging roads (CODE field)

Sent to the Forest Roads open data contact. The public layer is geometry only.
Body, after the common opening:

1. Whether the class codes on the Forest Roads layer are as understood from
   the earlier study, including logging roads inside harvest blocks and roads
   digitized by that study's authors, and whether the class field can be
   shared.
2. Whether those logging roads are in active use, or seasonal, closed or
   overgrown, since counting them changes the NB roadless share a great deal.
3. Whether a status or year field exists.

We would credit the source and share the finished figures.

## Manitoba forestry roads (no contact found)

Manitoba is covered by the 20k transportation layer plus BEAD (note 14). That
layer is a fixed 2009-vintage edition. If a Manitoba forestry or resource road
layer exists, a request to the provincial forestry branch would improve it.
The right contact still has to be found before a draft can be written.

## Notes for the sender

- Ask for the licence in writing, since reuse terms decide whether results can
  be published.
- Store any reply in `docs/design/` and note the edition date in the loader.
