# Shrinking sharp-action margin: bounded feasibility assessment

sub3, 2026-10-21 UTC. **AUTHOR advice, not a fact or a native gate.**
This is the new question in
`tasks/helper_sharp_margin_uniformity_20261021.md`. The frozen v2 payload
and the earlier 438-line audit plus 150-line supplement are unchanged.
No computation, actor, assignment, physical construction, or publication
is part of this assessment.

**Verdict: the proposed continuation closes at the level of a checkable
candidate argument.** For fixed suitable constants \(A_0,c_b>0\), take
\[
 N=K^{1/3},\qquad
 \eta_K=A_0\frac{\log K}{N},\qquad b_K=c_b\eta_K.
 \tag{1}
\]
Here \(A_0\) is the task's constant \(A\), renamed to distinguish it from
the metric coefficient below. For all sufficiently large \(K\), the
entire construction has polynomial losses and yields the candidate
\[
 \int_{\partial B}e^{2N\Gamma}|w|^2\,ds
 \le C\frac{K^{5/3+2A_0\Gamma_*}}{(\log K)^2}
 \le C K^P,\qquad P=5/3+2A_0\Gamma_*<\infty.       \tag{2}
\]
The finite-list analytic positive-curvature similarity class and all
incidences are exactly those of accepted 0cd/51d. The bound is for the
complete actual current \(w=K^{-1}\partial_\nu U\).
\(\Gamma_*\) is any uniform upper bound for the specified two-path action.
The displayed polynomial exponent is convenient, not asserted optimal.

The new substantive checks are an explicit scaled-cylinder estimate,
a trace bound with its width dependence, and the complete-layer
attenuation \(\inf_y\operatorname{Im}z(s,y,t)\asymp t^{3/2}\).
Replacing the old unspecified attenuation constant by a constant times
\(b\) would be wrong. The correct \(b^{3/2}\) rate still suffices in (1).

There is a credible, precise consumer: polynomial propagation of an
already established full-action weighted *bulk residual* to an absolute
weighted current error. It does not supply that residual, a nonzero
creeping coefficient, or any relative/phase lower bound. The distinction
is spelled out below before the worker-readiness assessment.

**Inputs and status.**

The new energy input is the arbitrary-forcing bootstrap (9), (15) in
GM `7d16dcb69786a56e`, as represented by the unchanged
`workers/max3/drafts/W_action_submission_candidate_v2.json`.
It remains UNVERIFIED according to this task; it is not cited as an
accepted predecessor. The present argument is a quantitative extension
of that mechanism, not substitution into its fixed-eta theorem.

Successful project-pinned native readbacks supplied:

- `0cd40f0fda527b7d`: accepted exact cylinder construction and inverse
  argument, and proof §3's complete outgoing layer, sectorial membership,
  physical traces, and exhaustive source commutator. These are reused at
  their stated scope. Its fixed-width constants alone do not prove (2).
- `51d952a7eaff5c6e`, conclusion (2):
  \(\|q\|_{L^2(\partial B)}\le CK\), for the actual coefficient-one
  incident plane. Its cap lower conclusion is not used here.
- `4a6b18fc73ef4082`, full statement, especially B and D: the actual
  first-pole barrier and the exact definition of the two-path action.
  Its existing fixed-subcritical consumer is not re-proved.

All new inequalities below remain advice for a worker to adopt, prove,
and submit through the single native correctness gate. In particular,
neither this report nor the earlier audit is a reusable fact.

**Objects and uniform constants.**

Fix finitely many analytic strictly convex reference bodies \(B_j\)
with everywhere positive curvature, numbers \(0<a_-\le a_+<\infty\)
and \(Z_0<\infty\), and
\(\mathcal C=\{aRB_j+v:a_-\le a\le a_+,\ R\in SO(2),\ |v|\le Z_0\}\).
For every \(B\in\mathcal C\) and \(\alpha\in\mathbb S^1\),
\(U=e^{iK\alpha\cdot x}+s_{\rm out}\) is the actual exterior
Dirichlet solution, with outgoing \(s_{\rm out}\),
\(q=\partial_\nu U\), and \(w=q/K\). Constants may depend on this
fixed family and the fixed cutoff/mollifier and parameter choices,
but not on \(B,\alpha,K\).

Write \(\omega=e^{i\pi/3}\), \(c_0=\sqrt3/2\),
\(m=\kappa^{2/3}\), and \(\lambda=2^{-1/3}(\sqrt3/2)a_1\), with
\(-a_1\) the first negative zero of Ai. Parametrize the complete boundary
periodically by arclength, with \(\nu'=\kappa X'\). On \(C_b\), put
\[
 \mathcal A=1+\omega\kappa(s)t,\qquad
 P_K=-\omega^{-2}\mathcal A^{-1}\partial_t(\mathcal A\partial_t)
      -\mathcal A^{-1}\partial_s(\mathcal A^{-1}\partial_s)-K^2.
 \tag{3}
\]
The domain is periodic \(H^2(C_b)\) with zero traces at both \(t=0,b\).
Norms use real \(ds\,dt\). Fix \(0<b_0\le1\) small using only the
family. Curvature has uniform positive lower and finite upper bounds;
the required curvature derivatives and perimeter are uniformly bounded.

