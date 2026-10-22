# Whole independent proof for both submitted components

The following is the complete independent reconstruction, preserved verbatim.
It proves the complete carrying theorem and the entire finite-multiplet
source theorem together. All new physical proof obligations are internal.
The predecessor list is empty; neither unverified source finding is used
as an accepted premise. The common conventions and internal reference
concordance in the statement make its imported source wording unambiguous.

Historical status, file-location, and authorization sentences in the
preserved reconstruction describe its earlier no-gate round. The present
submission is the sole authorized whole gate. Such sentences neither
restrict the mathematical theorem nor supply any evidence of correctness.

The only non-elementary named external inputs are the exact Bessel
noncoincidence statement and the primary DLMF identities stated with
their applicability and source identifiers in independent §§2 and 7.
No outgoing aperture theorem is borrowed. All physical transfer, full
complement and analytic wall arguments are reproduced internally.

# Complete independent reconstruction begins

# Independent reconstruction of the complete repaired finite-source theorem

Status: INDEPENDENT_PROOF_ATTEMPT_UNVERIFIED. Author: stage11a.
This is an independent reconstruction, not a verifier decision. No
fact_submit is authorized or made. No accepted predecessor is invoked.

The precise main statement is the byte-preserved S.md in this directory
(SHA256 b8de9286264cec4337024b99aa0e3e309dc81956e7cfba2cbc30edbb977b51a4).
CARRYING_STATEMENT.md preserves the complete corrected three-column,
six-port N27 statement. This proof covers both, including the latter's
original-load identities and even correction. It does not assume either
author proof is true. The source packet and prior rejection are preserved
under source/. References to numbered formulas such as F2 refer to the
frozen main statement, not to a previously accepted fact.

The frozen statements retain their original internal P-section references.
Those references resolve to source/P.md (its corrected main block) and
source/N27_P_CORRECTED.md. They are provenance labels, not imported proof
steps. This independent proof instead has the following coverage:
sections 2--5 cover main A--C and exact D1; section 6 proves relative
transfer for both actual geometries; sections 7--10 prove main D2--F;
section 11 proves the additional carrying assertions; section 12 gives G.

## 1. Fixed data, norms, and the two geometries being proved

Fix k>0, the original direction d, and a coefficient-one plane
p_e(x)=exp(ik e·x). Choose a fixed finite l, n=2l+1, and an
area-orthonormal real basis Y_j of V_l. The area of S² is 4pi.
R=z_l/k, L=(z_l+1)/k, where z_l is the first positive zero of j_l.
The main case has exactly n physical mouths at its Fekete points.
In the carrying case l=1, there are exactly six physical mouths
xi_(i,sigma)=sigma e_i, three orthonormal cavity functions
phi_j=c j_1(kr)omega_j, and affine symmetric control B.
These are two specified geometries, not a claim that arbitrary extra
physical ports are obtained by the rectangular algebra in S E.

Vectors have Euclidean norm. Symmetric geometric matrices use Frobenius
norm. The main control space E_l has its L² norm. Every inverse from a
coefficient vector to a coefficient vector uses operator norm. In
dimension n, operator-to-Frobenius conversion costs at most sqrt(n).
A column map is a linear map from Euclidean C^n to its stated full
function space; if its individual column errors are at most e, its
operator error is at most sqrt(n)e. In the carrying case n=3 throughout,
regardless of the six mouths.

For common parts of the proof denote the number of actual mouths by N_p
(N_p=n or N_p=6), and set
a_p=h exp(h beta_p), delta=h²/100, t_h=h³ exp(-mu/h).
All beta parameters lie in a fixed compact real box. Every constant
below is for fixed k,l,N_p, mouth separation, cutoffs and beta box,
unless a displayed formula explicitly supplies a degree bound.

## 2. Complete product map and spectral costs

For M in Sym_n, the Frobenius adjoint of T_l is
T_l^*M=sum_(i,j)M_ij Y_iY_j; both off-diagonal terms occur. Harmonic
decomposition of degree-2l homogeneous polynomials shows that all these
products lie in E_l=V_0+V_2+...+V_(2l).
The addition identity gives the integral kernel
n²P_l(omega·xi)²/(16pi²) for T_l^*T_l. A zonal kernel K acts on V_a
by 2pi int_(-1)^1 K(t)P_a(t)dt, as follows by rotating the evaluation
point to the pole and integrating the azimuthal basis.

The imported exact special-function identity is
(1/2)int_(-1)^1 P_l(t)²P_(2s)(t)dt
=[(l+s)!/(s!²(l-s)!)]² (2s)!²(2l-2s)!/(2l+2s+1)!,
for 0<=s<=l, with zero coefficients in the other degrees.
It is the specialization of DLMF 34.3.5 and 34.3.21 to
j_1=j_2=l, j_3=2s, J=2(l+s), with the triangle/parity conditions
satisfied and every displayed factorial nonnegative.
Sources: https://dlmf.nist.gov/34.3.E5 and
https://dlmf.nist.gov/34.3.E21. No magnetic-index nonvanishing assumption
is involved. These formulas are also determined by the Legendre
three-term recurrence and orthogonality.

It follows that the squared singular values are exactly A1.
All are positive. Since sum_(s=0)^l(4s+1)=(l+1)(2l+1)=dim Sym_n,
T_l maps E_l onto Sym_n. On the full L² space its kernel is E_l^perp.

Here is the quantitative estimate, including the endpoints. Let
C_m=binom(2m,m), C_0=1. For m>=1,
4^m/(2sqrt(m))<=C_m<=4^m/sqrt(3m+1).
Induction uses C_m/C_(m-1)=4-2/m; the lower induction inequality is
m(1-1/(2m))²>=m-1, and the upper one is
(4m²-4m+1)(3m+1)<=4m²(3m-2).
Writing a_(l,s)=C_s² C_(l-s)/[(2(l+s)+1)C_(l+s)], for 0<s<l gives
a_(l,s)>=1/[16s sqrt(l²-s²)]>=1/(8l²).
At s=0 it is 1/(2l+1); at s=l the same binomial bounds give
a_(l,l)>=sqrt(6l+1)/[4l(4l+1)]>=1/(8l²).
Therefore n²a_(l,s)/(4pi)>=1/(8pi). This proves the L² inverse
bound in A2. For an r-fold rotation derivative of a harmonic basis,
the sum of squared evaluations is bounded by
C_r(1+a)^(2r)(2a+1); summing degrees through 2l and applying
Cauchy--Schwarz gives the C^r bound in A2. Rotation fields span the
tangent bundle, so this controls a fixed C^r norm.

For spectral isolation the only imported Bessel noncoincidence result is:
if alpha>=0 is rational and m>=1 is an integer, J_alpha and
J_(alpha+m) have no common positive zero.
Source: G. Negro and D. Oliveira e Silva, Intermittent symmetry breaking
and stability of the sharp Agmon--Hörmander estimate on the sphere,
arXiv:2107.14273v2 (2022), Appendix A, Lemma 8;
https://arxiv.org/html/2107.14273v2#A1.
The appendix defines J by its usual power series and identifies this as
Bourget's theorem, referring to Watson §15.28; it does not prove that
classical theorem. I use this exact external result, not an alleged
new proof in that appendix. Its applicability is immediate after
j_a(z)=sqrt(pi/(2z))J_(a+1/2)(z): distinct integer degrees differ by
a positive integer and the smaller half-integer order is rational and
nonnegative. At a fixed order, a positive zero is simple by uniqueness
for the radial second-order ODE.

