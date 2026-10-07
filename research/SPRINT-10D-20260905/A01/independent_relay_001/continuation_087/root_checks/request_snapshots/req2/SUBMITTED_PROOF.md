# Complete proof of the selected nonreal-center multipole exclusion

Selected claims A-C are proved in Lemmas A-F of the following complete proof. Lemmas G-H are explicit additional diagnostics included for transparency, not claims of original solution. The proof is self-contained in its critical algebraic, analytic and true-domain steps; no old verifier verdict is a premise.

# C087 C1: finite multipole repair at a nonreal center and a complete amplitude-wall test

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE_NEW_CONTEXT. AUTHOR_RESEARCH; no fresh verifier has checked this document. Configured model gpt-6-astra/ultra, effective backend UNVERIFIED. Original problem UNRESOLVED.

The attempted construction retains the exact coefficient-one incident plane and an outgoing scattered response with infinitely many real-center spherical degrees. Its proposed controls are finitely many multipoles at one nonreal source point. These are auxiliary source coefficients, **not** authorized physical boundary loads. The result below rules out exact physical return for this entire finite-order family. A separate explicit legal geometry solves the magnitude equation on its whole wall but has an order-one phase residual, including after arbitrary source-phase choice. Neither result is an original counterpair or full uniqueness theorem.

## Exposure, actual new arrow, and old overlap

The first finite real-center argument was independently rediscovered and then recognized, on root's precise notice, as phase027 S.md/P.md. The first single-complex-source amplitude/phase argument was independently rediscovered and then recognized as phase078 LEAD_RING_WALL_TEST.md. Those complete proofs, plus phase078 R2 FULL_ARGUMENT_V1.md and POST_LOCAL_FOLLOWTHROUGH_V3.md, were read. They are not credited as new. The initial judgment was saved before those readings.

The new author claim is the extension from **one complex-source monopole** to **every finite constant-coefficient multipole operator at one genuinely nonreal center**. In particular it covers arbitrary finite axial derivative order, which retains an infinite polar tail and is not the old finite real-center cutoff. A coordinate-free algebraic Jacobian argument supplies the new step. Some nonaxial cases may also fall under older angular rigidity; no worldwide or historical novelty claim is made for those subcases.

## Definitions and true domains

Fix the original k>0 and d in S2. Let c,b be real three-vectors, b nonzero. Put a=|b|, e=b/a, X=x-c, and

    K={X dot e=0, |X|<=a},
    R(x)=sqrt((X-i b) dot (X-i b)),   Re R>0 on Omega=R3 minus K.

The dot product here is complex bilinear, not Hermitian. K is the complete closed branch disk, including its rim. Omega is connected. The chosen root is analytic on Omega. Off the e-axis write R=u+i v. Then

    u>0, -a<v<a,
    X dot e=-u v/a,
    rho^2=(u^2+a^2)(1-v^2/a^2).

The coordinates (u,v,phi) are smooth there. They do not parameterize the disk or the axis; all arguments below explicitly select an off-axis patch in Omega.

For a finite polynomial P in three variables with arbitrary complex coefficients define

    q=P(partial_x)[exp(ikR)/R],    U=exp(ik d dot x)+q   on Omega.

No source is placed at a real exterior point. The distributional source of q is supported on the full disk K, including its singular rim. We do not delete the disk's value layer or normal/rim terms and do not use a source integral with a missing term. All analytic arguments take place strictly away from K. The candidate is not assumed to be a sound-soft response.

## Lemma A: elementary algebraic-exponential obstruction

For real k>0 there is no nonzero polynomial Q(Z,W) over C with Q(z,exp(ikz)) identically zero. Write Q=sum_j q_j(Z)W^j and let n be the largest degree with q_n nonzero. At z=-it, t tending to positive infinity, divide the identity by exp(nkt). Every lower term tends to zero, whereas the nonzero polynomial q_n(-it) does not. This is impossible. An identity initially holding on a set of complex z with an accumulation point also fails by the identity theorem for entire functions.

