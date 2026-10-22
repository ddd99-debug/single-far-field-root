# Whole real wall closure at the toroidal target: exact-scope obstruction report

Worker stage11n, continuation round36. Execution backend: PHAROS.
Status: AUTHOR_UNVERIFIED. No fact_submit is authorized or performed.
This is an unsuccessful construction probe with a complete operator/interface
analysis. It is not a new accepted theorem or an original counterpair.

The question is whether the target-adapted source architecture supplies an
independent whole-real-wall closure at one finite positive aperture. No closure
was obtained: its first unpaid wall step is an inverse for the complete
phase operator, in correctly related analytic spaces, with constants and a
nonlinear neighborhood at the SAME body as the residual. Below this is made
more precise than a generic appeal to compactness. Neither nonexistence of a
toroidal counterpair nor failure of every possible analytic inverse is claimed.

## 1. Definitions and the actual toroidal seed

Fix the original k>0 and unit vector d before choosing obstacles. Work in
orthogonal coordinates with third axis d, retaining exactly
p(x)=exp(ik d·x). Every total field is U_D=p+s_D, with outgoing s_D,
zero Dirichlet data on the ENTIRE boundary of D, and defined on the entire
connected exterior G_D=R³\closure(D). FF4 is
s_D(r theta)=exp(ikr)F_D(theta)/(4 pi r)+O(r^-2).
A legal CB material is bounded, nonempty and path connected, with complete
connected smooth embedded one-sided boundary and connected own exterior.

Put R_0=32/k, a=8/k, rho=(x_1²+x_2²)^(1/2), and

    B={(rho-R_0)²+x_3²<a²}.

B is the usual solid torus; it and its boundary are connected, and its
complement is connected. For example, its complement in any meridional
half-plane is the half-plane minus one disk separated from the axis; paths
there, followed by azimuthal motion where necessary, connect every exterior
point to infinity. Its boundary is real analytic, since rho>0 near it.
Let W=U_B be the ACTUAL original-p field.

Here is the external regularity input used only to justify the preliminary
collar, with its hypotheses expanded. A smooth solution of a linear uniformly
elliptic equation with real analytic coefficients, satisfying analytic
Dirichlet data on a real analytic boundary portion, has factorial derivative
bounds up to that portion and a real analytic extension across it. This is
the scalar Dirichlet specialization of C. B. Morrey Jr., Multiple Integrals
in the Calculus of Variations, §6.6, pp.258–265, in particular the boundary
estimates (6.6.24)–(6.6.40). The proof was read from the primary book scan.
The arXiv grounding is Hui Ma, Chao Qian, Jing Wu, Yongsheng Zhang,
Symmetry of hypersurfaces with symmetric boundary, arXiv:2211.06836v2,
§4.1.2, Definitions 4.4–4.5 and Theorem 4.6; that theorem states the more
general strongly elliptic nonlinear-system extension result.

In this application apply the scalar result separately to Re W and Im W in
a bounded exterior patch. The operator can be written -Delta-k² and has
positive principal symbol |xi|². Analytic flattening of the torus gives an
analytic positive definite principal matrix. The boundary condition is the
analytic zero function. The Dirichlet complementing condition is checked
by freezing at a flat boundary: for nonzero tangential frequency the
decaying principal half-space solution is c exp(-|xi|t), and its zero
boundary value forces c=0. W is smooth up to the wall by the physical
smooth-boundary Dirichlet problem. Morrey's proof first gives tangential
factorial bounds by localized elliptic estimates, then obtains the normal
bounds from the equation, as in (6.6.32)–(6.6.40). The resulting Taylor
series extends W across the boundary; the equation continues because its
analytic residual vanishes on the exterior side. No eigenvalue assumption
on the solid torus is needed.

