# X24 outer-edge check — early saved partial

Saved 2026-10-12 during the bounded 07:11–07:30 UTC advice session.
Exposed nonauthor advice: the author proof was read; this is neither native
acceptance nor a blind reconstruction. No fact submission, computation,
child, Git operation, new Goal/stage, or external message was made.

Target: `stages/20261012T061036Z/advice/X24_REVIEW_SNAPSHOT_0711.md`,
SHA-256 `e5c2444048e37489862bb9231413b66d07d75f17ced84d14ed44c45beebbe0d6`.

Provisional mathematical result: the full outer-edge calculation in §7
checks by hand, including both nonresonant degrees and the nonzero cubic
coefficient. The relevant native-cache interfaces have been read: c3b12's
formal recurrence/cones/completeness; 652aba's exact first-wall analytic
operator and full bounded wall residual; acf7's full PDE synthesis and
bandwidth. Their formal/convergence/physical limitations are retained.

Let a source have degree q+3i+s, 0<=s<=2, offset i-h, h>=0. If A quintic
and B quartic displacements are used, with v negative cosine choices, an
output at degree q+3j+3 and offset j obeys

    3h+6v+s+A+3B=3.

For displaced terms A+B>=1, exactly four possibilities survive:
(s,A,B)=(0,0,1),(2,1,0),(1,2,0),(0,3,0), all with h=v=0.
At the preceding two degrees the corresponding budgets have right sides
1 and 2. They give exactly B_j and C_j as printed in (7.2); the second
normal derivative of the resonant H at the double-quintic source is zero.

For p=q+3j, the cubic compatibility terms factor as

    eta sigma_p gamma^3(p-9)a_(j-3)
      *[-(p-1)(p-5)/3+(p-5)(p-6)/2-(p-10)(p-11)/6]
    = -5 eta sigma_p gamma^3(p-9)a_(j-3).

The quadratic and linear powers of p cancel; the numerator after putting
over denominator 6 is -30. Division by the complete K_p gives the printed
G_j=-40 eta gamma^3(p-9)(p+1)(p+2)/(kappa zeta p), nonzero for j>=3.
The linear terms give the printed F_j, with tau_j and tau_(j-1) both
retained; no sign condition on F_j is needed. Hence no three consecutive
a_j vanish. The nondisplaced current-degree interior harmonic at p+3 is
not a missing source: H_(p+3) has zero value on both tangent rays.

The actual-support and trace-span checks are being completed in the final
report. Early checks support their intended quantifiers: the reflection is
inside the SAME local analytic kernel, not a reflection of the prescribed
physical incidence; a single already convergent parity component supplies
all coefficient extractions. No independent formal column is realized.

Operational publication note: this native helper exposes the Pharos reader
surface (fact_get/search and gm_get/search), without gm_add. The role table
confirms reader lacks gm_add. I will not switch to the main-role recovery
client to bypass that boundary; a precise publication payload will be saved
for the main if no authorized gm_add surface is available.
