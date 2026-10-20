# R014 P: phase periods in complete actual comparison cells

Terminal verdict for this finite author stage: **CHECKPOINT**.

RH_MODE=RETHLAS_ONLY. MODE=TERMINAL_DUAL_TRACK.
problem_id=`cb2d/CB2D-R001-20261016`.
Activation=`CB2D-R014-20261020T150352Z-e3558c10`.
Hard end=`2026-10-20T21:03:52Z`.
This is the first independent P derivation. No C draft was received or read.
This is author mathematics, not independent acceptance, a whole-problem
verification, or termination of R014.

## 1. Exact target, current contribution, and dependencies

The target remains injectivity, for every preassigned \(k>0,d\in S^1\), of
the complete complex far field of
\[
 (\Delta+k^2)U_D=0\quad\hbox{in }G_D=\mathbb R^2\setminus\overline D,
 \qquad U_D=p+s_D,\qquad p=e^{ikd\cdot x},
 \qquad U_D|_{\partial D}=0,
\]
where \(D\) is a nonempty bounded smooth Jordan interior and \(s_D\) is
outgoing. All original walls, normal zeros, resonance modes, scales, and
hidden fluid are retained. An exact original-plane counterpair is also
authorized, but none is constructed here.

The contribution is the following necessary condition on a hypothetical
actual pair, proved below without assumptions on its complex zero set:

> In every connected component \(C\) of the nonzero set of an actual
> bounded complete comparison field, there is a closed curve \(\gamma\)
> such that
> \[
> \boxed{\quad
>  \frac1{2\pi}\oint_\gamma
>     \frac{\operatorname{Im}(\overline U\,\nabla U)}{|U|^2}
>          \cdot dx\ \in\mathbb Z\setminus\{0\}.
> \quad}                                                     \tag{1.1}
> \]

In particular, every nonnested simply connected complete comparison cell
contains an interior complex zero. A nested annulus on which \(U\ne0\)
cannot have zero phase degree around its hole. These are necessary
restrictions, not exclusion of general N2 or X2. The claim that these
restrictions are new in the entire project or literature is **UNKNOWN**.
They are not present as proved statements in the supplied sources read here.
This is a derived topological refinement of the existing complete-eigenfield
condition, not an independent new source condition. Root grading may keep it
at D if this refinement does not reduce a currently viable construction.

The first attack proves (1.1) by a bounded phase test and amplitude cutoffs.
Its obstruction is computed using an exact circulating annular eigenfield.
A different second attack uses differential annihilators of the original
plane wave and yields a strict boundary-phase radiation identity. Its
two-wall difference is explicitly conserved, so it gives no contradiction.

### 1.1 Carrying supplied dependencies actually read

All listed files are in `data/cb2d/CB2D-R001-20261016.refs/`.
Hashes and exact reading scopes are in `READ_LEDGER_001.md`.

* **R001_BOUNDARY_ORDER**, §§2–4: a nonzero real Helmholtz solution,
  smooth on one side of a \(C^\infty\) zero wall, has a finite first
  nonzero boundary jet; that jet is harmonic and zero on the tangent line.
  The supplied proof contains the weighted frequency, moving-center
  comparison, and three-dimensional harmonic lift of the planar equation.
* **R001_GEOMETRY**, §§3–8, with the preceding boundary-order proof:
  for different same-data Jordan materials, the accessible outer
  comparison boundary has finitely many transverse switching vertices;
  no accessible tangency or common open wall arc survives; the filled
  outer hull has one piecewise smooth Jordan boundary.
* **R001_ACTIVE_CELLS**, §§3–7: a hypothetical pair is either strictly
  nested, or nonnested with each nonempty component \(V\) of
  \(Q_j=G_j\setminus\overline E\) a bounded simply connected Lipschitz
  Jordan cell. The actual \(U_j|_V\) belongs to \(H^1_0(V;\mathbb C)\),
  is nonzero, and has independent real phases. Every hidden common-fluid
  component remains in \(Q_1\cap Q_2\); its two fields are not identified.
