# Interpretation Lives in Disagreement: MIDI Quantification and Disagreement Maps of Piano Performance

A Case Study of Ten Performances of Chopin's Ballade No. 1

**Ling Chen** （陈凌宇） · Fujian Vocational College of Art · cly070625@gmail.com

Using ten performances of Chopin's Ballade No. 1, Op. 23 from the MAESTRO dataset, this paper measures inter-performer disagreement in tempo and dynamics measure by measure, draws a "disagreement map", and proposes a three-layer framework of measurability for interpretation. A Chinese edition is included.

- Paper (English): [paper-en.md](paper-en.md) / [paper-en.pdf](paper-en.pdf)
- 论文（中文）: [paper-cn.md](paper-cn.md) / [paper-cn.pdf](paper-cn.pdf)
- Per-measure data: [data/ballade1-analysis-v2.json](data/ballade1-analysis-v2.json)
- Figures: data/fig1-dn.png, data/fig2-dn.png, data/fig3-dn.png (English-labeled: data/fig1-en.png, fig2-en.png, fig3-en.png)
- Code: code/ (score alignment, disagreement indices on relative measure durations, within-section permutation tests, exact-enumeration subsampling intervals, max-T multiplicity control, hold-out validation)
- Hold-out validation: all eight MAESTRO recordings of Ballade No. 4, Op. 52 (2006-2017) — data/holdout-ballade4.json, data/figA-holdout-ballade4.png; see the paper appendix.

Data sources: MAESTRO v3.0.0 (CC BY-NC-SA 4.0); score MIDI: Mutopia Project ChopinFF/O23 and the Ballade No. 4 score (CC BY-SA 4.0).

License: CC BY 4.0. AI collaboration disclosure: see the first page of the paper.

Archived at Zenodo: [10.5281/zenodo.25504151](https://doi.org/10.5281/zenodo.25504151) (concept DOI: 10.5281/zenodo.25504150). Also deposited at Humanities Commons: [10.17613/7zm6f-ksz77](https://doi.org/10.17613/7zm6f-ksz77) (concept DOI: 10.17613/tnx97-mj992).
