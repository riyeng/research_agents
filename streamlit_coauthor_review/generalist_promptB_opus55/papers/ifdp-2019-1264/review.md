# Referee Report

**Manuscript:** "The Self-Employment Option in Rigid Labor Markets: An Empirical Investigation" (Garcia-Cabo and Madera, IFDP 1264, November 2019)

---

## 1. Summary

The paper documents the dynamics of self-employment in Spain, which it presents as a labor market with stringent employment protection and dual contracts. It uses the Muestra Continua de Vidas Laborales (MCVL), Spanish Social Security administrative records, for prime-age (25–55) Spanish nationals over 1990–2015. The analysis has four parts:

1. **Age, cohort and year decomposition (Section 4).** A Deaton–Paxson decomposition of annual transition rates into self-employment (SE) from unemployment (U) and from paid employment (E).
2. **Entry probits (Section 5).** Pooled quarterly probits for U→SE and E→SE entry, with demographics, prior-spell characteristics, industry, cohort, and cyclical indicators.
3. **Survival (Section 6.1).** A discrete-time proportional-hazard model and Kaplan–Meier estimates of exits from SE to unemployment.
4. **Career types (Section 6.2).** Workers are classified by their main status before age 40. For each group the paper estimates (i) fixed-effects Mincer regressions with quartics in experience and tenure "as in Topel (1991)," and (ii) an age-dependent permanent/transitory income process "as in Karahan and Ozkan (2013)."

The headline findings are:

- **Entry is pro-cyclical.** Higher unemployment and recession quarters reduce entry from both U and E.
- **Entrants from unemployment are selected.** Within the unemployed, entry is lower for women, the less educated, the young, former fixed-term workers, and UI recipients.
- **Survival is lower** for entrants from U and for spells starting in recessions.
- **Earnings growth is lower for the young self-employed.** Workers who were mainly self-employed before 40 have lower subsequent earnings and returns to experience than workers mainly on fixed-term contracts.
- **The young self-employed face less volatile shocks.** The paper concludes that self-employment insures against fixed-term turnover at the cost of flatter earnings profiles, and calls for a revision of active labor market policies.

The question is relevant and the data are well suited to it. The descriptive facts have value, but several measurement issues are central to the headline conclusions. These are the meaning of SE earnings, the measurement of unemployment, and the sample design. In addition, the econometric implementation has identification problems and internal inconsistencies, and the policy conclusions go beyond what a descriptive analysis can support. My detailed comments follow.

---

## 2. Importance, originality, and relation to the literature

**Strengths.**
- Self-employment in dual, high-unemployment labor markets is an under-studied and policy-relevant topic. The paper is right that most recent work uses US or Nordic data.
- The MCVL is a strong data source. It offers long administrative histories, exact contract start and end dates, contract type, and a large sample.
- Combining cyclical entry analysis with life-cycle earnings dynamics, as the introduction describes (p. 2), is a potentially useful contribution.

**Concerns.**

- **The "rigid labor market" angle is asserted rather than analyzed.** The title and introduction emphasize employment protection as a determinant of outside options (pp. 1–2), but there is no variation in EPL in the analysis.
  - The only channel through which "rigidity" enters is the permanent versus fixed-term distinction among prior contracts.
  - There is no cross-country comparison, and no exploitation of Spanish EPL reforms (e.g., the 2012 labor reform within the sample period).
  - Without such variation, the paper cannot say whether any documented pattern is specific to rigid markets.
  - Either the framing should be toned down to "self-employment in Spain's dual labor market," or the paper should add a source of EPL variation.

- **Literature positioning needs care.**
  - Humphries (2018) is described as using Swedish data (p. 4) but Norwegian data in footnote 18 (p. 27).
  - The claim that the positive cyclical correlation is "in contrast to other studies performed with US data (Alba-Ramirez, 1994)" (p. 15) is problematic. As the paper itself describes on pp. 4–5, Alba-Ramirez uses both US and Spanish data and focuses on unemployment duration, not cyclicality.
  - The Buchinsky et al. (2010) reference carries the title of Topel (1991).
  - Chib and Greenberg (1998) is in the reference list but not cited.
  - The paper should engage with the large literature on Spanish duality and temporary contracts, and with work on necessity versus opportunity entrepreneurship. These are the natural benchmarks for the push/pull and stepping-stone discussion.
  - It should also discuss the specifically Spanish institutional features that drive SE entry from U:
    - capitalization of UI benefits, which the paper mentions only in the policy discussion on p. 34;
    - the self-employed's historical lack of UI coverage;
    - reduced social security contribution schemes for new self-employed.

