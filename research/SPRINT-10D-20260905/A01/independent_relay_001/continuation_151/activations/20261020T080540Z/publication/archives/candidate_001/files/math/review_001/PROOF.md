# Proof of the restricted statement

This proof is self-contained relative to the two supplied complete
immutable dependency bodies. Their consumed assertions are recalled
below. Coordinator notes006/007 are not premises; their overbroad
one-variable interpretation is expressly excluded.

## 1. Precisely consumed old input

The physical foundation in review004, included also in review007, gives
the actual two-phase Helmholtz fields in the real exterior of D and
their actual analytic germs. With nu_D outward and
gamma_sigma=partial_nu_D U_sigma,

    U_sigma-p_sigma
      =-D_sigma p_sigma-S_sigma gamma_sigma
                      +S_sigma partial_nu_D p_sigma,
    D_sigma p_sigma-S_sigma partial_nu_D p_sigma=0

on the original exterior germ. Thus U_sigma=p_sigma-S_sigma gamma_sigma
there. The second equality is an exterior plane compensation; its raw
interior evaluation is -p_sigma, not zero. No new illumination or
arbitrary density is substituted.

Review007 lines2743--2976 supply the full eta form in the statement,
its closedness off q=0, the physical wall calibration, the entire
compact F_tau(W) with compatible actual fields, and a positive old
source buffer. Review004's complete inline source closure pays the
leaf and Goursat/Hartogs input used there. Review007 lines3604--3740
pay the entire N initial homotopies and their field labels; lines
3742--3867 fix B/O and the complete residual disk and boundary.

Only these INITIAL field-domain assertions are used for constructing
the new period atlas. The old full-I B/O theorem is not applied to the
inner disk. All dependency text, including the inline ancestors, is
supplied in this packet; exact immutable bindings are separate.

Let O denote the compatible old neighborhoods of the specific compact
source families being used. This is not an assertion that every
projection of the complete old atlas is globally single-valued.
All new charts below are restrictions of these already matched labels.

## 2. Real Cauchy jump and complete nearby-wall cycle

With the given sign of Phi, (Delta+kappa^2)Phi=-delta at the pole.
For a real bounded fluid region, Green's formula for
eta=Phi grad U-U grad Phi therefore has boundary integral +U at a
target in that region, and zero if the target is outside it.

The real shell W and the walls are separated from Dbar. Their real
gradients do not vanish: P is strictly convex on R^3 and its only
real critical point is the origin, inside every level in question.
Compactness permits epsilon>0 so W_epsilon is still in the fluid,
all its levels are regular and surround D, and its complex physical
collar is paid. It can be decreased later without changing any
original object.

For a target exterior to Gamma_a, Green on the real shell between
D and Gamma_a gives

    C_sigma,a=integral_Gamma_a eta_sigma
             =S_sigma gamma_sigma=p_sigma-U_sigma.       (2.1)

For a fluid target inside Gamma_a, the same shell contains the
evaluation pole, so C_sigma,a-S_sigma gamma_sigma=U_sigma and

    C_sigma,a=p_sigma.                                    (2.2)

These statements are first made at real targets with positive distance
roots. For a point on any original Gamma_mu, the complete surfaces
Gamma_{mu-epsilon} and Gamma_{mu+epsilon} are separated from the target.
Subtracting their evaluations using(2.1)--(2.2) gives

    integral_(Gamma_{mu-epsilon}-Gamma_{mu+epsilon})
        eta_sigma=U_sigma.                               (2.3)

The strict kernel gaps give complex target balls with continued
positive roots. The real-open identity extends holomorphically.
Every mu and every real rim point is included by compactness.
Equations(2.1)--(2.2) also give the exact continued germ jump
C_int-C_ext=U on this actual fluid collar. No spectral inverse is used.
The corrected exterior germ is p-U, so p minus any U-representing
period retains the full exterior Cauchy branch and its plane.
Both Green terms occur on every auxiliary wall.

## 3. The actual soft-shell cycles and a uniform kernel estimate

The old compact F_tau(W) lies in O with positive source clearance.
The real function theta_e is smooth near W because X* is separated
from W. After decreasing epsilon, F_tau(W_epsilon) lies in the same
paid field neighborhoods for every tau. This follows from uniform
continuity on a fixed compact neighborhood and the positive old
clearance, not from an unknown field beyond it.