Consequently, if f(t) is a nonconstant analytic algebraic function of one real parameter on an interval and A(t) is another analytic algebraic function, then A(t) cannot equal exp(ik f(t)), or its negative, throughout that interval. Here is the required field justification rather than an appeal to transcendence terminology. Both functions lie in a finite algebraic extension of C(t). A nonzero polynomial relation H(t,f)=0 exists. It has positive degree in t: otherwise f would take values in a fixed finite set and would be constant. Its nonzero leading coefficient, a polynomial in f, does not vanish identically because f is nonconstant. Thus t is algebraic over C(f), and the joint finite extension containing A is algebraic over C(f). The powers of A are linearly dependent over C(f), so after clearing denominators a nonzero polynomial Q(f,A)=0 exists. Substitution of A=+/-exp(ikf) contradicts the first paragraph. The same reasoning applies to exp(lambda t) for any nonzero complex lambda.

## Lemma B: finite complex-center multipoles have algebraic logarithmic derivatives

Direct differentiation gives

    grad R=(X-i b)/R,  grad R dot grad R=1,  Delta R=2/R.

Thus exp(ikR)/R solves Helmholtz on Omega. Every finite derivative has the form exp(ikR) times a rational function of x and R. Inductively, differentiating exp(ikR)A yields exp(ikR)(partial_j A+ik R_j A), and R_j is rational in x,R. Hence

    q=exp(ikR) A(x,R)

with rational A. Its conjugate on real x is the corresponding rational expression in x and Rbar. Both R and Rbar are algebraic over C(x1,x2,x3), by their two quadratic equations. Therefore, wherever q is nonzero, the real one-forms

    alpha=d log |q/p|,
    beta=d arg(q/p)

have coefficients algebraic over C(x1,x2,x3). A local branch of arg suffices; its differential is unambiguous. Explicitly use

    d log(q/p)=dA/A+ik dR-ik d dot dx

and its complex conjugate to obtain alpha and beta. No logarithm itself is asserted algebraic. Only its differential is.

At infinity the standard root expansion, with all first radial and angular derivatives, is

    R=r-hat_x dot(c+i b)+O(r^-1).

Finite differentiation therefore gives the outgoing expansion

    q(r theta)=exp(ikr)/r [F(theta)+O(r^-1)],
    F(theta)=exp(-ik theta dot c) exp(k theta dot b) P(ik theta).

The expansion and its differentiated versions are uniform on S2. This can also be obtained by Taylor expansion of the square root for r>2(|c|+|b|), where its power series and derivatives converge uniformly. In particular the scattered field alone is outgoing. If F is zero, outgoing uniqueness implies q=0 throughout Omega. If F is nonzero, it is real analytic on S2.

For reference, outgoing uniqueness used here has the elementary spherical proof: expand an outgoing Helmholtz solution outside a sphere in spherical harmonics. Each radial coefficient is a multiple of h_l^(1)(kr), and its far-field coefficient is that multiple times (-i)^(l+1)/k. Zero far field kills each fixed coefficient, then completeness and continuation kill the solution. This does not exchange the infinite-degree and large-radius limits. Continuation on Omega follows from local analyticity of Helmholtz solutions, or here directly from the explicit analytic formula.

## Lemma C: at least one algebraic Jacobian minor is nonzero

Assume q is nonzero. The algebraic two-form alpha wedge beta is not identically zero on Omega. Suppose otherwise. On an angular patch where F is nonzero, write locally L=log|q/p| and Psi=arg(q/p). The preceding complete differentiated expansion gives

    L=-log r+log|F(theta)|+O(r^-1),
    Psi=kr(1-d dot theta)+arg F(theta)+O(r^-1),
    L_r=-1/r+O(r^-2),
    Psi_r=k(1-d dot theta)+O(r^-2).

