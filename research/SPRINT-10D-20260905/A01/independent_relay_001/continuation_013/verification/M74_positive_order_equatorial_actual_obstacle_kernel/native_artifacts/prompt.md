Run_id: 20260909T072120Z_1d2715097039. Statement: # Hemisphere spectral support and whole bounded zero boundaries

Date: 2026-09-09. Device A, bounded author-side research. Required preset: Astra / ultra. The orchestration context required this preset; this worker has not independently audited the backend identity. No Device B, additional native verifier, nested team, goal, Git, or publishing operation was used.

## Assigned question: unresolved in its stated generality

Fix the original k > 0. Let g be a nonzero complex distribution on S^2, acting complex-linearly, with support in {omega dot v >= a}, where |v|=1 and a>0. Set W_g(x)=g(exp(i k x dot omega)). Can W_g vanish on the entire boundary of a nonempty bounded C-infinity domain?

This packet does not prove impossibility or give a counterexample under that strict-hemisphere hypothesis. In particular it does not settle the case of arbitrary Dirichlet multiplicity, or the general finite-measure/finite-atomic cases. It proves the following exact condition tests.

## T1. Closed-hemisphere distributions admit whole analytic zero boundaries

Put N=100. In the equatorial chart

    omega(s,phi)=(sqrt(1-s^2) cos(phi), sqrt(1-s^2) sin(phi), s),

define the finite-order distribution

    g_N(psi) = (1/(2pi)) integral_0^{2pi}
        sum_{m=0}^N [partial_s^{2m} psi(omega(s,phi))]_{s=0}/(2m+1)! dphi.

This definition only uses derivatives at s=0, so no chart choice at the poles occurs. The distribution has mass one, support exactly the equator {omega_3=0}, and is not a finite complex measure. In particular its support lies in a closed hemisphere, but in no strict hemisphere.

Its entire Helmholtz field W_N=W_{g_N} is real on R^3. There exist two real-analytic radial graphs

    |t_j(theta)-j pi|<1/4,    W_N((t_j(theta)/k)theta)=0, j=1,2,

bounding nested bounded analytic star-shaped domains O_1 and O_2 with connected exteriors. W_N is strictly negative in O_2 minus closure(O_1). These are complete zero boundaries, not local zero patches.

## T2. The same construction gives a precise actual geometric kernel test