---

## 3. Data and measurement (major issues)

### 3.1 Sample design and survivorship

- **Retrospective sampling.** The MCVL samples individuals affiliated in a given reference year; the paper uses the 2005–2015 waves and reconstructs histories back to 1980 (pp. 5–6, fn. 1). Individuals observed in the 1990s are therefore only those who were still affiliated (working, on benefits, or pensioners) in 2005 or later.
  - People who died, emigrated, or permanently left formal affiliation before 2005 are missing.
  - This selection is likely correlated with self-employment failure, informality, and long unemployment.
  - It affects the 1990s transition rates, the cohort effects (older cohorts are more selected), the 1990–2000 subsample (Table 14), and the survival estimates for early spells.
  - The paper does not discuss this. At minimum, it should report results restricted to years in which the sample is representative, and assess how sensitive the cohort and year patterns are.
- **Inconsistency in the stated sampling year.** The text says "The sample is selected in 2004" (p. 6), while footnote 1 says the 2005–15 waves are used. This should be clarified.
- **Nationality restriction.** Excluding non-Spanish nationals (p. 8) removes a group that is large in Spanish self-employment and in temporary employment after 2000. This restriction matters for external validity and should be justified and discussed.

### 3.2 Measurement of unemployment

- **Unemployment without benefits is not observed.** Footnote 6 (p. 9) acknowledges that unemployment without UI cannot be distinguished from non-employment. This undermines several key results.
  - **The "unemployed" pool in the U→SE probit.** It is unclear how this pool is defined for non-recipients. If it is all workers between affiliation spells, it includes people out of the labor force.
  - **The negative UI-recipient coefficient (Tables 12–14).** This coefficient then partly reflects a comparison between UI recipients and a heterogeneous non-employed group, rather than a behavioral effect of insurance.
  - **The Table 4 baseline.** It is unclear how "unemployed without benefits" is identified for the baseline worker.
  - **Restriction to spells with employment before and after.** The footnote says the sample is restricted to workers with an employment spell before and after the dismissal. This conditions on future outcomes. It is unclear whether this restriction also applies to the probit sample.
- **Exit from SE to "unemployment" (Section 6.1).** For most of the sample period the self-employed were not covered by UI; the cese de actividad scheme was only introduced late in the period. "Exit to unemployment" from SE is therefore presumably measured as exit to non-affiliation, which mixes business failure with inactivity, retirement (relevant at ages 45–55), emigration, and informality. The paper should:
  - explain exactly how SE→U is coded;
  - report how many such exits involve UI receipt (e.g., from prior paid-employment entitlement);
  - state clearly that the outcome is closer to "exit to non-employment."
- **UI capitalization.** Many Spanish unemployed start businesses by capitalizing their UI entitlement. The paper should explain how these cases appear in the data, i.e., whether they are recorded as UI recipients in the quarter before entry. Their coding could mechanically drive the sign of the UI coefficient. Treating them as a separate category would also be substantively interesting given the policy discussion on p. 34.

### 3.3 Self-employment earnings

- **This is the most serious measurement issue for the life-cycle conclusions.** Self-employed "earnings" in Social Security records are self-chosen contribution bases, which are well known to bunch at the minimum. Footnote 20 (p. 29) acknowledges that they are "subject to higher measurement error." The tables suggest something stronger: they are largely uninformative about income.
  - In Table 10, medians are almost identical across industries (€799.7–€868.6), even though means vary from €856 to €1,383.
  - The modal value €817.7 recurs across Table 1 and Table 10.
  - Both patterns are consistent with mass points at minimum contribution bases.
- **Results that rely on these numbers.** Several findings use contribution bases as if they were incomes:
  - the SE versus salaried comparison in Table 1;
  - the 8.7% and 34.4% earnings gaps by origin of entry (p. 21);
  - the left panel of Figure 6;
  - the Mincer regressions for group (I) in Tables 9 and 20, which include SE years;
  - most importantly, the income-process estimation in Figure 7.
