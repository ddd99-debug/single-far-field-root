# A29 — actual two-wall elimination, radiation radical, and the real DtN block

Execution backend: PHAROS. Author: max2. Recovery of interrupted A28,
with the same assignment and absolute stop 2026-10-12T21:48:25.925401Z.
AUTHOR UNVERIFIED throughout, except where an accepted fact is explicitly
cited. No fact_submit is authorized or made. No helper or computation.
This whole body contains both completed elimination attempts and the
precise remaining inequality. It was saved early during the recovery.

## 1. Fixed actual state and accepted local interface

Fix the original k>0, d in S^2, p(x)=exp(ik d.x), and the two original
smooth sound-soft CB obstacles D_1,D_2. Here each D_j is a nonempty bounded
open subset of R^3 with smooth one-sided embedded complete boundary
Gamma_j; its material is path connected, its entire boundary is connected,
and its own exterior G_j=R^3\closure(D_j) is connected. The actual fields
U_j=p+s_j solve LU_j=0 in G_j, vanish on ALL Gamma_j, and have outgoing
s_j with equal FF4 far fields F,
where s_j(r omega)=exp(ikr)F(omega)/(4pi r)+O(r^-2). Their equality is
used only on the unbounded common fluid E. Write nu_j for material-outward
normal and q_j=partial_nu_j U_j on the WHOLE Gamma_j.

For the local application, keep ALL exact cosine, strict-slope, actual
lower-jet, metric, orientation, and E-sector hypotheses of accepted fact
8648267cb5989c98, with its sole predecessor 24e75b775030b033. In particular
its actual fixed collar Omega_s has C(s)=P_s+integral_Omega_s B >=
P_s+E_s/2>0. Nothing below asserts that every CB pair has that geometry.
The nested-only facts ccec61f8b1a236b2 and 2abf707933a28273 are overlap and
scope checks, not licenses to use their nested conclusions for crossings.

Set L=Delta+k^2 and Phi(x)=exp(ik|x|)/(4pi|x|), so L Phi=-delta_0.
For a compact distribution mu put S mu=Phi*mu. For our physical sources
mu_j=q_j delta_Gamma_j, define their shell Fourier amplitudes

    A_j(omega)=integral_Gamma_j exp(-ik omega.y)q_j(y)dS_y.

## 2. Full zero extension and the joint system

Define w_j=U_j on G_j and w_j=0 on closure(D_j). Zero trace implies
w_j is locally H^1. Integration against a compact smooth test, with
inner fluid integration normal -nu_j, gives Lw_j=mu_j. The outgoing
distribution w_j-p therefore satisfies

    w_j=p-S mu_j                                             (2.1)

everywhere. Indeed the difference of the two sides is an entire
distributional Helmholtz solution, smooth by interior elliptic regularity,
and outgoing. Its Green flux on a ball has zero imaginary part, so the
outgoing asymptotic gives zero far-field norm; exterior uniqueness and
continuation then force it to vanish. Consequently

    S mu_j=p throughout D_j and on the complete Gamma_j,
    A_1=A_2=-F.                                              (2.2)

The physical pair obeys both equations, not merely a homogeneous layer
kernel. Put h=w_1-w_2. It is compactly supported and satisfies

    Lh=mu_1-mu_2,       S(mu_1-mu_2)=-h.                     (2.3)

Cross traces retain the actual other field:

    gamma_i S mu_j = p|Gamma_i - gamma_i w_j.                (2.4)

They have not been replaced by p. The compact energy identity is

    integral (|grad h|^2-k^2|h|^2)
      = Re integral_Gamma_1 conjugate(w_2)q_1
        +Re integral_Gamma_2 conjugate(w_1)q_2.              (2.5)

This follows by testing Lh=mu_1-mu_2 with conjugate(h): h=-w_2 on
Gamma_1 and h=w_1 on Gamma_2. All integrals on the right are well-defined
traces. They can be nonzero only on interfaces adjoining bounded common
fluid: in the other material the zero extension vanishes, and next to E
the actual equality makes the other trace zero. Their real sign is not
determined by the fact that h is nonradiating. If no hidden common fluid
exists, (2.5) is the real-frequency null-energy equality, not coercivity.

## 3. An actual elimination into a definite source quadratic

Let T_d=d.grad-ik, so T_d p=0, and K_d=T_d S. For smooth surface
densities use the arithmetic trace on their own sheet. On Gamma_j,
the interior trace of K_d mu_j is zero by (2.2), whereas its own-exterior
trace is - (d.nu_j)q_j by (2.1). Thus

    gamma_av K_d mu_j = -(d.nu_j)q_j/2.                     (3.1)

The Hermitian part of its whole-space convolution kernel is smooth:

    H_d(x-y) = (K_d(x-y)+conjugate(K_d(y-x)))/2
             = (k+i d.grad) Im Phi(x-y)
             = k^2/(16pi^2) integral_S2
                    (1-d.omega)exp(ik omega.(x-y))domega.   (3.2)

To check the coefficient, Im Phi(r)=sin(k|r|)/(4pi|r|)
=k/(16pi^2) integral exp(ik omega.r)domega. Applying k+i d.grad
multiplies the integrand by k(1-d.omega). The sign agrees with (3.1).
For compact surface densities alpha,beta define the nonsingular form

    H(alpha,beta)=integral conjugate(alpha(x))H_d(x-y)beta(y)
      = k^2/(16pi^2) integral (1-d.omega)
                         conjugate(A_alpha(omega))A_beta(omega). (3.3)

