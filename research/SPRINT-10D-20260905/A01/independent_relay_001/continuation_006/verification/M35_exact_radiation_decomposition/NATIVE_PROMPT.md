Run_id: 20260908T191515Z_c0d6ca07f94e. Statement: # Exact factorial decomposition of the actual first-order direction

This is an auxiliary theorem at the complex dipole base. It does not
resolve the original fixed-plane inverse-obstacle conjecture.

Set k=1,d=e_z and let a,b be the first two positive roots of j1, in
(4.493,4.494) and (7.725,7.726). Put xi=a/b, beta=b*b/a,
h_l=j_l+i y_l, tau_l=h_l(b)/h_l(a), kappa_R=j1'(R).
Take the actual infinite first-order solution X,Y,S of the COMPLETE
accompanying first-order boundary system, including its exact finite
certificate and analytic infinite inverse proof; no previous verdict
is a premise. In particular S is bounded, HS=q with the tridiagonal
rows displayed in the new proof, Y_l=S_l-S_(l+2), and

    Y_l=C*(-i)^l*beta^l/(2*l-3)!!*(1+O(1/l)),
    C=xi/[2*b*b*(1-xi*xi)].

For every sufficiently large integer L the following definitions are
valid. For l>=L-2 put nu_l=y_l(b)/y_l(a), and for lower l put
nu_l=Re tau_l. The denominators y_l(a),y_l(b) do not vanish there,
and nu_j-nu_(j-2), e_j=tau_j-conj(tau_(j-2)) have absolute values
bounded below by c*xi^(j-1) for j>=L. Put

    r_j^0=(-i)^j*[j_j(b)-nu_j*j_j(a)]/2,
    S_j^0=(r_(j-2)^0-r_j^0)/(nu_j-nu_(j-2))  for j>=L,
    S_j^0=0 for 2<=j<L,
    Y_j^0=S_j^0-S_(j+2)^0 for j>=2, Y_0^0=Y_1^0=0.

Set alpha_a,l=Y_l, alpha_b,l=tau_l*Y_l, alpha_a,l^0=Y_l^0,
alpha_b,l^0=nu_l*Y_l^0 and K_R=sum_(l>=2)alpha_R,l P_l''.
Define K_R^0 with alpha^0. Let A_s be the sequences satisfying
|u_l|<=C*A^l/(l!)^s for finite positive C,A, for all indices.
The constants and L may depend on a,b; no numerical threshold is asserted.

1. S,Y,Y^0 are in A_1, while S-S^0,Y-Y^0 and alpha_R-alpha_R^0
   are in A_3. Thus E_R=K_R-K_R^0 is entire with
   |E_R(t)|<=C0 exp(C1*(1+|t|)^(1/3)). For F#(t)=conj(F(conj(t))),
   (K_R^0)#(t)=K_R^0(-t), and K_R#(t)-K_R(-t) has that same bound.
   This does not bound K_R(-iT) by itself.

