# Automated Parking Survey Log

**13,561 → 805 → 167**

This repository documents the Scopus search and the selection of studies for the automated parking survey. [Figure 1](#figure-1) traces planning methods and [Figure 2](#figure-2) maps coauthorship across 805 eligible publications. [Figure 8](#figure-8) summarizes the experimental evidence reported in the 167 studies reviewed in detail.

| Set | Contents | Records |
|---|---|---|
| **13,561** | Original database records and final eligibility decisions | [Original CSV](data/01_scopus_raw_13561.csv) · [Final decisions](data/02_final_eligibility_13561.csv) |
| **805** | Eligible corpus, evidence locators and primary categories | [Corpus list](figures/figure1/data/corpus_805.csv) · [Corpus evidence](data/03_corpus_805_evidence.csv) |
| **167** | Representative studies and their validation evidence | [Study features and manuscript sections](narrative/selected167.csv) · [Membership flags](narrative/selection805_to167.csv) · [Figure 8 records](narrative/validation167.csv) |

[The evidence workbook](workbooks/review_evidence.xlsx) brings together final eligibility, selected-study features, corpus membership, Figure 1 markers, and author frequencies. The [Figure 8 workbook](workbooks/validation167.xlsx) pairs a filterable study list with formulas for all counts and percentages.

## Search

The search was executed in **Scopus Documents on 16 November 2026 (Asia/Shanghai)**, with English-language and document-type filters and no publication-year bound. The original export and exact query are preserved with their fingerprints in [the snapshot manifest](search/snapshot_manifest.json).

<details>
<summary>Complete executed Scopus Advanced Search expression</summary>

```text
(
(
  TITLE((autonom* OR automat* OR robot*) W/3 parking)
  OR TITLE-ABS-KEY(
    (parking OR unparking) AND
    (
      (((path* OR trajector* OR motion OR maneuver* OR manoeuv*) W/5 (planning OR planner* OR optim* OR generat* OR construct* OR smooth*)) OR "steering function*" OR "steering method*" OR (steer* W/3 (nonholonomic OR "non-holonomic")) OR (("collision avoidance" OR "obstacle avoidance") AND optim*))
      OR ((parking W/3 (planning OR planner* OR maneuver* OR manoeuv*)) AND (autonom* OR automat* OR robot* OR "unmanned ground vehicle*"))
      OR ((control* OR navigat* OR fuzzy) AND (steer* OR kinematic* OR nonholonomic OR "non-holonomic" OR path* OR trajector* OR maneuver* OR manoeuv* OR movement* OR route* OR dock* OR pose OR posture))
      OR (("reinforcement learning" OR "imitation learning" OR "end-to-end") AND (action* OR polic* OR steer* OR motion OR trajector*))
    )
  )
)
OR
(TITLE-ABS-KEY((vehicle* OR car OR cars OR automobile* OR "mobile robot*" OR "wheeled robot*" OR "autonomous system*" OR {driving}) AND (((path* OR trajector* OR motion OR maneuver* OR manoeuv*) W/5 (planning OR planner* OR optim* OR generat* OR construct* OR smooth*)) OR "steering function*" OR "steering method*" OR (steer* W/3 (nonholonomic OR "non-holonomic")) OR (("collision avoidance" OR "obstacle avoidance") AND optim*)) AND (nonholonomic OR "non-holonomic" OR "car-like" OR carlike OR Ackermann)) OR (TITLE(planning OR planner* OR maneuver* OR manoeuv* OR ((path* OR trajector* OR motion) W/3 (optim* OR generat* OR construct* OR smooth*)) OR "collision avoidance" OR "obstacle avoidance" OR "steering function*" OR "steering method*") AND TITLE-ABS-KEY((vehicle* OR car OR cars OR automobile* OR "mobile robot*" OR "wheeled robot*" OR "autonomous system*" OR {driving}) AND (((path* OR trajector* OR motion OR maneuver* OR manoeuv*) W/5 (planning OR planner* OR optim* OR generat* OR construct* OR smooth*)) OR "steering function*" OR "steering method*" OR (steer* W/3 (nonholonomic OR "non-holonomic")) OR (("collision avoidance" OR "obstacle avoidance") AND optim*)) AND (nonholonomic OR "non-holonomic" OR "car-like" OR carlike OR Ackermann OR kinematic* OR kinodynamic* OR curvature OR geometr* OR "steering angle*" OR "steering rate*" OR "turning radius" OR confined OR narrow OR tight OR unstructured OR clutter* OR "free space" OR dock* OR hitch* OR revers* OR backward* OR configuration* OR nonstationary OR ({dynamics} AND (uncertain* OR sensing OR safety))))))
)
AND LANGUAGE(english)
AND (DOCTYPE(ar) OR DOCTYPE(cp) OR DOCTYPE(ch) OR DOCTYPE(re))
AND NOT (
  TITLE(aerial OR UAV* OR drone* OR quadrotor* OR quadcopter* OR multirotor* OR "unmanned aircraft" OR airspace OR spacecraft OR satellite* OR "space rendezvous" OR lunar OR planetary OR orbiter* OR orbit* OR landing OR rocket* OR missile* OR "underwater vehicle*" OR "underwater robot*" OR AUV* OR UUV* OR USV* OR vessel* OR ship OR ships OR tugboat* OR maritime OR marine OR "robotic arm*" OR "robotic manipulator*" OR humanoid* OR quadruped* OR biped*)
  AND NOT TITLE(parking OR unparking OR "ground vehicle*" OR "wheeled robot*" OR "mobile robot*" OR car OR cars OR automobile* OR Ackermann OR "car-like" OR rover*)
)
```

</details>

The plain-text expression is [scopus_query.txt](search/scopus_query.txt). The [retrieval workbook](workbooks/01_retrieval_13561.xlsx) is a reading copy of the original CSV.

## Eligibility: 13,561 to 805

The scope is substantive generation of low-speed, rest-to-rest terminal parking motion for rigid nonholonomic ground vehicles. Qualifying outputs include paths, trajectories, maneuver sequences and motion-generating commands, including rule-based, feedback-generated and end-to-end constructions. Titles and abstracts are examined together with available methods, results and figures where needed.

Exclusions concern unrelated scenarios or vehicle structures, parking management or perception alone, coarse access routing, ordinary road motion without terminal parking, reference tracking without a substantive motion-generation contribution, reference generation used solely to support tracking without a planning contribution, confirmed non-English articles, and duplicate or unresolved bibliographic identities. Each non-retained record has a specific reason in the final decision table. Source identities, evidence types, page locators and fingerprints are recorded alongside the final data.

## Representative studies: 805 to 167

Representative studies were selected for distinctive planning mechanisms and their role in explaining methodological development. Coverage spans the six families and their important subbranches, with balance reflecting technical diversity. For closely related contributions from the same author team, the more characteristic and informative work was preferred. A mature journal article was preferred when it developed and represented the corresponding conference contribution.

Each selected study has a concise technical-feature note and its manuscript section in [selected167.csv](narrative/selected167.csv). The same study IDs link these features to the [validation records](narrative/validation167.csv) for Figure 8.

## Figure 1

[Publication membership](figures/figure1/data/corpus_805.csv), [annual counts](figures/figure1/output/annual_counts.csv), and [paper-level topic evidence](figures/figure1/data/topic_support.csv) support the six-family timeline and bubble rows. Each publication contributes once to its indexed year and primary family.

[Marker notes](figures/figure1/data/marker_rationales.csv) give each label's mechanism, historical role, topic support and venue/citation evidence. The usual topic-size guideline is 35 entries, with the documented small-family and emerging-method considerations. [Construction notes](figures/figure1/README.md) specify the radius scale and reconstruction procedure.

## Figure 2

[Publication bylines](figures/figure2/data/publication_authorship.csv) support the [complete author ranking](figures/figure2/data/author_publication_ranking.csv), [frequency distribution](figures/figure2/data/author_frequency_distribution.csv), and [coauthor edges](figures/figure2/data/coauthor_edges.csv). One publication gives one credit to each distinct author.

Authors with at least **three** publications receive name labels. All coauthors in their connected components remain visible as nodes. The complete ranking includes all normalized author identities and their supporting publication IDs. [Identity data](figures/figure2/data/authorship805.json) preserve supported name variants. [Drawing notes](figures/figure2/README.md) describe the layout and visual encoding.

## Figure 8

[Study records (CSV)](narrative/validation167.csv) · [Filterable workbook (Excel)](workbooks/validation167.xlsx) · [Figure 8 (PDF)](figures/figure8/validation-statistics.pdf) · [Coding guide](docs/data_dictionary.md#figure-8)

Each of the **167 representative studies** contributes one observation to each row. Percentages use all 167 studies, including those with unclear reporting. A study can contribute evidence to several indicators.

| Indicator | Reported | Absent | Unclear |
|---|---:|---:|---:|
| Physical tests | 72 (43.1%) | 92 (55.1%) | 3 (1.8%) |
| Execution simulation | 70 (41.9%) | 76 (45.5%) | 21 (12.6%) |
| Runtime reporting | 101 (60.5%) | 35 (21.0%) | 31 (18.6%) |
| Repeated trials | 82 (49.1%) | 47 (28.1%) | 38 (22.8%) |

Each record identifies the study, describes its experiments, and points to the relevant pages and publication. **Reported** means the paper documents the item. **Absent** means the paper gives no report of it. **Unclear** means the description leaves its status uncertain.

To check a count, filter the corresponding column on the **Studies** sheet. For example, filtering **Execution simulation** to **Reported** gives 70 studies. The evidence notes explain how the authors evaluated tracking or vehicle response. The **Summary** sheet computes the four distributions from the complete study list.

## Verification

```bash
python scripts/verify.py
```

Run `python scripts/verify_validation.py` to reproduce the Figure 8 table alone. The full verifier checks membership, exclusion fields, evidence locators, figure statistics, spreadsheet values and source fingerprints. [Field definitions](docs/data_dictionary.md) explain the data columns; [SHA256SUMS.txt](audit/SHA256SUMS.txt) identifies the published files. Source-paper full texts and access credentials are not distributed.