Take finitely many such neighborhoods covering the compact boundary.
Their extensions agree after shrinkage: overlapping tubular charts have
an exterior open overlap, where both equal the same W, and analytic
uniqueness then identifies them throughout the relevant overlap.
Consequently there is one epsilon_B>0 such that W is single-valued on
G_B together with the entire inward tubular collar of width epsilon_B.
epsilon_B depends on THIS actual field and reference geometry. No explicit
numerical lower bound or uniformity under a degenerating design is claimed.

Choose

    0<delta<min(epsilon_B/2,1/k),       b=a-delta,
    C={(rho-R_0)²+x_3²<b²},           Omega_delta=B\closure(C).

Then W is defined on ALL of G_C: the only newly added part of G_C is the
complete toroidal layer and the former boundary of B. There is no claim
that W already extends into a subsequently drilled deep cavity.

The complete layer is parameterized by

    X(theta,phi,t)=((R_0+(a-t)cos theta)cos phi,
                   (R_0+(a-t)cos theta)sin phi,
                   (a-t)sin theta),   0<t<delta,

with both angular variables modulo 2 pi. These are orthogonal coordinates,
|X_t|=1, and the volume density is
J_t=(a-t)(R_0+(a-t)cos theta). Thus

    J_min=(a-delta)(R_0-a),       J_max=a(R_0+a),
    J_min/J_max >= (7*24)/(8*40)=21/40.

For u in H¹_0(Omega_delta), slice first smooth compactly supported u along
t, apply the one-dimensional Dirichlet inequality on (0,delta), and then
use density. The tangential energy is nonnegative. Hence

    integral |grad u|² >= (21/40) pi² delta^-2 integral |u|²,
    lambda_1(Omega_delta) >= (21/40)pi² delta^-2 > k².       (1)

This is a bound for the COMPLETE toroidal layer, including all azimuthal
modes. It is not a bound for the much larger fluid region after drilling.

A degree-one reference ball fits. Its radius is z_1/k, where z_1 is the
first positive zero of j_1. The identity
j_1(t)=(sin t-t cos t)/t² gives a zero between pi and 3pi/2, so
z_1<3pi/2<5. A ball of radius z_1/k centered on the torus core circle
lies strictly in C, since b>7/k. This leaves a margin greater than 2/k.
The proposed numerical radii need no alteration.

There are two real phases in the actual target, not a prescribed incoming
replacement. If e^(-i chi)W were real on an open part of G_C, analytic
continuation on its connected domain would make it real in G_B.
On x=t d, for sufficiently large t, this would imply
sin(kt-chi)=O(t^-1), contradicting a sequence on which the sine equals 1.
Thus Re W and Im W are linearly independent on every nonempty open subset.

In particular Re g and Im g are independent as functions on boundary(C),
where g=W|boundary(C). Indeed, if a nonzero real linear combination of
these traces were zero, the same combination of W would have zero data
on both walls of Omega_delta. Equation (1) forces it to vanish there,
and analytic continuation gives the preceding contradiction. This proves
the preliminary target-phase fact without assuming anything about zeros
or phase winding of Q=partial_N W on boundary(B).

The above paragraphs settle the proposed preliminary seed, within the
stated classical regularity input. They do not produce any physical
source approximation in the toroidal housing or any second zero wall.

## 2. What a fixed positive-h body means in this report

Fix ANY finite legal drilled realization D strictly inside B, with positive
gap, a reference ball in C and finitely many positive-width disjoint routes
from that cavity to the housing wall, all junctions smoothly rounded.
The following calculations apply to every such D and require no resonant
asymptotic, limiting source matrix, or previously unverified approximation.
For existence of the geometric test class, already one straight route
along a radial meridional segment, from the outer side of the ball to
boundary(C), suffices. Choose its radius positive and sufficiently small,
then round its two junctions inside disjoint small neighborhoods.
The removed ball is joined to the outside through the tube. The remaining
material is connected: paths in the torus minus the ball can be perturbed
to avoid the route centerline, and then moved off a sufficiently small
tubular neighborhood; the ball has positive room from the housing.
The tube joins the cavity sphere boundary to the outer torus boundary.
It therefore leaves one connected complete wall, and the own fluid is
connected through this same positive opening. More disjoint routes are
allowed but are not needed for the operator obstruction.

