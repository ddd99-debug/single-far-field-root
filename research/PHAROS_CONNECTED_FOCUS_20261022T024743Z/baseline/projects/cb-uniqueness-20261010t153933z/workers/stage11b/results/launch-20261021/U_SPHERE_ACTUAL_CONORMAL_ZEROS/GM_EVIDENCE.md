# stage11b round16 — complete bounded sphere conormal probe

Status: AUTHOR_UNVERIFIED documented failure. No actual zero, no all-frequency nonvanishing theorem, no fact_submit, no mathematical computation.

---

# BEGIN S.md

# Bounded sphere actual-conormal probe: question and outcome

Worker stage11b, continuation round16. execution_backend: PHAROS.
Status: DOCUMENTED FAILURE TO SETTLE THE PROBE; all new reasoning is
AUTHOR_UNVERIFIED. No fact_submit is authorized or made.
This is not a new theorem, a verified zero, or an original counterexample.

Fix the original real wavenumber k>0 and direction d in S^2 before
choosing an obstacle. The incident field is p(x)=exp(ik d·x), with
coefficient exactly one. For a>0 let D=B_a(0). Its complete sound-soft
total field U=p+s solves (Delta+k^2)U=0 in R^3\closure(D), has zero
trace on the whole sphere, and has outgoing s. The normal nu points
from material to exterior. Put z=ka and t=d·y/a for y on the sphere.
Write j_l,y_l for the spherical Bessel functions, h_l=j_l+i y_l for
the outgoing spherical Hankel function, and P_l for the Legendre
polynomial normalized by P_l(1)=1.

The precise physical question is whether
\[
 B_z(t)=-\frac{i}{z^2}\sum_{l=0}^\infty
                (2l+1)i^l\frac{P_l(t)}{h_l(z)}
\]
has a zero at any real (z,t) in (0,infinity)×[-1,1], or whether it is
nonzero on this entire set. The actual conormal is q(y)=k B_z(t).
All modes, all real positive scales, and both endpoints are included.

Outcome: neither alternative has been established. P.md gives the
full-field normalization, complete explicit tail control, the precise
failure of two proposed noncancellation arguments, the scope of a
primary high-frequency estimate, and the still-unpaid condition for
one decisive all-mode winding test. No candidate physical zero or
candidate parameter rectangle has been identified.

The accepted native inputs are cited only at their actual scopes:
9c6765dbbdd8695f gives generic SHAPES for each fixed original plane;
e069ec44db95bf21 forces an actual conormal-zero circle for an original
exposed-X matching pair. The accepted c9b870abbc056ca4 includes exact
sphere singleton fibers and the explicit C139 P1/P2 input. None
asserts everywhere nonvanishing of the sphere conormal.

For a fixed sphere and frequency, the good-direction set is all S^2
if B_z has no real zero, and empty if B_z has any real zero. An
interior t-zero gives a latitude circle for every direction; an
endpoint zero gives a pole and still prevents transversality. A
finite pole-only zero set nevertheless excludes X by the weaker
consumer of e069. A zero circle is merely a necessary condition for
X, never an actual second obstacle; exact sphere uniqueness remains
accepted. This probe belongs to the U-side necessary-input test,
not to the original-counterexample allocation.


# END S.md

---

# BEGIN P.md

# Complete analytic work and documented failure

All calculations below belong to one AUTHOR_UNVERIFIED probe.
They are not independently accepted lemmas and are not offered as
downstream premises. The task expressly forbids fact_submit.
The elementary identities already present in C139 are credited,
not reported as new all-frequency nonvanishing input.

## 1. Recover the actual field before differentiating

Use rho=kr for the radial variable and retain z=ka for the fixed
sphere parameter. The complete unit-plane response is
\[
 W_z(\rho,t)=\sum_{l=0}^\infty(2l+1)i^l
 \left[j_l(\rho)-\frac{j_l(z)}{h_l(z)}h_l(\rho)\right]P_l(t).
 \tag{1}
\]
This is the C139 P1 full response, explicitly contained among the
source statements of accepted fact c9b870abbc056ca4. C139 PROOF
§2.1 supplies convergence with every finite derivative on real
punctured compact sets and the full outgoing tail; it identifies
(1) with the physical total field outside the sphere. Thus (1)
is not a solution of a truncated boundary problem. The incident
part is the full expansion of exp(i rho t). Each scattered term is
outgoing, and the complete trace vanishes at rho=z.

