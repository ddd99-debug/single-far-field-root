# Later glancing: an inside-K source remains on every exterior past rim

AUTHOR_RESEARCH. Same quartic, same escape, same original field and clock.
This is a concrete failed-extension test for the post005 construction,
not a new competitor exclusion, actual same-data counterexample, or review
packet. The exact calculations below do not import a singularity theorem.

## 1. The proposed use of the full initial footprint

Packet005 pays its entire exterior initial patch by splitting first-contact
sources into ambient-good forward sources and a compact remainder with
d=grad P(Y).(a-Y)<0. On the past null rim

    y_h(a)=(1-h)Y+h a,

the latter inequality puts P_M(y_h(a))<0 for small positive h, so those
sources do not obstruct the exterior closed rim. At a later glancing
source d=0 one might try to replace the strict first derivative by the
second derivative, or simply shrink the time step. The following exact
same-path example disproves that replacement even for a source inside K.

The target remains Y=(z,b,i b), b^4=(z^4+z^2-1)/2, in the real orthogonal
coordinates of017. Write its real Wick version as Y_M=(z,b,b). Then

    P_M(x,s,T)=x^2+s^2-T^2+x^4+(s^4-6s^2T^2+T^4)/2-1,
    n=2z+4z^3, m=2b-4b^3, ell=2b+4b^3,
    N=(n,m,i ell), chi=n^2-32b^4.

The exact real null-source circle and negative glancing parameter are

    a=(x,s,0), x=z+2b theta/(1+theta^2),
    s=2b/(1+theta^2),
    theta_- = -(n+sqrt(chi))/(8b^3).                    (F1)

Thus q_Y(a)=0 and N.(a-Y)=0, with no limiting interpretation.

## 2. A strictly inside-K glancing source at z=3/2

Fix z=3/2. All constants are exact:

    b^4=101/32, n=33/2, chi=685/4,
    t=-theta_-=(33+sqrt(685))/(16b^3)>0.                (F2)

The following rational bounds follow by squaring or taking fourth powers
of positive rational endpoints and cross multiplication:

    133/100 < b < 267/200,
    2617/100 < sqrt(685) < 1309/50,
    b^3 < 119/50,
    31/20 < t < 79/50.                                (F3)

For the lower bound on t use
(33+2617/100)/(16(119/50))>31/20. For its upper bound use
(33+1309/50)/(16(133/100)^3)<79/50.

Put r=x-z and e=s-b. Since t>1, monotonicity of
t/(1+t^2), (t^2-1)/(1+t^2), and 1/(1+t^2) gives

    6/5 < -r=2bt/(1+t^2) < 61/50,
    0 < -e=b(t^2-1)/(1+t^2) < 29/50,
    0 < s=2b/(1+t^2) < 4/5,
    7/25 < x < 3/10.                                  (F4)

For example the lower bound on -r is verified at b=133/100,t=79/50;
the upper at b=267/200,t=31/20. Every inequality uses the correct
monotonicity direction. In the real source plane,

    P(a)=x^2+x^4+s^2+s^4/2-1
        < (3/10)^2+(3/10)^4+(4/5)^2+(4/5)^4/2-1
        = -571/10000 <0.                              (F5)

The source is strictly inside the actual reference K, not merely inside
its circumscribed ball. The positive target/source characteristic values
are different objects; only chi(Y)=685/4 was used here.

## 3. Exact exterior-side Taylor certificate

In Wick variables the null direction from Y_M to a is v=(r,e,-b), with
r^2+e^2=b^2. The first derivative of P_M in this direction is zero by
(F1). Direct expansion of the COMPLETE quartic gives

    P_M(Y_M+h v)=H h^2+J h^3+K4 h^4,                  (F6)
    H=6z^2 r^2+12b^3 e,
    J=4z r^3+2b e^3+6b^2 e^2-6b^3 e-2b^4,
    K4=r^4+e^4/2-3b^2 e^2+b^4/2.

The quadratic linear-Laplacian contribution cancels because v is null;
omitting that cancellation or changing the Wick mass/sign would change
the calculation. At (F2)-(F4),

    H > (27/2)(6/5)^2-12(119/50)(29/50)
       =1797/625.

