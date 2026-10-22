# Complete proof text for the phase/current draft

Status: UNVERIFIED. Two attempts to submit the core phase lemma returned tool errors, not mathematical verdicts. This document is a self-contained assembly of the public draft arguments, arranged with the interior and far-field arguments before the phase lemma and its scattering connection. No part is promoted to the fact graph. The exact unproved setup properties and the unresolved phase-exclusion arrow are expressly listed. No target theorem or exact obstacle counterexample is claimed.

Only one research mechanism is developed: conserved phase current and the topological obstruction to a real phase lift. The final examples stress-test that mechanism. All calculations are written symbolic derivations; no executable mathematics was used.

# Interior continuation and the equal-far-field step

Status: PROVED-IN-DRAFT with complete elementary arguments below; not submitted and not verifier accepted. These arguments support the same phase/current candidate. They use no retrieved paper as a black box and do not create a second research mechanism.

## Interior real analyticity of a Helmholtz field

Let O be open in R^3 and v be a complex C^2 function on O satisfying Delta v+k^2v=0. On O times R define V(x,t)=exp(k t)v(x). Direct differentiation gives the four-dimensional equation Delta_(x,t) V=0.

Here is the local analyticity argument for this harmonic extension. On a four-dimensional ball of radius R centered at zero and compactly contained in its domain, Green's identity gives

    V(X)=integral_{|Y|=R} [(R^2-|X|^2)/(2pi^2 R |X-Y|^4)] V(Y) dS_Y,
    |X|<R.

For completeness, the Green function producing this formula is

    G(X,Y)=1/(4pi^2 |Y-X|^2)
           -(R/|X|)^2/(4pi^2 |Y-R^2X/|X|^2|^2),     X != 0,

with the limit 1/(4pi^2|Y|^2)-1/(4pi^2R^2) at X=0. The second pole is outside the ball. On |Y|=R, the identity |Y-R^2X/|X|^2|=(R/|X|)|Y-X| gives G=0. The function 1/(4pi^2|Y-X|^2) has negative-Laplacian mass one at X: integrate its inward singular contribution on a small sphere, whose area is 2pi^2 epsilon^3 and whose radial derivative is -1/(2pi^2 epsilon^3). Apply Green's identity off that sphere, then let its radius tend to zero. The boundary normal derivative of G is the negative of the displayed Poisson kernel; differentiating its explicit expression gives this value. The formula follows for each real and imaginary part of V.

For |X|<R/4 and |Y|=R, write

    |X-Y|^(-4)=R^(-4)(1+h)^(-2),
    h=(-2X.Y+|X|^2)/R^2.

The sum of absolute values of the monomials in h is bounded by 2|X|/R+|X|^2/R^2<9/16. Thus the power series (1+h)^(-2)=sum_{m>=0}(-1)^m(m+1)h^m converges absolutely and uniformly there, including after expansion into coordinate monomials on any smaller ball. Multiplication by R^2-|X|^2 and integration against the continuous boundary values preserve a locally convergent power series. Therefore V, and hence v at t=0, is real analytic. Translating the center gives this conclusion near every point.

If O is connected and such a field, or one fixed real or imaginary part, vanishes on a nonempty open subset, it vanishes throughout O. Indeed, the set where every derivative vanishes is nonempty, closed by continuity, and open by the convergent Taylor expansions. Connectedness finishes the argument. This supplies the interior continuation used in the phase and comparison drafts.

## A zero-far-field lemma without an external Rellich citation

Let w be C^2 on {|x|>R_0}, satisfy (Delta+k^2)w=0 there, and satisfy the uniform estimate w(x)=O(|x|^(-2)). Then w=0 on this exterior. The decay assumption is exactly what remains after subtracting two outgoing fields with equal far-field coefficients in the expansion specified below.

First let P_l be any homogeneous harmonic polynomial of degree l>=0 on R^3, and put Y_l=P_l restricted to S^2. The polar-coordinate Laplacian identity applied to r^lY_l gives

    Delta_(S^2)Y_l=-l(l+1)Y_l.

Define the scalar moment

    a_l(r)=integral_{S^2} w(r omega) conj(Y_l(omega)) d omega.

Twice differentiating in r and integrating the angular Laplacian by parts on the sphere gives

    a_l''+(2/r)a_l'+[k^2-l(l+1)/r^2]a_l=0.

