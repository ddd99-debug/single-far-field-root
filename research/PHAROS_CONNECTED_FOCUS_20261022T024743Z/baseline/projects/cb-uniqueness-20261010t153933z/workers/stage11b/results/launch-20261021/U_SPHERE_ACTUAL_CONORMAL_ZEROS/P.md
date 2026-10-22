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

