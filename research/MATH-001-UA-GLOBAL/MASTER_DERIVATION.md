# MATH-001 master derivation

## Authority, target, and quantifiers

This is a candidate-only working-research record based at

\[
\texttt{bdd65dab3aa7fcf842c0bc5739dd37bb6fb08b6c}.
\]

It does not modify canonical control and does not create ROUND028. Fix the charter's exact \(k>0\) and \(d\in S^2\). For every bounded open sound-soft obstacle \(D\) with smooth boundary and connected exterior \(X_D\), let

\[
u_D=e^{ikd\cdot x}+u_D^s
\]

be the coefficient-one physical field. UA-GLOBAL-001 asks whether every bounded connected open \(G\subset X_D\) satisfying

\[
u_D|_G\in H_0^1(G),\qquad
(-\Delta_G^D-k^2)u_D|_G=0
\]

must have zero restriction. Since \(u_D\) is analytic and nonzero at infinity, zero restriction on a nonempty open set is impossible by UCP; the target is the nonexistence of \(G\).

The target is stronger than terminal obstacle uniqueness. A weak pocket can have singular ownership seams and need not itself furnish a smooth second obstacle. Lemma C-FILL-IN records the additional gates under which a smooth embedded wall does furnish one.

## Isolation protocol

Lanes A, B, and C were run as separate first reports and frozen before their conclusions were exchanged. Lane D and the source-specific Lane E audit were developed independently of those first reports. The hostile synthesis was performed only after all five records had fixed their own conclusions.

The plans were genuinely distinct:

- Lane A used compact zero extension, the full complex Fourier quadric, scattering atomicity, and exact boundary-source annihilators.
- Lane B used weak current conservation, coarea tomography, frequency derivatives, streamline winding, and weighted energy.
- Lane C tried partial waves, separable symmetry, shape continuation, and explicit outgoing sources.
- Lane D used local Cauchy uniqueness, analytic jets, layer-potential Fredholm structure, and free-boundary derivatives.
- Lane E audited accessible primary theorems and two alleged global solutions line by line.

## Step 1 — exact pocket source

Assume a pocket for contradiction or constraint extraction and set

\[
W=E_G(u_D|_G),\qquad
\mu=(\Delta+k^2)W.
\]

Then \(W\in H_c^1(\mathbb R^3)\), \(\mu\in H_c^{-1}(\mathbb R^3)\), and

\[
\widehat\mu(\zeta)
=(k^2-\zeta\cdot\zeta)\widehat W(\zeta).
\tag{M1}
\]

Thus \(\widehat\mu\) vanishes on the full complex characteristic quadric. With the outgoing fundamental solution,

\[
\Phi_k^+*\mu=-W.
\tag{M2}
\]

The source is exactly nonradiating and all fixed-frequency homogeneous tests annihilate it. For a smooth \(G\), \(\mu=-q_G\delta_{\partial G}\). A radial Dirichlet eigenfunction supplies an exact nonzero countermodel to the inference “on-shell annihilation implies zero source.” This blocks Lane A at the nonlinear physical cross-trace equation, not at Fourier analysis.

The frequency derivative detects the source:

\[
\langle\mu,\overline{\partial_k u_D}\rangle
=-2k\int_G|u_D|^2\,dx<0
\tag{M3}
\]

for compactly contained pockets. This is an off-shell identity and an arbitrary-pocket analogue of the already frozen ROUND026 crossing; it does not decide one fixed-frequency column.

## Step 2 — explicit hyperplane-resolved current corollary

For any bounded connected open \(G\subset\mathbb R^3\) and any weak
Helmholtz solution \(u\in H_0^1(G)\), define

\[
J=\operatorname{Im}(\overline u\nabla u).
\]

ROUND009 (7.52) already proves that testing the weak equation by \(\phi u\)
for every real smooth \(\phi\), then taking the imaginary part, gives

\[
\int_G J\cdot\nabla\phi\,dx=0.
\tag{M4}
\]

Because \(J\in L^1(G)\), its zero extension is a compactly supported
distributionally divergence-free field. For \(e\in S^2\), set

\[
I_e=\left\{t\in\mathbb R:
\mathcal H^2\bigl(G\cap\{e\cdot x=t\}\bigr)>0\right\},
\]

and use coarea to define

