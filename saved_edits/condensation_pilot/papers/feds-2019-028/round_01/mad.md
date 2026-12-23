Dear authors,

**Overall assessment**

I found the paper a clear and useful cautionary exercise. The factorial design, crossing solution method with likelihood evaluation, isolates the error sources cleanly. The VFI plus inversion-filter benchmark behaves well. I find the core result credible. A fixed measurement error in the particle filter, absent from the data-generating process, biases γ upward by an amount that does not shrink with sample size and collapses credible-set coverage. Combined with OccBin solution error, the distortion is larger still. Given the T-invariance of the bias, I do not see the difference in initialization between the inversion filter and the particle filter as a material driver.

My main concerns are about interpretation and scope. They do not call the validity of the Monte Carlo itself into question.

**Principal requests**

1. **Generality.** The evidence comes from one model, one calibration and one estimated parameter, with σ, ρ and the other parameters fixed at truth. Statements that results are “bound to extend”, that regime-misattribution is “unique” to models with occasionally binding constraints, and that binding frequencies will be biased go beyond what is shown. Binding frequencies are never computed.

2. **Mechanism.** The kink-location and regime-misclassification explanation rests on a policy-function slice at fixed debt. A variance-matching alternative is not ruled out. With σ pinned, added measurement error inflates model-implied observed variance, and a higher γ could offset that even in a smooth model. Appendix A.3 frees ρ and σ jointly in one sample with no stated selection rule, so it cannot separate the two channels.

3. **The practical comparison is asymmetric.** With Ω = 0 in the data-generating process and only two imposed measurement-error fractions, the claim that the measurement-error assumption “can be just as pernicious” as solution error, and the advice to rebalance effort, depend on the chosen magnitudes. You do not evaluate the alternative you yourselves note is correct when measurement error is present, namely estimating Ω.

4. **Several claims need recalibration.** The “greater than the sum” compounding is measured in γ levels and holds for same-signed errors. Posterior means in the T = 100 cells with high measurement error are partly shaped by the Uniform[0,4.5] prior. The 40-versus-2 log-point flattening example is confounded with the shift in the likelihood peak. Non-identification under the linear solution follows by construction from always-binding linearization. It is not a point on a continuum of solution quality.

5. **Documentation needs strengthening.** Please report the particle-filter settings, effective sample size and likelihood variance, and MCMC convergence diagnostics. Explain how the OccBin policy is evaluated inside the particle filter, clarify Tauchen discretization versus continuous shocks in the data-generating process, and describe the treatment of the Jacobian across the kink. Document benchmark accuracy for γ well away from 1 and specify which variance defines the measurement-error fraction.

**Minor requests**

Please also correct the stated standard deviation of ln Y from 2.5% to about 2.3%. The Euler-equation cross-reference and the 20th versus 23rd percentile slip should be fixed.

Several computations are cheap with your existing code, notably a long-sample pseudo-true γ calculation and a measurement-error grid down to near zero. These would turn the mechanism and practical-advice sections from conjecture into evidence. Where you prefer not to run an experiment, narrowing the corresponding claim is an acceptable alternative.
