# Interpretation Lives in Disagreement: MIDI Quantification and Disagreement Maps of Piano Performance

**A Case Study of Ten Performances of Chopin’s Ballade No. 1**

**Ling Chen**

Fujian Vocational College of Art · cly070625@gmail.com

> AI collaboration statement: The research question, study design, argument, and conclusions are the author’s responsibility. Data analysis, statistical computation, and drafting were carried out with the assistance of AI tools (Muse, DeepSeek); the author checked every numerical result; third-party AI review comments were addressed one by one. No AI is listed as an author; the author takes full responsibility for the paper.

English edition translated from the revised Chinese manuscript; all figures were relabeled in English.

## Abstract

Quantitative studies of piano performance have mostly described performers’ average tendencies or grouped them into strategy types. This paper changes the object of measurement to disagreement among performers: peaks that survive noise screening are treated as candidate sites of individual decision-making, and the title’s claim is used only in this limited sense. The material is ten competition performances of Chopin’s Ballade No. 1, Op. 23, from MAESTRO. Each performance MIDI is aligned to a score MIDI by pitch sequence, and normalized measure duration and normalized key velocity are computed measure by measure. The coefficient of variation across the ten performers then gives a disagreement score for each measure, producing a disagreement map for mm. 1–258. Disagreement is not scattered noise: the speed profile has a lag-1 autocorrelation of 0.54 (permutation p < 0.001), and high points cluster. Descriptive tempo peaks appear at the close of the introduction, in transitions before new themes, in developmental build-ups, and at the end of the coda. After three screens—density residuals, subsample position robustness, and non-sparse measures—the tempo candidates in Table 4 are mm. 4–7, 101–103, 201–203, and 249–256, and the dynamic candidates are mm. 28–33, 76–80, and 199–201. Under max-T multiplicity control, m. 251 is the only measure to reach significance (FWER p = 0.006). Speed disagreement in the three measures before a section boundary is higher than elsewhere (mean difference 0.029; within-section permutation p = 0.014; circular permutation p = 0.078); after controlling for average stretching, the difference falls to 0.010 (p = 0.085), so much of the association is confounded with stretch. The window was chosen post hoc, and the association is exploratory. The raw density–dynamic correlation (ρ = −0.57) is largely explained by sampling-variance artifacts (null-model p = 0.006) and is not taken as direct evidence of textual constraint; the density–tempo correlation (ρ = −0.26) depends on the permutation scheme (within-section p < 0.001; circular p = 0.107). Applying the same pipeline to eight performances of Ballade No. 4 reproduces both clustering and the negative density correlations. The contribution is a measurement object and a noise-screening protocol, not a new theory of interpretation; the conclusions are limited to competition performances. A three-layer framework of measurability sets out what MIDI quantification can and cannot explain.

**Keywords:** piano performance; interpretation; MIDI quantification; disagreement map; Chopin Ballade No. 1; performance measurement

## 1. The “Average-Value” Habit in Interpretation Research

Piano teaching and evaluation are full of judgments that are hard to put into words: “this phrase needs more breath,” “sink a little deeper here,” “the timing of the coda is controversial.” These judgments concern the core of interpretation, yet they have long remained in the realm of experience: a teacher can say them, a student may not know how to receive them, and evaluators find it difficult to check one another’s grounds.

Performance measurement offers an empirical route out of this difficulty. Since Repp’s work on the microstructure of timing (Repp, 1992), researchers have used recordings and MIDI data to turn tempo, dynamics, pedaling, and other performance parameters into measurable quantities, and have used them to discuss interpretation. This line of work has accumulated substantial results: Todd’s (1985) model of phrase arches describes the general tendency to lengthen phrase endings; Repp’s (1998) principal-component analysis of 115 recordings of Chopin’s Étude decomposed timing treatment into four strategy types; Widmer and Goebl (2004) surveyed computational models of expressive performance; and more recent large-scale studies have re-examined these classic hypotheses on corpora of hundreds of hours (Hu et al., 2026).

These studies share one feature: they mostly measure average tendencies or strategy types—what performers “usually” do and which categories they fall into. Averages answer questions about commonality, but interpretation often resides precisely in differences: why does one performer pause here while another rushes straight through the same passage? Averaging the tempo curves of ten performers averages away interpretation itself.

This paper therefore changes the quantitative object from the average to the distribution of disagreement. It measures, measure by measure, the degree of disagreement among performers, asks where in the score disagreement clusters and what factors modulate it, and uses these results to address a more fundamental question: where in performance does interpretation actually reside? The claim requires qualification. Disagreement is not automatically an interpretive decision; it may also come from technical errors, differences between score editions, alignment errors, and recording conditions. We distinguish interpretive disagreement (differences in performers’ deliberate or habitual treatment) from noise disagreement (differences introduced by measurement and technical factors), and use multiple robustness analyses to control the latter. Under this qualification, the claim is that disagreement peaks retained after noise screening mark candidate sites where individual decision-making is concentrated. In passages where performers are highly consistent, treatment is mainly constrained by the score text and the space for individual decision is small; in passages with pronounced disagreement, the score leaves a gap that performers must fill themselves. The value of quantification therefore lies in locating where these decisions occur, not in replacing auditory judgment with numbers. The title’s phrase “interpretation lives in disagreement” is used only in this limited sense.

This position also responds to the classic critique of quantification. Desain and Honing (1993) pointed out the misleading character of the tempo curve as a representational device; Cook (2013) distinguished “the theorist’s analysis” from “the performer’s analysis.” If quantification measures an average, these criticisms largely hold; if it measures the distribution of disagreement, it measures precisely where performers’ analysis does its work.

## 2. Literature Review

### 2.1. The Classical Line of Performance Measurement

