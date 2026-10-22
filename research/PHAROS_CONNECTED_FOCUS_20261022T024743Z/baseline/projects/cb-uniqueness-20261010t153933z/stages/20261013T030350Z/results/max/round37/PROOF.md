# Proof of the complete actual phase-source theorem

AUTHOR / UNVERIFIED. This is one connected proof candidate for STATEMENT.md,
not a collection of accepted lemmas. No fact_submit call is authorized or made.

## 0. Verified premises, analytic tools, and physical scope

The only graph predecessors proposed for this candidate are:

- ccec61f8b1a236b2: the original strictly nested equal-data entrance, the
  smooth actual field with both complete zero walls, complete q/r source
  interpretation, the rank statement on each inner-wall patch, and the
  nonconstant outer-wall conormal phase in its statement 5.
- e1a550f65eb9c368: solely the independent conclusion that every connected
  component of {U!=0} in the shell contains a nonzero phase-period loop.
  None of its additional analytic-wall/simple-divisor hypotheses is imposed.
- a47c11bc04d476f2: statement 5's complete amplitude measure (2.1), its
  interior exceptional-set scope, actual source formulas, and statement 3's
  complete positive Dirichlet inverse and complete spectral basis.

The frozen E2 body, MAIN03, and R1 continuation02 are exposed candidate
sources. Every new transition from them is proved here within this one
candidate. They are not predecessors.

We specify the standard analytic inputs used in addition. Hunter2014 means
John K. Hunter, Notes on Partial Differential Equations, revision 18 June
2014, https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf .
Its Theorems 4.30--4.31 (printed pp.115--116) give the following: on a
bounded C^(j+2) open set, a weak zero-Dirichlet solution of
-div(a grad v)=f, with real uniformly elliptic C^(j+1) coefficients and
f in H^j, belongs to H^(j+2), with norm bounded by
C(||f||_Hj+||v||_2). Theorem 2.10 (pp.24--25) states that C^2 harmonic
functions are real analytic. Applied to exp(kt)v(x) in four dimensions,
it gives interior analyticity of Helmholtz fields. The spectral
specialization in Theorem 4.25 (pp.108--109) is a complete orthonormal
Dirichlet basis, finite multiplicities and eigenvalues tending to infinity.

These hypotheses apply to the whole bounded smooth shell, componentwise:
the matrix is the identity, f=k^2 v for each eigenfunction, and bootstrap
gives smoothness up to every wall. The real and imaginary parts are
treated separately. Resonance affects solvability, not these estimates.
A zero-Dirichlet spectral solution is used only in Omega.

For traces use CWGLS2012: S. N. Chandler-Wilde, I. G. Graham, S. Langdon,
E. A. Spence, Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering, Acta Numerica 21 (2012), 89--305,
DOI 10.1017/S0962492912000037, Appendix A.4, pp.279--281, (A.24)--(A.29).
Its Lipschitz open set convention (Appendix A.2) allows disconnected sets.
The needed statement is bounded trace H^1(Omega)->H^(1/2)(boundary Omega),
a bounded right inverse, and kernel H_0^1(Omega). Surface H^(-1/2) is the
continuous dual, with conjugations changed explicitly if a bilinear pairing
is used. The normal-trace result there with Delta z in L^2 is NOT used
on f_sep; our conormal is constructed below from its full H^1 functional.

For the smooth shell these trace facts also follow in flattened collars:
with a=(1+|xi|^2)^(1/2), integration of the derivative of
|v_hat(xi,t)|^2 for t>=0 gives
a|v_hat(xi,0)|^2 <= int_0^infinity(|partial_t v_hat|^2+a^2|v_hat|^2)dt.
The lift exp(-at)h_hat(xi) has the corresponding bounded H^1 norm.
Cutoffs and a finite smooth wall cover give the trace and right inverse.
A zero-trace function is approximated by translating away from the flat
boundary and mollifying; the one-dimensional zero-trace estimate controls
the removed strip. Patching gives its H_0^1 characterization.
Even reflection in flattened charts, followed by a finite partition of
unity and a compact ambient cutoff, also supplies a bounded extension
Ext:H^1(Omega)->H^1(R^3). This construction supplies the extension used
in Section 7.

Interior distributional solutions are smooth in the needed continuation
argument. Locally they belong to some H^(-N), and
(1-Delta)(chi v)=(1+k^2)chi v-2grad chi.grad v-(Delta chi)v.
The Fourier multiplier (1+|xi|^2)^-1 raises regularity by two, while
the commutator loses at most one. Iteration on nested cutoffs gives
every local Sobolev order. Fourier Cauchy--Schwarz then gives smoothness.
The harmonic lift and Hunter's stated analyticity result apply.
A real analytic function vanishing on an open subset of a connected
open set vanishes throughout: the set where its entire jet is zero
is both closed and, by its convergent power series, open.

The shell boundary is the disjoint union of the two original smooth walls.
Near any wall point it is one-sided and locally connected, so the label of
the adjacent shell component is locally constant on a connected wall.
Every shell component is bounded with nonempty boundary, which is a union
of complete compact smooth wall components. This also follows by taking
boundary limits from that component and using the local half-ball chart.
No boundary component is cut into an artificial patch in this assertion.
All arguments below apply to each shell component, whether or not a
separate topological argument makes their number one.

