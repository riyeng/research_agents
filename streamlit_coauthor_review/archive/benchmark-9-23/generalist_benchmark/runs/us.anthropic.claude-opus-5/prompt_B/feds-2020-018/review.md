# Referee Report

**Manuscript:** "Technological Innovation and Discrimination in Household Finance"
**Authors:** Adair Morse and Karen Pence
**Venue context:** FEDS Working Paper 2020-018; prepared as a chapter for the *Palgrave Handbook of Technological Finance*

---

## 1. Summary of the Paper

This is a conceptual/review chapter, not an empirical paper. The authors ask how the diffusion of algorithmic decision-making, big data, and digital distribution channels changes the way discrimination manifests in household financial services, and whether the net effect is to reduce or increase discrimination.

The paper's organizing contributions are two taxonomies. First, five "discrimination gateways": (1) human involvement in designing and coding algorithms; (2) bias embedded in training data; (3) credit scoring on variables that proxy for protected-class membership (digital footprints, mobile data); (4) statistical discrimination that profiles shopping behavior/price sensitivity; and (5) technology-facilitated advertising (ad targeting and ad delivery). Second, four regulatory "frontlines": (1) how correlated a variable must be with a protected class before its use is itself treated as direct discrimination; (2) input-based enforcement versus output-based testing/correction; (3) the reach of the GDPR and other privacy law into algorithmic provision of financial services; and (4) whether public accommodation/equality laws will be extended to online and mobile financial services.

The paper's substantive intellectual move is to place the economics taxonomy (Becker taste-based vs. Arrow–Phelps statistical discrimination) alongside the U.S. legal taxonomy (disparate treatment vs. disparate impact; business necessity). The central argument is that technology plausibly reduces taste-based discrimination (Sections III.a, with evidence from Scott Morton et al. 2003, Dobbie et al., Bartlett et al. 2019, Kleinberg et al. 2018) while creating new channels for statistical discrimination that may be illegal even when profit-maximizing (Sections IV.a–IV.d). The conclusion is deliberately agnostic: the net effect is ambiguous and depends on choices by courts, regulators, and firms.

---

## 2. Overall Assessment

For its intended venue — a handbook chapter — this is a well-informed, well-organized, and genuinely useful piece. Its distinctive value added relative to the existing survey literature (Barocas–Selbst 2016; Kleinberg–Ludwig–Mullainathan–Sunstein 2018; Cowgill–Tucker; Evans 2017) is the *joint* treatment of the economics and legal frameworks with explicit attention to where they diverge, and the identification of specific open legal questions with live case citations (Opiotennione, White v. Square, Thurston v. Midvale). The writing is clear and the institutional detail — including cross-country comparison of specificity vs. generality in antidiscrimination law (Section II) — is a real contribution that economists working on algorithmic fairness will not find elsewhere in this compact a form.

