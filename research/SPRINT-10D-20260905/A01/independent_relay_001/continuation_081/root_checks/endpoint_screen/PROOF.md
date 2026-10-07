# Proof and exact test of the current endpoint

## 1. Source boundary and old dependency

Write N for the supplied native generation directory and P for N/results/c018_original/C018_NATIVE_LEAD_001. The exact object is P/phase_074/SUBMITTED_STATEMENT_REQ2.md, SHA256 `70d9a3f09fde0f679b579031e925b79b0b3145159a0462f6b536dd05f2060b95`. The Python program compares all 18 rational coefficients against that exact file before computing. It does not load trial-field fits, rounded coefficients, or current C081 drafts.

The carrying theorem is P/phase_033/C.md, SHA256 `afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c`. Its full identical carried copy was read. It proves: for any two bounded one-sided C∞ obstacles with connected individual exteriors, with equal full complex far fields for the same fixed coefficient-one plane, the transverse exposed intersection T is a finite union of smooth embedded circles; on each component arccos(n1·n2) is a constant rational multiple of π strictly between 0 and π. Exposure refers specifically to the boundary of the unbounded component E of the common exterior. That complete proof retains true-side jets, finite boundary order and equality only on E. This screen uses exactly that implication.

P/phase_040/F.md, SHA256 `f6b2274a16b1019dedb4100bc9aedb0650d4d1077bc36922017776cc9346af95`, was also read through its identical full carried copy and the original hash was checked. It is the fixed-obstacle exterior inverse/analytic-dependence foundation, not an angle theorem. No new moving-domain or inverse bound from F040 is needed here. A historical correct verdict is not used as a proof premise.

## 2. Legal geometry, own-wall variables, and exposure

Let r(u) and s(v) denote the exact positive rational-coefficient degree-eight radial profiles of D+² and D−². At an intersection of their meridians, let z be the actual Cartesian axial coordinate and ρ>0 the cylindrical radius. The parameters u,v are cosines on their respective own spheres, not a common spherical parameter:

z=2+u r(u)=−2+v s(v),

ρ²=r(u)²(1−u²)=s(v)²(1−v²).

All controls lie in [−1/5,9/5], so 29/5≤r,s≤39/5. These polynomial radial surfaces are analytic, embedded and one-sided; their solids are bounded. They are also strictly star-shaped about the common origin. Indeed for a radial surface y=c e3+r(ω)ω, |c|=2, its outward normal direction is N=rω−∇_S r, and

y·N = r²+c(rω3−(∇_S r)3) ≥ r(r−2)−2|∇_S r|.

The Bernstein derivative identity gives |r′(u)|≤4 max_j|β_(j+1)−β_j|≤8 and hence |∇_S r|≤8. Thus y·N≥(29/5)(19/5)−16=151/25>0. The origin is inside each solid since its distance 2 from the center is smaller than every radius. Every ray from the origin starts inside, and at any boundary crossing the radial derivative of a defining function is positive. Consequently no ray can re-enter, so each is strictly star-shaped about 0. Radial outward paths show that each exterior and the common exterior are connected and unbounded. For every shared boundary point, λy for λ>1 sufficiently close to 1 is in the common exterior. Thus every intersection point used below is on ∂E. This is an actual common-fluid patch, not an unexposed or interior-wall evaluation.

## 3. Exact contact isolation and normals

For either profile R(w), set A=R+wR′ and B=wR−(1−w²)R′. The function z=c+wR(w) has derivative A. On the respective branches u∈[−3/5,−1/10], v∈[1/10,3/5], the program partitions into 100 rational intervals and proves A>0 on each interval by outward rational Horner evaluation. The exact lower bounds are retained in JSON. Each z∈[1/2,1] therefore has a unique own-wall inverse on each branch; the exact endpoint evaluations enclose both inverses.