For the sign, the real radial ODE gives
\[
 j_l(z)y_l'(z)-j_l'(z)y_l(z)=z^{-2},\qquad
 j_l(z)h_l'(z)-j_l'(z)h_l(z)=i z^{-2}.
\]
These follow as well from NIST DLMF 10.50.1. Hence
\[
 \left.\partial_\rho\left[j_l(\rho)
             -j_l(z)h_l(\rho)/h_l(z)\right]\right|_{\rho=z}
       =-\frac{i}{z^2h_l(z)}.
\]
Termwise differentiation of the full (1), justified by P1, proves
q=k B_z with the stated sign and normalization. The l=0 contribution
is exp(-iz)/z, since h_0(z)=-i exp(iz)/z. There is no extra incoming
wave, amplitude change, frequency deletion, or altered normal.

Serranho's Remark 5 uses d=-e_3 and polar coordinate cos(theta);
there t=-cos(theta). The relation P_l(-s)=(-1)^l P_l(s) changes i^l
to (-i)^l and gives exactly his displayed formula. The text's
description of h_l as a spherical Bessel function “of the first
kind” is resolved by the formula: h_l^(1) is the outgoing Hankel
function j_l+i y_l, not j_l.

## 2. An exact positive denominator identity, including every mode

Define the finite polynomial
\[
 Q_l(w)=\sum_{m=0}^l\frac{(l+m)!}{m!(l-m)!}(w/2)^m.
\]
The initial values h_0=-i e^{iz}/z and
h_1=-e^{iz}(1+i/z)/z, followed by the spherical recurrence, give
\[
 h_l(z)=(-i)^{l+1}\frac{e^{iz}}{z}Q_l(i/z).
 \tag{2}
\]
This agrees with DLMF 10.49.6 and C139 (5).