No inversion of S or deletion of an interior eigenmode occurs. The
Hermitian identity can be obtained first for mollified sources and then
passed to the physical smooth-sheet sources; the own-sheet limit in
the real part is the arithmetic trace. Equations (3.1)--(3.3) yield

    integral_Gamma_j (d.nu_j)|q_j|^2
       = -k^2/(8pi^2) integral (1-d.omega)|F|^2 = -Fwd.      (3.4)

Fwd>0: if F=0 then s_j=0 and the nonvanishing plane cannot have zero
trace on its nonempty wall. A smooth nonzero F cannot be supported only
at omega=d, where the weight vanishes.

Crucially, evaluate (3.3) on the ACTUAL joint pair, not free densities.
Since A_1=A_2=-F, its complete two-by-two matrix is

    [H(mu_i,mu_j)]_(i,j=1,2) = (Fwd/2) [[1,1],[1,1]].      (3.5)

For every complex c_1,c_2, H(sum c_j mu_j,sum c_j mu_j)
=(Fwd/2)|c_1+c_2|^2. In particular the actual relative source
nu=mu_1-mu_2 is in the radical, including every mixed pairing
H(nu,beta)=0 with any admissible beta. This is a direct consequence of
the actual full far-field equality and the smooth Fourier kernel,
not an assumption of density freedom or a physical counterpair.

The attempted positive joint correction therefore vanishes exactly for
this form. The positive diagonal is the original Fwd; its off-diagonal
is equally large and cannot be omitted to manufacture a strict gain.
This calculation alone supplies no opposite bound on the finite L.

## 4. First extension of the test: all outgoing constant-coefficient derivatives

Let P_alpha(D) be any finite list of constant-coefficient differential
operators for which P_alpha(ikd)=0. Their physical fields
v_(j,alpha)=P_alpha(D)U_j=P_alpha(D)s_j are outgoing in the OWN G_j.
Their FF4 far fields are P_alpha(ik omega)F(omega). All derivatives and
boundary traces are those of the unchanged original field. Thus for a
finite combination its radiation norm is exactly

    integral_S2 |sum_(j,alpha) c_(j,alpha)
                              P_alpha(ik omega)F(omega)|^2
      = integral_S2 |sum_alpha(c_(1,alpha)+c_(2,alpha))
                              P_alpha(ik omega)F(omega)|^2. (4.1)

The whole relative coefficient subspace c_(1,alpha)=-c_(2,alpha) is a
radical. Mixed derivative radiation Grams also have this same property.
This includes source-matched translations and their polarized phase-
current tensor. It does not imply that all wall geometry tests vanish:
their real boundary loads and commutators are additional terms which
must be kept. It says only that adding finitely many such positive
radiation forms to (3.5) cannot create a positive value on this relative
source. No claim about arbitrary shape derivatives or variable-coefficient
operators is made.

## 5. A second realization which keeps every bounded-domain resonance

Fix a smooth sphere S_R enclosing both materials and the fixed collar,
and let Omega_j^R=B_R\closure(D_j). The physical common outer trace and
radial derivative are u and t. Let Lambda_out be the outgoing exterior
DtN map on S_R and keep the complete original source

    b_p=(partial_R-Lambda_out)p,    t=Lambda_out u+b_p.       (5.1)

Let A_j be the positive Dirichlet Laplacian on Omega_j^R with zero
boundary on BOTH Gamma_j and S_R, and E_j=ker(A_j-k^2), with its entire
multiplicity. Let H_j u be the Laplace-harmonic lift with inner trace
zero and outer trace u. Let Pi_j be L^2 projection onto E_j and let
R_j be (A_j-k^2)^(-1) on E_j^perp, extended by zero on E_j. This
pseudoinverse is used only together with the compatibility equations,
never in place of the eigenkernel.

For every e in E_j Green's formula gives

    -k^2 integral_Omega_j^R (H_j u)conjugate(e)
       = integral_S_R u conjugate(partial_R e).            (5.2)

Accordingly an interior Helmholtz field with those boundary traces exists
only when Pi_j H_j u=0, equivalently the full right side of (5.2) vanishes
for every e. When this holds, every such field is exactly

    U_j=H_j u+k^2 R_j H_j u+e_j,       e_j in E_j.           (5.3)

The actual q_j and t are the corresponding conormal traces. Writing
N_j u=partial_R(H_j u+k^2 R_j H_j u) and C_j e=partial_R e, the actual
joint system is

    Pi_1 H_1u=Pi_2 H_2u=0,
    N_1u+C_1e_1=N_2u+C_2e_2=Lambda_out u+b_p.              (5.4)

Normal traces and the pseudoinverse expansion are interpreted in the
weak trace topology before using the smooth physical data. These are
relations on each smooth OWN exterior truncation, so crossing walls and
hidden fluid need no unjustified regularity of a union-domain boundary.

On the compatibility space the real boundary quadratic is

    Re integral_S_R conjugate(u)t
       = integral |grad H_j u|^2-k^2 integral |H_j u|^2
                            -k^4 <H_j u,R_j H_j u>_(L^2). (5.5)

Indeed the gradient cross term between the harmonic lift and an H_0^1
function is zero. Setting z=k^2 R_jH_j u gives
Q(z)=k^2 Re<H_j u,z>, so Q(H_j u+z)=Q(H_j u)-k^2 Re<H_j u,z>.
Every e_j contributes zero by both its eigen-equation and the full
compatibility Pi_j H_j u=0. It still affects the individual q_j and t
through (5.3)--(5.4), and has not been discarded.

The imaginary part of (5.4) paired with u is exactly

    Im integral_S_R conjugate(u)(Lambda_out u+b_p)=0.       (5.6)