Research on performance timing established the paradigm of quantitative interpretation analysis. Repp (1992), using Schumann’s “Träumerei,” compared the timing microstructures of several performers and proposed a picture in which diversity and commonality coexist; Repp (1998) went further with a principal-component analysis of 115 recordings of Chopin’s Étude in E major, obtaining four timing strategy types and showing that interpretive differences can be decomposed into checkable components. Todd (1985, 1992) proposed, from the theoretical side, models of phrase arches and tempo–dynamic coupling that provide a reference for interpreting tempo curves. Repp (1995) warned that global tempo and timing modulation cannot be measured independently and that measures need normalization; Repp (1996a, 1996b) brought pedal timing and dynamics into quantification. Widmer and Goebl (2004) reviewed the state of computational models of expressive performance; Goebl, Pampalk, and Widmer (2004) used the tempo–dynamic trajectories of six pianists playing six Chopin pieces (the Performance Worm) to show the possibilities of visual comparison.

### 2.2. MIDI and Computational Piano Research

MIDI capture made precise measurement of key velocity and timing possible (Lee, 1989). Goebl, Flossmann, and Widmer (2009) used a complete Chopin corpus recorded on a computer piano for a computational study of hand synchronization, demonstrating a pipeline for automatic alignment and feature measurement on a large corpus. Gu and Raphael (2012) used a switching Kalman filter to model interpretation as a combination of behavioral states and continuous tempo. The MAESTRO dataset (Hawthorne et al., 2019) contains about 200 hours of competition performances recorded on a Yamaha Disklavier, with notes aligned to audio to about 3 ms and with note-level velocity and pedal data, providing a public, checkable, large-scale resource for performance analysis; Hu et al. (2026) re-examined classic timing hypotheses on six MIDI datasets and more than 600 hours of material, finding that several classic conclusions need revision at scale.

### 2.3. Quantitative Critique and Qualitative Perspectives

Desain and Honing (1993) criticized the tempo curve for compressing multidimensional performance decisions into a one-dimensional representation; Cook (2013) argued for performance-centered music analysis and stressed that performers’ bodies and decision processes cannot be replaced by score analysis; Mak’s (2016) ethnographic study of a professional quartet showed that performers talk about musical structure through metaphor and bodily experience; Behan (2021), using Brahms as a case, reviewed performance studies’skepticism about the measurability of structure. Together these works suggest that quantification overclaims if it claims to measure “interpretation itself”; the proper place of quantification needs to be redefined.

### 2.4. This Paper’s Position

Existing quantitative research asks “which types of performer strategy exist” (Repp, 1998) and “whether classic regularities hold in large corpora” (Hu et al., 2026); the quantitative critique asks “whether curve representations mislead” (Desain & Honing, 1993). This paper asks a third question: where the distribution of disagreement lies, what factors modulate it, and where the limits of measurability are. Because the question differs, the conclusions do not overlap with existing studies: a disagreement map neither classifies strategies nor rechecks average regularities; it treats between-performer differences themselves as signal and locates sites where variation is concentrated and survives noise screening. Compared with Repp’s (1992) picture of diversity and commonality, this paper adds a measure-by-measure distribution of disagreement and inference (permutation and subsampling intervals); compared with the single-performance deviation visualizations of the Performance Worm, its object is the dispersion among all performers itself.

## 3. Method

### 3.1. Data

Performance data come from the MAESTRO dataset v3.0.0 (Hawthorne et al., 2019): recordings made on a Yamaha Disklavier during the International Piano-e-Competition, with note-level key velocity (MIDI velocity, hereafter key velocity) and sustain, sostenuto, and soft pedal data. We use all ten performances of Chopin’s Ballade No. 1, Op. 23, in the dataset (Table 1). The piece has ten performances in the dataset and a complete structure (264 measures); its coda timing is also a frequently discussed interpretive question, making it suitable as a methodological demonstration. The reference score is the public Mutopia Project MIDI score (edited by Javier Ruiz-Alma, CC BY-SA 4.0; 5,013 notes, 264 barlines). Performers may use different editions; differences (ornaments, chord sizes, etc.) appear as insertions or skips in alignment, and we control their influence with alignment match rates and robustness analyses (see 3.2 and 4.5).

MAESTRO metadata contain no performer identities. The contestant numbers in the filenames suggest that P2 and P3, both from 2004, may be recordings of the same contestant in different rounds; we treat them as ten performances and report results excluding P3 in the robustness analyses (conclusions unchanged; see 4.5). Because these are competition performances by contestants rather than established concert artists, the conclusions apply to the interpretive disagreement structure of performers with professional training, not directly to the interpretive history of canonical recordings.

### 3.2. Score Alignment and Measure-Boundary Estimation

Each performance’s note sequence (sorted by onset and pitch) is aligned to the score’s note sequence with band-constrained dynamic time warping (DTW): the cost is 0 for equal pitches and 1 otherwise, insertions (ornaments, wrong notes) and skips (omissions) are allowed, and the band is 6% of the sequence length. Each performance has 4,676–4,782 aligned notes, 93.3–95.4% of the 5,013 score notes and 91.9–94.8% of the performance notes.

Measure durations are not estimated from onset-to-onset differences (a missed first onset would contaminate them) but from robust boundaries: a monotone mapping is built from aligned note pairs (score time, performance time), score barlines are interpolated into performance time, and the difference between adjacent boundaries gives the measure duration. The last measures (mm. 259–264) are sparse and involve extrapolation of the mapping; inferential statistics are limited to mm. 1–258, and the final measures are reported descriptively only.

### 3.3. Measures

**Speed proxy.** Relative measure duration, i.e. the measure duration divided by the median measure duration of that performer’s full performance. “Speed disagreement” throughout refers to disagreement in relative measure duration. Duration and speed are reciprocals; CV(duration) and CV(speed) are not strictly equal, and we report the relative-duration definition uniformly.

**Dynamics.** Normalized key velocity, i.e. the mean MIDI velocity of aligned notes in a measure divided by the median velocity of that performer’s full performance, separating overall loudness strategy from local dynamic shaping.

**Degree of disagreement.** For each measure we compute the coefficient of variation (CV = standard deviation/mean) across the ten performers’ relative measure durations (and normalized dynamics). The main text reports unsmoothed measure-level CVs; all inferential statistics use the unsmoothed profiles. A three-measure moving-average version is used only as a robustness check (peak locations agree; see 4.5). Robustness also checks peak locations using a robust CV defined as interquartile range/median.

