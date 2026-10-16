# Actual ambient Green transport and a paid exit period

Proof of T_ambient_local_exit_Q1, as stated in STATEMENT_PACKET_003.md.
AUTHOR_RESEARCH; no independent acceptance of this packet. This is not T_Q1.

The sole imported physical foundation is local-C048, Appendix F section 2,
data/c143.refs/C048_P.md lines 1-46. Its complete proof was read. For each
fixed smooth bounded obstacle with connected exterior and fixed real
kappa>0 it proves unique outgoing Dirichlet solvability for H^(1/2) data,
bounded fixed-annular H1 and H^(-1/2) normal trace, smooth traces for smooth
data, differentiated radiation asymptotics and Rellich uniqueness. Interior
resonances are allowed. No uniform changing-obstacle inverse is assumed.

The exact positive-problem norm payment, full Green signs, entire plane
compensation, full sharp definition and legitimate fluid comparison are
in the complete carrying PROOF_PACKET_002.md sections 1-2. Its sections 4-5
carry the explicit two-sign B_D/z tail and compact-gap full-germ chains.
Those exact proof portions, not merely their earlier verdict, are reused.
No packet001 theorem is a carrying premise. All new source-transport and
exit arguments are given below. D is normalized exactly as in packet002;
the original phase is never replaced.
## 1. The actual local input, without a source analyticity assumption

Let D be an equal-data admissible smooth CB competitor. Let y(t) be a
complex target path holomorphic near real t_*, with a nonincident fixed
REAL-source continuation of the full u_D and u_D^sharp germs up to t_*.
At y_*=y(t_*)=R+iI, assume I!=0 and that the only real source incidence is
v_* in Gamma_D. Assume v_* lies in the OPEN physical exterior G_K and has
a relative open source-wall neighborhood whose exterior-D collar lies in
the infinity-connected common fluid. These are local hypotheses, not
automatic consequences of connected CB boundary.

By actual Rellich comparison and ordinary interior regularity, u_K is
defined and analytic on a full real neighborhood of that source patch.
There it agrees with u_D from the exterior-D side. Therefore on the real
patch u_K=0 and its full gradient equals gamma_D nu_D, including where
gamma_D=0. No nonzero normal derivative is needed in what follows.

Put d=dist(v_*,Gamma_K)>0 and r=d/8. For w in Gamma_K and ||h||<r,

    |q_w(v_*+h)-|v_*-w|^2| <=(17/64)|v_*-w|^2.

Thus the fixed physical reference Green representation gives the actual
holomorphic germs u_K and u_K^sharp on B(v_*,r), with a common physical
source root. Define m=sqrt(47)d/8, M=|v_*|+1+r and

    C0=exp(kappa M)/(4pi m),
    C1=C0(kappa+1/m)M/m,
    A=exp(kappa r)+N_K sqrt(area(Gamma_K))sqrt(C0^2+C1^2).       (AG1)

Then |u_K|,|u_K^sharp|<=A there. This uses only the fixed real positive
reference problem, with N_K paid as in packet 002, not an assumed analytic
norm of competitor data. Cauchy estimates give, for example,

    ||grad u_K||,||grad u_K^sharp||<=12 A/r on B(v_*,r/4).      (AG2)

Indeed at each such point one-variable coordinate disks of radius r/2
are contained in B(v_*,r), giving each derivative <=2A/r; 12 is a loose
common bound. Put p=exp(i kappa delta.v), p^-=exp(-i kappa delta.v).
The ACTUAL scattered germs w=u_K-p and w^sharp=u_K^sharp-p^- therefore
have bounds A_s=A+exp(kappa r) and B_s=12A/r+kappa exp(kappa r) for their
values and gradients on the smaller source ball.

The complete source two-form is

    alpha_sigma[w]
      =i_(w grad_v Phi_sigma-Phi_sigma grad_v w)
                                        (dv1 wedge dv2 wedge dv3),
    Phi_sigma=exp(sigma i kappa sqrt(q_y(v)))/(4pi sqrt(q_y(v))). (AG3)

