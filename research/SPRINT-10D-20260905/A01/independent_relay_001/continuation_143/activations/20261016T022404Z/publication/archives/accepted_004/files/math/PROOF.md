Current readable version: packet004, native review pending. Packets001-003 have separate scoped acceptances. New work after this freeze is journal016 and is AUTHOR_RESEARCH. T_Q1 remains unresolved.

# Actual regular source periods at original-source incidence

Complete author proof of T_actual_regular_period_Q1 in the accompanying
statement. AUTHOR_RESEARCH; no independent acceptance is inherited. This
is an intermediate period mechanism, not T_Q1 or general CB uniqueness.

The sole imported physical theorem is local-C048, Appendix F section2,
data/c143.refs/C048_P.md lines1-46, whose complete proof was read. At each
fixed real kappa>0 a fixed smooth bounded obstacle with connected exterior
has unique outgoing Dirichlet solvability for H^(1/2) data, bounded fixed
annular H1 solution and H^(-1/2) normal trace, smooth traces for smooth data,
differentiated radiation asymptotics, and the Rellich implication. Interior
resonances are allowed; no changing-obstacle uniform inverse is used.

The exact actual trace norm, normalization, both Green sources and entire
plane compensation, full sharp and legitimate initial two-variable wall
germ are supplied by the COMPLETE carrying PROOF_PACKET_002.md sections1-2.
Its section4 proves the actual two-sign B_E/z tail; section5 supplies only
the explicitly visible-contact setting when that setting is mentioned.
Those proof portions are supplied, not replaced by their review verdict.

All NEW period calculations, null regularity, coefficient propagation and
the explicit nonzero source-lift test are proved below. Part III preserves
the failed AS1 shortcut. No packet001 or packet003 theorem is imported.

# Part I. Regular periods and the actual zero-wall obstruction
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
Part III pairs that latter case with the SAME actual gamma_D and AS1,
showing exactly why AS1 alone cannot be used in place of (R3)-(R4).

A real outward offset of a strictly nested D starts in Omega_D and gives
an actual two-trace representation of s_D. Local paid source deformations
are possible there. The present obstruction says such a representation
cannot carry both zero-wall germs to an original-D incidence while staying
entirely in Omega_D as finitely many closed lifted cycles. The necessary
escape from that domain, a change of source sheet, or a failure of the
cycle construction is a failure of this representation route, not a
physical singularity. No local source-transport result supplies that global premise.

First unpaid implication: actual sound-soft/zero-wall data -> control of
the continued source germ or periods AFTER the construction must leave
this explicitly paid physical source domain. AS1 does not pay that step
by the concrete test in Part III. This is the next original-branch task.

# Part II. Computed nonzero coefficient and full-wall test

## 1. An explicit nonzero coefficient on the SAME actual source data

Take E=K, the normalized quartic, and C={v real: |v|=4}, oriented outward.
Its projection is entirely in Omega_K. Use its actual outgoing scattered
trace s_K and full source derivatives from (R2) of Part I, not a free
Helmholtz function. For every a in Gamma_K,

    |v-a|>3,  q_a(v)>9.

Let y=Y(z), rho<z<=1. Along the straight TARGET path tY(z), 0<=t<=1,

    Re q_(tY)(v)=16-2t v.ReY+t^2 z^2
                  >=16-8|ReY|>16-8(27/20)=26/5.           (N1)

Thus the principal target root and its negative both define CLOSED lifts
of C, with a full target neighborhood and the original source roots paid
uniformly. No source characteristic condition is used. The same gaps pay
joint neighborhoods of the entire original Gamma_K.

For a real target y near zero, both y and a are inside C. Bounded-domain
Green identity for the two physical kernels gives

    F_(sigma,lambda)(y,a)=Phi_sigma(y-a)-Phi_lambda(y-a).  (N2)

For sigma=lambda=+, the principal-target period is therefore zero. For
the NEGATIVE target root, Phi_+(r) changes to -Phi_-(r), including its
source derivative, so the new period is

    -F_(-,+)(y,a)=Phi_+(y-a)-Phi_-(y-a)=J_kappa((y-a)^2).

