# Optional actual support-cost test for the SAME near-annular design

AUTHOR_RESEARCH, not yet delivered or verified. This is a different proposed obstruction within the current concrete E2 design, not a finite-mode numerical search, a new whole-goal controller, or an assumption of analytic continuation through common solids. The decisive continuation is to be CONSTRUCTED with an infinite-series bound before any solid is filled. The lead may reject it on its first actual failure or use a better justified path. It is secondary to the planar finite-ball test.

## Proposed payoff

For the dimensionless shell A0=B1, outer radius2+epsilon P2+epsilon^2 H4, the exact xy eigenfunctions may extend homogeneously to every radius

    1<r<R_epsilon,  R_epsilon=c/sqrt(epsilon),

with some fixed positive c for all sufficiently small positive epsilon. If proved, then for the actually scaled shell at original k there is NO T=0 for any admissible common C whose entire closure is contained in |x|<L_epsilon R_epsilon. This would exclude ALL finite common shapes in that controlled support, not just balls or the trial aperture. It would force a growing spatial cost as the shell deformation tends to zero. It would not exclude C farther away at a fixed epsilon, supply a lower bound for small nonzero T, or solve original uniqueness. The constant c is a mathematically specified analytic-parameter radius, not a numerical certificate yet.

## 1. Analytic parameter data at the fixed inner sphere

Use the COMPLETE analytic spectral projection in the D4 standard isotypic component. Its rank2 branch is analytic through epsilon=0 even though the z branch meets it there: restrict by the fixed finite-group isotypic projector before the contour reduction. Choose analytic real-for-real-epsilon basis e_x(epsilon),e_y(epsilon), starting from the radial l=1 x,y modes; an analytic nonzero scalar normalization or the projected base vectors suffices. The inner sphere remains FIXED and the diffeomorphism is identity in its collar.

The inward-shell normal/Cauchy data

    g_i(epsilon,n)=partial_r e_i(epsilon,1,n)

should be analytic as L²(S²)-valued functions in a complex disk |epsilon|<rho. Prove this, rather than using only smooth dependence: the pulled-back coefficients and eigenprojection are analytic, uniform local/boundary elliptic estimates in the fixed inner collar upgrade the analytic H1 family to an analytic H2/normal-trace family. A slightly smaller closed parameter disk then gives a Cauchy bound for its Taylor coefficients

    g_i(epsilon)=sum_(n>=0) epsilon^n g_(i,n),
    ||g_(i,n)||_L² <= C rho^(-n).

Do not require a global analytic eigenfield in space at this step. The original actual full eigenvalue lambda_xy(epsilon) is also analytic and remains in a compact neighborhood of lambda_*.

## 2. A potentially decisive exact graded angular bound

Claim to prove: every g_(i,n) has spherical-harmonic degree at most2n+1. These are individual EXACT parameter coefficients, not a truncation of the physical field.

At order0 the degree is1. Let e_(i,n) denote the Eulerian parameter derivatives on the unperturbed annulus, with the usual Taylor factorial normalization. Their interior equations are

    (-Delta-lambda_*)e_(i,n)
       = sum_(j=1..n) lambda_j e_(i,n-j).

The inner Dirichlet data are zero. Expanding the exact outer zero trace at r=2+epsilon P2+epsilon² H4, the order-n boundary value is a sum of radial derivatives of earlier e_(i,j) multiplied by products of P2 (degree2, parameter weight1) and H4 (degree4, weight2). Thus every such term has angular degree at most2(n-j)+(2j+1)=2n+1. Radial derivatives preserve angular degree. The source has no higher angular modes by induction.

For l>2n+1, the radial coefficient would solve the homogeneous unperturbed Dirichlet equation with zero values at1,2. The COMPLETE spectral isolation says lambda_* is resonant only in l=1, so those high coefficients vanish. Any analytic basis gauge mixes only the l=1 homogeneous ambiguity at this order and does not create high angular modes. Hence the normal trace has the claimed bound.

The delicate point is making the Eulerian derivative/boundary Taylor induction rigorous without assuming the very extension being proved. Use finite smooth shape jets from the pulled-back eigenfunction and its inner collar; derive the finite-order boundary equations via the chain rule. The coefficient functions on the base closed annulus are well-defined smooth shape derivatives. No convergent spatial Taylor expansion across the outer wall is presumed for the original field.

## 3. Infinite radial continuation with an actual convergence estimate

Let f_l(r,lambda) be the radial IVP solution of

 f_l''+2 f_l'/r+[lambda-l(l+1)/r²]f_l=0,
 f_l(1,lambda)=0, f_l'(1,lambda)=1.

This IVP has no spectral denominator. With t=log r, f_l=e^(-t/2)v_l and a=l+1/2 it becomes

 v_l''-a²v_l+lambda e^(2t)v_l=0,  v_l(0)=0,v_l'(0)=1.

Duhamel's formula and Gronwall give for1<=r<=R, uniformly in lambda in the fixed compact parameter image,

 |f_l(r,lambda)| <= r^l/(2a) * exp(|lambda|(R²-1)/(4a)).

