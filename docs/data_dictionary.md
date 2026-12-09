# Data fields

## Retrieval and eligibility

`Record ID` follows the original Scopus export order. The original CSV preserves its exported title, abstract, authors, year, DOI and publication link. The final eligibility table records a corpus link or an exclusion/identity reason for each record.

`Retained corpus IDs` identifies the corresponding eligible entries. `Source evidence IDs`, material identities, fingerprints, evidence types and page locators identify the basis of the final decision. Blank exclusion fields accompany retained corpus links. Bibliographic aliases and source copies are linked through stable IDs.

## Eligible corpus

`data/03_corpus_805_evidence.csv` identifies each retained entry's actual material, matched database records, evidence basis, article pages and source fingerprint. Figure data use the same `Assessment ID`. `Year` is the indexed publication/issue year.

## Representative studies

`narrative/selected167.csv` gives each study's primary category, main and cited manuscript sections, concise planning feature (`contribution_en`), article-evidence pages, source fingerprint and publication URL.

`narrative/selection805_to167.csv` records corpus membership and the `selected` flag. Selected rows also identify the primary manuscript section.

## Figure data

Figure 1 topic tags may overlap; each publication has one primary family. Marker notes identify the exact publication, technical feature, historical role and supporting topic/citation data.

Figure 2 uses one credit per distinct author per publication. Ranks follow descending publication count, then display name and identity for ties. Name labels require three publications. Normalized identities retain the documented source variants and supporting publication IDs.
