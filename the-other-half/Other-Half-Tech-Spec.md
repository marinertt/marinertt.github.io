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

## Who can hiring practices leave behind?

The public [people-behind-the-filter section](https://www.sparktacus.io/the-other-half/#who-gets-missed) distinguishes eight research examples from the simulation. Each names the group, practice, design, measured outcome, favored comparison, proposed alternative and limit. The practice filter changes explanatory content only. No diagnosis, race, age, parenthood or other demographic identity is generated or assigned a score penalty. The policies’ contextual explanations do not estimate subgroup hiring rates.

The evidence concerns different outcomes: mock-interview ratings, technical-task correctness, employer interest, callbacks, and qualitative observations. It does not demonstrate group differences in subsequent work capability. Observed disparities do not by themselves prove that every rejected applicant was a false negative under the simulated work criterion. Proposed redesigns need evaluation for the actual job; they are not labeled proven remedies unless tested in the cited research.

Sources reviewed December 14, 2026:

- [Maras et al., 2021](https://journals.sagepub.com/doi/pdf/10.1177/1362361320981319): autistic interviewees and question adaptations; mock interviews, transcript ratings, fixed phase order. This does not test live versus private technical work.
- [Behroozi et al., 2020](https://static.barik.net/barik/publications/fse2020/behroozi_fse2020.pdf): randomized observed/private technical task among students; no autism-specific estimate.
- [Schulte et al., 2024](https://iaap-journals.onlinelibrary.wiley.com/doi/10.1111/apps.12528): language-variety bias in selection evaluations; heterogeneous studies and rating outcomes.
- [Ameri et al., 2018](https://www.nber.org/papers/w21560): disability-disclosure signals and employer interest in accounting applications; working paper 2015, journal publication 2018.
- [Correll, Benard & Paik, 2007](https://inequality.stanford.edu/sites/default/files/media/_media/pdf/Reference%20Media/Correll%2C%20Benard%2C%20and%20Paik_2007_Gender.pdf): motherhood cues in matched applications; lab evaluations and field callbacks.
- [Bertrand & Mullainathan, 2004](https://www.aeaweb.org/articles?id=10.1257/0002828042002561): randomized racialized name signals in two U.S. cities; interview callbacks.
- [Neumark, Burn & Button, 2019](https://sites.socsci.uci.edu/~dneumark/JPE%20paper.pdf): age cues and callbacks in selected occupations; especially strong evidence for older women.
- [Rivera, 2012](https://journals.sagepub.com/doi/10.1177/0003122412463213): qualitative cultural-matching mechanisms in elite professional-service hiring, not a randomized format comparison.
- [Sackett et al., 2022](https://pubmed.ncbi.nlm.nih.gov/34968080/): revised selection-validity review supporting structured interviews as a credible comparator, not a guarantee for each implementation or subgroup.

The featured autism comparison uses [Whelpley & May, online 2022](https://bpb-us-w2.wpmucdn.com/blogs.cofc.edu/dist/6/250/files/2022/03/Whelpley-May-2022.pdf): evaluations of video versus transcripts of the same 30 students’ mock interviews showed a reversal in group ratings and stated hiring intentions. This is not a test of job performance or live versus private task performance.

The site also includes evidence that alternatives are not automatic solutions: [Benson et al., 2025 (online 2024)](https://onlinelibrary.wiley.com/doi/10.1111/ijsa.12512) found differences remained in algorithmically scored recorded interviews after question modifications, with nonrandomized version comparisons; [Whelpley et al., 2026](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0356539) found subgroup test-score differences in convenience samples. Neither establishes a universal group difference in job capability.