Let \(\Gamma\) be zero on illumination and \(\lambda\) times the
smaller of the two shadow integrals of \(\kappa^{2/3}\,ds\) from the
actual tangencies. For example,
\[
 \Gamma_* =\frac\lambda2\sup_{B\in\mathcal C}
                        \int_{\partial B}\kappa^{2/3}\,ds <\infty
 \tag{4}
\]
is a sufficient uniform upper bound. The illuminated arc is a nonempty
arc; the smaller shadow action is at most half the total action period.

Use exactly v2's action-coordinate mollifier at width \(N^{-1}\),
and set \(\Phi=(1-\eta)\lambda N d_{I,N}\). Uniformly for
\(0<\eta\le1/2\),
\[
 |\Phi-(1-\eta)N\Gamma|\le C,\quad
 |\Phi'|\le(1-\eta)\lambda Nm,\quad
 |\Phi''|\le C_0N^2.                                  \tag{5}
\]
The actual mollifier has one fixed \(C_0\), independent of \(b,\eta,K\).
For the abstract operator estimates we keep \(C_0\) visible.
This smoothing retains both tangencies and the action switch. In
particular, \(e^\Phi\) is uniformly bounded on illumination and
\(\ell\le2/N\), whereas globally it is at most \(C e^{\Gamma_*N}\).

**1. What the arbitrary-forcing bootstrap permits.**

For \(Q=e^\Phi P_Ke^{-\Phi}\), \(f=Qu\), and \(F=\|f\|_2\), retain
v2's definitions
\[
 H=\int m|u|^2,\quad D=\int m|u_s|^2,\quad
 T=\int|u_t|^2,\quad V=\int\kappa t|u|^2,\quad
 S=\int\kappa t|u_s|^2,\quad R=F\sqrt H,\quad
 E=T+S+K^2V.
\]
The only bootstrap inputs needed here are
\[
 E\le C(K^{4/3}H+R),\qquad D\le C(K^2H+R),             \tag{6}
\]
and v2 (15), with its \(CKH\) term retained:
\[
 c_0(1-C_*b)(T+2K^2V)
 \le2(1-\eta)\lambda(1+C_*b)K^{4/3}H
       +C_{\rm err}KH+C_RR.                          \tag{7}
\]
Their constants are independent of \(0<b\le b_0\), \(\eta\), and
\(K\) above the preliminary threshold. They do not involve \(C_0\):
\(\Phi''\) has been integrated into the exact weak identity, not
estimated or dropped. This report does not repeat those fixed-eta tests.

The Dirichlet Airy inequality gives
\(c_0(T+2K^2V)\ge2\lambda K^{4/3}H\). Consequently the exact gap
before absorption is
\[
 2\lambda[\eta-C_*b(2-\eta)]K^{4/3}H
       \le C_{\rm err}KH+C_R F\sqrt H.                \tag{8}
\]
A sufficient regime is
\[
 0<\eta\le\tfrac12,\quad 0<b\le b_0,\quad
 C_*b\le\eta/4,\quad \eta N\ge2C_{\rm err}/\lambda.   \tag{9}
\]
It yields, for arbitrary forcing, with a uniform constant,
\[
 \|u\|_2\le C\eta^{-1}K^{-4/3}F,\qquad
 \|u_t\|_2\le C\eta^{-1}K^{-2/3}F,\qquad
 \|u_s\|_2\le C\eta^{-1}K^{-1/3}F.                    \tag{10}
\]
For example, substitute the first estimate into (6):
\(E\le C(\eta^{-2}+\eta^{-1})K^{-4/3}F^2\) and
\(D\le C(\eta^{-2}K^{-2/3}+\eta^{-1}K^{-4/3})F^2\).
Thus no forcing term is declared small relative to \(H\).

Choose once
\[
 0<c_b\le\min\{b_0,1,(4C_*)^{-1}\},\qquad
 A_0\ge\max\{1,2C_{\rm err}/\lambda\}.               \tag{11}
\]
Then (1) satisfies (9) for all sufficiently large \(K\ge e\), after
ensuring \(\eta_K\le1/2\). More generally a fixed positive \(A_0\)
would suffice with a larger threshold. The error/gap ratio is
\(O((A_0\log K)^{-1})\); the \(CKH\) error has not disappeared.

