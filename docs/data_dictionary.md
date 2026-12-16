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

## Figure 8

[`narrative/validation167.csv`](../narrative/validation167.csv) contains one row per representative study. Join it to [the study list](../narrative/selected167.csv) on `id`. Each indicator uses the paper as its unit of analysis, irrespective of how many vehicles, scenarios or runs the authors describe.

| Field | Interpretation |
|---|---|
| `id`, `year`, `title`, `official_url` | Stable study identifier, indexed year, title and DOI or Scopus link. |
| `physical_test` | Physical execution or demonstration on hardware, including scaled vehicles and other robotic platforms. The note identifies the platform and the scope of the demonstration where relevant. |
| `execution_simulation` | Simulated tracking or plant response to the planned motion. A path plot or integration of the planning model alone does not establish simulated execution. |
| `runtime_reported` | Numerical computation time for planning or a planning component. The note distinguishes computation from maneuver duration, controller sampling periods and offline training. |
| `repeated_trials` | Multiple trials or repeated computational checks. The notes identify what was repeated, including cases with limited information on the number of trials. Internal solver iterations alone do not count as trials. |
| `evidence_pages` | Semicolon-separated page numbers in the source PDF, counting the first page as 1. These locate the validation evidence and can differ from the method pages in the study list. |
| `evidence_scope` | Study-specific description of the tests, measurements and qualifications behind the four codes. |

Use **Reported** for a documented item, **Absent** for an item with no report in the study, and **Unclear** when the description is insufficient to decide. These codes describe reporting. For example, a test platform photograph alone leaves execution uncertain. A runtime observation may describe one component of the planner. The evidence note preserves these distinctions.

The [workbook](../workbooks/validation167.xlsx) adds the survey reference number in `Ref.` for lookup. `Study ID` remains the join key across files. The Summary sheet counts the three codes for each indicator and divides each count by the row total of 167. Percentages are rounded to one decimal place for display. [The verification script](../scripts/verify_validation.py) checks the source records, study membership, calculated cells and displayed table.
