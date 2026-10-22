# xhigh3 C2 round report — actual primary-tip source, partial

Report UTC: 2026-10-22 02:36:42 UTC.

**Outcome: the leading actual central tip response remains unproved.**
This round completes the assignment's permitted precise failed-source-asymptotic
report, with one complete 631-line AUTHOR unit, rather than claiming a tip
theorem or an original counterexample. No fact_submit was made; the task reserves
the sole gate for main.

The substantial reduction keeps the entire actual three-edge inverse but replaces
the two Fresnel trace pairings by two forward-half-ray Green source fields Q_e.
The finite defect fields and bare forward-ray fields are O(R^-1/2) centrally.
The exact old tip tails are retained and cancel with their native counterparts in
the whole illumination identity. Conditional only on the separate inverse for
those already-small traces, T_tip=Q+O(R^-1/2 sqrt(log R)) at beta=1, where Q is
the complete two-ray Green response. **Q=o(1) is still a separate unpaid estimate.**
Thus this is a source reduction with a specified remaining consumer, not a
conditional tip theorem whose source estimates have all been supplied.

Two attempted closures are decisively ruled out at the method level. A common
radial cutoff of the exact lower-tip field has supported H^-1 force norm
Theta(R^-1/2), including its off-screen line current. Also, at the allowed angle
theta=arctan(4/3) and L_-=L_+=1/32, an actual opposite-leg layer phase has an
interior transmission stationary point; its localized trial layer has a nonzero
R^-1/2 term with exact phase. Neither is a nonzero order-one actual tip response.

The full other-edge Fresnel expansion and explicit nonzero O(R^-1) common node
values are included. Uniform geometric parameters, every fixed central spatial
derivative, the full signed X_a and complex-ball norms, exact one-rigid-control
law, and fixed physical k scaling are preserved at their proved or conditional
scope. Both fluid faces and the complete endpoint fields are retained.

## Published evidence and status

- Plan: GM de6e5ebed52f3466.
- Whole AUTHOR proof_attempt: GM 6a6751b9446c2dbf; full 31,330-character proof
  read back with exact string equality to the local manuscript.
- Explicit method counterexamples: GM ed292d8a16efb5ec.
- Closed shortcuts and precise surviving consumer: GM 1957d59ed1efb74d.
- Native facts created: none. No verification was initiated or left in flight.

The manuscript is workers/xhigh3/drafts/C2_actual_tip_forward_source.md,
SHA256 ec4c4354d9f9953aa55ee858b92525987b446da7b83defb3b713f42b48502970.
It is embedded in full below, including definitions, proof attempts, countertests,
source conventions, references and self-audit. All its new conclusions remain
AUTHOR/unverified; only native9b is used as a mathematical predecessor.

## Materials actually used and reading scope

Read current TASK, fixed PROBLEM, current expert_guidance/GUIDANCE, the history
preservation README and USER_CONTEXT, and HISTORY_REUSE_ACK. No prior local
memory existed in this worker directory. Indexed gm_search/fact_search and the
specified full entries restored the shared context without scanning the stores.

Read all 1,149 lines of native9b5f259c2bbd5308, including its complete statement,
primary canonical source proof, two-face grazing kernel, all continuation tails,
whole inverse identity, derivative/mode/physical normalization and scope checks.
The full AUTHOR0953179daef5f122 entry was retrieved, and its complete referenced
C1_three_edge_two_scale_remainder.md was read. Its macroscopic trace-mass
obstruction was preserved. The accepted grazing correction was reused, not
re-proved or submitted.

Read nativeb878's complete original-plane source/whole wave argument and its
thickness scope; read native7408's carrying geometry, inverse, wave-domain and
norm arguments. The named 910-line max2 report was retrieved completely. Its
unique introductory review and terminal verdict/bindings were read directly;
its embedded statement and 69,682-character proof were compared exactly with
the already-read nativeb878 text (both exactly equal after surrounding whitespace
removal). Its explicit external_refs were also read. This avoids pretending that
re-reading duplicated text creates new evidence. Neither two-arm theorem is used
as a bound for this three-edge geometry.

Read the sibling C1 task only to identify the intended inverse interface. Its
result was not assumed. Read GM177dc9fc2d72c58b's stored repair evidence and
GM32a1e6d6f0e8fa78's full half-line trace counterexample. No old smoothing or
half-line cutoff shortcut was reused.

Targeted retrieval: one complete-statement Matlas query returned unrelated
results. The web fallback located arXiv:1401.2786; the official page confirms
v2 (2014-08-11). The existing primary v2 text was read in its setup and Section4,
including Theorem4.1 and the full Lemma4.5 proof. Its collinearity hypothesis and
remaining M(u) factor do not supply this bent-screen source estimate. No result
from that paper is used in the proof. No claim about absence of a literature
solution is made. No mathematical numerical or symbolic computation was run.

## Route assessment and next step

**Worth continuing: yes.** The specified Q_b estimate is a concrete actual-source
consumer. Prove a full comparison for the two forward-ray Green responses,
including source attachment at the real tips and all two-node geometric and
diffractive terms. Only then use the separately proved inverse, if adopted, on
a genuinely o(R^-beta) residual. Preserve the one finite actual screen throughout.

