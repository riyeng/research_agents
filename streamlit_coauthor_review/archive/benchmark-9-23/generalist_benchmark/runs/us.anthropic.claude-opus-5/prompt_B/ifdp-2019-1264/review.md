# Referee Report

**Manuscript:** "The Self-Employment Option in Rigid Labor Markets: An Empirical Investigation"
**Authors:** Joaquin Garcia-Cabo and Rocio Madera
**Venue:** Federal Reserve Board IFDP No. 1264 (evaluated as a submission to a good general-interest or field journal in labor/macro — e.g., *Labour Economics*, *European Economic Review*, *Journal of Human Capital*)

---

## 1. Summary of the Paper

The paper asks who becomes self-employed, and what the labor-market returns to self-employment are, in a labor market characterized by stringent employment protection and severe contract duality. The setting is Spain, and the data are the *Muestra Continua de Vidas Laborales* (MCVL), a 4% sample of Social Security records covering roughly 1.2 million individuals per year, with retrospective histories back to 1980 and coverage through 2015.

The empirical work has four components:

1. **Descriptive/decomposition analysis** (Section 4): age, cohort and year profiles of transitions into self-employment (SE) from unemployment (U) and from paid employment (E), using the Deaton–Paxson (1994) restriction to separate age, cohort and cycle.
2. **Probit models of entry** (Section 5): quarterly transitions U→SE and E→SE as functions of demographics, prior-spell characteristics (earnings, tenure, contract type, part-time, industry), UI receipt, and cyclical indicators (national unemployment rate, CEPR recession dummies).
3. **Survival analysis** (Section 6.1): a discrete-time proportional hazard model (Narendranathan–Stewart, 1993) for exit from SE into unemployment, plus Kaplan–Meier estimates by subgroup.
4. **Life-cycle earnings analysis** (Section 6.2): trajectory descriptives; a Topel (1991)-style fixed-effects Mincer equation estimated separately by "predominant employment status before age 40"; and an age-dependent income process à la Karahan–Ozkan (2013) estimated by GMM.

Main findings: entry into SE is procyclical from both U and E; entry from U is lower for women, the less educated, younger cohorts, previously fixed-term workers and UI recipients, and higher in prior earnings and tenure; entry from E is higher for fixed-term and part-time workers and lower in wage and tenure; SE survival is lower for entrants from unemployment and for entrants in recessions; and workers predominantly self-employed before 40 have roughly half the returns to experience of workers predominantly on fixed-term contracts, but face substantially lower variances of persistent and transitory shocks. The authors conclude that self-employment in a dual labor market "insures against high turnover ... at the cost of flatter earnings profiles" (p. 34), and that active labor market policy should shift from unemployment-linked start-up subsidies toward training and skill accumulation.

---

## 2. Overall Assessment

The paper has a genuinely valuable ingredient — an administrative panel that is far superior to the survey data used in the prior Spanish literature (Alba-Ramirez 1994; Carrasco 1999) — and it puts that data to work on a question that matters for European labor market policy. The combination of a cyclical entry analysis, a survival analysis, and a life-cycle earnings/risk analysis within one dataset is a real contribution in terms of descriptive scope, and the risk-versus-return trade-off in Section 6.2.4 is the most interesting and novel result in the paper.

However, in its present form the paper reads as a *set of descriptive exercises loosely bound together* rather than as a paper with a well-posed identification problem and a sharp answer. The central weaknesses are:

