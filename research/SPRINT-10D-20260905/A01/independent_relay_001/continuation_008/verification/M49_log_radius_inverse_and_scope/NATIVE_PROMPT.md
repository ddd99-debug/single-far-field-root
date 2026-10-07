Run_id: 20260908T230959Z_323abe22305b. Statement: # Exact statement: log-radius inverse test in all-growth holomorphic spaces

Let k=1, let a<b be the first two positive zeros of j_1, and set
Psi(theta)=theta_x+i theta_y, U_0=j_1(r)Psi,
kappa_R=j_1'(R), and tau=y_1(b)/y_1(a).
Use the exact canonical first velocity f_R and first outgoing
field V_p from the complete carrying construction.

Let Q={theta in C^3:theta.theta=1}, let O(Q) have its compact-open
topology, and take real log-shapes g_R in its subspace of functions
real on S^2. Write D_l=(2l-1)!! and E_l=(2l+1)!!.
For sequences define p_T(c)=sup_(l,m) T^l|c_lm| and require
p_T(c)<infinity for every T>0. The incident space consists of
the regular series with coefficients A_lm such that A_lm/E_l
satisfies these bounds; the outgoing space has coefficients
gamma_lm such that gamma_lm D_l satisfies them. The regular
series is entire on C^3; the outgoing series is holomorphic on
C* times Q, smooth on all real r>0, and radiating.

The following are exact assertions, with complete proofs in
PROOF.md and FRECHET_INVERSE_COUNTERMODEL.md.

1. **Actual nonlinear map and linear inverse.** The full pair map

       rho_R=R exp(g_R),
       B_R(g,v,s)=v(rho_R theta)+s(rho_R,theta)

   takes values in O(Q)^2, is continuous, and has continuous
   iterated differentials and holomorphic finite-dimensional
   complex parameter families. Real shapes near zero give
   positive nested smooth radial graphs. O(Q) is topologically
   equivalent to the supergeometric spherical coefficient space,
   including every azimuthal order.

   At (g,v,s)=(0,U_0,0), its real differential is

       L_R=delta v(Rtheta)+delta s(R,theta)
                                      +R kappa_R Psi delta g_R.

   Its range is exactly ker ell, where

       ell(F)=Im int bar(Psi)(F_b-tau F_a)dOmega.

   On that hyperplane it has a continuous real-linear right
   inverse with the explicitly proved geometric seminorm
   rescalings for normalized j/y interpolation. The missing
   component has real dimension one. The fixed canonical
   direction (f_R/R,p-U_0,V_p) belongs to the kernel.

2. **Exact nonlinear removal of the missing equation.** Set
   e=(0,i Psi) and Pi F=F-ell(F)e/ell(e), where ell(e)=8pi/3.
   For the actual trial field U=v+s and real log-shapes define

       A_R=rho_R^2(theta-grad_S g_R).grad_x U(rho_R theta),
       J_(g,U)(F)=Im[int bar(F_b)A_b-int bar(F_a)A_a].

   These are the exact radial-graph normal and area factors.
   The true moving-shell flux satisfies J_(g,U)(B)=0. At the base,

       J_(0,U_0)(e)=-b^2 kappa_b ||Psi||^2 !=0.

   Consequently in a sufficiently small real neighborhood of
   the base, Pi B=0 is equivalent to B=0. This equivalence does
   not assert that the projected equation has been solved.

3. **Failure of the specified polynomial tame estimate.** For every
   open neighborhood U of zero in the real compact-open shape
   space, there is one fixed output compact K in Q for which no
   estimate

       P_K(h_0(R exp(g)))
          <=C[1+sum_(i=1)^j P_(M_i)(g)]^d, g in U

   holds for any finite collection of input compact seminorms,
   finite power d, and constant C. Here
   h_0(r)=-i exp(ir)/r is the actual outgoing monopole.
   The same failure holds for its Taylor remainder after
   subtracting h_0(R)+R h_0'(R)g. Allowing finitely many fixed
   derivative seminorms does not change the conclusion.

   The test is realized by real polynomials g_n=c(t/B)^n,
   tending to zero with all fixed derivatives on S^2. On a
   fixed complex compact the exact output can have magnitude
   R^(-1)exp(R exp(x_n)-x_n), with
   x_n>=c(A/B)^n/2 and A>B. Every finite polynomial in the
   chosen input seminorms grows only geometrically in n.

   The same contradiction applies to the actual projected pair
   map Pi B on an open product neighborhood: compare its field
   values with and without an arbitrarily small independent
   outgoing monopole. The finite-rank projection cannot remove
   that output growth. The failure also holds about fixed
   log-shape backgrounds and along trial parameter paths
   g_R(epsilon)=epsilon f_R/R+epsilon^2 eta_R, which preserve
   the canonical first radial velocity. These are trial inputs
   testing a uniform estimate, not zero-boundary solutions.

   The quantifier is essential: for each open neighborhood
   there exists a sufficiently large fixed output compact.
   It is not claimed that local control on every preassigned
   compact fails after controlling a suitable input compact.

4. **Exact Frechet method countermodel.** Separately, fix R and
   g=f_R/R. The explicit model equation

       u-epsilon g exp(u)=0 in O(Q)

   has identity u-linearization at (0,0) and prescribed derivative
   u'(0)=g. Its log-radius tangent R u'(0)=f_R is canonical.
   Nevertheless it has no O(Q) solution for every sufficiently
   small nonzero real epsilon. On the actual canonical latitude
   curve, a coordinate w makes g=w+C/w with C>0; the zero of g
   forces the local inverse branch, and at its first positive
   critical value differentiation gives a contradiction.

   Every fixed-order jet still exists:
   u_N=sum_(n=1)^N [n^(n-1)/n!]epsilon^n g^n has residual
   O(epsilon^(N+1)) in every compact seminorm. Each coefficient
   has finite azimuthal support and A1 angular decay. The
   parameter-series radius in the P_M seminorm is
   1/(e P_M(g)); its infimum over all compacts is zero.

   This is a scalar inverse-method countermodel, not the
   physical boundary equation and not a scattering counterexample.

These conclusions disprove the proposed inference from a continuous
Frechet right inverse and all finite jets to convergence, and rule
out the specified finite-seminorm polynomial tame/Newton estimate
for the actual log-radius map in the natural compact grading.
They do not rule out other weighted scales, nonlinear input-dependent
losses, a correlated exact solution manifold, or another convergence
argument. No exact physical equal-data family or physical
nonexistence theorem is asserted. There is no continuation to
epsilon=1 and no resolution of the original fixed coefficient-one
plane Goal. No native verdict is used as a mathematical premise.



# Additional exact scope countertest for the outgoing class

With the same smaller radius a, for any fixed real y with 0<|y|<a/2, the exact translated outgoing monopole s_y(x)=exp(i|x-y|)/|x-y| solves the Helmholtz equation and the Sommerfeld condition on the full exterior of both base balls and all sufficiently small radial perturbations. It is smooth on full collars of both boundaries and can be made arbitrarily small in each finite collection of physical exterior norms by nonzero scalar multiplication. Nevertheless its exterior restriction cannot have a spherical outgoing expansion with gamma_lm D_l supergeometric in every T: that expansion would extend smoothly to R3 minus {0}, and unique continuation on R3 minus {0,y} would contradict the true pole at y. This proves the proposed all-positive-radius outgoing space is a proper restriction of the relevant physical exterior trial-field class. It does not assert any zero total boundary or same-data pair. The complete proof is appended in ROOT_OUTGOING_SPACE_SCOPE.md.
. Proof:
# Log-radius boundary map: exact cokernel removal and failure of finite-loss tame estimates

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
Bounded inverse-method test. No previous native verdict is a premise.
The actual map below is well defined in all-growth holomorphic spaces,
and its spherical linearization has a continuous right inverse after
one real projection. We prove an exact nonlinear removal of that
projection's missing direction. We also prove a specific obstruction:
on an open neighborhood in the natural compact-open topology, the
projected actual map admits no finite-seminorm polynomial tame
estimate. This prevents the proposed fixed-loss Newton estimate; it
does not prove nonexistence of a correlated exact solution family.

## 1. The actual all-growth spaces and the boundary map

Normalize k=1,d=e_z and keep the first two positive j_1 roots a<b.
Put Psi(theta)=theta_x+i theta_y, U_0=j_1(r)Psi, and
kappa_R=j_1'(R). The complex angular quadric is

    Q={theta in C^3:theta.theta=1}.

All squares are bilinear. Let O(Q) have compact-open seminorms
P_M(F)=sup_(theta in Q, ||theta||<=M)|F(theta)|, M>=1.
The real subspace consists of functions real-valued on S^2.
Increasing M through the integers gives the same topology.

For a coefficient sequence c=(c_lm), define

    p_T(c)=sup_(l,m) T^l |c_lm|, T>0,
    S={c:p_T(c)<infinity for every T>0}.                (1.1)

These are supergeometric, not a fixed factorial-type class.
Multiplicities 2l+1 and any fixed powers of l can be absorbed
by increasing T. Let D_l=(2l-1)!! and E_l=(2l+1)!!.

The regular incident space consists of the series

    v(x)=sum A_lm j_l(r)Y_lm(theta), A_lm/E_l in S.       (1.2)

These are entire Helmholtz functions on C^3. The outgoing space is

    s(r,theta)=sum gamma_lm h_l(r)Y_lm(theta),
                                    gamma_lm D_l in S. (1.3)

Its members are holomorphic on C* times Q, radiating on the real
exterior, and smooth on every real annulus r0<=r<=M with r0>0.
The basis Y_lm is orthonormal on S^2 and complexified by its
homogeneous harmonic polynomial.

Here are the convergence details needed for these assertions.
The exact finite Hankel formula gives on r0<=|r|<=M

    |h_l(r)|<=exp(2M) D_l r0^(-l-1).                   (1.4)

Indeed after reversing its finite sum, the ratio of the absolute
(l-p)-term to the leading D_l|r|^(-l-1) term is at most |r|^p/p!;
the exponential factor in h_l costs at most exp(M).
The full regular solid-harmonic series is

    j_l(r)Y_lm(theta)=H_lm(x)
       sum_(q>=0)(-1)^q(x.x)^q/[2^q q!(2l+2q+1)!!].

On |x|<=M, the homogeneous polynomials H_lm are bounded by
C^l(1+l)^q M^l uniformly in m. For example real-sphere suprema
are bounded by sqrt((2l+1)/(4pi)) by the addition formula;
polarization of a degree-l polynomial bounds its complex
extension by (sqrt(2)e)^l times that supremum, since
l^l/l!<=e^l and ||Re x||+||Im x||<=sqrt(2)||x||.
The remaining radial series is bounded by
E_l^(-1)exp(C_M/[2(2l+3)]).
These estimates and (1.1) prove all compact convergence claims,
including all derivatives by local Cauchy estimates. They do
not reuse a real-radius estimate at complex r.
Outgoing radiation follows by identifying the smooth trace on
any real sphere with its unique outgoing spherical extension.

For g_a,g_b in O(Q), put

    rho_R(theta)=R exp(g_R(theta)),
    B_R(g,v,s)(theta)=v(rho_R(theta)theta)
                                     +s(rho_R(theta),theta). (1.5)

Since rho_R never vanishes, B_R belongs to O(Q). For real g_R
near zero on S^2 the two graphs are genuine positive nested
radial obstacles. Their outward normal and area are the actual
ones of those graphs. No sound-soft condition is imposed on a
trial input; that is the equation B=0 to be solved.

The map (1.5) is continuous in the stated compact-open and sequence
topologies. To see this directly, fix a compact K in Q and a
base g. A small change of g on K places rho_R(K) inside one
fixed compact annulus of C*, and rho_R(theta)theta inside one
fixed compact subset of C^3. Equations (1.2)--(1.4), at one
sufficiently large T depending on those compacts, uniformly
control the series and all required derivatives. Composition
is then continuous. The same estimates on compact parameter
sets show holomorphy along every finite-dimensional complex
parameter family and continuity of all iterated differentials.
The real graph problem is the restriction to real g_R; it is
real analytic in this sense.

Thus the log-radius change genuinely repairs the failure of
well-definedness in O(Q). It does not yet provide a nonlinear
inverse theorem.

## 2. O(Q), supergeometric coefficients, and the actual linear inverse

We justify both directions of the angular correspondence rather
than assume that merely local analytic traces are sufficient.

A supergeometric spherical series is holomorphic on all Q:
the complex addition identity is

    sum_m |Y_lm(theta)|^2
        =(2l+1)P_l(||theta||^2)/(4pi)
        <=(2l+1)(2||theta||^2)^l/(4pi).

This identity is the complexified polynomial addition formula;
the last bound follows from the Legendre integral for u>=1.
Multiplying by (1.1), summing in m and then in l proves uniform
convergence on every compact set and the continuous estimate
P_M(F)<=C_M p_T(F_lm) for a sufficiently large T depending on M.

Conversely, let F be holomorphic on Q. Write L_1,L_2,L_3 for
the real rotation generators on S^2, with
Delta_S=L_1^2+L_2^2+L_3^2. Fix s>0 and an integer q>=1.
A word of length 2q in these generators applied to F can be
written as a mixed derivative, once in each variable, of

    F(exp(z_1 A_1)...exp(z_(2q) A_(2q))theta),

where each A_j is one of the three real skew rotation matrices.
For |z_j|<=s/(2q), all points in this polydisc belong to Q and
have norm at most exp(s): real rotations have norm one and
the imaginary rotation factor has norm at most exp(|Im z_j|).
The multivariable Cauchy estimate therefore bounds that word
by (2q/s)^(2q) P_(exp(s))(F). Expanding Delta_S^q has 3^q such
words. Integration by parts against an orthonormal Y_lm gives

    |F_lm|<=sqrt(4pi) P_(exp(s))(F)
                 [12 q^2/(s^2 l(l+1))]^q, l>=1.        (2.1)

Take q=floor(sl/(4sqrt(3))) for sufficiently large l. The bracket
is at most 1/4; hence

    |F_lm|<=C_s P_(exp(s))(F)
                   exp[-s log(4) l/(4sqrt(3))].         (2.2)

Low degrees are bounded directly by the real-sphere supremum.
Since s is arbitrary, (2.2) proves all the bounds (1.1).
It also proves continuity from O(Q) to S. Thus the map in
(1.5) really takes values in the sequence space on which the
linear radial interpolation is defined, not merely in a
potentially larger unspecified angular class.

The reconstructed series equals the original F: their complete
spherical coefficients agree, hence so do their smooth real-sphere
restrictions. A holomorphic function on Q vanishing on S^2
vanishes in a complex coordinate neighborhood by the identity
theorem on its open totally real chart, and then on the connected
quadric by continuation. This justifies the asserted representation,
not only a bound on coefficients of its real restriction.

At (g,v,s)=(0,U_0,0), the differential is

    L(delta g,delta v,delta s)_R
          =delta v(Rtheta)+delta s(R,theta)
                              +R kappa_R Psi delta g_R. (2.3)

Let tau=y_1(b)/y_1(a)=a^2 kappa_a/(b^2 kappa_b), and define

    ell(F)=Im int_(S^2) bar(Psi)(F_b-tau F_a)dOmega.     (2.4)

The real range of L is exactly ker ell. The radial j/y traces
have complete l=1 compatibility, and the shape image contributes
every degree-one vector with real Psi coefficient. More explicitly,
if

    P_1(F_b-tau F_a)=delta_+ Psi+delta_- bar(Psi)+delta_0 t

and ell(F)=0, then delta_+ is real. Put eta_R=R delta g_R and choose

    eta_b=0,
    eta_a=-1/(tau kappa_a) {
       delta_+ +(5/4)[delta_- bar(Psi)^2+bar(delta_-)Psi^2]
                +(5/2)[delta_0 t bar(Psi)+bar(delta_0)t Psi] }. (2.5)

The minus sign is appropriate to a prescribed target F in (2.3).
The exact identities P_1(Psi bar(Psi)^2)=(4/5)bar(Psi) and
P_1(Psi t bar(Psi))=(2/5)t, with the respective paired terms
having zero l=1 projection, show that

    H_R=F_R-kappa_R Psi eta_R

satisfies P_1 H_b=tau P_1 H_a.

Use the exact radial interpolation, for l!=1,

    alpha=[H_a y_l(b)-H_b y_l(a)]/Delta_l,
    beta=[j_l(a)H_b-j_l(b)H_a]/Delta_l,
    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a).

The complete first/second/third finite-order proofs establish
that Delta_0!=0, Delta_l>0 for every l>=2, and

    Delta_l=(b/a)^l/[a(2l+1)](1+O(1/l)).
 
Their exact normalized Bessel formulas give all-tail estimates

    |alpha_lm|/E_l
       <=C[b^(-l)|H_b,lm|+(a/b^2)^l|H_a,lm|],
    |beta_lm|D_l
       <=C[a^l|H_a,lm|+(a^2/b)^l|H_b,lm|].             (2.6)

For l=1 choose alpha=0,beta=H_a/y_1(a). Every finite exception
only contributes a bounded finite-dimensional term.
Define delta v with regular coefficients alpha+i beta and
delta s with outgoing coefficients -i beta. Equation (2.6)
proves a continuous real-linear right inverse of (2.3) on ker ell,
with explicit geometric seminorm rescalings. In the regular
part, beta/E=(beta D)/(D E) introduces no additional loss.

The canonical direction is in this kernel:

    delta g_R=f_R/R, delta v=p-U_0, delta s=V_p,

by the full canonical first-order boundary identities. The
right inverse itself does not select this tangent. When testing
a continuation with the tangent prescribed, one fixes this
kernel direction separately and uses a right-inverse correction
only from order epsilon^2 onward. The assertion here is only
the continuous linear right inverse at the spherical base.

## 3. Exact nonlinear removal of the one real cokernel

The compatibility is not only a formal identity at each order.
It can be removed exactly near the base whenever a projected
nonlinear equation has actually been solved.

Let e=(0,i Psi) in the pair of boundary spaces. Then

    ell(e)=||Psi||_(L2)^2=8pi/3,
    Pi F=F-[ell(F)/ell(e)]e.                            (3.1)

Pi is a continuous real-linear projection onto ker ell.
For real g and a trial Helmholtz field U=v+s, use the actual
outward-from-the-ball normals on both graphs. On the real sphere,

    nu_R=(theta-grad_S g_R)/sqrt(1+|grad_S g_R|^2),
    dS_R=rho_R^2 sqrt(1+|grad_S g_R|^2)dOmega.

Set

    A_R(g,U)=rho_R^2 (theta-grad_S g_R).grad_x U(rho_R theta),
    J_(g,U)(F)=Im[int bar(F_b)A_b -int bar(F_a)A_a].      (3.2)

The evaluation of s and its spatial gradient uses the positive
real radial branch; it is defined on the whole actual shell by
(1.3). This functional is real-linear in F and continuous under
C^1 graph and C^1 field convergence on a fixed collar.

For F=B(g,v,s), the divergence theorem applied to
Im(bar(U)grad U) on the true moving shell gives the exact identity

    J_(g,U)(B(g,v,s))=0.                                (3.3)

At the base A_R=R^2 kappa_R Psi, so

    J_(0,U_0)(F)=-b^2 kappa_b ell(F),
    J_(0,U_0)(e)=-b^2 kappa_b ||Psi||^2 !=0.             (3.4)

Consequently in a sufficiently small real neighborhood of the
base, J_(g,U)(e) remains nonzero. If Pi B=0 there, then
B=c e with the real scalar c=ell(B)/ell(e). Equations (3.3)--(3.4)
force c=0. Therefore

    Pi B=0 if and only if B=0                           (3.5)

in that neighborhood. All normal and area factors are exact;
there is no dropped geometric term or assumed higher-order
current compatibility. This proves that the remaining obstacle
to an inverse construction is not the one-dimensional cokernel.
It does not assert existence of a solution to Pi B=0.

## 4. A precise actual-map obstruction to polynomial tame estimates

Here is the particular convergence estimate that fails.
Take any neighborhood U of g=0 in the real compact-open O(Q)
space. There exists a fixed compact K in Q for which, for every
finite collection of compact seminorms P_(M_1),...,P_(M_j),
every finite power d, and every constant C, the inequality

    P_K(h_0(R exp(g)))
       <=C[1+sum_i P_(M_i)(g)]^d, for all g in U,        (4.1)

is false. The same assertion holds after subtracting the
constant and linear Taylor terms at g=0. It follows that the
map cannot satisfy a fixed finite-loss polynomial tame estimate
in the natural compact seminorm grading on any open neighborhood.
In particular the proposed uniform quadratic Newton remainder
estimate of that kind is false. This claim does not concern
estimates with nonlinear, input-dependent seminorm indices or
methods on a restricted correlated solution set.

We prove this using actual positive real log-radius graphs and
the genuine outgoing monopole h_0(r)=-i exp(ir)/r.

Choose B>1 larger than all |theta_z| on a compact set controlling
some basic neighborhood contained in U. Fix c>0 and set

    g_n(theta)=c(theta_z/B)^n.

The functions g_n are real on S^2, holomorphic on Q, and converge
to zero on that controlling compact set. Hence g_n lies in U
for all sufficiently large n. On the real sphere they even
converge to zero in every fixed C^m norm.

Choose A>B and H_n=c(A/B)^n. For n large, put

    alpha_n=-arcsin(pi/(2H_n)),
    t_n=A exp(i alpha_n/n),
    theta_n=(i sqrt(t_n^2-1),0,t_n),                    (4.2)

where the square root is its fixed holomorphic branch near
the positive real A>1. These points lie in Q and in one fixed
compact K, independent of n. Exactly,

    g_n(theta_n)=sqrt(H_n^2-pi^2/4)-i pi/2=:x_n-i pi/2,
    x_n>=H_n/2 for all sufficiently large n.

Therefore rho_R(theta_n)=-iR exp(x_n), and

    |h_0(rho_R(theta_n))|
                         =R^(-1)exp(R exp(x_n)-x_n).   (4.3)

For each fixed M_i, on the other hand,

    P_(M_i)(g_n)<=c(M_i/B)^n.

Every finite polynomial in those input seminorms grows at most
exp(C_1 n). The logarithm of (4.3) is at least
R exp(H_n/2)-H_n-log R, which exceeds every C_1 n.
This proves (4.1) fails.

