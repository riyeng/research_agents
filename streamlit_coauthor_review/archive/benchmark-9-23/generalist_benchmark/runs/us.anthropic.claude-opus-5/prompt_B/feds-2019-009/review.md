# Referee Report

**Manuscript:** "Monetary Policy Strategies for a Low-Rate Environment" (FEDS 2019-009)
**Authors:** Ben S. Bernanke, Michael T. Kiley, John M. Roberts

---

## 1. Summary of the Paper

The paper asks how alternative monetary policy strategies perform when the neutral nominal interest rate is low (assumed to be 3 percent) and the effective lower bound (ELB, taken to be zero) is therefore a binding constraint a substantial fraction of the time. Its distinctive contribution relative to the antecedent literature — in particular Kiley and Roberts (2017), on which the simulation apparatus is built — is to relax the assumption that a new "lower-for-longer" (L4L) policy framework is fully credible with the public.

Method: stochastic simulations of the FRB/US model (500 replications of 200 quarters, with the first 100 quarters discarded as burn-in; shocks bootstrapped from 1970–2015 residuals). Ten policy rules are evaluated: two Taylor-type baselines, three flexible price-level-targeting (PLT) rules, three "temporary PLT"/threshold rules with varying inflation lookback memory, and two shadow-rate rules (Reifschneider–Williams and the Kiley–Roberts "change" rule). Each rule is simulated under two expectations regimes: full model-consistent expectations (MCE), and model-consistent expectations only in asset markets with VAR-based, regime-invariant expectations elsewhere (MCAP). The authors also report a single large negative consumption-shock experiment.

Main findings: (i) Taylor rules perform poorly in a low-\(r^*\) world under both expectations regimes; (ii) imperfect credibility (MCAP) reduces but does not eliminate the advantages of L4L rules; (iii) flexible PLT rules do poorly — strikingly so under MCAP (loss of 34.3 and 60.3 in Table 2, lines 3–4, versus 15.2 for the simple Taylor rule); (iv) temporary PLT with short (one-year) memory, the Reifschneider–Williams rule, and especially the Kiley–Roberts change rule perform well and robustly; (v) the general lesson is that robust rules must provide enough ELB stimulus without generating large post-liftoff overshoots.

The manuscript is very short (apparently an *AEA Papers and Proceedings*–style note, judging from the length, formatting, and the reliance on an online appendix). I calibrate my report accordingly: I do not expect a full-length paper's worth of derivations or robustness analysis, but I do expect the central claims to be adequately supported by what is reported, and the reader to be able to understand what was done.

---

## 2. Assessment

### 2.1 Importance and originality of the question