- **No identification strategy.** Every estimate in the paper is a conditional correlation. This is defensible for Sections 4–5 if the paper is framed as descriptive, but Section 6.2 draws causal-sounding conclusions ("self-employment ... is not a successful option to escape labor market duality," p. 31) and policy prescriptions from selection-ridden comparisons, while simultaneously conceding that "a deeper analysis is required ... to disentangle the role of selection" (p. 34). The paper cannot have it both ways.
- **The headline "procyclicality" result is asserted rather than established,** and is confounded with composition of the origin pool (see §5.2 below). This is the paper's most emphasized finding and it rests on the weakest foundation.
- **Known measurement problems with self-employed earnings in the MCVL are acknowledged in a footnote (fn. 20, p. 29) but not confronted,** even though the earnings comparisons in Section 6.2 and the variance estimates in Section 6.2.4 depend entirely on them.
- **Presentation is under-polished:** figures lack readable axis labels and units in the text as transmitted, no measure of fit or marginal effects is reported in the main text, and the paper lacks a clear statement of what is new relative to Carrasco (1999) beyond better data.

My recommendation is **major revision**. The data and the risk-return finding justify publication, but the paper needs (a) a decision about whether it is descriptive or causal and consistent execution of that decision, (b) substantially more work on the SE earnings measure, and (c) a tightened, better-motivated framing.

---

## 3. Importance and Originality

**Strengths.** The question is timely and policy-relevant. The observation that most existing evidence on entrepreneurship comes from flexible labor markets (US: Evans–Leighton 1989, Poschke 2013; Sweden: Humphries 2018) is correct and motivates the exercise. Documenting that Spanish self-employment is quantitatively comparable in size to the stock of temporary workers and the unemployed (Figure 1, p. 11) is a nice framing device.

**Concerns.**

1. **Incremental contribution over Carrasco (1999) is not sharply articulated.** Section 2 describes Carrasco's limitations (male household heads, ≤8 quarters). That is a legitimate data improvement, but the authors should state explicitly which of Carrasco's findings are overturned, which are confirmed with greater precision, and which are new. As written, several probit results (UI receipt reduces entry; cyclicality) are described as "in line with the findings of Carrasco (1999) and Alba-Ramirez (1994)" (p. 18), which makes the reader wonder what the new data buys us. The genuinely new material is Sections 6.1–6.2; the paper should be reweighted accordingly.

2. **The framing around "rigid labor markets" is not operationalized.** The abstract and introduction promise an analysis of "rigidities that affect workers' outside options," and the introduction argues (p. 2) that in rigid markets the push–pull dichotomy is incomplete because "policy-related forces, such as the degree of employment protection, affect workers' outside option." But there is no variation in employment protection exploited anywhere in the paper — no cross-country comparison, no reform, no differential exposure. The fixed-term/permanent contract dummy is the only proxy, and it is entered as a control, not as a source of identification. Either exploit a reform (Spain had several: 1994, 1997, 2001, 2010, 2012, and the 2010/2013 self-employment capitalization changes), or drop the rigidity framing and present the paper as "Self-employment in a dual labor market: evidence from Spain." The current framing over-promises.

3. **"These facts call for a revision of active labor market policies in place"** (abstract) is too strong given what is estimated. See §8 below.

---

## 4. Conceptual/Theoretical Framework

The paper's only formal apparatus is the latent-index statement in equations (1)–(2) (p. 16): the worker becomes self-employed if the expected income difference $d_i^* = \beta X_i + \varepsilon_i > 0$.

This is inadequate as a conceptual frame for the question the paper poses, for three reasons.

- **It is static and abstracts from precisely the mechanism the paper ends up emphasizing.** The interesting finding in Section 6.2.4 is a *risk–return trade-off*. A one-period expected-income comparison cannot rationalize that: one needs risk aversion, incomplete markets, and an option value of searching for a permanent contract. A minimal two- or three-state dynamic occupational choice sketch — where the value of continued search depends on the (contract-specific) offer distribution, and where SE is a state with lower mean and lower variance — would organize the entire paper and would make the predicted signs in Section 5 testable rather than merely reported.
- **The push–pull distinction is invoked (p. 2, p. 14) but never given testable content.** The authors interpret the hump-shaped age profile from U and the declining profile from E as "consistent with the push-pull view" (p. 14). But if push dominates in recessions and pull in expansions, the *aggregate* cyclical pattern is ambiguous, which the authors themselves note. Since they find entry from *both* origins is procyclical, the natural inference is that pull dominates throughout — yet the paper calls the positive correlation "very surprisingly" and "puzzling" (p. 15). It is not obviously puzzling: financing constraints, demand for the products of new businesses, and the fact that liquidity from prior earnings (which the probits show matters strongly) is depleted in recessions all push the same way. The paper should engage with this economics rather than labelling the result a puzzle.
- **Equation (1) is written with individual subscripts only, no $t$,** yet estimated on a quarterly panel. The relationship between the stated model, the estimating equation, and the panel structure needs to be made explicit.