If a target-adapted finite design has been supplied instead, take its
entire actual D at its chosen h, without deleting any wall piece.
Nothing here asserts that the prior spherical-housing candidate
GM5e7a9fd441ac1856 is proved or already applies to this torus. Its S §4
explicitly does not assert an arbitrary-toroidal-housing theorem.
The present wall analysis remains valid even if an independent source
construction subsequently pays that additional interface.

Write Gamma=boundary(D), Sigma=boundary(B), U=U_D,

    R=U|Sigma,        q=partial_nu U|Gamma,
    r=partial_N U|Sigma.

nu points out of the inner material and N out of B. R is the actual
complex residual, which is NOT assumed zero. Use the complete outgoing
Dirichlet Green function G_D, normalized by
(Delta_z+k²)G_D(z,x)=-delta_x, and
P_D(x,y)=partial_nu_y G_D(x,y). All integrals below use actual area.

## 3. The complete physical derivative, including retuning

Take a real smooth normal velocity f on ALL of Gamma and a real smooth
normal velocity sigma on ALL of Sigma. Positive gap permits ambient
extensions supported separately near the two walls. Define D_tf by the
inner deformation and evaluate its actual original-p field on
x+t sigma(x)N(x). The derivative at zero is

    B_D(f,sigma)=V_D f+r sigma,
    V_D f=v_f|Sigma,
    (Delta+k²)v_f=0 on G_D,  v_f|Gamma=-f q,
    v_f outgoing,
    V_D f(x)=-integral_Gamma f(y)q(y)P_D(x,y)dS_y.          (2)

Here is a direct check of all moving-volume terms. Truncate beyond both
walls by a fixed sphere S_T, keep its COMPLETE outgoing DtN Lambda_T,
and extend material-zero functions in the usual H¹ space. Let
Psi_t=Id+t X be the inner ambient deformation, zero near Sigma and S_T.
With sesquilinear convention linear in the first argument, the pullback
form is

    a_t(u,w)=integral (A_t grad u·grad conjugate(w)-k² J_t u conjugate(w))
                 -<Lambda_T Tr u,Tr w>,
    J_t=det D Psi_t,    A_t=J_t(D Psi_t)^-1(D Psi_t)^-T.