The question is first-order important for policy and remains so. The specific contribution — asking whether L4L strategies survive *imperfect credibility* — is the right question to ask, and it is posed crisply in the introduction (the two-part argument on p. 1: ineffectiveness if expectations don't move, and a costly overshoot if policymakers persist anyway, citing Brainard 2017). The MCAP device is an economical and transparent way of operationalizing "asset markets understand the new regime, households and firms do not."

Originality is more modest. The simulation machinery, the rule suite, and the statistics reported are largely inherited from Kiley–Roberts (2017); the MCE/MCAP distinction is standard in the FRB/US literature (Reifschneider–Roberts 2006; Brayton et al. 2014). Hebden and López-Salido (2018), acknowledged in footnote 1, cover overlapping ground with temporary PLT under MCE. The incremental step is real but incremental: the paper's value lies in combining an established model, an established credibility device, and a broadened rule suite, and in the specific ranking that emerges. For a short policy-oriented note that is an acceptable contribution; the authors are appropriately modest about it in the Conclusion.

### 2.2 Relation to the literature

Coverage is thin even by the standards of a short note. Some gaps that matter for interpretation:

- **Average inflation targeting / makeup strategies more broadly.** The rule suite excludes average inflation targeting, which by 2019 was a leading contender (and became the Fed's 2020 choice). Given that the paper's headline lesson is that *bounded* makeup ("short memory") beats *unbounded* makeup, AIT with a finite window is the natural rule to include, and its omission is conspicuous.
- **Robustness of PLT to model uncertainty.** There is an established literature on whether PLT-type rules are fragile across models and expectations assumptions. The finding here that flexible PLT is *worse than Taylor* under MCAP is one of the paper's most interesting results and should be connected to that literature rather than left as a stand-alone simulation output.
- **Learning models.** MCAP is one of several ways to model imperfect credibility; adaptive-learning approaches (Evans–Honkapohja style, or the Fed's own learning experiments) would be the obvious alternative and deserve at least a sentence explaining why the authors chose the regime-invariant-VAR route instead.
- **Effective lower bound level.** Taking the ELB to be exactly zero is asserted on p. 1 without discussion or citation, even though by 2019 negative policy rates were established in several jurisdictions.

### 2.3 Validity of the conceptual argument

The conceptual frame — robust rules must balance ELB stimulus against post-liftoff overshoot — is sensible and the paper's results are broadly consistent with it. But two conceptual issues need to be addressed.

**(a) MCAP is internally uncomfortable, and the paper does not confront this.** Under MCAP, bond yields are set by forward-looking agents who know and believe the rule, while households and firms form expectations from a small VAR that "importantly, are assumed not to change when the policy rule changes" (p. 2). This is a useful device, but it is not a coherent model of a transition: the long rate embeds the correct expected path of short rates, hence the correct expected path of inflation and output, while consumers and price-setters simultaneously expect something different, *permanently* (the assumption is imposed over the whole 100-quarter evaluation window, not just a transition). The authors motivate MCAP as describing "the situation during a transition" (p. 2), but the simulations treat it as a steady state. At a minimum the paper should (i) state explicitly that MCAP is a permanent, not transitional, assumption in the simulations, and (ii) discuss whether results would be better characterized by a *blend* or by a gradual transition from MCAP toward MCE, which is what the motivation actually implies. As it stands, the MCAP numbers plausibly represent a lower bound on L4L performance, and the paper would be strengthened by saying so and by reporting a transition experiment.

**(b) Interpretation of "imperfect credibility."** MCAP is not a model of imperfect credibility in the usual sense (agents doubt the central bank will follow through). It is a model of *non-model-consistent expectations formation*. These are conceptually distinct: a fully credible announcement might still fail to move expectations if agents use backward-looking rules, and a non-credible announcement is a different object altogether (it involves the possibility of reneging, which FRB/US as used here cannot capture since the rule is mechanically imposed). The paper slides between "imperfect credibility" (abstract, Section V) and "expectations outside the financial sector do not adjust" (end of Section III). I would ask the authors to be precise about which object they are modeling, and to be careful in the Conclusion, which currently claims a result about "imperfect credibility of the policy regime."

### 2.4 Data, measurement, model

FRB/US is a reasonable and well-documented choice, and bootstrapping 1970–2015 residuals is standard practice. Several concerns:

- **Shock distribution.** Residuals are drawn from 1970–2015, a sample including the Great Inflation and the Great Moderation. Because the loss rankings depend on the size distribution of shocks (large shocks ⇒ deep, long ELB episodes ⇒ more scope for makeup strategies), the rankings may be sensitive to the sample. Is the bootstrap i.i.d. over quarters or block-bootstrapped to preserve serial and cross-equation correlation? The text ("drawing shocks from those realized over the period 1970–2015 (i.e., bootstrapping residuals of the model)," p. 2) is insufficiently specific. Please state whether draws are joint across equations (preserving contemporaneous correlation) and whether blocks are used.
- **\(r^*\) is fixed at 3 percent nominal (1 percent real) with no uncertainty.** This is the central maintained assumption of the exercise and is not varied at all. Given that the entire motivation is uncertainty about the neutral rate, at least one alternative value (e.g., 2 or 4 percent) would be valuable — even a single sensitivity row.
- **No parameter or model uncertainty.** Rules are evaluated in the model that generated the data. The paper's own conclusion emphasizes that results "depend... on details such as model specification and parameter values" (p. 5); a single alternative model or a perturbation of key Phillips-curve parameters would materially raise confidence in the ranking, particularly since the best-performing rule (Kiley–Roberts change rule) involves very aggressive long-run responses, which are classically the rules most vulnerable to model misspecification.
- **Inconsistent description of simulation length.** The text says "Each simulation is of 200 quarters," with results from "the second 100 quarters" (p. 2), whereas the notes to both tables say "Results based on 500 simulations of 100 quarters each." These are reconcilable but the tables' notes are misleading as written. Please harmonize.

### 2.5 Empirical strategy and statistical inference

This is the weakest part of the manuscript.

- **No measure of Monte Carlo uncertainty anywhere.** With 500 replications, differences in the loss column of 1–3 units may or may not be statistically meaningful. The paper draws fairly fine distinctions — e.g., temporary PLT with 1-year memory (loss 8.5) vs. 3-year memory (9.6) vs. Reifschneider–Williams (8.0) in Table 1; the claim that "the best outcomes are achieved by variants of temporary PLT with shorter inflation lookback periods" (p. 4) — without any standard errors or confidence bands. Because ELB episodes are rare-ish and highly persistent, the effective number of independent ELB episodes per rule is far smaller than 50,000 quarter-observations suggests, and moments like RMSD of the output gap can have substantial sampling error. **Reporting Monte Carlo standard errors (or simply using a common set of shock draws across rules, if not already done, and reporting paired differences) is essential.** Please also state whether the *same* shock draws are used across rules and across expectations regimes; if so, say so, since it greatly sharpens comparisons.
- **The loss function is asserted, not justified.** The loss is \(\frac{1}{N}\frac{1}{K}\sum_j\sum_t[(\pi_{t,j}-\pi^*)^2 + \hat y_{t,j}^2]\) (table notes). Equal weights on inflation and output-gap deviations and no interest-rate-volatility term are choices that materially affect the ranking. In particular, the Kiley–Roberts change rule "wins" partly through aggressive policy responses; a loss function penalizing policy-rate volatility (as is common) would plausibly change the ranking. Similarly, the change rule spends 37.0 percent (MCE) and 42.3 percent (MCAP) of the time at the ELB with mean durations of 16.9 and 21.8 quarters — the very features the paper elsewhere describes as undesirable ("For those concerned that long periods of zero rates raise the risk of financial instability," p. 4) — yet these costs are not in the loss function. The paper should either add sensitivity to weights and an interest-rate term, or explicitly acknowledge that the ranking is conditional on this particular loss.
- **Mean inflation above target is treated as costless.** Several of the favored rules deliver mean inflation of 2.3–2.6 percent (Table 1 lines 5–8; Table 2 lines 5–8), i.e., a systematic upward bias of 30–60 basis points relative to the 2 percent target. Under a quadratic loss centered on the target this is penalized only mildly, but a central bank that systematically overshoots its announced target by half a point arguably faces credibility costs not captured here — a point in tension with the paper's own concern about "un-anchoring of inflation expectations." This deserves explicit discussion.

### 2.6 Do the results support the conclusions?

Mostly yes, but with important qualifications.

- The claim that "imperfect credibility reduces—but does not eliminate—the advantages of L4L rules" (p. 2) is supported *for a subset* of L4L rules. It is emphatically *not* supported for flexible PLT: under MCAP, flexible PLT (34.3) and inertial flexible PLT (60.3) have losses two to four times the simple Taylor rule (15.2). This is a large and interesting failure, and the paper treats it too lightly — "Flexible PLT also performs very poorly under the MCAP assumption, presumably reflecting the failure of the public's inflation expectations to adjust" (p. 4). "Presumably" is not an analysis. I would strongly encourage the authors to unpack this: the inertial flexible PLT case has mean output gap of −2.8 and mean inflation of 1.0 under MCAP, i.e., it appears to be persistently *contractionary on average*, which is counterintuitive for a makeup strategy. Is this an instability/non-stationarity issue with the price-level gap in a backward-looking model? Are some simulations approaching explosive paths? Is the ELB frequency of 44.0 percent (higher than the Taylor rule's 39.6) evidence of a deflationary trap dynamic? This is arguably the most policy-relevant result in the paper — it says that a leading makeup proposal can *backfire* badly without credibility — and it deserves at least a paragraph and preferably a figure.
- **Table 2 line 7 anomaly.** Temporary PLT with 3-year memory has ELB frequency 8.3 percent and mean duration 7.8 quarters, while 1-year memory has 11.2 percent and 8.6 quarters. This non-monotonicity in memory length contradicts the text's claim that "temporary PLT rules with shorter memories also result in less time spent at the ELB and shorter average ELB episodes" (p. 4) — true in Table 1 but not in Table 2. Additionally, 3-year memory delivers mean output gap of +1.6 and mean inflation of 2.6, the largest overshoots in the table, yet a loss (16.2) essentially identical to full temporary PLT (16.1). Either these numbers need explanation or one suspects a reporting error. Please verify.
- **The single-shock exercise is under-exploited.** Section IV and Figure 1 are meant to "gain more intuition," but Figure 1 shows only inflation, only under MCAP, only for three of ten rules, with all other panels relegated to an appendix not provided here. The claim that the Taylor rule leaves "inflation remaining below target more or less indefinitely" (p. 4) after a single shock is a striking statement about model dynamics that should be explained (is this a unit-root/near-unit-root inflation process in FRB/US under VAR expectations, or the persistence of the shock?). Also, Figure 1 as reproduced in the manuscript has no visible axis labels, units, or legend in the text provided; I could not actually read numbers off it. As presented, Section IV is more assertion than evidence.

### 2.7 Robustness, alternative explanations, external validity

- No robustness to \(r^*\), to the ELB level, to loss-function weights, to the shock sample, to model or parameter uncertainty, or to alternative models of imperfect credibility. I recognize the length constraint, but a note that argues a policy framework is "robust" should show at least one dimension of robustness beyond the MCE/MCAP pair.
- **External validity/interpretation.** The results are FRB/US-specific, and the paper says so honestly (the observation on p. 4 that "FRB/US does not share the close connection between price and output stability present in many New Keynesian models" is a candid and useful disclosure). But this candor cuts both ways: if the flexible-PLT result is driven by a model feature at odds with the class of models in which PLT was shown to be optimal (Eggertsson–Woodford 2003), the reader needs help judging how much weight to put on the ranking. A sentence or two on *which* FRB/US features drive the wedge (the Phillips curve specification? the absence of a strong expected-output channel in price setting?) would go a long way.
- **A missing alternative explanation for the "short memory wins" result.** Short-memory temporary PLT could be outperforming not because bounded makeup is intrinsically better, but because the one-year lookback effectively delivers a *milder* commitment that happens to suit the particular shock distribution and loss weights used. Under a different shock distribution (more frequent deep recessions) or a loss function penalizing shortfalls asymmetrically, longer memory might dominate. The paper's central policy lesson thus rests on a calibration whose sensitivity is untested.

### 2.8 Clarity, organization, presentation

The prose is clear and well-organized, and the paper is easy to read — genuine strengths. However, presentation problems are numerous and some are substantive:

1. **Table 1 row numbering is wrong:** rows are labeled 1, 2, 3, 3, 5, 6, 7, 8, 9, 10 — the fourth row (inertial flexible PLT) is mislabeled "3." Since the text refers to results by line number ("lines 3-5," "lines 3-4"), this creates real ambiguity.
2. **Typo in citation:** "Kiley-Roberts (20017)" on p. 3.
3. **Typo:** "reduced by cumulative forgone accumulation" (p. 3) should presumably be "accommodation."
4. **Grammar:** "Under the MCAP results show in Figure 1" (p. 5) → "shown."
5. **Table note formulas** use \(y_{t,\jmath}\) in Table 1 and \(\hat y_{t,j}\) in Table 2; harmonize notation and define \(\hat y\), \(N\), \(K\), and the units of all reported statistics (percent? annualized?). Are inflation rates annualized four-quarter rates or annualized quarterly rates? This matters for interpreting the RMSDs.
6. **Table columns 3–6 have no units** stated.
7. **Reifschneider–Williams (2000) is cited in the text (p. 3) but is absent from the reference list.**
8. **Rule algebra is entirely in an unavailable online appendix.** For a note this is understandable, but the shadow-rate rules and the "flexible temporary price-level target" (line 5) in particular cannot be reproduced or even precisely understood from the text. At minimum, the paper should give the equations for the two shadow-rate rules and for the temporary-PLT liftoff condition in the body or in a compact table. I was unable to verify the rules as specified.
9. **Figure 1** lacks axis labels/units/legend as reproduced here and is not discussed with any quantitative reference (how large is the overshoot under inertial flexible PLT? for how long?).
10. It would help to add, for each rule and regime, the ELB frequency *and* a measure of policy-rate volatility, and possibly the 5th/95th percentiles of inflation across simulations, to substantiate the "large overshoot" language.

---

## 3. Recommendation

The paper addresses an important question with a credible tool and reaches a policy-relevant conclusion that is, I think, broadly right and was influential. For a short conference-proceedings note, I would recommend **acceptance conditional on a revision** that addresses the presentation errors and the inference/interpretation issues below. For a regular journal article, the paper would require **major revision**, primarily to add Monte Carlo inference, robustness, and an analysis of the flexible-PLT failure.

### Essential revisions

1. Report Monte Carlo standard errors (or paired differences under common shock draws) for the loss column and the key moments; state explicitly whether shock draws are common across rules and regimes. Soften or substantiate fine-grained rankings accordingly.
2. Fix the Table 1 row numbering; verify the Table 2 line-7 numbers; harmonize the "200 quarters / second 100 quarters" text with the table notes; add units to all table columns; add Reifschneider–Williams (2000) to the references; fix the typos noted above.
3. Provide the algebra for at least the shadow-rate rules and the temporary-PLT liftoff conditions in the body of the paper.
4. Analyze, rather than merely note, the failure of flexible PLT under MCAP — especially the inertial variant's mean output gap of −2.8 and 44 percent ELB frequency. Clarify whether this reflects a deflation-trap/instability mechanism, and correct or qualify the blanket claim that imperfect credibility "reduces but does not eliminate" L4L advantages.
5. Distinguish clearly between "imperfect credibility" and "non-model-consistent private-sector expectations," and state that MCAP is imposed permanently rather than as a transition.

### Valuable additions if space permits

6. At least one sensitivity exercise on \(r^*\) (e.g., 2 or 4 percent) and one on the loss function (unequal weights and/or an interest-rate-volatility term).
7. Add average inflation targeting with a finite window to the rule suite, or explain its omission.
8. Discuss the systematic mean-inflation overshoot (2.3–2.6 percent) delivered by several favored rules, and whether it poses a credibility cost not in the loss function.
9. Improve Figure 1 (labels, units, legend, quantitative discussion) and, if possible, bring one MCE/MCAP comparison panel into the body.

### Genuine strengths worth preserving

- A clean, well-motivated research question that goes directly to a live policy debate.
- Transparent use of a well-documented model and an economical device (MCAP) for capturing non-adjusting expectations.
- Commendable candor about model dependence (the FRB/US vs. New Keynesian observation on p. 4, and the Conclusion's refusal to declare a single "best" rule).
- A substantive and memorable practical lesson — that makeup strategies should be *bounded* to limit overshoot risk — which is supported by the bulk of the reported evidence even if the fine rankings are not yet established at conventional levels of statistical confidence.