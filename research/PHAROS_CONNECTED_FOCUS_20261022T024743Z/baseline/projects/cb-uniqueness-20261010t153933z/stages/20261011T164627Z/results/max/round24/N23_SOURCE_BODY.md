# The whole-shell positive part and its actual-source remainder

Worker max, round23, stage20261011T164627Z. Execution backend: PHAROS.
AUTHOR DERIVATION — UNVERIFIED. No fact_submit is authorized in this round.
This is one integrated proof probe and method audit. It is not a fact and
does not establish N, X, CB or SC uniqueness.

## 1. Original pair, notation, and the precise scope

Fix k>0 and d in S^2 before choosing an original strictly nested CB pair
D_- compactly contained in D_+. Each D is nonempty and bounded, with its
complete smooth embedded one-sided boundary; each material is path
connected, and each complete boundary and own exterior is connected.
The only incident field is p(x)=exp(ik d.x), with coefficient one.
Let U_±=p+s_± be the outgoing sound-soft total fields and suppose their
complete complex FF4 far fields agree:

    s_±(R theta)=exp(ikR) F_far(theta)/(4pi R)+O(R^-2).

Accepted fact ccec61f8b1a236b2 supplies the actual common field U=U_-,
smooth on the closed shell Omega=D_+ minus closure(D_-), with

    (Delta+k^2)U=0,  U=0 on Gamma_- and Gamma_+,
    q=partial_nu- U,  r=partial_nu+ U.

The normals nu_± point out of the respective materials. The shell
outward normal n is -nu_- on Gamma_- and nu_+ on Gamma_+.
All walls, all components and the entire complex field remain.

Put Phi_k(z)=exp(ik|z|)/(4pi|z|) and retain the actual full layers

    L_-(x)=integral_Gamma- Phi_k(x-y) q(y) dS_y,
    L_+(x)=integral_Gamma+ Phi_k(x-y) r(y) dS_y.

Green's identity with (Delta+k^2)Phi_k=-delta gives U=p-L_- in G_-.
The outgoing scattered-field term on a remote sphere cancels its
outgoing kernel counterpart, and the plane term equals p. With the
observation point inside D_+, the same identity for the outer obstacle
has no delta point and gives L_+=p there. Thus U=L_+-L_- on Omega.
These are also the source signs in accepted d3f5f9ce49d040a2; its cap
estimates are not used in this proof.

Define, only from those fixed physical fields,

    Psi=L_-/p=a+i b,  f=a-1=-Re(U/p),  b=-Im(U/p),
    E={x in Omega:f(x)>0},  T=f_+ on Omega,  T=0 off Omega,
    h=1_E partial_d b,  D=partial_d=d.grad.

Here a,b,f are real; f=b=0 on BOTH walls. The full actual field is not
replaced by f. Both f and b are retained throughout. The function T is
a mathematical test and is not a physical scattering field or source.
Direct demodulation gives

    Delta f=2k D b,       Delta b=-2k D f.                 (1.1)

Accepted e1a550f65eb9c368 gives a nonzero phase period on every nonzero
component of U. Multiplication by p^-1 changes the phase one-form by
the exact form -k d.dx. Hence a loop of nonzero U/p has nonzero winding
and must cross the negative real ray. At such a point f>0. Therefore
T is nonzero. This uses the independent component-period clause of
e1a, not any of its additional local divisor assumptions. This old
ray-crossing consumer is not claimed as new.

The principal author conclusions below are the complete positive
measure formula (2.7), the full source and Fourier factorization
(3.1)–(3.5), and the exact original-q remainders and sign audit in
Sections 4–7. They leave an actual physical sign unproved.

## 2. A global positive measure, with every wall and critical stratum

No regular-value, finite-perimeter, analytic-wall, or nodal-stratum
hypothesis is imposed on E. The following proof only uses the actual
smoothness of f up to the two physical walls and its zero traces.

Choose H in C-infinity(R), nondecreasing, H=0 on (-infinity,0], H=1
on [1,infinity), and 0<=H<=1. Let

    beta_epsilon(t)=integral_0^t H(s/epsilon) ds.

