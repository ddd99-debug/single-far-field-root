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