The Taylor terms that have been subtracted in a quadratic
remainder estimate are h_0(R) and R h_0'(R)g_n. Their absolute
values at theta_n are at most C_2(1+H_n); they cannot change
the conclusion. Fixed finite-order derivatives in an input
seminorm only add powers of n and fixed geometric factors,
so allowing such seminorms does not repair the estimate.

The test persists for the actual projected pair map Pi B.
Hold the inner log-radius zero and use g_n on the outer graph.
Compare trial fields U_0+lambda h_0 and U_0, where lambda is
any nonzero sufficiently small fixed complex number. Their
whole-boundary residual difference is exactly

    lambda [h_0(a), h_0(b exp(g_n))].

It is therefore a genuine field-direction difference of the
actual Helmholtz boundary map. On the real spheres these traces
stay bounded because g_n tends to zero smoothly there. Applying
Pi subtracts only a uniformly bounded coefficient times the
fixed polynomial e. On K that subtraction is bounded and cannot
cancel (4.3). If Pi B satisfied a finite-seminorm polynomial tame
estimate on an open product neighborhood, applying it to these
two inputs and subtracting would contradict (4.3).
The outgoing perturbation has a single spherical coefficient
and is arbitrarily small in every outgoing space (1.3).
The entire incident is unchanged.

There is likewise a direct field/shape mixed-derivative test:
the derivative of B in the monopole coefficient at log-shape g
is h_0(R exp(g)). The failure (4.1) is thus an exact failure
of polynomial tame control of that derivative over the shape
neighborhood, not an estimate on an unrelated auxiliary function.

## 5. The obstruction survives the prescribed canonical first tangent

The preceding estimate cannot be rescued by saying that only
the actual first velocity is allowed. Higher real log-shape
coefficients remain free in the proposed product neighborhood.

More generally fix any real g_0 in O(Q). For a sequence of zonal
polynomials eta_n=c(t/B)^n, consider g_0+eta_n. On a fixed
compact K containing the points in (4.2), g_0 is bounded by C_0.
Vary alpha through an interval of length O(H_n^(-1)) about zero.
Then

    eta_n(theta(A exp(i alpha/n)))=H_n exp(i alpha).

At the two choices alpha=+M/H_n and alpha=-M/H_n, with one
fixed sufficiently large M>C_0+pi/2+2, the imaginary part of
g_0+eta_n lies on opposite sides of -pi/2 for all sufficiently
large n. The intermediate value theorem gives a choice
|alpha_n|<=M/H_n with imaginary part exactly -pi/2.
Its real part is at least H_n/2. Equation (4.3) and the same
failure of every finite-seminorm polynomial bound follow.
On the compact set defining the neighborhood, eta_n still
tends to zero. Thus the obstruction holds about each fixed
background g_0, not only zero.

In particular consider actual parameter paths with the canonical
first derivative,

    g_R(epsilon)=epsilon f_R/R+epsilon^2 eta_(R,n),      (5.1)

with eta_(a,n)=0 and eta_(b,n) a real zonal polynomial.
Then d/d epsilon of R exp(g_R) at zero is exactly f_R.
At any fixed sufficiently small nonzero epsilon_*, the preceding
construction applies with g_0=epsilon_* f_b/b and eta multiplied
by epsilon_*^2. All compact-input estimates remain only geometric
in n, whereas (4.3) still holds along suitable points of a fixed
complex compact. The real surfaces remain arbitrarily close
to the canonical trial graphs.

The field paths can similarly retain their first coefficients
by adding epsilon^2 lambda h_0 to the common trial field.
Comparing that path with the unperturbed trial field isolates
the same monopole trace. No first incident or outgoing coefficient
has been changed. These paths are trial inputs to the boundary
map, not claimed zero-boundary solutions; their role is to test
the uniform estimates needed on the proposed open neighborhood.

## 6. What this exact test decides

The all-growth log-radius formulation has three rigorously
separate properties:

- the full boundary map is well defined and continuous in O(Q),
  with all finite-dimensional holomorphic parameter families;
- after one real projection, its spherical differential has an
  explicitly continuous geometric-scale right inverse, and
  the true nonlinear flux removes the projected-out equation;
- the actual projected map and its field-direction derivative
  fail every finite-seminorm polynomial tame estimate of (4.1)
  on an open compact-open product neighborhood, including one
  that permits the canonical tangent and arbitrary higher
  corrections.

Thus these facts do not justify an ordinary Banach inverse
theorem or a fixed-loss polynomial tame Newton argument in the
tested natural grading. Continuity of a Frechet right inverse
alone is not a convergence theorem. The separate exact model
in FRECHET_INVERSE_COUNTERMODEL.md makes that logical failure
concrete even with an identity linearization and the same
canonical first log-radius tangent.

This packet does not rule out another weighted scale with
input-dependent losses, a restricted exact solution manifold,
or another convergent construction. It establishes no exact
equal-data family and no physical nonexistence theorem. It
does not change the finite-N construction or the original
fixed coefficient-one plane Goal.

All statements use complete earlier proofs and the explicit
calculations above. No new numerical calculation, native
verification, installation, Git/GitHub, Goal/B operation, or
recursive worker was performed by this author.


# Complete accompanying file: FRECHET_INVERSE_COUNTERMODEL.md

```text
# A Frechet inverse countermodel with the actual canonical log-radius tangent

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
This is an exact method countermodel, not a Helmholtz boundary
equation. It shows why holomorphic all-growth composition, a
continuous even lossless right inverse, and realizability of all
finite jets do not by themselves imply a convergent exact family.

## 1. The model and its actual prescribed tangent

Use one of the two radii R=a,b and the exact canonical velocity
f_R of the complete first-order construction. Set

    g(theta)=f_R(theta)/R in O(Q), real on S^2.

The complete earlier proof establishes that K_R is nonzero entire
and gives the exact holomorphic expression

    g(theta)=-[Psi K_R(t)+Psi_minus K_R#(t)]/(R kappa_R),
    Psi=theta_x+i theta_y, Psi_minus=theta_x-i theta_y.

Choose real t_0 in (-1,1) with K_R(t_0)=K!=0, put
s_0^2=1-t_0^2, and use the explicit curve

    theta(z)=((z+s_0^2/z)/2,(z-s_0^2/z)/(2i),t_0), z in C*.

It belongs to Q and contains the real latitude |z|=s_0. On it,

    g(theta(z))=A z+B/z,
    A=-K/(R kappa_R), B=-s_0^2 bar(K)/(R kappa_R),
    C:=AB=s_0^2|K|^2/(R^2 kappa_R^2)>0.                (1.1)

In particular g is nonconstant and unbounded on Q. In the
coordinate w=A z the restriction is exactly w+C/w.

Consider the equation in the all-growth Frechet space O(Q),

    F(epsilon,u)=u-epsilon g exp(u)=0.                 (1.2)

This map is defined and continuous everywhere, and is holomorphic
on every finite-dimensional parameter family, with continuous
iterated differentials, by ordinary compact-open composition.
At (epsilon,u)=(0,0),

    D_u F=Id, partial_epsilon F=-g.                    (1.3)

Thus the linearization has a continuous right inverse with no
seminorm loss at all. Any local differentiable solution would
have u'(0)=g; the radial path R exp(u) would have derivative
R g=f_R, exactly the actual canonical first velocity. The model
has no cokernel that could be blamed for failure of inversion.

The assertion we prove is strong but precisely scoped: for
every sufficiently small nonzero real epsilon, (1.2) has no
solution in O(Q). This is a counterexample to a proposed general
Frechet inverse implication, not a proof of nonexistence for
the physical equation B=0 in the companion PROOF.md.

## 2. No global holomorphic solution, by a forced critical point

Assume first

    0<epsilon<1/(2e sqrt(C)), T=1/(e epsilon)>2sqrt(C).

Suppose u in O(Q) solved (1.2). Its restriction to the curve
(1.1), in the w coordinate, would be a holomorphic function
U on C* satisfying

    U(w) exp(-U(w))=epsilon(w+C/w).                    (2.1)

At w_0=i sqrt(C), the right side is zero, so necessarily U(w_0)=0.
There is no other finite solution of U exp(-U)=0.

For q>=0 choose the following continuous path in C*:

    w(q)=(q+i sqrt(4C-q^2))/2,       0<=q<=2sqrt(C),
    w(q)=(q+sqrt(q^2-4C))/2,         q>=2sqrt(C).        (2.2)

It satisfies w(q)+C/w(q)=q and begins at w_0. For 0<=q<T there
is a unique real r(q) in [0,1) with

    r(q) exp(-r(q))=epsilon q.

It depends continuously on q, starts at zero, and tends to one
as q increases to T. Because the derivative of z exp(-z) at
r(q) is exp(-r(q))(1-r(q))!=0, the local analytic inverse
at each such r(q) is unique. Starting at q=0, continuity and
local inverse uniqueness force

    U(w(q))=r(q), 0<=q<T.                              (2.3)

For detail, the set of q for which equality holds is nonempty,
closed in [0,T), and open there by the local inverse theorem.
At q=2sqrt(C), the inverse path w(q) has its elementary square-root
corner, but U(w(q)) remains continuous, and the same local inverse
uniqueness for U exp(-U) applies. No differentiability of w(q)
at that intermediate point is required.

Let

    w_*=(T+sqrt(T^2-4C))/2>sqrt(C).

Since U is holomorphic at this nonzero finite point, continuity
and (2.3) give U(w_*)=1. Differentiating the actual identity (2.1)
at w_* gives

    exp(-U(w_*))(1-U(w_*)) U'(w_*)
                    =epsilon(1-C/w_*^2).

The left side is zero, but the right side is nonzero. This is
a contradiction. It is a genuine critical-value obstruction
at a point of the domain, not a formal Taylor argument.

If epsilon<0, replace w by -w; the function w+C/w changes sign,
reducing (2.1) to the positive parameter -epsilon case.
Therefore no O(Q) solution exists for

    0<|epsilon|<1/(2e sqrt(C)).                        (2.4)

This proof also shows why choosing a different inverse branch
does not repair the model: the zeros of the actual canonical g
force U=0, which fixes the branch before the critical value is
reached.

## 3. Every finite jet nevertheless exists in the desired angular class

Near z=0 there is a unique analytic scalar solution phi(z) to

    phi=z exp(phi), phi(0)=0.

We derive its coefficients rather than appeal to a merely formal
inverse. Substitute z=w exp(-w) in a sufficiently small coefficient
contour. Then for n>=1,

    [z^n]phi(z)
       =Res_(w=0) w^(-n) exp(nw)(1-w)
       =n^(n-1)/n! =:a_n.                             (3.1)

For n=1 the residue is one. For n>=2, the difference is
n^(n-1)/(n-1)!-n^(n-2)/(n-2)!, which equals the displayed value.
All coefficients a_n are real and positive.

For every fixed N set

    u_N(epsilon,theta)=sum_(n=1)^N a_n epsilon^n g(theta)^n. (3.2)

Each coefficient is holomorphic on all Q and real on S^2.
Since the canonical g has finite azimuthal support and entire
finite-type angular amplitudes, every fixed power g^n also has
finite azimuthal support and A1 spherical coefficients.
Thus every finite jet is in the same kind of angular algebra
used by the actual finite-order construction.

Substitution gives

    F(epsilon,u_N)=O(epsilon^(N+1))                    (3.3)

in every compact-open seminorm. To justify the actual remainder,
F(epsilon,u_N) is a genuine finite-dimensional holomorphic
parameter family with values in O(Q). Its coefficients of
degrees zero through N vanish by (3.1), and scalar Cauchy/Taylor
estimates on each fixed compact subset of Q give (3.3).
No infinite series convergence in O(Q) is presumed.

On a neighborhood of the real sphere, for sufficiently small
real epsilon, phi(epsilon g(theta)) itself is real analytic
and real-valued. This follows by choosing
|epsilon| sup_(S^2)|g|<1/e and then a small complex neighborhood
of S^2 within the scalar inverse domain. Consequently the
model even has a local analytic real-sphere solution and a
positive real radius R exp(u); the obstruction is its demanded
global holomorphic extension, not local smooth solvability.

## 4. Exact failure of a common parameter radius

For the compact seminorm P_M and the coefficient in (3.2),

    P_M(a_n g^n)=a_n [P_M(g)]^n.                       (4.1)

The elementary logarithmic factorial estimate gives
a_n^(1/n)->e: indeed log(n!)/n=log n-1+o(1), obtainable
by bounding the sum of logarithms by its two adjacent integrals.
Therefore the radius of the coefficient series in this seminorm is

    1/(e P_M(g)).                                      (4.2)

Since g is unbounded on Q by (1.1), P_M(g) tends to infinity
along the compact exhaustion. The infimum of the radii (4.2)
is zero. For any fixed nonzero epsilon, some compact seminorm
already has terms that fail to tend to zero. Thus the formal
coefficient series has no nonzero common convergence radius
in O(Q), despite the identity right inverse (1.3) and all the
finite polynomial jets (3.2).

This is consistent with the stronger nonexistence (2.4).
It is not a counterexample to any valid Banach inverse theorem:
O(Q) with its compact-open topology is a Frechet space, and
the hypotheses of an appropriate stronger inverse theorem
have not been established.

## 5. Exact logical use and boundary of the countermodel

The model refutes the implication

    all-growth holomorphic nonlinear map
    + continuous even lossless linear right inverse
    + actual realizability of every finite jet
    => a convergent exact globally holomorphic family.

It uses the actual canonical first log-radius tangent, rather
than replacing that tangent by an unrelated direction.
Nevertheless its nonlinear equation is the explicit scalar
equation (1.2), not the physical Helmholtz boundary equation.
It contains no scattered far field and gives no obstacle-pair
nonexistence conclusion.

For the actual equation, the companion proof separately shows
well-defined all-growth composition, the explicit linear
geometric-scale inverse, exact nonlinear flux removal of the
real cokernel, and failure of the specified open-neighborhood
polynomial tame estimate. Together these are a concrete diagnosis
of the proposed inverse-method bridge. They leave other weighted
scales, a correlated exact solution manifold, and other convergent
constructions undecided. Neither this model nor those estimates
extend the obstacles to epsilon=1 or resolve the original plane
uniqueness Goal.

No numerical experiment, new native verification, installation,
Git/GitHub, Goal/B operation, or recursive worker was used.


```


# Complete accompanying file: PROOF.md

