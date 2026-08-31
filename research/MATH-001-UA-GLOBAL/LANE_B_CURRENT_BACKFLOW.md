# Lane B — current, phase, and backflow from the frozen current theorem

## Frozen setup and verdict

The general current statement in this lane does not require physical incidence.
For any weak Helmholtz field \(u\) on a bounded connected open set \(G\), put

\[
J=\operatorname{Im}(\overline u\nabla u).
\]

This isolated lane tried four routes: hyperplane-resolved flux, frequency motion
of a regular wall, streamline topology, and exponentially weighted energy.  The
first route is a new explicit corollary of the frozen current theorem in
ROUND009 (7.52), not a new theorem.  Its sign and slab consequences require the
additional coefficient-one physical scope.  The other routes give exact
identities or countermodels but no fixed-frequency contradiction.

## B1 — hyperplane-resolved current cancellation

`B1_CORRECTNESS = CORRECT_AFTER_SCOPE_COMPLETION_AND_NOTATION_REPAIR`

`B1_NOVELTY = NEW_EXPLICIT_COROLLARY_OF_FROZEN_CURRENT_THEOREM`

### General current-slice corollary

Let \(G\subset\mathbb R^3\) be bounded, connected, and open, and let
\(u\in H_0^1(G)\) satisfy

\[
(\Delta+k^2)u=0\quad\text{weakly in }G.
\]

Extend \(J\) by zero to \(\mathbb R^3\).  For \(e\in S^2\), define the
active-slice set exactly by

\[
I_e=\left\{t\in\mathbb R:
\mathcal H^2\bigl(G\cap\{e\cdot x=t\}\bigr)>0\right\},
\]

and, for almost every \(t\in\mathbb R\), define

\[
F_e(t)=\int_{G\cap\{e\cdot x=t\}}e\cdot J(x)\,d\mathcal H^2(x).
\]

Then, for every \(e\in S^2\),

1. \(F_e(t)=0\) for almost every \(t\);
2. every longitudinal Fourier, Laplace, and polynomial current moment vanishes.

No regularity of \(\partial G\) beyond \(H_0^1(G)\) is required.

### Derivation from the frozen current theorem

ROUND009 (7.52) already proves, under precisely this weak \(H_0^1\) scope,
that the zero extension of \(J\) is distributionally divergence-free.  In
detail, because \(u,\nabla u\in L^2(G)\), \(J\in L^1(G)\).  For a real
\(\phi\in C^\infty(\mathbb R^3)\), use
\(\phi u\in H_0^1(G)\) as a test function in the weak equation.  Taking the
imaginary part gives the frozen identity

\[
\int_G J\cdot\nabla\phi\,dx=0.
\tag{B1.1}
\]

For \(\psi\in C_c^\infty(\mathbb R)\), coarea and (B1.1) yield

\[
\int_{\mathbb R}F_e(t)\psi'(t)\,dt
=\int_G e\cdot J(x)\psi'(e\cdot x)\,dx=0.
\]