For each fixed y and compatible root, d_v alpha_sigma[w]=0 off q=0,
since BOTH w and Phi_sigma solve Helmholtz in v. Its surface pullback
is exactly w partial_nu Phi_sigma-Phi_sigma partial_nu w times oriented
surface measure. Initially w=-p and partial_nu w=gamma_D-partial_nu p,
so (AG3) retains both physical source terms with their original signs.
On moved ambient sources w is generally not -p: use (AG3), not a continued
free single-layer density. The fully reflected form uses w^sharp and
sigma=-1 and is fixed before any restriction.

## 2. An explicit ambient divisor chart

Let J=|I|>0. Real incidence gives |v_*-R|=J and (v_*-R).I=0. Take an
oriented real orthonormal basis with e1=I/J, e2=(v_*-R)/J and a compatible
e3. Write v=v_*+s e1+t e2+w3 e3. At y_*, the target coordinates relative
to v_* are (iJ,-J,0), and

    q_(y_*)(v)=s^2+t^2+w3^2-2iJs+2Jt,
    partial_s q_(y_*)(v_*)=-2iJ.                            (AG4)

This ambient derivative is nonzero regardless of gamma_D or the geometry
of the real tangent plane of D. No complexification of D is used.

Choose

    0<b<=min(r/(16sqrt(3)),J/128),  0<epsilon<=b/512.          (AG5)

For every ||y-y_*||<epsilon, there is a single jointly holomorphic inverse

    s=Psi_y(xi,t,w3),
    |xi|<Jb, |t|<b/2, |w3|<b/2, |s|<2b,
    q_y(v_*+Psi_y e1+t e2+w3 e3)=xi.                       (AG6)

Here is a direct quantitative check. If a_j are the coordinates of y-v_*,
iterate

    s -> s+[q_y(v_*+s e1+t e2+w3 e3)-xi]/(2iJ).

On |s|<=2b its derivative has modulus at most (2b+epsilon)/J<1/60.
At s=0 the modulus is less than 1.01b: at y_* the numerator is
t^2+w3^2+2Jt-xi, of modulus <=b^2/2+2Jb, and target perturbation adds
at most 2(sqrt(2)J+b/sqrt(2))epsilon+epsilon^2. The contraction maps
the closed 2b disk strictly into itself. It proves (AG6), uniformly on
the displayed product, and |q_s|>J there. The entire inverse region is
inside B(v_*,r/4), so its actual source field and all derivatives are paid
by (AG1)-(AG2). All source coordinates, not just points of a curve, are
covered.

Choose a real smooth source disk W0 about v_* with closure contained in
B(v_*,b/64), and a smaller disk W1 compactly inside W0. Shrink W0 to lie
in the stipulated visible patch. Let chi be a smooth source cutoff equal
to one on W1 and zero near the boundary of W0. It is used only in a chain
isotopy, never as a replacement for any source density or field.

The unique-incidence hypothesis gives

    eta_out=min_(v in Gamma_D\W1)|q_(y_*)(v)|>0,
    M_D=max_(v in Gamma_D)||y_*-v||.                         (AG7)

Take epsilon smaller, if needed, so epsilon<=1 and

    (14M_D+49)epsilon<=eta_out/4.                           (AG8)

An additional smallness bound in the finite C1 norm of chi and the chosen
smooth real chart keeps the isotopy C1-small; this is real source geometry,
not an analytic trace assumption. For an ambient smooth extension with
gradient bound C_chi, epsilon<=1/[100(C_chi+1)] suffices together with (AG5).
The integral argument also works for oriented smooth chains and does not
require a separate assertion of global embeddedness of the moved surface.

Choose a precontact nonincident entry target y0 with ||y0-y_*||<epsilon/4.
For v in W0 define H_y(v) by preserving t,w3 and replacing s with

    Psi_y(q_(y0)(v),t,w3).

