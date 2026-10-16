# Actual local source transport through an isolated visible regular contact

AUTHOR_RESEARCH. This is a new local candidate, not independently reviewed.
Packets 001 and 002 are unchanged. No third review is submitted. The result
below is neither T_Q1 nor a theorem that arbitrary source incidence is
removable. It treats a precise class of FIRST contacts using actual data.

## 1. Exact local hypotheses and claimed conclusion

Let K be the exact quartic and D an actual equal-data task-admissible CB
competitor. Let y(t) be a complex target path, holomorphic near a real
parameter t_*, whose complete actual u_D and u_D^sharp germs have already
been transported with the FIXED full real source cycle up to t<t_*.
For example this can be the quartic escape path from a paid visible initial
reference patch, as in packet 002. Suppose:

(H1) q_v(y(t))!=(0) for every v in Gamma_D and all t<t_* sufficiently near
t_*, while at t_* its only real source zero is v_*.

(H2) y_*=y(t_*)=R+iI has I!=0, and v_* lies in the physical OPEN exterior
G_K. A source-wall neighborhood W of v_* is visible: its exterior-D side
belongs to the infinity-connected common fluid, so actual u_D=u_K there.

(H3) The ACTUAL normal trace gamma_D(v_*) is nonzero.

Claim: the incoming actual full germs continue holomorphically through a
full complex target ball about y_*, by transporting a source patch and its
actual two-variable density, retaining the complement of the source cycle.
The construction gives a concrete integral and finite bound from physical
inputs specified below. On that ball the local return is the identity:
every sufficiently small closed target loop returns the same full germ.
If the incoming germs vanish on the complex reference wall, their zero
restrictions continue through this contact. This does not pay any later
complex-cycle transport or imply a global return-preservation theorem.

## 2. Analyticity of the ACTUAL source patch is paid by visibility

By H2, the actual u_K is defined in a full real neighborhood of v_*. Its
Dirichlet trace on W is zero, by continuity from the legitimate common
exterior. Its gradient is normal to W, and the normal derivative equals
the actual gamma_D. Choose a constant phase alpha, |alpha|=1, with
alpha gamma_D(v_*)=a0>0. Define in a full complex neighborhood

    F(v)=[alpha u_K(v)+bar(alpha)u_K^sharp(v)]/2.

Both complete germs are defined before restriction. F is real on real
points, vanishes on W, and has gradient a0 nu_D(v_*) there. In orthonormal
real coordinates x=(x1,x2,x3) centered at v_*, with e1=nu_D(v_*), the
holomorphic implicit theorem gives F=0 as x1=g(x2,x3). The given smooth W
coincides with this graph on a smaller neighborhood, by the real implicit
theorem and equal dimension. Thus THIS part of D is analytic because it is
a regular zero patch of an actual field defined on both sides. No analytic
regularity theorem for an arbitrary smooth D is used.

Write V(s,t)=v_*+g(s,t)e1+s e2+t e3. On real parameters the orientation
is chosen to agree with nu_D. The vector surface element is

    n_form=partial_s V cross partial_t V=(1,-g_s,-g_t)

in these oriented coordinates. The ACTUAL normal density times surface
measure has the holomorphic continuation

    gamma_D dS = G(s,t) ds dt,
    G=grad u_K(V).n_form.                            (VC1)

This is the two-variable density itself, including its surface Jacobian,
not a freely chosen continuation of point values. It equals the real
physical density by the actual comparison in H2. Coordinate changes
transform G ds wedge dt as a holomorphic 2-form with the corresponding
orientation and determinant. Normal derivatives of the plane and kernel
are transported with the SAME n_form. No smooth cutoff replaces G.

## 3. Concrete physical bounds for that analytic chart and density

Let d=dist(v_*,Gamma_K)>0 and r=d/8. For real w in Gamma_K and ||h||<r,

    |q_w(v_*+h)-|v_*-w|^2|/|v_*-w|^2<17/64.