This is smooth, convex and identically zero for t<=0. It has
beta_epsilon(0)=beta_epsilon'(0)=0. On the closed shell set
T_epsilon=beta_epsilon(f), and extend it by zero. Its value and first
normal derivative agree with zero across BOTH physical walls.
Consequently, as a distribution on R^3,

    Delta T_epsilon
      =1_Omega H(f/epsilon) Delta f + mu_epsilon,
    dmu_epsilon=1_Omega epsilon^-1 H'(f/epsilon)|grad f|^2 dx.
                                                               (2.1)

There is no boundary term at positive epsilon; the boundary terms
will appear in the limit of the nonnegative volume measure mu_epsilon.
Taking a test equal to one on a fixed neighborhood of closure(Omega)
shows

    0<=mu_epsilon(R^3)
      =-integral_Omega H(f/epsilon)Delta f
      <=integral_Omega |Delta f|.                          (2.2)

The zero extension of f is Lipschitz: in a boundary chart its zero
trace and bounded derivative give a linear bound by wall distance,
and its weak first derivative has no jump. The same is true of T.
Since H(f/epsilon)grad f converges a.e. and boundedly to 1_E grad f,
T_epsilon tends to T in H^1(R^3) and uniformly. Also
H(f/epsilon)Delta f tends in L^1 to 1_E Delta f. Thus (2.1) converges
distributionally to a uniquely determined nonnegative finite measure
mu, along the FULL epsilon limit, and

    Delta T=2k h dx+mu,
    mu(R^3)=-2k integral_E D b.                            (2.3)

All mu_epsilon are supported in the same compact set; (2.2) therefore
also gives weak convergence against continuous functions on that set.
The measure is supported in {f=0} in closure(Omega), including both
walls. At an interior point with f<0 or f>0 the asserted support follows
by using a test in a small neighborhood in (2.1).

Here is a proof that no part of mu is concealed on a critical level
stratum. Smoothly extend f to a neighborhood of the closed shell and
put g=grad f there. Let chi be smooth, 0<=chi<=1, equal to one for
arguments <=1 and zero for arguments >=4, and set

    chi_delta=chi(|g|^2/delta^2).

For a fixed nonnegative smooth compactly supported phi, (2.3) gives

    integral phi chi_delta dmu
     =-integral_E g.grad(phi chi_delta)
      -integral_E phi chi_delta Delta f.                   (2.4)

The term containing grad phi tends to zero because |g|<=2delta
on its support. The term containing grad chi_delta is bounded by

    C_phi integral_{E intersect {delta<=|g|<=2delta}} |D^2 f|,

which tends to zero by bounded convergence: the indicated sets converge
pointwise to the empty set. Finally D^2 f=0 almost everywhere on
{grad f=0}. To see this without a level-set regularity theorem, apply
the following one-dimensional fact to each component of grad f on
coordinate lines, then use Fubini: the derivative of a C^1 function
vanishes at every accumulation point of its zero set; the remaining
isolated zeros form a countable set on each line. Thus every derivative
of every gradient component vanishes almost everywhere on its zero
set. This proves the asserted Hessian statement and makes the last
term in (2.4) tend to zero. Dominated convergence with the finite
measure mu now proves

    mu({x in closure(Omega):f(x)=0, grad f(x)=0})=0.         (2.5)

This proof includes critical points on both physical walls. It does
not require their critical sets to be small in surface measure.

On the interior regular level

    Z_reg={x in Omega:f(x)=0, grad f(x)!=0},

the implicit-function theorem and ordinary integration by parts on
its two local sides give dmu=|grad f|dH^2. On a physical wall f=0
and grad f is normal. If its inward derivative c=-partial_n f is
positive, f>0 immediately inside and the zero extension contributes
c dS; if c<0 it contributes zero. The c=0 part has zero mu mass by
(2.5). Since partial_n f=-Re(partial_n U/p), the inward derivatives
are

    -partial_n f=-Re(q/p) on Gamma_-,
    -partial_n f= Re(r/p) on Gamma_+.                      (2.6)

The full formula is therefore

    dmu=|grad f| dH^2|Z_reg
        +(-Re(q/p))_+ dS|Gamma_-
        +( Re(r/p))_+ dS|Gamma_+.                         (2.7)

The weighted interior surface integral is globally finite by (2.2);
no unweighted perimeter bound was smuggled into its derivation. There
is no extra mass on a critical, multiple, singular, or wall-critical
part of {f=0}. The support of the regular contribution can have critical
points in its closure; that is compatible with its zero mass there.

