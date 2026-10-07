Run_id: 20260908T122403Z_6d03c99503ba. Statement: Fix any real k>0 and d in S^2, retaining the incident field p_d(x)=exp(ik x·d) with coefficient one.

(1) Let c in R^3, y=x-c, r=|y|, let N be a nonnegative integer, and let P(y_1,y_2,y_3,r) be a complex polynomial. Suppose q(y)=P(y,|y|)/|y|^N is O(|y|^-1) uniformly as |y| tends to infinity. Then p_d(x)+exp(ik|x-c|)q(x-c) cannot vanish identically on any nonempty embedded C^1 two-dimensional surface patch disjoint from c.

(2) In particular, p_d plus an arbitrary finite sum of outgoing spherical multipoles h_l^(1)(k|x-c|)Y_lm((x-c)/|x-c|) has no such nodal surface patch. Consequently, for every nonempty bounded open C^infinity sound-soft obstacle D with connected exterior, with neither D nor its boundary required to be connected, its physical plane-wave far field F_D satisfies: for every c in R^3, exp(ik theta·c)F_D(theta) has nonzero spherical harmonic coefficients in infinitely many degrees. Here the far field convention is u_D^s(r theta)=exp(ikr)F_D(theta)/r+O(r^-2); multiplying this convention by one fixed nonzero scalar does not change the assertion.

(3) This finite-sum exclusion does not pass to smooth limits, even with the same coefficient-one plane wave and exact outgoing Helmholtz scattered fields. More precisely, for every a>0, put s=k|x|, mu=x·d/|x|, and
U_L(x)=exp(ikx·d)-sum_(n=0)^L (2n+1)i^n [j_n(a)/h_n^(1)(a)] h_n^(1)(s) P_n(mu).
Each U_L solves Helmholtz on R^3 minus {0}, has the required incident wave and an outgoing scattered field, and has no embedded C^1 two-dimensional nodal patch there. Yet U_L converges in C^infinity on every compact subset of R^3 minus {0} to an exact Helmholtz field U. The scattered part of U is outgoing, U=0 on |x|=a/k, and the restriction of U to that sphere's exterior is its physical sound-soft total field. For each annulus 0<s0<=s<=S, the absolute value of its nth outgoing term is at most
exp(S) a^(2n+1)/[s0^(n+1)(2n-1)!!],
with (-1)!!=1. Thus the asserted convergence is exact and does not rely on numerical truncation evidence.

These are scoped realization and approximation statements. They do not prove original alternative A or construct a pair for original alternative B. General infinite outgoing expansions, multiple centers, and the compatibility of two distinct complete sound-soft boundaries remain outside the no-surface exclusion.

. Proof:
# Finite multipoles, algebraic phase, and an exact hostile smooth limit

RH_MODE = RETHLAS_ONLY. This is a complete standalone scoped candidate, not a proof of the unchanged full inverse-obstacle problem. The final theorem reproduces its standalone statement. No prior scoped verifier verdict is used as a premise.

# Definitions and explicit source boundary

Write h_n=h_n^(1)=j_n+i y_n for the outgoing spherical Hankel function, n=0,1,..., and P_n for the Legendre polynomial with P_n(1)=1. Y_lm denotes any standard orthonormal spherical harmonic basis; each Y_lm is the restriction of a homogeneous harmonic polynomial H_lm(y) divided by |y|^l. A Nash function is real analytic and algebraic over coordinate polynomials on an open semialgebraic set. A holomorphic Nash function is holomorphic and satisfies a nonzero polynomial relation in its coordinates and value. The coefficients of such relations may be arbitrary real or complex numbers, not just algebraic numbers.

We use the following precisely stated standard results, giving both source identifiers and applicability.

**SA.** Every semialgebraic subset of R^n is a finite disjoint union of semialgebraic connected real analytic submanifolds. Also the image of a semialgebraic set under a semialgebraic map is semialgebraic. Sources: Dmitri Zaitsev, *Formal and finite order equivalences*, paper_id=arXiv:0912.1869, arXiv id=0912.1869, Proposition 3.2 and Theorem 3.4 (Tarski-Seidenberg). Its Definition 3.1 defines semialgebraic by finite Boolean combinations of polynomial equalities/inequalities. Section 3 and its proof/citation boundary have been read; it states these as standard facts and refers their foundational proofs to Benedetti–Risler. No theorem about formal equivalences is imported. We use only these standard real-algebraic facts.