For any angular tangent derivative T,

    lim_(r->infinity) [L_r Psi_T-L_T Psi_r]
      =k T(d dot theta)-k(1-d dot theta) T log|F|.

Identical vanishing of the two-form would make this zero. Thus on every patch where F is nonzero and theta differs from d,

    T[(1-d dot theta)^2 |F(theta)|^2]=0.

The displayed function is smooth on the entire sphere. Since a nonzero real-analytic F has no open zero set, the identity extends by continuity to every point and tangent direction. The function is constant on the connected sphere. Its value at theta=d is zero, so F vanishes at every theta distinct from d and hence everywhere, contradiction.

The argument proves nonvanishing of at least one Cartesian coefficient J of alpha wedge beta as an algebraic function. All claims concern q/p at points where q is nonzero; its algebraic meromorphic expressions retain the same identity elsewhere after clearing denominators. This is not a positivity assertion for a normal derivative and not an arbitrary-residual inverse argument.

## Lemma D: a zero wall would contain a regular algebraic patch

Suppose a nonempty embedded C1 two-dimensional patch Sigma in Omega satisfies U=0. Then q/p=-1 there, so q is nonzero. Both alpha and beta annihilate every tangent plane of Sigma. Their wedge is zero there, and in particular the nonzero algebraic J from Lemma C vanishes on Sigma.

A nonzero algebraic function J satisfies a polynomial equation over C(x) with a nonzero constant coefficient. Indeed choose its minimal polynomial; zero constant coefficient would factor off J and contradict minimality. Clear the rational coefficient denominators. Evaluating at J=0 shows that a nonzero polynomial H(x) vanishes on Sigma. This step does not assert that a small numerical J is zero. The polynomial relation is an exact identity and extends over any removable coefficient denominators by continuity. If H has complex coefficients, a nonzero real or imaginary part also vanishes; choose a nonzero real polynomial.

There is a regular algebraic subpatch without assuming Sigma analytic. Among all nonzero real polynomials vanishing on Sigma choose one H of least degree. Some first derivative of H is nonzero at a point of Sigma: if every first derivative vanished on the entire patch, any nonzero derivative would be a lower-degree polynomial vanishing there, contradiction. A nonconstant polynomial has a nonzero derivative in characteristic zero. At a point where grad H is nonzero, the implicit function theorem makes H=0 a real-analytic two-surface. Since Sigma is a C1 two-surface contained in it, Sigma is relatively open in that surface near the point, by using any two independent tangent coordinates. Restrict to this connected regular subpatch.

## Lemma E: the complex plane-to-source phase cannot be constant on a surface

On the regular algebraic patch from Lemma D, put

    f(x)=d dot x-R(x).

The zero condition is A(x,R)=-exp(ik f(x)). The function f must be constant on the patch. To see this in elementary local coordinates, solve H=0 as x3=h(x1,x2), after relabeling coordinates. This h is an analytic algebraic function. If the restriction of df to the surface were nonzero anywhere, choose one of x1,x2 along which its derivative is nonzero and fix the other coordinate at that point. The resulting nonempty analytic arc has h algebraic in its varying parameter: the specialized polynomial remains nonzero because its x3 derivative is nonzero at the chosen point. The quantities R, f and A are algebraic along that arc. Lemma A forbids the displayed exponential relation for nonconstant f. Hence df vanishes everywhere on the connected subpatch, and f is constant there.

This is geometrically impossible when b is nonzero. Choose an off-axis subpatch, which exists because an embedded two-surface cannot be contained in a line. Write d=sigma e+tau e1 with tau>=0, sigma^2+tau^2=1. Constancy of the imaginary part of f forces v=v0, with |v0|<a. On this level surface (u,phi) are coordinates and

    Re f=d dot c+tau sqrt((u^2+a^2)(1-v0^2/a^2)) cos phi
             -u(1+sigma v0/a).

