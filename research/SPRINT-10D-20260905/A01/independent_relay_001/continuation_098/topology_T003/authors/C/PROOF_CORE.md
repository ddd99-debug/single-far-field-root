# Complete author proof: the K40 equatorial-ray obstruction

This is a computer-assisted mathematical proof at author level. The
integer certificate actually returned complete=true. It is not a floating
scattering residual. No nonauthor or verifier acceptance is claimed.

Hypotheses are exactly STATEMENT.md. Throughout t=kr, K=40. Dependence on
k is restored by t=kr; the plane incidence is never rescaled in amplitude.

## Definitions and elementary identities

Use the real solutions j_l,y_l of

    (t^2 f')'=[l(l+1)-t^2]f,                       (1)

normalized by j0=sin(t)/t, y0=-cos(t)/t,
j1=sin(t)/t^2-cos(t)/t and y1=-cos(t)/t^2-sin(t)/t.
For either solution,

    f_(l+1)=(2l+1)f_l/t-f_(l-1),
    f_l'=l f_l/t-f_(l+1),
    j_l y_l'-j_l' y_l=1/t^2.                       (2)

The identities follow from the displayed elementary starting functions
and induction in the recurrence (or differentiation of the finite
Hankel formula below). These are real functions for positive real t.
The Wronskian in(2) ensures j_l,y_l are never simultaneously zero;
thus h_l^(1)(t) has no positive-real zero.

## Lemma 1: the complete actual series is legitimate on punctured space

The exact elementary series and finite formula are

    j_l(z)=z^l sum_(m>=0)(-z^2/2)^m/[m!(2l+2m+1)!!],
    h_l^(1)(z)=(-i)^(l+1)exp(iz)/z
          sum_(m=0)^l (l+m)!/[m!(l-m)!] [i/(2z)]^m.       (3)

They can be obtained from the l=0 functions by(2). In particular,

    |j_l(z)| <= z^l/(2l+1)!! exp[z^2/(2(2l+3))],
    |h_l^(1)(z)| <= (2l-1)!! z^(-l-1) exp(z)             (4)

for real z>0. The first bound compares each double-factorial ratio with
(2l+3)^m. For the second, reverse the finite sum relative to m=l;
the absolute j-th reversed coefficient ratio is

    (2z)^j/j! product_(s=0)^(j-1)(l-s)/(2l-s) <= z^j/j!.

The same reversed sum, divided by -i(2l-1)!! z^(-l-1), tends to1 for
fixed z: its normalized expression is exp(iz) times a finite sum whose
j-th term tends to(-iz)^j/j!, and is dominated by z^j/j!. Thus at z=K
the denominator |h_l^(1)(K)| is at least one half of
(2l-1)!! K^(-l-1) for all sufficiently large l. The finitely many
remaining denominators are nonzero by(2).

Consequently the l-th scattered term, including the factor2l+1 and
using |P_l(mu)|<=1 for real |mu|<=1, is bounded on a<=t<=b by a fixed
constant times

    (2l+1) K^(2l+1)/[(2l+1)!! a^(l+1)].                  (5)

The root test makes this summable for every a>0,b<infinity. The incident
series has the same compact convergence directly from(4). The series
is therefore locally uniformly convergent on punctured space. Its
summands solve Helmholtz, so its sum is a distributional solution there;
interior elliptic estimates give convergence of every derivative on
smaller compact sets, and analytic regularity gives a real-analytic
solution. This proves the needed interchange with equatorial evaluation.

The complete plane-wave expansion is
exp(it mu)=sum_l(2l+1)i^l j_l(t)P_l(mu). At t=K each radial bracket in
the stated U is zero. Outside the sphere the remainder is outgoing.
For an explicit uniform check, choose T>K. In the finite formula(3),
the absolute polynomial in1/t for t>=T is bounded termwise by its value
at1/T. After multiplication by the rapidly decreasing j_l(K)/h_l(K),
the resulting majorant and its differentiated version are summable by
(5). Thus the complete scattered series has the uniform outgoing
asymptotics and Sommerfeld derivative, not merely outgoing summands.
Exterior Dirichlet uniqueness therefore identifies U with the actual
total field there. The argument above, not any physical extension into
solid, constructs its continuation for all t>0.

Formula provenance: these full special-function identities also appear
in the frozen C097 A round2 PROOF sections3,5,7 and
CENTERED_SPHERE_SEED_TEST. That exact proof was read; no verdict is used.
Their original public formula identifiers are DLMF10.49.6,10.53.1 and
10.60.7 (paper_id=DLMF-Ch10; no arXiv id). The needed identities and
inequalities are reproduced and derived here.

## Lemma 2: positivity of the entire omitted even tail

Define

    w_l(t)=j_l(t)y_l(K)-j_l(K)y_l(t),
    c_n=binomial(2n,n)/4^n,
    a_(2n)=(4n+1)c_n j_(2n)(K)/[j_(2n)(K)^2+y_(2n)(K)^2].

Algebra gives the original radial bracket i w_l(t)/h_l^(1)(K).
Since odd P_l(0)=0 and i^(2n)P_(2n)(0)=c_n>0, the EXACT full field obeys

    Im U(t,0)=sum_(n>=0) a_(2n)w_(2n)(t).               (6)

This uses Im[i/h_l(K)]=j_l(K)/|h_l(K)|^2 and Lemma1.

For l>=40, l(l+1)>1600. The regular j_l starts positive near0 by(3).
A first zero b<=K would, upon multiplying(1) by j_l and integrating
from0 to b, give

    integral_0^b [t^2(j_l')^2+(l(l+1)-t^2)j_l^2]dt=0,

which is impossible. The boundary term at0 tends to0 since
j_l(t)~t^l/(2l+1)!!. Thus j_l(K)>0. Also
w_l(K)=0 and w_l'(K)=-1/K^2, so w_l is positive just inside K.
If it had any other zero in(0,K), the same integration between that
zero and K would be impossible. Hence w_l(t)>0 on(0,K).

Every even term l>=40 in(6) is therefore positive throughout(0,40).
In particular the finite sum

    S38(t)=sum_(l=0,2,...,38) a_l w_l(t)                  (7)

is a strict lower bound for the full imaginary field. This is an
inequality for the COMPLETE series. No assertion that a finite number
of modes equals the field is made, and no uncertain tail is discarded.

## Lemma 3: a uniform central-endpoint argument on0<t<=2

The exact integer computation below encloses j_l(K)w_l(2) in a strictly
positive interval for all20 even l<=38. In particular j_l(K) is nonzero.

For these orders j_l(t)>0 on(0,2]: at l=0, the alternating sine series
gives sin(t)>=t-t^3/6>0; for even l>=2, the preceding energy argument
applies because l(l+1)>4. By(2), y_l/j_l is strictly increasing there.
The identity

    j_l(K)w_l(t)=j_l(K)^2 j_l(t)
                  [y_l(K)/j_l(K)-y_l(t)/j_l(t)]          (8)

shows that positivity at t=2 implies positivity for every0<t<=2.
Since each denominator and c_n in(6) is positive, S38(t)>0 on that
ENTIRE interval. This handles arbitrary approach to0 analytically;
it does not extrapolate a finite grid or assume finite-order singularity.

## Lemma 4: a uniform outer-endpoint argument on399/10<=t<40

Put delta=40-t and v_l(delta)=t w_l(t). By(1),(2),

    v_l(0)=0,  v_l'(0)=1/40,
    v_l''+[1-l(l+1)/(40-delta)^2]v_l=0.                 (9)

For all l<=38 and0<=delta<=1/10, the coefficient Q_l in square brackets
is between0 and1, since38*39=1482<(399/10)^2. Before any first positive
zero of v_l, concavity yields v_l(delta)<=delta/40. Its integral equation
then gives

    v_l(delta)>=delta/40-(1/40)integral_0^delta(delta-s)s ds
               =delta/40-delta^3/240>0.

This excludes such a first zero up to1/10 and establishes throughout
that interval

    (599/600)delta/40 <= v_l(delta) <= delta/40.          (10)

Let Apos=sum_(a_l>0)a_l and Aneg=sum_(a_l<0)a_l over even l<=38.
The exact coefficient enclosures determine every sign and certify

    (599/600)Apos+Aneg >301.                             (11)

Multiplying(10) with the appropriate inequality for each coefficient sign
gives

    S38(t)>=delta/(40t)[(599/600)Apos+Aneg]>0.            (12)

This includes every positive delta<=1/10. The original wall delta=0
has not been counted as an interior point or divided by without a bound.

## Lemma 5: rigorous variation of the finite sum between rational points

For a compact cell [a,b] in[2,399/10], let m be its rational midpoint,
h its halfwidth, and choose a rational C>=1+39/a. Now use v_l(t)=t w_l(t)
as a function of t, not delta. Then

    v_l''=[l(l+1)/t^2-1]v_l.

For0<=l<=38, the vector Z_l=(v_l,v_l'/C) satisfies a first-order system
whose matrix has infinity norm at most C: its first row norm is C,
and its second is |l(l+1)/t^2-1|/C<=C. Indeed
|l(l+1)/t^2-1|<=1+1482/a^2<(1+39/a)^2<=C^2.
The integral inequality for this system, iterated into the exponential
series, gives

    |v_l(t)-v_l(m)| <= M_l(exp(C h)-1),
    M_l=max(|v_l(m)|,|v_l'(m)|/C).                       (13)

The same bound holds on both sides of m by reversing the independent
variable. Whenever0<=x=C h<1, the exponential power series yields
exp(x)-1<=x/(1-x). It follows for V(t)=t S38(t) that

    V(t)>=V(m)-sum_l |a_l| M_l x/(1-x).                 (14)

Every quantity on the right can be outward enclosed using rational
arithmetic. The derivative used in that evaluation is the exact identity

    v_l'(m)=(l+1)w_l(m)
         -m[j_(l+1)(m)y_l(K)-j_l(K)y_(l+1)(m)].         (15)

Only the finite lower sum is evaluated. The original infinite field is
still controlled by Lemma2.

## Lemma 6: actual finite exact computation and reproducibility

`equator-certificate-v2.mjs`, reproduced below, implements(14). It uses
BigInt integers and outward endpoints at scale S=10^100. All multiplication
and division round outwards. No floating-point operation decides a sign,
interval endpoint, stopping condition, or proof inequality. Small integer
loop indices represent exactly the displayed finite recurrences.

At a rational argument m in[0,40], sine is enclosed by its Taylor
polynomial through degree361 and cosine through degree360, with a common
remainder bound40^362/362!. These are both Taylor polynomials through
degree361 because the degree361 cosine coefficient is zero. Lagrange's
remainder is bounded as stated since derivatives of sine and cosine have
absolute value at most1 on the real line. Rounded polynomial evaluation
is by interval operations; the exact positive remainder bound is computed
with integers. A non-point trig interval is additionally widened by its
radius, using |sin'|,|cos'|<=1.

The actual v2 run began2026-10-02T12:29:24.108Z and ended
2026-10-02T12:29:24.554Z, with process exit0. It examined527 cells,
accepted264, reached maximum depth11, and returned complete=true with
an empty failures array. It certified all20 products in Lemma3 and
the bracket in(11). Each accepted cell has a strictly positive rational
lower bound from(14), and their union is[2,399/10]. Thus S38>0 on this
entire middle interval.

`check-certificate.mjs` separately checks adjacency and full coverage,
the20 endpoint inequalities, all coefficient signs, the stored enclosure
arithmetic, chosen constants and rational midpoint radii. It returned
PASS. This is an integrity check, not a nonauthor review. Reproduction:

    node results/c018_topology/T003/authors/C/equator-certificate-v2.mjs
    node results/c018_topology/T003/authors/C/check-certificate.mjs

The JSON certificate has all264 exact cell endpoints, midpoint enclosures,
growth constants, variation errors and positive lower endpoints, rather
than just a success label. The executable below regenerates it. Any
budget or depth failure makes complete=false and cannot support this proof.

The earlier v1 natural-interval implementation did hit its cell budget;
its complete raw output and source remain preserved. It is not a premise
of this result. The numerical scouts also remain explicitly nonrigorous.

## Executable finite certificate

The following is the exact successful v2 source. Its disk bytes are bound
by BINDING.json along with the returned certificate and complete proof.