```text
# Third-order curved-incidence construction with all shell resonances resolved

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
New bounded third-order result. All frozen first/second-order fields,
velocities and files are unchanged. No native verdict is a premise.

## 1. Fixed lower-order data and exact conclusion

Use k=1, d=e_z, the first two positive j_1 zeros a<b, and

    Psi(theta)=theta_x+i theta_y, t=theta_z,
    U_0(x)=j_1(r)Psi(theta), p(x)=exp(ix_z),
    kappa_R=j_1'(R), tau=y_1(b)/y_1(a), R=a,b.

Fix precisely the canonical first-order field W_p=p+V_p and real
velocities f_R. Fix also g_R, the entire v_2, and the common total
second coefficient Z=v_2+Z^s constructed in the frozen
curved_incident_test/PROOF.md, including its choice of zero regular
l=1 coefficient. Put W=W_p-U_0. Their exact whole-boundary identities are

    W_R+kappa_R Psi f_R=0,
    Z_R+f_R W_R'+kappa_R Psi(g_R-f_R^2/R)=0.             (1.1)

Primes denote radial derivatives evaluated at the base radius, and
the coefficients of epsilon^j, rather than raw j-th derivatives,
are used throughout.

There exist real analytic real third graph coefficients h_a,h_b
and an entire Helmholtz incident v_3, holomorphic on all of C^3,
such that the genuine obstacles

    D_R(epsilon)={rtheta:0<=r<R+epsilon f_R
                              +epsilon^2 g_R+epsilon^3 h_R} (1.2)

under the common incident field

    v_epsilon=(1-epsilon)U_0+epsilon p
                                +epsilon^2 v_2+epsilon^3 v_3 (1.3)

have full complex scattered far-field difference O(epsilon^4) in
every fixed C^m(S^2) norm as real epsilon tends to zero. The first
and second coefficients in (1.1) are held fixed, not reselected.
The common third field is T=v_3+T^s with T^s outgoing and smooth
on r>=a. We assert an entire incident class, not bounded illumination
or a finite-measure Herglotz representation.

This is a local finite-order statement. The plane coefficient in
(1.3) is epsilon. No convergence of an all-order scheme, control
at epsilon=1, or exact original fixed-plane data equality is asserted.

## 2. The full third-order boundary Taylor equation

The l=1 radial equation is

    j_1''+(2/r)j_1'+(1-2/r^2)j_1=0.

At either root it gives

    j_1''(R)=-2kappa_R/R,
    j_1'''(R)=(8/R^2-1)kappa_R.                         (2.1)

The second identity follows by differentiating the displayed ODE:
j_1'''+(2/r)j_1''+(1-4/r^2)j_1'+4j_1/r^3=0.

Substitute the actual radial displacement
d=epsilon f_R+epsilon^2 g_R+epsilon^3 h_R into
U_0(R+d)+epsilon W(R+d)+epsilon^2 Z(R+d)+epsilon^3 T(R+d).
The coefficients of degrees zero, one and two vanish by (1.1).
The complete coefficient of degree three is

    T_R+f_R Z_R'+g_R W_R'+(f_R^2/2)W_R''
                  +f_R g_R U_0''(R)+(f_R^3/6)U_0'''(R)
                  +h_R U_0'(R).

Therefore define

    Q_R^(3)=f_R Z_R'+g_R W_R'+(f_R^2/2)W_R'',
    c_R=(8/R^2-1)/6,
    eta_R=h_R-2f_R g_R/R+c_R f_R^3.                    (2.2)

The exact required third boundary equation is

    T_R+Q_R^(3)+kappa_R Psi eta_R=0.                    (2.3)

No term in this load is omitted. In particular W is the actual
interpolation derivative W_p-U_0. Since g_R already has the frozen
second-order interpolation correction, no new unrecorded shift of
g_R is made here. Once real eta_R is chosen, the real third graph
coefficient is

    h_R=eta_R+2f_R g_R/R-c_R f_R^3.                    (2.4)

## 3. A legitimate moving-surface flux calculation

The use of a moving shell requires actual fields on a collar inside
r=a, not an assumed continuation of an arbitrary smooth outgoing
field. That extension follows here from the established coefficient
bounds.

The canonical X_l,Y_l obey |X_l|+|Y_l|<=C A^l/l!. The outgoing
coefficients X_l/h_l(a), Y_l/h_l(a), with the fixed polynomial
normalization factors for their azimuthal orders, are consequently
bounded by C A_1^l/(l!)^2. Indeed
|h_l(a)|>=(2l-1)!! a^(-l-1) and (2l-1)!!>=l!.
The frozen Z^s has the same A2 coefficient bound. For any fixed
0<r_0<M,

    |h_l(r)|<=(2l-1)!! r^(-l-1)exp(r^2/(l+1)),
                                        r_0<=r<=M.     (3.1)

Its fixed radial derivative recurrences and angular derivative
bounds then make the outgoing series converge with all derivatives
on this whole compact annulus. Thus W and Z solve Helmholtz on
R^3 minus the origin, and in particular on a fixed collar containing
both slightly inward and outward deformations of the two spheres.
The incident parts are entire. This extension uses the actual A1/A2
data and is not a general assertion about smooth scattering fields.

Consider the finite polynomial of genuine Helmholtz fields

    P_epsilon=U_0+epsilon W+epsilon^2 Z.

For each real epsilon it solves Helmholtz on that fixed collar.
Use the quadratic surfaces

    Gamma_R(epsilon): r=R+epsilon f_R+epsilon^2 g_R.

Their shell is contained in the collar and remains smooth and nested
for sufficiently small epsilon. Taylor expansion and (1.1) give,
uniformly in theta with all fixed derivatives,

    P_epsilon|Gamma_R
       =epsilon^3 B_R+O(epsilon^4),
    B_R=Q_R^(3)+kappa_R Psi[-2f_R g_R/R+c_R f_R^3].     (3.2)

Let nu_R(epsilon) be the outward normal of the ball enclosed by
Gamma_R, on both the inner and outer surface. The real graph geometry
and the smooth field imply

    nu_R(epsilon)=theta+O(epsilon),
    dS_R(epsilon)=[R^2+O(epsilon)]dOmega,
    partial_(nu_R(epsilon))P_epsilon
                       =kappa_R Psi+O(epsilon).        (3.3)

Here the base angular gradient of U_0 vanishes because j_1(R)=0.
No area or normal correction of lower order is suppressed: the
first nonzero boundary trace is order epsilon^3, so each O(epsilon)
correction in (3.3) first contributes at order epsilon^4.

The current J_epsilon=Im(bar(P_epsilon)grad P_epsilon) has divergence
zero, since the field solves Helmholtz with real wavenumber.
The divergence theorem on the actual moving shell gives equality of
the fluxes with the two outward-from-the-ball normals. Equations
(3.2)--(3.3) give the complete leading flux

    int_Gamma_R J_epsilon.nu_R dS
       =-epsilon^3 R^2 kappa_R
                          Im int bar(Psi)Q_R^(3)dOmega
                                      +O(epsilon^4).   (3.4)

The real multiple of kappa_R Psi in B_R contributes no imaginary
part. Comparing the two fluxes and dividing by epsilon^3 proves

    b^2 kappa_b Im int bar(Psi)Q_b^(3)dOmega
       =a^2 kappa_a Im int bar(Psi)Q_a^(3)dOmega.        (3.5)

This is the true third-order compatibility identity. It is derived
from a finite exact Helmholtz field and the actual moving surfaces;
no unconstructed infinite expansion is used.

## 4. All three complex l=1 equations, including m=0

The Wronskian at a j_1 zero gives

    y_1(R)=-1/(R^2 kappa_R),
    tau=a^2 kappa_a/(b^2 kappa_b).                     (4.1)

Write the whole degree-one projection as

    P_1(Q_b^(3)-tau Q_a^(3))
          =delta_+ Psi+delta_- bar(Psi)+delta_0 t.       (4.2)

Unlike the second-order load, a nonzero m=0 coefficient is permitted
here. The norms are ||Psi||^2=||bar(Psi)||^2=8pi/3 and
||t||^2=4pi/3. Each delta is the corresponding complex orthogonal
projection coefficient. Equation (3.5) implies Im delta_+=0.

The image of the real map eta -> P_1(Psi eta) is exactly the real
hyperplane of degree-one fields whose Psi coefficient is real.
Necessity follows from int bar(Psi)Psi eta=int|Psi|^2 eta in R.
For sufficiency, the exact projections are

    P_1(Psi)=Psi,
    P_1(Psi bar(Psi)^2)=(4/5)bar(Psi),
    P_1(Psi^3)=0,
    P_1(Psi t bar(Psi))=(2/5)t,
    P_1(Psi t Psi)=0.                                  (4.3)

The second coefficient is
int(1-t^2)^2/int(1-t^2)=4/5. For the fourth, the only possible
degree-one order is zero, and the coefficient is
int t^2(1-t^2)/int t^2=2/5. The two zero projections have
azimuthal orders three and two. These computations identify the
full real rank five, not only an axial subspace.

In particular choose real polynomial functions

    eta_b=0,
    eta_a=(1/(tau kappa_a)){
       delta_+
       +(5/4)[delta_- bar(Psi)^2+bar(delta_-)Psi^2]
       +(5/2)[delta_0 t bar(Psi)+bar(delta_0)t Psi]}.     (4.4)

Their reality uses precisely Im delta_+=0. Equations (4.2)--(4.4)
give P_1(tau kappa_a Psi eta_a)=P_1(Q_b^(3)-tau Q_a^(3)).
Thus for the target traces

    F_R^(3)=-Q_R^(3)-kappa_R Psi eta_R                  (4.5)

we have

    P_1 F_b^(3)=tau P_1 F_a^(3).                       (4.6)

This resolves every complex l=1 resonance, including both real
components of the possibly nonzero m=0 coefficient. All real
corrections are global sphere polynomials; no division by a
vanishing Psi is used. Equation (2.4) now defines the real analytic
third graph functions h_R.

## 5. The whole third load retains the factorial estimate

We verify the required regularity quantitatively instead of assuming
that arbitrary smooth shell data produce an entire incident field.
For a finite set of azimuthal orders, a field of the form

    sum_m exp(im phi)(1-t^2)^(|m|/2) F_m(t),             (5.1)

with each F_m entire of finite exponential type, has spherical
coefficients bounded by C A^l/l!. The proof is the same direct
Taylor/orthogonality estimate: truncate F_m through degree l-|m|-1,
which yields no degree-l projection, and bound the entire Taylor
remainder on [-1,1] by C A^l/l!. Conversely, A1 spherical coefficients
with finitely many fixed azimuthal orders give such entire amplitudes
by the finite associated-Legendre formula and its polynomial
normalization factors. Finite products preserve (5.1): opposite
azimuthal signs add an integer power of 1-t^2, and entire finite-type
amplitudes are closed under finite products.

The fields W_p and every fixed radial derivative at a or b have this
property by the canonical A1 bound. Subtracting U_0 adds only degree
one. The frozen Z has radial coefficients alpha_lm j_l+beta_lm y_l,
where |alpha_lm|<=C A^l and |beta_lm|<=C A^l/(l!)^2, and its azimuthal
orders are -1,1,3. At a fixed positive R the regular Bessel bound,
the irregular bound (3.1), and the fixed derivative recurrences give
A1 spherical coefficients for Z and each fixed radial derivative.
Therefore they too satisfy (5.1).

The frozen f has orders -1,1. The frozen second correction is
g=h^(2)+f+f^2/R, where h^(2) is the real degree-zero/two polynomial
in the previous construction. Hence g has orders in {-2,-1,0,1,2}
and satisfies (5.1). It follows from the exact load (2.2) that

    |Q_(R,lm)^(3)|<=C B^l/l!, and |m|<=4.               (5.2)

For specificity the union of possible orders is {-2,-1,0,1,2,3,4}:
f Z' has -2,0,2,4; the g W' and f^2 W'' terms fill the indicated
remaining orders. No claim that the m=0 load vanishes is made.
Adding the finite polynomial in (4.5) preserves (5.2).

## 6. Entire v_3 and genuine outgoing common third field

Let F_(R,lm)^(3) be the orthonormal harmonic coefficients of (4.5).
For l!=1 use the exact radial solution

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a),
    alpha_lm=[F_(a,lm)^(3)y_l(b)-F_(b,lm)^(3)y_l(a)]/Delta_l,
    beta_lm=[j_l(a)F_(b,lm)^(3)-j_l(b)F_(a,lm)^(3)]/Delta_l. (6.1)

The complete radial proof in the second-order construction gives
Delta_0!=0 and Delta_l>0 for all l>=2, including every shell mode.
In a sufficiently large tail it proves the quantitative estimate

    Delta_l >= (b/a)^l/[8a(2l+1)].                     (6.2)

For clarity its ingredients are
j_l(R)=R^l J_l(R)/(2l+1)!!,
y_l(R)=-(2l-1)!! R^(-l-1)U_l(R), with both J_l,U_l eventually
between 1/2 and 2. The ratio of the smaller product in Delta_l to
the larger is at most 16(a/b)^(2l+1), hence below one half.
All finite nonzero determinants are absorbed in the constant.

At l=1 set alpha_1m=0 and beta_1m=F_(a,1m)^(3)/y_1(a).
Equation (4.6) supplies both boundary values for all three m.

Combining (5.2) and (6.2), using
(2l-1)!!/l!<=2^l and (2l+1)!!>=(l+1)!, gives

    |alpha_lm|<=C H^l, |beta_lm|<=C H^l/(l!)^2.         (6.3)

Define the exact common fields

    v_3=sum_(l,m)(alpha_lm+i beta_lm)j_l(r)Y_lm(theta),
    T^s=sum_(l,m)(-i beta_lm)h_l(r)Y_lm(theta),
    T=v_3+T^s.                                        (6.4)

The sign follows from y_l=(h_l-j_l)/i. Therefore T equals the radial
j/y solution (6.1) and has the required traces F_R^(3).

We record the global convergence explicitly. With the homogeneous
harmonic polynomial H_lm(x)=r^lY_lm(theta),

    j_l(r)Y_lm(theta)
       =H_lm(x) sum_(s>=0)(-1)^s(x.x)^s
                              /[2^s s!(2l+2s+1)!!].    (6.5)

For the finite set |m|<=4, on a complex ball of radius M the harmonic
polynomial is bounded by C^l(1+l)^q M^l, by its finite Legendre formula.
The remaining series is bounded by
[(2l+1)!!]^-1 exp(C_M/[2(2l+3)]). Thus (6.3) proves normal convergence
of the regular sum on every compact subset of C^3, with all complex
derivatives. It is genuinely entire and solves Helmholtz termwise.

Equation (3.1) and (6.3) similarly prove smooth convergence of the
outgoing sum on every real compact annulus r_0<=r<=M, r_0>0. Its
smooth inner-sphere trace has the unique outgoing spherical Dirichlet
extension with exactly the coefficients in (6.4). This identifies
the sum with a radiating solution and a smooth full far field,
without a nonuniform infinite large-radius interchange. Consequently

    T_R+Q_R^(3)+kappa_R Psi eta_R=0, R=a,b,             (6.6)

holds on the complete boundaries. No merely local shell solution is
being used as an entire incident coefficient.

## 7. Actual O(epsilon^4) agreement, not a formal third-order identity

Use the cubic graphs (1.2), with h_R now fixed by (2.4),(4.4), and
the cubic entire incident path (1.3). They are smooth genuine nested
deformed balls for sufficiently small real epsilon, by positivity
and the fixed gap b-a.

The fixed-domain outgoing-DtN proof gives smooth dependence on epsilon
in H1 and every fixed spatial C^m collar norm. Briefly, choose a fixed
outer sphere S>b+1 and the radial pullback equal to the identity near S
with displacement chi(r)(epsilon f+epsilon^2 g+epsilon^3 h). Its
coefficients are smooth in epsilon in every fixed spatial norm and
uniformly elliptic. The unperturbed truncated form is invertible:
a coercive mass shift makes it Fredholm of index zero, and its kernel
vanishes by the strictly positive imaginary part of the outgoing
DtN form, followed by outer Cauchy uniqueness. A Neumann inverse near
zero and smooth elliptic regularity prove smooth solution dependence.
The incident right side is
<partial_r v_epsilon-T v_epsilon,trace test> on the fixed outer sphere.
The cubic entire input is smooth there, and causes no change in
invertibility or regularity.

This argument supplies four bounded parameter derivatives in each
fixed norm, hence a genuine Taylor remainder O(epsilon^4) after the
coefficients of degrees zero through three are subtracted. It is
a finite differentiation statement, not a claim of convergence of
an all-order series. The exact proof of this fixed-domain mechanism
is included in the complete physical two-jet source; the smooth
Neumann inverse and local elliptic estimates just stated apply
to this finite fourth-derivative remainder as well.

The actual zero-order field is U_0. The first coefficient is W and
the second is the frozen Z by their unchanged incident coefficients
and boundary identities (1.1). Exterior outgoing Dirichlet uniqueness
identifies these with the genuine Eulerian coefficients for each
obstacle. The genuine third coefficient has incident v_3. Its boundary
trace is (2.3), so its difference from the constructed T is outgoing
with zero whole boundary trace. The same uniqueness identifies it
with T. Thus both obstacle families have common scattered coefficients

    0, V_p, Z^s, T^s

through degrees zero, one, two and three.

On the fixed outer sphere the scattered trace-to-far-field map is

    phi -> (1/(4pi))int[phi partial_n e^(-i xhat.y)
                                -(T phi)e^(-i xhat.y)]dS.

It is bounded H^(1/2)->C^m(S^2) for every fixed m, by the smooth
observation kernels and the bounded DtN. Hence the genuine far-field
Taylor remainders are O(epsilon^4) in every C^m. The common four
coefficients prove the claimed far-field difference.

## 8. Scope and the sharp finite-order boundary

There is no unremovable shell resonance at this third order when
an entire incident v_3 is allowed. The previously absent m=0
compatibility is real work: (4.3)--(4.4) corrects its two real
components, while the remaining real codimension-one condition
is supplied by the actual moving-surface flux with its true
normal and area orders.

The fixed f,g,v_2,Z from the second-order construction are retained.
A new v_3 is selected; it is not asserted to equal the preset
-v_2 in the earlier endpoint-preserving cubic path. The theorem
does not prove third-order matching for that particular preset
third incident coefficient.

This direct third-order theorem makes no assertion about higher
orders. The separate companion FINITE_ORDER_REALIZATION.md proves
an actual realization for every fixed finite truncation while
retaining this third-order seed. It does not provide uniform
coefficient bounds, a common global entire-function norm, a
convergent incident/shape series, or graph control to epsilon=1.
Those are different problems and are not consequences of the
finite A1/A2 estimates here. The original fixed coefficient-one
plane Goal and every previously frozen result are unchanged.

No native verifier, additional numerical experiment, Git/GitHub,
Goal/B action, installation, purchase, or recursive worker was
used by this author.

```


# Complete accompanying file: FINITE_ORDER_REALIZATION.md