**Closed methods: no continuation of the norm-only radial-cutoff argument or
a universal edgewise nonstationarity argument.** Their precise failures are in
Sections5 and6 of the embedded unit. They do not close the physical construction.

Remaining beyond this unit: Q_b, adoption of the separate three-edge inverse,
actual leading illumination, positive thickness for this geometry, full M-control
and central connectivity, and the original two-obstacle complete-far-field goal.
The assignment requests natural completion after this bounded unit; no unassigned
successor, additional actor, native gate, main-record edit, external message,
publication, other-project read, model/account or Goal change is undertaken.

## Complete author unit

# Actual three-edge tip response: exact forward-ray reduction and cutoff obstruction

Author: xhigh3, 2026-10-22. Status: **AUTHOR / UNVERIFIED / PARTIAL**.
This is the precise failed-source-asymptotic alternative permitted by TASK.md.
It does not prove that the actual tip response tends to zero, and it does not
identify a nonzero order-one coefficient. No fact_submit is authorized here.

The usable mathematical predecessor is fact_id **9b5f259c2bbd5308**.
Its complete statement and proof were read. Native7408e92180c4a7e1 and
nativeb878930cfbe3181a concern a different geometry; their inverse and
illumination conclusions are not assumed for this screen. All arguments below
are internal parts of this one author unit, not separately adopted facts.

## 1. Geometry and the exact outstanding response

Fix the originally prescribed k>0 and d in S^1, a rotation O with O(1,0)=d,
a compact interval I contained in (pi/6,pi/3), T0>0, and L_-,L_+ in
[1/32,1/16]. Use normalized coordinates y=k O^T x and frequency one.
For theta in I set

    phi=theta/2, eta=cos(phi), h=sin(phi),
    n=(eta,h), t=(-h,eta), u=(cos(theta),sin(theta)),
    r=R/(1+cos(theta)), P=r u, ell=sqrt(r)/(4eta), D=2ell,
    A=P-ell t, B=P+ell t,
    e_-=(1,-1)/sqrt(2), e_+=(1,1)/sqrt(2),
    V_-=A, V_+=B, M_e=L_e R, E_e=V_e+M_e e_e.

Here e is a label in {-,+}. The whole finite screen is

    T=[A,B] union (A+[0,M_-]e_-) union (B+[0,M_+]e_+).

It is translated to T_tau=T+tau n, |tau|<=T0. Work first at tau=0.
Put p(y)=exp(iy1), Phi(x,y)=i H_0^(1)(|x-y|)/4, so
(Delta+1)Phi=-delta. Set N_-=e_+ and N_+=e_-.
All common traces, the Friedrichs condition on both faces and at all four
vertices, and the outgoing solution operator D_T are exactly those of native9b.
In particular V_T is the quotient trace of H^1(R^2), A_T is the full
single-layer trace map V_T' -> V_T, and the dual pairing is bilinear.

Let U_He be the native exact half-line total field for
H_e=E_e-[0,infinity)e_e, and U_Le its full-line total field. Explicitly,

    X=(-e_e).(x-E_e), Y=(-N_e).(x-E_e),
    rho=sqrt(X^2+Y^2), omega=arg(X+iY) in (0,2pi), alpha=pi/4,
    C_F=exp(-i pi/4)/sqrt(pi),
    F(z)=1/2+C_F integral_0^z exp(iv^2)dv,
    a_-=sqrt(2rho)cos((omega-alpha)/2),
    a_+=sqrt(2rho)cos((omega+alpha)/2),
    U_He=p(E_e){exp[-i rho cos(omega-alpha)]F(a_-)
                 -exp[-i rho cos(omega+alpha)]F(a_+)}.

U_Le is zero on N_e.(x-V_e)>0 and equals p minus the reflected plane
on the other side. Write h_e=Tr_T(U_He-U_Le), H=h_-+h_+ and

    T_tip(x)=D_T[-H](x)=-<A_T^(-1)Phi_x,H>.

Native9b gives, with all terms there completely defined,

    s_T[p]-g_R=(v_*-g_R)+F_R+T_tip
                         +D_T[-e_far-e_cl^(1)],             (1)
    g_R=-m exp(iR)exp(-iu.x),
    m=exp(-i pi/4)/sqrt(2pi) integral_(-1/4)^(1/4)exp(iv^2/2)dv.

The first two errors in (1) are respectively O(R^-1/2) and O(R^-5/4)
centrally, including every fixed spatial derivative and the full signed
analytic observation norms. The last trace is O(R^-3/2 sqrt(log(2+R)))
in the common quotient norm. This unit never replaces its actual inverse.

## 2. The surviving source: a complete forward-half-ray Green integral

Set c0=1/sqrt(2). Define the actual half-line defect current, including its
tip singularity, by

    beta_e(s)=j_He(s)-j0(E_e-s e_e)=p(E_e)exp(is)b_He(s),
    j0(y)=-i sqrt(2)p(y).