Also b<27/20, b^2<9/5 and b^4<16/5. Therefore

    |J| < 6(61/50)^3+2(27/20)(29/50)^3
          +6(9/5)(29/50)^2+6(119/50)(29/50)+2(16/5)<31,
    |K4| < (61/50)^4+(29/50)^4/2
            +3(9/5)(29/50)^2+(16/5)/2 <6.

In particular the exact positive bound is

    P_M(Y_M+h v) > (5/2)h^2 >0,  0<h<=1/100.         (F7)

These are exterior points, not interior points that can be discarded
from the mixed problem's initial footprint.

For every real source v0 the same null-rim identity used in005 remains

    q_(y_h(a))(v0)=(1-h)q_Y(v0)+h|a-v0|^2.            (F8)

At v0=a it equals ZERO for every h. Consequently this single bad source
stays on the exterior closed past rim for every sufficiently small time
step tau=b h. No choice of a thinner time step repairs this obstruction.
F7 is a local statement about arbitrarily short rim segments; it does not
claim that a particular remote spacelike part of the Wick wall lies in
the causal lens.

## 4. This is an exit contact, not a first-contact counterexample

With a held fixed, the source derivative is

    partial_z q_(Y(z))(a)=-2s(theta_-+b')
                         =s sqrt(chi)/(4b^3)>0.        (F9)

It cannot occur as packet005's FIRST contact. One can also control all
real crossings of an individual fixed source on this same curve, without
any source-density hypothesis. For a=(x,s,h0), the imaginary part of q is
-2b h0. Hence real-z incidence requires h0=0. For s<0 there are no roots;
for s=0, q=(z-x)^2. For s>0 put

    f(z)=(z-x)^2+s^2-2s b(z),
    b''(z)=(2z^4-13z^2-2)/(16b(z)^7).                 (F10)

Since b(z)<z, f(z)>0 for rho<z<=s/2. On the remaining interval
z>max(rho,s/2), f''=2-2s b'' is strictly positive. If b''<=0 this is
immediate. Otherwise z>1 and b^4>=z^4/2, whence

    b'' <= 2^(-5/4) z^(-3),
    s b'' < 2^(-1/4) z^(-2) <1.

Thus f has at most two real roots on z>rho. A double root is its minimum;
two simple roots are respectively entry and exit. In the example (F2),
f(rho)=|rho e1-a|^2>0, (F9)>0, and f is negative just before3/2.
There is exactly one earlier entry root and this glancing root is the exit.

The assertion concerns EACH fixed source. It does not make the contact
set of a smooth two-dimensional actual source wall finite, isolated, or
nondegenerate. In particular it does not justify a finite list of scalar
root crossings for the full source integral.

## 5. Exact consequence for the actual attempted extension

If a later actual source representation still includes this real source
point,005's original exterior-footprint argument has an unpaid contact
on every thin exterior rim. The ambient actual reference trace s_K is not
available there from its physical exterior formula because a is inside K.
Both the continued value trace and normal trace, their lifted source cycle,
and the full Green form must therefore be supplied by some NEW argument.
The original sound-soft zero value cannot be imposed on a moved source.

This is a failure of an attempted proof step, not proof that any actual
same-data D contains a or that its continued field is singular. A smooth
wall could geometrically pass through this point inside K, but no such
wall is asserted to satisfy the scattering data. After its earlier entry
the actual source cycle might already have moved; (F8) does not identify
that moved cycle with the original real wall. Establishing that distinction
is precisely part of the open branch/period problem.

The new all-real-root bound (F10) does not close that problem either.
It controls original real incidences, not singularities of continued
actual source data, exits from a paid source chart, or periods after a loop.
Journal025 already shows that regular ramification and simple divisor
geometry do not keep a source representative in a fixed analytic collar.

First open arrow remains: the actual quartic zero-wall germ after005 ->
a paid later source/branch law with a far two-phase bound. The first
unsatisfied line in THIS attempted iteration is the assertion that all
bad source contacts leave the closed exterior initial patch when its time
step is shortened. EquationsF2-F8 disprove that assertion.

## Reproduction and dependency boundary

SubstituteF1-F2 into the specified quartic and differentiate its polynomial.
The rational comparisons inF3-F7 require only integer arithmetic; F10
follows by twice differentiating b^4. No floating geometry search or
scattering calculation is used. Coordinator027 and028 and author017 were
read completely; their geometric definitions are rederived above.
No external theorem, predecessor acceptance, independent verdict, or
unpaid analytic density is used. No packet006 is frozen.