---

## 5. Data, Measurement, and Empirical Strategy

### 5.1 Data and sample construction

The MCVL description (Section 3) is competent and the discussion of the contribution-regime variable for identifying SE (p. 7) is a real strength relative to self-reported measures. Several issues need attention:

- **Sample selection into the 2004 frame.** The sample is drawn in 2004 and histories are retrospective (p. 6, fn. 1). This mechanically conditions on survival to 2004 — individuals who died, emigrated, or permanently exited Social Security before 2004 are absent. For a paper that uses data back to 1990 and estimates cohort effects and survival rates, this is a first-order concern, not a footnote. The authors should quantify it (e.g., compare aggregate MCVL-based SE rates by year to EPA/INE aggregates for 1990, 1995, 2000) and discuss the direction of bias, particularly for the cohort effects in Figures 2–3 and the long-duration survival rates in Table 8.
- **Non-employment vs. unemployment.** Footnote 6 (p. 9) concedes that non-UI unemployment cannot be distinguished from non-participation. Since the U→SE transition is one of the two central objects of the paper, and since UI receipt is itself a right-hand-side variable, this is important. What exactly is the denominator in the U→SE probit? Table 12 reports N = 6,618,160 person-quarters, but the paper never states how a person-quarter enters the "unemployed" risk set. This must be spelled out precisely, and the sensitivity of results to alternative definitions (e.g., requiring a prior employment spell within 12 months; requiring subsequent re-entry) reported.
- **Self-employment earnings.** Footnote 20 (p. 29) states that SE earnings are "self-reported basis of contribution, and hence, subject to higher measurement error." This understates the problem. In the Spanish RETA system, the self-employed *choose* their contribution base, the large majority historically choose the minimum, and the base is bounded above and below. This is not classical measurement error; it is severe censoring/bunching at the floor. The evidence is visible in the authors' own Table 10 (p. 39): median SE earnings are €799.7–€868.6 across *all twelve* industries, i.e., essentially the minimum base, while means differ. Consequences:
 - The comparison of SE and salaried earnings levels (Table 1, p. 12; left panel of Figure 6) is uninterpretable.
 - The estimated returns to experience and tenure for the "predominantly self-employed" group in Table 9/Table 20 are attenuated by construction if the base is sticky at the floor.
 - **Most importantly, the finding that self-employed workers face lower variances of persistent and transitory shocks (Figure 7) may be largely an artifact of the contribution base being a choice variable that workers do not adjust.** This is the paper's most novel result and it is the one most exposed to this problem.

 The authors *do* provide a partial fix — the right panel of Figure 6 and column (II) of Table 20 restrict to earnings observed while in salaried work. This is the right instinct and should be elevated from a secondary check to the primary specification for anything involving SE earnings. But it does not solve the Figure 7 problem, since the income-process estimation appears to use all earnings including SE spells. At minimum: (i) report the share of SE person-years at the minimum and maximum contribution base, by age and year; (ii) re-estimate Figure 7 using only salaried earnings for all groups (i.e., risk *conditional on being in paid employment*, comparing those with and without prior SE experience); (iii) if possible, cross-validate against a source with true SE income (e.g., the MCVL fiscal module, *Muestra de declarantes de IRPF*, or the EFF).

- **Minor:** the industry classification into 12 groups should be documented in an appendix table. "Transportation and trade" at 32.3% of the self-employed (Table 2) is a very large and heterogeneous bin — retail trade and road transport are economically different activities and should probably be separated.

