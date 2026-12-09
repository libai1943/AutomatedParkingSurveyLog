# Figure 2: authorship in the 805-entry corpus

`data/publication_authorship.csv` gives every publication's normalized byline. `data/author_publication_ranking.csv` lists all authors, frequencies and supporting publication IDs; `data/author_frequency_distribution.csv` gives the frequency distribution. `data/coauthor_edges.csv` records each pair's joint publications.

One distinct author receives one credit per publication. Authors with at least three publications receive name labels. All coauthors in connected components containing a named author remain visible. Node area represents publication count and edge width represents joint-publication count. Positions form a loose constellation of collaboration groups for readability; layout coordinates have no analytical, institutional or geographic meaning.

Display names use given names before family names. Supported full names, middle initials and indexed variants are linked in `data/authorship805.json`; unresolved homonyms remain distinct.

`draw_network.py` reconstructs the PDF and SVG from the data and frozen final coordinates in `data/figure_layout.json`. Requirements are listed in `requirements.txt`. The complete graph and display statistics are in `data/network_statistics.json`.