**Score note density.** The number of notes per measure in the score MIDI, a coarse proxy for the strength of textual constraint. The sampling variance of a measure’s mean dynamics decreases as note count increases, so the density–dynamic disagreement relation may contain a statistical artifact; we control for it with residual analysis (regressing on log density and taking residuals) and report whether peaks survive control.

**Structural boundaries.** The sections are Introduction (1–7), Theme 1 (8–35), Transition (36–67), Theme 2 (68–93), Development: thematic transformation (94–125), Development: active (126–165), Return of Theme 2 (166–193), Return of Theme 1 (194–207), and Coda (208–264). The division follows tempo and expression markings in the score (Table 2); under a ±1-measure perturbation of boundaries, the direction of the boundary effect is unchanged (mean difference 0.021–0.045). The primary boundary window is the three measures before each section’s first measure (excluding the first measure itself); windows that include the first measure and alternatives such as −1/−2/−5 measures are reported as sensitivity analyses. This window was fixed only after we found no effect for the first measure itself, so it is an exploratory choice; below we present its uncertainty with subsampling intervals and window sensitivity, without confirmatory claims.

### 3.4. Statistical Inference

Measure-level observations are autocorrelated (adjacent measures, same performer, same section), so naive p values are too small; the disagreement profiles are also section-wise nonstationary (section means 0.086–0.213), and the stationarity assumption of circular-shift permutation does not hold. We use the following inferential framework.

**(1) Within-section permutation test (primary).** Labels or order are shuffled within sections (5,000 permutations), preserving section-level structure; this is used for boundary effects and density correlations. Circular permutation is reported as a control.

**(2) Subsampling intervals.** We draw 7 of 10 performers without replacement (all 120 subsets of C(10,7) enumerated; central percentile interval). Conventional and Bayesian bootstrap percentile intervals are systematically downward-biased for the CV (the bias-correction parameter z<sub>0</sub> reaches 0.5–1.6 in these data); subsampling avoids repeated individuals pushing dispersion down. Subsampling intervals describe stability across subsets, not confidence intervals for a population; below and in the figures we call them subsampling intervals.

**(3) max-T multiplicity control.** The null distribution is generated by permuting performers’ log-duration deviations within sections, with the maximum de-meaned disagreement across the piece as the statistic; the null preserves section means and performer overall levels, and is therefore conservative. We emphasize effect sizes and intervals over p values; post hoc analytic choices (the boundary window) are marked exploratory.

Pedal data differ markedly across recording years (about 4,800–5,300 pedal events per performance in 2004, 2013, and 2015; 7,400–7,800 in 2011; 8,721 in 2017), so we do not use them for cross-performer disagreement inference; year-batch effects in the speed and dynamic measures are checked with year subsamples (see 4.5).

## 4. Results

### 4.1. Global Differences

The ten performances last from 503.2 to 590.0 s, with the slowest 17.2% longer than the fastest; mean key velocity ranges from 59.7 to 70.5. Even within the same competition and the same kind of Disklavier recording conditions, global parameters of interpretation differ on a measurable scale.

### 4.2. The Disagreement Map: Clustered Disagreement

Figure 1 shows the disagreement map for mm. 1–258. Disagreement is distributed in clusters: the lag-1 autocorrelation of the speed-disagreement profile is 0.54 and that of dynamic disagreement is 0.68 (label permutation p < 0.001), so peaks are not isolated noise points. The peaks of speed disagreement (unsmoothed CV, mean 0.124) fall into four structural categories:

**Close of the introduction:** mm. 4–7 (peak CV 0.33 at m. 6), the suspended chord at the end of the Largo introduction and the timing before the Moderato entry.

**Transition before a section boundary:** mm. 63–65 (calando from m. 62, smorz. at m. 64, the close before Theme 2 enters) and mm. 201–203 (the transition before the appassionato marking, which is at m. 206).

**Development build-up:** mm. 101–103.

**Close of the final coda:** mm. 249–256 (peak CV 0.62 at m. 251), the slowing at the end of Presto con fuoco.

The peak clusters of dynamic disagreement (mean after normalization 0.095; 43 measures with CV > 0.14) are distributed in mm. 28–36 (development of Theme 1), 64–66 (before Theme 2 enters), 70–93 (Theme 2 section), 97–101, 189–192 (climax of the return of Theme 2), and 199–201 (pre-coda build-up). Speed disagreement also has isolated peaks at mm. 1, 21, 31, 91, 99, 106, 162, 242, and 245, which do not form section-level peaks; m. 208 is also the start of the coda, and its peak overlaps the boundary effect, so it is not treated as an isolated peak in Table 4. The ranges above are descriptive clusters; Table 4 gives the operational subclusters and screening results, so the start and end measures may be slightly narrower.

Boundary effect: speed disagreement in the three measures before a section start is 0.029 higher than in other measures (within-section permutation p = 0.014; circular permutation p = 0.078), and dynamic disagreement is 0.020 higher (within-section permutation p = 0.103; circular permutation p = 0.053). When the first measure is included in the window, the speed effect is 0.025 (within-section permutation p = 0.020); the first measure alone shows no significant difference (mean difference 0.009, within-section permutation p = 0.24). The rise in disagreement occurs mainly in the transitional treatment before a new section (ritardando, calando, etc.). This window was fixed post hoc; the full report and stretch control appear in 4.3. In the last measures (mm. 259–262), raw durations differ severalfold across performers (e.g. m. 262: 1.29–4.64 s; one performer’s boundary estimate for this measure degenerated and was excluded), reflecting genuine disagreement about the final chord’s placement; with too few notes per measure, we do not make CV inferences for these measures.

### 4.3. Structure of Disagreement: Negative Density–Disagreement Correlations