Thus this first scalar elimination again leaves the usual complete
source/radiation condition. The difference of (5.5) is a real joint
compatibility equation, not a positive energy claim. Sections 7--13
carry the real estimate and source elimination further, with all e_j
and the original source present.

## 6. Literature and source status at this saved checkpoint

The saved primary paper is W. Arendt, A. F. M. ter Elst, J. B. Kennedy,
M. Sauter, *The Dirichlet-to-Neumann operator via hidden compactness*,
arXiv:1305.0720v1, JFA 266 (2014), 1757--1786. The arXiv landing page
currently lists v1 only. Its Definition 2.2 uses a multivalued graph at
Dirichlet spectrum; Section 3 defines its self-adjoint part and explicitly
retains the multivalued space. Definitions 2.1--2.2, Section 3 and its
proofs have now been read in this recovery round. The old interrupted
round downloaded the PDF/text, but no prior complete proof reading is
claimed. The recovery subsequently read all of Section 4 through
Proposition 4.15, including the full proofs of Theorem 4.5, Proposition 4.8,
Lemma 4.12 and Theorem 4.13. Formulas (5.2)--(5.6) were derived directly;
Section 8 adapts the now-read form argument to the OWN smooth truncations.

Main's MAIN_01_COMPACT_RELATIVE_SOURCE.md Sections 1--6 were fully read
as unverified advice. Equations (2.1)--(3.5) above rederive their relevant
interfaces and carry the single-layer test into its exact quadratic.
No main-authored note is cited as an accepted predecessor.

## 7. Eliminate the real layer block without hiding its cross term

Use the inner product convention conjugate-linear in the first argument.
Let R_k and I_k be convolution with Re Phi and Im Phi. The physical
optical identity follows from S mu_j=p on the complete Gamma_j:

    integral_Gamma_j conjugate(q_j)p=-conjugate(F(d)),
    Im F(d)=k/(16pi^2) integral_S2 |F|^2.                   (7.1)

Indeed I_k has exactly the latter Fourier form. Put a_0=-Re F(d) and
c_12=integral_Gamma_1 conjugate(q_1)w_2,
c_21=integral_Gamma_2 conjugate(q_2)w_1. The full joint matrices on the
ACTUAL mu_1,mu_2 are

    [<mu_i,I_k mu_j>] = (Im F(d)) [[1,1],[1,1]],
    [<mu_i,R_k mu_j>] = [[a_0,a_0-c_12],
                         [a_0-c_21,a_0]],
    c_21=conjugate(c_12).                                  (7.2)

The last equality follows from Hermitian symmetry of R_k, or from the
complete polarized hidden-fluid Green identity. For nu=mu_1-mu_2,

    <nu,R_k nu>=2 Re c_12=Q(h).                            (7.3)

In the orthonormal sum/difference basis, the real block is

    [[2a_0-Re c_12, i Im c_12],
     [-i Im c_12, Re c_12]].                               (7.4)

Thus the real entry missing from the positive radiation elimination is
precisely the hidden-fluid cross energy, with its mixed imaginary partner.
In the no-hidden-fluid case both vanish. Even there the compact h may
have zero Helmholtz energy; no inverse of this block has been justified.

For an explicit finite negative decomposition, fix a ball containing
supp(h) in its interior and let (lambda_l,e_l) be its COMPLETE real
Dirichlet Laplacian eigenbasis, orthonormal in L^2. Since h is compact H^1,
it belongs to H_0^1 of that ball. Put h_l=<e_l,h>. In the form topology,

    Q(h)=sum_l (lambda_l-k^2)|h_l|^2,
    (k^2-lambda_l)h_l
       = integral_Gamma_1 q_1 conjugate(e_l)
          -integral_Gamma_2 q_2 conjugate(e_l).             (7.5)

The entire negative part is therefore the finite ORIGINAL-SOURCE form

    N_-(h)=sum_(lambda_l<k^2)
       |integral_Gamma_1 q_1 conjugate(e_l)
        -integral_Gamma_2 q_2 conjugate(e_l)|^2/(k^2-lambda_l). (7.6)

All lambda_l=k^2 modes remain with zero form weight, and all positive
modes remain in (7.5). The actual source moments in (7.6) are not free
densities. The radiation form (3.3) vanishes on the whole relative source,
so it gives no bound for (7.6). No original-pair estimate bounding those
moments by a strict fraction of Fwd has been obtained. Their assumed
vanishing would impose an additional spectral restriction.

## 8. The full real DtN graph and its finite negative estimate

Here are the precise external statements and definitions used to organize
this second elimination. For Hilbert spaces V,H, a continuous symmetric
sesquilinear form a, and bounded j:V->H, the associated graph consists of
(x,y) for which some v in V has jv=x and a(z,v)=<jz,y> for every z in V,
using the present conjugate-first convention. Compact ellipticity means
there is a compact j_tilde:V->H_tilde and constants c>0,M with
a(v,v)+M||j_tilde v||^2>=c||v||_V^2. Arendt--ter Elst--Kennedy--Sauter,
arXiv:1305.0720v1, Theorem 4.5, asserts that the associated graph is
self-adjoint. Proposition 4.8 asserts compact resolvent if j is compact.
Theorem 4.13 asserts boundedness below. Their Proposition 3.3 retains the
multivalued space and puts the single-valued part on its orthogonal
complement. These full proofs were read in this recovery. Matlas returned
unrelated results for the title/mechanism query, so no Matlas hit is
misattributed to this paper; the exact arXiv and JFA source were checked.

