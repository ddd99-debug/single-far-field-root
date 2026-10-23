# Complete same-order and actual reentry candidate

AUTHOR_RESEARCH. H UNPROVED. No native gate authorized or invoked.


<!-- BEGIN S.md -->
# Same-order width trade and first geometric reentry with complete wall motion

Execution backend: PHAROS. Worker stage11r2a. Activation
PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022.
Status: AUTHOR_RESEARCH, not submitted and not an accepted fact.

This candidate supplies a new same-order estimate and a concrete regularity
reentry test. It does not supply an affordable correction of the actual
residual, an H instance, a finite geometric migration corridor, or an exact
equal-FF4 pair. The only intended predecessors are native facts
aa9b6ba2ea9d515f (R18), 9c6765dbbdd8695f (finite material regularity), and
0344a2af43a272ae (the finite positive-scale exposed seed).

## S1. Physics, reference pair, and fixed observation

Fix k>0 and d in S² first, and p(x)=exp(ik d·x) with coefficient one.
For a legal CB material M, U_M=p+s_M is the actual outgoing sound-soft
total field on its complete own exterior, q_M=partial_nu U_M is its
scalar conormal with normal into that exterior, E_M is the complete
outgoing Dirichlet solver, and Lambda_M=partial_nu E_M is its full DtN.
FF4 means s_M(r omega)=exp(ikr)F_M(omega)/(4 pi r)+O(r^-2).

The reference pair (D_0,B_0) is any ONE finite design and strictly
positive h_0 supplied by 0344a2af43a272ae, after all its selections.
It has positive separation, positive channels and tubular radius,
and an exposed real analytic patch of Gamma_D0 on which q_D0 has a
transverse zero. Its complete remote wall need only be C-infinity.
This assertion selects no numerical instance and qualifies no residual
against a control threshold.

Use the MASTER observer fixed by main at 18:56 UTC, before any seed
qualification:

 A_obs={50/k<|x|<52/k}, A_plus={46/k<|x|<54/k},
 ||w||_X²=||w||_H²(A_obs)²+||F_w||_H²(S²)².              (X)

The norms use physical volume/area, include the L2 term, and have the
displayed fixed weights. All permitted movements are supported in
{|x|<44/k}; the full outgoing weak sphere is at 45/k. X is treated
as a real Hilbert observation norm of complete outgoing fields.
No angular modes are discarded. P1a pays the use of fixed auxiliary
complex observer compacts in the phase estimates, including all
derivatives needed for this MASTER H2 norm. Those compacts do not
redefine X or the residual e. No inward continuation is requested,
and the historical seed-Y comparison is not assumed for free.

## S2. An independent hybrid class

Choose disjoint full-wall collars of Gamma_D0 and Gamma_B0, fixed
finite smooth atlases, and their normal extensions. For i=D,B let
f_i be a real C-infinity reference normal height, and let Gamma_i(f_i)
and M_i(f_i) be its actual wall and material. Both f_i may be nonzero
anywhere on their complete walls, including housing and mouths.

On the exposed analytic D_0 chart X_0 choose a closed convex disk K_z
and its open t-neighborhoods V_t, 0<t<=t_max. K_z contains the inverse
images of a fixed q-image disk W+ and a fixed positive extra margin,
uniformly throughout the small C6 neighborhood below. Fix W compactly
inside W+, and annuli A_1 compactly inside A_0 compactly inside A
compactly inside W, all surrounding zero with positive inner radius.

For a scalar function v on V define

  |v|_(s,r;V)=sum_alpha r^|alpha|/(|alpha|!)^s
                                  ||partial^alpha v||_infinity(V).

Component and matrix norms sum every entry. Fix s>1 once. Choose the
finite integer J by the backward derivative-request algorithm in P2,
with J>=6, and choose d_*>0 by the explicit finite geometry, full
inverse, and C6 conormal conditions in P1. Define C independently by

  ||f_D||_C^J + ||f_B||_C^J < d_*,
  |f_D composed X_0|_(s,rho;V_t) <= M
       for some 0<t<=t_max, 0<rho<=1, 1<=M<infinity.        (C)

The local parameters (t,rho,M), and each actually needed higher
smooth seminorm of f_D,f_B, are recorded as input data. They are not
asserted uniform over C. There is no local Gevrey requirement on B or
on the remote rounded part of D. A stronger B-analytic continuation
class would require an additional argument; it is not used here.

The reference seed f_D=f_B=0 belongs to C for every permitted t,rho
and M>=1. This uses the exact exposed analytic patch of 0344, not a
claim that its smooth routes or rounding are globally Gevrey.
The class is a usual local Gevrey-s class with explicit positive
radius and real-patch margin as state data. It is not a set of
successful outputs. A fixed positive lower radius for infinitely
many updates is not part of (C).

## S3. Independent profiles and full-wall ordinary controls

At the current actual D=M_D(f_D), let

  Q_f(z)=(Re q_D(X_f(z)),Im q_D(X_f(z))),
  Z_f=Q_f^-1 on W+,
  x_f(w)=X_f(Z_f(w)),
  mu_f(w)=sqrt(det(DX_f^T DX_f)(Z_f(w))) |det DZ_f(w)|.

The proof establishes these actual maps, not prescribed field data.
Fix the reference mu_0, a positive rho_r and a finite M_r. The input
profile rhat is real, supported in A_1 with flat zero-extension jets,
|rhat|_(s,rho_r)<=M_r, and integral mu_0 rhat dw=0. Set

  r_f(x_f(w))=mu_0(w)rhat(w)/mu_f(w),                       (T)

zero elsewhere. This has exactly zero physical-area mean.

Ordinary controls a_D,a_B are arbitrary real C-infinity heights on
the complete CURRENT walls, with reported finite costs

  A_j=||a_D||_C^j+||a_B||_C^j.

These norms use the fixed finite reference atlases transported to the
current walls; conversion to physical and ambient norms is paid in P4.

The one additional regularity input for this route is a reported
positive width r_a and a finite number A_G such that

  |a_D composed X_f|_(s,r_a;V_t)<=A_G.                     (G)

This condition permits nonzero ordinary motion throughout the phase
patch. It does not freeze a housing open set. Existence and price of
(G) for an actual residual correction are NOT proved here. P8 gives
an explicit obstruction to replacing it by finite C^j smallness.

## S4. Same-order phase estimate with paid width loss

For every fixed input ledger (C), the R18 finite-phase construction
extends to this full-wall family with finite constants
lambda>=1,c>0,N_0,C_1,C_2,C_3,c_T and a fixed finite covector list
kappa_j, uniformly on its bounded input slice. The dependence includes
both complete full inverses and the full reference geometry. The
current phase conormal and operators are those of D. Write
Kappa=max_j ||kappa_j||_1, let B_a be the amplitude derivative growth
constant, and let r_cap be the minimum of 1,(2B_a)^-1,rho_r and all
fixed cutoff/annular carrier-width caps.

For tau in {+1,-1}, the real supported amplitudes a_j and phases
phi_j=kappa_j·Q_f satisfy, in the actual surface metric,

 K_f=sum_j a_j² |grad phi_j|^-1(I-e_j tensor e_j),
 e_j=grad phi_j/|grad phi_j|,
 J_f=Im(conj(q_D)grad q_D), div(K_f J_f)=tau r_f.

Here I is the surface tangent identity, and grad/div are the actual
surface gradient/divergence for physical area. Their common amplitude
pairs are those produced by P2 from the independent profile ball.

For ANY 0<r_h<=r_cap put

  b=s(r_h Kappa)^(1/s).                                   (W1)

The concrete recipes P2-P4 produce positive r_ph,r_ref and finite
C_h,C_g,C_ref, with all their dependence on r_h retained. For the
ENTIRE carrier h_N and ENTIRE compensator

  h_N=sum_j a_j cos(N kappa_j·Q_f),
  g_N=H_D h_N²+2 h_N Re[Lambda_D(q_D h_N)/q_D],             (W2)

Division is restricted to the protected nonzero-q annulus, and
H_D denotes div_(Gamma_D)nu_D. For every
integer N>=N_0 and epsilon>0 satisfying the Taylor conditions, put
u_ph=sqrt(epsilon N)h_N+(epsilon N/2)g_N. Then

  |u_ph composed X_f|_(s,r_ph)
    <=P_G:=C_h sqrt(lambda epsilon N) exp(b N^(1/s))
              +(C_g/2)lambda epsilon N exp(2b N^(1/s)),   (W3)
  ||u_ph||_C^j
    <=P_j:=C_j[sqrt(lambda epsilon)N^(j+1/2)
                         +lambda epsilon N^(j+4)]        (W4)

