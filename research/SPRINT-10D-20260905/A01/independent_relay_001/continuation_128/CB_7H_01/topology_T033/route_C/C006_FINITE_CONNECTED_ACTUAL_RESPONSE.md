# C006 — finite connected realization of the actual-source descent

AUTHOR_RESEARCH. Terminal verdict for the research assignment remains
CHECKPOINT. This is a complete AUTHOR derivation of a scoped finite-response
claim, not a CB counterexample, uniqueness proof, near-root or cumulative
correction theorem. No independent review or fresh service submission has
occurred. The construction deliberately records its poor strong-geometry cost.

## Statement

Fix the original k>0,d and p=exp(ik d.x). Let D_1,D_2 be any two lawful CB
materials, let F=F_1-F_2 be their complete actual far-field difference in the
exp(ikr)/(4pi r) convention, and suppose F is nonzero. Then there is a bounded
smooth connected material D_1^* obtained from D_1 by attaching one positive
ball through one positive-radius smooth solid neck, such that:

* its entire boundary and its own exterior are connected; its material
  diffeomorphism type is that of D_1, so SC is preserved when initially present;
* the ACTUAL same-p responses satisfy
  ||F_(D_1^*)-F_2||_L2(S2)^2 < ||F_1-F_2||_L2(S2)^2;
* any previously selected small closed-ball witness of D_1!=D_2 can be kept
  as a witness; in particular this is not a diagonal substitution D_1^*=D_2;
* arbitrarily small added volume and arbitrarily small C^m changes of the
  complete first far field (for any prescribed finite m) are possible.

This is an existence statement for a finite, smooth, positive-thickness
competitor at each step. It supplies no fixed relative decrease, bounded
support over repeated steps, uniform reach, strong C^m geometry bound,
computable numerical certificate, or exact equality endpoint. It is not a
small normal-graph theorem. Its main content here is closing D002's detached
ball to a WHOLE connected material while retaining actual errors and sources.

## 1. Actual source-specific sign

Put D=D_1, U=U_D[p]. For auxiliary mathematical forward solutions on this
same D define

    Z(x)=int_S2 conjugate(F(theta)) U_D(x;-theta) dtheta,
    a(x)=Re(U(x)Z(x)).

The auxiliary solutions are determined responses, not incident controls.
All x here lie in the actual G_D. Let H be the entire Herglotz integral with
incident exp(-ik theta.x) and these fixed coefficients; then Z=H+outgoing.
For x=r omega outside a sphere containing BOTH materials, stationary phase
(or integration by parts twice in the latitude average) gives

    Z(r omega)=r^-1[e^(ikr)A(omega)+e^(-ikr)B(omega)]+O(r^-2),
    B=-2pi/(ik) conjugate(F(omega)),
    A=2pi/(ik) conjugate(F(-omega))+F_Z(omega)/(4pi).

The outgoing response F_Z of the SAME D is included. Choose omega with
F(omega)!=0 and gamma=d.omega outside {-1,0,1}. Continuity and the empty
interior of the forbidden latitude sets permit this choice. Then

    r a(r omega)=T(r)+O(r^-1),
    T=Re[A e^(ikr(1+gamma))+B e^(ikr(gamma-1))].

The two absolute frequencies are positive and distinct. T has Cesaro mean
zero, mean square s=(|A|^2+|B|^2)/2>0, and |T|<=M=|A|+|B|. If T>=-c
eventually for c<s/(2M), the zero mean would imply mean(T_+)=mean(T_-)<=c
and mean(T^2)<=2Mc<s, a contradiction. Applying the same argument to -T
gives both signs with fixed margins arbitrarily far out. The error preserves
the signs along appropriate sequences. In particular select a FIXED genuine
common-fluid point x_0, away from both solids and any protected witness, with

    a_0=Re(U(x_0)Z(x_0))>0.                              (9)

This is the source-specific D002 calculation, included here rather than
replaced by a sign-indefinite abstract bilinear form. Its constants and point
depend on the actual current response. There is no uniform radius or a_0.

## 2. Complete small-ball response at this fixed actual point

Let G_D(x,z) be the outgoing Dirichlet Green kernel in G_D, normalized by
(Delta+k^2)G_D=-delta and zero on all of partial D. On a fixed ball about
x_0 separated from D,

    G_D(x,z)=Phi(x-z)-W_D(x,z),

