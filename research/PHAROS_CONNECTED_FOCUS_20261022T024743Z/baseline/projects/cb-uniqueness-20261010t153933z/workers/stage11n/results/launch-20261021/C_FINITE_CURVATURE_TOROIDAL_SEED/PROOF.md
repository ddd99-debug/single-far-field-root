# Complete construction attempt and exact failed physical step

PHAROS stage11n24. AUTHOR_UNVERIFIED; no native verification is requested.
Every new lemma below is an internal step of this one author argument,
not a separately accepted fact. The original endpoint remains open.

## 1. The selected mechanism and the actual meridian operator

The attempt is to manufacture an isolated double eigenvalue in the
**meridional**, rather than azimuthal, sector of a finite solid-torus shell;
preserve it while making both meridians noncircular and breaking reflection;
then match the entire two-dimensional complex normal-trace space to the
actual outer-obstacle unit-plane response. This avoids C081 C4's exact
azimuthal-mode mismatch and the preceding round's remote disk limit.
The last step is tested, not assumed from the first two.

Use cylindrical coordinates (rho,phi,z), with the axis parallel to d after
rotation. A rotationally invariant physical field satisfies

  (partial_rho^2+rho^-1 partial_rho+partial_z^2+k^2)U=0.       (1)

The map u -> psi=sqrt(rho)u is unitary from L2(rho d rho dz) to L2(d rho dz).
Integration by parts, with Dirichlet data, gives

  sqrt(rho) H_rho (psi/sqrt(rho))
       =[-partial_rho^2-partial_z^2-1/(4 rho^2)]psi.          (2)

Thus the curvature potential is negative in the positive Dirichlet
Hamiltonian, and is retained. For a general azimuthal sector exp(im phi)
the potential is (m^2-1/4)/rho^2 instead. The index m is not the polar
index n about (rho,z)=(4,0) used below.