All these arguments lie strictly inside (AG6). The inverse derivative
bound and |q_y(v)-q_(y0)(v)|<=3J||y-y0|| give

    q_y(H_y(v))=q_(y0)(v),
    ||H_y(v)-v||<=3||y-y0||<=6epsilon.                     (AG9)

The derivative in v differs from the identity by at most
12||y-y0||/J on a slightly enlarged small source patch, directly by
differentiating the quadratic equation. Set

    T_y(v)=v+chi(v)(H_y(v)-v) on W0,
    T_y(v)=v on the remaining real wall.                   (AG10)

On W1 its q value is the nonzero initial one. Off W1, including the
transition annulus, its q differs from q_(y_*)(v) by at most
14M_D epsilon+49epsilon^2<=eta_out/4. Thus no moved source is incident.
Moreover ||T_y(v)-v_*||<b/32 on W0, and its transverse coordinates t,w3
are unchanged. Both the moved patch and the original real patch therefore
lie in the SAME inverse region (AG6), with |q_y|<Jb/4 and |t|,|w3|<b/64.
The strict margins will also pay the exit identification below.

## 3. Full actual germ, full source bound, and the entry identification

On W0 use T_y^*alpha_+[w]; on the unmodified complement use the ORIGINAL
actual scattered traces -p and gamma_D-partial_nu p. Choose the root to
match the full incoming real-cycle root at y0. The target ball is simply
connected and every moved q is nonzero; the initial lift supplies a
compatible square root, smooth in source and holomorphic in the target.
It agrees on the common patch boundary because T_y is the identity there.

Let eta_in=min_(W1)|q_(y0)(v)|>0 and eta=min(eta_in,eta_out/2). On this
target ball all roots have modulus at least sqrt(eta). Let M_s bound
||y-T_y(v)||, for example M_D+7epsilon. Put

    K0=exp(kappa M_s)/(4pi sqrt(eta)),
    K1=K0(kappa+1/sqrt(eta)) M_s/sqrt(eta).                  (AG11)

The patch integral has modulus at most

    4 area(W0)(A_s K1+B_s K0),                            (AG12)

after the stated C1 shrink. The unchanged complement has bound

    area(Gamma_D) K1
          +[||gamma_D||L1(Gamma_D)+kappa area(Gamma_D)]K0.  (AG13)

The real L1 trace is finite by the fixed smooth positive exterior problem
in C048; it is an actual real-problem input, not an unknown continuation
norm. The same estimates hold for the full sharp germ. Add the original
plane value and apply Cauchy on smaller target polydisks to bound every
transverse derivative. Thus the complete integral is a holomorphic full
three-variable target germ on a ball containing y_*. No scalar-only
continuation is substituted for this claim.

For all complex y sufficiently close to y0, the entire straight isotopy
v -> v+lambda chi(v)(H_y(v)-v), 0<=lambda<=1, stays nonincident and inside
the paid source ball on its moved part. The side boundary is fixed. Stokes
on this real three-chain and d alpha_+[w]=0 identify the transported and
original full integrals for EVERY y in that neighborhood. This proves
equality of FULL incoming germs. A value match just at y0 would not suffice.
The reflected incoming form has the identical argument. Applying Stokes
separately to alpha[u_K] and alpha[p] also shows that the original entire
plane compensation continues consistently; no source term is suppressed.

## 4. An explicit primitive for the FULL ambient form at exit

Let y_b be ANY target in the constructed ball at which the original real
Gamma_D is nonincident. In (AG6), take the ramified coordinate xi=zeta^2.
The source cover has the genuine product domain

    0<|zeta|<sqrt(Jb), |t|<b/2, |w3|<b/2.                 (AG14)

Pull back the SAME actual full Green form alpha_sigma[w] by

    V_y(zeta,t,w3)
       =v_*+Psi_y(zeta^2,t,w3)e1+t e2+w3 e3.