- **Lower SE variances may be mechanical.** If SE "earnings" are a contribution base that rarely changes, the lower variance of permanent and transitory shocks for the predominantly self-employed is largely mechanical. That variance result is a headline finding in the abstract and conclusion ("The self-employed face shocks with smaller variances"). It cannot be interpreted as lower income risk without evidence that contribution bases track true income. I would ask the authors to:
  - document the distribution of SE contribution bases, including the share at the minimum and its evolution over time;
  - restrict income-risk comparisons to periods of paid employment, as is partly done in Figure 6 (right) and column (II) of Table 20;
  - or link to tax records, if available, to validate SE income.
- **Salaried earnings are bounded too.** Salaried earnings in Social Security records are bounded by minimum and maximum contribution bases. Top-coding is not mentioned, but it compresses earnings variance for high earners, and permanent workers are disproportionately affected. The paper should state how censoring is treated (e.g., imputation via Tobit by cell) and assess its effect on Tables 9 and 20 and Figure 7.

### 3.4 Other definitions

- **Industry reference category.** The reference category in the probits is "primary industry" (fn. 10), yet the special agricultural and fishing SE regimes are excluded (p. 7). Footnote 4 is internally contradictory: it argues that excluding primary-sector self-employed "will miss an important part of the workforce," yet the paper excludes them.
- **Heterogeneity within the self-employed.** The regular SE regime pools quite different groups:
  - own-account workers;
  - employers;
  - owner-managers of incorporated companies;
  - family collaborators;
  - economically dependent self-employed, which is relevant to the "gig economy" discussion on pp. 3 and 36.

  If the MCVL allows any of these distinctions, the analysis would gain a lot from them, because "negative selection" and "low returns" are likely concentrated among own-account workers.
- **"Self-employment rate" in Table 3.** The definition of the "Rate" column needs to be clarified. Its age range (26–30) also does not match the stated 25–55 sample.

---

## 4. Empirical strategy and inference

### 4.1 Deaton–Paxson decomposition (Section 4)

- **The normalization drives the interpretation.** The decomposition attributes all trends to age and cohort and forces year effects to be mean-zero and orthogonal to a trend (p. 13). The interpretation that the post-2010 increase in U→SE is "entirely attributable to the post-recession effect" (p. 15) is largely a consequence of this normalization over a window of only about 26 years.
  - The authors should acknowledge this.
  - They should show robustness to alternative normalizations, e.g., no cohort effects, or a cohort trend restricted to be linear.
- **Inconsistent reference group.** The reference group is "26-year-old workers in 1985" (p. 13), but the sample is said to start in 1990.
- **No formal statistic for the GDP correlation.** The claim of a "strong correlation with GDP growth" is not quantified; a correlation coefficient and confidence interval should be reported.
- **Figures cannot be assessed.** The figures are referenced but their content (axes, units, denominators) cannot be fully assessed from the manuscript. It should be stated whether rates are per unemployed or employed person, and annual or quarterly.

### 4.2 Entry probits (Section 5)

- **Identification of the cyclical effects.** The "pro-cyclicality" result, the paper's first main finding, rests on the national UR and recession-dummy coefficients in pooled probits with cohort effects but no year effects (Tables 12 and 17). Over 1990–2015, Spanish unemployment fell secularly from 1994 to 2007, while SE entry trended up (Section 4). The national UR coefficient therefore likely combines trend and cycle. Several pieces of the paper's own evidence complicate the pro-cyclical reading:
  - **Year effects in Table 13.** Entry from U is strongly positive in 2013–2015, a period of very high unemployment, and negative in 1995–1998.
  - **Table 14.** In 2010–2015 the UR coefficient turns positive (0.0128, t = 10.9).
  - **Table 19.** The recession dummy is insignificant once year effects are included (see 4.3).

  A cleaner design would use province-level unemployment with year (or year × quarter) fixed effects, so that identification comes from regional deviations. Footnote 12 says regional UR gives "virtually no difference," but it is not stated whether year effects were included; these results should be reported. Detrending the national series is a minimal alternative.

- **Composition of the unemployment pool.** In recessions the pool of unemployed grows and changes composition toward less attached and less productive workers. A lower per-capita transition probability is fully compatible with a higher number of U→SE flows, i.e., a push effect in levels. To make the contrast with the push/pull literature meaningful:
  - report flows in levels and as a share of the labor force, alongside conditional probabilities;
  - discuss how conditioning on observables addresses, or fails to address, changing selection into the pool.