This differentiation is justified by C^2 regularity on compact annuli. Uniform decay gives a_l=O(r^(-2)). Put b_l=r a_l and lambda_l=l(l+1). Then

    b_l''+k^2 b_l=(lambda_l/r^2)b_l,
    b_l=O(r^(-1)),     b_l''=O(r^(-1)).

Taylor's integral identity on [r,r+1],

    b_l(r+1)-b_l(r)=b_l'(r)+integral_r^(r+1)(r+1-t)b_l''(t)dt,

shows b_l'=O(r^(-1)). Hence the nonnegative energy

    F_l(r)=|b_l'(r)|^2+k^2|b_l(r)|^2

tends to zero. Differentiating and using 2|b_l'||b_l|<=F_l/k yields

    |F_l'(r)| <= [lambda_l/(k r^2)] F_l(r).

For any R>r>R_0 this implies

    F_l(R) >= F_l(r) exp[-(lambda_l/k) integral_r^R t^(-2)dt].

For example, multiply the differential inequality F_l'+[lambda_l/(k r^2)]F_l>=0 by its positive integrating factor. Letting R tend to infinity forces F_l(r)=0. Thus every moment a_l(r) is zero, for every harmonic homogeneous polynomial P_l.

We now justify completeness without appealing to an unexamined spherical-harmonic theorem. Any homogeneous polynomial P of degree l is a sum of terms |x|^(2j)H_(l-2j) with H_(l-2j) harmonic and homogeneous. To verify this, form

    H=sum_{j=0}^{floor(l/2)} c_j |x|^(2j) Delta^j P,
    c_0=1,
    c_(j+1)=-c_j/[2(j+1)(2l-2j-1)].

Direct differentiation, using that Delta^j P has degree l-2j, gives

    Delta(|x|^(2j)Delta^j P)
       =2j(2l-2j+1)|x|^(2j-2)Delta^j P
        +|x|^(2j)Delta^(j+1)P.

The recurrence cancels consecutive terms, and the final iterated Laplacian is zero by degree, so H is harmonic. The difference P-H is divisible by |x|^2. Repeating this construction on the lower-degree quotient proves the decomposition by induction. On S^2 the powers |x|^(2j) equal one. It follows that the integral of w(r omega) against every polynomial in omega is zero.

For a direct density argument, for each eta in S^2 define the polynomial kernel

    K_N(omega,eta)=[(N+1)/(4pi)] [(1+omega.eta)/2]^N,
    N=1,2,... .

It is nonnegative and integrates to one, as is seen by integrating 2pi integral_{-1}^1 ((1+t)/2)^N dt. If |omega-eta|>=delta>0, the bracket is at most 1-delta^2/4. Thus the mass outside that cap is at most (N+1)(1-delta^2/4)^N, which tends to zero for 0<delta<2. Uniform continuity on the sphere proves that integration against K_N tends to the value at eta for every continuous function. Each integral against w(r omega) is zero by the polynomial-moment conclusion. Therefore w(r eta)=0 for every eta and r>R_0, proving the lemma.

## Applying the lemma to the original data

Use the usual far-field expansion convention in three dimensions:

    s_j(r omega)=exp(i k r) U_j^infinity(omega;k,d)/r+O(r^(-2)),

uniformly for omega in S^2. This is the precise asymptotic interpretation used here for the problem's complete complex far field. Equality of these coefficients, with the same prescribed incident plane wave, implies w=U_1-U_2=s_1-s_2=O(r^(-2)) outside a ball containing both obstacles. The proved-in-draft zero-far-field lemma gives w=0 there. Interior real analyticity and connectedness of H, the unbounded common exterior, give U_1=U_2 on H. The same expansion also gives s_j=O(r^(-1)), as used in the transverse-sequence argument.

## Precisely what is still conditional

The draft above proves the far-field-to-common-field implication from the displayed expansion, and interior analyticity from the C^2 Helmholtz equation. It does not supply a general existence/boundary-regularity theory for the original scattering solution, or derive the far-field expansion from the Sommerfeld condition alone. When U_D is understood in the usual classical smooth-obstacle sense with this far-field convention, those are analytical setup properties. If only a weak solution and the radiation condition are given, the exact additional statements needed are:

* the solution is continuous on cl(G_D), has zero pointwise values on all of boundary(D), and has finite H^1 norm on each bounded truncation G_D intersect B_R;
* its scattered part has the uniform far-field expansion displayed above.

