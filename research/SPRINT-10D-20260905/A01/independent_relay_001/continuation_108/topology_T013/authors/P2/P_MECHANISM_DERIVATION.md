# P2: original-plane feedback and a test of the anchored star stems

AUTHOR_RESEARCH. RH_MODE=RETHLAS_ONLY, HISTORY_AWARE. Requested
gpt-6-astra/ultra; backend UNKNOWN. No independent acceptance is asserted.
The controlling object is P1/SHARED_MODEL_001.md: central C095 A or B,
finitely many positive-radius remote torus nodes, finitely many actual
positive-radius meridional stems at isolated azimuths, buried endpoint
caps, and every smoothed root/collar wall. Independent real perturbations
of the two node systems are allowed; there is no shared-wall premise.
This material has CB topology and, with N torus nodes, genus N, not SC.

This document distinguishes exact reformulation, source-specific response,
and the remaining matching problem. C095 is a conditional anchor here;
its earlier verdict is not a premise and its complete proof is not being
reaccepted by this author.

## 1. Complete joint cut problem

Fix the original k,d and p(x)=exp(ik d.x). Let D_j be an actual smooth
member of the star family, G_j its connected whole exterior. Choose the
P1 sphere S_0 crossing the stems transversely between central and remote
nodes. Put Omega_j^-=B_0 intersect G_j and
Omega_j^+=G_j outside closure(B_0). The cut is
Gamma_j=S_0 intersect G_j. Material disks on S_0 are not interfaces.

Use V_j^-={u in H1(Omega_j^-): trace u=0 on the actual material walls}.
Define X_j=Tr_Gamma V_j^- with quotient norm. At a smooth transverse rim
this is the usual zero-extension-compatible H^{1/2}_{00} trace space;
the quotient definition, rather than an informal rim convention, controls
the argument. The opposite-side trace must have the same compatibility.
All cut components are retained. Normals n_- and n_+ point outward from
their respective fluid pieces, so n_+=-n_- on the cut.

Define R_j^- as the complete Cauchy relation of Helmholtz solutions in
V_j^-: pairs (f,h) of cut value and outward conormal. Define R_j^{+,p}
analogously, with zero on every outside material wall and u-p outgoing.
If the cut leaves any bounded fluid components outside S_0, their complete
relations are part of R_j^{+,p}; they cannot be discarded or assigned
free cavity amplitudes. The exact field equations are

    (f_j,h_j) in R_j^-,      (f_j,-h_j) in R_j^{+,p}.             (1.1)

On one sphere S_R containing both entire finite materials, the outer
condition in this relation is

    (partial_r-Lambda_out)u=(partial_r-Lambda_out)p.             (1.2)

For every l>=0 and -l<=m<=l,
Lambda_out Y_lm=k h_l^{(1)prime}(kR)/h_l^{(1)}(kR) Y_lm.
Every angular mode and the inhomogeneous plane load occur in (1.2).

At a Dirichlet resonance of an interior piece, let {phi_n} be a complete
Dirichlet eigenbasis, with -Delta phi_n=lambda_n phi_n on the full piece,
including every cut and material boundary. Green's identity gives

    (k^2-lambda_n) (u,phi_n)=<f,partial_n phi_n>_Gamma.          (1.3)

Thus every lambda_n=k^2 gives a compatibility condition on f. After a
compatible lifting, the solution contains the entire k^2 eigenspace and
the conormal contains every corresponding normal trace. Formula (1.3)
is only an explanatory spectral version of the relation: it is not a
truncated expansion or an inversion at a pole. A mode invisible to a
chosen subset of ports is still present in the full relation. No spectral
simplicity is assumed.

Restriction of the whole-exterior solution proves necessity of (1.1).
Conversely matching values glue the two H1 fields, and opposite conormals
cancel every interface term in Green's identity. This gives a source-free
solution on all G_j with all physical walls zero and (1.2). The outgoing
Dirichlet uniqueness argument (imaginary flux, all outgoing harmonics,
then continuation in G_j) identifies it as U_{D_j}[p]. Thus f_j is fixed
by that same problem. It is not an independently selectable local input.

