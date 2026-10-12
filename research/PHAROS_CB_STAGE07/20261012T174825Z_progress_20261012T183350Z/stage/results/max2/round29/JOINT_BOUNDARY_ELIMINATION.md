# A29 — actual two-wall elimination, radiation radical, and the real DtN block

Execution backend: PHAROS. Author: max2. Recovery of interrupted A28,
with the same assignment and absolute stop 2026-10-12T21:48:25.925401Z.
AUTHOR UNVERIFIED throughout, except where an accepted fact is explicitly
cited. No fact_submit is authorized or made. No helper or computation.
This whole body is saved during derivation; subsequent sections will record
the second estimate attempt and its precise remaining inequality.

## 1. Fixed actual state and accepted local interface

Fix the original k>0, d in S^2, p(x)=exp(ik d.x), and the two original
smooth sound-soft CB obstacles D_1,D_2. Their complete own exteriors G_j
are connected. The actual fields U_j=p+s_j have equal FF4 far fields F,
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
and outgoing; its zero far field and exterior uniqueness force it to
vanish. Consequently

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
compatibility equation, not a positive energy claim. The next sections
will attempt a real estimate of the finite deformation load on (5.4),
with the original source and all e_j present.

## 6. Literature and source status at this saved checkpoint

The saved primary paper is W. Arendt, A. F. M. ter Elst, J. B. Kennedy,
M. Sauter, *The Dirichlet-to-Neumann operator via hidden compactness*,
arXiv:1305.0720v1, JFA 266 (2014), 1757--1786. The arXiv landing page
currently lists v1 only. Its Definition 2.2 uses a multivalued graph at
Dirichlet spectrum; Section 3 defines its self-adjoint part and explicitly
retains the multivalued space. Definitions 2.1--2.2, Section 3 and its
proofs have now been read in this recovery round. The old interrupted
round downloaded the PDF/text, but no prior complete proof reading is
claimed. Sections 4 and the lower-bound proof remain to be read before
using those theorems. Formulas (5.2)--(5.6) above were derived directly.

Main's MAIN_01_COMPACT_RELATIVE_SOURCE.md Sections 1--6 were fully read
as unverified advice. Equations (2.1)--(3.5) above rederive their relevant
interfaces and carry the single-layer test into its exact quadratic.
No main-authored note is cited as an accepted predecessor.
