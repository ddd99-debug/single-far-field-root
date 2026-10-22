# Exposed joint-source limit: exact trace compatibility and the first unpaid full-collar interface

execution_backend: PHAROS. Worker stage11n, continuation round46, 2026-10-22.
Status: AUTHOR_UNVERIFIED BOUNDED FAILURE of the requested full-Y consumer.
No fact_submit is authorized or performed. The internal propositions below are
one proof attempt, not facts available for downstream citation.

## Fixed physical objects

Fix k>0, d in S², and p(x)=exp(ik d·x) with coefficient exactly one.
Freeze one entire final finite design of accepted fact 0344a2af43a272ae,
with its accepted predecessor be009316fe50f7a8. All of its channels,
their endpoints and nonzero real rows r_p in R³, the full three-dimensional
cavity kernel, real symmetric tuning matrix A, six-control root u_h,
background, and complete complement are retained.

In coordinates with e3=d, B and C are the solid tori
B={(sqrt(x1²+x2²)-32/k)²+x3²<(8/k)²} and
C={(sqrt(x1²+x2²)-32/k)²+x3²<(8/k-delta)²},
where delta>0 is the accepted fixed inward-continuation gap.
Let Gamma=partial C, Sigma=partial B, and let nu and N point from
the respective materials into their fluids. The accepted family D_h,
h>0 sufficiently small, is legal CB, lies in B with gap at least delta,
and has connected B\closure(D_h). Its actual field is U_h=p+s_h.

The already frozen observation domain is
K={dist(x,Sigma)<=delta/4}, O_eta={dist(z,K)<eta},
and ||v||_Y=max(sup_(O_eta)|v|,4pi||v^infty||_C0(S²)).
Here v is outgoing, v^infty is its ordinary far field, and 4pi v^infty
is its entire complex FF4. Neither K nor eta is replaced by a smaller
collar in the conclusion of this probe.

Let V=U_C, let W be the accepted continuation of U_B to G_C, and put
g=W|Gamma. Write P_C^+ for the full outgoing exterior Dirichlet map
and P_y^+ for its physical-area delta-trace kernel. Then W=V+P_C^+g.
Put
H_j^+=sum_p r_pj P_(y_p)^+, F=(H^+)^infty,
G=F*F>0, b_j=4pi F_j(-d), M=A-ikG,
c=M^(-1)b=rho(1,i,0)^t, U_*=V+H^+c.
G is real symmetric and all its cross terms are included.
The frozen finite-design discrepancy is U_*-W=H^+c-P_C^+g, not zero
by convention and not replaced by its small upper bound.

Take a nonempty open control region P inside the protected exposed
annulus, with its closure separated from every endpoint. The physical
wall on a neighborhood of closure(P) is exactly Gamma for all small h.
Use compactly supported real smooth f,r on P, with integral_P r dS=0.
Their physical data are
a_h(f,r)=-q_h f+i r/(4 conjugate(q_h)),
a_*(f,r)=-q f+i r/(4 conjugate(q)),
where q_h=partial_nu U_h and
q=q_ext=partial_nu V+sum_j c_j partial_nu H_j^+.
The accepted fixed positive annular margin bounds |q_h| and |q| below
on the support. No normalization of q is made. The factor 1/4 is the
accepted N37 normalized-response convention.

## Complete limiting response, with no retuning

Let K_j^+=partial_nu H_j^+|P and write K^+ as a column.
For complex smooth data a supported in P define
E_* a=P_C^+a+H^+ M^(-1) integral_P K^+ a dS.                 (1)
The second term is forced feedback, not three free amplitudes.
The corresponding actual operator is E_(D_h)^+ with the six seed
controls held at their base values u_h. No simultaneous retuning is
part of this response convention.

The internal argument proves, for every fixed sufficiently smooth
supported a, E_(D_h)^+a -> E_*a in the original full Y norm.
It also proves the convergence for a=a_h(f,r), with f,r fixed, and a
uniform bound from a fixed C² profile norm to Y at this frozen design.
This statement concerns the normalized linear response fields. It
does not assert a uniform nonlinear N37 realization.

## Actual outer preparation and actual targets

Choose a fixed positive outward parallel displacement t, small enough
for the complete normal collar of B, and put Sigma_t={y+tN(y)}.
Its actual enclosed body is B_t and its normal is N_t(y+tN)=N(y).
t is independent of h and is not the leakage scale
tau_h=h³exp(-mu/h). The complete outer solvers E_t^± and DtN maps
Lambda_t^± belong to B_t.

