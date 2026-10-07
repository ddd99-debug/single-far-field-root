# Proof candidate: an analytic gauge realizes every fixed canonical shell jet

This is a new argument prompted by `NEXT_RESEARCH_INPUT.md`, whose status
is exploratory. No previous native verdict, and no future verification,
is a premise. The present author contributed to earlier canonical work;
this is an independent attack on the new gauge mechanism, not a claimed
history-blind review of its older dependencies.

## 1. Exact seed and the structural facts actually used

Work at k=1. Let a<b be the first two positive zeros of j_1, set
Omega_0={a<r<b}, Psi=theta_x+i theta_y, kappa_R=j_1'(R), and
U_0=j_1(r)Psi. Throughout, an order-n coefficient means the coefficient
of t^n, not the raw nth derivative.

The actual first field is U_1=W_p-U_0. The fixed quadratic source defines

    U_2=Z=sum_(l,m) [A_lm j_l+B_lm y_l]Y_lm,
    A_1m=0,
    v_2=sum(A_lm+i B_lm)j_l Y_lm,
    Z^s=sum(-i B_lm)h_l Y_lm.

Consequently it is the TOTAL U_2 that has zero regular l=1 coefficient;
the incident v_2 need not have that property. The actual quadratic graph
coefficient is g_R=h_R^(2)+f_R+f_R^2/R.

The direct third-order source similarly defines U_3=T=v_3+T^s with its
total regular l=1 coefficient zero. Its real third graph coefficient is

    h_R=eta_R+2 f_R g_R/R-c_R f_R^3,
    c_R=(8/R^2-1)/6,

where eta_b=0 and eta_a is the explicit rank-five polynomial correction.
Thus h_b need not vanish and h_a need not lie in the five-dimensional
quadratic span. Both full h_R are retained in the cubic seed. There is
no new interpolation shift and v_3 is not replaced by -v_2.

For n>=4 the complete finite-order source, Sections 4 and 5, chooses

    rho_(b,n)=0,
    rho_(a,n)=1/(tau kappa_a) {
      delta_+ +(5/4)[delta_- bar(Psi)^2+bar(delta_-)Psi^2]
        +(5/2)[delta_0 theta_z bar(Psi)+bar(delta_0)theta_z Psi]},
    tau=y_1(b)/y_1(a),  delta_+ real.

This is exactly a real member of Q=span_R{q_1,...,q_5} in the statement.
The radial interpolation sets the regular l=1 coefficient of the total
U_n equal to zero. The explicit recursion depends only on n and its
already fixed prefix. Every U_n is smooth and Helmholtz on r>0, every
rho_(R,n) is real smooth, and all whole-boundary formal coefficients
vanish. These are the full structural properties needed below. No
bound uniform in n, and no prior convergence assertion, is assumed.

The first, second and third fields and graphs satisfy their exact
whole-boundary equations. In particular

    U_1(R)+kappa_R Psi f_R=0,
    U_2(R)+f_R U_1'(R)+kappa_R Psi(g_R-f_R^2/R)=0.

At third order the complete load is

    U_3(R)+f_R U_2'(R)+g_R U_1'(R)+(f_R^2/2)U_1''(R)
       +kappa_R Psi[h_R-2 f_R g_R/R+c_R f_R^3]=0.

The carrying source proofs establish these for the actual fields on
complete spheres, including the zeros of Psi. They do not divide by Psi.

## 2. The base eigenspace and its normalization

The Dirichlet kernel at eigenvalue one is exactly

    K_0=span_R{j_1(r)theta_x,j_1(r)theta_y,j_1(r)theta_z}.

For clarity, the all-degree exclusion behind this claim is elementary.
With h_l=j_l+i y_l,

    r^2 |h_l(r)|^2=Q_l(r)
       =sum_(m=0)^l [(l+m)!/(l-m)!] binom(2m,m)/(4^m r^(2m)).