My principal reservations are: (i) the central "ambiguity" conclusion is asserted rather than argued with any accounting framework, so the reader cannot assess it; (ii) the conceptual treatment of statistical discrimination is thinner than it should be, and one key argument (Section IV.a's claim about profit vs. credit risk as the legal "target") is doing a great deal of work while resting on three cited cases whose scope is not carefully delimited; (iii) the evidentiary base for several of the five gateways is asymmetric — Gateways 1 and 2 rest on examples drawn from *outside* financial services (Amazon resumes, facial recognition, Turkish pronouns), which the authors should acknowledge more explicitly; and (iv) some claims are stated with more confidence than the cited evidence supports.

These are addressable within the chapter format. I recommend acceptance with revisions; if the authors intend this for a journal outlet (e.g., a *JEP*- or *Annual Review*-style survey), the requests in Sections 4–6 below become more binding.

---

## 3. Importance and Originality of the Question

The question is important and timely. Financial services are the setting where U.S. antidiscrimination law is most developed (ECOA, FHA) and simultaneously where algorithmic underwriting has advanced furthest, so the collision the authors describe is real and consequential. The originality claim — "amalgamation and analysis" (p. 3) — is modest and honest, and I think accurate. The paper is not claiming a new theory or new evidence.

Two suggestions on framing:

- The abstract and introduction claim that "new modeling techniques have expanded access to financial services to households who were previously excluded." Section V is appropriately careful ("The common perception (although untested and unclear) is that on net, technology reduces disparities by expanding access," p. 21). The abstract should be brought into line with Section V's agnosticism; as written it overstates what the paper establishes.

- The paper would be strengthened by stating early what *kind* of contribution a taxonomy is. Taxonomies are valuable when they are (a) exhaustive, (b) mutually exclusive, and (c) generative of testable predictions or policy levers. The five gateways are not obviously mutually exclusive — Gateway 2 (training data bias) is arguably a special case of Gateway 1 (human choices in algorithm design, including "choose the training data sets," p. 8), and Gateway 4 (shopping-behavior profiling) is a subcase of Gateway 3 (proxy variables) applied to pricing rather than underwriting. The authors should either defend the partition or reframe it as a non-exhaustive list of salient mechanisms.

---

## 4. Relationship to the Existing Literature

Coverage is broad and current for early 2020. The engagement with Bartlett et al. (2019, 2020), Pope–Sydnor (2011a,b), Cowgill–Tucker, Kleinberg et al. (2018), Barocas–Selbst (2016), Lambrecht–Tucker (2019), and Ali et al. (2019) is appropriate and the descriptions of those papers are, so far as I can verify from the manuscript, accurate.

Gaps and imbalances:

1. **Self-citation weight.** Bartlett, Morse, Stanton, and Wallace (2019, 2020) — co-authored by the first author — carry unusually heavy load in the argument. They are cited as the authority for the existence of taste-based discrimination (p. 7), for algorithmic lenders reducing disparities (p. 7–8), for pricing disparities net of credit risk (p. 17), for the legal precedent on business-necessity targets (p. 11), and for the rejection of output-based defenses (p. 12). Both are unpublished working papers. The authors should flag the working-paper status where the claims are strongest (particularly the legal claim at Frontline #2) and, where possible, cite independent corroboration.

2. **Statistical discrimination theory.** The theory discussion (pp. 6–7) covers Becker, Arrow, Phelps and cites Bohren–Haggag–Imas–Pope in a footnote. It omits the "screening discrimination" / self-fulfilling and dynamic strands (Coate–Loury-type mechanisms) that are directly relevant to the paper's own observation on p. 15 that "unobserved risk factors are likely themselves inextricably tied with past or present discrimination." That observation raises the possibility that accurate statistical discrimination on proxies *perpetuates* the gap it measures — a first-order issue for the welfare evaluation the paper gestures at in the conclusion, and the paper does not develop it.

3. **Fairness–accuracy tradeoff literature.** Fuster–Goldsmith-Pinkham–Ramadorai–Walther (2018) is cited only parenthetically (p. 17), yet it is arguably the most directly relevant paper on whether machine learning in credit markets helps or hurts minority borrowers, and it delivers a genuinely mixed answer. Its findings (winners and losers within and across groups) deserve a paragraph, not a parenthesis, because they are the closest thing in the literature to the "net effect" question the paper poses.

4. **Screening on the extensive margin.** Section IV.b discusses proxies for credit risk but does not engage the literature on whether expanded data improves or worsens *access* for thin-file borrowers relative to the incumbent scoring regime — the tradeoff at the heart of Brevoort–Grimm–Kambara (cited on p. 20 but not connected back to Section IV.b).

---

## 5. Validity of the Conceptual Argument

This is where I have the most substantive concerns.

### 5.1 The "profit motive is not a legal target" claim (Section IV.a, pp. 11–12)

This claim is load-bearing: it is what converts routine price discrimination (Gateway 4) into potential illegality, and it underpins the paper's most provocative sentence — "the possibility that financial service providers could be illegally discriminating while profit maximizing is an uncomfortable juxtaposition" (pp. 6–7).

But the support is thin. Three quotations are offered from *A.B. & S. Auto Service*, *Lewis v. ACB*, and *Miller v. Countrywide*, each to the effect that policies must have a "manifest relationship to the creditworthiness of the applicant" or must not rest on "characteristics unrelated to creditworthiness." Several problems:

- All three quotations concern the *business necessity* defense in disparate-impact analysis. It does not follow that a lender may never price on demand elasticity; it follows that if such pricing produces a disparate impact, creditworthiness-relatedness is the relevant justification. Whether courts would accept "competitive pricing" or "recovery of origination costs" as a legitimate business justification is precisely the open question, and the paper should present it as such rather than as settled precedent.
- Pricing and underwriting are legally distinct. *Creditworthiness* is naturally the target in underwriting; in pricing, cost-of-funds, prepayment risk, servicing costs, and channel costs all enter, none of which is "creditworthiness" in the narrow sense. The paper needs to address this.
- The quotations are drawn secondhand from Bartlett et al. (2019). A chapter making this strong a legal claim should verify and contextualize the holdings directly, including the procedural posture and whether the language is holding or dicta.

I would ask the authors to either (a) soften this to a claim about *legal risk and uncertainty* — which would fit comfortably as a fifth frontline — or (b) substantially deepen the legal argument.

### 5.2 Statistical discrimination is not defined precisely enough

The paper acknowledges in footnote 8 that "some prefer to use this term only for legal use of variables." But the looseness has costs. As used in the paper, "statistical discrimination" covers at least three distinct things: (i) using group averages to proxy for an unobservable (the Arrow–Phelps object); (ii) using individual-level proxy variables correlated with both the unobservable and protected status (Section IV.b); and (iii) personalized pricing on willingness-to-pay (Section IV.c). Case (iii) is not signal extraction about an unobserved *productivity/creditworthiness* attribute at all — it is third-degree price discrimination. The economics is different, the welfare analysis is different, and the legal analysis is different. Collapsing them under one heading obscures rather than clarifies. I would recommend a short subsection distinguishing them explicitly, ideally with a simple formal setup (even a two-equation sketch: a creditworthiness equation and a pricing equation, with a proxy vector correlated with protected status) to discipline the discussion.

### 5.3 The "net effect is ambiguous" conclusion

The conclusion (Section VI) asserts ambiguity, but the paper offers no framework for aggregating. What would a net assessment require? Presumably something like: the fraction of decisions moved from discretionary to algorithmic; the magnitude of taste-based disparities eliminated; the magnitude of new proxy-driven disparities introduced; the extensive-margin inclusion effects; and a welfare weight across these margins. The authors need not perform this calculation, but they should sketch what it would require, so that "ambiguous" becomes an informative statement about a specific ledger rather than a default hedge. Relatedly: the paper never distinguishes *disparity* from *discrimination* in the aggregate assessment, even though Section V correctly insists on the distinction ("the impact on disparities is not equivalent to the impact on discrimination," p. 21). Which is the object of the ambiguity claim?

### 5.4 The Becker competition argument

Section II reports Becker's result that taste-based discrimination is competed away, and Section III.a notes it "may not play out in practice" if markets are imperfectly competitive or foregone profits are small. This is correct but underdeveloped given how central competition is to the paper's other arguments — Section IV.c explicitly attributes pricing dispersion partly to "some markets are more competitive than others." If technology raises competition (lower search costs, more entrants), that is a *third* channel by which technology reduces discrimination, distinct from removing discretion and expanding access. The paper should make this channel explicit and note the countervailing possibility that platform concentration reduces competition.

---

## 6. Evidence, Measurement, and Inference

There is no original data or estimation, so the relevant standard is the accuracy and appropriate qualification of borrowed evidence. On the whole the authors are careful. Specific issues:

1. **Gateways 1 and 2 have no financial-services evidence.** The examples are Amazon's resume tool (Dastin 2018), word embeddings (Caliskan et al. 2017), facial recognition (Buolamwini–Gebru 2018), and dialect identification (Blodgett–O'Connor 2017). These are compelling demonstrations that ML systems can encode bias, but none involves a credit, insurance, or payments decision. The authors should state plainly that the financial-services evidence for these two gateways is essentially absent, and say what evidence would be needed. As written, the reader may over-infer.

2. **Ravina (2019) and Pope–Sydnor (2011b) as evidence that unobserved credit risk correlates with race.** On p. 10 the authors write that these papers "demonstrate that unobserved fundamental credit risk is correlated with race even controlling for modern-day, sophisticated observable measures of credit risk." This is too strong. Prosper.com-era data do not contain modern lender credit-risk information sets, and residual correlation in that setting may reflect omitted variables, platform-specific selection, or peer-lender screening rather than a fundamental unobservable. Since this claim is what rationalizes the profit-maximizing motive throughout Section IV.b, it warrants careful qualification.

3. **Ravina (2019) attractiveness result.** The text reports that "attractive borrowers are more likely to get a loan and more likely to default" (p. 8). If the point is investor bias, the relevant comparison and the sign convention on default should be spelled out; as written the sentence is easy to misread.

4. **Bartlett et al. (2019) "no disparities in rejection rates."** Reported on p. 8 without discussion of statistical power or of the composition of FinTech applicant pools. A null on rejection combined with a positive finding on pricing invites a selection interpretation that deserves a sentence.

5. **Berg et al. and Björkegren–Grissen.** The paper is appropriately careful here — noting these come from jurisdictions with fewer restrictions, and that the digital-footprint variables "might" be correlated with protected status "beyond" their correlation with credit risk. Good. But this is a testable proposition and, to my knowledge, largely untested; the paper should say so and flag it as a research priority in the concluding research-agenda discussion.

6. **Mobile phone ownership and racial parity (footnote 26).** The claim that mobile ownership "does not vary by race" in the U.S. and that this implies mobile financial services "have the potential to reach all racial groups equally" is too quick. Smartphone vs. feature-phone ownership, data-plan quality, home broadband, and smartphone-dependence (no home broadband) all vary substantially by income and race in the same Pew data. This matters because it bears directly on Frontline #4 (public accommodation and digital access). Please refine.

7. **Bhutta–Hizmo (2020) footnote 17.** The footnote reports rate differentials offset by points, and then the conclusion that minority borrowers "appear to end up in contracts that are more profitable for the lender, which could be evidence of discrimination if it results from a specific lender practice." That final conditional is the crux and deserves main-text treatment rather than a footnote, since it speaks directly to Gateway 4.

---

## 7. Do the Results Support the Conclusions?

Broadly yes, with the caveats above. The claim that technology reduces *taste-based* discrimination is the best-supported claim in the paper (Scott Morton et al. 2003; Dobbie et al.; Bartlett et al. 2019; Kleinberg et al. 2018 by analogy from bail). The claim that technology creates *new* discrimination channels is well-argued as a matter of mechanism but thinly evidenced as a matter of realized outcomes in financial services, and the paper should say so.

Two conclusions overreach relative to the evidence:

- The abstract's "new modeling techniques have expanded access to financial services to households who were previously excluded" — see Section 3 above.
- The conclusion's claim that new processes "have the potential to engender significant illegal statistical discrimination" (p. 22). The word "significant" implies magnitude, which is nowhere estimated. "Potential" and "significant" do not sit comfortably together.

---

## 8. Robustness, Alternative Explanations, External Validity

- **Alternative explanation not seriously entertained: algorithms as a compliance technology.** Algorithmic underwriting is far more auditable than loan-officer judgment. Regulators can, in principle, replay an algorithm on synthetic applicants; they cannot replay a loan officer. The paper treats opacity as the dominant feature (pp. 9, 22) but algorithms are simultaneously more *documentable*. This tension — opacity to the consumer vs. transparency to the examiner — deserves explicit treatment, because it bears on whether Frontline #2 (input vs. output enforcement) is really as fraught as the paper suggests.

- **Endogenous regulatory response.** The paper treats regulation as a set of unresolved frontlines but does not consider that firms' choices of variables and models are themselves endogenous to expected enforcement. A short discussion of how anticipated enforcement shapes model design (e.g., "less discriminatory alternative" search) would strengthen Section IV.a.

- **External validity across jurisdictions.** The paper is commendably comparative in Section II but the empirical evidence is almost entirely U.S. (plus one German and one South American study). Since Frontline #3 concerns the GDPR, the absence of EU evidence on algorithmic lending outcomes should be acknowledged.

- **Non-credit financial services.** The paper repeatedly notes that U.S. law is less comprehensive outside lending, but nearly all the evidence is from mortgage/consumer credit. Insurance — where risk classification on correlated proxies is the industry's core technology and where state-level regulation differs sharply — is not discussed at all. Given that insurance is where the proxy-variable debate is most advanced in practice (e.g., credit-based insurance scores), this is a notable omission for a "household finance" chapter.

---

## 9. Clarity, Organization, Presentation

The prose is clear and the structure is logical. The "Gateway" and "Frontline" call-outs are effective devices for a handbook chapter and will make the piece teachable.

Specific presentation requests:

1. **Add a summary table or figure.** A single table mapping the five gateways to (a) the mechanism, (b) the relevant legal doctrine (disparate treatment / disparate impact / UDAP / public accommodation / GDPR), (c) the supporting evidence and its setting, and (d) whether that evidence is from financial services, would do more for the reader than any additional paragraph. A second small table mapping the four frontlines to jurisdiction and the specific cases/regulations at issue would likewise help.

2. **Gateways and frontlines are introduced in the Introduction and then restated in situ.** Consider trimming the Introduction's enumeration to avoid duplication.

3. **The metaphors are mixed and occasionally strained.** "Thread woven through our chapter" / "overall tapestry" / "fault lines" / "frontlines" / "frontiers" / "gateways" appear within a few pages. Note in particular that Section IV.a uses "frontier" (pp. 12–14) and elsewhere the paper uses "frontline" for the same construct; and "fault line" appears at pp. 9 and 12 as a third near-synonym. Standardize.

4. **Section V is labeled "brief" by the authors and reads as underdeveloped.** Either expand it (it contains the paper's most important conceptual point — the disparity/discrimination distinction, and the "ironic outcome" that remedying disparities may itself create discrimination exposure) or fold it into Section IV. The sandbox discussion at the end of Section V is a different topic (regulatory accommodation of innovation) and sits oddly.

5. **The conclusion's research-agenda paragraph is valuable but vague.** The observation that proprietary-data partnerships skew research toward firm-relevant questions is well taken and important. Sharpen it into 3–4 concrete research questions (e.g., do digital-footprint variables retain predictive power conditional on protected status? do less-discriminatory-alternative searches materially reduce disparities at low accuracy cost? does ad-delivery skew translate into differential application rates for credit?).

6. **Typographical and citation errors.**
 - "Buolomwini and Gehr (2018)" in text (p. 9) vs. "Buolomwini, Joy, and Timnit Gebru" in references — and the correct spelling is Buolamwini. Fix in both places.
 - "Edelman, Luca, and Sverisky (2017)" in text (p. 8) vs. "Svirsky" in references.
 - "Dobbie, Liberman, Paravisini, and Pathania (2018)" in text (pp. 7, twice) vs. 2019 in references. Also note the text says the paper "shows that a high-cost lender in the UK would increase profits and reduce bias"; the reference title is "Measuring Bias in Consumer Lending," so please confirm the counterfactual claim is as stated.
 - "Goodman and Flaxman (2019)" in text (p. 13) vs. 2017 in references.
 - "Grundl and Kim (2018)" in footnote 20 vs. 2019 in references.
 - "Doleac and Stein" — the author is Doleac.
 - "Ayers (1991)" in text (p. 17) vs. "Ayres, Ian, 1991" in references.
 - "Ali et al. (2019)... deocumented" (p. 20) — typo.
 - "screening new applcants" (footnote 10) — typo.
 - "imbedded incentive structure" (p. 23) — prefer "embedded."
 - "Björkegren and Grissen (2019) generated measures... in a South American country" — the paper is, to my recollection, set in a specific country; if the authors are deliberately preserving anonymity from the source, say so.
 - Section IV.a, first sentence of the "Practices... that are Illegal" subsection: "two conditions and may be ruled in breach... in another three situations" (p. 10). Then two illegal practices and three frontiers are discussed, but Frontline #1 is attached to the *first illegal practice* and Frontline #2 to the *second*, while Frontlines #3 and #4 attach to the frontiers. The mapping from "two + three" to "four frontlines" is confusing. Please restructure with explicit signposting.
 - The title page shows "Title: Unknown" in the metadata supplied to me; presumably a processing artifact, but worth checking.

---

## 10. Summary Recommendation

**Accept with revisions** for the handbook. The chapter is a genuinely useful synthesis that will be cited, and the legal–economic bridging in Section II and IV.a is its strongest and most original element.

Priority revisions, in order:

1. Qualify or substantially deepen the claim that profit motives beyond creditworthiness are legally impermissible targets (§5.1). This is the paper's most consequential assertion and currently its most fragile.
2. Disaggregate "statistical discrimination" into signal extraction on group averages, individual proxy use, and personalized pricing (§5.2), ideally with a minimal formal setup.
3. Acknowledge explicitly that Gateways 1 and 2 have no direct financial-services evidence, and that the proxy-variable concern in Gateway 3 is a testable hypothesis that has not been tested (§6.1, §6.5).
4. Sketch what a net assessment of technology's effect on discrimination would require, so that "ambiguous" is informative (§5.3).
5. Bring the abstract's inclusion claim into line with Section V's agnosticism.
6. Add the two summary tables (§9.1), standardize terminology, and correct the citation and spelling errors (§9.6).
7. Add a short discussion of algorithms as compliance/auditability technology as a counterweight to the opacity framing (§8), and a paragraph engaging Fuster et al. (2018) on the distributional consequences of ML in credit (§4.3).

I hope these comments are useful to the authors.