When the outside cut problem is unique, it is permissible to write its
outward conormal as T_j^+ f+h_j^p. Then (1.1) reads

    (f_j,-T_j^+ f_j-h_j^p) in R_j^-.                           (1.4)

Here h_j^p is the response to the fixed plane with zero cut value and
zero outside material walls. Both T_j^+ and h_j^p depend on the actual
stems, remote walls, and all their interactions. This is a useful exact
form, but no new control or inverse follows from it.

For the pair, the additional matching equation is

    Tr_{S_R}(U_{D_1}[p]-U_{D_2}[p])=0.                       (1.5)

The difference is outgoing; (1.2) fixes its derivative, and the complete
outgoing expansion makes (1.5) equivalent to full complex far-field
equality. Separate fixed-point selections do not prove (1.5). No field
has been evaluated in its opponent's solid in this formulation.

## 2. Exact physical load omitted by a direct C095 reuse

For the monotone unperturbed attachment, write D_j^0=H_j union C, where
H_1=A,H_2=B, and let D_{j,epsilon} contain D_j^0 plus all its stems and
outward rounded joins. Let U_j^0=U_{D_j^0}[p]. On G_{j,epsilon}, which is
a subset of G_j^0, the actual difference v_j=U_{D_{j,epsilon}}[p]-U_j^0
is the unique outgoing solution with whole-wall data

    v_j=-U_j^0 on every newly exposed stem/collar wall,
    v_j=0 on every retained old wall.                         (2.1)

The values in (2.1) are taken only in old fluid or as old boundary traces.
All endpoint collars are included; the caps buried inside nodes impose
no exterior boundary condition. A later nonmonotone real wall change must
be handled by its actual pulled-back operator, not by evaluating U_j^0
inside an old solid.

If P_D[g] denotes the outgoing Dirichlet solution with trace g, (2.1) is
v_j=P_{D_{j,epsilon}}[-U_j^0|new wall,0|retained wall]. The known C095
O(R^{-1}) estimate does not estimate this operator or load: the new wall
starts near the central field and destroys the remote torus separation
used in that estimate. Its load is a complete complex function determined
by p, not a tunable complex density.

For completeness, if w is outgoing homogeneous on the WHOLE final G_D,
then S_D[w]=-w by uniqueness, and
p+w+S_D[p+w]=p+S_D[p]. Adding such a w supplies no control. Equations
(2.1) and (1.1) retain the missing wall and cut sources; this cancellation
is not presented as the result of the present work.

## 3. Strict test of inheriting only the axisymmetric sector

Consider any straight portion of one P1 stem, away from all old walls,
rounding collars and the axis. Rotate coordinates so its azimuth is zero.
Write its unit-speed centerline c(t)=(r(t),0,z(t)), with constant unit
tangent (a,0,b), a^2+b^2=1. A unit meridional normal is (-b,0,a).
The circular sidewall has parametrization

    x(t,psi)=(r(t)-epsilon b cos psi,
              epsilon sin psi,z(t)+epsilon a cos psi).        (3.1)

At psi=pi/2 its meridian projection (sqrt(x_1^2+x_2^2),x_3) has
Jacobian determinant

    -epsilon r(t)/sqrt(r(t)^2+epsilon^2),                      (3.2)

which is nonzero. Hence a sidewall patch projects onto a nonempty open
meridian set. If an axisymmetric Helmholtz field defined in the old
rotationally invariant fluid vanished on this whole patch, its meridian
function would vanish on that open set. Rotating gives an open spatial
zero set, and analytic continuation in the connected old fluid makes
the field identically zero. A coefficient-one plane plus an outgoing
field cannot be zero at infinity.

Consequently the nonzero C095 reference field cannot survive even one
such actual stem unchanged. Nor can a correction restricted to the old
axisymmetric solution class enforce all these new walls. This is a
strict countertest of a proposed restricted solve; it is NOT a theorem
excluding the actual nonaxisymmetric solve. The argument uses a patch
in old fluid, not a continuation of either physical solution through a
material wall.