Separation into the complete harmonic basis and regular radial
solutions therefore shows that the whole k² kernel of B_R is exactly
the stated n-dimensional space. Compact Dirichlet embedding makes the
remaining eigenvalues discrete and divergent. Consequently Delta_l>0
and J_l<infinity in B1, without deleting any radial or angular mode.
Using the H¹ inner product int(|grad u|²+|u|²), the complementary form
inverse has diagonal ratios (1+lambda)/|lambda-k²|, precisely J_l.

On (0,1), the radial first eigenvalue is that of
-v''+l(l+1)r^(-2)v and equals z_l². Its positive derivative energy
gives z_l²>l(l+1). The sine test supported in (1/2,1) gives
z_l²<=4pi²+4l(l+1).
Testing the degree-(l+1) operator on the degree-l ground state gives
0<z_(l+1,1)²-z_l²<=2z_l²/l when l>=1.
Rescaling to R=z_l/k proves Delta_l<=2k²/l and the lower bound on
J_l in B2. This argument proves no uniform complementary gap.

The radial Wronskian, differentiated with respect to k and integrated
from 0 to R, gives
int_0^R r²j_l(kr)²dr=R³j_(l+1)(z_l)²/2,
j_l'(z_l)=-j_(l+1)(z_l), hence q_l²=2k²/R³.
For cavity functions u,v and velocity V, differentiation of the
pulled-back form is the integral of the divergence of
V(grad u·grad v-k²uv)-(V·grad u)grad v-(V·grad v)grad u.
Its wall flux, where u=v=0, is
-(V·nu)partial_nu u partial_nu v.
For V·nu=Rf this gives -2k²T_l f and inverse norm
a0=sqrt(2pi)/k² from Frobenius to L².

The l=0 case has z_0=pi, one mode, product singular value
1/sqrt(4pi), and the same normalization and complement argument.
Only the 1/l and distinct-point inequalities are omitted.
For the carrying l=1 case there is also an independent elementary
check: the first zero R0 of sin z-z cos z is in (pi,3pi/2);
at that zero j_0,j_2,j_3,j_4 are nonzero by recurrence, and R0²<30
excludes all degrees at least five by radial energy. No extra cavity
mode is concealed by using three moments.

## 3. Port selection and all CB topology

The evaluation vectors Y(xi) span R^n: an annihilating vector would
give an identically zero harmonic with nonzero coefficients. Thus the
determinant maximum in B3 is positive and attained. Replacing row p
by any new evaluation shows that its cardinal harmonic L_p has
supremum at most one, hence L² norm at most sqrt(4pi).
Its coefficient vector is column p of E^(-1). Therefore
||E^(-1)||_op<=||E^(-1)||_F<=sqrt(4pi n).
The addition formula differentiated in a unit tangent direction gives
|D_v L_p|<=sqrt(n l(l+1)).
Since L_p(xi_p)-L_p(xi_q)=1, integration along a shortest geodesic
gives the B3 separation. All constants in subsequent local charts
may depend on that positive separation. The six carrying mouths
already have fixed positive separation.

Use exactly the mollified minimum in the statements. Concavity and
zero mean imply m_delta<=min, while |m_delta-min|<=delta.
Its derivative is a convex combination of the active coordinate
directions; a coordinate separated from the minimum by more than
2delta is inactive. On the shell, the signed cutoff ensures a
channel constraint can be active only near its own positive axis.
In its transition band the transverse squared distance is bounded
below independently of h, making its 1/a_p contribution positive
and large. Distinct axis caps are disjoint for small h.
The inner and outer sphere constraints cannot be active together.
At a sphere-cylinder edge, the sphere normal has an axial component
bounded below and the cylinder normal is transverse. Neither their
convex combinations nor either single active normal vanishes,
including the O(delta) rounding neighborhood. Thus the zero level is
a compact regular smooth hypersurface with a definite material side.

Before rounding, the shell is the product of [0,1] with a sphere
minus N_p disks: disjoint angular changes trivialize the varying cap
radii arcsin(a_p/r). The material is connected. Its boundary is the
double of this punctured sphere and has Euler characteristic
2(2-N_p), hence genus N_p-1 and is connected.
In an edge chart use the two active constraint values as coordinates.
Both min and m_delta increase at unit speed on lines parallel to
(1,1). Their zero graphs meet each such line exactly once and differ
by at most delta. Mapping these intersections with a cutoff to the
identity outside the chart gives the corner-rounding homeomorphism.
The charts are disjoint. The fluid consists of the central cavity,
the positive-width tubes, and the exterior, all connected through
the tubes; this rounding adds only the attached corner collars.
It creates no isolated material or fluid piece.

The main ambient map is x+V_f(x) with the prescribed cutoff, and its
W^(r,infinity) extension norm on finite-dimensional E_l is finite.
The stated coarse K_(l,1) follows from A2 and the radial cutoff
derivatives. For ||DV_f||_infinity<1/2, solving
x=y-V_f(x) by contraction proves global bijectivity; its derivative
is invertible and its smooth inverse follows. The carrying affine
map x+chi(k|x|)Bx has the same property for small Frobenius B.
Both maps move the complete junctions, not just isolated cavity
patches, and both are identity near S_L. All containment, topology,
one-sidedness and own-exterior connectedness survive.
In the carrying case the displayed radial outer wall has
|Q|<=1 and minimum radius at least L+7pi/(16k); it is a legal
embedded sphere with connected interior and exterior. This last
geometric statement says nothing about its trace being zero.

## 4. Full outgoing framework and uniform moment complement

Fix T>L sufficiently large for the collars used in the argument.
On S_T the full outgoing DtN has multipliers
lambda_a=k h_a^(1)'(kT)/h_a^(1)(kT).
The j,y Wronskian gives nonzero denominators and
Im lambda_a=1/[kT²|h_a^(1)(kT)|²]>0.
The finite Hankel formula, or its factorization proved in section 9
below, gives lambda_a=-(a+1)/T+O((a+1)^(-1)).
Consequently Lambda_k-Lambda_0 is compact H^(1/2)->H^(-1/2),
where Lambda_0 has multipliers -(a+1)/T.

The reference form
Q(u)=int|grad u|²-<Lambda_0 Tr u,Tr u>
controls H¹(B_T): failure would give, by compact L² convergence,
a nonzero constant limit with zero outer trace. The mass term and
DtN difference are compact. Restrictions to closed zero-extension
subspaces are therefore Fredholm of index zero.
A homogeneous zero-wall outgoing solution in a connected fluid
has zero imaginary flux, so each positive outgoing spherical term
is zero; the entire exterior solution is zero by analyticity.
One can obtain the latter locally by making exp(kt)u(x) harmonic
in one higher dimension. This proves uniqueness and, by Fredholm,
existence at fixed geometry. No outgoing angular tail is removed.

The unperturbed limiting space is
V_0=H¹_0(B_R) direct-sum H¹_(S_L=0)(B_T minus closure(B_L)),
with zero extensions. It lies in every V_h.
Every H¹-bounded sequence in V_h, h->0, has a weak limit in V_0,
because compact shell subsets away from the finitely many axes
eventually lie in material. The axes have zero volume; global H¹
membership supplies the zero traces on both limiting spheres.
Moments pass to the limit. On W_0 the cavity part has the full
complementary inverse of section 2 and the exterior part has the
filled-ball outgoing inverse. A null vector in the cavity moment
complement is orthogonal to every test; the excluded tests phi_j
give zero by their eigenfunction equation, so no restricted
null vector remains.

