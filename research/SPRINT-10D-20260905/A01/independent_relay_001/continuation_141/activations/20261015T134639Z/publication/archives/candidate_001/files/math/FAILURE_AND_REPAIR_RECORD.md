# C141 actual failures, excluded inferences and repairs

## Actual tool outcomes

- Native memory_init was refused with `user rejected MCP tool call`.
- Native search_arxiv_theorems was refused with the same exact message.
- Neither was retried or bypassed. No successful initialization or retrieved
  theorem was fabricated. Local persistence follows the human's explicit
  permission to continue mathematical artifacts after refusal.
- The initial `python results/c141/check_sources.py` process returned exit
  code 1 and no output. Inspection showed only the WindowsApps python and
  python3 aliases. No Python environment was installed or changed. The same
  byte-identity task was implemented with built-in PowerShell/.NET in
  check_sources.ps1; it succeeded for all 26 supplied bindings and both
  C048 request fields. This is artifact checking, not a proof computation.
- Direct DLMF .tex endpoints produced content-type/fetch errors. The HTML
  pages exposed the needed formulas and were read. No formula estimate is
  inferred from a failed fetch, and no permission refusal was circumvented.

## Mathematically insufficient routes identified and replaced

1. **Fixed-m polynomial radial weights as a joint estimate.** The constants
   and degree depend on m; at l=m the factorial weight already grows
   superexponentially in m. Replacement: use this only for individual
   analyticity on a common outer domain, then obtain normalized joint
   bounds from the actual fixed inverse, full lift, scaled ODE and maximum
   principle. This repairs an insufficient estimate, not a false theorem.
2. **Unscaled second-order propagation for the full tail.** An estimate
   exp(C n^2) would not be summable against B^n/n!. Replacement: the state
   (r,P r'/sqrt(1+Lambda)) costs exp(C sqrt(1+Lambda)), including m^2/P.
   The weaker estimate is not used as evidence against the true response.
3. **Formal outgoing asymptotics at infinity.** Such an expansion does not
   permit a maximum principle in 1/z. Replacement: the normally convergent
   weighted Hankel series, endpoint normalization, and actual holomorphy
   at infinity precede the maximum-principle step.
4. **Reflection after line restriction.** This identity is false; the exact
   omega2 example is in SOURCE_COUNTERCHECKS. Replacement: reflect the full
   field first and insert the same line into both functions.
5. **One curve instead of the complete wall hypersurface.** A complexified
   arbitrary real curve is not enough for arbitrary ruling sections.
   Replacement: complexify both real wall coordinates, prove equality
   with the full smooth {W=0}, then take the two sections.
6. **Axial C048 acceptance as arbitrary-d confocal exclusion.** This would
   silently widen the source theorem. Replacement: the full-m proof of
   Lemma 8.1 is reconstructed under the new direction quantifiers.

These were source counterchecks and proof-design repairs, not a record of
independent verifier rejections. No local lemma is presented as completion
of the original uniqueness target. The assembled object is the full
T_pro_all author candidate and awaits the coordinator's bound native review.
