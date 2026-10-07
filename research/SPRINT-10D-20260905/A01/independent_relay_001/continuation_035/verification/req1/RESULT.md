# Verification result

Run: `20260913T024138Z_4f2eb7d602ee`

Terminal verdict: **PROVED**, restricted to the supplied local auxiliary-incidence theorem. The required verification JSON verdict is `correct`.

RH_MODE: `AUDIT_RH`. Allowed history: the user-supplied complete statement/proof, workspace contract and skill instructions, installed verification configuration, and primary references fetched for this audit. Earlier verdicts, mathematical control state, and historical transcripts were not premises. The configured mathematical model is `gpt-6-astra` with `ultra`; the two bounded mathematical reviews inherited that policy.

## Statement and hypotheses

The target fixes the original (k>0) and unit axis (d), the exact displayed radii and l=0,3 base fields, (u\in[2/25,9/100]), (v=1/10), and periodic phase chi. It claims a uniform continuous local family of two distinct, nested, separated analytic whole zero walls, with entire incidence ((1-t)q_0+t p+c_1Q_1+c_2Q_2), real coefficients, and the same nonzero outgoing field. It further claims the precise first coefficient and opposite boundary winding, and therefore an exact zero of both controls for each small nonzero t. A continuous selection of those zeros and a coefficient-one plane endpoint are expressly excluded.

## Sequential dependency adjudication

1. **C: exact base and full real inverse.** The l=0,3 radial determinant, normal derivatives, finite regular/outgoing decomposition and exact zero row were reconstructed. Expansion of the imaginary compatibility condition gives the displayed A, including its two-M term. The radial seed induction, full off-diagonal tail bounds, bounded-sequence inverse and full forcing estimate justify use of an infinite inverse. The certificate uses finite vectors only as approximants with a full infinite residual bound.

2. **Actual-source bridge and finite correction.** The complex distance branch and weak singularity estimates support the actual combined-potential inverse. Exact rotation covariance gives the stated interior continuation of the actual scattered field, including the axes. The meridian radial graph and separate complex-normal zeros are handled by symmetry and the complete compatibility identity. The explicit controls have scalar forcings P1 and P2, with compatibility vectors minus the coordinate vectors. The intermediate finite correction is correctly limited to its two compatibility coordinates.

3. **N: actual outgoing propagation.** The variational exterior inverse, reference conormal measure and sign, quarter-power rotation normalization, regular meridian gauge, and both pole limits agree. The Green kernel has derivative jump +1 and its Robin lift is minus its endpoint kernel. The true outgoing boundary operator is retained. The exact increasing angular weight cancels the forward radial factor; the resulting normalized propagation is a bounded isomorphism in the displayed factor order. Its solution is identified with the actual three-dimensional outgoing field.

4. **R: actual projected real inverse.** The conversion from unnormalized coefficients retains the half-power. The banded weighted tail is controlled by Schur's estimate and identified with the bounded solution using the actual finite head. The varying-modulus normalization compares operators on fixed normalized spaces. The projected derivative leaves precisely one real scalar times zeta; the actual shell flux controls that scalar after a nonlinear update.

5. **J: uniform nonlinear iteration.** The higher rotation derivative estimate supplies actual normal multipliers at the terminal width from the finite twelve-derivative geometry neighborhood. The fixed pole disks explained in K and the expressly corrected H-3delta domain for Xi are part of the supplied argument and were retained. The complete Laurent increment realizes both real normal velocities and keeps the tangential residual term. The complex-Q construction has fixed input width and sufficient common geometry width; uniform Cauchy bounds give the quadratic analytic remainder. The explicit scalar recurrence proves summable increments, all induction smallness conditions, and a positive limiting annulus. Actual forward convergence then yields both whole zero traces and preserves nonzero outgoing scattering.

6. **K: uniform cylinder and winding.** Its initial actual residual is of order absolute t, not order t squared; the already established iteration applies with that order. Compactness and the fixed nonzero projection/flux constants give uniform estimates. The low-row convention gives the positive sign in c=t C(u)v_chi+O(t squared), and later coefficient increments are uniformly quadratic. Opposite nonzero boundary windings force an interior zero of the exact limiting coefficient map. No regular selection is used. Rotation/scaling restores the originally fixed k,d without changing the plane amplitude.

The detailed evidence consists of 40 ordered statement checks, seven reference checks, the two bounded audit notes, and the reproduced numerical certificate. Audit agreement alone was not used as evidence: their equations, norms, factor orders and scope boundaries were reconciled against the supplied proof.

## Computation and reproducibility

Executed with the permitted installed interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260913T024138Z_4f2eb7d602ee/replay_cert.py'
```

The execution exited 0. The replay preserves the mathematical certificate source supplied in Appendix A, omits nonfunctional comments, and appends an independent extra-resonance check using the same radial enclosures. It does not read historical phase files. Full stdout is in `replay_cert.log`, the main certificate in `CERT.json`, and the additional radial intervals in `EXTRA_RESONANCES.json`.

The reproduced enclosures give:
- det C(0) in (111320,111322);
- det C(.08) in (53365,53367);
- det C(.09) in (-41184,-41181);
- certified global coefficient errors below 3e-63 at all three points;
- nonzero phi_l(b) for l=1,2,4,5,6.

These are certified computational ingredients of C, not a numerical substitute for the analytic nonlinear convergence proof. The analytic high-degree energy inequality excludes all remaining radial resonances beyond degree 6.

## References

Each named external source was first queried through `search_arxiv_theorems`. Those searches returned different statements, so the required web fallback was used. The named primary texts were located and checked. The source contexts and scoped uses are recorded in `reference_checks.json`.

- The spherical Wronskian convention agrees with [DLMF 10.50.1](https://dlmf.nist.gov/10.50).
- The fixed-incidence first shape derivative agrees with [Potthast, Theorem 7](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/POT94.pdf).
- Parametric boundary-operator holomorphy has the specified affine-map and boundary-regularity context in [Doelz–Henriquez](https://arxiv.org/pdf/2305.19853).
- The real truncated variational/exterior equivalence agrees with [Chandler-Wilde, Theorem 1.14](https://www.sam.math.ethz.ch/zss/zss2006/News/zss_07_sncw.pdf).
- The Sobolev shape-calculus background is correctly scoped in [Escapil-Inchauspe–Jerez-Hanckes](https://arxiv.org/pdf/2011.10344).
- The excluded periodic harmonic antecedent is indeed a different setting in [Berti–Maspero–Ventura](https://arxiv.org/pdf/2201.04675).
- The iteration architecture and approximate-inverse remark agree with [Berti, Theorem 1.2.1 and Remark 1.2.2](https://indico.ictp.it/event/a05229/session/81/contribution/58/material/0/0.pdf).

## Scope and first unsupported line

No first unproved or false line was identified within the submitted local theorem. No hypothesis was silently widened or target object replaced.

The first downstream open arrow outside this theorem is continuation of the actual affine-incidence physical construction to t=1 while retaining both admissible whole zero walls and the nonzero common outgoing field. This audit does not prove that endpoint, original-class uniqueness, or satisfy the separately required final original-problem nonauthor audit.

No control file, branch, original source, B-side workspace, runtime, package or Goal status was changed. The state delta is an audit record only. CHECKSUMS.sha256 covers the stable run artifacts and the runtime-provided prompt.md; the runtime's open live log.md is excluded.
