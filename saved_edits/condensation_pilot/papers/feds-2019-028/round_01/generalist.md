**Overall assessment**

In this consumption–saving model with a borrowing limit, OccBin approximation error and spurious measurement error both bias the risk aversion parameter γ upward. The paper reports superadditivity, collapsing coverage away from the VFI/inversion-filter benchmark and persistent bias at T = 500.

Many applied papers hard-wire a measurement-error share in particle filters (PFs). The one-parameter, one-observable, one-shock design makes likelihood contours easy to visualize. The kink intuition is appealing. Figure 5 shows the danger of misspecifying measurement error in either direction, and Table 1 reports frequentist coverage of Bayesian credible sets.

This readable paper omits the most practically relevant counterfactual. Several mechanisms remain unproven.

**Principal requests**

1. **Estimate Ω.** Fixing measurement-error variance Ω at 5% or 20% of consumption variance when the truth is zero biases γ. Does joint estimation of γ and Ω, with prior mass near zero for Ω, eliminate bias? If particle degeneracy dictates a positive lower bound, how does residual bias vary with it? Compare fixed, estimated and zero Ω for data generated with and without measurement error. With genuine measurement error, compare the PF estimating Ω against the inversion filter (IF) ignoring it. Recommending the IF is risky (Figure 5).

2. **Filter comparability.** The IF starts at true states, the PF at simulated ergodic draws. With persistent debt at T = 100, this informational advantage may confound the bias. Integrate the IF over the initial ergodic distribution or show the difference is immaterial. Check that PF likelihood shape converges to IF shape as Ω approaches zero and particle count rises. To interpret flatness and coverage, report log-likelihood variance at two million particles, resampling rules, whether random numbers are shared across γ, PF use in Metropolis and convergence diagnostics.

3. **The “exact” benchmark.** With 15 Tauchen income nodes, discrete draws would misspecify the Gaussian likelihood in equation (12). For continuous draws, specify interpolation in debt and income in simulation and inversion. Euler errors of order 10⁻⁵ seem unusually small with 200 debt nodes. Report ergodic mean and maximum errors and whether debt choice is continuous. Piecewise-linear interpolation may make the Jacobian discontinuous at nodes. Check sensitivity to doubling grid density.

4. **Compounding.** The single sample barely shows superadditivity (0.34 + 0.21 versus 0.61). Table 1 is stronger (0.28 + 0.29 versus 0.91 at T = 100). Add Monte Carlo standard errors. The 4.5 prior ceiling compresses OccBin/PF20 means. Widen support or report modes or MLEs alongside means. Additivity depends on parameterization. Justify γ levels and plot kink location against γ under VFI and OccBin to show whether curvature quantitatively accounts for the interaction.

5. **Regime confusion.** Misclassification is plausible but untested. Compute pseudo-true values from very long simulations for each configuration to separate finite-sample effects from asymptotic misspecification bias. Compare filtered binding probabilities with the true regime path and report unconditional binding frequencies at estimated γ. The predicted frequency bias is never shown.

6. **Interpreting γ.** Under CRRA, γ also governs inverse IES. Under OccBin, γ enters only through intertemporal substitution in the slack regime. Under VFI it also governs prudence. Explain how substitution compensates for missing precautionary saving. Always-binding linearization pins consumption down by the budget constraint, eliminating γ by construction.

7. **External validity.** Observing income would ease regime identification. Add it with a second shock or measurement error to preserve exact determination, or discuss the implications. In Appendix A.3’s single VFI/PF20 sample, freeing ρ and σ reduces the reported γ bias from about 3.96 to 1.59 while biasing both. This deserves Monte Carlo treatment in the main text.

8. **Information sets.** A household knows its consumption and need not model statistical-agency errors. Tone down the objection or confine it to measurement error used purely to avoid degeneracy. Distinguish unbiased PF likelihood estimation for any fixed model from correct specification.

I recommend a **major revision**.