The constant term is one; successive coefficients have ratio
(2m+1)(l(l+1)-m(m+1))/(2(m+1)). This follows by substituting the
polynomial into the radial squared-modulus ODE, or the finite Hankel
formula. Hence Q_l>Q_1 for l>=2. The phase derivative of h_l is 1/Q_l.
Between consecutive j_1 zeros its degree-one phase increases by pi,
whereas every l>=2 increment lies strictly between zero and pi. Thus
j_l(a)y_l(b)-j_l(b)y_l(a) is nonzero for every l>=2. For l=0 this
determinant is sin(b-a)/(ab), nonzero because pi<b-a<3 pi/2. At l=1
the Wronskian ensures y_1(a),y_1(b) are nonzero and the radial kernel
is spanned by j_1. Harmonic completeness proves the claim.

Put

    H=(4 pi/3) integral_a^b j_1(r)^2 r^2 dr>0,
    phi_i=j_1(r)theta_i/sqrt(H),
    Y_i=sqrt(3/(4 pi))theta_i.

The phi_i form a real L2-orthonormal basis of K_0, and
U_0=sum_i phi_i c_(0,i) with c_0=sqrt(H)(1,i,0)^T.
Compact Dirichlet resolvent on the bounded smooth base annulus isolates
this rank-three cluster.

## 3. Parameter-analytic spectral frame on a fixed domain

Let z=(t,beta) in a small neighborhood of zero in R^6 and define

    d_a=t f_a+t^2 g_a+t^3 h_a+sum beta_j q_j,
    d_b=t f_b+t^2 g_b+t^3 h_b.

Fix two smooth real radial functions chi_a,chi_b on [a,b] such that
chi_a=1 near a, chi_a=0 above a small inner collar, chi_b=1 near b,
chi_b=0 below a small outer collar, and their supports are disjoint.
Choose them to vanish on a nonempty fixed middle annular band I.
The map

    T_z(r,theta)=[r+chi_a(r)d_a(theta)+chi_b(r)d_b(theta)]theta

is a diffeomorphism from the closed base annulus to the graph annulus
for small real z. It is the identity on I. Its coefficients are smooth
in space and analytic in z in every C^m norm. Spatial analyticity of the
cutoffs is neither true nor needed. Let J_z=det DT_z>0 and set

    Q_z u=J_z^(1/2)(u composed with T_z).

On V=H_0^1(Omega_0), the pulled-back Dirichlet operator A_z has form

    a_z(v,w)=integral J_z [DT_z^(-T) grad(J_z^(-1/2)v)]
                              dot[DT_z^(-T) grad(J_z^(-1/2)w)].

Use real bilinear notation with the usual complex extension. Parameter
formulas involving adjoints are first defined for real parameters;
their holomorphic extensions use the bilinear transposes of the
real-analytic coefficients, not pointwise conjugation of a complex
parameter. For real parameters A_z is self-adjoint. Adding the L2 mass gives a uniformly
coercive form. Its coefficients, inverses and positive square roots are
analytic in z, and the Lax--Milgram inverse followed by the local
Neumann formula makes C_z=(A_z+1)^(-1) analytic as a compact operator
on fixed L2. A fixed small circle around 1/2 defines

    P_z=(1/(2 pi i)) integral_circle (lambda-C_z)^(-1) d lambda.

It has rank three, is real orthogonal for real z, and is analytic.
Let Phi e_i=phi_i and define

    E_z=P_z Phi (Phi^*P_z Phi)^(-1/2).

The inverse square root is its convergent series near the identity.
E_z is a real orthonormal analytic frame for range P_z.