There is no \(\eta=0\) assertion. The leading frozen first Airy mode
still cancels at the critical slope and its matching real detuning.
We use a positive margin at every frequency, then compare two weights
on a compact boundary. That is consistent with the frozen obstruction.

**2. A scaled-cylinder H² estimate, including curvature terms.**

In fact the differential part of (3) has a width-uniform estimate;
a generic unspecified thin-domain regularity constant is unnecessary.
Here is its derivation, on the fixed cylinder after rescaling.

Set \(\tau=t/b\), \(v(s,\tau)=u(s,b\tau)\),
\(h=(P_K+K^2)u\), and \(\widetilde h(s,\tau)=h(s,b\tau)\). Put
\[
 \mathcal A_b=1+\omega\kappa b\tau,\quad
 a_b=\omega^{-2}\mathcal A_b,\quad d_b=\mathcal A_b^{-1}.
\]
The exact equation is
\[
 -b^{-2}\partial_\tau(a_bv_\tau)-\partial_s(d_bv_s)
                 =\mathcal A_b\widetilde h,\qquad
 v|_{\tau=0,1}=0.                                    \tag{12}
\]
Rotation by \(\omega\) makes both principal coefficients coercive:
\[
 \operatorname{Re}(\omega a_b)=\tfrac12+\kappa b\tau,
 \qquad
 \operatorname{Re}(\omega d_b)
       =\frac{1/2+\kappa b\tau}{|\mathcal A_b|^2}\ge c>0.
\]
Keep the curvature derivatives explicitly:
\[
 (a_b)_s=\omega^{-1}\kappa' b\tau,\quad
 (d_b)_s=-\omega\kappa'b\tau\mathcal A_b^{-2},\quad
 (a_b)_\tau=\omega^{-1}\kappa b.                      \tag{13}
\]
In particular the first two are \(O(b)\), and
\(b^{-2}(a_b)_\tau v_\tau\) is controlled by the anisotropic
first derivative \(b^{-1}v_\tau\), with a uniform coefficient.

All norms in the next paragraph are on \(s\times(0,1)\). Let
\[
 X_b^2=\|v_s\|_2^2+b^{-2}\|v_\tau\|_2^2,\qquad
 Y_b^2=\|v_{ss}\|_2^2+b^{-2}\|v_{s\tau}\|_2^2.
\]
Test (12) against \(\bar v\), rotate, and take real parts. This gives
\(X_b^2\le C\|\widetilde h\|_2\|v\|_2\).
Test against \(-\bar v_{ss}\) and integrate once in \(s\). Apart from
the positive terms controlling \(Y_b^2\), the two coefficient terms are
exactly
\[
 \int b^{-2}(a_b)_s v_\tau\overline{v_{s\tau}}
       +(d_b)_s v_s\overline{v_{ss}}.
\]
They are bounded by \(C X_bY_b\) (indeed by \(CbX_bY_b\)).
The forcing pairs directly with \(v_{ss}\), so
\[
 Y_b\le C(\|\widetilde h\|_2+X_b).
\]
There are no discarded end terms: for smooth Dirichlet functions all
tangential derivatives of \(v\) vanish at each flat end. Tangential
difference quotients give the same estimate for weak solutions, without
differentiating the forcing. Periodicity handles the tangential seam.

Solve (12) for \(b^{-2}v_{\tau\tau}\). Formula (13), the bounded
inverse of \(a_b\), and the preceding estimate give
\[
 b^{-2}\|v_{\tau\tau}\|_2
       \le C(\|\widetilde h\|_2+X_b+Y_b).
\]
Using \(X_b\le C(\|\widetilde h\|_2+\|v\|_2)\), and restoring the
common factor \(b^{1/2}\) in the norms, proves
\[
 \|u\|_{H^2(C_b)}
       \le C\bigl(\|P_Ku\|_2+(1+K^2)\|u\|_2\bigr),
                 \qquad 0<b\le b_0.                  \tag{14}
\]
The constant is independent of width and frequency. This argument uses
the exact variable coefficients, the tangential curvature terms, and
both Dirichlet ends. It neither invokes an isotropic estimate on (12)
with an untracked ellipticity ratio nor assumes a width-independent
extension operator.