### 5.2 The cyclicality result

This needs the most work.

- **Composition of the risk set is not controlled.** The probit U→SE hazard is estimated on the pool of unemployed. That pool changes dramatically in composition over the cycle (in 2009–2013 it fills with displaced construction workers, longer-duration unemployed, etc.). Even with the included controls, the estimated recession coefficient conflates a behavioral response with unobserved compositional change. Individual fixed effects are not used in the probit, and the paper does not exploit within-person variation at all in Section 5. At a minimum, report a specification with individual random/fixed effects (or a linear-probability model with worker fixed effects), and report results conditioning finely on unemployment duration.
- **The cyclical indicators are collinear and partly redundant.** The national unemployment rate and the CEPR recession dummy are both included (Table 12). The national UR coefficient is −0.0045 (t = −17.6) and recession is −0.065 (t = −17.6); in Table 14 the 2010–2015 sub-sample flips the UR coefficient to *positive* (+0.0128, t = 10.9) while recession stays negative. The authors call this "an interesting result" (p. 20), but a sign flip on the key cyclical variable in the most policy-relevant sub-period is a red flag, not a curiosity. It suggests the two variables are picking up trend and cycle in an unstable way. Options: use a cyclical indicator with genuine cross-sectional variation (province × quarter UR, or better, a Bartik-type local-demand shock built from pre-period industry composition), and separate the level from the change in the UR.
- **Province-level variation is mentioned as a robustness check "with virtually no difference"** (fn. 12, p. 19) but the results are not shown. Given that the province-level UR *is* used in the hazard model (Table 19), and given the huge regional dispersion in Spanish unemployment, this should be a main specification, with province and quarter fixed effects, so that the cyclical coefficient is identified off within-region variation rather than national time series with 3 recessions.
- **Standard errors.** The probit tables report t-statistics in the tens, sometimes in the 90s (Table 12: Female, t = −91.4). With ~6.6 million and ~23 million person-quarter observations and only ~1.2 million individuals — and with cyclical variables that vary only at the national-quarter level (104 clusters) — these standard errors are certainly far too small. Serial correlation within worker is ignored, and the Moulton problem for the aggregate regressors is ignored. Please cluster at the individual level (and two-way, individual × quarter, or at province × quarter for the cyclical terms). I would expect the cyclical coefficients in particular to lose a great deal of precision.
- **Marginal effects.** Table 4 (p. 19) is the right idea and is the most useful table in Section 5. But it should be expanded and moved into the main body with standard errors on the predicted probabilities, and average marginal effects should be reported alongside probit coefficients throughout. Raw probit coefficients are hard to read and the appendix tables are currently unreadable walls of numbers.
- **Deaton–Paxson decomposition.** The identifying restriction (year effects are detrended and sum to zero, so all growth is attributed to age and cohort) is stated (p. 13) but its consequences for the paper's interpretation are not. The authors then interpret the "cyclical component" (red line, right panels of Figures 2–3) as correlating positively with GDP growth. But by construction the year effects have been purged of trend; whether the residual correlates with GDP is informative only if the true cohort trend is correctly specified. Please (i) show the raw year effects alongside the restricted ones, (ii) report the actual correlation coefficient with GDP growth rather than asserting "strong correlation" from eyeballing a figure, and (iii) show robustness to the alternative normalization (e.g., Hall's or the "two adjacent cohorts" restriction).

### 5.3 Survival analysis