Identity continuation along the paid full neighborhoods of tY gives these
identities at y=Y(z), for ALL a in Gamma_K. Consequently the coefficients
in Part I are computed, not assumed:

    c_(C,positive target lift)=0,
    c_(C,negative target lift)=1,
    integral_(C,negative lift) alpha_y,+[s_K]=-H_K(y).    (N3)

For the sharp source and incoming target kernel, the negative target lift
instead gives c=-1 and period +Hbar_K. This agrees with the FULL conjugate
of (N3), since J_kappa^sharp=-J_kappa.

These are two explicit lifted SOURCE periods at the same target. They are
not asserted to be related by a nonincident target loop starting at this
base point. Indeed the first period is the zero holomorphic germ, whose
analytic continuation cannot become the nonzero second period. Any such
asserted loop with the same cycle would fail an incidence or lift premise.
This distinction prevents the calculated c=1 from being mislabeled an
actual return coefficient of u_K.

## 2. Observable entire field and exact nonzero full-wall pairing

The elementary sphere integral, initially on real displacements and then
by entire continuation, is

    J_kappa((y-a)^2)
      = i kappa/(8pi^2) integral_S2 exp(i kappa theta.(y-a)) dtheta.

With the actual complete far-field normalization

    F_E(theta)=-1/(4pi) integral_Gamma_E
                              gamma_E(a) exp(-i kappa theta.a) dS_a,

this gives

    H_E(y)=-i kappa/(2pi) integral_S2
                                  F_E(theta) exp(i kappa theta.y) dtheta.

Equal full complex far fields therefore give the SAME entire H for K and
every actual equal-data D, without comparing a hidden fluid component.
Now take the genuine conjugate in the boundary pairing. Interchanging
the smooth real compact integrals and using

    integral_Gamma_E bar(gamma_E(a)) exp(i kappa theta.a) dS_a
       =-4pi bar(F_E(theta))

yields exactly

    integral_Gamma_E bar(gamma_E) H_E dS
       =2 i kappa integral_S2 |F_E(theta)|^2 dtheta.       (N4)

There is no missing 4pi, direction reversal or incident-plane phase. If
F_E were zero, C048 Rellich and outgoing uniqueness would give s_E=0 in
its own connected exterior. The nowhere-zero p would then have zero trace
on the nonempty sound-soft boundary, impossible. Thus the right side of
(N4) is nonzero. In particular the explicit actual period (N3) is nonzero
and its trace cannot vanish on the WHOLE wall of ANY equal-data competitor.

In physical coordinates gamma_norm=a exp(-ik d.c) gamma_phys and
H_phys(x)=exp(ik d.c)H_norm(O^T(x-c)/a). The normalized pairing is a^-1
times the physical one, while ||F_norm||^2=a^-2||F_phys||^2. Since
kappa=ka, the physical version of (N4) is exactly
integral bar(gamma_phys) H_phys=2ik||F_phys||^2.

For Gamma_K alone, H is real analytic on the connected real analytic
quartic. Vanishing on a nonempty open real wall patch would propagate
through its analytic charts to the complete wall, contradicting (N4).
No such open-patch assertion is made for an arbitrary smooth competitor.

## 3. What this tests in an actually constructed return

IF a genuine full-germ return has been computed to be u^L=u+cH near a
real point in the actual exterior of D, with c a fixed nonzero scalar, the
right side continues that return throughout G_D. Its full wall trace is
c H|Gamma_D, and its pairing with bar(gamma_D) is the nonzero quantity
2 i kappa c||F||^2. It therefore cannot preserve the ENTIRE original wall.

The hypothesis is the actual return law, including nonzero c. Neither
equal far fields nor a closed period computed on a different lift proves
that law or preservation. In particular (N3) is an actual nonzero SOURCE
period, not such a target return. The identity is a hostile test for a
future proposed return-preservation argument, not an automatic necessary
condition on all equal-data pairs.

## 4. The precise limitation exposed by these computations

The regular-period mechanism also applies to a paid complete two-trace
representation on an offset surface: insertion differentiates the same
joint identity F=cJ in the original source variables, retaining both
traces. It therefore does not by itself distinguish a sound-soft wall
from a representation surface. Here the actual gamma, nonzero radiation,
and the full original zero-wall germs give the actual-data tests; AS1 does
not provide the missing continuation beyond the paid source domain.