If tau>0, its phi derivative is not identically zero on any open coordinate patch. If tau=0, then sigma=+/-1 and its u derivative is -(1+sigma v0/a), strictly negative. Thus Re f cannot be constant on an open part of v=v0. This proves the impossibility.

This reasoning occurs solely on the actual smooth branch domain Omega. It neither evaluates an actual field through another obstacle nor applies a local continuation formula globally through a solid.

## Lemma F: full far-field consequence for arbitrary physical obstacles

The preceding lemmas exclude a physical sound-soft obstacle with this exact far field, without assuming the branch disk lies inside that obstacle. Suppose an admissible nonempty D has physical scattered far field F from Lemma B. Rellich and continuation equate its actual scattered field to q in the unbounded component of G_D intersect Omega.

At least one of max_(closure D) (x-c) dot e>0 or min_(closure D) (x-c) dot e<0 holds, since D is a nonempty open set. Choose the corresponding positive maximum or negative minimum supporting point x0 on boundary D. It lies strictly off the plane of K. The exterior side of a sufficiently small smooth wall patch at x0 is joined to the supporting outer half-space, then to infinity, while avoiding K. Thus the equality of the two outgoing fields holds on that exterior side. Both have continuous traces there, and the actual total field has zero trace on the whole physical wall. Consequently p+q vanishes on that open wall patch, contrary to Lemmas C--E. The C-infinity one-sided boundary assumption provides exactly the local exterior side used here; no boundary connectedness is invoked.

If q=0, the same reasoning or direct uniqueness says p cannot itself have a zero physical wall. Thus all choices of P, including operators annihilating the source off K, are covered.

The nonzero far field in Lemma B has infinitely many nonzero real-center spherical degrees after removing the translation phase. Otherwise its restriction to every great-circle meridian through e would be algebraic in t=theta dot e, whereas it equals exp(ka t) times the algebraic restriction of P(ik theta). Choose such a meridian where this polynomial is nonzero. Their ratio would make exp(ka t) algebraic on an interval, contradicting Lemma A. Therefore this is not a finite harmonic cutoff under another name.

## Lemma G: an explicit complete legal amplitude wall and its exact residual

Normalize spatial coordinates by X=k R0^T(x-c), where R0 e3=d, and multiply the total field by exp(-ik d dot c) only for analysis. The original incidence becomes exp(iX3) with coefficient one. The inverse coordinate map returns the same original fixed k,d. In these dimensionless coordinates set a=1 and

    R=sqrt(rho^2+(z-i)^2)=u+i v,
    q_gamma=4 exp(i gamma) exp(iR)/R,
    u(v)=sqrt(16 exp(-2v)-v^2),  -1<=v<=1,
    z(v)=-u(v)v,
    rho(v)^2=(u(v)^2+1)(1-v^2).

Let Sigma be the surface obtained by rotating this curve through all azimuths. The radicand is strictly positive: exp(-2v)>=exp(-2), v^2<=1, and 16 exp(-2)>1 because e<4. In the open oblate coordinate region it is a positive real-analytic graph u=u(v). It is embedded because oblate coordinates are injective there. At v=+/-1, rho^2 has nonzero first derivative, respectively -2(u(1)^2+1) and +2(u(-1)^2+1). Thus z is analytic in rho^2 near each pole, giving a smooth analytic cap. There is no seam or missing pole.

The graph is a compact embedded sphere enclosing the entire disk K. Its inside is the region reached from u=0 by 0<u<u(v), together with the disk; its outside is u>u(v). Continuity and positivity of u(v), the two regular caps, and the oblate coordinate map give a bounded one-sided analytic obstacle D_amp with connected exterior. Equivalently a continuous interpolation of u(v) to any positive constant gives an isotopy through positive smooth oblate radial graphs, explicitly preserving the two cap conditions. No channel is pinched or removed.