* **R013_MAIN002**, §9: a complete outer complex zero wall of an actual
  inner field realizes an actual same-data outer material. The source
  difference is the nonzero annular field, not zero. Sections 2–7 and
  their common-germ proof were read for scope; finite fibers are not
  used to derive (1.1).
* **R001_FULL_SOURCE**, complete source/optical/force section: with
  the stated two-dimensional far-field normalization, for an outgoing
  test \(v\) with trace \(f\),
  \[
   \int_{\Gamma}f\overline q
    =F_v(d)-\frac{i}{4\pi}\int_{S^1}F_v\overline F.
                                                               \tag{1.2}
  \]
  This is rechecked in §6 before use.

These are local supplied sources: paper_id equals the source ID above;
theorem_id is the section just specified; arXiv_id is not applicable.
No historical “correct” label replaces reading. R013_REPORT and
R013_REVIEW_SCOPE distinguish their accepted finite-fiber/source scope
from singleton fibers. C023_STATEMENT is historical three-dimensional
deduplication only and supplies no planar premise.

Other foundations used are exterior Rellich uniqueness and real unique
continuation for Helmholtz, Green's identity, smooth boundary regularity,
elementary loop degree/path integration, and elementary ODE theory.
No external paper theorem is imported from the web search.

## 2. The actual bounded objects and the role of the original plane

Let \(E\) be the unbounded component of \(G_1\cap G_2\). Equal complete
far fields give \(U_1=U_2\) only in \(E\).

For strict nesting \(\overline D_{\rm in}\subset D_{\rm out}\), put
\[
 V=A=D_{\rm out}\setminus\overline D_{\rm in},\qquad
 U=U_{\rm in}|_A.
                                                               \tag{2.1}
\]
The field is zero on both complete boundary components, solves the
homogeneous equation throughout \(A\), and is a nonzero member of
\(H^1_0(A;\mathbb C)\). The outer trace is zero by actual exterior
equality and continuity, not by assigning an arbitrary density.

For nonnested materials use, separately for each \(j\), every complete
component
\[
 V\ \text{of}\ Q_j=G_j\setminus\overline E,\qquad U=U_j|_V.
                                                               \tag{2.2}
\]
The supplied full geometric proof gives the properties in §1.1. In
particular, \(V\) includes its actual hidden fluid portions. No “opposite
color” field is inserted inside it, and no extra zero condition is
assigned to a hidden arc of the other material.

In both cases \(U\in C(\overline V)\cap H^1_0(V)\), is smooth in \(V\),
and is the restriction of one fixed actual original field.

**No constant phase on an open set.** Suppose
\(\operatorname{Im}(e^{-i\alpha}U_j)=0\) on a nonempty open subset of
its actual exterior. Real unique continuation gives that identity on
the entire connected \(G_j\). Set \(e=Jd\), where
\(J(x_1,x_2)=(-x_2,x_1)\), and fix any real \(c\). Along
\(x=cd+te\), \(t\to+\infty\), the incident field is \(e^{ikc}\) and
the outgoing field tends to zero. Consequently
\[
 \sin(kc-\alpha)=0\qquad\hbox{for every }c\in\mathbb R,
                                                               \tag{2.3}
\]
which is impossible for \(k>0\).
This proves the needed phase independence directly from the original
unit plane, at the original \(k,d\), with no second illumination.

## 3. The phase-period lemma with all zeros retained

### 3.1 Statement

Let \(V\) be a bounded open set and
\[
 U\in C(\overline V)\cap H^1_0(V;\mathbb C)\cap C^\infty(V),
 \qquad(\Delta+k^2)U=0,\qquad U|_{\partial V}=0.
                                                               \tag{3.1}
\]
Let \(C\) be any connected component of \(\{x\in V:U(x)\ne0\}\).
If all phase periods on \(C\) vanish, then \(U\) has constant complex
phase on \(C\). Therefore, if \(U\) is an actual field from §2, every
such \(C\) satisfies (1.1).