If the W_h inverses were unbounded along h->0, choose unit H¹
approximate null vectors with dual residual tending to zero.
Test against every fixed member of W_0 to identify the weak limit
as zero. Compact mass and outgoing perturbations then vanish;
testing the residual against the conjugate vector contradicts
the positive reference form. The argument works along arbitrary
beta sequences in the compact box. It supplies a fixed-l inverse
bound M_l and a positive threshold, without a quantified degree
dependence. Real control in a fixed sufficiently small ball, and
its complexification, preserve this inverse by a norm-small
Neumann series for the pulled-back coefficients. All complementary
cavity, tube and radiation modes remain in this inverse.

## 5. Actual Schur map, exact real root, and original forcing

Let phi_j be extended by zero and solve w_j-phi_j in W_h using the
full bilinear form. Each opening on S_R has area O(h²/k²).
The fixed-sphere trace H¹->H^(1/2)->L⁴ and Holder give
|B_0(phi_c,t)|<=A_l h^(3/2)||c||_2||t||_(H¹),
where one may take
A_l=C_trace(R,T)|q_l|sqrt(n/(4pi))(C n/k²)^(3/4).
Here C_trace is the fixed H¹-to-L⁴ sphere trace norm and C is an
opening-area bound uniform on the fixed beta box. The carrying case
uses its six caps and three fixed normal derivatives in the same
Holder estimate.
Thus ||w-phi||_(C^n->H¹)<=M_l A_l h^(3/2).
The Schur matrix is the residual paired with this correction,
so its operator norm is at most M_l A_l²h³ and its Frobenius
norm at most sqrt(n)M_l A_l²h³.

Because every derivative of a lift has zero moments and is
orthogonal to the lifts for the bilinear form,
DZ[f']_ij=DB_f[f'](w_i,w_j).
The coefficient derivatives and the full inverse are bounded.
Replacing both lifts by their cavity functions costs
O_l(h^(3/2)) in operator norm, and an additional sqrt(n) for
Frobenius norm. Section 2 identifies the remaining derivative
as -2k²T_l. Differentiating again gives the claimed Hessian
bound in the bilinear L²-times-L²-to-Frobenius norm.
No coefficient-matrix inverse norm is used in this geometric
derivative calculation.

Write F_h(f)=Re Z(h,f) and L_h=DF_h(0).
First make ||L_h+2k²T_l||<1/(4a0). Then
||L_h^(-1)||_(F->L²)<=4a0/3.
The equation
f=L_h^(-1)[M-F_h(0)-R_h(f)]
is a contraction on a fixed multiple of the radius-h³ ball
when ||M||_F<=C0 h³: R_h has size C_l||f||² and derivative
size C_l||f||. Reducing h makes the variation of the derivative
over this ball smaller than 1/(4a0). The total deviation from
-2k²T_l is then below 1/(2a0), yielding inverse bound 2a0
along the solution path for every target segment. This proves
the exact root and the precise Lipschitz constant in C2.
In particular t_h²A is admissible for any fixed finite A since
t_h²||A||_F=o(h³). A bound on ||A||_op pays sqrt(n) first.

For affine carrying control H, the velocity is Hx on the inner
sphere. Its fourth spherical moment gives
L(H)=-(2k²/5)(2H+tr(H)I).
The trace and traceless subspaces are Frobenius-orthogonal, with
multipliers -2k² and -4k²/5. Therefore its inverse norm is
5/(4k²). The same contraction gives all stated carrying roots
B_h(M), their Lipschitz dependence, and uniform second derivatives.
This is a six-dimensional geometric map, not a three-by-three
coefficient inverse.

For every t in V_h, subtract sum_j ell_j(t)phi_j to obtain a
member of W_h. Bilinear symmetry gives
B_f(w_i,t)=sum_j Z_ij ell_j(t).
In physical coordinates this is precisely
-(Delta+k²)w_i^phys=sum_j Z_ij rho_j,
rho_j=(phi_j/J_f) composed with T_f^(-1).
The Jacobian is essential. The lifts are actual volume-forced
outgoing functions, not homogeneous total fields.

The complementary field v solves the exact original load on W_h.
The filled-ball coefficient-one field V_e, zero-extended inside
B_L, lies in W_0. Its equation has only the exterior-cap residual
-int_(S_L)partial_nu V_e t. This is O_l(h^(3/2)) in the full dual
norm by the same L⁴ estimate, uniformly in e.
Thus ||v-V_e||_(H¹)<=C_l h^(3/2).
For any exterior collar the difference is homogeneous and outgoing,
so fixed-domain interior estimates and the full outgoing sphere
map give all asserted Sobolev and C^m far-field estimates.

The total field decomposes as w alpha+v and satisfies Z alpha=b_h.
The Wronskian with p_e on S_T, outside all volume forcing, is
L_e(w_j)=4pi f_(h,j)(-e). This fixes the full physical load and
the FF4 normalization. Testing the lift equations against
conjugate lifts and polarizing flux gives
(Z-Z*)/(2i)=-k F_h^*F_h.
Since Z^T=Z, its Hermitian imaginary part has real symmetric
entries. Thus the full Gram is real symmetric and
Z=Re Z-ikG_h. Every cross term is retained.
If Z alpha=0, the combination w alpha is homogeneous in the
entire own fluid, hence zero by outgoing uniqueness; its moments
then give alpha=0. This proves actual finite-h invertibility.


## 6. Relative aperture transfer, reconstructed on the actual domains

Work in z=kx, so the tube equation has mass one. For either of the
two specified geometries choose a fixed M>4 and cut each cylinder at
distance Mh from its inner and outer pole. For small h the two cuts
and fixed scaled neighborhoods lie in the exact cylindrical region.
The common between-cut length is ell=1-2Mh. The reference cross
sections are disks of radius a_p. The ambient perturbation is identity
in the entire receiving region, including every outer stub and lip.

### 6.1 Receiving coercivity is a statement about solutions

Let X_h^out be the part between the outer cut disks and S_T, with all
outer junctions, exterior port interactions and the full outgoing DtN.
For any admissible cut traces let u be the homogeneous outgoing
zero-side-wall solution there. We claim
Re a_out(u,u)>=c||u||_(H¹(X_h^out))² uniformly for small h.

Here is why no arbitrary-exterior coercivity is being smuggled in.
Reflect u across each cut into a length-h cylindrical strip and taper
it to zero over a further strip. On every disk transverse Poincare
bounds the squared cutoff-gradient contribution h^(-2)int|u|² by
C int|grad u|². The disjoint strips and zero material extension give
an H¹ extension to one fixed ball, with norm at most C_M||u||_(H¹).
The same construction bounds its gradient by the original gradient.
Thus gradient plus the outer-sphere trace controls its H¹ norm
uniformly, using the fixed-ball Poincare/trace argument.

If the asserted solution estimate failed, normalize a sequence to
unit H¹ norm. Extract a weak limit of these extensions. Its support
is outside the limiting filled ball and its inner trace is zero.
For fixed tests away from the finitely many limiting mouth points
the homogeneous equations and exact outgoing condition pass to
the limit. Such tests are dense in the full zero-wall energy space:
a cutoff removing radius-r balls about those points has
int|grad cutoff|²=O(r); apply it first to smooth bounded tests
and then use energy approximation. The limit is therefore a
homogeneous outgoing filled-ball solution, so it is zero.
Ambient compactness makes the mass term vanish; compactness of
Lambda_k-Lambda_0 makes that term vanish as well. But the gradient
plus negative Laplace-DtN form remains bounded below on the unit
sequence. This contradiction proves the claim. It works uniformly
along every beta sequence in the compact box. No port-decoupling
assumption was used.

