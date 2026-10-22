# A04 audit report — exact two-term period and original-pair exclusion

Execution backend: PHAROS. Checker: native nonauthor sub42.
Exposure: candidate and Main16 were visible; this is not a blind review.
Status: **ADVICE ONLY; no fact submission or native correctness verdict.**
Stage11 allstop and sole main review queue are unchanged.

## Verdict

The targeted reconstruction finds **no mathematical gap in the complete
reflection, full high-coefficient cancellations, two-term rational formula,
or the actual nonzero-P original-pair exclusion** at accepted49bf's exact
nowhere-zero-twist closed orthogonal D0 scope. The separate full pole
prescription and its weighted reduction also check.

There is one concrete correction in the full frozen manuscript's separate
source companion: its definition of Fgap is missing a factor of k. Thus the
whole package should be corrected before review as written. This does not
affect the two-term proof, the strict source-current sign, or the conclusion
that the P-zero source test gives no contradiction.

The full author PROOF became available during this check and was actually
read, then its later complete diff and all embedded mathematical appendices
were read and bound. This is not a report based only on preliminary formulas.
READ_LOG.md states exactly how each version was read, what remains unread,
and the byte identities of the assembled whole package.

## Exact reviewed object and accepted inputs

The latest reviewed standalone PROOF is 530 lines, SHA256
f04c5079b2ffa9ac7a360553776e1b92834e1a178dc1305949d77938fb4b5014.
The 699-line WHOLE_PROOF SHA256 is
19d474ac32cd75b97c6facdb4db48d817e942d96c95f6899d0b46c543ff2c386.
STATEMENT SHA256 is
b1b862995a342b6cbedc8babf3c4ebe1eeba8726e367f54cd7f3c9aa72dc28e1.
FROZEN_OBJECT SHA256 is
e0ece1010932ce3a96c53d1a856843f5d174379d5fb6eea825ac57c42fb77bbd.
Earlier candidate versions remain preserved under sources/initial and
sources/proof_first_available; no version was overwritten by a later draft.

A single live fact_get attempt failed, so actual project fact-graph files were
used honestly. Accepted49bf9327e2f93d1d and 5c672a0e2a039ba2 were fully read,
including their full proofs. The general edce6d1507222d53 source statement
and complete carrying proof Sections 0–5 were also read for the companion.
No other actor's reading assertion, author algebra output or Main16 note was
treated as a predecessor. Hashes/ranges are in READ_LOG.md.

## 1. Signed negative column and the full Green reflection

For each actual even n>=2 set m=-n-6<=-8. The full five-section column at m
is a legitimate finite Laurent test on the punctured sector: every particular
inverse and forced-state denominator is nonzero. The actual signed-even ray
identities use generalized binomial coefficients with integer negative powers.
After dividing out h_p and the second-wall parity factor, the normalized lower
PDE/wall equations are rational in p. Their positive-even identities may be
continued algebraically to m. No arbitrary-real-n trigonometric substitution
is used. Full Z_m, I0, IR and their descendants are periodic by the ENTIRE D0.

The exact gauged operator has the divergence identity

 BLA-ALB=div{B grad_perp A-A grad_perp B
                    +v h^-2(BDA-ADB)},
 v=(1,tau Y,-tau X), div v=0.

The actual moving-side conormal densities are retained explicitly in
REFLECTION_RECONSTRUCTION.md. The D conormal starts two orders above the
residue because v dot N=O(r), while the transverse normal derivative lowers
degree by one. All lower wall and PDE residuals first vanish using the FULL
recursion; only then are these order arguments legal. Endpoint shifts O(r)
cannot alter the first r^-1 volume coefficient. Radial cap derivatives have
no Laurent residue, and the global periodic s flux cancels only after the
whole loop integration.

Both side signs give

 integral(h_m R_n-h_n R_m)=0,
 h_n h_m=tau(0) w^2/tau,
 0=nm tau(0)[F(m)-F(n)].

Thus F(n)=F(-n-6) for actual positive even n. Accepted49bf has ALREADY
proved rationality and the denominator bound; only thereafter is this
infinite-even identity extended as a rational identity. The full reflection
has no retained lower-state correction on D0.

## 2. Complete high coefficients and legitimate constant choice

For each positive even n the accepted constant-response law permits
C(n)=-n^2(n+3)Lambda(0)/(n+2)-n V_old(0)/(n+2). This is a constant in s,
not a pointwise gauge change. The entire propagated response is included,
and its complete period is zero on D0. Equality of the resulting rational
expressions extends from the positive evens. This pays for the n-dependent
constant without deleting a forced function or its derivatives.

HIGH_COEFFICIENT_RECONSTRUCTION.md derives a finite ring calculation:
epsilon=1/n, scale V_j by n^-j, and retain all coefficients modulo epsilon^4.
The exact operator is T/n=T0+epsilon T1; the finite wall factors are explicitly
printed. A degree proof shows that discarded terms cannot reach n^3 in E_n.
This is a full-row calculation with V5 and both walls, not a top-wall test.
Its individual wall and bulk coefficients give

 e6=e5=0,
 rho2 e4=-(w^2 H)'/24,
 rho2 e3=[w^2(aev-(a^2-e^2)I/2-5H/24)]',
 H=a^4-6a^2e^2+e^4, I=I0/w, rho2=w^2/tau.

The last formula equals the longer primitive in the proposed statement.
The full B appears in I0'=(w/tau)(d1-d2+B). The full R appears in
IR'=(w/tau)R; J=IR/w is retained in the starting forced coefficient and
all descendants before its high-coefficient cancellation. The written
collection accounts for all curvature, mixed, potential and derivative
terms. The exact independent run matched all eight separate wall/bulk
certificate entries as well as both complete simplified identities.