- The competing-risks treatment following Narendranathan–Stewart (censoring exits to paid employment) is stated correctly, and the requirement that destination-specific hazards depend on disjoint parameter subsets is acknowledged (fn. 16, p. 24). But that assumption is strong and, for this application, questionable: the same underlying business quality shock presumably drives both "fail into unemployment" and "quit into a good salaried job." The paper should either estimate a genuine competing-risks model with correlated risks or, more practically, show the full multinomial/cause-specific hazards and discuss how much the SE→E destination matters. Footnote 17 says SE→E transitions are few, but their number is never reported. Please report the destination composition of SE exits.
- **No unobserved heterogeneity (frailty).** In a duration model with a semi-parametric baseline and no frailty term, the estimated baseline hazard's negative duration dependence is confounded with dynamic selection. Since one of the paper's key claims is about *survival differences by origin of entry*, and since origin of entry is itself selected on unobservables, a frailty specification (gamma or discrete mixture) is essentially required.
- **"Unemployed before" is the treatment of interest** (Table 19: coefficient 0.323, t = 29.0) but it is obviously endogenous. Workers who reach SE via unemployment differ in ways the covariates do not capture. Table 5 (p. 21) shows that observables barely differ across the two groups (e.g., 49.5% vs. 48.7% less-than-HS), which the authors present as reassuring; I read it the opposite way — if observables do not distinguish the groups, then the large hazard difference is likely driven by unobservables (displacement shock, liquidity, business quality) rather than by the "origin of entry" per se. The language on p. 20 ("we specifically show how the survival of a business is lower if a worker enters self-employment from unemployment") is causal and should be softened, or the claim should be supported by a design (e.g., comparing entrants displaced by mass layoffs vs. voluntary quits; or exploiting the capitalization-of-UI rules).
- **Recession quarter is insignificant in Table 19** (−0.0034, t = −0.16), which appears to contradict the text on p. 24 ("the effect of the business cycle affect increase the hazard") and the Kaplan–Meier result that survival is lower for recession entrants (p. 25, Fig. 4). Please reconcile: is the relevant variable the state of the cycle *at entry* or *at each duration*? The KM comparison conditions on entry cohort; the hazard model uses a time-varying dummy. These are different objects and the text conflates them.
- Table 19 includes year dummies *and* a recession dummy *and* the province UR — near-perfect collinearity. Something has to go.

### 5.4 Life-cycle earnings and income process

- **The grouping variable is endogenous and forward-looking.** "Predominant status before 40" is determined by the entire history 22–40, and the earnings profiles are then plotted over the *same* ages (Figure 6 starts well before 40). The comparison therefore conditions on the outcome. This is a classic conditioning-on-the-future problem: a worker is classified "predominantly fixed-term" partly *because* he had good enough offers to keep getting hired; the self-employed classification partly reflects poor salaried options. Comparing their age-earnings slopes is not informative about "returns to self-employment." The authors are aware of this ("worker heterogeneity and selection play a role," p. 29) but then report Table 9 as "estimated cumulative returns to experience" and conclude that "self-employment ... is not a successful option to escape labor market duality" (p. 31). That conclusion is not supported.

 Constructive suggestions: (i) classify on the basis of status in a *fixed early window* (e.g., ages 22–25, or first 3 years of labor-market entry) and follow outcomes thereafter; (ii) exploit the Spanish UI-capitalization policy, which conditions eligibility on remaining UI entitlement and age, to instrument for SE entry (there are age thresholds and reform dates — e.g., the 2010 and 2013 expansions — that could support a diff-in-diff or RD); (iii) compare displaced workers who did vs. did not enter SE, matching on pre-displacement earnings trajectories; (iv) at minimum, add a pre-trend/event-study around SE entry so the reader can see whether the "flat profile" pre-dates SE.

- **Equation (7) with person fixed effects plus quartics in experience and tenure** cannot separately identify age, experience and tenure returns without additional restrictions (the Topel two-step exists precisely because within-job OLS on tenure is biased by job-match selection). The paper cites Topel (1991) and Buchinsky et al. (2010) but then runs a straightforward FE regression and calls the tenure coefficients "returns to tenure." Please either implement Topel's two-step or a Buchinsky-style correction, or relabel these as descriptive within-worker earnings gradients. Also note the estimated tenure coefficient for group (II) in Table 20 (0.347 with quartic terms −7.874, 6.340, −1.649) is wildly different from the others and implies an implausible profile shape; this should be investigated (small N? short tenures?). Group sample sizes are never reported in Table 20 — please add them.