On **all** of Sigma,

    |q_gamma|=4 exp(-v)/sqrt(u(v)^2+v^2)=1=|p|.

The remaining phase is

    q_gamma/p=exp(i[gamma+theta(v)]),
    theta(v)=u(v)(1+v)-atan(v/u(v)).

At v=0, theta=4. At v=-1,

    theta(-1)=atan(1/sqrt(16e^2-1))<1/7,

because e>2 gives sqrt(16e^2-1)>sqrt63>7. Hence theta(0)-theta(-1)>27/7>pi. For an elementary bound, integrate 1/(1+t^2)<1-t^2+t^4 on 0<t<1 to obtain pi<52/15<27/7. By continuity, the phase image contains two values separated by pi. The corresponding values of q_gamma/p are w and -w with |w|=1, for every gamma. Since

    |1+w|^2+|1-w|^2=4,

we obtain the full, unnormalized bound

    sup_Sigma |p+q_gamma| >= sqrt2.                       (G1)

This is exact, with no sampling or tail truncation. The field q_gamma is smooth on the complete true exterior and outgoing, but it is not the actual sound-soft scattered field of D_amp. The exact physical correction w_gamma=q_Damp-q_gamma exists as the difference of the physical solution and this explicit field; it is outgoing and its whole boundary trace is -(p+q_gamma). Thus sup_Sigma |w_gamma|>=sqrt2. The first magnitude-matched wall is not a near root in the full boundary supremum norm.

## Lemma H: the same template requires an order-one full far-field correction

Use the common normalization q=exp(ikr)F/r+O(r^-2). Every actual sound-soft physical far field obeys

    Im F(d)=k/(4pi) integral_S2 |F|^2.                  (H1)

For completeness, this follows from the complete-wall flux identity. The imaginary flux of U through a large sphere is zero because the total field has zero trace on every physical wall. The incident plane alone has zero integrated imaginary flux. The scattered part contributes k integral|F|^2. Green's representation on an enclosing sphere gives

    4pi F(d)=integral (q partial_n pbar-pbar partial_n q).

The imaginary part of the two cross-flux terms is the negative imaginary part of this expression, namely -4pi Im F(d). The result is (H1). The representation sign is fixed by the outgoing fundamental solution exp(ik|x-y|)/(4pi|x-y|). All physical walls, including disconnected components, occur in the initial Green identity.

For the dimensional version of the template in Lemma G, remove its harmless translation phase and use f=kF. Its explicit candidate is

    f0(theta)=4 exp(i gamma) exp(theta dot d).

Translation of the source center consistent with the unchanged original incidence gives the usual factor exp(ik(d-theta) dot c), which is one in the forward direction and has modulus one elsewhere, so the following bound is unchanged. Set

    alpha=sqrt(8 sinh 2),   h=8 sinh 2-4e.

Then integral|f0|^2/(4pi)=alpha^2 and Im f0(d)<=4e. If f is any actual physical far field in this dimensionless normalization and epsilon=||f-f0||_infinity, (H1), the triangle inequality in L2, and the forward evaluation give

    h <= (2alpha+1)epsilon+epsilon^2.                  (H2)

Indeed the L2 norm of f-f0 divided by sqrt(4pi) is at most epsilon, so the difference of squared normalized L2 norms is at most (2alpha+epsilon)epsilon; the imaginary forward values differ by at most epsilon.

In particular epsilon>1. One elementary rational check is e>8/3 and e<11/4. These give alpha^2>4015/144, alpha<11/2, and h>4015/144-11>16, whereas (2alpha+1)+1<13. Thus epsilon<=1 contradicts (H2). Consequently

    ||F-F0||_infinity > 1/k                           (H3)

for every actual physical sound-soft far field F, including the exact repaired field of D_amp. There is also the sharper explicit lower bound given by the positive root of epsilon^2+(2alpha+1)epsilon-h=0. No numerical value of that root is needed. This full-data barrier rules out interpreting the complete amplitude construction as a normalized or small-residual physical match.