Native9b proves beta_e is integrable on its whole ray, locally O(s^-1/2)
at zero, and b_He^(j)(s)=O(s^-3/2-j) for s>=1. Introduce the fields

    B_e(x)=integral_0^M_e Phi(x,E_e-s e_e) beta_e(s)ds,
    C_e(x)=integral_M_e^infinity Phi(x,E_e-s e_e) beta_e(s)ds,
    J_e(x)=-i sqrt(2)p(E_e)
                   integral_0^infinity Phi(x,E_e+w e_e)exp(ic0 w)dw. (2)

The integral defining J_e is an outgoing improper integral, equivalently
its Abel value. Its ray is the forward continuation BEYOND the actual tip,
not an extension past the node. B_e has source on the actual finite leg;
C_e is exactly one of the two tip-tail summands already present in e_far.

The complete half-line and full-line source identities in native9b imply
the field identity

    U_He-U_Le=J_e-B_e-C_e.                                  (3)

To check its sign, write j_He=j0+beta_e on H_e and split the full line
into H_e and E_e+[0,infinity)e_e. In
U_He-U_Le=-S_He(j0+beta_e)+S_Le j0 the two H_e line-current pieces
cancel. No geometric wave has been deleted in (3).

For z outside T let

    G_T(x,z)=Phi(x,z)+D_T[-Phi(.,z)|T](x)

be the complete Dirichlet Green kernel. Define

    Q_e=J_e+D_T[-Tr_T J_e],
    Q_e(x)=-i sqrt(2)p(E_e)
                  integral_0^infinity G_T(x,E_e+w e_e)exp(ic0 w)dw. (4)

The second line is understood through the same trace-continuous improper
limit as the first. It is NOT a finite-path or principal-symbol Green kernel.
Q_e has zero trace on the whole T and has the forward-ray source of J_e.
Its radiation prescription is that Q_e-J_e is outgoing. Since the source
is noncompact, Q_e itself is not asserted to satisfy the homogeneous
Sommerfeld condition in every direction.

There is no finite-R existence gap hidden in (2)--(4). On a fixed compact
target set the phase c0 w+|E_e+w e_e-x| has derivative tending to 1+c0>0.
The outgoing Hankel amplitude is O(w^-1/2); its differentiated amplitudes
and the derivative of the inverse phase speed are integrable. Integration
by parts gives a far-tail error O(L^-1/2), with each fixed target derivative,
after truncation at w=L. Near w=0 the logarithm is locally integrable.
A bounded density on a finite straight segment has a locally H^1 layer;
removing an initial segment of length epsilon converges in that topology.
For example its source tends to zero in H^-1 by the continuous line trace
H^1 -> H^(1/2) -> L^2 and its O(sqrt(epsilon)) L^2 density norm.
The same local argument handles the touching tip. Thus J_e has a common
trace in V_T; the distant tails converge in that space for each fixed R.
Finite-R continuity of D_T from native9b permits taking these limits.
For truncated rays, linearity gives the Green integral in (4); passing to
the just-described limits proves it for the complete ray. No uniform
bound for A_T^(-1) is used in this existence argument.

Since B_e is an outgoing layer on T, uniqueness gives
D_T[Tr_T B_e]=B_e. Applying D_T to the trace of (3) proves exactly

    T_tip=sum_e(B_e-J_e+Q_e)+D_T[Tr_T(C_-+C_+)].             (5)

Write e_far=e_node+Tr_T(C_-+C_+), where e_node consists of the other
two native leg-tail potentials, generated at A and B. Combining (1),(5)
also gives the exact identity

    s_T[p]-g_R=(v_*-g_R)+F_R+sum_e(B_e-J_e)+Q
                                      +D_T[-e_node-e_cl^(1)], (6)
    Q=Q_-+Q_+.

In (6) the two old tip tails cancel INSIDE the actual inverse with their
correct signs. They were retained in (5), rather than silently omitted.
Both endpoint fields, all node tails, the new correction tails, and the
entire finite-screen inverse remain in (5),(6).

## 3. What is already small, and the precise conditional interface

For any fixed real central ball and any fixed finite number of its spatial
derivatives,

    B_e=O(R^-1/2), J_e=O(R^-1/2).                            (7)

For B_e use the native uniform L^1 defect bound and the fact that every
point of the actual finite leg is at distance comparable to R centrally.
This uses only the finite leg, not its line continuation.

For J_e put z=E_e+w e_e. For central x the phase speed is

    c0+e_e.(z-x)/|z-x|.

It is nondecreasing in w. At w=0, its lower limit for e=- is at least
c0+cos(theta+pi/4), up to O(R^-1/2); adding the positive displacement
M_- e_- can only increase the directional cosine. Its infimum over
theta in [pi/6,pi/3] is c0+cos(7pi/12)>0. The upper-ray cosine is
positive in the limiting geometry. Fixed x and bounded translations
preserve a uniform positive lower bound for large R. Also |z-x|>=c(R+w).
One integration by parts gives a boundary term O(R^-1/2) and an integral
bounded by C integral_0^infinity (R+w)^-3/2 dw=O(R^-1/2).
Fixed target derivatives add bounded direction factors with differentiated
amplitudes of the same type. This proves (7) at every prescribed order.

The native tail estimates give

    ||Tr_T(C_-+C_+)||_V_T + ||e_node||_V_T
                   <=C R^-3/2 sqrt(log(2+R)).               (8)