Put h_e(u)=(u+sqrt(u^2+e^2))/2. For u<=b,

    0<h_e'(u)<=(1+b/sqrt(b^2+e^2))/2=:L<1.

Since distance from X* is 1-Lipschitz,
|theta_e(S)-theta_e(X)|<=L|S-X| for real S,X. Consequently

    Re[(F_tau(S)-F_tau(X))^2]
       =|S-X|^2-tau^2|theta_e(S)-theta_e(X)|^2
       >=(1-L^2)|S-X|^2.                                (3.1)

Take the oriented complete cycle
C_tau=F_tau(Gamma_{-epsilon})-F_tau(Gamma_{lambda+epsilon}).
For every X in the ORIGINAL W, let Z=F_tau(X).
The real distance a_0 from W to these two auxiliary boundaries is
positive. Thus q on the entire cycle has real part at least
m_q=(1-L^2)a_0^2>0, uniformly in X and tau.
Its root is the positive-real-part root, continued from tau=0.
There is no root reset and neither phase is interchanged.

If M is the maximum of |F_tau(S)-F_tau(X)| on the compact family,
choose r>0 with 2Mr+r^2<m_q/2. Each fixed cycle C_tau defines a
holomorphic Helmholtz period on B_C3(F_tau(X),r), since changing the
target changes q by at most 2M|Delta|+|Delta|^2. Derivatives under the
compact integral are legitimate on smaller balls with the same
nonzero margin. Both terms of eta use the actual ambient U and grad U
at the complex source, with the pulled-back volume form. Composing
only a real normal density with F_tau would not be this integral.

## 4. Evaluation of the complete soft-shell period

Delete a small real ball about X from W_epsilon and apply Stokes to
its F_tau image at the fixed target Z=F_tau(X). Away from X, (3.1)
keeps the continued root off zero. The complete Green form is closed:
its divergence is Phi Delta U-U Delta Phi=0, using the two Helmholtz
equations. Thus the outer period equals its small inner sphere period.

Let J_tau=I+i tau t(grad theta_e(X))^T. On that sphere

    F_tau(X+rho omega)-F_tau(X)
       =rho J_tau omega+O(rho^2).

The Phi grad U term is O(rho). The leading second term is
U_sigma(Z) times the flux of
Omega=i_w vol/(4pi(w.w)^(3/2)) over J_tau(S^2).
The remaining terms tend to zero by the uniform positive quadratic
margin in(3.1).

The form Omega is closed off q=0 because its divergence is
3/R^3-3(w.w)/R^5=0. The linear sphere homotopy J_s(S^2),
0<=s<=tau, has strictly positive real q by(3.1), with the original
root. Its flux equals the outward real-sphere flux, which is 1.
It follows that

    integral_C_tau eta_sigma(F_tau(X),S)
       =U_sigma(F_tau(X)).                              (4.1)

The sign is positive. This computation is independent of sigma because
both kernels have the same 1/(4pi R) leading singularity.

For fixed tau, F_tau is real analytic near W and its holomorphic
Jacobian is invertible there: det J_tau=1+i tau partial_t theta_e,
which is nonzero at real X. Its image of a real-open subset of W is
maximally totally real. A holomorphic difference vanishing there
vanishes on a complex neighborhood: compose with the local
holomorphic inverse and use the identity theorem successively in
the three real variables. Hence(4.1) is equality on a full-dimensional
open overlap. Boundary points of W are interior points of the
auxiliary thickening, so they are covered as well.

The whole unchanged soft cap uses tau=1. Every unchanged rim point
uses its actual height tau in[0,1] at its real Gamma_mu base. Thus
these are complete period representatives for all those points,
not only for a meridian. All mu use the same two bounding auxiliary
surfaces. Intermediate shell comparisons use their actual three-chain
and the same root. A patch subdivision retains the product boundary
F_1 patch-F_0 patch-swept(partial patch); shared sides cancel only with
the identical map, fields and root and opposite orientations.

## 5. Completion on N strips and the planar remainder

Let K_rem be the remaining compact portion of the whole initial
N inner-disk image, jointly over mu, including all transitions.
Its actual field neighborhoods are part of the consumed N theorem.
For each point c in K_rem choose a ball B(c,4r) contained in a
compatible old chart and the fixed affine real sphere

    S_c={c+r omega: omega in R^3, |omega|=1}.