Score note density is negatively correlated with dynamic disagreement (Spearman ρ = −0.57, within-section permutation p < 0.001) and with speed disagreement (ρ = −0.26, within-section permutation p < 0.001; circular permutation p = 0.107). Significance depends on the permutation scheme; we use within-section permutation as primary and circular permutation as a control, and report both. Naive p values (on the order of 10<sup>−6</sup>) are overstated because of autocorrelation; we rely on permutation results.

The negative density–dynamic correlation has a competing explanation: with more notes, the sampling variance of a measure’s mean dynamics is smaller, so the CV naturally decreases. A null model preserves each performer’s overall dynamic level and note-level noise σ = 8–16, generating sampling fluctuations only from the number of notes per measure and adding no true density effect; its median correlation is −0.42 to −0.49 (95% interval lower bound −0.55 to −0.57), and the observed −0.57 lies in the extreme tail (null p = 0.006 at σ = 12; p < 0.001 at σ = 8; p = 0.03 at σ = 16). The null median already reaches −0.46, meaning that the artifact explains most of the correlation’s magnitude; the log–log regression slope of −0.53 is almost identical to the theoretical slope of −0.5 for pure sampling artifact. We therefore attribute most of the correlation to sampling artifact, do not treat it as direct evidence of textual constraint, and base the density argument on residual peaks after controlling for density.

Outlier sensitivity: after removing the 1% of measures with the highest density, the density–speed Spearman ρ changes from −0.26 to −0.27 and the density–dynamic ρ from −0.57 to −0.56; the correlations are not driven by high-density outliers.

**Residual peaks and screening.** After controlling for log density, residual peaks of speed disagreement remain at mm. 249–256, 4–7, 101–103, and 201–203, and residual peaks of dynamic disagreement remain at mm. 199–201, 76–80, and 28–33; peak locations are not a product of the density artifact. We operationalize “interpretive disagreement candidates” as peak clusters that satisfy all three screens (Table 4): (i) a high density-residual rank (best rank within the cluster ≤ 15); (ii) position robustness in smoothed profiles excluding P3 and in the 2004 and 2011 year subsamples (best rank within the cluster ≤ 26); and (iii) a residual rank ≤ 15 for non-sparse measures within the cluster (density ≥ 5). The speed peak clusters passing all three screens are mm. 4–7, 101–103, 201–203, and 249–256; the dynamic peak clusters are mm. 28–33, 76–80, and 199–201. The speed cluster 63–65 and the dynamic clusters 64–66, 91–93, 99–101, and 190–192 fail screening and are reported only as descriptive peaks (Table 4). Cluster boundaries were merged manually from adjacent peaks and section locations; they are descriptive groups, not independent sampling units; cluster boundaries did not enter significance tests, and screening only supplies candidate sites.

Peak locations are descriptive, and their uncertainty is reported with 7/10 subsampling intervals: speed disagreement at m. 5 is 0.31 ([0.25, 0.38]), at m. 102 is 0.27 ([0.22, 0.37]), and at m. 251 is 0.62 ([0.54, 1.17]); the lower bounds all exceed the piece-wide mean of 0.124. The intervals at m. 65, 0.25 ([0.21, 0.35]), and m. 202, 0.20 ([0.17, 0.32]), are wider. The 201–203 cluster passes subsample robustness only marginally (rank 24 in the 2011 subsample), so we list it as a weak peak.

The multiplicity problem in post-screening inference is handled with a max-T procedure: under the within-section log-duration-deviation permutation null (design in 3.4), the FWER 5% threshold for the piece-wide maximum is CV = 0.56, exceeded only by m. 251 (FWER p = 0.006; m. 250, p = 0.25); the other peaks are not claimed as individually significant and are reported only as candidate locations. This is the statistical meaning of “candidate.”

**Boundary effect and stretch confounding.** Mean relative measure duration is positively correlated with speed disagreement (Spearman ρ = 0.49, within-section permutation p < 0.001): slowing at a close simultaneously involves longer average timing and greater between-performer dispersion. This may reflect nonstationarity of a multiplicative time scale, or it may be the vehicle of interpretive disagreement in transitional treatment; the two readings cannot be fully separated with the present data. When the standard deviation of log duration (a multiplicative dispersion measure) replaces the CV, the two profiles correlate at 0.99 and peaks overlap at 28/31 (denominator: the 31 measures with CV > 0.18).

Full report of the boundary effect: for speed, the mean difference is 0.029 (subsampling interval [0.018, 0.041]; within-section permutation p = 0.014, circular permutation p = 0.078); after controlling for average stretch, the mean difference falls to 0.010 (within-section permutation p = 0.085, circular permutation p = 0.20), so average timing stretch explains about two-thirds of the effect, and the boundary association is no longer significant after control. For dynamics, the mean difference is 0.020 (subsampling interval [0.012, 0.027]; within-section permutation p = 0.103, circular permutation p = 0.053), weaker evidence than for speed. The speed peak clusters retained by screening still rank highly in stretch residuals. The conclusion is that peak locations are robust to the scale measure; the boundary effect is marginal only under within-section permutation, does not hold under circular permutation, and is largely explained by average timing stretch; it is an exploratory association.

**Scale and alignment robustness.** At the phrase scale, after aggregating into four-measure windows, peaks remain in windows 1–8, 101–104, 201–208, and 249–256 (the 63–65 cluster no longer stands out at this scale, consistent with Table 4’s screening); the mean lag-1 autocorrelation of individual performers’ log-duration deviations is about 0.03, indicating no systematic cross-measure compensation artifact. For alignment quality, measure-level score-note match rate is only weakly correlated with speed disagreement (ρ = −0.21); peak measures have match rates of 0.88–0.98 (mean 0.95), so peaks are not concentrated in low-match measures (m. 252 has a slightly low 0.88; we retain this caveat). After removing the 19 measures with the lowest match rate (about 7%), the peaks at mm. 4–7, 102, and 201–203 and the coda peaks at mm. 249–251 and 253–255 still rank highly; for the core coda segment mm. 249–256, mean speed disagreement is 0.313 before and 0.348 after exclusion (6 of 8 measures retained; mm. 252 and 256 fall in the excluded set), so the main peak locations do not depend on low-match measures.