where W_D is smooth in both variables, being the actual outgoing correction
of the smooth boundary datum Phi(.-z). Bilinear Green's formula proves
G_D(x,z)=G_D(z,x). Applying it with a far-away source and the fixed forward
solver gives its COMPLETE far-field kernel

    F_G(theta,z)=U_D(z;-theta).                          (10)

For clarity, Phi(z-r theta)=e^(ikr)e^(-ik theta.z)/(4pi r)+O(r^-2) uniformly
on compact z sets; its D-wall correction is the same linear outgoing
correction. Symmetry of G_D then identifies its x-far-field with the resulting
unit coefficient plane response in z. This proves the normalization in (10).

Add the detached ball B_epsilon(x_0), initially only as an intermediate
physical object. Its field difference from U is

    w(x)=-int_partialB_epsilon G_D(x,z) mu(z) dS(z),
    int_partialB_epsilon G_D(y,z) mu(z)dS(z)=U(y) on partialB_epsilon.

Set y=x_0+epsilon xi, z=x_0+epsilon eta and
mu(x_0+epsilon eta)=epsilon^-1 sigma(eta). On the entire unit sphere this
becomes A_epsilon sigma=U(x_0+epsilon xi), where

    A_epsilon=S_(k epsilon)-epsilon W_epsilon,

S_z is the full Helmholtz single-layer operator with kernel
e^(iz|xi-eta|)/(4pi|xi-eta|), and W_epsilon is a uniformly smooth kernel
operator from the fixed W_D. There is no angular truncation.

Here is an explicit all-mode inverse estimate. In spherical harmonics S_0
has eigenvalues 1/(2l+1), hence is an isomorphism H^(-1/2)->H^(1/2).
The eigenvalues of S_z are i z j_l(z)h_l^(1)(z). With

    j_l(z)=z^l A_l(z)/(2l+1)!!,
    h_l^(1)(z)=-i(2l-1)!! z^(-l-1)e^(iz) B_l(z),

A_l is its convergent regular power series, A_l(0)=1, uniformly bounded
on each fixed small complex disk; for example its absolute series is bounded
by exp(|z|^2/2). The exact finite polynomial is

    B_l(z)=sum_(m=0)^l (-iz)^m/m! product_(h=0)^(m-1) 2(l-h)/(2l-h),

with B_0=1, so |B_l(z)|<=exp(|z|) and B_l(0)=1. Thus
(2l+1)i z j_l h_l=e^(iz)A_l B_l is uniformly bounded and equals one at zero.
Cauchy's estimate on a fixed disk gives

    sup_l |(2l+1)i z j_l(z)h_l^(1)(z)-1| <= C|z|.

Therefore ||S_0^-1(A_epsilon-S_0)||<=C_D,x0 epsilon in H^(-1/2). Choose
epsilon so this is <=1/2. The Neumann inverse is the exact full inverse;
all low and high angular modes are included. Smoothness of U then gives

    sigma=U(x_0)1+O(epsilon) in H^(-1/2)(S2),

because S_0 1=1. All constants are for the fixed actual D and point, not
uniform under later geometry changes. Substituting this into (10), whose
z and angular derivatives are uniformly smooth on this compact set, proves
for every fixed finite m

    delta F_epsilon(theta)
      =-4pi epsilon U(x_0)U_D(x_0;-theta)+R_epsilon(theta),
    ||R_epsilon||_C^m(S2)<=C_m epsilon^2.                 (11)

The layer has zero trace on D, correct trace -U on the entire sphere and is
outgoing; exterior uniqueness identifies it as the actual response. Its
density is determined by this solve. No coefficient has been installed as
an independently adjustable incident source.

## 3. A finite signed detached step, with the nonlinear norm term

For J=||F||^2, (11) gives

    J_epsilon-J = -8pi a_0 epsilon + E_epsilon,
    |E_epsilon|<=K epsilon^2.                           (12)

K includes the remainder paired with F, the squared full first-response
norm, and the cross/remainder squared terms. Choose a fixed positive epsilon
below all separation/inverse thresholds and with K epsilon<=4pi a_0.
Then J_epsilon<=J-4pi a_0 epsilon. The complete nonlinear detached response
has been compared, not only its derivative. epsilon can be decreased further.