Let beta<3/2. The exact extra hypothesis needed to use (5),(6) is a bound
on the actual Dirichlet response for these displayed common traces, for
each fixed central ball B_b:

    ||D_T[f]||_L2(B_b)<=C_b R^beta ||f||_V_T.               (I_beta)

It suffices to assume this for f=Tr(C_-+C_+), e_node and e_cl^(1).
A whole supported-force inverse and the native common lift would imply it,
but neither is proved here for the three-edge screen. The sibling C1 task
owns that estimate. Its AUTHOR work is not used as an accepted premise.

Under (I_beta), equations (5)--(8) prove only the CONDITIONAL reductions

    T_tip=Q+O(R^-1/2+R^(beta-3/2)sqrt(log(2+R))),            (9)
    s_T[p]=-m exp(iR)exp(-iu.x)+Q
                   +O(R^-1/2+R^(beta-3/2)sqrt(log(2+R))).  (10)

For beta=1 the remainder is O(R^-1/2 sqrt(log(2+R))). These formulas
do not establish Q=o(1). They identify the exact surviving two forward-ray
Green response, with source multiplier -i sqrt(2)p(E_e), that would
change the order-one coefficient if such a contribution exists.
The actual illumination coefficient therefore remains undetermined.
Neither m nor the unrelated two-arm (1+m)/2 is declared the actual answer.

## 4. Full trace geometry, including the nonzero common node values

This section supplies a more precise description of the source in (5).
Put a=(eta+h)/sqrt(2), b=(eta-h)/sqrt(2). Then
t.e_-=-a, t.e_+=b, a^2+b^2=1 and a,b have uniform positive lower bounds.
On the three actual edges the coordinates (X,-Y) for the relevant other
tip are as follows:

| field | target point | X | -Y |
|---|---|---|---|
| h_- | A+s t, 0<=s<=D | M_-+a s | b s |
| h_+ | B-s t, 0<=s<=D | M_++b s | a s |
| h_- | B+s e_+, 0<=s<=M_+ | M_-+aD | s+bD |
| h_+ | A+s e_-, 0<=s<=M_- | M_++bD | s+aD |

On its own leg each h_e is exactly zero. The table proves that every
other-edge point lies on the shadow side of L_e, so h_e=U_He there.
Set gamma=arctan((-Y)/X). Uniformly on all four rows,
0<=gamma<=gamma_*<pi/2 for all sufficiently large R; one can choose
gamma_* with tan(gamma_*)>2. Both Fresnel arguments are negative and
bounded away from zero in modulus by c sqrt(rho), including gamma=0.
Thus NO primary Fresnel transition crosses these actual trace rows.
This assertion concerns the actual trace only, not subsequent propagation
or the complete canonical field in the rest of the plane.

For 0<=gamma<=gamma_* let

    D_H(gamma)=exp(i pi/4)/(2sqrt(2pi))
       {sec((gamma+pi/4)/2)-sec((gamma-pi/4)/2)},
    kappa=D_H'(0)=exp(i pi/4)/(2sqrt(2pi))
                                      sec(pi/8)tan(pi/8).   (11)

Direct use of the exact Fresnel tails gives

    h_e=p(E_e)exp(i rho)
                {rho^-1/2 D_H(gamma)+rho^-3/2 E(rho,gamma)}, (12)

where E is smooth, E(rho,0)=0, and every prescribed fixed number of
rho/angular derivatives obeys the corresponding symbol bounds;
in particular |E(rho,gamma)|<=C gamma. To justify the improved zero at
gamma=0, expand each negative Fresnel argument by integration by parts
to one order beyond the desired order. Its demodulated remainder and its
angular derivatives are uniform because both cosines stay away from zero.
At gamma=0 the two terms have identical arguments and phases and cancel
exactly. The mean value theorem applied to their difference yields the
factor gamma, also for each radial derivative. Repeating the integration
provides any fixed symbol order required in this argument.

For the short-panel rows put q=-Y. Then q<=D=O(sqrt(R)), rho~R,
gamma=arcsin(q/rho), D_H(gamma)=kappa gamma+O(gamma^3). Consequently

    h_e=p(E_e)exp(i rho) kappa q rho^-3/2+O(R^-2).          (13)

Here the phase rho is kept exact. The errors q rho^-5/2 and
q^3 rho^-7/2 are both O(R^-2). Every fixed raw panel tangential derivative
has the same O(R^-2) remainder bound, by the differentiated version of
(12) and the fact that derivatives of the exact phase are bounded.
Thus each short-panel trace and each fixed tangential derivative is
O(R^-1), and ||H||_H1([A,B])=O(R^-3/4).

At the common nodes these statements give the explicit nonzero values

    H(A)=h_+(A)=kappa p(E_+)exp(i rho_+(A)) aD rho_+(A)^-3/2
                                                        +O(R^-2),
    H(B)=h_-(B)=kappa p(E_-)exp(i rho_-(B)) bD rho_-(B)^-3/2
                                                        +O(R^-2), (14)
    rho_+(A)=sqrt((M_++bD)^2+a^2D^2),
    rho_-(B)=sqrt((M_-+aD)^2+b^2D^2).