Hence \(F_e'=0\) in distributions.  Since \(F_e\in L_c^1(\mathbb R)\), its constant representative is zero:

\[
\boxed{F_e(t)=0\quad\text{for a.e. }t.}
\tag{B1.2}
\]

Integration of (B1.2) against \(e^{\zeta t}\), with arbitrary \(\zeta\in\mathbb C\), gives

\[
\boxed{\int_G e^{\zeta e\cdot x}\,e\cdot J(x)\,dx=0.}
\tag{B1.3}
\]

This includes every longitudinal moment.  The coarea step and its consequences
are an explicit corollary of ROUND009 (7.52); their derivation introduces no new
current-conservation theorem.

### Physical coefficient-one consequences

Now impose the narrower physical scope: \(G\subset X_D\) is a hypothetical
pocket for the exact coefficient-one total field

\[
u=u_D=e^{ikd\cdot x}+u_D^s,
\qquad u_D^s\text{ outgoing},
\]

in the connected exterior \(X_D\), with the frozen uniform asymptotic
\(d\cdot J(x)=k+O(|x|^{-1})\).

Now take \(e=d\).  The real-valued function \(d\cdot J\) is real analytic on the connected exterior and is not identically zero because the uniform outgoing asymptotics give

\[
d\cdot J(x)=k+O(|x|^{-1})
\quad (|x|\to\infty).
\]

Its three-dimensional zero set has measure zero.  Fubini therefore shows that,
for Lebesgue-almost every \(t\in I_d\), it is nonzero almost everywhere on
the slice.  Its integral is zero by (B1.2), so it has positive and negative
subsets of positive surface measure on every such slice.  No sign assertion is
made for exceptional \(t\) or for zero-area slices outside \(I_d\).

Choose \(R_0\) so that \(d\cdot J>k/2\) outside \(B_{R_0}\).  If \(G\) contained a point with \(d\cdot x>R_0\), openness would give a positive-measure interval of nonempty slices with \(t>R_0\).  Every point of such a hyperplane has \(|x|\ge t>R_0\), so its flux is strictly positive, contradicting (B1.2).  Apply the same argument for \(t<-R_0\).  This proves the slab confinement.  The same reasoning gives a field-dependent slab in every direction \(e\) with \(e\cdot d\ne0\).

Finally, set \(v=e^{-ikd\cdot x}u\). Then

\[
J[v]=J[u]-kd|u|^2.
\]

Taking its \(d\)-component and using (B1.2) gives

\[
\int_{G\cap\{d\cdot x=t\}}d\cdot J[v]\,d\mathcal H^2
=-k\int_{G\cap\{d\cdot x=t\}}|v|^2\,d\mathcal H^2
\quad\text{for a.e. }t\in\mathbb R.
\tag{B1.4}
\]

Where \(v=|v|e^{i\psi}\) has a phase lift, this says the
\(|v|^2\)-weighted slice mean of \(\partial_d\psi\) is exactly \(-k\).

### Exact scope and novelty

The general zero-flux and longitudinal-moment statements use only a bounded
connected open \(G\), a weak Helmholtz solution \(u\in H_0^1(G)\), and the
frozen distributional current theorem ROUND009 (7.52).  Physical incidence,
outgoing radiation, and far-field asymptotics enter only for the sign-change
and slab conclusions.  In that physical scope, “almost every active slice”
means Lebesgue-almost every \(t\in I_d\).

B1 is a fully proved explicit corollary and necessary-condition strengthening,
but not a new theorem or a new independent mechanism.  It does not prove that
no compact balanced pocket exists.

## Audited identity B2 — regular-wall frequency transversality

Let \(u(\kappa,\cdot)\) be \(C^1\) near \(k_0\), let \(G_0\) be a bounded \(C^2\) nodal domain at \(k_0\), set \(v=\partial_\kappa u|_{k_0}\) and \(q=\partial_\nu u\).  Differentiating the PDE and applying Green's second identity gives

\[
\boxed{
\int_{\partial G_0}v\overline q\,dS
=2k_0\int_{G_0}|u|^2\,dx>0.}
\tag{B2.1}
\]

Thus \(v\notin H_0^1(G_0)\).  If a \(C^1\) family of regular nodal walls moves with real outward speed \(h\), differentiation of the zero trace gives \(v+hq=0\), and

\[
\boxed{
\int_{\partial G_0}h|q|^2\,dS
=-2k_0\int_{G_0}|u|^2\,dx<0.}
\tag{B2.2}
\]

This rules out persistence with a fixed wall, purely outward motion, translation, or rotation.  Strict inward motion is compatible: \(j_\ell(\kappa r)Y_{\ell m}\) on \(B_{\alpha/\kappa}\) satisfies (B2.2) exactly.  The frequency-crossing mechanism overlaps the frozen ROUND026 result, so B2 is not counted separately in `new_theorems`.

## Plan B3 — streamline topology

Writing \(u=a+ib\),

\[
J=a\nabla b-b\nabla a,
\qquad \nabla\times J=2\nabla a\times\nabla b,
\]

so

\[
\boxed{J\cdot(\nabla\times J)=0.}
\tag{B3.1}
\]

On \(\{u\ne0\}\), the one-form

\[
\alpha=\frac{J}{|u|^2}\cdot dx=\operatorname{Im}\frac{du}{u}
\]

is locally exact.  A nonstationary periodic current line \(\gamma\) obeys

\[
\frac1{2\pi}\oint_\gamma\alpha
=\operatorname{wind}(u\circ\gamma,0)\in\mathbb N_{>0}.
\tag{B3.2}
\]

This is not a contradiction.  Exact toroidal doublets \(F_n(r,z)e^{in\theta}\), and the ball eigenfield \(j_1(kr)\sin\theta e^{i\varphi}\), have circular current lines and satisfy all flux identities.  They are generalized-incidence PDE models, not coefficient-one physical fields.

## Plan B4 — weighted energy

For every real \(C^2\) weight \(\chi\), weak integration by parts gives

\[
\boxed{
\int_G\chi(|\nabla u|^2-k^2|u|^2)\,dx
=\frac12\int_G(\Delta\chi)|u|^2\,dx.}
\tag{B4.1}
\]

Taking \(\chi=e^{2\tau e\cdot x}\) yields

\[
\boxed{
\int_G|\nabla(e^{\tau e\cdot x}u)|^2\,dx
=(k^2+\tau^2)\int_Ge^{2\tau e\cdot x}|u|^2\,dx.}
\tag{B4.2}
\]

Every bounded Dirichlet eigenfield satisfies this exact identity, so it supplies no coefficient-one obstruction.

## Lane conclusion and first blocker

`LANE_B_FINAL = NEW_EXPLICIT_COROLLARY_OF_FROZEN_CURRENT_THEOREM`

The surviving result B1 is a new explicit corollary of the frozen current
theorem, with
`B1_CORRECTNESS = CORRECT_AFTER_SCOPE_COMPLETION_AND_NOTATION_REPAIR` and
`B1_NOVELTY = NEW_EXPLICIT_COROLLARY_OF_FROZEN_CURRENT_THEOREM`.  The first
unproved implication is

\[
\left.
\begin{gathered}
u=e^{ikd\cdot x}+u^s,\quad u^s\text{ outgoing},\\
u|_G\in H_0^1(G),\quad F_d(t)=0\text{ a.e.},\\
d\cdot J\text{ changes sign for a.e. }t\in I_d,\\
G\subset\{|d\cdot x|\le R_0\}
\end{gathered}
\right\}
\Longrightarrow G=\varnothing.
\]

A new radiation-aware theorem would have to forbid a compact, hyperplane-by-hyperplane balanced backflow pocket for the singleton incoming atom.  No exact physical counterexample was constructed, and no Rethlas certificate is needed.
