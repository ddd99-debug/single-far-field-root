# Complete output channels and a sign-free endpoint contrast

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
Complete bounded research candidate. No native check was started here.

This note gives an exact reduction of the actual N to six completed
products, or four mixed products for its even part, modulo an error of
growth order at most 1/3. It proves a sign-free sufficient-and-necessary
criterion within an explicitly stated paired-endpoint representation.
It also constructs a load-level countermodel retaining the actual output
operator, radiation carrier and any finite set of actual load coefficients,
yet having a polynomial completed defect. That countermodel deliberately
does not satisfy the fixed physical first-order load law. It identifies
what that load law must still supply; it is not an obstacle counterexample.

## 1. Exact actual data and function classes

Use k=1, d=e_z, and the first two positive zeros a<b of j_1. Put
xi=a/b, beta=b^2/a, h_l=j_l+i y_l, tau_l=h_l(b)/h_l(a), and
kappa_R=j_1'(R), R=a,b. Both kappas are nonzero real numbers.
For F entire set F#(t)=conj(F(conj(t))) and

    Im_# F=(F-F#)/(2i),  Re_# F=(F+F#)/2,
    Ev F=(F(t)+F(-t))/2.

These are operations on entire functions; Im_# at a nonreal argument
is not the numerical imaginary part at that argument.

Write f=sum_(l>=1) f_l P_l' and let Pi remove its l=1 term, a
constant. Define the actual and real-comparison output operators

    T f=sum Re(tau_l) f_l P_l',
    V f=sum nu_l f_l P_l',

where nu_l=y_l(b)/y_l(a) at all sufficiently large indices and the
finitely many lower values are those in the fixed M35 convention.
Both operators have real coefficients and commute with #, t -> -t,
Ev and Pi. They act on a completed function's output coefficients.

For s>0 denote by E_s the entire functions obeying

    |F(t)|<=C exp(A(1+|t|)^(1/s))                    (1.1)

for some finite constants C,A. Only s=1,3,5 below is needed.
The sequence class A_s is |f_l|<=C A^l/(l!)^s.

The complete M33/M35 data give actual K_R,L_R,P_R and standing
comparisons K_R^0,L_R^0,P_R^0, all in E_1, with

    E_R=K_R-K_R^0,
    F_R=L_R-L_R^0,
    D_R=P_R-P_R^0                                  (1.2)

in E_3. Their respective displayed angular coefficients are A_3.
All physical G_R, C_R and J_R terms are already part of these exact
P_R and L_R. No one of them is deleted in the following definitions.
The standing functions obey

    (K_R^0)#(t)=K_R^0(-t),
    (L_R^0)#(t)=L_R^0(-t),
    (P_R^0)#(t)=P_R^0(-t).                          (1.3)

