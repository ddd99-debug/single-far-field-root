# Complete analytic dependency closure for the new tilt theorem

All source texts below were read as falsifiable mathematical proofs. Historical verdicts and historical operational instructions are not premises. The new proof P1, placed after these definitions, explicitly replaces the old M33 existence/inverse-certificate dependency by the assumed smooth first field and a direct tail bootstrap. No numerical premise remains. Only the formulas and estimates used by that proof are imported; unrelated old standalone claims are not part of the selected statement.

# Carrying text: Triple factorial classes and actual comparison

# An exact standing/actual decomposition with a nonzero radiation remainder

Complete author candidate, 2026-09-08 UTC. This is a new linear spectral
decomposition of the specified first-order field, together with exact
identities for its quadratic load. It does not assert noncancellation
of the full second-order defect N, a second-order obstruction, or a
solution of the original fixed-plane obstacle problem.

## 1. Explicit first-order dependency and notation

Set k=1, d=e_z. Let a,b be the unique roots of sin r−r cos r in
(4.493,4.494) and (7.725,7.726). Set ξ=a/b, β=b²/a,
h_l=j_l+i y_l, τ_l=h_l(b)/h_l(a), and κ_R=j_1'(R), R=a,b.
The base field is U_0=j_1(r)(θ_x+iθ_y).

We use the exact first-order solution proved in the complete frozen
COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md, SHA256
7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11.
That proof, including its finite interval certificate and analytic tail
argument, is a carrying dependency, not an earlier verdict.

Here are the actual sequences from that proof. Put Y_0=Y_1=0,

    δ_j=τ_j−bar(τ_j),       d_j=j(j−1)/(2(2j+1)),
    r_j=(−i)^j[j_j(b)−bar(τ_j)j_j(a)]/2,
    e_j=τ_j−bar(τ_(j−2)),   q_j=(r_(j−2)−r_j)/e_j.

The bounded sequence S, indexed by j≥2, is the unique solution HS=q,
where

    (HS)_j =
       [1+d_jδ_j/e_j+d_(j−2)δ_(j−2)/e_j]S_j
       −[d_(j−2)δ_(j−2)/e_j]S_(j−2)
       −[(1+d_j)δ_j/e_j]S_(j+2).

Missing S_0,S_1 terms have zero coefficients. Every e_j is nonzero.
Define Y_j=S_j−S_(j+2). The proved solution satisfies the complete
infinite boundary system and has supergeometric decay.
For the positive carrier statement in Section 7 we also use the
explicit tail consequence, derived again below where needed,

    Y_l=C(−i)^l β^l/(2l−3)!! [1+O(1/l)],
    C=ξ/[2b²(1−ξ²)]>0.                                  (1)

Its complete derivation is in HIGHER_ORDER_ASYMPTOTIC_NOTE.md,
SHA256 ed4ba69fbf8310c9e72f148ab9d30196550d3129d6bf2283bbc4a6b2a863a2b3.
No numerical values of Y are used in this new proof.

Let B be the real angular coefficient operator

    (Bu)_j=−j(j−1)u_j
                 +2(2j+1)Σ_(l>j, l≡j mod 2)u_l.         (2)

Thus (1−t²)Σu_lP_l''(t)=Σ(Bu)_jP_j(t).
The actual boundary functions are

    α_a,l=Y_l,             α_b,l=τ_lY_l,
    K_R=Σ_(l≥2)α_R,l P_l'',
    λ_R,l=h_l'(R)/h_l(R)=C_R,l+iJ_R,l,
    L_R=Σ_(l≥2)λ_R,l α_R,l P_l'',
    G_R=Σ_(l≥0)g_R,lP_l,
    g_R,l=−i(2l+1)i^l/[R²h_l(R)],
    P_R=Σ_(l≥0)λ_R,l(B bar(α_R))_lP_l+G_R.              (3)

The last line is the actual azimuth-zero radial derivative, by the
complete first-order boundary equation and the spherical Wronskian.

## 2. The factorial sequence classes

For each positive integer s let A_s consist of sequences u_l for which
there are finite A,C>0 such that

    |u_l|≤C A^l/(l!)^s for every l≥0.                    (4)

Finite alterations do not change membership. Conjugation, fixed index
shifts, multiplication by polynomial or geometric factors, finite sums,
and parity tail summation preserve A_s. Division by a sequence whose
absolute value is bounded below by cη^l, c,η>0, also preserves A_s.
Coefficientwise products satisfy A_s·A_t⊂A_(s+t).
Also A_(s+1)⊂A_s.

For completeness, a fixed shift changes factorials only by a polynomial,
and every polynomial is bounded by a fixed exponential. For a tail,
l!/(l+m)!≤1/m!, so

    Σ_(m≥0) A^(l+m)/((l+m)!)^s
       ≤ A^l/(l!)^s Σ_(m≥0) A^m/(m!)^s.

This proves the claimed tail closure and hence closure under B in (2).
The other assertions follow directly from (4).

These are assertions about spectral coefficients. Multiplication of
the associated entire functions is not coefficientwise multiplication:
it mixes angular degrees. In particular an A_3 field times an A_1 field
is not generally an A_3 field. No such closure is used below.

If u∈A_s, any of Σu_lP_l, Σu_lP_l' or Σu_lP_l'' is entire and obeys

    |F(t)|≤C_0 exp(C_1(1+|t|)^(1/s)).                    (5)

Indeed the sum of absolute polynomial coefficients of P_l is at most
3^l, by its recurrence; differentiation introduces only a polynomial
factor in l. Absorb that factor into an exponential in (4). With
M=1+|t|, the resulting sum is bounded by
Σ(BM)^l/(l!)^s≤exp(s(BM)^(1/s)). The last inequality follows by
retaining terms of degree sl in the exponential series and using
(sl)!/(l!)^s≤s^(sl).

Conversely, every entire function with a bound C exp(B|t|) has its
coefficients in the P_l' expansion in A_1. Cauchy's estimate at radius
n/B bounds its Taylor coefficients by C(eB/n)^n. The elementary
factorial estimate n!=exp(n log n−n+O(log(n+1))) then bounds them by
C B_1^n/n!. Taylor tails on [-1,1] have the same factorial bound,
up to fixed index shifts. Projecting such a tail onto P_l' with the
positive weight 1−t² changes the bound only by a polynomial in l,
because ||P_l'||²_(L²(1−t²))=2l(l+1)/(2l+1).
Orthogonality removes the preceding Taylor polynomial. This proves
the assertion. Ordinary multiplication of finitely many entire
functions of exponential type preserves exponential type and hence
this A_1 coefficient conclusion.

## 3. The explicit real radial comparison

Choose a sufficiently large integer L such that, for l≥L−2,
y_l(a),y_l(b) are negative, and, for j≥L,

    ν_l:=y_l(b)/y_l(a)>0,
    |ν_j−ν_(j−2)|≥c ξ^(j−1),
    |e_j|≥c ξ^(j−1)                                    (6)

for some c>0. These conditions are proved below; the construction
does not rely on a numerical choice of L.
For the finitely many l<L−2, define ν_l=Re τ_l.

For j≥L put

    r_j^0=(−i)^j[j_j(b)−ν_j j_j(a)]/2,
    e_j^0=ν_j−ν_(j−2),
    S_j^0=(r_(j−2)^0−r_j^0)/e_j^0.

Set S_j^0=0 for 2≤j<L, and define

    Y_j^0=S_j^0−S_(j+2)^0,  j≥2,
    Y_0^0=Y_1^0=0,
    α_a,l^0=Y_l^0,       α_b,l^0=ν_lY_l^0.              (7)

In r_(L−2)^0 and r_(L−1)^0 use the same displayed r^0 formula.
This is an explicit comparison sequence: it sets the real-transfer
tail operator to the identity and solves its forcing by division.
It is not claimed to satisfy the physical plane-wave boundary problem.

The needed radial facts follow from the all-order bounds already
proved in the first-order dependency:

    |j_l(R)|≤R^l/(2l+1)!!,
    (2l−1)!! R^(−l−1)≤|h_l(R)|
      ≤(2l−1)!! R^(−l−1)exp(R²/(l+1)).                 (8)

On 0<R≤b the ratio |j_l|/|h_l| tends uniformly to zero as l grows.
Thus y_l cannot vanish there for sufficiently large l, and its
small-positive-R sign is negative. Since |h_l|²=j_l²+y_l²,

    y_l(R)=−(2l−1)!!R^(−l−1)[1+O(1/l)],
    ν_l=ξ^(l+1)[1+O(1/l)].                             (9)

Consequently e_j^0=ξ^(j−1)(ξ²−1)[1+O(1/j)], and the
same leading formula holds for e_j. This proves (6).

At each of the two radii, j_l, 1/h_l and, at the defined large
indices, 1/y_l belong to A_1. This follows from (8), the lower
bound |y_l|≥|h_l|/2 for large l, and (2l−1)!!≥l!.
The finite initial values can be chosen arbitrarily for these
sequence-class statements.

The exact transfer error is

    ρ_l:=τ_l−ν_l=[j_l(b)−ν_l j_l(a)]/h_l(a), l≥L−2.   (10)

The numerator is real and in A_1, since ν_l is geometrically bounded.
Therefore ρ∈A_2. Taking the real part gives the stronger fact

    Re τ_l−ν_l
       =[j_l(b)−ν_lj_l(a)]j_l(a)/|h_l(a)|² ∈A_4.      (11)

All finite initial definitions are harmless. In particular
δ_l=τ_l−bar(τ_l)∈A_2, and e_j−e_j^0∈A_2.

## 4. Exact triple-factorial remainder in the first-order field

**Theorem 4.1.** With the actual and comparison sequences defined
above,

    S∈A_1, Y∈A_1, Y^0∈A_1,
    S−S^0∈A_3, Y−Y^0∈A_3,
    α_R−α_R^0∈A_3, R=a,b.                            (12)