For completeness even the outer density in (2.7) has the same complete
inner-q representation. Differentiating U=p-L_- at the separated outer
wall gives

    Re(r(x)/p(x))
      =-Re[p(x)^-1 integral_Gamma- q(y)partial_nu+(x)Phi_k(x-y)dS_y].

The demodulated derivative of the incident plane is ik d.nu_+ and has
zero real part; it has not been omitted from the complex r. Similarly
the interior vector grad f is

    Re[p(x)^-1 integral_Gamma- q(y)
                         (grad_x Phi_k(x-y)-ik d Phi_k(x-y))dS_y].

These formulas, together with the full actual condition Re(Psi)=1
on the level and Psi=1 on both walls, specify the entire measure from
the same q. No outer source is varied independently.

No assertion mu(R^3)>0 follows merely from T!=0 in this argument.
In particular one must not turn the zero-mass balance (2.3) into a
contradiction without supplying an additional implication. The strict
old identity is instead

    integral_E T D b=-(1/(2k)) integral |grad T|^2<0,        (2.8)

obtained by testing (1.1) with T. Equation (2.8) is exactly the old N17
identity and is included only to distinguish its T-weighted load from
the unweighted mass load in (2.3).

## 3. The compact Helmholtz source and characteristic factorization

Products of the smooth plane with distributions give

    (Delta+k^2)(pT)=p[mu+2k h dx+2ik D T dx].               (3.1)

The derivative DT is the ordinary bounded weak derivative
1_E Df. It has no physical-wall delta because T has zero trace.
This formula retains the full positive measure, the real volume load,
and the imaginary current. Equivalently, its complex volume part is

    2k 1_E(Db+iDf)=2ik 1_E D conjugate(Psi).               (3.2)

The test field pT is compact and has zero far field. In fact, more
than a sphere identity is available. With Fourier convention
hat v(xi)=integral exp(-i xi.x)v(x)dx, extended to measures and
compact distributions, let eta=xi-kd. Taking the Fourier transform
in (2.3) and (3.1) gives, for every real xi,

    hat mu(eta)+2k hat h(eta)=-|eta|^2 hat T(eta),
    hat mu(eta)+2k hat h(eta)-2k(d.eta)hat T(eta)
       =(k^2-|xi|^2)hat T(eta).                           (3.3)

Thus for every theta in S^2, eta=k(theta-d),

    hat mu(eta)+2k hat h(eta)+|eta|^2 hat T(eta)=0.          (3.4)

The characteristic vanishing is an EXACT FACTORIZATION of the same
positive-part distribution; it is not a second independent equation
that cancels the actual drift. The same computation holds for complex
frequencies, replacing squares by the bilinear sum of squares, because
all sources are compact. All angular derivatives of (3.4) differentiate
the existing identity (3.3).

At theta=d it reduces to (2.3). The first unweighted moments and the
second moments of the scalar identity are, with i,j in {1,2,3},

    integral x_i dmu+2k integral_E x_i D b=0,
    integral x_i x_j dmu+2k integral_E x_i x_j D b
          =2 delta_ij integral T.                        (3.5)

They contain explicit actual-source moments, not just moments of a
positive measure. Higher tests retain the same load. A nonconstant
positive real exponential cannot remove this issue on the shifted
characteristic variety: eta=i v, v real, would require
-|v|^2+2ik d.v=0, which forces v=0. This observation does not exclude
other complex-frequency methods; it identifies the sole unsigned
exponential test here.

There is also an exact compact current retaining the signed level
term if one wants to rewrite the drift as a divergence. Extend b
smoothly near the closed shell and define

    J_E=1_E(grad f-2k b d),
    div J_E=mu-2k b D1_E.                                (3.6)

The product b D1_E in (3.6) is a DISTRIBUTION, defined for every smooth
test phi by

    <b D1_E,phi>=-integral_E [phi Db+b Dphi].               (3.7)

Its full original-source kernel is therefore

    <b D1_E,phi>
      =-Im integral_Gamma- q(y) integral_E p(x)^-1
           [phi(x)(D_x Phi_k-ik Phi_k)+(Dphi)(x)Phi_k]dx dS_y

