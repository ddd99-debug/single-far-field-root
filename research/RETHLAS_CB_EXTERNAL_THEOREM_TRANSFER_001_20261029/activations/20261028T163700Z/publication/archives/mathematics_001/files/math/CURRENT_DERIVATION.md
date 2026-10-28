# One physical test of the printed Appendix B identity

Status: **AUTHOR_RESEARCH — pending the root-arranged independent review.**
Terminal verdict: **CHECKPOINT**.
RH_MODE = RETHLAS_ONLY. Visibility: the supplied history-aware local author packet.

This is the one current author draft for `problem_id=TRANSFER`. It develops only the diagnostic selected in `input/CANDIDATE_CARD.md`. Native theorem registration remains BLOCKED; no registration, verifier, other model, search, formalization, or publication was invoked. The requested model/effort/tier is gpt-6-astra/ultra/priority; backend identity is not attested by that request.

The calculation below gives a physical realization of the already known local B.2 defect. The author finds no remaining internal mathematical gap relative to the explicitly stated ordinary direct-scattering foundations. This is not an independent correctness verdict. The conservative author research-value assessment is **NO_TRANSFERABLE_INPUT**: physical realization is a concrete addition to the checked M73 witness, but the algebra, translation covariance, and asymptotic tools are old or routine, and no new constraint for an equal-data CB pair results.

## Fixed original setting and foundations

Fix arbitrary \(k>0\) and \(d\in\mathbb S^2\) before selecting an obstacle. The sole physical incidence is
\[
p(x)=e^{ikd\cdot x},
\]
with coefficient exactly one. An original CB material is a nonempty bounded path-connected open set with compact connected smooth one-sided embedded complete \(C^\infty\) boundary and connected complete exterior \(G_D=\mathbb R^3\setminus\overline D\). Its actual total field satisfies
\[
(\Delta+k^2)U_D=0\text{ in }G_D,\qquad U_D=0\text{ on }\partial D,
\quad U_D=p+s_D,
\]
where only \(s_D\) is outgoing. The original FF4 convention is
\[
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}).
\]
The unresolved original target is equality of materials from equality of these complete complex far fields for all observation directions. No theorem about that target is submitted here. A ball-type example is used inside the original class; ball type is not added to the general target hypotheses.

The following ordinary analytical foundations are used, with their scopes stated explicitly. They are not conclusions imported from the Diao–Liu–Tao inverse theorem or from an old `correct` return.

1. For a bounded smooth sound-soft obstacle with connected exterior, any fixed entire incident Helmholtz wave has a unique scattered solution satisfying the outgoing radiation condition and the prescribed complete boundary trace. There is no exclusion of interior Dirichlet eigenvalues. The scattered field has the usual smooth far-field expansion, including the differentiated expansion when testing radiation after a translation.
2. Smooth local Dirichlet boundary regularity gives \(U\in C^m\) up to any compact smooth boundary patch for every finite \(m\). Interior distributional solutions of the constant-coefficient Helmholtz equation are real analytic; a solution zero on an open subset of a connected domain is zero throughout that domain.
3. Direct Rellich uniqueness says that an outgoing homogeneous exterior solution with zero complete far field vanishes outside an enclosing ball. Continuation then applies in its own connected exterior. This is direct field uniqueness, not inverse obstacle uniqueness.
4. Bilinear Green's second identity applies to smooth solutions on the bounded piecewise smooth orthant ball below. Edge and vertex sets have zero surface measure; one can equivalently exhaust by smoothly rounded domains. The elementary integrals of exponentially decaying polynomials are absolutely convergent.

These are the ordinary direct foundations also spelled out in the bound C087 and LAST_REVIEW texts. Their exact hypotheses are checked below; those texts' verdicts are not used to prove them. No additional paper theorem is being transferred as a black box.

## 1. Audit the printed rule before choosing a physical witness