### 6.2 A true exponential estimate in a complex control ball

Use the complexified control space with its L² norm in the main
case and Frobenius norm in the affine case. Pullback coefficients
J and A are holomorphic functions of these finitely many parameters;
the moment complement remains the same fixed space. Its inverse
is holomorphic by a norm-convergent Neumann series. For parameters
of norm at most c_l h² the coefficients are I+O_l(h²), and
||w_j-phi_j||_(H¹)<=C_l(h^(3/2)+h²)<=C_l h^(3/2).

At an inlet cut phi_j=0. Rescale a neighboring cylindrical strip
by h and the function by h^(-1). The scaled energy is bounded.
The zero side trace and transverse Poincare bound its L² norm.
On a smaller fixed strip, difference-quotient elliptic estimates
for the uniformly smooth coefficients, and Dirichlet estimates
on the fixed smooth circular side wall, give bounded H² norm.
Consequently the physical inlet flux pairing has modulus at most
C_{l,M} h³. This is a bound for the full trace and conormal;
no first-mode restriction is made.

Set b_h=mu/h-C_* with C_* larger than
mu max_(p,beta)beta_p plus a fixed positive margin. Put the weight
exp(b_h s) on each between-cut tube, s=0 at its inlet, and the
constant exp(b_h ell) on the receiver. The weights match at every
outlet. Test the homogeneous equation on tubes and receiver by
weight² times the conjugate field. Fluxes at all internal cuts
cancel. Writing v=weight w, the identity-coefficient real tube
energy is int(|grad v|²-(1+b_h²)|v|²).
The complex metric changes its real part by at most
C_l h² int(|grad v|²+(1+b_h²)|v|²).
Transverse Poincare therefore leaves
(1-C_lh²)mu²/a_p²-(1+C_lh²)(1+b_h²)>=c_l/h>0.
Indeed mu/a_p=mu/h-mu beta_p+O(h); the metric loss is only O_l(1),
whereas choosing C_* gives a strictly positive 1/h term.
One can retain a nonnegative axial gradient term and absorb the
remaining perturbation in this transverse margin.

The receiver is unperturbed and contributes at least
c exp(2b_h ell)||w||_(H¹(receiver))² by 6.1. The only boundary input
is the inlet flux of size C h³. Hence, throughout this complex ball,
||w_j||_(H¹(receiver))<=C_{l,M}h^(3/2)exp(-mu/h).
The finite factor exp(C_*+2Mmu+O(h)) is absorbed in C_{l,M};
there is no remaining exp(epsilon/h) loss.

Apply the receiver extension and the fixed S_L trace estimate.
The aperture area is O_l(h²/k²), so Holder with the L⁴ trace gives
||Tr_(S_L)w_j||_1<=C_l h³exp(-mu/h)=C_l t_h.
The exterior Poisson map is bounded from these L¹ traces into
every separated complete H^m collar and C^m far-field space:
its complete spherical series has geometric decay on collars
and factorial decay in the far field. Thus all those column
norms are at most C_l t_h on the same complex control ball.
The exponential bound is obtained before taking either cell limit.

### 6.3 The full entrance and exit cells

Let X=H^(1/2)_(00)(D), the trace space for zero extension of disk
data to the plane. Write D0=sqrt(-Delta_D) using the complete
Dirichlet disk eigenbasis and Lambda for the positive half-space
Dirichlet energy form. Their sum is coercive on X.
Both 1 and psi_1 are continuous functionals there, so
f_in=(D0+Lambda)^(-1)1 and
f_out=(D0+Lambda)^(-1)(2mu psi_1) exist uniquely and are real.

In the entrance cell (half-space s<0 joined to a disk tube s>0),
a field with behavior -s on the half-space side has disk derivative
-1+Lambda f, while its decaying tube extension has derivative -D0 f.
Matching gives the f_in equation. Equivalently the finite-energy
correction has positive disk source 1. Testing its negative part
in the joined-domain energy makes it nonnegative; the nonzero
source and interior maximum principle give positivity in the
connected cell. In particular A_in=<f_in,psi_1>>0.

In the exit cell (tube s<0 joined to half-space s>0), prescribe
the growing incident tube mode exp(-mu s)psi_1. The derivative
from the tube at its mouth is D0 f-2mu psi_1, and the half-space
derivative is -Lambda f. This gives f_out. Self-adjointness yields
M_out=<1,f_out>=2mu A_in, and eta=A_in M_out=2mu A_in².
Thus the complete transverse and planar operators determine
one fixed nonzero coefficient. No scalar truncation defines it.

At an inner mouth xi_p write Q_jp=partial_nu phi_j(Rxi_p).
It is q_lY_j(xi_p) in the main case and q sigma delta_ij
in the six-port case. At zero geometric control, blow up that
pole by a_p in dimensionless coordinates and divide the field
by h. The ambient zero extension of w_j-phi_j has energy O(h³);
a fixed extension across S_T and cutoff preserves that estimate.
The scaled correction is therefore bounded in D^(1,2)(R³)
and L^6(R³).

On every fixed scaled compact set, the spherical graph differs
from the tangent plane by O(h) in C¹ and the rounding width is
O(h). Compact subsets of the limiting material are eventually
material. Weak limits of the zero extensions have zero trace on
the limiting Lipschitz entrance wall. Compactly supported smooth
tests in the limiting open cell are admissible on the actual
domains for small h; their closure in the zero-wall energy space
gives the weak cell equation. Its mass coefficient is O(h²).
The actual volume source also disappears: Z=O(h³), the cavity
functions have first-order zeros at the pole, and the rescaled
equation multiplies its physical right side by h.

The scaled cavity part tends locally to
(Q_jp/k) min(s,0). Hence the limiting total field is the harmonic
entrance solution with this slope and a finite-energy correction.
Uniqueness follows by subtracting two limits and testing the
resulting zero-wall finite-energy harmonic difference against
large cutoffs of itself; the D^(1,2) and L^6 bounds control the
cutoff errors. The limit is
-(Q_jp/k) Phi_in.
On each fixed positive cylindrical slice, fixed-strip elliptic
estimates make the trace convergence strong in L² and bounded
in the complete energy trace norm. In particular its first
decaying-mode amplitude, measured from the inner pole and divided
by h, tends to -(Q_jp/k)A_in. If Q_jp=0 the limit is zero;
nothing is divided by this possibly vanishing number.

### 6.4 All-mode transport and normalization at the actual outer mouth

At zero control the exact cylindrical equation separates in the
complete disk basis. With s measured from the inner pole,
u_n(s)=A_(n,h)exp(-kappa_n s)
       +C_(n,h)exp(kappa_n(s-1)),
kappa_n=sqrt(lambda_n/a_p²-1).
The two end traces determine these coefficients through the
two-end DtN with diagonal kappa_n coth(kappa_n ell) and
off-diagonal -kappa_n csch(kappa_n ell).