for REAL phi. The singularities again are integrable. This avoids
assuming finite perimeter or replacing the current by regular level
pieces. On an interior regular level its density, when localized to
that patch, is b Df/|grad f|. At degenerate levels no such quotient
is used. The positive measure mu charges no critical point by (2.5),
but that fact alone does NOT discard a contribution of b D1_E there.

To verify (3.6) with all physical extensions, replace 1_E by
1_Omega H(f/epsilon). Its boundary value is zero, so the extended
current has no boundary jump at positive epsilon. Its divergence is

    dmu_epsilon/dx-2k b epsilon^-1 H'(f/epsilon) Df.

The currents converge in L^1 to J_E, and their second term converges
distributionally to 2k b D1_E, by differentiating the convergent
bounded functions 1_Omega H(f/epsilon). The full limiting wall
measure in (2.7) is retained in mu. Thus (3.6) is a complete current
identity, not a regular-level flux formula with degenerate pieces
discarded. No assertion that b D1_E is a finite measure is needed.

## 4. Complete original-q kernels and a positive Green test

For x strictly in Omega put

    Z_q(x)=p(x)^-1 integral_Gamma- q(y)
                     [D_x Phi_k(x-y)-ik Phi_k(x-y)] dS_y.

This is exactly D Psi(x), so Db=Im Z_q and Df=Re Z_q.
For any smooth REAL weight w on closure(Omega) define

    K_{E,w}(y)=integral_E w(x)p(x)^-1
                     [D_x Phi_k(x-y)-ik Phi_k(x-y)] dx.

Then the full actual-source identity is

    integral w dmu
       =integral T Delta w
        -2k Im integral_Gamma- q(y)K_{E,w}(y)dS_y.          (4.1)

All boundary source points are retained and E itself depends on the
same actual q. In particular this is a nonlinear restriction on the
physical source, not a positive quadratic form on freely chosen q.

The needed Fubini statement holds even when E approaches Gamma_-.
Writing rho=|x-y|, the differentiated kernel obeys

    |D_x Phi_k-ik Phi_k|<= (2k/rho+1/rho^2)/(4pi).          (4.2)

Both singularities are locally integrable in THREE volume dimensions.
Let ell_0=max{|x-y|:x in closure(Omega),y in Gamma_-},
and Q1=integral_Gamma- |q|. Integration of (4.2) in a ball centered
at each y gives the explicit physical bound

    integral_Omega |Z_q(x)|dx <= Q1(k ell_0^2+ell_0),
    mu(R^3)<=2k Q1(k ell_0^2+ell_0),
    |integral_E w Db|<=||w||_infinity Q1(k ell_0^2+ell_0).  (4.3)

These are absolute upper bounds. They furnish no opposite sign.
No uniform separated-kernel bound at the actual inner wall is used.

For a real Fourier frequency eta define the complex kernel

    K_eta(y)=integral_E exp(-i eta.x)p(x)^-1
                     [D_x Phi_k(x-y)-ik Phi_k(x-y)]dx,
    Z_eta=integral_Gamma- q(y)K_eta(y)dS_y.

Taking an imaginary part AFTER a complex Fourier weight would be
incorrect. The correct two-source formulas are

    hat h(eta)=[Z_eta-conjugate(Z_{-eta})]/(2i),
    i(d.eta)hat T(eta)=[Z_eta+conjugate(Z_{-eta})]/2.        (4.4)

Consequently the complete original-source sphere equation is

    hat mu(k(theta-d))
       +2ik conjugate(Z_{-k(theta-d)})=0.                 (4.5)

It contains both q and its conjugate through (4.4), exactly as dictated
by the real positive part. At eta=0, Re Z_0=integral DT=0 and
mu(R^3)=-2k Im Z_0. Nothing has proved Im Z_0 nonnegative.

A stronger weighted test uses the positive Newtonian kernel
Gamma_0(z)=1/(4pi|z|). From (2.3), on the WHOLE space,

    T(x)=-integral Gamma_0(x-z)dmu(z)
         -2k integral_E Gamma_0(x-z) Db(z)dz.              (4.6)

Here is a pointwise justification, including x on the measure support.
For a cutoff of a ball of radius r, the distributional formula bounds
mu(B_r) by C Lip(T) r^2+C||h||_infinity r^3. Dyadic shells then show
that the Newtonian potential of mu is finite and continuous, with its
contribution from a radius-r ball bounded by C r. The volume potential
has the same property. The right side of (4.6) and T have the same
Laplacian and decay at infinity; their difference is an entire harmonic
function tending to zero, hence is zero by its mean-value identity.