No regularity, finiteness, transversality, or isolated-zero assumption
is made about \(\{U=0\}\). No normal derivative is divided out.

### 3.2 Local equations

Write, only on \(C\),
\[
 R=|U|>0,\qquad
 {\cal J}=\operatorname{Im}(\overline U\nabla U),\qquad
 \omega=\frac{{\cal J}}{R^2}.
                                                               \tag{3.2}
\]
The equation has real coefficients, so
\[
 \operatorname{div}{\cal J}
 =\operatorname{Im}(|\nabla U|^2+\overline U\,\Delta U)=0.
                                                               \tag{3.3}
\]
Locally \(U=Re^{i\phi}\). Hence
\[
 \omega=\nabla\phi,\qquad
 |{\cal J}|\le R|\nabla U|,\qquad
 R^2|\omega|^2\le|\nabla U|^2,\qquad
 |\nabla R|\le|\nabla U|.
                                                               \tag{3.4}
\]
The integral of \(\omega\) on a piecewise smooth closed loop is the
net change of a lifted argument of \(U\) along that loop; it equals
\(2\pi\) times an integer.

Assume every such integer is zero. Fix a base point in \(C\) and
define \(\phi(x)\) by integrating \(\omega\) along a path to \(x\).
An open connected subset of the plane is path connected, and the
zero-period assumption makes this definition path independent.
It gives a smooth single-valued real \(\phi\) on \(C\) with
\(\nabla\phi=\omega\).
No assertion that \(\phi\) is bounded near a zero is needed.

### 3.3 The cutoff calculation