To apply it to \(Qu=f\), use the full expanded conjugation:
\[
 Q=P_K+2\mathcal A^{-2}g\partial_s
       +\mathcal A^{-2}g'
       -\mathcal A^{-3}\mathcal A_sg-\mathcal A^{-2}g^2,
       \qquad g=\Phi'.                               \tag{15}
\]
Here \(\mathcal A_s=\omega\kappa't\), including its curvature
derivative. Equations (5), (10) imply
\[
 \|P_Ku\|_2
 \le F+C\eta^{-1}F+C(1+C_0)\eta^{-1}K^{-2/3}F.
\]
Therefore
\[
 \|u\|_{H^2(C_b)}
 \le C\eta^{-1}\bigl[K^{2/3}+1+(1+C_0)K^{-2/3}\bigr]F.
 \tag{16}
\]
This is the explicit \(C_0\) ledger. Fixed \(C_0\) is harmless; an
arbitrarily growing unspecified \(C_0\) must not be absorbed silently.

For existence at the widths in (1), the accepted unweighted variational
argument in 0cd applies at each finite \(K\). Its elementary Airy split
requires only \(b\gg K^{-2/3}\), which (1) satisfies. Its rotated weak
form is coercive for each such \(K\), and the difference-quotient
argument above gives the strong domain. Conjugation by the smooth
\(e^\Phi\) gives existence for \(Q\). Its multiplier norm is not used
to estimate the inverse. For the actual field below, the a priori
estimates alone already suffice.

**3. The normal trace and its explicit width dependence.**

For \(v=u_t\), the fundamental theorem of calculus, averaged over
\(0<t<b\), gives the elementary Hilbert-valued trace inequality
\[
 \|u_t(\cdot,0)\|_2^2
 \le b^{-1}\|u_t\|_2^2+2\|u_t\|_2\|u_{tt}\|_2.       \tag{17}
\]
Thus even the generic \(H^2\)-to-\(L^2\) normal trace costs at most
\(C b^{-1/2}\) for \(b\le1\). This is a proved polynomial dependence.
Using the more useful separate derivative estimates (10), (16) yields
\[
 \|u_t(\cdot,0)\|_2^2
 \le C\eta^{-2}
       \left[1+(b^{-1}+1+C_0)K^{-4/3}\right]F^2.       \tag{18}
\]
The intermediate term \(K^{-2/3}\) from (16) is bounded by 1 here.
At (1), \(b^{-1}K^{-4/3}=O(K^{-1}/\log K)\); hence
\[
 \|u_t(\cdot,0)\|_2\le C\eta_K^{-1}F.                \tag{19}
\]
The improvement over using the whole \(H^2\) norm in the trace is only
an elementary estimate. It is why (2) can use \(5/3\) in place of a
larger finite polynomial exponent.

**4. The complete layer's actual shallow-depth minimum.**

For a boundary evaluation point \(X=X(s)\) and any source point
\(y\in\partial B\), set
\[
 r=|X-y|,\quad h=(X-y)\cdot\nu(X),\quad
 D=r^2+2\omega th+\omega^2t^2,
 \quad z=\sqrt D
\]
with the same exterior branch as 0cd. Uniform strict convexity on this
finite compact family gives
\[
 c_h r^2\le h\le C_h r^2,
 \qquad 0\le h\le r.                                 \tag{20}
\]
To justify the first pair globally, the ratio \(h/r^2\) extends to
\(\kappa(s)/2\) at the diagonal by the arclength Taylor expansion.
Away from the diagonal it is continuous and strictly positive: a
strictly convex supporting line has only one contact point. Compactness
of each full curve and of the allowed similarities gives both uniform
bounds. This step includes remote source points, not just a local arc.

Exactly,
\[
 \operatorname{Re}D=r^2+th-t^2/2,\qquad
 \operatorname{Im}D=\sqrt3(th+t^2/2)>0.               \tag{21}
\]
If \(r\ge t\), the real part is at least \(r^2/2\); if \(r<t\),
the imaginary part is at least \(\sqrt3t^2/2\). Together with
\(|D|\le(r+t)^2\), these show
\[
 c(r+t)\le |z|\le r+t.                              \tag{22}
\]
The three summands of \(D\) have arguments \(0,\pi/3,2\pi/3\)
and nonnegative coefficients. Thus \(0<\arg z\le\pi/3\), so
\(\operatorname{Re}z\asymp r+t\). Dividing (21) by
\(2\operatorname{Re}z\), rather than confusing \(D\) with its square
root, gives the two-sided bound
\[
 \operatorname{Im}z
  \asymp\frac{t(h+t)}{r+t}
  \asymp\frac{t(r^2+t)}{r+t}.                         \tag{23}
\]
For \(0<t\le b_0\le1\), splitting at \(r=\sqrt t\) gives
\[
 \operatorname{Im}z\ge c t^{3/2}
                         \quad\hbox{for every }s,y. \tag{24}
\]
For example, below that split use \(r+t\le2\sqrt t\) and the \(t\)
in the numerator; above it use \(r+t\le2r\) and the \(r^2\) term.

This scale really occurs. Take
\(y=X(s+a\sqrt t)\) in a uniform arclength chart, with a fixed
positive \(a\). Then \(r\asymp\sqrt t\), \(h\asymp t\), and (23)
gives \(\operatorname{Im}z\le C t^{3/2}\). More explicitly the local
leading term is
\[
 \operatorname{Im}z
  =\frac{\sqrt3}{4}(\kappa(s)a+a^{-1})t^{3/2}
       +o(t^{3/2})
\]
for fixed \(a>0\). At \(y=X\) itself, by contrast,
\(z=\omega t\), whose imaginary part is \(c_0t\). Thus approaching
source points at arclength scale \(\sqrt t\), not the diagonal point
itself, force the smaller minimum. In particular,
\[
 \inf_{y\in\partial B}\operatorname{Im}z(s,y,t)
                      \asymp t^{3/2}                \tag{25}
\]
uniformly. A lower bound \(ct\) over the complete source is false.

At \(t\asymp b\), (22) gives \(K|z|\ge cKb\). The bounds on the
required kernel derivatives are explicit too:
\[
 z_t=(\omega h+\omega^2t)/z,\qquad
 z_s=\mathcal A(X-y)\cdot X'/z,
 \qquad |z_t|+|z_s|\le C.                            \tag{26}
\]
Hankel's large-argument expansion and its first derivative are uniform
on the fixed sector \(0\le\arg(Kz)\le\pi/3\), including arguments
approaching the positive real axis. The relevant formulas are
[DLMF 10.17.5](https://dlmf.nist.gov/10.17#E5) and
[10.17.11](https://dlmf.nist.gov/10.17#E11). For \(Kb\) sufficiently
large they give
\[
 |H_0^{(1)}(Kz)|+|(H_0^{(1)})'(Kz)|
       \le C(Kb)^{-1/2}e^{-cKb^{3/2}}.
\]
Using the *whole* actual density in
\[
 s_c(s,t)=-\int_{\partial B}(i/4)H_0^{(1)}(Kz(s,y,t))q(y)\,ds_y
 \tag{27}
\]
and \(\|q\|_1\le CK\), from 51d(2) and the perimeter bound, yields
\[
 |s_c|\le CK^{1/2}b^{-1/2}e^{-cKb^{3/2}},\qquad
 |\partial_t s_c|\le CK^{3/2}b^{-1/2}e^{-cKb^{3/2}}
                           \quad(t\asymp b).          \tag{28}
\]
Only this first normal derivative occurs in the layer commutator.
There is no hidden request for a uniform high-frequency derivative bound
on \(q\), and no selection of a favorable subset of source points.

**5. Every cutoff residual on the shrinking collar.**

Choose fixed smooth base cutoffs \(\zeta_*,\eta_{1,*}\), equal to one
near zero and zero near one, with derivative supports in a fixed
\([\theta,1-\theta]\subset(0,1)\). Use
\[
 \zeta_b(t)=\zeta_*(t/b),\quad
 \eta_{1,b}(t)=\eta_{1,*}(t/b),\quad
 \eta_{0,K}(t)=\eta_{\rm base}(Kt).
\]
Their first and second normal derivatives cost \(b^{-1},b^{-2}\)
and \(K,K^2\), respectively. The width \(b_K\) depends only on
frequency, so it introduces no tangential derivative.
Retain 0cd's \(\chi_N\), with two transition strips
\(1/N\le\ell\le2/N\), and derivatives \(O(N),O(N^2)\).
For large \(K\), it is one throughout the interior shadow containing
the arclength cusp and the possibly different action-switch point.

At every finite \(K\) in the regime, restrict 0cd's sectorial layer to
\(0<t<b_K\). Its qualitative \(H^2\) membership and physical traces
remain valid by restriction; no uniform derivative norm for \(q\) is
inferred from this membership. Set
\[
 p_c=e^{iK\alpha\cdot(X+\omega t\nu)},\qquad
 U_c=\zeta_b s_c+
     [(1-\chi_N)\eta_{0,K}+\chi_N\eta_{1,b}]p_c.
 \tag{29}
\]
Because \(Kb_K\to\infty\), the illumination cutoff lies strictly
inside the collar, in a region where the other base cutoffs are one.
Both ends of \(U_c\) have zero Dirichlet trace and exactly
\[
 \partial_t U_c|_{t=0}=\omega q,
 \qquad |p_c|=e^{-c_0Kt(\alpha\cdot\nu)}.              \tag{30}
\]
The density, its phase, incident coefficient one, and outgoing branch
are unchanged for every such finite \(K\).

For any scalar cutoff \(h\), the full commutator is
\[
 [P_K,h]v=-\omega^{-2}
       [2h_tv_t+(h_{tt}+\mathcal A^{-1}\mathcal A_t h_t)v]
       -2\mathcal A^{-2}h_sv_s
       -\mathcal A^{-2}h_{ss}v
       +\mathcal A^{-3}\mathcal A_s h_sv.              \tag{31}
\]
Here \(\mathcal A_t=\omega\kappa\) and
\(\mathcal A_s=\omega\kappa't\). There is no mixed second derivative
and hence no omitted \(\chi_N'\eta_{1,b}'\) term. With
\(f_K=P_KU_c\), the following four classes exhaust (31).

| Residual | Explicit weighted \(L^2(C_b)\) bound |
| --- | --- |
| \([P_K,\zeta_b]s_c\) | \(C(K^{3/2}b^{-1}+K^{1/2}b^{-2})\exp[-cKb^{3/2}+\Gamma_*N]\) |
| Normal derivatives of \((1-\chi_N)\eta_{0,K}\) | \(CK^{3/2}\) |
| Tangential derivatives of \(\chi_N(\eta_{1,b}-\eta_{0,K})\) | \(Cb^{1/2}(K N^{1/2}+N^{3/2})\) |
| Normal derivatives of \(\chi_N\eta_{1,b}\) | \(C(Kb^{-1/2}+b^{-3/2})\exp[-cKb/N+C]\), once \(Kb\) dominates \(N\) |

The first row uses (28), the two cutoff derivative costs, and a
\(b^{1/2}\) volume factor. The lower-order \(\mathcal A_t\) term
fits the same bound. Thus its smallness is quantified, rather than
deduced from an unspecified fixed-depth constant.

For the second row, the normal support has length \(O(K^{-1})\).
On illumination the possible incident growth is bounded since
\(Kt\le2\); wherever \(1-\chi_N\ne0\), the action weight is bounded
because the point is illuminated or \(\ell\le2/N\). All terms are
pointwise \(O(K^2)\).

For the third row, the two strips have total length \(O(N^{-1})\),
the normal length is at most \(b\), the weight is bounded, and
\(|p_c|\le1\). Their pointwise cost is
\(C(NK+N^2+bN)\); the \(bN\) is the tangential curvature term in
(31) and is absorbed in the displayed bound.

For the last row, uniform curvature gives
\(\alpha\cdot\nu\ge c\ell\) throughout shadow, while
\(\Gamma\le C\ell\). On the derivative support \(t\ge\theta b\),
\[
 e^\Phi|p_c|\le C e^{-(cKb-CN)\ell}.
\]
For \(cKb\ge2CN\) and \(\ell\ge1/N\), this is at most
\(Ce^{-c'Kb/N}\). The factors \(Kb^{-1}+b^{-2}\) and the
\(b^{1/2}\) volume factor give precisely the fourth row.

Under (1), the two decaying exponent scales are
\[
 Kb_K^{3/2}=(c_bA_0)^{3/2}K^{1/2}(\log K)^{3/2},
 \qquad Kb_K/N=c_bA_0K^{1/3}\log K.                  \tag{32}
\]
The first dominates \(\Gamma_*N\) and all logarithms of the
polynomial prefactors. The second likewise dominates all such
logarithms. Both corresponding residuals are therefore smaller than
every fixed inverse power of \(K\). The third row is
\(O(K\sqrt{\log K})\), and the second remains the largest bound.
Consequently, with constants uniform in incidence and the family,
\[
 F_K:=\|e^\Phi f_K\|_2\le CK^{3/2}.                  \tag{33}
\]
This also checks \(b_K\gg K^{-1}\), both glancing strips, both action
paths, and the switch. No single-path approximation has entered.

**6. Parameter ledger and passage to exact action.**

The following ledger collects all frequency-dependent requirements.
Only fixed constants and the final sufficiently large threshold are
chosen; no unspecified \(C_\eta\) is evaluated at \(\eta_K\).

| Requirement | Value or check in (1) |
| --- | --- |
| Leading geometric error | \(C_*b_K\le\eta_K/4\) by (11) |
| Retained \(CKH\) error | \(\eta_KN=A_0\log K\), eventually above its fixed threshold |
| Action smoothing | Error \(O(1)\) in exponent; \(\lvert\Phi''\rvert\le C_0N^2\) with fixed \(C_0\) |
| Coefficients / thin-domain regularity | \(b_K\le b_0\); (12)–(16) give uniform differential \(H^2\) constants |
| Normal trace correction | \(b_K^{-1}K^{-4/3}=O(K^{-1}/\log K)\) |
| Accepted unweighted existence proof | \(b_KK^{2/3}=c_bA_0K^{1/3}\log K\to\infty\) |
| Illumination cutoff and Hankel argument | \(Kb_K=c_bA_0K^{2/3}\log K\to\infty\) |
| Complete-layer exponential margin | \(Kb_K^{3/2}/N=(c_bA_0)^{3/2}K^{1/6}(\log K)^{3/2}\to\infty\) |
| Shadow normal-cutoff margin | \(Kb_K/N=c_bA_0N\log K\) |
| Weight conversion at the endpoint | \(e^{\eta_KN\Gamma}\le K^{A_0\Gamma_*}\) |

Apply (18) to \(u=e^\Phi U_c\), with \(Qu=e^\Phi f_K\). Since
\(\Phi\) is independent of \(t\), (30) gives
\[
 \|e^\Phi q\|_2^2\le C\eta_K^{-2}F_K^2
                       \le C\eta_K^{-2}K^3.
\]
Divide by \(K^2\) and use (5):
\[
 \int e^{2(1-\eta_K)N\Gamma}|w|^2\,ds
                         \le C\eta_K^{-2}K.           \tag{34}
\]
Finally
\(e^{N\Gamma-\Phi}\le C e^{\eta_KN\Gamma}
                         \le C K^{A_0\Gamma_*}\).
This proves the candidate implication (2) from the stated energy seed
and the explicit new estimates. Even the coarser generic trace after
(17) would give a finite exponent \(10/3+2A_0\Gamma_*\); endpoint
feasibility does not depend on optimizing the trace.

The bound is asserted for \(K\ge K_0\), as in the original auxiliary
high-frequency results. All fields and identities used at each such
finite \(K\) are exact. There is no source-at-infinity limit, no
exchange of a trace limit with \(K\to\infty\), and no use of a finite
Airy expansion to define the actual density.

**7. What a future complete-source error could consume.**

There is a stronger useful interface in the argument than the actual
upper bound alone. Let \(e_K\) be an exact error on this same collar,
periodic and in the two-ended Dirichlet \(H^2\) domain, and let
\(r_K=P_Ke_K\). The arbitrary-forcing estimate gives
\[
 \left\|e^{N\Gamma}K^{-1}\partial_t e_K|_0\right\|_2
 \le C\frac{K^{A_0\Gamma_*-2/3}}{\log K}
                          \|e^{N\Gamma}r_K\|_2.      \tag{35}
\]
Indeed \(e^\Phi\le Ce^{N\Gamma}\), apply (19), and then use the
polynomial conversion in the opposite direction at the boundary.
The harmless unit-modulus factor \(\omega^{-1}\) converts to the
physical normal current. The same \(\Gamma\) weights the bulk residual
independently of \(t\).

Thus, **if** a genuine complete-source parametrix supplies
\(\|e^{N\Gamma}r_K\|_2\le C_MK^{-M}\), its normalized current error
has full-action weighted norm at most
\[
 C_M (\log K)^{-1}K^{-M-2/3+A_0\Gamma_*}.             \tag{36}
\]
A fixed sufficiently large algebraic order can pay this loss. With a
fixed positive eta, this particular conversion instead loses
\(e^{\eta N\Gamma_*}\), which no fixed algebraic order pays.
This is the concrete obstruction removed by the shrinking margin.

The hypotheses in (35) are essential. A nonzero boundary mismatch must
first be lifted with controlled weighted norms and included in the
residual. A bulk construction must retain the exact complete source,
both paths and all its cutoff/interface defects. The standard DGS/ER
unweighted algebraic boundary remainder does not establish the weighted
bulk hypothesis in (35): on a fixed deep-shadow arc, multiplying an
\(O(K^{-M})\) bound by \(e^{N\Gamma}\) is still exponentially costly.
The upper bound (2) cannot supply this missing residual estimate.

Even (36) is an absolute weighted \(L^2\) error, not a pointwise error
relative to the possibly cancelling two-path sum. For a conditional
norm-relative conclusion one would additionally need, for example,
\(\|e^{N\Gamma}w_{\rm lead}\|_{L^2(E)}\ge cK^{-B}\) on the relevant
set, and then an error order beating \(K^{-B}\). No such lower estimate
is proved here. A lower bound for a real-phase Gram minimum requires
quantitative control in every real phase direction; nonzero complex
norm alone does not give it.

This leaves the earlier source audits' missing inputs intact:
coefficient-one plane-wave normalization of a complete complex creeping
formula, nonzero first coefficients, a properly weighted remainder,
interference and phase separation on the desired caps, and any subsequent
growing-weight comparison/overlap. It adds one explicit error-propagation
tool, without claiming that those constructions or lower inputs now
exist. No ZF83/84 normalization or source-distance limit is silently
upgraded, and no inaccessible appendix is invoked.

**8. Compatibility with accepted 4a and the existing consumers.**

The endpoint in (2) is the curvature action \(N\Gamma\), not an
arbitrary constant \(\gamma N\ell\) with \(\gamma>t_c\), and not a
pressure weight \(tN a\cdot Y\). Accepted 4a-B says:

- At \(t=t_c(r_j)\), the complete scaled pressure matrix has minimum
  eigenvalue at least \(c_Z(\log K)^2\).
- At any fixed \(t>t_c(r_j)\), it grows faster than every fixed
  polynomial, and a constant-distance norm with \(\gamma>t_c(r_j)\)
  is impossible with any fixed polynomial bound.

The first statement permits polynomial growth and therefore does not
contradict (2). On the same sequence, at the controlling outer critical
parameter, the two-path action geometry gives
\(t_c(r_+)d\cdot Y_j\le\Gamma_{K,j}+O(E_K)\) uniformly. The
\(O(E_K)\) includes the perturbed critical slope; it must not be reduced
to only the smaller tangency-coordinate error. Since \(NE_K\to0\)
and bounded cone parameters add only a bounded exponential factor, (2)
would give a polynomial pressure upper bound after the \(N^4\)
normalization. It does not give a finite endpoint profile or endpoint
tightness. For a fixed supercritical parameter the pressure/action
difference is positive on suitable portions already near tangency;
the weight ratio can be exponentially large. Equation (2) supplies no
polynomial upper bound for those supercritical matrices.

Nor does \(\Gamma/\ell\) exceed the first-pole constant uniformly:
near a tangency it tends to \(\lambda\kappa_g^{2/3}\). In particular,
the reference tangent defining \(t_c\) blocks replacing (2) by a
constant-distance estimate with a larger rate. These definitions,
rather than an inference from an upper bound to a lower bound, explain
compatibility with accepted 4a-B.

The already accepted 4a-D consumer only needs fixed-eta estimates on
compact strictly subcritical intervals. It receives no new lower or
phase conclusion from the stronger upper bound (2). R017's complete
physical phases and C093–C095's complete actual-source feedback remain
the positive baselines. The construction uses their relevant lesson—
keep the original full source—without transferring a three-dimensional
theorem or re-proving the historical corpus.

**9. Worker-readiness and the actual first unpaid step.**

There is now a specific worker-ready *upper/absolute-error* candidate:
combine the exact v2 arbitrary-forcing energy proof with (12)–(18),
(20)–(33), and conclude (2) and the Dirichlet residual interface (35).
The proof obligations are explicit, finite, and do not require a new
physical construction. A worker must independently adopt these additions
and include the unaccepted energy seed in a complete eventual proof;
accepted 0cd and 51d alone do not imply the claim.

Its credible consumer is exactly (35), contingent on a complete
full-action weighted parametrix defect. That defect, together with the
noncancellation/phase lower inputs, is the next unpaid mathematical
arrow. There is no identified existing theorem in the two earlier
audits that automatically pays it. If no such residual construction is
being pursued, (2) remains a stronger upper estimate and by itself does
not advance CAP_N or the all-weight bridge.

Accordingly this assessment does **not** recommend extra standing W
allocation, another gate now, or a new global-shadow construction. It
supports a bounded adoption by an existing W worker only when main has
a concrete use for the quantified residual interface. It neither edits
the fixed-eta payload nor asks main to repeat its completed audit.

**Reading and provenance.**

The fixed parent-project PROBLEM and current GUIDANCE were read. This
helper home has no separate PROBLEM/OPERATOR files; the explicit task
provides its bounded role, and the parent reporting/history context was
consulted. No worker-local memory was read.

The 588-line prior audit was read as the existing handoff. The actual v2
payload was read for its arbitrary-forcing constants, strong conjugation,
and complete source definitions; this was not a second fixed-eta audit.
The earlier [two-phase source audit](two_phase_creeping_source_audit.md)
and [sharp upper-source audit](sharp_action_actual_source_upper_audit.md)
were read to preserve their precise lower and phase qualifications.
Fresh native readbacks were of 0cd (proof
§§1–3 used), 51d (statement, only conclusion (2) used), and 4a
(statement, especially B/D). Explicit-project MCP requests failed;
project-pinned requests without that argument succeeded. Status claims
above use the successful readbacks and the present task's candidate
status, not the failed requests.

The only fresh public mathematical lookup was DLMF §10.17, specifically
the Hankel/derivative sector ranges and the complex-argument remainder
formulas. The earlier ZF, DGS/ER and Hargé–Lebeau source readings are
inherited from the linked notes; no new full-paper read is claimed.

| Read-only input | SHA-256 at this assessment |
| --- | --- |
| `workers/max3/drafts/W_action_submission_candidate_v2.json` | `387fb7fce55f16b112ac1a1af7e2884c734846fad8f9dcafaf85952d7549930b` |
| `literature/notes/sharp_action_full_candidate_audit.md` | `231deb7621f1ce084e7273ddb89452f4aea3c139fb8070aa6852a378608ae51b` |
| `literature/notes/two_phase_creeping_source_audit.md` | `a7eeb205837a35fa386d125b5cb93cecda79dd78de3ade789e4a8d5c722feff8` |
| `literature/notes/sharp_action_actual_source_upper_audit.md` | `63aee6e4785d80ef38ea880a7db1919f130936b07bb9f15bfc1652e71e5de89e` |

This new note is the sole requested deliverable. No frozen proof,
fact graph, global-memory entry, worker assignment, Goal, or actor state
was changed.