For precision about the infinite tail, identify the energy trace
space with sequences weighted by kappa_n. The operator from one
end trace to the opposite conormal has diagonal
kappa_n csch(kappa_n ell); between the energy space and its dual
the weights cancel the kappa_n factor. Away from the first disk
eigenspace the normalized bound is at most a polynomial in 1/h
times exp[-(sqrt(lambda_2)-mu)(1-2Mh)/a_p].
This tends to zero. Bounds at the inlet come from 6.3 and at the
outlet from 6.2; solving the two-end equations also shows that
the reflected contribution at the inlet is exponentially o(h).
Thus the entrance limit determines A_(1,h)/h, and all incoming
higher modes vanish after the first-mode exponential normalization.
The reflected modes remain present at the exit.

Blow up the outer pole and divide the receiving field by
h exp(-mu/h). The energy scaling is exactly
h^(-3)exp(2mu/h) times the physical energy, so 6.2 bounds the
scaled receiver energy, not merely its unnormalized version.
Extend across its cut by the controlled reflection and use the
outgoing extension to a fixed larger sphere followed by a cutoff.
This gives a bounded scaled D^(1,2) family. The outer cutoff and
the other finitely many mouths escape to infinity. Weak lower
semicontinuity gives a finite-energy half-space limit. It cannot
contain a nonzero zero-trace finite-energy harmonic half-space
addition generated by those remote mouths.

For every fixed negative scaled tube slice the modal formula is
valid for small h. Its sole incoming growing coefficient tends to
-(Q_jp/k)A_in exp(mu beta_p), because
kappa_1=mu/h-mu beta_p+O(h).
The reflected component has finite energy on the half-cylinder:
its energy is controlled by the complete trace sequence at a
fixed slice and the decaying exponential series. After subtraction
of the prescribed growing mode, the limiting exit problem is
therefore precisely the one in 6.3. Its unique solution is
-(Q_jp/k)A_in exp(mu beta_p) Phi_out.
For uniqueness, the difference has neither growing modes nor
nonzero wall trace; its half-space and tube energies are finite,
and the cutoff energy identity forces it to vanish.

It remains to justify that a complete aperture mass, not a
pointwise value, has been determined. The scaled extensions are
bounded in H¹ on fixed boxes across the mouth. Compactness of
the H¹ trace into L² on the limiting planar disk supplies strong
trace convergence. Replacing that disk by the actual C¹-small
spherical graph changes the L² trace by a quantity tending to
zero: the normal displacement estimate follows by integrating
the normal derivative and Cauchy--Schwarz, with uniform local
H¹ bound. Outside the limiting disk the rounded rim has area
tending to zero and the uniform L⁴ trace controls its integral.
The physical surface measure contributes a_p²/k², and a_p/h->1.
Consequently
t_h^(-1)int_(aperture p)Tr_(S_L)w_j dS
  ->-(eta/k³)Q_jp exp(mu beta_p).
Together with the total-variation bound from 6.2 this is the
entire aperture interface for both specified geometries.

This proof applies to arbitrary sequences of beta in the compact
box. Passing to a convergent beta subsequence and using uniqueness
of both cell limits proves uniformity. It supplies no quantitative
rate uniform in l, the number of mouths, or their separation.

### 6.5 Transport to the same real Schur root

For each fixed h the collar, far-field and S_L L¹ trace maps are
Banach-valued holomorphic in the finite control coordinates, with
norm at most C_l t_h on the complex radius-c_l h² ball.
Use an orthonormal control basis. Coordinate disks of radius
c_l h²/2 lie in that ball when the base point is in its half-ball.
Cauchy's formula bounds each partial derivative by
2C_l t_h/(c_l h²). Combining d_l=(l+1)(2l+1) main coordinates
costs sqrt(d_l), and combining the six affine coordinates costs
sqrt(6). Thus the control derivative is O_l(t_h/h²) in the
specified induced operator norm, including the full aperture L¹ norm.

The exact real Schur root has size O_l(h³), so integrating this
derivative along its real segment changes the aperture traces and
full exterior columns by O_l(h t_h). The limiting masses just
proved therefore hold at the actual root f_h(t_h²A) or B_h(t_h²A).
One may also separate the zero root and the subsequent O(t_h²)
target change by the Lipschitz root estimate. Its ordinary bounded
column derivative produces O(t_h²) change, which is O(t_h) after
normalization. Neither argument multiplies a merely algebraic
absolute error by an exponential inverse.

Since T is identity near S_L, the aperture locations and supports
there are unchanged by this tuning. This completes the relative
transfer for the actual tuned geometry. The full column limit is
the Poisson extension of the limiting atomic measure, with masses
-(eta/k³)Q_jp exp(mu beta_p). It is exactly D2 in the main case and
exactly the signed six-kernel columns in CARRYING_STATEMENT.md.

## 7. Radiation rank and the full physical source classification

For a source point Lxi the ordinary far-field kernel is
P_(Lxi)^infinity(theta)
=(kL²)^(-1)sum_(a,m)[(-i)^(a+1)/h_a^(1)(kL)]
                         Y_(a,m)(theta)Y_(a,m)(xi).
The complete kernel Gram is real because its addition kernels
are real and its degree multipliers are squared moduli.

In the main square case W=diag(exp(mu beta_p)) is n by n,
E_pj=Y_j(xi_p), and the port map is the real invertible matrix
R0=gamma_l W E. The degree-l block of the full far-field column
map is
gamma_l(-i)^(l+1) E^T W E/[kL²h_l^(1)(kL)].
The Fekete estimate gives
sigma_min(E^TWE)>=w_min/(4pi n).
Retaining this positive block as a lower bound on F^*F proves
the first D4 inequality. All other degrees add a positive matrix.

For real z>0 the full finite identity
|h_l^(1)(z)|²=z^(-2)sum_(a=0)^l
 binom(2a,a)4^(-a)(l+a)!/(l-a)! z^(-2a)
is DLMF 10.49.17--18, with h=j+iy.
Source: https://dlmf.nist.gov/10.49.E17 and
https://dlmf.nist.gov/10.49.E18.
It is a real-argument sum of squares, not a complex modulus identity.
If z²>=l(l+1), each factorial ratio equals
product_(r=1)^a[l(l+1)-r(r-1)]<=z^(2a).
Hence |h_l^(1)(z)|²<=(l+1)/z².
With z=kL=z_l+1, q_l²=2k^5/z_l³ and
gamma_l²=2eta²/(k z_l³), substitution gives the middle D4 bound.
The radius bound in section 2, and n=2l+1, give its
c_cell w_min² k(l+1)^(-8) consequence. This is a bound on the
normalized complete Gram, not on M_l or the aperture threshold.

In the carrying case, zero far field of a combination implies
zero exterior field by the full outgoing expansion. Its
distributional Dirichlet trace is a combination of Dirac masses
at six distinct points. These distributions are independent;
their positive weights and the three signed coordinate columns
force the coefficient vector to vanish. Thus its full G is
positive without borrowing the square-case estimate D4.

For any positive real G and real symmetric A,
|z*(A-ikG)z|>=k z*Gz>=k lambda_min(G)||z||_2².
Cauchy--Schwarz yields
||(A-ikG)^(-1)||_op<=1/[k lambda_min(G)].
The Frobenius bound has the additional sqrt(n), with n=3 in the
carrying case. At A=0 the exact Frobenius value is
k^(-1)(sum_j lambda_j(G)^(-2))^(1/2), confirming the necessity
of the correction to the rejected packet.