Their moduli are bounded above and below by positive constants times
R^-1. There is no cancellation between the two tip fields at either node,
because the other summand is zero there. Independent nodal zero values
would change the datum and violate the common trace condition.

On the opposite long leg the amplitude in (12) is O(R^-1/2), with
demodulated j-th arclength derivative O(R^-1/2-j). Therefore
||H||_H1(T)<=C. Native9b's macroscopic-window computation gives a positive
lower limit for ||H||_L2(T); the own-tip term vanishes on that window.
Thus these refined symbol estimates preserve, rather than evade, the
previous nonvanishing trace-mass countertest.

## 5. A concrete failed complete-force construction

One attempted closure was: extend the exact outgoing trace into its shadow
sector, cut it off on scale R, and use the proposed O(R) supported-force
inverse. The following construction shows exactly where this fails.

Use the lower tip and its shadow polar coordinates omega=2pi-gamma.
Choose a smooth radial function a0(t), zero for t<=1/128, one for
1/64<=t<=1, and zero for t>=2. Choose a smooth angular function b0(gamma)
equal to one on [0,gamma_*] and zero for gamma>=gamma_1<pi/2, with
gamma_*<gamma_1. It can be smoothly extended through gamma=0 for purposes
of differentiation within the shadow sector. Define

    L_R(x)=a0(rho/R)b0(gamma)U_Hminus(x)
                 on Y<0, X>0, 0<gamma<pi/2,
    L_R(x)=0 elsewhere.                                   (15)

The numerical outer radius 1 can be enlarged by a fixed constant if
needed; the displayed native lengths in fact put every other-edge point
inside rho<R for large R. The angular cutoff equals one on every
other-edge trace. Since U_Hminus has zero trace on gamma=0 and the radial
cutoff vanishes near E_-, (15) is locally H^1 across the line and compactly
supported. It is a legitimate common lift of h_- on T. It vanishes on its
own leg and agrees with h_- on the panel and opposite leg, including nodes.

Its complete distributional force in Omega=R^2\T has two components:

    (Delta+1)L_R=f_vol+f_line,
    f_vol=2 grad(a0 b0).grad U_Hminus+Delta(a0 b0)U_Hminus,  (16)

where the variables rho/R,gamma are understood. f_line is the jump of
the first normal derivative on the part of gamma=0 outside T. This is
the continuation beyond A of the shadow-face canonical current, multiplied
by the radial cutoff. It is not zero. The part on the actual leg is a
boundary current and does not contribute when testing against the
zero-Dirichlet energy space. No point mass occurs, since L_R is H^1 and
vanishes on a neighborhood of the tip.