For each OWN smooth Omega_j^R choose V={v in H^1:v|Gamma_j=0}, H=L^2(S_R),
jv=v|S_R, and a(v,z)=integral(grad conjugate(v).grad z-k^2 conjugate(v)z).
The volume embedding and the L^2 boundary trace are compact. Adding
(k^2+1)||v||_L2^2 makes a the H^1 norm. Hence the hypotheses hold on these
smooth own domains, not on a possibly nonsmooth union or hidden component.

Denote this real DtN graph by D_j. Its multivalued part is

    M_j={C_j e=partial_R e:e in E_j}.                       (8.1)

The map C_j is injective: zero Dirichlet and Neumann data on the outer
sphere permit extension by zero as a homogeneous Helmholtz solution;
unique continuation on the connected own truncation gives e=0. The
actual u is perpendicular to M_j by (5.2).
In Sections 8--10, Q(U_j) means the integral of
|grad U_j|^2-k^2|U_j|^2 over its own Omega_j^R; Q(h) in Section 7 is
the corresponding compact whole-space form.

The bounded-below mechanism has a direct check. In the closed space of
weak Helmholtz solutions with zero inner trace, choose the H^1-orthogonal
complement of E_j as a representative space. Its trace is injective.
Compactness then gives, for every epsilon>0,

    ||v||_L2^2 <= epsilon||v||_H1^2+C_epsilon||v|S_R||_L2^2. (8.2)

Otherwise a sequence normalized in L^2, bounded in H^1 and with trace
tending to zero converges strongly in L^2 to an element both in E_j and
its H^1 orthogonal complement, a contradiction. For epsilon sufficiently
small, Q(v)>=-C||u||^2. Adding any e in E_j changes neither Q nor its
cross energy, by Green compatibility. It DOES change normal output,
which remains in (5.4) and (8.1).

Let D_j^0 be the single-valued self-adjoint part on M_j^perp, with its
complete orthonormal eigenbasis phi_(j,l) and real eigenvalues sigma_(j,l).
Boundedness below and compact resolvent give finitely many negative
sigma; all zero sigma modes remain. For physical u,

    Q(U_j)=sum_l sigma_(j,l)|<phi_(j,l),u>|^2.             (8.3)

Fix eta>0 and use the ACTUAL outer impedance vector

    z=t+i eta u=(Lambda_out+i eta)u+b_p.                  (8.4)

Since the M_j-perpendicular part of t is D_j^0 u,

    Q(U_j)=sum_l sigma_(j,l)/(sigma_(j,l)^2+eta^2)
                                     |<phi_(j,l),z>|^2,
    Q(U_j)>=-sum_(sigma<0) [-sigma/(sigma^2+eta^2)]
                                     |<phi_(j,l),z>|^2
             >=-||P_(j,-)z||^2/(2eta),                    (8.5)

where P_(j,-) is the finite negative projector. The last scalar inequality
is x/(x^2+eta^2)<=1/(2eta) for x>0. This bounds the complete real energy
on the actual state, and identifies the precise finite block to pay with
the source. It is not a bound on L_j. Increasing eta is not an improvement:
the SAME z in (8.4) changes with eta. Its M_j component is still retained.

## 9. Joint elimination into one complete source equation

Use the entire relation D_j to define its Cayley unitary

    Ucal_j=I-2i eta(D_j+i eta)^(-1).                       (9.1)

This is the shifted inverse of a self-adjoint RELATION, not an inverse
of a singular real Dirichlet problem. It is zero before the identity
term on M_j, so Ucal_j=I there. Its eigenvalue on phi_(j,l) is
(sigma_(j,l)-i eta)/(sigma_(j,l)+i eta). Every interior eigenmode is
therefore retained as an explicit unit eigenchannel.

Equivalently, given z in L^2(S_R), solve Lw=0 with zero inner trace and
partial_R w+i eta w=z on S_R. For a homogeneous datum the imaginary Green
identity forces the outer trace to vanish, then the outer normal
derivative too; continuation gives w=0. Compact ellipticity and the
Fredholm alternative give existence. Green's identity shows the output
partial_R w-i eta w has the same norm as z, and conjugate impedance
gives its inverse. Thus it equals Ucal_j z. This checks (9.1) directly.

Define the outgoing sphere contraction and the COMPLETE source transform

    Rcal=(Lambda_out-i eta)(Lambda_out+i eta)^(-1),
    f_p=2i eta(Lambda_out+i eta)^(-1)b_p.                  (9.2)

All operators here are functions of the same sphere map. The actual
two-wall system (5.4) is now exactly

    (Ucal_1-Rcal)z=f_p=(Ucal_2-Rcal)z,
    z in K_joint=ker(Ucal_1-Ucal_2).                       (9.3)

The forcing f_p is computed from the original coefficient-one plane.
Conversely, a solution z gives
u=(z-Ucal_j z)/(2i eta), t=(z+Ucal_j z)/2, the two OWN interior fields
from their impedance problems, and t=Lambda_out u+b_p. Gluing to the
outgoing exterior gives two sound-soft fields for that same plane,
equal outside S_R. Each original exterior uniqueness identifies these
as the actual fields. Thus (9.3) is a compatible-state realization,
not an arbitrary-density model. No hidden-fluid equality is introduced.

The source exclusion question has consequently become the concrete
membership test

    f_p in (Ucal_1-Rcal)K_joint ?                          (9.4)

Showing only Ucal_1!=Ucal_2 is not sufficient to exclude this particular
membership. The negative amplitudes in (8.5) are components of the same
z satisfying (9.3), not independent variables.