for EVERY fixed j. All C_j are actual finite chart/solver costs;
no constant uniform in j is asserted. The full response obeys

 ||(U_(D[u_ph])-U_D)/epsilon
              -tau(i/4)E_D[r_f/conj(q_D)]||_X
 <= C_1 sqrt(lambda)epsilon^-1/2 N^1/2 exp(-c N^(1/s))
                +C_2 lambda/N
                +C_3 lambda^(3/2)epsilon^1/2 N^(13/2),    (W5)

where tau is the selected sign, and
sqrt(lambda epsilon)N^(7/2)<=c_T is a sufficient Taylor condition.
All finite phases, radiative terms and mixed terms inside g_N remain.

In particular fix 0<alpha<1/2, Delta=1/2-alpha, A=max(1,2/c), and choose

 r_h<=min(r_cap, Kappa^-1[Delta/(4s 2^(1/s)A)]^s).         (W6)

With L=log(1/epsilon), N=ceil((A L)^s), and
L>=max(1,(2s/Delta)^2), (W3) gives

  |u_ph composed X_f|_(s,r_ph)<=C_G(r_h)lambda epsilon^alpha. (W7)

Thus the output order can equal the input order. The price is a
possibly very small positive physical/reference width and large
constants, explicitly generated before epsilon. There is no
s_+/(s_+-s) threshold and no claim of additive or summable width loss.

## S5. Actual first reentry and parameter transformation

Make the exact joint update over the current walls

  u_D=a_D+u_ph, u_B=a_B,
  Y_i(y)=y+u_i(y)nu_i(y).                                 (U)

Use disjoint transported collars to realize both walls by one ambient
isotopy, identity near all observation and representation sets. Regraph
Y_i over the fixed reference walls using their actual tubular
projection. Let the resulting reference heights be f_i^+.

P4-P6 give a finite explicit jet-recursion map R_j and a same-order
pair-recursion map R_G. Its new state is

  t^+=t/4,
  rho^+=min(1,rho,r_ref(rho,r_a,r_h,t,M))/2 >0,
  M^+=max(1,M+C_ref(A_G+P_G)) <infinity,                   (U1)
  ||f_i^+-f_i||_C^j <= R_(i,j)(f_D,f_B; A_(j+1)+P_(j+1)). (U2)

For (U1) require A_G+P_G<=1 and the recorded C1 inverse/chart
displacement inequalities in P4; these normalize the regraph constants.
For membership in the same (C) the additional finite budget is

  sum_i ||f_i||_C^J + sum_i R_(i,J) < d_*.                (U3)

All widths in (U1) are computed from the input parameters before
the actual update. In particular they are not fitted to a successful
output. The next actual U_D+,U_B+, full inverses, complete boundaries,
q_D+,q_B+, current q-chart, area, supports and profile transport satisfy
the same independently defined class. P5 gives their bounds and
defines the true new conormal using the new outgoing problem.
The next phase response can be constructed from these updated data.
Target membership and affordable price for the NEXT actual residual
remain separate, unpaid requirements.

One may preassign a lower floor no larger than the explicit first
rho^+ and t/4 and restrict C to that floor for this particular first
reentry. This does not prove that a second such update stays above
that floor. Neither the unrestricted (C) nor (U1) proves an endless
iteration with positive limiting widths or summable geometric costs.

## S6. Real normalization and original-residual ledger

Let R=U_B-U_D and e=||R||_X before ANY preparation. Write the actual
desired profile as r=B(e)rhat with B(e)>0, and choose epsilon=theta B(e).
For a phase error budget nu theta e, all THREE inequalities are required:

 C_1 sqrt(lambda) sqrt(theta B(e)N) exp(-c N^(1/s))
                                              <=nu theta e/3,
 C_2 lambda theta B(e)/N                       <=nu theta e/3,
 C_3 lambda^(3/2)(theta B(e))^(3/2)N^(13/2)     <=nu theta e/3. (E)

The middle inequality is the sufficient certificate
N>=3C_2 lambda B(e)/(nu e), not a universal frequency lower bound.
The normalized tolerance is eta=nu e/B(e), not a fixed eta unless
the actual price permits it.

The ordinary and ordinary/phase Taylor error is bounded by

  C_mix[A_1²+A_1 P_1].                                   (MIX)

Together with (E), (W3)-(W4), the common Taylor radius, (U1)-(U3),
and all observer/geometry margins, this is the joint first-step ledger.
P7 writes the signed physical residual formula, including q_B from
U_B, and gives the exact additional linear-target inequality that the
price lane must supply. There is no claim that these inequalities
are simultaneously feasible for a native0344 seed.

## S7. Precise return

The new estimate is the same-order width trade (W1)-(W7), extended
with finite global costs to a local-Gevrey, complete double-wall
class and an explicit first geometric reentry transformation. It
does not assume reentry as an input. Its genuinely new missing
interface is an actual affordable full-wall target correction whose
ordinary inner control satisfies (G), with its local width/norm and
all (E)/(MIX)/(U3) budgets on the SAME design and original residual.
An arbitrary smooth control or merely finite price does not supply it.
No native verification is invoked in this activation-owned worker round.

<!-- END S.md -->


<!-- BEGIN P.md -->
# Proof and exact obstruction ledger

AUTHOR_RESEARCH. This whole manuscript requires the coordinated native
consumer gate before it can be used as a fact. Citations below are to
native fact ids, not historical AUTHOR labels in their preserved bytes.

## P1. The independent full-wall neighborhood and the actual seed

Use the reference objects in S1. The existence, exact exposed toroidal
patch, transverse actual conormal zero, positive gap, positive channel
and tubular scales are assertions of 0344a2af43a272ae. Its statement
and P7-P9 distinguish those properties from any control threshold.
Nothing here estimates its error as a function of its own inverse.

On that exposed patch run the zero-forcing local estimate in native
aa9b6ba2ea9d515f P1-P4 at f=0 and s=1. The reference local geometry
is analytic and the full field has a finite H1 entrance from its
actual full inverse. The estimate therefore makes the actual q_D0
analytic on a smaller patch. The real inverse construction in that
fact P7, at s=1, supplies an analytic q_D0 coordinate chart X_0.
Thus Q_0(z)=z. Choose the compact disk K_z and all image annuli strictly
inside this chart, with larger analytic neighborhoods. This is a use
of the actual positive-h field, not a limiting point-source chart.

For i=D,B fix complete reference tubular charts and a scalar-to-vector
normal extension E_i, as in 9c6765dbbdd8695f (R31). Denote its finite
C^j operator bound by E_(i,j). Its reference collar can be made
disjoint from the other wall collar and from the observation and
representation surfaces. Let K_i=||mathcal B_(i,0)^-1|| be the full
weak inverse norm on the fixed truncated own exterior. In the notation
of that fact (R1)-(R8), the exact coefficient perturbation is

 A_V=det(I+DV)(I+DV)^-1(I+DV)^-T,
 J_V=det(I+DV),
 ||mathcal B_(i,V)-mathcal B_(i,0)|| <=C_(i,pert)||V||_C1. (1)

The outer sphere's full outgoing operator and original load ell_p
remain fixed. Every cavity/channel/radiation mode remains in this
inverse. Requiring

 K_i C_(i,pert) E_(i,1)d_* <=1/2                          (2)

gives ||mathcal B_(i,f)^-1||<=2K_i by its exact Neumann series.
For the actual nonhomogeneous trace solver, with a complete reference
trace lift norm C_(i,L) and form bound M_(i,B), its H1 entrance is

 C_(i,E)=C_(i,L)(1+2K_i M_(i,B)).                         (3)

This is native R18 (49), valid for a full H1/2 trace. It has no
closed-shell nonresonance hypothesis.

Native9c Part II, (R29), on a fixed C6 neighborhood supplies a finite
scalar-conormal Lipschitz constant L_Q. Choose d_* so

 E_(D,6)d_* is inside that neighborhood,
 ||Q_f-id||_C0(K_z)<=eta_z/8,
 ||DQ_f-I||_C0(K_z)<=1/8.                                (4)