Thus the ACTUAL q-dependent Newtonian-weighted load satisfies

    integral_E Gamma_0(x-z)Db(z)dz
      =-[T(x)+integral Gamma_0(x-z)dmu(z)]/(2k).            (4.7)

It is strictly negative wherever T(x)>0. For x outside the shell it
still balances the complete positive measure potential. Its original
source kernel is (4.1) with w(z)=Gamma_0(x-z), interpreted by the
integrable kernel integral. If x is strictly in the fluid, its distance
from Gamma_- separates the two possible singular centers, so absolute
Fubini follows from (4.2). For other x the identity (4.6) itself is
valid; no extra singular-source Fubini statement is needed.

This serious positive-Green test produces an exact negative source
load, not a contradiction. To consume it one would need an independent
physical lower bound on the SAME q-dependent integral in (4.7).

## 5. Direct estimate through the positive Dirichlet Laplace inverse

This attempt uses both equations (1.1), rather than only repeating
the T-weighted identity (2.8). Let A=-Delta with Dirichlet boundary
conditions on the FULL Omega. Its inverse G_D:H^-1(Omega)->H_0^1(Omega)
is defined by

    integral grad(G_D ell).grad v=<ell,v>  (v in H_0^1).

The gradient norm is a Hilbert norm on H_0^1 of the bounded shell;
the Riesz representation theorem gives the inverse and uniqueness.
This is an inverse at zero of the Laplacian, not an inverse of
Delta+k^2. In particular no Helmholtz resonance is removed.

For real v in L^2(Omega), Dv denotes the functional
<Dv,phi>=-integral v Dphi. Set

    Bv=-D G_D Dv.

The variational definition gives, for real v,w in L^2,

    <Bv,w>_L2=integral grad(G_D Dv).grad(G_D Dw),
    0<=<Bv,v><=||v||_L2^2,   B1=0.                       (5.1)

Indeed testing the equation for G_D Dv with itself bounds its gradient
norm by ||v||_L2. Polarization proves self-adjointness and the positive
contraction bound. D1 is zero as a functional on H_0^1, giving B1=0.

The ACTUAL b and f satisfy exactly

    b=2k G_D Df,      Af=4k^2 Bf,
    h=-2k 1_E Bf.                                        (5.2)

Consequently the two different quantities in (2.3) and (2.8) are

    mu(R^3)=4k^2 <Bf,1_E>,
    ||grad T||_L2^2=4k^2 <Bf,T>.                          (5.3)

If S=(-f)_+, then f=T-S and the second pairing in (5.3) is

    <BT,T>-<BS,T>.                                       (5.4)

Positivity in (5.1) controls the first term but not the second. The
mass pairing in (5.3) is another mixed pairing; it is not <Bf,f>.
For any real constant c, the direct quantitative estimates are

    0<=mu(R^3)<=4k^2 |E|^(1/2)||f-c||_L2,
    ||grad T||_L2^2<=4k^2||f-c||_L2 ||T||_L2,
    ||grad f||_L2^2=4k^2<Bf,f><=4k^2||f||_L2^2.           (5.5)

The lower bound on the mass comes from (2.7), not from a sign theorem
for arbitrary mixed B pairings. Poincare's inequality applied to the
last line can only force f=0 under lambda_1(-Delta_Omega)>4k^2.
The existing nonzero U already has Rayleigh quotient k^2 and implies
lambda_1<=k^2. Thus this small-size coercivity condition cannot hold
for a hypothetical pair and adds no general exclusion.

The full spectral and original-source representations make the
remaining mixed term explicit. Let e_j be a complete real L^2
orthonormal Dirichlet Laplace eigenbasis on Omega, with eigenvalues
lambda_j>0, all multiplicities retained. Then

    <Bf,1_E>=sum_j lambda_j^-1
                 (integral_Omega f D e_j)(integral_E D e_j).       (5.6)

The series converges by Cauchy--Schwarz in the variational energy.
Each first factor is the exact physical moment

    integral f D e_j
      =Re integral_Gamma- q(y)
            [integral_Omega p(x)^-1 Phi_k(x-y)D e_j(x)dx]dS_y.     (5.7)