All the required higher regularity is on this fixed domain. Elliptic
Dirichlet regularity makes C_z map H^s to H^(s+2) for every nonnegative
integer s. Local analytic inversion on the fixed domain
H^(s+2) intersect H_0^1 gives analyticity in that norm. The same small
complex parameter neighborhood can be chosen for the coercive H1
inverse and the isolated L2 contour; its strongly elliptic inverse is
then upgraded by regularity, rather than selecting a different real
solution for each s. For the projection, the identity

    P_z=C_z^m R_(m,z),
    R_(m,z)=(1/(2 pi i)) integral_circle
                            lambda^(-m)(lambda-C_z)^(-1) d lambda

proves analyticity L2 -> H^(2m). The contour avoids zero. Elliptic
bounds on compact parameter subsets give finite bounds in each fixed
Sobolev norm. Thus E_z is analytic in every fixed C^m norm, including
the boundary; no theorem about analyticity of eigenvectors under a
multiple eigenvalue is assumed.

The symmetric analytic three-by-three matrix

    B_z=(E_z^* C_z E_z)^(-1)-2I

satisfies B_0=0 and (A_z-1)E_z=E_z B_z. The physical columns
e_j(z)=Q_z^(-1)E_z e_j lie in the exact Dirichlet domain. Away from
the constraints they satisfy a coupled cluster equation, not necessarily
the scalar equation (Delta+1)e_j=0. This distinction matters below.

## 4. Exact Cauchy normalization and its analytic matrix

Fix a sphere Sigma={r=r_c} within the middle band I, with outward radial
normal, and set v_i(x)=y_1(r)Y_i(theta). Define on a smooth field V near
Sigma

    L_i(V)=integral_Sigma [V partial_nu v_i-v_i partial_nu V] dS.

This is a continuous complex-linear Cauchy functional, real-valued on
real fields. For a Helmholtz field, orthogonality and
j_1 y_1'-j_1' y_1=1/r^2 give

    L_i((alpha j_1+beta y_1)Y_j)=alpha delta_ij.

All other angular degrees have zero pairing. Thus its sign and constant
are precisely those in the proposal; there is no extra minus sign or
factor r_c^2. The y_1 part cancels completely.

Define G_ij(z)=L_i(e_j(z)). Because T_z and J_z are the identity and one
on a neighborhood of Sigma, this is just a fixed continuous C^1 trace
functional of the analytic frame E_z. Hence G is a real analytic real
matrix. At the base

    G(0)=sqrt(4 pi/3)/sqrt(H) times I,

which is invertible. Invertibility persists in a neighborhood of zero.
The gauge below therefore does not require analytic composition of a
merely smooth physical frame with a parameter-dependent evaluation point.

The originally proposed deformed-surface version works as well. For any
smooth radial reference diffeomorphism T_z and any fixed interior Sigma,
write ehat_j=J_z^(-1/2)E_z e_j, and let cof DT=det(DT)DT^(-T). Its matrix
is exactly the integral on the fixed reference Sigma of

    ehat_j grad(v_i)(T_z) dot(cof DT_z nu)
      -v_i(T_z)[DT_z^(-T) grad(ehat_j)] dot(cof DT_z nu).

The irregular test functions v_i are real analytic on a fixed compact
positive-radius collar. Their compositions with T_z are analytic in the
parameter in each needed fixed C^m norm, by their holomorphic extension
to a common small complex neighborhood of that compact collar. The
remaining factors are analytic smooth multipliers and traces of E_z.
This proves that version of G is analytic without joint analytic
regularity of a physical eigenframe up to a moving boundary.

Surface independence must NOT be used for the off-constraint columns
e_j, which are not in general scalar Helmholtz fields. It is used only
after a vector c is known to satisfy B_z c=0. Then both sum c_j e_j and
v_i solve Helmholtz between nearby homologous surfaces, and the vector
field V grad v_i-v_i grad V has zero divergence. Its flux is the same
on those surfaces. Intersecting radial surfaces cause no difficulty:
one may integrate over signed radial slabs, or use the closed flux form
and homology inside the annulus. Therefore both versions impose the
same final physical regular-coefficient gauge.

## 5. The prescribed gauge polynomial uses the actual total seed