Here eta_z is a fixed positive margin between the selected q images
and the boundary of K_z. Specifically one can demand
L_Q E_(D,6)d_*<=min(eta_z/8,1/8), with chart conversion included
in L_Q. For every w in W+, z -> w-(Q_f(z)-z) is a contraction on
the reference disk used in R18 P7. Its center displacement and edge
margin are bounded by (4); the disk can be fixed to contain W+
and its margin. Thus the actual inverse exists there, its least
singular value is at least 7/8 in these normalized coordinates,
and all annular preimages lie in the fixed interior K_z. This proves
the current zero and chart simultaneously for the entire independent
full-wall neighborhood. No local Gevrey estimate was used for (4).

The other finite restrictions on d_* are the following. Require the
combined full-wall extension V_D+V_B to have derivative norm <1/4;
its supremum displacement is less than one eighth of every fixed
collar/observer separation. The two supports are disjoint, so their
sum is one actual ambient diffeomorphism, as is I+v(V_D+V_B) for
0<=v<=1. It maps the reference pair, the shell, both complete walls
and both own exteriors to their complete images. Their connectedness,
one-sidedness, nesting and topology follow directly. Its least
Lipschitz ratio is at least 3/4. Consequently the wall gap is at least
3/4 of the reference gap; every reference channel cross-section has
an embedded transported cross-section with least metric ratio at
least 3/4. This is a positive channel-width certificate and does not
assert that deformed channels remain circular cylinders.

To retain a quantitative normal tube, take the fixed reference normal
tube at one half its original radius. The perturbed normal-tube map
is X_f(y)+r nu_f(y). Its difference from the old normal-tube map,
pulled through the reference tube, has C1 norm <=C_tube ||f||_C2
on the smaller tube. Extend this difference with the fixed larger
tube cutoff. Requiring C_tube d_*<=1/4 makes this a global map
id+W with derivative norm <=1/4; hence it is injective, including
between different tube charts. The new normal tube on the smaller
radius is embedded. This supplies the stated positive tube lower
bound and its coordinate inverse bounds. All constants in this
paragraph come from the fixed compact reference collars. Choose
d_* to be the minimum of these displayed positive finite bounds,
1, and the C6 neighborhood radius. They are independent of residual
size, frequency and update sign.

The actual reference seed has f_i=0, hence meets (C). Its routes and
rounded edges may be merely smooth: none is in the local analytic
patch. This proves membership, not H qualification. The fixed X is
valid on the whole neighborhood because the reference bodies lie
inside 40/k and all extensions are chosen supported inside 44/k;
the MASTER annuli and weights were selected before this test. All
physical fields in this proof are solved anew from the original p.

## P1a. Exact comparison to the MASTER H2 observation norm

Let K_obs=closure(A_obs). For the proof only choose the fixed compact
complex tube O={dist_C(z,K_obs)<=1/(4k)}, with open enlargement
O+={dist_C(z,K_obs)<1/(2k)}. All actual wall points lie inside 44/k.
For z in O+, Re z is at least 49.5/k from the origin and
|Im z|<0.5/k; therefore the real source-observer clearance is at
least 5.5/k. The real part of (y-z)·(y-z) is positive for every
real source y inside 44/k. The principal square root in the complete
free kernel has a fixed branch margin. A surrounding representation
sphere can be taken at 47/k. It also has positive complex clearance
from O+. These are geometric choices before the design/seed error,
not continuations through either material.

Fix sigma=1/32, the compact complex direction quadric
Q_sigma={zeta·zeta=1, |Im zeta|<=sigma}, and its enlargement with
2sigma. The exact far field of every source inside 44/k is
holomorphic on this quadric by its full representation kernel.
Native R18 P6 proves the uniform source-Gevrey bounds on these
ENTIRE compacts by solving the complete Green correction and the
complete mathematical test-plane loads. This is not an additional
physical incidence. Both the full field differences and their
Taylor jets have these auxiliary continuations with the same
fixed margins by that representation and the full inverse.

Here is the paid norm comparison. Every real x in K_obs has a
coordinate polydisk of radius r_x=1/(8sqrt(3)k) inside O. Cauchy
gives |partial^beta w(x)|<=beta! r_x^-|beta| sup_O |w| for
|beta|<=2. Therefore

 ||w||_H²(A_obs)<=C_sp sup_O|w|,
 C_sp=[vol(A_obs) sum_(|beta|<=2)(beta!)² r_x^(-2|beta|)]^(1/2). (A1)

For angular derivatives take the six graph charts on S² where a
specified signed coordinate has absolute value >=1/2. These cover
S². Write the other coordinates as u_1,u_2; the dependent one is
the chosen branch of sqrt(1-u_1²-u_2²). Set r_ang=sigma/1000.
On a complex coordinate polydisk of that radius about any such
real point, the radicand changes by at most 5r_ang and its real
part stays above 1/8. Its square-root derivatives are bounded
by 3 per coordinate, so its imaginary part is at most 6r_ang.
The full imaginary vector length is <7r_ang<sigma. Hence this
polydisk maps into Q_sigma and Cauchy applies through order two.

The real graph metric is g_ij=delta_ij+u_i u_j/x_dep²,
with inverse operator norm <=1; its Christoffel entries are
Gamma_ij^l=u_l g_ij, of absolute value <=5 on these patches.
If M_j bounds coordinate derivatives of order j, pointwise
|grad F|<=sqrt(2)M_1 and |Hess F|<=2M_2+20M_1.
For the intrinsic physical H2 norm (L2, gradient, covariant Hessian),
integration over area 4pi and Cauchy therefore give the safe bound

 ||F||_H²(S²)<=C_ang sup_Qsigma|F|,
 C_ang=sqrt(4pi)(1+22/r_ang+4/r_ang²).                    (A2)

If an equivalent fixed atlas definition of H2 is used, multiply
C_ang by its fixed sphere comparison constant; neither weights
nor domains depend on the state. The auxiliary
norm Z=sup_O|w|+sup_Qsigma|F_w| thus satisfies

 ||w||_X<=C_ZX ||w||_Z, C_ZX=max(C_sp,C_ang).             (A3)

This comparison is used only for our physical forward/phase outputs.
It does NOT estimate ||R||_Z from ||R||_X, and imposes no complex
target-price hypothesis. Multiply the R18 first-jet, quadratic,
cubic and observation Taylor constants by the paid C_ZX; call
the resulting constants C_1,C_2,C_3,C_mix,C_obs in the rest of
this manuscript. The widths and c in the source integration by
parts do not change. Consequently every residual inequality below
is in the MASTER X exactly. There is no identification of its
Hilbert norm with a sup norm, a smaller observer, or a new weight.

The exact norm conventions and domains agree with main's updated
INTERFACE and the stage11n49/stage11r2b38 DECLARATIONS. Their proof
attempts are awareness only and supply no mathematical premise here.
This candidate adds the local Gevrey restriction (G) to their smooth
ordinary control class. Its compatibility with their proposed actual
target controls remains an unpaid norm-conversion/price problem.

## P2. Why R18 extends to the full-wall hybrid class

Here are the modifications to native aa9b6ba2ea9d515f, whose entire
P0-P13 was read. They are not an inference that its original S3 ball
already contained arbitrary remote wall motion.

First, the exact local flattening is still

 F_f(z,r)=X_0(z)+(r+f_D(X_0(z)))nu_0(z).                  (5)

It uses only the local height. On V_t, its columns are exactly those
in R18 (19). Its local coefficients are still
a=DF_f^-1 DF_f^-T and b_j=det(DF_f)^-1
partial_i(det(DF_f)a_ij). The present local bound M need not be small
in its Gevrey norm. Replace only R18's small-norm matrix Neumann step
(20)-(21) by the adjugate identity

 DF_f^-1=adj(DF_f)/det(DF_f).                             (6)

The C1 geometric bounds in P1 give a positive lower determinant.
Products, determinant, and reciprocal are estimated by the following
accepted real jet recipes from R18 (12)-(17). A pair (A,B) means
||D^n v||<=A B^n(n!)^s, with l1 tensor norms. A scalar or
m-component pair in d variables gives at r<1/B

 |v|_(s,r)<=m A(1-Br)^(-d).
 D_l(s,zeta)=sup_(n>=0) zeta^n ((n+l)!/n!)^s,
 derivative pair: (A B D_1(s,1/2),2B),
 product pair: (A_1 A_2,B_1+B_2),
 composition pair: (2A,2C(1+2BH))                         (7)

for outer pair (A,B) and inner pair (H,C). Entry sums are used before
matrix products. A scalar positive reciprocal on values >=a has
outer analytic pair (2/a,2/a); compose it using (7). Complex annular
reciprocals use the corresponding positive |q| lower bound. The
scalar analytic functions in these recipes majorize REAL jets; a
Gevrey source is never continued holomorphically.