All interior resonant amplitudes can also be recovered exactly. For a
basis e_(j,r) of E_j form the positive Gram matrix
G_(j,rs)=<C_j e_(j,r),C_j e_(j,s)>. Then

    coeff(e_j)=G_j^(-1) C_j^*(t-N_j u),                    (9.5)

with the remaining condition (I-P_Mj)(t-N_j u)=0. G_j is invertible by
injectivity of C_j, not by absence of E_j. Thus (9.5) keeps every finite
amplitude and its actual b_p contribution.

## 10. Source absorption attempt and an exact original-plane spectral cost

The outgoing sphere map satisfies Im integral conjugate(v)Lambda_out v
=k||F_v||^2/(16pi^2)>0 for every nonzero outgoing Dirichlet datum v.
The proof is the complete exterior Green identity; equality would give
zero far field and hence zero outgoing solution and zero trace. Thus
Rcal is a contraction and

    Dcal:=I-Rcal^*Rcal
      =4eta(Lambda_out+i eta)^(-*)
                    (Im Lambda_out)(Lambda_out+i eta)^(-1)>0. (10.1)

The right side is positive on each nonzero vector. It is compact, since
the outgoing far-field map from outer impedance data is compact: the
complete Green representation on the fixed sphere has a smooth angular
kernel, and its trace and normal trace are bounded maps of that data.
It is therefore not uniformly coercive on infinite-dimensional L^2.

Taking norms in the ACTUAL source equation (9.3), not discarding f_p,
gives the precise comparison

    <z,Dcal z>=2 Re<Rcal z,f_p>+||f_p||^2,
    2 Re<Ucal_j z,f_p>=||f_p||^2+<z,Dcal z>>0.             (10.2)

The following computation tests whether the remaining source pairing
can be paid by a radiation-norm Cauchy--Schwarz inequality. It is on the
ACTUAL coefficient-one plane f_p for every fixed enclosing sphere; no
physical pair, radius, root or arbitrary wall density is constructed.

Let Y_lm be an orthonormal complex spherical-harmonic basis on unit S^2,
with l>=0 and -l<=m<=l. On S_R the orthonormal functions are Y_lm/R.
Put rho=kR, let j_l,y_l be the real spherical Bessel functions, and
h_l=j_l+i y_l. Separation of variables gives

    lambda_l=k h_l'(rho)/h_l(rho),
    Im lambda_l=1/(k R^2 |h_l(rho)|^2)>0.                 (10.3)

The Wronskian j_l y_l'-j_l' y_l=1/rho^2 proves the second formula.
It follows directly from the radial ODE, which makes rho^2 times the
Wronskian constant, and the leading j_l,y_l powers at zero fix that
constant to one. In particular h_l has no positive real zero.

The plane's exact harmonic expansion gives

    p_lm=4pi R i^l j_l(rho) conjugate(Y_lm(d)),
    (b_p)_lm=4pi R i^l k[j_l'-h_l'j_l/h_l]
                                          conjugate(Y_lm(d))
             =-4pi i^(l+1)/(kR h_l(rho))
                                          conjugate(Y_lm(d)). (10.4)

This plane expansion follows by projection of exp(i rho d.omega) onto
each harmonic degree (the radial coefficient solves the regular radial
ODE and its origin term fixes 4pi i^l); it retains every l,m. The last
equality in (10.4) again uses the exact Wronskian, not asymptotics.

The diagonal entries of Rcal and Dcal and the source coefficients are

    r_l=(lambda_l-i eta)/(lambda_l+i eta),
    delta_l=1-|r_l|^2
           =4eta Im lambda_l/|lambda_l+i eta|^2>0,
    (f_p)_lm=2i eta(b_p)_lm/(lambda_l+i eta).              (10.5)

Cancelling the COMPLETE factors yields the exact finite identity

    |(f_p)_lm|^2/delta_l
       =(16pi^2 eta/k)|Y_lm(d)|^2,
    sum_(l=0)^N sum_(m=-l)^l |(f_p)_lm|^2/delta_l
       =(4pi eta/k)(N+1)^2.                              (10.6)

Here sum_m |Y_lm(d)|^2=(2l+1)/(4pi) by the addition theorem. Hence
f_p is smooth in ordinary boundary norms, but

    f_p NOT IN range(Dcal^(1/2)),
    Rcal^* f_p NOT IN range(Dcal^(1/2)).                  (10.7)

The second claim follows without any large-l asymptotic:

    sum_(l<=N,m) |(Rcal^* f_p)_lm|^2/delta_l
       =(4pi eta/k)(N+1)^2
                           -sum_(l<=N,m)|(f_p)_lm|^2 -> infinity. (10.8)

The unweighted source norm is finite. For a strictly positive diagonal
compact Dcal, membership in range(Dcal^(1/2)) is precisely square
summability of coefficients divided by delta_l, which proves (10.7).

This is the concrete failure in the proposed global absorption: there
is NO finite B such that

    |<Rcal z,f_p>| <= B <z,Dcal z>^(1/2)                  (10.9)

for every z in L^2(S_R). Otherwise the functional on range(Dcal^(1/2))
defined by Dcal^(1/2)z -> <z,Rcal^*f_p> would be bounded; the Riesz
representation theorem would place Rcal^*f_p in that range, contrary to
(10.8). Conversely such range membership would imply the inequality.
This tests only that uniform absorption operation. It does not use a
maximizing z as an actual two-wall state, and does NOT refute a stronger
estimate restricted to z satisfying the complete (9.3).