The actual load and completed defect are exactly

    q_R=-[K_R P_R+(1-t^2)K_R# L_R
                   -K_R# P_R#-(1-t^2)K_R L_R#]/(2i kappa_R),
    N=Pi(T q_a-q_b).                               (1.4)

The actual q_R belong to E_1, have real derivative-Legendre
coefficients, and (T-V)q_a belongs to E_5. The last fact follows
coefficientwise from Re tau_l-nu_l in A_4 and q_(a,l) in A_1.
These are mathematical consequences of the complete frozen proofs,
not consequences inferred from a verifier verdict.

## 2. Closure needed to discard only genuinely small terms

For integer s>=1, membership in E_s is equivalent to an A_s bound
on the derivative-Legendre coefficients, with changed constants.
Here is the direction needed for products. Cauchy's estimate at a
radius proportional to n^s gives ordinary Taylor coefficients bounded
by C A^n/(n!)^s; the elementary bounds for log(n!) suffice, and
fixed polynomial factors are absorbed into A^n. The Taylor tail
starting at degree l-1 has the same factorial bound on [-1,1].
Projection onto P_l' with weight 1-t^2 annihilates lower polynomials.
The supremum of P_l' and its weighted squared norm
2l(l+1)/(2l+1) cost only polynomial factors. Thus the output
coefficients have an A_s bound. Conversely the finite Legendre
coefficient formula or recurrence bounds the absolute coefficient
sum by a fixed geometric factor times a polynomial, giving (1.1)
from A_s by sum x^l/(l!)^s<=exp(s x^(1/s)).

In particular a finite product of two E_3 functions is E_3. This
is an ordinary product bound exp(A r^(1/3))exp(B r^(1/3)), not a
claim that angular multiplication is coefficientwise or produces A_6.
Polynomial multiplication, #, reflection, Ev and Pi preserve E_3.
The geometrically bounded multipliers nu_l and Re tau_l preserve
A_s, hence V and T preserve E_s. The same reasoning shows E_5
is contained in E_3, which is contained in E_2.

This justifies discarding an E_3 times E_3 product for the E_2
necessary outgoing-growth test. It does not justify discarding an
E_1 times E_3 product. Those products are retained below.

## 3. Exact six-channel actual reduction

Define the exact linear difference

    H_R=P_R-(1-t^2)L_R#,
    H_R^0=P_R^0-(1-t^2)(L_R^0)#,
    h_R=H_R-H_R^0=D_R-(1-t^2)F_R#.                 (3.1)

Then h_R is E_3, H_R^0 is E_1, and a direct identity gives

    q_R=-Im_#(K_R H_R)/kappa_R.                    (3.2)

Indeed K H-K# H# equals exactly the four numerator terms of
(1.4), including their signs. This operation retains the physical
plane residual inside P. In particular it uses L#, not L, in H.

At each radius set

    X_R^0=K_R^0 H_R^0,
    X_R^1=E_R H_R^0,
    X_R^2=K_R^0 h_R,
    X_R^3=E_R h_R.                                 (3.3)

These four products sum exactly to K_R H_R. Define

    Z_6=V(X_a^0+X_a^1+X_a^2)/kappa_a
                          -(X_b^0+X_b^1+X_b^2)/kappa_b,
    Z_3=V X_a^3/kappa_a-X_b^3/kappa_b,
    R_N=-Im_# Pi Z_3+Pi(T-V)q_a.                   (3.4)

**Theorem 3.1.** For the actual first-order field,

    N=-Im_# Pi Z_6+R_N,  R_N in E_3.               (3.5)

Consequently N belongs to E_2 if and only if Im_# Pi Z_6 does.
Every potentially larger contribution in this exact reduction is
one of the six completed products in Z_6, followed by the output
V and the final # projection. No endpoint type has been assigned
to a product merely from the forward type of one of its factors.

**Proof.** By Section 2, X_R^3 is E_3 and therefore Z_3 is E_3.
The other term of R_N is E_5 by (1.4). Thus R_N is E_3.
Use (3.2), K H=sum X^j, and commutation of the real output
operators with Im_# and Pi to expand Pi(V q_a-q_b); then add
Pi(T-V)q_a. This gives (3.5) exactly. Since E_3 is contained in
E_2 and E_2 is closed under subtraction, the equivalence follows.
QED.

The complete actual even part has a smaller exact reduction. By
(1.3), (H_R^0)#(t)=H_R^0(-t). Hence (X_R^0)#(t)=X_R^0(-t).
The real parity-preserving V has the same property on V X_a^0.
Their Im_# contributions are therefore odd. Set

    Z_4=V(E_a H_a^0+K_a^0 h_a)/kappa_a
                             -(E_b H_b^0+K_b^0 h_b)/kappa_b.

**Corollary 3.2.** Exactly,

    Ev N=-Im_# Ev Pi Z_4+Ev R_N.                    (3.6)

Thus the E_2 test on the actual even part reduces to four mixed
completed products. No pure standing term can be used to infer
its sign. The small pure-radiation product is still retained in
R_N with its explicit formula, not set to zero.

The v3 sign countertest concerns this even part: degrees 77 and
79 give even P_l', and their phase-normalized coefficients have
opposite signs. That does not contradict (3.6); no sign of its
four mixed terms was assumed. It rules out imposing one common
sign on them simply to turn (3.6) into a lower bound.

## 4. Exact output kernels for all six channels

The complete M37 kernel is

    E_nu(w,t)=sum_(n>=0) nu_(n+1) w^n/[2^n(3/2)_n]
                      0F1(n+5/2;w^2/4) P_(n+1)'(t).

It is entire jointly in w,t. For any complete product X in (3.3),
form its ordinary Taylor coefficients x_m and its Borel transform
B_X(w)=sum m!x_m/w^(m+1). On a common sufficiently large circle,

    V X(t)=(2 pi i)^-1 integral B_X(w)E_nu(w,t)dw.   (4.1)

In particular the three inner and three outer potentially large
channels have the single exact expression

    Z_6(t)=(2 pi i)^-1 integral {
       [B_(X_a^0)+B_(X_a^1)+B_(X_a^2)]E_nu(w,t)/kappa_a
       -[B_(X_b^0)+B_(X_b^1)+B_(X_b^2)]exp(wt)/kappa_b }dw. (4.2)

The circle is outside the convergence radii of all six transforms,
which exist because all six products are E_1. Formula (4.2) is
an exact checkable list of the complete channels before phase
projection; (3.5) supplies that last projection. It contains no
factorization of V(fg), no contour displacement across an unproved
cut, and no truncation of a factorially small coefficient remainder.

It is not yet a classification of their Borel endpoint singularities.
The known positive-ray asymptotics of K^0 alone do not prove that
any of the six B_X in (4.2) has an isolated finite endpoint germ
with a specified coefficient. The obstruction in Section 7 below
shows why a nonzero transferred carrier by itself cannot fill this
missing inference.

## 5. A sign-free analytic lemma

**Lemma 5.1.** If F is a nonzero entire function satisfying
|F(t)|<=C exp(A(1+|t|)^sigma) with 0<=sigma<1/2, then on every
fixed ray

    limsup_(r->infinity) r^-1 log|F(r exp(i theta))|=0. (5.1)

In particular no eventual sign or fixed phase is needed to exclude
exponential decay on a ray.

**Proof.** The upper bound in (5.1) is immediate. If its limsup
were negative, F would tend to zero and be bounded along that ray.
Rotate it to the negative real axis. Choose sigma<s<1/2 and use
the branch of z^s with argument in (-pi,pi). On this slit plane,
Re z^s>=cos(pi s)|z|^s>0. If |F|<=M on the slit, apply the
maximum principle to F(z)exp(-epsilon z^s) on a large disk cut
along the slit and with a small concentric disk removed. Its
outer boundary tends uniformly to zero as the large radius tends
to infinity, since s>sigma. The two slit boundaries are bounded
by M. The small-circle bound tends to |F(0)|<=M. Hence
|F(z)exp(-epsilon z^s)|<=M throughout the slit plane. Let
epsilon decrease to zero. F is bounded on the plane and therefore
constant by Cauchy's estimate for its derivative. Its decay along
the ray makes that constant zero, a contradiction. QED.

Only the elementary maximum principle and Cauchy estimate were
used; no sector theorem with unstated order restrictions is needed.
In particular the strict threshold sigma<1/2 matters.

**Theorem 5.2 (paired-endpoint contrast).** Suppose for some b>0
an entire complex function Z has an exact representation

    Z(t)=exp(-ibt)F(t)+exp(+ibt)G(t)+Z_0(t),         (5.2)

where F,G obey a common bound of order sigma<1/2 and Z_0 is E_2.
Let r be E_2 with r#=r and define the completed real-entire function

    M(t)=-Im_# Pi Z(t)+r(t).

Put A=F-G#. Then:

    A=0 identically  => M is E_2;
    A not identically 0 =>
       limsup_(T->infinity) T^-1 log|M(iT)|=b.       (5.3)

Therefore within the exact hypotheses (5.2), M is E_2 if and
only if the endpoint contrast F-G# vanishes identically. One
certified nonzero Taylor coefficient of that contrast is enough
for the second conclusion; no uniform sign pattern is required.

**Proof.** Since # exchanges the two carriers, the large part of
Z-Z# is exactly

    exp(-ibt)A(t)-exp(+ibt)A#(t).                   (5.4)

If A=0 it vanishes. If A is nonzero, Lemma 5.1 gives arbitrarily
large T with |A(iT)|>=exp(-epsilon T), for every epsilon>0.
On that sequence the first term in (5.4) has magnitude at least
exp((b-epsilon)T). The second is at most exp(-bT+O(T^sigma));
the Z_0, r and removed-constant terms are exp(O(sqrt(T))). For
epsilon<b/2, these cannot cancel the first term when T is large.
The triangle inequality therefore gives limsup at least b-epsilon.
The global upper bounds give limsup at most b. Let epsilon decrease
to zero. This proves (5.3) and the equivalence. QED.

For the positive conclusion when A is nonzero, Z_0 need only satisfy
|Z_0(iT)|+|Z_0(-iT)|<=C exp((b-delta)T) for some delta>0.
Choose epsilon<delta/2 in the same proof. If A vanishes in this
weaker setting, only the remaining smaller exponential type is
deduced, not membership in E_2. Thus smaller positive endpoints
can be retained when testing an isolated largest pair.

The even part has the exact contrast

    A_ev(t)=[A(t)-A#(-t)]/2.                       (5.5)

Indeed Ev Z has coefficients [F(t)+G(-t)]/2 and
[G(t)+F(-t)]/2 at the two endpoints. Applying the theorem to
Ev Z proves the same alternatives with A_ev in place of A.
In the E_2-remainder setting, Ev M is E_2 if and only if A_ev=0.
For A(t)=sum a_n t^n, a nonzero even contrast is certified by
a_n-(-1)^n conj(a_n)!=0 at any one index. No assertion that all
such coefficients have a common sign occurs here.

For example, if an exact largest-endpoint decomposition is obtained
for each completed channel V X_a^j and X_b^j, j=0,1,2, with
endpoint factors F_(R,j),G_(R,j), the obligatory combined contrast
is

    A=sum_(j=0)^2 [F_(a,j)-G_(a,j)#]/kappa_a
                     -[F_(b,j)-G_(b,j)#]/kappa_b.  (5.6)

The inner factors in (5.6) belong to the already transferred products;
they are not products of separately transferred factors. For the
actual even part, j=0 drops and (5.5) must still be applied to the
remaining four-channel sum. Equations (5.5),(5.6) give exact
bookkeeping for a proposed common endpoint, without asserting
that the required actual endpoint decompositions have been proved.

This theorem directly concerns the final phase-completed function,
not merely R_rad or one field factor. Its contrast condition is
essential: taking G=F# makes the two large carrier contributions
#-real and removes them exactly from Im_#, even if F is nonzero
and has an essential Borel singularity. For the actual N, (3.5)
would allow applying this theorem to Z_6, but representation (5.2)
and the nonzero actual contrast have not been established.

## 6. A complete two-radius load countermodel with any finite data

The following negative test retains the actual output multiplier and
the actual small radiation function, not an unrelated local operator.
It is stated precisely at the level of entire loads, where it is true.

Let R=R_rad have the actual M35 coefficient asymptotic

    R(t)=i gamma sum_(l>=2)(-i)^l b^(3l)(1+epsilon_l)P_l''(t)
                     /[(2l-3)!!(2l-1)!!(2l+1)!!],
    gamma>0, epsilon_l=O(1/l).

Set F(t)=exp(-i beta t)R(t) and q_*(t)=Re_# F(t). Fix an integer
J>=2 and arbitrary real numbers A_l,B_l, 1<=l<=J. Let q_*,l
denote its derivative-Legendre coefficients, and define exactly

    A_poly=sum_(l=1)^J(A_l-q_*,l)P_l',
    q_a^*=q_*+A_poly,
    P=sum_(l=1)^J[Re(tau_l)A_l-B_l]P_l',
    q_b^*=T q_a^*-P.                               (6.1)

**Theorem 6.1.** These two loads are real-entire and of exponential
type. They have exactly the prescribed first J coefficients A_l,B_l,
and their actual completed-output defect is the polynomial

    Pi(T q_a^*-q_b^*)=Pi P.                        (6.2)

Nevertheless each load has a nonzero large forward carrier:

    log|q_a^*(iT)|
       =beta T+(3b/4^(1/3))T^(1/3)+o(T^(1/3)),
    log|q_b^*(iT)|
       =bT+(3b/4^(1/3))xi^(1/3)T^(1/3)+o(T^(1/3)). (6.3)

In particular the completed defect can satisfy the E_2 test while
both completed radius loads retain the same large carriers and the
actual nonzero radiation function used by M37.

If also B_1=tau_1 A_1, these loads admit a smooth outgoing isolated
m=1 second-order field meeting the two required imaginary traces;
thus the countertest can satisfy the entire central range condition,
not merely its necessary E_2 growth test.

**Proof of the algebraic assertions.** The scalar operators T, Pi
and Re_# have real coefficients and preserve the appropriate entire
spaces. Thus all coefficients in (6.1) are real. Projection onto
the first J degrees and direct substitution prove the interpolation
and (6.2). Nothing requires moving T through the product defining F.

**Proof of (6.3).** M35 proves
log|R(iT)|=(3b/4^(1/3))T^(1/3)+o(T^(1/3)) and R in E_3.
Consequently F#(iT)=exp(-beta T)R#(iT) is exponentially smaller
than F(iT). The finite polynomial does not affect the first formula.

For clarity the transfer of Re_# F must be checked, rather than
inferred from the numerical real part of the transferred value.
The full proof of M37 constructs positive numbers c_n and complex
d_n with d_n/c_n ->1 such that

    F(t)=-i sum (-i)^n d_n t^n,
    C(s):=sum c_n s^n=exp(beta s)A(s),
    A(s)=sum a_n s^n, a_n>0,
    (n+1)c_(n+1)<=K c_n, A in E_3.

The exact alternating Gegenbauer projection, with its entire tail
bounded, gives

    F_n^G=-i(-i)^n L_n^-1 c_n(1+o(1)),
    L_n=2^n(3/2)_n/n!.

These statements follow from the explicit Taylor coefficient formula
and a_(n+1)<=b^3a_n/[4(n+1)^3]; they are proved in the complete
M37 text and are used as mathematical lemmas here. Taking Re_#
keeps the real spectral coefficients: the odd n have leading
coefficient -i(-i)^n L_n^-1 c_n, while the even n contribute only
o(L_n^-1 c_n). At iT the retained odd n all have phase -i.
Their positive sum is asymptotically one half of C(xi T), since

    sum_(n odd)c_n s^n=[C(s)-C(-s)]/2,
    |C(-s)|<=exp(-beta s+O(s^(1/3)))=o(C(s)).

The angular correction at iT lies between 1 and exp(n/(4T^2));
C'<=K C bounds its effect on the whole positive sum by 1+O(1/T).
The o(1) spectral errors have total magnitude o(C(xi T)) after
discarding a fixed finite set, exactly as in M37. Therefore

    (V q_*)(iT) ~ -i xi^2 C(xi T)/2.

The same holds for T: (T-V)q_* is E_5 by its A_4 multiplier
and the A_1 coefficients of q_*. The finite polynomials in (6.1)
are negligible. The positive-series comparison in M37 gives
R(is)/[-i A(s)] ->1, so A(s) has the M35 order-1/3 logarithmic
growth. Since beta xi=b, the second formula of (6.3) follows.

For the optional central-range assertion, let p_l be the coefficient
of P in (6.1). At l>=2 put

    C_l^*=p_l/Im(tau_l),
    c_l^*=C_l^*-i q_(a,l)^*.

The first part has finite support, and q_(a,l)^* decreases factorially;
therefore c_l^* is rapidly decreasing. At l=1 choose any real part
and imaginary part -A_1. Since tau_1 is real, B_1=tau_1 A_1 is
exactly the remaining trace compatibility. The outgoing series

    Z(r,theta,phi)=sum_(l>=1)c_l^* h_l(r)/h_l(a)
                    exp(i phi)sqrt(1-t^2)P_l'(t)

has a smooth inner trace and the usual outgoing smooth extension for
r>=a, as established in the full M34 range proof. Directly,
Im c_l^*=-q_(a,l)^* and
Im(tau_l c_l^*)=p_l-Re(tau_l)q_(a,l)^*=-q_(b,l)^*.
Thus it has the two prescribed central imaginary traces. This
is only the isolated m=1 range statement and asserts no other
azimuthal or nonlinear physical condition. QED.

Take J=84 and choose A_l,B_l to be the exact first 84 coefficients
of the actual physical q_a,q_b. This is an explicit construction:
those numbers are the finite weighted integrals of the exact M33
fields. The model then agrees with all those exact values and hence
with every v3 enclosure there, including the m_79 sign and the large
finite forced coefficients. Its later defect coefficients are zero.
The actual l=1 Green compatibility gives B_1=tau_1 A_1, so this
choice also satisfies the optional full isolated-central-range assertion.
Thus even all these finite observations plus the actual output
operator and nonzero transferred radiation carrier do not, by
themselves, establish actual nonrange.

The exact condition deliberately missing from (6.1) is

    q_R^* = Q(K_R,L_R,P_R)

for the fixed, already determined physical first-order fields and
their coefficient-one plane residual G_R. In particular q_b^* was
chosen by output completion, rather than computed from that fixed
P_b. This countermodel is not claimed to meet the physical Helmholtz,
Dirichlet or two-sphere first-order identities for those fields.
It is not a nonunique obstacle pair. It isolates the extra physical
information that must rule out the cancellation, rather than adding
a sign or endpoint hypothesis to the original Goal.

## 7. What closed and the first remaining obstruction

The actual reduction (3.5) and its even version (3.6) are unconditional
consequences of the complete M33/M35 formulas. They improve the list
of potentially large actual channels without assuming that a mixed
term is small. Formula (4.2) is an exact output-kernel representation
for the completed channels. Theorem 5.2 is a sign-free endpoint
criterion for the final phase projection. Theorem 6.1 is a precise
countertest to inferring nonrange from large completed loads, finite
coefficient enclosures, and the M37 single-carrier theorem alone.

The actual first missing step is still identifiable: obtain a valid
isolated-endpoint representation of the actual Z_6 (or its even
four-channel part) and prove its completed contrast F-G# is nonzero.
A forward asymptotic for K^0 does not supply the reflected factor
in E H^0 or K^0 h. A nonzero R_rad does not decide the sum of those
channels at both radii. Nor does it decide the # projection even if
that sum has a nonzero complex carrier. These are separate possible
cancellations, explicitly exhibited by (5.4) and (6.1).

The failed exploratory inference retained here was: a nonzero actual
order-1/3 radiation endpoint, transported with a large carrier by M37,
must survive the completed N. Equations (5.4) and (6.1) refute that
inference at its stated information level. No positive coefficient
ansatz is adopted after the actual m_77/m_79 reversal.

No new numerical probe was run. The latest v3 full-tail proof and
the selected interval records were read; their computations were not
rerun and no interval center was substituted for an exact physical
coefficient in a purported proof. No native, Git, Goal, B or frozen
file action occurred. The original fixed-plane physical Goal remains
unresolved by these bounded statements.