Starting with (M,rho^-1), the analytic reference pairs, (5)-(7),
and the positive determinant gives finite coefficient pairs (H,A)
and divided-normal coefficient pairs (H_N,A_N), with positive
ellipticity lambda_0 and finite Lambda_0. They depend only on the
recorded input parameters. All normal derivatives of these
coefficients remain in the recurrence. This removes the need for
small local Gevrey norm without assuming the desired PDE estimate.

For clarity, the actual width map used here is exactly the finite
one in R18 (27)-(46). Take R_0<=1 and below t/16 and all local real
collar margins, with
lambda_0^-1(3E_1 R_0+2E_b R_0+4E_c R_0²)<=1/4.
Set C_D as in (29), C_5=10^6 C_D(1+H). For forcing growth A_F,
put x=A R, y=A_F R, where R<=R_0/2. Then

 ell=16(1+C_5)(1+x+y),
 B=max(1,2ell/R,2A_N,A_Gforcing),
 tau_N=max(2,80H_N), D=B tau_N,
 B_U=2D.                                                 (8)

The solution amplitude A_U is the linear expression in its actual
H2 entrance E and forcing amplitude J in (37),(40),(45), including
the nonzero E when J=0. Its conormal pair is given by (46), with
growth B_q=B_nu+2B_U and source width 1/(2B_q). All component
factors in (7) are retained. The proof of this recurrence in native
R18 is local: coefficient commutators are (33), weighted tangential
recurrence (34)-(38), and the full normal induction is (42)-(43).
Its only global input for q is

 E<=C_st C_pull 2K_D ||ell_p||, J=0.                     (9)

This input now follows from (1)-(3) despite remote wall motion.
No other part of that recurrence changes. The same observation
applies to the forced DtN equation (50)-(53), whose additional
global entrance is C_(D,E)||trace||_H1/2. Thus actual q, full local
DtN, separated full Green and full FF4 source kernels have common
same-order positive-width bounds on each bounded input slice.
For the kernels their complete original loads on the full wall
are bounded by the C1 geometry and (3), exactly as R18 (54)-(63).
This includes the full outgoing/incoming corrections and all modes.
No global Gevrey boundary or remote factorial estimates are used.

Second, the finite quadratic calculation in R18 P8 needs a finite
amount of smooth GLOBAL geometry. Define the integer J used in (C)
as follows. Start with the requests in R18 P8.4: order-one symbol
seminorm 40 for E_40 and P, order-minus-forty seminorm 28 for R^40,
and their first principal remainders. Include the C12 radiative
and C2 separated-kernel requests, the finite DtN trace bounds (76)
that occur in (86),(88), and metric/test C8. At a composition node
of left order m, output request r and truncation length L, request

 d(m,r,L)=max(r+L,r+2[L+2r+ceil(|m-L|)+4])                (10)

derivatives of each factor, as in R18 (79). At a chart change set
q=2r+2ceil(|m|)+16, L=ceil(|m|)+q+4 and request 2L+2q+4
derivatives, as in its (80). At a finite DtN request T_j request
G_(j+6). At the layer-kernel leaves request the finite derivatives
needed in the explicit Taylor remainder (82). Continue to the
reference charts, cutoffs, inverse metrics and graph derivatives.
There are forty powers and finitely many chart changes, so this
is a finite tree of integer operations. Let J be the largest leaf
derivative order, enlarged by six and to at least 20.

The fixed reference walls are smooth, so all those reference
derivatives are finite. The global C^J ball provides the required
uniform perturbed bounds. This supplies all GLOBAL G_j needed by
the finite R18 construction; the q chart derivatives are supplied
by the local same-order estimates and their inverse recipe. In
particular the exact identity

 Lambda=P+R^40 Lambda,
 kernel(R^40 Lambda)(x,y)=Lambda_y[r_40(x,.)](y)            (11)

is unchanged, with the complete Lambda estimated by (3) and finite
local Dirichlet estimates. No single-layer inverse is assumed.
The imaginary radiative part follows from the exact difference of
outgoing/incoming layers (88), including its full smooth remainder.
This proves the needed uniform finite quadratic estimates; it is
not a postulate of a family-symbol bound.

Third, R18's common actual Taylor domain uses only full inverses,
finite C1 coefficients and fixed observer margins. It persists by
(1)-(3) for both walls independently. On a common radius r_T its
observation maps are analytic into the same X with full Hessian
and cubic bounds. The exact sphere operators and ell_p are fixed.
The reference cavity tuning labels specify the initial geometry
only; no Schur-root or six-knob identity is imposed after a general
ordinary wall motion. All its physical feedback is in the complete
solution. An additional retuning stage must be added to the actual
controls and paid separately; no retuned R35 map is substituted.

The actual q inverse uses R18 (67)-(70), its physical area uses
(71)-(74), and the finite profile/tensor construction uses (89)-(93).
They are local algebra, real inversion and finite compact covers.
The uniform C6 closeness (4) retains the same finite positive tensor
bases and the same fixed covector list after the usual finite
length separation. Thus both signs and ALL mixed phases in (100)
are paid with finite lambda=1+2C_B M_r/gamma. This proves the
full-wall extension asserted in S4 from actual physical estimates.

## P3. The same-order width trade

All first-jet integrands on the complete observation families have
the native R18 derivative pair C sqrt(lambda)B_A^m(m!)^s. Hence
the exact integration-by-parts calculation (103) gives

 ||W_N||_X<=C_1 sqrt(lambda)exp(-c N^(1/s)),
 c=(log 2)/2 (kappa_min/(2B_A))^(1/s)>0.                  (12)

This c is fixed before the following carrier norm width is chosen.
It does not change when that width is reduced.

Choose any r_h in (W1). The summed norm of exp(iN kappa·w) is
bounded by exp(s(r_h N||kappa||_1)^(1/s)): sum over total derivative
order and use sum_n x^n/(n!)^s<=exp(s x^(1/s)). At r_h<=1/(2B_a)
the order-s amplitude norm is bounded by its pair-to-sum conversion
(7), with its finite component and phase count. The algebra norm
then gives

 |h_N|_(s,r_h;q)<=C_h sqrt(lambda)exp(b N^(1/s)).           (13)

No use of s_+>s occurs here. Next perform the physical chart
composition FIRST. If Q_f has pair (A_Q,B_Q), (7) gives

 B_h=2B_Q(1+2A_Q/r_h),
 r_in=min((2B_h)^-1,r_q,r_coeff,r_cutoff).                 (14)

The physical trace q_D h_N has norm <=C_b sqrt(lambda)exp(b N^(1/s))
at r_in. Its COMPLETE H1/2 trace norm is bounded by
C_tr(1+2/r_in) times this number because the entire trace is supported
on the protected patch, with flat edges and uniformly bounded area.
Feed this into the FULL forced recurrence (50)-(53) of R18, at order
s and width r_in. In particular

 r_b=min(r_coeff,r_in/2),
 C_F=H[1+2r_in^-1 D_1(s,r_b/r_in)
                         +4r_in^-2 D_2(s,r_b/r_in)],
 J=C_F |q_D h_N|_(s,r_in), A_F=max(1,r_b^-1),              (15)

and the H2 entrance is the whole expression (52) using (3). Run (8)
with these inputs. Formula (53) includes both sqrt(a33)partial_t u
and the tangential boundary term a3a/sqrt(a33)partial_a b_0.
It yields r_Lambda>0 and

 |Lambda_D(q_D h_N) composed X_f|_(s,r_Lambda)
              <=C_Lambda(r_h)sqrt(lambda)exp(b N^(1/s)).  (16)

The amplitude dependence in that recurrence is linear. Its growth
and width depend on r_h and the input geometry, not on N or epsilon.
The full inverse term and global H1/2 factor remain in C_Lambda.

Take r_ph=1/2 min(r_in,r_Lambda,r_reciprocal,r_curvature,1),
including each finite chart cutoff width. Multiplication and real
part in the EXACT g_N of (W2) give

 |g_N composed X_f|_(s,r_ph)
                         <=C_g(r_h)lambda exp(2b N^(1/s)). (17)

The total h_N is used before this operation, so every ordered
carrier pair, including cross terms, is retained. The leading h_N
factor makes the product flat at the supported edges although its
DtN factor is nonlocal. Equations (13)-(17) prove (W3).

