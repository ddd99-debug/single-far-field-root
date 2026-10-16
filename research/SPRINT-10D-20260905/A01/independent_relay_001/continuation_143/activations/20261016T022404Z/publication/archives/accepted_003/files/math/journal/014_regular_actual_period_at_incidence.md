# Regular actual periods at an original-source incidence

AUTHOR_RESEARCH, outside packets001-003. No independent review. This is a
direct continuation of journal012, checking COORDINATOR_KERNEL_PERIOD_SCOPE_009
and COORDINATOR_REFERENCE_INCIDENCE_PERIOD_010 in full. It uses the SAME
actual real density, BOTH kernel incidences, and a fixed lifted cycle.

## 1. Actual physical source domain and full Green conventions

For a fixed task-admissible obstacle E (either K or a competitor D), set

    Omega_E={v=x+i xi: x in G_E, |xi|<dist(x,closure E)}.

For every original real a in Gamma_E,

    Re (v-a)^2 >= dist(x,closure E)^2-|xi|^2 > 0.            (R1)

All products are complex bilinear; all displayed absolute vector norms are
Euclidean Hermitian norms. The principal root r_a(v) is therefore defined
jointly for all a. The actual exterior scattered field and its FULL sharp
are the holomorphic fields

    s_E(v)=-<gamma_E(a),Phi_+(v-a)>,
    s_E^sharp(v)=-<bar(gamma_E(a)),Phi_-(v-a)>               (R2)

on Omega_E. They are obtained from their physical real exterior values by
contracting the imaginary part; no new illumination or source branch is
substituted. Packet002 sections1-2 pay the actual fixed positive-problem
trace gamma_E and its H^(-1/2) norm N_E, at all positive kappa and all
interior resonances. The two-trace Green form is

    alpha_y,sigma[f]
      =i_(f grad_v Phi_sigma(y-v)-Phi_sigma(y-v) grad_v f) Omega_v,
    Phi_sigma=e^(sigma i kappa r)/(4 pi r),
    (Delta+kappa^2)Phi_sigma=-delta.

Both source traces remain in this form, including on moved source cycles.

## 2. Precisely paid cycles and parameter neighborhoods

Fix y0=R+i I with I nonzero. Let C be a compact oriented piecewise smooth
closed real two-cycle whose source projection lies in Omega_E. It is a
CLOSED LIFTED cycle for a chosen square root r_y0(v) of (y0-v)^2, with no
zero on C; an unclosed projected lift is not allowed. Components and
integer multiplicities are permitted with finite total absolute area.
Suppose some a0 in Gamma_E satisfies

    (y0-a0)^2=0.                                           (R3)

The following minima are strictly positive by compactness and (R1):

    eta_s=min_(v in C,a in Gamma_E) Re (v-a)^2,
    eta_t=min_(v in C) |(y0-v)^2|.

Put M_s=max_(C x Gamma_E)|v-a| and M_t=max_C|y0-v|. Choose positive
epsilon_a,epsilon_y so

    2M_s epsilon_a+epsilon_a^2 < eta_s/2,
    2M_t epsilon_y+epsilon_y^2 < eta_t/2,
    epsilon_a+epsilon_y < |I|/2.                           (R4)

Let U be the union of epsilon_a complex balls centered at Gamma_E, and let
B be the epsilon_y target ball about y0. Gamma_E is connected, hence U and
B x U are connected. On C x U the source kernel retains its SAME principal
root and Re q_a(v)>eta_s/2. On B x C the target lift continues uniquely from
the given lift, since B is simply connected and its kernel never vanishes.
Moreover y-a is never zero on B x U. These statements pay both incidences
uniformly for the ENTIRE original source wall, not pointwise separately.

For fixed sigma,lambda in {+1,-1}, define the joint full period

    F(y,a)=integral_C alpha_y,sigma[Phi_lambda(v-a)].        (R5)

It is holomorphic in all six parameters on B x U. Differentiation under
the fixed compact lifted cycle is legitimate. F satisfies Helmholtz in y.

## 3. Local invariance, including the nonzero null orbit

The full two-kernel form in (R5) is closed in v because both kernels solve
the same Helmholtz equation off their divisors. A simultaneous small complex
translation of y,a,C preserves the form and its integral. At the NEW
parameters the translated cycle is homotopic to the original cycle through
small translations. Both compact gaps keep that homotopy nonincident;
both square-root lifts match continuously. Stokes identifies the periods.
Thus F(y+h,a+h)=F(y,a) locally. The same argument for small determinant-one
complex orthogonal transformations gives F(Ty,Ta)=F(y,a) locally.

These homotopies involve only the explicit TWO kernels, whose source
domains are paid by their gaps; they do not continue an unknown physical
source field. They prove local identities of the fixed-cycle parameter
germ, not global invariance of arbitrary cycle labels.

