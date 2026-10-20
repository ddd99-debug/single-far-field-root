# Corrected pullback level of the unchanged full soft graph

AUTHOR_RESEARCH. This continues the same corrected Cauchy-transfer test
after coordinator notes006 and007. Both notes were read in full and are
unaccepted proposals. No object, role, clock, old source width or target
interval is changed. The initial cycles constructed in0006 are retained.

## 1. Off-axis correction needed before applying the proposed matrix

The fixed soft graph is the actual SRC_004 lines2873--2878 map, in the
original real orthonormal coordinates X=(h,xi,eta):

    d(X)=sqrt((b-h)^2+xi^2+eta^2),
    theta_e(X)=(b-d(X)+sqrt((b-d(X))^2+e^2))/2,
    F_e(X)=X+i theta_e(X)t.

Only on xi=eta=0, h<b, does theta_e reduce to
(h+sqrt(h^2+e^2))/2. It does not have that one-variable form on an
open off-axis cap patch. The coordinator's triangular matrix with
determinant one is valid for that axial restriction/one-variable model;
applying it unchanged to the complete cap would change the source map.

The proposed pullback IDEA does apply to the actual map. In local
holomorphic inverse charts of F_e define

    P_e(S)=P(A+F_e^{-1}(S)).

Here the coordinate frame and A translation are understood in P.
The complete source F_e(Gamma_a) is then on P_e=-a, not P=-a.
This repairs the level mismatch identified in0006 section7.

## 2. Correct matrix and initial noncharacteristic margin

At a real parameter X, put g=grad theta_e(X), a=g.t and
n=grad_X P(A+X), all real. The actual Jacobian and conormal are

    J=I+i t g^T,               det J=1+i a,
    J^{-1}=I-i t g^T/(1+i a),
    n_e=J^{-T}n=n-i g(n.t)/(1+i a).                      (1)

The original finite-e bound gives |g|<=L_e<1. Therefore

    A_J=J^T J=I-g g^T+i(t g^T+g t^T),
    Re_H A_J=I-g g^T>0.

For real n, writing chi_e=n_e.n_e=n^T A_J^{-1}n, the exact inverse
identity is

    Re chi_e
      =(A_J^{-1}n)^*(I-g g^T)(A_J^{-1}n)>0.              (2)

Indeed Re_H(A_J^{-1})=A_J^{-*}(Re_H A_J)A_J^{-1}.
This is elementary matrix algebra, not a theorem about continuation.
For example, (2) implies the uniform finite-e estimate

    Re chi_e >= (1-L_e)/(1+L_e) |n_e|^2.

Thus every point of each COMPLETE initial soft-wall cycle has a
nonnull complex conormal. Nonzero null incidence w cannot be
proportional to n_e. The initial tangent horizontal inverse exists.

## 3. Use the right-cap normal instead of a degenerating generic bound

For the full off-axis graph, Re chi_e>=n_h^2 is not the displayed
one-variable matrix identity. There is, however, a stronger correct
nondegenerate bound for its MODULUS, sufficient for the horizontal
system. It uses precisely the original positive right-cap normal.

Set N=|n|, v=n.t, c=n.g, G=|g|^2, and B_0=a N^2-v c.
Multiplying (1)'s bilinear square by (1+i a)^2 gives

    (1+i a)^2 chi_e
       =N^2(1-a^2)+2a v c-Gv^2+2i B_0
       =C_0+2(i-a)B_0,
    C_0=N^2-Gv^2+a^2 N^2.

Here C_0 is a local algebraic symbol, not the original terminal
direction constant C0. Since G<=1,

    C_0>=N^2-v^2=n_h^2+n_eta^2.

For real B_0 the distance of C_0+2(i-a)B_0 from zero is at least
C_0/sqrt(1+a^2). Hence

    |chi_e| >= C_0/(1+a^2)^(3/2)
             >= (n_h^2+n_eta^2)/(2 sqrt(2)).             (3)

On the unchanged right cap h>=h_c,

    n_h=4(r+h)^3+2(r+h)>=g_c=4(r+h_c)^3+2(r+h_c)>0.

Also |n_e|<=2N by (1), because |1+i a|>=1.
If N_max is the actual finite maximum of |grad P| on the compact
auxiliary real wall family, then the complete right-cap portion has

    |chi_e|/|n_e|^2 >= g_c^2/(8 sqrt(2) N_max^2)>0.      (4)

This does NOT degenerate with the finite softening e and still holds
algebraically at |g|=1. It is the appropriate full-patch replacement
for the coordinator's sharper axial Re chi_e>=g_c^2 estimate.
No convexity or analyticity of D is involved.

For the left portion h<=h_c, the original E6/left-sweep estimate gives
d>b by a uniform positive gap on the two walls and their shell.
The auxiliary levels can be chosen close enough to retain that gap.
There theta'_e(b-d)<1/2, so |g|<1/2 and (2) gives

    |chi_e|/|n_e|^2 >= 1/3.

Combining this with (4) gives a positive nondegenerate initial angle
margin on the ENTIRE closed soft walls. The artificial decomposition
at h=h_c introduces no cut in the actual source cycle; both sides use
the same F_e, actual fields and kernel root.

For a rim parameter tau, replace g by tau g and use F_tau. The same
calculation and right/left bounds apply to each complete C_tau cycle
in0006. The rim itself is still treated through that family, not as
one holomorphic P_e hypersurface with a variable cutoff.

## 4. What this now pays for the actual period representatives