## 4. Source-specific anchored response with a complete energy error

This section reconstructs the C068 finite-curve cutoff argument for
attachments to the existing central and torus nodes. The old peripheral
theorem itself assumes the added tree is separated from the old walls;
it cannot simply be quoted for these roots.

Fix one smooth old obstacle D^0 with connected exterior, the original p,
and a fixed finite embedded star of smooth curves K, entering its assigned
node interiors transversely. The exterior curve portions have finite
length and fixed bounded curvature. For 0<epsilon<epsilon_0, assume the
outward rounded material D_epsilon contains D^0, differs from it only
within C epsilon of K and within C epsilon old-wall collars at the joins,
and has connected exterior. This is a one-parameter subfamily of the
P1 construction; all cross-section radii are fixed positive multiples
of epsilon. Constants depend on the whole fixed finite star, the old
geometry and k. No uniformity in length, torus distance, number of nodes,
curve separation, or a simultaneous large-R limit is asserted.

Let U_epsilon and U^0 be the actual original-p total fields, zero extended
through their own materials. In a fixed ball B_R containing the star,

    ||U_epsilon-U^0||_{H1(B_R)} <= C/ sqrt(|log epsilon|).       (4.1)

Here and below sufficiently small epsilon is measured in fixed length
units. Every wall source and every exterior angular mode is retained.

Proof of (4.1). Work in H=H1(B_R), with
V_0={u in H:u=0 a.e. on D^0}, V_epsilon={u in H:u=0 a.e. on D_epsilon}.
Thus V_epsilon is a subspace of V_0. The full outgoing form is

    a(u,v)=int_{B_R}(grad u.grad conjugate(v)-k^2 u conjugate(v))
           -<Lambda_out Tr u,Tr v>,
    ell_p(v)=<(partial_r-Lambda_out)p,Tr v>.                   (4.2)

This one ell_p is used for every actual field. The reference form a_+
with gradient energy and the positive outer multipliers (l+1)/R is
coercive on H. The volume term and the difference of spherical DtNs
are compact from H to H*: the latter has all-degree eigenvalue remainder
O((l+1)^{-1}) and the trace is H1 to H^{1/2}. Thus a=a_++K_c with K_c
compact. This is the full fixed-ball argument supplied in the C068 exact
foundation, not a moving-domain or shape-control inverse assumption.

Along a smooth curve choose chi_epsilon zero at distance <=C epsilon,
one at distance >=sqrt(epsilon), with derivative bounded by
C/(r |log epsilon|). The tubular volume element is comparable to
r dr dphi ds. Therefore

    int |grad chi_epsilon|^2 <= C/|log epsilon|,
    int |1-chi_epsilon|^2 <= C epsilon.                       (4.3)

Endpoint cutoffs of support O(sqrt(epsilon)) have gradient energy
O(sqrt(epsilon)), which is smaller. Products over finitely many charts
have the same order. Extend the curves a little into their solid nodes
when forming these cutoffs; multiplying a zero extension by a smooth
cutoff preserves H1. All their supports stay away from S_R.

The remaining outward-rounded old-wall collar is handled using its fixed
normal distance t. For a smooth field zero on that wall, |u|<=C t.
A cutoff which vanishes for t<=C epsilon and is one for t>=2C epsilon
has derivative O(epsilon^{-1}); hence its H1 error on u is O(sqrt(epsilon)).
This accounts for the roots, not only detached curve interiors. The
product recovery w_epsilon for the fixed actual U^0 consequently obeys

    w_epsilon in V_epsilon,
    ||w_epsilon-U^0||_H <= C/sqrt(|log epsilon|).              (4.4)

Smooth zero-wall functions are dense in V_0, by boundary flattening,
zero extension, translation away from the flat face and mollification.
Apply the same cutoffs to each smooth approximant and diagonalize. Every
u in V_0 has a strongly convergent recovery u_epsilon in V_epsilon.
Every weak limit of elements of V_epsilon lies in V_0 by its closedness.