**NA.** For analytic f on a semialgebraic open U subset R^n, the following are equivalent: f satisfies a nonzero polynomial P(x,f(x))=0 on U; its graph is semialgebraic; at every point its formal Taylor series satisfies a nonzero polynomial relation; on each connected component there is at least one point with such an algebraic Taylor series. Source: G. Ishikawa and T. Yamashita, *Leibniz complexity of Nash functions on differentiations*, paper_id=arXiv:1509.08261v2, arXiv id=1509.08261, Lemma 2.2. The lemma's full statement and proof were read; equivalence of the first two conditions is identified there as standard, while the local-to-component implication is proved by analytic continuation and a finite product of polynomials. We use analytic semialgebraic graphs to obtain Nash coordinate functions. Polynomial identities of real analytic functions extend to their holomorphic germs.

**NE.** If V subset C^m is connected and open, H,H_1,...,H_K are holomorphic Nash functions on V, and exp(H)=product_(j=1)^K H_j^(mu_j) for real constants mu_j (with the locally chosen powers defining the identity), then H is constant. Source: Xiaojun Huang and Yuan Yuan, *Submanifolds of Hermitian symmetric spaces*, paper_id=arXiv:1410.3556v1, arXiv id=1410.3556, Lemma 2.2. The definition immediately before Lemma 2.1 and the complete proof of Lemma 2.2 have been read. The proof reduces to one algebraic variable and compares exponential growth near a pole with algebraic growth. We need only K=1, mu_1=1, so there is no ambiguity of powers and no hypothesis involving Hermitian metrics.

For completeness this special case has a short reconstruction. If H is nonconstant, restrict to a generic complex affine line where it remains nonconstant and where the polynomial relations remain nontrivial. The algebraic functions H and H_1 on that line extend as meromorphic functions on the compact normalization of their common finite algebraic covering of the Riemann sphere. The local identity implies dH_1/H_1=dH everywhere by meromorphic continuation. The nonconstant H has a pole on this compact surface. At a pole of H of order m>=1, dH has order m+1>=2, whereas the logarithmic derivative of a nonzero meromorphic H_1 has only simple poles: locally H_1=t^j v(t), v(0) nonzero, gives dH_1/H_1=j dt/t+dv/v. Contradiction. This also explains why real-variable phase identities may be used only after an algebraic analytic chart has been justified.

**SF.** The following classical spherical Bessel identities hold for integers n>=0 and, in the finite formula, every complex z!=0:
h_n(z)=exp(iz) sum_(m=0)^n i^(m-n-1) A_(n,m) z^(-m-1),
A_(n,m)=(n+m)!/[2^m m!(n-m)!].
For positive real z,
|h_n(z)|^2=z^-2 sum_(m=0)^n B_(n,m) z^(-2m),
B_(n,m)=(2m)!(n+m)!/[2^(2m)(m!)^2(n-m)!].
Also
j_n(z)=z^n/[2^(n+1)n!] integral_(-1)^1 exp(izt)(1-t^2)^n dt.
Sources: NIST Digital Library of Mathematical Functions, paper_id=DLMF-Ch10, arXiv id=not applicable; equation_ids=10.49.1, 10.49.6, 10.49.17, 10.49.18, 10.54.1. These are the unmodified spherical functions, not cylindrical or modified Bessel functions. The formula derivation notes on Sections 10.49(i),(iv) and 10.54 were read. The finite formula follows also from h_0=-i exp(iz)/z and the three-term spherical recurrence; multiplication by its conjugate gives the displayed positive sum. Rodrigues' formula and n integrations by parts give the integral identity. We use all formulas only on positive real arguments except their analytic interpretation in the finite expansion.

Standard direct-scattering facts also used: outgoing Helmholtz fields outside a ball admit spherical harmonic expansions and are uniquely determined by their full far fields (Rellich); solutions of the constant-coefficient Helmholtz equation are analytic and satisfy unique continuation on connected open sets; the outgoing Dirichlet problem for a bounded smooth obstacle with connected exterior is uniquely solvable. Precise outgoing asymptotic and uniqueness statements are, for example, Lemmas 2.5, 2.7 and Theorem 2.10 in Chandler-Wilde, Graham, Langdon and Spence, *Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering*, paper_id=doi:10.1017/S0962492912000037, arXiv id=not used. The hypotheses are k>0, a C^2 Helmholtz field, Sommerfeld radiation, and a connected Lipschitz exterior; the zero-far-field conclusion is vanishing there. We first apply Rellich outside a containing ball. Interior unique continuation then extends equality into any connected open region where both fields solve Helmholtz. Smooth physical Dirichlet fields have continuous zero boundary values. These statements require neither obstacle nor boundary connectedness separately.