For completeness the useful positivity is not inferred from the
nonzero Wronskian. Put L=l(l+1), u=z h_l and F=|u|^2 on real z>0.
Since u''+(1-L/z^2)u=0 and the coefficient is real,
\[
 F'''+4(1-L/z^2)F'+4Lz^{-3}F=0.
\]
Equation (2) makes F=Q_l(i/z)Q_l(-i/z) an even polynomial in 1/z,
of degree 2l, with constant term 1. Substitution
F=sum_{m=0}^l b_m z^{-2m} gives b_0=1 and
\[
 b_{m+1}=\frac{(2m+1)[L-m(m+1)]}{2(m+1)}b_m.
\]
Consequently
\[
 |h_l(z)|^2
 =\sum_{m=0}^l\frac{(2m)!(l+m)!}
 {4^m(m!)^2(l-m)!}\,z^{-2m-2}.
 \tag{3}
\]
This is the full positive identity already in C139 (6). Its top term
gives, with (-1)!!=1,
\[
 |h_l(z)|\ge (2l-1)!!\,z^{-l-1}.
 \tag{4}
\]
It proves more than absence of real denominator poles, but does
not impose a common phase on their reciprocals.

## 3. Remove the harmless exponential and pay the entire tail

Set
\[
 C(z,t)=z e^{iz}B_z(t)
       =\sum_{l=0}^\infty\frac{(2l+1)P_l(-t)}{Q_l(i/z)},
 \quad
 C_N(z,t)=\sum_{l=0}^N\frac{(2l+1)P_l(-t)}{Q_l(i/z)}.
 \tag{5}
\]
The factors removed are nonzero on the whole physical parameter
set, so C and B have identical zeros. The l=0 summand of C is 1.

For real |t|≤1, |P_l(t)|≤1. One direct proof uses the generating
integral
P_l(t)=pi^{-1}integral_0^pi
(t+i sqrt(1-t^2)cos(phi))^l dphi, whose integrand has modulus ≤1.
By (4), the l-th summand of C has modulus at most
\[
 T_l(z)=\frac{(2l+1)z^l}{(2l-1)!!}.
\]
For any finite Z>0,
\[
 \frac{T_{l+1}(Z)}{T_l(Z)}
       =\frac{Z(2l+3)}{(2l+1)^2}
\]
decreases with l. Therefore, whenever
r_N(Z)=Z(2N+5)/(2N+3)^2<1,
\[
 \boxed{\sup_{\substack{0<z\le Z\\-1\le t\le1}}
 |C-C_N|
 \le E_N(Z):=
 \frac{(2N+3)Z^{N+1}}
 {(2N+1)!![1-r_N(Z)]}.}
 \tag{6}
\]
The tail begins at N+1; both t endpoints are covered. The same
bound divided by z applies to B. This is an upper error bound,
not a lower bound for C or B.

Useful derivative bounds can also be paid without a numerical
experiment. The identity
P_l'=sum_{0≤j<l, l-j odd}(2j+1)P_j gives
|P_l'|≤l(l+1)/2 on [-1,1]. Thus
\[
 |\partial_t(C-C_N)|\le
       \sum_{l>N}\frac{l(l+1)}2 T_l(z).
 \tag{7}
\]
For l≥1, (3) gives |h_{l-1}|≤|h_l| coefficient by coefficient.
Writing the coefficient of P_l(t) in (5) as a_l(z), the radial
recurrence h_l'=h_{l-1}-(l+1)h_l/z yields
\[
 a_l'/a_l=i+l/z-h_{l-1}/h_l,\qquad
 |a_l'|\le(2+l/z)|a_l|.
\]
(The coefficient a_0=1 has derivative zero.) Hence, for N≥0,
\[
 |\partial_z(C-C_N)|\le
 \sum_{l>N}\frac{(2l+1)[2z^l+l z^{l-1}]}{(2l-1)!!}.
 \tag{8}
\]
Equations (7)–(8) converge uniformly for 0<z≤Z by factorial decay.
They provide full response errors if a later authorized certificate
requires boundary interpolation or derivatives. None was evaluated
by a machine in this round.

For fixed z>0, the same series is entire in t: on |t|≤M,
the Legendre recurrence bounds |P_l(t)| by (2M+1)^l, still dominated
by (4). Also integral_{-1}^1 C(z,t)dt=2, by Legendre orthogonality
and absolute convergence. It is therefore not identically zero.
Any real t zeros are finite for each fixed z, including endpoints;
this does not rule out latitude circles in the physical wall.

## 4. Two direct noncancellation attempts and their exact limits

First attempt: dominate every other mode by the monopole. From (6)
with N=0, for 0<z≤1/4,
\[
 \sum_{l\ge1}T_l(z)\le\frac{3z}{1-5z/9}\le\frac{27}{31}<1.
\]
Thus this internal elementary check gives
|C(z,t)|≥4/31 and |B_z(t)|≥4/(31z) in that small-scale region.
It is a familiar low-frequency mechanism, not the task's missing
all-frequency result and not a separately submitted lemma.

There is a concrete limit to this attempt. At either endpoint the
exact l=1 summand has modulus 3z/sqrt(1+z^2). It already exceeds the
monopole for z>1/sqrt(8). Even a perfect upper bound on the remaining
tail cannot make the monopole dominate the sum of absolute values
there. Failure of this sufficient test is not evidence of a zero.

Second attempt: put all complete-series summands in one open
half-plane after a phase rotation. At the physical parameters
z=1,t=1, the first three summands of C are exactly
\[
 v_0=1,\qquad
 v_1=-\frac3{1+i}=\frac{-3+3i}2,\qquad
 v_2=\frac5{-2+3i}=\frac{-10-15i}{13}.
\]
They satisfy the positive relation
\[
                    25v_0+10v_1+13v_2=0.                 \tag{9}
\]
If a phase rotation made all three real parts strictly positive,
taking the real part of (9) would be a contradiction. Thus this
common-sector proof cannot work for the individual summands,
even at a fixed modest physical scale.

Equation (9) is a counterexample ONLY to that auxiliary sector
claim. It uses weights 25,10,13, whereas the physical series weights
these already-defined summands by 1. It is neither C(1,1)=0 nor a
finite-head physical zero, and no arbitrary weighted incident field
is introduced as a replacement for the original plane. Regrouped
summands or a different global representation remain logically
possible; no such sign representation was obtained.

## 5. High-frequency source: a useful bound and its unfilled region

Taylor's author-hosted corrected article, §5 pp.17–20, considers the
outgoing solution v with boundary value exp(-i lambda x·omega).
Its (5.6) bounds the conormal coefficient K by
|K-i lambda|nu·omega||≤C lambda^(2/3) for a fixed positively curved
smooth obstacle. In the unit-sphere normalization take lambda=z,
omega=-d. The actual zero-trace field is p-v, so
\[
 B_z(t)=i(t-|t|)e^{izt}+O(z^{-1/3}).                       \tag{10}
\]
Thus the displayed source estimate, at its stated asymptotic scope,
would bound |B_z(t)| below by 2delta-C z^{-1/3} for t≤-delta.
It is informative on the illuminated region separated from grazing,
including the illuminated pole. Its constant is not evaluated here.

On t≥0 the leading expression in (10) is zero. It gives no nonzero
lower bound there. Theorem 5.3's Airy/Fock symbol expansion, also
read with its derivation, supplies no explicit relative lower error
for this entire sphere shadow or the axial endpoint. Superalgebraic
absolute errors cannot by themselves certify exponentially small
nonvanishing. No three-dimensional all-shadow residue estimate was
derived, and no leading approximation is claimed to have the exact
zeros of B. This is source-scope analysis, not a new verified theorem.

## 6. Why the accepted sphere uniqueness proof does not settle this

The C139 P2 common-germ statement in accepted c9b870abbc056ca4 says
that a nonconstant common holomorphic zero germ of W_z and W_z^sharp
through a positive radial coordinate rho=b must have b=z. It does
not say radial vanishing has multiplicity one at every angular point.

Indeed W_z(z,t)=0 identically, so locally
W_z(rho,t)=(rho-z)V_z(rho,t), with V_z(z,t)=B_z(t).
A zero of V_z(z,t_0) is on the already-permitted rho=z component.
Nothing in P2 forces such a critical point to generate a new common
curve at rho≠z. The C139 proof's §4 explicitly asserts density of
nonzero actual conormal points, not absence of all critical zeros.
Its all-frequency singleton-fiber result and original correct review
are preserved without weakening or adding hypotheses.

C029's accepted special-scale boundary-quotient estimate at z=4,
as recorded in the already-read exact source card, is a genuine
positive input. It is not an all-z boundary nonvanishing theorem.
Its old all-radius angular-current sign was explicitly unproved;
that is not substituted for its final accepted result. C043's small
absolute-capacity uniqueness and conditional actual-source limits
supply no full-frequency pointwise conormal lower bound.

## 7. One decisive all-mode test, with the unpaid condition visible

For any proposed compact rectangle
R=[z_-,z_+]×[t_-,t_+] contained in (0,infinity)×(-1,1),
choose N with r_N(z_+)<1. Every C_N is an exact rational function of
the real variables z,t with complex rational coefficients:
z^l Q_l(i/z) is a polynomial, and all denominators are nonzero
for real z>0 by (3).

The single sufficient certificate for existence is
\[
 \min_{\partial R}|C_N|>E_N(z_+),
 \qquad \operatorname{wind}(C_N|_{\partial R},0)\ne0.       \tag{11}
\]
The homotopy C_N+s(C-C_N), 0≤s≤1, has no boundary zero by
(6). Its boundary winding remains unchanged. Nonzero winding
prevents the full C from being zero-free on R: otherwise C/|C|
would extend the boundary map across the disk R and have winding
zero. Thus (11) would prove an actual physical interior zero.

This is a precise potential certified question, not a successful
certificate or a proposed blind parameter scan. No rectangle R is
currently motivated by an analytic candidate, no boundary margin
or nonzero degree has been proved, and no computation is requested
or run. Choosing a large arbitrary box and hoping for a winding
would not complete the analytical justification required by TASK.

Endpoint roots require C(z,1)=0 or C(z,-1)=0 with real z>0,
i.e. both real equations, or another certification that retains the
endpoint constraint. A complex root in z, a sign change of only one
component, or a nearby root at |t|>1 does not settle an endpoint.
Bounds (6)–(8) include the endpoints but do not certify either root.

## 8. Precise unresolved regime and physical consequence

No actual zero is established anywhere. No all-positive-z
nonvanishing mechanism is established. The elementary author check
covers 0<z≤1/4 for every t. The historical C029 result covers z=4,
and continuity gives some neighborhood with no explicit new width
claimed here. The high-frequency source estimate only addresses
each illuminated region t≤-delta for sufficiently large z.

The remaining unclosed set therefore includes intermediate scales
outside these known neighborhoods, all real t there, and high
scales near grazing and in the shadow 0≤t≤1. The shadow pole t=1
is explicitly open in this probe. The illuminated pole t=-1 is
covered at low scales and asymptotically, but no all-intermediate-z
endpoint proof is supplied. There is no claim that zeros exist in
any of these regions or that the mathematical question is globally
open in the literature; only this bounded search and proof attempt
are reported.

For the direction entrance, write omega=y/a and
Q(d,omega)=k B_z(d·omega). Its derivative factors through one real
scalar t. At any zero its real rank is at most one; at t=±1,
dt=omega·delta d+d·delta omega=0 on the two tangent planes, so the
joint rank is zero. Rotational invariance supplies the same zero
latitude/pole for every direction. Hence one verified physical zero
would make the good-direction set empty for that fixed sphere.

This would refute only the proposed every-fixed-obstacle generic-
direction assertion. It would not contradict accepted generic-
shape fact9c6765dbbdd8695f. For endpoint-only zeros the full wall
zero set is finite, and accepted e069ec44db95bf21 still excludes X.
Even an interior zero circle cannot create an original equal-FF4
competitor: c9b870abbc056ca4 already gives sphere uniqueness. The
two strict-N branches and general fixed-shape direction theorem
are not solved by this probe.

No genuinely new all-mode nonvanishing input emerged. The factorial
tails are valid error control inherited from the full sphere
representation; they do not pay the cancellation margin in (11)
or the missing lower bound. The original-direction shortcut is
therefore not ready, and this bounded probe should not turn into
a sequence of small-interval certificates or an indefinite
special-function project.


# END P.md

---

# BEGIN RESULT.md

# Result of the bounded physical probe

Status: DOCUMENTED FAILURE; no physical zero certified and no all-mode,
all-positive-scale nonvanishing theorem established. New work remains
AUTHOR_UNVERIFIED. Zero fact_submit calls and zero mathematical
computations.

The normalized complete series
C(z,t)=z exp(iz)B_z(t)=sum_l (2l+1)P_l(-t)/Q_l(i/z)
has a completely explicit uniform tail E_N(Z), including t=±1.
P.md derives it from the positive spherical-Hankel modulus identity,
checks the actual unit-plane normalization by the Wronskian, and pays
first derivative tails. These are usable error formulas within this
author analysis, not a new accepted theorem or a noncancellation bound.

Two natural elementary routes have concrete limits. Monopole dominance
cannot persist at the endpoints once z>1/sqrt(8). At z=1,t=1, three
actual summands admit the positive relation 25v_0+10v_1+13v_2=0, which
rules out a common positive phase for all summands. That weighted
relation is not a zero of the physical sum.

The literature/scope check found no ready result settling this precise
whole-series question. Serranho's Remark 5 gives the correct full series,
while (4.6), Theorem 4.2 and the subsequent discussion retain a
nonvanishing assumption. C139's accepted full-field proof expressly
allows critical conormal zeros. C029 already has the genuine z=4
boundary-quotient certificate and nearby-reference result; C043 has
its exact capacity/actual-source conclusions. None of these was
downgraded, re-proved as a new theorem, or extended to every scale.

The high-frequency source bound is useful away from grazing on the
illuminated side; it does not supply a relative error smaller than
the complete shadow response. The unresolved regime in this probe
includes intermediate scales outside the known zero-free regimes,
grazing/transition scales, the shadow, and the shadow endpoint t=1.
The illuminated endpoint t=-1 has no all-intermediate-scale proof here.

A decisive certified interior-zero test is explicitly stated in P.md
(11): a compact physical (z,t)-rectangle with finite-head boundary
modulus exceeding the FULL tail, and nonzero boundary winding. No
analytically motivated rectangle, boundary margin, or degree was found.
There is therefore no framed numerical candidate worth executing in
this round, and no computation is requested.

Physical consequence: the proposed fixed-D, every-frequency generic-
direction shortcut remains unproved and unrefuted. One actual sphere
zero would make every direction bad for transversality at that scale.
A pole-only zero set could still be finite and exclude X under native
e069ec44db95bf21. A zero circle would not construct a matching obstacle;
sphere singleton fibers remain accepted through c9b870abbc056ca4.
This probe is U-side work and contributes no original C counterexample.

Route worth continuing as a standing shortcut task: **no**, absent a
new independent full-shadow lower estimate or a motivated candidate
rectangle. Truth of the whole-series nonvanishing question: **undecided
here**. Recommended next step: main should preserve this failure and
keep fixed-shape direction genericity unavailable; do not schedule a
sequence of extra small intervals or a blind special-function scan.
No automatic next round or gate is started.


# END RESULT.md

---

# BEGIN SOURCE_SCOPE.md

# Exact source and reading scope

Worker stage11b, round16. All new mathematics is AUTHOR_UNVERIFIED.
The user's bounded assignment overrides any default instruction to
submit intermediate facts or continue into another direction.

## Native facts actually read this round

- e069ec44db95bf21: full current statement, including original CB,
  coefficient-one plane, full FF4 and actual exposed zero circles.
- 9c6765dbbdd8695f: full current statement. It is ACCEPTED; its frozen
  AUTHOR_UNVERIFIED heading predates acceptance. It concerns generic
  shapes, not every fixed shape's direction fiber. Its proof was not
  repeated.
- c9b870abbc056ca4: full current statement, including explicit C139
  P1/P2, source scopes, and the all-fixed-sphere strong analytic
  neighborhood theorem. Its original f=0 consequence supplies exact
  sphere uniqueness; it supplies no wall conormal lower bound.

fact_search was performed before the analytic attempts. Retrieved
nearby facts did not state all-frequency sphere conormal nonvanishing.
This is a report of the inspected results, not an exhaustive claim
about the whole graph or literature.

## Assignment and exact shared source materials

TASK.md was read first. The full
control/launch-20261021/U_FIXED_SHAPE_SINGLE_PLANE_PARAMETER_SCREEN.md
was read, with its concluding ledger checked separately after the
first display. Its complete angular-rank discussion was not re-proved.
The present task starts precisely at its bounded sphere probe.

The current/Do not cite portions of expert_guidance/GUIDANCE.md
were inspected. Original-counterexample authorization for the other
shares does not reclassify this U probe. No C158 or unrelated history
was accessed.

C139's byte-preserved source was read at
results/launch-20261021/N_SPHERE_WEAK_NODAL_BRIDGE/sources/C139/,
relative to the shared project root. Exact original binding:

Commit 7cc51ec9ce79bf19e49b0514fa8bfce5756096df in the project mirror
materials/rethlas-history-20261021/repository.git; source prefix
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/receipt_final_001/files/math/.

This round's actual mathematical reading: PROOF.md lines 1–88
(P1/P2 and full-mode §2.1), 146–168 (§2.6), 196–207 (§4 conormal
density). DEPENDENCIES.md and review_001/ACTUAL_RESPONSE.json were
read in full. Other PROOF sections were only located by targeted
search and are not counted as newly re-read complete proofs.
The actual original review is correct with zero critical errors/gaps,
and expressly includes the carrying all-positive-radius P2 proof.
The original whole proof's high-confidence acceptance is preserved;
new critical-zero inferences do not inherit it.

C029 was read only at the relevant existing source scope:
control/launch-20261021/C020_C029_POSITIVE_SCOPE_INTERFACE.md §3,
lines 81–123. Its fixed original commit is
5afeef3da02a27edf671e3b35f90083fd504ec03, under
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_029/.
The card documents the full S5/P5 and actual resp5 check. Its final
positive z=4 quotient certificate and C3 nearby-reference theorem are
credited as accepted historical work. This round did not rerun that
certificate or newly read all of S5/P5. The earlier unproved angular-
current condition is kept distinct from the final accepted theorem.

C043 scope checked from the existing
control/launch-20261021/C043_POSITIVE_CAPACITY_LIMIT_INTERFACE.md,
especially its source bindings and conditional conclusions, and the
already-preserved phase031(B) S.md plus source-scope paragraph in
this worker's N_STRONG_ANALYTIC_FULL_FIBER_GATE author archive.
Phase031 prefix at the same 5afeef3 commit:
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/phase031/native_phase_031/.
Phase032 prefix:
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/phase032/native_phase_032/.
The exact native c9 statement was also checked for phase031(B).
No new C043 proof/review reread or computation is claimed; those
theorems' accepted scopes are preserved. They do not assert an
all-frequency pointwise conormal lower bound.

## Primary public sources actually used for this bounded screen

1. Pedro Serranho, “A hybrid method for inverse scattering for
sound-soft obstacles in R3,” Inverse Problems and Imaging 1 (2007),
691–712, DOI 10.3934/ipi.2007.1.691. Author manuscript:
https://repositorioaberto.uab.pt/bitstream/10400.2/1935/4/paper3D.pdf .
The already-saved project PDF/text
literature/papers/Serranho_2007_hybrid_3D.pdf/.txt were used.
Actual text reading: setup pp.1–2; pp.8–9 (4.6)–(4.8), Remark 5;
pp.12–13 Theorem 4.2, its proof and following qualification;
bibliography entry [1]. Remark 5 supplies the complete series and
numerical motivation. The theorem assumes the relevant derivative
bound. The date's lack of proof is not evidence of present
impossibility. Bowman–Senior–Uslenghi (1969), p.360, is cited there,
but was not separately read and is not a new black-box premise.

2. NIST DLMF, https://dlmf.nist.gov/10.49 (10.49.1, .3, .5, .6),
https://dlmf.nist.gov/10.50 (10.50.1),
https://dlmf.nist.gov/10.51 (10.51.1–.2).
These fix the spherical function normalization and recurrences.
The finite formula and positive modulus identity are derived in
P.md; denominator nonvanishing is not misused as noncancellation
of the series. A §18.17 search landing was not used.

3. Michael Taylor, “Diffraction Effects in the Scattering of Waves,”
author-hosted corrected TeX version of the 1981 article in
Singularities in Boundary Value Problems, pp.271–316:
https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/diffscat.pdf .
Saved once in downloads/Taylor_diffscat.pdf and extracted once to
downloads/Taylor_diffscat.txt, with source copies in this packet.
Read introduction and stated corrections to (5.14), (5.19);
§2 normal-operator definition; complete §5 pp.17–20, (5.1)–(5.24),
Lemma 5.1, Lemma 5.2 with proof and the derivation of Theorem 5.3;
bibliography identifiers. Its printed symbol-error scope, not an
unread global relative error theorem, is what was used. The full
microlocal foundation in §§1–4 was not re-proved or newly read in
full. The original 1985 Melrose–Taylor paper's publisher abstract
was screened, not its full proof. No native fact is submitted using
either source as an unchecked research premise.

Hewett, arXiv:1404.6370v2, was screened at the current abstract/version
page: two-dimensional leading-order tangent-ray asymptotics. Its
PDF was not used and its theorem was not transferred to the 3D
sphere. Impedance-sphere and rigid-sphere search hits were rejected
at their stated boundary-condition scopes. No result was inferred
from a search snippet.

## Retrieval ledger and limitation

Two Matlas queries sought, respectively, the exact all-frequency
sphere wall nonvanishing statement and a uniform convex-obstacle
conormal Airy/creeping-wave estimate. The service returned results,
not an outage; the hits concerned other scatterers, shape perturbation,
or other operators and did not supply the required statement.

Narrow public searches used combinations of “sound-soft sphere,”
“normal derivative,” “nonvanishing,” “surface field,” and then the
specific Taylor/Hewett references. Irrelevant results were not adopted.
No claim is made that no suitable theorem exists anywhere. This
bounded source screen found no new all-mode nonvanishing ingredient.

No arXiv theorem is silently imported. No structured external_refs
submission is needed because there is no fact_submit in this task.


# END SOURCE_SCOPE.md

---

# BEGIN SELF_AUDIT.md

# Self-audit of the bounded sphere probe

Status: AUTHOR_UNVERIFIED documented failure, not a verifier verdict.

1. Physical normalization. The actual coefficient-one plane and
   outgoing full field were identified before differentiation. The
   sign follows j h'-j' h=i/z^2 and outward material normal.
   h means j+i y, with no real-frequency denominator poles.
2. Entire response. Every angular mode remains in B and C. The
   denominator identity and bound include l=0. The full tail begins
   at N+1 and is uniform at t=±1. A finite head is never called the
   physical field.
3. Independent calculation checks. The top coefficient of (3) is
   ((2l-1)!!)^2. The ratio in (6) is evaluated at l=N+1. The l=0
   normalized term is 1. The z-derivative recurrence has factor
   i+l/z-h_{l-1}/h_l; its constant term has derivative zero.
4. Scope of elementary exclusions. The small-z estimate is an
   internal familiar check, not a cosmetic all-frequency theorem.
   Endpoint dipole dominance failure begins at z>1/sqrt(8).
   Relation (9) is an exact obstruction to a sector proof only;
   its unequal weights are explicitly not physical weights.
5. High-frequency transfer. Taylor's positive boundary trace v
   is subtracted from p; omega=-d. The leading actual normalized
   conormal is i(t-|t|)exp(izt). The error is absolute, does not
   prove a shadow lower bound, and is not a full evaluated sphere
   certificate. Neither unproved Airy nonzero claims nor omitted
   multiple creeping paths are used.
6. Source credit. Accepted 9c shape genericity, e069 physical
   circles, c9 sphere uniqueness, original C139 and relevant
   C029/C043 high-confidence results retain their exact scopes.
   Frozen candidate headings do not override actual acceptance.
   No full-paper reading is inferred from a source card.
7. Quantifiers. A sphere zero at any real t, including a pole,
   makes every direction nontransverse for that z; original k
   is implemented by a=z/k. This does not create equal FF4 data
   for a second obstacle. Pole-only zeros remain finite and the
   weaker X consumer can still apply.
8. Decisive-test accounting. Both conditions in (11) remain
   unpaid; no rectangle is claimed. Endpoint zeros require
   two real equations with the endpoint fixed. No numerical
   plot, root approximation, or finite-head zero is evidence
   of an actual zero in this packet.
9. Operational boundary. Zero fact_submit, zero mathematical
   computations, no bare numerical scripts, no actors, no goal,
   no account/model changes, no private sibling reads, no
   fact-graph/control/source edits and no outward publication.
   File copying, hashes and text comparisons are administrative.
10. Completion. Publish the complete S/P/RESULT/SOURCE_SCOPE/
    SELF_AUDIT as native GM evidence and read it back exactly.
    Record the publication receipt and exact equality separately.
    Write the mandatory natural timestamped worker report, read
    it back, and stop this bounded assignment. No automatic next
    round or gate follows.

The author audit found no unsupported assertion of a solved
physical zero problem because none is made. It does not constitute
mathematical acceptance of the internal partial calculations.


# END SELF_AUDIT.md

