# R015 MAIN001 — first-stage result

2026-10-20 UTC. **CHECKPOINT.** TERMINAL_DUAL_TRACK,
RH_MODE=RETHLAS_ONLY; same original main/problem and R015 clock.
Requested gpt-6-astra/ultra; backend weights UNKNOWN.

The strongest new executed calculation is a geometry-safe finite
change with the complete ORIGINAL nonlinear response recomputed:
keep the disk of radius \(1/k\), and translate the disk of radius
\(2/k\) by \(d/(256k)\), for the same coefficient-one plane.
In normalized angular measure \(d\theta/(2\pi)\),
\[
 \mathcal R(t)=F_1-e^{it(1-\cos\theta)}F_2,\quad t=1/256,
\]
\[
 \|\mathcal R(0)\|^2\in(37.20499,37.20676),\qquad
 \|\mathcal R(t)\|^2\in(37.05715,37.06038).
\]
The complete decrease exceeds \(0.14461\). All source modes and
translation-generated modes are bounded by explicit tails, without
angular sampling. The two exact integer/rational programs and
their actual successful tool returns are saved.

The same full output norm pays an INEXACT step:
\[
 \|e\|\le(999/1000)\|\mathcal R(0)\|,\qquad
 \|N\|\le(1/30000)\|\mathcal R(0)\|,\qquad
 \eta+\beta=29971/30000<1.
\]
The actual final walls are C∞, with gap \(255/(256k)\),
Hausdorff distinctness \(257/(256k)\), fixed positive reach,
bounded support and protected common core. This is not diagonal
collapse or disappearing material.

The first attack reconstructed the exact nonlinear nested identity
\[
 \int_\Sigma\Im(\overline{U_D|_\Sigma}\,q_\Sigma)\,ds
   =-\|F_D-F_\Sigma\|^2_{L^2(d\theta)}/(8\pi).
\]
Its source/normal derivative and root-conditional quadratic behavior
are paid, but it is a squared-residual balance, not an independent
exclusion. On the explicit finite step its value increases toward
zero by more than \(0.0361525\).

The second mechanism has an exact obstruction:
\[
 \inf_a\|F_1-e^{i(e_1-\theta)\cdot a}F_2\|^2
 \ge(\|F_2\|-\|F_1\|)^2>2.56893.
\]
Thus safe nonlinear descent in this rigid-motion family cannot
produce a root. This is a limited actual-source diagnostic, not
a counterexample to the original uniqueness problem.

| Grade / branch | Status |
|---|---|
| U / original CB2D | UNPROVED |
| B | No equal-data pair constructed |
| N | No certified continuable non-diagonal near-root |
| P | No complete general branch or new configuration exclusion |
| D | Author nonlinear calculation, complete finite-step evidence, exact remaining orbit obstruction |
| General N2 / X2 / X0 / M | Each open, inherited scopes unchanged |

**First unpaid arrow:** an actual nonrigid change that pays the
intensity compatibility and a continuable same-norm nonlinear
estimate while preserving positive geometric separation.

**One next decision:** KEEP the original far-field map for the
forthcoming cross-confluence and test an intensity-changing
normal component rather than continue rigid-motion descent.
The concrete first input is the full original-source quadrupole
response (6.1) of PERSONAL_DERIVATION_001.md; its moment and
actual noncircular remainder are not yet claimed computed.
No radius scan or fixed 2/6 recertification is proposed.

These are author results, not independent acceptance or whole
Rethlas/Lean verification. No memory success, control operation,
publication, or whole-round completion is claimed.