Every fixed number of radial/angular derivatives has the same R^l factor times a fixed polynomial in l and a constant depending on R. Derive the derivative bounds from the IVP; do not assume them from a finite Hankel fit.

The exact Taylor-degree bound and the Cauchy estimate imply for every fixed s

 sum_l (1+l)^s R^l ||(g_i(epsilon))_l||
 <= C_s R sum_n (1+n)^(s+2) (|epsilon|R²/rho)^n,

up to an inessential fixed polynomial from the finite number of degree components. Therefore this is finite whenever |epsilon|R²<rho. It gives C∞ convergence of the FULL radial series

    E_i(epsilon;r,n)=sum_(l,m) (g_i(epsilon))_(lm)
                         f_l(r,lambda_xy(epsilon))Y_lm(n)

on1<=r<=R, with the actual Cauchy data at the inner sphere and homogeneous Helmholtz equation. It agrees with the original eigenfunction in an inner collar by the radial expansion/Cauchy uniqueness, hence is a legitimate constructed continuation. Take, for example, R_epsilon=sqrt(rho/(2epsilon)) after shrinking epsilon so this is larger than the complete outer wall.

Constants may grow rapidly with R. This causes no problem for exact existence at a fixed epsilon,R, but supplies NO uniform stable continuation estimate for arbitrary noisy traces. The theorem must not be sold as a bounded whole-wall inverse.

## 4. Fill C only AFTER that continuation is established

Suppose actual T=0 and closure(C) lies strictly within the physical sphere L R_epsilon. The actual u on Omega is a linear combination of the COMPLETE two eigenfunctions. The preceding exact series constructs that same combination W throughout 1<|y|<R_epsilon, independently of C. Choose a radius between the support of C and the continuation limit.

The truncated actual exterior of A∪C within that radius is connected: use connected full exterior, and replace excursions outside the enclosing sphere by arcs in its obstacle-free collar. Thus u=W there by unique continuation from Omega. In particular equality holds on a complete outer collar enclosing C. Splice W inside that sphere to the original u outside. The result is a smooth homogeneous Helmholtz field on the ENTIRE exterior of A, including C, with zero A value and the original unit plane plus outgoing scattered part. Cauchy matching on the collar is exact; no distribution source is silently deleted and there is no zero extension.

Fixed-obstacle uniqueness identifies this filled field with U_A. But U_A is D4-invariant and cannot restrict to the nontrivial complete E unless zero; that would contradict the original incident plane. Equivalently reuse the established C-empty nonzero T result with its full proof. This yields the proposed actual support-cost obstruction.

## Scope and duplicate check

Targeted historical text search found classical weighted angular multiplication/continuation arguments in phase020/N, phase021/P2, phase026/C and phase034/P. Root inspected the matching passages; they involve weighted Legendre multiplication or already weighted sphere data. No priority claim is made, and the full relevant antecedents should be reused if needed. The proposed new input is the EXACT order-n angular degree bound for THIS analytic moving-shell eigenbranch, which would turn parameter analyticity into a growing guaranteed spatial continuation radius. It is not the previously excluded finite angular truncation, nor the old rotation-polynomial relation of035/059/060. If an old complete result already contains this exact step, reuse its scope rather than relabel it.

The implication "a legitimate whole-C extension, with actual matching and outgoing behavior, identifies the field with U_A" is likewise an OLD physical interface, used in060 and in related continuation tests. Do not claim a new removal principle. The proposed addition would be the proved full-series extension radius for this non-continuously-rotational eigenbranch, before applying that interface. Supply the short actual gluing argument at its needed scope; do not rerun060's entire finite-angle proof.

If any analytic-parameter, boundary-jet or weighted-summability arrow fails, record that specific failure and do not infer extension from formal coefficients. If valid and useful, it requires its own full fresh proof/dependencies. It may change the concrete design decision: a common component in a fixed radius near this near-annular shell would be impossible even after all parity/contact escapes, so either a less perturbative shell or a genuinely larger-support construction must be studied. No exact original candidate or general reduction is supplied.

## Hostile test: ordinary parameter analyticity is not enough

The exact graded angular bound is essential. For a centered inner ball radius a, let b=a+pi/k0 and u0(r)=sin(k0(r-a))/r. It is a real simple radial shell eigenfield, with nonzero normal derivative everywhere on r=b. Fix a real source point p outside that sphere and let h=Re G_A(k0;.,p), using the actual outgoing inner-ball kernel before taking its real part. Then u_alpha=u0+alpha h is homogeneous away from p and zero on A. A real-analytic implicit function produces a real-analytic outer zero graph B_alpha near r=b, analytic in alpha, because the base radial derivative is nonzero. Nevertheless u_alpha retains its nonzero alpha/(4pi|x-p|) real singularity at the FIXED point p for every nonzero alpha. Its first boundary-shape coefficient already has infinitely many angular degrees. Thus a general analytic family of eigenfields need not have an extension radius growing as alpha tends to zero. This is a local real-field countertest to an overbroad analytic-dependence inference, NOT a physical original-plane counterpair. The special degree2-per-parameter-order proof for the prescribed polynomial graph must genuinely be established rather than omitted.