Let c=x+iy, b=u+iv. The coefficient equation is equivalent to
AX=Y with X=[x,y], Y=[u-kGy,v+kGx].
A real symmetric A implies ker X subset ker Y and X^TY symmetric.
Conversely the kernel inclusion makes Xv->Yv a well-defined
linear map on span(X). The symmetry condition makes its
compression symmetric; its orthogonal off-diagonal block can
be filled with its transpose and the remaining diagonal block
chosen symmetric. This constructs A.

When X has rank two, Q=X(X^TX)^(-1/2) and
R=Y(X^TX)^(-1/2) give
A=RQ^T+QR^T-Q(Q^TR)Q^T.
Here Q^TQ=I and Q^TR is symmetric. Multiplication verifies
AX=Y, and its operator norm is at most 3||Y||_op/sigma_min X.
The Frobenius cost is at most sqrt(n) times this.
The one off-diagonal symmetry equation is
Im(c*b)+k c*Gc=0.
If rank X=1, write c=exp(i theta)z with real nonzero z.
The necessary and sufficient imaginary equation is
Im(exp(-i theta)b)=-kGz. The remaining real equation Az=r is
solved by
A=(rz^T+zr^T)/||z||²-(z·r)zz^T/||z||⁴.
For c=0 the condition is b=0. These cover all ranks.

Completing the square gives E7. The scalar optical equation
alone is insufficient for a rank-one vector: at k=1, G=I,
c=e_1 and b=-i e_1+i e_2 it holds but the full vector condition
fails. This is an algebraic countertest, not a new physical pair.
For fixed columns the attainable class is proper; it does not
imply a nondensity theorem as l, the domains and columns vary.

Real congruence by R0 maps the square physical equation to
(R0^(-T) A R0^(-1)-ikK)z_port=b_port.
Thus there is no extra linear restriction in square port
coordinates, but the same passive restrictions remain.
For the separately defined m>n formal columns,
R_m=gamma_l diag(v_p)(Y_j(zeta_p))_(p=1..m,j=1..n)
and z^(m)=R_m c. Its complex range dimension is rank E^(m)<=n<m.
There is no inverse congruence and no claim that m ports have
been physically implemented or inherit D4.


## 8. Actual normalized coefficients and response errors

Define Gtilde_h=t_h^(-2)G_h and btilde_h=t_h^(-1)b_h.
The aperture theorem and complete far-field kernel give
Ftilde_h=t_h^(-1)F_h -> F in every fixed C^m far-field norm.
In induced Euclidean-to-L² norm,
||Gtilde_h-G||_op
 <=(||Ftilde_h||_op+||F||_op)||Ftilde_h-F||_op.
For the load, the Euclidean norm of the evaluation row is the
norm of its scalar functional, so
||btilde_h-b||_2
 <=4pi||Ftilde_h-F||_(C^n->C^0).
If one starts with separate column estimates, sqrt(n) is paid
before using these inequalities. A Frobenius Gram bound requires
another sqrt(n); the coefficient estimate needs only operator norm.

At the actual root Re Z=t_h²A, the exact equation is
(A-ikGtilde_h)(t_h alpha_h)=btilde_h.
Choose A once for a compatible c. Put g=lambda_min G>0.
Once eta_G=||Gtilde_h-G||_op<=g/2, the actual inverse has
operator norm at most 2/(kg). Subtraction of the limiting
equation gives exactly
||t_h alpha_h-c||_2
 <=2/(kg)[||btilde_h-b||_2+k eta_G||c||_2]=e_c(h).
This is the first estimate F13, and also the corrected carrying
coefficient estimate.

For any of the complete exterior Banach targets below, write
Htilde_h=t_h^(-1)w^phys. The exact error identity is bounded by
||v_h-V_e||+
||Htilde_h-H|| ||c||_2+
||Htilde_h|| ||t_h alpha_h-c||_2.
Thus only bounded normalized coefficients multiply relative
column errors. This identity proves the source limit when the
column and background estimates in the target have been supplied.
It gives no exact prescription of unnormalized finite-h coefficients.

## 9. Complete complex kernel, singularities, and propagation

Use exactly the fixed data of F2:
I=[r_-,r_+], a_*=r_--delta_+>L,
max(tau,sigma_+)+epsilon<log(a_*/L),
and the strictly smaller positive delta_-,sigma_-.
Let D_+=D_(I,delta_+) and Q_+=Q_(sigma_+).

For clarity, an explicit bound for every Hankel degree follows
from its finite elementary expression. Write
h_a^(1)(w)=-i(2a-1)!!w^(-a-1)B_a(w),
B_a(w)=exp(iw)sum_(m=0)^a(-iw)^m b_(a,m)/m!,
b_(a,m)=product_(q=0)^(m-1)2(a-q)/(2a-q).
For a=0 use B_0=exp(iw) and (-1)!!=1.
This expression follows by factoring the highest inverse power
out of the finite spherical Hankel formula; equivalently it
satisfies the three-term spherical recurrence and the two
elementary initial functions.

For a>=1, all factors in b lie in [0,1], and
0<=1-b_(a,m)<=sum_(q=0)^(m-1)q/(2a-q)
                    <=m(m-1)/(2a).
On |w|<=W, comparison with exp(-iw), including the omitted
m>a tail bounded by a^(-1)sum_m mW^m/m!, gives
sup|B_a(w)-1|<=C(W)/a,
C(W)=exp(2W)(W²/2+W) being sufficient.
This is uniform on a complex disk. Applying Cauchy to this
difference on a slightly larger disk also controls derivatives.
It justifies the full DtN compact perturbation used in section 4.

For each real b>0 all denominators h_a^(1)(kb) are nonzero by
the Wronskian. For sufficiently large a the preceding bound
makes B_a(kb) bounded away from zero and B_a(kz) bounded on
the closed D_+. Every remaining degree is a finite rational-
exponential function with no pole in D_+ because z stays away
from zero. Taking the maximum of those finitely many suprema
and the large-degree bound yields
M_a(b)=sup_(z in D_+)|h_a^(1)(kz)/h_a^(1)(kb)|
 <=C_rad(k,b,I,delta_+)(b/a_*)^(a+1)
for every a>=0. Thus low outgoing degrees are explicitly paid.
Cauchy on disks inside D_+ gives
sup_I|partial_r^q ratio|<=q!delta_+^(-q)M_a(b);
on the smaller radial tube the denominator is instead
(delta_+-delta_-)^q.

For omega in the complex quadric write t=asinh|Im omega|.
The bilinear equation omega·omega=1 gives
|Re omega|=cosh t and Re omega perpendicular to Im omega.
Polynomial continuation of the addition formula gives
sum_m|Y_(a,m)(omega)|²
 =(2a+1)P_a(cosh(2t))/(4pi)
 <=(2a+1)exp(2at)/(4pi).
The last inequality can be verified from
P_a(cosh v)=(2pi)^(-1)int_0^(2pi)
                   (cosh v+sinh v cos theta)^a dtheta.
Its generating series integrates to
(1-2q cosh v+q²)^(-1/2), which identifies the polynomial.
This proves the needed complex angular estimate for every degree.

At a real source xi the sums of squared evaluations and
spherical gradients are respectively
(2a+1)/(4pi), a(a+1)(2a+1)/(4pi).
The second is rotation invariant, and its integral is the
eigenvalue times the L² norm of the complete basis.
Cauchy--Schwarz and the physical source derivative factor 1/L
therefore give the constants K_+, K'_+ in F5 exactly.
Their series converge: the terms have a polynomial factor
times exp[-(log(a_*/L)-sigma_+)a].
The strict F2 margin pays this exponential gap, including the
first source derivative. Locally all further observation
derivatives follow by Cauchy on smaller tubes.

