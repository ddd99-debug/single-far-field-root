# B003 — explicit actual radial denominators and complete output tails

AUTHOR_RESEARCH. All quantities below belong to the fixed J034/v1 response, c=2, a1=5/4, a2=3, k=1, original p=exp(iy3). The project convention is s=exp(ir)F/(4pi r). No sign of Theta is a premise or conclusion. These are finite explicit author bounds, with exact rational arithmetic recorded alongside the proof; no nonauthor or service acceptance is claimed.

## Statement and hypotheses

Let S_n be the real unit-L2(-1,1) regular angular eigenfunction of D+4mu^2, D=-d_mu((1-mu^2)d_mu), with eigenvalue lambda_n in[n(n+1),n(n+1)+4]. Let H_n be the actual outgoing radial function normalized H_n(xi)~exp(2i xi)/xi and let f_jn=-8pi I_n(a_j)/H_n(a_j), where I_n(a)=int exp(2ia mu)S_n(mu)dmu. Then:

1. For n>=12, putting z=2a_j, L_n(z)=(2n-1)!!z^(-n-1) and delta_n(z)=512z^2/[(4n-6)(2n-1)(2n-3)],

   |H_n(a_j)| >=(16/9)(1-delta_n(z))L_n(z)>0.

2. For n>=18, |H_n(a_j)|>=(4/3)L_n(z) and |f_jn|<=6pi sqrt2/L_n(z).
3. The actual omitted-spheroidal-mode norm after n11 is <10^-11 for F1 and <3/100 for F2.
4. In the ordinary ORTHONORMAL Legendre output coordinates, epsilon_j,24=(sum_(l>24)|a_jl|^2)^(1/2)<1/8000 for EACH complete actual response.

Dependence on the exact outgoing-series identity is paid at the author-proof level by lead M002, read in full and checked here. All other quantitative inequalities are reconstructed below. T025 packet005 A supplies the actual angular/radial definitions, normalization, regularity and response identity, not a verdict-as-premise. No existential DtN constant enters any displayed quantitative bound.

## 1. Infinite angular blocks and signs

Write S_n=sum_l u_l P_l, so sum2u_l^2/(2l+1)=1. The regular angular eigenfunction is smooth; its coefficients are absolutely summable. The parity is n modulo2: under continuous deformation D+t mu^2 from t=0 to4, the regular one-dimensional eigenvalues remain simple (regular endpoint Wronskian argument), so the eigenfunction's reflection parity cannot change from its Legendre parity. The nonnegative matrix V=4mu^2 in these unnormalized coordinates has column sums4, and its only offdiagonals are at distance2.

Remove index n. On the lower parity block l<=n-2, lambda-D_l>=4n-2. The lower equation is

  (lambda-D_lower-V_lower)u_lower=V_(n-2,n)u_n e_(n-2).

The inverse is the convergent positive Neumann series in diagonal^-1 V, with l1 norm at most1/(4n-6). The forcing coefficient is4n(n-1)/[(2n-1)(2n+1)]<1. Thus if u_n>0,

  u_l>=0 below n,   sum_(l<n)u_l<=u_n/(4n-6).            (1.1)

On the upper block D_l-lambda>=4n+2. Its inverse exists by the same Neumann estimate, even before sign conjugation, with norm<=1/(4n-2). The forcing coefficient is<=4, hence

  sum_(l>n)|u_l|<=4u_n/(4n-2).                           (1.2)

Both complementary blocks are invertible, so u_n cannot vanish; choose it positive. Conjugating the upper system by (-1)^((l-n)/2) changes its offdiagonals to negative. Its diagonal entries are positive and exceed the offdiagonal column norm by the preceding gap. Its inverse is positive, so

  (-1)^r u_(n+2r)>=0 for r>=0.                          (1.3)

These are infinite-block inverse statements; no tail has been set to zero. For n>=12,1/(4n-6)+4/(4n-2)<=1/42+4/46<1/8. Consequently

  7u_n/8<s_n=sum_l u_l<9u_n/8.                          (1.4)

For a sharper lower-coefficient bound, compress to indices through l<n. In orthonormal coordinates this compression has spectrum at most l(l+1)+4. Its resolvent diagonal at lambda is therefore <=1/[n(n+1)-l(l+1)-4]. Converting the coupling back to P_l coordinates contributes4C_(l+2)<1. Iteration yields

  0<=u_l/u_n<=p_(n,l):=product_(r=l,l+2,...,n-2)[n(n+1)-r(r+1)-4]^-1.   (1.5)

