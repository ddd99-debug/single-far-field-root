# Complete Q3 source: exact seventh-through-ninth wall dependence

Same Stage11 continuation, 2026-10-14. PHAROS. AUTHOR_UNVERIFIED.
This is part of the whole arbitrary-Q3 source argument, not a physical
wall construction, an equal-data deformation, or a new reference family.
All derivatives below are coefficient extractions in the finite Taylor
algebra of the given complete source. No obstacle is constructed or moved.

## 1. Setting and claims to be checked within the whole manuscript

Use the full original setting and complete three-pass source C(n) in
WHOLE_Q3_DEVELOPING.md. Thus tau=t kappa(t), kappa(0)=kappa0!=0,
delta(0)=-P kappa0/6, P positive odd and coprime to 3, and

    mu=delta/tau+P/(6t), M(t)=integral_0^t mu,
    alpha_n=P(n+1)/6-1/2,
    ell_n=-tau'/(2tau)-(n+1)delta/tau,
    W=t^(-P)exp(6M), R(g)=Res_t[(W/tau)g],
    V0=k^2+(x^2+y^2)/4,
    Vstar=V0-tau^2-tau''/(2tau)+3(tau')^2/(4tau^2).

Let a=f_(1,2), e=f_(2,2). Let Rgeo denote the complete geometric R
of the first-source formula, to distinguish it from the residue
functional R. Put J=(tau partial_t+2delta)^(-1)Rgeo, using the unique
finite Laurent-smooth inverse. Let C9=6 Res_(n=-1) C(n) and
C1=2 Res_(n=-3) C(n). These definitions do not assume that the
polynomial part at infinity is constant.

For any formal seventh-wall coefficient directions q1(t),q2(t), put
H=q1+q2 and D=q1-q2. The complete first variations of the pole
coefficients are

    dot C9=-(3/2)R(Vstar D)-12R(J H),
    dot C1=0.                                      (J1)

The dependence on the seventh-wall coefficients is affine, so (J1)
is the entire coefficient dependence, not the first term of a
small-parameter approximation. Eighth- and ninth-wall dependence is
also affine and changes only the constant term:

    dot C(n)=6R(e q1+a q2)    for directions in f_(1,8),f_(2,8),
    dot C(n)=R(q1-q2)        for directions in f_(1,9),f_(2,9). (J2)

There is a sharper universal full-functional identity. In the Taylor
coefficient algebra define

    D7=(1/2)(partial_[t^(P+2)]f_(1,7)
                             -partial_[t^(P+2)]f_(2,7)),
    D9=(1/2)(partial_[t^P]f_(1,9)
                             -partial_[t^P]f_(2,9)).

All other Taylor coordinates are fixed for these formal derivatives.
Then

    D7 C(n)=(1/kappa0)[P(P+4)/24
                              -9/(8(n+1)(n+7))],
    D9 C(n)=1/kappa0.                              (J3)

Consequently D7 C9=-9/(8kappa0), D7 C1=D9 C1=0,
and D9 C9=0. Every positive-degree polynomial coefficient of C(n)
is unchanged by both directions. This statement retains arbitrary
curvature, variable kappa, every other wall coefficient, both full
inverse states and all mixed terms.

## 2. Complete propagation of seventh-wall terms

The first time f_(i,7) occurs is the wall substitution at relative
degree six. Its contribution to the second full load E2/h_n is
n(f_(1,7)+f_(2,7)). Hence its changes in the two complete inverse
states are

    dot Z1=0,
    dot Z2=-n(n+5)/(n+4) I2 H.                      (J4)

The entire propagated response of (J4), including its cosine, odd and
derivative responses, is B32(n) dot Z2 in the last load. No state is
removed. Because B32 starts at relative degree four and reaches the
source at relative degree eight, its only possible angular inverse
poles are n=-5,-6,-7. The factor in (J4) can additionally give n=-4.
Thus this ENTIRE response is regular at n=-1 and n=-3.

It remains to track the direct seventh-wall occurrences, with the
inverse states held fixed. The only direct term with a parameter pole
at n=-1 is the wall shift on relative degree two. Its particular sine
and harmonic sine coefficients are

    s20=-[ell_n'+ell_n^2-n^2 tau^2+V0]/[4(n+1)],
    s22=Z1.

The first-wall shift minus normalized second-wall shift, divided by n,
is

    s20 D+(n+2)Z1 H/n.                             (J5)

The complete Z1 formula gives Res_(n=-1)Z1=2J. Also
ell_(-1)=-tau'/(2tau), so Res_(n=-1)s20=-Vstar/4.
Taking the parameter residue of (J5) and multiplying by six proves
the first formula of (J1). The direct degree-six harmonic cosine
response has last angular denominator n+7 only. Every other direct
term is polynomial in n. Thus no direct term, nor the propagated
response (J4), has a pole at n=-3, proving the second formula.

Two seventh-wall factors cannot occur together in this source: each
has relative wall shift six, whereas the last available shift is
eight. Their product cannot enter either forced inverse or a later
state at this cutoff. This proves affineness, while retaining all
products with earlier wall coefficients.

## 3. Eighth and ninth coefficients, including the next odd response

The eighth coefficients first appear in the degree-seven harmonic
correction, which is

    -n q1 C_(n+7)+n q2 H_(n+7)

after normalization by h_n and the second-wall sign. Its degree-eight
wall contribution is n(n+7)(e q1+a q2). The direct eighth-coefficient
shift on the full degree-one section contributes
-n(n+1)(e q1+a q2). Their sum divided by n is 6(e q1+a q2).
There is no bulk contribution: the last bulk source uses only
sections through relative degree six. This proves the first part of
(J2) and keeps the complete odd response.

The ninth coefficients occur only in the two leading wall shifts at
relative degree eight. They give n(q1-q2), proving the second part
of (J2). Neither coefficient can enter either intermediate inverse.

## 4. Exact extraction of the two universal Taylor directions

For D7, H=0 and D=t^(P+2). Therefore (J4) is identically zero:
BOTH inverse states stay present with their original values. The
direct degree-six cosine response is -n t^(P+2)/2. Its full last
bulk contribution, divided by n, is

    1/[4(n+7)] * [(partial_t+ell_n)^2
                          +V0-(n+6)^2 tau^2] t^(P+2).         (J6)

The other potentially singular direct term is s20 t^(P+2).
The term involving Z1 in (J5) cancels because H=0. All remaining
direct wall terms have t order at least P+2: their coefficients
contain only smooth a,e and the smooth geometric coefficients.
Their complete residue against W/tau therefore vanishes.

Now ell_n=alpha_n/t+O(1), tau=t kappa(t), and
W/tau=t^(-P-1)(1/kappa0+O(t)). The lowest possible t order in
s20 t^(P+2) and (J6) is exactly P. Smooth corrections have strictly
higher order and do not contribute to the residue. Thus

    D7 C(n)=1/(4kappa0) * [
       -alpha_n(alpha_n-1)/(n+1)
       +(P+2+alpha_n)(P+1+alpha_n)/(n+7)].          (J7)

Put z=n+1. The two products in (J7) are respectively

    P^2 z^2/36-P z/3+3/4,
    P^2(z+6)^2/36+P(z+6)/3+3/4.

Their displayed divided difference gives exactly (J3). There is no
asymptotic approximation in the extracted residue. The identity for
D9 follows from (J2) and R(t^P)=1/kappa0.

## 5. What this says about the proposed residue correlation

The complete source has a nonzero universal direction changing C9
while fixing C1, and another direction changing only its constant
coefficient. The determinant of their action on (constant,C9) is
9/(8kappa0^2), up to ordering of the two coordinates; it is nonzero.
This is a coefficient-rank statement about the formal source, not
realization of arbitrary jets by an original equal-data pair.

In particular, wherever the fixed lower-order source has C1!=0,
neither a same-sign constraint on C9,C1 nor a bound on -C1/C9 follows
as an identity of unrestricted local Taylor data. Such a relation
would require an additional restriction on the ACTUAL data coming
from higher rows, global geometry, or the original physical field.
This identifies a concrete missing mechanism; it does not disprove
that such a physical restriction exists.

If the still-developing cancellation of the growing polynomial part
is completed, Main19's necessary two-origin ratio remains correct.
Equations (J1)--(J3) show precisely which independent local coefficient
directions it must control. They do not, by themselves, exclude two
actual origins or prove general CB uniqueness. No native submission
has been made or authorized for this continuing manuscript.
