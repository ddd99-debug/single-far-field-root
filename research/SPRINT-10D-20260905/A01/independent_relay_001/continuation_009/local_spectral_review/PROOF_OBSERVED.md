# Exact local annular realization of the canonical first tangent

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
New bounded theorem. The result concerns a common Helmholtz field on
a moving bounded annulus, smooth on its closure. It makes no global
incident/outgoing representation claim. No verifier verdict is a premise.

## 1. Exact statement and the input which is actually used

Normalize k=1 and d=e_z, as in the complete retained first-order and
curved-incident constructions. Let a<b be the first two positive zeros
of the spherical Bessel function j_1. Put

    Omega_0={x in R3:a<|x|<b},
    Psi(theta)=theta_x+i theta_y,
    U_0(r,theta)=j_1(r)Psi(theta),
    kappa_R=j_1'(R), R=a,b.

The specific canonical data are

    W_p=p+V_p, p(x)=exp(ix_z),
    W_1=W_p-U_0=p-U_0+V_p,                            (1.1)
    W_1(Rtheta)=-kappa_R Psi(theta) f_R(theta).        (1.2)

Here f_a,f_b are the real analytic real functions from the complete
first-order construction. In its exact notation,

    f_R(theta)=-2 Re[Psi(theta)K_R(theta_z)]/kappa_R,
    K_R(t)=sum_(l>=2) T_R,l Y_l P_l''(t),
    T_a,l=1, T_b,l=h_l(b)/h_l(a).                     (1.3)

The complete definitions of Y_l, X_l and V_p, including the actual
finite certificate and the infinite-tail inverse, are in the retained
first-order proof. The M47 proof identifies (1.1), rather than W_p,
as the coefficient for the interpolation incident path. The M48
finite-order proof derives factorial bounds guaranteeing that W_1
is a smooth Helmholtz solution on a neighborhood of the closed
annulus. These are complete proof dependencies, not assertions
inferred from a prior PASS label.

The new argument needs only the following explicit seed facts:
f_a,f_b are real analytic real functions on S2; W_1 is a complex
smooth Helmholtz solution on a neighborhood of closure(Omega_0);
and the whole boundary equations (1.2) hold, including the poles
where Psi vanishes. Thus the argument also proves a theorem for
any seed satisfying these exact hypotheses.

The collar implication for the actual canonical field can also be
checked directly from those coefficient formulas. The full row bound
in the first-order proof is

    |S_l|<=C 16^l/(2l-3)!!+30l H_(l-2)^* ||S||_infinity,
    H_l^*=8^(2l+1)/[(2l-1)!!(2l+1)!!].

Together with its genuine bounded infinite inverse, this gives
|X_l|+|Y_l|<=C A^l/l!, including their finite exceptional modes.
The bound |h_l(a)|>=(2l-1)!! a^(-l-1) then makes the outgoing
orthonormal coefficients at most C A_1^l/(l!)^2; changing from P_l
and its order-two harmonic to orthonormal harmonics costs only
polynomial factors. Here (2l-1)!!>=l!. On every compact interval
0<r_0<=r<=r_1 the full Hankel bound is a double factorial times
a geometric factor; every fixed derivative introduces only finite
shifts and polynomial factors. Therefore the outgoing series
converges with all derivatives there. This proves the required
inward collar for W_1 from the actual full series, rather than
assuming that a generic smooth outgoing field extends inward.

Define five real sphere polynomials

    q_1=1, q_2=theta_x^2-theta_y^2, q_3=2theta_x theta_y,
    q_4=2theta_x theta_z, q_5=2theta_y theta_z.         (1.4)

There are epsilon_0>0 and real analytic functions
alpha_j:(-epsilon_0,epsilon_0)->R with
alpha_j(0)=alpha_j'(0)=0 such that the graphs

    r_a(epsilon,theta)=a+epsilon f_a(theta)
                                      +sum_(j=1)^5 alpha_j(epsilon)q_j(theta),
    r_b(epsilon,theta)=b+epsilon f_b(theta)            (1.5)

bound an annulus Omega_epsilon carrying a complex field U_epsilon with

    (Delta+1)U_epsilon=0 in Omega_epsilon,
    U_epsilon=0 on its entire two-component boundary, (1.6)
    U_epsilon|_(epsilon=0)=U_0,
    dU_epsilon/d epsilon|_(Eulerian,0)=W_1.           (1.7)

Each U_epsilon is smooth up to both boundaries and real analytic in
the open annulus. After the explicit radial pullback below, it
depends real analytically on epsilon in every fixed C^m norm.
Its real and imaginary parts are linearly independent Dirichlet
eigenfunctions at the exact eigenvalue 1.