```text
# Curved incidence admits an actual realization at every fixed finite order

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
Companion to the complete third-order PROOF.md in this directory.
The assertion concerns actual scattering at every fixed finite truncation.
It asserts neither convergence in the truncation order nor a physical
fixed-plane counterexample. No native verdict is a premise.

## 1. Statement, conventions, and the fixed seed

Let k=1, d=e_z. Let a<b be the first two positive zeros of j_1,
Psi(theta)=theta_x+i theta_y, t=theta_z, U_0=j_1(r)Psi and p=e^(ix_z).
Use coefficients of epsilon^j, without factorials. Keep the precise
canonical first-order field and the frozen quadratic construction:

    U_1=W_p-U_0=(p-U_0)+V_p,
    U_2=Z=v_2+Z^s,
    rho_(R,1)=f_R, rho_(R,2)=g_R, R=a,b.                 (1.1)

Keep also the third-order choices in this directory's PROOF.md:

    U_3=T=v_3+T^s, rho_(R,3)=h_R.                       (1.2)

In particular the choices of f,g,v_2, their second total coefficient,
and the direct third construction are not modified in the induction.
All seed fields satisfy their whole-boundary Taylor equations.
The first-order and quadratic proofs, and the direct third proof,
are complete carrying dependencies, not prior verification verdicts.

For every fixed integer N>=3 there exist entire Helmholtz functions
v_4,...,v_N, holomorphic on all of C^3, and real-valued real analytic
sphere functions rho_(R,4),...,rho_(R,N), so that with

    I_epsilon^(N)=(1-epsilon)U_0+epsilon p
                                      +sum_(j=2)^N epsilon^j v_j,
    r_R^(N)(epsilon,theta)=R+sum_(j=1)^N epsilon^j rho_(R,j)(theta), (1.3)

the two genuine radial obstacles enclosed by these graphs have full
complex scattered far-field difference O(epsilon^(N+1)) in every
fixed C^m(S^2) norm as real epsilon tends to zero. For sufficiently
small |epsilon| the graphs are positive and strictly nested; the
obstacles are bounded, one-sided, smooth deformed balls and their
individual exteriors are connected.

There are common Eulerian total coefficients U_j=v_j+U_j^s for
2<=j<=N. Each U_j^s is outgoing and extends smoothly as a Helmholtz
field to all r>0. Each fixed j has finite azimuthal support. Its
regular coefficients grow at most geometrically and its irregular
coefficients obey a factorial-square bound. The constants and the
finite azimuthal support may depend on j and N.

The same graphs satisfy the same O(epsilon^(N+1)) conclusion for

    I_epsilon^(N,end)=I_epsilon^(N)
                           -epsilon^(N+1)sum_(j=2)^N v_j. (1.4)

This polynomial incident field equals p at epsilon=1. Only the
incident formula, not graph admissibility or far-field agreement,
is claimed at that endpoint. The endpoint-preserving polynomials
for different N are not one fixed analytic incident path.

The case N=3 is the direct third theorem. The case N=2, separately,
is exactly the already fixed quadratic construction. The following
argument proves the finite induction, including all angular degrees,
actual inward collars, and actual Taylor remainders.

## 2. An angular algebra and a radial field class

Call a sphere function admissible angular data if it has the form

    F(theta)=sum_(|m|<=M) e^(im phi)(1-t^2)^(|m|/2) F_m(t), (2.1)

where M is finite and every F_m is entire of finite exponential type:
|F_m(z)|<=C exp(A|z|), after changing finite constants as needed.
This is a smooth, real analytic whole-sphere expression: the factor
e^(im phi)(1-t^2)^(|m|/2) is Psi^m for m>=0 and bar(Psi)^(-m)
for m<0, interpreted as polynomial expressions in the real coordinates.

These functions form an algebra, closed under real conjugation.
Indeed multiplying orders m and n leaves an additional nonnegative
integer power (1-t^2)^((|m|+|n|-|m+n|)/2). Finite products and these
fixed polynomials preserve finite exponential type. Real and
imaginary parts therefore remain in the same class.

For finite azimuthal support, (2.1) is equivalent, after changing
constants, to an A1 spherical coefficient bound

    |F_lm|<=C A^l/l!.                                   (2.2)

Here and below Y_lm is an orthonormal complex spherical-harmonic
basis. To prove the forward direction, Cauchy's inequality and
minimization of e^(Ar)r^(-n) give Taylor bounds C A_1^n/n!.
The Taylor polynomial of F_m through degree l-|m|-1, multiplied
by the order-m factor, contains no degree-l harmonic. Orthogonality
leaves a uniform Taylor remainder C B^l/l!, with the fixed shift
absorbed by increasing B. For the reverse direction, write
Y_lm as a fixed normalization times
e^(im phi)(1-t^2)^(|m|/2) P_l^(|m|)(t), with the conventional
constant or sign for negative m. At fixed m the normalization and
the derivative contribute only powers of l. The finite Legendre
coefficient formula bounds the remaining polynomial by
C^l(1+l)^q(1+|t|)^l. Summing (2.2) yields entire amplitudes of
finite exponential type. Finitely many low degrees cause no issue.

Consider also the class of Helmholtz fields

    U(r,theta)=sum_(l,m)[alpha_lm j_l(r)+beta_lm y_l(r)]Y_lm(theta),
    |alpha_lm|<=C A^l, |beta_lm|<=C A^l/(l!)^2,
    alpha_lm=beta_lm=0 if |m|>M.                        (2.3)

For each field M,C,A are finite; no uniform bound over future
induction steps is part of the definition.

We next verify all convergence and interpolation properties needed
for (2.3). This also makes explicit that the inward collar is an
actual consequence of coefficient estimates.

## 3. Complete radial estimates, with no hidden finite resonances

Put D_l=(2l-1)!! and E_l=(2l+1)!!. For real r>0,

    r^2|h_l(r)|^2=Q_l(r)
      =sum_(q=0)^l [(l+q)!/(l-q)!] binom(2q,q)/(4^q r^(2q)). (3.1)

This finite identity follows from the finite outgoing Hankel
polynomial, or by its three-term recurrence and its conjugate;
the l=0 value is 1 and the l=1 value is 1+r^(-2).
All coefficients are positive. The highest coefficient is D_l^2.
Writing its coefficients A_(l,q), their backward ratio is exactly

    A_(l,q-1)/A_(l,q)
       =2q/[(2q-1)(l+q)(l-q+1)].

It is at most 2/[(l+1)(l-q+1)]. Summing backward from q=l gives

    D_l r^(-l-1) <= |h_l(r)|
       <=D_l r^(-l-1) exp(r^2/(l+1)).                  (3.2)

The regular series gives

    |j_l(r)|<=r^l E_l^(-1)
                          exp(r^2/[2(2l+3)]).           (3.3)

The recurrences j_l'=j_(l-1)-(l+1)j_l/r and the identical
y,h derivative recurrences show that every fixed radial derivative
only introduces finitely many index shifts and polynomial factors.
Consequently a field (2.3) and all its spatial derivatives converge
on each real compact annulus 0<r_0<=r<=M_0. At a fixed positive radius
every such derivative has A1 angular coefficients, hence belongs
to (2.1). These are actual Helmholtz fields throughout r>0.

For completeness, the fixed-radius asymptotics required for the
interpolation bound have a short whole-series proof. The finite
Hankel formula, proved inductively from h_0=-i e^(ir)/r,
h_1=-e^(ir)(1+i/r)/r and h_(l+1)=(2l+1)h_l/r-h_(l-1), is

    h_l(r)=(-i)^(l+1)e^(ir)/r
                     sum_(q=0)^l i^q(l+q)!/[q!(l-q)!(2r)^q].

Reverse the finite sum to get the exact normalization

    i r^(l+1)h_l(r)/D_l
        =e^(ir)sum_(s=0)^l (-ir)^s p_(l,s)/s!,
    p_(l,s)=product_(q=0)^(s-1) 2(l-q)/(2l-q).           (3.4)

The empty product is one; every factor in the allowed range is
in (0,1]. For fixed s, p_(l,s)->1. Dominated convergence against
r^s/s! proves that (3.4) tends to one, uniformly on fixed real
compact radial intervals. Taking its real part shows

    U_l(r):=-r^(l+1)y_l(r)/D_l ->1.

Likewise the full regular series

    J_l(r):=E_l j_l(r)/r^l
       =sum_(s>=0)(-r^2/4)^s/[s!(l+3/2)_s] ->1.        (3.5)

Thus at a,b both J_l,U_l lie between 1/2 and 2 in some sufficiently
large tail. No integer-order formal asymptotic is being used
without its whole-series remainder.

Now let Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a). The only zero determinant
is l=1. For l=0 the formula is sin(b-a)/(ab). Since the j_1 zeros
satisfy a=pi+arctan(a) and b=2pi+arctan(b), one has
pi<b-a<3pi/2. Therefore Delta_0!=0.

For l>=2 the positive polynomial (3.1) is strictly greater than Q_1
at every positive radius. The continuous outgoing phase derivative
is 1/Q_l(r), by the Wronskian j_l y_l'-j_l' y_l=1/r^2.
The l=1 phase increases by exactly pi between the consecutive
j_1 zeros a,b: its derivative is positive, its real part vanishes
at both endpoints and nowhere between, and the imaginary part
never vanishes at a real-part zero. It follows that the l>=2 phase
increment belongs to (0,pi), so

    Delta_l=|h_l(a)|^2 Im[h_l(b)/h_l(a)]>0, l>=2.        (3.6)

This accounts for every finite angular degree, not merely a tail.

Finally set xi=a/b. The smaller-product/larger-product ratio in
Delta_l is at most 16xi^(2l+1), by (3.5). It is at most 1/2 in a
sufficiently large tail, where

    Delta_l >= (b/a)^l/[8a(2l+1)].                     (3.7)

All finitely many nonzero determinants can be absorbed into constants.

## 4. Whole-sphere interpolation by an entire incident plus an outgoing field

Suppose F_a,F_b belong to (2.1) and satisfy

    P_1 F_b=tau P_1 F_a, tau=y_1(b)/y_1(a).             (4.1)

For l!=1 set

    alpha_lm=[F_(a,lm)y_l(b)-F_(b,lm)y_l(a)]/Delta_l,
    beta_lm=[j_l(a)F_(b,lm)-j_l(b)F_(a,lm)]/Delta_l.     (4.2)

For l=1 set alpha_1m=0 and beta_1m=F_(a,1m)/y_1(a).
Equation (4.1) supplies the other trace for all three m.

The A1 data and (3.7) give, using D_l/l!<=2^l and E_l>=(l+1)!,

    |alpha_lm|<=C H^l, |beta_lm|<=C H^l/(l!)^2.         (4.3)

For example the numerator of alpha is bounded by a geometric
factor times D_l C A^l/l!, and division by (3.7) changes only
a geometric and polynomial factor. The numerator of beta has
the additional E_l^(-1), yielding the second factorial in (4.3).
The same finite azimuthal support is retained.

Let U be the field (2.3) with these coefficients and define

    v=sum_(l,m)(alpha_lm+i beta_lm)j_l(r)Y_lm(theta),
    U^s=sum_(l,m)(-i beta_lm)h_l(r)Y_lm(theta).          (4.4)

Then U=v+U^s, because y_l=(h_l-j_l)/i. Section 3 proves smooth
convergence throughout r>0, including inward collars, and the
two whole traces equal F_a,F_b.

The entire assertion is stronger than existence in a shell.
Let H_lm(x)=r^lY_lm(theta) denote the homogeneous harmonic polynomial.
The exact regular summand is

    j_l(r)Y_lm(theta)=H_lm(x)
       sum_(s>=0)(-1)^s(x.x)^s/[2^s s!(2l+2s+1)!!].     (4.5)

For finite |m|<=M, on every complex ball |x|<=L the finite Legendre
formula bounds |H_lm(x)| by C^l(1+l)^q L^l. The remaining series
is bounded by E_l^(-1) exp(C_L/[2(2l+3)]). Equation (4.3) proves
normal convergence on every compact subset of C^3, with all
complex derivatives. Thus v is globally entire and solves
(Delta+1)v=0.

At any sphere r=r_0>0 the outgoing sum has a smooth trace.
Its unique outgoing spherical Dirichlet extension has coefficients
exactly -i beta_lm. Therefore it equals the sum in (4.4) on
compact radial intervals and is radiating, with a smooth full far
field. This avoids interchanging an infinite angular series with
a nonuniform large-radius asymptotic. The interpolation lemma is
proved with its required entire, outgoing, and collar properties.

## 5. The exact finite induction step and its moving flux

Assume an integer n>=4 is fixed and the coefficients through n-1
have been constructed, retaining the seed (1.1)--(1.2). Every U_j
belongs to (2.3), every rho_(R,j) to the real part of (2.1), and
the whole boundary coefficients through n-1 vanish. Define the
finite exact Helmholtz field and the real graph displacement

    P_epsilon^<n=sum_(j=0)^(n-1) epsilon^j U_j,
    d_R^<n=sum_(j=1)^(n-1) epsilon^j rho_(R,j).

Each fixed P_epsilon^<n solves Helmholtz on r>0. Its trace on the
actual lower-order graph has the expansion

    P_epsilon^<n((R+d_R^<n)theta)
                       =epsilon^n L_(R,n)+O(epsilon^(n+1)). (5.1)

The remainder holds in every fixed C^m(theta) norm, by finite
Taylor expansion of fields smooth on a fixed inward/outward collar.
For an entirely explicit load, with [epsilon^q] denoting polynomial
coefficient extraction,

    L_(R,n)=sum_(j=0)^(n-1) sum_(s=1)^(n-j)
       [partial_r^s U_j(R)/s!]
       sum_(k_1+...+k_s=n-j; 1<=k_i<=n-1)
                             product_(i=1)^s rho_(R,k_i). (5.2)

There is no s=0 contribution since j<n. Every sum here is finite.
Section 2 and the radial bounds prove that L_(R,n) belongs to
(2.1), with finite azimuthal support and A1 coefficients.

The spheres move with outward-from-the-ball normal and area

    nu_R=theta+O(epsilon), dS=(R^2+O(epsilon))dOmega,
    partial_(nu_R)P_epsilon^<n=kappa_R Psi+O(epsilon).

The boundary trace first begins at epsilon^n, so every O(epsilon)
normal, area, or normal-derivative correction first affects flux
at epsilon^(n+1). There is no lower-order geometric term to add.
The exact current Im(bar(P_epsilon^<n)grad P_epsilon^<n) has
divergence zero on the actual moving shell. Its flux through
either graph, with the outward-from-the-ball normal, is

    -epsilon^n R^2 kappa_R Im int bar(Psi)L_(R,n)dOmega
                                             +O(epsilon^(n+1)).

The inner shell normal has the opposite orientation; the divergence
theorem therefore equates the two displayed outward-from-ball
fluxes. Dividing their equality by epsilon^n and taking epsilon
to zero yields

    b^2 kappa_b Im int bar(Psi)L_(b,n)
       =a^2 kappa_a Im int bar(Psi)L_(a,n).             (5.3)

The Wronskian at the roots gives
tau=a^2 kappa_a/(b^2 kappa_b). Hence if

    P_1(L_(b,n)-tau L_(a,n))
                      =delta_+ Psi+delta_- bar(Psi)+delta_0 t, (5.4)

then Im delta_+=0.

The real map rho -> P_1(Psi rho) has real rank five, exactly the
hyperplane with real Psi coefficient. Its complete elementary
projections are

    P_1(Psi bar(Psi)^2)=(4/5)bar(Psi),
    P_1(Psi^3)=0,
    P_1(Psi t bar(Psi))=(2/5)t,
    P_1(Psi t Psi)=0.

The coefficients are respectively int(1-t^2)^2/int(1-t^2)=4/5
and int t^2(1-t^2)/int t^2=2/5. Also P_1(Psi)=Psi.
Necessity of a real Psi coefficient is
int bar(Psi)Psi rho=int|Psi|^2rho in R for real rho.

Consequently choose the explicit real sphere polynomials

    rho_(b,n)=0,
    rho_(a,n)=1/(tau kappa_a) {
       delta_+ +(5/4)[delta_- bar(Psi)^2+bar(delta_-)Psi^2]
                +(5/2)[delta_0 t bar(Psi)+bar(delta_0)t Psi] }. (5.5)

No division by Psi, and thus no singularity at its zeros, occurs.
Set

    F_(R,n)=-L_(R,n)-kappa_R Psi rho_(R,n).

Equations (5.4)--(5.5) give P_1F_(b,n)=tau P_1F_(a,n), so
Section 4 supplies U_n=v_n+U_n^s in (2.3), with v_n entire and
U_n^s outgoing. Adding epsilon^n rho_(R,n) to the displacement
introduces at degree n exactly kappa_R Psi rho_(R,n): only
U_0'(R) multiplies this new coefficient. Adding epsilon^n U_n
introduces exactly U_n(R). Therefore the entire degree-n boundary
coefficient is zero, and all earlier coefficients are unchanged.

This proves a full induction step. It is not a generic assertion
about arbitrary smooth data: the angular algebra, A1 estimates,
factorial-square outgoing bounds, and finite azimuthal support
have all been propagated at this step.

For n=3, the separately fixed direct construction uses a different
but equivalent choice of real graph correction. Its load is
Q_R^(3)+kappa_R Psi[-2f_Rg_R/R+(8/R^2-1)f_R^3/6];
the added bracket is real. Thus its moving flux supplies exactly
the same missing real condition, and its chosen h_R satisfies
the same full boundary equation. Sections 2--4 of the direct proof
establish this seed without changing it to (5.5).

The base U_0 is a finite regular mode. The canonical U_1 satisfies
(2.3): its incident coefficients are geometric and its outgoing
coefficients X_l/h_l(a),Y_l/h_l(a) obey A2 by the actual A1 bound
and the lower Hankel bound (3.2), with fixed normalization powers.
The frozen U_2 and direct U_3 satisfy (2.3) by their complete radial
constructions. Their real graph coefficients belong to (2.1).
This verifies every induction hypothesis at the start.

For any chosen finite N, finitely many applications of the step
construct the coefficients through N. No limiting operation in N
has been used.

## 6. The finite algebra produces actual O(epsilon^(N+1)) far fields

We give an error argument for genuine solutions, not only formal
coefficient identities. Fix N and all its now constructed data.
Choose epsilon_N>0 so that both polynomial graphs are positive,
smooth, strictly nested, and remain in disjoint fixed collars
of a and b for |epsilon|<epsilon_N. Set

    P_epsilon^(N)=sum_(j=0)^N epsilon^j U_j.

This is an actual Helmholtz field on r>0 and has entire incident
part I_epsilon^(N). Its remaining part is the finite outgoing
polynomial sum epsilon V_p+sum_(j=2)^N epsilon^j U_j^s.
On both actual graph boundaries the whole residual is

    P_epsilon^(N)|Gamma_R^(N)
                             =O(epsilon^(N+1)) in every C^m. (6.1)

This follows from ordinary finite Taylor's theorem on the fixed
collars and the coefficient identities already proved. Finitely
many fields and derivatives are involved; its constants may depend
on N,m and all constructed coefficients.

For clarity the necessary actual scattering estimate is uniform
on these small moving graphs. Fix an outer sphere S>b+1. Pull
each varying annulus back by a smooth radial map equal to the
identity near S and near its inner sphere equal to the graph
displacement. The coefficients are smooth in epsilon in every
fixed spatial norm and uniformly elliptic for small epsilon.
Use the exact outgoing Dirichlet-to-Neumann map on S.

The fixed-annulus form is an isomorphism at epsilon=0. Its real
part becomes coercive after a positive mass shift, by the
nonpositive real part of the outgoing spherical DtN; the mass
term removed is compact. Its kernel vanishes: the imaginary
part of the form forces zero outer trace since every outgoing
DtN harmonic multiplier has strictly positive imaginary part,
and then outer Cauchy uniqueness and continuation force the
field to vanish. Fredholm index zero proves invertibility.
The smoothly perturbed pulled-back form remains uniformly
invertible by the Neumann inverse for small epsilon.

In particular the radiating solution of homogeneous Helmholtz
with inner Dirichlet datum g_epsilon has a bound, on the fixed
outer sphere,

    ||u_epsilon|S||_(H^(1/2)) <= C_N
                ||g_epsilon pulled back to S_R||_(H^(1/2)). (6.2)

To see this for inhomogeneous inner traces, use a fixed bounded
H^(1/2)-to-H^1 extension supported away from S, subtract it,
and apply the inverse on the fixed space with zero inner trace.
The maps near the inner sphere identify the trace norms
uniformly. This proves (6.2) without a hypothetical convergent
shape series.

Let u_(R,epsilon) be the actual total scattering field for the
entire incident I_epsilon^(N) and the R-graph. The difference

    E_(R,epsilon)=u_(R,epsilon)-P_epsilon^(N)

is outgoing on the actual exterior: the incidents cancel, and
each outgoing polynomial coefficient extends smoothly to the
actual boundary because it is defined on all r>0. Its Dirichlet
trace equals the negative residual (6.1). Estimate (6.2) shows
that its outer trace is O(epsilon^(N+1)) in H^(1/2).

The outgoing trace-to-far-field map at the fixed sphere is bounded
H^(1/2)->C^m(S^2) for every fixed m. Indeed its exact Green formula
has smooth observation kernels and the DtN maps H^(1/2) to
H^(-1/2). Thus

    E_(R,epsilon)^infinity=O(epsilon^(N+1)) in every C^m.

Both actual scattered fields differ from the same outgoing
polynomial by this order. Subtracting proves the claimed
far-field difference. This direct boundary-residual estimate
also provides a genuine finite Taylor remainder; it does not
presume that a formally solvable infinite series converges.

The same pulled-back inverse depends smoothly on epsilon by
its Neumann formula and smooth coefficients. On each fixed
compact subset of a base exterior, the uniform H^1 residual
estimate and local elliptic estimates give the corresponding
O(epsilon^(N+1)) field remainder. Hence the finite polynomial
coefficients U_j are also the genuine Eulerian coefficients,
not merely chosen functions with matching far-field coefficients.

The obstacle exteriors are connected because the obstacles are
positive radial deformed balls. Existence and uniqueness for
the entire incident are provided by the same truncated inverse
and outgoing extension. No bounded incident norm at infinity or
Herglotz representation is needed: its traces on the fixed
outer sphere are smooth.

## 7. The endpoint-preserving finite polynomial and limits of the result

For (1.4), let w=-sum_(j=2)^N v_j, a fixed entire Helmholtz field
for this N. The change in incident field is epsilon^(N+1) w.
For each of the same actual obstacles, linearity and the uniform
fixed-annulus inverse imply a scattered far-field change
O(epsilon^(N+1)) in every C^m. Equivalently its fixed-sphere
forcing is epsilon^(N+1)(partial_r w-Tw), a fixed smooth datum.
This proves that (1.4) has the same finite-order agreement.
Its value at one is p by direct algebra.

No estimate in this argument is uniform in N. It proves actual
realizations for each finite truncation, not a common positive
radius of convergence of the shape/incident coefficients.
Even geometric regular coefficients at each fixed j do not
supply a common globally entire norm over all j. Neither
epsilon_N nor the far-field remainder constants are controlled
as N tends to infinity. Therefore one cannot set N=infinity,
pass to an exact equal-data pair, or continue these obstacles
to epsilon=1 using this theorem.

Likewise the different endpoint-preserving polynomials in (1.4)
are not claimed to be Taylor truncations of one fixed analytic
illumination path. Their algebraic endpoint is a statement
about the incident field only. The original coefficient-one
plane uniqueness/counterexample Goal remains open.

No numerical experiment, native verification, Git/GitHub, Goal/B
action, installation, purchase, or recursive worker was used
for this finite-order argument.

```


# Complete accompanying file: PROOF.md

```text
# Whole-boundary composition fails in the proposed global entire angular spaces

Complete bounded function-space countertest, `/root/azimuthal_audit`, 2026-09-08 UTC. This does not assert nonexistence of an exact solution manifold. It identifies a failure of an open product-domain formulation of the nonlinear boundary map, using the actual canonical first velocities and an arbitrarily small genuine outgoing monopole. No native verdict is a premise.

## 1. Exact setup and conclusions

Normalize k=1. Let a<b be the first two positive zeros of j_1 and let the complete canonical first-order field and velocities be those constructed in `COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md`. Put

    Psi(theta)=theta_x+i theta_y,
    Psi_minus(theta)=theta_x-i theta_y,
    U_0(x)=j_1(r)Psi(x/r),
    kappa_R=j_1'(R), R=a,b.

The origin value of U_0 is its entire continuation. The complex angular quadric is

    Q={theta in C^3: theta_x^2+theta_y^2+theta_z^2=1}.

The squares are complex bilinear, not Hermitian. On Q, Psi and Psi_minus are independent holomorphic coordinate functions; Psi_minus is the complex conjugate of Psi only on the real sphere. The canonical real first velocity has the complete holomorphic extension

    f_R(theta)=-[Psi K_R(theta_z)+Psi_minus K_R#(theta_z)]/kappa_R,    (1.1)
    K_R(t)=sum_(l>=2) T_R,l Y_l P_l''(t),
    T_a,l=1, T_b,l=h_l(b)/h_l(a),
    K_R#(t)=overline(K_R(overline(t))).

The nonzero real kappa_R and complete coefficients Y_l are those of the supplied first-order proof. That proof establishes convergence with every derivative, the entire functions K_R, and the real analytic real velocities on S^2. Section 2 below proves K_R is not identically zero; this is not an additional assumption.

Let h_0(r)=-i exp(ir)/r, the outgoing spherical monopole at k=1. For an entire Helmholtz field v on C^3 and a nonzero complex scalar lambda consider the genuine whole-boundary residual on the real radial graph

    r=R+epsilon f_R(theta),
    B_R(epsilon,lambda;v)(theta)
      =v((R+epsilon f_R(theta))theta)+lambda h_0(R+epsilon f_R(theta)). (1.2)

For sufficiently small real epsilon this is a well-defined smooth trace on a positive real radial graph. It is a trial boundary residual, not an assertion that this trial field satisfies sound-soft boundary conditions.

The conclusions proved here are:

(a) For each R=a,b, every sufficiently small nonzero real epsilon, every lambda!=0, and every entire v, the trace (1.2) has no holomorphic extension to all Q. This includes v=U_0 and arbitrarily small lambda. Therefore a nonlinear whole-boundary map on an open product neighborhood containing these shape and outgoing directions cannot take values in a space of globally holomorphic angular functions. In particular it cannot take values in a fixed A1 class or the union of finite exponential types.

(b) Exponential radius coordinates

    rho_R,epsilon(theta)=R exp(epsilon f_R(theta)/R)                 (1.3)

remove the radius zeros globally on Q and have the same actual first velocity. The monopole trace h_0(rho_R,epsilon) is then holomorphic on all Q. For every fixed nonzero real epsilon, however, it lies in no class with a bound

    |F(theta)|<=C exp(A(1+||theta||)^p), C,A<infinity, 0<p<infinity.   (1.4)

Thus log-radius coordinates do not close the nonlinear map in any fixed finite-order/type angular class. This is a separate growth conclusion, not a claim that all holomorphic Fréchet formulations fail.

(c) Even in the elementary zonal additive direction f(theta)=theta_z, the full monopole trace has a parameter Taylor series of zero radius in every fixed weighted entire Banach space

    X_(A,p)={F entire on C: ||F||_(A,p)=sup_t |F(t)|exp(-A|t|^p)<infinity},
    A>0, 0<p<infinity.                                               (1.5)

Every coefficient in that series is nevertheless an entire polynomial. This is an exact quantitative failure of a proposed fixed-type convergence estimate, rather than an inference from a large finite coefficient table.

## 2. The actual canonical K_R is nonzero and has finite exponential type

We first make explicit why a full A1 spherical-harmonic target is a subspace of O(Q), including all azimuthal orders. Let Y_lm be orthonormal on the real unit sphere and extend it to Q by its homogeneous harmonic polynomial. The complexified addition formula gives

    sum_(m=-l)^l |Y_lm(theta)|^2
      =(2l+1)P_l(||theta||^2)/(4pi), theta in Q.                    (2.0)

One may obtain this formula by extending the usual polynomial addition identity from each real sphere variable to Q and its conjugate; its two sides are restrictions of polynomials in the two variables. Equality on the real sphere is uniqueness on a totally real local chart, followed by polynomial continuation. Equivalently the ordinary solid-harmonic addition polynomial identity gives it directly after theta.theta=1 and bar(theta).bar(theta)=1. Here ||theta||^2=sum |theta_j|^2>=1, since |theta.theta|=1. For u>=1, the elementary Legendre integral

    P_l(u)=(1/pi)integral_0^pi [u+sqrt(u^2-1)cos(v)]^l dv

implies P_l(u)<=(2u)^l. The integral identity itself follows by summing its geometric generating series near zero: the integral of `[1-s(u+sqrt(u^2-1)cos v)]^(-1)` is `(1-2us+s^2)^(-1/2)`, the Legendre generating function.

If the full coefficients obey `|c_lm|<=C A^l/l!`, Cauchy--Schwarz in m and (2.0) bound their degree-l sum by

    C'(2l+1)(sqrt(2)A||theta||)^l/l!.

Summation is locally uniform on every compact subset of Q and has a finite exponential-type bound, after absorbing the linear factor. Each summand is holomorphic. Therefore the entire angular series lies in O(Q), and local Cauchy estimates give normal convergence of all derivatives. The same conclusion holds for an A1 bound stated on the degree-l coefficient l2 norm. Thus the A1 implication in conclusion (a) applies to the complete spherical expansion, not just a selected azimuthal truncation.

First K_R is not identically zero. If it were, multiplication by `(1-t^2)exp(2i phi)` would give an identically zero smooth spherical function. Orthogonality of the complete m=2 harmonics, justified by the proven absolute smooth convergence, forces T_R,l Y_l=0 for every l>=2. All T_R,l are nonzero by the outgoing Hankel identity, so Y_l=0 at every degree.

The original complete first-order boundary system, including its two low rows, would then force

    j_l(b)-overline(tau_l)j_l(a)=0 for every l,
    tau_l=h_l(b)/h_l(a).                                           (2.1)

This is impossible already at every sufficiently large l. To prove it without a finite sampling argument, let E_l=(2l+1)!! and xi=a/b<1. The elementary beta integral in the full first-order proof gives

    |j_l(a)|<=a^l/E_l,
    j_l(b)>=b^l/E_l [1-b^2/(2(2l+3))].                              (2.2)

For the lower bound use cos(bs)>=1-b^2s^2/2 in its real integral and

    integral_-1^1 s^2(1-s^2)^l ds / integral_-1^1 (1-s^2)^l ds
      =1/(2l+3).

The bracket in (2.2) is at least 1/2 for all sufficiently large l. The complete positive Hankel-square bound gives

    |tau_l|<=xi^(l+1)exp(b^2/(l+1)).

Consequently

    |tau_l j_l(a)|/j_l(b)
      <=2xi^(2l+1)exp(b^2/(l+1)) ->0.                               (2.3)

This contradicts (2.1). The argument applies to both R=a and R=b, so neither K_R is zero.

For completeness the canonical f_R itself belongs to a finite exponential-type angular class. The actual infinite first-order row estimate is

    |S_l|<=C16^l/(2l-3)!!+30l H_(l-2)^*||S||_infinity,
    H_l^*=8^(2l+1)/[(2l-1)!!(2l+1)!!].

Since the infinite solution S is bounded by the complete finite-inverse plus analytic-tail proof, this implies `|S_l|<=C A^l/l!` after increasing constants. It also implies that bound for Y_l=S_l-S_(l+2). The transfer T_R,l costs only a geometric factor. The finite coefficient formula for P_l and its fixed derivatives then yields

    |K_R(t)|<=C exp(B(1+|t|)),
    |f_R(theta)|<=C' exp(B'(1+||theta||)).                            (2.4)

All polynomial factors are absorbed in a larger finite B'. Thus the countertest uses the actual first velocity lying in the proposed finite-type input class, not an unrelated nonanalytic shape direction.

## 3. An explicit complex curve and unavoidable radius zeros

Fix either R. Because K_R is nonzero entire, there exists a real t_0 in (-1,1) such that K=K_R(t_0)!=0. A rational such t_0 may be chosen by density: otherwise the entire function would vanish identically. Set s_0^2=1-t_0^2>0. Since t_0 is real, K_R#(t_0)=bar(K).

For z in C* define

    theta_x(z)=[z+s_0^2/z]/2,
    theta_y(z)=[z-s_0^2/z]/(2i),
    theta_z(z)=t_0.                                                 (3.1)

This is a holomorphic map from C* into Q. Direct substitution gives

    theta_x(z)^2+theta_y(z)^2=s_0^2,
    Psi(theta(z))=z, Psi_minus(theta(z))=s_0^2/z.

Its image is an unbounded complex curve in Q. Its circle |z|=s_0 is exactly the real latitude at t_0. Along the whole complex curve,

    f_R(theta(z))=-[Kz+s_0^2 bar(K)/z]/kappa_R,
    rho(z)=R-epsilon[Kz+s_0^2 bar(K)/z]/kappa_R.                    (3.2)

For every epsilon!=0, the equation rho(z)=0 is the quadratic

    K z^2-(R kappa_R/epsilon)z+s_0^2 bar(K)=0.                    (3.3)

Both the leading and constant coefficients are nonzero. The fundamental theorem of algebra therefore gives two roots with multiplicity, and every root belongs to C*. No root at infinity or at z=0 is being used as a purported pole in the domain. Explicitly the roots are

    z_+/-=[R kappa_R/epsilon +/- sqrt((R kappa_R/epsilon)^2
                                  -4s_0^2|K|^2)]/(2K).          (3.4)

A double root is allowed; the pole argument below uses its actual multiplicity. For sufficiently small real epsilon the discriminant is nonzero, but that strengthening is unnecessary.

Choose a small real interval with `|epsilon| ||f_R||_(C0(S^2))<R/2`. The real radius is then positive everywhere and the graph is a genuine real analytic surface. At the same time (3.3) still has its complex zeros, none of which lies on the real latitude circle because the radius there is positive. The phenomenon persists under arbitrarily small real shape perturbations.

## 4. Genuine poles, uniqueness of extension, and the open product-domain failure

Let z_0 be a root of (3.3), of multiplicity m>=1. Since rho is nonconstant holomorphic near z_0,

    rho(z)=c(z-z_0)^m+O((z-z_0)^(m+1)), c!=0.

The exact outgoing function has Laurent expansion

    h_0(w)=-i/w+1+O(w).

Thus lambda h_0(rho(z)) has a pole of order m, with nonzero leading coefficient `-i lambda/c`. On the other hand the vector rho(z)theta(z) is holomorphic at z_0 and equals the origin there. For every globally entire incident v, `v(rho(z)theta(z))` is holomorphic at z_0. It cannot cancel this pole. In particular the entire base U_0 cannot cancel it.

It remains to verify that this complex pole really prevents an entire extension of the prescribed real trace; one must not merely display an irrelevant branch. Suppose an extension G in O(Q) existed. Then G(theta(z)) would be holomorphic on C*. On |z|=s_0 it equals exactly the real trace (1.2), hence the displayed meromorphic expression in (3.2). Both are holomorphic in a neighborhood of this circle, since rho is positive there. The one-variable identity theorem implies equality on C* minus the finite zero set of rho; that domain is connected. The equality contradicts the pole at z_0, where G(theta(z)) is holomorphic. No ambiguity of an outgoing square-root branch is involved: the branch along the real graph is the positive radius and its explicit analytic continuation is rho(z).

The monopole lambda h_0 is a genuine outgoing Helmholtz field on every real region r>0, smooth on r>=a and on a fixed inward collar. It has just one nonzero spherical mode. It belongs to every ordinary outgoing A2 coefficient space and tends to zero in such a space as lambda tends to zero. Its use is therefore legitimate even if the proposed outgoing space is much smaller than all smooth outgoing fields.

This proves (a) precisely as a failure of a nonlinear map on an **open product neighborhood**. Any such neighborhood containing the continuous shape direction epsilon f_R and the outgoing direction lambda h_0 contains nonzero sufficiently small values of both parameters. Taking the incident field to be U_0 already produces a boundary residual outside O(Q). Consequently the map cannot be assigned a Banach-space right inverse in that proposed domain/codomain formulation; the underlying nonlinear map is not defined there with the claimed values.

This does not show that a constrained or correlated set of exact solutions is empty. Exact solutions may enforce cancellation among many field components, or use a different shape parametrization and boundary-function scale. A right inverse in finite complex collars is also a different question. The countertest does not establish failure of every analytic-scale or Fréchet method and does not rule out a convergent exact solution manifold.

## 5. Exponential radius removes poles but breaks every finite-order bound

Use (1.3), with the actual same first velocity. It is nonzero and holomorphic everywhere on Q, and is real positive on S^2 for every real epsilon. The monopole composition h_0(rho_R,epsilon) is therefore holomorphic on Q.

On the explicit curve (3.1), write

    f_R(theta(z))=A z+B/z,
    A=-K/kappa_R!=0, B=-s_0^2 bar(K)/kappa_R!=0.

Fix real epsilon!=0. For x tending to positive infinity, set

    c_x=(R/epsilon)(x-i pi/2).

Solve `A z_x+B/z_x=c_x` using the root with

    z_x=c_x/A+O(1/x).

This root exists for all sufficiently large x by the quadratic formula, choosing its square root asymptotic to c_x. It belongs to C*, has |z_x| comparable to x, and gives `||theta(z_x)||<=C(1+x)` from (3.1). At these exact points,

    rho_R,epsilon(theta(z_x))=R exp(x-i pi/2)=-iR exp(x),
    |h_0(rho_R,epsilon(theta(z_x)))|
       =R^(-1)exp(R exp(x)-x).                                     (5.1)

For every finite A_0,p,C_0 with p>0, the logarithm of (5.1) eventually exceeds `log C_0+A_0(1+||theta(z_x)||)^p`. This proves the failure of (1.4) at every finite order and type. It uses the full composition, not a bound on individual Taylor coefficients.

If a proposed formulation uses log-radius coordinates, the canonical input `epsilon f_R/R` belongs to a finite-exponential-type class of order one by (2.4), hence to the union of finite-order classes. Its monopole boundary output does not belong to that union. No claim is made that the canonical input has order strictly less than one. For fixed shape the full residual is linear in the field. If both the U_0 trace and the U_0+lambda h_0 trace were in the union, their difference would be also; (5.1) rules this out. Thus changing to nonvanishing radius coordinates does not repair a finite-order target on an open product neighborhood containing this canonical input direction.

This conclusion is only about finite-order targets. It does not contradict the holomorphy just proved in O(Q), and it does not by itself preclude an all-growth holomorphic Fréchet scale.

## 6. An exact zero-radius Taylor countertest in fixed entire Banach norms

Here an elementary zonal direction gives a particularly transparent norm calculation. Take any fixed R>0 and the real smooth additive radius `R+epsilon t`, t=theta_z. For |epsilon|<R this is a positive real graph. Its monopole trace is

    h_0(R+epsilon t)=sum_(n>=0) a_n epsilon^n t^n,
    a_n=-i exp(iR)(-1)^n R^(-n-1) sum_(j=0)^n (-iR)^j/j!.          (6.1)

This expansion follows by multiplying the exact exponential and geometric series for |epsilon t|<R. The finite sum tends to exp(-iR), of modulus one. Hence for all sufficiently large n,

    |a_n|>=(1/2)R^(-n-1).                                         (6.2)

For the explicit norm (1.5), direct optimization of r^n exp(-A r^p) gives

    ||t^n||_(A,p)=(n/(A p e))^(n/p), n>=1.                       (6.3)

Therefore

    ||a_n t^n||_(A,p)^(1/n)
       >=(1/R)(2R)^(-1/n)(n/(A p e))^(1/p) ->infinity.            (6.4)

Every coefficient is an entire polynomial and belongs to X_(A,p). Nevertheless the series has zero radius of convergence in that Banach space, for every fixed finite p and A. In particular there is no analytic Banach-valued boundary-composition germ with these Taylor coefficients. The conclusion also follows from the actual pole at `t=-R/epsilon`, but (6.4) pinpoints the exact failure of a uniform type estimate despite arbitrarily many finite jets.

For a path tending to the base field one may multiply the outgoing monopole by lambda=epsilon. This only shifts the coefficient index and leaves the zero-radius conclusion unchanged. These are genuine Helmholtz outgoing trial fields, not the harmonic function 1/r with the wrong wavenumber.

## 7. Research and dependency boundary

The canonical conclusions (a),(b) use the complete supplied first-order construction, its actual bounded infinite inverse and coefficient formulas, and the elementary beta/Hankel estimates already proved there. Section 2 supplies the previously unstated fact K_R!=0. The geometric curve, polynomial radius zeros, genuine Laurent pole, one-variable extension contradiction, exponential-radius growth and Banach coefficient estimate are derived completely here. No general shell eigenfunction is presumed to extend to a globally entire illumination.

The result diagnoses two concrete proposed function-space bridges. Additive global entire angular graph coordinates fail because a legitimate outgoing direction produces complex poles; nonvanishing exponential coordinates avoid those zeros but leave every fixed finite-order/type angular class. An all-growth holomorphic formulation with a suitable nonlinear right inverse is not disproved. This countertest does not construct or exclude an exact equal-data obstacle pair, does not continue the auxiliary family to epsilon=1, and does not resolve the original single-plane Goal.

```