Source: Huaian Diao, Hongyu Liu, Longyue Tao, *Stably Determining a generalised Impedance Obstacle from a Single Far-Field Pattern*, arXiv:2604.12835v1, `paper_id=DLT2604v1`, `equation_id=B.2` (an identity, not a theorem identifier). The local text is `input/external_local_only/DLT2604v1.txt`, lines 1777–1782. The exact local HTML equation group is `A2.E2X` and its subsequent rows. The HTML MathML alttext explicitly has a prime in the second anchored derivative, \(\partial_\nu u'\). There is no ambiguity on this point in the supplied HTML. No fresh PDF inspection is claimed.

The source's physical normal in (1.4), text line 95, points out of the material. Its test-domain normal is explicitly outward from \(P_h\), line 1186, and (6.20), lines 1312–1314. We use the latter for every integral in this section. At the anchored face it is the negative of the material normal.

Write
\[
\begin{gathered}
C=\{y_1,y_2,y_3>0\},\qquad P_h=C\cap B_h(0),\\
S_1=\{y_3=0,\ y_1,y_2>0\},\quad
S_2=\{y_2=0,\ y_1,y_3>0\},\quad
S_3=\{y_1=0,\ y_2,y_3>0\},\\
S_j^h=S_j\cap B_h,\qquad T_j=S_j\setminus S_j^h,\qquad
K_h=C\cap\partial B_h.
\end{gathered}
\]
The normals on \(S_1,S_2,S_3\) are respectively \(-e_3,-e_2,-e_1\); the cap normal is (y/h). These are the source's sector normals at \(\phi_0=\pi/2\). Full faces are mathematical sectors, not additional physical walls.

Let \(f\) be a Helmholtz solution smooth near \(\overline{P_h}\), let \(v=e^{\rho\cdot y}\), with \(\rho\cdot\rho=-k^2\) and \(\Re\rho_j<0\), and write \(f=P+E\), where \(P\) is the leading homogeneous Taylor polynomial. Define exactly the source's full-face left side
\[
 A(P,v)=\sum_{j=1}^3\int_{S_j}P\,\partial_\nu v
       -\sum_{j=2}^3\int_{S_j}v\,\partial_\nu P. \tag{1}
\]
Surface measure is understood in every face integral. Define the complete common remainder expression
\[
\begin{aligned}
 H(P,E,f,v;h)={}&-\sum_{j=1}^3\int_{S_j^h}E\,\partial_\nu v\\
 &+\sum_{j=1}^3\int_{T_j}P\,\partial_\nu v
 -\sum_{j=2}^3\int_{T_j}v\,\partial_\nu P\\
 &+\sum_{j=2}^3\int_{S_j^h}v\,\partial_\nu E
 +\int_{K_h}(v\,\partial_\nu f-f\,\partial_\nu v).
                                                        \tag{2}
\end{aligned}
\]
No term in (2) is suppressed. The tails integrate only \(P,v\), never a physical field extended through a solid.

Green's identity is
\[
\sum_{j=1}^3\int_{S_j^h}(f\partial_\nu v-v\partial_\nu f)
 +\int_{K_h}(f\partial_\nu v-v\partial_\nu f)=0.
\]
Insert \(f=P+E\), retain only the face-2 and face-3 derivatives of \(P\) on the left, and add the full-face tails. This gives, with no boundary condition used,
\[
A(P,v)=\int_{S_1^h}v\partial_\nu f+H(P,E,f,v;h). \tag{3}
\]
This is a direct rederivation of M73's equation \(G\), including every sign and domain.

For the source notation \(u'=f,u_0=v,u'_N=P,\delta u'_{N+1}=E\), and \(u=0\) on the anchor, the **printed** B.2 instead asserts
\[
A(P,v)=\int_{S_1^h}(f-u)\partial_\nu v
       -\int_{S_1^h}v\partial_\nu f+H(P,E,f,v;h). \tag{4, printed}
\]
Thus its exact left side minus its exact printed right side is
\[
\begin{aligned}
 R&=2\int_{S_1^h}v\partial_\nu f
       -\int_{S_1^h}(f-u)\partial_\nu v\\
  &=\int_{S_1^h}v\bigl(2\partial_\nu f+\rho_3 f\bigr),
       \qquad u|_{S_1^h}=0.                         \tag{5}
\end{aligned}
\]
The last sign uses \(\partial_\nu v=-\rho_3v\). Equations (3)–(5) are exact finite-domain comparisons; no asymptotic estimate or discarded cap produces this residual. Replacing (4) by (3) changes the printed identity. M73's other repaired left side \(D\) also changes the object and does not establish (4).

The source's Theorem 2.1 concerns admissible polygons/polyhedra under Definition 3.1 and specified a priori parameters. We do not assert that a smooth obstacle satisfies that global class. The tested assertion is only that the displayed local Green replacement becomes valid after requiring actual same-unit-plane scattering on a smooth legal flat patch. Section 6.1, lines 1130–1169, supplies the detailed local outside-material/full-ball and nonzero-value setup. We do not rely on Remark 2.1's different description of placement inside the reference material, nor import Section 7's hyperplane argument. Those issues are not new diagnostics in this task.

## 2. A globally legal smooth material with a flat patch

Use global coordinates \(x=(x',z)\in\mathbb R^2\times\mathbb R\), and set \(n=e_3\). Start with the unit ball \(B=B_1((0,0,-1))\). Its upper graph for \(|x'|<1\) is
\[
t_s(x')=-1+\sqrt{1-|x'|^2}.
\]
Choose a nonnegative \(C^\infty\) cutoff \(\beta(z)\), equal to one on \([-1/4,1/4]\), zero outside \((-1/2,1/2)\), and at most one. Choose \(0<r_-<r_+<1/4\) small enough that
\[
\sup_{|x'|\le r_+}|t_s(x')|<1/4,\qquad
\sup_{|x'|\le r_+}|t_s(x')|\,\|\beta'\|_\infty<1/2.
\]
Choose a smooth radial \(\chi(x')\in[0,1]\), equal to one for \(|x'|\le r_-\), with support in \(|x'|<r_+\). Taking it to be a smooth function of \(|x'|^2\) avoids any radial-origin smoothness issue. Extend
\[
m(x')=-\chi(x')t_s(x')
\]
by zero outside that disk. It is globally smooth, compactly supported, and nonnegative. The ambient map
\[
\Phi(x',z)=(x',z+m(x')\beta(z))                         \tag{6}
\]
has positive vertical derivative \(1+m\beta'>1/2\). On each vertical line it is strictly increasing, onto, and equal to the identity for large \(|z|\). The inverse function theorem gives a global smooth inverse; hence \(\Phi\) is a compactly supported diffeomorphism of \(\mathbb R^3\).

Set \(D=\Phi(B)\). The lower hemisphere is fixed. On the upper hemisphere in the cutoff disk, \(\beta(t_s)=1\), so its new graph is exactly
\[
t(x')=t_s(x')+m(x')=(1-\chi(x'))t_s(x')\le0.          \tag{7}
\]
The sphere is unchanged in a neighborhood outside the cutoff support; the join is smooth to all orders. Alternatively, smoothness of the entire joined surface follows directly from (6). The vertical fiber endpoints show that all of \(D\) lies in \(\{z<0\}\), with an open planar boundary disk \(\{|x'|<r_-,z=0\}\) and exterior locally above it.

Because \(D\) is the diffeomorphic image of a ball, it is nonempty, bounded, open, path connected, and ball type. Its entire boundary is a compact connected one-sided embedded smooth sphere. Also
\[
G_D=\Phi(\mathbb R^3\setminus\overline B)
\]
is connected. This proves both required connectivity statements without inferring exterior connectivity merely from a drawing. The construction can be fixed independently of \(k,d\); neither is selected to fit the material.

## 3. A nonzero normal trace of the actual response

Let \(U=U_D=p+s\) be the true exterior Dirichlet response for this complete material. On the flat disk put \(q=\partial_nU\), using fluid-side traces. It is smooth by local boundary regularity.

Suppose \(q\) were identically zero on a nonempty open subdisk. On a smaller cylinder about that subdisk define the **auxiliary** odd reflection
\[
W(x',z)=\begin{cases}U(x',z),&z\ge0,\\-U(x',-z),&z<0.\end{cases}
\]
This uses physical \(U\) only at \(z\ge0\). Since \(U=0\) on the plane, tangential first derivatives there are zero, and the two normal first derivatives of \(W\) agree. Integration by parts on the two half-cylinders consequently has no interface jump or delta source: \(W\) is a distributional Helmholtz solution. It is analytic by the constant-coefficient interior regularity fact.

Both \(W(x',0)\) and \(\partial_3W(x',0)\) vanish on the chosen subdisk. The recurrence
\[
\partial_3^{j+2}W=-(\Delta_{x'}+k^2)\partial_3^jW
\]
then makes all normal and tangential Taylor derivatives vanish at an interior point of that disk. Analyticity makes \(W\), and hence physical \(U\) in a fluid open set, zero. Continuation on connected \(G_D\) gives \(U=0\) everywhere in its exterior. This contradicts \(|p|=1\) and \(s=O(|x|^{-1})\) at infinity. Thus \(q\) cannot vanish identically on any nonempty open flat subpatch.

Choose one \(x_0=(x'_0,0)\) in the disk such that
\[
q_0=q(x_0)\ne0.                                      \tag{8}
\]
It is fixed before \(\delta\) or \(\tau\). The reflected \(W\) is only a local proof device; it is not used as a physical field in any solid, on any artificial face, or at infinity.

In local coordinates \(y=x-x_0\), set \(u(y)=U(x_0+y)\). Its incident part is exactly
\[
p(x_0+y)=e^{ikd\cdot x_0}e^{ikd\cdot y}.              \tag{9}
\]
We retain this factor. In particular \(q_0\) is the derivative of the physical \(U\), without division by \(e^{ikd\cdot x_0}\) or by any incident amplitude.

## 4. Exact translation, all walls, and actual fluid balls

For \(\delta>0\), define \(D_\delta=D-\delta n\) and
\[
\alpha_\delta=e^{-ik\delta d\cdot n},\qquad
\widehat f_\delta(x)=\alpha_\delta U(x+\delta n).
                                                               \tag{10}
\]
For every \(x\in G_{D_\delta}\), its translated argument belongs to \(G_D\); Helmholtz is translation invariant. For every point of the **complete** wall \(\partial D_\delta\), the argument is on \(\partial D\), so the trace is zero. Its incident term is
\[
\alpha_\delta p(x+\delta n)=p(x).
\]
Its scattered term is precisely \(\alpha_\delta s(x+\delta n)\), which is outgoing by the translated outgoing expansion. Direct uniqueness therefore proves \(\widehat f_\delta=U_{D_\delta}\), with the original coefficient-one illumination, not an adjusted illumination.

At global observation points \(r\theta\), expanding \(|r\theta+\delta n|=r+\delta\theta\cdot n+O(r^{-1})\) gives in FF4
\[
F_{D_\delta}(\theta)=e^{-ik\delta(d-\theta)\cdot n}F_D(\theta).
                                                               \tag{11}
\]
Thus, in particular,
\[
\|F_{D_\delta}-F_D\|_{L^2(\mathbb S^2)}
 \le2k\delta\|F_D\|_{L^2(\mathbb S^2)}.                 \tag{12}
\]
This is an estimate for the full complex patterns, not merely their intensities. It is not equality of data. Indeed \(F_D\not\equiv0\): otherwise direct Rellich and continuation give \(s=0\), contradicting \(p\ne0\) on the wall. Its continuity makes it nonzero on some angular open set. For \(0<\delta<\pi/k\), equality in (11) with \(F_{D_\delta}=F_D\) would require \((d-\theta)\cdot n=0\) on that open set, an impossibility. Also \(D_\delta\ne D\), since the supremum of their vertical coordinates is respectively \(-\delta\) and \(0\).

Define the local actual comparison field
\[
f_\delta(y)=U_{D_\delta}(x_0+y)
           =\alpha_\delta U(x_0+y+\delta n).            \tag{13}
\]
Its incident part, like that of \(u\), is (9). Take \(h=\delta/2\). Since \(\overline{D_\delta}\subset\{z\le-\delta\}\), the closed ball \(\overline B_h(x_0)\) lies strictly in \(G_{D_\delta}\), with vertical clearance at least \(\delta/2\). The nearest wall point to \(x_0\) is \(x_0-\delta n\), at distance \(\delta\). For sufficiently small \(\delta\), \(P_h+x_0\) lies in both actual exteriors, \(S_1^h+x_0\) is in the physical flat patch of \(D\), and \(u=0\) there. Its other finite faces and its cap are artificial and are retained. The anchor is visible from infinity along the positive vertical ray. No nesting of the two global materials is assumed.

## 5. Uniform bounds obtained from the fixed physical field

Choose a fixed compact upper half-cylinder about \(x_0\), with tangential closure strictly inside the flat patch. Let \(M_j\) bound all derivatives of the fixed \(U\) up to order \(j\) there. Each \(M_j<\infty\) by smooth fluid-side boundary regularity. Decrease a fixed \(\delta_0>0\) so that all translated arguments in (13), for \(|y|\le\delta/2\) and \(0<\delta<\delta_0\), stay in that half-cylinder, at heights between \(\delta/2\) and \(3\delta/2\).

The following constants depend on \(k,d,D,x_0\) and that fixed cylinder, but not on \(\delta\):
\[
\|f_\delta\|_{C^0(\overline B_h)}\le C\delta,\qquad
\sup_{\overline B_h}|\nabla f_\delta|\le C,\qquad
\|f_\delta\|_{C^j(\overline B_h)}\le C_j\quad(j\ge1).   \tag{14}
\]
Here the first bound follows by integrating \(\partial_3U\) from its zero trace at height zero. The higher bounds are bounds on a fixed \(U\) sampled at legal fluid points; they are not inferred from an interior estimate on a fictitious fixed-radius ball for \(f_\delta\).

Taylor's formula in the upward normal direction gives
\[
P_\delta:=f_\delta(0)
 =\alpha_\delta\bigl(\delta q_0+O(\delta^2)\bigr)
 =\delta q_0+O(\delta^2).                              \tag{15}
\]
In particular \(P_\delta\ne0\) for all sufficiently small \(\delta>0\). Thus the leading homogeneous Taylor term is the constant \(P_\delta\), of ordinary degree \(N=0\); put \(E_\delta=f_\delta-P_\delta\). On the full ball
\[
|E_\delta(y)|\le C|y|,\qquad |\nabla E_\delta(y)|\le C. \tag{16}
\]
We use the actual nonzero-value condition in Section 6.1. The literal maximum-of-zero-limits convention printed in (3.2) has an empty defining set for a nonzero value; we do not claim to satisfy that erroneous literal convention or silently use it as a theorem. Our Taylor decomposition is given directly by (15)–(16).

There is a stronger tangential estimate on the anchored face. For \(y'=(y_1,y_2)\) within the patch,
\[
f_\delta(y',0)=\alpha_\delta\int_0^\delta
       \partial_3U(x_0+(y',t))\,dt.
\]
Taking a tangential derivative and using \(M_2\) yields
\[
|f_\delta(y',0)-P_\delta|\le C\delta|y'|,\qquad
|\partial_\nu f_\delta(y',0)|
 =|\partial_3U(x_0+(y',\delta))|\le C.                 \tag{17}
\]
All segments in these formulas are on the plane or in the actual fluid of \(D\). No solid value of \(U\) is evaluated. The coefficient \(P_\delta\) tends to zero: no positive uniform lower bound for it over this family is asserted.

## 6. Exact phase and estimates for the finite anchor

Use the root's chosen mathematical test, distinct from the incident direction:
\[
\tau=\delta^{-2},\quad
a=-\frac{(1,1,1)}{\sqrt3},\quad
b=\frac{(1,-1,0)}{\sqrt2},\quad
\rho=\tau a+i\sqrt{\tau^2+k^2}\,b,\quad v=e^{\rho\cdot y}.
                                                               \tag{18}
\]
Here \(a\cdot b=0\), \(|a|=|b|=1\), so \(\rho\cdot\rho=-k^2\) exactly. All real components equal \(-\tau/\sqrt3\). In particular
\[
\rho_3=-\tau/\sqrt3,\qquad
\rho_1\rho_2=\frac56\tau^2+\frac12 k^2.                \tag{19}
\]
For \(\zeta=a+ib\), this gives \(\zeta_1\zeta_2=5/6\) and \(\zeta_3=-1/\sqrt3\). For \(\delta\) sufficiently small, \(|\rho|\le C_k\tau\).

Set \(Q_h=\{y_1,y_2>0:y_1^2+y_2^2<h^2\}\), \(J_h=\int_{Q_h}e^{\rho_1y_1+\rho_2y_2}\,dy'\), and \(\lambda=\tau/\sqrt3\). Product integration and an explicit positive majorant give
\[
\begin{aligned}
J_\infty&=\int_{(0,\infty)^2}e^{\rho_1y_1+\rho_2y_2}\,dy'
             =\frac1{\rho_1\rho_2},\\
|J_h-J_\infty|&\le
 \int_{y_1+y_2\ge h}e^{-\lambda(y_1+y_2)}\,dy'
 =e^{-\lambda h}\left(\frac h\lambda+\frac1{\lambda^2}\right),\\
\int_{Q_h}|v|\,dy'&\le\lambda^{-2},\qquad
\int_{Q_h}|y'||v|\,dy'\le2\lambda^{-3}.               \tag{20}
\end{aligned}
\]
The tail containment uses \(|y'|\ge h\Rightarrow y_1+y_2\ge h\). Thus finite truncation is controlled without extending any physical field outside \(Q_h\). The surface mass is \(O(\tau^{-2})\) and its first absolute moment is \(O(\tau^{-3})\); the effective tangential length is \(\tau^{-1}=\delta^2\), not \(h\asymp\delta\).

Apply (5) with \(f=f_\delta\) and use (17). The exact residual obeys
\[
\begin{aligned}
R_\delta
 &=\rho_3P_\delta J_h
    +\rho_3\int_{Q_h}v(f_\delta-P_\delta)
    +2\int_{Q_h}v\partial_\nu f_\delta,\\
\left|\rho_3\int_{Q_h}v(f_\delta-P_\delta)\right|
 &\le C\delta\tau^{-2}=C\delta^5,\\
\left|2\int_{Q_h}v\partial_\nu f_\delta\right|
 &\le C\tau^{-2}=C\delta^4.                           \tag{21}
\end{aligned}
\]
Since \(|P_\delta|\le C\delta\), replacing \(J_h\) by \(J_\infty\) costs at most
\[
C\delta\tau^{-1}(1+\tau h)e^{-\tau h/\sqrt3}.
\]
Replacing \(P_\delta\) by \(\delta q_0\) costs \(O(\delta^2\tau^{-1})=O(\delta^4)\). Therefore
\[
R_\delta=\frac{\delta q_0\rho_3}{\rho_1\rho_2}
 +O(\delta^4)
 +O\left(\delta^3(1+\delta^{-1})e^{-1/(2\sqrt3\delta)}\right).
                                                               \tag{22}
\]
The constants in both O terms are fixed as specified above. From (19),
\[
\frac{\delta q_0\rho_3}{\delta^3\rho_1\rho_2}
 =-\frac{q_0}{\sqrt3(5/6+k^2\delta^4/2)}
 \longrightarrow-\frac{6q_0}{5\sqrt3}\ne0.             \tag{23}
\]
Equations (22)–(23) prove the proposed complex limit without needing any prescribed phase or sign of \(q_0\).

## 7. The remaining terms stay in the expression

For this \(N=0\) case, the entire finite formula is (1)–(4) with \(P=P_\delta\), \(E=E_\delta\), \(f=f_\delta\), and \(h=\delta/2\). In particular the derivative tails vanish because \(\partial_\nu P_\delta=0\), not because tails have been dropped. Bounds from (14), (16), (20), and \(|v|\le e^{-\tau h/\sqrt3}\) on the cap give the following, term by term:

| Term present in the exact common expression (2) | Sufficient uniform bound |
|---|---|
| Three finite Taylor-remainder fluxes | \(C\tau^{-2}=C\delta^4\) |
| Three constant-polynomial flux tails | \(C\delta\tau^{-1}(1+\tau h)e^{-\tau h/\sqrt3}\) |
| Two polynomial derivative tails | Exactly zero for \(P_\delta\) constant |
| Two finite derivative-remainder integrals | \(C\tau^{-2}\) (a stronger bound is possible) |
| Entire cap flux | \(Ch^2(1+\tau\delta)e^{-\tau h/\sqrt3}\le C(\delta^2+\delta)e^{-1/(2\sqrt3\delta)}\) |
| Correct anchored term in (3) | \(C\tau^{-2}\) |

The finite remainder estimate uses its position-dependent \(C|y|\) bound inside the integral. None of these bounds is needed to cancel terms in obtaining (5); those cancellations were algebraically exact. As a separate sign check on the full-face left side, direct product integration gives
\[
A(P_\delta,v)
 =-P_\delta\left(\frac{\rho_3}{\rho_1\rho_2}
 +\frac{\rho_2}{\rho_1\rho_3}+\frac{\rho_1}{\rho_2\rho_3}\right)
 =\frac{k^2P_\delta}{\rho_1\rho_2\rho_3}=O(\delta^7).
\]
This small exact left side does not remove the \(O(\delta^3)\) defect in the printed right side. The valid Green terms cancel among themselves according to (3).

Both geometric requirements are paid simultaneously:
\[
h=\delta/2<\operatorname{dist}(x_0,\overline{D_\delta})=\delta,
\qquad \tau h=1/(2\delta)\longrightarrow\infty.
\]
There is no assertion of a fixed physical ball for all \(f_\delta\), or a uniform analytic Taylor radius. All estimates were derived on the actual shrinking balls from one fixed smooth response \(U\).

## 8. Finite self-attack and first failed implication

These are author self-checks, not the required fresh nonauthor review.

* A free sine or \(j_0\) witness would not establish physical realizability. Neither is used here. The field is defined by the complete direct exterior problem and its exact translation.
* Changing to a material normal in (4) alone would not compare the source identity under its stated convention. All normals here are outward from the test domain; \(\nu=-n\) on its anchor.
* Replacing the printed anchored expression by the correct Green expression would erase the very assertion being tested. We retain the printed expression when defining \(R_\delta\).
* A crude face supremum \(E=O(h)\) multiplied by \(|\rho|\) and the face mass would yield an error \(O(\delta^3)\), insufficient for the limit. That attempted estimate was abandoned. The position-dependent moment estimate, and more sharply (17), gives (21).
* Analyticity on some ball for each \(\delta\) alone would not justify a uniform remainder bound. Here the actual translated arguments stay in a fixed fluid-side cylinder for the fixed \(U\), which proves (14)–(17).
* \(q_0\ne0\) uses local Cauchy uniqueness and far-field decay, not the inverse conjecture, Section 7 hyperplane exclusion, or a prescribed boundary density.
* The full physical phase at \(x_0\), the translation phase, and FF4 are retained. Dividing a local field by \(p(x_0)\) would change the coefficient being reported.
* A small complete far-field discrepancy does not give an equal-data pair. Equation (11) explicitly gives unequal patterns for the small positive translations used here.

The first false line of the tested rule is the replacement of the correct anchor in (3) by the two anchors in printed (4). The present proof does not claim that the paper's full physical theorem is false: our smooth bodies are not polyhedra, and no equal-data counterpair is constructed. The one open **original-target** arrow is identified in `FIRST_UNPROVED_ARROW.md`; the finite diagnostic itself has no asserted missing internal step, subject to independent review and the stated foundations.

## Final diagnostic proposition

### Statement

For every preassigned \(k>0\) and \(d\in\mathbb S^2\), with the sole physical incident field \(p(x)=e^{ikd\cdot x}\) of coefficient one, there exist a bounded smooth ball-type material \(D\) satisfying every original CB material, complete-boundary and own-exterior connectivity condition, an open planar boundary patch with outward material normal \(n=e_3\), and a point \(x_0\) in that patch with \(q_0=\partial_nU_D(x_0)\ne0\), such that the following holds for all sufficiently small \(\delta>0\).

The translated material \(D_\delta=D-\delta n\ne D\) is also an original CB material. Its exact response to the same original incident field is
\[
U_{D_\delta}(x)=e^{-ik\delta d\cdot n}U_D(x+\delta n),
\qquad F_{D_\delta}(\theta)
 =e^{-ik\delta(d-\theta)\cdot n}F_D(\theta).
\]
Let \(h=\delta/2\), \(P_h=\{y_1,y_2,y_3>0\}\cap B_h\), \(f_\delta(y)=U_{D_\delta}(x_0+y)\), \(u(y)=U_D(x_0+y)\), and \(P_\delta=f_\delta(0)\). The full ball \(B_h(x_0)\) is in the actual fluid of \(D_\delta\), \(P_h+x_0\) is in both actual fluids, and \(u=0\) on the anchor \(S_1^h+x_0\). One has \(P_\delta=\delta q_0+O(\delta^2)\ne0\). For the exact Helmholtz exponential \(v=e^{\rho\cdot y}\) in (18), use every outward face normal, every finite Taylor-remainder term, every polynomial full-face tail and the complete cap in (1)–(4), and define \(R_\delta\) to be the left side of (4) minus its printed right side. Then
\[
\boxed{\displaystyle
\lim_{\delta\downarrow0}\delta^{-3}R_\delta
 =\frac{q_0\zeta_3}{\zeta_1\zeta_2}
 =-\frac{6q_0}{5\sqrt3}\ne0.}
\]
Consequently actual same-original-plane scattering does not restore this printed local B.2 identity on the stated smooth flat-patch subclass. The two complete far fields have difference at most \(2k\delta\|F_D\|_{L^2}\), and are unequal for the small positive translations used. This is neither a counterexample under an additional equal-far-field assumption, nor a counterexample to the paper's polyhedral main theorem, nor a resolution of general CB uniqueness.

### Proof

Section 1 gives the full exact identity comparison with the source and establishes (5). Sections 2 and 3 construct \(D,x_0,q_0\) using only the original incident field and the stated direct foundations. Section 4 verifies all physical walls, outgoing scattering, the translation phases, the legal full ball, and the common exterior orthant. Section 5 supplies the nonzero degree-zero coefficient and constants independent of \(\delta\) on the actual shrinking domains. Sections 6 and 7 prove (22)–(23) while retaining the entire expression (2). A nonzero complex limit implies \(R_\delta\ne0\) for every sufficiently small positive \(\delta\). These deductions prove precisely the stated diagnostic at author level. Reproduction requires the source comparison and the displayed exact estimates; no numerical field computation or executable certificate is part of the proof.