2. Set lambda_R,l=h_l'(R)/h_l(R), mu_R,l=y_l'(R)/y_l(R) at the
   large indices and mu_R,l=Re lambda_R,l at lower indices. Define
   B by (Bu)_j=-j(j-1)u_j+2(2j+1)sum_(l>j,l=j mod2)u_l.
   Put L_R=sum lambda_R,l alpha_R,l P_l'',
   g_R,l=-i(2l+1)i^l/[R^2 h_l(R)], G_R=sum g_R,l P_l and
   P_R=sum lambda_R,l(B conj(alpha_R))_l P_l+G_R.
   Define the comparison L_R^0,P_R^0 by mu,alpha^0, and
   g_R,l^0=-(2l+1)i^l/[R^2 y_l(R)] at large indices, zero below.
   Every linear difference L_R-L_R^0,P_R-P_R^0,G_R-G_R^0 has
   A_3 coefficients in its displayed basis. The individual factors
   J_R^(2)K_R and J_R^(0)((1-t^2)K_R#), where
   J_R,l=Im lambda_R,l=1/[R^2|h_l(R)|^2], also have A_3 coefficients.

3. With V_2 acting diagonally by nu_l in the P_l'' basis, the exact
   pair radiation remainder R_rad=K_b-V_2K_a=E_b-V_2E_a has A_3
   coefficients and is nonpolynomial. More precisely,

       lim_(T->+infinity) T^(-1/3) log|R_rad(iT)|=3*b/4^(1/3)>0.

   This is a lower-growth result for R_rad only, not for the actual
   second-order defect N.

4. The actual central second-order load is the entire function

       q_R=Q_R(K_R,L_R,P_R),
       Q_R(K,L,P)=-[KP+(1-t^2)K#L-K#P#-(1-t^2)KL#]/(2i*kappa_R).

   Its comparison q_R^0=Q_R(K_R^0,L_R^0,P_R^0) is odd in t.
   The exact twelve-term expansion of q_R-q_R^0 in equation (24)
   of the complete proof holds. No A_3 growth bound is asserted for
   this quadratic difference: every product cross term is retained.

5. Write q_R=sum_(l>=1)q_R,l P_l', and define

       N=sum_(l>=2)[Re tau_l*q_a,l-q_b,l]P_l',
       N_nu=sum_(l>=2)[nu_l*q_a,l-q_b,l]P_l'.

   The coefficients q_R,l belong to A_1, and
   (Re tau_l-nu_l)q_a,l belong to A_5. Consequently
   |N-N_nu|<=C0 exp(C1*(1+|t|)^(1/5)). N has a global bound
   C exp(C' sqrt(1+|t|)) if and only if N_nu does, with possibly
   different constants. The nu transfer acts on the product's
   OUTPUT coefficients. Its decomposition in equation (27) keeps
   all quadratic cross terms; it is not a transfer of each input.

6. For any E=sum u_l P_l'' with u in A_3, its Taylor coefficients
   e_n are also in A_3. The ordinary Borel transform

       B_E(zeta)=sum_(n>=0)n!*e_n*zeta^(-n-1)

   is holomorphic for zeta!=0, has near-zero bound
   C/|zeta|*exp(C'/sqrt(|zeta|)), and for every r>0 satisfies
   E(t)=(1/(2*pi*i))*integral_(|zeta|=r) exp(zeta*t)B_E(zeta)dzeta
   with positive contour orientation. For E=R_rad, zero is an
   essential Borel singularity. No standing-term endpoint germ or
   actual N noncancellation follows from this representation alone.

All assertions concern the exact infinite first-order construction.
No finite coefficient probe, numerical reflected-ray approximation,
unproved slow reflected factor or previous PASS is a premise. In
particular, no actual second-order nonrange theorem, nonlinear family,
plane endpoint, unrestricted uniqueness, or original same-data pair
is asserted.
. Proof:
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


# Complete accompanying file: proof.md

```text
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

## 9. Rigorous small denominators and an exact hostile forcing

For real R>0 the elementary spherical identities imply

    |j_l(R)|<=R^l/E_l,
    D_l R^(-l-1)<=|h_l(R)|
          <=D_l R^(-l-1)exp(R^2/(l+1)).                     (9.1)

For clarity these are all-order bounds. The first follows from

    j_l(R)=R^l/[2^(l+1)l!] integral_{-1}^1
                    exp(iRs)(1-s^2)^l ds

and the beta integral. For the second use the finite positive identity

    |h_l(R)|^2=sum_{m=0}^l
       [(2m)!(l+m)!/(2^(2m)(m!)^2(l-m)!)] R^(-2m-2).

The m=l term is D_l^2 R^(-2l-2). Relative to it, the ratio between
successive terms p-1 and p, p=l-m, is

    2(l-p+1)R^2/[p(2l-2p+1)(2l-p+1)]
       <=2R^2/[p(l+1)].

The exponential series bounds the sum by exp(2R^2/(l+1)); take square
roots. The finite identity can also be proved by the initial values
and the spherical recurrence; it is recorded in DLMF 10.49.17–18.

As j_l,y_l are real on the positive axis,

    |sigma_l|
      <=|j_l(b)|/|h_l(a)|
          +|j_l(a)||h_l(b)|/|h_l(a)|^2
      <= a(ab)^l/(D_l E_l)
          [1+(a/b)^(2l+1)exp(b^2/(l+1))]
      <= C(a,b)(ab)^l/(D_l E_l).                           (9.2)

Thus the denominators in (5.4) are superfactorially small even though
they are all nonzero for l>=2.

Consider now the explicit analytic forcing, distinct from (7.2),

    Q_a=0,
    Q_b=i exp(i phi) sum_{l>=2} T_l(t)/l!
       =i Psi sum_{l>=2} P_l'(t)/l!.                       (9.3)

Its quotient by Psi is entire, so it is globally real analytic on
the sphere and smoothly divisible at both poles. It has no l=1
coefficient. All shell Green conditions are therefore satisfiable
by the real second displacements, by Section 4. Every finite m=1
system is also solvable. But (5.4) forces

    |C_l|=1/[l! |sigma_l|]
       >=D_l E_l/[C(a,b) l! (ab)^l]
       >=(l+1)!/[C(a,b)(ab)^l] -> infinity.                (9.4)

It cannot be the boundary sequence of a smooth outgoing field.
This gives an exact counterexample to the implication
“analytic forcing plus all shell Green compatibilities implies
outgoing phase solvability.” It is not a counterexample to second
order solvability for the specific plane-generated forcing.

## 10. The remaining l=1 freedom has a genuine auxiliary realization

The free real coefficient in the normalized l=1 channel is not an
extra scalar obstruction. There is an exact auxiliary family with
the original Herglotz incident field U_0 fixed. For small real delta set

    C(delta)=(exp(2i delta)-1)/2,
    U_delta=[j_1(r)+C(delta)h_1(r)]Psi
           =exp(i delta)[cos(delta)j_1(r)-sin(delta)y_1(r)]Psi.

The implicit function theorem gives real simple roots a(delta),b(delta)
near a,b of cos(delta)j_1-sin(delta)y_1. Both complete spherical
boundaries are zero boundaries of the same total field, and its
scattered part C(delta)h_1 Psi is outgoing with its source at the
origin, hidden in both balls. Their individual exteriors are connected.

At delta=0, C'(0)=i and

    R'(0)=y_1(R)/kappa_R,
    partial_delta U_delta|0=i h_1(r)Psi.

At r=a the normalized boundary coefficient i h_1(a)=-y_1(a) is real,
exactly the free direction in (5.4). Taking delta of order epsilon^2
illustrates the second-order homogeneous freedom. This family uses
the complex Herglotz incident field j_1 Psi, not coefficient-one
plane incidence. It provides no original-goal counterexample.

## 11. What remains open for the actual plane direction

The source's exact first-order tail equation HS=q implies, for large j,

    |S_j-q_j|<=30j H^*_(j-2) ||S||_infinity,
    H_l^*=8^(2l+1)/[(2l-1)!!(2l+1)!!].

Thus its leading tail is indeed controlled by the explicit forcing q,
with a superfactorial correction. This statement alone does not
establish the asymptotics of (8.1): (7.2) contains products of K with
its conjugate and with complete incident and outgoing radial
derivatives, followed by a transfer difference between two radii.
Possible cancellation must be treated at that combined level.

The root's 768-bit finite-matrix probe shows very large forced
coefficients stable across cutoffs 48,64,80. It explicitly does not
enclose the infinite first-order tail. Its output is therefore useful
diagnostic evidence, not a proof that C_l fails rapid decrease.

An independently checked basis conversion: in the recorded probe,

    T=+(K D0+bar(K)D2)/kappa_R

is used before imaginary projection. The controller confirms that
the probe uses the negative Condon–Shortley basis P_l^1=-sP_l',
whereas this report uses T_l=+sP_l'. In (7.2), Q_R^(1)=-exp(i phi)s T;
its projection against P_l^1 therefore has the positive integrand
implemented in that program. Consequently its stored q_a,q_b and
`forced_inner_coefficient_real` are the negatives of the q and C
defined in (5.4). Their magnitudes and the growth diagnostic are
unchanged. This is a basis conversion, not a mathematical sign error.
This audit preserves the source bytes and records that conversion.

The first exact unclosed condition is now explicit: prove that the
actual sequence

    [Re(tau_l)q_a,l-q_b,l]/Im(tau_l)

is not rapidly decreasing, or prove a lower growth bound contradicting
(8.2) for the entire function (8.1). Neither shell compatibility nor
a finite sequence of large coefficients settles this. The coupled
m=-1/3 outgoing range also remains independent; this report does not
certify its infinite inverse. No claim of a nonlinear continuation,
or of its impossibility, is made.

## 12. Inputs, sources and reproducibility boundary

Full author files read for this audit (relative to continuation_006):

- `root_second_order/SECOND_ORDER_RESEARCH.md`, SHA-256
  `4c304b14ccce0aa16d7e3e1f5e79dd22b3c4265cd219802309e438e221f8f6ec`.
- `shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md`,
  SHA-256 `7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11`.
- `root_second_order/actual_forcing_arb_probe.py`, SHA-256
  `3ec898b4b8c8766fa24b26131577c1487b73f5e5f5bd81d2cd4a712b28b09c6e`.

The diagnostic JSON header and representative entries were read, not
promoted to an infinite certificate:

- `root_second_order/actual_forcing_arb_probe.json`, SHA-256
  `2073f7a193cbd5283b65f51ce64b790ba39669bc52a0e60fe1986777dd132a43`.

Primary normalization locators are
[DLMF 10.50.1, spherical Wronskian](https://dlmf.nist.gov/10.50.E1),
[DLMF 14.7, associated Legendre polynomials](https://dlmf.nist.gov/14.7),
and [DLMF 10.49.18, finite Hankel-square identity](https://dlmf.nist.gov/10.49.E18). The Taylor,
all-resonance exclusion, moment-map reduction, exact range test,
weighted-current identity and hostile forcing are derived here.

`exact_angular_checks.py` uses only the Python standard library and
exact rational arithmetic. Its finite checks are supporting
transcription tests, while Sections 2–9 contain the all-degree proofs.
No Arb finite block was rerun here. No native verifier, installation,
publication or B work was performed. The report is an author-level
independent mathematical audit awaiting any controller-selected review.


# Complete accompanying file: HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md

```text
# The homogeneous kernel and robustness of the m=1 second-order defect

Independent exact companion, 2026-09-09. No native verifier was called.
This concerns only the auxiliary complex dipole base, not an original
coefficient-one plane counterexample.

Dependency tags:

- `UNCONDITIONAL_FROM_AUXILIARY_SPHERICAL_BASE` for the transfer-sign theorem.
- `CONDITIONAL_ON_EXPLICIT_M0_M2_COMMUTATOR_INJECTIVITY` for the complete
  kernel classification and robustness for all first-order solutions.

The stated injectivity premise is exactly the homogeneous infinite
operator treated in Sections 3–7 of the full first-order author proof,
not a conclusion inferred from a finite truncation or an earlier PASS.
The argument below does not reproduce that finite Arb certificate.
It makes the premise precise, derives the full-kernel conclusion from
it, and proves that its only freedom cannot alter the nonresonant
m=1 second-order forcing.

## 1. Exact all-degree signs of the outgoing transfer factors

Let a,b be the first two positive roots of j_1; k=1. Put

    tau_l=h_l(b)/h_l(a),  h_l=j_l+i y_l.

Then

    Im tau_0<0,  Im tau_1=0,  Im tau_l>0 for every l>=2.     (1.1)

**Proof.** Since h_l has no positive real zero, choose a continuous
argument alpha_l(r) on [a,b]. The Wronskian gives

    alpha_l'(r)=Im(h_l'(r)/h_l(r))
               =1/[r^2|h_l(r)|^2]>0.                       (1.2)

Use the exact positive polynomial

    |h_l(r)|^2=sum_{m=0}^l c_lm r^(-2m-2),
    c_lm=(2m)!(l+m)!/[2^(2m)(m!)^2(l-m)!].                 (1.3)

For each fixed m>=1 its coefficient strictly increases with l>=m:

    c_(l+1),m/c_lm=(l+1+m)/(l+1-m)>1.

The m=0 coefficient is one, and the additional coefficients are
positive. In particular |h_l(r)|^2>|h_1(r)|^2 for every l>=2 and r>0.

From h_1(r)=-exp(ir)(1+i/r)/r, a continuous argument is
alpha_1=r+pi+atan(1/r). At a and b, tan R=R and the two roots lie in
successive positive tangent branches, so

    b-a=pi+atan b-atan a,
    alpha_1(b)-alpha_1(a)=pi.                              (1.4)

Equations (1.2)–(1.4) imply

    0<alpha_l(b)-alpha_l(a)<pi,  l>=2.

Thus their sine, and hence Im tau_l, is positive. For l=1 the sine
vanishes. Finally h_0=-i exp(ir)/r, so its argument increment is b-a,
which by (1.4) belongs to (pi,3pi/2). This sine is negative. QED.

The identity (1.3) and its elementary bounds are included in Section 9
of SECOND_ORDER_RANGE_AUDIT.md. This proof establishes the strict
signs for all angular degrees without numerical sampling.

## 2. The precise m=0/2 injectivity premise

Write Psi=theta_x+i theta_y, t=theta_z, and Q_l(t)=(1-t^2)P_l''(t).
Define B on rapidly decreasing coefficient sequences by

    (BY)_j=-j(j-1)Y_j
           +2(2j+1)sum_{l>j, l=j mod 2}Y_l,
    Y_0=Y_1=0.

The premise is:

    [B diag(tau)-diag(bar(tau))B]Y=0
      and Y rapidly decreasing  ==>  Y=0.                 (2.1)

In the first-order proof this follows from bounded invertibility on
ell-infinity of the explicit tridiagonal tail operator. More precisely,
put S_j=sum_{l>=j,l=j mod 2}Y_l, delta_j=tau_j-bar(tau_j),
d_j=j(j-1)/[2(2j+1)] and e_j=tau_j-bar(tau_(j-2)). Subtracting rows
turns (2.1) into HS=0 with

    (HS)_j=[1+d_j delta_j/e_j+d_(j-2)delta_(j-2)/e_j]S_j
      -[d_(j-2)delta_(j-2)/e_j]S_(j-2)
      -[(1+d_j)delta_j/e_j]S_(j+2),  j>=2.                  (2.2)

Missing S_0,S_1 terms have zero coefficients. The full author proof
shows all e_j nonzero and H invertible on ell-infinity by a finite
Arb inverse together with a quantitative infinite-tail estimate.
For the present theorem it is enough to assume precisely (2.1).

## 3. Complete homogeneous kernel under that premise

**Theorem 3.1.** Assume (2.1). Let W be a smooth outgoing Helmholtz
solution on r>=a such that

    W(R theta)=Psi(theta) h_R(theta),  R=a,b,
    h_a,h_b real and smooth on S^2.                        (3.1)

Then

    W(x)=t_0 i h_1(r)Psi(theta) for some real t_0.          (3.2)

In particular the homogeneous first-order kernel is one-dimensional
over R. All boundary and outgoing hypotheses in this statement are
part of the theorem; it does not classify arbitrary shell solutions.

**Proof.** An azimuthal mode m of W corresponds to mode m-1 of h_R.
Because h_R is real, its modes occur in conjugate pairs. Hence the
W phase condition decomposes into independent pairs

    m <--> 2-m,

with the singleton m=1. Smooth azimuthal projections are obtained by
integration of the rotation action and preserve both Helmholtz and
outgoing radiation. Keeping the real h_R modes -1,1 gives the paired
W sectors 0,2 and preserves (3.1), including smooth pole behavior.

Write that pair as

    W_02=sum X_l h_l(r)/h_l(a) P_l(t)
       +exp(2i phi)sum Y_l h_l(r)/h_l(a) Q_l(t).

Smoothness implies rapid decrease of X,Y; the nonunit harmonic norms
are polynomial in l, which does not change this property. At r=a,
the phase condition says W_0=bar(W_2) as polar amplitudes, giving
X=bar(BY). At r=b it says diag(tau)X=bar(B diag(tau)Y). Taking the
conjugate of the latter and eliminating X gives exactly (2.1).
Therefore Y=0 and X=0.

Subtract this zero pair and call the remaining outgoing field W_*.
It still satisfies (3.1), and has no m=0 or m=2 modes. Pointwise,

    bar(W_*(a,theta)) W_*(b,theta)
        =|Psi(theta)|^2 h_*,a(theta)h_*,b(theta) in R.

Using an orthonormal spherical harmonic basis and writing c_lm for
the inner coefficients, orthogonality gives

    0=Im integral bar(W_*(a))W_*(b) dOmega
      =sum_(l,m) Im(tau_l)|c_lm|^2.                        (3.3)

The sum converges absolutely, since the boundary data are smooth
and tau_l are bounded. There is no l=0 contribution: its only
azimuthal mode would be m=0, already removed. By (1.1), every l>=2
coefficient in (3.3) vanishes. Only l=1 remains.

Of the l=1 possibilities, m=0 is absent. The m=-1 phase partner
would be m=3, which cannot occur at degree one, so (3.1) also forces
m=-1 to vanish. Thus W_*(a)=c Psi with c real, and outgoing separation
gives W=c h_1(r)Psi/h_1(a). Since h_1(a)=i y_1(a) and y_1(a) is
nonzero real, this is exactly (3.2). Conversely i h_1(R)=-y_1(R)
at either root, so every field (3.2) satisfies (3.1). QED.

## 4. The nonresonant m=1 quadratic defect is invariant

Take the additive particular plane direction W_p=exp(iz)+V in
azimuthal sectors 0,2, with real f_p,R in sectors -1,1 and

    W_p(R)=-kappa_R Psi f_p,R.

By Theorem 3.1, every other smooth outgoing correction for the same
incident direction differs by

    W_t=W_p+t i h_1(r)Psi,  t in R.

Its velocity is

    f_t,R=f_p,R+t f_0,R,
    f_0,R=y_1(R)/kappa_R,                                 (4.1)

because i h_1(R)=-y_1(R). For Q_t,R=f_t,R partial_r W_t(R),

    Q_t,R-Q_p,R
      =t[f_p,R i h_1'(R)Psi+f_0,R partial_r W_p(R)]
         +t^2 f_0,R i h_1'(R)Psi.                         (4.2)

The bracket has only azimuthal sectors 0,2: its first term is a
product of modes -1,1 with mode 1, and its second is a real constant
times the 0,2 derivative. Hence it makes no m=1 contribution. The
last term is a constant multiple of Psi and therefore lies entirely
in (l,m)=(1,1). It follows exactly that

    q_t,R,l=q_p,R,l for every l>=2.                        (4.3)

Here q means the imaginary coefficient in the positive basis
exp(i phi)s P_l', as in the range audit. Consequently the entire
nonresonant transfer defect N(t) of that audit, and the rapid-decay
condition for C_l, are independent of the homogeneous freedom.

For completeness the l=1 imaginary increment is t^2 y_1(R), since
Im(i h_1'(R))=j_1'(R)=kappa_R. It satisfies the resonance relation
automatically because tau_1=y_1(b)/y_1(a).

For the interpolating incidence derivative W_p-U_0, the same claim
holds. Its extra derivative -kappa_R Psi, multiplied by real f,
does not contribute to any imaginary m=1 coefficient of degree
l>=2. No incident-path convention is being silently changed.

Thus any rigorous nonresonant m=1 second-order obstruction for the
explicit particular plane direction would apply to every smooth
first-order solution of that direction, under (2.1). The obstruction
itself is not established by this kernel theorem.

## 5. Proof boundary

This companion uses the complete first-order author statement/proof
as an explicit conditional source for (2.1), at SHA-256
`7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11`.
It does not claim a separate fresh verification of that certificate.
The transfer sign proof and reduction of all other azimuthal sectors
are independent exact calculations.

The auxiliary base is a complex Herglotz field. There is no continuation
to the target coefficient-one plane, no exact original same-data pair,
and no claim that first-order kernel classification is an implicit
function theorem. The actual higher-order noncancellation problem
remains exactly as specified in Section 11 of the range audit.

```


# Complete accompanying file: exact_angular_checks.py

```python
"""Exact rational transcription tests; not substitutes for all-degree proofs.

Standard library only. No floating arithmetic, special-function packages,
native verifier, or first-order finite matrix computation is used.
"""
from fractions import Fraction as F
from pathlib import Path
import json


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    r = [F(0)] * max(len(p), len(q))
    for j, c in enumerate(p):
        r[j] += c
    for j, c in enumerate(q):
        r[j] += c
    return trim(r)


def scale(p, c):
    return trim([F(c) * x for x in p])


def mul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for j, c in enumerate(p):
        for k, d in enumerate(q):
            r[j + k] += c * d
    return trim(r)


def der(p):
    return trim([j * p[j] for j in range(1, len(p))] or [F(0)])


def integ(p):
    return sum((2 * p[j] / (j + 1) for j in range(0, len(p), 2)), F(0))


MAX_DEGREE = 64
P = [[F(1)], [F(0), F(1)]]
for l in range(1, MAX_DEGREE):
    P.append(scale(add(scale(mul([0, 1], P[-1]), 2*l+1),
                       scale(P[-2], -l)), F(1, l+1)))

checks_D = []
checks_norm = []
for n in range(1, MAX_DEGREE+1):
    dp = der(P[n])
    norm = integ(mul([1, 0, -1], mul(dp, dp)))
    exact_norm = F(2*n*(n+1), 2*n+1)
    assert norm == exact_norm
    checks_norm.append(n)
    if n >= 3:
        # Divide the Condon–Shortley identity by -sqrt(1-t^2).
        lhs = mul([1, 0, -1], der(der(dp)))
        rhs = scale(dp, -(n-1)*(n-2))
        for j in range(1, n-1):
            if j % 2 == n % 2:
                rhs = add(rhs, scale(der(P[j]), 4*(2*j+1)))
        assert trim(lhs) == trim(rhs)
        checks_D.append(n)

# Moment map in basis (theta_x^2, theta_x theta_y, theta_y^2),
# after dividing its Gram matrix by 4*pi/15.
gram = [[F(3), F(0), F(1)],
        [F(0), F(1), F(0)],
        [F(1), F(0), F(3)]]
principal_minors = [gram[0][0], gram[0][0]*gram[1][1],
                    gram[1][1]*(gram[0][0]*gram[2][2]-gram[0][2]**2)]
assert principal_minors == [F(3), F(3), F(8)]

result = {
    "status": "PASS_EXACT_FINITE_TRANSCRIPTION_CHECKS",
    "arithmetic": "fractions.Fraction; no rounding or truncation error",
    "D_degrees": checks_D,
    "derivative_Legendre_norm_degrees": checks_norm,
    "scaled_Gram_principal_minors": [str(x) for x in principal_minors],
    "scope": "Finite exact angular checks only. All-degree identities, range theorem, "
             "and resonance proof are analytic in the companion report. "
             "No actual quadratic-forcing tail or nonlinear construction is certified."
}
path = Path(__file__).with_name("exact_angular_checks.json")
path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))

```


# Complete accompanying file: exact_angular_checks.json

```text
{
  "status": "PASS_EXACT_FINITE_TRANSCRIPTION_CHECKS",
  "arithmetic": "fractions.Fraction; no rounding or truncation error",
  "D_degrees": [
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    13,
    14,
    15,
    16,
    17,
    18,
    19,
    20,
    21,
    22,
    23,
    24,
    25,
    26,
    27,
    28,
    29,
    30,
    31,
    32,
    33,
    34,
    35,
    36,
    37,
    38,
    39,
    40,
    41,
    42,
    43,
    44,
    45,
    46,
    47,
    48,
    49,
    50,
    51,
    52,
    53,
    54,
    55,
    56,
    57,
    58,
    59,
    60,
    61,
    62,
    63,
    64
  ],
  "derivative_Legendre_norm_degrees": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    13,
    14,
    15,
    16,
    17,
    18,
    19,
    20,
    21,
    22,
    23,
    24,
    25,
    26,
    27,
    28,
    29,
    30,
    31,
    32,
    33,
    34,
    35,
    36,
    37,
    38,
    39,
    40,
    41,
    42,
    43,
    44,
    45,
    46,
    47,
    48,
    49,
    50,
    51,
    52,
    53,
    54,
    55,
    56,
    57,
    58,
    59,
    60,
    61,
    62,
    63,
    64
  ],
  "scaled_Gram_principal_minors": [
    "3",
    "3",
    "8"
  ],
  "scope": "Finite exact angular checks only. All-degree identities, range theorem, and resonance proof are analytic in the companion report. No actual quadratic-forcing tail or nonlinear construction is certified."
}

```


# Complete accompanying file: FULL_FIRST_ORDER_KERNEL.md

```text
# Full first-order freedom at the complex dipole base

Root author candidate, not yet independently or natively verified.
It is a complete linearized kernel statement using the explicitly identified
certified infinite operator in the first-order construction as a dependency.
That full proof and certificate must accompany any fresh submission; a
previous verdict alone is not its mathematical premise.

Fix k=1, a,b the two roots isolated in the first-order construction,
Psi(theta)=theta_x+i theta_y, h_l=j_l+i y_l, and tau_l=h_l(b)/h_l(a).
Write kappa_R=j1'(R), R=a,b. All radial and azimuthal fields below use
the entire spherical geometry, including the poles.

## The claim

Suppose W is an outgoing homogeneous Helmholtz solution for r>a, smooth
up to r=a, and there are real smooth functions rho_a,rho_b on S2 such that

    W(R theta)=Psi(theta)rho_R(theta),  R=a,b.                 (1)

Then for a single real constant c,

    W(r,theta)=c h1(r)/h1(a) Psi(theta),
    rho_a=c,  rho_b=c tau_1.                                 (2)

Conversely every real c gives such a solution. Thus the kernel of the full
real shape/common-outgoing-field linear problem is exactly one dimensional
over the reals. In particular it is not necessary to assume that a possible
competing linearized solution has only the azimuthal modes of the chosen
ansatz. The assertion classifies all smooth outgoing homogeneous additions.

## 1. Signs of the radial transfer coefficients

The root intervals place a in (pi,3*pi/2) and b in (2*pi,5*pi/2).
For g(r)=sin r-r cos r one has g'=r sin r. Thus g is strictly decreasing
from a to 2*pi and strictly increasing from 2*pi to b, with g<0 throughout
(a,b). Therefore w(r)=-r j1(r)=-g(r)/r is positive there, vanishes at the
endpoints, and solves

    -w''+2 w/r^2=w.

For compactly supported smooth z in (a,b), integration by parts gives

    integral [|z'|^2+(2/r^2-1)|z|^2] dr
           = integral w^2 |(z/w)'|^2 dr >=0.                 (3)

The inequality extends to H_0^1(a,b) by density and boundedness of the
potential. Consequently for l>=2 and nonzero z in that space,

    integral [|z'|^2+(l(l+1)/r^2-1)|z|^2] dr
       >= [l(l+1)-2]/b^2 integral |z|^2 dr >0.              (4)

Set D_l(a,r)=j_l(a)y_l(r)-y_l(a)j_l(r). It is zero at r=a and has
positive derivative 1/a^2 there by the spherical Wronskian. If it had
another zero s in (a,b], the nonzero radial function r D_l(a,r) on
(a,s), extended by zero to (s,b), would lie in H_0^1(a,b). Its differential
equation and zero endpoint values would make the left side of (4) zero,
a contradiction. Thus D_l(a,b)>0 for every l>=2. Since

    Im(tau_l)=D_l(a,b)/|h_l(a)|^2,

we have Im(tau_l)>0 for every l>=2. At l=1 both j values vanish,
so tau_1=y1(b)/y1(a) is real and nonzero. No assertion of a generic
simple annular spectrum is used. The one possibly negative l=0
transfer coefficient will be handled by the separate certified block.

## 2. Decompose real phase traces by paired azimuthal orders

The restriction W_a has a convergent smooth spherical harmonic expansion
in an orthonormal complex harmonic basis Y_lm. Its outer-sphere trace is
obtained by multiplying each degree-l coefficient by tau_l. This follows
from the unique outgoing spherical Dirichlet solution. The sequence tau_l
is bounded and decreases geometrically at large l, by the complete Hankel
bounds in the first-order proof.

Expand the real function rho_R in azimuthal Fourier modes. Its mode p is
the conjugate of its mode -p. Multiplication by Psi=sin(theta)exp(i phi)
pairs the azimuthal modes m=1+p and m=1-p. For p=0 retain m=1 alone;
for p>=1 take the entire pair. Projection onto each such pair commutes
with the radial outgoing solution operator, since that operator depends
only on l. Rotational Fourier projection preserves smoothness at poles.

Each projected pair W^(p) still has the form Psi times a real smooth
function on both spheres. Therefore pointwise
conjugate(W_a^(p)) W_b^(p) is real. Parseval on the sphere gives

    0 = Im integral conjugate(W_a^(p)) W_b^(p) dtheta
      = sum_{l,m in this pair} Im(tau_l) |c_lm|^2.           (5)

The series is absolutely convergent; W_a is smooth and tau is bounded.

For p>=2 neither member of the pair has m=0. Thus no l=0 term occurs.
Every l>=2 summand is strictly positive unless its coefficient is zero,
by Section 1. Formula (5) removes them all. For p>=3 this removes the
whole pair. For p=2 a possible l=1,m=-1 term remains, but its paired
m=3 amplitude has already vanished. The real phase relation then forces
the m=-1 amplitude to vanish also. Hence every p>=2 pair is zero.

For p=0 the only possible survivor is l=1,m=1. It has the form c Psi;
(1) forces c real. Its outer transfer is c tau_1 Psi and is compatible
because tau_1 is real.

## 3. The exceptional m=0,2 pair has zero kernel

The p=1 pair is exactly the homogeneous version of the complete m=0/2
system in COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md. In its unnormalized
notation write W_a=X_l P_l+exp(2i phi)Y_l Q_l, with
Q_l=(1-t^2)P_l'' and Y_0=Y_1=0. The smoothness of W_a implies rapid
coefficient decrease in these bases (their norms differ from orthonormal
ones only by powers of l). Thus the parity tail sums S_j=sum_{l>=j}Y_l
are bounded and all required sums converge absolutely.

The inner real phase relation gives X=conjugate(BY). The outer one gives

    [B diag(tau)-diag(conjugate(tau))B]Y=0.

The exact residual subtraction in Section 4 of the cited complete proof
then gives HS=0, where H is its full two-parity operator on ell-infinity.
Sections 5--7 and the actual Arb certificate prove that H has a bounded
inverse, not merely that finitely many modes have nonsingular matrices.
Hence S=0, Y=0, and X=0. This disposes of the exceptional pair.

Combining all Fourier projections yields (2). Conversely (2) is outgoing,
smooth at both spheres, and has the stated real phase traces because
tau_1 is real. This proves the claim.

## 4. Consequence for the actual plane-direction second-order forcing

Let W_* be the constructed first-order field for the interpolation
(1-epsilon)U0+epsilon plane, with real shape speeds f_*,R. Any other
first-order solution for this SAME incident derivative differs by a
homogeneous solution (2). Its corresponding speed differs by the real
constant -c tau_R/kappa_R, where tau_a=1 and tau_b=tau_1.

The additive version W_p=plane+V has only azimuthal modes 0,2 and
f_* has only modes -1,1. The interpolating W_*=W_p-U0 has one additional
m=1, l=1 component. The kernel field also has only m=1,l=1, and its
shape speed is constant on each sphere.

In the quadratic Taylor forcing Q_R=f_R partial_r W(R), cross products
of a kernel field with the additive W_p/f_* have only modes 0,2.
Kernel squared terms, and its cross term with -U0, have only degree
l=1,m=1. Therefore the central m=1 forcing coefficients in ALL degrees
l>=2 are unchanged by the one real kernel parameter.

The other Taylor term is a real multiple of kappa_R Psi and can be
absorbed by the real second-order normal speed; it contributes no
imaginary phase forcing after division by Psi. Thus if the actual
nonresonant central m=1 forcing from the constructed solution fails the
smooth outgoing range criterion, no other first-order solution for this
linear incident path can repair it by a homogeneous addition.

This statement does NOT prove that the actual forcing fails that range
criterion. The observed finite coefficient growth remains exploratory;
the exact infinite asymptotic/noncancellation question is open. It also
does not exclude different nonlinear paths of incident fields or prove
anything resembling original fixed-plane global uniqueness.

```


# Complete accompanying file: COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md

```text
# A genuinely complex spherical base admits the full plane-wave first-order direction

Complete author candidate, including a finite Arb certificate and an analytic
infinite-tail proof. No native verifier was called by this author.
This is a statement about first derivatives, not an exact nonlinear equal-data
family and not a counterexample to single-plane inverse-obstacle uniqueness.

## 1. Exact statement

First set k=1 and d=e_z. Let a and b be the unique roots of
sin r−r cos r in, respectively,

    4493/1000 < a < 4494/1000,
    7725/1000 < b < 7726/1000.                 (1.1)

The root isolation and uniqueness are included in the certificate below.
They are positive simple zeros of j_1. Write

    Ψ(θ)=θ_x+iθ_y,  U_0(x)=j_1(r)Ψ(θ).

This is the entire Herglotz incident field with density
(ω_x+iω_y)/(4πi) on S². Its scattered field for either ball B_a or B_b
is exactly zero, since U_0 vanishes on both complete spheres.
Set κ_R=j_1'(R), R=a,b; these are nonzero real numbers.

**Theorem C.** There exist real analytic, real-valued normal velocities
f_a,f_b on S² such that, for the actual obstacles

    D_ε={rθ:0≤r<a+εf_a(θ)},
    H_ε={rθ:0≤r<b+εf_b(θ)}

and the common incident field

    v_ε=(1−ε)U_0+ε exp(ix_z),                 (1.2)

the two physical scattered far fields have equal derivatives at ε=0.
In particular their difference is o(ε) in the usual smooth far-field
topology. For sufficiently small real ε the obstacles are smooth,
bounded, strictly nested and have connected exteriors.

The velocities are valid at both polar zeros of Ψ, with no division
singularity; in fact f_a=f_b=0 at those poles. All angular degrees in the
incident plane and outgoing correction are included.

For any prescribed k>0 and d∈S², rotation and x↦kx give the same theorem
with radii a/k,b/k and physical velocities f_a/k,f_b/k. The coefficient
of the plane at the target endpoint ε=1 is one. **No continuation to
ε=1, and no exact far-field equality for ε≠0, is proved.**

## 2. The exact first-order physical boundary problem

For real normal speed f_R, the Eulerian derivative of the physical total
field obeys the complete Dirichlet equation

    W(Rθ)=−κ_R f_R(θ)Ψ(θ).                   (2.1)

For the incident path (1.2) it must have the form

    W=exp(ix_z)+V−U_0,

where V is outgoing and homogeneous Helmholtz outside B_a. If a common
V satisfies (2.1) on both spheres, uniqueness of the exterior Dirichlet
problem identifies V with both physical scattered-field derivatives.
Their full far-field derivatives therefore agree.

This characterization is the sound-soft domain derivative: differentiating
U_ε((R+εf_R)θ)=0 gives (2.1). The physical differentiability and outgoing
property follow from the fixed-domain variational proof of Kirsch,
Theorem 2.1, with the linear incident perturbation added. Smooth
Herglotz incident data are obtained by integration of the same formula.
The paper treats real C² deformations in dimension three; the analytic
velocities constructed here satisfy that requirement.
[Primary full text, pp. 83–87](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).

Since U_0=0 on both spheres, we first construct

    W_p=exp(ix_z)+V

with the boundary values in (2.1). Then W=W_p−U_0 has exactly those same
boundary values and the correct incident derivative for (1.2).

## 3. A complete smooth azimuthal ansatz

Put t=θ_z=cos θ and let φ be azimuth away from the poles. Define

    Q_l(t)=(1−t²)P_l''(t), l≥2.

Then Q_l(t)e^(2iφ) is the smooth spherical harmonic of degree l and
azimuthal order two, in an unnormalized convention. We seek

    V(r,θ)=Σ_(l≥0) X_l [h_l(r)/h_l(a)] P_l(t)
           +e^(2iφ) Σ_(l≥2) Y_l [h_l(r)/h_l(a)] Q_l(t),       (3.1)

where h_l=j_l+i y_l is outgoing. Convergence with every derivative will
be proved, not assumed. No other azimuthal sectors are required.

For a function W_p=W_0(t)+e^(2iφ)W_2(t), the identity

    W_0(t)=conjugate(W_2(t))                 (3.2)

at a sphere is sufficient for the real-phase boundary condition. We
will also establish the required polar vanishing, rather than infer
smoothness from (3.2) alone.

Let B be the infinite triangular coefficient matrix in the identity

    Q_l=−l(l−1)P_l
          +2Σ_(0≤j<l, j≡l mod 2)(2j+1)P_j.                (3.3)

Thus

    (BY)_j=−j(j−1)Y_j
              +2(2j+1)Σ_(l>j, l≡j mod 2)Y_l,             (3.4)

with Y_0=Y_1=0. Identity (3.3) follows from the Legendre differential
equation and the telescoping derivative identity
P_l'=Σ_(j<l, l−j odd)(2j+1)P_j. The latter follows by telescoping
P'_(j+1)−P'_(j−1)=(2j+1)P_j; inserting
tP_j=((j+1)P_(j+1)+jP_(j−1))/(2j+1) proves (3.3), including its
top coefficient. Hence this angular multiplication identity is valid
at all degrees, not merely at the tested truncations.

Use

    p_l(R)=(2l+1)i^l j_l(R),
    d_l(R)=conjugate(p_l(R))=(2l+1)(−i)^l j_l(R),
    τ_l=h_l(b)/h_l(a).

The incident plane has coefficients p_l(R). At r=a, (3.2) is achieved
exactly by

    X_l=conjugate((BY)_l)−p_l(a).            (3.5)

The same condition at r=b is then equivalent to the infinite system

    [B diag(τ)−diag(conjugate(τ)) B]Y
          =d(b)−diag(conjugate(τ))d(a).     (3.6)

These are complex equations for Y; the real shape velocities will be
recovered from the resulting full boundary traces.

## 4. Exact reduction to a tridiagonal infinite operator

Set

    δ_j=τ_j−conjugate(τ_j),
    d_j^*=j(j−1)/(2(2j+1)),
    R_j=[d_j(b)−conjugate(τ_j)d_j(a)]/[2(2j+1)].

The symbol d_j^* is a real scalar and is distinct from the incident
coefficient d_j(R).

Introduce tail sums and their inverse relation

    S_j=Σ_(l≥j, l≡j mod 2)Y_l,  j≥2,
    Y_j=S_j−S_(j+2).                         (4.1)

For j≥2 put

    e_j=τ_j−conjugate(τ_(j−2)),
    q_j=(R_(j−2)−R_j)/e_j.                  (4.2)

Every e_j is nonzero, by the finite certificate for j≤129 and the
analytic estimate below for j≥128.

Define H on the sequences indexed by j≥2, with two parity blocks, by

    (HS)_j =
      [1+d_j^*δ_j/e_j+d_(j−2)^*δ_(j−2)/e_j]S_j
      −[d_(j−2)^*δ_(j−2)/e_j]S_(j−2)
      −[(1+d_j^*)δ_j/e_j]S_(j+2).           (4.3)

The term with S_0 or S_1 is absent because d_0^*=d_1^*=0. We solve

    HS=q.                                   (4.4)

Here is an algebraic verification of the reduction. Divide row j of
(3.6) by 2(2j+1), and denote its residual by

    L_j=Σ_(l>j, l≡j mod 2)(τ_l−conjugate(τ_j))Y_l
             −d_j^*δ_jY_j−R_j.

Substituting (4.1) directly gives

    L_(j−2)−L_j=e_j(HS)_j−(R_(j−2)−R_j).   (4.5)

Thus (4.4), together with L_j→0, implies every row of (3.6), including
rows zero and one. The decay proving this limit is supplied below.
No low-degree boundary equations are discarded.

## 5. Uniform all-order Hankel estimates

For real z>0 let D_l=(2l−1)!! and E_l=(2l+1)!!. We use

    D_l z^(−l−1) ≤ |h_l(z)|
          ≤ D_l z^(−l−1) exp(z²/(l+1)).     (5.1)

For completeness, the exact positive-coefficient identity is

    |h_l(z)|²=Σ_(m=0)^l
      [(2m)!(l+m)!/(2^(2m)(m!)²(l−m)!)] z^(−2m−2).         (5.2)

It is the elementary spherical-function identity in NIST DLMF
10.49.17–18. The m=l summand is D_l²z^(−2l−2).
After dividing by that leading summand and writing p=l−m, successive
positive terms have ratio

    2(l−p+1)z² /
      [p(2l−2p+1)(2l−p+1)] ≤ 2z²/[p(l+1)].

Their sum lies between 1 and exp(2z²/(l+1)), proving (5.1).
[Exact primary identity](https://dlmf.nist.gov/10.49.E18).

We also use

    |j_l(z)|≤z^l/E_l  for real z>0.          (5.3)

Indeed the integral

    j_l(z)=z^l/(2^(l+1)l!) ∫_(-1)^1 exp(izs)(1−s²)^l ds

is obtained by expanding the exponential and evaluating the elementary
beta integrals. The absolute value of the exponential is one, and the
integral of the weight gives (5.3). This argument also establishes that
the bound holds at every order.

Put q=a/b, so 0<q<3/5, and

    H_l^*=8^(2l+1)/(D_l E_l).                (5.4)

This H_l^* is a scalar bound, not the operator H. Since 4<a<5 and
7<b<8, (5.1) gives, for j≥128,

    |τ_j|/|τ_(j−2)|
      ≤q² exp(64/(j+1)+25/(j−1)) <3/4.

The last inequality follows at j=128 and improves thereafter; the
certificate verifies its strict numerical constant with Arb. Also
exp(−25/127)>4/5. It follows that

    |e_j|≥|τ_(j−2)|−|τ_j| > q^(j−1)/5.      (5.5)

For l≥126, using h=j+iy and real j,y,

    |δ_l|=2|Im(h_l(b)/h_l(a))|
      ≤2[ |j_l(b)|/|h_l(a)|
                + |j_l(a)||h_l(b)|/|h_l(a)|² ]
      ≤2q^(l+1)H_l^* [1+q^(2l+1)exp(64/(l+1))]
      ≤8q^(l+1)H_l^*.                       (5.6)

The last constant is deliberately loose; exp(64/127)<2.
Combining (5.5)–(5.6), for j≥128,

    |δ_j/e_j| <15H_j^*,
    |δ_(j−2)/e_j| <40H_(j−2)^*.             (5.7)

Since 0≤d_j^*≤j/4, the sum of the absolute values in row j of H−I
is at most

    15(1+j/2)H_j^*+20(j−2)H_(j−2)^*
      ≤30j H_(j−2)^*.                       (5.8)

Finally

    H_(l+1)^*/H_l^*=64/[(2l+1)(2l+3)].       (5.9)

Thus jH_(j−2)^* decreases for j≥130. These are bounds for the entire
infinite tail, with no truncated-spectrum inference.

## 6. Finite certified blocks and the infinite inverse

Let F consist of the even indices 2,4,...,128 and odd indices
3,5,...,129. Let H_F be the two corresponding 64 by 64 principal
blocks of (4.3). Define H_0 to act as H_F on F and as the identity
on all remaining indices.

The accompanying program certify_complex_dipole.py uses 768-bit
Arb/Acb ball arithmetic. It does the following finite checks:

1. It brackets the unique a,b in (1.1), proving opposite endpoint signs
   and a fixed nonzero derivative sign for sin r−r cos r. It refines
   each bracket by 320 exact rational bisections. The resulting root
   intervals have width below 10^−99.
2. On those entire intervals it computes h_l by its exact two-term
   initial formulas and the three-term recurrence. It verifies e_j≠0
   for j=2,...,129.
3. It constructs both matrices H_F and obtains verified ball enclosures
   for their inverses. Every row sum of absolute inverse entries is
   strictly below 1000. Thus ||H_0^−1||_(∞→∞)<1000.
4. It verifies the elementary exponential constants used above and the
   exact rational inequality

       30·130·H_128^* < 10^−200.             (6.1)

The actual run completed with status PASS. Its root intervals, all
128 inverse row-sum enclosures and the stated bounds are saved in
complex_dipole_certificate.json. This certified finite computation,
together with Sections 5–7, is a premise of this computer-assisted
proof. The exploratory NumPy calculations are not premises.

By (5.8), all tail rows j≥130 of H−H_0 have row sum at most the
left side of (6.1). The only additional entries are the omitted
finite-to-tail upper entries in rows 128 and 129. By (5.7) their
magnitudes are at most 15(1+j/4)H_j^*, also below (6.1).
Therefore

    ||H−H_0||_(∞→∞)<10^−200,
    ||H_0^−1(H−H_0)||<10^−197<1/2.          (6.2)

The ordinary convergent Neumann series on ℓ∞ proves that the full
infinite H is invertible, with ||H^−1||<2000.
The certificate proves a finite inverse; (6.2) is the explicit bridge
from it to the infinite problem.

## 7. The solution and all angular derivatives converge

The forcing q in (4.2) is bounded and decreases faster than every
geometric sequence. To see this, cancel the factor 2j+1 to write

    R_j=(−i)^j[j_j(b)−conjugate(τ_j)j_j(a)]/2.

Bounds (5.1), (5.3), q=a/b>1/2 and (5.5) show for large j, with an
absolute constant C independent of j,

    |q_j| ≤ C 16^j/(2j−3)!!.                (7.1)

The finitely many remaining q_j are finite because e_j≠0.
The ratio of successive factorial factors proves the stated
supergeometric decrease.

Let S=H^−1q∈ℓ∞. From each tail row of HS=q,

    |S_j|≤|q_j|+30jH_(j−2)^* ||S||∞.        (7.2)

Both terms on the right decrease faster than every geometric sequence.
Thus S, and consequently Y_j=S_j−S_(j+2), have that same property.
Their parity sums telescope absolutely to S_j. Formula (3.4) also
defines supergeometrically decreasing BY, because multiplying by a
polynomial in j and summing a rapidly decreasing tail preserve this
property. The incident coefficients p_l(a) have the same decay by
(5.3); hence X from (3.5) does too.

The Legendre polynomials and each fixed derivative grow at most
geometrically with l on every compact subset of the complex t-plane,
as follows directly from their finite coefficient formula. Thus

    K_a(t)=Σ_(l≥2)Y_l P_l''(t),
    K_b(t)=Σ_(l≥2)τ_lY_l P_l''(t)            (7.3)

are entire functions of t. Here |τ_l| is at most geometrically
decreasing for large l by (5.1), so the second series has the same
property.

For r in any compact subset of [a,∞), the ratios h_l(r)/h_l(a) and
each fixed radial derivative are bounded by a geometric factor
times a fixed power of l. Formula (5.1) gives the ratio bound;
the derivative identity h_l'=h_(l−1)−(l+1)h_l/r and induction give
the derivatives. Hence (3.1) converges with all spatial derivatives
up to r=a and solves Helmholtz term by term.

It is outgoing: equivalently, take its smooth inner-sphere Dirichlet
data and the unique outgoing spherical Poisson solution. Its modal
coefficients are exactly X_l/h_l(a) and Y_l/h_l(a), which proves
equality with (3.1), outgoing radiation and a smooth full far field.
No attempt is made to pass an infinite sum through a nonuniform
large-radius asymptotic without this exterior uniqueness argument.

Finally each original residual L_j tends to zero by the established
decay, while (4.5) makes it constant along each parity. Thus L_j=0
for every j≥0, and all of (3.6) holds.

## 8. Real analytic velocities, including the poles

At the sphere R_i, put T_l=1 for i=a and T_l=τ_l for i=b. The
m=2 angular part is

    W_2(t)=(1−t²)K_i(t),  K_i=Σ T_lY_lP_l''.

The exact infinite system gives W_0=conjugate(W_2). Therefore the
whole trace, now written without singular azimuthal coordinates, is

    W_p(R_iθ)
      =(θ_x²+θ_y²)conjugate(K_i(θ_z))
            +(θ_x+iθ_y)² K_i(θ_z)
      =2Ψ(θ) Re(Ψ(θ)K_i(θ_z)).              (8.1)

Define on the entire sphere

    f_i(θ)=−2 Re(Ψ(θ)K_i(θ_z))/κ_i.          (8.2)

These functions are real-valued and real analytic. At either pole,
θ_x=θ_y=0, so f_i=0. Equation (8.1), not only a phase equation
away from the poles, proves exactly

    W_p(R_iθ)=−κ_iΨ(θ)f_i(θ)

at every boundary point, with every required smooth extension.
The m=0 trace vanishes to order at least two at the poles because it
contains θ_x²+θ_y². Thus no pole compatibility has been suppressed
by dividing by the vanishing base normal derivative.

## 9. Return to the physical shape derivative

The real analytic f_a,f_b define legitimate real radial shape paths
for sufficiently small |ε|. Their suprema are finite, so positivity
and the fixed gap b−a guarantee smooth strictly nested star-shaped
obstacles and connected exteriors.

For the interpolation (1.2), take

    W=exp(ix_z)+V−j_1(r)Ψ.

The last term vanishes on both base spheres. By (8.1)–(8.2), W
satisfies the complete shape boundary condition (2.1) for both.
Its incident part is exactly the derivative of (1.2), and V is a
single genuine outgoing Helmholtz field. The derivative
characterization in Section 2 and exterior uniqueness prove Theorem C.

For use in higher-order calculations, the exact normalization is:

    X_l=conjugate((BY)_l)−(2l+1)i^l j_l(a),
    V as in (3.1),
    W=exp(ix_z)+V−U_0,
    f_i as in (8.2).

For the additive path U_0+εexp(ix_z), the first derivative is instead
W_p. Its radial derivative differs by κ_iΨ from that of W at each
sphere. These two incidence paths must not be silently identified
in a second-order expansion.

## 10. What the construction does and does not establish

The complete complex phase Ψ enables a real smooth boundary response
that is absent at constant-phase real-angular bases. The radial
full-spectrum no-go result does not extend to all Herglotz bases.

This construction is an **exact first-order solvability result** for
the prescribed plane-minus-base incidence derivative. It includes a
certified infinite angular solution and the full polar boundary
conditions. It is stronger than feasibility of finitely many modes
or of phase constraints alone.

It does not construct any nonzero-ε pair with exactly equal full
far fields. At second and later orders the common field must satisfy
new constraints, and a differentiable or convergent nonlinear
continuation to the single-plane endpoint has not been proved.
The unrestricted original inverse-obstacle Goal remains unresolved.

## 11. Reproduction and source boundary

The finite certificate uses the already installed interpreter
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe
with python-flint Arb/Acb. Run certify_complex_dipole.py and compare
its full JSON output artifact and recorded checksums. No NumPy
value, approximate root or floating residual is imported into the
certificate or analytic tail argument.

The positive Hankel-square identity was checked directly in NIST
DLMF 10.49.17–18. The recurrence and initial spherical functions
agree with DLMF 10.49 and 10.51. Kirsch's Theorem 2.1 and its
fixed-domain proof were read from the primary paper linked in
Section 2. Only these stated tools are borrowed; the infinite
coupled system, tail inverse and polar reconstruction are derived
above.

The exploratory program complex_dipole_probe.py and its original
floating output remain separate historical research evidence.
Their truncated residuals and stable coefficients are not an
existence proof. No package was installed and no native verification
or publication was performed by this author.

```


# Complete accompanying file: certify_complex_dipole.py

```python
"""Rigorous finite-block certificate used with the written analytic tail proof.

Arb/Acb ball arithmetic only. Does not assert a nonlinear equal-data family.
The earlier numpy probe remains separate and is not a premise.
"""
from pathlib import Path
from math import prod
import json
import argparse
from flint import arb, acb, acb_mat, fmpq, ctx

ctx.prec = 768
out = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=out/"complex_dipole_certificate.json",
                    help="Fresh JSON destination; use a new path when replaying a frozen packet.")
args = parser.parse_args()

def g(q):
    x = arb(q)
    return x.sin() - x*x.cos()

def sign(x):
    if x > 0:
        return 1
    if x < 0:
        return -1
    raise ArithmeticError("Unresolved sign")

def interval(left,right):
    return arb(arb((left+right)/2),arb((right-left)/2))

def isolate(left,right,expected_derivative_sign):
    left,right=fmpq(left),fmpq(right)
    original=[str(left),str(right)]
    box=interval(left,right)
    assert sign(box*box.sin()) == expected_derivative_sign
    sl,sr=sign(g(left)),sign(g(right))
    assert sl*sr == -1
    for _ in range(320):
        mid=(left+right)/2
        sm=sign(g(mid))
        if sm==sl:
            left=mid
        else:
            right=mid
    assert sign(g(left))*sign(g(right)) == -1
    return interval(left,right), {
        "initial_rational_bracket":original,
        "left":str(left),"right":str(right),
        "derivative_sign_on_initial_interval":expected_derivative_sign,
        "signs_at_final_endpoints":[sign(g(left)),sign(g(right))],
    }

a,abracket=isolate("4493/1000","4494/1000",-1)
b,bbracket=isolate("7725/1000","7726/1000",1)
assert 4 < a and a < 5 and 7 < b and b < 8
assert a/b < arb(3)/5

def hankels(z,n):
    s,c=z.sin(),z.cos()
    h=[acb(s/z,-c/z),acb(s/z**2-c/z,-c/z**2-s/z)]
    for l in range(1,n):
        h.append((2*l+1)*h[-1]/z-h[-2])
    return h

ha,hb=hankels(a,131),hankels(b,131)
tau=[hb[j]/ha[j] for j in range(132)]
delta=[v-v.conjugate() for v in tau]
d=[fmpq(j*(j-1),2*(2*j+1)) for j in range(132)]
blocks=[]
for start,last in ((2,128),(3,129)):
    indices=list(range(start,last+1,2))
    size=len(indices)
    mat=acb_mat(size,size)
    for row,j in enumerate(indices):
        scale=tau[j]-tau[j-2].conjugate()
        assert not scale.contains(0)
        mat[row,row]=(scale+arb(d[j])*delta[j]+arb(d[j-2])*delta[j-2])/scale
        if row:
            mat[row,row-1]=-arb(d[j-2])*delta[j-2]/scale
        if row+1<size:
            mat[row,row+1]=-(1+arb(d[j]))*delta[j]/scale
    inv=mat.inv()
    row_bounds=[]
    for row in range(size):
        bound=sum((abs(inv[row,col]) for col in range(size)),arb(0))
        assert bound < 1000
        row_bounds.append(str(bound))
    # A simple finite certificate suffices; no tiny floating determinant is used.
    blocks.append({
        "first_index":start,"last_index":last,"dimension":size,
        "inverse_exists_for_entire_root_boxes":True,
        "inverse_infinity_norm_strict_upper_bound":1000,
        "inverse_row_sum_enclosures":row_bounds,
    })

# Written estimates apply to every j>=128, not merely tested values:
# |tau_j|/|tau_(j-2)| <= (3/5)^2 exp(64/129+25/127) < 3/4,
# and exp(-25/127)>4/5. Hence |e_j| >= q^(j-1)/5.
assert (arb(3)/5)**2*(arb(64)/129+arb(25)/127).exp() < arb(3)/4
assert (-arb(25)/127).exp() > arb(4)/5
assert (arb(64)/127).exp() < 2

def H(j):
    odd1=prod(range(1,2*j,2))
    odd2=odd1*(2*j+1)
    return fmpq(8**(2*j+1),odd1*odd2)

# All tail rows and both finite-to-tail entries are bounded by this number.
tail_bound=30*130*H(128)
assert tail_bound < fmpq(1,10**200)
assert 1000*tail_bound < fmpq(1,2)
# H_(j+1)/H_j = 64/((2j+1)(2j+3)); j H_(j-2) decreases thereafter.
assert fmpq(64,255*257) < fmpq(1,1000)

result={
    "status":"PASS",
    "arithmetic":"python-flint Arb/Acb directed ball arithmetic",
    "precision_bits":ctx.prec,
    "root_a":abracket,"root_b":bbracket,
    "a_ball":str(a),"b_ball":str(b),
    "blocks":blocks,
    "analytic_tail_row_bound":"30*130*H_128 < 10^-200",
    "block_diagonal_inverse_norm_upper_bound":1000,
    "neumann_product_bound":"1000*10^-200 < 1/2",
    "scope":"Finite inverse and root enclosures, to be combined with the complete all-tail argument.",
    "nonlinear_equal_data_family":"NOT_ESTABLISHED",
}
args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps({k:v for k,v in result.items() if k not in ("blocks","root_a","root_b")},indent=2))

```


# Complete accompanying file: complex_dipole_certificate.json

```text
{
  "status": "PASS",
  "arithmetic": "python-flint Arb/Acb directed ball arithmetic",
  "precision_bits": 768,
  "root_a": {
    "initial_rational_bracket": [
      "4493/1000",
      "2247/500"
    ],
    "left": "9597864349178165361558206902802229576982524922792388154257663505608499994921334270248707133918121517/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "right": "4798932174589082680779103451401114788491262461396194077128831752804249997460667135124353566959060759/1067993517960455041197510853084776057301352261178326384973520803911109862890320275011481043468288000",
    "derivative_sign_on_initial_interval": -1,
    "signs_at_final_endpoints": [
      1,
      -1
    ]
  },
  "root_b": {
    "initial_rational_bracket": [
      "309/40",
      "3863/500"
    ],
    "left": "1650103777292313891102388014664129035198479880827083477893152501664470439144015243468027380660569467/213598703592091008239502170616955211460270452235665276994704160782221972578064055002296208693657600",
    "right": "16501037772923138911023880146641290351984798808270834778931525016644704391440152434680273806605694671/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "derivative_sign_on_initial_interval": 1,
    "signs_at_final_endpoints": [
      -1,
      1
    ]
  },
  "a_ball": "[4.493409457909064175307880927280322082215583872290040802895823961926950314597104098729057809455879691 +/- 5.53e-100]",
  "b_ball": "[7.725251836937707164195068933062986626378159304610791186649328216729645001682688816184504845740695787 +/- 3.24e-100]",
  "blocks": [
    {
      "first_index": 2,
      "last_index": 128,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[7.8679979281726199453711549009360463201290453849766100823102583754912649285590209474994607733509 +/- 7.47e-95]",
        "[2.9244109908460450389833985301297168789636482654401841284557790487153869886207712172622606689948 +/- 4.81e-95]",
        "[2.02645315004018846098736167226383724342344503301624412159940423256465350440744490604511306464527 +/- 8.99e-96]",
        "[1.67641957021934224212728929886835836041051658459325847912137836793333232886461414949947384094831 +/- 5.08e-96]",
        "[1.65174758668075417582211697274530459565513427077976169878383713032521043648238803527256619109163 +/- 6.86e-96]",
        "[1.18090211548282118543271367973302932190301440786093283107670307009407284623378474244069526337751 +/- 3.89e-96]",
        "[1.00429373177575749180306527345308961070069374110609567098448264680728848965989546347235602273155 +/- 1.24e-96]",
        "[1.00004458885270395912900688609063177530817389050328193083997978852809505944593201212743925461764 +/- 2.73e-96]",
        "[1.00000026785418873402889060401031946842476993417546549008749054987488465430317095224199084970043 +/- 3.69e-96]",
        "[1.00000000090670952603462120172237609081968650170667854111843127536331294515173677777735521453543 +/- 6.80e-96]",
        "[1.00000000000186906602865790212506476896798063110910746545851228671747220696417080999645297458126 +/- 8.38e-96]",
        "[1.00000000000000249050214896098620572159918193377946746631428648161288974555190790157584749309517 +/- 7.69e-96]",
        "[1.00000000000000000224621105577968406354669274312598935226703809819183670873218063245514358417495 +/- 8.11e-96]",
        "[1.0000000000000000000014226127111227997320348570826829307250523077704031221176728760947742379387 +/- 5.10e-95]",
        "[1.0000000000000000000000006520627144239740447879739695457171480145371017730249425355939343391995 +/- 4.62e-95]",
        "[1.0000000000000000000000000002218264063461281342449293910151418243556522169128396551032894838139 +/- 4.50e-95]",
        "[1.0000000000000000000000000000000572232999225559456478627985579128043020396330286621245132201659 +/- 1.89e-95]",
        "[1.0000000000000000000000000000000000114023600054529109719638619723449283384211834063380126199024 +/- 1.41e-95]",
        "[1.0000000000000000000000000000000000000017834996052327885113900803200674947914589205812621222596 +/- 6.38e-95]",
        "[1.0000000000000000000000000000000000000000002221063107496294939890611161691212304229003006817125 +/- 1.77e-95]",
        "[1.0000000000000000000000000000000000000000000000223005965112877421004664409305402180201460079196 +/- 3.29e-95]",
        "[1.0000000000000000000000000000000000000000000000000018256446374549715275484658354490322595780998 +/- 3.94e-95]",
        "[1.0000000000000000000000000000000000000000000000000000001230962410977706499651963288157951368989 +/- 5.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000068986919060023390374192083120182862 +/- 3.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000003240299663367052248098242882477 +/- 2.59e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000128525547456180301284580553 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000004335059497420438507132 +/- 3.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000125134396847903743 +/- 6.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000003109541811574 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000066884769 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001252 +/- 6.58e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.15e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.19e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.38e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.57e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.76e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.34e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.92e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.12e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.31e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.51e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.71e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.71e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.91e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.02e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.76e-95]"
      ]
    },
    {
      "first_index": 3,
      "last_index": 129,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[3.9958706755890231540356342640874647984121150483603866534214529613288546012645478960735624774095 +/- 2.74e-95]",
        "[2.40466020754363882704834613012573841284501057078416504675566370501176038994866009940905521029537 +/- 5.83e-96]",
        "[1.83654568272244449096480252253452206920735913513686656724629972676945465643300342852843519397367 +/- 2.89e-96]",
        "[1.65688108980569522523919026741259126359803351582658878592796259759784479357512467687658280163342 +/- 5.86e-96]",
        "[1.49881269008950223926415578067648109933735658635351142830176719286739735068091101137325426030803 +/- 6.53e-96]",
        "[1.03510700905169104755305404187091931843129924671909271422449332927335956789352530189455589485790 +/- 2.43e-96]",
        "[1.00045947679197694783258851755386633648141650850710282275882333732284919588608033659089311180047 +/- 2.07e-96]",
        "[1.00000373206664321581140059495042898784433274765958101202049483540617967699746357467455423763623 +/- 5.18e-96]",
        "[1.00000001665469923512608698545219824971799358784957032144029755173006978748199294402348782322559 +/- 3.76e-96]",
        "[1.00000000004361989683208763809536487467018164156786804174643673343729276098183920749653853842469 +/- 7.85e-96]",
        "[1.00000000000007182590409362596297017704348474074063893775379712534048701325531218735030457926020 +/- 8.81e-96]",
        "[1.00000000000000007833928192123619960492381711319419918247671788111391800595621559866006902281699 +/- 5.77e-96]",
        "[1.00000000000000000005896358190275649657650236050579927452662048914943384655539799234565263621068 +/- 6.95e-96]",
        "[1.0000000000000000000000316602351823172331790534291331678831000367743033424652488090717869660168 +/- 4.05e-95]",
        "[1.0000000000000000000000000124658025977355632340727806898258180252671817861609185952312153367947 +/- 4.74e-95]",
        "[1.0000000000000000000000000000036837074531943027048127938098407861478453951615058346877783005854 +/- 2.82e-95]",
        "[1.0000000000000000000000000000000008333783583901599467428875218789601462454499800639735087711274 +/- 1.59e-95]",
        "[1.0000000000000000000000000000000000001468501649784754048723305100012167836743799885386339044763 +/- 3.11e-95]",
        "[1.0000000000000000000000000000000000000000204613742181591286827511765464121230829928797180791321 +/- 2.05e-95]",
        "[1.0000000000000000000000000000000000000000000022846146936605024784871691218535338087369330037042 +/- 2.50e-95]",
        "[1.0000000000000000000000000000000000000000000000002068538897427440384166161072960609374919755046 +/- 3.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000153499699800033385949978837097722837802102 +/- 2.99e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000009425644049587869526230537474540036508 +/- 4.36e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000483116051003580755652667030512532 +/- 7.08e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000020833854061944804077056657719 +/- 6.48e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000761400901538000708752135 +/- 2.74e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000023739636469482083179 +/- 3.22e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000635355514837481 +/- 5.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000014679335957 +/- 4.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000294326 +/- 7.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005 +/- 4.89e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.47e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.86e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.05e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.24e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.43e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.63e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.82e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.02e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.21e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.41e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.81e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.01e-94]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.03e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.85e-95]"
      ]
    }
  ],
  "analytic_tail_row_bound": "30*130*H_128 < 10^-200",
  "block_diagonal_inverse_norm_upper_bound": 1000,
  "neumann_product_bound": "1000*10^-200 < 1/2",
  "scope": "Finite inverse and root enclosures, to be combined with the complete all-tail argument.",
  "nonlinear_equal_data_family": "NOT_ESTABLISHED"
}

```


# Complete accompanying file: FAR_FIELD_TOPOLOGY_ADDENDUM.md

```text
# Smooth far-field topology from the physical shape derivative

Separate clarification appended before the first fresh submission.
The two frozen author manuscripts and their hashes remain unchanged.
This supplies the explicit topology bridge used by Theorem C's o(ε)
conclusion. It is not a repair following a native rejection.

Let Γ be either smooth base sphere and let its real C² deformation be
extended to an ambient C² vector field A that vanishes outside a fixed
ball. Choose a fixed sphere Σ enclosing that support and both all
sufficiently small perturbed obstacles. Choose the truncation sphere
in the fixed-domain variational proof still farther out, so a whole
collar of Σ is fixed by the deformation.

For the fixed base incident field, Kirsch's proof gives convergence
of the pulled-back total-field difference quotient in H¹ on the
fixed truncated exterior region. On the collar of Σ the pullback
is the identity, so the ordinary total-field quotient converges
in H¹ there to the Eulerian derivative. The extension is zero there,
so the material and Eulerian derivatives coincide there as well.
For the linear incident path v_ε=v_0+εw in this packet, linearity
adds the fixed-domain scattering response to w. The same
fixed-domain invertibility argument gives continuity of that response
under the shape perturbation. Thus the scattered-field remainder

    E_ε = (u_ε^s−u_0^s)/ε − V

converges to zero in H¹ on this fixed collar, where V is the
outgoing scattered-field derivative. These statements also follow
directly by letting the right-hand side of Kirsch's fixed-domain
variational equation vary linearly with the incident field. No
normal derivative of a moving-boundary remainder is inferred
from H¹ convergence on a moving boundary.

Trace continuity on the fixed smooth sphere gives

    φ_ε := E_ε|_Σ → 0 in H^(1/2)(Σ).

For every nonzero small ε, E_ε is a genuine outgoing Helmholtz
solution exterior to Σ. The outgoing exterior Dirichlet-to-Neumann
operator T_Σ at the fixed positive wavenumber is bounded

    T_Σ : H^(1/2)(Σ) → H^(−1/2)(Σ).

Consequently its Neumann trace is T_Σφ_ε and also tends to zero.
There is no interior-eigenvalue exception: this is the unique
outgoing exterior Dirichlet problem. On a sphere its boundedness
can alternatively be read from the exact Hankel multipliers.

In the normalization E(x)=e^(ik|x|)E∞(x/|x|)/|x|+O(|x|^−2),
the fixed-sphere Green formula reads

    E_ε∞(xhat) = (1/(4π)) ∫_Σ
       [φ_ε(y) ∂_(ν_y)e^(−ik xhat·y)
               − (T_Σφ_ε)(y)e^(−ik xhat·y)] dS_y.       (1)

The second term is interpreted by Sobolev duality. The first can
likewise be interpreted by duality or ordinary integration.
For every nonnegative integer m, all observation-direction
derivatives of the two kernels through order m are smooth in y,
with their relevant Sobolev norms bounded uniformly for
xhat∈S². Differentiating (1), using finitely many sphere charts,
and applying the dual norm bounds therefore gives

    ||E_ε∞||_(C^m(S²))
       ≤ C_(m,Σ,k) (||φ_ε||_(H^(1/2))
                         +||T_Σφ_ε||_(H^(−1/2)))
       ≤ C'_(m,Σ,k)||φ_ε||_(H^(1/2)) → 0.              (2)

Thus the physical far-field difference quotient converges to
V∞ in every C^m norm. The constants may depend on m; uniformity
over all m at once is neither asserted nor needed for the usual
C∞ topology.

Apply this argument separately to the two real shape paths in
Theorem C. Their outgoing derivatives are the same field V.
Their base scattered fields are both zero. Subtracting the two
relations (2) proves

    ||u_(D_ε)∞ − u_(H_ε)∞||_(C^m(S²)) = o(|ε|)
        for every fixed m≥0.

This is exactly the stated smooth-topology first-order equality.
It gives no equality at nonzero ε and no nonlinear continuation.

The primary proof used here is Kirsch (1993), Theorem 2.1,
printed pp. 83–87: fixed-domain H¹ convergence appears at the
end of p. 86 and start of p. 87, with the material/Eulerian
identification and far-field representation at pp. 85–87.
[Direct primary PDF](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).
The C^m estimate (2) is the explicit deduction from that proof
and the smooth fixed-sphere far-field kernel, rather than a
verbatim claim about the topology in Kirsch's theorem statement.

```


# Complete accompanying file: SOURCE_AUDIT.md

```text
# Primary source scope

Checked during continuation006 on 2026-09-08 UTC.
Only URLs, exact locators and our own source-scope notes are stored here;
no downloaded publisher PDF or full extracted paper is included.

## Kirsch: the physical shape derivative

Andreas Kirsch, The domain derivative and two applications in inverse
scattering theory, Inverse Problems 9 (1993), 81–96.
[Primary paper PDF](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).

Theorem 2.1 is on printed page 83; its fixed-domain variational proof
continues through pages 83–87. Section 2 was read from the full primary
PDF, including the three-dimensional setting and the complete Dirichlet
shape term. The applied result is differentiability under real C²
boundary perturbations: the derivative is outgoing and its boundary
trace is the negative normal speed times the base normal derivative.
The paper's far-field conclusion is also used.

The incident-field variation and the Herglotz base in this packet are
handled by linearity and integration of that fixed-incident formula.
This extension is explained in both manuscripts; it is not presented
as a separately quoted theorem from Kirsch. It supplies no nonlinear
implicit-function theorem for equal-data obstacle pairs.

The first primary PDF retrieval succeeded. Two later confirmation opens
returned a web-tool Internal Error; those failures do not add source
evidence, and no claim is made that they independently reread the PDF.

## NIST DLMF: exact spherical identities

[Section 10.49](https://dlmf.nist.gov/10.49), specifically equations
10.49.3 and 10.49.5, gives the j_0,j_1,y_0,y_1 initial formulas.
Equation 10.49.6 fixes the outgoing h_l convention.

[Equations 10.49.17–18](https://dlmf.nist.gov/10.49.E18) give the exact
finite positive-coefficient expansion for j_l(z)²+y_l(z)².
For positive real z this equals |h_l(z)|². The formulas, including
their factorial coefficients and summation limits, were read directly.
The manuscript derives its uniform upper and lower Hankel bounds from
these exact identities; the exponential inequalities are our estimates.

[Equations 10.51.1–2](https://dlmf.nist.gov/10.51) supply the three-term
recurrence and the derivative recurrence, for the spherical j,y,h
families. These were directly checked again before freezing.
The certificate uses their exact initial values and recurrence in
interval arithmetic.

The general large-radius convention is also consistent with
[Section 10.52](https://dlmf.nist.gov/10.52). The proof obtains outgoing
convergence through the spherical exterior Dirichlet solution, not by
an unproved interchange of an infinite angular sum and a pointwise
large-radius asymptotic.

No source asserts the new infinite coupled inverse, the polar
reconstruction, or a nonlinear plane-wave continuation. Those claims
have exactly the proofs and limits written in this packet.

```


# Complete accompanying file: SOURCE_ACCESS_SUPPLEMENT.md

```text
# Successful direct access to the Kirsch primary source

Supplement recorded on 2026-09-08 UTC. The frozen manuscripts,
SOURCE_AUDIT.md and their original checksums are preserved.

The previously cited ETH URL redirects to:
[Kirsch's complete primary paper](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).
Opening that final URL directly also succeeds with the web tool.

An actual urllib.request retrieval, using the existing bundled Python,
returned HTTP 200 and a 596291-byte PDF with 17 pages. Its SHA256 is

    626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34

The completed UTF-8 extraction at 2026-09-08T18:43:22.953073+00:00
has process exit code zero. All printed pages 82–88 were then read
from that extraction; page hashes and exact zero-based PDF indices
are in SOURCE_ACCESS_UTF8_20260908.json. The PDF and extracted
full text were kept in memory and were not saved to the public
research directory. No local full-PDF copy is asserted.

The original access attempt had already retrieved and hashed the
same PDF successfully, but printing its later page text under
Windows GBK raised UnicodeEncodeError and the process exited one.
Its access metadata remains in SOURCE_ACCESS_20260908.json.
The separate UTF-8 run preserves this distinction; it does not
rewrite the earlier metadata as a successful complete printout.
The final check_kirsch_access.py accepts a fresh output filename
and must be run with Python -X utf8 on this host.

Printed page 83, PDF index 3, was additionally rendered directly
from the in-memory PDF with the already installed pypdfium2
library and visually inspected. Formula (2.5) explicitly has the
homogeneous exterior Helmholtz equation, boundary trace
u′=−(A·ν)∂νu_0, and outgoing radiation condition. The statement
assumes a C² boundary and a real C² deformation field. The proof
explicitly treats dimension three. No screenshot file or full
publisher page has been added to this public packet.

A first attempt at this memory rendering found that fitz was
not installed and exited one. No installation was attempted;
the existing pypdfium2 renderer succeeded. This rendering
failure has no bearing on the source formula or certificate.

Printed pp. 84–87 give the fixed-sphere exterior DtN variational
formulation, compact perturbation and invertibility, the
identity deformation outside its support, H¹ convergence of
the material difference quotient, and the Eulerian correction.
Printed p. 87 establishes the complete Dirichlet trace and
outgoing field. Printed p. 88 adds convergence on compact
exterior sets. FAR_FIELD_TOPOLOGY_ADDENDUM.md supplies the
explicit smooth far-field norm deduction needed here.

The fixed-incident theorem is used through its actual linear
variational proof for the smooth Herglotz base and the linear
incident perturbation. It does not state or prove a nonlinear
equal-data continuation. No extra assumptions from Kirsch's
later inverse-map discussion or Lemma 2.2 are used.

```


# Complete accompanying file: HIGHER_ORDER_ASYMPTOTIC_NOTE.md

```text
# Separate higher-order research note: exact first-order tail and quadratic load

Author derivation after the first-order packet was frozen.
No second-order numerical calculation or obstruction theorem is claimed.
This note does not change either first-order proof.

Use precisely the notation of COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md,
except write ξ=a/b for the radius ratio and β=b/ξ=b²/a.
The infinite first-order coefficients already constructed there satisfy
the asymptotic formula

    Y_j = C (−i)^j β^j/(2j−3)!! [1+O(1/j)],
    C = ξ/[2b²(1−ξ²)] > 0,                              (1)

as j tends to infinity through either parity. In particular this is
a nonzero asymptotic for the actual infinite solution, not a statement
about a finite truncation.

To verify it, for each fixed positive z the exact integral/power series
and positive Hankel-square bounds in the frozen proof give

    j_j(z)=z^j/(2j+1)!! [1+O(1/j)],
    h_j(z)=−i(2j−1)!! z^(−j−1) [1+O(1/j)].

The sign of y_j used here can be justified without a branch assumption:
on 0<z≤b the bound for j_j is eventually smaller than the leading
lower bound for |h_j|, so y_j cannot vanish there; its small-z sign
is negative. The estimates are uniform on the fixed interval [a,b].
Consequently

    e_j = ξ^(j−1)(ξ²−1)[1+O(1/j)],
    R_(j−2) = (−i)^(j−2)b^(j−2)/
                  [2(2j−3)!!] [1+O(1/j)],
    R_j/R_(j−2)=O(1/j²).

The correction involving τ_j j_j(a) in R_j is smaller than its
j_j(b) term by O(ξ^(2j+1)). Hence q_j has the quotient asymptotic
R_(j−2)/e_j. The frozen tail-row estimate gives

    |S_j−q_j| ≤ 30j H_(j−2)^* ||S||∞.

Dividing this estimate by the above nonzero asymptotic for |q_j|
leaves at most a fixed exponential times a polynomial divided by
(2j−5)!!, which tends to zero faster than every geometric sequence.
Thus S_j/q_j→1 with an error negligible compared with 1/j.
Also S_(j+2)/S_j=O(1/j²). Substitution of Y_j=S_j−S_(j+2)
now gives (1), with its displayed constant and phase.

Equivalently, comparison with j_j(β) gives

    Y_j = C(2j+1)(2j−1)(−i)^j j_j(β)[1+O(1/j)].          (2)

This displays the effective first-order tail scale β=b²/a, which
is larger than b. It does not by itself determine the indicator
function of an entire angular sum, or prove that any quadratic
combination of such sums has a nonzero leading coefficient.

There is also an exact useful reduction of the actual quadratic load.
For the additive first-order field W_p=plane+V, let t=θ_z,
s²=1−t², and at either sphere R write

    W_p(Rθ)=s² conjugate(K_R(t))+Ψ² K_R(t),
    ∂r W_p(Rθ)=P_R(t)+Ψ² L_R(t),
    f_R=−[Ψ K_R+conjugate(Ψ)conjugate(K_R)]/κ_R.

Here, with T_l(R)=h_l(R)/h_l(a) and λ_l(R)=h_l'(R)/h_l(R),

    K_R=Σ_(l≥2)T_l(R)Y_l P_l'',
    L_R=Σ_(l≥2)λ_l(R)T_l(R)Y_l P_l'',

and P_R is the exact derivative of the azimuth-zero part of W_p.
If T_R^(0) denotes the outgoing sphere DtN restricted to azimuth zero,
then

    P_R=T_R^(0)(s² conjugate(K_R))+G_R,
    G_R=∂r plane−T_R^(0)(plane|_R)
       =Σ_(l≥0) [−i(2l+1)i^l/(R² h_l(R))]P_l(t).       (3)

The last equality is exactly the spherical Wronskian
j_l h_l'−j_l' h_l=i/R², with no asymptotic replacement.

Multiplying the actual fields gives

    Q_R=f_R∂rW_p
      =−κ_R^−1 {
          conjugate(Ψ)conjugate(K_R)P_R
          +Ψ[K_R P_R+s²conjugate(K_R)L_R]
          +Ψ³ K_R L_R }.                              (4)

Thus the central m=1 phase forcing, after division by Ψ in that
single smooth sector, is exactly

    −κ_R^−1 Im[K_R P_R+s²conjugate(K_R)L_R].             (5)

Formula (4) is globally expressed in Cartesian angular coordinates;
the factors are entire functions of t. It does not discard a pole
condition. In particular a prospective second-order solution must
still satisfy the full smooth boundary equation, not only (5).
For interpolation W=W_p−U_0, Q acquires the additional term
−κ_R f_R Ψ, which is a real multiple of κ_R Ψ and is absorbed
by the real second-order displacement. Formula (5) is unchanged.

The root's m=1 resonant compatibility is a conserved annular flux
identity; it must not be counted again as a new obstruction.
For nonresonant high degrees the actual coefficient test has to use
the full load (3)–(5), including cancellations between the two
quadratic terms and the physical plane residual G_R.
Neither the asymptotic (1) nor an upper bound for products rules
out such cancellations. Establishing a nonzero asymptotic for the
two-radius combination of (5), strong enough to contradict outgoing
smoothness, remains an open step in this note.

```


# Complete accompanying file: ACTUAL_PRODUCT_REDUCTION.md

```text
# Actual second-order central load: exact cancellation and carrier asymptotics

Bounded author-side research, continuation006. The first-order packet is
unchanged. This note proves an exact reduction of the actual central load
and growth of its two forward carrier functions. It does not prove
noncancellation of the full two-radius defect, or a second-order obstruction.

## 1. Exact load and real DtN commutator

Use the exact infinite first-order solution from
../shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md.
Write ξ=a/b, β=b²/a, Ψ=θ_x+iθ_y, t=θ_z and s²=1−t².
At R=a,b put κ_R=j_1'(R), and write

    K_R(t)=Σ_(l≥2)Y_l [h_l(R)/h_l(a)] P_l''(t),
    L_R(t)=Σ_(l≥2)λ_l(R)Y_l[h_l(R)/h_l(a)]P_l''(t),
    λ_l(R)=h_l'(R)/h_l(R)=C_l(R)+iJ_l(R).

For an entire function F, F#(t)=conjugate(F(conjugate(t))).
Let C_R^(0) be the real diagonal operator with eigenvalues C_l(R)
in the P_l basis, and let C_R^(2) have the same eigenvalues in the
P_l'' basis. The latter convention means the physical m=2 factor
s²e^(2iφ) is factored out. Define J_R^(0),J_R^(2) similarly.
All functions to which these operators are applied here have
supergeometrically decaying angular coefficients, so every series
and product below converges on each compact complex t set.

The actual derivative of the azimuth-zero part is

    P_R=(C_R^(0)+iJ_R^(0))(s² K_R#)+G_R,
    G_R=Σ_(l≥0) [−i(2l+1)i^l/(R²h_l(R))]P_l(t).       (1)

The Wronskian proves (1) exactly, including its phase.
The central m=1 forcing in the positive basis
sqrt(1−t²)P_l'(t) is the entire real-on-real function

    q_R(t)=−[K_R P_R+s²K_R# L_R
                  −K_R# P_R#−s²K_R L_R#]/(2iκ_R).    (2)

Its Legendre-derivative coefficients are the q_R,l appearing in the
independent range audit. The interpolation correction −U_0 changes
the full quadratic load by a real multiple of κ_R Ψ and leaves (2)
unchanged.

Define the real-coefficient commutator

    D_R F=C_R^(0)(s²F)−s²C_R^(2)F.                    (3)

Splitting (2) by (1) gives exactly q_R=q_R^C+q_R^J+q_R^G, where

    q_R^C=−[K_R D_R K_R#−K_R# D_R K_R]/(2iκ_R),

    q_R^J=−[K_R J_R^(0)(s²K_R#)
                +K_R# J_R^(0)(s²K_R)
                +s²K_R# J_R^(2)K_R
                +s²K_R J_R^(2)K_R#]/(2κ_R),

    q_R^G=−[K_R G_R−K_R# G_R#]/(2iκ_R).             (4)

These signs follow by conjugating the factor i in each radiation term.
In particular the large symmetric real-DtN contribution cancels
identically. It is incorrect to estimate that contribution from one
of its two products alone.

The triangular identity for Q_m=s²P_m'' gives the exact polynomial
formula

    D_R(P_m'') =
      2 Σ_(0≤j<m, j≡m mod 2)
         (2j+1)[C_j(R)−C_m(R)]P_j.                  (5)

Its degree is at most m−2. The degree-m term in C_R^(0)Q_m has
canceled exactly against C_m Q_m. Formula (4), not a heuristic
principal-symbol product, is the real part that remains to analyze.

## 2. Exact forward-carrier asymptotics

The actual infinite coefficients obey the asymptotic proved in
../shape_incidence_continuation/HIGHER_ORDER_ASYMPTOTIC_NOTE.md:

    Y_l=C(−i)^l β^l/(2l−3)!! [1+O(1/l)],
    C=ξ/[2b²(1−ξ²)]>0.                              (6)

For R=a define z_R=β and A_R=C; for R=b define z_R=b and A_R=Cξ.
Since h_l(b)/h_l(a)=ξ^(l+1)[1+O(1/l)], the coefficients of K_R
are A_R(−i)^l z_R^l/(2l−3)!![1+O(1/l)].

The following asymptotics hold for the actual entire functions:

    K_R(iT)=−2A_R z_R³ T exp(z_R T)[1+O(1/T)],

    D_R K_R(iT)=−4A_R z_R²/R exp(z_R T)[1+O(1/T)],

    (D_R K_R)(iT)/K_R(iT)
              =2/(R z_R T)[1+O(1/T)],   T→+∞.      (7)

Here the errors may be complex; the nonzero leading terms are real.
They assert growth of these individual functions, not of q_R or N.

Here are direct details avoiding an unsupported transfer from
coefficient size to directional growth. Let
c_l=(2l)!/(2^l(l!)²), the leading coefficient of P_l.
At iT every term of i^(2−l)P_l''(iT) is nonnegative.
The ratios of successive lower powers are bounded by
l/(2mT²), so for l≥2,

    P_l''(iT)=i^(l−2)l(l−1)c_lT^(l−2) E_l(T),
    1≤E_l(T)≤exp(l/(2T²)).                          (8)

Thus all leading terms from (6) have the same negative phase.
The identity

    c_l/(2l−3)!!=(2l−1)/l!

reduces their sum to

    −A_R T^−2 Σ_(l≥2)(2l−1)l(l−1)(z_RT)^l/l!
      =−A_R[2z_R³T+3z_R²]exp(z_RT).                (9)

The E_l(T) factor changes this by a relative O(1/T): its upper
bound merely replaces z_RT by z_RT exp(1/(2T²)).
The coefficient error O(1/l) in (6) also changes the weighted
exponential sum by a relative O(1/T). Finitely many coefficients
contribute only a polynomial and hence do not affect (9).
This proves the first line of (7).

For the second line, the exact derivative recurrence and the
large-order Hankel bounds give

    C_l(R)=−(l+1)/R+O(1/l).

In (5), the highest term is therefore
2(2l−3)(2/R+O(1/l))P_(l−2). Lower terms have successive even
degree drops; at iT their total relative size is O(1/T²) in the
exponentially relevant window l comparable to z_RT.
Indeed |C_j−C_l|≤M_R(l−j+1) for all j≤l and
c_j/c_(l−2) is bounded by a constant times
2^(j−l+2)sqrt(l/(j+1)); the geometric factor T^(j−l+2)
makes the lower even-degree sum O(1/T²).
The finitely many low modes and the tails of the weighted
exponential sum can be bounded by the same positive sums used
in (8)–(9).

The exact leading-coefficient ratio is

    c_(l−2)/c_l=l(l−1)/[(2l−1)(2l−3)].

Thus the highest term of D_R(P_l'') is, relative to P_l''(iT),
2[C_(l−2)−C_l]/(2l−1)
=2/(Rl)[1+O(1/l)]. Weighted summation in (9) replaces 1/l
by 1/(z_RT)[1+O(1/T)]. This proves the other lines of (7).

## 3. The remaining cancellation is explicit

At points iT where K_R is nonzero, (4) can be written exactly as

    q_R^C(iT)=−K_R(iT)/(2iκ_R) ·
       [D_R K_R#(iT)
             −((D_R K_R)(iT)/K_R(iT))K_R#(iT)].    (10)

Although (7) controls the quotient in (10), it does not supply a
lower bound for its bracket. Neither (6) nor (7) rules out
substantial cancellation in that bracket. The radiation and plane
terms in (4) must also be included.

Moreover the entire defect relevant to an outgoing second derivative is

    N(t)=Σ_(l≥2)[Re(τ_l)q_a,l−q_b,l]P_l'(t).

The Re(τ_l) multiplier acts on the product's output coefficients.
It cannot be moved separately onto its two input factors. Its
leading geometric factor ξ^(l+1) compresses the inner forward
carrier scale β to ξβ=b, which is exactly the outer scale.
Therefore unequal single-radius carrier exponents do not, by
themselves, exclude cancellation in N.

In the leading homogeneous model, replacing transfer multipliers by
ξ^(l+1) and C_l by −(l+1)/R suggests a useful sign: the commutator
product has output degree two below the uncanceled product, and
its relative two-radius factor is ξ^5 κ_a/κ_b<0.
The derivatives κ_a and κ_b have opposite signs at these successive
j_1 zeros. This model suggests reinforcement. It is not a theorem
about N: subleading transfer terms acting on the slowly growing
conjugate factor and the possible cancellations in (10) have not
been bounded here. The model must not replace those estimates.

## 4. Exact scope of the bounded numerical test

The accompanying new probe evaluates the actual finite first-order
central functions on the imaginary t axis. It does not repeat the
root's large-degree coefficient test. It retains all C,J,G terms
in (4) and records their recombination residual.
Both runs used existing Python/Arb and exited zero; no package was
installed. Neither run encloses the error from the infinite
first-order angular tail, so neither is an existence or growth
certificate.

The first run used cutoff 384 at T=1,2,4,8,16. At the inner sphere
T=16 suffered severe cancellation error from this finite truncation:
log|K_a#(16i)| was about 160.27 and log|q_a(16i)| about 373.02.
The single follow-up at cutoff 768, restricted to T=8,16, changed
those to 36.39 and 252.76. Both cutoffs agreed at T=8.
The initial apparent large value is preserved and expressly not
accepted as an approximation to the infinite function.

At cutoff 768 the inner T=8 and 16 values give
log|K_a| about 112.07 and 218.92, while log|K_a#| is about
28.71 and 36.39. The corresponding outer q values have log
magnitudes about 86.13 and 155.99. These observations suggest a
forward exponential carrier times a slower conjugate contribution,
but they prove no growth law. No additional numerical queue is
proposed on the strength of these point values.

The independent range theorem says a smooth outgoing second
derivative would force N to have at most order-one-half growth.
This note neither establishes that condition nor disproves it.
The open step is a nonzero lower bound for the actual two-radius
combination of (4), with its slowly growing factors and transfers.
The unrestricted original inverse-obstacle Goal remains unresolved.

```


# Complete accompanying file: UNIFORM_SUMMATION_SUPPLEMENT.md

```text
# All-index proof of the two single-carrier asymptotics

This independent supplement supplies the uniform summation details for section 2 of the frozen `ACTUAL_PRODUCT_REDUCTION.md`. It does not change that source. It proves the stated asymptotics for each fixed R in {a,b}; no assertion uniform in varying R or about the reflected factor or full product defect is made.

## 1. Statement

Fix R>0, A>0, z>0. Put c_l=(2l)!/[2^l(l!)^2], the leading coefficient of P_l. Suppose

`alpha_l=A(-i)^l z^l/(2l-3)!! (1+eta_l)`, l>=2,

where eta_l=O(1/l), possibly complex. Define

`K(t)=sum_{l>=2} alpha_l P_l''(t)`.

Let real C_l satisfy `C_l=-(l+1)/R+O(1/l)` at large l, with finite values for all l>=0. Define D on this series by

`D(P_l'')=2 sum_{0<=j<l, j=l mod 2}(2j+1)(C_j-C_l)P_j`.

Then, as T tends to positive infinity,

`K(iT)=-2Az^3 T exp(zT)(1+O(1/T))`,

`DK(iT)=-(4Az^2/R) exp(zT)(1+O(1/T))`.

All constants may depend on the fixed data. The second quotient follows:

`DK(iT)/K(iT)=2/(RzT)(1+O(1/T))`.

The assumptions hold for the actual infinite coefficients and real outgoing DtN values in the frozen candidate, as checked in `AUDIT.md`. Factorial decay makes these series and their products locally uniformly convergent as entire functions.

## 2. Positive polynomial bounds on the imaginary ray

For T>=1, write

`P_n(iT)=i^n c_n T^n E_n^0(T)`,

`P_l''(iT)=i^{l-2}l(l-1)c_l T^{l-2} E_l^2(T)`.

The alternating real coefficients of a Legendre polynomial are made positive by these phases. The exact coefficient formula gives the ratio of the p-th lower term to the preceding term in P_n as

`(n-2p+2)(n-2p+1)/[2p(2n-2p+1)T^2]`.

For P_l'' the numerator is instead `(l-2p)(l-2p-1)`, with the same denominator at n=l. Each ratio, when its term is present, is at most n/(2pT^2), respectively l/(2pT^2). Thus

`1<=E_n^0(T)<=exp(n/(2T^2))`,

`1<=E_l^2(T)<=exp(l/(2T^2))`.

These estimates hold for every index, including indices much larger than T. In particular one need not discard a high-index region or interchange an uncontrolled saddle limit.

The exact leading-coefficient relation also yields, for 0<=j<=m,

`c_j/c_m <= B 2^{j-m} sqrt((m+1)/(j+1))`

with a universal constant B. Indeed

`c_j/c_m=2^{j-m} product_{n=j+1}^m [n/(n-1/2)]`,

and its extra logarithm is at most `sum_{n=j+1}^m 1/(2n-1)`. Comparing this decreasing sum with an integral gives a bound `1+(1/2)log[2(m+1)/(j+1)]`. Hence B=e sqrt(2) suffices; j=m is immediate.

## 3. Sum for K, with both errors controlled

By enlarging the constant in the asymptotic, `|eta_l|<=M/l` may be assumed for all l>=2: finitely many initial coefficients cause no problem because their leading comparison coefficients are nonzero.

Set x=zT and s=1/(2T^2). Using `c_l/(2l-3)!!=(2l-1)/l!`, the exact leading sum is

`-A T^-2 sum_{l>=2}(2l-1)l(l-1)x^l/l!`

`=-A T^-2(2x^3+3x^2)exp(x)`.

This identity follows either by applying x d/dx to exp(x) three times or by the factorial moments of the exponential series; no saddle approximation is involved.

Replacing E_l^2 by 1 introduces an absolute error bounded by A T^-2 times the difference between this positive polynomial-exponential sum at u=x exp(s) and at x. Since u-x=O(1/T), and u/x=1+O(1/T^2), the relative error is O(1/T).

The coefficient error is bounded by

`AM T^-2 sum_{l>=2}(2l-1)(l-1)u^l/l!`.

This is O(T^-2 u^2 exp(u)), compared with a leading magnitude of order T^-2 x^3 exp(x), so its relative size is O(1/T). It also controls the product of the coefficient and polynomial errors. Hence the first claimed asymptotic follows. The finite starting-index adjustments, if separated instead, would only be polynomials and exponentially negligible.

## 4. Uniform bound for the lower terms of D(P_l'')

The C_l hypothesis implies the two bounds

`C_{l-2}-C_l=(2/R)(1+epsilon_l)`, `|epsilon_l|<=M/l`, l>=2,

and

`|C_j-C_l|<=M_R(l-j+1)`, 0<=j<=l.

The finitely many small indices are included by increasing the constants. No sign of an individual small-index difference is assumed.

Put m=l-2 and

`B_l(T)=(4/R)(2l-3)c_m T^m >0`.

The highest j=m summand in D(P_l'')(iT) is exactly

`i^m B_l(T)(1+epsilon_l)E_m^0(T)`.

For each lower summand j=m-2n, n>=1, divide its magnitude by B_l(T). The coefficient-ratio bound above, `|C_j-C_l|<=M_R(2n+3)`, and

`[(2j+1)/(2m+1)]sqrt((m+1)/(j+1))<=2`

give an upper bound

`M(2n+3)(4T^2)^(-n) exp(ms)`.

For T>=1, the sum over every n>=1 is at most `M' T^-2 exp(ms)`, since the positive geometric series and its first moment converge uniformly when 1/(4T^2)<=1/4. Thus for all l>=2,

`D(P_l'')(iT)=i^m B_l(T)[(1+epsilon_l)E_m^0(T)+r_l(T)]`,

`|r_l(T)|<=M' T^-2 exp(ms)`.

This is an all-index bound. In particular it covers the entire weighted tail that was only briefly mentioned in the author text.

## 5. Exact exponential summation for DK

The key identity is

`(2l-3)c_{l-2}/(2l-3)!!=1/(l-2)!`.

Consequently the ideal highest-monomial sum, after multiplication by the leading alpha_l and its phase, is exactly

`-(4A/R) sum_{l>=2} z^l T^{l-2}/(l-2)!`

`=-(4Az^2/R)exp(x)`.

Using m=l-2, the full expression is

`DK(iT)=-(4Az^2/R) sum_{m>=0} x^m/m!`

`  * (1+eta_{m+2})[(1+epsilon_{m+2})E_m^0(T)+r_{m+2}(T)]`.

Both coefficient corrections are O(1/(m+2)); their product satisfies the same bound. Their sum, including the E factor, is controlled by

`M sum_{m>=0} u^m/[m!(m+2)] <= M exp(u)/u`,

where the inequality follows by writing the sum as `integral_0^1 t exp(ut) dt`. Since u=x exp(s), this is O(exp(x)/T).

The E_m^0-1 contribution is at most `exp(u)-exp(x)=O(exp(x)/T)`. The all-index lower-j remainder sums to at most `M T^-2 exp(u)=O(exp(x)/T^2)`. All sums here are positive absolute majorants over the complete index range. This proves the second asymptotic, including uniform control of its infinite tails.

The K leading term is nonzero, so K(iT) is nonzero for all sufficiently large T, even with complex errors. Dividing the two asymptotics proves the quotient assertion.

## 6. The precise omitted factor in the original abbreviated ratio

For the highest j=l-2 term compared with the full P_l''(iT), the exact ratio is

`[2(C_{l-2}-C_l)/(2l-1)] * [E_{l-2}^0(T)/E_l^2(T)]`.

The first bracket alone is the exact ratio of highest monomial coefficients. In a window l comparable to T, the second bracket equals 1+O(1/T), so its omission does not change the claimed asymptotic. Sections 4–5 supply a proof that does not need to choose such a window at all.

## 7. What this supplement does not infer

Neither the O(1/l) coefficient asymptotic nor the one-ray estimates control K#(iT), D K#(iT), their bracket in the exact product formula, or the output-coefficient transfer between the two radii. Those expressions involve alternating sums and potential cancellation. No slowly-growing-conjugate premise is accepted here. No numerical probe is used in this proof. There is no conclusion about failure of the actual second-order outgoing range or about the original obstacle conjecture.

```


# Fresh complete verification boundary

Independently verify the ENTIRE exact eight-point statement and ALL complete supplied proofs, including the full first-order construction and infinite certificate dependency, all-mode real phase kernel, second-order Taylor/Fredholm conditions, exact necessary-and-sufficient isolated central outgoing range, actual weighted current and entire-growth necessity, invariance under all homogeneous first derivatives, exact artificial nonrange forcing and auxiliary Herglotz family, actual infinite Y coefficient asymptotics, C/J/G product reduction and both single-carrier asymptotics. No previous PASS or reviewer opinion is a premise. Rerun the supplied finite Arb and exact angular checks with existing tools, retaining full outputs and source bindings. The complete uniform summation supplement corrects the omitted Legendre E ratio in the abbreviated original product text BEFORE this first native submission; examine it as part of the submitted proof, with all-index error bounds. Frozen original exposition is retained transparently. Finite large coefficients, numerical complex-ray probes, principal homogeneous model signs and conjectured slow reflected factors are explicitly NOT premises. Do not claim actual second-order failure, nonlinear equality, plane endpoint or original uniqueness. Check central-block sufficiency only in its stated divisible axisymmetric class; no promotion to full outgoing solvability. No install/upgrade/reset/paid fallback. Report any substantive gap or error without silently adding hypotheses or replacing an invalid argument. Original Goal remains UNRESOLVED.

```


# Fresh complete verification boundary

Independently verify the entire exact six-point new theorem and the complete TRIPLE_FACTORIAL_DECOMPOSITION proof, including actual HS=q bootstrap, fixed-index and parity-tail factorial classes, real Neumann transfer and geometric denominator bounds, all exact Wronskian identities, explicit nonpolynomial R_rad and its all-tail logarithmic lower-growth constant, exact quadratic cross terms and parity, A5 OUTPUT-transfer error, and ordinary Borel representation/essential singularity. The appended full earlier proof packet supplies ALL carrying first-order, infinite inverse/certificate, actual product and asymptotic dependencies in complete text, including the all-index summation correction. Its historical fresh-boundary paragraph is context only, not a new instruction to expand this six-point claim; no earlier PASS or reviewer outcome is supplied or usable as a premise. Recheck the complete carrying dependencies and numerical certificate as needed using existing tools only. Do not equate coefficientwise products with angular function multiplication. Do not discard A3 factors in products with exponential carriers. Do not infer an actual N growth lower bound or nonrange from R_rad being nonzero; the two are different exact functions. No second-order obstruction, nonlinear equality, pure-plane endpoint, original uniqueness or original pair is asserted. Report every real mathematical gap explicitly without silently repairing assumptions. No install/upgrade/reset/purchase/paid fallback.


Use AGENTS.md to verify the above proof for the statement.