For each fixed j the finite local Dirichlet induction and (3), with
trace q_D h_N supported in the phase patch, give
||Lambda_D(q_D h_N)||_C^j(on the patch)<=C_j sqrt(lambda)N^(j+3).
The local coefficients have all derivatives by (7)-(9); no remote
high-order estimate is needed for this localized output. Multiplying
by h_N and by the protected reciprocal gives
||g_N||_C^j<=C_j lambda N^(j+3), including its zero extension.
The carrier itself costs C_j sqrt(lambda)N^j. This proves (W4).
The raw normal-height costs are valid for every fixed j. Converting
to ambient vectors and regraphing is paid in P4, not omitted here.

The exact quadratic weak calculation of R18 (94)-(102) and its full
Taylor calculation (111) remain valid by P2. With t_car=sqrt(epsilon N),
their three terms are precisely (W5). The condition
sqrt(lambda epsilon)N^(7/2)<=c_T simultaneously pays the full
cubic, h/g Hessian cross term and pure-g Hessian term. This does not
omit either the real or imaginary part of the complete Lambda.

Finally let Delta,A,L,N be as in (W6)-(W7). For L>=1,
(AL)^s<=N<=2(AL)^s and N^(1/s)<=2^(1/s)AL. Choice (W6) gives
2b N^(1/s)<=Delta L/2. Increasing a fixed constant to include the
finite factors in (W3), and using lambda>=1, gives

 P_G<=C_G(r_h)lambda L^s exp(-L/2+Delta L/2).

For L>=(2s/Delta)^2, log L<=sqrt(L) gives
s log L<=Delta L/2. Thus P_G<=C_G(r_h)lambda exp(-alpha L).
This is a SAME-order estimate. Decreasing r_h has not deleted its
costs: (14)-(17) may make r_ph tiny and C_G large. The next reference
width is smaller again. No claim of a summable loss follows.

## P4. Complete ambient costs, actual regraph, and its width map

Write X_if for the current parametrization over reference wall i.
For an ordinary plus phase height u_i, the exact new embedding is

 Y_i(z)=X_if(z)+u_i(X_if(z))nu_if(X_if(z)).                 (18)

Let Pi_i and H_i be the reference tubular projection and signed
normal-height function. On each fixed chart define

 F_i(z)=Pi_(i,coord)(Y_i(z)), T_i=F_i^-1,
 f_i^+=H_i(Y_i) composed T_i.                             (19)

The identities at u_i=0 are F_i=id and H_i(X_if)=f_i.
The difference identities, including the second composition term, are

 F_i-id=u_i# integral_0^1 DPi_(i,coord)(X_if+v u_i# nu_if)nu_if dv,
 H_i(Y_i)-f_i=u_i# integral_0^1 DH_i(X_if+v u_i# nu_if)nu_if dv,
 T_i-id=-(F_i-id) composed T_i,
 f_i^+-f_i=[H_i(Y_i)-f_i] composed T_i
       +(T_i-id)·integral_0^1 Df_i(z+v(T_i-id))dv.          (20)

Here # means the current parametrization pullback. These are exact
finite identities. Neither f_i^+=f_i+u_i nor transport of the old
conormal is assumed.

The finite global regraph budget R_(i,j) in S is the following
explicit recursion, which avoids an unexplained smooth-map constant.
For every scalar/vector map v in the fixed finite atlases record
c_n(v)=sup ||D^n v||/n!, 0<=n<=j+1, in entry-sum norms. Products
use convolution of these nonnegative coefficients. Composition uses
the coefficients through degree j+1 of

 sum_(n=0)^(j+1) c_n(outer)
                  [sum_(l=1)^(j+1)c_l(inner)z^l]^n.      (21)

The outer coefficients are bounded on the entire compact range;
its center value is accounted for by c_0. The formula is the finite
Faà di Bruno formula with nonnegative coefficients, so it requires
no analytic or Gevrey assumption. Matrix reciprocals and normals
use the adjugate, positive determinant, and reciprocal/square-root
derivative polynomials with their positive C0 lower bounds. For
the inverse T_i of F_i, let L_i be the proved bound for
||(DF_i)^-1||, and define a scalar formal series through degree j+1 by

 T_jet=L_i z+L_i sum_(n=2)^(j+1)c_n(F_i) T_jet^n.          (22)

Its coefficients are determined consecutively, since each term on
the right with n>=2 uses lower coefficients. They majorize the
normalized derivatives of T_i; the actual range bounds give its
zeroth-order bound. Apply (21) to the EXACT differences (20), not
to two unrelated large values and then subtract. Integrations over
v in [0,1] use the common range/derivative maxima, so their length
is one. The maximum of n! times the resulting difference
coefficients, n<=j, summed over the fixed atlas, is R_(i,j).

The leaves of this recursion are finite reference chart and tubular
derivatives, derivatives of f_i through j+2, and those of u_i# through
j+1. For u_D use A_(j+1)+P_(j+1); for u_B use A_(j+1).
Higher derivatives of a remote base are actual recorded input
seminorms, not bounds silently inferred from C^J. The recursion is
a finite expression in these numbers, inverse-Jacobian lower
bounds, and chart separations. Every term in the resulting
difference budget vanishes when u=0. It yields (U2) and the analogous
cost for the ambient extension of u_i nu_if in the transported
complete collars. That extension uses the same product/composition
recursion and its fixed cutoff derivatives. Thus all fixed C^j
costs, including orders above J, are paid. No uniform bound as
j tends to infinity has been asserted.

At order one impose the concrete chart conditions

 ||F_i-id||_C0 <= min(t/8,reference tube margin/8),
 ||DF_i-I||_C0 <=1/4,                                   (23)

where the t restriction is needed on D's source chart. The order-one
versions of (20)-(21) supply these costs from A_1+P_1, the current
finite C2 geometry, and the fixed projections. Also impose the common
ambient C1 and Taylor-radius conditions from P1-P2. Global reference
regraphing exists by the reference tube plus the small-near-identity
projection, with the exact inverse derivative bounds (22). In the
source chart, for w in V_(t/2), the map z -> w-(F_D(z)-z) contracts
the ball of radius t/4 about w into itself. Its center displacement
is <=t/8 and its Lipschitz constant <=1/4. That ball lies in V_(3t/4).
Thus T_D maps V_(t/2) inside V_(3t/4). The final choice V_(t/4)
leaves a real margin for the NEXT local PDE calculation. No real
source-patch loss is silently discarded.

For the Gevrey budget, use (7) on V_t with base pair (M,rho^-1),
ordinary pair (A_G,r_a^-1), and phase pair from (W3) at r_ph.
Set U=A_G+P_G and r_u=min(r_a,r_ph). All coefficients of u_D#
are bounded at r_u by U. Assuming U<=1, the pairs of X_f,nu_f,
Y_D, the reference analytic Pi_D,H_D, and the multipliers in (20)
are bounded by expressions independent of the value of U. The
amplitudes of F_D-id and H_D(Y_D)-f_D are <=C U; this follows
from their explicit product factor u_D# in (20).

Apply the REAL Gevrey inverse recipe of native R18 (67)-(70) to F_D
on the just proved inverse domains. More explicitly, for an F_D
pair (A_F,B_F) and a derivative-inverse bound L, put

 m=L A_F B_F,
 a=min(1/4,1/[16(1+m)]),
 r_inv=a/(2B_F L).                                       (24)

The scalar series g=Lz+L A_F(B_F g)^2/(1-B_F g) majorizes the
normalized inverse jets by the same factorial partition inequality
as (7). Thus its inverse pair is
(max(domain coordinate bound,a/B_F),r_inv^-1). Every vector output
has its actual component count in pair-to-norm conversion. The
identity T_D-id=-(F_D-id) composed T_D now gives its difference
amplitude <=C U at a positive width independent of U,N,epsilon.
Apply (7) to the remaining exact terms in (20). Choose r_ref to
be half the minimum of the resulting pair reciprocals, rho, r_u,
the t/4 real margin, and the reference analytic projection margins.
This is a finite positive expression in the recorded input data.
The entry-summed pair conversion gives

 |f_D^+-f_D|_(s,r_ref;V_(t/4))<=C_ref U.                  (25)

This proves (U1), with M^+=max(1,M+C_ref U). It also gives the
displacement vector norm after its own explicit minimum width loss.
The width map (7),(8),(14)-(16),(24),(25) is a reusable algorithm
of finite arithmetic, positive minima and the explicitly defined
D_l(s,zeta). It uses no output-fit or desired reentry estimate.