The constant -1 in f disappears because e_j has zero trace and
integral_Omega D e_j=0. All eigenfunctions, including any lambda_j=k^2,
remain in (5.6). No coefficient is prescribed independently of q.
Equivalently,

    mu(R^3)=4k^2 Re integral_Gamma- q(y)J_E(y)dS_y,
    J_E(y)=integral_Omega (B1_E)(x)p(x)^-1 Phi_k(x-y)dx.    (5.8)

For fixed y on Gamma_-, Phi_k(.-y) belongs to L^2(Omega), uniformly
in y, by its 1/|x-y| singularity in three dimensions. B is bounded on
L^2, so the source interchanges in (5.7)–(5.8) follow by the L^2
bound and q in L^1 of its smooth compact wall. This representation
retains the full original source and the full shell inverse.

There is a precise operator-level obstruction to a missing sign
inference. A positive self-adjoint B is not a positivity-preserving
operator. In this case it cannot be: if 0<=v<=C then positivity
preservation and B1=0 would imply 0<=Bv<=C B1=0. Truncation and the
L^2 bound would force B=0, whereas (5.1) is strictly positive for a
smooth compactly supported mathematical test v with Dv not identically
zero. Such tests are not physical densities or scattering fields.

Even a Markov-type disjoint-support sign is unavailable. In a fixed
interior ball of the ORIGINAL shell the Dirichlet Green kernel has
the local form G_D(x,y)=Gamma_0(x-y)-H(x,y), with H smooth on a
smaller ball times itself. Here H is the harmonic correction to the
Newtonian singularity, with smooth boundary data because this ball
is separated from the original walls. Away from x=y, B has kernel

    D_x D_y G_D(x,y)
      = [|x-y|^2-3(d.(x-y))^2]/[4pi|x-y|^5]
        -D_x D_y H(x,y).                                 (5.9)

The first term is positive for small transverse separation and
negative for small axial separation; the smooth correction is bounded.
Choose two nonnegative smooth test bumps in sufficiently small disjoint
balls centered at such separated points inside the same fixed interior
ball. Their cross pairing has the corresponding strict sign. The
positive transverse case violates the disjoint-support nonpositivity
that would be needed for a Dirichlet-form positive-part argument.

This is a minimal check of a proposed OPERATOR inference on the existing
shell. It neither varies an obstacle nor replaces f,q by those tests.
It therefore refutes only automatic sign transfer from (5.1), not any
additional statement restricted to the actual physical q. Equations
(5.3), (5.6) and (5.8) locate exactly that surviving restriction.

## 6. Full outgoing kernel decomposition and its cross-radiation term

The original outgoing condition can be inserted without discarding
either physical wall. Define the complete physical far-source column

    Q(theta)=integral_Gamma- exp(-ik theta.y)q(y)dS_y
            =-F_far(theta).

Let K_E=K_{E,1}. Viewed as a function of its observation variable y
outside the bounded set closure(E), it is an outgoing mathematical
probe with FF4 far field

    A_E(theta)=-ik(1+d.theta)
                  integral_E exp(-ik(theta+d).x)dx.        (6.1)

This follows by differentiating the outgoing kernel expansion in
(4.2)'s source variable. The coefficient p^-1 and its -ik derivative
both remain. In distribution notation, its source is

    rho_E=-p^-1 D1_E,
    K_E(y)=<rho_E(x),Phi_k(y-x)>.                         (6.2)

The derivative D1_E is interpreted as a compact distribution; no
finite-perimeter assumption is inserted into (6.2). To verify the
formula, differentiate the product p^-1 times the test kernel:
-<D1_E,p^-1 Phi>=integral_E D(p^-1 Phi). This is just the definition
of K_E. This probe is NOT the original physical source q and is NOT
another observed incident wave.

Its radiation does not vanish merely because A_E(-d)=0. Indeed E has
positive volume since T!=0. For theta close to -d, the integral in
(6.1) tends to |E|>0; the prefactor is nonzero for theta!=-d.
Thus A_E is not identically zero, and

    ||A_E||_L2(S^2)<=4k sqrt(pi/3)|E|.                    (6.3)