At the section level (Figure 2, Table 3), the note-dense active development section has low disagreement in both speed and dynamics (0.086/0.074); the introduction has the highest speed disagreement (0.213, subsampling interval [0.187, 0.248]); the coda shows a split pattern—speed disagreement 0.145, dynamic disagreement 0.079. The low dynamic disagreement of the coda may be related to the score’s strong dynamic markings or to the density effect; we do not make a causal attribution and report it only as an observation. The convergence between the coda speed peak and the widely known controversy over coda timing requires a selection-bias caveat: the rationale for choosing the piece already included this controversy, so the agreement is only a convergent observation, not independent validation; a true independent test would require preregistered controversial points or review by researchers not involved in piece selection. This is left for future work (Section 6).

Measures with low disagreement on both measures (speed and dynamic CV both < 0.08) number 47/258; threshold sensitivity: 12 measures at < 0.06, 85 at < 0.10, and 121 at < 0.12. The claim that low-disagreement measures are a minority is sensitive to the threshold; we claim only that the distribution of disagreement has structure (clustering, modulation by density and boundaries), not the stronger claim that “consensus is the exception.”

### 4.4. Performer Clustering (Exploratory)

A principal-component analysis of the ten performers’ relative measure-duration profiles (log-transformed, centered measure by measure) gives PC1 explaining 34.5% of the variance and PC2 explaining 13.5%. Two performers (P7, 2011; P10, 2017) separate from the other eight on PC1 (Figure 3). The correlation between PC1 scores and total duration is 0.26, so PC1 is not merely residual overall tempo; under leave-one-out, PC1’s variance share ranges from 26.8% to 38.1%. The sample (10) is too small to support a classification claim of “two tempo strategies”; we offer an exploratory description only: tempo treatment may be stratified by strategy, to be tested in a larger sample.

### 4.5. Robustness Summary

**Robust CV (interquartile range/median):** speed-disagreement peaks remain near mm. 249–256, 4–7, and 101–103, in agreement with the CV definition.

**Excluding the suspected duplicate performer (P3):** peak locations do not change (mm. 5, 102, and 249–256 still rank highly); changing n from 10 to 9 changes the expected CV itself, so we do not base the comparison on mean values.

**Year subsamples:** in smoothed profiles from the 2004 and 2011 subsamples, the 101–103 and 249–256 clusters rank highly (Table 4); the introduction-close cluster has a best rank of 19 (top decile) in the 2004 subsample, weaker than in the full sample, and 4 in the 2011 subsample; the two 2013 performances (n = 2) are descriptive only, and their peaks partly overlap the full-sample peaks; 2015 and 2017 each have one performance, so disagreement cannot be estimated separately. Year batch does not drive the main conclusions, but subsamples are small and the statistical power of this check is limited.

**Smoothed-CV control:** the three-measure moving-average version has the same peak locations as the unsmoothed version (smoothing affects only peak-height readings); all inference in the main text is based on the unsmoothed profiles.

## 5. Discussion

### 5.1. Disagreement Distribution as a Marker of Candidate Decision Sites

The picture from the disagreement map is this: where notes are dense and technical pressure is high, performers are pushed toward agreement by the text and the body. We must avoid treating the raw density–disagreement correlation as direct evidence of textual constraint; most of the dynamic correlation can be explained by sampling artifact (see 4.3). What supports the constraint picture is the residual peaks that remain after controlling for density and stretch, together with the section pattern of low disagreement in the active development and higher disagreement at transitions and closes. Outside constraint, section transitions and sparse textures leave room for performers, and their separate decisions accumulate into disagreement. The distribution of disagreement thus marks candidate sites where individual decisions are concentrated.

Agreement does not mean the absence of interpretation—a shared tradition is itself a collective interpretive choice; this paper locates sites where individual decisions are relatively concentrated, without identifying all causes of disagreement (score, training tradition, competition norms, and edition choice may all contribute; we measure only density as a proxy). One competing explanation is not ruled out: a performer’s treatment also varies across occasions, so disagreement peaks may partly reflect the uncertainty of the performance situation rather than stably locating individual decisions. MAESTRO has only one recording per performer, so within-performer variation cannot be estimated; the claim of candidate sites implicitly assumes that between-performer disagreement exceeds within-performer variation, an assumption that needs testing on corpora with repeated recordings (e.g. historical collections with multiple recordings by the same performer). This is left for future work.

This position also answers the quantitative critique. Why is the tempo curve “harmful” (Desain & Honing, 1993)? Because a single curve is misread as interpretation itself; the disagreement distribution of ten curves measures something else—where the score releases the performer and where it constrains them. This does not oppose Cook’s (2013) performer analysis: the map marks precisely where performer analysis does its work, telling qualitative research where to listen and whom to interview.

The close of the coda is one of the piece’s widely known interpretive controversies; without prior annotation, the map locates mm. 249–256 as the segment containing the piece-wide speed-disagreement maximum (m. 251), consistent with the known controversy. This agreement is corroborating evidence for method validity, not an independent discovery.

### 5.2. Three Layers of Measurability

Based on the results and methodological boundaries, we divide interpretive elements into three layers according to their measurability with the present MIDI data, and state the validation status of each:

**Directly measurable layer:** measure duration, key velocity, and pedal events are physical parameters recorded directly by MIDI. Note that what is directly measurable is the physical parameter, not interpretation itself; inference from parameter to interpretation still requires argument. The speed and dynamic disagreement in this paper belong to this layer, measured with robustness controls; inference from parameter disagreement to interpretation requires further argument (see the screening and qualifications in 5.1).

**Proxy-measurable layer:** phrase breathing, voice balance, and the singing quality of legato are not directly recorded by MIDI and can only be proxied by combinations of timing and dynamics. The agreement between proxy measures and auditory judgment needs separate validation; this paper has no listening comparison, so this layer is proposed as a framework only, without conclusions.

**Not measurable with these data:** tone color, resonance control at the key, and hall space; MIDI does not record the acoustics of sound production. “Not measurable” is limited to the present MIDI data and does not exclude acoustic measurement or other quantitative routes.