Let

    A(t)=sum_(n=0)^3 t^n L(U_n).

These are finite three-vectors computed from actual fixed Helmholtz
fields, not new unknown functions. In fact L(U_2)=L(U_3)=0, so

    A(t)=sqrt(4 pi/3)(1,i,0)^T+t L(W_p-U_0).

Using the degree-three expression keeps the full seed convention
visible; its last two coefficients happen to be zero. No formula here
substitutes the regular incident coefficients for total j/y coefficients.

Set c(z)=G(z)^(-1)A(t). It is complex-valued real analytic, and
c(0)=sqrt(H)(1,i,0)^T. Its real and imaginary parts remain independent
for all small real z. Apply real analytic Gram--Schmidt to these two
vectors and take the oriented cross product as the third unit vector.
The result O(z) belongs to SO(3), O(0)=I, and its first two columns span
the real plane generated by Re c(z), Im c(z). In particular the plane
is allowed to depend on beta as well as t.

## 6. Five real constraints and the analytic implicit function theorem

Let F(z) be the entries (11,22,12,13,23) of O(z)^T B_z O(z). It is a
real analytic map into R^5. The vanishing of these five entries for a
symmetric three-by-three matrix says that the matrix is
diag(0,0,b_3), and hence that B_z annihilates both Re c(z) and Im c(z).
This is exactly B_z c(z)=0. There are not six independent real matrix
conditions: symmetry identifies the two off-diagonal pairings on the
prescribed two-plane.

At z=0 every derivative of O is multiplied by B_0=0. The beta derivative
therefore equals the usual five-coordinate Hadamard derivative. The
inner radial displacement is q_j and the outer one is zero. With
gamma=a^2 kappa_a^2/H>0 this derivative is gamma times

    [4pi/3,  8pi/15, 0,      0,      0     ]
    [4pi/3, -8pi/15, 0,      0,      0     ]
    [0,      0,     8pi/15, 0,      0     ]
    [0,      0,     0,      8pi/15, 0     ]
    [0,      0,     0,      0,      8pi/15].

For completeness the sign follows from Green's formula. An Eulerian
frame derivative w_i has boundary trace -(V dot nu)partial_nu phi_i
and satisfies (-Delta-1)w_i=sum_j phi_j B'_ji. Thus

    B'_ki=-integral_boundary (V dot nu)
                              partial_nu phi_i partial_nu phi_k.

On the inner component nu=-theta, so a positive radial displacement
has V dot nu negative. Its contribution is
gamma integral q_j theta_i theta_k. The displayed moments use
integral theta_i^2=4pi/3, integral theta_i^4=4pi/5, and
integral theta_i^2 theta_k^2=4pi/15 for i!=k. The determinant of the
five-by-five matrix is nonzero.

The finite-dimensional real analytic implicit-function theorem now
gives a unique small analytic beta(t) with beta(0)=0 and F(t,beta(t))=0.
Define

    U(t)=Q_(t,beta(t))^(-1) E_(t,beta(t)) c(t,beta(t)).

It solves Helmholtz at eigenvalue one, vanishes on both whole boundaries,
and has exact gauge L(U(t))=A(t). Its real and imaginary parts are
independent because the frame is an isometry and the coefficient
vectors are independent. This guarantees multiplicity at least two,
not exactly two: b_3 may also vanish and it does vanish at the base.

We have not yet assumed beta=O(t^4). That is a consequence of the
following exact comparison, which simultaneously checks all seed jets.

## 7. An elementary uniqueness lemma for one difference order

Suppose V solves Helmholtz on the base annulus, smoothly up to its
boundary, and h belongs to the REAL span Q, with

    V(a,theta)=-kappa_a Psi h(theta),
    V(b,theta)=0,
    L(V)=0.

Green's second identity against each real phi_i gives

    0=integral_boundary V partial_nu phi_i
     =(a^2 kappa_a^2/sqrt(H)) integral_S2 Psi h theta_i.