Those setup statements remain explicitly unproved in this package. They are not claimed as accepted facts, are not inferred from snippets, and cannot be suppressed if an unconditional submission is attempted. Even after supplying them, the substantial unresolved arrow is still exclusion of the required phase periods in actual comparison chambers. The cutoff and all supporting arguments also remain unverified because no fact submission returned a verdict.


---

# Phase rigidity by an amplitude cutoff

Status: PROVED-IN-DRAFT; not yet submitted or verified. This is a public incremental mathematical draft, not an accepted fact.

## Precise carrying statement

Let Omega be a bounded open subset of R^n, n >= 2. Let k > 0 and let u belong to C^2(Omega) intersect C(cl(Omega)) intersect H^1(Omega;C), satisfy Delta u + k^2 u = 0 in Omega, and vanish at every point of boundary(Omega). No regularity or connectedness of boundary(Omega) is assumed. Let W be a connected component of {x in Omega : u(x) != 0}.

If there exists a continuous real function theta on W with u/|u| = exp(i theta), then theta is constant. Equivalently, u has a constant argument on W. If u is real analytic on a connected Omega, constancy of argument on one such W implies that exp(-i c)u is real on all of Omega, for some real c.

Consequently, for a nonconstant-phase real analytic Dirichlet Helmholtz field on connected Omega, every nonzero component W contains a piecewise C^1 closed curve gamma with

    (1/(2 pi)) integral_gamma Im(du/u) in Z \ {0}.

Here H^1 means square integrability of the function and all its first weak derivatives. Constant-phase on all of Omega means that a single multiplication by exp(-i c) makes the field real; the real field can change sign. A phase lift is stronger: it chooses a continuous real argument on the nonzero component.

## Full cutoff derivation

Write a = |u| on W. Any continuous phase lift theta is C^2: on a sufficiently small ball in W there is a smooth local argument of u, and its difference from theta is a continuous function taking values in 2 pi Z, hence is constant. Thus

    J = Im(conj(u) grad u) = a^2 grad theta,
    div J = Im(conj(u) Delta u) = 0,
    |grad u|^2 = |grad a|^2 + a^2 |grad theta|^2.

In particular E = integral_W a^2 |grad theta|^2 is finite, bounded by integral_Omega |grad u|^2.

Choose a smooth function h on [0,infinity) with 0 <= h <= 1, h(t)=0 for t <= 1, h(t)=1 for t >= 2, and |h'| <= 2. For epsilon > 0 put chi_epsilon = h(a/epsilon) on W. Its support is compact in W. Indeed, every limit point x of {x in W : a(x) >= epsilon} lies in cl(Omega), has |u(x)| >= epsilon by continuity, and therefore lies in Omega because u=0 on its entire boundary. A small ball about x lies in {u != 0}. Since it meets W, it belongs to the same component W. This proves the compact-support claim even for an irregular chamber boundary.

The weighted cutoff cost satisfies

    C_epsilon := integral_W a^2 |grad chi_epsilon|^2
       <= 16 integral_{W intersect {epsilon < a < 2 epsilon}} |grad a|^2
       -> 0 as epsilon -> 0.

The inequality follows from a <= 2 epsilon and |h'| <= 2 on the support of grad chi_epsilon. The limit follows by dominated convergence: a>0 at every point of W, and |grad a| <= |grad u| is square integrable. This is the boundary/nodal-set step that must not be replaced by an unjustified integration over the whole phase domain.

Test div J=0 against the compactly supported real C^1 function chi_epsilon^2 arctan(theta). Integration by parts, entirely inside W, gives

    integral_W chi_epsilon^2 a^2 |grad theta|^2/(1+theta^2)
       = -2 integral_W chi_epsilon arctan(theta) a^2 grad theta . grad chi_epsilon.

By Cauchy-Schwarz and |arctan(theta)| <= pi/2, the absolute value of the right side is at most pi sqrt(E) sqrt(C_epsilon), and tends to zero. Dominated convergence on the left yields

    integral_W a^2 |grad theta|^2/(1+theta^2) = 0.

Every factor except |grad theta|^2 is strictly positive in W. Continuity gives grad theta=0 everywhere in W. Connectedness makes theta constant.

