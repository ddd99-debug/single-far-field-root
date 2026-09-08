# Verification result: curved incident paths

Run: `20260908T223900Z_982211459ab4`  
RH_MODE: `AUDIT_RH`  
Allowed history: the supplied proof packet and this isolated verification workspace.  
Model policy: GPT-6 Astra with ultra reasoning for the verifier and both bounded helpers.

Terminal verdict: `PROVED`, scoped to the supplied auxiliary-base theorem. The verification JSON verdict is `correct`. No critical errors or genuine gaps were found.

## Statement and hypotheses

At wavenumber one, a and b are the first two positive zeros of spherical j_1; Psi=theta_x+i theta_y, U_0=j_1(r)Psi, and p=exp(iz). The canonical first-order construction supplies W_p=p+V_p with a common outgoing V_p and real analytic real f_R satisfying W_p(R)=-kappa_R Psi f_R on both full spheres. That construction was independently checked, including a fresh replay of its finite certificate and its full analytic infinite-tail argument.

The displayed h_R, g_R=h_R+f_R+f_R^2/R, and entire incident coefficient v_2 establish O(|epsilon|^3) difference of the actual full complex scattered far fields in each fixed C^m(S^2), for both the quadratic path and the endpoint-preserving cubic path. For sufficiently small real epsilon, the graphs are positive smooth strictly nested radial boundaries with connected exteriors.

## Dependency boundary

The main proof was checked in its written order. Supporting computations and later carrying proofs discharge its stated dependencies; historical PASS labels are not premises.

| Dependency | Evidence checked | Role |
|---|---|---|
| Canonical first-order construction | All construction sections, exact source, fresh Arb/Acb certificate, all infinite-tail bounds | Actual W_p, real analytic f_R, A1 coefficient decay |
| Homogeneous-kernel source Section 1; range-audit resonance proof | All-degree phase argument and independent ground-state exclusion | Only degree one resonates |
| Actual Bessel symbols Section 3 | Complete normalized J/U series and all three localized-tail errors | Fixed-radius eventual bounds |
| Physical proof Sections 2–4 | Exact DtN, coercivity/Fredholm inverse, actual shape differentiation, far-field map | Physical Taylor coefficients and topology |
| Collar and strong Taylor supplement | Rough-trace extension, interface matching, uniform elliptic estimates | Smooth coefficients and strong remainders |
| Curved-right-hand-side addendum | Quadratic/cubic coefficient equations and nonzero cubic incident remainder | Both actual polynomial paths |
| Primary external formulas | DLMF and Kirsch, searched arXiv-first and then checked against primary text | Normalizations and first-domain-derivative attribution |

The paired-block sufficiency theorem in the historical physical manuscript and the reflected-sector/Watson conclusions in the Bessel-symbol manuscript are not used. Neither is a premise about a frozen nonexistence theorem or original-goal status needed for this construction.

## Sequential mathematical checks

1. The canonical tridiagonal reduction is exact. The difference of original residuals is e_j(HS)_j-(R_{j-2}-R_j), with zero coefficients for the absent S_0 and S_1 terms. The later decay makes residuals vanish, restoring rows zero and one. The two finite inverses have norm below 1000. Every omitted finite-to-tail entry and every infinite-tail row is bounded by 30*130*H_128^*<10^-200. The Neumann series therefore gives the full bounded inverse; no infinite conclusion is drawn from a truncated residual.

2. The exact row estimate makes the actual S sequence factorially decreasing: (2j-3)!!>=(j-1)! bounds q_j by C j16^j/j!, while the double-factorial product in H^* supplies a still faster term. Fixed shifts give Y; the triangular parity tails and their polynomial prefactors preserve A1 and give X. Geometric radial multipliers and the finite Legendre formulas give finite exponential type in the complex t-plane. Multiplying the exact first-order factors yields precisely azimuthal orders -1,1,3. Taylor-polynomial orthogonality gives the full factorial spherical-harmonic bound. The factors bar(Psi), Psi and Psi^3 ensure polar regularity.

3. The real Helmholtz current gives the shell flux with weights R^2 kappa_R. At a j_1 zero the Wronskian gives y_1(R)=-1/(R^2 kappa_R), so delta_+ is real. The norms are integral |Psi|^2=8pi/3 and integral |Psi|^4=32pi/15, hence the degree-one projection coefficient is exactly 4/5. The conjugate quadratic pair makes h_a real and polynomial. Its sign and 5/4 factor give P_1(F_b-tau F_a)=0, including the m=0 equation and both poles.

4. The outgoing phase derivative is 1/(r^2|h_l(r)|^2). Its degree-one increment is pi between the consecutive roots. Strict increase of the positive Hankel-square coefficients makes every degree l>=2 increment lie in (0,pi); degree zero has increment b-a in (pi,3pi/2). Thus every displayed nonresonant determinant is nonzero. The normalized J and U limits give the claimed eventual positive bounds. In the singular U calculation, the missing interval, original infinite series tail, and excess density tail are all accounted for; none is discarded.