The analogous entire upper compression has spectrum at least l(l+1), and gives

  |u_l/u_(l-2)|<=4A_(l-2)/[l(l+1)-lambda_n], l>n,        (1.6)

where A_r=(r+1)(r+2)/[(2r+1)(2r+3)]. This is also the tail estimate in M002.

## 2. A global Neumann lower bound from n11

The exact spherical Neumann series is

 -y_n(z)=L_n(z) sum_(m=0)^infinity z^(2m)/[2^m m! product_(r=1)^m(2n-2r+1)].     (2.1)

One may verify (2.1) without importing a special-function table: substitute z^(-n-1)sum b_m z^(2m) in the spherical radial equation. It gives b_m/b_(m-1)=1/[2m(2n-2m+1)]. The series converges for all finite z, matches y0=-cos(z)/z, and the three-term recurrence fixes all integer n. Its parity excludes adding the regular solution j_n.

Let T_m denote its positive absolute summands. Through m=n the signs are positive; afterwards they alternate. For n>=11 and0<z<=6,

 T_(n-1)+T_n-T_(n+1)
 =T_(n-1)[1+z^2/(2n)-z^4/(4n(n+1))]>=0.                (2.2)

Indeed after multiplication by4n(n+1) the bracket is a concave quadratic in t=z^2. It is positive at t=0 and at t=36: at n11 the latter value is96, and it increases with n. The remainder beginning m=n+2 has positive first sign and decreasing magnitudes: subsequent ratios are <=36/[6(n+2)]<1 (a deliberately conservative bound). Thus that remaining sum is nonnegative. The ungrouped m0 term is1, giving

  -y_n(z)>=L_n(z)>0, n>=11.                            (2.3)

An independent tiny exact fixed-argument computation of y12,y13, using degree159 Taylor sin/cos with the full Lagrange error and exact rational recurrence, is saved in fixed_neumann12_RETURN_v2.json. It confirms both inequalities at5/2 and6. The analytic argument (2.1)-(2.3), not a finite sign sample, pays the all-n assertion.

## 3. Lower contamination and the outgoing denominator

The finite identity

 h_l(z)=(-i)^(l+1)e^(iz)/z sum_(m=0)^l (l+m)!/[m!(l-m)!](i/(2z))^m

follows by the l0,l1 formulas and recurrence. Divide each summand by its last one and put r=l-m. Its relative magnitude is <=z^r/r!, since2^r(l)_r/(2l)_r<=1. Therefore

 |y_l(z)|<=|h_l(z)|<=exp(z)L_l(z)<512 L_l(z), z<=6.     (3.1)

The final numerical bound is certified by a24-term rational exp(6) Taylor sum and an explicit geometric remainder in exact_bounds_v3.ps1; no floating exponential is used. For l of fixed parity, L_(l+2)/L_l=(2l+3)(2l+1)/z^2 is increasing. Hence the maximum over a finite parity string is at one of its endpoints. The exact checks L8(6)>=L0(6), L7(6)>=L1(6), monotonicity thereafter, and decreasing z show

 L_l(z)<=L_(n-2)(z) for l<n, n>=12, z=5/2 or6.        (3.2)

By M002, H_n=(2i/s_n)sum_l i^l u_l h_l(z), with full convergence and the correct physical outgoing normalization. Rotate its sum by i^(-n). In its imaginary part all terms l>=n have the same nonpositive sign, by (1.3) and (2.3); the l=n magnitude is at least u_n L_n. The real j_l component cannot cancel that imaginary component. Equations(1.1),(3.1),(3.2) bound all lower contamination by

 512u_n L_(n-2)/(4n-6)=u_n L_n delta_n(z).

Thus |H_n|>=(16/9)(1-delta_n)L_n using(1.4). At n12,z6 the factor delta=18432/20286<1; it decreases in n and z. At n18,z6 it is1024/4235<1/4. The two claimed denominator bounds follow, including every lower mode and the infinite upper tail.

## 4. Actual response tails, including n12,...,17

For n>=18 the unit-L2 projection obeys |I_n|<=sqrt2, so |f_jn|<=6pi sqrt2 z^(n+1)/(2n-1)!!. Adjacent majorants have ratio z/(2n+1)<=z/37. Consequently

 sum_(n>=18)|f_jn|^2 <=72pi^2 [z^19/35!!]^2/[1-z^2/37^2].                (4.1)