Thus these reference source kernels have a common physical root on the
full ball B(v_*,r), with lower bound m=sqrt(47)d/8 and upper bound
M=|v_*|+1+r. Their absolute value is at most C0=exp(kappa M)/(4pi m),
and their source gradient is at most C1=C0(kappa+1/m)M/m. Both signs obey
the same estimate. The fixed real positive reference problem pays
N_K=||gamma_K||H^(-1/2), as explicitly in packets 001-002. Hence

    |u_K|,|u_K^sharp|<=A
       :=exp(kappa r)+N_K sqrt(area(Gamma_K))sqrt(C0^2+C1^2)       (VC2)

on that full ball. This is an actual known-problem bound, not an unknown
analytic density norm. It retains all reference sources and modes.

For an explicit way to choose the implicit chart, pass to a concentric
polydisk inside B(v_*,r). Cauchy bounds from (VC2) provide constants C_j
for every order j; for example a deliberately loose second-derivative
operator bound C_2=1000 A/r^2 suffices on B(v_*,r/4). One may choose a
parameter size

    b<=min(r/(64sqrt(3)),a0/(64 C_2)).                (VC3)

On the resulting coordinate box, |partial_1 F-a0|<a0/4 and
|F(0,s,t)|<=C_2(|s|^2+|t|^2)/2. The contraction
x1 -> x1-F(x1,s,t)/a0 maps the x1 disk to itself and has derivative less
than 1/4 after reducing b if necessary by these same displayed bounds.
This proves a holomorphic g on the entire parameter bidisk; its derivatives
are bounded by differentiating F(g,s,t)=0 and the lower bound for F_1.
In particular |grad g| can be kept below 1/4. The Cauchy first derivative
bound for u_K and this graph bound give a finite explicit bound for G in
(VC1). All inputs are d, the actual nonzero a0, the fixed positive-problem
N_K, kappa and the real reference geometry. There is no unarchived analytic
boundary source and no assumed continued-density norm.

The later construction may shrink b and the target radius. Each shrink is
specified by the nonzero source derivative and compact separation margins
below, all actual geometry on this paid chart. No assertion of a uniform
radius over all competitors or contacts is made.

## 4. The source divisor is a complex submersion at this real contact

At incidence,

    |v_*-R|=|I|,  (v_*-R).I=0.

The complex source differential of q on the complexified real tangent
plane cannot vanish. If it vanished, both v_*-R and I would be real
multiples of the same real normal, contrary to the nonzero orthogonality.
Thus after a real linear change of the two source parameters, at least one
complex derivative, say

    a1=|partial_s q_{V(s,t)}(y_*)|_(0,0)>0,           (VC4)

is nonzero. This is not chi(y_*) and not a source characteristic point.
The first contact can have real rank one while its COMPLEX source
differential is nonzero; these are different assertions.

Shrink the paid source bidisk and a target ball so that the s derivative
stays within a1/4 of its value at the center. Such sizes follow from Cauchy
bounds on the explicitly analytic polynomial composition q_y(V(s,t)),
using (VC2)-(VC3). Let M_q bound its first y derivatives there. They are
bounded by 2||y-V||, with graph bounds already paid. A target radius can
also be required to obey epsilon<=a1 b1/[64(M_q+1)], where b1 is the
shrunk source-coordinate radius. Quantitative implicit contraction then
gives a holomorphic near-identity map H_y on a smaller source bidisk:

    q_y(V(H_y(s,t)))=q_(y0)(V(s,t)),
    (H_y)_2=t,  H_(y0)=identity.                     (VC5)

Here y0=y(t0), t0<t_* is sufficiently close that y0 belongs to the target
ball about y_*. The displacement and first source derivatives of H_y-id
are bounded by the same implicit estimates, proportional to |y-y0|/a1.
The initial minimum of |q_(y0)| on the real patch is positive by H1.

Crucially, the radius of existence for H_y is determined by the nonzero
SOURCE derivative a1 and the analytic chart, not by that small initial
minimum of |q|. Thus t0 can be chosen close enough that the target ball
still contains y_* and points on both sides of the contact.

## 5. Transport the complete source patch, with its boundary fixed

Because v_* is the only incidence at y_*, choose a real coordinate disk W0
inside the paid chart and a smaller disk W1 containing v_*. The source
complement Gamma_D\W1 and the annular transition region have a positive
minimum of |q_(y*)|. Fix a smooth real cutoff chi on W0 equal to one on W1
and zero near the boundary of W0. This cutoff is used ONLY to specify an
ISOTOPY of the source chain. It is never multiplied into or substituted
for the analytic density.