For the physical sound-soft far-field operators at this same k, extended linearly to angular distributions,

    ker_{D'(S^2)}(F_{O_1}-F_{O_2}) = span_C{g_N},
    ker_{finite complex measures}(F_{O_1}-F_{O_2}) = {0}.

Thus actual analytic obstacle pairs can have a closed-hemisphere-supported distributional difference-kernel vector of positive order, while no nonzero finite measure lies in that kernel. Every coefficient-one plane wave, in every direction d, distinguishes these particular obstacles. This is not an original equal-data counterpair.

## Reusable facts, not new terminal successes

1. A whole zero boundary at a one-dimensional Dirichlet eigenspace forces W_g to have constant real phase and supp(g) to be antipodally symmetric. It excludes strict-hemisphere distributions. For finite measures it also excludes closed-hemisphere support, since the remaining equatorial measure gives a field independent of x dot v.
2. Every fixed bounded Dirichlet eigenspace has zero compressed momentum. Strictly positive directional plane-wave spectrum does not imply nonnegative momentum on an arbitrary bounded region: an exact two-atom example below has negative momentum throughout a ball.
3. Strict-hemisphere finite measures can have smooth local zero patches: exp(i k a z) sin(k sqrt(1-a^2) x), 0<a<1, has whole zero planes. The bounded-whole-boundary condition cannot be replaced by a local zero patch.

## Original-target limitation

An entire W_g and a physical exterior total field U_D^g are different objects. Equality of two obstacle far fields yields a Dirichlet eigenfunction by restricting U_D^g to a bounded difference region; it does not make that physical total field an entire strict-hemisphere wave. Even if the assigned strict-hemisphere conjecture were proved, that missing extension would remain. In fact an entire Helmholtz extension of a coefficient-one physical total field agreeing on the whole connected exterior would make its scattered difference an entire outgoing field, hence zero, contradicting the nonvanishing plane wave on the obstacle boundary. This packet gives no new exclusion of delta_d from every original difference kernel.

The complete proof, failed implications, source-reading scope, execution record, and resumable state accompany this statement. All claims remain author-side candidates until separately checked by the controller; no native verification is claimed.
. Proof:
# Complete author proofs of the scoped assertions

## 0. Definitions and standard inputs

Let L=Delta+k^2, k>0 fixed. All angular distributions act complex-linearly. A compact-manifold distribution has finite order, so W_g and all x derivatives are well defined; the same formula is holomorphic for x in C^3, solves LW_g=0, and has at most polynomial growth on real space. Fourier transformation is injective on compactly supported distributions. Applying it to the pushforward of g under omega -> k omega proves W_g=0 => g=0.

Other standard inputs used below are the Cauchy coefficient estimate for a holomorphic function, the real-analytic implicit function theorem, Green's identity, unique continuation for Helmholtz solutions, smooth Dirichlet eigenfunction regularity on smooth bounded domains, and existence/uniqueness of the outgoing exterior Dirichlet problem for a smooth bounded obstacle with connected exterior. An entire outgoing Helmholtz solution is zero: the imaginary part of Green's identity on balls gives zero flux, the outgoing far-field expansion gives k times the squared far-field norm, and Rellich plus continuation finishes. Public source reading and exact imported scope are in PUBLIC_SOURCES.md. The novel bounds and constructions here do not invoke an unproved hemisphere theorem.

## 1. An exact equatorial distribution and its analytic generating function

Use the chart omega(s,phi) from STATEMENT.md for |s|<1. Define g_N by that finite derivative formula, with N=100. It is a well-defined distribution of order at most 200, since it evaluates finitely many derivatives on a compact coordinate circle. Its value on the constant one is one. It is invariant under the antipodal map: in the chart that map is (s,phi) -> (-s,phi+pi), and all derivative orders used are even. It is real on real tests. These two properties show that W_N is real for real x.

Write rho=sqrt(x_1^2+x_2^2) and z=x_3. Define

    A(s,x)=exp(i k z s) J_0(k rho sqrt(1-s^2)).                 (1)

The Bessel expression is an entire function of s. Precisely, define it by the everywhere convergent series

    J_0(k rho sqrt(1-s^2))
      = sum_{ell=0}^infty (-k^2 rho^2(1-s^2)/4)^ell/(ell!)^2.

Thus (1) has no square-root branch singularity. For real |s|<1, expansion of the exponential in its absolutely convergent series and elementary integration over phi give

    A(s,x)=(1/(2pi)) integral_0^{2pi} exp(i k x dot omega(s,phi)) dphi.

The same identity holds for any complex s after choosing either square root in the integral: replacing the square root by its negative is a shift of phi by pi. The integral value and all x derivatives are single valued. Differentiation at s=0 proves

    W_N(x)=sum_{m=0}^N partial_s^{2m} A(0,x)/(2m+1)!.        (2)

Each summand solves LW=0 by differentiating the real-s plane-wave identity. Hence (2) is an exact entire Helmholtz solution, not a numerical approximation identified with a different function.

Equal-area sphere coordinates give

    (1/2) integral_{-1}^1 A(s,x) ds
      = (1/(4pi)) integral_{S^2} exp(i k x dot omega) dS
      = J(k|x|),    J(t)=sin(t)/t, J(0)=1.                  (3)

The last equality follows by aligning the polar axis with x and integrating exp(i k |x| s). Integrating the Taylor polynomial of A of degree 200 over [-1,1] with weight 1/2 gives exactly (2); odd powers integrate to zero.

## 2. Explicit Cauchy error bounds on the ball containing two zero surfaces

Take R=(2pi+1)/k. For |s|=2 choose b with b^2=1-s^2 and let q=(b cos(phi),b sin(phi),s). Then

    |b|<=sqrt(5), |q|<=3,
    |exp(i k x dot q)| <= exp(k(sqrt(5) rho+2|z|)) <= exp(3k|x|).

The last step is Cauchy-Schwarz in (rho,|z|), since 5+4=9. The integral formula therefore gives, uniformly for real |x|<=R and complex |s|=2,

    |A(s,x)| <= M=exp(3kR),    |grad_x A(s,x)| <= 3kM.      (4)

Here and throughout, the gradient bound is the Euclidean norm of the complex vector. Since pi<4, kR<9, so

    M<e^27<3^27<2^44.                                     (5)

For the last rational inequality, 3^5=243<256=2^8 gives 3^25<2^40, and 3^2<2^4. The elementary series for e gives e<3.

Let A(s,x)=sum_{n>=0}a_n(x)s^n. The Cauchy integral formula and (4) give

    |a_n(x)|<=M 2^{-n}, |grad a_n(x)|<=3kM 2^{-n}.

On |s|<=1, the degree-200 Taylor tail and its x gradient are bounded by M 2^{-200} and 3kM 2^{-200}. Integrating in (3) and using (2) yields the strict bounds

    sup_{|x|<=R}|W_N(x)-J(k|x|)| < 2^{-156} < 1/160,
    sup_{|x|<=R}k^{-1}|grad W_N(x)-grad J(k|x|)|
        < 3*2^{-156} < 2^{-154} < 1/40.                    (6)

All inequalities concern the specific finite N=100 formula. No evaluation of a high derivative or limiting choice of N is needed.

## 3. Two whole analytic zero boundaries and a negative annulus

For j=1,2 and t=j pi+s, |s|<=1/4,

    J'(t)=(-1)^j [t cos(s)-sin(s)]/t^2.

Using 3<pi<4, cos(s)>=31/32 and |sin(s)|<=1/4, the bracket is positive. The lower bounds for |J'| are 309/2312 for j=1 and 681/8712 for j=2, each greater than 1/20. In detail, substitute t>=11/4 and t<=17/4 for j=1, and t>=23/4 and t<=33/4 for j=2 into the positive numerator and squared denominator respectively. These bounds do not approximate pi numerically.

Since J(j pi)=0, its values at the two collar endpoints have opposite signs with absolute value greater than 1/80. For each unit theta, (6) gives the same endpoint signs for W_N(t theta/k). Its derivative in t has the sign (-1)^j and magnitude greater than 1/40 throughout the collar. The intermediate value theorem and strict monotonicity give a unique root t_j(theta) in that collar.

The function W_N is real analytic. The radial derivative at each root is nonzero, so the real-analytic implicit function theorem gives analytic t_j in each sphere chart. The uniqueness just proved makes the local graphs agree globally. Their radii are positive and their collars disjoint. The radial graphs are embedded analytic spheres bounding the open radial domains O_j, including the origin. These domains are bounded, nested, distinct and star-shaped. Their exterior is connected by radial paths to a sufficiently large sphere. Their entire boundaries are exactly the displayed graphs, and W_N is zero on each.

Within the collar of the first root, W_N is negative after that root; within the second collar it is negative before that root. In the intervening interval [pi+1/4,2pi-1/4],

    J(t)<0, |J(t)|>=sin(1/4)/(2pi)>1/40,

because sin(1/4)>=1/4-(1/4)^3/6>1/5 and 2pi<8. Equation (6) makes W_N negative there as well. Thus W_N<0 throughout the connected smooth annulus E=O_2 minus closure(O_1). This proves the whole-boundary part of T1.

## 4. The support is exactly equatorial, and this is not a measure

Clearly supp(g_N) is contained in the equator. Let chi be a smooth cutoff in one real variable, supported in (-1,1), equal to one near zero. In a small equatorial chart choose a nonzero nonnegative smooth phi cutoff eta. For small epsilon>0, use the test

    psi_epsilon(omega(s,phi))=s^{200} chi(s/epsilon) eta(phi),

extended smoothly by zero outside that chart. Its s derivatives at zero of order below 200 vanish; the order-200 derivative is 200! eta(phi). Consequently

    g_N(psi_epsilon)=(1/(201*2pi)) integral eta(phi)dphi >0,

independently of epsilon. But ||psi_epsilon||_infinity tends to zero, at rate at most a constant times epsilon^{200}. A finite complex measure would have its absolute action bounded by its total variation times that sup norm, a contradiction. In fact every derivative of psi_epsilon of order at most 199 tends uniformly to zero (the worst power is epsilon), so this test proves the distribution has order exactly 200. Thus g_N is not a measure. The same tests in every nonempty equatorial arc show every equatorial point lies in its support. In particular this example cannot be put into any strict hemisphere, since that support contains antipodal pairs.

## 5. The actual geometric difference kernel is exactly one dimensional

For an arbitrary angular distribution h, let v_h=W_h and let U_j^h=v_h+u_j^{s,h} be the physical sound-soft solution exterior to O_j. Its existence follows from applying the standard exterior Dirichlet solver to the smooth trace -v_h; its scattered part is outgoing. Angular differentiation and superposition commute with this continuous linear solution map, so the far field is F_{O_j}h in the distributional extension.

Suppose (F_{O_1}-F_{O_2})h=0. Rellich and continuation give U_1^h=U_2^h outside O_2. Thus U_1^h vanishes on both complete boundaries of E: the inner one by its own boundary condition, and the outer one by equality and the trace of U_2^h. Hence its restriction lies in the k^2 Dirichlet eigenspace on E.

This restriction is injective in h. If it is zero, continuation on the connected exterior of O_1 gives U_1^h=0 there. The entire v_h then agrees with the negative outgoing scattered field outside O_1. It is entire and outgoing outside a ball, so it is zero by the standard fact in section 0; Fourier uniqueness gives h=0.

Set w=-W_N on E. We proved w>0 in E, w=0 on its boundary, and Lw=0. Its gradient is nonzero on the boundary by the radial derivative bounds. If phi is any Dirichlet eigenfunction on E at k^2, smooth elliptic regularity gives smoothness to the boundary. Since w is a boundary defining function, phi/w extends smoothly across the boundary in each chart. This follows directly from the formula f(y,t)=t integral_0^1 partial_t f(y,rt)dr for a smooth f vanishing at t=0, with t=w.

Writing h_0=phi/w and subtracting h_0 Lw=0 from L(wh_0)=0 gives div(w^2 grad h_0)=0. Multiply by conjugate(h_0), integrate over E, and use w=0 and smoothness to remove the boundary term. The real part gives integral_E w^2 |grad h_0|^2=0. Connectedness implies h_0 is constant. The eigenspace is therefore span_C{W_N|E}.

The injective map above bounds the distributional difference kernel dimension by one. It contains g_N: W_N itself has zero scattered field for either obstacle, because it is entire and vanishes on both boundaries. The exterior uniqueness theorem identifies this with the physical solution for that incidence. As g_N(1)=1, it is nonzero. This proves the first identity in T2. Section 4 proves that its span has zero intersection with the finite complex measures, establishing the second. In particular delta_d is not in that kernel for any d. This conclusion concerns these constructed obstacles only.

## 6. Reusable simple-eigenspace exclusion

Suppose W_g=0 on the whole boundary of a nonempty bounded smooth domain Omega and its k^2 eigenspace has complex dimension one. The restriction is nonzero by continuation and Fourier uniqueness. Since the Dirichlet Laplacian is real, choose a real nonzero eigenfunction phi spanning this space. For a nonzero constant c, W_g=c phi in Omega. The entire real-analytic function Im(W_g/c) is zero in Omega and hence everywhere. Define the antilinear involution J_ang by

    (J_ang g)(psi)=conjugate(g(conjugate(psi(-omega)))).

One checks W_{J_ang g}=conjugate(W_g) for real x. Fourier uniqueness implies J_ang(g/c)=g/c. Thus supp(g) is antipodally symmetric. It cannot be nonempty and contained in {omega dot v>=a>0}.

For a finite measure supported in a closed hemisphere, the same argument leaves support in the equator omega dot v=0. Such a measure gives W_g(y+t v)=W_g(y), since the exponent is independent of t on its support. A nonempty bounded domain cannot have its whole boundary in the zero set of such a nonzero field: take any line through an interior point parallel to v. Its bounded component inside the domain has endpoints on the boundary, so invariance forces the interior value to be zero. This holds at every interior point, contradicting continuation. This closed-hemisphere measure extension does not hold for general distributions: derivatives transverse to the equator invalidate the invariance step, exactly as sections 1-4 show.

## 7. Compressed momentum and an exact countertest of the missing positivity step

Let E_k(Omega) be any fixed Dirichlet eigenspace in a smooth bounded domain, and u,w in that space. Multiplication by x_v=x dot v preserves zero boundary trace, so self-adjointness of the Dirichlet Laplacian and the identity

    -Delta(x_v w)=k^2 x_v w-2 partial_v w

give integral_Omega conjugate(u) partial_v w=0. Therefore the compression of -i partial_v to this eigenspace is zero. No simplicity was used.

Positive global directional spectrum does not give positivity of the corresponding quadratic expression after spatial restriction. Set

    v=e_3, omega_1=e_3, omega_2=(sqrt(3)/2,0,1/2),
    g=delta_{omega_1}-(3/2)delta_{omega_2}.

Both directions obey omega dot v>=1/2. Direct expansion gives the local current

    J_v(x)=Im(conjugate(W_g) partial_v W_g)
          =k[17/8-(9/4)cos(k(omega_1-omega_2) dot x)].       (7)

The direction difference has length one. If |x|<=1/(4k), then cos of the displayed phase is at least 1-(1/4)^2/2=31/32. Thus J_v(x)<=-7k/128<0 throughout that ball, and its integral there is negative. For a positive measure version, replace the coefficient -3/2 by +3/2 and center the ball at x_0 with k(omega_1-omega_2) dot x_0=pi; equation (7) in x-x_0 follows. This is an exact two-atom test of the asserted local positivity, not a counterexample to the strict-hemisphere whole-boundary question: this ball is not a Dirichlet zero domain of W_g.

Finally, for any 0<a<1,

    exp(i k a z) sin(k sqrt(1-a^2) x)

is a two-plane-wave Helmholtz field whose directions have third coordinate a. It vanishes on entire planes x=n pi/(k sqrt(1-a^2)), including smooth local zero patches. Those planes cannot supply the complete boundary of a bounded domain, because the field is invariant in modulus along z lines. This distinguishes the assigned whole-boundary hypothesis from a local boundary patch.

## 8. What remains unresolved, and why the physical total field is not supplied

The strict-hemisphere case at arbitrary Dirichlet multiplicity remains unresolved here. Section 7 disproves an intermediate local positivity implication; it neither disproves nor proves the assigned conjunction of positive spectral support and whole zero boundary. The common-factor/Laurent-polynomial idea recorded in FAILED_ATTEMPTS.md has not supplied the missing implication.

Nor would a proof of the assigned statement finish the original inverse problem. The difference-region field is a restriction of a physical exterior total field U_D^g, not necessarily of the entire incident W_g. In the original coefficient-one case, suppose an entire Helmholtz T agreed with U_D on the connected exterior. Then T-p_d would be entire and outgoing there; it would be zero by section 0. Consequently T=p_d, incompatible with U_D=0 on the nonempty boundary because p_d never vanishes. Even an entire continuation agreeing first on an exterior open piece would yield that contradiction by continuation. Thus simply postulating such an extension cannot be an unproved harmless regularity step. Our constructed g_N avoids this issue precisely because its incidence itself has complete zero boundaries and zero scattered part; its spectrum is not delta_d.


# Complete accompanying file: PUBLIC_SOURCES.md

```text
# Public-source provenance and actual reading scope

All searches were public web searches on 2026-09-09. No private project histories were sought. Before this research, ORIGINAL_PROBLEM.md was read in full and INITIAL_JUDGEMENT.md saved; only then were the explicitly authorized continuation_012 physical_distribution_kernel/STATEMENT.md and PROOF.md read in full.

## Primary author source with the complete relevant proof read

David Colton, *Inverse Acoustic and Electromagnetic Scattering Theory*, Inside Out: Inverse Problems, MSRI Publications 47 (2003), pp. 67-110. Author chapter hosted by the publisher institute:

https://library.slmath.org/books/Book47/files/colton.pdf

Downloaded to sources/colton_slmath.pdf; extracted with the already installed pdftotext to sources/colton_slmath.txt. Theorem 3.2 and its entire proof on printed page 81 (PDF page 15, zero-based page 14; extracted text lines 714-741) were read. Scope: for L2 Herglotz densities, failure of injectivity of a single sound-soft far-field operator is equivalent to an entire incident Herglotz wave having zero full boundary trace; the adjoint/reciprocity identity supplies dense-range equivalence. It does not prove angular support restrictions, distribution regularity, or fixed-single-incidence uniqueness. The distributional and nested-pair arguments in this packet are written separately.

## Additional author source inspected

David Colton and Rainer Kress, *Inverse Scattering*, Goettingen preprint 2009-16:

https://num.math.uni-goettingen.de/bibi/preprintserie/preprints/kress/colton-kress-2009.pdf

The web tool retrieved the 58-page PDF. The source's geometric setup, Helmholtz representation, analytic continuation discussion, Theorem 2.1 far-field expansion proof, Lemma 2.2 Rellich proof, and Corollary 2.3 proof were read in the returned text (printed pp. 3, 6-8). Its Rellich proof uses the preceding Atkinson-Wilcox expansion; that expansion is a stated standard dependency there, not reconstructed in this lane. Theorem 5.1 was located in search text, but no claim is made to have read a full proof of that theorem in this source. The separate 2003 chapter supplied the full proof actually read.

## Retrieval failure / scope check, not a mathematical premise

D. Russell Luke and Roland Potthast, *Image processing for limited aperture inverse acoustic obstacle scattering*, PIMS-03-12 (received 10 June 2003):

https://citeseerx.ist.psu.edu/document?doi=3145708e740eca8818b62ac84b5230199dbc6268&repid=rep1&type=pdf

Search returned Lemma 2.1 and part of its proof. The lemma explicitly assumes k^2 is not a Dirichlet eigenvalue. Opening the PDF failed with a redirect/fetch error. No complete-proof reading or support theorem from this source is claimed. This failure is missing access, not evidence against the lemma.

## Search scope and discarded leads

Searches included: Herglotz limited-aperture injectivity and Dirichlet eigenvalues; Helmholtz hemisphere support and nodal domains; unidirectional Helmholtz nodal sets; common nodal Dirichlet eigenfunctions; exponential-polynomial compact nodal components; positive frequencies and nodal sets; author copies of the Colton and Luke-Potthast proofs. These searches did not supply an applicable primary theorem proving the strict-hemisphere assertion.

Other inspected search-result leads included *Free boundary methods and non-scattering phenomena* (https://pmc.ncbi.nlm.nih.gov/articles/PMC8550458/) and Vogelius-Xiao, *Finiteness results concerning non-scattering wave numbers* (https://sites.math.rutgers.edu/~vogelius/papers/46pp.pdf). They concern approximation or penetrable-medium non-scattering and were not used as premises. No complete-proof reading of those papers is claimed.

The exact equatorial Taylor-jet construction, its Cauchy bounds, and the two-atom restricted-current calculation are fresh author calculations in PROOF.md. Their global novelty has not been established. They use elementary Bessel integral/series identities proved directly there. Classical Fourier injectivity, Cauchy estimates, analytic implicit-function theory, elliptic regularity and exterior solvability are identified standard inputs, not claimed as newly formalized results.

```


# Complete accompanying file: check_exact_bounds.py

```python
"""Exact rational checks for the written bounds, not a proof verifier.

No angular derivative, scattering solution, or floating-point residual is used.
The script supplements the analytic argument in PROOF.md.
"""
from fractions import Fraction as Q

checks = {
    "3^27 < 2^44": 3**27 < 2**44,
    "field tail < 1/160": Q(1, 2**156) < Q(1, 160),
    "gradient tail < 2^-154": Q(3, 2**156) < Q(1, 2**154),
    "gradient tail < 1/40": Q(1, 2**154) < Q(1, 40),
    "first collar derivative > 1/20": Q(309, 2312) > Q(1, 20),
    "second collar derivative > 1/20": Q(681, 8712) > Q(1, 20),
    "sin(1/4) lower bound > 1/5": Q(1, 4)-Q(1, 4)**3/6 > Q(1, 5),
    "negative current bound": Q(17, 8)-Q(9, 4)*Q(31, 32) == -Q(7, 128),
    "collar 1 lower bound derived": ((Q(11, 4)*Q(31, 32)-Q(1, 4))/Q(17, 4)**2) == Q(309, 2312),
    "collar 2 lower bound derived": ((Q(23, 4)*Q(31, 32)-Q(1, 4))/Q(33, 4)**2) == Q(681, 8712),
}
for name, ok in checks.items():
    print(f"{name}: {ok}")
assert all(checks.values())
print("All exact arithmetic checks succeeded. No native proof verification claimed.")

```


# Fresh complete verification boundary

Check the ENTIRE submitted finite statement and complete proof, including T1/T2 and all three explicitly reusable facts; not just the easy local backflow calculation. The assigned strict-hemisphere question and the original fixed-plane conjecture are explicitly UNRESOLVED, not omitted parts of a claimed proof. Audit the angular distribution, exact order/non-measure test, real entire Helmholtz property, all Cauchy coefficients and derivatives, the fixed N=100 constants, both whole analytic radial boundaries and the entire negative annulus. Reconstruct the distributional physical far-field operator, exact kernel injection, complex eigenspace simplicity and zero finite-measure kernel; do not replace full boundaries or infinite-dimensional scattering by finite arithmetic. Check general-distribution versus finite-measure hypotheses and the complex-linear/antipodal conventions. The old M70 proof informed the author, but all proof steps used for this particular smooth nested pair must be reconstructed from this complete packet or exactly read primary sources. Read every cited theorem with its definitions and complete relevant proof before relying on it. Preserve original author claims as claims until checked. Local numerical/rational output is not a PDE certificate. Do not infer original uniqueness or a plane-wave counterpair from this example, and do not infer a strict-hemisphere counterexample from equatorial support. No new Lean claim is made. Use actual native Astra/ultra for every model role, existing tools/runtime only, no install/upgrade/buy/redeem/paid API/model downgrade/B/Goal/Git/publish/merge changes. Preserve all unsuccessful checks. Exclude any runtime-owned still-writing log from a noncyclic manifest explicitly instead of manufacturing an all-match checksum on a live log. Save the full final reports and actual source/statement checks for controller inspection.


Use AGENTS.md to verify the above proof for the statement.