For the finite negative block in (8.5), a bound
||P_(j,-)z||^2<=B<z,Dcal z> for all z would similarly require every
negative eigenfunction phi_(j,l) to lie in range(Dcal^(1/2)). Finiteness
of that subspace alone does not imply this: restricting Dcal to the
subspace is different from controlling its projection on all vectors.
No such range condition is assumed. The actual fixed-source restriction
(9.3), if it yields a sharper estimate, must be used essentially.

Minimal resonance check: if an allowed E_j is nonzero, (0,C_j e) belongs
to D_j for each e in E_j. A single-valued real inverse would lose this
nonzero normal output at zero Dirichlet input. Equations (9.1),(9.5)
retain it. This is a check of an inverse operation, not a CB counterpair.

## 11. Test the smaller derivative loss on the same finite invariant L

B28 advice ea4fce3836e774ad supplies the target below. Its full rotational
claims remain unverified; we rederive the needed translation part here.
Write delta_j=d.nu_j, d_(T,j)=d-delta_j nu_j, H_j^geom=div_Gamma_j nu_j,
and J_(d,j)=Im(conjugate(q_j)d_(T,j).grad_Gamma_j q_j). This last density
is smooth across every q_j zero. The outgoing v_j=ikU_j-d.grad U_j has
far field ik(1-d.omega)F and complete own Cauchy data

    v_j|Gamma_j=-delta_j q_j,
    partial_nu_j v_j=ikq_j-d_(T,j).grad_Gamma_j q_j
                                      +H_j^geom delta_j q_j. (11.1)

The mixed Hessian of U at a zero wall equals the surface derivative of
q; Helmholtz gives partial_nu^2 U=-H^geom q. This proves (11.1). The
outgoing energy identity then gives, retaining the real curvature term
until its imaginary part vanishes,

    E_D:=k^3/(16pi^2) integral(1-d.omega)^2|F|^2
       =-k integral_Gamma_j delta_j|q_j|^2
                                 +integral_Gamma_j delta_j J_(d,j),
    E_D/k=theta_D Fwd,
    theta_D=integral(1-d.omega)^2|F|^2 /
                      [2 integral(1-d.omega)|F|^2] in (0,1). (11.2)

Strictness uses nonzero smooth F and positivity of 1-(d.omega)^2 away
from the two poles. Together with (3.4) this is the actual source gap

    (1/k)integral_Gamma_j delta_j J_(d,j)
       =-Fwd+E_D/k
       =-k^2/(16pi^2)integral[1-(d.omega)^2]|F|^2<0.        (11.3)

Choose smooth real (V_ext,a_ext) agreeing with the accepted local
(V,a_sigma) near the fixed collar and with (d,0) outside a ball. Keep
all cutoff derivatives by using

    J_ext=T(U_j)V_ext+a_ext Re(conjugate(U_j)grad U_j)
                                  -(grad a_ext)|U_j|^2/2,
    B_ext=div J_ext
      =[2 sym DV_ext+(a_ext-div V_ext)I]
                           :Re(grad U_j tensor grad conjugate(U_j))
         +[k^2(div V_ext-a_ext)-Delta a_ext/2]|U_j|^2.      (11.4)

It agrees with the accepted cap current, its bulk is compactly supported,
and on a zero original wall its flux is (V_ext.nu_j)|q_j|^2. The constant
far vector gives the full force (3.4), since div(Td)=0. Define exactly
the task's finite remainder

    L_j(s)=integral_(G_j\closure(Omega_s)) B_ext
                   +integral_Gamma_j(V_ext.nu_j)|q_j|^2-P_s. (11.5)

No omitted endpoint or source is needed to get

    C(s)+L_j(s)=-Fwd.                                     (11.6)

Changing only the extension while fixing collar and far values makes
the difference current have zero endpoint flux; its volume and wall
terms sum to zero. Hence L_j is unchanged, and L_1=L_2. This gives no
optimization in the choice of extension or j.

The particular A2 candidate is

    L_j(s)>=-C(s)-E_D/k.                                  (11.7)

Its exact surplus on the full actual system is

    C(s)+L_j(s)+E_D/k
       =(1/k)integral_Gamma_j delta_j J_(d,j)<0.            (11.8)

An independent two-wall proof of a nonnegative right side would exclude
the original pair. Test this candidate in the joint layer system:
the source-gap kernel is

    G_d(x-y)=(1/k)(k^2+(d.grad)^2)Im Phi(x-y)
       =k^2/(16pi^2)integral[1-(d.omega)^2]
                                    exp(ik omega.(x-y))domega.

Its matrix on mu_1,mu_2 is
(Fwd-E_D/k)[[1,1],[1,1]]. The actual relative source is again its radical.
Thus the smaller loss has been tested on that same joint state: it names
the exact whole-wall phase-current sign requiring a geometric proof,
but does not prove it by positive radiation elimination.

In the independent DtN realization, evaluate the same target on z
satisfying (9.3), reconstructing U_j and q_j including (9.5). Bound (8.5)
is for scalar Q(U_j); the deformation (11.4) also contains variable
strain and its full cutoff potential. No comparison of those forms has
been proved. Removing the finite negative block, the resonant normal
outputs, or the original source pairing (10.2) would change the problem.

## 12. The restricted source test

Two different eliminations have been carried into actual quadratics.
The layer realization gives the full positive rank-one matrix, its
relative radical, and the real hidden-fluid block (7.4). The real-DtN
realization gives the complete source membership (9.4), the finite
negative bound (8.5), every resonant amplitude (9.5), and the exact
original-plane cost (10.6)--(10.8). The raw source cannot be absorbed by
the uniform radiation norm (10.9); after source-matched differentiation,
the finite smaller loss still has the same relative radical. These are
specific tested operations, not a theorem that all geometric estimates
are impossible.