The exact decomposition of the mass load distinguishes radiation
positivity from a mixed term. Write

    C_k(z)=cos(k|z|)/(4pi|z|),
    H_k(z)=sin(k|z|)/(4pi|z|)
          =k/(16pi^2) integral_S2 exp(ik theta.z)dS_theta,
    K_E^C(y)=integral_E p(x)^-1[D_x C_k(x-y)-ik C_k(x-y)]dx,
    K_E^H(y)=integral_E p(x)^-1[D_x H_k(x-y)-ik H_k(x-y)]dx.

Then K_E=K_E^C+i K_E^H, and both K_E^C and K_E^H are generally
complex because p^-1 and -ik are retained. Absolute Fubini in the
smooth H_k kernel gives

    integral_Gamma- q K_E^H
       =k/(16pi^2) integral_S2 Q(theta)A_E(-theta)dS_theta.

Hence the full q-dependent residual is exactly

    I_E:=integral_E Db
       =Im integral_Gamma- q K_E^C
        +k/(16pi^2) Re integral_S2 Q(theta)A_E(-theta)dS_theta,
    mu(R^3)=-2k I_E.                                    (6.4)

There is no square on the right side of (6.4). The first term is the
complete cosine-kernel source term; its imaginary part cannot be
discarded because q and the demodulation are complex. The second is
a mixed radiation pairing. Its legitimate estimate is only

    |radiation term|<=k/(16pi^2)||Q||_L2 ||A_E||_L2,        (6.5)

with (6.3) available. The cosine term has the absolute upper bound
of (4.3). These estimates retain all phases and do not supply a sign.

For comparison, the genuine nonnegative outgoing flux is

    M=k/(16pi^2) integral_S2 |Q(theta)|^2 dS_theta.

For the actual scattered field s=-p Psi its conserved current is
J_s=k d|Psi|^2+Im(conjugate(Psi)grad Psi). On either complete wall,
Psi=1, so J_s.nu_±=k d.nu_±+partial_nu± b. The integral of d.nu_±
on each closed wall is zero. Applying the outgoing flux identity
separately in the two actual exteriors gives

    integral_Gamma- partial_nu- b=M,
    integral_Gamma+ partial_nu+ b=M.                       (6.6)

In the shell their signs subtract, since its inner normal is -nu_-.
Also b=0 on both walls gives

    integral_Omega Db=0.                                 (6.7)

Thus the unrestricted source kernel has zero actual moment, whereas
the E-restricted kernel in (6.4) retains its full volume and phase
dependence. Neither (6.6) nor (6.7) is a sign for that kernel. The
fixed unit plane and original outgoing condition have been used in
Q, in both layers, in the kernel p^-1, and in (6.6); they have not
been replaced by an arbitrary source or an added incident column.

## 7. Why spatial positivity does not yet give angular conditional positivity

Accepted fact 4438cebb4584682f concerns a complex-linear Hermitian
functional on the sphere-polynomial algebra, with L(1)=0 and
L(conjugate(R)R)>=0 whenever R(d)=0. Its representation follows
from THOSE hypotheses. It does not construct such a functional from
an arbitrary positive measure in physical space.

The positivity actually proved here is

    integral |v(x)|^2 dmu(x)>=0.

For finite collections of real frequencies eta_j it also implies
positive definiteness of the matrix hat mu(eta_i-eta_j), because
its quadratic form is an integral of a squared exponential sum.
The single shifted-sphere values in (3.4) instead involve
eta=k(theta-d). Pairwise differences k(theta_i-theta_j) do not in
general lie on that shifted sphere. The automatic Fourier identity
conjugate(hat mu(eta))=hat mu(-eta) does not close on this shifted
sphere: theta would have to be replaced by 2d-theta, which belongs
to S^2 only when theta=d. Thus it does not provide the Hermitian
sphere-functional hypothesis. The forward value is mu(R^3), not zero.

There is an exact way to test the strongest plausible positivity
transfer. Let v(x) be any finite superposition of mathematical plane
tests exp(ik theta.x), with arbitrary complex coefficients. It solves
(Delta+k^2)v=0 but is not an additional measured incident. In (4.1)
take the REAL nonnegative weight w=|v|^2. Then

    integral |v|^2 dmu
      =2 integral T(|grad v|^2-k^2|v|^2)
       -2k Im integral_Gamma- q K_{E,|v|^2}.               (7.1)

