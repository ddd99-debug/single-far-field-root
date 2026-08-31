# Lane B — current, phase, and backflow beyond (7.53)--(7.55)

## Frozen setup and verdict

Assume a hypothetical pocket in the exact charter scope and put

\[
J=\operatorname{Im}(\overline u\nabla u).
\]

This isolated lane tried four routes: hyperplane-resolved flux, frequency motion of a regular wall, streamline topology, and exponentially weighted energy.  The first route survives hostile audit as a genuinely new scoped theorem.  The others give exact identities or countermodels but no fixed-frequency contradiction.

## New Theorem B1 — hyperplane-resolved current cancellation

### Statement

Let \(G\subset X_D\) be bounded, connected, and open, with

\[
0\ne u|_G\in H_0^1(G),\qquad (\Delta+k^2)u=0\text{ weakly in }G.
\]

Extend \(J|_G\) by zero to \(\mathbb R^3\).  For \(e\in S^2\), define for almost every \(t\)

\[
F_e(t)=\int_{G\cap\{e\cdot x=t\}}e\cdot J(x)\,d\mathcal H^2(x).
\]

Then:

1. \(F_e(t)=0\) for almost every \(t\), for every \(e\in S^2\);
2. every longitudinal Fourier, Laplace, and polynomial moment vanishes;
3. for \(e=d\), on almost every nonempty slice, \(d\cdot J\) assumes both signs;
4. if \(R_0\) is large enough that \(d\cdot J>k/2\) on \(X_D\setminus B_{R_0}\), then
   \[
   G\subset\{x:|d\cdot x|\le R_0\};
   \]
5. with \(v=e^{-ikd\cdot x}u\),
   \[
   \int_{G\cap\{d\cdot x=t\}}d\cdot J[v],d\mathcal H^2
   =-k\int_{G\cap\{d\cdot x=t\}}|v|^2,d\mathcal H^2
   \quad\text{for a.e. }t.
   \]

No regularity of \(\partial G\) beyond \(H_0^1(G)\) is required.

### Proof

Because \(u,\nabla u\in L^2(G)\), \(J\in L^1(G)\).  For a real \(\phi\in C^\infty(\mathbb R^3)\), use \(\phi u\in H_0^1(G)\) as a test function in the weak equation (equivalently use its conjugate according to the sesquilinear convention).  Taking the imaginary part gives

\[
\int_GJ\cdot\nabla\phi,dx=0.
\tag{B1.1}
\]

Thus the zero extension is a compactly supported distributionally divergence-free \(L^1\) field.  For \(\psi\in C_c^\infty(\mathbb R)\), coarea and (B1.1) yield

\[
\int_{\mathbb R}F_e(t)\psi'(t)\,dt
=\int_Ge\cdot J(x)\psi'(e\cdot x),dx=0.
\]

Hence \(F_e'=0\) in distributions.  Since \(F_e\in L_c^1(\mathbb R)\), its constant representative is zero:

\[
\boxed{F_e(t)=0\quad\text{for a.e. }t.}
\tag{B1.2}
\]

Integration of (B1.2) against \(e^{\zeta t}\), with arbitrary \(\zeta\in\mathbb C\), gives

\[
\boxed{\int_Ge^{\zeta e\cdot x},e\cdot J(x)\,dx=0.}
\tag{B1.3}
\]

This includes every longitudinal moment and is strictly stronger than the frozen vector identity \(\int_GJ=0\).

Now take \(e=d\).  The real-valued function \(d\cdot J\) is real analytic on the connected exterior and is not identically zero because the uniform outgoing asymptotics give

\[
d\cdot J(x)=k+O(|x|^{-1})
\quad (|x|\to\infty).
\]

Its three-dimensional zero set has measure zero.  Fubini therefore shows that on almost every nonempty open slice \(G_t\), it is nonzero almost everywhere.  Its integral is zero by (B1.2), so it must have positive and negative sets of positive surface measure.  This proves slice-by-slice backflow.

Choose \(R_0\) so that \(d\cdot J>k/2\) outside \(B_{R_0}\).  If \(G\) contained a point with \(d\cdot x>R_0\), openness would give a positive-measure interval of nonempty slices with \(t>R_0\).  Every point of such a hyperplane has \(|x|\ge t>R_0\), so its flux is strictly positive, contradicting (B1.2).  Apply the same argument for \(t<-R_0\).  This proves the slab confinement.  The same reasoning gives a field-dependent slab in every direction \(e\) with \(e\cdot d\ne0\).

Finally,

\[
J[e^{-ikd\cdot x}u]=J[u]-kd|u|^2.
\]

Taking its \(d\)-component and using (B1.2) proves the gauged slice identity.  Where \(v=|v|e^{i\psi}\) has a phase lift, it says the \(|v|^2\)-weighted slice mean of \(\partial_d\psi\) is exactly \(-k\).  This completes the proof.

### Exact scope and novelty

ROUND009 (7.53)--(7.55) supplied only compact-current conservation, \(\int_GJ=0\), and at least one finite-region backflow point.  B1 resolves every affine slice, forces both signs on almost every active incident slice, and excludes any pocket extending outside a field-dependent slab.  It is therefore a fully proved strengthening of a necessary condition and a nontrivial class exclusion, but not a proof that no balanced pocket exists.

## Audited identity B2 — regular-wall frequency transversality

Let \(u(\kappa,\cdot)\) be \(C^1\) near \(k_0\), let \(G_0\) be a bounded \(C^2\) nodal domain at \(k_0\), set \(v=\partial_\kappa u|_{k_0}\) and \(q=\partial_\nu u\).  Differentiating the PDE and applying Green's second identity gives

\[
\boxed{
\int_{\partial G_0}v\overline q,dS
=2k_0\int_{G_0}|u|^2,dx>0.}
\tag{B2.1}
\]

Thus \(v\notin H_0^1(G_0)\).  If a \(C^1\) family of regular nodal walls moves with real outward speed \(h\), differentiation of the zero trace gives \(v+hq=0\), and

\[
\boxed{
\int_{\partial G_0}h|q|^2,dS
=-2k_0\int_{G_0}|u|^2,dx<0.}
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
\int_G\chi(|\nabla u|^2-k^2|u|^2),dx
=\frac12\int_G(\Delta\chi)|u|^2,dx.}
\tag{B4.1}
\]

Taking \(\chi=e^{2\tau e\cdot x}\) yields

\[
\boxed{
\int_G|\nabla(e^{\tau e\cdot x}u)|^2,dx
=(k^2+\tau^2)\int_Ge^{2\tau e\cdot x}|u|^2,dx.}
\tag{B4.2}
\]

Every bounded Dirichlet eigenfield satisfies this exact identity, so it supplies no coefficient-one obstruction.

## Lane conclusion and first blocker

`LANE_B_FINAL = NEW_SCOPED_THEOREM_WITH_EXACT_GLOBAL_BLOCKER`

The surviving new theorem is B1.  The first unproved implication is

\[
\left.
\begin{gathered}
u=e^{ikd\cdot x}+u^s,\quad u^s\text{ outgoing},\\
u|_G\in H_0^1(G),\quad F_d(t)=0\text{ a.e.},\\
d\cdot J\text{ changes sign on a.e. active slice},\\
G\subset\{|d\cdot x|\le R_0\}
\end{gathered}
\right\}
\Longrightarrow G=\varnothing.
\]

A new radiation-aware theorem would have to forbid a compact, hyperplane-by-hyperplane balanced backflow pocket for the singleton incoming atom.  No exact physical counterexample was constructed, and no Rethlas certificate is needed.