For the real analytic continuation assertion, v=Im(exp(-i c)u) is real analytic and zero on the nonempty open set W. The real analytic identity principle on a connected open set makes v zero on Omega. One direct proof is to take the set of points where all derivatives of v vanish. It is closed by continuity of derivatives and open by convergent Taylor series. It contains W, so it equals Omega.

For the loop assertion, set alpha=Im(du/u). Local smooth arguments show that alpha is locally a gradient. For any piecewise C^1 closed loop, choose consecutive local arguments along the loop. Their endpoint difference is 2 pi times an integer, so the period integral belongs to 2 pi Z. If every closed-loop period vanished, fix a base point, integrate alpha along piecewise C^1 paths, and add an initial argument of u at that base point. Vanishing periods make the result path independent. Local arguments show that it is a smooth phase lift of u. The cutoff proof would then force constant phase on W, and real analytic continuation would force constant phase throughout Omega. This contradiction proves existence of a nonzero period in each W.

## Immediate original-problem connection, still to be closed

Equal far fields are expected to give a common field in the unbounded common exterior. A bounded chamber exposed by the difference of two obstacles should inherit zero values on its whole boundary. Such a chamber need not have a smooth or Lipschitz boundary, which is why the cutoff lemma was formulated without boundary regularity. The coefficient-one plane-wave asymptotics prevent the exterior total field from being constant-phase on any open set. Therefore a genuine comparison chamber must carry nonzero phase periods.

The geometric chamber construction and the precise scattering dependencies are NOT yet verified in this draft. Even if all those implications are proved, this is only a necessary obstruction to nonuniqueness: the first unresolved arrow toward the original full theorem is an exclusion of the required phase periods for actual sound-soft scattering comparison chambers. Radiation by itself has not been shown to give that exclusion.

## Adverse-test obligation

The claim that a simply connected chamber alone gives a phase lift is not part of the theorem: it is the nonzero component W, after removing the zero set, that must admit a lift. Smooth-ball eigenfields with vortex axes will be examined explicitly. A coefficient-one plane wave plus an outgoing point-source field will also test whether radiation alone can forbid circulation.


---

# Comparison chambers and a phase-period obstruction

Status: PROVED-IN-DRAFT under the explicit field hypotheses below, and CONDITIONAL as a connection to the original scattering problem. There is no accepted fact dependency: the phase lemma's two submission calls returned tool errors. This document is an exploratory continuation of that same candidate, not a verified corollary.

## Exact hypotheses

Let D_1 and D_2 be admissible obstacles from PROBLEM.md: bounded open subsets of R^3 with one-sided smooth embedded boundaries and connected exteriors G_j=R^3\cl(D_j). The sets and their boundaries may be disconnected. Let H be the unbounded connected component of G_1 intersect G_2. Fix the original k>0 and unit vector d, and put p_d(x)=exp(i k x.d), with coefficient exactly one.

Assume fields U_j on G_j have all the following properties:

1. U_j is real analytic in G_j, continuous on cl(G_j), and belongs to H^1(G_j intersect B_R;C) for every sufficiently large R. Here B_R is the open ball of radius R centered at the origin, and H^1 means square integrability of the function and first weak derivatives on the indicated bounded set.
2. (Delta+k^2)U_j=0 in G_j, and U_j=0 at every point of boundary(D_j).
3. U_j=p_d+s_j, with s_j(x)=O(1/|x|) uniformly at infinity.
4. U_1=U_2 on H.

Hypothesis 4 is equality of the exterior fields, not an unproved replacement of the original data equality. The route from equal far fields to 4, and the classical boundary-regularity input in 1, must be accounted for separately when claiming a theorem directly from PROBLEM.md. This draft states exactly where it uses them.

## Chamber construction without a regularity assumption on its boundary

Define E_j=G_j\cl(H). These sets are open and bounded: a large ball contains both obstacle closures, and every point outside that ball lies in H. If D_1 != D_2, at least one E_j is nonempty.

To prove the last assertion, one-sidedness implies D_j=int(cl(D_j)): at a boundary point, the local exterior side prevents that point from being interior to the closure. If both D_2 were contained in cl(D_1) and D_1 in cl(D_2), their closures, and then their interiors, would agree. Otherwise, for some ordering there is a point x in the open set D_2\cl(D_1). It lies in G_1 and has a neighborhood in D_2 disjoint from H, so x is outside cl(H) and belongs to E_1.