For the real parameters (s,t) of W0, set

    T_y(s,t)=(s,t)+chi(s,t)[H_y(s,t)-(s,t)].          (VC6)

Shrink the target ball so that T_y is a C1-small embedding, lies in the
paid source bidisk and equals the identity near the patch boundary. On W1,
(VC5) preserves the nonzero initial q exactly. On the transition annulus,
q remains nonzero by its positive compact separation margin and the
explicit displacement estimate. On the entire unmodified source complement,
q remains nonzero by the same compact margin. These restrictions can all
be enforced by taking epsilon below the minimum of the corresponding
margin divided by its polynomial variation bound. They are geometric
inequalities, with no analytic norm of unknown data.

Choose the square root on this transported family to match the incoming
actual root at y0. The target ball is simply connected and every transported
q is nonzero, so this choice exists smoothly in the real source parameters
and holomorphically in y. On the patch boundary it matches the unchanged
source complement. A typical single-layer patch contribution is EXACTLY

    integral_(W0) T_y^*[ Phi_+(y-V(s,t)) G(s,t) ds wedge dt ].     (VC7)

The determinant from differentiating T_y is retained in this pullback.
All terms are holomorphic in y, since T_y is holomorphic in y for every
fixed real source parameter. The real cutoff in (VC6) does not change
that fact. Uniform compact bounds justify differentiating the integral.
The unchanged complement is target-holomorphic by its source gap. Hence
(VC7) plus that ENTIRE complement defines a full three-variable germ on
the target ball.

For a direct norm payment, let eta0>0 be the minimum of the initial |q|
on W1 and let eta_out>0 be half the separated-complement minimum after
the above variation estimate. Put eta=min(eta0,eta_out). Let M_dist bound
||y-V(T_y(s,t))||, J_T bound the actual pullback determinant, and G_max
be the bound obtained from (VC1)-(VC3). Then the absolute patch contribution
is bounded by

    area_parameter(W0) J_T G_max
                        exp(kappa M_dist)/(4pi sqrt(eta)).       (VC8)

The unchanged smooth real-source complement is bounded by its actual L1
density times the analogous kernel bound. That density is finite by the
fixed real positive problem and its smooth trace estimates. Alternatively
one may use a fixed smooth partition only for estimating its real Sobolev
norm, not as a replacement for analytic density in the transported patch.
All target derivatives follow by Cauchy bounds on smaller full balls.

## 6. Both Green terms, orientations and the exact local return

Transport the two physical source forms from

    s=-D_+p-S_+(gamma_D-partial_nu p)

using the SAME T_y, orientation, root and source chart. The holomorphic
conormal form n_form is used in D_+p and S_+partial_nu p; the actual density
form is (VC1). Their unchanged complements retain the actual entire wall.
The full incoming-germ identification is paid by the Stokes argument below, not merely by equality of values at y0.
The exterior whole-plane identity D_+p-S_+partial_nu p=0 therefore extends
as the zero holomorphic germ on this target ball. Only after this check can
the continued field be written as p minus the transported (VC7) integral
and its unchanged complement. No double-layer jump or artificial boundary
source is omitted: T_y is the identity near the patch edge, so both chains
have exactly the same oriented boundary and rejoin the unchanged wall.

The reflected actual germ is treated in the same full-variable way. The
source form for bar(gamma_D) is the full reflection of (VC1) on the real
analytic chart; it is holomorphic on the same paid source neighborhood,
with a finite bound from u_K^sharp. Its initial kernel is Phi_-, and the
same source deformation and square-root lifting apply. Neither incident
plane phase is replaced.

The resulting full fields are HOLomorphic on a ball containing y_*. Thus
their exact local return around any loop contained in that ball is the
identity. In source-period language, the transported cycle (including its
root sheet) and the initial cycle have zero paired return difference for
the actual source form in (VC7), for these small loops. This is a paid local
statement about the actual density, not the assertion that all global
periods vanish. It is also not packet 001's distant root-reversal loop.

If the incoming restrictions u_D(Y(z)) and u_D^sharp(Y(z)) vanish, the
holomorphic identity theorem now propagates those zeros through z=t_*.
The construction uses FULL germs and the actual two-variable source form;
no conclusion is drawn from scalar curve continuation alone.