- **Omitted unemployment duration.** Alba-Ramirez (1994), discussed on pp. 4–5, emphasizes duration dependence in U→SE transitions, and the push mechanism is fundamentally about duration. Elapsed unemployment duration, and for UI recipients the remaining entitlement or proximity to exhaustion, should be included. The MCVL's exact dates make this feasible.

- **Inference.** The probit pools millions of repeated person-quarter observations (N = 6.6M and 23M), but it is not stated whether standard errors are clustered by individual.
  - With samples this large, t-statistics are uninformative; the emphasis should be on economic magnitudes.
  - Average marginal effects should be reported, rather than only predicted probabilities for a single hypothetical worker (Table 4).

- **Economic magnitudes are overstated.** The text says "Changes in the unemployment rate have a sizable impact on the probability of entering self-employment" (p. 19). Yet Table 4 implies that a 5 pp increase in the UR lowers quarterly entry from E by 0.01 pp (from 0.38%) and from U by 0.15 pp (from 2.97%). These effects are small, especially next to the gender and education gradients.

- **Unobserved heterogeneity and model choice.** The paper claims (p. 2, p. 5) to "deal with unobserved heterogeneity," but the probits contain no individual effects. A random-effects probit, or a correlated random-effects specification using pre-period history, would deliver on this claim. A multinomial or competing-risks model of exits from U to E versus SE (fn. 9) would be more natural than a binary model. Pooling transitions to E with staying in U as the "0" outcome makes the interpretation of covariates such as UI receipt ambiguous.

### 4.3 Survival analysis (Section 6.1)

- **Error in equation (6).** As written, c_i = 1 denotes a censored spell, yet c_i multiplies ln h_i(d_i). The indicator should equal 1 when the exit to unemployment is observed.
- **Time-invariant versus time-varying covariates.** The text states that covariates are "treated as time invariant" (p. 23), but Table 19 includes province UR, a recession-quarter dummy, and year dummies. It should be clarified whether these are measured at entry or updated over the spell.
- **Overstated cyclical result.** The text says both the unemployment rate and "the effect of the business cycle" increase the hazard (p. 24). In Table 19, however, the recession-quarter coefficient is −0.0034 (t = −0.16). With a full set of year dummies, the recession dummy is close to collinear, so it is not interpretable.
- **Missing elements.**
  - The baseline hazard γ(t) is not reported.
  - There is no correction for unobserved heterogeneity (frailty), e.g., a gamma or mass-point distribution, which matters for duration-dependence interpretations.
  - "Age 45+" (t = −0.49) and the education coefficients that are non-monotone in the opposite direction from the text's claim deserve comment.
- **"Unemployed before" result.** This coefficient (0.323) is the key result supporting "negative selection." It should be shown to be robust to controlling for prior earnings and prior contract type, and to restricting entrants from E to those with a recent salaried spell. Otherwise the comparison group mixes direct labor-market entrants into SE with job-to-SE movers.
- **Duration statistics in Table 6.** These are computed over 2005–2015 after "dropping the first 15 years" (fn. 15). It is unclear whether they are durations of completed spells, of spells in progress (which are length-biased), or Kaplan–Meier-based. Right-censoring at 2015 must be handled. Footnote 15's phrase "by design the self-employment spells start in 1990" also needs clarification.
- **Competing risks.** Footnote 17 states that SE→E exits are rare, so treating them as censored is innocuous. Since the paper's broader argument concerns SE as a stepping stone to protected jobs, that rate should be reported explicitly. It is itself an important finding.

### 4.4 Career types and returns to experience (Sections 6.2.1–6.2.3)

- **Groups defined on outcomes.** Groups are based on the main status before age 40, which is an outcome realized jointly with earnings over the same ages.
  - The resulting comparisons describe differences across career types; they do not estimate the "returns to self-employment."
  - The language in Section 6.2.3, e.g., "self-employment ... is not a successful option to escape labor market duality" (p. 31), and in the conclusion is causal in tone and should be softened substantially.
  - At a minimum, the paper should show pre-determined characteristics (education, cohort, first-job characteristics) by group.