In particular

    K_R=K_R^0+E_R,
    K_R^0=Σα_R,l^0P_l'',
    |E_R(t)|≤C exp(C'(1+|t|)^(1/3)).                  (13)

**Proof.** Each r_j is in A_1. Division by the geometric lower
bound for e_j in (6) shows q∈A_1. Every one of the three entries
in row j of H−I is a polynomial factor times δ_j/e_j or
δ_(j−2)/e_j, hence belongs to A_2 as a sequence in j.

The already proved boundedness of S first gives
S−q=−(H−I)S∈A_2, since each row has only three entries.
It follows that S∈A_1. Apply the same row identity a second time:
each coefficient is in A_2 and the corresponding shifted S
sequence is in A_1. Coefficientwise multiplication now gives

    S−q∈A_3.                                        (14)

This is a bootstrap on the exact infinite equation, not an
estimate on a truncation.

For j≥L, r_j−r_j^0=−(−i)^j bar(ρ_j)j_j(a)/2∈A_3.
Also

    1/e_j−1/e_j^0=(e_j^0−e_j)/(e_j e_j^0)∈A_2,

using the two geometric lower bounds. In the difference between
q_j and S_j^0, the difference of the r numerators divided by
e_j is in A_3; the original real-comparison numerator is in
A_1 and multiplies the above A_2 reciprocal difference.
Thus q−S^0∈A_3. Combine with (14), then take the fixed shift
difference to obtain Y−Y^0∈A_3 and Y^0∈A_1.
Finally

    α_b−α_b^0=τ(Y−Y^0)+ρY^0∈A_3,

while the inner assertion is immediate. The finite initial
indices affect none of these memberships. Formula (5) proves
(13). QED.

Every Y_l^0 is (−i)^l times a real number. This is immediate
from (7), including the finite zero convention. The real ν_l
preserve that property. Hence, for F#(t)=bar(F(bar(t))),

    (K_R^0)#(t)=K_R^0(−t),
    K_R#(t)−K_R(−t)=E_R#(t)−E_R(−t).                  (15)

The last difference has growth at most order 1/3.
Equation (15) does not bound K_R(−iT), and therefore does not
prove slow growth of K_R#(iT).

## 5. Linear radial transforms have the same controlled remainder

For l≥L−2 set μ_R,l=y_l'(R)/y_l(R); for lower indices
choose μ_R,l=C_R,l. These are real. Define

    g_R,l^0=−(2l+1)i^l/[R² y_l(R)], l≥L−2,
    g_R,l^0=0 for lower indices,
    G_R^0=Σg_R,l^0P_l,
    L_R^0=Σμ_R,l α_R,l^0P_l'',
    P_R^0=Σμ_R,l(B bar(α_R^0))_lP_l+G_R^0.           (16)

The derivative recurrence shows μ_R,l and λ_R,l are bounded
by a constant times l+1. The exact Wronskian yields

    λ_R,l−μ_R,l=−1/[R²y_l(R)h_l(R)] ∈A_2,
    J_R,l=1/[R²|h_l(R)|²] ∈A_2.                      (17)

The difference between g_R,l and g_R,l^0 is

    (2l+1)i^l j_l(R)/[R²y_l(R)h_l(R)] ∈A_3.         (18)

Closure of B and Theorem 4.1 now show that the coefficients of

    K_R−K_R^0,  L_R−L_R^0,
    P_R−P_R^0,  G_R−G_R^0                            (19)

in their displayed respective bases all belong to A_3.
Indeed every new term is either a polynomially bounded
multiplier times an A_3 difference, or an A_2 multiplier
times an A_1 standing coefficient.

In addition, J_R^(2)K_R and J_R^(0)((1−t²)K_R#)
have A_3 coefficients. This proves order-1/3 growth for the
individual J-smoothed factors. It does not prove order-1/3
growth for their products with K_R.

For reference, (17) can be sharpened in its real part:
C_R,l−μ_R,l=−j_l(R)/[R²y_l(R)|h_l(R)|²]∈A_4.
This sharper fact is not needed for (19).

## 6. An explicit nonpolynomial small radiation component

The linear transfer of an entire K-basis series is denoted

    V_2(Σu_lP_l'')=Σν_lu_lP_l''.

Define the actual pair remainder

    R_rad(t)=K_b(t)−V_2 K_a(t)
            =Σ_(l≥2)ρ_lY_lP_l''(t).                  (20)

Then R_rad has A_3 coefficients by (10),(12). It also equals
E_b−V_2E_a exactly, because α_b^0=ν α_a^0.

This entire function is nonpolynomial, and its precise positive-ray
logarithmic growth is

    lim_(T→∞) T^(−1/3) log|R_rad(iT)|
                    =3b/4^(1/3)>0.                  (21)

Thus the sublinear-order radiation component is demonstrably
nontrivial. It is not an assumed reflected polynomial remainder.

**Proof.** The elementary Bessel asymptotic
j_l(R)=R^l/(2l+1)!![1+O(1/l)] follows directly from its convergent
power series, since the ratio after the leading term is O(1/l).
Equations (9),(10) imply

    ρ_l=i a(ab)^l/[(2l−1)!!(2l+1)!!][1+O(1/l)].

The correction ν_lj_l(a)/j_l(b) is O(ξ^(2l+1)).
Multiplying by (1) gives the actual nonzero coefficient asymptotic

    ρ_lY_l=i a C(−i)^l b^(3l)/
       [(2l−3)!!(2l−1)!!(2l+1)!!] [1+O(1/l)].       (22)

In particular infinitely many of these coefficients are nonzero.
If R_rad were a polynomial, multiplication by
(1−t²)e^(2iφ) would have only finitely many spherical-harmonic
degrees. Orthogonality would force its higher coefficients in
(20) to vanish. This proves nonpolynomiality.

To prove (21), at iT the polynomial P_l'' has the exact form

    P_l''(iT)=i^(l−2)l(l−1)c_lT^(l−2)E_l(T),
    c_l=(2l)!/[2^l(l!)²],
    1≤E_l(T)≤exp(l/(2T²)), T≥1.                      (23)

These are the all-index positive coefficient bounds proved in
UNIFORM_SUMMATION_SUPPLEMENT.md; they also follow immediately
from the finite Legendre coefficient formula.
The leading phases in (22),(23) are all −i.

Let x=b³T/4. The positive sum with E_l=1 has terms
whose logarithms, apart from the common T^−2 and constants, are

    l log x−3 log(l!)+O(log(l+1)).

This follows from c_l/(2l−1)!!=1/l! and
(2l−1)!!=2^l l! exp(O(log(l+1))).
Equivalently each coefficient differs from
4^−l/(l!)³ only by positive factors bounded above and
below by fixed powers of l+1.

A single term l=floor(x^(1/3)) and
log(l!)=l log l−l+O(log(l+1)) give a lower bound
exp(3x^(1/3)−O(log(x+1))), up to the common polynomial factor.
For an upper bound, any fixed polynomial factor in l is
bounded by C_epsilon exp(epsilon l). Therefore

    Σ_(l≥2)(l+1)^M x^l/(l!)³
       ≤C_epsilon exp(3(exp(epsilon)x)^(1/3)).

Let epsilon decrease to zero. The E_l bound in (23) replaces
x by x exp(1/(2T²)), which does not alter the normalized
logarithmic limit. Finally the O(1/l) complex error in (22)
cannot cancel this positive sum: discard finitely many initial
terms, bound the remaining relative error by any prescribed
small constant, and observe that the initial polynomial terms
are negligible compared with the lower exponential bound.
This proves (21). QED.

No nonvanishing theorem for the second-order defect N follows
from the nonvanishing of R_rad.

## 7. The actual quadratic remainder is retained, not discarded

For entire F set F#(t)=bar(F(bar(t))) and write s²=1−t².
Define the quadratic expression

    Q(K,L,P)=−[KP+s²K#L−K#P#−s²KL#]/(2iκ_R).

The actual central forcing is q_R=Q(K_R,L_R,P_R);
the standing comparison is q_R^0=Q(K_R^0,L_R^0,P_R^0).
Put E=K−K^0, F=L−L^0, H=P−P^0 at the same R.
Then exactly

    q_R−q_R^0=−1/(2iκ_R) {
       E P^0+K^0 H+E H
       +s²[E# L^0+(K^0)# F+E# F]
       −E#(P^0)#−(K^0)#H#−E#H#
       −s²[E(L^0)#+K^0F#+E F#] }.                   (24)

Each E,F,H has the A_3 field bound. Terms such as E P^0,
K^0 H and s²E#L^0 are still products with exponential-type
standing functions. They are not asserted to have order 1/3
or order 1/2. In particular (24) cannot be omitted in an
endpoint argument.

Because the standing coefficients have the indicated phase
parities and μ_R,l are real,

    (K_R^0)#(t)=K_R^0(−t),
    (L_R^0)#(t)=L_R^0(−t),
    (P_R^0)#(t)=P_R^0(−t).

Thus q_R^0(−t)=−q_R^0(t). This parity says nothing about
the size of the exact correction (24).

## 8. The output transfer has a smaller exact replacement error

Write q_R(t)=Σ_(l≥1)q_R,lP_l'(t), and define

    N(t)=Σ_(l≥2)[Re τ_l q_a,l−q_b,l]P_l'(t),
    N_ν(t)=Σ_(l≥2)[ν_l q_a,l−q_b,l]P_l'(t).           (25)

Every actual q_R is entire of exponential type: the linear
factors in (3) have A_1 coefficients, and (2) of Section 7
uses only their finite sums and products. More explicitly,
use the formula defining Q in Section 7. Section 2 therefore
gives q_R,l∈A_1.
Together with (11) this proves

    (Re τ_l−ν_l)q_a,l∈A_5,
    |N(t)−N_ν(t)|≤C exp(C'(1+|t|)^(1/5)).             (26)

Consequently the independent necessary outgoing condition
|N(t)|≤C exp(C' sqrt(1+|t|)) holds for N if and only if it
holds for N_ν, with possibly different constants. The transfer
in N_ν still acts on the completed product's output coefficients;
it is not split between the two input factors.

By (24) the remaining exact decomposition is

    N_ν=V_1 q_a^0−q_b^0
                 +V_1(q_a−q_a^0)−(q_b−q_b^0),          (27)

up to the removed degree-one polynomial, where
V_1(Σu_lP_l')=Σν_lu_lP_l'.
The correction in (27) retains all cross terms (24).
The standing part is odd in t. The actual even part can be
produced by the radiation corrections in (24), and is not
proved small by this parity decomposition.

## 9. Exact Borel representation of the small field remainder

This provides a precise endpoint interpretation of (13), without
assuming an endpoint description for K_R^0.
If E=Σu_lP_l'' with u∈A_3, its ordinary Taylor coefficients e_n
also satisfy |e_n|≤C A^n/(n!)³: bound the absolute coefficients
of P_l'' by l²3^l and sum the tail l≥n.
Hence its ordinary Borel transform

    B_E(ζ)=Σ_(n≥0) n! e_n ζ^(−n−1)                   (28)

converges locally uniformly for every ζ≠0, and is bounded
near zero by C|ζ|^−1 exp(C'/sqrt(|ζ|)).
For every r>0 one has the exact identity

    E(t)=(1/(2πi))∮_(|ζ|=r) exp(ζt)B_E(ζ)dζ.          (29)

The proof is uniform absolute convergence on the circle followed
by coefficient extraction. Thus the only possible finite Borel
singularity of this remainder is at zero. For R_rad in Section 6
that singularity is essential: a pole would make its Taylor
series a polynomial, contrary to (22).

Equations (28),(29) locate the Borel remainder exactly. They do
not give a Borel representation with a proved isolated endpoint
for the explicit standing sequence (7), nor do they eliminate
the endpoint contributions of the cross terms (24).

## 10. Exact conclusion and unresolved endpoint

The actual first-order field admits the explicit comparison (7)
with rigorously triple-factorial linear remainders. A nonzero
pair radiation component has exact order 1/3 growth (21).
The genuine output transfer may be replaced by the real ν
transfer modulo an order-1/5 function. These conclusions use
the exact full infinite solution; no finite coefficient test
or unreliable reflected-ray probe is used.

The actual second-order noncancellation remains unproved.
The precise remaining object is (27), with all cross terms
(24), and the output ν multiplier left in its correct place.
Its inner forward exponent compresses to the same b as the
outer one. Determining the relevant Borel endpoint germ of
the standing term and its radiation cross terms, or proving
a lower bound for this completed combination, is not supplied
by (12), (21) or (26).

In particular an exponential carrier times an order-1/3
remainder can still have positive exponential type, and can
also participate in cancellation with another such product.
Neither a formal inverse-power tail expansion nor the proven
nonzero radiation remainder settles the endpoint germ of N.
This is an explicit unresolved step of this bounded route,
not a declaration that the original Goal is blocked.



# Carrying text: Full scalar radiation bootstrap and actual signed load

# Actual first radiation term with full fifth- and seventh-factorial errors

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
New continuation008 derivation. This file does not modify the frozen
localized-transfer proof. No native verification was started here.

This calculation concerns the specified actual infinite solution HS=q.
It separates its phase-preserving error into A5 and its phase-changing
error after the explicit first radiation term into A7. It then substitutes
these exact estimates into the actual completed even load. In particular
the first radiation load is explicit in the real comparison Bessel data;
it no longer contains the unknown inverse H. The remaining errors are
kept after multiplication and output transfer. They are not all E7.

## 1. Exact scalar system and the real standing comparison

Use the fixed M33/M35 data, k=1, d=e_z, first two j_1 zeros a<b,
xi=a/b, beta=b^2/a, h_l=j_l+i y_l and tau_l=h_l(b)/h_l(a).
Let p_l=(-i)^l and normalize the exact and standing tail sequences by

    S_l=p_l s_l,  S_l^0=p_l s_l^0,  l>=2.

The standing s_l^0 are real. For all sufficiently large l the actual
M35 values are nu_l=y_l(b)/y_l(a), and define

    e_l^0=nu_l-nu_(l-2),
    Delta_l=j_l(b)-nu_l j_l(a),
    v_l=-Delta_l/y_l(a),
    eta_l=Re(tau_l)-nu_l,  t_l=Im(tau_l),
    d_l=l(l-1)/(2(2l+1)).                          (1.1)

All denominators in (1.1) are nonzero in the sufficiently large tail.
The exact prescribed finite standing conventions are retained; every
new sequence formula below is assigned any fixed finite real values
at the remaining indices. Such finite assignments will be included in
the error classes, not confused with a change to the actual solution.

The full M35 bounds give e_l^0 bounded below in absolute value by
c xi^(l-1), and s_l,s_l^0 in A1, s_l-s_l^0 in A3. Here Ar means the
sequence bound C A^l/(l!)^r; fixed shifts, polynomial/geometric factors,
finite changes and division by e_l^0 preserve each such class.
The standing equation at all sufficiently large l is exactly

    e_l^0 s_l^0=-(Delta_(l-2)+Delta_l)/2.          (1.2)

Normalize the actual full equation before dividing it by its complex
diagonal. Since p_(l-2)=p_(l+2)=-p_l, the M33 equation is exactly

    [e_l+d_l delta_l+d_(l-2)delta_(l-2)]s_l
      +d_(l-2)delta_(l-2)s_(l-2)
      +(1+d_l)delta_l s_(l+2)
         =-[R_(l-2)+R_l],                         (1.3)

where e_l=tau_l-conj(tau_(l-2)), delta_l=2i t_l and
R_l=[j_l(b)-conj(tau_l)j_l(a)]/2. Thus

    e_l=e_l^0+eta_l-eta_(l-2)+i(t_l+t_(l-2)),
    R_l=Delta_l/2-eta_l j_l(a)/2+i t_l j_l(a)/2.   (1.4)

The signs in (1.3) are relevant: both off-diagonal entries become
positive after the p_l normalization.

Define the real, local, three-term operator

    (Q_w z)_l=[(1+2d_l)w_l+(1+2d_(l-2))w_(l-2)]z_l
         +2d_(l-2)w_(l-2)z_(l-2)
         +2(1+d_l)w_l z_(l+2).                    (1.5)

Writing s_l=x_l+i z_l with real x_l,z_l, (1.3) gives the exact two
real equations

    (e_l^0+eta_l-eta_(l-2))x_l-(Q_t z)_l
       =-(Delta_(l-2)+Delta_l)/2
                      +[eta_(l-2)j_(l-2)(a)+eta_l j_l(a)]/2,
    (e_l^0+eta_l-eta_(l-2))z_l+(Q_t x)_l
       =-[t_(l-2)j_(l-2)(a)+t_l j_l(a)]/2.         (1.6)

## 2. The full first radiation term

The exact radial identities sharpen a point that is lost in a general
complex O(A2) bound:

    eta_l=Delta_l j_l(a)/|h_l(a)|^2 in A4,
    t_l=v_l/[1+(j_l(a)/y_l(a))^2],
    v in A2,  t-v in A6.                          (2.1)

Indeed j_l(a)/y_l(a) is A2, its square is A4, and 1 divided by one
plus that nonnegative square is bounded by one. The identities follow
by multiplying tau by conj(h_l(a))/conj(h_l(a)). All finite exceptions
are harmless for the sequence claims.

Define the explicit real sequence

    I_l=-{(Q_v s^0)_l
             +[v_(l-2)j_(l-2)(a)+v_l j_l(a)]/2}/e_l^0. (2.2)

It belongs to A3: each displayed product contains one A2 factor and
one A1 factor, and the diagonal denominator is only geometric.

**Theorem 2.1.** For the exact bounded M33 solution, not a truncation,

    Re s-s^0 in A5,
    Im s-I in A7.                                (2.3)

**Proof.** M35 supplies x in A1 and z in A3, because s^0 is real and
s-s^0 is A3. Subtract (1.2) from the first equation of (1.6), and divide
by e_l^0. The three types of resulting terms are eta times j_l(a),
eta times x, and Q_t z. The first two are A4 times A1 and the last
is A2 times A3. Every term is A5. Thus x-s^0 is A5.

For the second equation of (1.6), subtract (2.2) after division by e_l^0.
The complete difference has only the terms

    -(Q_t(x-s^0))_l/e_l^0,
    -(Q_(t-v)s^0)_l/e_l^0,
    -[(t-v)_(l-2)j_(l-2)(a)+(t-v)_l j_l(a)]/(2e_l^0),
    -(eta_l-eta_(l-2))z_l/e_l^0.                  (2.4)

Their classes are respectively A2*A5, A6*A1, A6*A1 and A4*A3,
all A7. Formula (2.4) includes the exact diagonal and source errors;
there is no unestimated inverse H or omitted tail. QED.

For Y_l=S_l-S_(l+2)=p_l(s_l+s_(l+2)), put

    f_l^0=s_l^0+s_(l+2)^0,
    w_(a,l)^0=I_l+I_(l+2),
    w_(b,l)^0=nu_l w_(a,l)^0+v_l f_l^0.           (2.5)

Writing alpha_(R,l)=p_l(f_(R,l)+i w_(R,l)), with both sequences real,
the actual boundary fields satisfy

    f_(a)-f^0 in A5,
    f_(b)-nu f^0 in A5,
    w_(a)-w_(a)^0 in A7,
    w_(b)-w_(b)^0 in A7.                          (2.6)

For the outer identity, use alpha_b=tau alpha_a and (2.1),(2.3).
For example the imaginary difference consists of nu times an A7 error,
eta times an A3 factor, t times the A5 real error, and (t-v) times A1;
all are A7. The real differences are A5 by the same exact multiplication.

This also gives the exact first radiation term in the pair mismatch:

    w_(b)-nu w_(a)=v f^0+an A7 sequence.          (2.7)

The leading source in (2.7) is not arbitrarily prescribed radiation.
It is fixed by the same coefficient-one incident field through s^0.

## 3. Actual leading coefficient and its two radial scales

Let C=xi/[2b^2(1-xi^2)]>0, as in the complete M33 tail consequence.
From the exact real comparison formulas and elementary Bessel series,

    s_l^0=C beta^l/(2l-3)!! [1+O(1/l)],
    v_l=a(ab)^l/[(2l-1)!!(2l+1)!!] [1+O(1/l)],
    e_l^0=-(1-xi^2)xi^(l-1)[1+O(1/l)].           (3.1)

The factors are eventually positive except e_l^0, which is negative.
The ratio s_(l-2)^0/s_l^0 is of order l^2 and the ratio v_(l-2)/v_l
is of order l^4. Inspection of every term in (2.2) shows that

    I_l=-2d_(l-2)v_(l-2)s_(l-2)^0/e_l^0
                                               [1+O(1/l)]. (3.2)

Here is the comparison of the remaining terms. The term
(1+2d_(l-2))v_(l-2)s_l^0 is smaller by O(l^-2), the terms with v_l
are smaller by at least O(l^-4), and the source v_(l-2)j_(l-2)(a)
has, relative to the displayed main term, a polynomial factor times
xi^(2l), since j_(l-2)(a)/s_(l-2)^0 is a polynomial factor times
(a/beta)^l=xi^(2l). The unshifted source is smaller still. Finite low
indices do not affect (3.2). This verifies the dominance against the
whole finite formula (2.2), not only one term selected from it.

Put chi_a^3=b^4/a and gamma_a=2bC/(1-xi^2)>0. Substituting (3.1)
into (3.2) gives

    I_l=gamma_a d_(l-2) chi_a^(3(l-2))
            /[(2l-7)!!(2l-5)!!(2l-3)!!] [1+O(1/l)]. (3.3)

Also I_(l+2)/I_l=O(l^-6), so w_(a,l)^0 has the same asymptotic.
The A7 error in (2.6) divided by (3.3) tends to zero faster than any
inverse power, even if its geometric constant is larger. Thus (3.3)
is a true asymptotic for the actual w_(a,l), not just its comparison.

At the outer sphere, the v_l f_l^0 term in (2.5) divided by nu_l I_l
is O(l^-7). Consequently

    w_(b,l)=nu_l I_l[1+O(1/l)].                   (3.4)

The outer triple-factorial scale is chi_b^3=xi chi_a^3=b^3.
Equations (3.3),(3.4) are actual leading coefficients. They do not, by
themselves, give asymptotics on a reflected ray: a separate countertest
in Section 6 identifies the precise danger in making that inference.

They do give a forward-ray theorem for the actual phase-changing fields
W_R defined in Section 4:

    lim_(T->infinity) T^(-1/3)log|W_a(iT)|
                                  =3(b^4/(4a))^(1/3),
    lim_(T->infinity) T^(-1/3)log|W_b(iT)|
                                  =3(b^3/4)^(1/3). (3.5)

Here is a full-tail justification. Put n=l-2. At iT all terms in
p_l P_l''(iT) have negative real phase. For the ideal main coefficient
in (3.3), its leading angular coefficient, apart from gamma_a, is

    4^(-n) n(n-1)(2n-1)(2n+3)
                          /[2 n!(1/2)_n(3/2)_n]. (3.6)

It differs from 4^(-n)/(n!)^3 only by a positive factor bounded above
and below by fixed powers of n+1. The exact lower angular terms multiply
it by a factor between 1 and exp((n+2)/(2T^2)), by the finite Legendre
formula. Thus the positive sum with x=chi_a^3 T/4 has logarithm
3x^(1/3)+o(T^(1/3)): the single term n=floor(x^(1/3)) gives the lower
bound by the elementary factorial estimate; the upper bound follows
by absorbing a polynomial into exp(epsilon n) and summing
sum x^n/(n!)^3<=exp(3x^(1/3)). The angular multiplier does not change
the limit. The O(1/l) error in (3.3) is uniformly small on the full
tail, and finitely many initial terms are polynomial. Hence the actual
sum cannot cancel the positive comparison. Formula (3.4) gives the
outer limit in the same way. Both actual fields are eventually nonzero
on the forward ray. This proof does not evaluate either reflected field.

## 4. Substitution into the actual even completed load

To avoid confusion with the physical plane residual G_R, use W_R for
the radiation part of K. Define the antilinear involution
Jf(t)=f#(-t). A function is called phase preserving here only to mean
Jf=f; no sign of its values or coefficients is meant.

Decompose the exact actual K as

    K_R=F_R+i W_R,  JF_R=F_R, JW_R=W_R.

By (2.6), F_R-K_R^0 is E5. The explicit first radiation functions

    W_R^0=sum_(l>=2)p_l w_(R,l)^0 P_l''           (4.1)

satisfy W_R-W_R^0 in E7. Here (2.2),(2.5) completely specify the tail;
arbitrary fixed finite assignments are included in the errors.

Let mu_(R,l)=y_l'(R)/y_l(R) in the sufficiently large tail, with the
fixed real finite convention, and define the real diagonal operators
mu^(0),mu^(2) in the P_l and P_l'' bases. Put

    D_R^0 f=mu_R^(0)((1-t^2)f)-(1-t^2)mu_R^(2)f,
    J_(R,l)^0=1/[R^2 y_l(R)^2],
    Q_R^0 f=(J_R^0)^(0)((1-t^2)f)
                            +(1-t^2)(J_R^0)^(2)f. (4.2)

Fixed finite real values may again be used where necessary. Write the
actual radial logarithmic derivative C_R+i J_R. Its exact Wronskian
identities yield

    C_R-mu_R in A4,   J_R-J_R^0 in A6.           (4.3)

The first follows from C-mu=-j/(R^2 y |h|^2). The second follows from
J=J^0/[1+(j/y)^2]. Let D_R,Q_R denote the same operators as (4.2)
with C_R,J_R respectively.

The plane residual has the exact decomposition

    G_R=F_R^p+i W_R^p,   JF_R^p=F_R^p, JW_R^p=W_R^p.

Its comparison functions are the existing M35 G_R^0 and the new

    W_R^{p,0}=-sum_(l>=0)(2l+1)i^l j_l(R)
                                      P_l/[R^2 y_l(R)^2]. (4.4)

All finite exceptions are assigned fixed real coefficients. Directly
from -i/h=(-y-i j)/|h|^2 one obtains

    F_R^p-G_R^0 in E5,  W_R^p-W_R^{p,0} in E7.   (4.5)

The actual H=P-(1-t^2)L# is exactly

    H=D_R K# +i Q_R K# +G_R.

Its phase-preserving components are therefore

    H_F=D_R F# +Q_R W# +F^p,
    H_W=-D_R W# +Q_R F# +W^p,
    H=H_F+i H_W.                                 (4.6)

For any phase-preserving Z, Im_# Z is odd, while
Ev Im_#(iZ)=Ev Z. Hence the exact actual even load is

    Ev q_R=-Ev{
        -F_R D_R W_R# +W_R D_R F_R#
        +F_R Q_R F_R# +W_R Q_R W_R#
        +F_R W_R^p +W_R F_R^p}/kappa_R.           (4.7)

Define its explicit first radiation approximation by

    q_R^{B}=-Ev{
        -K_R^0 D_R^0(W_R^0)# +W_R^0 D_R^0(K_R^0)#
        +K_R^0 Q_R^0(K_R^0)#
        +K_R^0 W_R^{p,0} +W_R^0 G_R^0}/kappa_R.  (4.8)

**Theorem 4.1.** The exact difference Ev q_R-q_R^B is a sum of an
E3 function and finitely many products U_j V_j, where U_j is one of
the explicit standing exponential-type functions or their real radial
transforms, and V_j is E7. In particular it is not asserted to be E3
or E7 after those products are formed.

**Proof.** Insert F=K^0+E5 and W=W^0+E7 in (4.7). In the first two
terms, a real-field error E5 multiplied by a radiation field E3 is E3.
A radiation error E7 multiplied by a standing function or its D-transform
has the stated retained form. Changing D to D^0 on W^0 produces A4*A3,
hence an E7 function, which may multiply K^0; changing D on K^0 produces
A4*A1= A5, which multiplies W^0 and is E3.

For F Q F#, the outer real error E5 times the J-smoothed A3 factor is
E3. Smoothing the inner E5 error gives A2*A5=A7, and changing J to
J^0 on K^0 gives A6*A1=A7; both may multiply K^0 and are retained.
The term W Q W# is E3 times E5, hence E3. Finally (4.5) makes the plane
terms have exactly the same two possibilities: products of E5 with E3,
or a standing E1 function times E7. Real angular transforms, the B-tail
operator, polynomial factors, # and Ev preserve the stated sequence
classes. All terms of the finite expansion have now been accounted for.
QED.

Consequently the actual completed even defect has the exact form

    Ev N=Pi(V q_a^B-q_b^B)+E3
         +a finite sum of Pi V(U_j V_j) and Pi(U_j V_j), (4.9)

with V_j in E7. The pure (T-V)q_a error is E5 and has been included
in E3. Formula (4.9) keeps V on completed products. The frozen localized
Mellin--Gegenbauer formula applies to every displayed completed term.
There is no claim that V of such a product factors or has a reflected
sector bound merely from its global exponential-type bound.


# Carrying text: Actual local Bessel symbols and six radiation terms

# Actual Bessel symbols and a full reflected-sector bound

Author: /root/azimuthal_audit, GPT-6 Astra/ultra. This new bounded calculation concerns the explicit actual first-radiation formula supplied in `FIRST_BORN_ACTUAL_REDUCTION.md`. It changes neither that frozen source nor any earlier packet. Its conclusions are the local real Mellin representation and reflected upper bound below; a separate, explicitly conditional final section identifies exactly what a uniform ideal Watson theorem would additionally imply.

The unrestricted fixed-plane sound-soft obstacle uniqueness Goal remains unresolved. No obstacle pair or nonlinear continuation is constructed.

## 1. Exact data and notation

Use k=1 and the fixed first two positive zeros a<b of j_1. Put ξ=a/b, β=b²/a, E=1−ξ², C=ξ/(2b²E), χ_a³=b⁴/a, γ_a=2bC/E. All these constants are positive. Set

    D_l=(2l−1)!!,  d_l=l(l−1)/(2(2l+1)),  p_l=(−i)^l.

For sufficiently large integer l, use the actual real standing data

    ν_l=y_l(b)/y_l(a),   e_l^0=ν_l−ν_{l−2},
    Δ_l=j_l(b)−ν_l j_l(a),   v_l=−Δ_l/y_l(a),
    s_l^0=−(Δ_{l−2}+Δ_l)/(2e_l^0).

The explicit first-radiation sequence is

    I_l=−[(Q_v s^0)_l+(v_{l−2}j_{l−2}(a)+v_lj_l(a))/2]/e_l^0,

where

    (Q_v z)_l=[(1+2d_l)v_l+(1+2d_{l−2})v_{l−2}]z_l
             +2d_{l−2}v_{l−2}z_{l−2}+2(1+d_l)v_lz_{l+2}.

Finally

    w_{a,l}^0=I_l+I_{l+2},
    w_{b,l}^0=ν_l w_{a,l}^0+v_l(s_l^0+s_{l+2}^0),
    W_R^0(t)=Σ_{l≥2} p_l w_{R,l}^0 P_l''(t).

All fixed finite-index conventions in the actual source are retained. Every formula involving a quotient in this note is asserted in a sufficiently large tail. The difference between any finite extension of that formula and the prescribed low modes is an explicit finite angular polynomial; it is included in the estimates. Nothing is divided by a vanishing low-index d_l or Bessel value.

Define the exact ideal coefficients, for l≥4,

    g_{a,l}=γ_a d_{l−2} χ_a^{3(l−2)}/[D_{l−3}D_{l−2}D_{l−1}],
    g_{b,l}=ξ^{l+1}g_{a,l}.

Equivalently χ_b³=b³ and γ_b=ξ³γ_a give the same displayed form for g_b. These are the shifted ideal coefficients in the first-Born source, not just their large-l Stirling estimates.

## 2. A local Laplace algebra with the whole error

Call a real tail sequence z_l a member of M if there are a real constant c and a fixed real-entire function ρ(y), consistent for all finite L>0, such that

    z_l=c+∫_0^L ρ(y)e^{−ly}dy+r_{L,l},
    |r_{L,l}|≤C_L e^{−Ll}                         (2.1)

for all sufficiently large integers l. Constants and thresholds may depend on L. Finite initial assignments can always be included by enlarging C_L. In particular z_l→c. An M symbol is not being assigned a convergent full Laplace integral over [0,∞).

M is closed under addition, fixed integer shifts, products, and inversion when c≠0. For a shift l→l+j, replace ρ(y) by e^{−jy}ρ(y); its fixed tail error changes by the harmless factor e^{−Lj}. For products, the new density is cσ+dρ+ρ*σ, where convolution is over [0,y]. The part of the square [0,L]² with y+v>L is bounded in absolute value by C_L e^{−Ll}, so no part of the product integral is lost.

For inversion, solve the real entire Volterra equation

    h+c^{−1}ρ*h=−c^{−2}ρ.                       (2.2)

Its convolution series converges uniformly on every complex disk: the n-fold convolution of bounded functions on the disk has the usual |y|^n/n! bound along the segment 0 to y. Restrictions to different disks agree, proving an entire function. Uniqueness follows from the same estimate for the homogeneous equation. Multiplication of c+∫ρ by c^{−1}+∫h on [0,L] leaves only a convolution integral over y+v>L, hence an O(e^{−Ll}) residual. Since z_l→c≠0, division by the actual z_l proves that its reciprocal satisfies (2.1). This proves an exact local inverse representation and does not assume a zero-free complex-degree interpolation.

Every real rational function of l that is bounded at infinity belongs to M, after assigning its finitely many exceptional integer values. Indeed partial fractions give a real-entire density which is a finite sum of y^{m−1}e^{λy}/(m−1)!. Conjugate poles and coefficients give a real density on the real axis. For large real l its full Laplace integral is exactly the proper rational part; truncating at L leaves O(e^{−Ll}). The constant polynomial part is its limit at infinity.

Let S be the finite linear span of symbols r^l z_l with 0<r≤1 and z∈M. It is closed under addition, products and fixed shifts. It is also closed under multiplication by an M inverse whose limiting constant is nonzero. We do not claim closure under every inverse of an arbitrary S symbol; that stronger assertion is not needed.

For every z∈S and every fixed δ∈(0,1), there is a finite real signed Borel measure μ_δ on [δ,1] such that

    z_l=∫_[δ,1] x^l dμ_δ(x)+O_δ(δ^l).          (2.3)

For an M summand this is x=e^{−y} in (2.1), with the atom cδ_1 and density ρ(−log x)/x. Multiplication by r^l pushes that measure forward under x→rx. If r>δ use (2.1) at lower endpoint δ/r; if r≤δ the entire bounded summand is already O(δ^l). Thus all support remains nonnegative and no alternating factor (−1)^l is introduced.

Near x=1, μ_δ is its atom of mass lim z_l plus a real-analytic density. Other atoms lie at the finitely many fixed r<1. This follows because only r=1 summands meet a sufficiently small neighborhood of 1, and their densities are analytic there. The local density and atom are independent of how far toward zero the representation is truncated. Total variation may grow arbitrarily fast as δ decreases; no uniform assertion in δ is made.

## 3. The actual regular and singular Bessel symbols

Normalize

    J_l(R)=(2l+1)!! j_l(R)/R^l,
    U_l(R)=−R^{l+1}y_l(R)/D_l,
    A_R=R²/4.

The standard complete power series are

    J_l(R)=Σ_{m≥0}(−A_R)^m/[m!(l+3/2)_m],
    U_l(R)=Σ_{m≥0}(−A_R)^m/[m!(1/2−l)_m].        (3.1)

They follow directly by normalizing the spherical Bessel power series; the public primary check is DLMF §10.53, equations 10.53.1–2, https://dlmf.nist.gov/10.53. No complex-order asymptotic or Mellin continuation theorem is used.

For the regular symbol there is an exact finite full-interval density:

    J_l(R)=1+∫_0^1 k_R(x)x^l dx,
    k_R(x)=x^{1/2} Σ_{m≥1}(−A_R)^m(1−x)^{m−1}/[m!(m−1)!].       (3.2)

The beta identity for 1/(l+3/2)_m proves this term by term. The density series converges absolutely after taking its integral, since its absolute values are bounded by a fixed constant times x^{1/2}; hence the exchange is justified. The corresponding Laplace density

    ρ_R^j(y)=e^{−3y/2} Σ_{m≥1}(−A_R)^m(1−e^{−y})^{m−1}/[m!(m−1)!]

is entire in y and real on the real axis. The omitted interval [0,δ] in (3.2) is O(δ^l), so J(R)∈M with limiting constant 1.

For U, the actual local formula is

    U_l(R)=1+∫_δ^1 f_R(x)x^l dx+O_δ(δ^l),
    f_R(x)=Σ_{m≥1} A_R^m x^{−m−1/2}(1−x)^{m−1}/[m!(m−1)!].     (3.3)

Here is the full error argument, retained from the supplied localized proof. For 1≤m≤l the beta integral of the summand is exactly its summand in (3.1). The missing part [0,δ] is at most

    2sqrt(δ) δ^l Σ_{m≥1}(A_R/δ)^m/[m!(m−1)!].

The series portion m=l+s>l in (3.1) is bounded by

    A_R^l/[l!(1/2)_l] Σ_{s≥1}A_R^s/[s!(1/2)_s],

which is O_δ(δ^l) for every δ>0. The additional integrated density portion m>l on [δ,1] is at most

    δ^{−1/2} Σ_{m>l}(A_R/δ)^m/[m!(m−1)!],

also O_δ(δ^l) by its factorial tail. These three quantities cover the whole series, not just the initial positive beta terms. With x=e^{−y}, its fixed density is

    ρ_R^y(y)=A_R e^{y/2} Σ_{j≥0}[A_R(e^y−1)]^j/[j!(j+1)!],

which is real entire. Thus U(R)∈M with limit 1. In particular U_l(a) is nonzero for all sufficiently large l. The density can grow too fast as x→0 to give a finite full-interval measure; the proof asserts only (3.3).

## 4. Exact neighboring difference and standing factors

To avoid conflict with D_l double factorials, introduce the following normalized symbols:

    V_l=U_l(b)/U_l(a),
    E_l^*= [V_{l−2}−ξ²V_l]/E,
    B_l^*=J_l(b)−ξ^{2l+1}V_l J_l(a),
    r_l=1/[(2l−1)(2l+1)].                       (4.1)

V and E^* are in M with limit 1; therefore (E^*)^{-1}∈M. This directly resolves the adjacent-difference denominator:

    ν_l=ξ^{l+1}V_l,
    e_l^0=−E ξ^{l−1} E_l^*.                    (4.2)

There is no cancellation of the nonzero limiting constant E in this formula. Consequently e_l^0 is nonzero throughout a sufficiently large tail. Its reciprocal is a known geometric factor times an M inverse, with the whole local error retained.

The normalized difference B^* is in S and tends to 1. Exact substitution, using only the definitions, gives

    Δ_l=b^l B_l^*/D_{l+1},
    v_l=v_l^{id} v_l^*,       v_l^{id}=a(ab)^l/[D_lD_{l+1}],
    v_l^*=B_l^*/U_l(a),
    s_l^0=s_l^{id}s_l^*,      s_l^{id}=Cβ^l/D_{l−1},
    s_l^*=[B_{l−2}^*+b²r_l B_l^*]/E_l^*.       (4.3)

Both v^* and s^* belong to S and tend to 1. The terms ξ^{2l+1} have not been dropped: they are genuine positive Mellin atoms/delays in S. These terms cannot be replaced by an arbitrary O(1/l) error for a reflected-sector argument.

## 5. All six terms in the actual I_l

Define the bounded rational factors

    A_l=s_l^{id}/s_{l−2}^{id}=β²/[(2l−5)(2l−3)],
    B_l=v_l^{id}/v_{l−2}^{id}
          =(ab)²/[(2l−3)(2l−1)²(2l+1)].          (5.1)

Here A_l and B_l are rational factors, distinct from the operator names in other packets and from B_l^*. All formulas in this section are for sufficiently large l, in particular l≥4. The exact leading normalization satisfies

    g_{a,l}=−2d_{l−2}v_{l−2}^{id}s_{l−2}^{id}/[−Eξ^{l−1}].      (5.2)

Set i_l^*=I_l/g_{a,l}. Expanding the actual formula from Section 1 and dividing by (5.2) gives exactly

    i_l^*=(E_l^*)^{-1} {
      v_{l−2}^*s_{l−2}^*
      + [(1+2d_{l−2})/(2d_{l−2})] A_l v_{l−2}^*s_l^*
      + [(1+2d_l)/(2d_{l−2})] B_l A_l v_l^*s_l^*
      + [(1+d_l)/d_{l−2}] B_l A_l A_{l+2} v_l^*s_{l+2}^*
      + [ξ^{2l−4}/(4C d_{l−2}(2l−5)(2l−3))] v_{l−2}^*J_{l−2}(a)
      + [B_l A_l ξ^{2l}r_l/(4C d_{l−2})] v_l^*J_l(a)
    }.                                                       (5.3)

For example the two source terms follow from

    j_{l−2}^{id}(a)/s_{l−2}^{id}
        =ξ^{2l−4}/[C(2l−5)(2l−3)],
    j_l^{id}(a)/s_{l−2}^{id}=A_l ξ^{2l}r_l/C,

where j_l^{id}(a)=a^l/D_{l+1}. This checks the factor 1/4 in both terms. The preceding four terms retain the exact coefficients in Q_v. No inverse of the full infinite M33 matrix appears in (5.3).

Every rational coefficient displayed in (5.3) is bounded at infinity. The coefficients other than that of the first term tend to zero (the two last terms also retain their positive geometric factors). Sections 2–4 therefore prove

    i^*∈S,   lim i_l^*=1.                       (5.4)

This is a whole-symbol assertion; its proof is not inferred from the pointwise first asymptotic of I_l.

To pass to the actual first-radiation boundary coefficients, put

    R_l=g_{a,l+2}/g_{a,l}
       =χ_a^6 [d_l/d_{l−2}]
         /[(2l−5)(2l−3)²(2l−1)²(2l+1)].        (5.5)

It is a bounded rational factor tending to zero. Exact identities give

    w_{a,l}^0/g_{a,l}=i_l^*+R_l i_{l+2}^*=:h_{a,l},
    w_{b,l}^0/g_{b,l}=V_l h_{a,l}
       +[E B_l A_l/(2d_{l−2}ξ²)]v_l^*
                       [s_l^*+A_{l+2}s_{l+2}^*]=:h_{b,l}.     (5.6)

The extra rational prefactor in the second line is O(l^{−7}). Thus h_a,h_b∈S and both tend to 1.

**Actual-symbol theorem.** For each R=a,b and each δ∈(0,1), there is a finite real signed measure μ_{R,δ} on [δ,1] and a real sequence ε_{R,δ,l} such that, throughout the actual tail,

    w_{R,l}^0=g_{R,l}[∫ x^l dμ_{R,δ}(x)+ε_{R,δ,l}],
    |ε_{R,δ,l}|≤C_{R,δ}δ^l.                   (5.7)

The atom at x=1 has mass exactly 1. In a neighborhood of 1 the rest of the measure has a real-analytic density. All other atoms are at finitely many positive points strictly below 1. The same conclusion holds with I_l and g_{a,l}. This theorem includes the exact normalized j/y quotient, shifts, products, standing source term, and neighboring difference inverse; it is not an arbitrary allowed symbol model.


# Carrying text: Actual first endpoint densities

# Exact first endpoint densities of the actual normalized symbols

This companion uses the exact definitions and full local Mellin algebra of `ACTUAL_BESSEL_SYMBOLS_v2.md` (and its wording/corollary successor `_v3`). It is a sequence/density calculation. It does not infer a reflected asymptotic merely from a coefficientwise expansion.

If z∈M has limit c and local Laplace density ρ, then for any fixed L>0 integration by parts, with the bounded derivative on [0,L], gives

    z_l=c+ρ(0)/l+O(l^{-2}).                     (1)

For z∈S the terms r^l with r<1 are exponentially small, and (1) holds with the endpoint density of its r=1 part. Thus its coefficient of 1/l is exactly the signed Mellin density at x=1. It is not an untracked asymptotic-error parameter.

The complete normalized Bessel densities in Section 3 give

    U_l(R)=1+R²/(4l)+O(l^{-2}),
    J_l(R)=1−R²/(4l)+O(l^{-2}).                 (2)

At y=0, multiplication of two symbols adds their first density values when both limits are 1, inversion negates that value, and any fixed integer shift leaves it unchanged. These facts follow directly from the convolution and Volterra formulas, since the convolution density vanishes at y=0.

Let D=b²−a². In the notation of the full proof, the actual first endpoint values are therefore

| Normalized symbol with limit 1 | Density at x=1, equivalently coefficient of 1/l |
| --- | --- |
| V_l=U_l(b)/U_l(a) | D/4 |
| E_l^*=(V_{l−2}−ξ²V_l)/(1−ξ²) | D/4 |
| B_l^*=J_l(b)−ξ^{2l+1}V_lJ_l(a) | −b²/4 |
| v_l^*=B_l^*/U_l(a) | −(a²+b²)/4 |
| s_l^*=[B_{l−2}^*+b²r_lB_l^*]/E_l^* | (a²−2b²)/4 |
| i_l^*=I_l/g_{a,l} | (a²−4b²)/4 |
| h_{a,l}=w_{a,l}^0/g_{a,l} | (a²−4b²)/4 |
| h_{b,l}=w_{b,l}^0/g_{b,l} | −3b²/4 |

Here is the full order check in the only nontrivial row. The second term in the braces of exact formula (5.3) is O(l^{-2}), the third O(l^{-6}), the fourth O(l^{-8}), and the last two are polynomially bounded times ξ^{2l}. Therefore only v_{l−2}^*s_{l−2}^*/E_l^* contributes to the first endpoint density. Its value is

    −(a²+b²)/4+(a²−2b²)/4−(b²−a²)/4
      =(a²−4b²)/4.

The exact ideal ratio R_l in (5.5) is O(l^{-6}); consequently passing from i^* to h_a changes no first density. The extra term in the second line of (5.6) is O(l^{-7}). Multiplication by V adds D/4, giving the h_b value −3b²/4. The rational factor d_{l−2} is already part of the exact ideal g; it has not been expanded a second time.

There is an exact matching first density in the other outer sequence appearing in the source's plane/radiation comparison. Set

    f_{b,l}^0=ν_l(s_l^0+s_{l+2}^0),
    f_{b,l}^{id}=ξ^{l+1} Cβ^l/D_{l−1},
    J_{b,l}^0=1/[b² y_l(b)²],
    J_{b,l}^{id}=b^{2l}/D_l².

Then

    f_{b,l}^0/f_{b,l}^{id}
       =V_l[s_l^*+A_{l+2}s_{l+2}^*]
       =1−b²/(4l)+O(l^{-2}),
    J_{b,l}^0/J_{b,l}^{id}=U_l(b)^{-2}
       =1−b²/(2l)+O(l^{-2}).

Their product has first density −3b²/4, exactly the same as w_{b,l}^0/g_{b,l}. Each normalized sequence also belongs to the full positive-support local Mellin class; this equality is therefore an equality of actual endpoint densities. It does not assert equality of the complete symbols or cancellation of a completed angular load. The angular conversion, differentiated operators, and final two-radius/# contrast require their own analysis.

All displayed expansions follow from exact local densities with O(l^{-2}) remainders and the retained geometric terms. No numerical samples, native verdict, or arbitrary O(1/l) sequence is used.



# Carrying text: Exact standing normal derivative symbol

# Exact standing DtN symbol from a spherical recurrence

Independent supplementary proof, final_scope_audit, GPT-6 Astra/ultra.
This discharges the mu-symbol premise in the angular-closure proof
without differentiating a localized asymptotic remainder in radius.
It does not change any frozen source or supply an obstacle theorem.

Fix a real R>0 and wavenumber one. Let y_l be the spherical Neumann
function and define D_l=(2l-1)!! and

    U_l(R)=-R^(l+1)y_l(R)/D_l.

Use the complete actual Bessel-symbol result: the sequence U_l belongs
to the real localized Laplace class M with limiting constant one.
Here membership means that one real-entire density rho gives, for
every fixed L>0,

    z_l=c+integral_0^L rho(y)e^(-ly)dy+O_L(e^(-Ll)).

The supplied complete class proof establishes closure under fixed
shifts, products, and inverses when c is nonzero, with the full integer
remainder and a consistent density on every finite interval. The
following argument uses precisely these operations, not a formal
coefficient expansion. Since U_l tends to one, y_l(R) is nonzero for
all sufficiently large l.

For that tail define mu_l=y_l'(R)/y_l(R). The exact spherical recurrence
and the ratio of the two normalizations give

    y_l'(R)=y_(l-1)(R)-(l+1)y_l(R)/R,
    mu_l+(l+1)/R=y_(l-1)(R)/y_l(R)
       = [D_(l-1)/D_l] R U_(l-1)(R)/U_l(R)
       = R/(2l-1) U_(l-1)(R)/U_l(R).                    (1)

The minus signs in both normalized y functions cancel; there is no
extra minus sign or power of R. The recurrence also follows directly
from differentiating the usual spherical finite formula; equivalently
it is the y instance of the standard spherical derivative recurrence
[DLMF 10.51.2](https://dlmf.nist.gov/10.51.E2), whose containing HTML
page was opened and the displayed formula and n>=1 range checked in
this review. The tail here lies within that range.

The ratio U_(l-1)/U_l is in M and has constant one. The rational factor
R/(2l-1) has zero constant and exact density

    rho_R(y)=(R/2)exp(y/2),

because its full Laplace integral equals R/[2(l-1/2)] for l>1/2.
Restricting that integral to [0,L] leaves exactly an O_L(e^(-Ll))
remainder. Product closure therefore shows

    M_l:=mu_l+(l+1)/R is in M,
    its atom is zero, and its density at zero is R/2.    (2)

Indeed the density of the product is rho_R plus the convolution of
rho_R with the zero-constant part of the ratio; that convolution
vanishes at zero. No information about a radial derivative of the
original U density is needed.

For any fixed integer j, shifting M_l to M_(l+j) multiplies its
density by exp(-jy). Its value at zero remains R/2. Consequently for
fixed j,k the difference M_(l+j)-M_(l+k) has zero atom and density
value zero, together with the full local representation. In particular

    mu_l-mu_(l+2)=2/R + (M_l-M_(l+2)),

and the bracket has zero atom and first density zero. Multiplication
by 2/(2l+3) therefore gives zero atom and first density 2/R. This is
exactly the h=0 D-commutator value used in the angular proof. Statements
about larger shifts in its summed tails use the same shift formula,
whose complex-disk norm costs exp(|j|L), as recorded there.

All assertions concern the eventually nonzero tail. Fixed finite
exceptions are assigned the real conventions already specified in the
standing model. Such alterations do not affect M membership, and a
finite alteration of the diagonal mu changes the associated angular
functions by finite polynomials. No division is made at a finite
zero of y_l, and no extra nonresonance assumption has been introduced.

The complete dependency for M and U is ACTUAL_BESSEL_SYMBOLS_v3.md,
SHA256 9a448911dc743c859db28158b2dd1c2f57b93148ec1c3ec35baa762aa7e40968.
The recurrence and normalization yield all new assertions (1)-(2)
above; no native verdict, numerical truncation, or additional
formalization is used.


# Carrying text: Full angular conversion and signed commutator tails

# Full angular conversion of the actual first-radiation load

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
New mathematical work; no frozen source is modified. The local-symbol
statements below are proved here. Their sector consequences explicitly
use the separate complete ideal-Watson and completed-transfer proofs.
No verifier verdict is a premise. This is an auxiliary calculation for
the prescribed M33 first-order solution, not the unrestricted physical
obstacle-uniqueness theorem.

## 1. Definitions and the precise symbol algebra

Write D_l=(2l-1)!!, d_l=l(l-1)/(2(2l+1)), p_l=(-i)^l. A symbol in M
has, for every L>0, the representation

    h_n=c+integral_0^L rho(y)exp(-ny)dy+O_L(exp(-Ln)),            (1.1)

where the same real-entire rho works for every L. S is the finite sum
of r^n M symbols, 0<r<=1. The full Bessel-symbol proof proves the closure
under products, fixed shifts, and inverses of M symbols with nonzero
limit by actual finite-interval convolution and Volterra inversion.
Only those operations, and the normally convergent sums established
below, are used. A rational function bounded at infinity is in M;
1/(n+c) has density exp(-cy). If a proper rational function is O(n^-m),
its density has zero derivatives of orders 0 through m-2 at zero.
This follows either by its exact Laplace integral or partial fractions.

All formulas concern sufficiently large n. Finite exceptional indices
are assigned their prescribed actual values. A finite alteration of
an angular expansion contributes an angular polynomial, retained in
every entire function below. In particular no small-index Bessel zero
is divided out.

For the actual standing coefficients, at each R=a,b put

    f_l=f_l^id H_l,  f_l^id=A z^l/D_(l-1),  H in S, H_l -> 1,
    (A,z)=(C,b^2/a) at a, and (C xi,b) at b.                  (1.2)

Here xi=a/b and C=xi/[2b^2(1-xi^2)]. The full real Bessel-symbol formulas
give (1.2), including its geometric terms. Also

    J_l^0=R^(2l) U_l(R)^(-2)/D_l^2,
    mu_l=-(l+1)/R+M_l,  M_l=(partial_R U_l(R))/U_l(R) in M.   (1.3)

The local density defining U is entire jointly in y and R on compact
positive-R sets; differentiating its displayed convergent series and
the complete beta-tail bounds proves (1.3). Thus the limiting constant
of M is zero. Shifting M by any two fixed indices preserves its first
density value. The difference M_(n+j)-M_(n+k) therefore has density
zero at y=0. We will also use the uniform shifted density e^(-jy)rho(y).

The actual radiation coefficients are

    w_l=g_l h_l,  g_l=gamma d_(l-2) chi^(3(l-2))
                           /[D_(l-3)D_(l-2)D_(l-1)],       (1.4)

where h in S, h_l -> 1. At a, chi^3=b^4/a and
gamma=2bC/(1-xi^2); at b, chi^3=b^3 and gamma_b=xi^3 gamma_a.
The exact first density of h_b is -3b^2/4. The exact first density
of U_l(b)^(-2) H_l at the outer sphere is also -3b^2/4. These two
equalities are proved by the eight-row density calculation in
FIRST_ENDPOINT_COEFFICIENTS.md, rather than inferred from an allowed
O(1/l) perturbation.

## 2. A summation fact with the entire remainder

We will form infinite sums of shifted S symbols multiplied by proper
rational functions. Here are the bounds justifying every such sum used
below, including its exponentially small integer error.

A product of m factors 1/(n+c_j), with real c_j>=-1 and |c_j|<=C(r+1),
has an inverse-Laplace density bounded on |y|<=L by

    exp(C(r+1)L) L^(m-1)/(m-1)!,                           (2.1)

and on y>=0 by exp(y)y^(m-1)/(m-1)!. Indeed each density is exp(-c_j y),
and convolution along the segment from 0 to y has simplex volume
|y|^(m-1)/(m-1)!; along that segment the sum of the absolute lengths is
|y|. This is why the exponent in (2.1) is O(rL), not O(r^2 L).
The bounded rational prefactors below are products of a fixed number
of expressions 1+O(r)/(n+c), with c>=-1. Their atoms and density norms
introduce only a fixed polynomial in r and an exp(C(r+1)L) factor.
Shifting a fixed S symbol by 2r multiplies its density by exp(-2ry)
and its atom by a number at most one for every positive geometric
summand. The bounds on complex disks again cost exp(2rL); on the real
interval they cost no such exponential.

Consequently a series with r-th rational density of degree m>=r,
coefficient at most K^r/r!, and the bounds just stated converges
normally on every complex y disk. The same is true without 1/r!
when m>=2r. Polynomial multiplicities in r do not matter. The sums
are real entire. If all summands are proper of order at least m0,
their summed density has zero derivatives through m0-2.

For completeness, these conclusions also preserve the O(exp(-Ln))
error in (1.1), not just a formal density. Fix L and take n>=N>2.
On the positive line each m-fold rational kernel has integral against
exp(-Ny) at most (N-1)^(-m). Its part y>=L against exp(-ny) is at most

    exp(NL) exp(-nL) (N-1)^(-m).                          (2.2)

The same estimate, with a fixed polynomial in r, holds for the stated
rational prefactors. In multiplying by a shifted S symbol, use its
actual representation on [0,L]. The error is at most
C_L exp(-Ln)exp(-2rL) times the bounded rational coefficient; the
convolution part crossing total length L is bounded by (2.2) times
the bounded density on [0,L]. Finite geometric summands are handled
separately. Choose N large enough that K/(N-1)^2<1 whenever the
1/r! is absent. Summing all these absolute errors gives C_L exp(-Ln).
The compact-disk density sums agree for all L, so this proves the full
local representation. The same argument covers a second index s<=r,
provided the remaining denominator count is at least 2r and the number
and prefactor norms of the s-summands are polynomial times K^r.

## 3. Exact conversion from Legendre to ordinary Taylor coefficients

The finite Legendre formula gives, for n,r>=0,

    [t^n]P_(n+2+2r)'' / [t^n]P_(n+2)''
                 =(-1)^r (n+5/2)_r/r!,
    [t^n]P_(n+2r) / [t^n]P_n
                 =(-1)^r (n+1/2)_r/r!,
    [t^n]P_(n+2)'' / [t^n]P_n=(2n+1)(2n+3).              (3.1)

The phases p_(n+2r)/p_n or i^(n+2r)/i^n supply a second (-1)^r.
Thus the lower angular terms have the nonalternating conversion factors
in (3.1), while any alternating sign in a radial tail below is retained.

For (1.4), write n=l-2. Its exact shifted ideal ratio is

    g_(n+2+2r)/g_(n+2)
       =(chi^6/64)^r (d_(n+2r)/d_n)
         /[(n-1/2)_(2r)(n+1/2)_(2r)(n+3/2)_(2r)].       (3.2)

The ratio of d's is exactly

    (1+2r/n)(1+2r/(n-1))(1-2r/(n+2r+1/2)).              (3.3)

In multiplying (3.2) by (n+5/2)_r/r!, cancel the numerator with
(n+3/2)_(2r). For r>=1 the remaining denominator has 5r linear
factors, namely the first two Pochhammers in (3.2), the factor
n+3/2, and (n+r+5/2)_(r-1). Section 2 applies. Hence the exact ordinary
Taylor symbol for W# differs from h_(n+2) by an S symbol whose density
vanishes to order four at zero. In particular that angular correction
is O(n^-5), with a complete local Mellin representation and full
geometric error, not an arbitrary O(n^-5) sequence.

For the A1 standing series (1.2), the corresponding exact factor is

    (z^2/4)^r (n+5/2)_r/[r!(n+3/2)_(2r)].               (3.4)

After the same cancellation there are r denominator factors. Section 2
applies with its 1/r!, proving that the exact ordinary Taylor symbol
is in S with atom 1. Its principal Taylor function is

    -A z^2 [2(-izt)+3] exp(-izt).                       (3.5)

Equivalently the exact standing function is, for every sufficiently
small fixed delta>0, a finite signed Mellin integral of polynomial
carriers of the form P_q(t)exp(-izqt), delta<=q<=1, plus an entire
error bounded by C_delta(1+|t|)^M exp(z delta |t|). The atom at q=1
in the coefficient symbol has mass 1, and the remaining endpoint
density is analytic. Equation (3.5) therefore gives

    K_R^0(t)=2i A z^3 t exp(-izt)[1+O(1/t)]             (3.6)

uniformly in every closed sector with Re(-izt)>=c|t|. This is the
ordinary complex Laplace endpoint estimate on a finite interval:
the continuous endpoint density contributes a relative O(1/|t|),
and all support separated from 1 has a strict linear exponential gap.
Choose delta below c/z before estimating the full geometric error.
On the opposite sector the same representation gives an upper bound
C_epsilon exp(epsilon |t|) for every epsilon>0. Finite polynomials
are included in these assertions.

The same argument applies to

    (G_R^0)#=sum_l (2l+1)p_l R^(l-1)U_l(R)^(-1)P_l/D_l.

Its principal Taylor function is (1/R-2it)exp(-iRt). The additional
rational factor (2n+4r+1)/(2n+1) in its r-th angular term is bounded
at infinity, and the denominator count is again r. Thus

    (G_R^0)#=-2it exp(-iRt)[1+O(1/t)]                  (3.7)

with the same full finite-Mellin representation and opposite-sector
arbitrarily small linear-type bound.

## 4. The full D commutator, including its double angular tail

The exact identities in the two angular bases are

    (1-t^2)P_l''=-l(l-1)P_l
                          +2 sum_(j<l, same parity)(2j+1)P_j,
    D_mu P_l''=2 sum_(j<l, same parity)(2j+1)(mu_j-mu_l)P_j.  (4.1)

Consider the ordinary t^n coefficient in D_mu W#. Put l=n+2h+2 and
j=n+2s, where h>=0 and 0<=s<=h. Relative to the principal t^n
coefficient of W#, its exact summand is

    (-1)^(h+s) 2(2n+4s+1)(mu_(n+2s)-mu_(n+2h+2))
       /[(2n+1)(2n+3)] * (n+1/2)_s/s!
       * [g_(n+2h+2)/g_(n+2)] h_(n+2h+2).              (4.2)

The h=0 summand is

    [2(mu_n-mu_(n+2))/(2n+3)] h_(n+2)
          =[2/(Rn)+O(n^-2)] h_(n+2).                  (4.3)

This is an actual local-symbol expansion: the linear part of mu gives
mu_n-mu_(n+2)=2/R, and its M difference has density zero at zero.

For h>=1, cancel (n+1/2)_s in (3.2). At least 6h-s>=5h denominator
factors remain. The rational prefactor in (4.2) is O(1/n), apart from
the factor mu_(n+2s)-mu_(n+2h+2), whose constant is
2(h+1-s)/R and whose density obeys the shift bounds of Section 2.
It follows that every such summand is proper of order at least 5h+1.
The additional bounded rational factors (3.3) have polynomial h bounds.
Section 2, summed over s<=h with its factor 1/s!, proves normal
convergence of the entire densities and the whole O(exp(-Ln)) tail.
Thus the exact normalized Taylor coefficient of D_mu W# is an S
symbol with atom zero and first density 2/R. No double angular tail
can change that value.

For D_mu K^0, replace the triple-factorial shift (3.2) in (4.2) by
the A1 shift z^(2h)/[2^(2h)(n+3/2)_(2h)]. Cancellation removes at most
s<=h factors (the numerator starts at n+1/2; its initial factor may
instead be absorbed in the O(1/n) prefactor). Directly cancelling its
remaining s-1 factors leaves at least h+1 factors; after the prefactor
the total proper order is at least h+1 for h>=1. At h=0 (4.3) holds.
Here the double sum needs a little more detail because its denominator
count is smaller than in (4.2). For s>=1, the first numerator factor
n+1/2 cancels the 2n+1 part of the prefactor; the other s-1 factors
cancel in (n+3/2)_(2h). The remaining proper order is 2h-s+1.
For s=0 it is 2h+1, the same formula. Thus on a complex disk the
double sum is bounded, up to polynomial h factors, by

    sum_h K_L^h sum_(s=0)^h L^(2h-s)/(s!(2h-s)!)
         <=sum_h K_L^h (2L)^(2h)/(2h)!,

which converges. For the real-line tail estimate (2.2), the analogous
inner sum is bounded by (N-1)^(-2h-1)exp(N-1); choose N large and sum
the resulting geometric series in h. This proves the entire density
and the complete exp(-Ln) remainder for this double sum as well.
The result is
the ordinary standing symbol of atom zero and first density 2/R.
In particular

    D_mu K^0/K^0=O(1/t)                                 (4.4)

on its forward carrier sector. D_mu K^0 also has a finite polynomial-
carrier Mellin representation and an arbitrarily small-type remainder
as in Section 3. This last representation, not merely (4.4), controls
products with arbitrary E7 errors under output transfer.

## 5. The full Q term and the radiation part of the plane load

The exact real smoothing identity is

    Q_J P_l''=-2l(l-1)J_l P_l
                    +2 sum_(j<l, same parity)(2j+1)(J_j+J_l)P_j. (5.1)

Set zeta^3=zR^2, and put

    q_l^id=-2l(l-1)A zeta^(3l)/(D_(l-1)D_l^2),
    Z_l=U_l(R)^(-2),
    a_(l,r)=z^(2r)/[2^(2r)(l-1/2)_(2r)],
    b_(l,r)=R^(4r)/[2^(4r)(l+1/2)_(2r)^2].             (5.2)

The full P_l coefficient of Q_J(K^0)# is i^l q_l^id k_l, with exactly

    k_l=Z_l H_l -(2l+1)/(l(l-1)) sum_(r>=1)(-1)^r
           a_(l,r)[Z_l H_(l+2r)+b_(l,r)Z_(l+2r)H_(l+2r)]. (5.3)

The first tail in (5.3) has 2r denominator factors and an additional
proper factor O(1/l); the second has 6r factors and that same prefactor.
The convergence proof of Section 2 applies without dropping (-1)^r.
The first tail starts at proper order 3 and the second at order 7.
Therefore k is in S with atom 1 and first density equal to that of
Z H. These are full tails, including the J_l B(f) and B(Jf) pieces.

Convert this complete P_l series to ordinary Taylor coefficients.
The ideal q_(n+2r)^id/q_n^id contains the rational factor
(n+2r)(n+2r-1)/(n(n-1)) and 6r linear denominator factors. The
numerator (n+1/2)_r from (3.1) cancels r of them. Section 2 applies;
the lower-angular correction starts at order 5. Thus it does not
alter the first density of k either.

Write X=i zeta^3 t/4, D=X partial_X, and

    F(X)=sum_(n>=0) X^n/[n!(1/2)_n(3/2)_n].

The exact principal Taylor kernels of W# and Q_J(K^0)# are respectively

    -gamma A4(D)F,       A4(n)=2n^4-7n^2/2+3n/2,
    -2A B4(D)F,          B4(n)=4n^4-4n^3-n^2+n.            (5.4)

For W use X=i chi^3 t/4. These polynomials follow directly from the
finite double-factorial identities; no saddle substitution is used.
At the outer sphere zeta^3=chi_b^3=b^3, and both exact normalized
ordinary symbols have atom 1 and first density -3b^2/4. Angular
corrections in this section and Section 3 have first density zero.

The principal Taylor kernel for W_R^(p,0) is

    -(2D+1)F(iR^3t/4).                                  (5.5)

Its full ordinary Taylor normalization is in S with atom 1: before
angular conversion it is J_l(R)U_l(R)^(-2), and the conversion has the
same five-factor-per-step estimate. Thus at the outer scale it is
smaller than W_b# by O(w^-3) on a one-root sector. At the inner sphere
its cubic scale is only a^3.

## 6. Sector conclusions from the full ideal Watson theorem

This section uses the complete ideal-cubic proof as a dependency. Fix
0<theta_1<theta_2<pi/2, bounded away from both endpoints, and put
t=T exp(i(pi/2+theta)), theta in [theta_1,theta_2]. For each positive
chi set X=i chi^3 t/4 with arg X=-pi+theta and w=X^(1/3).
The ideal theorem gives, uniformly also on a slightly larger closed
sector and for any fixed Mellin scaling x in [delta,1],

    F(X)=(1/(4sqrt(3))) exp(3w)w^-1
                                  [1-5/(36w)+O(w^-2)],
    D^m F=w^m F[1+m(m-3)/(6w)+O(w^-2)]                  (6.1)

for each fixed m. Its proof includes the whole angular integral and
every differentiated error; the lower angular terms cannot be replaced
by a formal complex Poisson estimate.

Here is the local-symbol passage used with (6.1). If a normalized
ordinary Taylor symbol has atom c and density value d at x=1, its
application to any fixed polynomial in D times F has expansion

    c P(D)F+d P(D)F/w+O(P(D)F/w^2),                     (6.2)

provided its leading polynomial coefficient is nonzero. To prove this,
use its exact finite-interval Mellin representation. The endpoint
integral has exponent 3w(x^(1/3)-1), with derivative w at x=1;
Taylor-expand the analytic density and the uniformly controlled
prefactor there. Complex Laplace integration gives its first term
d/w with a uniform O(w^-2) error, since Re w>=c|w|. Support bounded
away from 1 is exponentially smaller. Choose delta sufficiently small
that the absolute full geometric remainder, bounded by an ideal
positive series at delta|X|, is exponentially smaller too. Such a
choice is legitimate because (6.1) is uniform on every fixed compact
scaling interval. This proves (6.2) with all coefficient errors present.
It also applies when c=0, d!=0, by using the lower bound for the
resulting d/w term. Holomorphic Cauchy estimates on the slightly larger
sector give the required logarithmic derivative O(|t|^-2/3).

Sections 3--5 now give, with full uniform errors,

    D_R^0(W_R^0)#/(W_R^0)#=2/(R w_R)+O(w_R^-2),        (6.3)
    Q_b^0(K_b^0)#/(W_b^0)#
           =(4A_b/gamma_b)[1-1/w_b+O(w_b^-2)],         (6.4)
    W_b^(p,0)/(W_b^0)#=O(w_b^-3).                     (6.5)

For (6.4), the matching first density in (5.4) cancels exactly.
The ratio B4(D)F/A4(D)F is 2[1-1/w+O(w^-2)] by (6.1).
This is the first noncancelling correction after the leading plane/Q
cancellation; it is not obtained by replacing an alternating coefficient
error with its size. The inner Q term has scale a b^2, strictly smaller
than chi_a^3=b^4/a. All three transformed cubic functions are entire
of order at most 1/3 and have the one-root sector estimates just used.

The separate completed-transfer proof is needed before (6.3)--(6.5)
can be inserted under V. It is not permissible to factor V on products.
That final assembly is recorded separately, with every dependency and
the retained standing-times-E7 errors explicit.

# Carrying text: Compact beta proof of cubic-sector asymptotics

# Uniform cubic-sector asymptotics with the complete shifted angular kernel

Author: final_scope_audit, GPT-6 Astra/ultra, A-only continuation 008.
This is a bounded analytic result for the ideal kernel and a precise
localized-symbol corollary. It proves no actual completed N contrast or
physical obstacle pair. No native verifier is invoked by this author.

## 1. Definitions and complete claims

Let

    F(X)=sum_{n>=0} X^n/[n!(1/2)_n(3/2)_n],
    theta=X d/dX,    A_F=1/(4 sqrt(3)),
    P(n)=2n^4-(7/2)n^2+(3/2)n
        =n(n-1)(2n-1)(2n+3)/2.

Fix epsilon in (0,pi). On the closed sector

    |arg X|<=pi-epsilon,       w=X^(1/3),

use the principal cube root. All assertions below are uniform there as
|X| tends to infinity, and hold on a slightly larger open sector when
needed for differentiation. For every fixed nonnegative integer m,

    theta^m F(X)=A_F e^(3w) w^(m-1)
       [1+(-5/36+m(m-3)/6)/w+O(|w|^-2)].        (1.1)

The remainders after removal of the displayed exponential and power
are holomorphic functions of w. Every fixed j-th w derivative of the
O(|w|^-2) remainder is O(|w|^(-2-j)). In particular these are actual
asymptotic expansions, not formal solutions of a differential equation.

Now fix chi>0 and gamma>0, put D_l=(2l-1)!!,
d_l=l(l-1)/[2(2l+1)], and for l>=4 set

    g_l=gamma d_(l-2) chi^(3(l-2))
                     /[D_(l-3)D_(l-2)D_(l-1)].

For a fixed delta in (0,1) and sigma in [delta,1], define the entire
complete shifted angular kernel

    K_sigma(t)=sum_{l>=4}(-i)^l g_l sigma^l P_l''(t),
    X_sigma=-i chi^3 sigma t/4,  w_sigma=X_sigma^(1/3).

Restrict t so that |arg X_1|<=pi-epsilon. The same branch defines all
w_sigma=sigma^(1/3)w_1. Uniformly in sigma in [delta,1],

    K_sigma(t)=-2 gamma sigma^2 A_F e^(3w_sigma)w_sigma^3
                       [1+19/(36w_sigma)+O(|w_sigma|^-2)].    (1.2)

The exact sum of the leading Taylor monomials of all P_l'' is

    Ktilde_sigma(t)=-gamma sigma^2 P(theta)F(X_sigma).        (1.3)

It is only a comparison, not the full angular kernel. We prove the
stronger angular error

    K_sigma/Ktilde_sigma=1+O(|w_sigma|^-5).       (1.4)

Both denominators in these ratios are nonzero for all sufficiently large
t in the stated sector. For every fixed m, (t d/dt)^m K_sigma has (1.2)
with w_sigma^3 replaced by w_sigma^(m+3) and the first correction replaced by

    19/36 + m(m+5)/6.                           (1.5)

Normalized remainder derivatives have the same Cauchy bounds as above.
In particular K_sigma'/K_sigma=O(|t|^-2/3), uniformly in sigma.

The exact scaling ratio, still for the complete angular kernel, is

    K_sigma(t)/K_1(t)
       =sigma^3 exp(3w_1(sigma^(1/3)-1))
          [1+19/(36w_1)(sigma^(-1/3)-1)+O(|w_1|^-2)].       (1.6)

Consequently, for every fixed delta, there are c,C>0 such that

    |K_sigma/K_1|<=C exp(-c |t|^(1/3)(1-sigma)),
    |K_1(t)|>=c |w_1|^3 exp(3 Re w_1),

uniformly on the same sector and delta<=sigma<=1. The constants may
depend on epsilon,delta,chi,gamma. In particular no estimate on an
unassumed smaller scaling interval is needed. One may first choose any
sufficiently small fixed delta, then use these estimates on that interval.

The negative-imaginary Stokes ray for K is excluded. For K#(t)=K(-t),
replace X_sigma by +i chi^3 sigma t/4. This gives exactly the reflected
one-root sector used for W# in the working actual-contrast calculation.

## 2. Exact compact beta representations

For a,b>0 let Beta(a,b) denote the probability measure with density
u^(a-1)(1-u)^(b-1)/B(a,b) on (0,1). Its nth moment is
(a)_n/(a+b)_n, by the elementary beta integral. Define

    B_*(X)=sum_{n>=0} X^n/[n!(1/3)_n(2/3)_n].

The elementary product identity
(3n)!=3^(3n)n!(1/3)_n(2/3)_n proves

    B_*(X)=(1/3) sum_{omega^3=1} exp(3 omega X^(1/3)).        (2.1)

The right side is single-valued entire: only powers divisible by three
survive its exponential series.

Let U_1,U_2 be independent beta variables with parameters
(1/3,1/6) and (2/3,5/6). Taking their moments in (2.1) gives exactly

    F(X)=E B_*(X U_1 U_2).                     (2.2)

All such series converge locally uniformly, so this identity follows
by termwise integration against finite probability measures.

For the complete angular kernel introduce an independent
U_3~Beta(1,1/2), and put

    P_7(n)=n(n-1)(2n-1)(n+1)(n+2)(n+3)(n+4)/48,
    H(Z)=P_7(Z d/dZ) E B_*(Z U_1 U_2 U_3).

Let dmu(u)=8(1-u^2)^(3/2)du/(3pi), -1<=u<=1. It is a probability
measure with even moments (1/2)_r/(3)_r. Expanding its generating
function, or comparing these moments, gives the exact polynomial identity

    P_(n+2)''(t)=3(5)_n/n!
                    integral [t+u sqrt(t^2-1)]^n dmu(u).    (2.3)

Its odd moments vanish, so the expression is independent of the square
root and polynomial even at t=+/-1. Indeed the generating calculation
uses (5)_(2r)(1/2)_r/[(2r)!(3)_r]=(5/2)_r/r! and produces
3 C_n^(5/2)(t), which equals P_(n+2)''.

The coefficient identity

    d_n(2n-1)(5)_n/(1/2)_n
                  =P_7(n)(1)_n/(3/2)_n,
    D_(n-1)D_n D_(n+1)
                  =8^n(1/2)_n^2(3/2)_n/(2n-1)

then gives, with all l>=4 terms and all lower angular powers retained,

    K_sigma(t)=-3 gamma sigma^2 integral
       H(-i chi^3 sigma[t+u sqrt(t^2-1)]/8) dmu(u).          (2.4)

The zeros of P_7 at n=0,1 remove exactly the two absent initial terms.
The factor sigma^2 comes from l=n+2. The sign comes from
(-i)^(n+2)=-(-i)^n. This verifies every scaling and phase in (2.4).

Replacing sqrt(t^2-1) by t in (2.4) retains just the leading monomial
of each P_l''. That leading coefficient times the three factorial
denominators is exactly

    4^-n P(n)/[n!(1/2)_n(3/2)_n].

Thus the replaced integral is precisely (1.3). Section 5 below estimates
the difference from the original complete angular integral; it is not
silently set to zero.

## 3. A uniform complex endpoint calculation for F

Write w=|w|e^(i alpha). Our sector gives
|alpha|<=pi/3-epsilon/3. Hence Re w>=c_epsilon|w|>0. There is also
g_epsilon>0 such that for omega!=1,

    Re w-max(0,Re(omega w))>=g_epsilon|w|.       (3.1)

For example one may use the minimum of cos((pi-epsilon)/3) and
sqrt(3)sin(epsilon/3). Thus in (2.2) the two other root integrals are
exponentially small relative to e^(3w) times any fixed inverse power
of w. This uses their complete compact integrals, not an alternating
sum estimate. Fixed derivatives introduce only polynomial factors.

For the omega=1 term let v_j=1-U_j. Its exponent is
3w[(1-v_1)(1-v_2)]^(1/3). The beta endpoint parameters are
b_1=1/6,b_2=5/6, with b_1+b_2=1; the other parameters are
a_1=1/3,a_2=2/3. Put L=v_1+v_2. On L<=eta for fixed small eta,

    3[(1-v_1)(1-v_2)]^(1/3)
       =3-L+Q_2(v)+O(L^3),
    Q_2(v)=(-v_1^2-v_2^2+v_1 v_2)/3,

and the non-power part of the beta density is

    (1-v_1)^(a_1-1)(1-v_2)^(a_2-1)
       =1+(1-a_1)v_1+(1-a_2)v_2+O(L^2).

These Taylor bounds have fixed constants. Choose eta so small that
the absolute correction C|w|L^2 is at most half the damping
c_epsilon|w|L. Taylor's exponential remainder then bounds the omitted
integrand after removing e^(3w-wL) by

    C[L^2+|w|L^3+|w|^2L^4]
                       exp(C|w|L^2).

Multiplication by v_1^(b_1-1)v_2^(b_2-1) and integration gives an
absolute error at most C e^(3 Re w)|w|^(-b_1-b_2-2)
=C e^(3 Re w)|w|^-3. To see this without a formal rescaling, use
the bound exp(-c_epsilon|w|L/2), integrate each monomial on the
positive quadrant, and apply the real gamma integral. All the errors
listed have exactly the required extra two inverse powers.

The omitted portion L>eta of the original compact integral is
exponentially small: [(1-v_1)(1-v_2)]^(1/3) is uniformly less than
one there, and the beta density is integrable. Extending the retained
monomial Laplace integrals to the whole positive quadrant also changes
them by exponentially small terms. The complex gamma integral, valid
for Re w>0, evaluates these retained integrals exactly.

The leading coefficient is

    A_F=Gamma(1/2)Gamma(3/2)/[3 Gamma(1/3)Gamma(2/3)]
       =1/(4 sqrt(3)).

For completeness the last simplification follows from the Gaussian
gamma value, its recurrence, and
Gamma(1/3)Gamma(2/3)=B(1/3,2/3)=3 integral_0^infinity (1+s^3)^-1 ds
=2pi/sqrt(3), obtained by partial fractions. The beta-gamma identity
itself follows by the positive change of variables in the double gamma
integral. No asymptotic constant is fitted to numerical values.

The linear density terms contribute

    [(1-a_1)b_1+(1-a_2)b_2]/w=7/(18w).

The exponent correction contributes

    [-b_1(b_1+1)-b_2(b_2+1)+b_1 b_2]/(3w)
       =-19/(36w).

Their sum is -5/(36w). Including (3.1) proves the actual uniform
expansion

    F(X)=A_F e^(3w)w^-1[1-5/(36w)+O(|w|^-2)].   (3.2)

## 4. Derivatives and polynomial theta operators

The normalized remainder in (3.2), as a function of w, is holomorphic
on the open sector. Apply the same proof with epsilon/2 instead of
epsilon. Around each sufficiently large w in the smaller sector, a
disk of radius c|w| stays in the larger one and has |w'| comparable
to |w|. Cauchy's formula therefore gives

    R^(j)(w)=O(|w|^(-2-j))

for every fixed j, where R is the normalized remainder in (3.2).
This is why differentiating the expansion is valid; no derivative
estimate is inferred solely from a bound on one ray.

Since theta=(w/3)d/dw, applying it to
e^(3w)w^p[1+b/w+O(w^-2)] gives

    e^(3w)w^(p+1)[1+(b+p/3)/w+O(w^-2)].

Starting from p=-1 and b=-5/36 and iterating proves (1.1). For a
fixed polynomial Q(theta)=q_m theta^m+q_(m-1)theta^(m-1)+... with
q_m nonzero, this also proves

    Q(theta)F=A_F q_m e^(3w)w^(m-1)
      [1+(-5/36+m(m-3)/6+q_(m-1)/q_m)/w+O(w^-2)].            (4.1)

For m=0 the formula is interpreted directly without q_(-1).
In particular theta^3 F/theta^4 F=1/w+O(w^-2), and

    [4theta^4-4theta^3-theta^2+theta]F
        /[2theta^4-(7/2)theta^2+(3/2)theta]F
            =2[1-1/w+O(w^-2)].                  (4.2)

All denominators are nonzero for sufficiently large w in the sector
by their nonzero leading asymptotic. These are ideal polynomial-kernel
ratios only; (4.2) by itself asserts no identity for an actual angular
Q or D transform.

## 5. Full angular error: relative O(w^-5)

It suffices to compare (2.4) with the same integral having sqrt(t^2-1)
replaced by t. Let

    q(t)=sqrt(1-t^-2),
    s=(1+u)/2,   s_t=(1+u q(t))/2,
    X=X_sigma,  w=X^(1/3),  V=U_1 U_2 U_3.

For |t|>2 use the branch q(t)=1+O(t^-2). On u>=0, s>=1/2 and

    s_t/s=1+O(t^-2),
    w V^(1/3)(s_t^(1/3)-s^(1/3))
                        =O(|w||t|^-2 V^(1/3))              (5.1)

uniformly. All fractional powers of s_t are taken by their continuation
from positive s, which is legitimate in this small relative neighborhood.

There is a fixed degree-seven polynomial Pi_7 such that

    P_7(Z d/dZ)exp(3 omega Z^(1/3))
       =Pi_7(omega Z^(1/3))exp(3 omega Z^(1/3)).

Using (5.1) and the elementary derivative bound for this polynomial
times an exponential, its change under s->s_t is bounded by

    C |t|^-2 (1+|w|)^8
       exp(3 Re(omega w)(sV)^(1/3)+C|w||t|^-2).             (5.2)

This bound is valid also when V=0, by continuity, with no inverse
power of a beta variable.

For the main root, the compact positive comparison integral satisfies

    E integral exp(3 Re w (sV)^(1/3)) dmu(u)
                         <= C e^(3 Re w)|w|^-4.             (5.3)

Here s=(1+u)/2 has Beta(5/2,5/2) distribution. Together with U_1,
U_2,U_3, its four upper-endpoint parameters sum to
5/2+1/6+5/6+1/2=4. An elementary bound proves (5.3): for four
numbers in [0,1], 1-(product)^(1/3) is at least one twelfth the sum
of their deficits from one. Each beta integral against
exp(-c|w|(1-U)) is O(|w|^-b), where b is its upper-endpoint
parameter. On U<=1/2 use exponential decay and integrability; on
U>=1/2 use the ordinary gamma integral. This proves the full bound,
including all ends of all compact probability integrals.

Integrating (5.2) for omega=1 and u>=0 therefore gives an error
at most C |t|^-2 |w|^4 e^(3 Re w). For omega!=1, (3.1) makes
the complete integral exponentially smaller, even with its polynomial
prefactors. The harmless factor exp(C|w||t|^-2) is uniformly bounded.

It remains to justify the whole u<0 part, since (5.1) cannot be used
relatively near u=-1. Define h(Z)=3 max_{a^3=Z} Re a. The exact
three-root representation gives

    |H(Z)|<=C(1+|Z|)^(7/3) exp(h(Z)).

Moreover h(Z+eta)<=h(Z)+3|eta|^(1/3): for any root a of Z+eta,
the product of its distances from the three roots of Z has modulus
|eta|, so one distance is at most |eta|^(1/3). This proves the
inequality without a branch hypothesis.

On u<0, 0<=s<1/2 and s_t=s+O(t^-2). Thus

    h(X s_t)<=3 Re w 2^(-1/3)+C|w||t|^(-2/3).

The last term is O(|w|^-1), uniformly for sigma in [delta,1], since
|t| is a fixed positive multiple of |w|^3/sigma. Both the original
and replaced u<0 integrals are consequently exponentially smaller
than e^(3 Re w) times any fixed power of w. No near-zero angular
endpoint has been omitted.

Combining the two u regions, and the prefactor in (2.4), proves

    |K_sigma-Ktilde_sigma|
       <= C sigma^2 |t|^-2 |w|^4 e^(3 Re w)
             +exponentially smaller terms.                 (5.4)

By (4.1), |Ktilde_sigma| is bounded below by a positive constant
times sigma^2 |w|^3 e^(3 Re w). Since |t|^-2 |w|=O(|w|^-5)
uniformly for sigma in [delta,1], (1.4) follows. Applying the larger-
sector Cauchy argument to the normalized error also proves its fixed
derivative bounds O(|w|^(-5-j)). This completes the necessary full
angular justification; a bound obtained by absolute summation at |t|
alone would not have given (5.4) in the reflected sector.

## 6. Complete kernel asymptotics, derivatives and scaling ratio

In P(theta), the leading coefficient is two, there is no theta^3 term,
and m=4 in (4.1). Its first correction is
-5/36+4(4-3)/6=19/36. Equations (1.2) and (1.4) follow, and the
relative angular error is much smaller than the two displayed inverse
powers needed here.

For fixed sigma, t d/dt=(w_sigma/3)d/dw_sigma. The normalized
derivative bound in Section 5 and the same induction as Section 4,
now starting with p=3, give (1.5). In particular

    (t K_sigma')/K_sigma
             =w_sigma+1-19/(108w_sigma)+O(|w_sigma|^-2).

Every fixed ordinary derivative has
K_sigma^(m)/K_sigma=O(|t|^(-2m/3)); this also follows by expressing
t^m d^m/dt^m as the falling-factorial polynomial in t d/dt.
The corresponding leading ordinary-derivative expansion is

    K_sigma^(m)/K_sigma
       =t^-m w_sigma^m
                [1+m(4-m)/(3w_sigma)+O(|w_sigma|^-2)].       (6.1)

All constants remain uniform for sigma in [delta,1]. If fixed scaling
derivatives are needed, the same bounds hold in a sufficiently small
complex neighborhood of that interval: keep sigma away from zero and
its argument small enough that X_sigma stays in a slightly larger
admissible sector. Cauchy's formula then gives fixed scaling derivatives
of the normalized remainders. No estimate is asserted at sigma=0.

Taking the quotient of (1.2) at sigma and one gives (1.6). Its bracket
is uniformly bounded and tends to one; sigma^3<=1, and

    1-sigma^(1/3)
       =(1-sigma)/(1+sigma^(1/3)+sigma^(2/3)) >= (1-sigma)/3.

Together with Re w_1>=c_epsilon|w_1|, this proves the uniform
exponential ratio bound in Section 1. The lower bound for K_1 follows
directly from its nonzero leading term. These statements hold for
every fixed delta in (0,1), so they supply the same-cutoff interface
required by the complete actual-symbol theorem on every fixed closed
subsector away from its Stokes ray.

## 7. First endpoint-density correction for a localized symbol

The following general corollary records exactly how much of the result
can be passed through the already supplied positive-support symbols.
It is not a completed quadratic-load theorem.

Suppose real coefficients c_l satisfy, for every sufficiently small
fixed delta>0,

    c_l/g_l=integral_[delta,1] sigma^l dmu_delta(sigma)
                       +O_delta(delta^l),

where mu_delta is a finite signed measure, has an atom of mass one
at sigma=1, and has a C^1 density rho(sigma) in a fixed neighborhood
of one, consistent across cutoffs. Assume the remainder away from that
neighborhood is a finite measure with support separated from one.
Allow any fixed finite angular polynomial, and put

    W(t)=sum_{l>=4}(-i)^l c_l P_l''(t)+that polynomial.

Then on every sector in Section 1,

    W(t)/K_1(t)=1+rho(1)/w_1+O(|w_1|^-2).       (7.1)

The normalized remainder has the same fixed derivative bounds. If a
further entire error bounded by C exp(A(1+|t|)^p), 0<=p<1/3, is added
to W, (7.1) and those derivative conclusions remain true.

The coefficient assumption for any one fixed delta bounds |c_l/g_l|
uniformly for large l. Thus W is entire by the factorial denominators.
The absolute form of (2.4), valid for every complex t, bounds both W
and K_sigma by C(1+|t|)^M exp(A(1+|t|)^(1/3)) for fixed constants.
Indeed |t+u sqrt(t^2-1)|<=2|t|+1 and the exact three-root formula
bounds H(Z) by C(1+|Z|)^(7/3)exp(3|Z|^(1/3)). This gives a global
order-at-most-one-third bound, not just a bound on the selected sector.
The permitted smaller-order entire addition preserves this global bound.

Here is the proof with the complete coefficient error retained. The
absolute angular series for O(delta^l)g_l is bounded by the positive
version of (2.4), at argument chi^3 delta(2|t|+1)/8. Consequently its
growth is at most a polynomial times
exp(3 delta^(1/3)|w_1|+o(|w_1|)). Choose delta so small that
delta^(1/3)<c_epsilon/2, using the slightly larger sector required
for derivatives if necessary. This error and the finite polynomial
are then exponentially small relative to the proved lower bound
for K_1. The choice is legitimate because the symbol representation
and the kernel ratio are available for every such fixed delta.

Interchanging the remaining finite measure and entire series on
compact t sets is justified by absolute convergence. Its atom gives
one exactly. On any closed interval below one, the proved ratio bound
makes its integral exponentially small. Near one put v=1-sigma.
Equation (1.6), the C^1 density, and Taylor expansion give

    sigma^3=1+O(v),
    3w_1(sigma^(1/3)-1)=-w_1 v+O(|w_1|v^2),
    rho(sigma)=rho(1)+O(v).

The first correction in the bracket of (1.6) is O(v/|w_1|), with a
uniform O(|w_1|^-2) remaining term. The same damped complex Laplace
argument used in Section 3 bounds the integrated difference from
rho(1)e^-w_1 v by O(|w_1|^-2). Extending the leading integral to
infinity gives rho(1)/w_1, with exponentially small endpoint error.
This proves (7.1) with its complete tail.

For derivatives, make this argument uniformly on the slightly larger
sector and apply Cauchy's formula to the normalized analytic remainder
as before. The added entire error of order p<1/3, and its Cauchy
derivatives, are exponentially small relative to K_1 there. In particular
W is eventually nonzero, and W'/W=O(|t|^-2/3) on the sector.

Thus a localized symbol changes the first normalized correction of
the complete kernel from 19/36 to 19/36+rho(1). This proves, with
actual remainders, why two such symbols with the same first endpoint
density have the same first correction. It does not by itself prove
that an actual transformed Q or D expression has the required same
ideal polynomial kernel; those angular identities are separate inputs.

## 8. Application boundary and exact counterchecks

For the fixed radii in the first-Born and actual-symbol packets, one
may substitute (chi_a,gamma_a) and (chi_b,gamma_b). Their complete
localized-symbol theorem supplies the hypotheses of Section 7 for
W_R^0, and their proved W_R-W_R^0 in E7 supplies the permitted
smaller-order addition. A full application must include those whole
proofs, rather than merely their hashes or native verdicts. Reflection
W_R#(t)=W_R(-t) changes the sign in X as specified in Section 1.

The present proof does not identify the full actual Q/D angular
transforms, control every standing-times-E7 product after completed
output transfer, or prove noncancellation of the actual two-radius/#
contrast. The working contrast formulas are motivations and test
inputs only. In particular the original obstacle Goal is not solved
by these ideal and localized-symbol estimates.

The separate exact Fraction countercheck verifies the first formal
coefficient using the differential equation
(theta^3-theta/4)F=XF, and verifies the polynomial derivative/ratio
coefficients. That check cannot choose the actual dominant exponential
or justify any asymptotic remainder: the beta integrals and whole
angular estimates above are the proofs of those facts.


# Carrying text: Completed product transfer and all remainder bounds

# Exact completed-sector transfer and a distribution-free resolvent estimate

Author: /root/azimuthal_audit, GPT-6 Astra/ultra. New bounded interface proof, independent of the pending ideal cubic Watson calculation and of the final actual-contrast assembly. No native verification is a premise or was initiated by this worker.

This proof treats the exact Gegenbauer output operator on a completed product. It establishes a complex-sector pure-exponential multiplier, its relative action on an entire sublinear factor with a zero-free logarithmic-derivative bound, and an absolute bound for arbitrary sublinear remainders. It does not establish those zero-free sector hypotheses for a particular physical factor or prove a final defect asymptotic.

## 1. Operator and parameter domains

Let C_n(t)=C_n^{3/2}(t)=P_{n+1}'(t). If f is entire of exponential type, write its Gegenbauer expansion f=Σ_{n≥0}f_n^G C_n and define

    S_s f=Σ_{n≥0}s^{n+2}f_n^G C_n,  0<s≤1.       (1.1)

All series below converge normally on compact subsets of the complex t plane. Fix I=[s_0,s_1] with 0<s_0≤s_1≤1. Constants may depend on I; nothing is asserted uniformly as s_0→0.

For a relative multiplier estimate, fix a complex disk |w−w_0|≤R and a closed angular sector Σ_+ such that for a constant c>0,

    Re(wt)≥c|t|  whenever |w−w_0|≤R and t∈Σ_+.   (1.2)

The intended choices w_0=−iz with z>0 and t near the positive imaginary ray satisfy this after choosing a sufficiently small fixed disk and sector. A smaller closed sector Σ is assumed to lie strictly inside Σ_+. This margin will be used for short complex translations, not suppressed in a limiting argument. One may use a slightly larger disk/sector when Cauchy derivative estimates are needed.

The elementary entire class E_σ below means |G(z)|≤C exp(A(1+|z|)^σ) on the full complex plane, with fixed 0<σ<1. This is a global entire hypothesis, not merely a bound on one ray.

## 2. Exact pure-exponential coefficients

The norm and weighted Rodrigues identities are

    ∫_{−1}^1(1−v²)C_n(v)²dv=2(n+1)(n+2)/(2n+3),
    (1−v²)C_n(v)
      =[(-1)^n(n+2)/(2^{n+1}n!)] ∂_v^n(1−v²)^{n+1}.          (2.1)

For completeness the Rodrigues polynomial has degree n, is orthogonal to lower degrees after n integrations by parts, and has leading coefficient 2^n(3/2)_n/n!, which identifies it with C_n. The norm follows by integration by parts in the Legendre equation for P_{n+1}, together with its normalization ∫P_{n+1}²=2/(2n+3).

Integrating e^{wv} against (2.1), expanding the remaining even exponential terms, and using the beta integral yields exactly

    (e^{wt})_n^G
      =w^n/[2^n(3/2)_n] 0F1(;n+5/2;w²/4).       (2.2)

Indeed ∫_{−1}^1e^{wv}(1−v²)^{n+1}dv equals B(1/2,n+2) times that 0F1 series; the constants in (2.1) and its norm reduce to 1/[2^n(3/2)_n]. This is an exact coefficient identity for every complex w, including w=0, with no large-degree approximation.

Let

    σ_w(x)=x^{3/2} Σ_{m≥1}(w²/4)^m(1−x)^{m−1}/[m!(m−1)!],
    dν(v)=(1/2)(1−v)^{−1/2}dv,  0≤v≤1,
    dμ(u)=(2/π)sqrt(1−u²)du,  −1≤u≤1,
    Φ(Q)=(Q²+4Q+2)e^Q/2.                        (2.3)

The series for σ_w converges uniformly for x∈[0,1] and w in any compact set. In particular |σ_w(x)|≤C on such a set. The beta identity proves

    0F1(;n+5/2;w²/4)=1+∫_0^1σ_w(x)x^n dx.       (2.4)

The measure ν has moments (1)_n/(3/2)_n. Since (3)_n/(1)_n=(n+1)(n+2)/2, summing the exact coefficients produces Φ, not just its leading monomial.

The complete Gegenbauer angular integral is

    C_n(t)=(3)_n/n! ∫[t+u sqrt(t²−1)]^n dμ(u).   (2.5)

It follows either by expanding the even moments (1/2)_r/(2)_r or by summing its generating function, which is (1−2tz+z²)^{−3/2}. The result is independent of the square-root sign, by u→−u.

Combining (2.2)–(2.5) gives the exact compact integral

    S_s(e^{w·})(t)/s²
      =∫∫ [Φ(Z_u v)+∫_0^1σ_w(x)Φ(Z_u v x)dx]dν(v)dμ(u),
    Z_u=sw[t+u sqrt(t²−1)]/2.                   (2.6)

All exchanges are justified first by absolute uniform convergence on compact w,t sets, then by the identities above. For example (2.2) is bounded on compact w sets by C|w|^n/[2^n(3/2)_n], which dominates the geometric growth of (2.5) on compact t sets. Thus (2.6) includes the full infinite spectrum and every lower angular term.

## 3. Uniform holomorphic multiplier in an amplifying sector

Define

    M_{s,t}(w)=S_s(e^{w·})(t)/[s²e^{swt}].        (3.1)

For each fixed s,t this is entire in w. Under (1.2), uniformly for s∈I, w in the fixed disk, and t∈Σ_+ with |t|→∞,

    M_{s,t}(w)=1+O(|t|^{-1}).                    (3.2)

Here is a direct endpoint proof. Put Z=swt. Then Re Z≥c_1|t| and |Z| is bounded above and below by positive multiples of |t|. For |t|>2 choose sqrt(t²−1)=t sqrt(1−t^{−2}); uniformly in u,

    Z_u=Z(1+u)/2+O(|t|^{-1}).                   (3.3)

In the part of (2.6) without x, substitute u=1−2p and v=1−q. The combined measures and the factor 1/2 in Φ give

    (2/π)∫_0^1∫_0^1 p^{1/2}(1−p)^{1/2}q^{−1/2}
                         (Q²+4Q+2)e^{Q−Z}dpdq,              (3.4)

where Q=Z(1−p)(1−q)+O(|t|^{-1}). The error is uniform on the full square. The quadratic term with that O(|t|^{-1}) perturbation omitted is

    (2/π)Z²∫∫p^{1/2}q^{−1/2}(1−p)^{5/2}(1−q)²
                                      e^{−Z(p+q−pq)}dpdq.   (3.5)

It equals 1+O(|Z|^{-1}) uniformly in the present complex right-half-plane sector. To see this without a complex Poisson absolute-value argument, replace the two bounded endpoint factors by 1 and p+q−pq by p+q. The endpoint-factor errors are bounded by C(p+q). For the exponential error use

    |e^{−Z(p+q−pq)}−e^{−Z(p+q)}|
       ≤|Z|pq e^{−(Re Z)(p+q)/2},               (3.6)

since p+q−θpq≥(p+q)/2 on the entire square for 0≤θ≤1. All resulting gamma-type integrals give O(|Z|^{-1}) after multiplication by Z². Extending the two separated integrals from [0,1] to [0,∞) changes them exponentially little. Their exact main value is

    (2/π)Z²[Γ(3/2)Z^{−3/2}][Γ(1/2)Z^{−1/2}]=1,             (3.7)

with the principal powers in Re Z>0.

The lower terms 4Q+2 in (3.4) give O(|Z|^{-1}) and O(|Z|^{-2}). The perturbation in Q from (3.3) changes its exponential by O(|t|^{-1}) and its polynomial by at most C(|Z|+1)|t|^{-1}; the same full-square bounds show a total O(|t|^{-1}) error. These estimates cover the entire p,q domain, including the part away from its dominant corner.

For the x part of (2.6), boundedness of σ_w and (3.3) give the normalized exponential bound

    |e^{Z_u v x−Z}|
      ≤C exp{−(Re Z)[1−x(1−p)(1−q)]}.

The bracket is at least [(1−x)+p+q]/3: it is separately at least each of the three summands, so it is at least their average. Integrating the weights p^{1/2}, q^{−1/2}, and the bounded x density supplies O(|Z|^{-3}), while the polynomial in Φ costs at most O(|Z|²). Thus the complete x contribution is O(|Z|^{-1}). This proves (3.2) with no discarded infinite tail.

Because M is holomorphic in w and (3.2) holds on a fixed larger disk, all fixed w derivatives of M−1 are also O(|t|^{-1}) on a smaller disk, with the usual Cauchy constants. In particular the estimate is a uniform analytic multiplier estimate, not merely pointwise asymptotics at real w.

## 4. A pure-exponential absolute bound for both carrier signs

There is also an unconditional bound without (1.2). For w in any fixed compact subset of C, s∈I, and all complex t,

    |S_s(e^{w·})(t)|
       ≤C(1+|t|)² exp(max{0,Re(swt)}).          (4.1)

For large |t|, (3.3) holds uniformly on the whole complex plane with the branch asymptotic to t. Each exponent in (2.6) is θswt+O(|t|^{-1}) for a real θ∈[0,1]. Its real part is therefore at most max{0,Re(swt)}+C|t|^{-1}. The polynomial Φ has size at most C(1+|t|)², the two probability measures have finite mass, and σ_w has a uniform L¹ bound. Bounded t is covered by compact convergence of the exact kernel. This proves (4.1).

The maximum with zero is essential in the claimed domain. We do not extend (3.2) to a sector where Re(wt) is negative. The estimate (4.1) is sufficient for arbitrary small-order remainder factors with either carrier sign.

## 5. Entire sublinear functions and the exact resolvent

For G∈E_σ define its Borel transform and translated resolvent by

    BG(ζ)=Σ_{n≥0}G^{(n)}(0)ζ^{−n−1},
    R_ζG(z)=Σ_{n≥0}G^{(n)}(z)ζ^{−n−1},  ζ≠0.  (5.1)

Both series converge normally on compact subsets of ζ≠0 (and compact z sets for the second). Indeed global order below one implies, for every ε>0, |G(z)|≤C_εe^{ε|z|}; Cauchy estimates on a circle of radius n/ε give |G^{(n)}(z)|≤C_ε' e^{ε|z|}sqrt(n+1)ε^n. Since ε is arbitrary, the derivative sequence has zero geometric growth rate.

The exact contour and ray formulas are

    G(z)=(1/(2πi))∮_{|ζ|=r} BG(ζ)e^{ζz}dζ,
    R_ζG(z)=∫_{0}^{∞e^{−i arg ζ}}e^{−ζu}G(z+u)du.            (5.2)

The first follows by multiplying absolutely convergent series. For the second, the global sublinear bound gives absolute convergence on that ray. The derivative estimate just given, with ε sufficiently smaller than |ζ|, permits termwise integration of the Taylor series of G(z+u); ∫e^{−ζu}u^n du=n!/ζ^{n+1}. Thus the ray integral equals (5.1), independently of the representation of arg ζ. No sector assumption is needed for these identities.

Suppose now that G is zero-free for sufficiently large z in the slightly larger sector Σ_+, and that, for some 0<ρ<1,

    |G'(z)/G(z)|≤C|z|^{ρ−1}                    (5.3)

there, uniformly on the sector. Such a bound must come from the actual factor's sector analysis; it is not a consequence of global order alone. A differentiated uniform nonzero unique-root asymptotic is one sufficient way to verify it.

On a fixed circle |ζ|=r_0>0, uniformly for z in the smaller sector Σ and |z|→∞,

    |R_ζG(z)/G(z)|≤C_{r_0},
    R_ζG(z)/G(z)=1/ζ+O(|z|^{ρ−1}).              (5.4)

Here are the whole-path estimates. Choose h>0 so small that the disk |u|≤h|z| about z stays inside Σ_+ and has |z+u| comparable with |z|. This is possible precisely because Σ has a fixed angular margin. On every initial ray segment of that length, integration of G'/G gives

    |G(z+u)/G(z)|≤exp(C|z|^{ρ−1}|u|),
    |G(z+u)/G(z)−1|
       ≤C|z|^{ρ−1}|u|exp(C|z|^{ρ−1}|u|).       (5.5)

The zero-free hypothesis ensures this integration is valid throughout that short segment. Multiplication by exp(−r_0|u|) and integration prove a uniform bound and an O(|z|^{ρ−1}) difference from the constant resolvent on the short part.

For the long part, a lower bound for G(z) follows from (5.3), rather than being left implicit. On a sufficiently large fixed-radius arc in Σ_+, G has a positive minimum modulus. Integrating (5.3) along radial segments gives |G(z)|≥c exp(−C|z|^ρ) in the smaller sector. The global E_σ upper bound then gives, for |u|≥h|z|,

    |G(z+u)/G(z)|≤C exp(C'|u|^σ+C''|u|^ρ).

The right side is subexponential in |u| and is absorbed by exp(−r_0|u|/2) after multiplication by the ray's exp(−r_0|u|), once |z| is large enough. The resulting long tail is O(exp(−c|z|)). The same holds for the omitted long part of the constant resolvent integral. This proves both estimates in (5.4). The infinite ray need not stay in Σ_+; only its explicitly short segment does.

Consequently, if m is analytic on a disk containing |ζ|≤r_0 and ||m||≤M there, the exact analytic multiplier action

    m(∂)G(z):=(1/(2πi))∮_{|ζ|=r_0}m(ζ)R_ζG(z)dζ
             =Σ_{n≥0}m_nG^{(n)}(z)             (5.6)

satisfies

    |m(∂)G(z)|≤C M|G(z)|,
    m(∂)G(z)/G(z)=m(0)+O(M|z|^{ρ−1}).          (5.7)

This is a uniform relative bound for a whole bounded analytic multiplier, not a finite Taylor truncation. Normal convergence of (5.1) and of the Taylor series of m on a smaller circle justifies (5.6).

## 6. Exact action on a completed product

For any entire G of global order below one, the exact identity is

    S_s[e^{w_0·}G](t)
       =s²e^{sw_0t} M_{s,t}(w_0+∂)G(st).       (6.1)

The meaning of the right side is (5.6), with m(ζ)=M_{s,t}(w_0+ζ). To verify it, insert the Borel contour for G into the completed input e^{w_0z}G(z). The exact pure-exponential series permits interchange with S_s on that fixed compact ζ circle, giving

    s²e^{sw_0t}(1/(2πi))∮ BG(ζ)e^{sζt}M_{s,t}(w_0+ζ)dζ.

Expanding the analytic multiplier on a smaller circle makes the contour of ζ^n BG(ζ)e^{sζt} equal G^{(n)}(st). This proves (6.1). The multiplication is completed before S_s acts; (6.1) is not a claim that S_s factors into two independent transfers.

Assume (1.2), the sector margin, and the actual G hypotheses (5.3) with its global E_σ bound. Fix r_0<R. Equations (3.2), (5.7) and (6.1) yield the uniform relative theorem

    S_s[e^{w_0·}G](t)
       =s²e^{sw_0t}G(st)[1+O(|t|^{-1})],        (6.2)

for s∈I and t in Σ. Indeed apply the first estimate of (5.7) to m=M−1, whose whole circle norm is O(|t|^{-1}). A slightly stronger recorded identity is

    S_s[e^{w_0·}G](t)/(s²e^{sw_0t}G(st))
       =M_{s,t}(w_0)+O(|t|^{ρ−2}),              (6.3)

by the second estimate of (5.7) applied to the same m. The scale st has the same angular sector and comparable modulus uniformly on I. These are full-product results, including all derivative orders in the multiplier and the complete translated resolvent tail.

Neither (6.2) nor (6.3) asserts the required nonzero/logarithmic-derivative properties for an as-yet unanalyzed cubic factor. Those hypotheses remain explicit interfaces to the separate ideal/actual sector proof.

## 7. Absolute completed bounds for arbitrary E_7 remainders

No lower bound, zero-free sector, or logarithmic-derivative estimate is needed for the following statement. Let G∈E_σ, 0<σ<1, and let w_0 range over any fixed compact subset of C. Then for s∈I and every complex t,

    |S_s[e^{w_0·}G](t)|
       ≤C(1+|t|)²
          exp(max{0,Re(sw_0t)}+C'(1+|t|)^σ).    (7.1)

The constants are uniform for any family G with uniform global E_σ constants.

To prove it, use the ray representation BG(ζ)=R_ζG(0). For r=|ζ|≤1, Young's elementary maximization bound A u^σ−ru/2≤C r^{−σ/(1−σ)} gives

    |BG(ζ)|≤(C/r)exp(C' r^{−σ/(1−σ)}).          (7.2)

In the exact completed Borel formula before normalization, choose the circle radius r_t=c_0(1+|t|)^{σ−1}, with any fixed sufficiently small c_0>0. All w_0+ζ stay in a fixed compact set. The pure bound (4.1) and

    max{0,Re(s(w_0+ζ)t)}
       ≤max{0,Re(sw_0t)}+s|ζ||t|

bound the integrand. The contour length cancels the 1/r_t in (7.2), and both r_t|t| and r_t^{−σ/(1−σ)} are O((1+|t|)^σ). This proves (7.1) without an absolute-value estimate on a complex Poisson tail.

For σ=1/7 the required contour radius is proportional to (1+|t|)^{−6/7}. The theorem applies to w_0=±izq with z in any fixed finite positive set and q in any compact [δ,1]. Multiplying G by a fixed polynomial preserves its E_σ class after adjusting constants, so polynomial carrier factors are also covered. Integration over a finite measure of carrier parameters is legitimate when the E_σ bounds and parameter ranges are uniform; it follows from the same entire-kernel bounds and finite total variation.

This absolute theorem controls an exact carrier times a small-order entire remainder. It does not silently replace an arbitrary standing function by a pure carrier, or show that multiplication and transfer preserve E_7 without the displayed carrier factor.

## 8. Scope and dependencies

The proof is self-contained at the level of entire functions, elementary beta integrals, and the exact derivative-Legendre definition of S_s. The exact pure kernel agrees with the complete geometric operator in the earlier localized-output proof; no numerical truncation or native verdict is used. The working actual-contrast file was read to determine the required interface, not accepted as a proved final asymptotic.

The unconditional conclusions are the pure-exponential analytic estimate (3.2), its both-sign bound (4.1), the resolvent estimates under the explicitly stated G hypotheses, the exact completed-product action (6.1), and the arbitrary E_σ completed bound (7.1). Relative transfer (6.2) requires the stated global entire and larger-sector zero-free logarithmic-derivative hypotheses. The separate ideal cubic Watson theorem, actual D/Q analysis, completed Mellin output integration, and final two-radius/# contrast have not been supplied by this interface alone. The original unrestricted fixed-plane obstacle uniqueness Goal remains unresolved.


# Carrying text: Localized Neumann transfer and full output estimates

## 2. Localized Mellin formula for normalized Neumann coefficients

For R>0 define, at each integer l>=0,

    u_l(R)=-R^(l+1)y_l(R)/(2l-1)!!,
    A_R=R^2/4.

The symbol A_R in this section is a scalar, unrelated to (1.1).
The exact elementary Bessel series proved in the full M37 text is

    u_l(R)=sum_(m>=0)(-A_R)^m/[m!(1/2-l)_m].      (2.1)

For 0<x<1 set

    f_R(x)=sum_(m>=1) A_R^m x^(-m-1/2)(1-x)^(m-1)
                                      /[m!(m-1)!]
          = R I_1(R sqrt((1-x)/x))/(2x sqrt(1-x)). (2.2)

The series defines I_1 here: I_1(2sqrt z)/sqrt z
=sum_(j>=0)z^j/[j!(j+1)!]. Thus (2.2) requires no choice of square
root in its series definition. The function is positive for real 0<x<1
and is analytic through x=1, with f_R(1)=A_R. It grows too quickly at
x=0 to give a full finite-measure moment representation.

**Theorem 2.1.** For every fixed 0<delta<1 there is a finite constant
C_(R,delta), independent of the integer l, such that

    u_l(R)=1+integral_delta^1 f_R(x)x^l dx+e_(R,l),
    |e_(R,l)|<=C_(R,delta)delta^l,  l>=0.         (2.3)

The error is not asserted to vanish. It includes the complete portion
of (2.1) beyond m=l. This formula is local near the moment endpoint 1.

**Proof.** For 1<=m<=l the summand of (2.1) is positive, and the beta
integral, evaluated by m-1 integrations by parts, gives exactly

    (-A_R)^m/[m!(1/2-l)_m]
       = A_R^m/[m!(m-1)!]
              integral_0^1 x^(l-m-1/2)(1-x)^(m-1)dx. (2.4)

Indeed the last integral is
(m-1)!/[(l-m+1/2)(l-m+3/2)...(l-1/2)].
All factors are positive, including when m=l.

The missing integral over [0,delta] in the sum of (2.4) is at most

    sum_(m=1)^l A_R^m delta^(l-m+1/2)
                   /[m!(m-1)!(l-m+1/2)]
       <=2sqrt(delta)delta^l
                   sum_(m>=1)(A_R/delta)^m/[m!(m-1)!]. (2.5)

This has the required bound, with a convergent explicit constant.

It remains to bound two tails, neither of which is silently omitted.
Writing m=l+s, s>=1, one has

    |(1/2-l)_(l+s)|=(1/2)_l(1/2)_s.

Since (l+s)!>=l!s!, the absolute tail of (2.1) satisfies

    sum_(m>l)|(-A_R)^m/[m!(1/2-l)_m]|
      <= A_R^l/[l!(1/2)_l]
                   sum_(s>=1) A_R^s/[s!(1/2)_s].  (2.6)

The last sum is finite. Also (1/2)_l>=l!/2^l, so the prefactor is
at most (2A_R)^l/(l!)^2, smaller than C delta^l for every fixed delta.

On [delta,1], uniform convergence in (2.2) permits termwise integration.
The portion with m>l is bounded by

    delta^(-1/2) sum_(m>l)(A_R/delta)^m/[m!(m-1)!]. (2.7)

It too is bounded by C delta^l: for any D>0 the series in (2.7)
has a factorially decreasing tail, and this follows directly by
bounding the term ratio D/[m(m+1)] by, for example, delta/2 beyond
a fixed index and absorbing the preceding finite indices into C.
Equations (2.5)--(2.7) prove (2.3), including l=0 after increasing C.
QED.

No limiting contour at x=0 and no finite-part integral is involved.
The fact that delta can be arbitrarily small does not assert uniform
control of C_(R,delta) as delta tends to zero.

## 3. The quotient is a local Volterra resolvent

Put x=e^(-y) and define the real analytic function on 0<=y<infinity

    rho_R(y)=e^(-y)f_R(e^(-y))
       =A_R exp(y/2) sum_(j>=0)[A_R(exp(y)-1)]^j/[j!(j+1)!]. (3.1)

The last series is entire in complex y; in particular its apparent
value at y=0 is removable. The first values are

    rho_R(0)=R^2/4,
    rho_R'(0)=R^2/8+R^4/32.                       (3.2)

Fix L>0. Ordinary additive convolution on [0,L] is
(f*g)(y)=integral_0^y f(y-v)g(v)dv. There is a unique real analytic
solution m=m_(a,b) of

    m+rho_a*m=rho_b-rho_a                         (3.3)

on every finite interval, with consistent restrictions as L changes.
In fact it is entire in complex y, using the series construction below.
For completeness its locally uniformly convergent formula is

    m=sum_(n>=0)(-1)^n rho_a^{*n}*(rho_b-rho_a),  (3.4)

where the n=0 term is rho_b-rho_a. If both input functions have
supremum at most M on [0,L], the n-th term is bounded by
2M^(n+1)y^n/n!. On each complex disk the same bound holds with |y|,
convolutions taken along the segment from 0 to y, and the supremum of
the entire input functions on that disk. This proves entire analyticity.
Uniqueness follows
by iterating the homogeneous convolution equation and using the same
factorial bound. In particular no reciprocal complex-degree function
and no unknown zeros of such a reciprocal are used.

**Theorem 3.1.** For every L>0, at all integer l>=0,

    nu_l=xi^(l+1)[1+integral_0^L m(y)e^(-ly)dy]
                   +r_(L,l),
    |r_(L,l)|<=C_L (xi e^(-L))^l.                (3.5)

The finite initial values of nu remain the actual fixed ones; their
contribution is part of r_(L,l). The first density values are exactly

    m(0)=(b^2-a^2)/4,
    m'(0)=(b^2-a^2)/8+(b^2-a^2)^2/32.             (3.6)

**Proof.** Write A_l=integral_0^L rho_a(y)e^(-ly)dy,
B_l=integral_0^L rho_b(y)e^(-ly)dy, and
M_l=integral_0^L m(y)e^(-ly)dy. Theorem 2.1 gives
u_l(a)=1+A_l+O(e^(-lL)) and u_l(b)=1+B_l+O(e^(-lL)).
Multiplying the two finite Laplace integrals and splitting the square
[0,L]^2 at y+v=L gives, by (3.3),

    (1+A_l)(1+M_l)-(1+B_l)
       =integral_{0<=y,v<=L, y+v>L}
                         rho_a(y)m(v)e^(-l(y+v))dy dv. (3.7)

Its absolute value is at most C_L e^(-lL). The errors from replacing
1+A_l,1+B_l by u_l(a),u_l(b) have the same bound, since M_l is bounded
uniformly in l. Further, u_l(a) tends to 1 by (2.3), so its absolute
value is bounded below by 1/2 for large l. Division yields
u_l(b)/u_l(a)=1+M_l+O(e^(-lL)). At these indices,
nu_l=xi^(l+1)u_l(b)/u_l(a). This proves (3.5) in the tail; any fixed
finite initial differences have the displayed bound after increasing
C_L. Finally evaluating (3.3) and its first derivative at zero yields
m(0)=rho_b(0)-rho_a(0) and
m'(0)=rho_b'(0)-rho_a'(0)-rho_a(0)m(0). Substitution of (3.2) proves
(3.6). QED.

For example, integration by parts near y=0, with the remaining interval
bounded exponentially, gives the legitimate integer asymptotic

    xi^(-l-1)nu_l
       =1+(b^2-a^2)/(4l)
          +[(b^2-a^2)/8+(b^2-a^2)^2/32]/l^2+O(l^-3).

Replacing l by n+1 reproduces both radial coefficients of the complete
M37 proof. Unlike a mere inverse-degree expansion, (3.5) retains the
whole density on a finite interval and an exponentially small remainder.

## 4. Exact geometric Gegenbauer transfer and its angular integral

For 0<s<1 let

    S_s f=sum_(n>=0)s^(n+2) f_n^G C_n^(3/2),
    f=sum f_n^G C_n^(3/2),  C_n^(3/2)=P_(n+1)'.

It acts on the coefficients of the completed f. Define its coefficient
generator

    J_f(z)=sum_(n>=0) [(3)_n/n!] f_n^G z^n.      (4.1)

This is entire for every f of exponential type. For all complex t,
and either choice of sqrt(t^2-1),

    S_s f(t)= (2s^2/pi) integral_-1^1 sqrt(1-u^2)
                   J_f(s[t+u sqrt(t^2-1)])du.     (4.2)

The independence of the square-root choice follows by u -> -u. Thus
(4.2) is a single-valued entire expression despite its convenient
square-root notation. There is no angular contour crossing problem.

The generator is explicitly determined by the Taylor coefficients a_m
of the completed f, without an inverse angular problem:

    J_f(z)=sum_(n>=0) (3)_n z^n/[2^n(3/2)_n]
        sum_(r>=0) a_(n+2r)(n+2r)!
                   /[n!4^r r!(n+5/2)_r].         (4.3a)

This is the exact derivative-Legendre projection, followed by (4.1).
The bounds below justify both sums locally uniformly. In particular
each a_m in (4.3a) is obtained from the fully multiplied actual X, not
from moving the output transform through its two factors.

Here is an elementary verification. For the probability measure
dmu(u)=(2/pi)sqrt(1-u^2)du, its even moments are
E u^(2r)=(1/2)_r/(2)_r and its odd moments vanish, by a beta integral.
The polynomials

    p_n(t)=[(3)_n/n!] E[t+u sqrt(t^2-1)]^n

therefore have the integral generating function
sum p_n(t)z^n=E[1-z(t+u sqrt(t^2-1))]^-3.
Expanding in the u term and inserting the moments gives

    [1-zt]^-3 sum_(r>=0) (3)_(2r)/(2r)!
         (1/2)_r/(2)_r [z^2(t^2-1)/(1-zt)^2]^r
       =[1-2tz+z^2]^-3/2.

For the last equality, (3)_(2r)(1/2)_r/[(2r)!(2)_r]
=(3/2)_r/r!. This is exactly the Gegenbauer generating series and
proves p_n=C_n^(3/2). Uniform convergence then proves (4.2).

We record estimates needed for the complete error, not just individual
terms. If f is entire of exponential type, for some B,C its ordinary
Taylor coefficients satisfy |a_n|<=C B^n/n!. The exact projection
formula from M37 gives

    |f_n^G|<= C B^n/[2^n(3/2)_n]
                                  exp(B^2/[4(n+5/2)]). (4.3)

It follows that J_f has exponential type at most B/2, with an inessential
polynomial factor absorbed by replacing B by any larger number. Formula
(4.2), or absolute summation of its coefficients, shows that S_s f has
type at most B s, in the same enlarged-constant sense. More generally,
if diagonal coefficients d_(n+1) obey |d_(n+1)|<=C_0 s^n, then

    Df=sum d_(n+1) f_n^G C_n^(3/2)

is entire of type at most B s. Indeed the integral polynomial bound is
|C_n^(3/2)(t)|<=[(3)_n/n!](2|t|+1)^n; insert (4.3) and absorb the
polynomial ratio (3)_n/(3/2)_n in an arbitrarily small geometric factor.
All these statements are uniform on the full complex t plane for fixed
f,s. They do not suppose its spectral coefficients have a common phase.

## 5. Application to the complete actual channels, with a small-type error

Combining (3.5) with the definitions in Section 4 gives the exact identity
for every entire completed f of exponential type:

    V f=S_xi f+integral_0^L e^y m(y)S_(xi e^-y)f dy+R_L f,
    (R_L f)_l=r_(L,l)f_l.                         (5.1)

The factor e^y is necessary: e^y(xi e^-y)^(l+1)
=xi^(l+1)e^(-ly). Every coefficient and factor in (5.1) is fixed.
The integral is a Bochner integral of entire functions on each compact
t set, justified directly by the uniform series bounds in Section 4.
By (3.5),(4.3), for every epsilon>0 one may choose L large enough that

    |R_L f(t)|<=C_epsilon exp(epsilon |t|)         (5.2)

for all complex t. The constant may depend on epsilon, f and the fixed
physical radii. Finite-mode conventions are included in R_L f; their
polynomial contributions also satisfy (5.2).


# Carrying text: Actual signed two-radius asymptotic assembly

# Actual completed second-order contrast at the two-sphere base

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
Candidate assembled from the complete first-order solution and complete
first-radiation reduction, with the new angular-symbol, ideal-sector,
and completed-transfer proofs. No verifier verdict is a premise.
The final theorem is for this prescribed first-order solution at this
two-sphere base; it is not unrestricted sound-soft uniqueness.

## 1. Exact data and the assertion

Set k=1. Let a<b be the first two positive zeros of j_1, let

    xi=a/b, beta=b^2/a, C=xi/[2b^2(1-xi^2)],
    A_a=C, A_b=C xi,
    gamma_a=2bC/(1-xi^2), gamma_b=xi^3 gamma_a,
    chi_a^3=b^4/a, chi_b^3=b^3,
    kappa_R=sin(R)/R=cos(R), R=a,b.                       (1.1)

Use precisely the complete bounded first-order solution of
COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md, its standing comparison and
the explicit first radiation of FIRST_BORN_ACTUAL_REDUCTION.md.
Write f#(t)=conjugate(f(conjugate(t))) and Ev f=(f(t)+f(-t))/2.
The real completed output V acts after expansion in P_l':

    V(P_l')=nu_l P_l', nu_l=y_l(b)/y_l(a), l>=1,          (1.2)

with the prescribed finite real extension at any exceptional index.
Pi removes the l=1 component. The actual second-order defect N is
the one in SECOND_ORDER_RANGE_AUDIT.md. Its complete first-radiation
reduction is reproduced in Section 2, so (1.2) never acts separately
on two factors of a product.

Fix any compact angular interval 0<theta_1<=theta<=theta_2<pi/2,
and choose a slightly larger interval still inside (0,pi/2) for
holomorphic error estimates. Put

    t=T exp(i(pi/2+theta)),
    w=(i b^3t/4)^(1/3), arg(i b^3t/4)=-pi+theta.        (1.3)

The assertion is the uniform actual asymptotic

    Ev N(t)=K_b^0(t)(W_b^0)#(t)/w
              *{ B_*+O(1/w) },
    B_* =1/(kappa_a a xi^4)-1/(kappa_b b xi^2) < 0.      (1.4)

Here K_R^0 is the exact standing boundary function, and W_R^0 is the
entire function given by the exact first-radiation formula, not a
finite approximation or an allowed perturbation model. In particular

    K_b^0(t)=2i A_b b^3t exp(-ibt)[1+O(1/t)],
    (W_b^0)#(t)=-(gamma_b/(2sqrt(3))) w^3 exp(3w)
                                                   [1+O(1/w)]. (1.5)

Consequently N is not in E2, where E2 means an entire function bounded
globally by C exp(A(1+|t|)^(1/2)). The necessary central second-order
outgoing range condition at this base therefore fails for this exact
first-order plane direction. The conversion of this failure into any
statement about nonlinear families must retain the hypotheses of the
complete range theorem; no arbitrary shape family or obstacle pair is
classified by (1.4).

## 2. The complete actual load and its retained errors

The exact quantities in the first-radiation formula, in the large tail,
are

    d_l=l(l-1)/(2(2l+1)), p_l=(-i)^l,
    e_l^0=nu_l-nu_(l-2), Delta_l=j_l(b)-nu_l j_l(a),
    v_l=-Delta_l/y_l(a), s_l^0=-(Delta_(l-2)+Delta_l)/(2e_l^0),
    (Q_v s)_l=[(1+2d_l)v_l+(1+2d_(l-2))v_(l-2)]s_l
              +2d_(l-2)v_(l-2)s_(l-2)+2(1+d_l)v_l s_(l+2),
    I_l=-[(Q_v s^0)_l+(v_(l-2)j_(l-2)(a)+v_lj_l(a))/2]/e_l^0,
    f_l^0=s_l^0+s_(l+2)^0,
    w_(a,l)^0=I_l+I_(l+2),
    w_(b,l)^0=nu_l w_(a,l)^0+v_l f_l^0,
    K_a^0=sum p_l f_l^0 P_l'', K_b^0=sum p_l nu_l f_l^0 P_l'',
    W_R^0=sum p_l w_(R,l)^0 P_l''.                       (2.1)

All actual finite conventions are retained. The full first-order
linear equation proves Re s-s^0 in A5 and Im s-I in A7, where Ar
means a bound CA^l/(l!)^r. This is the complete bootstrap using the
real and imaginary equations, not a finite inverse estimate. Its
entire version is F_R-K_R^0 in E5 and W_R-W_R^0 in E7.

Let mu_(R,l)=y_l'(R)/y_l(R), J_(R,l)^0=1/[R^2y_l(R)^2] in the large
tail, with the fixed finite real conventions. Superscripts 0 and 2
mean diagonal action in P_l and P_l'' respectively. Define

    D_R^0 f=(mu_R)^0((1-t^2)f)-(1-t^2)(mu_R)^2 f,
    Q_R^0 f=(J_R^0)^0((1-t^2)f)+(1-t^2)(J_R^0)^2 f,
    G_R^0=-sum (2l+1)i^l P_l/[R^2 y_l(R)],
    W_R^(p,0)=-sum (2l+1)i^l j_l(R)P_l/[R^2 y_l(R)^2].  (2.2)

The explicit even first radiation load is exactly

    q_R^B=-Ev{ -K_R^0 D_R^0(W_R^0)#
                 +W_R^0 D_R^0(K_R^0)#
                 +K_R^0 Q_R^0(K_R^0)#
                 +K_R^0 W_R^(p,0)+W_R^0 G_R^0 }/kappa_R. (2.3)

The full actual equation, not just its comparison, is

    Ev N=Pi(V q_a^B-q_b^B)+E3
               +finite sums of Pi V(U_j E_j) and Pi(U_j E_j), (2.4)

where each E_j is E7. The U_j are the explicit standing functions
K_R^0, G_R^0, D_R^0 K_R^0 and their # transforms, with possible fixed
polynomial factors. To check completeness, expand the exact even load

    -Ev{-F D W#+W D F#+F Q F#+W Q W#+F W^p+W F^p}/kappa.

An E5 real error times E3 is E3. An E7 radiation error times a standing
factor is retained in (2.4). The exact coefficient differences
C-mu in A4 and J-J^0 in A6 send the relevant radiation/standing inputs
to E7 when they must multiply a standing factor; the remaining products
are E3. The plane errors F^p-G^0 in E5 and W^p-W^(p,0) in E7 have the
same two possibilities. The term W Q W# is E3. These are all terms of
the finite substitution, which establishes the error list in (2.4).
The pure output replacement error is E5 and is included in E3.

## 3. Actual angular symbols and their sector consequences

The complete ANGULAR_SYMBOL_CLOSURE.md proves all the following
statements from the exact Bessel-symbol formulas and the finite
Legendre identities, including normally convergent infinite angular
tails and the O(exp(-Ln)) integer remainder for every fixed L.

First, every standing U_j in (2.4) has, for every sufficiently small
delta>0, an exact finite signed Mellin representation by polynomial
carriers P_q(t)exp(+-izqt), delta<=q<=1, with z<=beta at a and z<=b
at b, plus an entire error of exponential type at most delta z. The
endpoint atom of K_R^0 has mass 1 in its normalized ordinary Taylor
symbol. Thus on (1.3)

    K_R^0=2i A_R z_R^3t exp(-iz_Rt)[1+O(1/t)],
    (G_R^0)#=-2it exp(-iRt)[1+O(1/t)],
    D_R^0 K_R^0/K_R^0=O(1/t),                            (3.1)

where z_a=beta, z_b=b. Their opposite-carrier evaluations have
arbitrarily small linear exponential type on this sector. These are
finite-integral conclusions, not inferences from a bare O(1/l) tail.

Second, the entire functions (W_R^0)# and their D transforms have
global order at most 1/3, and satisfy on a slightly larger sector

    (W_R^0)#=-(gamma_R/(2sqrt(3))) w_R^3 exp(3w_R)
                                                      [1+O(1/w_R)],
    D_R^0(W_R^0)#/(W_R^0)#=2/(R w_R)+O(w_R^-2),        (3.2)

where w_R=(i chi_R^3 t/4)^(1/3) on the branch in (1.3). These
functions, and the nonzero transforms in (3.2), are zero-free for
large t there and have logarithmic derivatives O(|t|^-2/3).

Third, at the outer sphere the full Q and plane-radiation functions
obey

    Q_b^0(K_b^0)#/(W_b^0)#
              =(4A_b/gamma_b)[1-1/w+O(w^-2)],
    W_b^(p,0)/(W_b^0)#=O(w^-3).                         (3.3)

The Q function at a has cubic scale a b^2, strictly below chi_a^3;
the plane-radiation function there has cubic scale a^3. These functions
also have the actual uniform one-root estimates and their global
order-1/3 bounds.

The first correction in (3.3) is load-bearing. Its proof uses the
principal Taylor polynomials

    A4(n)=2n^4-7n^2/2+3n/2,
    B4(n)=4n^4-4n^3-n^2+n

for W# and Q(K^0)#, and the actual matching first endpoint densities
-3b^2/4. The two downwards Q tails first enter at inverse orders 3
and 7; the lower angular conversion enters at order 5. The D double
tail cannot change its first density 2/R. The complete ideal-sector
proof then gives D^3F/D^4F=1/w+O(w^-2) and the uniform Mellin endpoint
integrations. This identifies (3.3) with a total O(w^-2) error rather
than guessing it by a formal saddle substitution.

## 4. The completed output and standing-times-E7 errors

We give the exact use of output transfer. For every L>0 the localized
Volterra identity is

    V f=S_xi f+integral_0^L e^y m(y)S_(xi exp(-y))f dy+R_L f,
    S_s(P_l')=s^(l+1)P_l',                              (4.1)

where m is real entire on finite intervals and the coefficient
multiplier of R_L is bounded by C_L(xi exp(-L))^l. For every fixed
entire exponential-type input, choosing L sufficiently large bounds
R_L f by C_epsilon exp(epsilon|t|). This fact follows from the complete
angular projection estimate, not from uniform boundedness of m as
L tends to infinity. L is fixed once chosen.

The complete sector-transfer theorem proves, uniformly for s in the
fixed interval [xi exp(-L),xi] and for a fixed small complex disk about
the positive carrier w0=-izq,

    S_s[e^(w0 t)H(t)]
        =s^2 e^(s w0 t)H(st)[1+O(1/t)],                 (4.2)

whenever H is entire of global order below one and has the larger-
sector zero-free/logarithmic-derivative properties in (3.2). Its proof
uses the whole exact pure-exponential analytic multiplier and its
translated resolvent. A polynomial carrier factor can be absorbed into
H; its finitely many zeros are outside the large sector, and its
logarithmic derivative adds only O(1/t). Estimates are uniform for the
linear polynomials arising from a compact q interval near 1.

For K_R^0 H, insert the exact standing Mellin representation from
Section 3 before using (4.2). A fixed neighborhood of q=1 supplies the
atom and its endpoint density; all parameters are compact. The density
part is smaller by O(1/t), as is the complete multiplier remainder.
Support separated from 1 has a strict linear exponential gap. The
standing small-type remainder is handled without assigning it a
directional carrier: its Borel transform is analytic outside its
exponential-type disk, so represent it on a fixed circle of radius
2 delta z. The absolute completed bound (4.5), with E3 in place of
E7, applies to each pure exponential on that circle and bounds its
S_s output by a polynomial times exp(2s delta z |t|+C|t|^(1/3)).
This is negligible after choosing delta small relative to the forward
carrier. The fixed contour has finite norm and all interchanges follow
from the exact entire pure kernel. It follows that

    S_s[K_R^0 H](t)=s^2 K_R^0(st)H(st)[1+O(1/t)]        (4.3)

uniformly on this interval. The same argument gives the proper
O(1/t) suppression for D_R^0K_R^0 in place of K_R^0, and an upper
bound with the stated linear carrier and the actual cubic scale for
the other functions in Section 3.

In (4.1), the integral y>=eta>0 is smaller than the y=0 main term by
a strict linear exponential gap. For 0<=y<=eta, the logarithmic
derivatives in (3.2) give the ratio bound

    |H(xi exp(-y)t)/H(xi t)| <= C exp(C y |t|^(1/3)).

The corresponding standing carrier ratio is at most
C exp(-c y|t|), with a bounded polynomial ratio. Since m is bounded
on this finite interval, its whole integral is O(1/|t|) relative to
the main term. Consequently (4.3) implies the completed V statement

    V[K_R^0 H](t)=xi^2 K_R^0(xi t)H(xi t)[1+O(1/t)].    (4.4)

No factor in the input has been transferred separately in this proof.

Here are also the bounds for every retained error in (2.4). The
complete pure kernel and shrinking Borel contour give, for arbitrary
H in E7 and for either carrier sign,

    |S_s[e^(w0 t)H(t)]|
       <=C(1+|t|)^M exp(max(0,Re(sw0t))+C|t|^(1/7)).    (4.5)

This estimate needs no zero-free assertion for H. Integrate it over
the actual standing finite Mellin measures, and choose their small-
type remainders below half the positive linear carrier in (1.3).
Then use (4.1), choosing its fixed L large enough for the same purpose.
At the outer scale, all retained terms in (2.4) are bounded by

    C(1+T)^M exp(b T cos(theta)+C T^(1/7))
                  +C exp(c T), c<b cos(theta_2).        (4.6)

Constants are uniform for theta in its fixed compact interval. This
is exponentially smaller on the cubic scale than (1.4), since
Re w is bounded below by a positive multiple of T^(1/3).
The pure E3 terms have no positive linear carrier and are smaller
still. Pi changes the result only by a finite polynomial.

## 5. The full even-load contrast at each sphere

Each of K^0,W^0,G^0 and W^(p,0) is phase preserving in the sense
f#(-t)=f(t). All real operators D,Q commute with # and parity.
Expand Ev in (2.3) explicitly. On the sector (1.3), all terms with
a backward standing carrier are smaller by a strict linear gap.
The complete terms that can have the forward standing carrier are
therefore

    q_R^B(t)=1/(2kappa_R) {
         K_R^0 D_R^0(W_R^0)# -(W_R^0)# D_R^0K_R^0
         -K_R^0 Q_R^0(K_R^0)# -K_R^0 W_R^(p,0)
         -(W_R^0)#(G_R^0)# } +smaller terms.             (5.1)

The factor 1/2 is from Ev and is retained throughout. For example
the forward plane term in (5.1) comes from the value at -t of W G;
it is not obtained by replacing Im_# with a pointwise imaginary part.
The smaller terms in (5.1) are controlled by the both-sign version
of (4.5) with the global E3 functions, hence have no competing positive
linear carrier. The same conclusion holds after their completed V.

At a, the first term in (5.1) is dominant. Its D factor gives
2/(a w_a). The second term is relatively O(1/t). The Q and
plane-radiation terms have the smaller cubic scales a b^2 and a^3,
respectively. The plane term has linear exponent a<beta. Thus

    q_a^B(t)=K_a^0(t)(W_a^0)#(t)/(kappa_a a w_a)
                                                   [1+O(1/w_a)]. (5.2)

For transferring (5.2), use the exact first term
K_a^0 D_a^0(W_a^0)#/(2kappa_a), whose second factor is entire and
has the hypotheses of (4.4); do not apply an entire-function theorem
directly to the branch-valued approximation (W_a^0)#/w_a. Every other
term has the strict linear/cubic gap or O(1/t) suppression just
described, preserved by (4.2)--(4.5). It follows that

    V q_a^B(t)=xi^2 K_a^0(xi t)(W_a^0)#(xi t)
                         /(kappa_a a w) [1+O(1/w)].     (5.3)

At b, Q and the plane have the same leading size. Precisely

    c_b=4A_b/gamma_b=1/(A_b b^3)
                      =2(1-xi^2)/(b xi^2),
    (G_b^0)#/K_b^0=-c_b[1+O(1/t)].                    (5.4)

The leading Q and plane constants in (5.1) therefore cancel. Retain
the next term of (3.3), not only its leading value. Equations
(3.1)--(3.3) give the complete bracket in (5.1), divided by
K_b^0(W_b^0)#, as

    2/(bw)-O(1/t)-c_b(1-1/w+O(w^-2))
                       -O(w^-3)+c_b(1+O(1/t))
       =(2/b+c_b)/w+O(w^-2)
       =2/(b xi^2 w)+O(w^-2).                         (5.5)

All potential same-scale terms of (2.3) occur in (5.5). Hence

    q_b^B(t)=K_b^0(t)(W_b^0)#(t)/(kappa_b b xi^2 w)
                                                   [1+O(1/w)]. (5.6)

## 6. Completion of the actual two-radius calculation

The ordinary endpoint formulas give

    K_b^0(t)=xi^3 K_a^0(xi t)[1+O(1/t)],
    (W_b^0)#(t)=xi^3(W_a^0)#(xi t)[1+O(1/w)].          (6.1)

For the first identity use A_b=xi A_a, beta=b/xi, and the extra
factor xi t in (3.1). For the second, the exact ideal kernels have
gamma_b=xi^3 gamma_a and chi_a^3 xi=chi_b^3. The actual endpoint
atoms are both 1; their possibly different first densities affect
only the displayed O(1/w) relative error.

Insert (6.1) in (5.3), subtract (5.6), and use the full error bound
(4.6) in (2.4). The result is exactly (1.4). The signs in its constant
are fixed: the first j_1 root is in (pi,3pi/2), where cos(a)<0, and
the second is in (2pi,5pi/2), where cos(b)>0. The equation tan R=R
and monotonicity on these intervals identify these roots, so
kappa_a<0<kappa_b. Each term in B_* is strictly negative.

Finally (1.5) and (1.4) imply

    log|Ev N(t)|=b T cos(theta)+3Re w+O(log T)          (6.2)

uniformly on the fixed sector. Its positive linear term is incompatible
with the E2 bound. Since Ev preserves E2, N itself is not E2. This
finishes the asserted actual comparison, once the accompanying complete
ideal-sector and completed-transfer lemmas are included as carrying
proofs. It does not claim that a failure of this particular smooth
second-order continuation proves the original uniqueness Goal.

## 7. Dependency and audit boundary

The carrying inputs are the complete first-order M33 construction;
SECOND_ORDER_RANGE_AUDIT.md and its actual N definition;
TRIPLE_FACTORIAL_DECOMPOSITION.md; the complete localized output
representation; FIRST_BORN_ACTUAL_REDUCTION.md with its A5/A7 proof;
ACTUAL_BESSEL_SYMBOLS_v3.md and FIRST_ENDPOINT_COEFFICIENTS.md;
the new ANGULAR_SYMBOL_CLOSURE.md; the new complete ideal cubic-sector
proof; and COMPLETED_SECTOR_TRANSFER.md. A final source/hash manifest
will bind their exact bytes before this candidate is frozen. No
historical PASS is substituted for any of these proofs.

The original working file remains as the record of the failed
outer-plane dominance guess and the initially unproved next-order
calculation. Exact finite Fraction checks accompany the new angular
proof, but certify only the stated algebraic identities, not its
analytic all-tail conclusions. No numerical finite coefficient growth
is used to prove (1.4) or the failure of E2.


# Carrying text: Physical quadratic normalization and outgoing necessity

# Second-order compatibility and outgoing range at the complex dipole base

Independent bounded mathematical audit, 2026-09-09. Author: finite_span_attack.
No native verifier was called for this report. All claims below are scoped
to the auxiliary two-sphere continuation problem. The original inverse
obstacle problem with coefficient-one plane incidence remains unresolved.

Dependency tags:

- `UNCONDITIONAL_FROM_AUXILIARY_SPHERICAL_BASE`: Sections 1–6, 9 and 10.
- `CONDITIONAL_ON_EXPLICIT_FIRST_ORDER_FIELD`: Sections 7–8 and the
  application of Section 6 to that field. The field is specified below;
  no earlier native verdict is used as a mathematical premise.
- `UNRESOLVED_ACTUAL_FORCING_NONCANCELLATION`: Section 11.

The conclusions are: the Taylor and angular identities are correct; for
the first two positive j_1 roots there are no other shell resonances;
the single remaining real Green compatibility is automatic. Nevertheless,
the m=1 outgoing phase problem has a separate, exact infinite range
condition. A real-analytic forcing can satisfy every shell compatibility
and fail that condition. For the actual plane-generated forcing, the
precise range defect and a useful entire-function growth test are derived,
but failure of its range condition is not proved here.

## 1. Base, conventions and second-order Taylor equation

Set k=1, d=e_z, r=|x|, t=theta_z, and

    s=sqrt(1-t^2),  Psi=theta_x+i theta_y=s exp(i phi),
    U_0(x)=j_1(r) Psi(theta).

Let a<b be the first two positive zeros of j_1; equivalently they are the
zeros of sin r-r cos r in (pi,3pi/2) and (2pi,5pi/2). They are simple.
Write kappa_R=j_1'(R), R=a,b. All spherical area integrals below use
dOmega, rather than the area measure R^2 dOmega on the physical sphere.
The outgoing spherical Hankel convention is h_l=j_l+i y_l.

Assume a twice differentiable candidate expansion, in a topology strong
enough to differentiate the boundary equation twice,

    U_epsilon=U_0+epsilon W+epsilon^2 Z+o(epsilon^2),
    r_R(epsilon,theta)=R+epsilon f_R(theta)+epsilon^2 g_R(theta)
                        +o(epsilon^2),

where f_R,g_R are real smooth. For a linear incident path, Z is purely
outgoing. Since j_1''(R)=-2 kappa_R/R, Taylor expansion at fixed theta gives

    W_R+kappa_R Psi f_R=0,                                  (1.1)
    Z_R+f_R partial_r W_R+kappa_R Psi(g_R-f_R^2/R)=0.          (1.2)

Define

    Q_R=f_R partial_r W_R,  h_R=g_R-f_R^2/R.

Thus the second-order problem is

    Z_R+Q_R+kappa_R Psi h_R=0,  h_R real.                    (1.3)

There is no angular Taylor derivative for a fixed-angle radial graph.
The factor 1/2 in the second radial Taylor term is precisely what gives
-kappa_R Psi f_R^2/R. This term belongs in the reconstructed g_R even
though it is absorbed into h_R when solving the phase equation.

For the additive incident path U_0+epsilon exp(iz), W=W_p=exp(iz)+V.
For the interpolating path (1-epsilon)U_0+epsilon exp(iz), W=W_p-U_0.
They have the same traces (1.1), and their Q_R differ by
-kappa_R Psi f_R. This difference is a real multiple of Psi. Consequently
it changes the real second displacement but none of the phase or
imaginary-projection conditions used below.

If W_p has azimuthal sectors 0,2 and f_R has sectors -1,1, Q_R has sectors
-1,1,3. Reality of (Z_R+Q_R)/Psi requires the m=3 amplitude to be the
conjugate of the m=-1 amplitude, and the m=1 amplitude to be real.
Smooth extension of this quotient at the poles remains a separate
condition; all sufficiency statements below check it in the m=1 block.

## 2. The associated-Legendre identity holds at every degree

Use the Condon–Shortley convention

    P_n^1=-s P_n',  P_n^3=-s^3 P_n'''.

Then, for every n>=3,

    P_n^3=-(n-1)(n-2)P_n^1
           +4 sum_{1<=j<=n-2, j=n mod 2}(2j+1)P_j^1.       (2.1)

Here is an all-degree proof. Differentiating the Legendre differential
equation gives

    (1-t^2)P_n'''=4tP_n''-(n-1)(n+2)P_n'.

The usual polynomial derivative recurrence yields

    tP_n'=nP_n+P_{n-1}',
    tP_n''=(n-1)P_n'+P_{n-1}'',
    P_{n-1}'=sum_{0<=j<=n-2, j=n mod 2}(2j+1)P_j.

Substitution gives

    (1-t^2)P_n'''=-(n-1)(n-2)P_n'
                     +4 sum_{1<=j<=n-2, j=n mod 2}(2j+1)P_j'.

Multiplying by -s proves (2.1). The j=0 derivative vanishes. Thus (2.1)
is not inferred from any finite matrix experiment. The accompanying
exact rational polynomial check is only a transcription check.

This triangular identity alone proves neither invertibility nor range
surjectivity for the resulting m=-1/3 radial commutator.

## 3. Complete shell resonance classification for these two radii

**Proposition 3.1.** On the annulus A={a<r<b}, the complex Dirichlet
kernel of Delta+1 is exactly

    span_C { j_1(r) theta_x, j_1(r) theta_y,
             j_1(r) theta_z }.                              (3.1)

In particular it has complex dimension three. No angular degree other
than l=1 resonates between these two spheres.

**Proof.** Separating spherical harmonics and writing psi(r)=r u_l(r),
the radial equation is

    -psi''+l(l+1)r^(-2) psi=psi,  psi(a)=psi(b)=0.            (3.2)

Since a,b are consecutive simple zeros, phi(r)=-rj_1(r)>0 on (a,b).
It solves (3.2) for l=1. For compactly supported smooth psi,
integration by parts gives the ground-state identity

    integral_a^b (|psi'|^2+(2/r^2-1)|psi|^2) dr
        = integral_a^b phi^2 |(psi/phi)'|^2 dr >=0.          (3.3)

By density the nonnegative left-hand side extends to every H_0^1
function. For l>=2, adding the strictly positive term
[l(l+1)-2] integral |psi|^2/r^2 rules out a nonzero solution of (3.2).
For l=1, a second-order ODE with the left endpoint value zero has a
one-dimensional solution space once its derivative is chosen; hence
its radial kernel is exactly the span of rj_1.

For l=0, a nonzero solution would require b-a to be an integer multiple
of pi. The root intervals give pi/2<b-a<3pi/2, so that multiple could
only be pi. But b=a+pi would imply tan b=tan a=a, whereas tan b=b.
This is impossible. Separation of variables proves (3.1). The positive
roots used here are indeed the first two: sin r-r cos r is positive
before its first crossing in (pi,3pi/2), and tan r-r is strictly
increasing between its poles with exactly one positive zero in each
of the displayed intervals. Simplicity follows either from its
derivative r sin r or from uniqueness for the radial ODE. QED.

This proof uses consecutiveness. It does not assert the same resonance
classification for an arbitrary pair of positive j_1 roots.

## 4. All shell Green conditions reduce to one real scalar

For smooth complex boundary values s_a,s_b, the Dirichlet problem

    (Delta+1)Z=0 on A,  Z|r=a=s_a,  Z|r=b=s_b

is solvable if and only if

    b^2 kappa_b integral theta s_b dOmega
       -a^2 kappa_a integral theta s_a dOmega=0 in C^3.      (4.1)

Necessity is Green's identity against (3.1), with the inner normal
equal to -partial_r. For sufficiency, extend the boundary data smoothly
into the annulus and solve the resulting zero-Dirichlet inhomogeneous
equation. The self-adjoint Dirichlet Laplacian has compact resolvent;
its eigenfunction expansion solves on the orthogonal complement of
the kernel, and orthogonality is exactly (4.1). Elliptic regularity
then supplies a smooth solution. This is ordinary bounded-annulus
solvability; no outgoing extension is asserted in this paragraph.

Apply (4.1) to s_R=-Q_R-kappa_R Psi h_R. If Q_R has sectors -1,1,3,
the theta_z equation is zero. We may restrict real h_R to sectors
0,2,-2, which also contribute zero to the theta_z equation. Put

    C=b^2 kappa_b integral (theta_x,theta_y)Q_b dOmega
       -a^2 kappa_a integral (theta_x,theta_y)Q_a dOmega.

For an arbitrary real h,

    integral (theta_x,theta_y) Psi h dOmega
       =(A_xx+iA_xy, A_xy+iA_yy),
    A_uv=integral theta_u theta_v h dOmega in R.             (4.2)

The image of (4.2) is exactly the three-dimensional real subspace

    {(v_x,v_y) in C^2 : Im v_x-Re v_y=0}.                   (4.3)

To see surjectivity, let h range over the real span of theta_x^2,
theta_x theta_y, theta_y^2. Its moment map is the Gram matrix of
these three independent functions. That matrix is positive definite,
because a nonzero quadratic of this form cannot vanish identically
on the sphere. These functions have only sectors 0,2,-2. Since the
nonzero weights b^2 kappa_b^2 and a^2 kappa_a^2 do not change the
image, h at just one boundary can remove every component of C in
(4.3). The sole remaining real compatibility is therefore

    Im integral bar(Psi)
       [b^2 kappa_b Q_b-a^2 kappa_a Q_a] dOmega=0.           (4.4)

Thus (4.4), not six independent real obstructions, is the complete
shell Fredholm obstruction after allowing the unknown real second
displacements in the prescribed sectors.

For Q_R=f_R partial_r W_R and (1.1), (4.4) is automatic. Indeed
J=Im(bar(W) grad W) has div J=0 because W solves a real-coefficient
Helmholtz equation throughout A. Its integrated radial flux gives

    b^2 Im integral bar(W_b) partial_r W_b dOmega
       =a^2 Im integral bar(W_a) partial_r W_a dOmega.

Substitute W_R=-kappa_R Psi f_R with f_R real. The result is precisely
(4.4). This proves that there is no further *shell resonance*
obstruction in this setting. It does not prove the outgoing phase
problem solvable.

## 5. The exact m=1 outgoing phase equations

Use the positive convention

    T_l(t)=s P_l'(t)=-P_l^1(t),
    N_l=integral |exp(i phi)T_l|^2 dOmega
       =4pi l(l+1)/(2l+1),  l>=1.                          (5.1)

In particular exp(i phi)T_1=Psi. Write the m=1 part of Q_R as

    Q_R^(1)=exp(i phi) sum_{l>=1} qtilde_R,l T_l(t),
    q_R,l=Im qtilde_R,l in R.

A smooth outgoing m=1 field exterior to the inner sphere has the form

    Z^(1)=exp(i phi) sum_{l>=1} c_l [h_l(r)/h_l(a)]T_l(t).

Set tau_l=h_l(b)/h_l(a), sigma_l=Im tau_l. The two phase equations in
this sector are

    Im c_l=-q_a,l,
    Im(tau_l c_l)=-q_b,l.                                  (5.2)

There are no zero denominators sigma_l for l>=2. In fact sigma_l=0
is equivalent to the real two-by-two determinant of j_l,y_l at a,b
being zero, hence to a nonzero real radial solution vanishing at both
endpoints. Proposition 3.1 excludes it. At l=1, tau_1 is real, and

    q_b,1=tau_1 q_a,1                                     (5.3)

is required; Re c_1 is free. The Wronskian j_1 y_1'-j_1' y_1=r^(-2)
at a root yields

    1/y_1(R)=-R^2 kappa_R,
    tau_1=y_1(b)/y_1(a)=a^2 kappa_a/(b^2 kappa_b).

Consequently (5.3) equals (4.4), with the common normalization N_1.
For l>=2, (5.2) determines exactly

    c_l=C_l-i q_a,l,
    C_l=[Re(tau_l) q_a,l-q_b,l]/sigma_l.                    (5.4)

No conjugate of an outgoing solution is being treated as outgoing.
Only the real and imaginary parts of its numerical boundary
coefficients have been separated.

## 6. A necessary and sufficient smooth range criterion for this block

Call a sequence rapidly decreasing if sup_l (1+l)^m|c_l|<infinity for
every integer m>=0. Suppose the m=1 data have the smooth divisibility

    Q_R^(1)=Psi F_R(t),  F_R in C^infinity([-1,1]).

Then the isolated m=1 part of (1.3) admits a smooth outgoing Z^(1)
on r>=a and real smooth axisymmetric h_a,h_b if and only if (5.3)
holds and the sequence C_l in (5.4), l>=2, is rapidly decreasing.

**Proof.** Smooth spherical harmonic coefficients are rapidly
decreasing. In this unnormalized convention the squared norm (5.1)
is only polynomial in l, so the same characterization applies.
Thus necessity follows from (5.4).

Conversely, q_a,l are rapidly decreasing by smoothness. Choose any
Re c_1 and the coefficients (5.4). The resulting inner sphere data
are smooth. Their unique outgoing spherical Poisson solution has the
displayed radial coefficients. The series and every spatial derivative
converge on r>=a locally: the ratios h_l(r)/h_l(a) and fixed radial
derivatives are bounded by a fixed polynomial in l uniformly on each
compact radial interval [a,L], as follows from the Hankel estimates
in Section 9 and h_l'=h_{l-1}-(l+1)h_l/r. Thus the solution is smooth
up to the inner sphere; alternatively this is the smooth exterior
Dirichlet solution for those data.

The phase equations make (Z_R^(1)+Q_R^(1))/Psi real away from the
poles. It extends smoothly across them: its Z contribution is
sum c_l [h_l(R)/h_l(a)]P_l'(t), which converges with every derivative
on [-1,1], since fixed derivatives of P_l grow only polynomially in
l there. Dividing by kappa_R gives the required real h_R. QED.

Therefore failure of this criterion excludes any full second-order
solution, even if additional azimuthal sectors are allowed: the m=1
projection of the real h term is controlled only by the real m=0
component of h. Passing finite truncations is insufficient.

## 7. Exact actual forcing and its weighted-current identity

Here we apply the preceding formulas to the explicitly constructed
plane direction, conditional on the stated smooth first-order field.
The author source uses

    V=sum_{l>=0} X_l h_l(r)/h_l(a) P_l(t)
       +exp(2i phi) sum_{l>=2} Y_l h_l(r)/h_l(a)
                                   (1-t^2)P_l''(t),
    W_p=exp(irt)+V,
    K_R(t)=sum_{l>=2} Y_l h_l(R)/h_l(a) P_l''(t),
    W_p(R)=(1-t^2)bar(K_R)+Psi^2 K_R,
    f_R=-(Psi K_R+bar(Psi)bar(K_R))/kappa_R.                 (7.1)

The coefficients X_l,Y_l decrease faster than every geometric
sequence in the source's construction. In particular K_R is entire
in t. A bar on these functions in formulas restricted to real t means
ordinary complex conjugation; its entire extension is K_R^#(t)
=overline(K_R(overline(t))).

Define the complete radial derivatives

    A_R(t)=partial_r[exp(irt)+sum X_l h_l(r)/h_l(a)P_l(t)]|R,
    L_R(t)=sum Y_l h_l'(R)/h_l(a)P_l''(t).

Then partial_r W_p=A_R+Psi^2 L_R. Multiplication in (7.1) gives the
actual three quadratic amplitudes, including their signs:

    Q_R^(-1)=-exp(-i phi) s bar(K_R) A_R/kappa_R,
    Q_R^(1) =-exp( i phi) s [K_R A_R
                              +(1-t^2)bar(K_R)L_R]/kappa_R,
    Q_R^(3) =-exp(3i phi) s^3 K_R L_R/kappa_R.              (7.2)

Thus the m=1 forcing is smoothly divisible by Psi, and its quotient
extends to an entire function of t. This is the actual expression
whose projection enters (5.4); a different analytic forcing is not
a substitute for its analysis.

There is a useful coordinate-free expression for those coefficients.
Define

    F_l(R)=Im integral P_l'(t) bar(W_p(R)) partial_r W_p(R)
                   dOmega.

Then exactly

    q_R,l=-F_l(R)/(kappa_R N_l).                            (7.3)

Indeed the projection test function is Psi P_l', and from (1.1)
the imaginary part of bar(Psi) f_R partial_r W_p equals
-Im(bar(W_p)partial_r W_p)/kappa_R. Other azimuthal sectors integrate
to zero. Formula (7.3) follows.

Set J=Im(bar(W_p)grad W_p). Weighted integration of div J=0 gives

    b^2 F_l(b)-a^2 F_l(a)
       =integral_A grad(P_l'(t)) dot J dx
       =integral_A [P_l''(t)/r](d-t e_r) dot J dx.           (7.4)

For l=1 the right side vanishes because P_1'=1, recovering the
automatic compatibility. For l>=2 it is a genuine bulk term.
Ordinary current conservation therefore supplies no automatic
vanishing identity for every higher weighted moment. Formula (7.4)
does not assert that the actual bulk term, or the different transfer
defect in (5.4), is necessarily nonzero.

Replacing W_p by W_p-U_0 changes Q_R by -kappa_R Psi f_R. Its m=1
projection has real coefficients (the m=0 part of real f_R is real),
so every q_R,l and all range conclusions are unchanged.

## 8. Entire growth is a necessary test for the actual defect

The following converts the small denominator issue into a precise
analytic target. Define the exact transfer defect function

    N(t)=sum_{l>=2} n_l P_l'(t),
    n_l=Re(tau_l) q_a,l-q_b,l.                              (8.1)

For the actual forcing (7.2), this is an entire function. To justify
the coefficient assertion directly, if F is entire then its Taylor
polynomials approximate it uniformly on [-1,1] faster than every
geometric rate. Weighted orthogonality of P_l' against lower-degree
polynomials with weight 1-t^2 bounds its derivative-Legendre
coefficient by that approximation error times a polynomial in l.
Thus q_R,l are supergeometrically decreasing. Multiplication by
Re tau_l preserves that property, since tau_l is geometrically
bounded. This proves local uniform convergence of (8.1).

**Necessary growth condition.** If the actual m=1 second-order problem
has a smooth outgoing solution, there are finite constants C_0,C_1
such that, for every complex t,

    |N(t)| <= C_0 exp(C_1 sqrt(1+|t|)).                     (8.2)

**Proof.** By Section 6, n_l=sigma_l C_l with C_l rapidly decreasing.
Section 9 gives |sigma_l|<=C (ab)^l/(D_l E_l), where
D_l=(2l-1)!! and E_l=(2l+1)!!. Since D_l>=l! and E_l>=(l+1)!,
we may use the weaker denominator (l!)^2. The elementary Legendre
recurrence bounds the sum of absolute polynomial coefficients of
P_l by 3^l. Hence, with M=1+|t|,

    |P_l'(t)|<=l 3^l M^l.

Rapid decrease makes l|C_l| uniformly bounded. The absolute sum in
(8.1) is consequently bounded by a constant times

    sum_{l>=0} (3ab M)^l/(l!)^2 <= exp(2 sqrt(3ab M)).

The last inequality follows, for x>=0, by bounding the even terms of
exp(2 sqrt x): 4^l/(2l)! >=1/(l!)^2. This proves (8.2). QED.

In particular, strictly positive exponential growth along any complex
ray for the exact N would rule out a smooth second derivative. More
generally, any established growth exceeding order 1/2 suffices.
No such lower bound for the actual N is proved in this report.


# Proof and explicit dependency replacement

The complete analytic carrying texts below are extracted without changing their mathematical bytes from staged_continuation/phase_003/additional/m46.md (SHA256 33d77fd9d070692ce8db6bf64dad14e21c9c7d6d42216f9bc2eb66b9124a2464), original committed M46 proof at e08bc68db9459223029c051b941d75ec139c69c1. Their selected claims are proved in those texts, not assumed from historical verdicts. This new statement is universal over smooth m=0,2 first solutions. Accordingly their references to the existence/inverse certificate for the prescribed M33 solution are replaced by the direct argument below. None of that finite inverse or its all-m classification is used. The supplied old physical-family, toy-forcing, countermodel, numerical and unrelated transfer claims are not invoked.

## 1. The same complete first-order equation, with no finite cutoff

Smoothness and the real velocities imply f_R=s² g_R. Taking a twice antiderivative gives G smooth modulo degree 0,1. The identity

    (1-mu²)P_l''=-l(l-1)P_l+2 sum_(j<l,l-j even)(2j+1)P_j

follows by telescoping P_l' and using the Legendre differential equation. Thus K=(1-mu²)partial_mu² intertwines outgoing T_0 and T_2. The complete coefficient-one expansion p_R=sum(2j+1)i^j j_j(R)P_j gives

    sum_(l>=j+2,l-j even)(t_l-conjugate(t_j))G_l
          -i[j(j-1)/(2j+1)]I_jG_j
       =(i/2)(-i)^j I_jh_j(a).                       (A)

Indeed the boundary equation is (T_2-bar(T_0))bar(f_a)=bar(p_b)-bar(T_0)bar(p_a), and j_j(b)-bar(t_j)j_j(a)=i I_jh_j(a). Every row including j=0,1 is retained. Differencing A gives exactly the M46 equation for S_j=H_j, Y_j=G_j, d_j=j(j-1)/(2(2j+1)); its r_j is our right side. The antiderivative gauge is G_0=G_1=0. All H_j are bounded, in fact rapid, by smoothness.

For fixed R>0, the complete Bessel power series give

    j_l(R)=R^l/(2l+1)!![1+O(1/l)],
    y_l(R)=-(2l-1)!!R^(-l-1)[1+O(1/l)].              (B)

For j the remaining alternating series is O(1/l). For y normalize its positive finite part: the first correction is R²/[2(2l-1)], and the ratios thereafter are bounded by R²/(2l) for large l; its post-l factorial tail is smaller than every geometric sequence. These estimates prove B directly, uniformly at the two fixed radii. The recurrence and Wronskian follow from the same radial equation and j_0=sin r/r,y_0=-cos r/r. The exact formulas are also NIST DLMF 10.53.1–2, 10.51.2 (paper_id=DLMF; no arXiv or external inverse theorem), https://dlmf.nist.gov/10.53 and https://dlmf.nist.gov/10.51, checked against the actual spherical definitions.

Let A_s mean |u_l|<=CA^l/(l!)^s. Fixed shifts, polynomial/geometric factors, parity tails and finite alterations preserve A_s; coefficientwise multiplication sends A_s times A_t into A_(s+t). B gives I in A_2, nonzero large-tail e_j=t_j-bar(t_(j-2)) with |e_j|>=c(a/b)^(j-1), and the right side of the normalized tridiagonal equation in A_1. Each offdiagonal or diagonal correction is A_2. Bounded H therefore first gives H in A_1 from H=q-(operator-I)H. In particular G is A_1.

Setting the comparison S_j^0=(r_(j-2)^0-r_j^0)/(nu_j-nu_(j-2)), nu_j=y_j(b)/y_j(a) eventually, gives H-S^0 in A_3 by the same row identity, the exact t-nu identity, and one further bootstrap. This is the complete argument in the appended triple-factorial text, whose geometric denominator bound now follows from B and whose boundedness premise has just been supplied. No existence or low-core invertibility premise remains. All finite values affect only the explicitly retained finite polynomial errors. Consequently the appended exact real/imaginary equations prove the full A_5/A_7 first-radiation decomposition for EVERY smooth first solution in this statement.

## 2. Complete signed defect and its asymptotic

The appended range proof establishes the shell spectrum: writing the radial unknown as ru_l, the positive ground state -rj_1 on (a,b) excludes l>=2 by the added potential [l(l+1)-2]/r², and the l=0 sine spectrum cannot resonate because b-a is not pi. Thus I_l is nonzero for l>=2. It also derives the actual quadratic load, its full pole division, and the necessary E_2 bound for its outgoing self-sector.

Normalize precisely: in the appended proof Q=v W_r, the Taylor coefficient is Z=V/2, and the output basis is +sP_l'. Here H=-2Q and P_l^1=-sP_l'. Therefore h_(R,l)=2q_(R,l), x_l=-2C_l, and the SAME actual defect is

    N(z)=-1/2 sum_(l>=2) I_l x_l P_l'(z).             (C)

The -q0 part only adds a real multiple of Psi to Q and changes no self imaginary coefficient. The appended standing/radiation, actual Bessel-symbol, angular conversion, compact-beta Watson, and completed-product proofs give, on z=T exp(i(pi/2+theta)) with 0<theta_1<=theta<=theta_2<pi/2,

    Ev N(z)=K_b^0(z)(W_b^0)#(z)/w [B_*+O(w^-1)],
    w=(ib³z/4)^(1/3), arg(ib³z/4)=-pi+theta,
    B_*=1/[kappa_a a xi^4]-1/[kappa_b b xi²]<0,
    xi=a/b, kappa_R=j_1'(R),
    K_b^0(z)=2i A_b b³z e^(-ibz)[1+O(z^-1)],
    (W_b^0)#(z)=-gamma_b w³ e^(3w)/(2sqrt(3))[1+O(w^-1)].  (D)

Their proofs are included as actual text. The main closure points are: full signed real/imaginary bootstrap leaves standing times E_7 errors; every standing coefficient has an exact positive-support localized signed Mellin representation; all lower angular and double commutator tails retain that representation with their full exponential integer errors; the two outer first densities both equal -3b²/4, leaving the Q ratio 1-1/w; the full completed Gegenbauer transfer is derived by its pure-exponential kernel and translated resolvent, not by multiplying transferred factors. The two-radius coefficient B_* has strictly negative terms since kappa_a<0<kappa_b. Errors are bounded by a polynomial times exp(bT cos theta+C T^(1/7)) plus a strict linear gap, whereas the retained term has the additional positive 3Re w of size T^(1/3). These facts yield the precise asymptotic D, with every finite low mode absorbed only in a lower growth class; no signed Gaunt term is dropped on the basis of its size alone.

## 3. Exact tilt and its strictly smaller carrier

The added first incident c j_1(r)mu has zero trace on both spheres, so v_R stays fixed. Its radial derivative is c kappa_R mu. The added second incident -2c j_1(r)mu also has zero trace, so subtracting it leaves an outgoing second field with unchanged wall values. Directly the self imaginary forcing divided by s changes by 2mu Im[c(T_RG)'']. The derivative identity

    mu P_n''=(n-1)P_n'+sum_(j<n,n-j even)(2j+1)P_j'

follows by differentiating mu P_n'=nP_n+P_(n-1)'. Using A yields exactly the stated correction to x_l, with D_l=(l²-1)G_l-(2l+1)H_(l+2). In particular D is A_1. Since I is A_2, sum I_lD_lP_l' is E_3. Writing Re_# F=(F+F#)/2, C gives, up to a finite polynomial,

    delta N=1/2 Re_#[-ic partial_z(e^(-ibz)-bar(T_0)e^(-iaz))]+E_3. (E)

This uses I_l h_l(a)=-i[j_l(b)-bar(t_l)j_l(a)], not a magnitude approximation. The error in replacing bar(t_l) by nu_l=y_l(b)/y_l(a) is A_2; applied coefficientwise to j_l(a) it yields another E_3. By B, |nu_l|<=C xi^(l+1).

For all complex z, the Legendre integral gives |P_l(z)|<=(|z|+sqrt(|z|²+1))^l<=(2|z|+1)^l. Combined with (2l+1)!!>=2^l l!, this proves

    |sum_(l>=0)(2l+1)(-i)^l nu_l j_l(a)P_l(z)|
       <=C(1+|z|)^M exp((a²/b)|z|).

A unit-radius Cauchy estimate proves the same bound for its derivative. Finite exceptions are polynomials. Choose a fixed small positive theta and a small closed interval around it such that b cos theta>a²/b throughout. Formula E and reflection then imply

    |Ev delta N(z)|<=C_c(1+T)^M exp(bT cos theta)+C_c exp(A_c T^(1/3)). (F)

The expression D is bounded below by a positive polynomial power times exp(bT cos theta+3Re w), where Re w>=c_0 T^(1/3)>0. Dividing F by that lower bound tends to zero. Thus Ev(N+delta N) retains D's nonzero leading term for EVERY fixed c. It cannot be E_2. If x(c) were rapid, C and I in A_2 would make N+delta N E_2 (the direct series estimate in the appended range proof), a contradiction. This proves the first conclusion.

## 4. The actual J cannot be rapid

The recurrence for y and B give |w_l/w_(l+2)|<=C/l² and eventual growth of |w_l| faster than every power. The regular j_l(a) part of x(c) and its D_l term are rapid. Modulo rapid sequences,

    x_(2n)(c)=x_(2n)+Im(c) w_(2n),
    x_(2n+1)(c)=x_(2n+1)-Re(c) w_(2n+1).

If J is rapid, q_l=x_l/w_l satisfies q_(l+2)-q_l=J_l/w_(l+2). This is absolutely summable on each parity; write its limits A_even,A_odd. Then

    x_l-A_parity w_l=-sum_(n>=l,n-l even) [w_l/w_(n+2)] J_n.

For large l the absolute ratios are bounded by C/l² times a geometric series in n-l (indeed they decrease factorially). Multiplying by any prescribed power of l and using the corresponding rapid bound for J proves that the displayed residual is rapid. The choice c=A_odd-i A_even would make x(c) rapid, contradicting Section 3. Thus the complete J is nonrapid. This is an infinite-tail conclusion, independent of finite numerical values or guessed parity limits.

## 5. Physical scope and harmless finite changes

Differentiating the full real radial boundary equation gives V_R+2v_R W_r+eta_R kappa_R Psi-(2/R)v_R² kappa_R Psi=0. Its self projection is exactly the sequence equation already used. Thus its failure excludes the claimed smooth second field, including both entire zero walls. Any second incident with only finitely many spherical harmonic degrees changes only finitely many of these self rows: after subtracting that explicit regular solution, the outgoing problem is unchanged at higher degrees. It cannot remove the obstruction. A phase-compatible outgoing first self-mode lambda h_1(r)Psi has cross terms only in azimuthal sectors 0,2, while its square changes only self degree 1; this likewise cannot affect higher self rows. These statements do not assume an all-m homogeneous classification.

For general fixed k,d rotate and use y=k O^T x. The plane remains exactly exp(ik x dot d), velocities scale by k^-1, and the far field by F(O^T hat x)/k. The contradiction is the same for this auxiliary scaled local route. No actual nonlinear continuation, single-plane counterpair or original uniqueness conclusion follows from it.

## Reproducibility and first open physical implication

The attached proofs contain exact identities and convergent infinite-series estimates; their finite checkers are optional transcription tests, not premises. assemble.py records precisely which immutable source lines supply each carrying text. The independent native verifier receives this entire selected proof and those texts. The next physical issue is whether an infinite entire second-incidence correction can repair the jet and, more substantially, whether any repaired jets converge to an actual global exterior field and a path reaching p. No fixed-degree incidence correction can do so at second order under the stated first-jet assumptions.