Its whole real affine ball lies in that old complex chart. At target
c choose R=r. For |Z-c|<r/8,

    |q(Z,S)-r^2|<=2r|Z-c|+|Z-c|^2<r^2/2.

The complete two-term period has the continued near-one root and
equals U_sigma on this target ball. To verify it, use real Green on
the affine real ball (U may be complex-valued), then holomorphic
identity, or use the small-sphere computation of section4.

Choose finitely many of these r/8 balls covering K_rem. Together with
finitely many of the section4 target balls, they cover K_N,0 in full.
On every used overlap the two periods equal the already matched
actual fields on a complex open set. This pays the field labels;
global homology between these different representing cycles is not
claimed. The source spheres stay fixed in old charts. Their translated
future densities are not assumed known.

This completes the claimed finite initial period atlas for both
phases and every mu. It does not modify the original parametrized
inner disk, its rho=L/2 boundary, its R_mu^N root or its N connections.

## 6. Correct pullback levels of the full three-variable map

There are two different scalar square roots in theta_e:

    d^2=(b-h)^2+xi^2+eta^2,
    r_e^2=(b-d)^2+e^2.

Both have positive real values on the compact real source set.
Choose a sufficiently small complex neighborhood with their original
holomorphic branches. For every tau, F_tau is injective on the real
source set because its real part is X, and its Jacobian is invertible.
It has a holomorphic inverse on a sufficiently small neighborhood
of that compact set. For completeness, failure of uniform injectivity
on every shrinking neighborhood would give distinct pairs tending to
real points X,Y with F_tau(X)=F_tau(Y), after a compact subsequence
also in tau. Then X=Y, contradicting local inverse injectivity there.
Thus one can choose compatible inverse neighborhoods, uniformly in
the compact tau family, and shrink them inside O.

Define P_tau=P composed with F_tau^{-1}, with the original frame and
A translation. Each complete F_tau(Gamma_a) is on P_tau=-a.
At a real parameter point put g=tau grad theta_e, a=t.g,
n=grad_X P, N=|n|. Direct rank-one inversion gives

    J=I+i t g^T, det J=1+i a,
    n_tau=J^{-T}n=n-i g(n.t)/(1+i a).                    (6.1)

In particular the determinant is not generally one off axis.
The full soft map cannot be replaced by theta_e(h).

Let A_J=J^T J. Then
A_J=I-g g^T+i(t g^T+g t^T), with Hermitian real part I-g g^T.
Since |g|<1, this is positive definite. For real n,

    Re(n_tau.n_tau)
      =(A_J^{-1}n)^*(I-g g^T)(A_J^{-1}n)>0.              (6.2)

This uses Re_H A_J^{-1}=A_J^{-*}(Re_H A_J)A_J^{-1},
verified by multiplication. It also gives
Re(n_tau.n_tau)>=(1-L)/(1+L)|n_tau|^2.

## 7. Nondegenerate full-cap modulus bound

The stronger bound uses the right-cap geometry. Write
v=n.t, c=n.g, G=|g|^2, B_0=aN^2-vc. From(6.1),

    (1+i a)^2(n_tau.n_tau)
      =N^2(1-a^2)+2avc-Gv^2+2iB_0
      =C_0+2(i-a)B_0,
    C_0=N^2-Gv^2+a^2N^2>=N^2-v^2.

C_0 here is a temporary scalar, not the original terminal C0.
The distance from zero of this real affine line in the complex plane
is at least C_0/sqrt(1+a^2). Since |g|<=1 implies |a|<=1,

    |n_tau.n_tau|
      >=(N^2-v^2)/(1+a^2)^(3/2)
      >=(n_h^2+n_eta^2)/(2sqrt(2)).                     (7.1)

On h>=h_c, n_h>=g_c>0 and |n_tau|<=2N. Thus the ratio in
the statement follows. This is a modulus estimate for the actual
off-axis map, not the withdrawn axial real-part bound.

On the left wall portion h<=h_c, the consumed original left-sweep
bound has d>b by a positive gap, also on sufficiently close auxiliary
levels. Thus h_e'(b-d)<1/2, |g|<1/2, and(6.2) gives ratio at least
1/3. The complete closed walls consequently have a positive initial
nonnull ratio; their decomposition into right and left pieces adds
no source seam. Their full two-term integrals are unchanged.