Fix a connected component Omega of a nonempty E_j, and let ell be the other index. Every boundary point of Omega is either on boundary(D_j), or lies in G_j intersect boundary(H). To check this, a boundary point belongs to cl(G_j). If it is inside G_j and outside cl(H), a connected ball in the open set E_j that meets Omega would lie in the same component and make the point interior to Omega. If it were inside H, a ball in H would miss Omega. The only remaining possibility inside G_j is boundary(H).

For x in G_j intersect boundary(H), one has x in boundary(D_ell). Indeed, x cannot be in D_ell because a small ball there would miss H. It cannot be in G_ell because a connected ball in G_j intersect G_ell meeting H would belong to H, making x interior. Thus continuity, equality on H, and the whole-boundary Dirichlet condition give U_j(x)=U_ell(x)=0. At a point on boundary(D_j), the same zero value follows directly from hypothesis 2.

Consequently u=U_j restricted to Omega is in C^2(Omega) intersect C(cl(Omega)) intersect H^1(Omega;C), solves the Helmholtz equation, and is zero on the entire boundary of Omega. This construction includes bounded components of the common exterior that may be enclosed by the union of the two obstacles; it does not silently discard them. No Lipschitz claim is made for boundary(Omega).

## Constant phase is incompatible with the prescribed incidence

No U_j can be made real by multiplication by a constant exp(-i c) on any nonempty open subset of G_j. If it could, real analyticity and connectedness would make Im(exp(-i c)U_j)=0 throughout G_j. Choose a unit vector e perpendicular to d and let

    x_T = T e + ((c+pi/2)/k) d,     T -> infinity.

For all large T this point belongs to G_j. The imaginary part of exp(-i c)p_d(x_T) equals one, whereas exp(-i c)s_j(x_T) tends to zero. This contradicts the asserted real-valuedness. The same argument excludes U_j=0 on any open subset.

Applying the *unverified draft argument* of 01_PHASE_RIGIDITY_DRAFT.md, every connected component W of {x in Omega:U_j(x)!=0} must therefore contain a piecewise C^1 closed curve gamma such that

    integral_gamma Im(dU_j/U_j) = 2 pi m,     m in Z\{0}.

In a complete proof submission this cutoff argument must be included in full unless its fact has first been accepted. No accepted fact_id exists in this round.

## A concrete amplitude consequence and its directional quantifiers

Every such nonzero-period loop gamma contains a point with |s_j|>1. Suppose instead that |s_j|<=1 at every point of gamma. Let

    q_j = exp(-i k x.d) U_j = 1 + exp(-i k x.d)s_j.

The nonzero values q_j(gamma) lie in the closed disk of radius one centered at one. Every nonzero point of that disk has strictly positive real part: if Re(q)=0 and |q-1|<=1 then 1+(Im(q))^2<=1, so q=0. Thus q_j(gamma) has a continuous principal argument in (-pi/2,pi/2) with equal initial and final values. Its period is zero. The phase k x.d of the plane wave also has zero period on a closed loop, so U_j would have zero period, a contradiction.

More generally, if |s_1(x)|<=1 for every x in G_1, then E_1 must be empty: q_1 has a global principal argument on its nonzero set, which gives a phase lift on every possible W and contradicts the cutoff argument. It follows that D_2 is contained in cl(D_1), and in fact D_2 is contained in D_1 because D_2 is open and D_1=int(cl(D_1)).

This is an inclusion conclusion with an orientation. It is NOT full uniqueness from an amplitude bound on only one obstacle. If the bound |s_j|<=1 holds on both G_1 and G_2, applying both inclusions yields D_1=D_2. For a nested comparison D_1 contained in D_2, the bound for the smaller obstacle alone excludes strict enlargement.

These are conditional uniqueness criteria for solution-dependent hypotheses. No proof that arbitrary sound-soft obstacles satisfy the amplitude bound, or have trivial phase periods, is supplied or claimed.

## First remaining arrow

At the mathematical program level, after establishing the usual forward-solution properties and equality on H, the missing implication is:

    actual comparison chamber for two sound-soft obstacles with equal data
        => at least one of its nonzero field components admits a real phase lift.

Neither smoothness/simple connectedness of the chamber itself, nor a plane wave plus an outgoing correction, proves this. The adverse examples in the next public draft test precisely those attempted shortcuts. At the verification level, even the cutoff lemma remains unaccepted because the verifier tool returned errors, so no conclusion here is a fact-graph result.