These are PERIODIC total derivatives. Nothing licenses e4=e3=0 pointwise,
a sign inference from their integrals, or replacement of I0/IR by zero.
The notation [n^j]E_n should be understood explicitly at n=infinity;
PROOF's expansion makes that intended meaning clear.

## 3. Exact rational consequence and actual pair

Set z=n+3. Accepted rationality and reflection imply

 F=A4 z^4+A2 z^2+A0+Aminus/(z^2-4).

The e5 cancellation gives A4=0, and the complete periodic e3 derivative
gives A2=0. Hence the exact formula is

 F(n)=C0+Cminus/((n+1)(n+5)),
 Cminus=315(F(2)-F(4))/8,
 C0=(15F(4)-7F(2))/8.

For n!=m>=2 its divided difference is

 (F(n)-F(m))/(n-m)
 =-Cminus(n+m+6)/[(n+1)(n+5)(m+1)(m+5)].

Thus two distinct positive even zeros force both constants to vanish,
including the cases Cminus=0 or n=2. Equivalently

 P(n)=(n+3)[C0(n+1)(n+5)+Cminus]

is identically zero. Every nonzero P has at most one positive even zero.
Both constants have the accepted common marked-origin scaling.

The original unit-plane field supplies a two-dimensional REAL physical span
in its connected own exterior. Equality of the two fields is invoked only
on the exposed unbounded common component. Accepted finite boundary order
and the one-dimensional leading transport give two distinct finite positive
even origins after a real constant elimination (or a constant unit phase
rotation). Each actual projection must annihilate the same COMPLETE second
period, including its actual lower forced state and homogeneous constants.
This contradicts every nonzero P. No hidden-fluid equality, convergence of
an infinite jet tower, or realization of a negative column is required.
CONSUMER_RECONSTRUCTION.md gives the full entrance and all degenerate cases.

## 4. Separate P-zero residue and source test

The n=-1 residue is algebraic, not an actual odd ray condition. Keeping offset
tags distinct, the unique singular divisor occurs at q=2-j, and only the
origin column reaches that edge. The complete residue recurrence therefore
has exactly the printed edge factors and all propagated J derivatives.
The independent finite recurrence matches the ENTIRE full pole expansion
and the full weighted-adjoint identity (22), retaining Gminus/4 in R.

In particular

 Cminus=-4 integral rho2 Rminus,
 Rminus|fifth=Vstar(d1+d2)/4+2J(d1-d2),
 Cminus=-4 integral rho2[H0-(Hc+2I)R].

The integration by parts uses both actual periodic primitives, including
integral IR IR'=0 and integral IR I0'=-integral I0 IR'. Its signed fifth-wall
sum and primitive pairing yield no universal sign. P identically zero still
means the two scalar conditions C0=Cminus=0, without proved rigidity.

The separate source collar calculation has correct leading weights on BOTH
original walls, including the fixed incident-direction components, twist,
quadratic curvatures, metric density and first odd source corrections.
All remaining-wall integrals are retained. Its sole detected error is the
normalization below.

## 5. Earliest concrete correction in the complete package

SOURCE_CURRENT_TEST.md defines
Fgap=k/(16pi^2) integral[1-(d dot omega)^2]|F|^2
and then claims in (S1) that the full wall current is -k Fgap.
Accepted edce's statement part 3 and proof (5.5) instead give

 integral_Gamma delta j_d
   =-k^3/(16pi^2) integral[1-(d dot omega)^2]|F|^2.

Therefore replace the definition by

 Fgap=k^2/(16pi^2) integral[1-(d dot omega)^2]|F|^2.

Then (S1),(S5) and their -k Fgap limit are correct. Alternatively keep the
old definition and replace those factors by -k^2 Fgap. The error is hidden
at k=1 but the problem fixes arbitrary k>0. This correction must also reach
the embedded source appendix in WHOLE_PROOF and FROZEN_OBJECT if repackaged.
It is not an obstruction to the core two-term theorem, which does not use
this companion. No author file was changed by this checker.

After correction, the complete remaining-wall current tends to the strictly
negative source value as the collar shrinks. It supplies no contradiction.
The exact P-zero rigidity/source arrow therefore remains unpaid.

## 6. Work preserved, resources, and return scope

Written derivations: EARLY_CHECK.md; REFLECTION_RECONSTRUCTION.md;
HIGH_COEFFICIENT_RECONSTRUCTION.md; CONSUMER_RECONSTRUCTION.md;
POLE_AND_SOURCE_RECONSTRUCTION.md; SOURCE_NORMALIZATION_CORRECTION.md.
All candidate snapshots, exact hash manifests, and honest read ranges remain
under this checker directory. Mathematical scripts/outputs remain only in
project computation, with exact Stage11 paths/hashes in COMPUTATION_INDEX.md
and COMPUTATION_SHA256SUMS.txt.

Only native DEFAULT pharos compute was used, with 120 CPU seconds and 1GiB
address-space caps per run. Two completed exact algebra checks and one
preserved parser-failed attempt occurred. No finite parameter samples were
used as proof. All computations are terminal. No helper/descendant, native
submission, model/account/Goal/Git change, physical search, construction,
external publication or additional task was launched.

This return closes this bounded checker task only. Main owns every subsequent
review decision. The checked new scope is the entire nonzero-P D0 original-
pair exclusion. P-zero, other X geometries, N, general CB and SC stay open.