The restricted forms on V_epsilon have a uniform inverse for small
epsilon. Otherwise normalized vectors with restricted residual tending
zero have a weak limit u in V_0. Strong recovery test functions give
a(u,v)=0 for every v in V_0. The limiting connected-exterior outgoing
uniqueness gives u=0. Compactness of K_c and testing with the approximate
null vectors then contradict coercivity of a_+. Each restricted form is
Fredholm of index zero and injective by actual outgoing uniqueness, so
this lower bound gives the inverse, with no resonance left out.

Since U_epsilon and U^0 both solve (4.2) on V_epsilon,

    a(U_epsilon-w_epsilon,v)=a(U^0-w_epsilon,v)
                       for every v in V_epsilon.

The proved inverse and (4.4) give (4.1). On every compact fluid set a
positive distance from K and closure(D^0), the difference solves the
homogeneous Helmholtz equation in a fixed larger neighborhood. Interior
elliptic estimates upgrade (4.1) to every fixed C^m norm there. The full
outer-sphere outgoing map gives the analogous complete far-field bound.

Independent small whole-node/wall changes can be included without an
epsilon-dependent shape inverse. Let Psi_eta be a smooth ambient real
diffeomorphism, identity near S_R, with ||Psi_eta-id||_{C2}<=eta, and
let D_{epsilon,eta}=Psi_eta(D_epsilon). Pulling its true p-problem back
to V_epsilon changes (4.2) by an operator of norm at most C eta, while
ell_p stays exactly unchanged. The already proved uniform forward inverse
therefore persists for sufficiently small eta, and

    ||U_{epsilon,eta} composed Psi_eta-U^0||_H
       <= C (|log epsilon|^{-1/2}+eta).                       (4.5)

This is a bound for an actual forward response to the original p, not
a right inverse for geometry-to-data. On compact sets away from both the
reference curve and node supports, composition of the smooth limiting
field changes it by O(eta); interior estimates give the same C^m bound
in physical coordinates. The allowed small changes may make the two
remote systems different and remove all shared open wall patches.

## 5. One bounded substantive joint test: an unmatched stem segment

Take the fixed two P1 reference stars K_1,K_2 and their anchored materials
D_1^0=A union C, D_2^0=B union C. Suppose their actual reference fields
agree as U^0 in the common exterior E_0 (as at a genuine C095 root).
Select a compact straight subarc J of K_2 lying in E_0, at positive
distance from K_1 and from all old walls, such that

    |U^0(c_2(t))| >= m>0 for t in J.                          (5.1)

Its surrounding tube is in G_{1,epsilon,eta} for sufficiently small
epsilon,eta. Interior estimates from (4.5), followed by evaluation on
the actual j=2 sidewall (3.1) and its eta-small displacement, give the
complete source-specific trace expansion

    U_{D_{1,epsilon,eta_1}}[p](x_{2,epsilon,eta_2}(t,psi))
       = U^0(c_2(t))
         + O_J(|log epsilon|^{-1/2}+epsilon+eta_1+eta_2).      (5.2)

This is uniform on the selected sidewall patch. It describes the actual
complex field driven by p, including all angular modes and complete
feedback; it is not a modal approximation. For small enough parameters
its absolute value is at least m/2. The competing physical field is
exactly zero on that same own wall.

For the far-field consequence, retain an explicit access hypothesis:
an outside fluid collar of this patch lies in the common unbounded
exterior. In this finite separated-star situation it can be checked
geometrically: choose a short transverse outward segment from the tube
to a point off both reference curves, then a compact path in
E_0 minus (K_1 union K_2) to an obstacle-free outer sphere. A generic
polygonal path avoids the finitely many one-dimensional curves; compact
positive clearance preserves it for small epsilon and eta. Locally the
transverse segment avoids the other star by the stated positive distance.
If a proposed modification does not preserve this access, the consequence
cannot be applied to its hidden-fluid side.