---

# Exact adverse tests for the phase-lift route

Status: PROVED-IN-DRAFT by the written calculations below; not verifier accepted. These tests are parts of the same phase/current mechanism. Neither constructs a pair of sound-soft obstacles with equal far fields.

## Test A: a smooth simply connected Dirichlet chamber with a vortex

Fix any k>0. For t>0 put

    g(t)=sin(t)-t cos(t),     f(t)=g(t)/t^3,

and set f(0)=1/3. The power series of sine and cosine show that f is an even real analytic function at zero: its first terms are 1/3-t^2/30+t^4/840. Thus x -> f(k|x|) is real analytic in R^3.

There is a first positive zero T of g in (pi,3pi/2). Indeed, g'(t)=t sin(t), so g is strictly increasing on (0,pi), with g(0)=0 and g(pi)=pi. It is strictly decreasing on (pi,3pi/2), where its final value is -1. The intermediate value theorem and strict monotonicity give the unique zero in this interval, and there is no earlier positive zero. In particular f(t)>0 for 0<=t<T.

On the ball Omega={x:|x|<T/k}, define

    u(x)=(x_1+i x_2) f(k|x|).

Here x_1,x_2,x_3 are orthonormal Cartesian coordinates. The ball has smooth boundary and is simply connected. The field is real analytic on its closure and zero on its whole boundary. The Helmholtz equation follows directly, rather than by invoking a special-function table. For t>0,

    f'(t)=sin(t)/t^2 - 3g(t)/t^4,
    f''(t)=cos(t)/t^2 - 5sin(t)/t^3 + 12g(t)/t^5,
    f''(t)+(4/t)f'(t)=-f(t).

