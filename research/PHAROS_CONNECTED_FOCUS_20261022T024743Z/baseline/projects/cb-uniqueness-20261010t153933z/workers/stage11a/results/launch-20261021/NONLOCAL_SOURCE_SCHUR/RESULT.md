# Result of the nonlocal source probe

2026-10-21. PHAROS / stage11a.
AUTHOR_UNVERIFIED. Assignment scoped complete as a failure explanation.
New accepted facts: none. Native fact_submit calls: zero.

The full own-exterior boundary relation did not produce an independent
constraint on the surviving P=0 source. Keeping every resonant mode and
the fixed plane right-hand side, its exact Schur elimination is

    gamma_S P_1(p|Gamma_1)-gamma_S P_2(p|Gamma_2)=0,

which is exactly the original matching condition. The subsequent
whole-domain weighted-source calculation gives the same real signed
commutator compensation as A08's interface:

    B(a,b)
      = integral_G1 Re(exp(-i phi)U_1)(C_a H_b-C_b H_a)
       -integral_G2 Re(exp(-i phi)U_2)(C_a H_b-C_b H_a).

Thus the proposed full-boundary implementation has been tested at its
actual two-source consumer, rather than stopped at a formal DtN rewrite.

## What was completed

1. A complete augmented boundary system on one enclosing sphere with
   all E(A_j) modes and all compatibility rows, at an arbitrary enclosing
   radius, including resonant radii.
2. Safe elimination by reconstruction and full exterior uniqueness.
   No inverse of a singular local block or a bare single-layer operator.
3. Explicit E(D_j) ambiguity in the bare layer equation and the complete
   physical selection q_j=partial_nu_j p-Lambda_j p_j.
4. The actual cross traces x_1,x_2, their Poisson elimination, and weak
   transmission retaining all E(O_j) members and all hidden components.
5. Complete energy/radiation tests with b_p present. The imaginary rows
   coincide; the real difference is exactly the zero eigen-energy of
   the two filled domains.
6. The actual localized source relation, including both
   -p partial_nu h and [Lambda_j,h]p, and the volume forcing [L,h]U_j.
7. A whole-domain derivation of the exact signed compensator and the
   incident/SUM/hidden-fluid check. This derivation does not use an
   unverified A08 asymptotic as a premise.
8. The exact weight substitution into accepted p_nm and an explicit
   check of what it would and would not imply for both accepted branches.
9. A minimal matrix test of the invalid inference from positive
   imaginary part to signed real skew. It is not a physical model.

## Actual-source conclusion

No additional equation or estimate on R_nm, p_nm, or the full
(C0,C1,C9) vector has been proved. Both accepted possibilities remain:

* C0=C1=C9=0;
* C9 nonzero, C1=-(D1/D9)C9 and C0=8C9/D9 for the actual positive even n<m.

In particular, a future smallness estimate on the A08 mixed functional,
even together with acceptance of its logarithmic coefficient, would
first give p_nm=R_nm=0. It would still need a further argument excluding
an accepted branch. This round does not silently treat p_nm=0 as a
P=0 exclusion.

## Historical comparison

The full C093–C095 response is consistent with every general operator
identity used here. Its complete same-plane source and common-material
feedback cannot be omitted. Its geometry is outside CB and has no X
crossing, so it does not refute an X-specific estimate. The absence of
any use of CB connectivity in the proposed full-boundary sign argument
is a scope warning: a future exclusion must make the extra geometric
hypotheses do actual work.

This round directly read the historical general-input section, corrected
DtN input-derivative interface, genuine CFIE blocks and joint physical
return, as recorded in SOURCE_SCOPE.md. It did not regenerate that
construction, review its full historical proof, or request a new gate.

## Route assessment and next input

Worth continuing with this same Schur/positivity/localization
implementation: **no**, unless a new source-sensitive estimate is
supplied. Repeating the same full system, adding a larger finite block,
or replacing the source compensator by a new symbol will not address
the present gap.

Broader fixed-pair global DtN/CB/X analysis: **uncertain**. This audit
does not rule it out. A useful return condition is a proved inequality
or range restriction using the actual crossing geometry or complete
boundary connectivity which acts on (Q), (B), or the full third-period
coefficient vector and explicitly excludes at least one retained branch.
No such estimate is currently claimed.

Mathematical progress toward the source exclusion in this probe:
**no new exclusion**. The useful deliverable is the exact elimination
and compensation audit, with a concrete record of which tempting
inferences fail.

General N/X/CB/SC uniqueness remains OPEN.

## Review disposition

The complete body is STATEMENT.md + PROOF.md, with SOURCE_SCOPE.md.
READY_FOR_GATE.md is a readiness/disposition note for main. It does
not authorize or request a fact_submit. Since the result is a routine
operator equivalence with a negative method assessment, a standalone
fact gate is not recommended without a downstream mathematical use.