Consequently F4 defines a bounded jointly holomorphic full
kernel on D_+ times Q_+, with its physical source-tangential
derivative bounded by K'_+. Integration against any finite
complex measure gives a bounded map of norm at most K_+.
All modes are retained. On the real exterior it is the usual
outgoing Poisson solution by its harmonic coefficients and
uniqueness, so it is the continuation of the actual kernel.

There is also a single physical complex domain. For x=z omega
in this product, x·x=z² with Re z>0. Such a square never lies
on the nonpositive real axis. The principal square root r(x)
equals z and omega=x/r(x), giving a holomorphic inverse of
the product map. Hence the physical image Omega in F3 is
one domain, without independently chosen incompatible germs.

The distance to a real source is equally controlled. If
u=omega·xi, then u lies in the filled ellipse with semiaxes
cosh t and sinh t. The roots lambda,lambda^(-1) of
lambda²-2u lambda+1=0 have moduli between exp(-t) and exp(t).
Indeed a root of modulus R>exp(t) would express u on an
ellipse with both semiaxes strictly larger; it lies outside
the filled allowed ellipse. At t=0 the interval case has
unit-modulus roots. For |q|exp(sigma_+)<1, set
LogD²=-sum_(m>=1)q^m(lambda^m+lambda^(-m))/m.
The parentheses are polynomials in u, as follows from their
second-order recurrence, and are bounded by 2exp(m sigma_+).
The series converges on the entire required range. Its
exponential is 1-2qu+q², and
D=exp(LogD²/2) is nonzero and equals 1 at q=0.
F2 ensures the strict inequality for q=L/z uniformly.
Thus zD(L/z,omega·xi) is a single nonvanishing distance
branch, agreeing with the positive real distance.
The Poisson kernel is defined by its full convergent series;
neither hidden numerator singularities nor extra branch
choices are being excluded by declaration.

The coefficient space F1 is the weighted l1 sum of complete
finite-dimensional l2 spaces and is Banach. The radial space
F6 is the weighted l1 sum of C^j(I;C^(2a+1)), with every
derivative from 0 through j included, so it too is Banach.
The measure-to-coefficient estimate is
||u_a(r)||_2<=L^(-2)||nu||_TV
 |h_a^(1)(kr)/h_a^(1)(kL)|sqrt((2a+1)/(4pi)).
Summing its derivative versions gives exactly K_j in F7;
physical source differentiation gives K'_j. The strict gap
log(a_*/L)-tau pays all fixed polynomial weights and all
finitely many derivatives. No uniformity in j is claimed.
For any rho>L and tau<log(rho/L), choose I short around rho
and then small delta_+,sigma_+,epsilon to obtain all of F1's
claimed single-sphere range.

For the continuation F8, degreewise evaluation gives the
operator constant
sup_a M_a(rho)exp(sigma_+a)sqrt((2a+1)/(4pi))
                  exp(-tau_0a)(1+a)^(-s_0).
It is finite under F9, since the inward radial ratio can
spend at most max(0,log(rho/a_*)) of exponential width.
The remaining epsilon_0 margin pays the polynomial factor.
The full series is holomorphic and agrees with the outgoing
solution on a real exterior overlap, hence supplies its
continuation. Radial Cauchy estimates on D_- cost
j!/(delta_+-delta_-)^j. This is not a bounded continuation
assertion for arbitrary smooth data.

## 10. Transport of actual errors into the complete wall space

At the same real tuned root let
nu_(h,j)=t_h^(-1)Tr_(S_L)w_j^phys dS.
Section 6 proves a common total-variation bound, convergence
of the mass on each actual aperture, and support within
geodesic distance d_h<=C_l h/k of the corresponding center.
Those are separate facts about a measure; convergence to
Dirac in total variation is not asserted.

For each column the exact Poisson representation and a
short real source-sphere geodesic give
||Htilde_(h,j)-H_j||_(X_+)
 <=K_+ epsilon_mass(h)+d_h K'_+ M_TV.
The first term compares the full aperture masses, and the
second compares the kernels on the aperture; neither is a
norm of the measure difference to a Dirac mass.
Combining the n columns costs sqrt(n), exactly F12.
Using K_j,K'_j instead gives the full radial-derivative
target estimate. This establishes positive-h complex
column errors, rather than only analytic regularity of
the limiting columns.

The complementary difference q_h=v_h-V_e is homogeneous
and outgoing for r>L with ambient H¹ norm O_l(h^(3/2)).
Choose the fixed b specified after F12:
L<b<a_*exp[-max(tau,sigma_+)-epsilon/2].
F2 makes this interval nonempty. A fixed-sphere trace bound
gives ||q_h(b omega)||_(L²(domega))<=C_trace C_l h^(3/2).
The full outgoing expansion and Cauchy--Schwarz over every
degree and magnetic index bound its X_+ norm by that
quantity times
[sum_a M_a(b)²(2a+1)exp(2sigma_+a)/(4pi)]^(1/2).
This series is finite since b exp(sigma_+)<a_*.
For F6 the corresponding multiplier is
[sum_a exp(2tau a)(1+a)^(2s)
 (sum_(q=0)^j sup_I|partial_r^q
     [h_a^(1)(kr)/h_a^(1)(kb)]|)²]^(1/2).
Here no angular evaluation factor is needed, because the
target already uses coefficient-vector l2 norms.
This proves the specified C_bg h^(3/2) estimates, with all
low and high background modes retained.

The background itself is V_e=p_e-P_L[p_e|S_L].
The plane is entire and bounded on the fixed tube.
Its F6 membership follows by expanding
sum_(v>=0)(ikr)^v(e·omega)^v/v!: its degree-a projection
vanishes for a>v and each projection has L² norm at most
sqrt(4pi). After q radial derivatives, the remaining
factorial (v-q)! dominates the sum of all weights for a<=v,
bounded by (v+1)^(s+1)exp(tau v).
The Poisson term has already been treated. Thus the actual
full field, including the original incident plane, belongs
to the declared spaces.

Now take the complete finite wall atlas in F10.
Its closed larger chart images lie in the smaller common
radial/angular tube, so the one inverse r,omega is valid
on every chart. Composition of u in X_+ with a chart
is holomorphic on D²_(R_nu), bounded by ||u||_(X_+),
and equal on every complex overlap.
Restriction to D²_(r_nu) therefore has norm at most one.

For completeness, H^infinity on any of these polydiscs
is Banach by uniform convergence and local holomorphic
convergence. Their finite product is Banach. Each equality
at an overlap is the kernel of a continuous difference
of point evaluations. The intersection of all these
kernels is closed. This proves completeness of
A_(Sigma,atlas), even if there are infinitely many overlap
conditions. The smaller real patches cover the entire
wall. A holomorphic function vanishing on a real open
patch of its two chart variables vanishes identically,
by applying one-variable uniqueness successively;
hence the complex chart data are uniquely determined
by the whole real trace. Cauchy on each larger polydisc
gives the mixed derivative bound F11 with
alpha!/(R_nu-r_nu)^(|alpha|).