There is no hidden fixed-Gevrey-norm assertion on remote walls.
Their regraphs use the finite smooth recursion (21)-(22). On the
phase patch the reference projections are analytic because the
reference patch is exactly analytic. No analytic projection is
invoked at the rounded remote parts.

## P5. The TRUE new state, supports, physical area and operators

Require (U3) and the finite geometric conditions just listed. They
hold along the straight current normal-graph path v u_i, 0<=v<=1,
whenever the positive-coefficient budgets were imposed using the
full u_i. Use its combined collar extension. Both complete materials,
walls, own exteriors and the shell are their actual ambient images.
The reference topology, channel-width certificates, normal tube and
positive separation proved in P1 persist throughout this path.

For EACH new body solve the complete original-plane problem by

 U_i^+ composed Phi_(i,f_i^+)=mathcal B_(i,f_i^+)^-1 ell_p. (26)

The inverse norm is <=2K_i by (2), since (U3) places its ACTUAL
reference height in the same global neighborhood. In particular the
physical q_B^+ is obtained from (26) for B^+, never from U_D or an
old exterior continuation. For the actual material map Phi with
F=DPhi and reference material normal nu_0,

 q_i^+ composed Phi=|F^-T nu_0| partial_nu0(U_i^+ composed Phi). (27)

This is native9c (R27). The physical surface area is a DIFFERENT
quantity, J_S=det(F)|F^-T nu_0|. Formula (27) has no J_S factor.
Native9c Part II yields the C1 bounds from the actual full new
inverse. The local recurrence P2 applies to the new D geometry
with the explicit tuple (t^+,rho^+,M^+) and yields a new order-s
pair for Q_f+. Remote B is smooth; its full q_B^+ is smooth and
has every finite derivative bound obtained from its actual finite
coefficient norms and full inverse. Only the finite bounds used
by the consumer are claimed uniform over its bounded input slice.

Because (U3) reimposes (4) relative to the original ACTUAL q_D0,
Q_f+ has a transverse zero and an inverse Z_f+ on the SAME W+.
This is not a proof that q_D^+ is the old q_D transported. Formula
(24), now for the actual new Q_f+, gives its new inverse pair.
Its fixed positive singular-value bounds and the full embedding
metric give

 x_f+(w)=X_f+(Z_f+(w)),
 mu_f+(w)=sqrt(det(DX_f+^T DX_f+)(Z_f+(w))) |det DZ_f+(w)|. (28)

All terms are recomputed from (26)-(28). Their lower bounds follow
from the positive metric and q singular values; their upper Gevrey
pairs follow by (7) and (24). These are finite explicit new constants
even though they may be worse than the old ones.

The next phase support is x_f+(A_1), with cutoff support inside
x_f+(A). Its preimage remains inside K_z, separated from the edge
of V_(t^+) by a positive margin. In particular it need not equal
the material image of the previous annulus. For any next supplied
profile rhat_next in the SAME independent reference ball define

 r_f+^next(x_f+(w))=mu_0(w)rhat_next(w)/mu_f+(w).           (29)

Then integral r_f+^next dS=integral mu_0 rhat_next dw=0
EXACTLY. Transport of an old density at fixed w is the special
case r_old(x_f(w)) mu_f(w)/mu_f+(w). Pair products and reciprocal
give its physical order-s norm on the positive minimum of the
profile and new density widths. Reference-area zero mean was not
substituted for physical area. The same tensor bases and finite
covector list are valid because the global C6 neighborhood preserves
their strict positivity and phase gaps; one can also reconstruct
them by the original finite reference recipe with the new constants.

The new full Dirichlet operators obey (3) on their COMPLETE trace
spaces, and their full localized DtN, Green and FF4 estimates follow
from P2 with the new tuple. The whole-wall finite symbol construction
(10)-(11) is still valid because the same global C^J bound holds.
All fixed physical observables use exactly the original X. No old
inward continuation of U_B is needed or inherited.

Thus this is geometric and operator reentry into the SAME C and
the SAME independent profile-input format. The next ACTUAL residual
has not been represented by a profile in that ball at an affordable
price. That task is separate and is not a consequence of (29).

The explicit loss t -> t/4 alone demonstrates why this first-reentry
result supplies no positive real-patch margin for an endless sequence.
The Gevrey radius and constants also deteriorate by (24). One first
reentry is all that is claimed. A preselected finite corridor would
have to apply these tests at EACH of its actual charts and charge
their total costs; such a corridor is not constructed here.

## P6. Full physical error from ordinary and phase controls

Let O_i(u)=U_(M_i[u])-U_(M_i), as an X-valued map for the current
body. It has a common full Hessian bound on its actual Taylor ball
by P2. Its exact first variation is

 DO_i(0)a_i=-E_i(q_i a_i).                               (30)

The phase part of O_D(u_ph) is (W5), with all internal h_N/g_N
cross terms retained. The NEW ordinary cross terms satisfy

 O_D(a_D+u_ph)-O_D(u_ph)-DO_D(0)a_D
 =integral_0^1 [DO_D(u_ph+v a_D)-DO_D(0)]a_D dv.

Integrating the full Hessian along the segment from zero to its
argument bounds this by
C(||a_D||_C1 ||u_ph||_C1+||a_D||_C1²). The exterior observer lies
outside all paths, so this identity is in the SAME X. The outer
ordinary remainder is bounded by C||a_B||_C1². Transported chart
and normal-extension C1 factors are included in C_mix. Hence

 ||R^+-R-[E_D(q_D a_D)-E_B(q_B a_B)
                 -tau(i epsilon/4)E_D(r_f/conj(q_D))]||_X
 <=epsilon [C_1 sqrt(lambda)epsilon^-1/2 N^1/2 exp(-cN^(1/s))
                 +C_2 lambda/N
                 +C_3 lambda^(3/2)epsilon^1/2 N^(13/2)]
                       +C_mix[A_1²+A_1 P_1].             (31)

There is no ordinary D/B interaction term to add: the residual is
the difference of two separate physical single-body solution maps,
and each map already has its complete own geometry response. In
particular the outer term uses its actual q_B. Every ordinary/phase
interaction inside the inner map is in the displayed Hessian
integral, including interaction with the whole compensator.

Along the straight normal-graph path the full first derivative bound
also gives

 sup_(0<=v<=1)||R_v||_X <= e+C_obs(A_1+P_1).              (32)

This pays a possible intermediate error increase on the declared
path. It is measured from the pre-update R. If the main construction
adds a separate migration, offset or retuning stage, (31)-(32) do
not erase its cost; that stage needs its own entries and comparison
with the SAME original e.

## P7. All normalization and simultaneous selection inequalities

Let the ordinary price output be real current-wall heights v_D,v_B,
and the phase price output be r=B(e)rhat, with the normalization and
physical-area transport of S3. Set a_i=theta v_i and
epsilon=theta B(e). The linearized augmented residual correction is

 L(v_D,v_B,r)=E_D(q_D v_D)-E_B(q_B v_B)
                      -tau(i/4)E_D(r/conj(q_D)).         (33)

The price lane must establish, for the ACTUAL unmodified R,

 ||L(v_D,v_B,r)+R||_X <=nu_lin e,                         (34)

and must supply the ordinary finite costs and local (G) norm/width.
Equation (34) is explicitly unpaid here. It is neither a hypothesis
named 'first reentry' nor asserted by weak range closure. It records
the distinct target-control input owned by the price lane.

For a phase budget nu_ph theta e, substituting epsilon=theta B(e)
in the complete R18 estimate gives EXACTLY the three inequalities
(E) in S, with nu=nu_ph. The normalized eta is nu_ph e/B(e).
One sufficient choice for the middle term is

 N>=3C_2 lambda B(e)/(nu_ph e).                           (35)

For a general integer frequency, the other required upper bounds
include

 N<=[c_T²/(lambda theta B(e))]^(1/7),
 N<=[nu_ph² e²/(9 C_3² lambda³ theta B(e)^3)]^(1/13).      (36)

The first controls the actual Taylor domain and the second the
third response-error term. The exponential first term of (E) must
also be checked. These are sufficient-certificate requirements;
(35) is not a physical lower bound for every possible controller.
Every fixed geometric cost P_j and the SAME-order P_G, including
their r_h-dependent constants, must be checked at this same N.