The full cycles C_tau of0006 section3, including both auxiliary walls,
are actual cycles on their respective pullback levels of F_tau.
Their period is U_sigma near every unchanged cap and rim point.
Their initial kernel margins, roots, source fields and both Green
terms have already been proved there. Thus the pullback correction
does repair the particular initial level-cycle mismatch; that earlier
unpaid substep is not repeated as if the repair had failed.

For a fixed tau and one of these cycles, the horizontal formula

    V=(w.Z') Pi_{n_e} conj(w)/(w^T Pi_{n_e} conj(w)),
    Pi_{n_e}=I-conj(n_e)n_e^T/|n_e|^2

can be used near null incidence in an actual inverse-chart
neighborhood. The initial compact lower bound (4), together with the
left bound, supplies a weaker positive bound on a sufficiently small
complex thickening. The near-null estimate in0006 then controls |V|
by a finite multiple of |Z'|, uniformly on these complete initial
cycles. This is a genuine local source motion of actual complete
periods, not only a center-point calculation.

For the N cutoff strips, normalization/relocation tracks and planar
remainder, keep the separate fixed affine spheres from0006 section4.
They lie in actual old charts and already give complete local period
representatives. Each such sphere is contained in the holomorphic
quadric (S-c_j)^2=r_j^2 with conormal 2(S-c_j) and bilinear square
4r_j^2!=0. Their initial horizontal margins are therefore also paid
locally. No analytic level is assigned to an arbitrary smooth N
cutoff. The initial field-period atlas covers the entire disk, with
all mu, and its overlaps equal the old actual fields on open sets.

These local motions yield only a positive initial interval whose size
depends on the paid cycle/chart margins. They do not identify that
interval with the old complete-class interval or prove it is larger.

## 5. Both square roots and inverse-chart boundaries remain

The exact complexification of theta_e uses the prescribed branches of

    d^2=(b-h)^2+xi^2+eta^2,
    r_e^2=(b-d)^2+e^2,
    theta_e=(b-d+r_e)/2.

Its initial branch domains are fixed by positive real d and r_e.
The loci d=0, r_e=0 and possible inverse-chart failure of F_e have
not disappeared. The latter is tested by det J=1+i theta_xi
where that formula is defined, not by the axial determinant one.

One can see concretely why an arbitrary large analytic neighborhood
cannot be assumed. At a real transition point with d=b, a complex
radial parameter X(z)=X*+(b+z)u, |u|=1, gives d=b+z near z=0 and
r_e^2=z^2+e^2. Its parameter branch points are z=+/-i e.
These are branch points of this parametrization, NOT automatically
singularities of the actual field or even of the image soft level.
Changing to a regular lifted/image chart may pass some of them.
Such a change must retain both root labels and the complete cycles;
it is not licensed by the original local inverse formula alone.

The actual old atlas, including the hard graph and its soft-to-hard
interpolation, remains available at every such proposed crossing.
Where that atlas gives U, a square-root chart failure is not a
physical obstruction. Conversely its existence does not exhibit the
required whole lifted source-cycle transition across the chart failure.

## 6. The accumulated budget is still a full-history obligation

Let tau_* be a lower bound for |n_e.n_e|/|n_e|^2 on a PAID complex
source stage, and let rho_stage be its actual clearance within the
old labelled source atlas AND the chosen lifted level/inverse charts.
Near null incidence the explicit local vector gives the sufficient
stage condition

    (8/tau_*) integral_stage |Z'(B)| dB < rho_stage.      (5)

For the prescribed target translation the full length is the fixed

    integral_I sqrt(1+|x'(B)|^2) dB,
    I=[b,b+2R_g],

independent of the disk parameter and mu. The right-cap calculation
improves tau_* at the INITIAL real-parameter cycles. It does not bound
tau_* or rho_stage on every later complex deformed cycle.

There is no proved inequality comparing the full integral with those
available clearances, and no constructed finite chain of source stages
through the complete old atlas that replaces a single inequality.
The initial cycles are compact; the as-yet unconstructed future source
family is not a paid compact set to which compactness can be applied.
The small fixed spheres on the N patches have the same remaining
budget issue: moving their sources needs the actual full old chart
inclusions, not merely their nonnull quadric normals.

Thus this correction improves the initial-cycle construction and its
normal-angle control. It has not yet produced a new field domain or a
strictly enlarged complete-Xi interval. In particular, neither a
small inverse-chart budget failure nor a parameter square-root branch
is being called a failure of all original-domain continuation.

## 7. Decision and unchanged first open arrow

The concrete level mismatch of0006 is repaired for the actual soft
cycles using the FULL pullback map, with a nondegenerate right-cap
margin and separate complete representatives for the other patches.
The first unpaid line is now the integrated, labelled, whole-cycle
continuation through the fixed full history using the complete old
atlas, including any required lifted-chart transitions and jumps.

The actual Cauchy compatibility has paid the initial period and open
matches. No line here turns the Q-zero germ into new-domain or
factorial-radius control. The full -U^G compensation of Xi, both
phases, all mu products and the original known [b,b+s_tr] remain
exactly as in0004 and COMPLETE_CLASS_HISTORY.md.

To reproduce: differentiate the ORIGINAL three-variable theta from
SRC_0042873--2878; apply the rank-one inverse in(1); verify(2) by
multiplication; expand the scalar square for(3); use n_h>=g_c on the
right and the original d>b gap on the left. The stage inequality(5)
comes from0006's explicit complex horizontal estimate. No external
analytic-domain theorem or unknown new-domain norm is used.