# Complete accompanying file: LINEAR_SCALE_DIAGNOSTIC.md

```text
# What the linear radial interpolation does and does not lose

Separate exact diagnostic; it is not a nonlinear convergence theorem. Use the same a<b and the whole radial j/y interpolation of the complete curved-incident proof. Degree-one compatibility is assumed already enforced. The following distinguishes finite analytic collars, global entire angular data, and fixed factorial types.

Write D_l=(2l-1)!!, E_l=(2l+1)!!, and let F_a,lm,F_b,lm be the prescribed boundary coefficients. For l!=1 the uniquely determined regular/singular coefficients of a shell solution are

    alpha=(F_a y_l(b)-F_b y_l(a))/Delta_l,
    beta=(j_l(a)F_b-j_l(b)F_a)/Delta_l,
    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a).

The complete fixed-radius normalized Bessel limits give

    Delta_l=(b/a)^l/[a(2l+1)](1+O(1/l)),
    j_l(R)=R^l/E_l(1+O(1/l)),
    y_l(R)=-D_l R^(-l-1)(1+O(1/l)).

Substituting these bounds into the exact formulas yields, for all sufficiently large l,

    |alpha_lm|/E_l
      <=C[b^(-l)|F_b,lm|+(a/b^2)^l|F_a,lm|],
    |beta_lm|D_l
      <=C[a^l|F_a,lm|+(a^2/b)^l|F_b,lm|].                 (1)

The factors independent of l are included in C. The nonresonant finite degrees and the explicitly compatible l=1 choice only add finite-dimensional bounded terms.

Define p_T(F)=sup_lm T^l|F_lm| for T>0. The right side of (1) shows continuity between the corresponding all-radius Fréchet sequence spaces, with explicit geometric rescalings:

    p_T(alpha/E)<=C[p_(T/b)(F_b)+p_(Ta/b^2)(F_a)],
    p_T(beta D)<=C[p_(Ta)(F_a)+p_(Ta^2/b)(F_b)],           (2)

apart from the stated finite-dimensional terms, whose constants may depend on T. This is a concrete linear radius loss, not an unexplained factorial loss after proper normalization.

If the boundary coefficients decrease faster than every geometric sequence, then so do alpha/E and beta D. The regular solid-harmonic formula has the denominator E_l, so these estimates already give a globally entire incident field with coefficients alpha+i beta. To check the extra beta/E term, note `|beta|/E_l=|beta|D_l/(D_lE_l)` and D_lE_l>=1.

The outgoing series similarly converges on every compact set of the radial product C* times the complex angular quadric. To justify the complex-radius bound explicitly, the exact finite formula is

    h_l(rho)=(-i)^(l+1)exp(i rho)/rho
                  sum_(m=0)^l i^m(l+m)!/[m!(l-m)!(2rho)^m].        (2a)

It follows from the initial h_0,h_1 and the three-term radial recurrence, by direct substitution of the finite coefficients. Relative to the absolute m=l term `D_l|rho|^(-l-1)`, the term m=l-p is

    (2|rho|)^p/p! product_(j=0)^(p-1)(l-j)/(2l-j)
       <=|rho|^p/p!.

Thus on r_0<=|rho|<=M, (2a) is at most `exp(2M)D_l r_0^(-l-1)`. This is precisely D_l times a geometric factor, as required by the second estimate in (2). The complex angular addition-formula bound from the main proof and its multiplicity contribute only a geometric factor and a polynomial in l, absorbed into a larger T. Local Cauchy estimates then give all derivatives on compact sets. No real-radius estimate has been silently reused at complex rho.

Thus A1 data are sufficient for *geometrically bounded unnormalized regular coefficients*, but A1 is not necessary for the weaker conclusion of a global entire incident field. Properly normalized supergeometric boundary coefficients suffice. This distinction does not supply a nonlinear inverse: the main proof shows that an additive-radius nonlinear trace does not even preserve the all-growth entire angular target, and exponential-radius coordinates require new all-growth estimates.

There is also an exact failure for a merely analytic shell trace. Fix any eta in (0,1) and prescribe

    F_a=0,
    F_b(t)=(1-2eta t+eta^2)^(-1/2)-eta t
          =sum_(l>=0,l!=1) eta^l P_l(t).                 (3)

The positive real branch in (3) is real analytic on a neighborhood of [-1,1], since its first branch point is `(eta+eta^(-1))/2>1`. Both boundary data are real analytic and have zero degree-one coefficients, hence satisfy every shell resonance compatibility. They admit the exact smooth shell solution from radial interpolation.

For l>=2 in the unnormalized P_l basis, F_b,l=eta^l and F_a,l=0. The asymptotic formulas above give

    alpha_l/E_l=(eta/b)^l(1+O(1/l)),

with alpha_l positive for all sufficiently large l; beta_l is real as well. If this shell solution had a decomposition into an incident field entire on R^3 and an outgoing field on r>=a, uniqueness of the outgoing radial h_l mode and the regular j_l mode would force the incident coefficient to be alpha_l+i beta_l. That high-degree coefficient is unaffected by the free resonant l=1 mode.

Choose a fixed real radius r>b/eta. The elementary j_l lower bound gives `j_l(r)>=r^l/(2E_l)` for all sufficiently large l. Hence the magnitude of the incident degree-l coefficient on that sphere is at least

    |alpha_l+i beta_l|j_l(r)
      >=alpha_l j_l(r)>=c(eta r/b)^l.                    (4)

Passing to orthonormal Y_l0 changes this by only a polynomial factor. The coefficients in (4) do not even tend to zero. This contradicts the L2 coefficient decay of a continuous, and in particular of an entire, incident field on that fixed sphere. Therefore these fully analytic and shell-compatible traces have no globally entire-incident plus outgoing realization.

This explicit example is about interpolation of prescribed shell traces, not sound-soft zero boundaries of an actual original pair. It rules out the specific shortcut from a generic analytic shell extension to global entire illumination. It is consistent with (1)--(2): its boundary coefficients are only geometric, not supergeometric. No nonlinear convergence or nonexistence of an exact solution manifold follows from this diagnostic.

```


# Complete accompanying file: proof.md

```text
# Entire quadratic incident correction and actual second-order agreement

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
New bounded exact construction. No frozen linear-path theorem is changed;
no verifier verdict is a premise. The original fixed-plane Goal is unchanged.

## 1. Exact statement

Let k=1, d=e_z, and let a<b be the first two positive zeros of j_1.
Put Psi(theta)=theta_x+i theta_y, U_0(x)=j_1(r)Psi(theta), p(x)=exp(ix_z)
and kappa_R=j_1'(R). The origin value of U_0 is its entire extension.
Use the complete canonical first-order field W_p=p+V_p and its real
analytic real velocities f_a,f_b, so that V_p is outgoing and smooth
on r>=a and

    W_p(Rtheta)=-kappa_R Psi f_R, R=a,b.                  (1.1)

There exist a globally entire Helmholtz function v_2 and real analytic
real functions g_a,g_b such that the actual radial obstacles

    D_R(epsilon)={rtheta:0<=r<R+epsilon f_R+epsilon^2 g_R} (1.2)

under the common incident field

    v_epsilon=(1-epsilon)U_0+epsilon p+epsilon^2 v_2       (1.3)

have full complex scattered far-field difference O(epsilon^3) in every
fixed C^m(S^2) norm. The regular coefficients defining v_2 grow at most
geometrically, and its series extends holomorphically to all of C^3.
The common outgoing second-order remainder is smooth on r>=a. No
finite-measure Herglotz representation or bounded real-space incident
field is asserted for v_2.

The same graphs give O(epsilon^3) agreement for the endpoint-preserving
polynomial incident path

    v_epsilon^end=(1-epsilon)U_0+epsilon p
                                   +epsilon^2(1-epsilon)v_2. (1.4)

This incident field is exactly p at epsilon=1, but admissibility and
far-field agreement of the graphs are proved only for small epsilon.
There is no assertion of data equality at nonzero epsilon or graph
control at epsilon=1. The plane coefficient is epsilon in both paths.

Small epsilon makes (1.2) positive, smooth, strictly nested radial
graphs, hence bounded one-sided smooth obstacles with connected
individual exteriors. The result is a curved-illumination test at an
auxiliary Herglotz base, not an original coefficient-one plane pair.

## 2. Actual complete quadratic load has factorial angular decay

Define Q_R=f_R partial_r W_p(R). The canonical W_p has azimuthal modes
0,2 and f_R has modes -1,1, so Q_R has only -1,1,3. With t=theta_z,
s=sqrt(1-t^2) and the complete first-order amplitudes

    K_R=sum Y_l h_l(R)P_l''/h_l(a),
    A_R=partial_r[p+sum X_l h_l(r)P_l/h_l(a)] at R,
    L_R=sum Y_l h_l'(R)P_l''/h_l(a),

direct multiplication gives the exact three components

    Q_R^(-1)=-exp(-i phi)s K_R# A_R/kappa_R,
    Q_R^(1)=-exp(i phi)s[K_R A_R+(1-t^2)K_R# L_R]/kappa_R,
    Q_R^(3)=-exp(3i phi)s^3 K_R L_R/kappa_R.             (2.1)

Here F#(t)=conjugate(F(conjugate(t))). These are whole-sphere smooth
expressions: the factors exp(-i phi)s, exp(i phi)s and exp(3i phi)s^3
are bar(Psi), Psi and Psi^3.

The full first-order construction, rather than merely smoothness,
gives constants C,A with

    |X_l|+|Y_l|<=C A^l/l!.                               (2.2)

Indeed its exact row bound is |S_l|<=|q_l|+
30l H_(l-2)^*||S||_infinity, where
|q_l|<=C16^l/(2l-3)!! and
H_l^*=8^(2l+1)/[(2l-1)!!(2l+1)!!]. Both terms satisfy an A1 bound
after changing the geometric constant. The fixed finite certificate
and the analytic infinite-tail inverse prove the bounded S used here.
Passing to Y_l=S_l-S_(l+2), applying the triangular B tail, and adding
the incident coefficients to form X all preserve A1. No finite
truncation is used to infer (2.2).

For each fixed R, the multipliers h_l(R)/h_l(a), h_l'(R)/h_l(a)
grow at most geometrically times a polynomial in l, by the complete
Hankel bounds and h_l'=h_(l-1)-(l+1)h_l/R. The finite Legendre formula
bounds its polynomial coefficients and fixed derivatives by C^l
times a polynomial in l. Thus K_R,A_R,L_R and every product in (2.1)
are entire functions of t of finite exponential type C exp(A|t|).

In an orthonormal spherical-harmonic basis their full coefficients
therefore satisfy

    |Q_(R,lm)|<=C B^l/l!, Q_(R,lm)=0 unless m=-1,1,3.    (2.3)

For a direct proof, each component is exp(im phi)s^|m|F_m(t), with
F_m entire of finite exponential type. Cauchy's estimate gives
Taylor coefficients bounded by C A^n/n!. Its Taylor polynomial
through degree l-|m|-1, multiplied by exp(im phi)s^|m|, is a
combination of spherical harmonics of degrees below l. Orthogonality
against degree l leaves only the uniform Taylor remainder, bounded
by C B^l/l! after the fixed shifts are absorbed. The L2 norm of the
test harmonic is one. This proves (2.3) at every sufficiently large
degree; finitely many exceptions enlarge C. Mere smoothness or
supergeometric decay would not supply the particular A1 estimate
needed below.

## 3. Explicit real correction for every l=1 resonance equation

Set tau=y_1(b)/y_1(a), which is real and nonzero. Because (2.1) has
no azimuthal order zero,

    P_1(Q_b-tau Q_a)=delta_+ Psi+delta_- bar(Psi).        (3.1)

Both basis functions have squared norm N=8pi/3, and

    delta_+=N^-1 int bar(Psi)(Q_b-tau Q_a)dOmega,
    delta_-=N^-1 int Psi(Q_b-tau Q_a)dOmega.             (3.2)

The coefficient delta_+ is real. Indeed
div Im(bar(W_p)grad W_p)=0 in a<r<b and (1.1) imply

    b^2 kappa_b Im int bar(Psi)Q_b dOmega
       =a^2 kappa_a Im int bar(Psi)Q_a dOmega.           (3.3)

At a j_1 zero, the Wronskian j_1 y_1'-j_1' y_1=1/R^2 gives

    y_1(R)=-1/(R^2 kappa_R),
    tau=a^2 kappa_a/(b^2 kappa_b).                     (3.4)

This proves Im delta_+=0. No condition is imposed on delta_-.

Choose the real polynomial functions

    h_b=0,
    h_a=delta_+/(tau kappa_a)
        +5[delta_- bar(Psi)^2+bar(delta_-)Psi^2]/(4tau kappa_a). (3.5)

The exact degree-one projections are

    P_1(Psi bar(Psi)^2)=(4/5)bar(Psi), P_1(Psi^3)=0.     (3.6)

For the first, the only possible degree-one order is m=-1, and its
coefficient is int|Psi|^4/int|Psi|^2
=(32pi/15)/(8pi/3)=4/5. The second has order three. Consequently

    P_1(tau kappa_a Psi h_a)=P_1(Q_b-tau Q_a).

Define desired Dirichlet traces

    F_R=-Q_R-kappa_R Psi h_R.                           (3.7)

Then

    P_1(F_b)=tau P_1(F_a).                              (3.8)

This is every complex degree-one compatibility equation: m=0 is
identically zero, m=-1 is corrected by the two real quadratic
parameters, and the remaining imaginary m=1 condition is supplied by
the actual flux (3.3). The real constant in h_a corrects its real
part. No division by Psi occurs at a pole. The added finite polynomial
preserves (2.3) and its finite azimuthal support.

## 4. Exact radial solution and the entire/outgoing split

Choose orthonormal Y_lm, with the l=1 phases proportional to Psi,
bar(Psi) and theta_z. For l!=1 put

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a),
    A_lm=[F_(a,lm)y_l(b)-F_(b,lm)y_l(a)]/Delta_l,
    B_lm=[j_l(a)F_(b,lm)-j_l(b)F_(a,lm)]/Delta_l.        (4.1)

All these determinants are nonzero. For l=0 their nonvanishing follows
from sin(b-a)!=0, since b-a is in (pi,3pi/2). For l>=2,

    Delta_l=|h_l(a)|^2 Im[h_l(b)/h_l(a)]>0.              (4.2)

The complete all-degree proof is the positive-Hankel argument in the
homogeneous-kernel source: the continuous outgoing phase derivative is
1/[r^2|h_l(r)|^2]; the positive Hankel-square polynomial increases
strictly from l=1 to every l>=2, whereas the l=1 phase increment
between a and b is pi. Every l>=2 increment is therefore in (0,pi).
Thus (4.2) excludes all extra shell resonances.

At l=1 choose

    A_1m=0, B_1m=F_(a,1m)/y_1(a).                     (4.3)

Equation (3.8) gives both boundary values. The unused regular
degree-one coefficient is set to zero for definiteness.

The quantitative tail is essential. Write D_l=(2l-1)!! and
E_l=(2l+1)!!. For each fixed R>0 the complete normalized Bessel
series give, in a sufficiently large tail,

    j_l(R)=R^l J_l(R)/E_l, y_l(R)=-D_l R^(-l-1)U_l(R),
    1/2<=J_l(R),U_l(R)<=2.                              (4.4)

For J the complete power series with denominator (l+3/2)_s tends
to one directly. For U the complete localized integral and its
entire factorial remainder, proved in the supplied Bessel-symbol
source, give U_l(R)->1. Only these fixed-radius eventual positive
bounds are needed; no complex-degree continuation is assumed.

The ratio j_l(a)|y_l(b)|/[j_l(b)|y_l(a)|] is at most
16xi^(2l+1), xi=a/b. It is below 1/2 in a sufficiently large tail.
Together with (4.4), this yields

    Delta_l >= (b/a)^l/[8a(2l+1)].                     (4.5)

By (2.3), (3.7) and (4.1),

    |A_lm|<=C(l+1)xi^l D_l
             [|F_(a,lm)|b^(-l-1)+|F_(b,lm)|a^(-l-1)],
    |B_lm|<=C(l+1)xi^l
             [a^l|F_(b,lm)|+b^l|F_(a,lm)|]/E_l.

Since D_l/l!<=2^l and E_l>=(l+1)!, fixed constants C,H give

    |A_lm|<=C H^l, |B_lm|<=C H^l/(l!)^2               (4.6)

for all l,m, with finite exceptions absorbed in C. This computation
shows exactly why the regular coefficients are geometric, not merely
coefficients of a field with a finite convergence radius.

Define

    v_2=sum_(l,m)(A_lm+i B_lm)j_l(r)Y_lm(theta),
    Z^s=sum_(l,m)(-i B_lm)h_l(r)Y_lm(theta), r>=a,
    Z=v_2+Z^s.                                         (4.7)

The sign is fixed by y_l=(h_l-j_l)/i: Z equals
sum(A_lm j_l+B_lm y_l)Y_lm. Its two boundary values are exactly F_a,F_b
once convergence is established.

Here is a global entire proof for the regular sum. Let
H_lm(x)=r^lY_lm(theta) be the homogeneous harmonic polynomial. Then

    j_l(r)Y_lm(theta)
       =H_lm(x) sum_(s>=0)(-1)^s(x.x)^s
                              /[2^s s!(2l+2s+1)!!].    (4.8)

For the finite azimuthal orders -1,1,3, the finite Legendre formula
and its polynomial normalization factors bound |H_lm(x)| on a
complex ball of radius M by C^l(1+l)^q M^l. The remaining series
there is bounded by E_l^-1 exp(C_M/[2(2l+3)]). Equations (4.6),(4.8)
give normal convergence of v_2 on every compact subset of C^3,
with every complex derivative. Each term is entire and solves
(Delta+1)u=0, so the sum does also. We assert this entire class;
geometric regular coefficients alone would not establish a finite
Herglotz measure or bounded real-space illumination.

For the outgoing sum, the exact bound

    |h_l(r)|<=D_l r^(-l-1)exp(r^2/(l+1))               (4.9)

on each real compact radial interval [a,M], its derivative recurrence,
and (4.6) prove convergence with every spatial derivative up to a.
Its inner trace has A1 spherical coefficients. The unique outgoing
spherical Dirichlet solution with this smooth trace has precisely
the coefficients -i B_lm h_l(r), so it equals this sum on compact
radial intervals. This proves outgoing radiation and a smooth full
far field without an invalid interchange with a nonuniform
large-radius asymptotic. Thus

    Z(Rtheta)+Q_R+kappa_R Psi h_R=0, R=a,b,             (4.10)

holds on the entire boundaries, with one common globally entire
incident v_2 and one common outgoing remainder on r>=a.

## 5. Actual moving obstacles and the O(epsilon^3) far-field error

Set

    g_R=h_R+f_R+f_R^2/R.                                (5.1)

These are real analytic real functions. The zero-order total field
for either ball is U_0 with zero scattered part. For incidence (1.3),
the first Eulerian coefficient is

    W=W_p-U_0=p-U_0+V_p,                                (5.2)

because it has the correct incident coefficient and the trace
-kappa_R Psi f_R. Outgoing Dirichlet uniqueness identifies it with
each obstacle's genuine shape derivative.

In the convention of coefficients of epsilon and epsilon^2, the
second whole-boundary Taylor equation is

    Z_R+f_R partial_r W(Rtheta)
                    +kappa_R Psi(g_R-f_R^2/R)=0.         (5.3)

This follows from partial_r U_0=kappa_R Psi and
partial_r^2 U_0=-2kappa_R Psi/R. Substituting
partial_r W=partial_r W_p-kappa_R Psi and (5.1) makes (5.3)
exactly (4.10). The constructed Z has incident coefficient v_2.
The difference between it and the genuine second Eulerian
coefficient is therefore outgoing with zero whole boundary trace.
Exterior Dirichlet uniqueness identifies them for each base obstacle.

To specify the actual remainder, use a fixed outer sphere S>b+1
and the map

    (r,theta) -> [r+chi(r)(epsilon f_R+epsilon^2 g_R)]theta,

equal to the identity near S. For small epsilon it is a smooth
diffeomorphism of the fixed annulus. Use the exact outgoing DtN T
at S. Its multipliers h_l'(S)/h_l(S) are O(l+1), with nonpositive
real form and strictly positive imaginary form, by the positive
Hankel polynomial and Wronskian. Adding a positive mass term to
the fixed-annulus Helmholtz form makes its real part coercive;
the removed mass term is compact. A zero kernel is proved by the
imaginary part, outer Cauchy uniqueness and continuation. Thus the
base form is invertible.

The pulled-back volume coefficients are smooth in epsilon in every
fixed spatial norm and uniformly elliptic. The right side is
<partial_r v_epsilon-Tv_epsilon,trace test> on the fixed sphere.
A Neumann series around the inverse at zero gives smooth parameter
dependence in H1. Smooth Dirichlet elliptic regularity on the inner
collar and interior regularity across S upgrade the Taylor remainder
to O(epsilon^3) in each fixed spatial norm after the first three
coefficients are subtracted. The complete physical two-jet proof
gives this fixed-domain argument for smooth graph paths; its proof
uses an arbitrary entire incident field on S, so replacing its
linear right side by the quadratic (1.3) changes no invertibility
or regularity step. In particular no Herglotz norm of v_2 is required.

On S the outgoing trace-to-far-field map is exactly

    phi -> (1/(4pi))int[phi partial_n e^(-i xhat.y)
                                 -(Tphi)e^(-i xhat.y)]dS.

It is bounded H^(1/2)->C^m(S^2) for each m because all observation
derivatives of the kernels are smooth. The genuine scattered
far fields therefore have O(epsilon^3) Taylor remainders in each
C^m norm. Their zero-order coefficients vanish; their first
coefficients are both V_p^infinity; their second coefficients are
both (Z^s)^infinity. Subtraction proves the assertion for (1.3).

The endpoint-preserving path (1.4) adds only the third incident
coefficient -v_2. The same actual fixed-domain argument is smooth
in epsilon and its coefficients through degree two are identical.
Thus its actual far-field difference is also O(epsilon^3).
All these assertions concern small epsilon only.

## 6. Exact resolution and scope

The test shows that the linear-path second-order obstruction can
be removed by a globally entire quadratic incident coefficient.
The finite resonance is corrected by the real polynomial (3.5);
the whole forcing, not a finite angular subset, is solved by
(4.1)--(4.8). The all-order regular coefficient bound is what
distinguishes this construction from an unproved shell extension.

For the frozen linear incident path the second coefficient had to
be purely outgoing. Here the regular part in (4.7) is supplied as
the changed incident coefficient. This is exactly the changed
hypothesis, so there is no conflict with the all-first-order
linear-path nonexistence theorem. No old assumptions or files
are changed.

The construction gives actual second-order agreement, not exact
data equality at nonzero epsilon, a higher-order convergent scheme,
control up to epsilon=1, or a fixed coefficient-one plane pair.
No native, Git/GitHub, Goal, B, installation, paid operation or
recursive worker was used by this author.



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


# Complete accompanying file: CERTIFICATE_REPLAY.certificate.json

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


# Complete accompanying file: SECOND_ORDER_RANGE_AUDIT.md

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

```