- **Income process (Section 6.2.4).** The GMM setup is standard and the age-varying specification is a sensible import from Karahan–Ozkan. Issues:
 - 196 moments, 93 parameters, non-parametric in age — with what weighting matrix? What are the standard errors on $\rho_h$, $\sigma^2_{\eta h}$, $\sigma^2_{\epsilon h}$? Figure 7 shows LOWESS-smoothed point estimates with no confidence bands. Given that many of the differences across groups look modest relative to the visible noise, bands are essential before claims like "persistence is higher for workers that are predominantly permanent" (p. 32) can be sustained.
 - **Selection on the earnings sample.** The process is estimated on observed earnings. Fixed-term workers have frequent zero-earnings spells (unemployment); self-employed workers have longer continuous spells. If zeros/gaps are dropped, the higher measured variance for fixed-term workers is partly a selection artifact and partly the very thing being measured — the paper should be explicit about whether annual earnings include zeros for non-employed months, and should show results for both treatments. As it stands, "the variance experienced by the latter is higher ... due to the high turnover in these jobs" (p. 34) is close to a tautology given the construction of the outcome.
 - **Contribution-base censoring again.** See §5.1. Both the AR(1) persistence and the transitory variance for the self-employed are mechanically compressed if the base is bounded and infrequently adjusted. Please report the estimation restricted to salaried earnings only.
 - The claim that SE "insures against the high turnover from unstable fixed term contracts, but at a cost of flatter earnings profiles" (p. 34) is the paper's most attractive idea. To make it credible one needs a welfare metric (e.g., certainty-equivalent lifetime consumption under standard preferences), not just a mean and a variance. A simple back-of-envelope CE calculation would considerably strengthen Section 6.2.4 and would directly support the policy discussion.

---

## 6. Do the Results Support the Conclusions?

Partially.

**Supported.** (i) The descriptive characterization of who is self-employed and how SE spells look in administrative data; (ii) the direction of the observable gradients in entry (gender, education, prior contract type, prior earnings, tenure, UI receipt) — these are robust-looking conditional correlations; (iii) the qualitative fact that SE spells begun from unemployment are shorter on average (Table 6) and that survival is lower for that group (Fig. 4).

**Not adequately supported.**
- "The probability of becoming self-employed is pro-cyclical" as a *behavioral* statement (Finding 1). What is shown is that a recession dummy and the national UR enter negatively in a pooled probit on a compositionally shifting risk set, with implausibly small standard errors and a sign flip in 2010–2015.
- "Workers who spent a predominant share of their careers before age 40 in self-employment earn less than recurrent fixed-term workers ... due to both lower returns to general experience and tenure" (Finding 5). The "due to" is not established; the grouping conditions on the outcome and the tenure returns are not identified.
- "These facts call for a revision of active labor market policies in place" (abstract). The paper does not evaluate any policy.
- The claim that the negative selection is *induced* by policy — "Most self-employment promotion policies in place have subsidies for those in unemployment, while these funds are not available for workers in paid-employment, thus inducing negative selection" (p. 3) — is a causal claim about a specific policy that is never tested. The paper documents that entrants from U are worse on average; it provides no evidence that the subsidy design is what generates this.

**Internal inconsistency to fix.** Finding 2 in both the abstract-level summary and the conclusion (p. 35) states that entry from unemployment is "lower for ... young" workers. But the probit shows age enters with a positive linear and negative quadratic term (peak in the early 40s, p. 14) and, separately, *later cohorts* have systematically *higher* entry probabilities (Table 12: 1985–89 cohort +0.458). Table 4 shows ages 25–30 at 2.32% vs. 2.97% baseline (age 35). The text on p. 18 is muddled on the age/cohort distinction ("younger cohorts are more likely to enter ... one reason could be that ... these workers have already transitioned"). Please separate the age effect from the cohort effect cleanly in the stated findings.