- **Identification of the linear experience term.** Experience is constructed from "the first date of entry of the worker in the labor market" (p. 30), i.e., potential experience. With person fixed effects and year effects, potential experience is perfectly collinear: experience = year − entry year, and entry year is absorbed by the person effect. The linear experience coefficient in Table 20 is therefore not separately identified unless experience is actual experience with gaps. Yet the cumulative returns in Table 9 depend heavily on that linear term. The authors must clarify the definition and the source of identification. Topel's (1991) two-step estimator, which the paper cites but does not implement, exists precisely to address this and the tenure-endogeneity problem.
- **Tenure.** Tenure is plausibly endogenous (Altonji–Shakotko/Topel issues). For the self-employed, "tenure" means business age, so returns are not comparable across groups.
- **Group (I) uses contribution bases** in SE years (see 3.3), so its returns to experience mix true earnings growth with contribution-base choices. Column (II) is more informative, though it conditions on post-40 outcomes.
- **Omitted permanent-worker returns.** Table 9 omits permanent workers, though they are estimated in Table 20. Including them would help readers.
- **Contract upgrading as a mechanism.** The higher returns for the "predominantly temporary" group likely reflect transitions to permanent contracts (36% obtain one, p. 29). It would help to separate wage growth within contract type from upgrading.
- **Cohort coverage.**
  - Figure 5 uses a balanced panel from ages 22 to 47 within the observation window, which restricts the sample to a narrow set of birth cohorts.
  - Figure 6 shows profiles up to and beyond 50, which requires older cohorts.
  - The cohorts used in each exercise should be reported, along with a discussion of cohort composition, since profiles by age then mix cohort effects.
- **Mislabeled columns.** The labels for Table 20 columns (II) and (III) ("never self-employed after 40" versus "ever self-employed after 40") do not match Table 9's note ("only those always in salaried worker after 40"). This should be harmonized.

### 4.5 Income process (Section 6.2.4)

- **Missing implementation details.**
  - Which moments are targeted? With 31 ages there are far more than 196 age-specific variance–covariance moments, so a lag truncation must be involved.
  - What weighting matrix is used?
  - How are zeros and partial-year earnings treated, especially for fixed-term workers with unemployment spells?
  - Are UI benefits included in income?
  - How is the fixed effect separated from ρ_h at the first age?
- **Interpreting the fixed-term variance.** If annual earnings include months of non-employment, the higher variance for fixed-term workers reflects employment risk rather than wage risk. This is consistent with the authors' interpretation (p. 34), but it should be stated explicitly. Ideally, the paper would decompose the variance into hours or employment and wage components.
- **No standard errors.** No standard errors are reported for Figure 7, and only LOWESS-smoothed paths are shown. Inference on cross-group differences is therefore not possible. Bootstrapped confidence bands are needed.
- **Mechanical low SE variance.** As noted in 3.3, the lower variance for the predominantly self-employed is likely mechanical if SE-period contribution bases are included.
- **Persistence interpretation.** The statement on p. 32 refers to "salaried workers" without specifying whether permanent and temporary workers are pooled.

---

## 5. Do the results support the conclusions?

- **Pro-cyclical entry.** This is only partially supported. It holds in pooled specifications without year effects, but it is contradicted in 2010–2015 and is not robust to the concerns in 4.2. It also ignores the distinction between flow levels and conditional probabilities.
- **"Negative selection" from unemployment.** This needs a definition.
  - Within the unemployed, entrants have higher prior earnings and tenure and are more often previously permanent (Table 12), which is positive selection within the pool.
  - The "negative" claim refers to entrants from U versus entrants from E, and rests on survival (Table 19) and contribution-base earnings (p. 21).
  - The abstract should state precisely what selection means.
- **Self-employment as insurance with lower returns.** This is not well supported, given the contribution-base issue, the outcome-based grouping, and the experience-identification problem.
- **Policy conclusions.** These are not supported by the analysis. The abstract states that "these facts call for a revision of active labor market policies," and pp. 3 and 34–35 argue that UI-linked subsidies induce negative selection and that training policies are needed. However, no subsidy or ALMP variation is analyzed and no counterfactual is estimated. The authors themselves note on p. 34 that disentangling selection "is beyond the scope of this paper."
  - Spain's reforms during the sample period (changes to UI capitalization rules, reduced-contribution schemes for new self-employed, the 2012 labor reform) offer potential quasi-experimental variation.
  - Exploiting such a reform would greatly strengthen the policy relevance.
  - Otherwise, the policy discussion should be framed as motivation for future structural work.
- **External validity.** The claims about the gig economy and the US/UK (pp. 3, 36) are speculative. The cited source (Amaral, 2011) concerns declining US labor-market fluidity, not the gig economy. There is also an internal tension: the text says new short-term jobs have "reduced worker turnover." These passages should be removed or substantially qualified.