# Lemma 1: extracting an algebraic analytic surface patch

## statement

Let A be a real analytic semialgebraic function on connected X=R^3 minus {0}, not identically zero. If a nonempty embedded C^1 two-dimensional surface S is contained in {A=0}, then some nonempty open subpatch of S is open in a two-dimensional analytic semialgebraic submanifold M of {A=0}. Near that patch M has real analytic local coordinates whose inverse coordinate functions are Nash.

## proof

The zero set is semialgebraic, so SA partitions it into finitely many analytic semialgebraic manifolds. No stratum has dimension three: a three-dimensional submanifold of R^3 is open, and A vanishing there would imply A=0 on all connected X by real analytic continuation. Each stratum is a countable union of compact subsets (choose a countable relatively compact coordinate cover and compact exhaustions). Choose a small closed coordinate disk K in S. It is a compact metric space, hence a Baire space, and the intersections of these countably many ambient compact subsets with K are closed and cover K. One has nonempty relative interior in K. It therefore contains an open surface subpatch S_0 inside one stratum. A stratum of dimension at most one cannot contain such a patch: the inclusion would place the two-dimensional tangent space of S_0 in a space of smaller dimension. Thus that stratum M has dimension two. The inclusion S_0 into M has invertible differential and hence is locally open by the inverse function theorem on C^1 manifolds.

Choose a linear projection from M to a tangent two-plane. Locally it is an analytic diffeomorphism. Shrink to small semialgebraic neighborhoods and take the component of its graph corresponding to this inverse; SA ensures the inverse graph and domain are semialgebraic. Restrict further to a small open coordinate ball. NA then makes each analytic inverse coordinate function Nash. All shrinking may be made inside S_0. No assertion that the original C^1 surface was globally semialgebraic or analytic is required. QED.

# Lemma 2: decaying rational radial amplitudes admit no plane-wave nodal surface

## statement

Let q(y)=P(y,|y|)/|y|^N with polynomial P and integer N>=0, and suppose q=O(1/|y|) uniformly at infinity. For any fixed k>0 and d in S^2, exp(ik y·d)+exp(ik|y|)q(y) has no embedded C^1 two-dimensional zero patch in R^3 minus {0}.

## proof

The function A(y)=|q(y)|^2-1 is real analytic and semialgebraic on X=R^3 minus {0}: the positive square root r=|y| is algebraic and semialgebraic, and real/imaginary polynomial coefficients and divisions by r preserve these properties. It is not identically zero because q tends to zero at infinity.

A putative zero patch S lies in {A=0}. By Lemma 1 it contains an open patch of a Nash surface M. On a small Nash coordinate ball in R^2, put z=y·d and r=|y|. Both z-r and q(y) are analytic algebraic functions of the coordinates. The zero equation is
exp(ik(z-r))=-q(y).
The two sides extend holomorphically to a small connected complex coordinate neighborhood. The real-open identity extends there, for example by the one-variable identity principle applied successively in each coordinate. Apply NE with H=ik(z-r) and H_1=-q. It gives z-r=b constant on that surface patch.

Since z<=r, b<=0. If b=0, y lies on the ray {t d:t>0}, which cannot contain a two-dimensional patch. Thus b=-s for s>0. The level surface r-z=s is the connected paraboloid
y=v+[(|v|^2-s^2)/(2s)]d, v in d-perp,
with r=(|v|^2+s^2)/(2s)>0.
Our surface patch is locally open in this smooth two-dimensional paraboloid by the same equal-dimension inverse function argument.

The nodal equation says q=-exp(-iks) on this open paraboloid patch. The restriction of q to the full paraboloid is real analytic, because r>=s/2 excludes its only possible denominator zero. Analytic continuation on the connected paraboloid makes q the same nonzero constant everywhere on it. Letting |v| tend to infinity gives r tending to infinity and q tending to zero, a contradiction. QED.

For an arbitrary center c, factor the nonzero constant exp(ik c·d) out of p_d(x) with y=x-c and replace q by exp(-ik c·d)q. This preserves its polynomial form and decay. This is an exact algebraic factorization in the proof; the incident field in the stated physical problem remains coefficient one.

# Lemma 3: multipoles and the far-field consequence

## statement

A finite outgoing multipole sum has the amplitude form and decay of Lemma 2. No nonempty original admissible obstacle can have a physical far field which, after multiplication by exp(ik theta·c), is a finite spherical harmonic sum about any c.

## proof

