# Evidence behind Figures 1 and 2

Both figures use the fixed **805-entry corpus**. The manuscript's **167-study** selection provides detailed discussion while the broader corpus supplies the statistical map.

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