# Complete accompanying file: ACTUAL_BESSEL_SYMBOLS_v3.md

```text
# Actual Bessel symbols and a full reflected-sector bound

Author: /root/azimuthal_audit, GPT-6 Astra/ultra. This new bounded calculation concerns the explicit actual first-radiation formula supplied in `FIRST_BORN_ACTUAL_REDUCTION.md`. It changes neither that frozen source nor any earlier packet. Its conclusions are the local real Mellin representation and reflected upper bound below; a separate, explicitly conditional final section identifies exactly what a uniform ideal Watson theorem would additionally imply.

The unrestricted fixed-plane sound-soft obstacle uniqueness Goal remains unresolved. No obstacle pair or nonlinear continuation is constructed.

## 1. Exact data and notation

Use k=1 and the fixed first two positive zeros a<b of j_1. Put ξ=a/b, β=b²/a, E=1−ξ², C=ξ/(2b²E), χ_a³=b⁴/a, γ_a=2bC/E. All these constants are positive. Set

    D_l=(2l−1)!!,  d_l=l(l−1)/(2(2l+1)),  p_l=(−i)^l.

For sufficiently large integer l, use the actual real standing data

    ν_l=y_l(b)/y_l(a),   e_l^0=ν_l−ν_{l−2},
    Δ_l=j_l(b)−ν_l j_l(a),   v_l=−Δ_l/y_l(a),
    s_l^0=−(Δ_{l−2}+Δ_l)/(2e_l^0).

The explicit first-radiation sequence is

    I_l=−[(Q_v s^0)_l+(v_{l−2}j_{l−2}(a)+v_lj_l(a))/2]/e_l^0,

where

    (Q_v z)_l=[(1+2d_l)v_l+(1+2d_{l−2})v_{l−2}]z_l
             +2d_{l−2}v_{l−2}z_{l−2}+2(1+d_l)v_lz_{l+2}.

Finally

    w_{a,l}^0=I_l+I_{l+2},
    w_{b,l}^0=ν_l w_{a,l}^0+v_l(s_l^0+s_{l+2}^0),
    W_R^0(t)=Σ_{l≥2} p_l w_{R,l}^0 P_l''(t).

All fixed finite-index conventions in the actual source are retained. Every formula involving a quotient in this note is asserted in a sufficiently large tail. The difference between any finite extension of that formula and the prescribed low modes is an explicit finite angular polynomial; it is included in the estimates. Nothing is divided by a vanishing low-index d_l or Bessel value.

Define the exact ideal coefficients, for l≥4,

    g_{a,l}=γ_a d_{l−2} χ_a^{3(l−2)}/[D_{l−3}D_{l−2}D_{l−1}],
    g_{b,l}=ξ^{l+1}g_{a,l}.

Equivalently χ_b³=b³ and γ_b=ξ³γ_a give the same displayed form for g_b. These are the shifted ideal coefficients in the first-Born source, not just their large-l Stirling estimates.

## 2. A local Laplace algebra with the whole error

Call a real tail sequence z_l a member of M if there are a real constant c and a fixed real-entire function ρ(y), consistent for all finite L>0, such that

    z_l=c+∫_0^L ρ(y)e^{−ly}dy+r_{L,l},
    |r_{L,l}|≤C_L e^{−Ll}                         (2.1)

for all sufficiently large integers l. Constants and thresholds may depend on L. Finite initial assignments can always be included by enlarging C_L. In particular z_l→c. An M symbol is not being assigned a convergent full Laplace integral over [0,∞).

M is closed under addition, fixed integer shifts, products, and inversion when c≠0. For a shift l→l+j, replace ρ(y) by e^{−jy}ρ(y); its fixed tail error changes by the harmless factor e^{−Lj}. For products, the new density is cσ+dρ+ρ*σ, where convolution is over [0,y]. The part of the square [0,L]² with y+v>L is bounded in absolute value by C_L e^{−Ll}, so no part of the product integral is lost.

For inversion, solve the real entire Volterra equation

    h+c^{−1}ρ*h=−c^{−2}ρ.                       (2.2)

Its convolution series converges uniformly on every complex disk: the n-fold convolution of bounded functions on the disk has the usual |y|^n/n! bound along the segment 0 to y. Restrictions to different disks agree, proving an entire function. Uniqueness follows from the same estimate for the homogeneous equation. Multiplication of c+∫ρ by c^{−1}+∫h on [0,L] leaves only a convolution integral over y+v>L, hence an O(e^{−Ll}) residual. Since z_l→c≠0, division by the actual z_l proves that its reciprocal satisfies (2.1). This proves an exact local inverse representation and does not assume a zero-free complex-degree interpolation.

Every real rational function of l that is bounded at infinity belongs to M, after assigning its finitely many exceptional integer values. Indeed partial fractions give a real-entire density which is a finite sum of y^{m−1}e^{λy}/(m−1)!. Conjugate poles and coefficients give a real density on the real axis. For large real l its full Laplace integral is exactly the proper rational part; truncating at L leaves O(e^{−Ll}). The constant polynomial part is its limit at infinity.

Let S be the finite linear span of symbols r^l z_l with 0<r≤1 and z∈M. It is closed under addition, products and fixed shifts. It is also closed under multiplication by an M inverse whose limiting constant is nonzero. We do not claim closure under every inverse of an arbitrary S symbol; that stronger assertion is not needed.

For every z∈S and every fixed δ∈(0,1), there is a finite real signed Borel measure μ_δ on [δ,1] such that

    z_l=∫_[δ,1] x^l dμ_δ(x)+O_δ(δ^l).          (2.3)

For an M summand this is x=e^{−y} in (2.1), with the atom cδ_1 and density ρ(−log x)/x. Multiplication by r^l pushes that measure forward under x→rx. If r>δ use (2.1) at lower endpoint δ/r; if r≤δ the entire bounded summand is already O(δ^l). Thus all support remains nonnegative and no alternating factor (−1)^l is introduced.

Near x=1, μ_δ is its atom of mass lim z_l plus a real-analytic density. Other atoms lie at the finitely many fixed r<1. This follows because only r=1 summands meet a sufficiently small neighborhood of 1, and their densities are analytic there. The local density and atom are independent of how far toward zero the representation is truncated. Total variation may grow arbitrarily fast as δ decreases; no uniform assertion in δ is made.

## 3. The actual regular and singular Bessel symbols

Normalize

    J_l(R)=(2l+1)!! j_l(R)/R^l,
    U_l(R)=−R^{l+1}y_l(R)/D_l,
    A_R=R²/4.

The standard complete power series are

    J_l(R)=Σ_{m≥0}(−A_R)^m/[m!(l+3/2)_m],
    U_l(R)=Σ_{m≥0}(−A_R)^m/[m!(1/2−l)_m].        (3.1)

They follow directly by normalizing the spherical Bessel power series; the public primary check is DLMF §10.53, equations 10.53.1–2, https://dlmf.nist.gov/10.53. No complex-order asymptotic or Mellin continuation theorem is used.

For the regular symbol there is an exact finite full-interval density:

    J_l(R)=1+∫_0^1 k_R(x)x^l dx,
    k_R(x)=x^{1/2} Σ_{m≥1}(−A_R)^m(1−x)^{m−1}/[m!(m−1)!].       (3.2)

The beta identity for 1/(l+3/2)_m proves this term by term. The density series converges absolutely after taking its integral, since its absolute values are bounded by a fixed constant times x^{1/2}; hence the exchange is justified. The corresponding Laplace density

    ρ_R^j(y)=e^{−3y/2} Σ_{m≥1}(−A_R)^m(1−e^{−y})^{m−1}/[m!(m−1)!]

is entire in y and real on the real axis. The omitted interval [0,δ] in (3.2) is O(δ^l), so J(R)∈M with limiting constant 1.

For U, the actual local formula is

    U_l(R)=1+∫_δ^1 f_R(x)x^l dx+O_δ(δ^l),
    f_R(x)=Σ_{m≥1} A_R^m x^{−m−1/2}(1−x)^{m−1}/[m!(m−1)!].     (3.3)

Here is the full error argument, retained from the supplied localized proof. For 1≤m≤l the beta integral of the summand is exactly its summand in (3.1). The missing part [0,δ] is at most

    2sqrt(δ) δ^l Σ_{m≥1}(A_R/δ)^m/[m!(m−1)!].

The series portion m=l+s>l in (3.1) is bounded by

    A_R^l/[l!(1/2)_l] Σ_{s≥1}A_R^s/[s!(1/2)_s],

which is O_δ(δ^l) for every δ>0. The additional integrated density portion m>l on [δ,1] is at most

    δ^{−1/2} Σ_{m>l}(A_R/δ)^m/[m!(m−1)!],

also O_δ(δ^l) by its factorial tail. These three quantities cover the whole series, not just the initial positive beta terms. With x=e^{−y}, its fixed density is

    ρ_R^y(y)=A_R e^{y/2} Σ_{j≥0}[A_R(e^y−1)]^j/[j!(j+1)!],

which is real entire. Thus U(R)∈M with limit 1. In particular U_l(a) is nonzero for all sufficiently large l. The density can grow too fast as x→0 to give a finite full-interval measure; the proof asserts only (3.3).

## 4. Exact neighboring difference and standing factors

To avoid conflict with D_l double factorials, introduce the following normalized symbols:

    V_l=U_l(b)/U_l(a),
    E_l^*= [V_{l−2}−ξ²V_l]/E,
    B_l^*=J_l(b)−ξ^{2l+1}V_l J_l(a),
    r_l=1/[(2l−1)(2l+1)].                       (4.1)

V and E^* are in M with limit 1; therefore (E^*)^{-1}∈M. This directly resolves the adjacent-difference denominator:

    ν_l=ξ^{l+1}V_l,
    e_l^0=−E ξ^{l−1} E_l^*.                    (4.2)

There is no cancellation of the nonzero limiting constant E in this formula. Consequently e_l^0 is nonzero throughout a sufficiently large tail. Its reciprocal is a known geometric factor times an M inverse, with the whole local error retained.

The normalized difference B^* is in S and tends to 1. Exact substitution, using only the definitions, gives

    Δ_l=b^l B_l^*/D_{l+1},
    v_l=v_l^{id} v_l^*,       v_l^{id}=a(ab)^l/[D_lD_{l+1}],
    v_l^*=B_l^*/U_l(a),
    s_l^0=s_l^{id}s_l^*,      s_l^{id}=Cβ^l/D_{l−1},
    s_l^*=[B_{l−2}^*+b²r_l B_l^*]/E_l^*.       (4.3)

Both v^* and s^* belong to S and tend to 1. The terms ξ^{2l+1} have not been dropped: they are genuine positive Mellin atoms/delays in S. These terms cannot be replaced by an arbitrary O(1/l) error for a reflected-sector argument.

## 5. All six terms in the actual I_l

Define the bounded rational factors

    A_l=s_l^{id}/s_{l−2}^{id}=β²/[(2l−5)(2l−3)],
    B_l=v_l^{id}/v_{l−2}^{id}
          =(ab)²/[(2l−3)(2l−1)²(2l+1)].          (5.1)

Here A_l and B_l are rational factors, distinct from the operator names in other packets and from B_l^*. All formulas in this section are for sufficiently large l, in particular l≥4. The exact leading normalization satisfies

    g_{a,l}=−2d_{l−2}v_{l−2}^{id}s_{l−2}^{id}/[−Eξ^{l−1}].      (5.2)

Set i_l^*=I_l/g_{a,l}. Expanding the actual formula from Section 1 and dividing by (5.2) gives exactly

    i_l^*=(E_l^*)^{-1} {
      v_{l−2}^*s_{l−2}^*
      + [(1+2d_{l−2})/(2d_{l−2})] A_l v_{l−2}^*s_l^*
      + [(1+2d_l)/(2d_{l−2})] B_l A_l v_l^*s_l^*
      + [(1+d_l)/d_{l−2}] B_l A_l A_{l+2} v_l^*s_{l+2}^*
      + [ξ^{2l−4}/(4C d_{l−2}(2l−5)(2l−3))] v_{l−2}^*J_{l−2}(a)
      + [B_l A_l ξ^{2l}r_l/(4C d_{l−2})] v_l^*J_l(a)
    }.                                                       (5.3)

For example the two source terms follow from

    j_{l−2}^{id}(a)/s_{l−2}^{id}
        =ξ^{2l−4}/[C(2l−5)(2l−3)],
    j_l^{id}(a)/s_{l−2}^{id}=A_l ξ^{2l}r_l/C,

where j_l^{id}(a)=a^l/D_{l+1}. This checks the factor 1/4 in both terms. The preceding four terms retain the exact coefficients in Q_v. No inverse of the full infinite M33 matrix appears in (5.3).

Every rational coefficient displayed in (5.3) is bounded at infinity. The coefficients other than that of the first term tend to zero (the two last terms also retain their positive geometric factors). Sections 2–4 therefore prove

    i^*∈S,   lim i_l^*=1.                       (5.4)

This is a whole-symbol assertion; its proof is not inferred from the pointwise first asymptotic of I_l.

To pass to the actual first-radiation boundary coefficients, put

    R_l=g_{a,l+2}/g_{a,l}
       =χ_a^6 [d_l/d_{l−2}]
         /[(2l−5)(2l−3)²(2l−1)²(2l+1)].        (5.5)

It is a bounded rational factor tending to zero. Exact identities give

    w_{a,l}^0/g_{a,l}=i_l^*+R_l i_{l+2}^*=:h_{a,l},
    w_{b,l}^0/g_{b,l}=V_l h_{a,l}
       +[E B_l A_l/(2d_{l−2}ξ²)]v_l^*
                       [s_l^*+A_{l+2}s_{l+2}^*]=:h_{b,l}.     (5.6)

The extra rational prefactor in the second line is O(l^{−7}). Thus h_a,h_b∈S and both tend to 1.

**Actual-symbol theorem.** For each R=a,b and each δ∈(0,1), there is a finite real signed measure μ_{R,δ} on [δ,1] and a real sequence ε_{R,δ,l} such that, throughout the actual tail,

    w_{R,l}^0=g_{R,l}[∫ x^l dμ_{R,δ}(x)+ε_{R,δ,l}],
    |ε_{R,δ,l}|≤C_{R,δ}δ^l.                   (5.7)

The atom at x=1 has mass exactly 1. In a neighborhood of 1 the rest of the measure has a real-analytic density. All other atoms are at finitely many positive points strictly below 1. The same conclusion holds with I_l and g_{a,l}. This theorem includes the exact normalized j/y quotient, shifts, products, standing source term, and neighboring difference inverse; it is not an arbitrary allowed symbol model.

## 6. Exact angular kernel and reflected-sector estimate

The following complete ideal kernel identity is given in Section 6 of the first-Born source and is repeated here to specify precisely the angular dependence. Put n=l−2,

    dμ(u)=8(1−u²)^{3/2}du/(3π),  −1≤u≤1,
    B(z)=(1/3)Σ_{ω³=1}exp(3ω z^{1/3}),
    P_7(n)=n(n−1)(2n−1)(n+1)(n+2)(n+3)(n+4)/48,
    H(z)=P_7(z∂_z) E[B(zU_1U_2U_3)],            (6.1)

where the independent beta variables have parameter pairs (1/3,1/6), (2/3,5/6), (1,1/2). The sum of three exponentials is single-valued entire. Its coefficients follow from (3n)!=3^{3n}n!(1/3)_n(2/3)_n. The beta moments and

    P_{n+2}''(t)=3(5)_n/n! ∫[t+u sqrt(t²−1)]^n dμ(u)

then verify the identity by absolutely convergent series. In particular for x∈[0,1],

    K_{R,x}(t):=Σ_{l≥4}p_l g_{R,l}x^lP_l''(t)
       =−3γ_R x² ∫ H(−iχ_R³x[t+u sqrt(t²−1)]/8)dμ(u).        (6.2)

The x² factor is necessary because l=n+2. In general K_{R,x}(t) is not K_{R,1}(xt); no such false factorization is used.

Let h(z)=3 max_{w³=z}Re w. From (6.1), uniformly on the whole plane,

    |H(z)|≤C(1+|z|)^{7/3}exp(h(z)).             (6.3)

Indeed h(z)≥0, scaling its argument by U_1U_2U_3∈[0,1] cannot enlarge h, and P_7 contributes only a fixed polynomial in z^{1/3}. Also

    h(z+η)≤h(z)+3|η|^{1/3}.                     (6.4)

For any root w of z+η, the product of its three distances from the roots of z is |η|; at least one distance is ≤|η|^{1/3}. Taking real parts proves (6.4), with no branch choice.

For |t|=r>2 choose sqrt(t²−1)=t sqrt(1−t^{−2}), so t+u sqrt(t²−1)=(1+u)t+O(r^{−1}) uniformly in u. Fix any φ_0<π/2 and write t=r exp(i(−π/2+φ)), |φ|≤φ_0. Equations (6.3)–(6.4) give, uniformly in x∈[0,1],

    |K_{R,x}(t)|≤C(1+r)^M
       exp{3(χ_R³x/4)^{1/3} r^{1/3}
                         cos[(π−|φ|)/3]+C r^{−1/3}}.        (6.5)

All constants can be chosen uniformly on this fixed closed reflected sector. At bounded r they can simply be enlarged.

Apply (5.7) coefficientwise in the entire series. On compact t sets the interchange with the finite signed measure is justified by absolute convergence. The exact result is

    W_R^0(t)=∫_[δ,1]K_{R,x}(t)dμ_{R,δ}(x)+E_{R,δ}(t)+P_R(t), (6.6)

where P_R is the fixed finite-mode polynomial. Absolute summation of the full angular expansion, including all lower Legendre terms, gives

    |E_{R,δ}(t)|≤C_δ(1+r)^M
               exp{3(χ_R³δ/4)^{1/3}r^{1/3}+o(r^{1/3})}.     (6.7)

One can obtain this directly from (6.2) with its argument replaced by the positive bound χ_R³δ(2r+1)/8: the ideal coefficients are nonnegative, and |P_l''(t)| is bounded by its complete Gegenbauer integral. Thus the arbitrary sign of the tail ε does not matter. The independent error function in (6.7) belongs to E_3 and therefore also E_2, with an arbitrarily small order-1/3 growth constant obtained from its explicit triple-factorial prefactor. This is not an inference that a generic arbitrary-small exponential-type error has lower order. Multiplication by a standing exponential-type factor and transfer of the completed product do not automatically preserve this smaller class.

Choose any fixed δ<1/8. Then the exponent in (6.7) is strictly smaller than the right side of (6.5) at x=1 throughout this reflected sector, since cos[(π−|φ|)/3]≥1/2. The finite total variation in (6.6) and (6.5) prove the unconditional uniform bound

    limsup_{r→∞} r^{−1/3} log|W_R^0(r e^{i(−π/2+φ)})|
       ≤3(χ_R³/4)^{1/3}cos[(π−|φ|)/3].          (6.8)

Uniformity means that for every η>0 a constant C_η gives the corresponding bound with η added to the coefficient of r^{1/3}, simultaneously for |φ|≤φ_0. In particular

    limsup_{T→∞}T^{−1/3}log|W_a^0(−iT)|≤(3/2)(b⁴/(4a))^{1/3},
    limsup_{T→∞}T^{−1/3}log|W_b^0(−iT)|≤(3/2)(b³/4)^{1/3}.    (6.9)

This is a result for the actual first-radiation formula. The sign-alternating O(1/l) countertest in the first-Born source does not belong to the same symbol class with the asserted positive-support representation and small geometric error, and therefore does not invalidate (6.8).

**Full-field corollary.** The complete first-Born theorem proves W_R−W_R^0∈E_7, that is, |W_R(t)−W_R^0(t)|≤C exp(A(1+|t|)^{1/7}). Its logarithm divided by r^{1/3} tends uniformly to zero. Since the bound in (6.8) has a strictly positive coefficient throughout the stated sector, the same uniform bound (6.8), including (6.9), holds for the complete actual W_R. This corollary uses the full first-Born remainder proof and its dependencies, not a verifier verdict. It does not alter the explicit-symbol proof for W_R^0.

## 7. Exact interface for an ideal one-root Watson theorem

This section is conditional, and is not needed for (5.7) or (6.8). It precisely states how the endpoint atom would pass an ideal asymptotic to the actual function.

Suppose on a fixed closed sub-sector strictly to one side of the reflected Stokes ray, the ideal K_{R,1}(t) is eventually nonzero, has a lower bound r^{−M}exp(c_0 r^{1/3}) for some c_0>0, and the completed ideal angular kernels obey, for some δ>0 and c,C>0,

    |K_{R,x}(t)/K_{R,1}(t)|
          ≤C exp[−c r^{1/3}(1−x)]  for δ≤x≤1.   (7.1)

Assume this same δ also satisfies 3(χ_R³δ/4)^{1/3}<c_0. Equivalently, an ideal theorem valid on every compact scaling interval may first supply such a δ and then (7.1) on that interval. No estimate on a smaller unassumed interval is used.

A usual uniform one-root Watson formula, including the Mellin scaling x, implies these conditions. They are stated here as conditions to be proved by the ideal-kernel analysis, not as consequences of a coefficientwise O(1/l) asymptotic.

Under (7.1), (5.7) gives

    W_R^0(t)/K_{R,1}(t)=1+O(r^{−1/3}).          (7.2)

To prove it, isolate the atom of mass 1 at x=1. On [1−η,1] the remaining density is bounded, and the integral of the right side of (7.1) is O(r^{−1/3}). All other atoms and density are separated from 1, so their finite total variation contributes an exponentially small ratio. Use the same δ specified in the hypothesis, which already satisfies 3(χ_R³δ/4)^{1/3}<c_0; the full geometric remainder in (6.7) and finite polynomial are then exponentially smaller than the assumed ideal lower bound. The same argument is uniform throughout the fixed sub-sector. The same ratio estimate holds with W_R in place of W_R^0 when the full-field E_7 remainder just stated is included, because it is exponentially small relative to the assumed ideal lower bound. No derivative estimate for (7.2) is asserted without an additional holomorphic-sector argument.

Thus the symbol analysis supplies both an unconditional reflected upper bound and a precise endpoint-preserving interface. The uniform ideal Watson theorem, its differentiated version if needed, and the actual completed two-radius/# contrast remain separate tasks. In particular (6.8) alone proves neither a nonzero leading contrast nor the full second-order obstruction.

```


