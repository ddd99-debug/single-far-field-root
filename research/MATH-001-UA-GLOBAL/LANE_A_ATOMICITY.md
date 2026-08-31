# Lane A — coefficient-one atomicity at infinity

## Frozen statement

Fix the charter's exact `k>0` and `d in S^2`.  Let `D` be admissible,

\[
u=e^{ikd\cdot x}+u^s
\]

its coefficient-one sound-soft total field in the connected exterior \(X_D\), and suppose, only for this lane, that a bounded connected open \(G\subset X_D\) satisfies

\[
0\ne u|_G\in H_0^1(G),\qquad (\Delta+k^2)u=0\quad\hbox{in }G.
\]

No boundary regularity for \(G\) is assumed.  The conclusion of this lane was fixed before seeing the other lanes.

## Plan A1 — distributional Fourier obstruction

Let

\[
W=E_G(u|_G)\in H_c^1(\mathbb R^3),\qquad
\mu=(\Delta+k^2)W\in H_c^{-1}(\mathbb R^3).
\]

Paley--Wiener gives an entire Fourier transform of \(W\), and, with
\(\widehat W(\zeta)=\int W(x)e^{-i\zeta\cdot x}\,dx\),

\[
\boxed{\widehat\mu(\zeta)
=(k^2-\zeta\cdot\zeta)\widehat W(\zeta).}
\tag{A1}
\]

Therefore \(\widehat\mu\) vanishes on the complete complex characteristic quadric \(\zeta\cdot\zeta=k^2\), not merely on the real sphere.  If

\[
\Phi_k^+(x)=\frac{e^{ik|x|}}{4\pi|x|},
\qquad (\Delta+k^2)\Phi_k^+=-\delta_0,
\]

then distributional convolution gives

\[
\boxed{\Phi_k^+*\mu=-W.}
\tag{A2}
\]

Thus every hypothetical pocket creates a nonzero compact source whose outgoing field is identically zero off \(\overline G\).  When \(G\) is smooth and \(q_G=\partial_{n_G}u\), integration by parts fixes the sign:

\[
\mu=-q_G\,\delta_{\partial G},
\qquad
\int_{\partial G}q_G(x)e^{-i\zeta\cdot x}\,dS_x=0
\quad(\zeta\cdot\zeta=k^2).
\tag{A3}
\]

More generally, \(\langle\mu,h\rangle=0\) for every homogeneous Helmholtz solution near \(\overline G\).  Hence the desired inference

\[
\widehat\mu|_{\{\zeta\cdot\zeta=k^2\}}=0\Longrightarrow\mu=0
\]

is false.  The exact pressure test is \(W=j_0(k|x|)\) on \(B_{\pi/k}\), extended by zero.  It produces a nonzero one-sheet source satisfying (A1)--(A3).  On the shell \(B_{2\pi/k}\setminus\overline{B_{\pi/k}}\), the same radial field gives a two-sheet example.  These are entire uniform-Herglotz fields, not coefficient-one physical fields.

## Plan A2 — scattering-operator atomicity

In the distributional angular representation,

\[
S_D\delta_d=\delta_d+\frac{ik}{2\pi}A_D,
\qquad A_D\in C^\omega(S^2).
\tag{A4}
\]

The singleton incoming atom persists and the added outgoing amplitude is analytic.  But subtracting the compact field \(W\) changes the spatial Fourier transform only by the entire function \(\widehat W\).  It changes neither the incoming atom nor any far-zone coefficient.  Hence angular wavefront, analytic-FBI, and far-field data cannot see the pocket source.

If a smooth pocket can be added as an admissible second wall, the relative scattering operator fixes \(\delta_d\).  Unitarity fixes the corresponding row, but reciprocity and time reversal generate an antipodal atom **plus a mandatory smooth tail**, not a second pure atom.  The finite-rank unitary model

\[
V_\alpha=I+(e^{i\alpha}-1)P_\phi,
\]

with real-analytic odd \(\phi\) satisfying \(\phi(\pm d)=0\), is nontrivial while fixing \(\delta_d\) and respecting the relevant abstract symmetries.  It is not a Euclidean obstacle; it proves only that scattering algebra alone cannot close the implication.

## Plan A3 — exact boundary-source self-consistency

Let \(\nu_D\) be the unit normal to \(\partial D\) pointing outward from
\(D\) into \(X_D\), and set \(q_D=\partial_{\nu_D}u_D\) on
\(\partial D\).  Freeze

\[
S_\Gamma\rho(x)=\int_\Gamma\Phi_k^+(x-y)\rho(y)\,dS_y,
\qquad (\Delta+k^2)\Phi_k^+=-\delta.
\]

With this orientation and sign convention, exterior Green representation gives
\(u_D^s=-S_{\partial D}q_D\).  Thus, for a smooth physical obstacle,

\[
u=p_d-S_{\partial D}q_D,\qquad
V_{\partial D}q_D=p_d|_{\partial D},
\qquad p_d=e^{ikd\cdot x}.
\tag{A5}
\]

A smooth pocket wall would add the affine cross-trace equation

\[
\boxed{p_d|_{\partial G}
-\gamma_{\partial G}S_{\partial D}q_D=0.}
\tag{A6}
\]

Every on-shell annihilator kills the pocket source in (A3).  Also \(\Phi_k^+*\mu=-W\) vanishes near \(\partial D\), so pairing \(\mu\) with the physical boundary representation reduces to \(0=0\).  The missing functional must be off shell and must use the nonlinear physical provenance in both equations (A5)--(A6); no supplied annihilator has that property.

## Plan A4 — local nodal factorization

Real-analytic factorization controls regular sheets and tangencies but cannot distinguish the obstacle's existing zero wall from a second closed zero wall.  Local factorization therefore needs a new nonlocal provenance theorem before it can use the atom at infinity.

## Audited frequency-jet identity

For a compactly contained pocket, let \(u_\kappa\) be the same-obstacle, same-direction physical family and \(\dot u=\partial_\kappa u_\kappa|_{k}\).  Differentiation gives

\[
(\Delta+k^2)\dot u=-2ku.
\]

Consequently

\[
\boxed{
\langle\mu,\overline{\dot u}\rangle
=-2k\int_G|u|^2\,dx<0.}
\tag{A7}
\]

Thus the pocket is invisible to all fixed-frequency homogeneous tests but detected by the first frequency jet.  This is the arbitrary-pocket version of the already frozen positive frequency-crossing mechanism in ROUND026; it is recorded as an audited identity, not promoted as a new theorem.  It does not decide a single fixed-frequency column.

## Lane conclusion

The atom-plus-analytic-outgoing structure does not by itself prohibit a compact nonradiating pocket source.  The exact first missing implication is

\[
\left.
\begin{gathered}
u=p_d-S_{\partial D}q_D,\quad
V_{\partial D}q_D=p_d|_{\partial D},\\
u^s\text{ outgoing with analytic far field}
\end{gathered}
\right\}
\Longrightarrow
\text{no nonzero }E_G(u|_G)\in H_c^1.
\]

`LANE_A_FINAL = CHECKPOINT_NO_NEW_GLOBAL_THEOREM`

`RETHLAS_REQUIRED = FALSE`