For any radial F(r), direct differentiation gives

    Delta(x_j F(r))=x_j(F''(r)+(4/r)F'(r)),    j=1,2.

Set F(r)=f(kr) to obtain (Delta+k^2)u=0 away from zero; analyticity gives the equation at zero as well.

The zero set inside Omega is exactly the segment of the x_3-axis. Its complement W is connected. For 0<rho<T/k, the loop

    gamma(t)=(rho cos(t),rho sin(t),0),    0<=t<=2pi,

satisfies u(gamma(t))=rho f(k rho) exp(i t). Therefore integral_gamma Im(du/u)=2pi. In particular u has no real phase lift on W, despite simple connectedness of Omega and smoothness of its entire boundary.

This refutes the shortcut 'a simply connected comparison chamber is enough for the cutoff proof to force constant phase.' Removing the nodal set changes the topology. It does not refute the actual phase-lift lemma, whose hypothesis is explicitly on W. This is an auxiliary Dirichlet eigenfield, not a coefficient-one scattering field.

## Test B: an outgoing coefficient-one field with a vortex and zero net flux

Keep the prescribed k>0 and arbitrary prescribed d in S^2. There is no normalization or rescaling of the incident field. Write

    r=|x|,     z=x.d,
    a=1/(2k),
    A=(-sqrt(3)+i)/(4k)=a exp(5 pi i/6),
    U(x)=exp(i k z)+A exp(i k r)/r,     x != 0,
    s(x)=A exp(i k r)/r,
    z_0=(3-pi)/(6k).

Both terms solve (Delta+k^2)U=0 away from zero. The scattered term is exactly outgoing:

    partial_r s-i k s=-A exp(i k r)/r^2,

so r(partial_r s-i k s) tends to zero. Its far-field coefficient is the constant A. The incident coefficient is exactly one.

### Complete zero set

If U=0, taking absolute values gives r=|A|=a. On this sphere the equation becomes

    exp(i k z)=-exp(i(5pi/6+1/2))
              =exp(i(1/2-pi/6)).

Thus kz=1/2-pi/6+2pi m for some integer m. Since |kz|<=1/2 on this sphere and 3<pi<4, only m=0 is possible. Hence the zero set is exactly

    C={x:|x|=a, x.d=z_0}.

It is a circle because -a<z_0<0. Let b=sqrt(a^2-z_0^2)>0 and choose a unit vector e perpendicular to d. One point of this circle is x_0=b e+z_0 d.

### A nonzero phase period

Use local coordinates (r,z) in the meridional plane through e and d near x_0, with x=sqrt(r^2-z^2)e+z d. This chart is smooth near (a,z_0) because a>|z_0|. Divide U by its constant value exp(i k z_0) of the incident factor at x_0. At the root its first-order part is

    L(delta r,delta z)=delta r/a+i k(delta z-delta r).

To check it, the radial derivative of the scattered term at the root is (i k-1/a)(-exp(i k z_0)), and the z derivative of the incident term is i k exp(i k z_0). In real and imaginary coordinates the derivative matrix is

    [ 1/a    0 ]
    [ -k     k ],

with determinant k/a>0.

For sufficiently small epsilon>0, take the closed curve defined in these coordinates by delta r=epsilon cos(t), delta z=epsilon sin(t), 0<=t<=2pi. The resulting spatial curve lies near x_0 and misses C. Taylor's formula gives the uniformly valid expression

    exp(-i k z_0)U = epsilon L(cos(t),sin(t)) + O(epsilon^2).

Because the real-linear map L is invertible, the minimum of |L(cos(t),sin(t))| on the compact parameter circle is a positive number c. Choose epsilon so the remainder is bounded by c epsilon/2. The straight homotopy removing that remainder never meets zero. The ellipse L(cos(t),sin(t)) has winding +1: continuously remove the lower-left entry -k while keeping the positive diagonal entries 1/a and k, then continuously change those diagonal entries to one. Every matrix in these homotopies is invertible with positive determinant. Thus the original U along the spatial loop also has winding +1 and phase period 2pi. A global real phase lift on the exterior nonzero set is impossible.

Here winding can be defined as the total continuous change of argument divided by 2pi. It is an integer for a closed curve and cannot change under a homotopy through nonzero curves, because it varies continuously while taking integer values. This justifies the homotopy argument without a numerical plot or finite sample.

### The total current has zero flux through every centered sphere

For a complex field V define its current by J_V=Im(conj(V) grad V). For any R>0 put t=kR and mu=hat(x).d on the sphere |x|=R. Let d omega denote area on the unit sphere. Direct integration gives

    integral_{S^2} exp(i t mu) d omega = 4pi sin(t)/t,
    integral_{S^2} mu exp(i t mu) d omega
        = -4pi i (t cos(t)-sin(t))/t^2.

These follow by integrating 2pi integral_{-1}^1 exp(i t mu) d mu and differentiating in t. The plane-wave current contributes zero net flux because integral_{S^2} mu d omega=0. The spherical scattered wave contributes 4pi k |A|^2. The sum of the two cross terms before taking the imaginary part is

    4pi [ A exp(i t)(i t-1) sin(t)/t
          +conj(A) exp(-i t)(t cos(t)-sin(t))/t ].

Write B=A exp(i t). Its imaginary part divided by 4pi is

    sin(t) Re(B)-cos(t) Im(B)=-Im(A).

Consequently

    integral_{|x|=R} J_U.n dS = 4pi (k|A|^2-Im(A)) = 0,

because |A|=1/(2k) and Im(A)=1/(4k)=k|A|^2. This proves the flux balance directly, without using an unexamined optical-theorem citation. The field is singular at the origin, but the asserted flux identity is on spheres of every positive radius where it is smooth.

Zero net flux is a necessary property of a classical sound-soft field: div J_U=0 in the exterior, and U=0 makes J_U=0 on the obstacle boundary. Integrating over the exterior truncated by a sphere yields zero outer flux. This necessity alone is therefore too weak to exclude phase vortices.

### Why this is not a counterexample to PROBLEM.md

The only zero set of U away from its singular origin is the one-dimensional circle C. It cannot contain any nonempty smooth embedded two-dimensional obstacle boundary. For example, a local parameterization of such a boundary has rank two, whereas a surface contained in the circle would have all tangent vectors in its one-dimensional tangent space. The field also has a pole at the origin. Thus this U is not the sound-soft scattering solution of any admissible obstacle, and supplies no pair with equal data.

It does refute the proposed intermediate inference

    coefficient-one plane wave + outgoing correction + zero total flux
        => absence of nonzero phase circulation.

The obstruction remaining in the original problem must use the entire Dirichlet boundary condition and the comparison geometry, beyond this flux balance. The example also realizes the amplitude threshold from the chamber argument: |s|=a/r, so any small meridional loop around C crosses into |s|>1.