# Complete accompanying file: PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md

```text
# From the complete formal range to actual second-order far-field agreement

Complete author candidate. This supplies the physical meaning of the
complete paired-block criterion; it does not assert that its remaining
coefficient condition holds. The original fixed-plane Goal is unresolved.

## 1. Precise theorem

Normalize k=1, d=e_z. Use the first two positive j_1 zeros a<b,
U_0=j_1(r)Psi with Psi=theta_x+i theta_y, and the canonical complete
first-order plane-direction field W_p and real velocities f_a,f_b from
the full supplied first-order construction. Thus

    W_p=exp(iz)+V, V outgoing,
    W_p(Rtheta)=-kappa_R Psi f_R, kappa_R=j_1'(R).

For Q_R=f_R partial_r W_p, define the actual central coefficients
q_R,l, tau_l and C_l exactly as in the complete paired-block theorem:
write the m=1 part as Psi M_R(t), expand M_R=sum m_R,l P_l', set
q_R,l=Im m_R,l, tau_l=h_l(b)/h_l(a), and

    C_l=[Re(tau_l)q_a,l-q_b,l]/Im(tau_l), l>=2.           (1)

The following are equivalent:

(i) The actual sequence C_l is rapidly decreasing in every polynomially
weighted sequence norm.

(ii) There exist real C-infinity functions g_a,g_b such that the genuine
obstacles

    D_R(epsilon)={rtheta:0<=r<R+epsilon f_R(theta)
                                      +epsilon^2 g_R(theta)}, R=a,b, (2)

with the same genuine incident field

    v_epsilon=(1-epsilon)U_0+epsilon exp(iz),             (3)

have scattered far-field difference O(epsilon^3) in C^m(S^2) for every
fixed m as real epsilon tends to zero. For sufficiently small real
epsilon both are admissible smooth balls deformed by radial graphs,
and D_a(epsilon) is strictly contained in D_b(epsilon).

(iii) There exist real C^2 paths of C-infinity radial graphs with first
coefficients f_a,f_b and some real smooth second coefficients g_a,g_b
whose scattered far-field difference is
o(epsilon^2) in the smooth far-field topology under (3). Here C^2 is
understood in each fixed spatial C^m norm, so that the complete shape
derivatives and boundary traces exist.

The implications do not assert (i), (ii), or (iii) unconditionally.
They assert equivalence for the explicitly specified first derivative.
The incident plane has coefficient epsilon here. There is no equality
of exact data at nonzero epsilon, and no extension to epsilon=1.

## 2. Exact transparent boundary and its invertibility

We give the full shape-dependence argument needed below, so that a
formal exterior field is not improperly extended through a moving
boundary. Fix one base radius R in {a,b}, and an outer sphere of
radius S>b+1. Let Omega={R<r<S} and

    X={u in H^1(Omega): trace u on r=R is zero}.

Use the exact outgoing Dirichlet-to-Neumann operator T on r=S. In
orthonormal spherical harmonics its multipliers are

    lambda_l=h_l'(S)/h_l(S).

All denominators are nonzero. The exact positive spherical identity
|h_l(S)|^2=sum_(m=0)^l A_(l,m) S^(-2m-2), with A_(l,m)>0 and
A_(l,0)=1, is supplied and proved/checked in the complete dependency.
Its logarithmic derivative gives directly

    -(l+1)/S <= Re lambda_l <= -1/S,
    Im lambda_l=1/[S^2|h_l(S)|^2], 0<Im lambda_l<=1.      (4)

The imaginary part follows from j_l y_l'-j_l' y_l=1/S^2. Consequently
|lambda_l|<=C(1+l), T is bounded H^(1/2)->H^(-1/2), its real quadratic
form is nonpositive, and its imaginary quadratic form is strictly
positive on every nonzero boundary trace. These statements follow by
summing the harmonic coefficients, with their usual Sobolev weights.

The exact bounded-domain form for total field u is

    A_0(u,w)=int_Omega (grad u dot grad bar(w)-u bar(w))
                             -<T trace u,trace w>.       (5)

It defines a bounded map X->X*. Adding2 int_Omega u bar(w) makes its
real quadratic form at least ||u||_(H^1)^2, by (4). The complex
Lax--Milgram theorem gives an isomorphism for that augmented form.
The subtracted mass map is compact X->X* by the compact embedding
H^1(Omega)->L^2(Omega). Hence A_0 is Fredholm of index zero.

For completeness its kernel is zero. The imaginary part of A_0(u,u)=0
and (4) force every outer trace harmonic coefficient to vanish. The
variational equation then gives both zero Dirichlet and zero Neumann
data on the outer sphere. Harmonic radial ODE uniqueness in a collar,
followed by interior analyticity/unique continuation for Delta+1 on the
connected annulus, gives u=0. Thus A_0 is a bounded isomorphism X->X*.

Given any entire Helmholtz incident v, its right side in (5) is

    F_v(w)=<partial_r v-T v,trace w> on r=S.             (6)

Indeed extending u-v outside S by the outgoing spherical Poisson
solution of its boundary trace matches the normal derivatives because
of (5),(6). This produces exactly the physical exterior solution with
Dirichlet zero at r=R. Conversely the physical solution restricts to
(5). The bounded-domain problem therefore retains the exact radiation
condition and does not replace it by an approximate absorbing boundary.

The same equivalence holds for the smooth radial perturbations below.
The outer sphere and T do not change with epsilon.

## 3. Differentiability for actual moving obstacles

Let f,g be any real C-infinity functions on S^2. Choose a smooth radial
cutoff chi that is one in a collar of R and zero in a collar of S.
Define on the closed annulus

    F_epsilon(rtheta)=[r+chi(r)(epsilon f(theta)
                                      +epsilon^2g(theta))]theta. (7)

For sufficiently small real epsilon its radial derivative is positive,
and its radius stays positive. It is therefore a smooth diffeomorphism
from the fixed annulus to the one with inner radial graph (2), equal to
the identity near S. Write J_epsilon=det DF_epsilon and

    C_epsilon=J_epsilon(DF_epsilon)^(-1)(DF_epsilon)^(-T).

For real epsilon these are real coefficients, uniformly positive
elliptic for C_epsilon and positive for J_epsilon. Each coefficient is
C-infinity in epsilon in every fixed spatial C^m norm. The pullback
u_epsilon=U_epsilon compose F_epsilon belongs to the fixed space X and
satisfies

    A_epsilon(u,w)=int_Omega
       [C_epsilon grad u dot grad bar(w)-J_epsilon u bar(w)]
                                  -<T trace u,trace w>=F_(v_epsilon)(w).

The map epsilon->A_epsilon in bounded operators X->X* is C-infinity;
this follows directly from (7), the matrix inverse, determinant and
the uniform C^0 coefficient bounds in the form. By the bounded inverse
at zero, its inverse for small epsilon is given by the convergent
operator Neumann series

    A_epsilon^(-1)
      =[I+A_0^(-1)(A_epsilon-A_0)]^(-1) A_0^(-1).

It is C-infinity in operator norm. For (3) the right side (6) is
linear in epsilon. Thus the actual pulled-back solution u_epsilon is
C-infinity in epsilon with values in H^1. In particular it has a
third-order Taylor remainder bounded by O(epsilon^3) in H^1 after
its terms of degree0,1,2 are subtracted.

We also record why the required traces and Eulerian derivatives are
smooth, rather than assuming an inward continuation of an outgoing
formal series. The recursively differentiated equations at zero have
smooth volume coefficients and data; near S the transformation is
the identity, so each coefficient glues to its outgoing continuation
plus the appropriate entire incident derivative. Dirichlet regularity
at the smooth inner sphere and interior elliptic regularity across
the fixed outer sphere then give smoothness of each coefficient up
to the inner boundary. This uses the usual local elliptic estimate
for a uniformly elliptic smooth divergence-form operator with zero
Dirichlet boundary on a smooth patch:

    ||u||_(H^(m+2)(K)) <= C_m[||L u||_(H^m(K'))+||u||_(H^1(K'))],

for nested boundary patches with the zero trace condition; the interior
version applies at S after gluing. Coefficients are uniformly elliptic
with bounded derivatives for small epsilon, so the constants can be
chosen uniformly. Applying this estimate to the remainder equation,
whose forcing after inserting the three smooth Taylor coefficients is
O(epsilon^3) in every fixed spatial Sobolev norm, upgrades the local
Taylor remainder to that order in each fixed H^m, and hence in each
fixed C^m on the closed inner collar. This argument also applies to
two derivatives and an o(epsilon^2) remainder for the C^2 paths in (iii).

Define Eulerian coefficients U_1,U_2 on the fixed closed base exterior
from these material coefficients by the chain rule. Near the inner
boundary (7) has the straight radial form, so on r=R the material
coefficients are respectively

    U_0,
    U_1+f partial_r U_0,
    U_2+f partial_r U_1+g partial_r U_0
                                   +(f^2/2)partial_r^2 U_0.     (8)

Their traces vanish because the material Dirichlet trace is zero for
every epsilon. On every compact subset of the open base exterior they
are the actual Eulerian derivatives; differentiating the physical PDE
there gives (Delta+1)U_j=0. They extend smoothly to r=R by the material
formula. Their incident coefficients are those of v_epsilon: U_1 has
incident exp(iz)-U_0 and U_2 is purely outgoing. This last assertion also
follows immediately from the exact fixed T near S, so no inward extension
of a merely smooth outgoing U_2 is used.

## 4. Smooth far-field Taylor expansion

On the outer sphere, F_epsilon is the identity. The scattered Cauchy
trace is therefore trace(u_epsilon-v_epsilon) and T applied to that
trace. The exact exterior Green formula expresses its far field as

    (1/(4pi)) int_(r=S)
       [w(y) partial_(n_y) exp(-i hat(x) dot y)
                         -(T w)(y) exp(-i hat(x) dot y)] dS_y, (9)

where w=trace(u_epsilon-v_epsilon), and the second term is interpreted
as Sobolev duality when appropriate. The orientation is outward from
the ball. This is a bounded linear map from H^(1/2) to C^m(S^2) for
every fixed m: all derivatives in hat(x) of its kernel are smooth on
the compact product of spheres, and T is bounded as in (4).
Consequently the H^1 material Taylor expansion induces a far-field
Taylor expansion with O(epsilon^3) remainder in every fixed C^m.
Its coefficients are the far fields of the outgoing parts of U_1,U_2.

The exterior uniqueness used below may also be read directly from
the outgoing harmonic expansion: a zero full far field forces every
outgoing harmonic coefficient to vanish, hence the whole field outside
S is zero, and analyticity propagates equality throughout a connected
common exterior. The full complex data, rather than moduli, are used.

## 5. Proof of the equivalence

Assume (i). The complete paired-block theorem, with its supplied full
proof and new finite/infinite certificate, constructs a common smooth
outgoing Z and real h_a,h_b solving

    Z_R+f_R partial_r W_p+kappa_R Psi h_R=0,

because its scalar l=1 compatibility is automatically satisfied for
the exact canonical W_p. For incidence (3), take

    g_R=h_R+f_R+f_R^2/R.                                (10)

These are real smooth functions. At either base sphere,
partial_r U_0=kappa_R Psi and
partial_r^2 U_0=-2kappa_R Psi/R. Equations (8),(10) therefore give
exactly the required traces for U_1=W_p-U_0 and U_2=Z.

For the actual family (2),(3), the true first derivative has the same
incident part and the same inner boundary trace as W_p-U_0. Outgoing
Dirichlet uniqueness identifies them. Its true second coefficient is
purely outgoing and has the same boundary trace as Z by (8). The same
uniqueness identifies it with Z in that obstacle's base exterior.
Thus the first outgoing coefficients for the two families are the
same V, and the second are the same Z. Their zero-order scattered
fields vanish, since U_0 is zero on both base spheres. Formula (9)
proves the O(epsilon^3) far-field difference in (ii).

For small enough real epsilon the graphs in (2) are positive, smooth,
and remain strictly ordered because b-a>0 and the fixed f_R,g_R and
their first derivatives are bounded. The domains are genuine deformed
balls with connected exteriors and full Dirichlet boundary conditions.
Their coefficient-one plane endpoint has not been reached by this
small-parameter construction. This proves (i)->(ii).

Clearly (ii)->(iii). Conversely assume (iii). Section3 gives smooth
outgoing second coefficients Z_a,Z_b. Zero second far-field difference
and exterior uniqueness imply Z_a=Z_b outside the outer base ball.
Hence Z=Z_a is a common field satisfying the Taylor boundary equation
at both a and b with the prescribed first velocities. The interpolation
term -U_0 is absorbed by the real h shift, exactly as in (10).
The central necessity in the complete paired-block theorem now gives
rapid decrease of every C_l in (1). This proves (iii)->(i).

## 6. Dependency and original-goal boundary

The complete supplied paired-block theorem proves formal sufficiency,
necessity, polar regularity and the new infinite inverse. Its complete
first-order dependency proves existence of the actual canonical W_p,
including all angular tails and the specified incident normalization.
Neither theorem is replaced by its verifier status. The present proof
adds exact moving-domain differentiability and far-field realization,
using bounded forms, the explicit transparent boundary and local smooth
elliptic regularity. No additional numerical computation is a premise.

This equivalence still leaves the actual rapid decrease of C_l open.
Even if it held, it would provide agreement to second order near an
auxiliary Herglotz base, not exact agreement at any nonzero epsilon.
The original fixed k,d, coefficient-one plane, unrestricted smooth
obstacle uniqueness problem is neither proved nor refuted here.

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


# Complete accompanying file: COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT.md

```text
# Fixed-sphere gluing and strong Taylor remainders

Independent proof supplement for `PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md`,
SHA-256 `f969875eef8d5cf245fc0098dffe93f307ec8688d60e47b22ae03c6edcb50a69`.
Written by the independent reviewer on 2026-09-08 UTC. This supplies details
of the fixed-domain argument in Sections 2–4; it does not assume the actual
central sequence is rapidly decreasing. All fields are complex-valued and
all domain perturbations are real. The wavenumber is one.

## 1. A bounded outgoing extension for rough traces

