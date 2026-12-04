# WRF-SFIRE: research and citation context

The bibliography traces the WRF, spread-law and coupled-fire foundations. Descendant work spans fuel moisture, data assimilation and smoke; these capabilities must be tied to the selected code and configuration.

## Reviewed starting points

- [WRF-SFIRE upstream](https://github.com/openwfm/WRF-SFIRE)
- [OpenWFM context](https://wiki.openwfm.org/wiki/WRF-Fire)
- [2011 model description](https://doi.org/10.5194/gmd-4-591-2011)

## Seed publications

These are the explicit starting works for the network below. They include model
descriptions and selected later applications or evaluations, where listed.

- [Coupled atmosphere-wildland fire modeling with WRF 3.3 and SFIRE 2011](https://doi.org/10.5194/gmd-4-591-2011) — Jan Mandel; Jonathan Beezley; Adam Krzysztof Kochanski (2011).
- [Recent advances and applications of WRF–SFIRE](https://doi.org/10.5194/nhess-14-2829-2014) — Jan Mandel; Sima Amram; Jonathan Beezley; Guy Kelman; Adam Krzysztof Kochanski; Volodymyr Y. Kondratenko; Barry Hugh Lynn; B. Regev; Martin Vejmelka (2014).

## Search scope and coverage

Source review: **2026-12-04**. Metadata retrieved: **2026-12-04T18:27:27.878324+00:00**.

Discovery used model names, developer documentation and primary publication titles.
The reproducible citation search resolves the listed seeds in OpenAlex, retrieves
their indexed references, and pages through every result of `filter=cites:SEED_ID`.
Crossref DOI lookups additionally preserve deposited reference lists in the JSON.

| Seed | OpenAlex references | Crossref deposited references | Citing records captured / query total |
| --- | ---: | ---: | ---: |
| [2011 · W1483839007](https://openalex.org/W1483839007) | 42 | 49 | 408 / 408 |
| [2014 · W2014204660](https://openalex.org/W2014204660) | 52 | 64 | 155 / 155 |

Across these seeds: **82 distinct indexed references**,
**475 distinct indexed citing works**, and **656 directed citation edges**.

This is a **one-hop citation neighborhood**, not an exhaustive bibliography of the
model or a recursive expansion of every cited paper. Zero references means no
references were supplied by that index, not that the source has no bibliography.
OpenAlex headline citation counts may differ from its retrievable query results;
both values are retained in the snapshot. Non-DOI reports, manuals, unresolved
references and recently published works may be missing. Crossref references are
deposits and are not all resolved to OpenAlex graph nodes.

Citation links are index assertions. They do not establish that a paper used the
simulator, independently validated it, or endorsed its performance. Check the
original source and tested configuration before using a work as scientific evidence.

## Download the complete captured records

- [Indexed references (CSV)](research/references.csv)
- [Indexed citing works (CSV)](research/citing-works.csv)
- [Seeds, works, directed edges, counts and Crossref reference deposits (JSON)](research/citation-network.json)

The CSVs contain all unique OpenAlex works captured in each direction; the JSON
preserves which seed cites, or is cited by, each work. Crossref-only reference
strings appear in the JSON rather than being silently omitted or guessed.

## A sample of recent citing literature

The following is an automatically selected discovery sample of up to eight records,
ordered by publication year and title. It is not a quality ranking or a manually
verified list of model applications. The downloads retain the complete captured set.

- [vegFireFOAM v1.0: a Lagrangian vegetation-fire spread module for OpenFOAM](https://doi.org/10.5194/egusphere-2026-4837) — Yujia Sun; Lin Jiang (2026).
- [Wind and Slope Effects on Wildland Fire Spread: A Review of Experimental, Empirical, Mathematical, and Physics-Based Models](https://doi.org/10.3390/fire9030100) — Suhaib M. Hayajneh; Mohammad I. Alzghoul; Jamal Naser (2026).
- [Wildfire-power grid interactions: Feedback, impacts, monitoring, modeling, and mitigation strategies](https://doi.org/10.1016/j.rser.2026.116817) — Jiafu Mao; Yuefeng Hao; Grant Buster; Xiaojun Shi; Mingzhou Jin; Fangxing Fran Li; Peter E. Thornton (2026).
- [Wildfire digital twins: a paradigm shift from monitoring systems to intelligent decision infrastructures](https://doi.org/10.1080/17538947.2026.2738488) — Chaowei Yang; Anusha Srirenganathan Malarvizhi; Qunying Huang; Manzhu Yu; Rakshita Chidananda; Mohammad Pourhomayoun; Joe Roberts; George W. Chang; Sina Hasheminassab; Grace Llewellyn; Olga V. Kalashnikova (2026).
- [Wildfire Spread Forecasting With Deep Learning](https://doi.org/10.1109/access.2026.3679978) — Nikolaos Anastasiou; Spyros Kondylatos; Ioannis Papoutsis (2026).
- [Wildfire Probabilistic Risk Assessment: Methodology and Applications in Power Utilities](https://doi.org/10.2139/ssrn.7422683) — Tarannom Parhizkar; Ali Mosleh (2026).
- [Wildfire Perimeters Align with Topographic Ridge Lines: A Null Model Benchmark for Fire-Spread Modelling in 118 Korean Wildfires (2018–2025)](https://doi.org/10.3390/fire9060247) — J H Choi; Heemun Chae (2026).
- [Weakened downslope winds and slower simulated nighttime spread of the Camp Fire under warming](https://doi.org/10.21203/rs.3.rs-11020281/v1) — Weichen Liu; Stefan Rahimi; Maria E. B. Frediani; Benjamin James Hatchett; Chad W. Thackeray; Ertuǧrul Taciroğlu; Fanghe Zhao; Alex D. Hall; Karandeep Singh; Timothy Juliano (2026).

## Reuse and refresh

OpenAlex supplies its metadata under [CC0](https://docs.openalex.org/additional-help/faq).
Crossref bibliographic metadata is generally reusable; deposited reference strings
may have third-party terms. Article full text, figures, simulator code and model
datasets retain their own rights. No article full text or model data is included.

The reviewed seed catalog and explicit refresh script live in the
[administration repository](https://github.com/Burnament/administration-).
See its `docs/model-catalog.md` for the command, coverage gaps and review procedure.
Refresh does not run during site builds. [Model assumptions and integration status](model.md)
remain separate from bibliographic discovery.