Replacing pi by22/7 yields the exact fractions in the v3 return. Each norm is<1/10000; the unrounded inner squared bound is retained for the tighter n12 budget.

For12<=n<=17, integration by parts in the Legendre Rodrigues formula gives |j_l(z)|<=B_l(z)=z^l/(2l+1)!!. The exact incident projection is I_n=2sum i^l u_l j_l(z). By(1.6), the upper products |u_l|B_l have successive ratios at most

 4z^2/{[l(l+1)-lambda](2l-1)(2l+1)}
 <=144/(50*27*29)<1/100,

since the first possible l is14 and lambda<=n(n+1)+4. Also |u_n|<=sqrt((2n+1)/2)<5. Combining the lower bound(1.5) and the upper geometric series gives

 |I_n|<=10[sum_(l<n,same parity)p_(n,l)B_l+(100/99)B_n].                (4.2)

Substitution in the denominator from Section3 gives an exact rational bound for each actual |f_jn| when pi<=22/7. All twelve values and their squared sums are saved in exact_bounds_RETURN_v3.json. Adding(4.1), that SAME run verifies, by integer cross multiplication,

 sum_(n>=12)|f_1n|^2 <10^-22,
 sum_(n>=12)|f_2n|^2 <9/10000.                         (4.3)

Orthogonality of the actual S_n makes these full L2 error bounds. No phase or response value is assigned to the omitted modes. This supports A's fixed n0..11 coefficient calculation.

## 5. Ordinary Legendre output tail: an additional, distinct bound

Write S_n=sum alpha_nl e_l. For n<=17, lambda<=310. In the upper tail, the orthonormal coupling4beta_(l-1)beta_l<=4/3, so

 |alpha_nl/alpha_n,l-2| <=q_l:=4/[3(l(l+1)-310)], l>=18.             (5.1)

The even anchor |alpha_n,16| and odd anchor |alpha_n,17| are<=1. This is an upper bound from the full tail compression; it does not assume the eigenfunction is centered at these anchors. All q_l<=q18=1/24.

First bound the endpoint s_n. The l<=17 head is at most[sum_(l=0)^17 e_l(1)^2]^(1/2)=18/sqrt2<13. For the one parity tail, e_l(1)<=l+1, its first term is<=20/24 and subsequent weighted ratios are<=2/24. Its sum is<=10/11. Hence |s_n|<14 for all n<=17.

The exact incoming/outgoing decomposition, determined by the original-plane endpoint asymptotics, is

 I_n=(s_n/(2i))[H_n-(-1)^n conj(H_n)].

Therefore |f_jn|=4pi|s_n||1-(-1)^n conj(H_n)/H_n|<=8pi|s_n|<112pi<352, for BOTH actual walls and every n<=17. This bound uses the actual real-frequency flux and outgoing normalization; it does not assume a lower finite-mode radial denominator.

Beyond ordinary l24, the first even tail coefficient is at26 and the first odd one at25. Products of(5.1) from their anchors give

  P_even=q18 q20 q22 q24 q26=1/18611831700,
  P_odd=q19 q21 q23 q25=2/554001525.

The remaining L2 geometric factor is<2. There are nine even and nine odd n among0,...,17. Their total contribution to the ordinary-output tail is therefore strictly less than

 9*352*2(P_even+P_odd)=3876496/166989489975<1/40000.     (5.2)

The remaining actual n>=18 sum has whole L2 norm<1/10000 by(4.1), and output projection is a contraction. Adding(5.2) gives epsilon_j,24<1/8000. The all-n response tail and finite-n basis-transformation tail have both been paid; no spheroidal-tail/output-tail identification is made.

## Scope, first open arrow and reproducibility

These bounds apply only to the fixed actual two-spheroid response. They establish finite, computable errors and nonzero high-mode denominators. They do not give the finite n0..11 phases, the sign of Theta, finite descent, a matched root, or general CB/SC uniqueness.

The first still-unproved implication for the complete stage is: certified actual finite n0..11 coefficients plus these errors -> a total Theta enclosure excluding zero. See B004 for the exact two-interface scalar and error propagation. Run `& ./results/c018_topology/T035/authors/B/exact_bounds_v3.ps1` and `& ./results/c018_topology/T035/authors/B/fixed_neumann12.ps1` in the generation workspace to reproduce the exact checks. Outputs and source byte bindings are preserved; the proof is not an acceptance claim.