The detached object is not CB and is not the final construction.

## 4. Attach the ball to the ACTUAL material, including both root patches

Choose a small closed-ball witness Q of D_1!=D_2. If Q lies inside D_1 and
outside D_2 it is automatically preserved by material addition. Otherwise
Q lies inside D_2 and outside closure(D_1), and the addition will avoid Q.
Such a witness exists for distinct smooth regular-open materials. Since
F!=0, D_1 and D_2 are distinct.

The connected exterior of D_1, with a compact ball Q removed when necessary,
still permits a path from an exposed D_1 boundary chart to the detached ball.
Removal of Q can be bypassed through a small spherical collar. Choose a
finite smooth embedded arc K transverse to the two endpoint walls, otherwise
in the fluid of D_1 union B_epsilon, and avoiding Q by a positive distance.
Self intersections are removable by small path perturbations in dimension
three. Require one short straight middle segment for explicit cost accounting.

For sufficiently small delta>0 add a solid delta tube along K and round its
two attachments outward in O(delta) neighborhoods, allowing O(delta) local
wall enlargement. Include all of D_1 and the ball. The resulting D_delta is
smooth, one-sided, bounded and connected. A single 1-handle joins D_1 to one
ball 0-handle; this is a boundary connected sum with a 3-ball, so D_delta is
diffeomorphic to D_1. Its boundary is connected and therefore so is its
exterior (the same collar homology argument as C096 Lemma2.1). Q is preserved
for small delta. Both root patches, the complete neck wall and the bulb wall
are physical Dirichlet walls of the new solve. No old-root trace is reused.

This differs in scope from the exact C068 F1 theorem: that theorem connects
new balls into ONE ADDED component and expressly leaves the old material
unjoined. Here the root is attached to D_1 itself. The following recovery
proof pays for that extra root; C068's historical verdict is not used.

## 5. Complete physical connection error

Use fixed length units with 0<delta<delta_0<1. Around the fixed arc K choose
a logarithmic cutoff chi_delta, zero for distance<=c delta and one for
distance>=sqrt(delta), with

    ||grad chi_delta||_L2 <= C_K/sqrt(|log delta|),
    ||1-chi_delta||_L2 ->0.

In a tube atlas the energy is bounded by
C length(K) int_delta^sqrt(delta) r^-1 dr / |log delta|^2.
Endpoint balls of radius O(sqrt(delta)) add only O(sqrt(delta)) energy.
The new outward root/ball collars are removed using cutoffs with derivative
O(delta^-1). The old DETACHED actual field u_0 vanishes on their original
walls and is O(distance) with bounded first derivatives for fixed epsilon.
Those collar errors are O(sqrt(delta)) in H1. This observation also handles
the attachment to D_1, not just the temporary ball.

Take a fixed enclosing sphere S_R around the whole finite construction. On
H=H1(B_R), use zero extensions through material and the spaces

    V_0={u in H:u=0 a.e. on D_1 union B_epsilon},
    V_delta={u in H:u=0 a.e. on D_delta} subset V_0.

The preceding cutoffs give an actual approximation w_delta in V_delta of
u_0 with ||w_delta-u_0||_H1<=C_epsilon,K/sqrt(|log delta|). Smooth density
up to the fixed original boundaries, followed by the same cutoffs and a
diagonal approximation, supplies strong recovery for EVERY element of V_0.
Thus no artificial condition on the limiting arc or on the original root
has been inserted.

The exact outgoing form is

    a(u,v)=int_B_R(grad u.grad bar(v)-k^2 u bar(v))
                 -<Lambda_out Tr u,Tr v>,
    ell(v)=<partial_r p-Lambda_out p,Tr v>.

Lambda_out retains the entire spherical spectrum
k h_l^(1)'(kR)/h_l^(1)(kR). The nonzero affine plane load ell is the SAME
for both spaces. Decompose a=a_0+K_c, where a_0 uses the Laplace decaying
DtN entries -(l+1)/R and is coercive on H, and K_c is compact. Compactness
uses Rellich in B_R and the all-mode difference O((l+1)^-1) in the outgoing
DtN. The exact outgoing form on V_0 is invertible by flux, complete Rellich
and connectedness of the detached exterior.