If the two full far fields were equal, outgoing Rellich plus continuation
in that common exterior would identify the two fields on this outside
collar, and continuity to the j=2 wall would force the trace in (5.2) to
be zero. This contradicts m/2. Thus such a separated unmatched segment
excludes exact same data for sufficiently small positive stems and small
independent node perturbations. No shared exposed wall was used.

For a fixed-length subarc, its tube patch has area comparable to epsilon,
so the same argument gives an L2 patch lower bound c m sqrt(epsilon).
That lower bound tends to zero as thickness decreases: a small integrated
residual is compatible with strict nonzero pointwise mismatch. No uniform
positive far-field separation follows from this argument.

A nonzero portion can be found just outside a regular old B wall point:
U^0(x_B+s nu_B)=s partial_nu_B U^0(x_B)+O(s^2). If the derivative is
nonzero, a fixed sufficiently short interval s in [s_0,2s_0] satisfies
(5.1). This tests a genuine outward root segment from B. It applies only
if K_1 stays a positive distance from that interval. P1's unrestricted
polygon choices allow that case but do not require it; P2 does not
silently impose it on coincident-centerline options.

Equivalently, for an exact-equality sequence within these convergent
families, every accessible limiting stem segment of one device which is
absent from the other must lie in the zero set of the limiting opposing
field. This is a necessary condition on those curve sets, not a sufficient
construction of material or a conclusion about arbitrary finite devices.

## 6. Two further limits of the proposed transfer

If a nonzero fluid-cut trace is extended by zero over an open material
disk, its full-sphere harmonic coefficients cannot have any positive
exponential width. Such a bound makes the harmonic extension
sum f_lm r^l Y_lm converge for r in a neighborhood of one, with every
derivative; its restriction to the sphere is real analytic. Vanishing on
the open disk then forces it to vanish on the entire connected sphere.
The all-mode version is stronger than merely losing axial symmetry.
If a particular Dirichlet cut trace is identically zero at a resonance,
this argument says nothing about its conormal; the full Cauchy relation
must be kept. It does not prove that every chosen cut has nonzero value.

Also (4.1) is not a first-order line-source asymptotic. The tempting formal
coefficient 2pi/|log epsilon| times the background field along a curve
requires a separate density and endpoint analysis, with all old Green
feedback and root corrections. None is supplied by the energy bound.
No such coefficient, freely chosen complex amplitude, or cancellation
of two independent feedback roots has been used in (5.2).

## 7. What remains open

The strongest carrying gap is still: for the full no-shared-wall star
family, produce a source-specific all-mode joint local solve and a real
geometric correction controlling its whole original-p matching residual,
with a nonlinear and geometry budget. Coincident limiting stem curves,
curves lying on old zeros, non-small node changes, and finite non-small
root models are not decided by section 5. Strong resonance and two-phase
excitation alone do not close this arrow (see the exact prior comparison).

Correctness label: complete author derivation at the displayed conditional
scope; not independently reviewed. Novelty: NOVELTY_UNRESOLVED, with the
capacity/forward-inverse machinery explicitly inherited from C068.
Terminal contribution: mechanism discrimination only; no CB/SC endpoint,
general uniqueness theorem, full-shape inverse, or new accepted P1 result.

Reproduction: read the bound P1 model and named sources, check (3.2) by
the two-variable differentiation, and follow the fixed-space proof
(4.2)-(4.5) and the opposing-field trace argument (5.2). No numerical
scattering, optimization, scan, continuation or interval sweep is needed
or was run. All conditions used for section 5 are explicitly listed.

## Additive closeout pointer

The coincident-centerline and nodal-stem cases listed in section 7 are
now excluded INSIDE the corrected small anchored class by
REMOTE_NODE_FOLLOWTHROUGH_004.md together with mandatory
REMOTE_NODE_ADDENDUM_005.md. Their fixed reference remote patch is exactly
old before the C2-small ambient node change. This later old-corollary
application supersedes section 7's earlier pending status in that class.
Finite non-small replacements and uncontrolled reference collar edits
remain outside the result. No line of the earlier source-specific energy
derivation is promoted to a general shape-control inverse.