Every forward operator in this proof is the actual three-dimensional
operator, with Phi_k(X,Y)=exp(ik|X-Y|)/(4 pi |X-Y|). In a meridian boundary
integral its single-layer kernel is the full azimuthal integral

  rho' integral_0^{2 pi}
     Phi_k((rho,0,z),(rho' cos phi,rho' sin phi,z')) d phi,   (3)

times meridian arclength. Normal derivatives give the other kernels.
No planar Hankel radiation kernel is substituted. Exterior uniqueness,
the original invariant load, and rotation of the complete obstacle imply
that the actual field has m=0 exactly. Possible m!=0 shell resonances
remain legitimate but do not enter this invariant physical field or the
invariant controls. We make no assertion that the full 3D eigenspace has
dimension two.

## 2. A finite-curvature spectral crossing with full tail bounds

Put B={1<r<2} in the (x,z) plane, r=sqrt(x^2+z^2), and let mu_{n,j}
be the j-th radial eigenvalue of its planar Dirichlet Laplacian in angular
order n>=0. Set lambda=mu_{1,1} and lambda_0=mu_{0,1}.
For a radial factor f, the substitution v=sqrt(r)f changes the radial
form into the interval-(1,2) Dirichlet form

  integral_1^2 [|v'|^2+(n^2-1/4)r^-2 |v|^2] dr.            (4)

The interval eigenvalues are j^2 pi^2. Min-max and pointwise comparison
of these potentials give

  pi^2+3/16 <= lambda <= pi^2+3/4,
  pi^2-1/4 <= lambda_0 <= pi^2-1/16,
  lambda-lambda_0 >= 1/4,
  mu_{2,1}-lambda >= 3/4,
  mu_{n,1}-lambda >= (n^2-1)/4,  n>=1.                    (5)

Also mu_{0,2}>=4 pi^2-1/4>lambda+3/4, and all other radial second
eigenvalues are still larger. Consequently the complete planar spectrum
consists of one ground eigenvalue lambda_0, then exactly the doublet
lambda, and all remaining eigenvalues >=lambda+3/4. This argument
accounts for every polar order and radial index.

Consider F_t(x,z)=(4+exp(t)x,exp(-t)z), |t|<=tau=1/250.
Its determinant is one. Pulling (2) back to B gives the exact operator

  H_t=L_t+V_t,
  L_t=-exp(-2t)partial_x^2-exp(2t)partial_z^2,
  V_t(x)=-1/[4(4+exp(t)x)^2].                              (6)

Since 4-2 exp(t)>1.99, -B_0<V_t<0 with B_0=8/125=0.064.
The elementary exponential series give, for |t|<=tau,

  exp(-2tau)>.992,  2 sinh(2tau)<.016002,
  cosh(2tau)<1.000033,  sinh(2tau)<.008001.                 (7)

For example, the terms of exp(.008) after the quadratic term have
successive ratio at most .008/3, which gives these strict upper bounds;
exp(-.008)>1-.008. These are written inequalities, not a floating-point
certificate. We only use 9<pi^2<10 below.

Let nu_j(t) denote the full ordered Dirichlet eigenvalues of H_t. For
the ordered planar eigenvalues mu_j, form comparison gives

  exp(-2tau)mu_j-B_0 <= nu_j(t) <= exp(2tau)mu_j.            (8)

In particular the second/third cluster is isolated from the first by
more than

  .992/4-.016002*10-.064 = .02398,

and from the fourth and every higher eigenvalue by more than

  .992*3/4-.016002*(43/4)-.064 = .5079785.                 (9)

The same bounds hold when V_t is replaced by s V_t, 0<=s<=1.
They prove that the complete m=0 spectral cluster has rank exactly two,
without deleting the complementary spectrum. Reflection z -> -z
commutes with the operator. Following the rank-two projection from the
planar annulus, its even and odd ranks are one each throughout this box.
Denote the two real simple sector eigenvalues by nu_e(t),nu_o(t).

Here is an explicit sign change, not just an appeal to an accidental
crossing. For L_t alone use its additional reflection x -> -x. In the
(x-odd,z-even) and (x-even,z-odd) subspaces, the planar normalized ground
vectors are respectively f(r)cos(theta) and f(r)sin(theta). The next
eigenvalue in either of those subspaces is at least lambda+2: n>=3
costs at least 2 by (5), and higher radial indices cost more.

Write a_0(u)=integral_B |grad u|^2 and
b(u,v)=integral_B(u_x conjugate(v_x)-u_z conjugate(v_z)).
If u_c,u_s are these normalized vectors, angular integration gives

  b(u_c,u_c)=lambda/2,  b(u_s,u_s)=-lambda/2,
  |b(u,v)|<=sqrt(a_0(u)a_0(v)).                            (10)

For the first identity the mixed radial term is integral f'f dr=0
because f(1)=f(2)=0. The rest is half of the full energy.
The L_t form is cosh(2t)a_0-sinh(2t)b. At t=tau the two test quotients
are mu_c=lambda(c-s/2), mu_s=lambda(c+s/2), where
c=cosh(2tau), s=sinh(2tau)>0.

For either vector u_0, decompose u=a u_0+v with v perpendicular to u_0
in its parity subspace. Then a_0(v)>=(lambda+2)||v||^2. For its test
quotient mu,

  a_t(u)-mu||u||^2
  >= D a_0(v)-2s |a| sqrt(lambda a_0(v))
  >= -s^2 lambda |a|^2/D,
  D=exp(-2tau)-mu/(lambda+2).                              (11)

The last inequality is the square completion in sqrt(a_0(v)). Since
lambda<43/4, mu_s/(lambda+2)<.847 and D>.145. Therefore the true
ground value of either parity subspace lies in [mu-.0048,mu], because
(.008001)^2*(43/4)/.145<.0048. These two values are the two cluster
values: their positions and the absence of any other nearby eigenvalue
follow from (8)-(9) with V=0. Thus their difference at t=tau exceeds

  lambda sinh(2tau)-.0048
  > (147/16)*.008-.0048 = .0687 > B_0.                    (12)

The odd value is larger. At -tau, interchange x and z in L_t; the
opposite sign follows. Adding V_t can change each sector value by an
amount in [-B_0,0], so the difference changes by at most B_0, not by
twice that number. The two strict opposite signs persist for H_t.

Continuity and the intermediate value theorem now give t_* in
(-tau,tau) with nu_e(t_*)=nu_o(t_*)=:lambda_*.
Equations (8) and (5) give 9<lambda_*<11. Equations (9) prove that its
complete axisymmetric multiplicity is exactly two. No numerical root,
unknown multiplicity, or unproved spectral tail enters this seed.

## 3. Two real controls and a genuinely noncircular asymmetric family

Let Omega_* = F_{t_*}(B), and choose the real weighted-orthonormal
eigenfields u_e,u_o of H_rho, of even and odd parity respectively.
Equivalently psi_i=sqrt(rho)u_i are flat-L2 orthonormal for (2).
On the outer meridian gamma_+ put

  g_i=partial_n psi_i=sqrt(rho)partial_n u_i,
  D=g_e^2-g_o^2,  C=2g_e g_o.                             (13)

Here n is outward from the shell on its outer boundary. D is even and
C is odd under z reflection. Neither function is identically zero.
Indeed, zero Dirichlet and normal data on an outer open arc force an
eigenfield to vanish by boundary unique continuation. Both g_i therefore
are nonzero on dense open subsets. If D vanished identically, on an arc
where g_o!=0 continuity would give g_e=+g_o or g_e=-g_o. The corresponding
linear combination would have zero Cauchy data and would vanish. This
contradicts independence. The product C also cannot vanish identically.

Choose real analytic even/odd normal controls h_1,h_2 on gamma_+ such that

  integral h_1 D ds !=0,  integral h_2 C ds !=0.             (14)

This choice is fully available: in the standard ellipse angle, take a
finite cosine Fourier approximation to D and a finite sine approximation
to C, with uniform errors small enough to leave respectively more than
half of integral D^2 ds and integral C^2 ds. Select the first truncation
with those properties. It is a finite choice of geometry controls, not
a truncation of the eigenfields or the scattering response. Parity makes
both cross integrals zero.

For completeness, the variation matrix for an arbitrary domain normal
velocity h on the whole shell boundary is

  M_ij(h)=-integral_{partial Omega_*} h (partial_n psi_i)
                                      (partial_n psi_j) ds. (15)

The weight version is the same formula with rho ds and u_i. In physical
material normal velocities h_- and h_+, it reads

  M_ij= integral_{gamma_-} h_- rho q_i q_j ds
        -integral_{gamma_+} h_+ rho r_i r_j ds,              (16)

where q_i and r_i use their respective outward material normals.
The signs differ because the shell outward normal on its inner wall
is opposite to the inner material normal.

One can derive (15) without differentiating an individual split
eigenvalue. Pull the domain back, conjugate by the positive Jacobian
square root, and use the resolvent contour around the isolated rank-two
cluster. The pulled coefficients depend real analytically on the finitely
many deformation parameters. A resolvent Neumann series and the contour
integral give an analytic projection. Project the two reference vectors
and multiply their Gram matrix by its inverse square root to obtain an
analytic real orthonormal frame. The compressed operator is a real
symmetric matrix B(a,b,epsilon); it uses the *full* resolvent.

At the double point, differentiating the Eulerian equation and its zero
Dirichlet trace gives boundary data -h partial_n psi_j. Green's formula
against psi_i yields (15); the derivatives of the choice of orthonormal
frame cancel because B(0)=lambda_* I. The fixed potential in (2) adds
no boundary term. This also follows from the weighted Hadamard formula
with eta=-log(rho), dm=rho d rho dz, dmu=rho ds. The exact literature
check is Gomes--Marrocos--Mesquita, arXiv:1510.07076v4, Proposition 3;
published J. Spectr. Theory 14 (2024), DOI 10.4171/JST/526, Proposition 3,
formula (3.8). It states analytic one-parameter branches for a multiple
Dirichlet eigenvalue under domain diffeomorphisms and the boundary matrix
-integral h partial_n u_i partial_n u_j dmu. The multi-parameter matrix
used here is obtained by the resolvent construction just described; we
do not assert analytic ordering of split eigenvalues in many parameters.

For outer velocities a h_1+b h_2, the derivative of

  (B_11-B_22, 2 B_12)                                     (17)

is diagonal with entries -integral h_1 D ds and -integral h_2 C ds.
Both are nonzero by (14). The ordinary finite-dimensional analytic IFT
therefore solves a=a(epsilon), b=b(epsilon), with a(0)=b(0)=0, for any
specified analytic free deformation of both walls. The whole rank-two
matrix is then scalar, with common value lambda(epsilon)>0; (9) and
operator continuity preserve the complementary gap. This supplies the
claimed spectral inverse, including the entire low/high complement.

Here is a choice ensuring that the free direction is not just a hidden
translation or a retained mirror. On the inner ellipse take a nonzero
odd real analytic normal function f_- perpendicular to its vertical
translation velocity n_z. It can be chosen by projecting sin(3 theta)
off n_z; if that residual were zero, use sin(5 theta). On the outer
ellipse let W=span_R{h_2,n_z}, using the arclength L2 inner product.
At least one of sin(3 theta),sin(5 theta),sin(7 theta) is outside this
space of dimension at most two. Take the first, and set f_+ to its
nonzero orthogonal residual. These functions are analytic and odd.
Deform the inner wall by epsilon f_- and the outer wall by

  epsilon f_+ + a(epsilon)h_1+b(epsilon)h_2.                (18)

Normal graphs are taken on the complete meridians, using disjoint collars.
If t_*=0, the inner first velocity is outside the tangent space of circles
in its odd sector, and the outer odd first velocity is outside the span
of n_z and h_2. Neither meridian can remain a circle for arbitrarily
small nonzero epsilon. If t_*!=0, both reference ellipses already are
noncircular, and this persists. The same argument excludes a horizontal
reflection after a small vertical recentering: such a reflection would
force the first odd normal velocity to be a multiple of n_z. To justify
the sequence form of this assertion, the reflection center is the vertical
centroid and is O(epsilon); division by epsilon in the reflected normal-
graph identity gives that necessary first-order relation. It contradicts
the choices of f_-,f_+. Hence both walls are noncircular and have no common
horizontal mirror for all sufficiently small nonzero epsilon.

The normal graphs remain strictly nested, embedded and away from rho=0.
Each bounds a simply connected meridian disk. Its revolution is a solid
torus: material is a disk times S^1 and the complete boundary is T^2.
The meridian complement in the half-plane is connected and can reach
the axis and infinity; lifting such paths proves the complete 3D exterior
is connected. Equivalently the two disjoint collar maps give an ambient
isotopy from the explicit concentric-meridian tori. The entire boundaries
are analytic and one-sided. No tube is added or presumed to be a zero wall.

Choose Q e_3=d, and set

  D_±(epsilon)=Q [sqrt(lambda(epsilon))/k] rev(A_±(epsilon)). (19)

The resulting shell eigenvalue is exactly k^2. This follows by applying
Delta_x to u(k Q^T x/sqrt(lambda)); no change of the incident coefficient
is involved. At epsilon=0 the dilation lies between 3/k and sqrt(11)/k,
so all major radii, meridional radii and separation widths are finite
fixed multiples of the wavelength. Their major/minor ratio remains about
two. Small nonzero epsilon changes these by bounded factors. This is
not a large-R limit of two-dimensional disk scattering.

For each such epsilon choose a real basis phi_1,phi_2 of the complete
axisymmetric shell eigenspace, normalized in the actual 3D volume. Then
phi_1+i phi_2 solves the 3D Helmholtz equation on the whole shell and
vanishes on both complete tori, with independent real and imaginary
parts. We do not claim it has no internal zeros, has nonzero normal
derivative everywhere, or extends to the required outgoing physical field.

## 4. The full original-source test fails at this seed

All notation from this point is in the physical coordinates of (19).
Write Gamma_±=partial D_±, and let

  q_+=partial_nu U_{D_+}[p]
      =partial_nu p-Lambda_+^{out}(p|Gamma_+),
  r_j=partial_nu phi_j|Gamma_+,
  R(a,b)=a r_1+b r_2.                                    (20)

These are whole-wall data. The source convention and complete outgoing
DtN formula are accepted fact edce6d1507222d53, parts 1 and 4. The
complete own-wall smoothness and source phase obligations also remain
those of that fact and 2c98210dc59fde04; no auxiliary shell field is
substituted for the physical q_+.

This test also retains the full 3D eigenspace if other azimuthal sectors
resonate. The actual q_+ is independent of phi. A normal trace from any
m!=0 sector has that nonzero azimuthal order and is L2-orthogonal to q_+
and to both columns of R, since the complete surface measure is
2 pi rho ds after azimuthal integration. Splitting the entire finite
eigenspace into its azimuthal sectors therefore shows that its additional
columns cannot decrease the distance from q_+. The full-space distance
equals the m=0 distance calculated here. No multiplicity assumption in
an unused sector is needed for this assertion.

At a geometry in this spectral family, equal original FF4 is equivalent
to q_+ being in range R. In the forward direction, Rellich identifies
U_- and U_+ outside D_+; the actual axisymmetric restriction of U_- to
the shell is in its entire rank-two kernel, and its outer normal equals
q_+. Conversely, if e=a phi_1+b phi_2 has normal q_+, glue e in the
whole shell to the actual U_+ outside D_+. Values and normal derivatives
match across every point of Gamma_+, so the glued field solves Helmholtz
distributionally and hence smoothly across it. It is zero on the entire
Gamma_-, has incident p and an outgoing scattered part at infinity.
Exterior uniqueness makes it the actual U_-. This proves the equivalence
without altering any material or using a new physical illumination.

At epsilon=0 choose phi_e,phi_o in the one-dimensional parity sectors.
Suppose, for contradiction, q_+=a r_e+b r_o with a,b in C. Reflect the
actual U_+ in the horizontal plane and take its even part U_e. Its complete
outer Dirichlet trace is zero and its normal is a r_e. If a=0, zero
Cauchy data force U_e=0 in the connected outer exterior, contrary to
U_e=cos(kz)+O(|x|^-1). If a!=0, the imaginary part of exp(-i arg a)U_e
has zero Cauchy data and is identically zero in that exterior. Along
(R,0,0), R -> infinity, U_e ->1, so the constant phase line is the real
line. Thus U_e is real everywhere in its actual exterior.

Its scattered part s_e=U_e-cos(kz) is real and outgoing. A real outgoing
Helmholtz field is zero: the imaginary flux through an enclosing sphere
is zero, whereas the complete outgoing spherical expansion gives a
positive constant times the sum of squared far-field coefficients;
Rellich and connected-exterior continuation finish the argument.
Hence U_e=cos(kz). The outer torus has points with z=0, where this equals
one, contradicting its zero wall trace. This establishes

  q_+(0) not in range R_0.                                (21)

This is precisely where the original coefficient-one plane enters.
Reflection of the one known mathematical field is not an additional
measured illumination. We never conjugate an outgoing response and declare
the conjugate outgoing. The parity phase step reuses the mechanism of
C103 submission02 Lemma 4 in its proper role; the finite toroidal spectral
hypotheses needed here were proved in Sections 2-3, not imported from its
spherical reference class.

The map R_0 is injective. A combination with zero outer normal already
has zero outer Dirichlet data and therefore vanishes in the shell, forcing
both coefficients zero. Its finite-dimensional range is closed in
L2(Gamma_+;C). Consequently

  delta_* = inf_{(a,b) in C^2} ||q_+(0)-R_0(a,b)||_2 >0.    (22)

This is a proved positive physical source defect for the entire kernel,
not for one selected complex eigenfield. We have not evaluated its size.

We next justify persistence, including unbounded candidate coefficients.
Pull the moving surface L2 spaces unitarily to Gamma_+(0), by multiplying
the composed functions by the surface-Jacobian square root. Both real
basis columns r_j(epsilon) are continuous in every fixed smooth norm,
by the full Riesz projection and boundary elliptic estimates. The actual
q_+(epsilon) is continuous as well. One direct proof uses a fixed sphere
outside every nearby obstacle, its exact outgoing spherical DtN map,
and the compactly supported collar pullback. The coefficients are
J D Phi^-1 D Phi^-T and J, the same unit-plane load on the fixed sphere
is unchanged, and the full fixed outgoing inverse persists by a Neumann
series in form norm. Local boundary estimates upgrade H1 convergence to
the required normal-trace convergence. This is the accepted fixed-domain
argument in fact ccec61f8b1a236b2, proof Section 1 (readback lines 623-741),
applied to each actual single obstacle; it inverts no resonant shell.

Let G_epsilon=R_epsilon^*R_epsilon be the two-by-two Gram matrix, using
the full surface norm. G_0 is positive definite, so its inverse stays
bounded and continuous. The orthogonal projection onto the complete
complex column space is

  P_epsilon=R_epsilon G_epsilon^-1 R_epsilon^*.             (23)

Thus ||(I-P_epsilon)q_+(epsilon)|| is continuous and at least delta_*/2
for all sufficiently small |epsilon|. Formula (23) takes the infimum over
all a,b at once; no compact coefficient restriction is hidden. Equation
(20)'s exact equivalence proves that these asymmetric isospectral pairs
do not have matching original FF4. We also have a positive outer-trace
defect at the reference pair by the same equivalence; continuity of the
actual inner forward field gives a neighborhood with no physical zero
wall even off this isospectral family.

The auxiliary exact double walls therefore cannot be turned into original
ones by these sufficiently small finite-curvature deformations. Nothing
here excludes a large excursion, a different toroidal spectrum, or a
nonaxisymmetric pair.

## 5. The complete augmented linearization, including phase columns

Two formulations were actually attempted. Keeping them distinct prevents
the spectral IFT of Section 3 from being mistaken for the physical IFT.
All shape velocities below are real, axisymmetric complete-wall functions.
All outgoing solves are in the entire corresponding own exterior.

First let E_-^{out} denote the complete outgoing Dirichlet solution
operator for the inner obstacle. For a finite list of fixed entire
axisymmetric Helmholtz functions f_l, introduce expressly auxiliary real
controls c_l and define

  I_c=p+sum_{l=1}^N c_l f_l,
  U_-^c=I_c+E_-^{out}[-I_c|Gamma_-],
  T(D_-,D_+,c)=U_-^c|Gamma_+.                              (24)

Complex auxiliary controls can be represented by doubling the real
columns. In every physical endpoint c=0. The original k,d and the
coefficient of p are fixed. Equation T=0 is a complete complex function
equation on the whole outer wall, not a finite set of resonance equations.

At any selected geometry and c=0, put q_-=partial_nu_- U_-[p] on its
own wall and w_+=partial_nu_+ U_-[p] on the outer observation wall.
The exact material trace derivative is

  DT[h_-,h_+,dot c]
    = [E_-^{out}(-h_- q_-)]|Gamma_+
       +h_+ w_+ +sum_l dot c_l U_-[f_l]|Gamma_+.             (25)

To derive it, the Eulerian derivative solves homogeneous Helmholtz in
the unchanged inner fluid, is outgoing, and has whole-wall trace
-h_- q_- by differentiation of the zero Dirichlet condition. Observation
on the moving outer wall contributes h_+ partial_nu_+ U_-. This derivation
does not require T=0, and the forward construction preceding (23) supplies
the derivative. It is also the complete physical derivative appearing at
a matching pair in accepted ccec61f8b1a236b2, parts 1-2. There is no second
freely specified incoming field concealed in E_-^{out}.

The second formulation makes the spectral and phase debts visible.
At a physical scaled doublet, let B(D_-,D_+) be the full rank-two
compressed spectral matrix defined with the resolvent frame. Define

  S=(B_11-B_22,2B_12,tr(B)/2-k^2),
  C(D_-,D_+,c,alpha)=q_+[I_c]-sum_{j=1}^2 alpha_j r_j,
       alpha=(alpha_1,alpha_2) in C^2.                    (26)

Away from S=0, r_j means the normal trace of the same spectral-frame
vector; it is defined but need not be an eigenfield. At S=0, (26) uses
the full eigenspace. The complete zero system S=0,C=0,c=0 is exactly
the sought original matching condition within this local spectral chart.
The coefficients alpha give four real columns, not two fixed parity
phases. No source identity or radiation condition is replaced by S=0.

Let n_Omega denote the shell outward normal and H_+=div_Gamma nu_+ its
outer mean-curvature convention. At a double point, normalized now in
the physical volume, the three spectral differential rows are

  DS[h]=(M_11-M_22,2M_12,tr(M)/2),
  M_ij= integral_Gamma_- h_- q_i q_j dS
         -integral_Gamma_+ h_+ r_i r_j dS,                 (27)

with q_i=partial_nu_- phi_i. The full complex Cauchy row is

  DC[h,dot c,dot alpha]
   = -Lambda_+^{out}(h_+ q_+) -H_+ h_+ q_+
     +sum_l dot c_l [partial_nu f_l-Lambda_+^{out}(f_l|Gamma_+)]
     -sum_j alpha_j Dr_j[h] -sum_j dot alpha_j r_j.         (28)

All four real alpha columns and the coupling to their varying basis
are displayed. Dr_j is the material derivative of the *whole* eigenfield
normal trace. In the contour construction

  Pdot=(1/(2 pi i)) integral_contour
         (z-H)^-1 Hdot (z-H)^-1 dz,                       (29)

in fixed unitary coordinates, followed by differentiation of the Gram
normalization and of the complete normal trace. Formula (29) retains
the entire complementary resolvent, both walls and all meridional tails.

One equivalent physical description at a double point is that the
Eulerian derivative phi_j' satisfies

  (Delta+k^2)phi_j'=-sum_i M_ij phi_i in the shell,
  phi_j'=-h_- q_j on Gamma_-,  phi_j'=-h_+ r_j on Gamma_+,
  Dr_j[h]=partial_nu_+ phi_j'-H_+ h_+ r_j.                 (30)

The gauge is fixed by the resolvent frame and its differentiated
orthonormality; it is not a fictitious inverse at the shell eigenvalue.
Green compatibility for (30) is exactly (27). On directions preserving
the three spectral rows the right-hand side is zero. The same material
normal calculation for the actual outer solution gives the first two
terms in (28), since its tangential gradient is zero on its own wall.

An overall physical dilation has M=-2 k^2 I, and hence gives a nonzero
third row with zero traceless rows. Together with the two controls in
(14), it supplies an invertible three-by-three spectral Jacobian after
the first two rows are eliminated. This pays all three **spectral** rows.
It pays none of the residual function C. At the reference geometry the
least-squares choice of alpha leaves norm delta_*>0 by (22)-(23); every
nearby asymmetric spectral solution leaves at least delta_*/2 when c=0.
For a fixed finite set of source columns, a further small-control bound
is immediate from their actual bounded response norms, but it cannot
produce a zero-control endpoint. No source-zero degree has been proved.

## 6. A checked high-frequency obstruction to the proposed ordinary inverse

There is a second, independent reason not to declare a complete physical
inverse after solving the three spectral rows. Consider (25) on equal-
order L2 complete-meridian wall spaces, with the natural positive surface
weights; complex targets are regarded as real Hilbert spaces. Its inner
term K h_-=[E_-^{out}(-h_-q_-)]|Gamma_+ has a C-infinity separated-wall
kernel, by the full 3D Green representation and boundary elliptic
regularity. Thus K and its adjoint are compact, indeed smoothing. This
is the mechanism already explicit at a matching pair in accepted
ccec61f8b1a236b2 part 1; the same representation applies to this nonmatching
seed. Finite parameter or auxiliary-field columns are finite rank.

If w_+ is nonzero on some open meridian arc I, shrink I so |w_+|>=a>0
there. The bounded real quotient

  Qv=Im(conjugate(w_+)v)|I                                (31)

annihilates every outer real wall term h_+ w_+. It is onto L2(I;R),
as v=i w_+ f/|w_+|^2 supported in I supplies any real f. Consequently
Q DT is compact from the entire input Hilbert space to L2(I;R), even
after any finite number of control columns is included. A compact
operator cannot be onto an infinite-dimensional Banach space: openness
would put a target ball in the image of a bounded input ball, contradicting
relative compactness. Therefore DT is not onto this full L2 target and
has no bounded right inverse. If w_+ is identically zero, DT itself is
compact and the same conclusion follows. No global division at a zero
of w_+ is used.

The high-frequency failure can also be checked directly on the adjoint.
Choose an orthonormal real sequence f_n supported in I, and normalize
lambda_n=i w_+ f_n in the complex target L2. It stays weakly null and
has norm one, since |w_+| is bounded above and below on I. The adjoint
outer-wall component is Re(w_+ conjugate(lambda_n))=0. Compactness
makes K^*lambda_n tend to zero, and every finite column pairs to zero
in the limit. Thus no positive inf-sup bound survives high frequencies.
This argument does not claim that the range closure has infinite
codimension: a compact range can be dense but nonclosed.

For equal finite-order Sobolev spaces, the same transverse quotient and
separated-wall smoothing give the corresponding obstruction, provided
the multipliers are measured in the indicated smooth fixed geometry.
This is not an impossibility result for an analytic scale with explicitly
paid loss of complex width, nor for a different nonlinear construction.
R019 used specialized complete analytic estimates and a source joint
degree; the finite spectral Jacobian above supplies neither. At the
present seed the stronger issue is already the positive actual source
defect in (22), so even a hypothetical analytic inverse cannot justify
a local original-plane root without moving beyond that neighborhood.

## 7. Direct-attempt record and hostile tests

Plan C_N_FINITE_CURVATURE_TOROIDAL_SEED_20261022 was screened as follows.

1. A finite-curvature m=0 seed: solved at author level by (4)-(12), with
   major/minor ratio two and exact polar-tail and multiplicity bounds.
2. Noncircular, nonsymmetric legal tori while preserving the full double
   eigenvalue: solved at author level by (13)-(19). The finite controls
   and analytic projection construction are complete; no old physical
   q0 or unspecified incoming datum is assumed.
3. Spectral-to-original-source completion: failed for this chosen local
   family. The entire two-complex-column space misses the actual source
   by (22)-(23). Both C103's phase mechanism and the original actual
   outgoing response are retained.
4. Complete augmented inversion/zero-control degree: not obtained.
   Equations (25)-(30) are the actual derivative. The two spectral
   controls do not invert its complex functional row; (31) and the
   adjoint sequence explicitly reject the ordinary finite-codimension
   inverse shortcut.

The first direct source attempt was to identify the parity doublet with
the real and imaginary plane phases. The actual even scattered component
proves that implication false at this seed. The second was to break
reflection while preserving the doublet and use its four real phase
columns. The full Gram projection proves this still cannot work in a
sufficiently small neighborhood, despite the genuine asymmetry. These
are tests of these concrete implications, not counterexamples to CB
uniqueness. The high-frequency sequence additionally falsifies a bounded
L2 right-inverse premise after arbitrary finite control augmentation.

Useful retained partial construction: there are finite, analytic,
noncircular nested solid tori with an exact two-dimensional axisymmetric
shell kernel at the prescribed k and with two complete complex zero
walls for a local field, yet with a positive gap from the actual original
plane's full normal source. This is an actual seed and a physical
nonmatching diagnosis, rather than a restatement of the residual equation.
It remains author mathematics pending independent checking.

## 8. Exact scope and continuation recommendation

The failure is proved for a neighborhood of the specified rank-two
meridional crossing, including its asymmetric double-eigenvalue branch.
It does not settle all finite-curvature tori, large asymmetric deformations,
shells with other complete multiplicities, nonaxisymmetric obstacles,
or the original CB theorem. No equality of complete FF4 was obtained.

The history credits are important. C081 C4's local azimuthal winding
model and one-obstacle numerical normal-trace tests are different and
remain incomplete at their stated scopes. The general Hadamard/Riesz
repair mechanism was already known there from phase064; it is not a new
method claimed here. The present concrete work is the finite R=4
meridional crossing with written all-tail inequalities and its complete
original-source test. C103 owns the parity-phase mechanism; C020 owns the
warning and exact distinction between spectral/source spaces and actual
plane realization. C087 owns the resonance-preserving energy identities,
whose correction cannot be discarded. R019's accepted disconnected
original-plane construction remains untouched: its actual incident at
the central shell includes all common-material returns and is not the
single-torus p used in (21).

Do not continue by shrinking epsilon, adding a few source columns,
increasing a mode cutoff, or calling the two-by-two spectral inverse the
whole inverse. A materially new next toroidal probe would need an
independent finite asymmetric physical source mechanism outside this
positive-gap neighborhood, with an actual complete tail estimate. No
specific such mechanism is established in this round. The broader
toroidal route remains uncertain; this local spectral continuation is
not worth repeating as a counterexample route.