5. In the determinant tail, the unwanted cross-product ratio is at most 16(a/b)^(2l+1). Once this is at most 1/2, Delta_l>=j_l(b)|y_l(a)|/2>=(b/a)^l/[8a(2l+1)]. Cramer's formulas then give geometric A_lm and B_lm bounded by C H^l/(l!)^2. All remaining finitely many nonresonant degrees are absorbed into the constants. At degree one the compatibility relation supplies both values with A_1m=0.

6. The split (A+iB)j-iBh=Aj+By has the stated sign. The solid-harmonic expansion uses polynomials H_lm(x) and x.x, so it is defined at the origin and on the complex null cone. The double-factorial denominator dominates the geometric regular coefficients on every complex compact. Normal convergence on larger compacts supplies every derivative and the entire Helmholtz equation. The outgoing sum converges with every fixed spatial derivative on every compact interval [a,M]. Its smooth inner trace determines an outgoing spherical Poisson solution with exactly the same modal coefficients, which establishes radiation without exchanging an infinite series with a nonuniform large-radius asymptotic.

7. The actual first Eulerian coefficient is W_p-U_0. In the coefficient convention, the second boundary identity is U_2+f partial_r U_1+g partial_r U_0+(f^2/2)partial_r^2 U_0=0. The Bessel equation gives partial_r^2 U_0=-2kappa_R Psi/R, so precisely g=h+f+f^2/R reduces it to the constructed second trace. Exterior Dirichlet uniqueness identifies the constructed first and second outgoing coefficients separately for each obstacle.

8. The exact outer DtN is bounded H^(1/2) to H^(-1/2). Its real form is nonpositive and its imaginary form is strictly positive on a nonzero trace. Adding twice the mass form gives coercivity, compactness gives a Fredholm operator, and the imaginary part plus Cauchy uniqueness gives a zero kernel. The real cutoff maps provide smooth uniformly elliptic forms with a smooth inverse on a common small interval. Entire incident coefficients need only smooth data on the fixed outer sphere.

9. Both paths have the same material coefficients through degree two, with L_2 included in the second equation. For the cubic path v_3=-v_2, the remainder condition is partial_r e-T gamma e=epsilon^3(partial_r v_3-T gamma v_3). The extension epsilon^3 v_3+P_S(gamma e-epsilon^3 gamma v_3) matches Dirichlet and weak normal traces and has O(|epsilon|^3) H1 norm in an outer collar. Uniform local elliptic estimates supply the strong spatial remainder. The quadratic path is the case v_3=0; the old linear zero-incident-remainder assertion is never applied to the cubic path.

10. The scattered trace remainder is gamma e-epsilon^3 gamma v_3. The fixed-sphere Green formula, with normal outward from the ball, has the displayed sign and is bounded into every fixed C^m(S^2). The two scattered expansions have common coefficients 0, V_p^infinity and (Z^s)^infinity through degree two. Subtraction proves the asserted O(|epsilon|^3) difference for both paths.

## External references

The arXiv theorem searches returned no matching exact source statements. Primary web text then confirmed the spherical identities and conventions: [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49#iv), [Wronskian](https://dlmf.nist.gov/10.50.E1), [derivative recurrence](https://dlmf.nist.gov/10.51.E2), [complete Bessel series](https://dlmf.nist.gov/10.53), and [Ferrers normalization](https://dlmf.nist.gov/14.7.E8). The modulus-square identity is used only for positive real radius, where it equals j_l^2+y_l^2.

[Kirsch, Theorem 2.1 and its proof, printed pp. 83–87](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf) supports the stated first-domain-derivative characterization for C2 real deformations. The supplied fixed-domain and kernel arguments themselves establish the polynomial-incidence extension, strong Taylor remainder and each C^m topology; these stronger conclusions are not attributed verbatim to Kirsch's theorem.

## Findings and scope

Critical errors: none. Gaps: none. First unproved or false line within the declared theorem and invoked dependency chain: none.

The result is auxiliary-base second-order agreement. It gives no exact equality at nonzero epsilon, no all-order convergent family, no graph control or far-field agreement at epsilon=1, no finite-measure Herglotz representation or globally bounded real-space illumination for v_2, and no original fixed coefficient-one plane counterexample. The original Goal and all canonical control files are unchanged.

## Reproduction and files

The fresh certificate was run with assertions active using the prescribed installed interpreter. All 128 inverse row bounds and the exact tail assertions passed. The fresh certificate equals both supplied certificate JSON objects in full, and the executed source matches the supplied source after newline normalization; see `archive_checks.json`.

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' './results/20260908T223900Z_982211459ab4/first_order_audit/certify_complex_dipole.py' --output './results/20260908T223900Z_982211459ab4/first_order_audit/new_replay_certificate.json'
```

The exact source, fresh certificate and raw replay/environment logs are in `first_order_audit/`. Detailed independent physical checks are in `physical_audit/RESULT.md`. Root statement and reference records are in `memory/20260908T223900Z_982211459ab4/`; `reference_audit.json` preserves reference checks and retrieval evidence. The input packet is the existing `prompt.md`. `CHECKSUMS.sha256` covers the finalized audit artifacts and input packet; the runtime-managed, still-changing `log.md` is excluded.
