# Coefficient-one margin continuity

## One fixed boundary Hilbert space

Let \(\Phi_t:\Gamma_+^0\to\Gamma_+(t)\) be the normal-graph
parametrization and let \(J_\partial(t)\) be its surface Jacobian.  The map

\[
 {\cal B}_t f
 =J_\partial(t)^{1/2}(f\circ\Phi_t)
\tag{C.1}
\]

is unitary from \(L^2(\Gamma_+(t))\) to
\(L^2(\Gamma_+^0)\).  It removes any ambiguity caused by comparing
subspaces on different boundaries.

Choose the analytic physical eigenframe \(u_c(t),u_s(t)\) corresponding to
(H.3), and define

\[
 w_j(t)={\cal B}_t
 \bigl(\partial_{\nu_t}u_j(t)|_{\Gamma_+(t)}\bigr),
 \qquad
 {\cal Q}_t z=z_cw_c(t)+z_sw_s(t).
\tag{C.2}
\]

The fixed-domain elliptic operator family has common
\(H^2\cap H_0^1\) domain.  Its Riesz projection is analytic into that
domain, so the normalized eigenframe is analytic in \(H^2\).  The
transformed normal derivative is a first-order boundary operator whose
coefficients are analytic in \(t\).  The \(H^2\) normal-trace theorem
therefore gives

\[
 t\longmapsto w_j(t)
 \quad\text{analytic in }H^{1/2}(\Gamma_+^0),
\tag{C.3}
\]

and in particular in \(L^2(\Gamma_+^0)\).

The two columns in (C.2) are linearly independent.  If an eigenfunction in
their span had zero outer normal trace, it would have zero Dirichlet and
Neumann data on the same smooth wall and hence vanish by boundary unique
continuation.  Thus

\[
 G_t={\cal Q}_t^*{\cal Q}_t
\tag{C.4}
\]

is invertible, and the orthogonal projector onto the pulled-back trace
plane is

\[
 \Pi_t={\cal Q}_tG_t^{-1}{\cal Q}_t^*.
\tag{C.5}
\]

Equations (C.3)--(C.5) prove norm-continuity, in fact real analyticity, of
\(\Pi_t\) as an operator on the fixed \(L^2\) space.

## Fixed-domain proof for the physical scattering trace

Here the datum is always the corrected outer-obstacle trace

\[
 q^+_{+,d}(t)
 =\partial_{\nu_t}U_{D_+(t),d}|_{\Gamma_+(t)},
\qquad
 U_{D_+(t),d}=e^{ikd\cdot x}+u^s_t,
\tag{C.6}
\]

where \(u^s_t\) is outgoing and \(U_{D_+(t),d}=0\) on
\(\Gamma_+(t)\).  We now prove the needed continuity rather than posit it.

Choose a sphere \(S_R\) enclosing every \(D_+(t)\), and let
\(\Lambda_R\) be the exact outgoing exterior Dirichlet-to-Neumann map on
\(S_R\).  On
\(G_t=B_R\setminus\overline{D_+(t)}\), the total field is equivalently the
unique solution of

\[
\begin{cases}
(\Delta+k^2)U_t=0&\text{in }G_t,\\
U_t=0&\text{on }\Gamma_+(t),\\
(\partial_r-\Lambda_R)U_t
 =(\partial_r-\Lambda_R)e^{ikd\cdot x}&\text{on }S_R.
\end{cases}
\tag{C.7}
\]

Extend \(\Phi_t\) to a smooth diffeomorphism
\(\Psi_t:G_0\to G_t\) which is the identity near \(S_R\).  It depends
real analytically on the finite parameter \(t\).  Pulling (C.7) back gives
an operator

\[
 {\mathscr L}_t:
 X\longrightarrow
 L^2(G_0)\times H^{1/2}(S_R),
\quad
 X=\{v\in H^2(G_0):v|_{\Gamma_+^0}=0\}.
\tag{C.8}
\]

Its interior coefficients are analytic in \(t\), and its transparent
boundary operator is fixed because \(\Psi_t\) is the identity near \(S_R\).
Hence \(t\mapsto{\mathscr L}_t\) is analytic in operator norm.

For completeness, \({\mathscr L}_0\) is Fredholm of index zero by the
elliptic estimate for the truncated transparent problem.  In local
cotangent variables on \(S_R\), the outgoing exterior map
\(\Lambda_R\) has principal symbol \(-|\xi|\), while the interior normal
derivative has complementing root \(+|\xi|\); hence
\(\partial_r-\Lambda_R\) is an elliptic boundary operator.  The index is
zero by the standard homotopy to the coercive modified-Helmholtz
transparent problem, during which the principal boundary symbol is
unchanged.  Its kernel is zero.  Indeed a kernel element extends through
\(S_R\) to an outgoing homogeneous exterior Dirichlet solution; Rellich
uniqueness makes that extension, and then the interior field, zero.  Thus
\({\mathscr L}_0\) is an isomorphism.  The analytic inverse theorem yields

\[
 t\longmapsto U_t\circ\Psi_t
 \quad\text{analytic in }H^2(G_0).
\tag{C.9}
\]

The pulled obstacle normal is an analytic normalized inverse-transpose
Jacobian applied to \(\nu_0\).  Applying the \(H^2\) normal-trace map to
(C.9), and then the surface unitary (C.1), proves

\[
 \widehat q_t:={\cal B}_t q^+_{+,d}(t)
 \longrightarrow\widehat q_0
 \quad\text{in }H^{1/2}(\Gamma_+^0)
 \hookrightarrow L^2(\Gamma_+^0).
\tag{C.10}
\]

This supplies the shape-continuity step that was not justified in the
historical sketch.  It uses the coefficient-one plane wave throughout;
no arbitrary boundary datum or Herglotz replacement enters.

## Uniform positive distance

In the fixed Hilbert space define

\[
 \delta(t)
 =\operatorname{dist}_{L^2(\Gamma_+(t))}
   \bigl(q^+_{+,d}(t),T_+E_k(\Omega_t)\bigr)
 =\|(I-\Pi_t)\widehat q_t\|_{L^2(\Gamma_+^0)}.
\tag{C.11}
\]

The first equality is preserved by the unitary (C.1).  From (C.5) and
(C.10),

\[
 |\delta(t)-\delta(0)|
 \le
 \|\widehat q_t-\widehat q_0\|_2
 +\|\Pi_t-\Pi_0\|\,\|\widehat q_0\|_2
 +\|\Pi_t-\Pi_0\|\,\|\widehat q_t-\widehat q_0\|_2
 \longrightarrow0.
\tag{C.12}
\]

The exact seed calculation (B.15) gives
\(\delta(0)=\delta_0>0\).  After one final reduction of \(\epsilon\),

\[
 \boxed{\delta(t)\ge c:=\delta_0/2>0
 \quad\text{for every }|t|<\epsilon.}
\tag{C.13}
\]

By the already-established corrected trace-space/collision bridge, (C.13)
places every member strictly outside the collision membership condition.
That bridge is used here as an imported dependency and is not re-proved.