SF writes each h_l(kr) as exp(ikr) times a finite polynomial in r^-1. Since Y_lm(y/r)=H_lm(y)/r^l, a finite sum is exp(ikr)P(y,r)/r^N after taking a common denominator. For real r tending to infinity the spherical harmonics are bounded and each fixed outgoing Hankel function is O(1/r), uniformly in direction. Thus Lemma 2 applies. The zero finite sum causes no exception since p_d never vanishes.

Now suppose exp(ik theta·c)F_D(theta) has finite harmonic degree. The far field of h_l(k|x-c|)Y_lm((x-c)/|x-c|) is
[(-i)^(l+1)/k] exp(-ik theta·c)Y_lm(theta)
in the stated convention. This follows from |x-c|=|x|-theta·c+O(1/|x|) and the finite SF formula. Choose coefficients of a finite sum s_L to have exactly F_D. Rellich gives u_D^s=s_L outside a large ball. Unique continuation gives equality on G_D minus {c}: this set is connected, since removing one point from an open connected subset of R^3 leaves it path connected (perturb each polygonal path around the removed point inside a small ball).

Choose a smooth boundary patch of nonempty D which avoids c. The finite sum extends analytically through that patch. Taking limits from G_D gives p_d+s_L=0 there by the physical boundary condition. This contradicts the finite-sum no-surface theorem. QED.

# Lemma 4: exact same-incidence hostile limit

## statement

The fields U_L in part (3) of the final theorem have all properties there, including the stated majorant and compact C^infinity convergence.

## proof

Let A_n=(2n-1)!! with A_0=1. SF's positive modulus formula has last coefficient B_(n,n)=A_n^2, so for a>0
|h_n(a)|>=A_n/a^(n+1)>0.
SF's integral and the elementary beta integral yield
|j_n(a)|<=a^n/(2n+1)!!.
Indeed integral_(-1)^1(1-t^2)^n dt=2^(2n+1)(n!)^2/(2n+1)!.

In the finite Hankel polynomial, set m=n-j. Its coefficient obeys
A_(n,n-j)/A_n = [2^j n!(2n-j)!]/[(n-j)! j! (2n)!] <=1/j!.
The inequality follows by writing the ratio apart from 1/j! as product_(h=0)^(j-1) 2(n-h)/(2n-h), each factor at most one. Consequently
|h_n(s)| <= A_n s^(-n-1) sum_(j=0)^n s^j/j! <=exp(s)A_n/s^(n+1)
for positive s. Since |P_n(mu)|<=1 for -1<=mu<=1, the nth term in the outgoing series has absolute value at most
exp(S) a^(2n+1)/[s0^(n+1)A_n]
on s0<=s<=S. The ratio of successive displayed majorants is a^2/[s0(2n+1)] and tends to zero. Thus the outgoing series converges uniformly on every compact annulus, including an annulus across s=a.

Every finite summand solves Helmholtz on the punctured space. The uniform limit solves it distributionally. Interior elliptic regularity and derivative estimates upgrade convergence to C^infinity on smaller compact annuli. One direct justification is to lift every real and imaginary Helmholtz tail v(x) to exp(kt)v(x), harmonic in four dimensions; Poisson-kernel derivative estimates on slightly larger compact neighborhoods bound all derivatives by the supremum norm of the tail. This also proves analyticity of the limit.

It remains essential to check the radiation condition for the infinite limit, rather than exchange it without justification. Fix s0>0. Positivity of the absolute coefficient polynomial in SF shows, for s>=s0,
|h_n(s)| <=exp(s0)A_n/[s s0^n],
|(d/ds-i)h_n(s)| <=(n+1)exp(s0)A_n/[s^2 s0^n].
Combining these with the bounds for j_n(a) and 1/h_n(a) makes the sums of the coefficients on the right finite, because their successive ratios are eventually O(1/n), even with the factor n+1. Therefore the infinite scattered sum is O(1/s), and its radial derivative minus i times itself is O(1/s^2), uniformly in direction. In physical radius this is Sommerfeld at the original k.

The plane-wave Legendre expansion is
exp(is mu)=sum_(n=0)^infinity (2n+1)i^n j_n(s)P_n(mu).
It follows by orthogonal projection of exp(is mu), Rodrigues' formula and integration by parts; the j_n bound gives absolute uniform convergence for s in bounded intervals, so the expansion agrees pointwise with the plane wave. At s=a each outgoing summand in U cancels exactly the corresponding incident term. Hence U=0 on the complete sphere |x|=a/k. The series is smooth across that sphere and solves Helmholtz throughout its punctured-space domain. Exterior outgoing Dirichlet uniqueness identifies it there with the physical sound-soft sphere field.

