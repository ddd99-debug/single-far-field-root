# Outer-wall flux after the actual interior classification
ROOT AUTHOR DERIVATION, UNVERIFIED. Dependent on the whole N15 candidate, not a native fact; outside any already frozen N16 payload. No new submission or scope expansion requested.
Written 2026-10-11T14:10:42.396318+00:00

## Exact claim and scope
Retain the original nested actual pair, U=U_- and v_h=-int_Gamma- h q P, the vector V_(h,f) and off-zero density ell_(h,f) of N15. The source h is any real L2 inner-wall source satisfying A h=Im(bar r v_h)|Gamma+=0, where r=partial_nu+ U. Let psi be smooth and compactly supported in G_-=R3 minus closure D_-. Its support may meet the COMPLETE outer physical wall Gamma+, but remains separated from the inner wall. Conditional only on the N15 derivation being correct, the following extension holds:
 -int_Omega V_(h,f).grad psi
   =int_Omega psi ell_(h,f)
     +int_(R cap Omega) psi [f(arg a)-f(arg a+pi)]c_h dH2.       (O1)
Here R is the regular real nodal sheet locus of U in a neighborhood of closure Omega away from Gamma-, and c_h=-Im(v_h bar a). There is NO outer-wall singular measure for these phase-compatible sources, including critical points r=0. This proves no vanishing of the remaining interior sheet measure or density, and no wall-uniform estimate at Gamma-.

## Why N15 applies across the outer wall
The outer wall is compactly separated from Gamma-. U and the complete source kernel are analytic/smooth in an OPEN neighborhood on BOTH sides of Gamma+ because they belong to the inner-obstacle exterior G_-. This uses neither equality with U_+ in hidden fluid nor an analytic-wall assumption. Rellich plus the actual boundary trace gives U=0 on Gamma+; U_- itself remains the same analytic field across it.
Repeat the N15 construction on finitely many compact cubes in G_- meeting supp psi, including the outer wall. Every carrying hypothesis (analytic nontrivial U, fixed compact C2 source bound, semianalytic projections) remains true. Thus V is uniformly bounded by C||h||, its classical gradient off zeros and ell have one L1 dominator, the regular nodal sheets have finite H2 area, and the exceptional set E has H2(E)=0.

## Complete physical-wall trace, regular and critical
At a point of Gamma+ with r!=0, rotate U by a constant phase so one real component has nonzero normal derivative. Its analytic implicit zero hypersurface contains the smooth Gamma+ patch; equality of the two local embedded hypersurfaces follows from the local graph theorem. The other real component vanishes on the same patch. Hence this wall patch is a regular real nodal sheet, with the outward normal nu+ and a=r.
Signed Fermi distance n increases outward. The shell is the n<0 side. N15's actual PDE expansion, with the real quadratic normal coefficient retained, gives the INSIDE trace
 V_in.nu+ = f(arg r+pi)[-Im(v_h bar r)] = -f(arg r+pi) A h =0.  (O2)
All qP factors remain inside v_h; no free wall trace was chosen.

Every point of Gamma+ with r=0 is a critical zero of U: tangential derivatives vanish since U vanishes on the entire smooth wall. The N15 analytic-PDE stratification argument makes these points locally H2-null. They are part of the exceptional set E, and cannot supply an unaccounted surface density. This is a measure/capacity argument, not division by r or a pointwise inference about the flux.

## Integrated proof without a new external trace theorem
For a compact neighborhood of supp psi in G_-, choose the finite-ball exceptional cutoff eta_delta of N15 with int|grad eta_delta|<=Cdelta. Test with psi(1-eta_delta). Its relevant support is covered by finitely many zero-free patches, regular interior nodal-sheet tubes, and regular outer-wall tubes. A smooth partition of unity and ordinary integration by parts on the respective included sides give
 -int_Omega V.grad[psi(1-eta_delta)]
 =int_Omega psi(1-eta_delta)ell
  +int_(R cap Omega) psi(1-eta_delta)[f(arg a)-f(arg a+pi)]c_h
  -int_Gamma+ psi(1-eta_delta)V_in.nu+ .
The last term is zero by(O2). The exceptional derivative term is bounded by C||h|| delta. The other terms converge by the fixed L1 dominator and locally finite sheet area. This proves(O1), uniformly on bounded subsets of the actual compatible source space. The same proof gives the componentwise bracket with both local memberships for each connected component of Omega minus Z.

In particular, the zero-extension 1_Omega V into G_- has the displayed interior divergence measure and no outer-wall jump. One does not need a BV trace theorem as an extra unverified premise for this conclusion. If A h is nonzero, the omitted term is the explicitly retained outer surface source +f(arg r+pi)A h in div(1_Omega V); no such source may be silently discarded.

## First unpaid arrows
(O1) still contains int_Omega psi ell and the interior regular-sheet source functional. It does not show that Im(qP bar a) is in H_0^perp, does not identify H_0 with full ker A, and does not annihilate the original outer primitive real-divisor remainders. Taking psi=1 on the whole shell would require a justified passage to the inner physical wall, where the compact L2-to-C2 source bound and analytic extension used above are unavailable. That inner passage is not proved here.
Even if the remaining local source conditions were established, a condition excluding the original fixed pair, rather than merely a lift/deformation condition, is still required. General N/X/CB/SC remain OPEN.
This is a root conditional extension of N15, not a second native candidate and not a new KEY bridge. Preserve any already frozen N16 scope. Original14:18reserve/14:21absolute stop win over review.

## Later overlap audit, after both natural reports were actually read
Root subsequently read the complete N15 PHYSICAL_WALL_TRACE_AUDIT.md and natural report141003. The worker had independently proved uniform V->0 on both physical walls for each fixed smooth compatible h, and on the whole L2 compatible unit ball at the outer wall; the actual smooth tubular-volume estimate then pays the wall-distance cutoff. This overlapping outer-wall cancellation is counted ONCE. Root's conditional extension adds the explicit near-outer distribution identity using N15's analytic neighborhood coverage. It does not supersede the worker's precise nonuniform inner-wall scope or pay its missing near-inner integrability/total-variation bound.
Root also read the complete X POST_FREEZE_LOGARITHMIC_RECOVERY_AUDIT.md and report140924. Its exact residual identity W0=Hchar A+U W0 Z is retained off-solution; left Bessel preprocessing is not conjugacy. The one remaining canonical norm is the complete signed reconstructed h-column; accepted first-wall synthesis already supplies subsequent field reconstruction. Do not describe a second unpaid field-synthesis theorem after that norm.