The first unpaid signed step remains (11.7), equivalently a new
nonnegative two-wall restriction on the full phase current in (11.8).
A genuinely different next technical test is to use the actual joint
subspace K_joint in (9.3) BEFORE radiation absorption: determine whether
the restriction of z -> <Rcal z,f_p> to K_joint has a bounded radiation
representer, and retain its finite negative and M_j components. On that
subspace the exact condition is existence of y in L^2 with

    Rcal^* f_p-Dcal^(1/2)y in K_joint^perp.                (12.1)

This is the criterion supplied by the Riesz argument in Section 10
applied only to Dcal^(1/2)K_joint. Section 13 carries out the test and
proves existence of the restricted representer for distinct obstacles.
A quantitative constant strong enough for (11.7) remains necessary;
mere existence is not uniqueness. Repeating the unrestricted estimate
(10.9) is ruled out by the explicit original-plane coefficients.

All new mathematics remains in this one AUTHOR/UNVERIFIED proof attempt.
No result has entered the fact graph in this recovery. General N/X/CB/SC,
the A1/A2 inequality, and analytic-kernel existence/triviality stay OPEN.

## 13. Carry out the restricted test: filled difference domain and finite source matrix

This section is a further INTERNAL derivation of the same whole attempt,
not an accepted intermediate being used as a predecessor. It uses a
classical finite-eigenspace mechanism; novelty of that mechanism is not
claimed. The important scope check is that all hidden common fluid is
included and no smoothness of its boundary is assumed.

Assume D_1!=D_2. Choose j so that the other material has a nonempty open
piece in G_j. Such a j exists for distinct smooth one-sided regular
open obstacles. With E the unbounded common fluid, put

    O_j=G_j\closure(E).                                   (13.1)

This is a nonempty bounded open set. It includes every part of the other
material lying in G_j, and the bounded common-fluid pieces on this side
are included rather than identified with E. Its boundary is contained in
Gamma_1 union Gamma_2, hence has three-dimensional measure zero. There
is no Lipschitz, finite-component, or nonresonance assertion about O_j.

For z in K_joint, let W_(j,z) be its two interior impedance solutions
from Section 9. They have identical outer Cauchy data, so they agree in
E intersect B_R by unique continuation from the outer sphere. The own
truncated exterior is connected; R contains all materials with a positive
margin, so common paths outside a smaller enclosing ball can be joined
inside its free annulus. Consequently the outer component is precisely
the relevant connected portion of E.

The restriction e_z=W_(j,z)|O_j satisfies Helmholtz and zero trace on
the WHOLE boundary of O_j. At Gamma_j this is its own Dirichlet trace.
At points of boundary(E) inside G_j, the other wall is reached from E,
where the two fields agree, and the other original trace is zero. At
wall intersections the own zero trace gives the same conclusion. No
equality on a bounded common-fluid component is used.

Here is a direct H_0^1 justification despite the possibly nonsmooth O_j.
All of its closure is away from S_R. Interior regularity and homogeneous
smooth-own-wall regularity make W_(j,z) and its first derivatives bounded
there, even when the outer impedance datum is only L^2. Zero-extension
across its own zero wall gives a Lipschitz function on a neighborhood
of closure(O_j). Since e_z vanishes on boundary(O_j),

    |e_z(x)|<=C_z dist(x,boundary(O_j)).                   (13.2)

Multiply by a Lipschitz distance cutoff which is zero at distance less
than epsilon and one beyond 2epsilon. The error in H^1 tends to zero:
the derivative of the cutoff costs at most C/epsilon, canceled by
(13.2), and the boundary strips have volume tending to zero because
the boundary has measure zero. The cut functions have compact support
inside O_j and can be approximated by smooth compactly supported
functions. Thus e_z belongs to H_0^1(O_j).

The entire Dirichlet eigenspace

    E(O_j)={e in H_0^1(O_j):(Delta+k^2)e=0}               (13.3)

is finite dimensional. For completeness, zero extension embeds
H_0^1(O_j) isometrically into H_0^1 of a fixed containing ball, whose
embedding into L^2 is compact. The positive Dirichlet inverse obtained
from its coercive gradient form is therefore compact, so a fixed positive
eigenvalue has finite multiplicity. This uses no strict lower spectral
bound against k^2.

The map z -> e_z is injective. If e_z=0 on the nonempty open O_j, unique
continuation gives W_(j,z)=0 throughout the connected OWN truncated
exterior, and hence both outer traces and z vanish. Therefore

    dim_C K_joint <= dim_C E(O_j) < infinity.             (13.4)

This conclusion includes the full hidden fluid, every mode of (13.3),
and every surviving M_j channel. It does not assert K_joint=0. It would
be false without distinctness: identical obstacles have K_joint=L^2.

The physical matching unit plane would in fact require at least two
complex dimensions. The two real fields Re U_j and Im U_j have the same
joint zero walls and matching outer Cauchy data, so their impedance
vectors belong to K_joint. They are linearly independent over R:
a real relation would continue throughout the connected own exterior,
where its plane part A cos(kd.x)+B sin(kd.x) cannot be O(1/|x|) unless
A=B=0. Real-valued independent functions are also independent over C.
This keeps the actual conjugate channel; no simplicity hypothesis is
imposed on (13.3).

Now perform the actual restricted source calculation promised in §12.
Choose an L^2-orthonormal basis zeta_1,...,zeta_m of K_joint. If m=0,
(9.3) has no solution since f_p!=0. Otherwise define

    D_K,ab=<zeta_a,Dcal zeta_b>,
    ell_a=<zeta_a,Rcal^* f_p>.