Call the resulting closed holomorphic two-form Omega_sigma. It may have
poles at zeta=0, which is excluded in (AG14). No continuation through that
divisor is claimed or needed for the FULL form. It is closed because
(AG3) is closed in the ambient source space; this is the point for which
the actual Helmholtz Cauchy pair, including the moved nonzero trace, matters.

Write, with z=zeta and h=w3 solely in this display,

    Omega_sigma=A(z,t,h) dz wedge dt
                 +B(z,t,h) dz wedge dh+C(z,t,h) dt wedge dh.

On the ENTIRE product (AG14) it has the explicit holomorphic primitive

    beta_sigma=
      -[integral_0^1 (t A+h B)(z,lambda t,lambda h) d lambda] dz
      +[integral_0^1 lambda C(z,lambda t,lambda h) d lambda]
                                                    (t dh-h dt). (AG15)

To check it, use the source-fiber contraction
H_lambda(z,t,h)=(z,lambda t,lambda h). The usual differentiation of its
pullback gives d beta=H_1^*Omega-H_0^*Omega-K(d Omega)=Omega:
d Omega=0, and H_0 depends on only ONE complex variable, so its pullback
of a holomorphic two-form is zero. Equivalently differentiation of (AG15)
and the coefficient identity C_z-B_t+A_h=0 give d beta=Omega directly.
This is a full three-variable ambient-source primitive, not a replacement
of the two-variable density by values on a curve. The fiber contraction
holds z FIXED, so it never crosses the kernel divisor. The entire contracted
source lies in the paid inverse region, where w and grad w have (AG1)-(AG2).
Its norm is bounded by the fiber lengths times the finite full-form
coefficient bounds on any closed subregion with |z|>=z_min>0; those follow
from (AG11), (AG1)-(AG2), and the displayed inverse derivative bound.

For comparison, on the analytic ZERO-surface chart of journal 009 the
single-layer primitive is the simpler ramified integral from zeta=0,
verified there from the actual G. Both calculations are valid within
their own domains. The ambient calculation does NOT assume that zero
trace survives movement off that surface.

## 5. Exact exit reset, including the root and the full germ

The actual transported patch is nonincident by section 2. At y_b the real
patch is nonincident too. Since W0 is a real disk, its q has a continuous
root. Match its sign to the unchanged complement at one boundary point;
the connected boundary and continuity match it on the entire boundary.
Thus the roots and orientations of the two patches agree at their boundary.
Their lifts in (AG14) form a CLOSED difference two-chain C. All its points
lie in that same product chart, as paid after (AG10).

By (AG15) and Stokes on the closed chain itself,

    integral_C Omega_+[u_K-p]=0,
    integral_C Omega_-[u_K^sharp-p^-]=0.                  (AG16)

There is no need to presume that C bounds in an arbitrary collar. The
explicit primitive is already defined on every point of C; its construction
uses only the fixed-zeta fiber contractions inside (AG14). The actual full
Green forms, lifted boundaries, and chart determinants are all retained.

All strict chart inclusions and nonincidence inequalities persist for a
small full complex neighborhood of y_b, with roots fixed by this matching.
The same proof therefore identifies FULL exit germs. The continued fields
at exit are exactly their complete real-cycle Green formulas with the
matched exit root. This pays the step that a local crossing lemma by itself
does not establish. The matching root need not be the outgoing positive
root on a distant tail; its eventual constant sign must still be tracked.

## 6. The precise new relative-wall restriction

Assume the initial visible reference patch at b=Q rho e1 of packet 002.
Suppose there are finitely many disjoint ordered closed parameter intervals
[a_j,b_j] containing every real source incidence along QY(z), with all
endpoints and their complement nonincident. For each interval require:

* Its first contact is at a unique real source v_j lying in OPEN G_K,
  with the stipulated visible exterior-D collar.