---

## 7. Robustness and Alternative Explanations

Robustness in the current draft consists of splitting the probit by period (Table 14) and adding recession × industry interactions (Tables 15–16). This is thin. Please add:

1. **Alternative SE definitions.** The paper excludes the special agricultural/fishing regimes and resolves multiple simultaneous spells by seniority (p. 7). Both choices should be varied, including the earnings-based tie-break mentioned in fn. 5. Also: incorporated vs. unincorporated self-employed, and *autónomos societarios*, matter enormously for interpreting "entrepreneurship"; can the MCVL regime codes distinguish them?
2. **Employer vs. solo self-employed.** The policy discussion is about "long-lasting businesses which foster employment" (p. 35), but the paper never distinguishes self-employed with employees from solo self-employed. Since the MCVL contains firm identifiers and firm size, this seems feasible and would sharpen the policy relevance substantially.
3. **UI capitalization.** Spain's *pago único* / capitalization of UI for business start-up is central to the paper's policy message (p. 34) and to the interpretation of the negative UI-receipt coefficient. Can capitalization events be identified in the data (e.g., termination of UI with a lump sum, coincident with SE entry)? If so, this is a natural source of variation and would transform the paper.
4. **Frailty in the hazard; clustering everywhere; alternative cyclical measures.**
5. **Regional heterogeneity.** With province-level UR ranging enormously in Spain, a cross-regional analysis is an obvious and cheap robustness check that would also serve the "rigidity" framing (e.g., regions differ in enforcement, sectoral composition, local ALMP).

**External validity.** The paper claims (p. 3, p. 36) that the evidence is not specific to Southern Europe, citing Amaral (2011) on declining US turnover and the gig economy. This is a plausible motivation but an assertion. The mechanisms here depend on a specific institutional configuration (dual contracts with very large protection gaps, UI capitalization, RETA contribution-base choice). Either provide comparative evidence or temper the claim.

---

## 8. Policy Discussion

Section 6.2.4 concludes with a set of recommendations (training for the self-employed and the unemployed; reforming subsidy timing; reducing instability in temporary contracts). These are reasonable priors, but the paper's own evidence does not identify:

- whether SE experience *causes* lower human capital accumulation, or whether low-human-capital workers select into SE (the paper says "the analysis points towards lower human capital accumulation in self-employment," p. 34 — it does not, it points to lower measured earnings growth among a selected group);
- whether training would raise SE survival (no training variation is observed);
- whether shifting subsidies from unemployed to employed potential entrants would improve selection (the companion paper is mentioned on p. 3 but its results cannot be leaned on here).

I would recommend reframing the policy section as "implications for the design of structural models and for the parameters such models must match," which is what the authors actually deliver, and which is stated more accurately elsewhere in the paper (p. 3, p. 36).

---

## 9. Clarity, Organization, Presentation

The paper is readable, and Sections 3 and 4 are well organized. But presentation needs substantial work before publication.

**Figures.** As transmitted, Figures 1–8 have no captions describing axes, units, or samples beyond a one-line note (Figure 5 is the exception). Figures 2, 3 and 6 are central and must be self-contained: what is on the vertical axis (annual transition rate in percent? in levels?), what sample, what normalization. Figure 7 needs confidence bands, and the LOWESS bandwidth choice (0.8) should be justified or varied. Figure 5's trajectory plot is visually appealing but hard to read; consider sorting rows and adding the aggregate shares (currently Figure 8, buried in the appendix) as a companion panel in the main text.

**Tables.** All regression tables are in the appendix and report only coefficients and t-statistics. Please: (i) move the key specifications to the main text with average marginal effects; (ii) report N of individuals as well as observations, pseudo-$R^2$ or log-likelihood, and clustering; (iii) report group sample sizes in Table 20; (iv) Table 19 mixes year dummies, a recession dummy and province UR — resolve; (v) Table 20 headers say "Mean/Std" which presumably means coefficient and standard error — relabel.