\[
F_e(t)=\int_{G\cap\{e\cdot x=t\}}e\cdot J\,d\mathcal H^2
\]

for almost every \(t\). Equation (M4) implies \(F_e'=0\) in distributions. Since \(F_e\in L_c^1(\mathbb R)\),

\[
\boxed{F_e(t)=0\quad\text{for a.e. }t,\ \text{for every }e\in S^2.}
\tag{M5}
\]

This is B1, a new explicit corollary of the frozen distributional current
theorem, not a new theorem.  Up to (M5), no physical incidence is used.

Now specialize to the exact coefficient-one physical field \(u=u_D\), with
outgoing remainder in the connected exterior and the frozen uniform
far-field asymptotic.  For \(e=d\), analyticity and
\(d\cdot J\to k\) imply that \(d\cdot J\) has both signs for
Lebesgue-almost every \(t\in I_d\).  No sign assertion is made for
exceptional \(t\) or for zero-area slices. If \(R_0\) satisfies
\(d\cdot J>k/2\) outside \(B_{R_0}\), then

\[
\boxed{G\subset\{|d\cdot x|\le R_0\}.}
\tag{M6}
\]

The gauged field \(v=e^{-ikd\cdot x}u_D\) obeys

\[
\int_{G\cap\{d\cdot x=t\}}d\cdot J[v]\,d\mathcal H^2
=-k\int_{G\cap\{d\cdot x=t\}}|v|^2\,d\mathcal H^2
\quad\text{for a.e. }t\in\mathbb R.
\tag{M7}
\]

Thus every hypothetical pocket is balanced slice by slice, not only in total. The result excludes pockets reaching outside a field-dependent slab and any candidate lacking the exact slice balance. It does not forbid a compact balanced-backflow pocket.

## Step 3 — new local normal-phase no-go

Suppose a regular wall patch \(\Sigma\Subset X_D\) has \(u_D=0\) and \(q=\partial_\nu u_D\). If \(q\) lies in one fixed real line \(e^{i\theta}\mathbb R\), then

\[
w=\operatorname{Im}(e^{-i\theta}u_D)
\]

has zero Dirichlet and Neumann data on \(\Sigma\). Local Cauchy uniqueness and exterior UCP make \(w\) zero throughout \(X_D\). The far-field expansion would then force

\[
\sin(kd\cdot x-\theta)+O(|x|^{-1})=0
\]

at infinity, a contradiction along a sequence of points parallel to \(d\). Therefore:

\[
\boxed{\partial_\nu u_D\text{ cannot have constant phase modulo }\pi
\text{ on any regular interior wall patch}.}
\tag{M8}
\]

This is Theorem D1. ROUND009, Theorem 7.1 already proves real-linear
independence of \(\operatorname{Re}q\) and \(\operatorname{Im}q\) on every
nonempty open subpatch of an exposed discrepancy wall produced by a
two-obstacle collision, using the same Cauchy/UCP/asymptotic mechanism. D1
reuses that frozen mechanism but extends the hypothesis to any regular
interior nodal-wall patch of a single physical field, whether or not it comes
from a collision. This strictly larger hypothesis is why
`D1_NOVELTY = GENUINELY_NEW_SCOPE_EXTENSION`. It does not cover an everywhere
phase-twisting trace or a wholly singular capacitary wall.

## Step 4 — construction audit

No exact coefficient-one pocket was constructed.

For a sound-soft ball, the exact partial-wave coefficients show that a second concentric zero sphere would require equality of

\[
\frac{j_\ell(kb)}{h_\ell^{(1)}(kb)}
\quad\text{and}\quad
\frac{j_\ell(ka)}{h_\ell^{(1)}(ka)}
\]

for every \(\ell\), whose large-\(\ell\) asymptotics force \(a=b\). Symmetry-protected toroidal doublets, confocal separated fields, radial Bessel pockets, and flexible entire nodal waves all fail the singleton-atom gate. A plane wave plus one monopole has at most latitude-circle zeros. The natural differentiable deformation from a radial generalized-incidence seed has superdistributional wall-velocity coefficients and cannot produce a standard \(C^1\) branch. None of these failures excludes a remote, isolated, symmetry-neutral root.

If an exact connected embedded smooth wall \(\Sigma\Subset X_D\) were found, filling its bounded side into \(D\) would produce a distinct admissible obstacle with the same physical field and far field. That bridge verifies the terminal gates only for the stated smooth embedded case; it is not a construction.

## Step 5 — local analytic and Fredholm audit

On an analytic wall, arbitrary analytic complex normal data determine a local Helmholtz solution through Cauchy--Kowalevski. The wall relation

\[
\partial_\nu^2u=-H\partial_\nu u
\]

starts a recursion for all normal jets. Hence local analyticity and finite jets do not encode the incoming atom.

For a smooth pocket, the normal trace belongs to the ordinary
interior-eigenvalue kernel of the single-layer map. Before fixing the affine
coupling, let \(\nu_D\) be the unit normal to \(\partial D\) pointing
outward from \(D\) into \(X_D\), set
\(q_D=\partial_{\nu_D}u_D\), and freeze

\[
S_\Gamma\rho(x)=\int_\Gamma\Phi_k^+(x-y)\rho(y)\,dS_y,
\qquad (\Delta+k^2)\Phi_k^+=-\delta.
\]

Exterior Green representation then gives
\(u_D^s=-S_{\partial D}q_D\), hence
\(u_D=p_d-S_{\partial D}q_D\) and
\(V_{\partial D}q_D=p_d|_{\partial D}\). The missing condition remains the
affine coupling

\[
V_{\partial D}q_D=p_d|_{\partial D},\qquad
p_d|_{\partial G}
-\gamma_{\partial G}S_{\partial D}q_D=0.
\tag{M9}
\]

Positive wall separation makes the cross operator smoothing. Fredholm kernels, shape derivatives, and spectral flow do not prove that the fixed affine right-hand side is outside its range.

## Step 6 — hostile prior-art comparison

Accessible primary sources give:

- local/small-sandwich uniqueness (Stefanov--Uhlmann);
- positive-supersolution and slab uniqueness (Ikehata);
- flat/polyhedral uniqueness (Alessandrini--Rondi and corrigendum);
- almost-sure uniqueness under random \(k\) or \(d\) (Hongyu Liu);
- flexible compact nodal topology for freely chosen entire waves (Canzani--Sarnak).

None has the frozen arbitrary-smooth, preassigned deterministic singleton column. Genqian Liu's claimed proof first fails when a particular complex eigenfunction is declared real. Ramm's claimed proof first fails when a layer-potential equality is analytically continued through its source surface. The supplied half-wavelength manuscript remains size-scoped.

## Final theorem classification

The hostile synthesis accepts exactly:

\[
\boxed{\texttt{NEW_SCOPED_THEOREM_WITH_EXACT_GLOBAL_BLOCKER}.}
\]

The sole new candidate theorem is:

1. D1 — local normal-phase variation on every regular interior pocket-wall
   patch, a genuinely new scope extension of ROUND009, Theorem 7.1.

The new explicit corollary is:

1. B1 — hyperplane-resolved current cancellation for every bounded connected
   open \(G\) and weak Helmholtz \(u\in H_0^1(G)\), plus
   almost-every-active-slice sign change and field-dependent slab confinement
   after imposing the coefficient-one physical hypotheses.

Neither D1 nor B1 proves UA-GLOBAL-001. The final outcome remains
`NEW_SCOPED_THEOREM_WITH_EXACT_GLOBAL_BLOCKER` solely because D1 is a new
theorem. No exact physical pocket was constructed. Terminal uniqueness and
terminal counterexample booleans therefore remain false.

## First unproved implication

The first remaining arrow is

\[
\left.
\begin{gathered}
u_D=e^{ikd\cdot x}+u_D^s,\quad u_D^s\text{ outgoing},\\
u_D|_G\in H_0^1(G),\\
F_e(t)=0\text{ a.e. for every }e,\\
d\cdot J\text{ has both signs for a.e. }t\in I_d,\\
G\subset\{|d\cdot x|\le R_0\},\\
\partial_\nu u_D\text{ phase-twists on every regular wall patch}
\end{gathered}
\right\}
\Longrightarrow G=\varnothing.
\tag{M10}
\]

No known radiation-aware argument proves (M10), and exact local PDE models show that its current, multiplicity, phase-winding, and analytic pieces are mutually compatible without the singleton physical provenance. No deterministic computation is required for the next step, so Rethlas remains unnecessary.