* Choose the source disk, the nonincident entry, and the local target ball
  by (AG1)-(AG10) at that contact. The ENTIRE interval subpath QY([a_j,b_j])
  lies in this one ball, with its entry and exit nonincident. One may choose
  a_j as the precontact entry used in the construction.

There is NO nonzero-gamma condition and NO analyticity condition on D in
this restricted result. These explicit locality/visibility conditions are
conditions of the intermediate exclusion, not amendments to T_Q1.

No equal-data competitor satisfies them. Indeed the two-variable reference
wall zero germs are paid by packet 002's actual interior regularity and
visibility argument. They propagate along each nonincident segment with
its concrete compact source gap. Sections 3 and 5 carry them through each
block and RESET them to the actual full REAL source cycle at its exit.
After finitely many blocks there is a complete fixed-real-source continuation
to the positive tail. The source root there is sigma z h0 with one constant
sigma in {+1,-1}, because Gamma_D is connected. Thus

    p(QY(z))=sigma S_sigma gamma_D(QY(z)),
    p^-(QY(z))=sigma S_(-sigma) bar(gamma_D)(QY(z)).           (AG17)

Packet 002's paid bound B_D/z applies to BOTH signs. Multiplication retains
the original coefficient-one phase and yields 1<=B_D^2/z^2, a contradiction
for z>max(48R_D,B_D). The result includes every positive frequency and every
original unit incidence direction, without excluding interior resonances.

In contrapositive form, an equal-data pair with a visible initial reference
patch must have some required source excursion that is not exhausted by
finitely many these paid visible resetting blocks. An isolated visible
first contact OUTSIDE K is locally removable even if its actual normal
trace vanishes; but its incidence excursion need not end before leaving
the paid target ball. That latter global issue is NOT solved by (AG16).

## 7. Hostile tests and remaining open arrow

The source neighborhood must be ambiently inside the ACTUAL u_K domain.
This fails for strictly nested or hidden patches; merely being a smooth
wall or a noncharacteristic point does not pay it. The central theorem is
not rederived by this route and no larger central radius is claimed.

The local formula would also apply to a general smooth representation patch
where a known actual ambient Helmholtz field supplies BOTH traces. That is
appropriate: its exact Green periods must be preserved too. The relative
wall implication additionally uses the actual zero wall at the initial
reference patch, the actual equal-data comparison at the moved source
patch, and the original two-phase contradiction. It makes no universal
geometry-only source-avoidance assertion for smaller representation surfaces.

A single transverse real intersection already present throughout nearby
parameters does not meet the precontact input. This construction cannot
erase it by declaring a small arbitrary collar sufficient. Nor does a
finite chain of pointwise inverse charts supply the ONE product region
needed in (AG15)-(AG16) for a long global excursion.

Packet 001's nontrivial far return remains a countercheck: its global
returned cycle is not identified by this local product primitive with
matching lifted boundaries. Source cycles, full germs, physical branches,
incidences, source singularities and artificial cuts remain distinct.

First open arrow: control a source excursion after it leaves every paid
visible local block, including the hidden/strictly nested cases, or obtain
an independent complete-wall exclusion. This journal proves a conditional
local-to-tail implication; it does not establish its block hypotheses for
all admissible D. T_Q1 and general CB remain UNRESOLVED. No independent
acceptance, global novelty, numerical scattering or Lean claim is made.

## 8. Ambient principal part with all source directions retained

Use the actual ambient scattered germ w=u_K-p from section 1, the source
coordinates (xi=q,t,h), v=V(xi,t,h), and J_c=det(dV/d(xi,t,h)). Thus
the Euclidean volume pulls back to J_c dxi wedge dt wedge dh. This J_c
includes the inverse coordinate derivative; it is not an area factor that
may be dropped. Let R=v-y and Z=grad_v w. Their SOURCE coordinate components
are

    R^xi=2xi, R^t=R.e2, R^h=R.e3,
    Z^xi=2R.grad_v w, Z^t=grad_v w.e2, Z^h=grad_v w.e3.