Define q+(z)=r(u(z))²−(z−2)² and q−(z)=s(v(z))²−(z+2)², and F=q+−q−. Rational inverse bisection gives F(1/2)<0 and F(1)>0, so the intermediate value theorem gives a real contact. Seventy-five exact sign bisections retain a contact z0 in

[43698595053777751583173/75557863725914323419136,
 21849297526888875791587/37778931862957161709568].

The two profile inversions use 115 exact bisections each. At all points in this final bracket, the retained interval evaluation proves ρ²>0 and A±>0. Display values, not proof endpoints, are

z0≈0.5783460899886493, u≈−0.24018764310474228,
v≈0.4094134411099253, ρ²≈33.01263564009486.

The outward meridian normal N=Rω−∇_S R has components (Aρ/R,B). Because A/R>0, it is positively proportional to (ρ,t), where t=RB/A. Thus the actual outward normals have meridian directions (ρ,t+) and (ρ,t−). Direct differentiation gives q′=−2t and

F′(z)=2(t−−t+).

The exact output proves 3<F′<4 on the final bracket (display 3.5816282660193175); in particular the walls meet transversely. Rotation about e3 generates a full exposed smooth circle at z0, ρ0. Transversality makes it locally an entire intersection branch; the circle is a connected component of the exposed transverse set. Its angle is constant by rotation. No assertion about other possible contacts is needed.

The output further proves t+<0<t− and Q:=ρ²+t+t−>0. Hence the angle θ between the outward normals belongs to (0,π/2), with

tan θ = ρ(t−−t+)/Q,

cos(2θ)=2Q²/[(ρ²+t+²)(ρ²+t−²)]−1.                 (1)

The last expression is rational in u,v; this avoids adjoining square roots for normalized normals.

## 4. Algebraic field-degree bound with isolated complex intersection

The same contact solves the rational polynomial equations

f(u,v)=v s(v)−u r(u)−4=0,

g(u,v)=s(v)²−r(u)²−8u r(u)−16=0.                (2)

Their total degrees are at most 9 and 16. Equation g is obtained using the common z, so no unjustified degree-18 bound or resultant is being silently substituted. In local coordinates z+=2+ur(u), z−=−2+vs(v), the first equation is z−−z+, and the restriction of g to z+=z−=z is −F(z). It follows that

det ∂(f,g)/∂(u,v)=A+ A− F′(z0) ≠0.

Therefore this point is an isolated complex common zero, as well as a transverse real contact.

Here is an algebraic explanation of the degree bound that also covers common components elsewhere. Remove the polynomial gcd h of f and g over Q. At a point with h=0, both gradients are multiples of ∇h, so their determinant vanishes. Our point has h≠0, and remains a zero of the coprime quotients f0,g0, of degrees m≤9,n≤16. Two coprime plane polynomials have finitely many complex common zeros. For completeness, make a generic rational linear change of coordinates so both leading coefficients in the eliminated variable are nonzero constants. Their Sylvester resultant is nonzero. Its degree in the remaining variable is at most mn: each determinant monomial uses n coefficients of f0 and m of g0, and has total eliminated-variable coefficient index mn; since the coefficient at index i has other-variable degree at most m−i or n−i, every resultant term has degree at most mn. Choosing the projection generically also separates the finitely many common zeros. Hence there are at most mn≤144 distinct common zeros. This is the usual isolated-intersection Bézout bound, with a resultant justification; no transversality of other zeros is assumed.

The zero is algebraic: nonzero elimination polynomials in two generic independent projections give algebraic coordinates. Put K=Q(u,v). Characteristic zero gives [K:Q] distinct embeddings into C, and each embedding sends (u,v) to a distinct common zero of (2). The nonzero rational Jacobian is preserved by embeddings. They all survive gcd removal. Thus

[K:Q]≤144.

Formula (1) proves cos(2θ)∈K. The use of the field generated jointly by u and v is essential; separate degree bounds would not suffice.

## 5. Finite and exhaustive rational-angle candidates