Translation invariance makes F locally a function of x=y-a. At ANY nonzero
x, including x.x=0, every h with h.x=0 is an orthogonal-orbit tangent:
choose b with b.x=1 and take the skew matrix A=h b^T-b h^T, so Ax=h.
Because q=x.x has nonzero differential at x!=0, local coordinates (q,t1,t2)
exist, and infinitesimal rotation invariance makes the t derivatives zero.
Hence F=f(q) locally even at the null point x0=y0-a0.

Helmholtz gives

    4q f''+6f'+kappa^2 f=0.                               (R6)

For a holomorphic power series f=sum b_n q^n through q=0, its exact
recurrence is

    (n+1)(4n+6)b_(n+1)+kappa^2 b_n=0, n>=0.              (R7)

Thus its holomorphic solution space is ONE-dimensional. Define the entire
regular kernel

    J_kappa(q)=Phi_+(sqrt q)-Phi_-(sqrt q)
      = i/(2pi) sum_(n>=0) (-1)^n kappa^(2n+1) q^n/(2n+1)!.

It satisfies (R6) and J_kappa(0)=i kappa/(2pi)!=0. Consequently, on a full
six-variable neighborhood of (y0,a0),

    F(y,a)=c_C J_kappa((y-a)^2),
    c_C=2pi F(y0,a0)/(i kappa).                            (R8)

Both sides are holomorphic on the CONNECTED B x U. The identity theorem
extends (R8) to that whole domain. This is the complete coefficient
propagation argument: it does not carry singular radial coefficients
across q_y(a)=0. Actual joint holomorphy there forces the singular part out,
and an entire identity propagates through all other incidences in B x U.

## 4. A finite concrete coefficient bound

At the base target and source a0, put m_t=sqrt(eta_t), m_s=sqrt(eta_s),
and retain M_t,M_s from section2. For j=t,s define

    K_j0=exp(kappa M_j)/(4pi m_j),
    K_j1=exp(kappa M_j) M_j (kappa/m_j^2+1/m_j^3)/(4pi).

Since |sqrt q|<=the corresponding Euclidean vector norm, these bound the
kernel and its full source gradient on the cycle, for either sign and any
chosen target root. Let A_C be its total absolute Euclidean two-area,
including multiplicities. The determinant bound for contraction with
dv1 wedge dv2 wedge dv3 gives

    |c_C| <= (2pi/kappa) A_C (K_s0 K_t1+K_t0 K_s1).         (R9)

Every input is the finite geometry of THIS specified actual lifted cycle
and the two original-source gaps. No unknown analytic continuation norm,
future cycle, global chart or density extension appears in (R9).

## 5. The SAME actual density yields an entire period germ

Insert (R2) and its source derivatives into the FULL form. The uniform
compact gaps justify the interchange with the actual smooth real trace.
Writing H_E(y)=<gamma_E(a),J_kappa((y-a)^2)>, one obtains

    Pi_C(y)=integral_C alpha_y,+[s_E]=-c_C H_E(y) on B.      (R10)

H_E is entire in all three target variables. For the full sharp field,
with its own actually supplied closed target lift, the identical argument
with sigma=lambda=- gives

    Pi_C^sharp(y)=-c_C^sharp Hbar_E(y),
    Hbar_E(y)=<bar(gamma_E(a)),J_kappa((y-a)^2)>.           (R11)

The coefficients for these two periods need not be conjugate at the same
complex target. Both fields were defined BEFORE restricting to a curve.
Finite sums of such periods obey the same identities with summed constants.
No claim is made that arbitrary later cycles or other physical source
sheets have the same constants, or that all branches form a global
two-dimensional space.

The right side of (R10) supplies an entire continuation of THIS germ,
without constructing a later source cycle. On the original quartic escape
tail, packet002 section4 gives

    |H_E(QY(z))|, |Hbar_E(QY(z))| <= 2 B_E/z               (R12)

for z>48 R_E, R_E=max(1,sup_Gamma_E |a|), with its explicit finite B_E
depending only on actual N_E, area Gamma_E, R_E and kappa. The roots on
that tail are principal; the identity J=Phi_+-Phi_- is entire and independent
of the intermediate radial root. This is not the real interior evaluation
of S_+gamma_E and does not reuse AS1 as a branch identification.

## 6. Actual reference incidences on the SAME early escape segment

This section checks the coordinator's concrete input, without a scan.
Set s=rho^2=(sqrt5-1)/2, t=z^2, u=L(z)^2, rho<z<=1. Then

    s^2+s=1, 1/2<s<1, s<t<=1,
    u^2=(t^2+t-1)/(2t^2)>0.