In particular Z^t is an ambient Euclidean gradient component, generally
NOT the t derivative of the composed function w(V(xi,t,h)). The contractions
of the full volume are

    i_R Omega=J_c[2xi dt wedge dh-R^t dxi wedge dh+R^h dxi wedge dt],
    i_Z Omega=J_c[Z^xi dt wedge dh-Z^t dxi wedge dh+Z^h dxi wedge dt].

Put xi=zeta^2, dxi=2zeta d zeta. The scalar coefficients in the FULL form
alpha=w i_(grad Phi)Omega-Phi i_Z Omega are

    Phi=e^(sigma i kappa zeta)/(4pi zeta),
    grad Phi=e^(sigma i kappa zeta)(sigma i kappa zeta-1)
                                                   R/(4pi zeta^3).

Since exp(a)(a-1)=-1+O(a^2), the only singular terms of its pullback are

    zeta^-2 d zeta wedge beta0 + zeta^-1 gamma0,

where evaluation below is at xi=0:

    beta0=(J_c w/(2pi))[-R^h dt+R^t dh],
    gamma0=-(J_c/(4pi))[2w+Z^xi] dt wedge dh.

There is NO zeta^-1 d zeta residue. Every geometric and source coefficient
is holomorphic in zeta^2. The apparent zeta^-3 contribution to dt wedge dh
is reduced to zeta^-1 precisely by R^xi=2xi; the missing dxi Jacobian would
give the wrong conclusion.

Closedness gives gamma0=-d_(t,h) beta0. This can also be checked directly:
div R=3 and R^xi=2xi imply, at xi=0,

    partial_t(J_c R^t)+partial_h(J_c R^h)=J_c.

Adding derivatives of w gives d beta0=J_c(w+R.grad w)/(2pi) dt wedge dh,
which is exactly -gamma0. The singular part is therefore

    d(-zeta^-1 beta0).

After subtraction the two-form is holomorphic and closed on the full
product polydisk. Its radial contraction to the origin gives an ordinary
holomorphic primitive. Hence the FULL ambient Green form has a single-valued
meromorphic primitive with at most a simple pole. This agrees with journal
010's fixed-zeta fiber primitive and its zero exit period. The full-gradient
and double-layer terms are essential to this calculation.

The same formulas hold for the entire plane separately and for the actual
full sharp germ. They neither extend the source domain nor identify two
unmatched lifted patch boundaries. The original source patch can be merely
smooth: all analyticity used here belongs to the already paid ambient w.


## 9. Exact source-scope hostile test

A fixed strictly nested smooth D has a sufficiently small outward real
offset surface still inside K and at positive distance from D. The actual
u_D is analytic on a distance-paid full neighborhood of each offset point,
by its own actual real-source Green representation. Its two-trace Green
form represents the same exterior germ; the moved trace is generally
nonzero. Thus local actual ambient data can also be paid on representation
surfaces in strict nesting. The present theorem does not claim otherwise.
The global cycle and its continued actual data remain unpaid, and a
universal bounded-cycle assertion from local clearance alone is false as
a proposed shortcut in the reference analytic-collar hostile test.

Accordingly the conditional finite-block consequence in section 6 is not
the requested whole uniqueness result. The next specifically sound-soft
step must use the actual zero-wall relation S_+gamma_D=p throughout D and
its actual correlated trace, or refute a concrete attempted use. Those
identities and any new followthrough are outside this packet's new proof.
The later two-kernel period proposal is also outside the review target.

## Reproducibility and status

All calculations are symbolic displayed identities and analytic estimates;
there is no new numerical computation. Reconstruct the source inverse by
the displayed contraction, the actual norm by the fixed real problem, and
the two full-germ identifications by their stated closed-chain Stokes
arguments. REVIEW_READY_003.json binds every carrying proof and statement
by exact path, bytes and SHA-256. Independent review belongs to the outer
coordinator. A review checkpoint does not end the activation.