The point of the three-layer framework is to constrain claims: quantitative research can speak strongly about the first layer, conditionally about the second, and should remain silent about the third. The coda’s split pattern—high speed disagreement, low dynamic disagreement—is an example of two dimensions within the first layer having different sources of constraint.

### 5.3. Relation to Prior Work

Relation to Repp (1998): Repp decomposes strategy types (who resembles whom); this paper locates the distribution of disagreement (where they differ). The two can be combined: first find decision points with the map, then classify strategies at those points, which is more efficient than uniform analysis of the whole piece. Relation to Hu et al. (2026): large-corpus re-examination revises average regularities; this paper’s single-work thick description gives the structure of disagreement. Average regularities tell us “how it usually goes”; the disagreement map tells us “where it does not usually go.” Relation to Desain and Honing (1993): we accept their critique of single-curve representation and respond with a distributional representation.

### 5.4. Limitations

Sample: this paper analyzes one work and ten competition performances (possibly including two by one performer); whether the disagreement structure generalizes to other works and to canonical recordings needs further validation. Alignment: pitch-sequence DTW alignment has errors (match rate 93–95%), and misaligned notes add noise to some measures’ measures; robust boundary estimation and match-rate sensitivity analyses reduce but do not eliminate this effect. Pedal data are not comparable across years because of recording differences. No listening evaluation was performed: whether disagreement peaks agree with listeners’ perceived “interpretive difference points” is the next question to test. Score density is only a coarse proxy for constraint strength and does not distinguish voices, durations, or technique types; most of the raw density–dynamic correlation is sampling artifact; the constraint argument relies only on residual peaks, and the correlational conclusions remain exploratory. The boundary effect depends on a post hoc window definition: for speed, within-section permutation p = 0.014, circular permutation p = 0.078, and p = 0.085 after stretch control; for dynamics, p = 0.103. The post hoc window makes multiplicity correction incomplete; we report this as an exploratory association, not a confirmatory conclusion. Within-performer variation is not estimated (see 5.1); the claim of candidate sites assumes between-performer disagreement exceeds within-performer variation.

## 6. Conclusion

A MIDI quantification of ten competition performances of Chopin’s Ballade No. 1 shows (conclusions limited to competition performance): disagreement among performers clusters in the score, with descriptive peaks at the close of the introduction, at section transitions, and at the close of the coda; peaks retained after three screens—density control, subsample robustness, and non-sparse measures—(speed: mm. 4–7, 101–103, 201–203, 249–256; dynamics: mm. 28–33, 76–80, 199–201) constitute candidate sites of individual decision-making. Most of the raw negative correlation between score density and dynamic disagreement is explained by sampling artifact; we do not treat it as direct evidence of textual constraint. The boundary effect is an exploratory association confounded with timing stretch. We therefore argue that the distribution of disagreement marks candidate sites of performers’ individual decisions—the title’s phrase “interpretation lives in disagreement” is used in this qualified sense: the value of quantification lies in locating candidate sites where performer subjectivity occurs and ruling out noise explanations, not in replacing auditory judgment with numbers. The three-layer framework of measurability sets the limits of this claim. Future work will use preregistered controversial points across multiple works and listening experiments to test whether disagreement peaks correspond to perceived difference points.

## Data and Code Availability