For the explicit logarithmic schedule use (W6),
L=log(1/(theta B(e))), N=ceil((AL)^s). The sufficient lower threshold
for the elementary logarithmic estimates is

 L_0=max(1,N_0^(1/s)/A,(26s)^2,(2s/Delta)^2).

With D_1=sqrt(2)C_1 A^(s/2),
D_3=2^(13/2)C_3 A^(13s/2), D_T=2^(7/2)A^(7s/2),
the three normalized error certificates and Taylor condition become

 D_1 sqrt(lambda) exp(-L) <=nu_ph e/(3B(e)),
 C_2 lambda/(AL)^s       <=nu_ph e/(3B(e)),
 D_3 lambda^(3/2)exp(-L/4)<=nu_ph e/(3B(e)),
 D_T sqrt(lambda)exp(-L/4)<=c_T.                          (37)

These are deliberately sufficient; (E) is often sharper. Reducing
theta cannot be declared harmless when a fixed net improvement is
required. The actual ordinary cross-term certificate is

 C_mix[A_1²+A_1 P_1]<=nu_mix theta e.                    (38)

The complete first-step test additionally requires (23), U<=1,
(U3), all normal-extension/Taylor bounds, and positive reference
geometry and observer margins. Widths and constants are selected
before the update by P1-P4; no norm weights or observer domain change.
In particular, if E_cur,1 is the actual current collar extension
norm, include E_cur,1(A_1+P_1)<=r_T/2 and the C1 isotopy threshold
from P1. The complete path stays inside the MASTER 44/k support
region by the preassigned extension supports.

If the unpaid price statement (34) and these independently listed
certificates happen to hold on ONE instance, (31) implies

 e^+ <= [1-theta+(nu_lin+nu_ph+nu_mix)theta]e.             (39)

For example budgets with sum <=1/4 and theta>=2/3 give e^+<=e/2.
This numerical fraction is an algebraic consumer test, not evidence
that such theta or controls exist. The original seed's current e,
all geometry costs and all target costs must be inserted together.
Near-linear B(e), any particular logarithmic loss, and affordability
of (G) have NOT been proved or assumed to hold for native0344.

For orientation only, a fixed-width logarithmic schedule can pay
(35) if a separately proved B(e)/e has controlled logarithmic growth
of no larger order than L^s, after constants are paid. If one instead
tries to certify (35) with B(e)=e^beta, 0<beta<1, at theta bounded
away from zero, its required N eventually exceeds every power of
log(1/e); the fixed positive b in (W3) can then make this PARTICULAR
norm certificate unusable. This is not a lower bound on the actual
displacement and does not exclude other frequencies/estimates or
physical controls. A varying r_h must be paid anew in (14)-(17),(24),
including its constants; it is not a free way around the ledger.

## P8. Why finite smoothness does not supply the missing regularity

Fix any finite J>=6, any s>1, and a point in the interior of the
exposed analytic phase patch of a reference seed. In a real analytic
chart at that point set

 v(x)=sum_(l>=1) exp(-l²) cos(2^l x).                     (40)

Every derivative series converges uniformly since
sum_l exp(-l²+n l log2)<infinity for each fixed n. At zero all even
derivatives have the same sign, so, choosing the nearest positive
integer l to m log2,

 |v^(2m)(0)|=sum_l exp(-l²+2m l log2)
                          >=exp(m²(log2)²-1).            (41)

This eventually exceeds A B^(2m)((2m)!)^s for any fixed A,B.
Multiply v(x) by smooth cutoffs in two coordinates equal to one
near zero and supported strictly within the phase patch. The
germ and (41) remain unchanged. The resulting real function is
smooth with finite C^J norm but is not Gevrey-s at any positive
width. A sufficiently small nonzero scalar multiple is an
arbitrarily small C^J ordinary normal height. By native9c Part II
and P1 it produces an actual legal CB geometry with full inverse
and the required conormal transversality margins.

At the reference seed the exact simultaneous normal height is
a_D+u_ph. The phase height u_ph is Gevrey-s by P3. If their sum
were Gevrey-s near this point, subtracting u_ph would make a_D
Gevrey-s, contradicting (41). An independent sufficiently small
outer-wall motion changes none of this conclusion. Thus unrestricted
ordinary smooth controls cannot be declared to reenter this Gevrey
class solely from ANY fixed finite C^J bound.

This refutes a regularity implication, not the existence of suitable
locally Gevrey affordable controls for the true residual. The first
new unpaid estimate is precisely their local norm/width price together
with the actual B(e) and finite full-wall costs in P7. Alternatively
a genuinely different smooth input-scale argument must replace the
Gevrey mechanism. Neither a formal varying-order reset nor the old
R18 statement fills that gap.

<!-- END P.md -->


<!-- BEGIN RESULT.md -->
# Return: same-order reentry estimate; H remains unproved

Execution backend: PHAROS. Activation PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022.
Worker stage11r2a. Status: AUTHOR_RESEARCH, not native accepted.
No fact_submit, subagent, mathematical computation, external publication,
or protected-state change was made.

The complete new candidate is S.md and P.md. Its positive new estimate
is a same-Gevrey-order version of the prescribed R18 phase step,
with explicitly paid width loss. At order s the carrier norm grows
like exp(b N^(1/s)), where b=s(r_h max|kappa_j|_1)^(1/s).
The first-jet decay c is fixed before r_h. Selecting a smaller
positive r_h makes b small relative to c. The complete physical
chart/DtN/reciprocal/curvature/regraph recipes then give a positive
output width and, for the prescribed logarithmic frequency,

  |u_phase|_(s,r_ph) <= C_G(r_h) lambda epsilon^alpha,
                         0<alpha<1/2.

The large r_h-dependent constant and every subsequent width loss
remain in the estimate. This removes the particular s -> s_+
loss from the first local phase step. It does not prove additive
or summable radius loss.

The manuscript adapts the accepted R18 local mechanisms to an
independently defined hybrid class: complete smooth D/B wall
motion, a finite global C^J neighborhood paying the full inverses
and the finite actual DtN calculus, and Gevrey-s regularity only
near the exposed phase patch. Native0344's exact analytic exposed
patch admits its actual finite positive-h seed. No Gevrey assertion
is made about the complete rounded seed wall. J is a finite integer
defined by the backward derivative request tree in P2; it can be
large and its resulting cost is not called inexpensive.

For ordinary controls with a supplied local Gevrey norm/width on
that patch, the actual update is regraphed over the fixed references.
The positive new parameters are computed before the update:

  t^+=t/4,
  rho^+=min(1,rho,r_ref)/2,
  M^+=max(1,M+C_ref(A_G+P_G)).

Finite jet recursions pay every fixed C^j conversion. A displayed
C^J headroom inequality is required to remain in the same geometric
class. Both new physical fields and conormals are solved from their
complete original-plane problems. The next actual q_D chart, area
mu^+, and support x^+(A_1) are recomputed. The next density is
mu_0 rhat_next/mu^+, so its physical-area mean is exactly zero.
q_B^+ is the actual outer conormal, not partial_N U_D. Full inverses,
all wall pieces, all modes, and the fixed observation remain.

This is a candidate geometric/operator first reentry. It is NOT a
proof that the next actual target has the price and normalized
profile eligibility needed by the full H consumer. The source
patch margin is quartered, the Gevrey radius may deteriorate badly,
and the local norm bound may increase. No positive limiting radius,
uniform repeated H, nonstalling, or summable C-infinity limit follows.

The observer was aligned with the updated MASTER INTERFACE before
completion: X²=H²({50/k<|x|<52/k})²+H²(S²;full FF4)²,
with paths supported inside 44/k. P1a pays the R18 auxiliary-complex
to-real-H2 derivative comparison by fixed Cauchy radii and the full
sphere metric. The auxiliary complex norm is not the residual norm
and no reverse target-norm estimate is assumed. The original e
is always measured in MASTER X before preprocessing.

For the real target r=B(e)rhat, epsilon=theta B(e) and the normalized
tolerance is eta=nu e/B(e). The candidate keeps ALL three R18 terms,
the whole compensator and internal phase mixed terms, as well as
the additional ordinary/phase error C_mix(A_1²+A_1 P_1).
Its finite-frequency ledger includes the sufficient bounds

 N >= 3C_2 lambda B(e)/(nu e),
 N <= [c_T²/(lambda theta B(e))]^(1/7),
 N <= [nu² e²/(9C_3² lambda³ theta B(e)^3)]^(1/13),