Each U_L is a finite outgoing multipole correction to the same coefficient-one p_d and hence has no C^1 nodal surface by Lemma 3. The limit does have the complete nodal sphere. This proves the stated hostile test exactly, not by residual sampling. QED.

# Scope, failed extension, and reproducibility

The new implication is finite rational radial amplitude plus physical plane incidence implies no nodal surface. It is not merely the earlier one-complex-source calculation: it allows all angular multipoles of any finite order at one real center and yields a constraint on the entire far field of every physical nonempty obstacle.

The first false extension would be: because every finite outgoing truncation lacks a zero surface, a smooth limit also lacks one. Lemma 4 is an exact counterexample to that extension while keeping the same incident plane wave and exact outgoing Helmholtz equations. No boundary error, however small in all finite derivative norms, is promoted to an exact collision.

The remaining original obstruction is the compatibility of two distinct full boundaries for an infinite outgoing field. The theorem neither excludes that possibility nor realizes it. Nothing here asserts finite angular support for a general physical field.

Reproduce the proof from the explicit SF identities and majorant. Local primary PDFs/text are downloads/relay001/continuation_001/{1410.3556,0912.1869,1509.08261}.{pdf,txt}. The NIST formulas are at https://dlmf.nist.gov/10.49 and https://dlmf.nist.gov/10.54. This candidate contains symbolic exact arguments only, not a numerical certificate.

# Main theorem: complete standalone scoped claim

## statement
Fix any real k>0 and d in S^2, retaining the incident field p_d(x)=exp(ik x·d) with coefficient one.

(1) Let c in R^3, y=x-c, r=|y|, let N be a nonnegative integer, and let P(y_1,y_2,y_3,r) be a complex polynomial. Suppose q(y)=P(y,|y|)/|y|^N is O(|y|^-1) uniformly as |y| tends to infinity. Then p_d(x)+exp(ik|x-c|)q(x-c) cannot vanish identically on any nonempty embedded C^1 two-dimensional surface patch disjoint from c.

(2) In particular, p_d plus an arbitrary finite sum of outgoing spherical multipoles h_l^(1)(k|x-c|)Y_lm((x-c)/|x-c|) has no such nodal surface patch. Consequently, for every nonempty bounded open C^infinity sound-soft obstacle D with connected exterior, with neither D nor its boundary required to be connected, its physical plane-wave far field F_D satisfies: for every c in R^3, exp(ik theta·c)F_D(theta) has nonzero spherical harmonic coefficients in infinitely many degrees. Here the far field convention is u_D^s(r theta)=exp(ikr)F_D(theta)/r+O(r^-2); multiplying this convention by one fixed nonzero scalar does not change the assertion.

(3) This finite-sum exclusion does not pass to smooth limits, even with the same coefficient-one plane wave and exact outgoing Helmholtz scattered fields. More precisely, for every a>0, put s=k|x|, mu=x·d/|x|, and
U_L(x)=exp(ikx·d)-sum_(n=0)^L (2n+1)i^n [j_n(a)/h_n^(1)(a)] h_n^(1)(s) P_n(mu).
Each U_L solves Helmholtz on R^3 minus {0}, has the required incident wave and an outgoing scattered field, and has no embedded C^1 two-dimensional nodal patch there. Yet U_L converges in C^infinity on every compact subset of R^3 minus {0} to an exact Helmholtz field U. The scattered part of U is outgoing, U=0 on |x|=a/k, and the restriction of U to that sphere's exterior is its physical sound-soft total field. For each annulus 0<s0<=s<=S, the absolute value of its nth outgoing term is at most
exp(S) a^(2n+1)/[s0^(n+1)(2n-1)!!],
with (-1)!!=1. Thus the asserted convergence is exact and does not rely on numerical truncation evidence.

These are scoped realization and approximation statements. They do not prove original alternative A or construct a pair for original alternative B. General infinite outgoing expansions, multiple centers, and the compatibility of two distinct complete sound-soft boundaries remain outside the no-surface exclusion.

## proof

Lemma 2 and its exact center translation prove (1). Lemma 3 proves (2), with all original physical admissibility conditions retained for that necessary-condition corollary. Lemma 4 proves every assertion in (3). The final scope boundary follows from the explicit finite-amplitude hypotheses and the exact hostile limit. This completes this standalone scoped problem, while leaving the original full alternatives unresolved.



Use AGENTS.md to verify the above proof for the statement.