Write Y=R+iI with

    R=z(1,L/sqrt2,-L/sqrt2), I=z(0,L/sqrt2,L/sqrt2).

The real incidence locus q_Y(a)=0 is the circle |a-R|=|I| in the plane
I.a=0, because R.I=0. Its point nearest zero has norm
z(sqrt(1+u)-sqrt u). This is less than rho exactly when
u>(t-s)^2/(4ts). Squaring positive quantities and canceling t-s>0 reduces
that inequality to

    8s^2(t+s+1)>(t-s)^3.

The left side is >4, while the right side is <1/8, since t<=1 and s>1/2.
Thus the nearest point has P<0, using sum a_i^4<=|a|^4. The farthest point
has first coordinate z(1+sqrt u/sqrt(1+u))>z>rho, so P>0 there. Each of the
two circle arcs joining these distinct extrema contains a zero of P.
Therefore at least two REAL a0 in Gamma_K satisfy q_Y(a0)=0 for every
rho<z<=1. No transversality, source chi value or uniqueness is inferred.

For E=K and a specified compact lifted C in Omega_K avoiding q_Y(v)=0,
sections2-5 consequently apply at EVERY such z. These are actual reference
periods forced to be regular by actual original-source incidence. No
reference boundary-analyticity theorem or quotient is used in this claim.

## 7. Concrete zero-wall obstruction supplied by this period law

Suppose the original zero-wall germs of a putative equal-data pair have
actually been continued to a full ball B about QY(z0). Retain both u and
the full u^sharp from the start. Assume in B they are represented by

    u=p+sum_j integral_(C_j) alpha_y,+[s_E],
    u^sharp=p^-+sum_l integral_(C_l^sharp) alpha_y,-[s_E^sharp],
    p=exp(i kappa delta.y), p^-=exp(-i kappa delta.y),        (R13)

with FINITELY MANY actual closed lifted cycles in Omega_E, both complete
source gaps, and some original a0 in Gamma_E with q_(QY(z0))(a0)=0. Each
representation must be an identity of FULL germs, with the same original
plane coefficient one; scalar matching or an unmatched relative chain
does not suffice. The actual zero restrictions on the quartic give zero
on the local Y segment. In the strictly nested case the initial full
two-variable zero-wall germ is paid because Gamma_K is in the competitor's
actual fluid; no analytic-D boundary quotient is needed.

By (R10)-(R11), (R13) becomes u=p-c H_E, u^sharp=p^- -c' Hbar_E on B.
These entire expressions, composed with the fixed holomorphic Lambda branch
on Re z>rho, vanish identically there by the one-variable identity theorem.
On its real far tail, (R12) would imply

    1=|p(QY(z))p^-(QY(z))| <= 4 |c c'| B_E^2/z^2,

which is impossible for large z. This gives an actual obstruction to the
SPECIFIED physical-source-cycle transport, without an exit reset or a
far moving-cycle norm. For reference cycles the incidence is paid already
on rho<z0<=1 by section6. For competitor cycles the premise is paid at
any genuinely reached original Gamma_D incidence, including the first
one required by packet002 when its visibility hypotheses hold.

This is NOT an automatic necessary condition imposed on every equal-data
pair: existence of the cycle representations (R13) remains additional
geometric/data input, and in fact the argument proves they cannot provide
that zero-wall continuation. It does not prove that the physical field
cannot continue by other representations, on other source sheets, or
outside Omega_E. It does not prove T_Q1 or construct nonuniqueness.

## 8. Hostile tests and first unpaid implication

For a real sphere, the same Green orientation gives
F=n_a Phi_sigma(y-a)-n_y Phi_lambda(y-a). With sigma=+,lambda=- and both
points coalescing inside, its regular value is J_kappa(0)=i kappa/(2pi),
checking (R8). Enclosing y alone gives -Phi_lambda and is not regular;
its common two-gap domain cannot cross the required null separation.
Journal013 pairs that latter case with the SAME actual gamma_D and AS1,
showing exactly why AS1 alone cannot be used in place of (R3)-(R4).

A real outward offset of a strictly nested D starts in Omega_D and gives
an actual two-trace representation of s_D. Local paid source deformations
are possible there. The present obstruction says such a representation
cannot carry both zero-wall germs to an original-D incidence while staying
entirely in Omega_D as finitely many closed lifted cycles. The necessary
escape from that domain, a change of source sheet, or a failure of the
cycle construction is a failure of this representation route, not a
physical singularity. Local packet003 does not assert otherwise.

First unpaid implication: actual sound-soft/zero-wall data -> control of
the continued source germ or periods AFTER the construction must leave
this explicitly paid physical source domain. AS1 does not pay that step
by the concrete test in journal013. This is the next original-branch task.