The inverses on V_delta are uniformly bounded for this FIXED epsilon,K as
delta->0. Otherwise normalized almost-null vectors have a weak limit in V_0;
strong recovery tests put it in the zero kernel. Compactness of K_c and
testing against the almost-null vectors then contradict coercivity of a_0.
Each finite smooth connected exterior itself has no outgoing null solution,
so Fredholm index zero gives the required actual solutions. No interior
resonance or angular mode was discarded.

The actual u_delta and u_0 satisfy the same load on V_delta. Hence

    a(u_delta-w_delta,v)=a(u_0-w_delta,v), v in V_delta,
    ||u_delta-u_0||_H1(B_R) <= C_epsilon,K/sqrt(|log delta|).       (13)

All fields here are actual, zero extended only for the variational argument.
On an outer collar their difference is outgoing and homogeneous. The full
sphere representation gives, for any fixed finite m,

    ||F_Ddelta-F_D1unionBall||_C^m(S2)
                    <= C_epsilon,K,m/sqrt(|log delta|).          (14)

This also retains every physical wall source: with nu directed into fluid,
(Delta+k^2)u_tilde=q delta_boundary distributionally. Applying this bounded
map H1->H^-1 to (13) controls the DIFFERENCE of the complete source
distributions, including both root patches and neck, rather than suppressing
those sources. No pointwise smallness of the new normals is claimed.

## 6. Choose a finite thickness and finish the scoped claim

Write e_delta=F_Ddelta-F_D1unionBall. The exact squared-residual difference is

    J_delta-J_epsilon
       =2 Re<F_epsilon,e_delta>+||e_delta||^2.

For ||e_delta||<=1 this is at most
(2||F_epsilon||+1) C_epsilon,K,0/sqrt(|log delta|).
Choose a strictly positive delta below the geometric and inverse thresholds
and so small that this upper bound is <=2pi a_0 epsilon. Equations (12)-(14)
then give

    J_delta <= J-2pi a_0 epsilon < J.                    (15)

D_1^*=D_delta is the promised finite lawful material. Every quantity in the
choice is tied to the actual background and its fixed point/arc, not a free
source. The positive step is an exact existence choice, not a numerical root.

The added volume is bounded by constants times
epsilon^3+epsilon^2 delta+length(K)delta^2+delta^3. By first reducing epsilon
and then delta, it can be made arbitrarily small. The complete C^m far-field
change tends to zero by (11),(14). The protected witness remains, proving
the claimed non-diagonal property.

## 7. Strong cost and first unproved endpoint arrow

A sufficient selection from (14) is

    |log delta| >= [(2||F_epsilon||+1)C_epsilon,K,0 /
                                      (2pi a_0 epsilon)]^2,

after the fixed thresholds. This is a SUFFICIENT proof cost, not an optimal
or unavoidable lower bound on tube thickness. The selected construction has
reach<=delta and a principal curvature 1/delta on its exact straight neck
segment. Its strong curvature cost can therefore be enormous. Its Hausdorff
distance from D_1 need not be small, because x_0 may be arbitrarily remote.
All constants, inverse thresholds, a_0 and K change after every step.

The FIRST unproved endpoint arrow is a nonsummable amount of residual gain
with a bounded support/reach/strong-regularity budget and protected distinctness
for the recomputed actual sources. Repeating (15) with summable gains can
stall at positive residual. Letting delta tend to zero is not a legal limiting
material. No near-root or exact pair follows from (15).

## Scope and provenance

D002 was read fully and its source-specific sign proof is reproduced above.
C068 continuation_002 SUBMITTED_STATEMENT_REQ2.md was read fully. From its
121257-byte SUBMITTED_PROOF_REQ2.md, lines1-84 (the full F1-F3 main proof) and
964-end (the complete displayed outgoing foundation) were read fully; the
large intervening appended chains remain PARTIAL/UNREAD and are not premises.
The cutoff and compact-form arguments used here are explicitly reconstructed.
The old theorem concerns an added component only; the attached-root recovery
and the full-far-field objective here are author extensions, without inherited
acceptance. Small-ball response and logarithmic capacity are classical tools;
no worldwide novelty is claimed. No numerical calculation, optimization,
Lean, model test or service operation was performed.
