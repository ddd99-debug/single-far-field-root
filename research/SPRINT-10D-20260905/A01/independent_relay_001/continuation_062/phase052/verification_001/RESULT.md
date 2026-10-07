# Verification result

Run: 20260918T060216Z_785411584e36

Terminal verdict: **AUDIT_FAILED**

Verifier JSON verdict: `wrong`

RH_MODE: `AUDIT_RH`

Model policy: `gpt-6-astra / ultra`, inherited by the independent reviewer.

Allowed history: the supplied statement and proof, verifier contract, required skills, and supplemental primary formula references. No historical verdict, author workspace, root control state, or numerical search output was used.

## Statement and hypotheses audited

The submission asserts an explicit all-mode outgoing Dirichlet-to-Neumann estimate and separated-target estimate (A), their application to every outgoing trial field described in (B), and uniform geometric constants for the specified radial construction family (C). Appendix F is included in the proof and was audited in full.

Part (A) expressly requires a homogeneous outgoing field smooth up to the boundary. Part (B) describes s only as smooth in the open exterior G. The exact difference between these hypotheses is decisive. No boundary regularity was silently added to (B).

The full conjunction cannot be accepted. The multiplier, infinity term, constants, Green representation for regular fields, geometry, and Appendix F passed this scoped audit.

## First unsupported implication

Section 3: **“The assumptions of (A) apply directly.”**

Being smooth and outgoing in the open exterior does not imply being smooth up to its boundary. This is the first unsupported arrow:

`s smooth/outgoing/homogeneous in open G -> U_D-p_d-s smooth up to Gamma`.

## Exact analytic counterexample to the stated trial class

Take D to be the open unit ball, Gamma its unit sphere, any k>0, and y0 on Gamma. Let

\[
s(x)=\frac{e^{ik|x-y_0|}}{4\pi|x-y_0|}.
\]

The boundary point y0 does not belong to G. Hence s is smooth, homogeneous Helmholtz, and outgoing everywhere in the open exterior, exactly as stipulated in (B). The incoming coefficient-one plane is unchanged.

For y on Gamma other than y0 put rho=|y-y0|. Since nu=y and
\((y-y_0)\cdot\nu=\rho^2/2\), the classical traces are

\[
g_s=\frac{e^{ik\rho}}{4\pi\rho},\qquad
h_s=\frac{e^{ik\rho}}{8\pi}\left(ik-\frac1\rho\right).
\]

Surface measure near y0 is proportional to rho d rho. Both traces are integrable, but their squared absolute values have logarithmically divergent integrals. Adding the smooth plane does not remove the singularity. Subtracting s from the smooth actual scattered solution does not remove it either. Therefore (A) cannot be applied to the proposed e for every s allowed in (B).

## False individual source identities

This is more than the failure to obtain a finite estimate. The displayed classical layer densities are integrable in this example, so their distributions exist, but the formulas omit a point source.

For a smooth compactly supported test function phi, apply Green's identity on \(G\setminus B_\varepsilon(y_0)\). On the additional spherical cap the outward normal of this punctured domain is \(-\partial_\rho\), so its contribution is

\[
\int_{\partial B_\varepsilon(y_0)\cap G}
 (\phi\,\partial_\rho s-s\,\partial_\rho\phi)\,dS.
\]

The cap area is \(2\pi\varepsilon^2+O(\varepsilon^3)\);
\(\partial_\rho s=-1/(4\pi\varepsilon^2)+O(1)\).
The displayed integral therefore tends to \(-\phi(y_0)/2\).
The volume integral over the removed region tends to zero by local integrability. Thus, with L=Delta+k^2,

\[
L(1_Gs)=h_s\delta_\Gamma+
\operatorname{div}(g_s\nu\delta_\Gamma)-\tfrac12\delta_{y_0}.
\]

The asserted V formula misses \(-\tfrac12\delta_{y_0}\), and the e formula misses \(+\tfrac12\delta_{y_0}\). The opposite defects cancel in their sum, so this finding does not contradict the correctly stated identity for the smooth actual total field U_D.

One could absorb the point mass into a generalized normal trace, but the submission neither defines such a trace nor proves an estimate for it. It is not the smooth classical/L2 normal derivative of (A).

## Checks that passed

- Sections 1-2: direct differentiation of Q, the three-dimensional sign, the O(L^-1) integrated infinity flux, inner normal -nu, weighted quadratic bound, and exactly the stated C1 and C0.
- Section 3 under boundary regularity: outgoing Green representation, both kernel estimates, whole L2 norms, same incoming plane cancellation, triangle inequalities, and signed classical layer terms.
- Section 4: Legendre bounds, M=28/5, support-function lower bound, area upper bound, analytic radial solids, compact containment, actual Euclidean separation deltastar, and monotone enlargement of the constants.
- Section 5: numerical searches are not premises and no smallness-to-zero inference is made.
- Appendix F: trace/compactness, coercivity, exact radial coefficients, uniform complex B_l bounds, analytic compact DtN perturbation, Fredholm invertibility, positive imaginary flux, unique continuation, actual Dirichlet solution construction, fixed-boundary regularity, and differentiated outgoing expansions.
- The differentiated expansion can be verified directly: for r0>R the explicit radial polynomial divided by h_l(kR) has a geometric l-majorant proportional to \((R/r_0)^l e^{kr_0}\). It survives every fixed angular derivative. Hence the phase-removed field r exp(-ikr)u is analytic in 1/r near zero. This avoids a circular use of the main representation formula.

The independent reviewer checked Appendix F in textual order and separately reconstructed the boundary-point counterexample. The root verifier reconstructed these deductions independently; agreement was not used as mathematical evidence.

## References and dependencies

No external-paper theorem is actually invoked: Morawetz literature is contextual, and Appendix F is supplied internal proof. Accordingly there was no external-paper citation triggering the arXiv-first retrieval requirement.

As supplemental checks, the radial coefficient formula agrees with [NIST DLMF 10.49.1 and 10.49.6](https://dlmf.nist.gov/10.49), and the spherical Wronskian agrees with [NIST DLMF 10.50.1](https://dlmf.nist.gov/10.50#E1). The counterexample and verdict follow from the explicit analytic calculation above, not from a retrieved theorem.

## Repair

In (B), replace “s is any smooth outgoing homogeneous Helmholtz field in G” by “s is any outgoing homogeneous Helmholtz field in G that is smooth up to Gamma.” Reuse this boundary hypothesis when applying (A) and integrating by parts. The examples with sources strictly inside D already meet it.

This is a proposed explicit hypothesis repair, not a silent alteration of the audited statement or the original physical target. The submitted version is preserved.

## Scope and reproducibility

This audit rejects the submitted proof as written. It does not refute (A), the geometric constants in (C), the regular-trial formulation of (B), or resolve the original obstacle problem. No numerical field, sample norm, approximate zero, physical pair, global uniqueness result, or final original-scope audit is certified.

Reproduce the defect analytically by the unit-sphere trace calculation and punctured-domain Green identity above. No numerical computation or executable mathematical certificate is needed. All sequential deductions are in STATEMENT_CHECKS.json and all reference checks in REFERENCE_CHECKS.json, with original append-only channel records in ../../memory/20260918T060216Z_785411584e36/.

The supplied prompt.md and live native log.md were not changed. The checksum manifest covers stable output files and the supplied prompt; the live native log is excluded because its writer can append after this audit.