D_K is strictly positive definite, since Dcal is strictly positive on
every nonzero vector. On z=sum c_a zeta_a,

    |<Rcal z,f_p>|^2 <= B_K^2 <z,Dcal z>,
    B_K^2=ell^* D_K^(-1) ell.                             (13.5)

This is the optimal constant on the TRUE joint kernel. Unlike (10.9),
it exists. Formula (13.5) proves the representer condition (12.1). It
does not claim an independently small bound on B_K: writing the inverse
Gram is an exact elimination, not a quantitative source separator.

In particular every actual solution of (9.3) satisfies the finite bound

    sqrt(<z,Dcal z>) <= B_K+sqrt(B_K^2+||f_p||^2).          (13.6)

Indeed put x=sqrt(<z,Dcal z>) in (10.2), use (13.5), and solve
x^2<=2B_K x+||f_p||^2. All terms are those of the coefficient-one source.
For the precise negative projector in (8.5), let Z:c->sum c_a zeta_a,
and set

    A_(j,-)=Z^* P_(j,-) Z,
    c_(j,-)=lambda_max(D_K^(-1/2) A_(j,-) D_K^(-1/2)).

Then, on the actual compatible vector,

    ||P_(j,-)z||^2 <= c_(j,-)<z,Dcal z>,
    Q(U_j)>=-[c_(j,-)/(2eta)]
                      [B_K+sqrt(B_K^2+||f_p||^2)]^2.     (13.7)

The same matrix construction controls the M_j projection if desired;
actual amplitudes are still recovered by (9.5). Thus the negative part
has been bounded on the actual joint space, not merely named. None of
the constants in (13.7) has been shown small relative to Fwd or to C(s),
and Q is still different from the finite deformation form (11.4).

One can finally carry the source membership (9.4) into a definite finite
quadratic without changing the plane. Let

    b_a=(Ucal_1-Rcal)zeta_a,
    G_K,ab=<b_a,b_b>,       g_a=<b_a,f_p>.

The columns b_a are linearly independent. If their combination vanished,
(9.3) with zero original-source b_p would glue an outgoing homogeneous
Dirichlet solution on each own exterior; exterior uniqueness gives z=0.
Hence G_K is positive definite, and exact least squares gives

    Delta_p:=||f_p||^2-g^* G_K^(-1)g >=0,
    f_p in (Ucal_1-Rcal)K_joint iff Delta_p=0.             (13.8)

When Delta_p=0, the ONLY candidate actual vector is

    z=Z G_K^(-1) g.                                       (13.9)

For the actual equal-data hypothesis it therefore has Delta_p=0 and
(13.9), including the original source and every retained resonance.
All wall and cap forms in (11.4)--(11.8) can be evaluated on this same
candidate using (5.3),(9.5). Proving Delta_p>0 from two-wall geometry,
or proving the contradictory phase-current sign in (11.8), is still
unpaid. The divergence in (10.6) does NOT force Delta_p>0: the finite
columns b_a have not been shown to belong to range(Dcal^(1/2)). Such
a step would be exactly another unproved physical restriction.

A further phase-sign check uses the real structure of the finite joint
field space. Choose a real field basis Psi_a and write their own-wall
normal traces as real functions r_(j,a). For U_j=sum c_a Psi_(j,a),

    integral_Gamma_j delta_j Im(conjugate(q_j)d_(T,j).grad q_j)
       =c^* (-i A_j) c,
    (A_j)_ab=(1/2)integral_Gamma_j delta_j
         [r_(j,a)d_(T,j).grad r_(j,b)
                       -r_(j,b)d_(T,j).grad r_(j,a)].      (13.10)

A_j is a real antisymmetric matrix. The real field basis exists because
the PDE and both zero-wall conditions are real; conjugation is an
antilinear involution on the joint field space, though it is not simply
coordinate conjugation of z=t+i eta u. Thus the Hermitian form -i A_j
changes sign under conjugation of the FIELD coefficients. A proposed
nonnegative phase-current inequality on the ENTIRE joint space would
force A_j=0. This is only a check of that stronger proof strategy:
the conjugated field is not asserted to be the same physical unit-plane
response, and no arbitrary compatible vector is substituted for (13.9).
The desired sign must either annihilate this matrix by geometry or use
the particular source coefficients essentially. Finite dimensionality
by itself does neither.

## 14. Final mathematical status of the recovery

The actual full two-wall elimination has now been carried through both
representations. It yields (i) positive layer matrices with their exact
relative radical and hidden-fluid real block; (ii) a complete resonant
DtN/source equation; (iii) the actual plane's exact divergent unrestricted
radiation-dual cost; (iv) a finite-dimensional joint-kernel realization
which restores a bounded source pairing and gives the explicit finite
negative estimate (13.7); and (v) the definite original-source distance
Delta_p in (13.8). No arbitrary-density counterstate has been substituted
for the source-matched candidate (13.9).

These are internal steps of one unverified candidate, not separate facts.
The sufficient A2 estimate (11.7) and strict positivity Delta_p>0 remain
unproved. The next real task is a geometric estimate on the finite
matrices or their source vector, strong enough to control the ACTUAL
variable-strain load (11.4). Reasserting generic radiation positivity,
discarding the null modes, or taking an unspecified inverse-span constant
does not supply that estimate. This leaves the route worth continuing
UNCERTAIN, with a concrete finite original-source comparison rather than
an asserted impossibility. General N/X/CB/SC all remain OPEN.

