# C2 targeted check of C1 — author-exposed, not independent verification

Read C1/PROOF.md Sections 1--4 at 2026-10-13T03:20 UTC after main's
FOLLOWUP. Also read Stage07 MAIN_01 Sections 18--20a in full. No native
submission and no acceptance claim.

The complete C1.7 limit and the more precise zero-fee C1.14 are consistent
with an independent algebra/scale check:

- For A=[[a,-a transverse block,b],[b^T,0]], the central eigenvalue is
  (b_-^2-b_+^2)/a+O(|b|^4/a^3). The negative outer mode contributes
  b_-^2/a, giving max(b_+^2,b_-^2)/a in total. This confirms C1.12.
- At zero strain S=0, d.A_-.d=|b|/2 exactly. At nonzero strain its
  T^-1-rescaled contribution vanishes, dominated by |chi' V|/2.
  Thus the exceptional zero-strain fee in C1.6 is retained correctly.
- Under the integrable |V|^2/r condition, the actual scattered axial
  derivative produces O(T^-3) negative-form energy; transverse scattered
  derivatives also give O(T^-3). Its cross with the plane is O(T^-2),
  leaving the claimed K_end/T leading coefficient.
- The radial f gives |V|^2/r=R^2 f(1-rho^2/R^2)^2 as printed.
- C1.9 includes Fwd/2 with the correct sign. Both the removed collar and
  the entire compact wall change in K_j are necessary.

No substantive error found in these displayed steps. This is a targeted
exposed check, not a native correctness verdict. The compact correction
still needs its actual source-selected upper bound; finiteness and the
vanishing axial fee do not supply it. C2 principal proof will retain the
noncommuting signed compact matrix difference exactly; no operator
convexity of A -> v^* A_- v is assumed.