The incident load on S_T is exactly
<partial_r p-Lambda_T p,Tr w> and does not vary. At zero

    J'_0=div X,      A'_0=(div X)I-DX-DX^T,
    a_0(dot u,w)=-integral
        [A'_0 grad U·grad conjugate(w)-k²(div X)U conjugate(w)].       (3)

All of the actual fluid, cavity, tubes and exterior are included in (3).
At fixed positive h the physical inverse is continuous under sufficiently
small smooth deformations; the resolvent identity differentiates it.
Subtracting X·grad U from the material derivative yields the homogeneous
Eulerian field v_f, with the entire trace -f q. Outgoing uniqueness gives
(2). The outer evaluation adds sigma r. This derivation neither drops
volume terms nor mistakes an individual resonant lift for U.

If six real cavity coordinates u are retuned, their derivative is part
of this same actual geometry. For an independently justified exact root
condition C(f,u)=0, one must use

    dot u=-(D_u C)^-1 D_f C,                              (4)

with the ACTUAL C and its ACTUAL derivatives, if this inverse exists.
For a Schur description Z alpha=b, the required derivative is

    dot alpha=Z^-1(dot b-dot Z alpha),
    dot Z=dot(Re Z)-ik dot G,
    dot G=dot F^* F+F^* dot F.                            (5)

Here F consists of the complete actual radiation columns. The derivative
of U=sum w_j alpha_j+v_bg also includes sum dot w_j alpha_j and dot v_bg.
If the root condition includes a geometry-dependent leakage scale or
moment normalization, its derivative is included in D C in (4).
No value of (4) or uniform estimate for (5) is supplied by a frozen
limiting matrix. With justified retuning, the total wall velocity is
f plus the six actual wall velocities multiplied by dot u_j; insert
that total velocity in (2). The analysis below already allows every
real f, a larger space than any constrained retuned tangent space.

## 4. Exact phase compatibility, kernels and cokernels

Define the real scalar phase operator and projection

    A_D f=Im(conjugate(r)V_D f),   Pi_r b=Im(conjugate(r)b). (6)

For a prescribed complex b, equation B_D(f,sigma)=b requires

    A_D f=Pi_r b,
    b-V_D f belongs to r C^infinity(Sigma;R).              (7)

These are also sufficient. On {r!=0} the outer velocity is forced:

    sigma=Re(conjugate(r)(b-V_D f))/|r|².                  (8)

Formula (8) is ONLY a formula on this open set. It is not used at zeros.
Its smooth extension must be proved. If r is not identically zero,
analyticity of r on the analytic Sigma makes {r!=0} dense; then a smooth
extension of (8), together with (6), gives equality on all of Sigma.
This retains every zero, critical circle, higher-order divisor and phase
winding. If r is identically zero, the full equation is instead V_D f=b
and sigma is unrestricted; the phase reduction alone contains no equation.

For clarity, the actual L² adjoints give exact RANGE-CLOSURE information.
The target complex L² space is regarded as real, with pairing
Re integral a conjugate(b). Set

    Z_lambda(z)=integral_Sigma G_D(z,x)conjugate(lambda(x))dS_x,
    W_a(z)=integral_Sigma G_D(z,x)a(x)conjugate(r(x))dS_x.

For real a and complex lambda one has

    A_D^*a=-Im(q partial_nu W_a),
    B_D^*lambda=(-Re(q partial_nu Z_lambda),
                                Re(r conjugate(lambda))).        (9)

These follow by interchanging the separated-kernel integrals in (2).
The closures of the ranges are the orthogonal complements of these exact
kernels. For the smooth topology the same pairings with distributions
are the exact transpose criterion. No finite-energy trace on Sigma is
ascribed to a general distributional multiplier. In particular, neither
the dimension of ker A_D^* nor that of ker B_D^* has been determined.
There is no justification for calling the whole phase cokernel two
dimensional. Finite-dimensional source rank does not compute these kernels.

At an EXACT matching pair, fact_id ccec61f8b1a236b2 gives further physical
identities and retained common translations/axial rotations, at precisely
its zero-residual hypotheses. We do not import those hypotheses here.
For example at the present off-root body, a constant translation b_0 has

    v=ik(d·b_0)U-b_0·grad U,
    B_D(b_0·nu,b_0·N)
      =ik(d·b_0)R-(b_0)_T·grad_Sigma R.                  (10)

It becomes a kernel element when R=0, not at an arbitrary approximate
configuration. The tangential term records the choice of normal-graph
pullback. Axial rotation similarly gives
-(Kx)_T·grad_Sigma R when K is skew and Kd=0. These observations do not
exhaust the kernel.

## 5. The full flux identity and its actual scalar content

Since U vanishes on the whole inner boundary, Green's identity on the
ENTIRE bounded region B\closure(D), with all its fluid branches, gives

    integral_Sigma Im(conjugate(R)r)dS=0.                (11)

There is no outgoing assumption on U in this bounded identity.
For the derivative (2), Green's bilinear pairing between conjugate(U)
and v_f gives

    integral_Sigma [conjugate(R)partial_N v_f
                                      -v_f conjugate(r)]
        =integral_Gamma f|q|²  in R.

Consequently

    integral_Sigma A_D f
       =Im integral_Sigma conjugate(R)partial_N v_f.     (12)

Thus the constant is a forced phase annihilator at a root. It is not
automatically an annihilator away from a root. For every fixed D and
Sigma, separated propagation bounds the right side by
C_D ||R||_(H^(1/2)(Sigma)) ||f||_(L²(Gamma)). This shows why an
UNPROJECTED inverse that is uniform as R tends to zero cannot be presumed.
It does not rule out a properly projected inverse: the actual Newton
phase forcing -Pi_r R itself has mean zero by (11).

All observation-wall variations cancel correctly in this calculation.
Under normal sigma the variations are

    dot R=v_f+sigma r,
    dot r=partial_N v_f+sigma partial_NN U
                                  -grad_Sigma sigma·grad_Sigma R,
    dot(dS)=H_Sigma sigma dS.

Here H_Sigma=div_Sigma N. Substituting into the derivative of (11) and
using partial_NN U=-H_Sigma r-Delta_Sigma R-k²R cancels the curvature
terms. Integration by parts cancels the grad sigma terms, and
sigma|grad_Sigma R|² and k²sigma|R|² are real. What remains is exactly
(12). No moving-area or tangential source term has been dropped.

There is also an exact outgoing version at the FIXED observation torus.
Let E_B R be the outgoing exterior Dirichlet solution with trace R,
Lambda_B its complete DtN, and Q=partial_N U_B. Exterior uniqueness gives

    U_D=U_B+E_B R on G_B,       r=Q+Lambda_B R.

If H_R is the FF4 far field of E_B R, the outgoing flux normalization is

    Im integral_Sigma conjugate(R)Lambda_B R
                     =k ||H_R||²_(L²(S²))/(16 pi²).

Hence (11) is precisely

    Im integral_Sigma conjugate(R)Q
                    + k ||H_R||²/(16 pi²)=0.             (13)

This is one real nonlinear identity for the entire actual residual,
not a function-valued phase solution.

A useful positive part of R019's strategy does survive abstractly without
pointwise division. Suppose on a new complete observation wall an ACTUAL
corrected field has residual c i r_0+E, with c real, r_0 a fixed transported
old normal, and its new normal r_1 satisfies

    Re integral conjugate(r_0)r_1 dS >= m>0.

Applying (11) on the new whole shell gives

    |c| <= ||E||_L² ||r_1||_L² / m.                      (14)

This retains all zeros of r_0 and r_1. At a fixed reference with r_0!=0
as a function, the denominator is positive for sufficiently small
L² changes of normal and area. Formula (14) can remove ONE real scalar
after the other equations have been solved. It supplies neither those
other equations nor two independent auxiliary compatibility controls.

## 6. A quantitative high-frequency obstruction in this concrete geometry

This section tests an actual analytic inverse, rather than only naming a
compact operator. It applies to the full positive-h body in §2.
Parameterize Sigma by X(theta,phi,0) from §1; its physical area density is
J_0=a(R_0+a cos theta), positive and analytic. Fourier coefficients in
this section use normalized flat angular measure (2pi)^-2 dtheta dphi;
physical pairings still use J_0 dtheta dphi.

There is a number eta_*>0, depending on this fixed separated body, such that
r and the integral kernel of A_D in (6) are holomorphic in both angular
variables on a complex strip |Im theta|,|Im phi|<eta_*.
Here Im/conjugation on real variables is extended by analytic reflection.
This does NOT require analytic Gamma. To justify uniformity in y, place
a real neighborhood of Sigma at positive distance from Gamma. Fundamental
outgoing kernels with observation point in a sufficiently small complex
tube there are holomorphic in that point, with smooth y-dependent
boundary data. The fixed complete exterior inverse maps these data to
the Green correction. Its continuous boundary trace/normal maps give
holomorphy and uniform smooth y bounds for P_D. Equivalently one may use
a fixed enclosing local layer representation and its bounded inverse.
Composing with the analytic torus embedding, and taking a smaller compact
strip, supplies the assertion. The entire actual q(y) remains a smooth
multiplier in the kernel; it is never replaced by a point-source model.

Choose 0<eta<eta_* with a strict spare strip. Put

    r^#(z)=conjugate(r(conjugate(z))),
    L(z,y)=r^#(z)q(y)P_D(X(z),y),
    L^#(z,y)=conjugate(L(conjugate(z),y)),
    K(z,y)=-(L(z,y)-L^#(z,y))/(2i),
    M_eta=sup_(|Im theta|,|Im phi|<=eta) ||K(z,.)||_L²(Gamma).

M_eta is finite for this body. Fourier contour shifts give the COMPLETE
estimate, for every m=(m_1,m_2) in Z²,

    |hat(A_D f)(m)| <= M_eta exp(-eta(|m_1|+|m_2|)) ||f||_L². (15)

For smooth f this follows by Fubini, Cauchy's theorem in each periodic
variable, and Cauchy-Schwarz in y. Density gives the L² version.
There is a corresponding estimate for any fixed finite-order negative
Sobolev input, with its kernel norm in the dual y-space. This extension
is only an estimate for the separated integral, not a claim that rough
f defines a permissible geometry.

Any finite list of extra actual geometric derivative columns has the
same property. If their phase columns are a_1,...,a_s, increase M_eta to
some M'_eta>=1 so that

    |hat(A_D f+sum c_j a_j)(m)|
       <= M'_eta exp(-eta|m|_1)(||f||_L²+|c|).           (16)

Real outer-wall motion contributes exactly zero after Pi_r and is already
accounted for. Formula (16) includes any finite geometric augmentation
that is well-defined at this SAME body. It does not regard free incident
amplitudes as permitted controls.

Assume first r is not identically zero. Write w=|r|² on the real torus,
with its reflected analytic extension, and

    w_bar=(2pi)^-2 integral w dtheta dphi>0,
    c_N=(integral w cos(N phi) J_0)/(integral w J_0),
    b_N=i r exp(-tau N)(cos(N phi)-c_N),     0<tau<eta.    (17)

These are target errors for a linear inverse test, NOT assertions that
they are actual residuals of other obstacles. They retain the zero set:
b_N vanishes at every zero of r, without any division. They also satisfy
the same scalar zero-mean condition as the actual Newton phase forcing:

    integral_Sigma Pi_r b_N dS=0.

This is not a claim that all off-root differentiated flux conditions or
the module condition for b_N-V_D f have been solved. In particular it
does not bypass (7) at the zeros after an inner control is selected.

For the analytic Fourier norm
||b||_A_tau=sum_m |hat b(m)|exp(tau|m|_1), the sequence b_N is uniformly
bounded. Indeed the spare strip gives r in A_tau, this norm is an
algebra by convolution, |c_N|<=1, and the normalized cosines have
bounded A_tau norm. Moreover c_N tends to zero exponentially, by a
contour shift applied to the analytic function w J_0. Direct multiplication
shows

    hat(Pi_r b_N)(0,N)
      =exp(-tau N)[(w_bar+hat w(0,2N))/2-c_N hat w(0,N)].

All nonconstant coefficients on the right tend to zero. Therefore,
for all sufficiently large N,

    |hat(Pi_r b_N)(0,N)| >= (w_bar/4) exp(-tau N).        (18)

Combining (16) and (18), EVERY solution of
B_D(f,sigma)+sum c_j z_j=b_N, where z_j are those actual full complex
columns, must satisfy

    ||f||_L²+|c| >= [w_bar/(4M'_eta)] exp((eta-tau)N).    (19)

In particular there is no bounded right inverse from this analytic
target norm A_tau to any geometric control norm controlling ||f||_L²
and the finite coefficients, even on the displayed targets satisfying
the scalar flux constraint and all pointwise zero constraints. The same
statement holds for any fixed finite Sobolev-order source norm by the
dual-kernel variant of (15). Finite-rank augmentation cannot remove
this exponential loss. If r is identically zero, B_D=V_D and its
holomorphic separated kernel gives the simpler identical obstruction
using exp(-tau N)cos(N phi) directly.

This is a precise obstruction to the UNWEIGHTED analytic-space transplant,
not a proof that no analytic inverse with properly paid width loss exists.
R019's inverse puts the forcing in a stronger width than the inner
control, and proves a lower estimate after exact transfer normalization.
It is not contradicted by (19). Nor does (19) show that the particular
actual R of a chosen source design has these bad Fourier coefficients.
It proves that arbitrary smallness in a weaker whole-wall norm does not
constitute an inverse-domain or inverse-cost estimate.

For comparison, on ordinary equal Sobolev levels A_D is smoothing and
compact. If a bounded right inverse for B_D onto the whole complex
target existed, restrict to an open patch with r!=0 and compose with
Pi_r and a bounded local right inverse for Pi_r. It would make a compact
operator onto an infinite-dimensional real Sobolev space, which is
impossible. The high-frequency construction above is stronger: its
targets are analytic and satisfy the scalar flux condition, so neither
smoothness nor removal of that single condition fixes the problem.

## 7. Why the actual drilled body is outside the old analytic wall family

The specified finite construction has compactly localized smoothing and
protected wall pieces. A connected complete wall that agrees with the
housing torus on an open patch and then leaves that torus cannot be a
real analytic embedded surface. Here is a direct proof. The torus lies
in the zero set of the global polynomial

    H(x)=(x_1²+x_2²+x_3²+R_0²-b²)²-4R_0²(x_1²+x_2²).

The real zero set of H is precisely the housing torus because R_0>b.
If Gamma were analytic, H|Gamma would be analytic and zero on a
nonempty open patch. Connectedness and the analytic identity theorem
would imply H=0 on all Gamma, contradicting the cavity and route wall
pieces away from the housing torus. If a rounding convention shifts
the unchanged housing surface by a fixed offset, use its corresponding
parallel torus polynomial; the same argument applies.

Also a nonzero real analytic function on a connected analytic wall
cannot have support in a proper protected patch. Thus the smooth bump
controls used to protect tube mouths are not automatically analytic
controls in R019's whole-wall analytic norms.

These statements do not prohibit analytic approximation of the complete
smooth drilled material or parameter-holomorphic perturbations of a
fixed smooth body. For example an affine ambient deformation can have
holomorphic pullback coefficients in its amplitude while its base
embedding remains spatially nonanalytic. Spatial analyticity, parameter
holomorphy, and the uniform analytic-width estimates are separate issues.
An analytic approximation would change every preserved patch and needs
new source/resonance/residual bounds; it is not already delivered here.

## 8. The two attempted closure routes and the first unpaid arrow

Attempt A was to transfer R019's local inverse/iteration. Its actual
carrying objects are as follows, at the scopes read in the source ledger.
R019 R8 normalizes the COMPLETE phase transfer by the exact exponential
outgoing weights. At its particular axisymmetric two-sphere auxiliary
base the augmented map has two finite compatibility coordinates; its
all-mode lower bound is proved, not assumed. A fixed real combination
of the outer normal is nonzero on the required complex ellipse. The
complete Laurent correction realizes both real walls; corrected J2
retains all Leibniz input derivatives. The analytic iteration has
e_next<=C delta^-40 e², geometric increment <=C delta^-15 e, and a
strictly positive terminal width after summing the losses.

The toroidal physical seed here supplies NONE of the corresponding
lower phase estimate, kernel/cokernel computation, global divisor
lifting, or full-family analytic reparametrization. Equations (2)–(19)
are the actual replacement operator and its restrictions. The explicit
smooth drilled geometry is not within R019's analytic configuration
neighborhood. Its actual r need not have a nonvanishing fixed real
phase combination, and its zeros cannot be divided away. The failure
is not repaired by replacing the two old auxiliary incidence controls
with two numbers attached to a source matrix.

Attempt B was to use R019's joint degree without an ordinary inverse.
In R019 IV/V there is FIRST a continuous local section for every input
in one fixed analytic ball, with both complete zero walls and two
remaining real controls. There are separately established nonzero
boundary loops, a common physical feedback map into a smaller ball,
and a stronger X_(2L) image giving the tail
||(I-P_N)v||_X_L<=2^(-N-1)||v||_X_(2L).
One finite physical design is fixed before all N. A boundary-avoiding
joint homotopy has nonzero degree; compactness gives the whole root.

Here there is no such local section or proved finite compatibility
dimension, and no two boundary control loops generated by permissible
geometry with nonzero winding. Therefore no degree has been computed.
Approximate roots of successive truncations would not suffice:
the full residual tail and all geometry norms must stay controlled
uniformly on a SINGLE finite design. Inequality (19) explains a real
mechanism by which finite projected corrections can leave their
geometric neighborhood. Adding ports, chambers or modes does not pay
the missing section and was not pursued.

The source and nonlinear costs must be evaluated in one order. For a
fixed design and h, denote a prospective inverse bound by M_h, a
quadratic remainder constant by K_h, a safe geometry radius by rho_h,
and the actual whole residual in the inverse's target norm by e_h.
Even an ordinary bounded-inverse Newton argument would need, for
example,

    2 M_h e_h < rho_h,        4 K_h M_h² e_h <1,           (20)

after compatible norm choices. An analytic iteration additionally
requires positive final widths, actual complex parameter disks and
uniform constants on every updated configuration. The safe rho_h
must preserve all complete walls, separation, tube widths and embeddedness.
The aperture and junction geometry can make it h-dependent.
Equation (20) is an audit of missing quantities, not a claimed
conditional completion theorem.

The prior target-adapted candidate chooses accuracy, then a finite
quadrature/design, then small h. It does not estimate M_h, K_h, rho_h
for the full real wall operator or e_h in its inverse-normalized norm.
This round has not reconstructed a toroidal physical approximation
theorem or selected an h for which (20) holds. Even granting arbitrary
accuracy in a fixed weaker collar norm would not settle this, by (19).
There is no comparison at the same finite design and h to report as
successful.

The spherical countertest is decisive against omitting these hypotheses.
fact_id c9b870abbc056ca4 says that every sphere, and its stated strong
analytic neighborhood, has singleton full CB fiber for this same p.
If a universal small-residual plus real-wall-repair argument applied
there with a final outer wall in that neighborhood, positive separation
and legal inner material, its exact zero trace would make U_D the
outer body's same-p field by exterior uniqueness. Equal FF4 and
distinct bodies would contradict that fact. Thus at least one of the
inverse-domain/lower-bound, nonlinear-width, geometric-radius, degree
or same-h residual margins MUST fail in such a proposed spherical
application. Present calculations do not identify which quantity
fails for every spherical sequence and do not mislabel torus topology
as evidence that all the margins succeed.

## 9. Return scope

The preliminary toroidal target is legitimate: there is a complete
interior collar, a quantitatively nonresonant thin layer, room for the
reference cavity, and two actual real trace phases. The complete
positive-h shape operator, all zero-set compatibility, exact adjoints,
off-root flux and a concrete exponential inverse-cost obstruction have
been identified without consuming the unverified source approximation.

The FIRST independent wall input still unpaid is a lower/inverse
estimate for this ACTUAL projected phase operator, in analytic spaces
adapted to its physical propagation and complete geometry, together
with a nonlinear neighborhood whose cost beats the ACTUAL residual
at one fixed positive h. The alternative degree route is unpaid
already at its local section and boundary-winding premises.

No exact second whole wall, permissible augmented joint root, or
distinct original CB pair was constructed. The recommendation is NO
continuation of this specific approximation-to-closure design without
a new independent phase estimate or comparably concrete section
mechanism. This is an exact-scope interface failure, not a theorem of
uniqueness for all tori or for the original problem. The task's natural
stop and no-successor instruction controls the end of this round.