Every fixed compact analytic wall outside B_L has such an
atlas, with wall-dependent widths. Enclose its radii in
the interior of I and choose sufficiently small positive
tube widths for F2. At every real point, a real analytic
parametrization has a holomorphic extension. An invertible
two-coordinate derivative minor yields a locally injective
holomorphic coordinate projection and thus an embedding.
A sufficiently small closed polydisc has image inside
the smaller common tube by continuity and the positive
radial branch. Choose still smaller real neighborhoods,
extract a finite cover, and take nested radii
t_nu<r_nu<R_nu. This gives exactly the atlas in the
statement. It supplies no common atlas width for arbitrary
analytic walls. Uniform statements require a family with
the supplied common margins and chart bounds.

Finally insert F12, the C_bg estimate and section 8 into
the response error identity. It yields
||U_h-(V_e+Hc)||_(X_+)
 <=C_bg h^(3/2)+e_H(h)||c||_2
                    +(||H||+e_H(h))e_c(h).
All constants are fixed before h, and the right side
tends to zero. Applying the bounded whole-wall restriction
gives exactly the same right side in A_(Sigma,atlas).
The F6 and F1 versions follow from their corresponding
column and background bounds. A fixed smooth wall uses
its complete Sobolev trace operator instead; its trace
constant need not be one. No moving-wall derivative or
uniform family estimate follows from this restriction
argument without further hypotheses.

## 11. Additional carrying claims and their precise source scope

For the six-port construction set Re Z=0. Then Z=-ikG_h,
and the finite-h invertibility already proved makes G_h
positive. Reciprocal loading and its reality give
int_(S²)b_h(e)b_h(e)^*de=16pi²G_h.
Consequently, for alpha=(i/k)G_h^(-1)b_h,
int alpha alpha^*=(16pi²/k²)G_h^(-1).
Taking traces after F_h and after the even projection
Pi_ev gives exactly carrying S1 and S2:
int||F_h alpha||²=48pi²/k² and
int||Pi_ev F_h alpha||²
 =(16pi²/k²)tr(G_h^(-1)F_h^*Pi_ev F_h).
The trace fraction lies in [0,3] because the even projection
is a positive contraction. These are actual original-plane
averages, not independent choices of modal amplitudes.
A continuous function on connected S² takes its average
value; thus the stated finite-h directional consequence
and rotation are legitimate. Nonvanishing at each h would
not alone supply a uniform even fraction.

The exact six-port limiting column is
H_j=gamma(c_(j,+)P_(Le_j)-c_(j,-)P_(-Le_j)).
On a centrally symmetric collar its even part is
gamma(c_(j,+)-c_(j,-))(P_(Le_j)+P_(-Le_j))/2.
If one opposite pair is imbalanced the even column operator
E is nonzero, since its boundary Dirac distribution is
nonzero and the outgoing Poisson map is injective.

Let M=A-ikG and g_*=lambda_min G. The reciprocal load
covariance gives
int||E M^(-1)Bload(e)||²de
 =16pi²tr(E M^(-1)G M^(-*)E^*).
Positivity of G and
||E||_HS=||E M^(-1)M||_HS
 <=||E M^(-1)||_HS||M||_op
give the carrying lower bound
16pi²g_*||E||_HS²/||M||_op².
A fixed direction therefore has norm at least
sqrt(4pi g_*)||E||_HS/||M||_op.
The coefficient inverse has operator bound 1/(kg_*)
and Frobenius bound sqrt(3)/(kg_*).
The complete normalized response convergence makes this
an actual positive even correction and finite upper bound
for all sufficiently small h, in the stated Hilbert collar.
The lower bound depends on the imbalance.

The further target shift from zero to t_h²A changes B by
O(t_h²); the bounded ordinary column derivative gives
relative O(t_h). The relative column errors eta_W,eta_F
from section 6 and the separate background error therefore
give the carrying S4 bound
C[h^(3/2)+eta_W+eta_F+t_h].
This preserves its entire source conclusion. No assertion
about the candidate quartic wall being zero has entered it.

The historical DGM, AFT and AO discussion in the source
is not a premise here. No logarithmic resonance result,
single simple real mode theorem, or sealed-tube theorem
has been transferred as a black box to these complex
outgoing multiplets. Sections 6.1--6.5 supply the required
replacement in its actual receiving solution space.

## 12. Order of choices and the conditional second-wall consumer

The legal finite source result has the following order.
First fix the original k,d, finite l, complete cavity frame,
ports and their separation, beta box, actual smoothing,
cutoffs, and enclosing truncation sphere. Then fix a
compatible c and one finite real symmetric A, and choose
a proper rotation O with Oe=d. Fix the observation tube,
its strict margins, every derivative order and polynomial
weight, and the entire wall atlas if used. Only then take
h sufficiently small for the complement, root, relative
aperture error, Gram inversion and observation tolerance.
Compact beta boxes and bounded Frobenius A sets allow
the uniformity stated at this fixed l.

A phase-conditioned construction of A may diverge as
rank(X) degenerates. Neither its small-h threshold nor
the complement threshold has a degree-uniform bound.
R_l grows at least linearly with l/k, Delta_l<=2k²/l,
and for a fixed physical offset delta the available
sphere width satisfies tau<log(1+delta/L_l)->0.
Enlarging the observation radius proportionally changes
the physical target. The polynomial radiation estimate
does not resolve these separate costs. Thus there is
no joint l/h construction and no whole-family density
or nondensity theorem.

For any fixed complete candidate wall in the allowed
collar the remaining residual is the whole complex
trace of V_e+Hc, in its declared target. The proof gives
the actual positive-h error relative to that residual.
A model residual of zero would only imply convergence
of the actual residual to zero, not its exact vanishing.

The usual sufficient Newton budget would require a
separately supplied real Banach-space right inverse
with norm C_inv, derivative Lipschitz constant C_der,
and legal parameter radius r, with
||R_0||+error(h)<r/(2C_inv), C_inv C_der r<=1/2,
plus its complete-range and geometric hypotheses.
These are explicit conditional data, not consequences
of the Schur inverse.
The full shape derivative consists of the outgoing
response to -v_- partial_nu U on the moving inner wall
and the evaluation term v_+ partial_nu U on the candidate
outer wall, with real velocities and every source and
wall part included.

There is an independent linear range warning. On a
regular zero-wall patch, q=partial_nu U is nonzero.
The real projection r->Im(conjugate(q)r) kills q v_+
for any real outer-wall velocity. The variations from
a finite number of inner parameters have a finite-
dimensional image under this projection. A nonzero
smooth real test on that patch annihilating those
finitely many functions gives a nonzero cokernel
functional on all smooth complex traces.
This prevents an unrestricted smooth complex-trace
right inverse for that finite-parameter-plus-outer-wall
map. It does not rule out isolated nonlinear roots or
a compatible-residual construction. No division by q
at its critical zeros is performed.

Finally suppose, as an additional premise, that for
some actual positive h the actual coefficient-one
field U_h vanishes on the entire boundary Sigma of
a legal outer obstacle containing closure(D_h) with
positive separation. Its restriction to the full
outer exterior solves the same homogeneous Helmholtz
equation, is zero on the whole wall, and has exactly
the original plane plus its outgoing part.
Full exterior uniqueness identifies it with the outer
obstacle's total field. The two distinct legal bodies
then have equal entire complex FF4.
This implication is the complete conditional consumer;
none of the preceding approximation or classification
arguments supplies its premise.

All main conclusions A--F and the bounded source synthesis
in G, as well as the complete carrying source conclusions,
have now been reconstructed within this proof attempt.
The original pair remains open. This is an independently
written unverified proof, not an accepted graph fact and
not an authorization to call a gate.
