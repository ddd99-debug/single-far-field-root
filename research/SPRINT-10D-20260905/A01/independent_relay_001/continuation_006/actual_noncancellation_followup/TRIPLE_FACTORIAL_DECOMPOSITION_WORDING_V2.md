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
For the positive carrier statement in Section 6 we also use the
explicit tail consequence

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

Choose a sufficiently large integer L≥4 such that, for l≥L−2,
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
The finite initial conventions are part of the comparison. Their
polynomial differences from the actual field remain inside E,F,H
in (24); multiplying such a polynomial by a standing function can
have exponential type, so they are never discarded from that identity.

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
factors in (3) have A_1 coefficients, and the displayed formula
defining Q in Section 7 uses only their finite sums and products.
Section 2 therefore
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