Hence P_1(Psi h)=0. The exact five projections are

    P_1(Psi q_1)=Psi,
    P_1(Psi q_2)=(2/5)bar(Psi),
    P_1(Psi q_3)=(2i/5)bar(Psi),
    P_1(Psi q_4)=(2/5)theta_z,
    P_1(Psi q_5)=(2i/5)theta_z.

Indeed q_2=(Psi^2+bar(Psi)^2)/2,
q_3=(Psi^2-bar(Psi)^2)/(2i),
q_4=theta_z(Psi+bar(Psi)), and
q_5=theta_z(Psi-bar(Psi))/i. Use
P_1(Psi bar(Psi)^2)=(4/5)bar(Psi),
P_1(Psi^3)=0, P_1(Psi theta_z bar(Psi))=(2/5)theta_z,
and P_1(Psi theta_z Psi)=0. The nonzero constants are the ratios
integral(1-theta_z^2)^2/integral(1-theta_z^2)=4/5 and
integral theta_z^2(1-theta_z^2)/integral theta_z^2=2/5.

If h=sum h_j q_j with real h_j, its projection is therefore

    h_1 Psi+(2/5)(h_2+i h_3)bar(Psi)
                         +(2/5)(h_4+i h_5)theta_z.

The three complex angular functions are independent, so all five real
h_j vanish. Thus V has zero trace on both boundaries and lies in the
complexification of K_0. Write V=sum d_i j_1 Y_i. Its Cauchy gauge is
L_i(V)=d_i, so the last hypothesis forces V=0.

This proves the full difference-order uniqueness with all complex
components retained. The real rank five does not omit an independent
condition: for a real h the coefficient of Psi in the displayed
projection is real. In the original constructive recurrence the
remaining real condition is supplied by flux. In this comparison it
is already part of the three complex Green equalities and requires no
extra unknown. Nothing is divided by the vanishing factor Psi.

## 8. Exact preservation of all canonical coefficients

The pulled-back U(t) is analytic in every fixed C^m norm by construction.
It therefore has all material derivatives. Converting a fixed finite
number of them to Eulerian derivatives uses only the smooth inverse
radial map and a finite chain rule; it requires no infinite series
convergence. The resulting Eulerian coefficient Uhat_n is smooth up to
the base boundary and solves (Delta+1)Uhat_n=0 on Omega_0, since the
physical PDE has constant coefficients. On fixed interior compacts
these are ordinary parameter derivatives. Their boundary values are
the exact finite Taylor composition of the zero moving trace.

The fixed middle band makes the gauge particularly simple:
L(Uhat_n) is the coefficient of t^n in A(t). It equals L(U_n) for
n=0,1,2,3, and is zero for n>=4, as is the canonical L(U_n). Equivalently,
the same conclusion follows from the flux invariance of Section 4
on the final exact Helmholtz fields.

Proceed by induction in n. At n=0 the graph and field agree with the
canonical base. Suppose every field and graph coefficient below n
already agrees. The full boundary composition at degree n depends on
the new coefficients only through

    Uhat_n(R)+kappa_R Psi rhohat_(R,n);

all its other terms use lower indices and are identical to those of
the canonical recursion. Subtraction gives

    (Uhat_n-U_n)(a)=-kappa_a Psi h_n,
    (Uhat_n-U_n)(b)=0,

where h_n=rhohat_(a,n)-rho_(a,n). For n<=3 the candidate's extra
coefficient is just the n-th coefficient of beta dot q, so h_n belongs
to Q. For n>=4 both the candidate and canonical higher inner
coefficients belong to Q, and both higher outer coefficients vanish.
In all cases the gauge difference is zero.

The uniqueness lemma gives h_n=0 and Uhat_n=U_n. This proves the
induction for every natural number n. At n=1,2,3 it also proves the
first three coefficients of beta vanish. Hence beta=O(t^4) and the
complete actual cubic seed is retained. At every n>=4 it proves that
the analytic beta coefficient is precisely the previously fixed
canonical inner correction, and its complete total-field coefficient
is the previously fixed U_n.