**Writing/typos** (non-exhaustive):
- "spanish unemployment" (p. 1) — capitalize.
- p. 10: "Spain has has historically high unemployment."
- p. 24: "the effect of the business cycle affect increase the hazard" — ungrammatical.
- p. 3: "Section 5 describes the multivariate analysis ... to understand observed heterogeneity" and Section 6 "to characterize unobserved heterogeneity" — the survival and Mincer analyses do not in fact model unobserved heterogeneity (no frailty; FE absorb but do not characterize it). Rephrase.
- p. 16: "the next one q − 1" should be q + 1.
- p. 30: "reminder of this section" → remainder (p. 24).
- Equation (9) presents $z^i_h = \rho_{h-1} z^i_{h-1} + \eta^i_h$ and the text then says the process has "auto-correlation parameter $\rho$" (singular) — notation should be consistent with the age-varying $\rho_h$ actually estimated.
- The Topel (1991) and Buchinsky et al. (2010) references in the bibliography have identical titles ("Specific capital, mobility and wages: Wages rise with job seniority"); one is presumably mis-entered.
- Chib and Greenberg (1998) appears in the reference list but I did not find it cited in the text; a multivariate probit is mentioned as unnecessary (fn. 9) but not implemented.

**Structure.** Sections 5 and 6 are long and the reader loses the thread. Consider: state 3–4 hypotheses in Section 2 or a new conceptual section; then organize the empirical sections around them. Also, the intro's list of five findings is repeated verbatim in the conclusion (pp. 2–3 and 35–36); trim.

---

## 10. Summary of Required Revisions (prioritized)

**Essential**
1. Confront the RETA contribution-base problem head-on: document bunching, re-do all SE earnings analyses (Fig. 6 left panel, Table 9, Fig. 7) restricting to salaried earnings and/or with an external income source; qualify or withdraw the variance results if they do not survive.
2. Fix inference: cluster at the individual level; cluster or aggregate appropriately for national-quarter regressors; report marginal effects.
3. Re-do the cyclicality analysis with province × quarter variation, region and time fixed effects, and worker fixed effects (or explicitly address risk-set composition, including unemployment duration).
4. Replace or defend the "predominant status before 40" grouping — it conditions on the outcome. Use an early fixed window and/or add an event-study around SE entry.
5. Add frailty to the hazard model; report the destination composition of SE exits; reconcile the insignificant recession coefficient in Table 19 with the Kaplan–Meier results.
6. Add confidence bands to Figure 7 and report standard errors for the GMM parameters.
7. Align claims with evidence: soften causal language in Sections 6.1–6.2 and in the abstract; fix the internal inconsistency about young workers/cohorts.

**Strongly recommended**
8. Add a minimal dynamic occupational-choice framework to organize the predictions and to interpret the risk–return trade-off (including a CE-based welfare calculation).
9. Address the 2004 sampling frame / survivorship issue and benchmark to aggregate statistics for pre-2004 years.
10. Distinguish employer from solo self-employed.
11. Explore UI capitalization (*pago único*) as a source of identification; this would substantially raise the paper's contribution.
12. Either exploit institutional variation in employment protection or retitle/reframe away from "rigid labor markets."

**Presentation**
13. Self-contained figure notes; key tables in main text with marginal effects and sample sizes; copy-edit throughout; trim repetition between intro and conclusion.

---

I want to close by emphasizing what I think is valuable here. The dataset is excellent, the descriptive mapping of self-employment dynamics in a dual labor market is useful and, to my knowledge, not available elsewhere at this level of detail, and the risk–return trade-off between self-employment and fixed-term work is a genuinely interesting idea with clear implications for how one should think about "escaping duality." If the authors focus the paper on that idea, deal seriously with the measurement of self-employed income, and find even one credible source of quasi-experimental variation (UI capitalization looks most promising), this could be a strong paper. In its current form the ambition of the conclusions outruns the evidence.