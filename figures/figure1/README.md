# Figure 1: publication counts and selected methodological developments

## Counting

The fixed 805-entry corpus supplies all publication counts. Each entry contributes once to its indexed year and unique primary family. Topic tags can overlap; their counts support marker selection and do not form another partition of the corpus.

`data/corpus_805.csv` identifies the publications. `output/annual_counts.csv` gives year/family totals. `data/topic_counts.csv` defines the topics and counts, while `data/topic_support.csv` records membership and technical evidence for each entry.

## Markers

`data/marker_rationales.csv` gives a separate explanation for every displayed marker: contribution, topic sizes, early/influential/emerging role, venue and stored citation evidence, relevant material evidence and indexed year. Labels highlight selected developments within the corpus.

The ordinary topic-size guideline is at least 35 entries. Selection considers a credible early contribution and/or an influential mechanism advance, supported by relevant content and recognized venue or citation evidence. Distinct technical roles guide the choice among nearby developments. The neural-dynamic field marker is an explicit small-family mechanism exception. Recent visual/sequence generation uses technical content, venue and validation alongside its shorter citation history.

The public `data/citation_snapshot.csv` exposes the stored per-publication citation fields and matching source EIDs/fingerprints where available. Counts are archived observations. Blank counts remain unavailable.

## Drawing

The figure retains six family colors, the historical timeline and annual bubble rows. Empty year/family cells have no bubble. A positive count n has radius `3 + 8*(n-1)/32`; the largest observed cell is 33 and the maximum radius is 11. Radius is linearly scaled, not bubble area. Marker dates and bubbles both use indexed years.

Run `python build_figure1.py` with its requirements to reconstruct the vector PDF. The statistical membership and marker decisions are stored separately from plotting coordinates. The manuscript may discuss a mature journal representative while the historical marker refers to an earlier corpus publication; the marker table names the exact publication used.