Fix S>0 and eta>0. Use spherical harmonics orthonormal on the unit sphere;
the fixed scaling between that convention and the sphere of radius S is
absorbed in constants. Put h_l=j_l+i y_l, D_l=(2l-1)!!, D_0=1. The positive
identity used in the complete paired-block dependency gives, for r>0,

    D_l r^(-l-1) <= |h_l(r)|
       <= D_l r^(-l-1) exp(r^2/(l+1)).                  (A1)

This includes l=0. The same identity and the real Wronskian give

    -(l+1)/r <= Re(h_l'/h_l) <= -1/r,
    0 < Im(h_l'/h_l) = 1/(r^2 |h_l(r)|^2) <= 1.        (A2)

For phi=sum phi_lm Y_lm in H^(1/2)(r=S), define finite partial sums of

    P_S phi(r,theta)=sum phi_lm h_l(r)/h_l(S) Y_lm(theta).

For S<=r<=S+eta, (A1) gives

    |h_l(r)/h_l(S)| <= exp((S+eta)^2) (S/r)^(l+1).

Combining this with (A2) gives a constant C depending on S,eta, but not l,

    |partial_r(h_l(r)/h_l(S))|
       <= C(l+1)(S/r)^(l+1).                           (A3)

The elementary integral

    integral_S^(S+eta) (S/r)^(2l+2) dr <= S/(2l+1)

and harmonic orthogonality now control all three parts of the H^1 norm.
The radial volume factor r^2 is bounded above and below on this collar;
the integrated angular-gradient square of Y_lm is l(l+1). Thus

    ||P_S phi||_(H^1(S<r<S+eta))^2
        <= C sum_(l,m) (l+1)|phi_lm|^2
        <= C' ||phi||_(H^(1/2)(r=S))^2.                (A4)

First this holds for finite sums; applying it to differences proves H^1
convergence for the complete series. Continuity of the trace map gives
trace P_S phi=phi. The limit solves (Delta+1)P_S phi=0 weakly, and its weak
normal derivative on r=S is T phi, by finite-sum integration by parts and
the bound T:H^(1/2)->H^(-1/2). The same construction on every finite
exterior collar is the outgoing spherical Poisson solution. The usual
outgoing Green representation, or its finite-sum limit, identifies its
radiation condition and far field. No initial smoothness of phi is used.

## 2. Why the weak solution is smooth across the artificial sphere

Let u be the H^1 solution on R<r<S of the manuscript's bounded-domain
variational problem with an entire incident field v. Tests supported in
the interior give (Delta+1)u=0 there. Tests with arbitrary outer trace and
zero inner trace give the weak normal identity

    partial_r u = T gamma u + partial_r v - T gamma v
                 on r=S.                             (A5)

Such tests exist by the trace lifting theorem on the annulus, or directly
by a collar lifting. Define outside S

    u_ext = v + P_S(gamma u - gamma v).

Its Dirichlet trace equals gamma u, and (A5) says its derivative in the
same increasing-r direction equals the interior derivative. By (A4),
the two H^1 pieces glue to an H^1 function through the sphere. In the weak
equation their interface terms cancel, so the glued function satisfies
(Delta+1)u=0 distributionally in an open neighborhood of r=S. Interior
elliptic regularity then makes it smooth there. This proves regularity
across the interface without invoking an elliptic boundary theorem for
a nonlocal DtN boundary condition.

Exactly the same argument applies when there is a smooth volume forcing
supported away from S: near S the homogeneous equation and (A5) remain
unchanged. It applies to the deformed-domain pullbacks because their
diffeomorphisms and coefficients equal the identity and those of the
Laplacian in a fixed collar of S.

## 3. Material Taylor coefficients and their regularity

Fix real smooth f,g and the actual radial graph R+epsilon f+epsilon^2 g.
Let F_epsilon be the real diffeomorphism with cutoff used in the main
proof. On the fixed annulus define the complex Hilbert space

    X={u in H^1: gamma_inner u=0}.

The dual in the sesquilinear form is understood as the anti-dual. The
main proof establishes the bounded inverse A_0^(-1):X*->X using (A2),
coercivity after adding twice the mass form, compactness of the mass
map, and uniqueness. The matrices C_epsilon and scalars J_epsilon are
smooth functions of epsilon in every fixed spatial C^m norm. Hence
A_epsilon is smooth in the operator norm X->X*, and, on one sufficiently
small interval where ||A_0^(-1)(A_epsilon-A_0)||<1, so is its inverse.

Write Taylor coefficients, rather than unscaled derivatives, as

    A_epsilon=A_0+epsilon A_1+epsilon^2 A_2+...,
    F_inc(epsilon)=F_0+epsilon F_1,
    u_epsilon=u_0+epsilon u_1+epsilon^2 u_2+O(epsilon^3) in X.

The incident right side is linear. The coefficient equations are exactly

    A_0 u_0=F_0,
    A_0 u_1=F_1-A_1 u_0,
    A_0 u_2=-A_1 u_1-A_2 u_0.                         (A6)

All u_j have zero inner trace. For j>=1 the coefficient operators A_j
are local divergence and mass operators with smooth coefficients
vanishing on a fixed neighborhood of S; they have no outer boundary
term. The base solution u_0 is smooth, by Dirichlet regularity at R and
the gluing argument of Section 2. Assume previous coefficients are smooth.
The volume forcing for the next equation in (A6) is then smooth. Smooth
Dirichlet boundary regularity applies at R. In an outer collar it glues
by Section 2 to its outgoing part plus its incident coefficient, which is
v_0, v_1, or zero according as j=0,1,2. Interior regularity applies at S.
This inductively proves u_0,u_1,u_2 are smooth on the closed annulus.
It also proves their smoothness on a fixed extended collar through S.

This is not an extension of a formal outgoing field inward across the
moving boundary. It constructs derivatives of the actual pulled-back
solution on a fixed domain. The inner boundary always remains the fixed
Dirichlet sphere in (A6).

## 4. The actual remainder in every fixed spatial norm

Set p_epsilon=u_0+epsilon u_1+epsilon^2 u_2 and
e_epsilon=u_epsilon-p_epsilon. Operator Taylor expansion gives
||e_epsilon||_H^1=O(epsilon^3). Let

    L_epsilon u = -div(C_epsilon grad u)-J_epsilon u.

Both u_epsilon and all its exact coefficient equations are homogeneous
in the interior before coefficient expansion. Consequently

    L_epsilon e_epsilon = -L_epsilon p_epsilon,
    gamma_inner e_epsilon=0.                          (A7)

The right side is O(epsilon^3) in H^m of the closed fixed annulus for
every fixed m: the terms of degrees zero, one and two vanish by (A6);
the C_epsilon,J_epsilon Taylor remainders have that order in every fixed
C^(m+2) norm; and p_epsilon has smooth fixed coefficients. The right
side vanishes near S. At S the incident remainder is zero because its
path is linear. Thus e_epsilon has precisely the homogeneous outgoing
condition partial_r e_epsilon=T gamma e_epsilon there.

For nested smooth boundary patches K contained in K' at R, the local
Dirichlet estimate is

    ||e_epsilon||_(H^(m+2)(K))
       <= C_m (||L_epsilon e_epsilon||_(H^m(K'))
                                  +||e_epsilon||_(H^1(K'))).  (A8)

Uniform ellipticity and uniform bounds on the finite number of spatial
coefficient derivatives required for fixed m give a constant C_m
independent of sufficiently small epsilon. Interior patches obey the
corresponding estimate. Near S, first extend the remainder by P_S;
(A4) keeps the extension O(epsilon^3) in H^1, and its equation is
homogeneous across S by Section 2. Interior estimates then give the
same high-order bound there. A finite patch cover and, when necessary,
nested patches for the regularity bootstrap yield

    ||e_epsilon||_(H^m(closed annulus))=O(epsilon^3)

for every fixed m, and hence the same conclusion in every fixed C^m
norm by Sobolev embedding with sufficiently many derivatives. Constants
may depend on m; uniformity in m is neither asserted nor required.

For a real C^2 path in every spatial C^m norm with expansion

    R_epsilon=R+epsilon f+epsilon^2 g+o(epsilon^2),

the cutoff map and the operator coefficients have the corresponding
C^2 Taylor expansions. Their inverse gives o(epsilon^2) in H^1 after
subtracting the degree-two polynomial. The right side of (A7) is then
o(epsilon^2) in each H^m; the same estimates give that remainder in
each fixed C^m. No third parameter derivative is required for this
version. On a small common parameter interval the C^1 spatial norm
ensures the maps remain diffeomorphisms; constants in the estimates
can subsequently depend on the chosen spatial order.

## 5. Eulerian fields, the interpolation term, and far fields

For fixed compact subsets of the open base exterior, the actual field
is defined there for every sufficiently small epsilon. Inverting the
smooth coordinate map and using the preceding strong expansion defines
its Eulerian coefficients U_0,U_1,U_2. They solve (Delta+1)U_j=0 there.
The material-to-Eulerian identities extend them smoothly to r=R. Since
the cutoff equals one near R, the exact degree-two boundary identity is

    U_2 + f partial_r U_1 + g partial_r U_0
                          +(f^2/2)partial_r^2 U_0=0.  (A9)

There are no angular derivatives of f in this formula: the specified
map is a straight radial graph map, not the time flow of a vector field.
The factor 1/2 is required because U_2 denotes the epsilon^2 coefficient.

For the manuscript's linear interpolation, U_1=W_p-U_0, while U_2 is
purely outgoing: near S the coordinate map is the identity and the
incident epsilon^2 coefficient vanishes. At a zero R of j_1,

    partial_r U_0=kappa_R Psi,
    partial_r^2 U_0=-2 kappa_R Psi/R.

Thus (A9) becomes

    U_2+f partial_r W_p+kappa_R Psi(g-f-f^2/R)=0.

The formal real coefficient is h=g-f-f^2/R, or equivalently
g=h+f+f^2/R. Every term in this change is real and smooth. The complete
formal paired-block theorem therefore applies without altering either
the incidence or the full boundary condition at the poles.

Finally gamma(u_epsilon-v_epsilon) on S has the H^(1/2) Taylor expansion.
The far-field map is the bounded linear map

    w -> (1/(4pi)) integral_(|y|=S)
          [w(y) partial_(nu_y) exp(-i hat(x).y)
                        -(T w)(y) exp(-i hat(x).y)] dS_y.

The normal points out of the ball. All hat(x) derivatives of the kernels
are smooth on a compact product; T is bounded H^(1/2)->H^(-1/2).
Sobolev duality proves boundedness into every C^m(S^2). Thus the weak
H^1 Taylor remainder already gives the required far-field O(epsilon^3),
or o(epsilon^2) for C^2 paths. Strong regularity is needed separately to
justify (A9), not to upgrade the far-field topology.

These steps justify the physical realization and necessity in the
three-way equivalence. They do not prove that its coefficient condition
holds, a nonlinear equal-data family exists, or the coefficient-one
plane endpoint can be reached.

```


# Complete accompanying file: CURVED_RIGHT_HAND_SIDE_ADDENDUM.md

```text
# Polynomial incident paths in the fixed-domain proof

This independent clarification accompanies the complete new curved-incident proof and the full M39 fixed-domain/collar proof. It supplies the changes to the latter when its incident right side has degree two or three. It does not extend the small-parameter result to epsilon=1.

Fix either R=a or R=b and a fixed outer sphere S>b+1. Let X be the H1 space on R<r<S with zero inner Dirichlet trace. Use the actual smooth real radial graph map, equal to the identity near S. Denote the corresponding pulled-back Helmholtz form by A_epsilon:X->X*, including the unchanged exact outgoing DtN T at S. Its uniformly elliptic coefficients are smooth in epsilon in each fixed spatial norm. The complete M39 argument proves A_0 is invertible and, on one sufficiently small interval, A_epsilon is invertible with a smooth operator inverse. That argument does not use the incident field to establish invertibility.

Write coefficient, not derivative, expansions

    A_epsilon=A_0+epsilon A_1+epsilon^2 A_2+O(epsilon^3),
    v_epsilon=v_0+epsilon v_1+epsilon^2 v_2+epsilon^3 v_3,
    L_j(w)=<partial_r v_j-T v_j, trace w> on S.

For the quadratic path v_3=0. For the endpoint-preserving path v_3=-v_2. All four v_j are entire Helmholtz fields, and hence their fixed-sphere Cauchy traces are smooth. These define bounded anti-linear functionals on X. The actual material solution is

    u_epsilon=A_epsilon^{-1}(L_0+epsilon L_1+epsilon^2 L_2+epsilon^3 L_3).

Consequently it is smooth in epsilon with values in X, and its first three coefficients satisfy exactly

    A_0u_0=L_0,
    A_0u_1=L_1-A_1u_0,
    A_0u_2=L_2-A_1u_1-A_2u_0.

The only new term compared with the linear-incident version is L_2 in the last equation. The cubic L_3 does not change these three coefficients. Smooth Dirichlet regularity at the fixed inner sphere, and gluing across S to the outgoing part plus the corresponding incident coefficient v_j, prove that all u_j are smooth on a fixed closed extended annulus. The original homogeneous-kernel, coercivity and Fredholm argument are unchanged.

Set e_epsilon=u_epsilon-u_0-epsilon u_1-epsilon^2u_2. The operator Taylor formula gives ||e_epsilon||_H1=O(epsilon^3). Its inner trace is zero. Its volume equation has a smooth forcing O(epsilon^3) in each fixed spatial Sobolev norm, by subtracting the three exact coefficient equations. Near S, all deformation coefficients are identically those of the identity map. The correct outer condition on the remainder is

    partial_r e_epsilon-T trace e_epsilon
       =epsilon^3(partial_r v_3-T v_3).

Thus the incident remainder is zero for the quadratic path, but is generally **not zero** for the endpoint-preserving cubic path. No zero-incident-remainder sentence from the linear proof is being applied to that cubic path.

For the cubic case, extend e_epsilon across S as

    epsilon^3 v_3 + P_S(trace e_epsilon-epsilon^3 trace v_3),

where P_S is the bounded outgoing Poisson extension of the full M39 collar supplement. Its H1 norm in a fixed exterior collar is O(epsilon^3), since the trace term is O(epsilon^3) in H^(1/2) and v_3 is fixed smooth. The displayed boundary condition matches both traces and weak normal derivatives. The glued field solves the homogeneous Helmholtz equation near S, so interior regularity yields O(epsilon^3) in each fixed higher norm there. At the inner boundary the zero-Dirichlet remainder and uniformly elliptic local estimates give the same bound; a finite patch cover finishes the strong Taylor expansion. The quadratic case is the special case v_3=0.

The Eulerian coefficient formulas at the inner sphere therefore hold with the same exact factors:

    U_1+f partial_r U_0=0,
    U_2+f partial_r U_1+g partial_r U_0
                           +(f^2/2)partial_r^2 U_0=0.

Here U_1=W_p-U_0 and U_2=Z have incident coefficients v_1=p-U_0 and v_2. The formal second-order solution has those same incident coefficients and smooth boundary data. Their differences from the actual coefficients are outgoing with zero inner trace, so the physical outgoing Dirichlet uniqueness theorem identifies them. This is applied separately at R=a,b to identify one common V_p and one common Z^s; it does not identify the complete nonzero-epsilon scattered fields.

Finally the scattered trace on S is gamma(u_epsilon-v_epsilon). Its degree-two Taylor remainder is

    gamma e_epsilon-epsilon^3 gamma v_3=O(epsilon^3)

in H^(1/2). The fixed smooth-kernel far-field formula, with T applied to this trace, is bounded from H^(1/2) to every fixed C^m(S^2). Therefore the scattered far fields have O(epsilon^3) remainders for both paths. Constants may depend on m and on the fixed incident correction; neither boundedness of v_2 on all real space nor an L2 Herglotz density is needed.

```


# Fresh complete verification boundary

Independently verify the entire exact standalone statement and full curved-incident proof, including BOTH polynomial incident paths and their genuine O(epsilon^3) full far-field difference in each fixed Cm norm. No previous verifier or collaborator verdict is a premise. All nine author carrying sources are appended in full with the complete M33 certificate and code, actual normalized Bessel series/tail proof, exact physical shape proof, full collar/strong Taylor supplement, and NEW curved-right-hand-side supplement. The latter explicitly handles the nonzero -epsilon^3 v2 incident remainder for the endpoint-preserving cubic path; do not apply the earlier linear-path zero-remainder statement to it. Check the actual A1 estimate for X,Y from the whole infinite inverse and its analytic tail; complete angular products and all azimuthal modes; exact weighted flux and real delta_plus; global polynomial correction and 4/5 projection at all poles; no extra shell resonance at ANY degree; full determinant lower bound; exact Cramer coefficients A geometric and B A2; global holomorphic normal convergence on ALL C3 and the entire Helmholtz equation including origin; smooth outgoing series identification through the spherical Poisson solution rather than an invalid infinity interchange; genuine moving-domain first/second coefficients with shift g=h+f+f^2/R, incident right sides, strong Taylor remainder and outgoing-to-far-field boundedness. M39 is supplied for its physical Sections2-4 and the full supplement; its paired-block sufficiency is not needed. The M45 Bessel-symbol proof is supplied for complete Section3 normalized J/U limits; its unrelated reflected-sector conditional conclusions are NOT invoked. Native statuses in preserved historical sources are not premises. This result asserts auxiliary-base second-order agreement with a globally entire incident correction, not finite-measure Herglotz or bounded real-space illumination, exact equality at nonzero epsilon, all-order convergence, control/admissibility at epsilon=1, or an original fixed coefficient-one plane counterexample. The original Goal remains UNRESOLVED. Return every genuine gap or error.

```


# Complete accompanying file: ROOT_OUTGOING_SPACE_SCOPE.md

```text
# The all-positive-radius outgoing class is a research restriction

Root derivation, 2026-09-08. This is a scope countertest for the proposed
log-radius function space, not a sound-soft counterexample. No native
verdict is asserted by this source file.

In the proposed space, outgoing coefficients gamma_lm satisfy

    sup_(l,m) T^l |gamma_lm| (2l-1)!! < infinity
    for every T>0.

The complete finite-Hankel estimate in the companion proof implies
normal convergence on C* times Q. On real points this supplies a
smooth Helmholtz field at every x in R^3 except the origin. Thus this
space imposes a continuation property inside the smaller base ball,
in addition to all actual exterior radiation and boundary conditions.
The original problem does not impose this continuation property.

Here is an explicit outgoing trial direction allowed by the original
exterior PDE but excluded by this space. Fix a nonzero real vector y
with |y|<a/2, and at k=1 define

    s_y(x)=exp(i|x-y|)/|x-y|,  x != y.

The radial differentiation identity about y gives
(Delta+1)s_y=0 off y. Writing x=r theta gives

    |r theta-y|=r-theta.y+O(1/r),
    s_y(r theta)=exp(ir)/r * [exp(-i theta.y)+O(1/r)],

uniformly in real theta with the differentiated expansion. In
particular (partial_r-i)s_y=O(r^-2), so it is genuinely outgoing.
It is smooth on whole real collars of both spheres r=a and r=b,
and on the complete exterior of any sufficiently small radial
perturbation of either ball. The singularity stays inside both
obstacles. Scaling s_y by any fixed nonzero small constant preserves
these properties and makes it arbitrarily small in each prescribed
finite collection of physical exterior norms.

Suppose its exterior restriction agreed with a series in the above
supergeometric outgoing class. Let S denote the smooth extension of
that series to R^3\{0}. On the connected open set

    Omega=R^3\{0,y},

both S and s_y solve the constant-coefficient Helmholtz equation and
agree on a nonempty exterior open set. Local analyticity and unique
continuation imply equality on Omega. But S is smooth in a full
neighborhood of y because y!=0, whereas for x approaching y through
real points

    |s_y(x)|=1/|x-y| -> infinity.

This is a contradiction. Thus no such coefficient sequence can
represent this exterior field.

The countertest uses a trial scattered-field direction; it does not
claim that p+s_y vanishes on either entire boundary, nor that s_y is
the scattering solution of either base ball for the original plane.
It proves precisely that the trial outgoing class used in the
all-growth global angular formulation is a proper subclass of the
outgoing fields permitted on the relevant physical exteriors.

A convergent construction in this subclass would still be useful and
could produce actual physical solutions. A failure in this subclass,
or in an open product formulation using it, cannot establish
nonexistence in the original exterior class. Allowing internal
singularities away from the origin would require a different domain
for complex radial composition and a fresh global-entire incident
compatibility argument; those are not supplied by the present test.

```


# Fresh complete verification boundary

Independently verify ALL five exact groups in the full statement and all complete proofs, using no prior native/author/reviewer verdict as a premise. Check actual all-growth nonlinear map well-definedness and continuous iterated differentials, the full all-m equivalence O(Q) <-> supergeometric sequences using rotation-word Cauchy estimates, whole complex Hankel bound, full regular C3 convergence at the null cone, all-degree determinant invertibility, exactly real-codimension-one range and explicit normalized continuous inverse. Check the projection e and ell, exact graph normal and area, real shell current identity with actual physical derivatives, signs Jbase=-b²kappa_b ell, neighborhood continuity and precise Pi B=0 iff B=0 without claiming a solution. Verify polynomial tame-estimate countertest quantifiers for ANY open shape neighborhood and SOME fixed larger output compact: high zonal inputs small only on the controlling compact, triple exponential output versus every finite-input-seminorm polynomial, Taylor and finite-rank projection subtractions, actual mixed field/shape direction, and preservation of a separately fixed canonical kernel tangent through epsilon² corrections. Check the separate Lambert method countermodel in full: actual canonical g=Az+B/z and AB>0, forced zero branch, continuous passage through the turning point of w(q), nonzero derivative at w*, every sufficiently small nonzero real parameter, residue coefficients n^(n-1)/n!, full finite jets and compact-specific radii with zero common radius. Do NOT label that scalar equation as the physical scattering equation. Also verify the explicit translated outgoing-monopole proper-subclass test, radiation, collars, connected UCP domain, and pole contradiction, without asserting sound-soft zero traces. All carrying proofs are complete, including the complete M47 proof packet and complete finite-N and canonical entire-space proofs, not a verdict summary. Original unrestricted coefficient-one-plane uniqueness, exact equal-data family and continuation to epsilon1 remain unresolved. Other weighted scales or correlated exact solution sets are not excluded. Return every genuine mathematical error or gap.


Use AGENTS.md to verify the above proof for the statement.