Suppose θ/π=a/b in lowest terms. Put ζ=exp(2π i a/b), a primitive b-th root of unity. For b>2 the degree of ζ is φ(b), and Q(ζ+ζ⁻¹) has index two in Q(ζ): ζ satisfies X²−(ζ+ζ⁻¹)X+1, while ζ is nonreal and the smaller field is real. Thus

[Q(cos(2θ)):Q]=φ(b)/2≤144,

so φ(b)≤288. The cases b=1,2 are separately included by the exhaustive enumeration and are also outside the angle interval.

The cyclotomic degree fact can be justified without a numerical minimal-polynomial guess. The monic cyclotomic polynomial is in Z[X]. If an irreducible factor containing ζ did not contain ζ^p for a prime p∤b, the two distinct factors would acquire a common factor modulo p through g(X^p)=g(X)^p modulo p. This would make X^b−1 have a repeated factor modulo p, contrary to gcd(X^b−1,bX^(b−1))=1. Repeating over prime factors of every exponent coprime to b shows the factor contains every primitive b-th root, and therefore has degree φ(b).

There is an elementary finite denominator bound. For n=∏p^a,

φ(n)²/n=∏p^(a−2)(p−1)²≥1/2:

every odd-prime factor is ≥1, and the only possible factor below 1 is 1/2 from p=2,a=1. Therefore b≤2φ(b)²≤165888. This justifies finiteness; no arbitrary denominator cutoff is used.

The program computes φ exactly by the standard prime sieve up to 165888. There are 576 positive denominators with φ(b)≤288; their largest is 1260. It tests every possible numerator in the angle enclosure for every one of these denominators, reducing by gcd. A separate assertion verifies enclosure-width×165888<1, so floor(b·lower) and its successor include every possible numerator. The exact result is **no candidates**.

## 6. Certified trigonometry and interval return

All arithmetic decisions use fractions of integers, outward rounded to a fixed rational grid 10⁻⁴⁵ after each interval operation. Square-root endpoints use integer square root with directed enclosure. For 0≤x<1, arctan x is evaluated by 130 terms of its alternating series with an explicit next-term remainder bound. π is enclosed using Machin's identity π=16 arctan(1/5)−4 arctan(1/239). This identity follows by tangent addition: tan(4 arctan(1/5)−arctan(1/239))=1 with that angle in (0,π/2).

The exact resulting interval for θ/π is

[49209441266784524435365810912876672230773141 /
 500000000000000000000000000000000000000000000,
 3936755301342761954829364861074929049839897 /
 40000000000000000000000000000000000000000000].

Its display is approximately 0.09841888253356905. The nearest enumerated rational candidate is 31/315, with exact lower distance

194799807425039428046087511230350538707883 /
31500000000000000000000000000000000000000000000

>6.18×10⁻⁶. The proof is the exact disjointness and exhaustive denominator bound, not the display or the size of this gap. Consequently θ/π is irrational.

## 7. Physical consequence and precise boundary

The verified geometric hypotheses above are those of the complete C033 theorem. Equal full complex far fields for the fixed unit plane would force rational angle on the actual exposed transverse circle. Section 6 contradicts that implication. Therefore this exact pair cannot match the data.

The normalization y=kRᵀx maps the original coefficient-one incident wave exactly to exp(iy3), preserves oriented normal angles, smoothness, connected exteriors, and exposure; the physical far fields are k⁻¹ times the rotated normalized far fields. Equality is therefore equivalent before and after this fixed normalization. Only scattered fields are outgoing. No standing wave, changed incident amplitude, changed frequency, or finite-mode equality enters the argument.

The new arithmetic/degree application remains an independent nonauthor audit finding pending the root's hostile review. The old accepted C080 A–D scope does not confer a verdict on it. It excludes only the exact current pair. The original full-class alternative remains UNRESOLVED, and no broad-F non-exclusion is treated as matching evidence.