The actual U is not identically zero in any open subset of G_-:
analytic continuation would contradict U=p+O(1/|x|) at infinity.
Every shell component therefore contains a component of {U!=0}.
By e1a550f65eb9c368 that component has a loop of nonzero phase period,
so alpha is nonzero at some point and on a smaller nonzero open ball.
In each shell component w is thus strictly positive on a nonempty ball.
This proves A0,E2,Rmax>0 using the finiteness supplied by a47c11bc04d476f2.
The accepted dense nonzero outer conormal gives B_amp>0.

## 1. The full angular-amplitude distribution

For h smooth periodic, T_h(z)=|z|h(arg z), T_h(0)=0 is Lipschitz on C.
Its differential away from zero is bounded by
C(||h||_infty+||h'||_infty); integrating along line segments, splitting at
zero if necessary, proves the global bound. Smooth target mollification
with uniformly bounded first derivatives proves the Sobolev composition
rule. On the shell the zero set has zero volume by the interior geometry
in a47c11bc04d476f2. Thus the weak gradient is the off-zero gradient
almost everywhere and is bounded by C_h|grad U|.

Near either physical wall, U=n A(y,n) for inward distance n>=0 and smooth
A, by the fundamental theorem of calculus. This implies zero trace and
a globally Lipschitz compact zero extension of V_h. The trace
characterization in Section 0 gives V_h in H_0^1(Omega).

Where U!=0 choose a local phase theta. The real and imaginary parts of
LU=0 give

    Delta rho+k^2 rho=rho|grad theta|^2,
    2grad rho.grad theta+rho Delta theta=0.              (1.1)

Differentiating rho h(theta) cancels the h' terms and gives
L V_h=(h+h'')(theta)w there. At a regular nodal sheet write U=t A(y,t),
with t signed normal distance, A(y,0)=a_R and A nonzero. For t>0,
V_h=t|A|h(arg A); for t<0 it is -t|A|h(arg A+pi).
The normal derivative jump is
|a_R|[h(theta_R)+h(theta_R+pi)]. Integration by parts on the two sides
shows this is its surface delta, with no curvature delta because the
function value itself is continuous and zero on the sheet.
For an inward physical-wall coordinate the zero-extension jump is
|A(y,0)|h(arg A(y,0)). The inward derivatives are q and -r.
These are exactly the two signs in (2.2) of the statement.

To pay all exceptional sets, let mu_h be that proposed measure. It is
finite and |mu_h|<=C_h' nu by the accepted complete (2.1).
The difference T=L V_h-mu_h vanishes outside exceptional interior zeros
and wall-critical points. For a compact interior exceptional portion K,
a47c11bc04d476f2 gives H^2(K)=0 and nu(K)=0. In an arbitrarily small
neighborhood of K choose a finite ball cover with sum of squared radii
arbitrarily small; products of ordinary ball cutoffs give 0<=eta<=1,
eta=1 near K, and int|grad eta| bounded by that sum.
For a fixed compact test phi with the relevant part of supp T in K,
T(phi)=T(eta phi). The derivative term is bounded by

    C_h ||grad U||_infty
      (||grad phi||_infty vol(supp eta)
                      +||phi||_infty int|grad eta|).

The zeroth-order term tends to zero with support volume. The measure
term tends to zero because its mass on shrinking neighborhoods of K
tends to its mass on K, which is zero. Compact exhaustion removes all
interior exceptional distributions.

After that step the possible residual is supported on the compact
wall-critical set K_w. On an arbitrarily small closed-shell neighborhood
of K_w, |grad U|<=delta, with delta as small as desired. A finite wall-chart
cover by O(t^-2) balls of radius O(t) gives a cutoff supported in this
neighborhood, with int|grad eta|<=C and support volume O(t). The gradient
bound for V_h is C_h delta there, and zero outside the shell.
The accepted measure gives K_w zero mass. Letting t decrease to zero
bounds the residual by C delta, and then delta decreases to zero.
This proves (2.2) with no extra critical distribution.

This bounded-gradient argument concerns degree-one amplitude compositions;
it makes no assertion about removability of the singular phase form alpha.

## 2. Angular measure, all Fourier moments, and the density constants

Testing (2.2) by a compact spatial cutoff equal to one near the shell
gives

    int (h+h'')dA=k^2 int h dM-int h dW.                 (2.1)

This proves the circle distribution equation and every Fourier equation
in statement (2.3). In particular W0=B_amp and A0+B_amp=k^2 M0.
For |j|>=2,

    |A_j| <=(k^2 M0+B_amp)/(j^2-1),

whereas |A_+1|,|A_-1|<=A0. The j=±1 compatibility equations do not determine
A_±1; these moments remain in the density series. The j=0 coefficient
is A0. Since

    sum_(j=2)^infinity 1/(j^2-1)
      =(1/2)sum_(j=2)^infinity(1/(j-1)-1/(j+1))=3/4,

the asserted Fourier series for a is absolutely uniformly convergent.
Its moments equal those of A. Trigonometric polynomial approximation
of continuous circle functions proves equality of the measures.
The conjugacy A_-j=conjugate(A_j) and positivity of A make a real and
nonnegative. The bound on the absolute Fourier series gives

    2pi||a||_infty
       <=3A0+(3/2)(k^2 M0+B_amp)
        =(3/2)A0+3k^2 M0.                               (2.2)

For the lower bound use the conserved smooth current div J=0.
Let chi be smooth, zero on [0,1], one on [4,infinity), and let g be any
smooth periodic real function. The test
chi(rho^2/epsilon^2)g(theta) is smooth and compactly supported in Omega:
it is identically zero near every zero and the complete walls.
Its current identity is

    0=int chi(rho^2/epsilon^2)g'(theta)rho^2|alpha|^2
       +int epsilon^-2 chi'(rho^2/epsilon^2)
                                      g(theta)J.grad(rho^2).       (2.3)

Since |J|<=rho|grad U| and |grad(rho^2)|<=2rho|grad U|,
the second term has modulus at most

    C int_{epsilon<=rho<=2epsilon}|grad U|^2 ->0.        (2.4)

The integrand tends to zero pointwise and is dominated by the integrable
fixed |grad U|^2, including at zeros, where its indicator is always zero.
The first term is dominated by C|grad U|^2. Its limit is
int g'(theta)rho^2|alpha|^2=0. Taking sine/cosine tests annihilates every
nonzero Fourier moment of the finite positive pushforward. Fourier
uniqueness gives exactly E2 dtheta/(2pi). The polar identity
|grad U|^2=|grad rho|^2+rho^2|alpha|^2 almost everywhere and the full
Dirichlet equation give the energy identity in statement (2.5).
Finally rho^2|alpha|^2 dx<=Rmax dA_x gives the lower bound
a>=E2/(2pi Rmax) almost everywhere, then everywhere by continuity.
This proves (2.4)--(2.5), paying the cutoff error rather than imposing a
regular nodal boundary or a zero vortex charge.

## 3. Odd loads, complete resonant annihilation, and source entrance

For every positive or negative odd m with |m|>=3, parity cancels the
regular-sheet term of (2.2). The two walls give q_m and -r_m.
Thus the first equation of statement (3.1) holds on R^3, and inside
Omega, L V_m=-a_m f_m in H^-1.

The full-space domain can be established without a surface inverse.
The zero extension rho is in H^1(R^3); hence its finite positive measure
nu=L rho is in H^-1(R^3). For a compact smooth complex phi and eta>0,
the smooth compact function
phi_eta=(|phi|^2+eta^2)^(1/2)-eta satisfies
||phi_eta||_H1<=||phi||_H1 and increases to |phi|.
Positivity and monotone convergence give

    int |phi| dnu <= ||nu||_H^-1(R^3)||phi||_H1(R^3).    (3.1)

Since |f_m|dx=dA_x<=nu, each zero extension f_m belongs to H^-1(R^3),
uniformly in m, and to L^1.

A useful identification, also needed later, is the following. Inequality
(3.1) makes H^1 convergence of compact smooth tests imply convergence
in L^1(A_x). An H^1 convergent sequence has a Lebesgue almost-everywhere
convergent subsequence; since A_x has a volume density, its L^1(A_x)
limit is the same volume representative. Thus these extended pairings
agree with integrals for H^1 representatives whenever they are used.
The smooth-shell extension in Section 0 then proves

    int_Omega |h| dA_x <=C||h||_H1(Omega),  h in H^1(Omega).          (3.2)

For h in H_0^1 this agrees with its zero-extension pairing.

Every e in E is smooth and bounded on the full closed shell, by Section 0.
Testing L V_m=-a_m f_m with conjugate(e) is legitimate and equals the
ordinary integral by (3.2). The weak symmetric Helmholtz form is zero
because e is in its entire kernel. Therefore int conjugate(e)f_m=0
for every such e. No eigenmode at k^2 is selected out of this argument.

Test the full-space identity for V_m with chi conjugate(p), where chi
equals one near closure(Omega). Since L conjugate(p)=0 there and V_m
has that compact support, its left side is zero. This gives
B_m=a_m int conjugate(p)f_m with the displayed outer minus sign.
The actual source formulas (3.7) are precisely a47c11bc04d476f2's source
entrance; no freely prescribed q or r is substituted.

If an e in E has zero weighted norm, it vanishes on the positive-density
ball in every shell component from Section 0. Analytic continuation
in each component makes it zero throughout Omega. Thus the weighted
embedding of E is injective. The eigenspace is finite dimensional by
the complete Dirichlet spectrum, so it is a closed finite-dimensional
subspace of L^2(A_x), and P_E^A exists.

## 4. Measurable phase pullbacks and physical rigidity

The pullback F -> F(theta) is an isometry from the complete L^2(A)
into L^2(A_x) by the definition of A. Its range T is therefore closed.

We justify a boundary submersion in every shell component. Neither q
nor r vanishes on an open physical-wall patch. For q this follows from
the actual-source rank assertion on each open patch in statement 4 of
ccec61f8b1a236b2; for r it is the dense nonzero set in its statement 2.
Neither has constant phase on a nonzero open patch: constant q phase
would make all integrals of real controls against q^2 lie in a real line,
contrary to that rank assertion, and the corresponding assertion for r
is explicit at the end of its statement 5.

The physical reason, also checking scope, is that a constant phase of
either conormal would give zero Cauchy data for
Im(exp(-i beta)U) on a wall patch. Zero extension across that local
patch has no distributional interface source; Section 0's regularity
and analyticity make it zero on the connected actual G_-.
But along x=td its value is sin(kt-beta)+O(1/t), a contradiction.
This does not require an analytic wall.

Consequently, in any chosen component one can find a nonzero inward
conormal a=q or -r and a tangential coordinate y1 with
partial_y1 arg a nonzero. Otherwise a local smooth phase would have
zero derivative everywhere on a connected nonzero patch and be constant.
Shrink to make the derivative bounded away from zero.
Write U=n A(y,n) with A(y,0)=a and choose its smooth local phase theta.
For small n>=0, (theta,y2,n) are smooth coordinates whose image contains
a product box I_theta times I_y times [0,n0). For n>0 the density
w=rho|grad theta|^2 is positive. On a compact interior subbox it is
bounded below by a positive constant; its pushforward consequently
dominates Lebesgue measure on a smaller phase interval.

Suppose V is smooth up to this wall, analytic in the shell, and
V=F(theta) in L^2(A_x), with only measurable F. Positivity of w gives
Lebesgue almost-everywhere equality in the interior product box.
Average the coordinate expression for V over a fixed compact
(y2,n) rectangle with a smooth weight of integral one.
The resulting f(theta) is smooth; Fubini says f=F almost everywhere
on I_theta. The phase-measure domination removes any ambiguity from
null representatives. Continuity now gives
V(theta,y2,n)=f(theta) at every interior point and then at n=0.
Thus differentiating a phase pullback below is justified by an actual
smooth local representative, not an assumption on the global F.

Apply this to e in E intersect T. At n=0 its zero trace makes f=0 on
the entire interval. Hence e vanishes on an open collar, and analyticity
makes it zero on that component. Repeating proves E intersect T={0}.

Next suppose p=e+F(theta) for e in E. Apply the same argument to
V=p-e. Its boundary trace is p, so |f|=1 on the interval and |V|=1
on an open collar. Analyticity of |V|^2-1 propagates this equality
through the component. Locally V=exp(i eta), and LV=0 gives

    Delta eta=0,  |grad eta|^2=k^2,
    Delta|grad eta|^2=2|Hess eta|^2=0.

Thus grad eta is a constant real vector locally. Its definitions agree
on overlapping local phase charts, so on a connected component
V=c exp(i xi.x), with |c|=1 and |xi|=k. Its trace equals p on the
COMPLETE boundary of that component. If xi!=kd, each connected
boundary surface would lie in a plane
(xi-kd).x+arg c in 2pi Z. The integer is constant on that surface.
A nonempty compact embedded smooth closed surface cannot lie in a
plane: as a two-dimensional submanifold of the plane it is locally
open, whereas its image is compact and nonempty. This contradicts
the connected noncompact plane. Therefore xi=kd, c=1, and e=0 on
each component. We are left with p=F(theta).

On the regular phase box p=f(theta). Differentiation gives
dp wedge dtheta=0; because dp=ikp d.dx, it follows that J cross d=0
on a nonempty actual-fluid open set. This analytic identity in U
alone continues to the connected G_-. No shell eigenfunction is
continued beyond Omega.

Choose R so large that D_- lies in the cylinder |y|<R, with
x=td+y, y perpendicular to d, and |U/p-1|<1/2 on |y|>R,
uniformly in t. The actual outgoing asymptotic gives this bound.
There W=U/p has a smooth principal phase beta. The relation
J cross d=0 implies grad_y beta=0. For fixed t the exterior transverse
plane |y|>R is connected, and beta tends to zero as |y| tends to infinity.
Thus beta=0 throughout that cylinder exterior. Analytic continuation
of Im(U/p) gives a real W on all of G_-.
Its equation is Delta W+2ik partial_d W=0; hence Delta W=0 and
partial_d W=0. In a sufficiently high half-space each forward d-ray
stays in G_-, and W tends to one along it. Thus W=1 in that half-space,
then throughout G_- by analyticity. This contradicts U=0 on the
nonempty inner wall. Therefore p notin E+T.

Only J cross d and Im(U/p), expressions in the actual original field,
have been continued outside the shell. Complete boundary traces, not
a single local wall patch, were used to remove the constant-modulus
Helmholtz alternative.

## 5. Closed-space gap, finite regression, and the full angular Gram

As T is closed and E finite dimensional,

    E+T=T orthogonal-direct-sum (I-P_T)E

is closed. By Section 4 its distance from p is strictly positive.
The intersection E intersect T={0} makes phi_i -> (I-P_T)phi_i injective,
so the matrix K in statement (3.3) is positive definite.
Expanding ||u-sum beta_i v_i||_A^2 and setting its linear variations to
zero gives K beta=c. Substitution gives
delta_A^2=||u||_A^2-c*K^-1 c. The same normal-equation calculation for E
alone proves the formula for C_p^A; it is positive because p notin E+T
implies p notin E. These are full finite-dimensional regressions, not
an assumption that E is orthogonal to T.

For any finite coefficient array on any distinct integer modes, circle
Parseval and statement (2.4) give

    Lambda_- sum|c_m|^2
      <=int |sum c_m exp(im theta)|^2 dA
      <=Lambda_+ sum|c_m|^2.                            (5.1)

For I={odd m:|m|>=3}, the synthesis extends by density to a bounded map
S:ell^2(I)->L^2(A_x). The lower bound in (5.1) gives injectivity and
closed range: any convergent range sequence has a Cauchy coefficient
sequence. Its Gram H=S*S is the bounded positive operator with entries
A_(n-m), satisfying (3.4). Coercivity proves surjectivity and the inverse
bound: minimize (c,Hc)-2Re(c,y) over ell^2 for each y, or apply the
Hilbert representation theorem in the equivalent H norm. The minimizer
solves Hc=y and obeys ||c||<=Lambda_-^-1||y||.
Every entry is its actual cross moment. In particular n-m is even,
so the exceptional ±1 Fourier equations are never inverted for a
matrix entry. The zero difference uses A0, and every nonzero even
difference uses its full (2.3).

Section 3 gives E perpendicular to every g_m, hence to the closed
range H_phase. Let b_m=(p,g_m)_A. Its source expression yields
|b_m|<=(||q||_1+||r||_1)/(m^2-1), so b belongs to ell^2.
With our antilinear-first convention S*p0=b*. Thus the normal equation
for the phase-range projection is

    P_Hphase p0=S H^-1 b*,
    ||P_Hphase p0||_A^2=b H^-1 b*.                       (5.2)

Because E is perpendicular to H_phase,

    C_p^A-b H^-1 b*=dist_A(p,E+H_phase)^2
                              >=dist_A(p,E+T)^2=delta_A^2.

This proves the complete infinite source constraint. The identical
calculation for a finite family proves (3.6), including strictness.
For any increasing exhaustion of I the finite phase spans have dense
union in H_phase. Their projections converge strongly to its projection:
approximate a given range vector by a finite synthesis and use the
minimizing property of orthogonal projection. Their squared norms
therefore converge to (5.2). This also proves Galerkin convergence.

This derivation incorporates the finite full-cross Gram conclusion
suggested in exposed MAIN03. Its separate finite-polynomial continuation
argument is unnecessary here: the already proved physical closure gap
gives the stronger uniform finite-family strictness within the same proof.

## 6. A bounded residual and the fixed full-space source

The regression residual psi=(I-P_T)(p-e_*) lies in T perpendicular.
Its normal equations make it perpendicular to every v_i=(I-P_T)phi_i,
and thus to E. Decomposing
p=psi+e_*+P_T(p-e_*) proves all orthogonality identities in (4.1),
and ||psi||_A^2=delta_A^2.

We prove the required L-infinity bound for P_T rather than imposing
smoothness of a conditional expectation. Suppose |v|<=M A_x-almost
everywhere and write y=P_T v as a phase pullback. For a phase-measurable
set B on which |y|>M+delta, the test
t=1_B y/|y| lies in T since A_x is finite. Projection gives
(t,y)_A=(t,v)_A. The left side is int_B |y|dA_x, while the modulus of
the right side is at most M A_x(B). Thus A_x(B)=0.
Taking all rational delta>0 gives ||P_T v||_infty<=M.
Apply it to p-e_*; the smooth finite-dimensional e_* is bounded.
This proves ||psi||_infty<=2(1+||e_*||_infty).

Consequently f_sep=psi w is an L^1 volume density, defined up to a
Lebesgue null set by taking it zero wherever w=0. Inequality (3.1)
gives the full-space H^-1 bound (4.2). Denote this unique extension
from compact smooth tests by F_tilde. It is fixed at this stage,
not chosen afterward to make a boundary identity hold.

For h in H^1(Omega), choose a bounded smooth-domain extension Ext h
and put F_sep(h)=F_tilde(Ext h). Section 3's L^1(A_x) convergence
argument shows the pairing equals the integral of psi h with respect
to A_x for its volume representative. Indeed take smooth global
approximations to Ext h. They are Cauchy in L^1(A_x), and a subsequence
converges Lebesgue almost everywhere to Ext h, hence A_x-almost
everywhere since A_x is absolutely continuous. The limits coincide.
In particular two H^1 extensions of the same h, which agree almost
everywhere in Omega, give the same value. The bound is

    |F_sep(h)|<=||psi||_infty ||nu||_H^-1 ||Ext|| ||h||_H1(Omega).   (6.1)

Thus the fixed full-space source supplies the required canonical
H^1(Omega) functional. Adding an arbitrary boundary distribution to
an interior H^-1 representative would change this functional and
would not be the construction used here.

The value on conjugate(p) is unambiguous: choose a compact ambient chi
equal to one near closure(Omega). Its pairing equals the volume integral
in (4.1), independently of chi, and is delta_A^2>0.

## 7. Entire complementary solution and both conormal signs

Let {eta_j,lambda_j} be the complete real Dirichlet basis from the
accepted a47 spectral setup, with multiplicities retained.
The family eta_j/sqrt(lambda_j) is an orthonormal basis in H_0^1
for the gradient inner product. To check completeness, an energy
orthogonal vector v satisfies
lambda_j int v eta_j=0 for all j by the eigen-equation,
so L^2 completeness gives v=0. The gradient norm is complete and
equivalent to the H^1 norm by Poincare: extend by zero in a slab
containing Omega, integrate a first derivative along the slab, and
apply Cauchy--Schwarz.

Write f_j=F_sep(eta_j). Its interior dual norm is exactly

    sum_j |f_j|^2/lambda_j < infinity.

For lambda_j=k^2, eta_j belongs to the entire E and (4.1) makes f_j=0.
The remaining full spectrum on both sides is retained. Discreteness
and divergence of lambda_j give the finite fixed-domain constant

    C_res=sup_(lambda_j!=k^2) lambda_j^2/(k^2-lambda_j)^2<infinity.

The series in (4.3) has energy norm squared at most
C_res sum|f_j|^2/lambda_j. It therefore converges in H_0^1.
Testing first on finite spectral combinations and then using their
energy density shows Lz=f_sep weakly. Its ordinary L^2 kernel
projection is zero. Conversely the difference of two such solutions
has only lambda_j=k^2 coefficients, all killed by that projection,
so it is zero. This proves existence and uniqueness without a
nonresonance assumption or a favorable spectral-sign restriction.

Define N_z by (4.4). If two H^1 lifts have the same full trace,
their difference h0 lies in H_0^1. The weak equation gives

    F_sep(h0)+int [grad z.grad h0-k^2 z h0]=0,

so N_z is independent of the lift. The bounded trace right inverse
from Section 0, (6.1), and the energy norm bound place N_z in
H^-1/2 of the COMPLETE boundary. This is a direct construction for
an H^-1 volume source; it does not invoke a theorem requiring
Delta z in L^2.

The two boundary components are disjoint smooth compact surfaces.
Restriction of N_z to either is defined by tests supported on that
component and is a bounded trace functional. The shell-outward
direction on Gamma_+ is nu_+, and on Gamma_- it is -nu_-.
This defines precisely the notation partial_nu+ z and partial_nu- z
used in the statement.

For h=conjugate(p) the volume form in (4.4) is zero:
approximate z by compact smooth functions in H_0^1 and integrate
against the smooth Helmholtz test, obtaining
int [grad z.grad conjugate(p)-k^2 z conjugate(p)]
=-int z L conjugate(p)=0.
The remaining value is F_sep(conjugate(p))=delta_A^2.
This is exactly (4.5), with its inner minus sign.
Both restrictions remain; it is their complete signed sum that
has the proved nonzero value.

## 8. The high-phase H^-1 norm and compact domain transfer

For m in I the almost-everywhere polar gradient is

    grad V_m=exp(im theta)(grad rho+im rho alpha).

Its real and imaginary vectors are orthogonal in the squared complex
norm, so
||grad V_m||_2^2=||grad rho||_2^2+m^2 E2
=k^2 M2+(m^2-1)E2. Also ||V_m||_2^2=M2.
These are Sobolev identities for the Lipschitz composition, not an
integration across an unclassified nodal boundary.

Expand V_m=sum v_j eta_j in the full Dirichlet basis. By the energy
basis identity and G_D eta_j=lambda_j^-1 eta_j,

    ||L V_m||_H^-1(Omega)^2
      =sum_j ((k^2-lambda_j)^2/lambda_j)|v_j|^2
      =||grad V_m||_2^2-2k^2||V_m||_2^2
                                  +k^4(V_m,G_D V_m)_L2.           (8.1)

No resonant denominator appears in this formula. Insert
L V_m=-a_m f_m and the preceding energy identity to obtain (5.1).
Positivity and the bottom eigenvalue bound give
0<=(V_m,G_D V_m)<=M2/lambda_1. Thus

    ||f_m||_H^-1(Omega)^2=E2/(m^2-1)+O((m^2-1)^-2),

with a constant independent of m. This proves (5.2) for both signs.

Since sum_m ||f_m||_H^-1(Omega)^2 is finite, for any tail J of indices
and any coefficient vector of ell^2 norm at most one,

    ||sum_(m in J) c_m f_m||_H^-1
                    <=(sum_(m in J)||f_m||_H^-1^2)^(1/2).         (8.2)

It follows by completion that the load map is bounded and is the
operator-norm limit of its finite-rank restrictions, hence compact.
Independently, the angular synthesis convergence and Cauchy--Schwarz give

    ||w(S c-S c')||_L1 <=sqrt(A0)||S c-S c'||_A.

Therefore the same series converges in L^1. Both limits are the same
distribution because they agree against smooth compact tests.
If that distribution is zero, its L^1 density w S c is zero;
then S c=0 A_x-almost everywhere, and angular coercivity gives c=0.
Thus it is injective. It is not bounded below: coefficient unit
vectors have images tending to zero at the exact rate (5.2).

This loss occurs when measuring actual Helmholtz loads in the
interior Dirichlet H^-1 norm. It does not alter angular coercivity,
and no corresponding estimate for the physical matching inverse
has been asserted.

## 9. Both radial profiles: complete fields, forcing, and cross terms

For sigma=±1 put v=U_sigma. It is an actual member of the full E.
For either profile h_i=H_i(rho/epsilon) is a smooth function of
S=rho^2 on the complete closed shell:
h_R=S/(epsilon^2+S), h_G=1-exp(-S/epsilon^2).
Thus every bulk and layer field is smooth through all interior
and wall zeros. Since h_i=O(rho^2) near zero, the bulk is O(rho^3)
as a smooth function of U and conjugate(U); it and its first
normal derivatives vanish on both walls. The layer has exactly
the original conormals of v. These assertions require no
classification of zeros.

For reference, on U!=0 direct differentiation of F(rho)exp(im theta)
using (1.1) gives

    L(F(rho)exp(im theta))=exp(im theta)[
       F''|grad rho|^2+(rho F'-m^2 F)|alpha|^2
       +k^2(F-rho F')+2im(F'-F/rho)grad rho.alpha].       (9.1)

For F=rho H_i(rho/epsilon) and m=sigma=±1, this is (6.1);
differentiating the two elementary profiles gives exactly its four
printed coefficients. The layer has the negative of this forcing
inside Omega because it sums with the bulk to v.
The smooth fields just identified give the distributional meaning
through every zero; their off-zero formulas determine their volume
forcing almost everywhere. No mixed imaginary term or finite-epsilon
interior delta has been silently removed.

We derive the full same-channel form for arbitrary real smooth
functions h,g of S. Expand Q(hv,gv) and use Lv=0 tested by hg v.
With J_v=Im(conjugate(v)grad v)=sigma J, the result is

    Q(hv,gv)=int rho^2 grad h.grad g
                 +i int (g grad h-h grad g).J_v.        (9.2)

For completeness, the real cross terms are
Re(conjugate(v)grad v).grad(hg), which cancel against the real part
of the kernel test. The leftover imaginary terms are precisely
those displayed in (9.2); their sign follows from the
antilinear-first convention. Since h,g are functions of S,
g grad h-h grad g=grad K(S), where
K'(s)=g(s)h'(s)-h(s)g'(s).
The smooth current has div J_v=0 and J_v=0 on BOTH walls.
The divergence theorem therefore gives int J_v.grad K(S)=0.
This proves reality by an integrated identity, not pointwise deletion.

Apply (9.2) to h_i,h_j and to 1-h_i,1-h_j. Their gradients have
the same product, giving E_ij in both cases. Since v belongs to
the kernel and bulk plus layer equals v, the mixed bulk/layer
form is -E_ij. This proves all of (6.2).

There is also an exact retained opposite-channel form. The bilinear
weak equation for conjugate(v), tested by
(1-h_i)(1-h_j)conjugate(v), cancels the terms in the expansion of
Q((1-h_i)v,(1-h_j)conjugate(v)) except
conjugate(v)^2 grad h_i.grad h_j. This proves (6.3).
Its generally complex value is neither discarded nor treated as
a nonnegative same-channel energy.

## 10. Positive radial primitives and complete concentration

For i,j in {R,G}, set
w_ij(t)=t^2 H_i'(t)H_j'(t)>=0 and c_ij=int_0^infinity w_ij(t)dt.
These functions are integrable. At zero each is an even smooth
function beginning in degree four. For the rational diagonal it
decays as O(t^-4); the other cases have Gaussian decay times a
polynomial or rational factor. In particular their first moments
are finite.

Define for r>=0

    beta_epsilon'(r)=int_0^(r/epsilon) w_ij(t)dt,
    beta_epsilon(0)=0.

Then 0<=beta_epsilon'<=c_ij and
beta_epsilon''(r)=epsilon^-1 w_ij(r/epsilon).
Its expansion near zero is even and begins in degree six,
so beta_epsilon(rho) is smooth as a function of S=|U|^2 near
every zero. It has zero value and zero first derivative on both
physical walls. Its compact zero extension is C^1 and piecewise
smooth, with no surface delta in its Laplacian. On the full space,
with volume densities zero outside Omega,

    Delta beta_epsilon(rho)
      =beta_epsilon''(rho)|grad rho|^2
                     +beta_epsilon'(rho)(w-k^2 rho).    (10.1)

Both sides have their distributional meanings at every zero.
For fixed epsilon the composition is smooth there; the off-zero
calculation and zero volume of Z identify the displayed densities.
The latter are integrable: beta_epsilon' is bounded, w is integrable,
and beta_epsilon''|grad rho|^2 is bounded for fixed epsilon.
No singular critical term is being presumed absent in a limit.

Testing (10.1) by one near the entire shell gives

    0<=int beta_epsilon''(rho)|grad rho|^2
       =k^2 int beta_epsilon'(rho)rho
                       -int beta_epsilon'(rho)w
       <=c_ij k^2 M0.                                  (10.2)

The first density is exactly
epsilon^-1 rho^2 grad h_i.grad h_j.
Moreover beta_epsilon(r)->c_ij r uniformly on [0,Rmax].
Indeed its difference from c_ij r is nonnegative and at most
epsilon int_0^infinity t w_ij(t)dt.
At every nonzero rho, beta_epsilon'(rho)->c_ij.
For a compact smooth test, dominated convergence in the second
term of (10.1) uses the COMPLETE integrable density w+k^2 rho.
Consequently the first term converges distributionally to

    c_ij[Delta rho-(w-k^2 rho)dx]
       =c_ij(nu-w dx)=c_ij B_sing.                      (10.3)

The measures are positive, have uniformly bounded mass by (10.2),
and are supported on the fixed compact closure(Omega).
Uniform approximation therefore extends (10.3) from smooth to
all continuous compact tests. This proves (6.4).
It pays every exceptional interior and physical-wall critical set
using the accepted exact measure nu. No inference about the
possible phase-curl charge is made.

The diagonal constants can be checked by elementary integrals:

    c_RR=4int_0^infinity t^4/(1+t^2)^4 dt
        =4int_0^(pi/2) sin^4(s)cos^2(s)ds=pi/8.
    c_GG=4int_0^infinity t^4 exp(-2t^2)dt
        =3sqrt(pi)/(8sqrt(2)).

The first uses t=tan(s) and the usual sine-square integration
recurrence obtained by one integration by parts.
For the second, squaring the Gaussian integral and using polar
coordinates gives int_0^infinity exp(-a t^2)dt=sqrt(pi)/(2sqrt(a));
differentiate twice in a>0 under its integrable Gaussian bound.
The cross integral is exactly the c_RG in the statement.

C is the Gram matrix in L^2(0,infinity) of the two real functions
t H_R'(t) and t H_G'(t). They are nonzero and not proportional:
their ratio is exp(t^2)/(1+t^2)^2, which is not constant.
A zero squared L^2 norm of a linear combination would make them
proportional almost everywhere, hence everywhere by continuity,
a contradiction. Thus C is strictly positive definite.
Taking total masses in (6.4) proves (6.5), with B_amp>0 already
proved. This is a correlation of two profiles of the same actual
state, not two uncoupled scalar estimates.

## 11. Strong interior vanishing and the unchanged global wall source

For the rational layer its amplitude is
rho epsilon^2/(epsilon^2+rho^2)=epsilon t/(1+t^2)<=epsilon/2.
For the Gaussian layer it is
rho exp(-rho^2/epsilon^2)=epsilon t exp(-t^2)
<=epsilon/sqrt(2e).
The shell is fixed and bounded, so both L^2 norms are O(epsilon).
Equations (6.2) and (6.5) give

    ||grad V_layer,i,sigma||_2^2
      =Q(V_layer,i,sigma,V_layer,i,sigma)
                                    +k^2||V_layer,i,sigma||_2^2
      =epsilon c_ii B_amp+o(epsilon).

Hence the layers tend strongly to zero in H_0^1, their normalized
versions by sqrt(epsilon) are bounded in H_0^1 and tend to zero
in L^2, and the bulk fields tend to U_sigma.

For any smooth zero-Dirichlet function v on this shell, Green's
formula against an ambient test phi gives

    L(1_Omega v)=1_Omega Lv
                           -(partial_nOmega v)delta_partialOmega. (11.1)

To check the sign, integrate int_Omega v Lphi twice.
The boundary value of v is zero, leaving
int_Omega Lv phi-int_partialOmega partial_nOmega v phi.
For the actual U this is q delta_Gamma- -r delta_Gamma+,
because nOmega=-nu_- on the inner wall and +nu_+ on the outer wall.
For conjugate(U) it is the conjugate source. For each layer the
conormals are unchanged, so (11.1) gives the first equation in
(6.6). For each bulk they vanish.

The zero extension map H_0^1(Omega)->H^1(R^3) is isometric for its
volume and gradient integrals. The operator
L:H^1(R^3)->H^-1(R^3) is bounded by its gradient/zeroth-order
form. Thus the left side for the layer tends strongly to zero,
and (11.1) gives

    1_Omega L V_layer,i,sigma ->-mu_sigma
                                       in H^-1(R^3).

For the bulk, its zero extension tends to the zero extension of
U_sigma, whose complete source is mu_sigma; this proves the
other global limit in (6.6). The finite-epsilon volume loads are
smooth in Omega and bounded on its closure, so their zero
extensions are legitimate L^2 and H^-1 sources at each epsilon.
The limiting wall distributions are likewise in H^-1, either by
this identity or the smooth-wall trace bound.

In the interior gradient-dual space, boundedness of
L:H_0^1(Omega)->H^-1(Omega) instead gives
L V_layer,i,sigma ->0. There is no inconsistency: the fixed global
wall distribution tests to zero on the zero-Dirichlet space.
The source itself has not disappeared. Its two disjoint wall
densities cannot both vanish, by the actual-source properties.

Finally f_sep is a fixed L^1 volume density, and the pointwise
layer bounds prove (6.7). Dividing by sqrt(epsilon) still gives
a quantity tending to zero. The radial source correlation and
its positive concentration therefore do not identify a new
leading pairing with the fixed separator. The complete global
source limits remain part of this conclusion.

## 12. Closure of this candidate and the first unpaid physical implication

Sections 1--11 prove every clause of the proposed statement within
one connected proof: the angular law supplies the actual loads;
the physical wall submersion proves the closed-space gap; the
amplitude and conserved-current measures supply a bounded
infinite angular Gram; the residual becomes a fixed full-space
source with a complete nonzero conormal response; its high-mode
and radial consumers retain the domain changes and wall sources.

This is a reconstructed author proof, not a verifier decision.
The first unpaid implication is a separate restriction on the
SAME complete conormal in (4.5) that conflicts with delta_A^2>0,
or an independent source lower bound violating (3.5).
The statement does not include such a restriction.
The radial two-profile limit controls B_amp and its full
same-channel correlation, while its global forcing limit is the
original signed wall source. It supplies no contrary separator
bound.

No extra illumination, source realization, material continuation,
geometry reduction, nonresonance or matching path was introduced.
Only actual U expressions were continued outside Omega.
The general N/X/CB/SC uniqueness targets remain open.