No formal implicit-function theorem has been imported. The analytic
solution was constructed first by an ordinary finite-dimensional IFT,
and equality of each coefficient follows from a finite PDE comparison.
This is stronger than matching a scalar flux or only a first tangent.

## 9. Convergence and the precise meaning of analyticity

On the reference closed annulus, Q_z U(t)=E_z c(z) is analytic in
every fixed C^m norm, with a common sufficiently small parameter
neighborhood available in the construction. The unweighted material
pullback U(t) composed with T_z is J_z^(-1/2)E_z c(z), also analytic
in these norms. Its Taylor coefficients are the formal material
composition of the canonical U_n and graph jet by Section 8. Thus this
material series converges; beta and the graph series converge as well.

Because T_z is the identity on the middle band I, the physical series
sum t^n U_n converges there, with all fixed derivatives on a fixed
closed smaller band, to U(t). No moving evaluation is involved.

The physical assertion on any fixed compact K subset Omega_0 follows
without a joint analytic-boundary regularity theorem. Choose new radial
cutoffs whose transition collars are so small that their map is the
identity on a fixed closed annular band containing both K and Sigma.
Repeat Sections 3--6 with the SAME seeded graph formulas and the SAME
physical gauge. This yields an analytic physical field on K.

These repeated constructions do not choose different physical germs.
To see uniqueness, take any small beta and any exact Dirichlet field
near U_0 satisfying the physical gauge. Under the original pullback its
eigenvalue-one vector lies in the isolated rank-three cluster. Its
frame coordinates are forced to be G_z^(-1)A(t). They therefore obey
the original five equations F(z)=0. The local IFT uniqueness forces
the original beta(t), and then invertibility of G forces the original
field. Consequently the alternate-cutoff solution coincides with U(t)
for sufficiently small parameter. This proves analyticity on K and
convergence of its canonical Eulerian Taylor series near zero. The
radius may depend on K; no claim is made about a radius uniform up to
all of R^3 or on all complex spatial compacts.

This uniqueness argument also proves the local uniqueness assertion
in the statement. It does not assert uniqueness of all annular
eigenfields without the exact gauge, or of remote IFT branches.

## 10. What has and has not been established

The proposed gauge survives the seed and structure attack, with two
necessary qualifications already built into this proof:

1. Only the final constrained combination is a scalar Helmholtz field;
   off-constraint cluster columns do not enjoy Cauchy-flux surface
   independence. Their pairing matrix is nevertheless analytic by
   direct fixed-domain traces or the full cofactor formula.
2. The exact eigenvalue has multiplicity at least two, not invariably
   exactly two. At the base its multiplicity is three.

The actual full third graph terms are retained and the gauge uses total
radial coefficients. Once these points are respected, five real
constraints suffice to match every complex seed component and every
subsequent canonical coefficient. There is no additional polar
regularity condition hidden in a division by Psi.

The theorem only sums the canonical jet on bounded annular domains.
Although each canonical coefficient splits as a globally entire
incident plus an outgoing field, it does not follow that these two
separate series have a common nonzero parameter radius in global
entire or outgoing topologies. The local Cauchy gauge fixes only three
regular coefficients, not the growth of the infinite regular sequence.
The particular global Cauchy range condition, and in particular the
exact coefficient-one-plane condition, remains unproved. No physical
same-far-field pair, no continuation to t=1, and no solution of the
original unrestricted uniqueness problem is asserted.

The full earlier canonical sources and the new root proposal are bound
in SOURCE_BINDING.json. The new proof uses their exact fields, their
whole-boundary equations and the specified fixed recursion, not their
verdict labels. No new numerical experiment, native verifier, Git,
publication, Goal/B action, installation or additional worker was used.