Define, for j=h or *,
T_j=U_j|Sigma_t, Q_j=partial_(N_t)U_j,
Delta_j=Im(conjugate(Q_j)Lambda_t^-T_j),
Pi_j=k||F_(E_t^+T_j)||_L2(S²)²/(16pi²).
When integral_(Sigma_t) Delta_j²>0, the ACTUAL R2B33 canonical scalar is
sigma_j=Pi_j Delta_j/integral_(Sigma_t)Delta_j².
It is real and uses the actual physical area.

The full outgoing targets, initially on G_(B_t), are exactly
z_j=-T_j-Q_j sigma_j,
Z_j=E_t^+z_j=U_(B_t)-U_j-E_t^+(Q_j sigma_j).                 (2)
The original U_(B_t)-U_B contribution is retained. In particular,
Z_*=(U_(B_t)-W)-(H^+c-P_C^+g)-E_t^+(Q_*sigma_*).
Neither -U_* nor a freely chosen outgoing target is substituted.

A finite-design eligibility condition is required for the R2B33
small-preparation branch: the actual seed error on a fixed complete
collar must be sufficiently small relative to t. The internal smooth
argument proves its constants using only B and its full exterior
solvers, before design selection. Accepted0344 permits selecting one
design to meet this condition and then freezing it. For an arbitrary
previously frozen design that has not met it, the denominator condition
must instead be checked; no free further reduction of its error is
allowed. The packet treats this as an explicit eligibility branch,
not as an automatic consequence of “finite design.”

## Exact result in the trace topology

Let H_t=H^(1/2)(Sigma_t;C) viewed as a real Hilbert space.
Set
lambda_*=i(Q_*-Lambda_t^-T_*),
ell_*(z)=Re integral_(Sigma_t) z conjugate(lambda_*),
and K_*(f,r)=E_*a_*(f,r)|Sigma_t.

The internal proof classifies the limiting trace annihilator:
Ann_R Ran K_*=R lambda_*, with lambda_* nonzero.             (3)
All limiting mouth distributions are included in this statement.
The incoming adjoint is not the incoming Dirichlet solution for the
filled housing alone. Its finite feedback is written explicitly in P.

The original-source and radiation identities give
ell_*(T_*)=-Pi_*, ell_*(Q_*sigma)=integral sigma Delta_*,
ell_*(z_*)=0.                                               (4)
Thus the ACTUAL canonical target is compatible with (3), not merely
with a proposed compatibility criterion.

If d_*=||z_*||_H_t>0, every 0<kappa<1 and every fixed integer s>=2
admit one pair f,r with a finite bound
||f||_C^s+||r||_C^s<=B_(design,t,kappa,s),
independent of h, such that K_*(f,r) approximates z_* to kappa d_*/4
and the same profiles approximate z_h in H_t to relative error at most
kappa for every sufficiently small positive h. This is a trace-norm
result only. The support and mean constraint are independent of h
because the actual wall and actual area are identical on P.

If z_*=0, then Z_*=0 on G_(B_t), and zero profiles have absolute error
o(1) on the trace. This gives no comparable relative error for nonzero
z_h, no exact finite-h pair, and no proof that z_h eventually vanishes.
The nonzero branch is not asserted without testing this actual target.

## First failing full-Y interface

The requested full-Y conclusion is NOT obtained.

The provided R2B33 continuation is on G_(B_t) united with a smaller
complete collar C_(2b) around Sigma, with a smaller complex tube.
In the read reconciliation card one first chooses
8a_o<delta/8, b<a_o/16, t<=b/4.
Consequently 2b<delta/512, whereas the frozen K reaches inward to
normal depth delta/4. The given target domain does not contain K,
let alone O_eta. Its norm is not the original Y.

The first unproved same-target statement is that the ACTUAL fields (2)
have a common homogeneous/holomorphic continuation covering the frozen
full observation domain, with a margin sufficient to transfer trace
approximation to Y, and that Z_h -> Z_* in that norm. The supplied
outer-preparation source does not prove it. Nor does accepted A36,
whose output is H^s for s<=1/2. The internal trace compatibility proof
does not prove it either.

P includes a Helmholtz point-source test showing why outgoingness,
arbitrarily small error on the supplied smaller collar, and the exact
single real compatibility condition do not by themselves imply
continuation to K. This is a test of that inference, NOT an original
target, a new physical source, or a counterexample to this fixed design.

Therefore this packet is a bounded failure at the full-domain,
same-target input. It does not decide whether the missing continuation
or a direct full-Y approximation theorem is true for the actual target.
It does not claim cheap controls, a changing-design budget, nonlinear
closure, or a strict original equal-FF4 pair.