The first term is not pointwise nonnegative, and the second is the
actual q-dependent weighted load, with E still fixed by q. Imposing
a coefficient cancellation on v at one angular point does not delete
this latter term. Equation (7.1), rather than positivity of mu alone,
is what any proposed shell-realization or conditional-positive
transfer must control.

This is also why accepted 2abf707933a28273 cannot pay the missing
estimate by projection. Under original column matching its actual
nonzero source q_d survives in the kernel of the relative form.
Its strict coercive finite-codimension projection removes the
prescribed plane; its nonnegative angular projection retains that
zero mode. This accepted limitation is not overridden by introducing
the distinct positive test measure (2.7).

No use of 4438 or 2ab as a source-realization theorem is made here.
The complete identities (4.1), (4.5) and (7.1) explicitly retain
the missing source contribution instead.

Even if an angular realization were supplied by additional work,
conditional positivity would not itself force a measure to vanish.
Fact 4438cebb4584682f explicitly allows the bounded functional
L(P)=integral[P(theta)-P(d)]dnu(theta) for any finite positive angular
measure nu. Its signed representative has the negative forward atom
-nu(S^2)delta_d. Creating a zero-constant normalization by subtracting
forward mass is therefore not a contradiction or a missing source
cancellation. The physical realization and its remaining q term would
still have to be proved.

There is a further concrete failure of the direct shell-realization
substitution: pT is not a nonzero shell Helmholtz eigenfield. If
(Delta+k^2)(pT)=0 in Omega, division by p would give
Delta T+2ik DT=0 there. T is real, so Delta T=0 and DT=0 separately.
Testing the first equation with T in H_0^1(Omega) gives T=0, contrary
to the original-pair period. Hence the positive-part construction
necessarily has an interior load; its compact nonradiation cannot
be identified with membership in the homogeneous shell eigenspace.
This does not rule out a different realization argument, but it
specifies what the most direct one would have to repair.

## 8. Scope, direct-attempt outcome, and the first unpaid condition

The full-shell positive-part distribution proposed in TASK is correct
as an author derivation, with the wall signs and critical-level
classification in (2.7). The compact source has the exact factorization
(3.3), and its characteristic identity retains the actual q term in
(4.5). No regular level or subset of either physical wall has been
substituted for the full shell. The regular nodal set R of fact
184062570f94c998
may be empty; it is not used anywhere here.

Two substantial direct sign attempts were carried through. The
positive Green test gives the strictly negative actual-source load
(4.7) wherever T>0. Elimination through the positive Dirichlet inverse
gives the full mixed B pairings (5.3), their explicit q kernels,
and bounds (5.5); its kernel has both disjoint-support signs. The
complete outgoing insertion gives (6.4), retaining an unsignable
cosine term and a cross-radiation term rather than a radiation norm.

The first remaining actual-source scalar in the measure-mass test is

    Im integral_Gamma- q K_E
      =integral_E Db=-mu(R^3)/(2k).                       (8.1)

For a directly consumable T-sensitive version, the first remaining
quantity is the Newtonian-weighted original-source integral in (4.7).
An independent nonnegative lower bound for that SAME integral at a
point with T>0 would contradict (4.7). No such bound is proved.
Alternatively, an actual-source sign making h>=0 a.e. on E would,
together with (2.3), make compact T subharmonic and hence zero. No
such sign is proved either. Merely finding mu(R^3)=0 would require
an additional argument: it does not by itself erase the signed
volume load in (2.3).

No sign-improving whole-component reformulation was obtained. The
operator test takes place in a fixed interior ball; selecting a
component does not itself supply an additional physical sign. A
favorable component estimate remains unproved. No formulas above
are asserted for a rough component, and no clipped cap is substituted
for one. A |U| component exhaustion is therefore not used or presumed
in any asserted formula: the derivation is global on the actual
full shell throughout.

The source terms have not been proved zero or of an incompatible
sign. Outcome (b), the full identity and direct-estimate audit, is the
result of this bounded probe. It does not refute a physical inequality
that uses additional original-source structure. It does rule out
silently dropping these terms, treating a mixed Green or radiation
pairing as a square, or applying an angular representation theorem
without its hypotheses. General N, X, CB and SC remain OPEN.
