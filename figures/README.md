# Evidence behind Figures 1, 2 and 8

Figures 1 and 2 describe the **805 eligible publications**. [Figure 8](#figure-8) summarizes the validation evidence in the **167 studies** reviewed in detail.

## Figure 1

- [Publication membership](figure1/data/corpus_805.csv): year and unique primary family for every entry.
- [Annual counts](figure1/output/annual_counts.csv): the complete bubble data.
- [Topic definitions and counts](figure1/data/topic_counts.csv) and [paper-level topic evidence](figure1/data/topic_support.csv): the methodological inventory.
- [Marker rationales](figure1/data/marker_rationales.csv): a separate technical/historical explanation for every displayed label.
- [Citation extract](figure1/data/citation_snapshot.csv): stored citation fields and source correspondence.
- [Construction notes](figure1/README.md) and `figure1/build_figure1.py`: counting, selection and exact radius scaling.

Each publication contributes once to its primary-family/year cell. Topic tags can overlap. The usual topic-size guideline is 35 entries, with the documented field-propagation exception and emerging-work treatment. Publication years use the indexed year. Positive bubble radii follow `3 + 8*(n-1)/32`.

## Figure 2

- [Publication bylines](figure2/data/publication_authorship.csv): normalized identities attached to every corpus entry.
- [Complete author ranking](figure2/data/author_publication_ranking.csv) and [frequency distribution](figure2/data/author_frequency_distribution.csv): every author's count and supporting publications.
- [Identity evidence](figure2/data/authorship805.json): original variants, consolidated identities and the basis for identity actions.
- [Coauthor edges](figure2/data/coauthor_edges.csv), [network statistics](figure2/data/network_statistics.json), and [drawing notes](figure2/README.md): all pair counts and display rules.

Each distinct author receives one credit per publication. Authors with at least three publications receive name labels; all coauthors in the associated connected components remain visible as nodes. Hidden components remain in the complete data. Names use given-name-before-family-name order, with supported middle names/initials and distinct unproven homonyms. Node area encodes publication count and edge width encodes shared publications.

The [evidence workbook](../workbooks/review_evidence.xlsx) includes marker explanations and the full author ranking. `python scripts/verify_figures.py` and `python scripts/verify_evidence.py` check memberships, counts and the published reading copy.

## Figure 8

The [chart](figure8/validation-statistics.pdf) counts physical tests, simulated execution, runtime reporting and repeated trials. Each indicator has the same denominator of 167 studies. The [study records](../narrative/validation167.csv) give the four codes, source pages, evidence notes and publication links.

The [workbook](../workbooks/validation167.xlsx) recomputes all counts and percentages. See the [coding guide](../docs/data_dictionary.md#figure-8) and [summary table](../README.md#figure-8). Run `python scripts/verify_validation.py` from the repository root to reproduce the table.