The affine spheres in section5 lie on (S-c)^2=r^2. Their conormal
2(S-c) has bilinear square 4r^2!=0. This supplies their local
nonnull level charts without assigning a holomorphic level to N's
smooth cutoff surfaces themselves.

## 8. Horizontal inverse and complete local source motions

Let n be a nonzero complex conormal of one such analytic level and
w=S-Z. The Hermitian projection onto ker(n^T) is
Pi_n=I-conj(n)n^T/|n|^2. Set

    d_n^2=w^T Pi_n conj(w)
         =|w|^2-|w.conj(n)|^2/|n|^2.

When d_n>0, the displayed V in the statement has
n.V=0, w.V=w.Z', and |V|<=|w||Z'|/d_n.
For real n and nonreal null w=x+i y, x perpendicular y and
|x|=|y|=J. Projection on the real unit n gives
|w.n_hat|^2<=J^2, so d_n>=J and |V|<=sqrt(2)|Z'|.

For complex n put tau_n=|n.n|/|n|^2. Decompose w=c n+u,
with u Hermitian-orthogonal to n and |u|=d_n.
If t_0=d_n/|w|, the identity for w.w implies

    tau_n(1-t_0^2)
       <= |q|/|w|^2+2t_0+t_0^2.

When |q|/|w|^2<=tau_n/2, this gives
tau_n/2<=2t_0+(1+tau_n)t_0^2<=4t_0, since tau_n<=1.
Thus d_n>=tau_n|w|/8 and the stated bound follows.

Here is the scope of the actual local-flow assertion. Shrink a
neighborhood of the compact INITIAL cycles and target family so that
it is contained in the old field/inverse charts, w stays away from
zero, and tau_n>=tau_*>0. These choices are possible from the already
proved initial margins; no future source family is presumed compact.
Take a smooth cutoff equal to one for
|q|/|w|^2<=tau_*/4 and zero for |q|/|w|^2>=tau_*/2,
using the squared ratio to make the cutoff smooth at q=0.
Multiply V by it and set V=0 outside its support.
The resulting vector is smooth, tangent to the level and bounded by
8|Z'|/tau_*.

Ordinary local ODE existence on this compact smooth chart gives the
flow for a target path of sufficiently short length, explicitly
sufficient when (8/tau_*) length(Z) is less than a chosen smaller
source clearance. Also shorten the path to remain in the paid initial
target neighborhoods. The flow stays in the old field and level
charts. Its q never reaches zero: sufficiently near a hypothetical
first zero, the cutoff is one and dq/dB=2w.(V-Z')=0, while
w remains bounded away from zero. Equivalently the original positive
q margin persists after an additional shortness restriction.

Apply this one source vector to each WHOLE closed wall component,
including any patch boundaries. The swept three-chain has boundary
cycle_end-cycle_start; patch sides cancel with exactly the same maps,
fields and roots. The same applies separately to each affine sphere.
On a compact local stage q has a positive minimum. The bound
2M rho+rho^2<q_min/2 supplies fixed-target balls and a finite subdivision
of the target path on which the swept chains are root-free for the
entire balls. Stokes for eta then gives equality of the complete
period germs on the open overlaps. No cut or vanishing-cycle term
is discarded. Both phases use the same carried R.

This proves local source motion and open matching only inside the
specified initial paid neighborhoods. It does not sum such estimates
over the original I. Later source-chart exits, square-root branch
points, complex conormal degeneracies and required chart transitions
remain outside this assertion.

## 9. Original class and exact exclusions

The dependency's original complete identity is
Gamma_g=Z_out+Xi+partial J^- and integral_Xi eta=-U_sigma^G,
with a nonzero ambient germ despite its Q-zero restriction.
The N connection and B_old+J_0-J_lambda retain all mu comparisons.
Nothing in sections2--8 changes that class or uses these new
field-representing cycles as a replacement for its inner disk.

The known original complete interval is still [b,b+s_tr].
The local periods and motions just proved are tools on the old
initial domains. A finite future family over the entire K_in^tr,
with actual sources, lifted transitions, full open matches and
positive accumulated margins, is the first unpaid proposition.
Neither noncharacteristic initial conormals nor a correct independent
verdict on this packet would prove that proposition.