## 7. Hostile checks and the precise remaining boundary

1. The construction does NOT remove an arbitrary isolated TRANSVERSE
   intersection at a fixed target in an arbitrarily small collar. H1 gives
   a source-free precontact cycle and H1-H2 confine the first contact inside
   one paid analytic patch. The transition annulus stays separated. A
   stable transverse intersection already present in every nearby target
   would violate this starting hypothesis. The paired contact is transported
   with its history; a new real cycle is not chosen at the endpoint.

2. The cutoff affects only the isotopy, never the density. The complete
   pulled-back 2-form, its Jacobian, both plane terms, and its oriented
   matching to the source complement are explicit. This is not continuing
   a smooth cutoff as if it were holomorphic data.

3. Gamma_D is not assumed globally analytic. Actual analyticity at this
   one patch is derived from the visible actual reference field and its
   nonzero normal trace. The bound (VC2) is available because v_* is a real
   point of OPEN G_K, a positive distance from its actual source wall.
   Contacts hidden inside K, contacts on Gamma_K, or contacts where the
   actual gamma_D vanishes are not paid by this argument.

4. After this step the source cycle is deformed. A subsequent contact must
   be analyzed for that ACTUAL deformed cycle and the actual transported
   density, including chart transitions and possible complex source critical
   points. One cannot reset to the real wall, presume a common compact
   collar forever, or reuse first-contact geometry without new bounds.

5. If the first contact set is not isolated, the separated single-patch
   construction above has not been proved. Finite multiple contacts would
   require disjoint paid patches and all their margin estimates; that
   extension is not silently included.

First open arrow: this one paid local actual-source transport -> controlled
continuation through all necessary incidences or an alternative exclusion
of the original complete zero wall, including strictly nested and hidden
cases. That arrow remains open. The present local candidate is AUTHOR_RESEARCH
and has not been submitted for independent review.


## Required full-germ identification and source correlation
# Hostile audit of journal 007: pay the germ identification

AUTHOR_RESEARCH, not a native review. Preserve journal 007's original bytes.

The local contour construction needs more than equality of its value at
y0. Journal 007 section 6 did not explicitly justify equality of the FULL
incoming germ after a y-dependent deformation. That omitted arrow must be
paid before the local candidate is treated as complete. The payment is as
follows.

For y sufficiently near y0, the original full real source cycle has a
uniform positive q-gap, and T_y-id is small. The straight isotopy

    T_(y,s)(t)=t+s chi(t)[H_y(t)-t],  0<=s<=1,

keeps the whole deformed source patch inside the paid analytic chart and
away from the kernel divisor. It is the identity near the patch boundary.
The actual source density form G(t) dt1 wedge dt2 is holomorphic in TWO
variables. For fixed y, the rooted kernel times that form is a holomorphic
2-form on a complex surface (or its lifted square-root cover), hence its
source exterior derivative is zero. The same is true for EACH of the two
complete Green forms: their conormal surface factors are holomorphic and
their kernel and source derivatives are holomorphic off the divisor.

Apply Stokes to the actual three-real-dimensional isotopy chain, with its
compatible lifted root. Its side boundary contributes zero because the
isotopy is fixed near the patch edge. Therefore the transported and fixed
source integrals agree for every y in a FULL complex neighborhood of y0,
not merely at y0. Their unchanged complements also agree. This proves the
required equality of full germs. Holomorphy on the larger target ball then
gives the claimed continuation through y_* and its trivial local return.

This use of a smooth cutoff is legitimate only in the ISOTOPY. The analytic
2-form is never replaced by a cutoff density. Its Jacobian is pulled back
in full. This distinction is essential; a cutoff inserted into the density
would not in general give a closed holomorphic source form and the above
Stokes argument would fail.

Also make explicit that u_K(V(t))=0 on the whole paid complex source patch:
it vanishes for both independent real source parameters by visibility and
the actual boundary condition, then twice applying the identity theorem
gives the complex identity. Thus G is the actual correlated Cauchy density
on the complex zero patch, not just an arbitrary holomorphic extension.

The coherent LOCAL_CONTACT_PROOF_WORKING.md includes these points. No
frozen review packet is modified and no new review is requested.