---

## 6. Presentation and minor comments

1. **Structure.** The paper reads as several loosely connected exercises. A clearer organizing question would improve coherence. One candidate: "Is self-employment a stepping stone out of unemployment and fixed-term employment in a dual market?" Each section could then be tied to it. The introduction's five findings could be reorganized around this question.
2. **Transition timing (p. 16).** "The end of a given quarter q and the next one q−1" should read q−1 and q.
3. **Sign errors in t-statistics.** Several t-statistics have the wrong sign:
   - Table 12: Energy −0.186 (6.33); Public administration −0.140 (7.23).
   - Table 17: Manufacturing −0.0607 (2.67); Energy, Public administration.
4. **Table 19.** For 2014, a coefficient of 0.165 with t = 3.70 is unstarred, which is inconsistent. In Table 20, "Ten.4/1000" should presumably be /10000.
5. **Table 15/16 interactions.** The interaction coefficients are positive and similar in size (about 0.19–0.23) across most industries, against a recession main effect of −0.248. It is unclear what the omitted industry is in the interaction. The text's interpretation (p. 20) that food, professional, and education sectors are "barely affected" while manufacturing is strongly affected does not obviously follow; manufacturing's interaction (0.195) is similar to the others. A table of implied recession effects by industry with standard errors would help.
6. **Table 3.** Entry and exit are normalized "with respect to the total number of self-employed within that age group." Entry normalized by the stock of SE is not a hazard; consider normalizing by the at-risk population.
7. **Table 4 baseline.** The baseline worker is "college graduate," but the schooling coefficients peak at 16 years and fall at 18. Specify which category is used.
8. **Sample sizes.** Report sample sizes, number of individuals, and number of spells for each analysis sample, and a sample-construction table showing how each restriction affects N.
9. **Inconsistent tenure terminology.** Table 1 reports "Tenure in years" of 6.7 for the self-employed, while p. 21 and Table 6 report business duration. Use consistent terminology.
10. **Survival statistics.** The claim that "30% of the self-employed become unemployed within 4 years" (p. 25) should be read off Table 8, which reports years 1, 2, 5, 10, 15, 20. Add year 4 or rephrase.
11. **Deflation.** Earnings are deflated with base year 2006, but the euro values in Table 4 and p. 21 do not state their base. Be consistent.
12. **Figures.** All figures should have labeled axes, units, and notes on sample and denominators. Figure 5 (sequence plot) should state the number of individuals and the selection rule.
13. **Abstract and introduction wording.** "These facts call for a revision of active labor market policies" should be softened, consistent with 5 above.
14. **Typos and phrasing.** Examples: "spanish" (p. 1); "has has" (p. 9); "workhouse model" (p. 31, presumably "workhorse"); "aﬀect increase" (p. 24); "reminder" (p. 24); "Real state" (Table 7); "Oxford Bulleting" (references).

---

## 7. Overall assessment

The paper addresses an interesting and policy-relevant question with excellent data, and it contains a number of useful descriptive facts. These include:

- the age gradient and cohort trends in SE entry;
- the lower survival of entrants from unemployment;
- the life-cycle trajectories in Figure 5;
- the low rate of SE-to-paid-employment transitions.

In its current form, however, the main conclusions are not yet credible enough for a refereed economics journal, for three reasons:

1. **Measurement.** Contribution bases are used as SE income, unemployment is not observed without UI, and the retrospective sample is selected on post-2005 affiliation. Together these threaten the earnings, variance, and survival results.
2. **Identification and implementation.** The cyclical effects are not separated from trends, unemployment duration is omitted, the linear potential-experience term is unidentified with person and year fixed effects, groups are defined on outcomes, and the likelihood contains an error.
3. **Overreach.** The policy and external-validity conclusions are not supported by the evidence.

**Recommendation:** major revision. The minimum requirements are:

- addressing the measurement issues in Section 3, and in particular removing or validating SE contribution bases in the income-risk comparison;
- re-estimating the cyclical effects with regional variation and year fixed effects, and adding unemployment duration;
- fixing the identification of the experience profiles;
- reporting proper inference throughout;
- substantially revising the policy claims.

A revised version that exploited a Spanish policy reform affecting SE entry incentives would make a considerably stronger and more distinctive contribution.