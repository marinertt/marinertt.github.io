# The Other Half: public experiment methods

SPARKTACUS · Current public scope · December 14, 2026

All people, scores and effects are synthetic. Parameters are illustrative engineering choices, not empirical estimates. The demonstration asks what can be learned about hiring decisions when rejected applicants’ potential work outcomes are unobserved.

## Candidate pool and work standard

The default pool contains 10,000 candidates and 500 seats, with seed 1729. Four work dimensions use weights of 35% correctness, 25% reliability, 20% judgment and 20% handoff. Work score W is 25 times their weighted average on the 0–4 scale. Qualifying requires W at least the chosen threshold (default 75) and correctness at least 3. A score is not a probability of success.

Each dimension starts with x = 0.65G + sqrt(1 − 0.65²)ε, where G and ε are independent standard normal draws. The dimension score is clip(2.6 + 0.65x + context, 0, 4). Continuous scores approximate averaged rubric evidence. The rubric anchors are 0 for absent or harmful evidence, 2 for partial or fragile execution and 4 for verified execution; intermediate scores lie between these anchors. It is a work proxy, not a validated measure of employee contribution.

## Hiring policy definitions

All policies fill exactly K seats, using a seeded ordering to break ties.

- Live interview: select highest interview scores. Score = clip(0.8S + 13 + 5 × fluency − 5 × observation sensitivity + question effect + interviewer effect + occasion error, 0, 100). S is the work score before optional workplace changes. Standard deviations of the last three effects are 5, 4 and 3 score points at baseline. Questions and interviewers have shared IDs across candidates.
- Private + debrief: use the same score formula but set the observation-sensitivity coefficient to zero. Other variation remains.
- Structured interview: use the live-interview formula but reduce the interviewer-effect standard deviation from 4 to 2 points at baseline.
- Random hiring: use a seeded random ordering independent of scores.
- Highest work score: select the K highest W scores. This ideal benchmark uses synthetic outcomes unavailable for rejected applicants in normal hiring records. It maximizes average W, not necessarily the number passing the separate correctness requirement or team benefit.

Keep the seed and pool fixed to retain candidate draws across policy comparisons. Changing the hiring policy reselects candidates. Changing the work threshold redefines qualifying without changing work scores or hiring decisions. The scenario ID identifies the configuration; candidate IDs identify synthetic people.

## Optional workplace and sensitivity controls

Independently seeded exposures affect approximately half the candidates each. Audited safeguards add 0.25 reliability points; redundant approval burden subtracts 0.25 correctness points; documented help adds 0.25 handoff points; obstruction subtracts 0.25 reliability points. Dimension scores remain clipped to 0–4. These are hypothetical effects, not measured workplace estimates. Team effects are not modeled.

Assessment variation multiplies question, interviewer and occasion effects by 0, 1 or 2. Zero does not remove fluency or observation sensitivity. Fluency = ρG + sqrt(1 − ρ²)ε, where ρ ranges from −0.5 to 0.5. This is correlation with the hidden general factor, not the displayed work score.

## Matrix and metric definitions

Rows are hired and rejected; columns are meets and misses the work standard.

- TP: hired and qualifies. FP: hired and does not qualify.
- FN: rejected and qualifies. TN: rejected and does not qualify.
- Precision = TP / (TP + FP): the share of hires qualifying.
- Recall = TP / (TP + FN): the share of all qualifying candidates hired.
- False-negative rate = FN / (TP + FN) = 1 − recall.
- Accuracy = (TP + TN) / N.
- If Q candidates qualify and K seats exist, unavoidable misses = max(0, Q − K).
- Avoidable misses = min(K, Q) − TP. These are misses beyond the capacity limit for a fixed criterion independent of the selected cohort.
- Selected work mean: average W among hires.
- Best-K mean: average W of the K highest-scoring candidates in the full pool.
- Expected random mean: the full pool’s average W. A single random selection can differ.
- Work regret: best-K mean minus selected mean, in work-score points. It is not a financial loss estimate.

Zero-denominator rates are undefined. The employer view masks rejected outcomes before reporting counts and rates. It cannot compute FN, TN, recall, false-negative rate or accuracy. With T observed successes among hires and T > 0, recall is between T / (T + N − K) and 1 without further assumptions. If T = 0, recall is either zero or undefined, depending on the unobserved outcomes.

The reveal exposes simulated potential work outcomes for all applicants. The overlooked example is the highest-W qualifying rejected candidate, ties broken by ID. The contrasting rejection is the lowest-W nonqualifying rejected candidate, ties broken by ID. These are deterministic examples, not individual causal explanations.

## Evidence and limits

The site’s assumption tracker separates the documented selective-labels mechanism from the unestablished proportion of employers affected. The SHRM, IBM and Ashby findings concern related measurement practices and do not establish that prevalence. Their sources, dates and limits are linked in the tracker. They do not calibrate model coefficients.

- [Selective labels and hiring: Ludwig, Mullainathan & Rambachan](https://www.nber.org/system/files/working_papers/w29267/w29267.pdf)
- [Lakkaraju et al., The Selective Labels Problem](https://www.kdd.org/kdd2017/papers/view/the-selective-labels-problem-evaluating-algorithmic-predictions-in-the-pres)
- [Forsgren et al., The SPACE of Developer Productivity](https://www.microsoft.com/en-us/research/publication/the-space-of-developer-productivity-theres-more-to-it-than-you-think/)

The experiment does not estimate an autism-specific effect or explain an individual rejection. Success in a different job is not the unobserved outcome in the original job. A paid common assessment on both sides of a hiring cutoff can test missed task performance; actual job outcomes remain a different question.

## Reproducibility and exports

Engine version 1.0.0 uses FNV-1a keyed Mulberry32 streams and Box–Muller normal draws. Candidate IDs, seed, parameters and versions reproduce scenarios. The public interface uses the work-standard outcome only. Compatibility fields from the broader research engine are neutralized and excluded from public scenario links and exports.

Downloads are a JSON envelope containing scenario settings, aggregate metrics, a metrics CSV, a masked candidate CSV, explanatory README text, and provenance. Unknown work values remain blank in employer-view exports. The browser mask teaches information limits and is not a privacy boundary: all underlying records are synthetic and source code is inspectable.

Tests cover reproducibility, exact capacity, schema validation, work invariants, masks, undefined rates, and score benchmarks. Shared fixture draws are checked in TypeScript and independently checked in Python for rubric, selection, counts, bounds, regret and masks. A complete independent simulator, large offline sensitivity sweeps and empirical studies remain outside the public release.