the remaining exponential error, every P_j/P_G geometry test,
regraph and support margins, and a fixed-fraction lower requirement
on theta if halving is desired. None is a necessary lower bound
for all physical controllers. No near-linear B(e) is claimed.

The sharp obstruction is also explicit. The smooth function
sum_(l>=1)exp(-l²)cos(2^l x), localized inside the phase patch,
has even derivatives at zero at least exp(m²(log2)²-1). It fails
every fixed Gevrey order while any fixed C^J norm can be made
arbitrarily small by scaling. The associated real normal graph is
physically legal for a small scale, but adding a Gevrey phase graph
does not make it Gevrey. Thus a finite Sobolev/smooth target price
does not by itself supply the regularity reset used here.

The first unpaid arrow is an ACTUAL full-wall correction of the
original residual whose normalized phase profile and ordinary inner
control have affordable local Gevrey norms and widths, AND whose
same-instance costs satisfy the complete joint ledger. The current
stage11n49 return supplies only a finite-Sobolev author-level price;
the current stage11r2b38 return supplies author-level full-wall
forward/corridor tests. Neither has been adopted as a fact or declared
compatible by existence alone. The present candidate supplies a
new regularity transformation to test those controls, not an H instance.

Route worth continuing: YES, specifically the same-order trade and
the actual-target norm-conversion interface. Do not infer a uniform
iteration from this union of positive-width input slices. Main must
read the whole candidate, match the three lanes on one finite design,
and coordinate the sole complete consumer gate. This worker stops
at its assigned complete-candidate and natural-report boundary.

<!-- END RESULT.md -->


<!-- BEGIN SELF_AUDIT.md -->
# Self-audit and review priorities

Status: AUTHOR_RESEARCH. This is not an independent correctness verdict.

1. The accepted R18 statement is used at its exact original scope.
   Its support-restricted local input ball is NOT called a full-wall
   ball. P2 supplies a new adaptation: local determinant/adjugate
   Gevrey estimates plus global finite geometry/inverse bounds, and
   the explicit finite backward derivative tree of R18 P8.
2. The same-order estimate does not substitute s_+=s in R18's final
   order-gap threshold. It returns to the carrier/DtN estimates and
   selects r_h so b is small relative to c. All width-dependent
   amplitudes and forced DtN widths survive in P3-P4.
3. The initial seed's local analytic patch is accepted; global Gevrey
   rounding is neither proved nor used. Ordinary controls crossing
   the phase patch require the independent local bound (G). The
   counterexample shows why finite C^J bounds cannot replace it.
4. The input class is written before the update, with s fixed and
   positive (t,rho) and finite M as state parameters. It is a union
   of explicit bounded slices, NOT one uniformly controlled Banach
   ball. Reentry claims are geometric/operator eligibility only;
   next-target price or a positive limiting radius is not obtained.
5. The source-patch real margin decreases to t/4. The regularity
   radius decreases by an explicit finite recipe. The observer X
   does not change. The MASTER H2/FF4 norm conversion is paid in
   P1a; no reverse X-to-complex target bound is imported.
6. Physical scalar conormal and surface area are kept separate.
   The actual new problems define q_D^+,q_B^+. The source support
   is rebuilt in q_D^+ coordinates and the mean uses mu_0/mu^+.
   No continued old outer field or old q chart is a new state.
7. The complete h_N and g_N are used. R18's three terms, its
   h/g mixed Hessian and pure-g term, and the new ordinary/phase
   Hessian integral are included. The true outer derivative is
   -E_B(q_B a_B). Retuned R35 is not combined with a fixed-knob map.
8. Complete CB topology, channel certificates, tube and wall gap
   are retained by one ambient map. The normal tube argument
   includes a global extension/injectivity step, not only a local
   curvature bound. No successful large migration corridor is claimed.
9. The target normalization is epsilon=theta B(e), eta=nu e/B(e).
   N>=C lambda B/e is explicitly a sufficient upper-bound
   certificate. The lower/upper frequency tests are not a theorem
   of universal physical impossibility. Theta cannot be arbitrarily
   damped and still called one fixed-fraction H step.
10. Native0344 gives seed membership but no simultaneous cost
    qualification. Stage11n49/stage11r2b38 remain AUTHOR. Their
    actual control class has an additional unpaid local-Gevrey
    price conversion before it can use this candidate.

The highest-priority whole-consumer checks are P2's finite global
derivative request tree and the local/full inverse separation;
P3's order-s forced DtN bounds with r_h-dependent constants;
P4's finite/same-order regraph recursions and real-patch margins;
and the same-instance feasibility of P7. This audit does not assert
that an independent reader or the native verifier found no gaps.

Unpaid: actual B(e) in the balanced profile norm; ordinary-control
local Gevrey width/norm price; same-design fixed-fraction geometric
and mixed-error headroom; next actual target price/relative-domain
law; any uniform repeated update, summability and exact distinct limit.

The assignment explicitly reserves the native gate for main's one
integrated consumer. No fact_submit or duplicate gate is authorized
or made here. All source and rejected historical versions are preserved.

<!-- END SELF_AUDIT.md -->


<!-- BEGIN SOURCE_READINGS.md -->
# Source scope and accepted dependencies

This ledger records personal reading in this round, not an independent
verification. Historical AUTHOR headers inside native accepted facts
are preserved as provenance and do not reverse native acceptance.

The complete TASK.md, the pinned PHAROS_LONG_TERM_TASK.md, complete
MATHEMATICAL_DIAGNOSTICS.md and READING_LEDGER.json were read. The
SOURCE_INDEX declared-entry tables and relevant acceptance entries
were read; its inventory is not a claim of reading every stored fact.
The current activation at the top of expert_guidance/GUIDANCE.md
and its relevant R18/earlier reentry records were read. Old historical
pause instructions are superseded only in this activation's scope.

The shared INTERFACE was read initially and re-read after main fixed
the MASTER observer at 18:56 UTC. The final candidate follows that
exact H2 annulus/full-FF4 norm, not its initial generic observer
placeholder. Complete GEOMETRY_H_ADVICE.md was read as ADVICE.

Native retrieval used the project-pinned default, without a project
argument. The locally cached files in sources/ contain native
statement/proof payloads with an added identifying wrapper; their
file hashes are not presented as the original fact-graph file hashes.

| Native fact | Personal reading | Use |
|---|---|---|
| aa9b6ba2ea9d515f | Entire statement and entire proof P0-P13, read in bounded chunks | Exact independent local balls, pair calculus, full local PDE/DtN/kernel bounds, real q inverse, finite full DtN construction, all mixed phase terms, full Taylor and regraph mechanisms. Same-order/full-wall changes are new internal arguments. |
| 9c6765dbbdd8695f | Entire Part II, II.1-II.5; full payload retrieved, other appendices not re-read | Complete fixed-domain inverse, finite C6 material regularity, scalar conormal factor, ambient normal extension and smooth regraph topology. |
| 0344a2af43a272ae | Entire statement and proof P7-P9; full payload retrieved, source-synthesis P1-P6 not re-read | Accepted actual finite positive-h seed, exact exposed analytic housing patch, transverse q zero, positive gap/channel/tube and scope of seed error. |

Native fact_search was run before proving for same-order Gevrey
width/reentry and full-wall variants. R18 was the relevant accepted
hit. Distant formal-model hits were not adopted. Global memory
queries covered live reentry/price/geometry work, prior obstacles
and R18 verification. Own local notes/events were recalled.

Newly read sibling awareness through gm_get only:

- 58fc4786df2762dd, stage11n49: complete declaration, P1-P3 and
  the beginning of P4 from the retrieved evidence. Its finite
  Sobolev versus local-Gevrey scope is used to locate an interface,
  not as a mathematical predecessor. No whole-proof review claimed.
- 63b8f674a6e70f99, stage11r2b38: complete declaration, P0 and
  the beginning of P1. Its matching MASTER observer and complete
  ambient-class declaration are awareness, not proof premises.

No worker-local files outside this worker were read. The shared
activation advice and task materials were explicitly designated.
No old N48/A42 whole audit was repeated. R19/R20 frozen work was
not resumed. No new external paper was searched, downloaded, cited
as a new premise, or used in place of the accepted native estimates.

Skills applied: query-memory; direct-proving for the same-order and
hybrid-class plan; construct-counterexamples for the smooth-to-Gevrey
reset assertion. The skills were read from the developer-designated
locations. No helper was spawned, no mathematical computation was
run, and no independent/native correctness authority was invoked.

<!-- END SOURCE_READINGS.md -->