Performance data: MAESTRO v3.0.0 (https://magenta.tensorflow.org/datasets/maestro, CC BY-NC-SA 4.0). Score MIDI: Mutopia Project, ChopinFF/O23 (CC BY-SA 4.0). Analysis code, measure-level measures, robustness results, and figures are released with this paper’s public repository (repository link on the publication page). Analysis environment: Python 3.12 or later, pretty_midi, numpy, scipy, matplotlib; random seed 20261222. All speed-disagreement statistics are based on relative measure duration (raw measure duration divided by that performer’s piece-wide median); dynamic statistics are based on normalized key velocity. Subsampling intervals use 7/10 subsampling (all 120 subsets of 7 performers drawn without replacement; central percentile interval); they describe subset stability, not population confidence intervals. Conventional and Bayesian bootstrap percentile intervals are systematically downward-biased for the CV (the bias-correction parameter z<sub>0</sub> reaches 0.5–1.6 in these data, and point estimates sit near the upper bound), whereas subsampling avoids repeated individuals pushing dispersion down. The CV uses the population standard deviation (divisor n), which is systematically low by about 5% for n = 10; CV values should not be compared directly across studies. Permutation tests use within-section permutation (labels/order shuffled within sections, 5,000 permutations) as primary and circular permutation as a control: the disagreement profiles are section-wise nonstationary (section means 0.086–0.213), so the stationarity assumption of circular shifts does not hold. Peak multiplicity control uses a max-T procedure: the null distribution is generated by permuting performers’ log-duration deviations within sections (preserving section means), with the piece-wide maximum de-meaned disagreement as the statistic; the null preserves section means and performer overall levels, and is therefore conservative. Peak-location threshold: 31 measures have speed-disagreement CV > 0.18; “overlap 28/31” and similar statements use this set as the denominator.

## Author Information

Ling Chen (Chen Lingyu), Music Performance (Piano), Fujian Vocational College of Art. Correspondence: cly070625@gmail.com. Competing interests: none. Funding: none.

## Appendix: Cross-Work Application—Ballade No. 4

To see whether the same pipeline transfers to another work, we applied it to all eight MAESTRO recordings of Chopin’s Ballade No. 4, Op. 52 (2006–2017; the score is the Mutopia MIDI edition, 239 measures). The piece was not selected on the basis of interpretive controversy, but the choice was still made by the author; we therefore treat this as a cross-work application, not independent validation.

Alignment match rates are 0.91–0.94; mean speed disagreement is 0.130 (Ballade No. 1: 0.124), and mean dynamic disagreement is 0.085 (0.095). Clustering reproduces: the lag-1 autocorrelation of the speed profile is 0.69 and that of dynamics is 0.38 (label permutation p < 0.001; Ballade No. 1: 0.54 and 0.68). Descriptive speed peaks occur at mm. 83–98, 202–207, and 237–238 (strongest four-measure windows 202–207 and 237–238); the negative directions of the density–speed and density–dynamic correlations reproduce (ρ = −0.47 and −0.51; the dynamic correlation is likewise affected by sampling artifact and is not used as constraint evidence). Unlike Ballade No. 1, the last 15 usable measures show no rise in speed disagreement (0.126 vs 0.130; speed is undefined at m. 239), and dynamics are 0.055 vs 0.087; peak locations therefore change with the work’s structure and are not a systematic end-of-piece artifact of the pipeline. Measures 208–210 are empty measures in the score MIDI (no score notes), so dynamic disagreement is undefined; speed disagreement computed from interpolated boundaries is likewise excluded from interpretation. The last score measure (m. 239) falls on the final barline, so the duration obtained by boundary interpolation is zero and speed CV is undefined; the speed curve therefore extends only to m. 238. A gray band in the appendix figure marks the empty measures, and the speed curve is blank at m. 239. With only eight performances, this appendix is preliminary evidence for methodological transferability, not section-level inference.

## References

1. Behan, A. (2021). Large-scale structure, performance and Brahms’s Op. 119 No. 2. *Music Analysis*, 40(1), 104–130.

2. Cook, N. (2013). *Beyond the Score: Music as Performance*. Oxford University Press.

3. Desain, P., & Honing, H. (1993). Tempo curves considered harmful. *Contemporary Music Review*, 7(2), 123–138.

4. Goebl, W., Flossmann, S., & Widmer, G. (2009). Computational investigations into between-hand synchronization in piano playing: Magaloff’s complete Chopin. *Proceedings of the 6th Sound and Music Computing Conference*.

5. Goebl, W., Pampalk, E., & Widmer, G. (2004). Exploring expressive performance trajectories: Six famous pianists play six Chopin pieces. *Proceedings of ICMPC’04*, 505–509.

6. Gu, Y., & Raphael, C. (2012). Modeling piano interpretation using switching Kalman filter. *Proceedings of ISMIR 2012*.

7. Hawthorne, C., Stasyuk, A., Roberts, A., Simon, I., Huang, C.-Z. A., Dieleman, S., Elsen, E., Engel, J., & Eck, D. (2019). Enabling factorized piano music modeling and generation with the MAESTRO dataset. *International Conference on Learning Representations*. arXiv:1810.12247.

8. Hu, P., Zhang, H., Peter, S. D., Cancino-Chacón, C. E., Dixon, S., & Widmer, G. (2026). Revisiting expressive timing in piano performance at scale: A distant listening, multi-corpus study. *Transactions of the International Society for Music Information Retrieval*, 9(1), 329–346. https://doi.org/10.5334/tismir.317

9. Lee, C. S. (1989). Using the personal computer to analyze piano performance. *Psychomusicology*, 8(2), 143–149.

10. Mak, P. (2016). String theory: An ethnographic study of a professional quartet in Hong Kong. *Intégral*, 30, 53–65.

11. Repp, B. H. (1992). Diversity and commonality in music performance: Timing microstructure in Schumann’s “Träumerei.” *Journal of the Acoustical Society of America*, 92(5), 2546–2568.

12. Repp, B. H. (1995). Quantitative effects of global tempo on expressive timing. *Music Perception*, 13(1), 39–57.

13. Repp, B. H. (1996a). Pedal timing and tempo in expressive piano performance: A preliminary investigation. *Psychology of Music*, 24(2), 199–221.

14. Repp, B. H. (1996b). The dynamics of expressive piano performance: “Träumerei” revisited. *Journal of the Acoustical Society of America*, 100(1), 641–650.

15. Repp, B. H. (1998). A microcosm of musical expression. I. Quantitative analysis of pianists’ timing in the initial measures of Chopin’s Etude in E major. *Journal of the Acoustical Society of America*, 104(2), 1085–1100.

16. Todd, N. P. M. (1985). A model of expressive timing in tonal music. *Music Perception*, 3(1), 33–57.

17. Todd, N. P. M. (1992). The dynamics of dynamics: A model of musical expression. *Journal of the Acoustical Society of America*, 91(6), 3540–3550.

18. Widmer, G., & Goebl, W. (2004). Computational models of expressive music performance: The state of the art. *Journal of New Music Research*, 33(3), 203–216.

## Tables

**Table 1. Basic quantities for the ten performances**

| ID | Year | Total duration (s) | Mean key velocity | Notes | Aligned notes | Pedal events |
|---|---|---|---|---|---|---|
| P1 | 2004 | 551.8 | 66.9 | 5156 | 4748 | 5237 |
| P2 | 2004 | 545.1 | 59.7 | 5017 | 4754 | 5177 |
| P3 | 2004 | 517.0 | 68.7 | 5158 | 4782 | 5299 |
| P4 | 2015 | 511.2 | 69.7 | 5112 | 4699 | 4841 |
| P5 | 2013 | 590.0 | 64.5 | 5046 | 4695 | 5064 |
| P6 | 2013 | 511.0 | 70.5 | 5169 | 4766 | 4859 |
| P7 | 2011 | 539.9 | 65.3 | 5031 | 4716 | 7811 |
| P8 | 2011 | 528.5 | 70.3 | 5144 | 4778 | 7633 |
| P9 | 2011 | 503.2 | 62.7 | 4972 | 4676 | 7422 |
| P10 | 2017 | 558.8 | 65.6 | 5049 | 4693 | 8721 |

Note. Total duration is the end time of the last MIDI event, not the sum of measure durations; P2 and P3 may be the same contestant in different rounds according to filename numbering; pedal-event counts differ across years because of recording processing and are not used for inference.

**Table 2. Section division based on tempo and expression markings**

| Section | Measures | Score marking |
|---|---|---|
| Introduction | 1–7 | Largo |
| Theme 1 | 8–35 | Moderato |
| Transition | 36–67 | (thematic development, crescendo) |
| Theme 2 | 68–93 | Meno mosso (E-flat major) |
| Development: thematic transformation | 94–125 | (Theme 2 transformed in A major, from m. 106) |
| Development: active | 126–165 | Più animato |
| Return of Theme 2 | 166–193 | (return of Theme 2) |
| Return of Theme 1 | 194–207 | (return of Theme 1) |
| Coda | 208–264 | Presto con fuoco |

Note. Markings follow the standard edition; the time-signature changes in the score MIDI (6/4 at m. 8, 4/4 at m. 208) agree with the division.

**Table 3. Section-level average disagreement (7/10 subsampling intervals; the coda is defined as 208–264, with inference over 208–258)**

| Section | Measures | Speed CV | Speed subsampling interval | Dynamic CV | Dynamic subsampling interval |
|---|---|---|---|---|---|
| Introduction | 1–7 | 0.213 | [0.187, 0.248] | 0.120 | [0.110, 0.135] |
| Theme 1 | 8–35 | 0.138 | [0.127, 0.151] | 0.140 | [0.130, 0.160] |
| Transition | 36–67 | 0.112 | [0.104, 0.123] | 0.078 | [0.072, 0.084] |
| Theme 2 | 68–93 | 0.123 | [0.105, 0.144] | 0.144 | [0.129, 0.172] |
| Development: thematic transformation | 94–125 | 0.125 | [0.117, 0.135] | 0.080 | [0.076, 0.089] |
| Development: active | 126–165 | 0.086 | [0.078, 0.096] | 0.074 | [0.070, 0.078] |
| Return of Theme 2 | 166–193 | 0.101 | [0.096, 0.106] | 0.091 | [0.079, 0.111] |
| Return of Theme 1 | 194–207 | 0.158 | [0.140, 0.174] | 0.106 | [0.098, 0.114] |
| Coda | 208–258 | 0.145 | [0.140, 0.156] | 0.079 | [0.073, 0.086] |

Note. Subsampling intervals are 7/10 central percentile intervals (all 120 subsets of C(10,7) enumerated). They describe stability across subsets, not population confidence intervals; bootstrap percentile intervals are systematically downward-biased for the CV (see 3.4) and are not used.

**Table 4. Three-stage screening of peak clusters (operational criteria in 4.3)**

| Dimension | Peak cluster | Measures | Density-res. rank | Rank excl. P3 | 2004 rank | 2011 rank | Non-sparse res. rank | Decision |
|---|---|---|---|---|---|---|---|---|
| Speed | Close of introduction | 4–7 | 5 | 5 | 19 | 4 | 5 | Pass |
| Speed | Transition before Theme 2 | 63–65 | 24 | 11 | 24 | 30 | 24 | Fail (residual) |
| Speed | Development build-up | 101–103 | 4 | 13 | 4 | 16 | 4 | Pass |
| Speed | Pre-coda build-up | 201–203 | 10 | 16 | 11 | 24 | 10 | Pass (marginal) |
| Speed | Isolated peak | 207 | 33 | 14 | 7 | 28 | 33 | Fail (residual) |
| Speed | Final coda | 249–256 | 1 | 1 | 1 | 1 | 1 | Pass |
| Dynamics | Theme 1 development | 28–33 | 4 | 3 | 1 | 15 | 4 | Pass |
| Dynamics | Before Theme 2 | 64–66 | 34 | 19 | 9 | 84 | 34 | Fail (residual) |
| Dynamics | Theme 2 section | 76–80 | 2 | 1 | 10 | 4 | 2 | Pass |
| Dynamics | Late Theme 2 | 91–93 | 11 | 16 | 22 | 47 | 11 | Fail (subsample) |
| Dynamics | Development build-up | 99–101 | 9 | 13 | 29 | 21 | 9 | Fail (subsample) |
| Dynamics | Climax of Theme 2 return | 190–192 | 18 | 15 | 4 | 65 | 18 | Fail (residual) |
| Dynamics | Pre-coda build-up | 199–201 | 1 | 4 | 5 | 2 | 1 | Pass |

Note. Ranks are the best rank of a measure within its cluster among all 258 measures (1 = highest); subsample ranks are based on smoothed CV. The 2004 and 2011 subsamples each contain only three performances; their ranks are directional only and not inferential. Peak clusters are merged manually from adjacent peaks and section locations; they are descriptive groups, and cluster boundaries did not enter significance tests. Measure 208 is the start of the coda and overlaps the boundary effect; it is not included as an isolated peak. Screening thresholds: residual rank ≤ 15, subsample rank ≤ 26, non-sparse residual rank ≤ 15.

## Figures

![Figure 1](data/fig1-en.png)

**Figure 1.** Disagreement map: mean relative measure duration and interquartile range (top), speed disagreement CV (middle), and normalized dynamic disagreement CV (bottom). Dotted lines mark section boundaries (mm. 8, 36, 68, 94, 126, 166, 194, 208). Orange bands in the middle and bottom panels mark the peak clusters retained in Table 4: for speed, mm. 4–7, 101–103, 201–203, and 249–256; for dynamics, mm. 28–33, 76–80, and 199–201. Thin lines are raw CVs; thick lines are three-measure moving averages. Screening details are in Table 4.

![Figure 2](data/fig2-en.png)

**Figure 2.** Section-level average disagreement (left: speed; middle: dynamics; numbers at bar ends are point estimates and error bars are 7/10 subsampling intervals, matching Table 3) and score density–disagreement scatter (right: speed and dynamics).

![Figure 3](data/fig3-en.png)

**Figure 3.** Principal-component projection of performers’ tempo profiles (exploratory; no claim of strategy classes).

![Appendix figure](data/figA-en.png)

**Appendix figure.** Disagreement map for Ballade No. 4 (eight performances): speed disagreement CV (top) and dynamic disagreement CV (bottom). The gray band marks the empty score measures (mm. 208–210), which are excluded from interpretation; speed is undefined at m. 239 because the score MIDI ends at the final barline and the interpolated duration is zero, so the curve is blank there.
