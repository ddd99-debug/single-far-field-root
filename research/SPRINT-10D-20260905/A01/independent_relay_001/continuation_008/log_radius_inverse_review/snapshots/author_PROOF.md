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