The two surfaces are real analytic embedded spheres and, for all
sufficiently small real epsilon, are positive strictly nested radial
graphs. Their enclosed balls are smooth one-sided obstacles with
connected individual exteriors. This last geometric observation
does not make U_epsilon a physical exterior field.

No globally entire incident field, outgoing continuation beyond
the outer surface, common full far field, or coefficient-one
plane-wave pair is asserted for epsilon!=0. The higher coefficients
need not equal the particular g_R,v_2 already chosen in M47.
The first tangent alone is fixed here. No conclusion at epsilon=1
is made.

## 2. The base Dirichlet cluster is exactly real three-dimensional

We include the spectral isolation argument needed below.
For degree l, a radial solution in the shell is a linear combination
of j_l(r) and y_l(r). Its Dirichlet determinant at eigenvalue 1 is

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a).

It vanishes at l=1, whose radial eigenspace is spanned by j_1.
The Wronskian j_l y_l'-j_l' y_l=1/r^2 ensures that y_1 is
nonzero at the roots of j_1.

For completeness there are no other angular degrees. The finite
positive identity

    r^2 |h_l(r)|^2=Q_l(r)
      =sum_(m=0)^l (l+m)!/(l-m)! * binom(2m,m)/(4^m r^(2m))       (2.1)