Consider an angular subinterval J strictly inside (0,gamma_*), and a
radial interval I0 strictly inside (1/128,1/64) on which a0' does not
vanish. This open annular sector is a positive distance from T at scale R:
the other edges have distance at least M_->=R/32 from E_-, and its angle
is bounded away from its own leg. On it b0=1 and f_line is absent. Equation
(12) gives the exact leading volume-force profile

    f_vol=p(E_-)exp(i rho)R^-3/2
          {2i a0'(t)t^-1/2 D_H(gamma)+O(R^-1)}, t=rho/R.  (17)

The bracket is nonzero on a smaller rectangle in I0 x J. With a fixed
smooth cutoff eta0(t,gamma) supported there, (17) gives

    ||eta0 f_vol||_L2 >= c R^-1/2,
    ||eta0 f_vol||_H1 <= C R^-1/2.                         (18)

The powers include the area factor R^2. This also yields a negative-norm
lower bound for the COMPLETE force in (16), not just for its L2 norm.
Test against eta0^2 f_vol (or its conjugate under a bilinear convention).
Its support misses every line source and T; its H1 norm is O(R^-1/2),
whereas its pairing with (16) is integral eta0^2|f_vol|^2>=c R^-1.
Hence

    c R^-1/2 <= ||(Delta+1)L_R||_(H^-1_D(Omega)) <= C R^-1/2. (19)

Here H^-1_D is the dual of the legitimate zero-Dirichlet H1 energy
space with a fixed sufficiently large R-scale local support convention.
The displayed test belongs to that space; thus (19) also applies to the
supported negative norm contemplated by C1. Any fixed k equivalent energy
norm only changes constants. For the upper bound, all of f_vol is in an
R-scale annulus and a fixed pole-free shadow sector. Its radial-cutoff
terms have L2 norm O(R^-1/2). Its angular-cutoff terms have norm
O(R^-3/2), because the leading radial phase has zero angular derivative.
On the off-screen line rho>=M_-, the shadow normal current is
rho^-1 partial_gamma U_Hminus|_(gamma=0)=O(rho^-3/2).
Its cutoff L2 density norm is O(R^-1); the flat-line H1-to-L2 trace bound
puts its distribution in H^-1 with the same bound. Adding these estimates
proves the upper bound in (19).

Let w=D_T[-h_-] and let R_Omega^+ denote the outgoing inverse of Delta+1
with zero complete trace. Then exactly

    w=-L_R+R_Omega^+[(Delta+1)L_R].                         (20)

Both the volume force and the off-screen line force are required in (20).
A uniform O(R) inverse estimate applied by norms to this construction has
input at least c R^-1/2. It cannot yield a decaying bound through a claimed
O(R^-3/2) force. This is a counterexample to that force-size claim, not a
lower bound on w or a counterexample to T_tip=o(1): oscillatory response
cancellation could still make (20) small.

There is a useful precise distinction. If only an angular cutoff is
differentiated in a pure outgoing sector, the radial phase gradient is
orthogonal to its gradient. Then the commutator is O(R^-5/2) on an R-scale
annulus. The radial switch in (15) introduces the larger term (17).
Removing that switch extends the angular-cutoff field to the actual tip,
where its commutator has order-one local size and angular r^-3/2 behavior;
it does not produce a small whole force. Keeping the complete canonical
tip field near the tip instead retains its geometric sectors and their
cutoff sources. Thus neither modification pays the missing source-to-output
estimate merely by an O(R) inverse.

## 6. A second failed shortcut: every receiving-edge phase is nonstationary

The outgoing symbol in (12) does not make every subsequent layer integral
nonstationary. Here is an explicit test on the actual lower leg, with an
allowed fixed angle theta=arctan(4/3) and L_-=L_+=L=1/32. This angle may
be placed in a compact interval I contained in the prescribed open range.
Then P=(3R/8,R/2), a=3/sqrt(10), b=1/sqrt(10). In tangent/normal
coordinates (e_-,e_+) based at A, the upper source tip and the central
target 0 have coordinates

    E_+: (xi_s,n_s)=(-aD, LR+bD),
    0:   (xi_0,-V)=(R/(8sqrt(2))-aD/2,
                           -7R/(8sqrt(2))+bD/2).

Both n_s and V are positive for large R. On y(s)=A+s e_- the exact phase
of Phi(0,y(s))h_+(y(s)) is

    varphi_R(s)=sqrt((s+aD)^2+n_s^2)+sqrt((s-xi_0)^2+V^2).

It has a unique stationary point

    s_*=(n_s xi_0-aD V)/(n_s+V),
    s_*/R -> sigma_*=1/[8(28+sqrt(2))] in (0,L).            (21a)

Both summands are strictly convex and

    varphi_R''(s)=n_s^2/((s+aD)^2+n_s^2)^(3/2)
                    +V^2/((s-xi_0)^2+V^2)^(3/2).

It is comparable to R^-1 near s_*. The point y(s_*) is the intersection
of the straight segment from E_+ to 0 with the ACTUAL lower finite leg;
varphi_R(s_*)=|E_+|. It is a transmission stationary point across that
line, not a reflected ray whose existence was inferred from an extension.

For an explicit nonzero test, fix a smooth chi supported in (0,L), equal
to one near sigma_*, and supported in a sufficiently small neighborhood
of that point. Put

    I_R=integral_0^(LR) chi(s/R)Phi(0,A+s e_-)h_+(A+s e_-)ds.

This is an explicit trial layer, not the actual inverse response.
Let q=(3/8,1/2), v=q+L e_+, y_*=q+sigma_* e_-,
r1=|y_*-v|, r2=|y_*|, V0=7/(8sqrt(2)), gamma0=arctan(sigma_*/L), and

    Lambda=L^2/r1^3+V0^2/r2^3>0.

The exact field expansion (12), the fixed-order native Hankel expansion,
and one-dimensional stationary phase give

    I_R=exp(i(E_+)_1+i|E_+|)R^-1/2
                  i D_H(gamma0)/(2sqrt(r1 r2 Lambda))+O(R^-1). (21b)

For completeness, after s=R sigma the amplitude is
exp(i pi/4)D_H(gamma)/(sqrt(8pi) sqrt(rho1/R) sqrt(rho2/R))
plus an O(R^-1) symbol. The phase is R times a smooth strictly convex
function with Hessian tending to Lambda. A Morse variable makes it
quadratic near s_*; its Gaussian integral supplies
exp(i pi/4)sqrt(2pi/(R Lambda)). Off that neighborhood integrate by
parts in the nonzero phase derivative. All finite derivatives of the
scaled amplitudes are bounded by (12). The O(R^-1/2) motion of the scaled
geometry changes the leading coefficient by O(R^-1/2), while its entire
exact critical phase |E_+| is retained. These observations prove the
displayed O(R^-1) remainder. Since 0<gamma0<pi/2, D_H(gamma0) is nonzero.

Thus a universal receiving-edge integration-by-parts argument is false
even for the specified source and actual finite edge. The contribution
in this test is still only O(R^-1/2). It is not a nonzero order-one
correction to the physical illumination, nor does this trial density
replace A_T^(-1)H. It identifies a geometric term that a complete
source-specific construction must retain.

## 7. What the forward-ray phase does and does not prove

For every z in the actual screen,

    e_e.(E_e-z)>=0.                                       (21)

For e=- the values on its own leg, panel, and opposite leg are respectively
M_--s, M_-+a s, and M_-+aD. For e=+ they are M_+-s, M_++b s,
and M_++bD, using panel arclength from B in the latter formulas.
Consequently, for w>0,

    d/dw {c0 w+|E_e+w e_e-z|}>=c0.                       (22)

This applies to the first geometric segment from the forward source to any
screen contact or vertex, before any later reflection or diffraction.
It is a concrete favorable nonstationary source condition for (4), valid
on both complete rays, not just on a chosen finite source port.

It does NOT justify integration by parts through G_T with uniform constants.
The amplitude there is the complete inverse response, not the free Hankel
amplitude. At w=0 the source attaches to an actual 4pi tip. At subsequent
node interactions the two nodes have macroscopic separation D/R~R^-1/2.
Neither derivative estimates for the complete kernel at the tip port nor a
uniform full source propagation through this collapsing node pair have
been proved in this unit. The phase margin in (22) alone controls no such
amplitude or its endpoint singularity.

The new sharply stated unpaid estimate is therefore

    ||sum_e [-i sqrt(2)p(E_e)
         integral_0^infinity G_T(.,E_e+w e_e)exp(ic0 w)dw]||_L2(B_b)=o(1)
                                                               (Q_b)

for every fixed central b, uniformly in theta,L_-,L_+.
The integral means (4), including the endpoint and complete ray. It is not
an assumption about arbitrary incident data. Under (I_beta), (Q_b) and the
desired T_tip=o(1) are equivalent by (9). Without (Q_b), (9) is only a
conditional reduction, not a conditional proof with all source-specific
estimates paid.

The preferred next construction is an actual finite-time comparison for
these two outgoing ray sources, with complete canonical tip source
attachment and a two-node comparison retaining every geometric front and
continuation term. A residual estimate o(R^-beta) in the specified force
norm would then allow C1's inverse, if accepted, to finish it. Merely
replacing h by a globally chosen cylindrical incident wave or iterating
native9b's derivative-losing transfer on an unspecified Banach space
does not supply this construction.

## 8. One rigid control, all modes, and the original physical k

Every field B_e,C_e,J_e,Q_e,T_tip in these exact identities has the same
covariance, because all source points and the entire actual screen are
translated together and the prescribed unit plane is the only multiplier:

    f_tau(x)=exp(i eta tau)f_0(x-tau n),
    partial_tau f_tau=exp(i eta tau)(i eta-n.grad)f_0(x-tau n). (23)

For Q_e this follows first from (4)'s definition J_e+D_T[-Tr J_e] and
finite-R uniqueness; no variation of the full inverse has been dropped.
Material trace derivatives are i eta times the pulled-back traces.

All central fields in (5)--(10), including Q_e, solve Helmholtz on every
fixed central ball for sufficiently large R, since their physical sources
lie at distance comparable to R. The source in C_e may approach a central
supporting line, but only its Dirichlet response occurs in (5); no estimate
uses C_e as a homogeneous central field.

Define the native full signed modes
psi_j=2^|j||j|!J_|j|(|x|)exp(ij arg x), and
||sum c_j psi_j||_X_a=sum |c_j|a^|j|. Let Z_K be the supremum norm of
their holomorphic extension on {|z|<=K} in C^2. Native9b's real-ball
coefficient estimate, applied on b>max(a,sqrt(2)K)+T0+2, and its local
energy derivative estimate show that all bounds in (7),(9),(10) hold
also in C^1([-T0,T0];X_a) and C^1([-T0,T0];Z_K). There is no mode cutoff.
The conditional remainders first use (I_beta) on that larger ball;
interior estimates give every preselected physical spatial derivative.
No such bound is asserted for Q itself until (Q_b) is proved.

Under physical x=k^-1 O y, p remains exactly exp(ikd.x). Physical
densities are k times normalized densities and the layer field has no
additional factor. Physical displacement sigma=tau/k along On gives

    partial_sigma f_phys=k exp(i eta tau)(i eta-n.grad_y)f_0(y-tau n).

Fixed physical X_a becomes normalized X_(ka), up to unit-modulus rotation
factors; fixed complex balls and finite spatial derivative collections
transform by fixed k-dependent constants. Every power of R above is
unchanged. There is no k->0 or all-derivative-orders-at-once assertion.

## 9. Literature and migration checks

The only fact used mathematically is native9b. Its exact Fresnel and
layer identities, symbols, common trace lift, finite-R uniqueness and
observation norm transfer suffice for Sections 1--8.

The full AUTHOR0953179daef5f122 evidence and its complete referenced
manuscript C1_three_edge_two_scale_remainder.md were read. Its positive
macroscopic trace mass remains intact. Its earlier uncorrected cluster
tail has since been paid by native9b; it is not proposed again as new work.

Nativeb878 was read for its full source-attachment and wave assembly
method, especially its compact field chi_H U_H and its whole late inverse
remainder. The reviewed GM32a1e6d6f0e8fa78 counterexample prohibits the
false infinite-half-line field s_H+chi p. We do not use that field.
GM177dc9fc2d72c58b prohibits arbitrary full-resolvent domain smoothing;
we do not infer such a mapping from a same-order inverse bound.

A focused Matlas query about uniform two-corner screen diffraction at
square-root separation returned unrelated transmission/scatterer results,
not an outage and not a theorem for this family. The web fallback located
Hewett--Langdon--Chandler-Wilde, *A frequency-independent boundary element
method for scattering by two-dimensional screens and apertures*,
arXiv:1401.2786v2 (2014), DOI 10.1093/imanum/dru043. The current arXiv
record confirms v2; the existing primary text was read in its setup and
Section 4, including Theorem 4.1 and the proof of Lemma 4.5.
Its screen components are collinear. Theorem 4.1's endpoint envelopes
retain the unknown full-field factor M(u); Lemma 4.5 bounds it by
C(1+kL). This supplies neither a bent three-edge source propagation
estimate nor a vanishing central output for (4). No theorem from this
paper is imported as a premise. This is a precise applicability check,
not a claim that no useful theorem exists elsewhere.

The fixed PROBLEM and current GUIDANCE and historical preservation
README/USER_CONTEXT/HISTORY_REUSE_ACK were read. C093--C095's positive
principle is used here in retaining the same actual source and complete
feedback before invoking small residuals. No three-dimensional formula,
disconnected-material construction or auxiliary-source counterexample
is claimed as the original two-dimensional connected-obstacle result.

## 10. Self-audit and handoff verdict

1. The two-ray identity (5) is exact for finite R and uses common traces.
   Its only outgoing boundary response is the entire D_T. Its ray-source
   field Q_e has the explicitly stated noncompact-source radiation class.
2. Both signs of the finite defect B_e and the tip tail C_e were checked
   directly from U_H-U_L. The cancellation in (6) occurs inside D_T.
3. The elementary central J_e estimate uses the forward rays only; it
   never assumes that a whole backward supporting line stays far away.
4. The Fresnel trace expansion is uniform only on the exact four rows
   proved above. Subsequent geometric fronts are not discarded.
5. The pair's nonzero node values in (14) and the old positive long-leg
   mass rule out nodal deletion and norm-only closure.
6. The cutoff failure is a force-norm lower bound obtained with a test
   away from every boundary. It does not imply a lower bound on the
   actual inverse output or a physical order-one wave.
   The additional explicit stationary trial layer is likewise not an
   actual full-screen response; it refutes only universal edgewise
   nonstationarity, with its nonzero term and exact phase retained.
7. The favorable phase (22) is separated from an unproved kernel symbol
   bound. No integration by parts of the full inverse is asserted.
8. C1's inverse is an explicit hypothesis in (9),(10). Even granting it
   does not prove (Q_b); this is partial progress, not a tip theorem.
9. Rigid translation, full signed modes, complex balls and physical k
   are included without adding incident directions or controls.
10. No native gate, sub-agent, mathematical computation, private-worker
    memory read, main-record edit, outward message or Goal/model/account
    change was made.

**Route worth continuing: yes.** The full tip response remains open, but
the exact surviving source is now (4),(Q_b), with no arbitrary incoming
wave substituted. The radial-cutoff construction (15) should be closed as
a norm-only route: its force-size claim is explicitly false by (19).
The next substantial obligation is a uniform actual Green response to
the two forward ray sources, including the source-tip attachment and
the two-node propagation. This is narrower than requesting the entire
original theorem, and is distinct from C1's general supported-force bound.

The original connected smooth obstacle/far-field problem, positive
thickness for this new geometry, a full M-control graph, and central
attachment remain outside this unit. The assignment's permitted
failed-source-asymptotic report is complete; its desired positive
central tip asymptotic is not established.


## Exact SHA256 source bindings

```text
8c2f32202c7a0c24c861553ae725854127b5cadf34927b453ba7ceb734dc5330  workers/xhigh3/TASK.md
064c7fe5c240f8af38f76e7ab722a4a846abb4e7329e4620f4267211ad68f815  PROBLEM.md
2a431b8a9263e9121c7485540b00f788308d186a403580f51f71035a5d2603ac  expert_guidance/GUIDANCE.md
3b775a5682bf22bd4c85dc8c9a8a5dcd5df98deddfd8c9d79b99a59f96549156  fact_graph/facts/9b5f259c2bbd5308.md
d82d2b02982b5b1ad2c30a2b049be7e2c6de697c307f2f72fffcd66d578d13ac  fact_graph/facts/7408e92180c4a7e1.md
02ab17e95d84c7c4c78f6d50c3267c319c8ddd4975f976cdee9d1f4a81fab347  fact_graph/facts/b878930cfbe3181a.md
88caffabb4fd7b2e9617f767bdb1931746ca23ba1da32261313c84afc6872383  workers/max4/drafts/C1_three_edge_two_scale_remainder.md
7bbc76dc85d25a46d5848147636b44b7dc238e1f02754c0bb08783e175956e1c  worker_report/max2/20261022T005024Z.md
a7ea3433030e8137ed6d1e26c8af5c66227178232476853a6277a181842a2d5d  tasks/max2_three_edge_uniform_inverse_20261022.md
8bc9ae2a8f383fcc472327d341c8bbaf49418865bbe908e92e5dc7c5cfde66ca  literature/papers/1401.2786v2.pdf
680960827ae6ce3da12d74e4fe1fafa46a7426b07369486b02a0506571a08c1c  literature/papers/1401.2786v2.txt
ec4c4354d9f9953aa55ee858b92525987b446da7b83defb3b713f42b48502970  workers/xhigh3/drafts/C2_actual_tip_forward_source.md
```

These bind the bytes read and published; they are not mathematical verification.
The whole AUTHOR proof string was also read back from GM with exact equality.
TASK remained unchanged when the report was prepared.