Choose a smooth nondecreasing \(\chi:[0,\infty)\to[0,1]\) with
\(\chi=0\) on \([0,1]\), \(\chi=1\) on \([2,\infty)\), and
\(|\chi'|\le M\). Define
\[
 \eta_\epsilon=\chi(R/\epsilon),\qquad f(t)=\arctan t.
                                                               \tag{3.5}
\]
On \(C\), \(\eta_\epsilon^2 f(\phi)\) is a smooth compactly supported
test. Indeed, \(U=0\) on the whole physical/cell boundary and is
continuous on the compact \(\overline V\), so \(\{R\ge\epsilon\}\)
stays away from \(\partial V\). Its part in \(C\) also stays away from
\(\partial C\): any limiting point with \(R>0\) has a connected
nonzero neighborhood and belongs to the same component.

Test (3.3) with this function:
\[
 \boxed{
 \int_C\eta_\epsilon^2
       \frac{R^2|\nabla\phi|^2}{1+\phi^2}
   =-2\int_C\eta_\epsilon\arctan(\phi)\,
                         {\cal J}\cdot\nabla\eta_\epsilon .
 }                                                             \tag{3.6}
\]
Since \(\nabla\eta_\epsilon\) is supported where
\(\epsilon<R<2\epsilon\), (3.4) gives the uniform bound
\[
 |\text{right side of (3.6)}|
 \le 2\pi M
       \int_{C\cap\{\epsilon<R<2\epsilon\}}|\nabla U|^2
 \longrightarrow0.
                                                               \tag{3.7}
\]
The limit follows by dominated convergence from finite \(H^1\)
energy. It does not require a geometric estimate for the measure of
a tubular neighborhood of the zero set.

The left integrand is nonnegative and bounded by \(|\nabla U|^2\).
Dominated convergence gives
\[
 \int_C\frac{R^2|\nabla\phi|^2}{1+\phi^2}=0.
                                                               \tag{3.8}
\]
Every coefficient here is strictly positive at each point of \(C\).
Thus \(\nabla\phi=0\) throughout \(C\), first almost everywhere and
then by smoothness. The field has constant phase on \(C\).
For an actual comparison field this contradicts (2.3). This proves
(1.1).

### 3.4 Why this step is not a hidden maximum principle

The positive quantity in (3.6) comes from testing the actual conserved
current with a bounded increasing function of an assumed global
phase lift. It is not positivity of the complex plane-wave gauge.
The proof neither sets a nonhomogeneous \(ph\) body term to zero
nor uses the false maximum principle for \(|s|\).

If the phase does not lift, the test \(f(\phi)\) is not single valued.
Cutting the domain then creates genuine flux terms. Those are
calculated next; they cannot be discarded.

## 4. Exact restrictions on the original second-member problem

### 4.1 Nonnested complete cells

Each actual \(V\) in (2.2) is simply connected. If \(U_j\) had no
complex zero anywhere in \(V\), its phase would lift on all of \(V\):
every loop contracts and has degree zero. Section 3 would force a
constant phase, contradicting the original incidence. Hence
\[
 \boxed{\quad
  \forall j,\ \forall V\in\pi_0(Q_j),\
  \exists x\in V:\ U_j(x)=0 .
 \quad}                                                       \tag{4.1}
\]
More strongly, every component of \(V\setminus\{U_j=0\}\) must
contain a loop of nonzero phase degree.

Equation (4.1) concerns a strictly interior zero of the actual field,
not a boundary zero already present by definition. It does not assert
that the zero is simple, isolated, or of a prescribed sign. It does not
identify the zeros of the two fields in hidden fluid.

### 4.2 Nested complete annulus

If \(U_{\rm in}\ne0\) everywhere in \(A\), the annulus has one
topological generator. Let
\[
 m=\frac1{2\pi}\oint_\gamma
       \operatorname{Im}\frac{\nabla U_{\rm in}}{U_{\rm in}}
                     \cdot dx
                                                               \tag{4.2}
\]
for any positively oriented generator. If \(m=0\), every phase
period is zero and §3 gives a contradiction. Therefore
\[
 \boxed{\quad
  U_{\rm in}|_A\ne0\text{ pointwise}\quad\Longrightarrow\quad
  m\ne0.
 \quad}                                                       \tag{4.3}
\]
This excludes the whole zero-free, zero-degree annular case at every
scale and for arbitrary smooth Jordan walls. It does not assume
\(q_{\rm in}\) or \(q_{\rm out}\) is nonzero on its wall.

If the annulus contains complex zeros, apply (1.1) to every nonzero
component instead. Those zeros have not been removed from the
problem; they are precisely one of its surviving possibilities.

### 4.3 First unsupported implication

The next implication needed by this attack would be:
\[
 \boxed{
 \text{the original unit-plane incoming condition together with
 the complete actual comparison realization}
 \quad\Longrightarrow\quad
 \text{no nonzero phase periods in a bounded complete
 actual comparison field}.
 }                                                             \tag{4.4}
\]
No proof of (4.4) has been obtained. Neither \(p\ne0\) everywhere
nor zero phase degree of \(U\) on a sufficiently large circle proves
it. Between that circle and a comparison cell there may be material,
complex zero curves, and interior phase defects; a homotopy through
them is not legitimate.

Thus (1.1) reduces the topology of a surviving actual second member,
but does not settle N2, X2, or the original injectivity statement.

## 5. Explicit obstruction: circulating homogeneous annuli

This section stress-tests only the proposed removal of phase periods.
It is not a physical counterpair and is not a plan to replace or
continuously change the original incidence.

Fix the same arbitrary \(k>0\), choose \(a>0\) and an integer \(m\ge1\).
Let \(f\) be the real solution of
\[
 f''+\frac1r f'+\left(k^2-\frac{m^2}{r^2}\right)f=0,
 \qquad f(a)=0,\quad f'(a)=1.
                                                               \tag{5.1}
\]
There is a first subsequent zero \(b>a\). Here is a proof without a
frequency-selection assumption. Set \(y=\sqrt r\,f\); then
\[
 y''+Q(r)y=0,\qquad
 Q(r)=k^2-\frac{m^2-\tfrac14}{r^2}.
                                                               \tag{5.2}
\]
For sufficiently large \(r\), \(Q(r)\ge k^2/2=\kappa^2>0\).
Write \(y=\rho\sin\vartheta,\ y'=\kappa\rho\cos\vartheta\).
The nonzero solution never has \((y,y')=(0,0)\), and
\[
 \vartheta'
   =\kappa\cos^2\vartheta+(Q/\kappa)\sin^2\vartheta
   \ge\kappa.
                                                               \tag{5.3}
\]
Thus it has a zero in finite further distance. The first zero after
\(a\) is simple by uniqueness of the ODE initial value problem,
and \(f>0\) on \((a,b)\).

On the exact annulus \(a<r<b\), put
\[
 U_m(r,\theta)=f(r)e^{im\theta}.
                                                               \tag{5.4}
\]
It has two complete smooth zero circles, two independent real phases,
no complex zero in the open annulus, and no zero of either normal
derivative on the circles. Nevertheless
\[
 {\cal J}=\frac{m f^2}{r}e_\theta,\qquad
 \omega=\frac m r e_\theta,\qquad
 \oint\omega\cdot dx=2\pi m.
                                                               \tag{5.5}
\]
On the radial cut oriented from \(a\) to \(b\), take transverse
normal \(e_\theta\). Its current flux and the phase energy are
\[
 I=m\int_a^b\frac{f(r)^2}{r}\,dr,\qquad
 {\cal E}_{\rm phase}
    =2\pi m^2\int_a^b\frac{f(r)^2}{r}\,dr
    =2\pi mI>0.
                                                               \tag{5.6}
\]
The phase jump across this cut is \(2\pi m\). Equation (5.6) is the
exact term that an invalid global-phase integration would lose.
Equivalently the streamfunction may be chosen with
\(\psi'(r)=m f^2/r\); its constants on the two stagnant zero walls
differ by \(I\), not by zero.

For a simply connected diagnostic, take
\[
 U_m(r,\theta)=J_m(kr)e^{im\theta}
 \quad\text{inside the first positive zero circle of }J_m.
                                                               \tag{5.7}
\]
The power series for \(J_m\) shows that this extends smoothly at
the origin and has phase degree \(m\) around its central zero.
The same ODE oscillation argument supplies the first positive zero.
The nonzero set is a punctured disk, exactly as §3 requires.

**Failure of the physical endpoint.** Continuations of (5.4) to
large \(r\) have only angular order \(m\) and both radial incoming
and outgoing parts. They cannot equal \(e^{ikd\cdot x}+s_{\rm out}\).
Indeed an outgoing field on a large circle has the
Fourier–Hankel radial equation in every order; subtracting the plane
wave would leave, in every order \(n\ne m\), the nonzero incoming
half of
\(i^n e^{-in\arg d}J_n(kr)\). An outgoing correction cannot cancel
that incoming part. The same objection applies to (5.7).

Thus these examples refute “bounded homogeneous Dirichlet fields
have zero phase circulation,” not (4.4) for actual original fields.
They show exactly why phase topology alone is insufficient.

## 6. Different second attack: original-plane boundary-phase tensor

This attack uses the original incoming wave more directly. It gives
an exact test on actual \(q\), including all its zeros.

Let \(\nu\) point from a smooth original material into its fluid,
\(\tau=J\nu\), and \(s\) denote positively oriented arclength. Define
\[
 q=\partial_\nu U,\qquad
 \rho=\operatorname{Im}(\overline q\,\partial_s q),\qquad
 \gamma_0=\frac1{8\pi}.
                                                               \tag{6.1}
\]
The symbol \(\rho\) here is a boundary phase-current density, not
an independently prescribed source. In particular it is well
defined and zero when \(q=0\).

### 6.1 Recheck of the original source constants

For an outgoing \(v\) with trace \(f\) and normal derivative \(g\),
the complete layer representation gives
\[
 F_v(\theta)=\int_\Gamma
       [-ik(\theta\cdot\nu)f-g]e^{-ik\theta\cdot y}\,ds.
                                                               \tag{6.2}
\]
Green's identity for \(v,\overline U\) in the exterior truncated
by a large circle gives an inner flux \(-\int_\Gamma f\overline q\).
The \(\overline p\) part of the outer flux is \(-F_v(d)\) by (6.2).
The \(\overline s\) part is
\[
 \frac{i}{4\pi}\int_{S^1}F_v\overline F,
                                                               \tag{6.3}
\]
because the squared modulus of the far-field prefactor is
\(1/(8\pi k)\), and the two radial derivatives contribute \(2ik\).
This proves (1.2) with the original two-dimensional normalization.

Set \(v=s\), so \(f=-p\) and \(F_v=F\). Since
\(F(d)=-\int_\Gamma\overline p\,q\), it follows that
\[
 \operatorname{Im}F(d)=\gamma_0\int_{S^1}|F|^2.
                                                               \tag{6.4}
\]
For \(v=a\cdot\nabla s\), \(a\in\mathbb R^2\), its trace and far field are
\[
 f=(a\cdot\nu)q-ik(a\cdot d)p,\qquad
 F_v=ik(a\cdot\theta)F.
                                                               \tag{6.5}
\]
Substitution into (1.2), followed by (6.4), gives the vector identity
\[
 Q:=\int_\Gamma\nu|q|^2
   =-2\gamma_0 k\int_{S^1}(d-\theta)|F(\theta)|^2\,d\theta .
                                                               \tag{6.6}
\]
No body term in a \(ph\) test was discarded: the tests here are
the actual outgoing derivatives of \(s\).

### 6.2 The outgoing annihilator and full boundary calculation

For real constant \(a\), let
\[
 V_a=(a\cdot\nabla-ik\,a\cdot d)U
     =(a\cdot\nabla-ik\,a\cdot d)s.
                                                               \tag{6.7}
\]
It is outgoing because its operator annihilates the actual \(p\).
Its complete far field is
\[
 F_{V_a}=ik\,a\cdot(\theta-d)F.
                                                               \tag{6.8}
\]
Differentiated far-field asymptotics are justified by the complete
compact-boundary layer representation, not a Fourier truncation.

Write the signed curvature as
\(\partial_s\nu=\kappa\tau,\ \partial_s\tau=-\kappa\nu\).
Since \(U|_\Gamma=0\),
\[
 \nabla U=q\nu,\quad
 \nabla^2U(\tau,\tau)=\kappa q,\quad
 \nabla^2U(\nu,\nu)=-\kappa q,\quad
 \nabla^2U(\nu,\tau)=\partial_s q.
                                                               \tag{6.9}
\]
Consequently
\[
 \begin{split}
 V_a|_\Gamma&=(a\cdot\nu)q,\\
 \partial_\nu V_a|_\Gamma
    &=-(a\cdot\nu)\kappa q
      +(a\cdot\tau)\partial_s q-ik(a\cdot d)q .
 \end{split}                                                   \tag{6.10}
\]
Every term remains valid at \(q=0\).

Imaginary Green flux for the outgoing \(V_a\), together with (6.8),
now yields
\[
 \int_\Gamma\!
    \left[(a\cdot\nu)(a\cdot\tau)\rho
         -k(a\cdot d)(a\cdot\nu)|q|^2\right]ds
 =\gamma_0 k^2\int_{S^1}
           [a\cdot(\theta-d)]^2|F|^2\,d\theta .
                                                               \tag{6.11}
\]
The curvature contribution is real and drops out for that reason,
not because the wall is circular or analytic.

Eliminate \(Q\) using (6.6). Expanding the square in (6.11)
cancels its mixed term and gives
\[
 \boxed{\quad
 \int_\Gamma(a\cdot\nu)(a\cdot\tau)
             \operatorname{Im}(\overline q\,\partial_s q)\,ds
 =\frac{k^2}{8\pi}\int_{S^1}
       \big[(a\cdot\theta)^2-(a\cdot d)^2\big]|F|^2\,d\theta .
 \quad}                                                       \tag{6.12}
\]
Equivalently, with \(\operatorname{sym}(u\otimes v)
=(u\otimes v+v\otimes u)/2\),
\[
 \int_\Gamma\operatorname{sym}(\nu\otimes\tau)\rho\,ds
 =\frac{k^2}{8\pi}\int_{S^1}
           (\theta\otimes\theta-d\otimes d)|F|^2\,d\theta .
                                                               \tag{6.13}
\]

For \(e=Jd\), the transverse value is strictly positive:
\[
 \int_\Gamma(e\cdot\nu)(e\cdot\tau)\rho\,ds
   =\frac{k^2}{8\pi}\int_{S^1}(e\cdot\theta)^2|F|^2\,d\theta
   >0.
                                                               \tag{6.14}
\]
Indeed \(F\) cannot vanish identically: otherwise exterior Rellich
would give \(s=0\), contradicting \(|p|=1\) on a nonempty zero wall.
Its continuity precludes support only at the two zeros of
\(e\cdot\theta\). The longitudinal value is the negative of (6.14).

### 6.3 The exact two-wall compensation

If an actual outer zero wall \(\Sigma\) exists for \(U_{\rm in}\),
the same \(V_a\) is smooth throughout the complete annulus \(A\).
Its imaginary Green identity is
\[
 0=\operatorname{Im}\int_{\partial A}
               \overline{V_a}\,\partial_{n_A}V_a
  ={\cal B}_{\Sigma}(a)-{\cal B}_{\Gamma_{\rm in}}(a),
                                                               \tag{6.15}
\]
where \({\cal B}\) is the left side of (6.11). The minus sign is
the actual inner annular normal \(n_A=-\nu_{\rm in}\).
For completeness define
\[
 T_{ij}=\operatorname{Re}(\partial_iU\,\overline{\partial_jU})
       -\tfrac12(|\nabla U|^2-k^2|U|^2)\delta_{ij}.
\]
Direct differentiation gives \(\operatorname{div}T=0\). On a
zero wall with annular outward normal \(n\),
\(Tn=\tfrac12|\partial_nU|^2n\). Its annular divergence integral
therefore gives \(Q_\Sigma-Q_{\Gamma_{\rm in}}=0\), including the
inner normal sign. Thus (6.12) has
the same right side and the same boundary value on both walls:
\[
 \int_\Sigma\operatorname{sym}(\nu_\Sigma\otimes\tau_\Sigma)
                   \rho_\Sigma\,ds
 =
 \int_{\Gamma_{\rm in}}\operatorname{sym}(\nu_{\rm in}
                   \otimes\tau_{\rm in})\rho_{\rm in}\,ds.
                                                               \tag{6.16}
\]
Their shared transverse value is positive. There is no opposing
zero or negative upper bound.

For nonnested pairs, (6.12) applies to each complete original wall
with its own actual field. Equal \(F\) makes the tensors equal.
It does not permit deletion of the body/cell contributions or
identification of hidden-fluid fields.

The second attack therefore produces a strict actual boundary
constraint but not an independent two-member exclusion.

### 6.4 Cross-check of the first obstruction

The circular rotating model of §5 has, on each circle of radius \(r\),
\(q=c e^{im\theta}\) and
\(\rho=m|c|^2/r\). Since
\(\int_0^{2\pi}(e\cdot\nu)(e\cdot\tau)\,d\theta=0\), its
transverse boundary value in (6.14) is zero. This independently
detects its failure to be an actual original-plane field, for which
that value is strictly positive.

However, nonzero phase degree alone does not force that boundary
integral to vanish. An exact algebraic check on a circle is
\[
 q(\theta)=
   \sqrt{\lambda(1+\epsilon\sin 2\theta)}\,e^{im\theta},
 \qquad \lambda>0,\quad 0<\epsilon<1,\quad m\ge1.
                                                               \tag{6.17}
\]
With \(d=(1,0)\), \(e=(0,1)\), its phase degree is \(m\), whereas
\[
 \int_\Gamma(e\cdot\nu)(e\cdot\tau)
       \operatorname{Im}(\overline q\,\partial_s q)\,ds
       =\frac{\pi m\lambda\epsilon}{2}>0.
                                                               \tag{6.18}
\]
This follows from
\((e\cdot\nu)(e\cdot\tau)=\tfrac12\sin2\theta\) and
\(\operatorname{Im}(\overline q\,\partial_s q)
=m\lambda(1+\epsilon\sin2\theta)/r\).
Equation (6.17) is **only an algebraic non-implication test**:
no geometry is asserted to realize it as its actual \(q\), and it
does not replace any actual density in (6.12)–(6.16).
It blocks the inference “nonzero winding contradicts the sign in
(6.14).” Actual realizability remains an additional obligation.

## 7. What changed relative to the supplied failure history

* The phase-period proof uses \(\operatorname{div}{\cal J}=0\),
  a global lift only under an explicit zero-period assumption,
  and cutoffs controlled by the actual \(H^1\) energy. It is not
  equality of source moments, an annular eigenvalue lower bound,
  finite-graph counting, or an unproved incoming-kernel regularity claim.
* It sharpens “phase vortices cannot be deleted” into a required
  nonzero phase period in **every** nonzero component, and into
  the interior-zero condition (4.1) for each actual complete
  nonnested cell. It does not prove that those periods are forbidden.
* The explicit circulating annulus (5.1)–(5.6) records the exact
  missing cut flux. Its failure to have the original incoming
  part is stated, so it is not presented as a physical counterexample.
* The second attack deliberately uses the original annihilator.
  Once derived, it belongs to the conserved outgoing-flux family.
  Its equal two-wall value is retained as a failure, not promoted
  by its strict positivity for each individual wall.
* R013 §9's nonzero source remainder
  \(L(1_AU)=q_{\rm in}\delta_{\Gamma_{\rm in}}
          -q_{\rm out}\delta_{\Gamma_{\rm out}}\)
  remains intact. This work never asserts \(1_AU=0\).
* R009 and R012 raw manuscripts are not in this supplied packet.
  The exact reflection/full-kernel compensation limitations read
  in R013_REPORT and MAIN002 are preserved. No claim of complete
  historical deduplication or re-audit is made.
* R013 finite fibers and C023 historical three-dimensional finite
  fibers remain separate. No infinite same-\(F\) family, smoothing,
  translation, union, or intersection construction is asserted.

## 8. Reproducibility, costs, and first-stage disposition

The proof is analytic and uses no numerical residual or executable
certificate. Reproduce it in this order:

1. Read the fixed problem and the complete cell dependencies in §1.1.
2. Verify the actual field and full zero trace on each \(V\).
3. Check (3.3), the compact support argument, and (3.6)–(3.8);
   the right-hand estimate is the critical all-zero-set step.
4. Check original-phase independence via (2.3).
5. Check loop degree and the annular/simply connected consequences.
6. Solve (5.1), verify (5.3), and calculate the nonzero cut cost (5.6).
7. Check the full source constant (6.3), force sign (6.6),
   Hessian boundary signs (6.9), and annular orientation (6.15).

The next executable mathematical step is to take an actual original
field/candidate comparison region supplied after the independent
first freezes, and compute its complete phase-period topology:
locate or certify the complex zero set, identify the nonzero
components, and compute integer degrees on generating loops.
An empty zero set plus zero degree on a nested shell would already
contradict (4.3). A surviving candidate must exhibit the actual
circulation or interior zeros rather than assume them away.
For a general uniqueness proof, the still-missing task is (4.4).

No construction costs have been paid: no exact second material,
complete trace correction, real shape/control inverse, all-tail
bound, nonlinear convergence, positive non-diagonal separation,
or smooth endpoint/source-distance certificate is supplied.
No source is moved into physical fluid. No additional illumination
is used in the actual conclusions.

No whole-problem candidate exists, so the whole-problem verifier was
not called. No service or Lean certification is claimed.
Old missing memory persistence and rejected search/memory calls
remain unrepaired; these authorized new files are the recovery
record, not a claim of successful MCP persistence.

U, B, N: not obtained. P: author candidate (1.1), (4.1), (4.3),
pending independent reconstruction and root grading. D: the explicit
phase-cut obstruction and compensated boundary tensor. General
N2/X2/X0/M remain unproved. This freezes only P's first finite stage.