follows from the spherical Hankel recurrence. It also follows by
writing Q as an even polynomial in 1/r in the identity
Q'''+4(1-l(l+1)/r^2)Q'+4l(l+1)Q/r^3=0, with constant term one:
successive coefficients satisfy

    c_(m+1)/c_m=(2m+1)(l(l+1)-m(m+1))/(2(m+1)).

Thus Q_l>Q_1 for l>=2 at every r>0. The continuous phase of h_l
has derivative 1/Q_l, by the Wronskian. The l=1 phase increases
by exactly pi between the consecutive j_1 roots: it increases
strictly, its real part vanishes at the endpoints and nowhere
between, and its imaginary part is nonzero at every such zero.
Therefore the l>=2 phase increments lie strictly between zero
and pi, so Delta_l!=0.

For l=0 the increment is b-a. The root equations give
a=pi+arctan a and b=2pi+arctan b, so
pi<b-a<3pi/2. Hence Delta_0=sin(b-a)/(ab)!=0.
Completeness of the spherical harmonics proves that

    E_0=ker(-Delta_D-1)
       =span_R{j_1(r)theta_x,j_1(r)theta_y,j_1(r)theta_z}.          (2.2)

Set

    H=(4pi/3)int_a^b j_1(r)^2 r^2 dr>0,
    phi_i=j_1(r)theta_i/sqrt(H), i=1,2,3.                        (2.3)

These form a real orthonormal basis of E_0 in L2(Omega_0).
The bounded smooth Dirichlet Laplacian has compact resolvent:
the positive form on H10, Poincare and Rellich compact embedding
give this directly. Its eigenvalue 1 is therefore isolated,
with multiplicity exactly three.

## 3. A genuine analytic three-dimensional spectral reduction

Write t=(epsilon,alpha) near zero in R6. On closure(Omega_0) use
the explicit radial map

    T_t(r,theta)=(r+d_t(r,theta))theta,
    d_t=(b-r)/(b-a) [epsilon f_a+sum alpha_j q_j]
                            +(r-a)/(b-a) epsilon f_b.            (3.1)

For sufficiently small t, r+d_t>0 and partial_r(r+d_t)>0.
The map preserves each angular ray and is a diffeomorphism from
the closed base annulus onto the closed graph annulus. Its
coefficients are smooth, and real analytic both in t and in local
spatial charts. It extends to fixed small real collars of the
base boundary. Let J_t=det DT_t, positive near zero.

The unitary identification of the variable L2 space with
H_0=L2(Omega_0) is

    Q_t u=J_t^(1/2)(u composed with T_t).                       (3.2)

Let A_t=Q_t(-Delta_(D,Omega_t))Q_t^(-1). Its fixed form domain
is V=H10(Omega_0), and its Dirichlet form is exactly

    a_t(v,w)=int_(Omega_0) J_t
       [DT_t^(-T) grad(J_t^(-1/2)v)]
          .[DT_t^(-T) grad(J_t^(-1/2)w)].                       (3.3)

Real bilinear notation is used here, with sesquilinear extension
for complex Hilbert spaces. For real t it is symmetric. After
adding the L2 inner product, this form is uniformly coercive
near zero and analytic in t in the bounded-operator norm
V->V*. Indeed multiplication coefficients and their first
derivatives are analytic and uniformly bounded on the fixed
compact domain; the positive Jacobian square root and matrix
inverse use their convergent local power series.

By the Lax--Milgram inverse and its Neumann formula,

    C_t=(A_t+1)^(-1):H_0->H_0

is an analytic compact-operator family. For real t it is positive
self-adjoint. No theorem asserting analytic individual eigenvectors
of a multi-parameter matrix is being assumed.

Choose one positively oriented small complex circle enclosing 1/2
and no other spectrum of C_0. The operator-norm Neumann formula for
its resolvent makes

    P_t=(1/(2pi i))int_circle (z-C_t)^(-1) dz                     (3.4)

analytic for small t. The usual resolvent identity proves P_t^2=P_t,
commutation with C_t, and P_0 equal to the projection onto E_0.
Alternatively these identities follow by the spectral theorem
for real t and analytic continuation. Its rank is three:
if ||P_t-P_0||<1, their restrictions to each other's ranges are
injective, giving equality of the finite ranks. For real t,
P_t is real and orthogonal.

Let Phi:R3->H_0 send e_i to phi_i. Put

    G_t=Phi^* P_t Phi,
    E_t=P_t Phi G_t^(-1/2).                                    (3.5)

Near zero G_t is positive definite and close to I. Its inverse
square root is given by the convergent binomial power series.
Thus E_t is a real analytic orthonormal frame for range P_t,
with E_0=Phi. The notation E_t denotes this isometry, while
E_0 in (2.2) denotes the base eigenspace when used as a set.

For completeness the frame is analytic in every Sobolev norm,
not only in L2. On the fixed smooth annulus, the coefficients
in (3.3) are uniformly elliptic with all derivatives analytic.
Local Dirichlet elliptic regularity gives
C_t:H^s->H^(s+2), for each nonnegative integer s. Analyticity
in these norms follows locally by the inverse identity on the
fixed domain H^(s+2) intersect H10; its invertibility follows
from the same H1 inverse and elliptic regularity. The fixed
complex parameter neighborhood can be taken elliptic and
invertible in H1; regularity upgrades that same inverse.
On range P_t, C_t is invertible. Thus P_t=C_t^m R_(m,t), where
R_(m,t) is the bounded analytic operator defined by inserting
z^(-m) into the Riesz integral. Iteration proves analyticity
of P_t:H_0->H^(2m) for each m. Sobolev embedding proves the
claimed C^m parameter regularity of (3.5) up to the boundary.

Define the real symmetric 3 by 3 matrix

    B(t)=E_t^* A_t E_t-I.                                    (3.6)

This is analytic without manipulating an unbounded operator
derivative: if D(t)=E_t^* C_t E_t, then

    B(t)=D(t)^(-1)-2I,

since range E_t is invariant. In particular B(0)=0, and

    (A_t-1)E_t=E_t B(t).                                   (3.7)

Exact null vectors of B correspond to exact Dirichlet
eigenfunctions at eigenvalue 1 on the moving annulus.

## 4. The derivative is the full Hadamard matrix, with the inner sign

We derive the needed matrix formula directly from (3.7).
Take any real one-parameter direction through zero and write
V=dT/ds|0. The physical frame functions
varphi_i(s)=Q_s^(-1)E_s e_i vanish on the moving boundary and
satisfy

    (-Delta-1)varphi_i(s)=sum_j varphi_j(s) B_ji(s).

Their Eulerian derivatives w_i therefore satisfy

    (-Delta-1)w_i=sum_j phi_j B'_ji(0),
    w_i|partial Omega_0=-(V.nu) partial_nu phi_i.              (4.1)

The differentiability here follows from Section 3; the boundary
equation is differentiation of the actual zero trace.
Green's identity, with phi_k=0 on the boundary, gives

    B'_ki(0)
      =int phi_k(-Delta-1)w_i
      =int_partialOmega w_i partial_nu phi_k
      =-int_partialOmega (V.nu)
                         partial_nu phi_i partial_nu phi_k.   (4.2)

This includes off-diagonal entries; it is not a formula only for
simple eigenvalues.

If the radial velocities at a,b are h_a,h_b, then the outward
normal of the shell is -theta on the inner component and
+theta on the outer component. Therefore (4.2) becomes

    B'_ij=(a^2 kappa_a^2/H)int_S2 h_a theta_i theta_j
             -(b^2 kappa_b^2/H)int_S2 h_b theta_i theta_j.       (4.3)

For the alpha variables in (3.1), h_b=0 and h_a=sum alpha_j q_j.
Let gamma=a^2 kappa_a^2/H>0. The five output coordinates
(B_11,B_22,B_12,B_13,B_23) have derivative gamma times

       [4pi/3,  8pi/15, 0,      0,      0     ]
       [4pi/3, -8pi/15, 0,      0,      0     ]
       [0,      0,     8pi/15, 0,      0     ]
       [0,      0,     0,      8pi/15, 0     ]
       [0,      0,     0,      0,      8pi/15].                 (4.4)

It is invertible. The moment identities follow by rotational
symmetry: int theta_i^2=4pi/3, int theta_i^4=4pi/5, and
int theta_i^2 theta_j^2=4pi/15 for i!=j; odd moments vanish.
For example the fourth moment follows from
2pi int_(-1)^1 t^4 dt, and the mixed moment follows by
expanding (theta_x^2+theta_y^2+theta_z^2)^2=1.
Thus (4.4) is an exact all-boundary computation, with no
numerical rank test.

## 5. The given first tangent makes all five first constraints vanish

Put

    c_0=sqrt(H)(1,i,0)^T, so U_0=Phi c_0.                       (5.1)

For the epsilon direction with alpha=0, the velocity V from
(3.1) has radial boundary values f_a,f_b. By (1.2),

    W_1|partialOmega_0=-(V.nu) partial_nu U_0.

Both W_1 and U_0 solve Helmholtz on the base shell. Green's
identity against every real phi_i gives

    0=int_partialOmega W_1 partial_nu phi_i
      =-int_partialOmega (V.nu) partial_nu U_0 partial_nu phi_i
      =(B_epsilon'(0)c_0)_i.                                  (5.2)

The matrix B_epsilon'(0) is real. Hence it annihilates e_1 and
e_2 separately. By symmetry its five entries in (4.4) vanish.
This is stronger than merely a scalar trace or imaginary-flux
compatibility. It is supplied by the whole first-order
Helmholtz field, including every spherical mode.

## 6. Matching W_1 requires a moving kernel plane

Fix temporarily alpha=0 and form the physical trial frame field

    U_frame(epsilon)=Q_(epsilon,0)^(-1) E_(epsilon,0)c_0.
    w_frame=dU_frame/d epsilon|_(Eulerian,0).                   (6.1)

Equations (3.7) and (5.2) show that w_frame solves Helmholtz
in Omega_0. Its boundary trace is the same as W_1, by (4.1).
Therefore

    W_1-w_frame belongs to E_0 complexified.

There is a unique c_1 in C3 such that

    Phi c_1=W_1-w_frame,
    c_(1,i)=int_(Omega_0) phi_i(W_1-w_frame).                   (6.2)

Every field in this formula is already defined, before the
nonlinear implicit function theorem is solved. In particular
c_1 is not chosen after the result by an unsupported gauge claim.

The unitary Jacobian is not omitted: differentiating (3.2)
at zero gives the explicit identity

    w_frame=E'_epsilon(0)c_0
                      -V.grad U_0-(div V)U_0/2.                (6.3)

Thus (6.2) uses the correct Eulerian derivative.

Set c(epsilon)=c_0+epsilon c_1. Its real and imaginary parts
are linearly independent for small epsilon. Apply ordinary
real analytic Gram--Schmidt to these two vectors, and take
their oriented cross product as the third vector. This gives
O(epsilon) in SO(3), real analytic, O(0)=I, such that

    span_R{O e_1,O e_2}
       =span_R{Re c(epsilon),Im c(epsilon)}.                    (6.4)

This step is needed in general. If one constrained B to
annihilate only the fixed e_1,e_2 plane and then simply added
an arbitrary c_1 in C3, the c_(1,3) component would not in
general remain in ker B. The fixed-plane argument alone
therefore does not justify matching the prescribed field
derivative. Using (6.4) repairs it without adding unknowns
or changing the first linearized constraint.

## 7. Five-dimensional analytic implicit function theorem

Define F:R times R5->R5 by taking entries
(11,22,12,13,23) of

    O(epsilon)^T B(epsilon,alpha) O(epsilon).                   (7.1)

It is a real analytic map, F(0,0)=0. Its alpha derivative
at zero is the invertible matrix (4.4). Its epsilon derivative
at zero vanishes: derivatives of O multiply B(0)=0, while
the relevant entries of B'_epsilon vanish by (5.2).

The ordinary finite-dimensional analytic implicit function
theorem supplies a unique small analytic alpha(epsilon)
with F(epsilon,alpha(epsilon))=0 and alpha(0)=0. Differentiating
this identity proves alpha'(0)=0. In particular

    alpha(epsilon)=O(epsilon^2).                               (7.2)

For this alpha, the real symmetric matrix in (7.1) is of the form

    diag(0,0,beta(epsilon)).

The number beta may vanish; no simple third eigenvalue is
required. Equations (6.4) and (7.1) imply exactly

    B(epsilon,alpha(epsilon))c(epsilon)=0.                      (7.3)

Define on the actual moving annulus

    U_epsilon=Q_(epsilon,alpha(epsilon))^(-1)
                         E_(epsilon,alpha(epsilon))c(epsilon). (7.4)

It is an exact Dirichlet eigenfunction at eigenvalue 1 by
(3.7) and (7.3), proving the whole equations (1.6).
Its real and imaginary parts are independent because E_t
is an isometry and the coefficient vectors are independent.

At zero, (7.4) equals U_0. Since alpha'(0)=0, its physical
Eulerian derivative is

    w_frame+Phi c_1=W_1,

by (6.1)--(6.3). Both the canonical first boundary velocities
and the full canonical common first field are therefore
matched exactly.

## 8. Regularity, geometry, and the exact local scope

The finite parameter construction stays in one small
neighborhood where (3.1) is a diffeomorphism and the Riesz
circle remains separated from the rest of the spectrum.
The functions in (1.5) are analytic on the sphere and in
epsilon. Compactness of S2 gives one epsilon interval with
positive radii and r_a<r_b. These are embedded one-sided
spheres, enclosing radial balls with connected exteriors.

Section 3 proves analytic dependence of the pulled-back
field in every fixed Sobolev, hence C^m, norm. Each physical
field satisfies the constant-coefficient Helmholtz equation
on its open annulus, so it is spatially real analytic there.
It is smooth up to the entire two-component boundary by
Dirichlet elliptic regularity.

For a fixed compact K contained in Omega_0, K lies in
Omega_epsilon for sufficiently small epsilon, and the
Eulerian derivative in (1.7) is a genuine derivative in
every C^m(K). The boundary derivative is understood through
the actual pullback and has the exact trace formula already
proved. It is not an unsupported derivative on moving sets.

This proof asserts a field on the annulus and its smooth
closure. It does not import an unexamined analytic-boundary
reflection theorem or assert a uniform exterior continuation
collar. Such an additional local reflection conclusion, if
desired, is separate from the exact annular realization just
proved. No step here needs it.

In particular, existence of an annular eigenfield does not
identify an entire incident field plus a radiating exterior
solution. Continuation from the annulus can encounter
singularities or fail the required global growth/radiation
conditions. The two enclosed balls are geometrically
admissible, but (7.4) is not asserted to be their common
physical exterior total field.

The original fixed-plane uniqueness problem remains open.
The exact result established here is that the canonical
plane-minus-base tangent has a genuine analytic local
two-zero-boundary realization when only an annular field
is required. Finite-dimensional spectral correction closes
this local problem, including every base resonance, without
claiming global illumination or far-field equality.

## 9. Source and proof boundary

The new Riesz-projection construction, matrix reduction,
Hadamard derivation, five-parameter rank computation and
moving-plane field matching are all supplied above.

The sole imported standard analytic tools are Lax--Milgram,
compactness of H10 into L2 on a bounded smooth domain,
Dirichlet elliptic regularity on smooth domains, the
resolvent/spectral theorem for a self-adjoint compact operator,
and the ordinary finite-dimensional analytic implicit
function theorem. The particular Riesz frame and all
parameter formulas have been derived rather than hidden
inside a multi-parameter eigenvector-selection theorem.

For primary context, El Soufi and Ilias, arXiv:0705.1263v1,
Corollary 2.1 and Lemmas 3.1--3.2 (printed pp.5--10), were
read with their complete relevant proofs. Their one-parameter
analytic domain perturbation and multiple-eigenvalue
Hadamard form agree with the signs and normalization here.
Our multi-parameter cluster frame is constructed directly
in Section 3; no multi-parameter analytic diagonalization
is inferred from that one-parameter result.
Source: https://arxiv.org/pdf/0705.1263

The complete canonical seed dependencies and their exact
source hashes are listed in SOURCE_MANIFEST.json. M47 fixes
W_1=W_p-U_0; M48 supplies the exact all-degree cluster and
the actual collar regularity, and the full first-order
source defines the canonical coefficients. Historical
verdict text appearing inside those full sources is not
used as a substitute for their proofs.

No numerical experiment, installation, native call, Git
operation, Goal/B edit, publication action, or recursive
worker was used for this construction.