## Main scoped theorem

**Statement.** Fix exactly the original k>0, d in S2 and coefficient-one p=exp(ik d dot x). For every real c and every nonzero real b, every finite constant-coefficient complex differential operator P gives the outgoing complex-center field

    q=P(partial_x)[exp(ik sqrt((x-c-i b) dot (x-c-i b)))
                  /sqrt((x-c-i b) dot (x-c-i b))]

on the principal branch domain R3 minus its complete disk K. The total field p+q has no nonempty embedded C1 two-dimensional zero-surface patch in that domain. Its full far field cannot equal the actual scattered far field of any nonempty original admissible sound-soft obstacle. Every nonzero member retains infinitely many spherical-harmonic degrees about the real part c of its source center. Thus no finite multipole repair at one genuinely nonreal center produces even a first complete physical zero wall.

The explicit D_amp in Lemma G is a bounded one-sided analytic obstacle with connected exterior, and the displayed outgoing template solves |q|=|p| on its whole wall. Nevertheless its full boundary residual is at least sqrt2 for every source phase, and its full far field differs from every actual physical sound-soft far field by more than 1/k in the supremum norm under the stated normalization.

**Proof.** Lemmas A--F prove the first assertion; Lemmas G--H prove the concrete construction and complete physical-return countertest. Every candidate retains the original incoming coefficient and all outgoing degrees. The source multipoles are auxiliary parameters used only for a negative assertion.

## Dependencies, source scope, limits, and reproduction

The new proof uses elementary polynomial/finite-extension algebra, the real implicit function theorem, local complex analytic identity theorem, direct outgoing asymptotics, and Green/Rellich identities proved above. Lemma A repeats the elementary mechanism from phase027/P.md with its exact applicable scope. The old single-complex-source result in phase078/LEAD_RING_WALL_TEST.md is a comparison, not a premise granting the new arbitrary-order statement.

Primary context: paper_id=Hansen2011GaussianBeamTransmission; title *Gaussian-Beam Transmission Formula*; author Thorkild B. Hansen; theorem_id=equations(3)--(4); no arXiv id; URL https://www.ursi.org/proceedings/procGA11/ursi/B10-4.pdf. The complete relevant formulas are G(x,ia e)=exp(ik sqrt((x-ia e)^2))/(4pi sqrt((x-ia e)^2)), with the nonnegative-real-part square root and disk branch cut, and G(r theta,ia e)=exp(ikr)exp(ka theta dot e)/(4pi r)+O(r^-2). Their exact Helmholtz/outgoing applicability and all derivatives used here are derived in Lemma B. The full four-page paper was downloaded, extracted and read. Its finite-L transducer formulas are explicitly approximate truncations; no exact infinite-source or obstacle-realization theorem is imported from them. Native theorem searches returned no carrying theorem; the actual responses are archived.

No scoped result proves the original uniqueness assertion or constructs two distinct legal sound-soft obstacles. Multiple genuinely distinct complex centers, arbitrary nonrational source functions and actual infinite-dimensional physical scattering responses are not excluded. No uniform limiting theorem permits passing this finite-order exclusion to infinite order; phase027's actual ball is a warning against precisely that inference.

First open original arrow: obtain or exclude a second complete distinct legal zero wall for an actual outgoing response to the same fixed coefficient-one plane wave, outside the excluded one-center finite-multipole source family.

Reproduction: read the exact derivations above; run check.py with the already installed permitted Python interpreter. Its Fraction calculations check stated rational identities and inequalities. Floating-point phase samples are separately labeled diagnostics and prove nothing beyond the displayed exact arguments. Missing sympy and pypdf were recorded; no package was installed. Existing pdftotext extracted the primary source. No verifier, model child, service, Git, Goal or canonical control operation was performed by this lane.