Even without a zero-wall argument, an initially enclosing offset cycle
cannot be transported through an original-source null incidence while
retaining a uniform fixed-real-source representation and its original
two-kernel period Phi_+: that period would have a nonremovable singular
radial component, whereas Part I's common-gap domain forces regularity.
This is a representation obstruction. No physical impossibility follows from failure of this representation; no complete classification of other representations has been proved.

The new actual period calculation removes a far-reset requirement for
these specified period germs, but it does not pay their creation from the
original zero-wall germ. The first open arrow remains actual source-germ
control after leaving the explicit physical fixed-real-source domain.

# Part III. Actual AS1 hostile test

## Tested implication

The proposed shortcut was: the actual sound-soft identity

    S_+ gamma_D = p throughout real D                         (AS1)

forces every full two-kernel period paired with this density to use the
regular radial combination Phi_+-Phi_-, or makes its interior germ eligible
for the outgoing fixed-source far bound. Both conclusions are false.

## Actual-density test, at every fixed positive frequency

Fix ANY task-admissible D and its actual gamma_D. Choose a real closed ball
B contained in D, a target y in B, and the outward oriented C=boundary B.
Every original real source a in Gamma_D lies outside B. On C both physical
kernel roots are strictly positive and both kernel gaps are uniform for all
a in Gamma_D and y in a sufficiently small full neighborhood of its chosen
real position. The bilinear Green convention is

    alpha_y[f] = i_(f grad_v Phi_+(y-v)-Phi_+(y-v) grad_v f) Omega_v,
    (Delta+kappa^2)Phi_+ = -delta.

Green identity on B, removing a small sphere about y, gives the FULL period

    integral_C alpha_y[Phi_+(v-a)] = -Phi_+(y-a).              (AS2)

Its local radial coefficients are A=-1, B=0, so their singular coefficient
A+B does not vanish. These are the same physical kernels and actual
original source wall, not freely chosen density data. Pairing with gamma_D
is justified by the uniform gaps and gives

    integral_C alpha_y[S_+ gamma_D] = -S_+gamma_D(y)=-p(y).    (AS3)

The same result follows by inserting AS1 and both of its source traces
directly on C. The double layer must be retained. This works at interior
resonances as well: gamma_D is the actual trace, not an arbitrary solution
of only the first boundary row.

## Where the apparent continuation fails

The period is holomorphic on its present full parameter neighborhood.
It is not holomorphic through q_y(a)=0 on a common fixed-cycle domain with
both gaps. Formula (AS2) itself diagnoses that failure: a continuation to
such a neighborhood would contradict its nonzero square-root singularity.
At least one cycle incidence, lift, or common domain must change first.
Local coefficient constancy does not bridge that change.

AS1 identifies the REAL INTERIOR evaluation with an entire plane. Its
analytic germ continues as p, whereas the physical EXTERIOR evaluation
has S_+gamma_D=p-u_D. Those are different germs, despite the same written
single-layer symbol. The normal jump records the difference. Consequently
the exterior O(1/z) source formula cannot be assigned to the interior
continuation simply by continuing the symbol S_+gamma_D.

The plane test is even more direct: for a real sphere enclosing y,
integral alpha_y[p]=-p(y). Moving such a sphere along a real ray preserves
this formula, and |p|=1 there. A fixed compact-cycle tail bound cannot be
made uniform for that moving cycle by discarding its plane trace. This is
a representation obstruction, not a physical singularity or nonuniqueness.

## Impact on the current route

AS1 alone does not supply a regular-period condition. The promising regular
condition requires an ACTUAL target-original-source incidence q_y(a0)=0
and full joint holomorphy there for the same cycle and both kernel lifts.
That premise fails in (AS2); it must be paid separately. Part I supplies
a direct proof under an explicit physical source domain, then tests its
consequence for the original two zero-wall germs.

First open arrow remains the actual zero wall/AS1 information -> controlled
source transport through a required incidence. No automatic additional
necessary condition on every equal-data pair has been established here.
