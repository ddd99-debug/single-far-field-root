# Actual forcing, cell prices, and complete matching

Author component calculation; not an accepted transfer theorem.
Definitions and proofs are in MATHEMATICAL_STATEMENT.md and PROOF.md.
Every equation below refers to the same frozen instance and the complete
field; no row or source has been independently adjusted.

## 1. The actual derivative data

On the fixed complete fluid \(\Omega\), with \(s_\lambda=u_\lambda-V_\lambda^H\),
\[
\mathfrak h_\lambda(t)=
\int_\Omega P_\lambda\cdot\nabla t+q_\lambda t+
\int_{A_0^H}\beta_\lambda t,\quad
P_\lambda=-C'_\lambda\nabla s_\lambda,\quad
q_\lambda=k^2j'_\lambda s_\lambda,
\]
\[
\beta_\lambda=J_\lambda^H
[\partial^\bullet q_\lambda^H+
(\operatorname{div}_{\Gamma_\lambda^H}W)q_\lambda^H]\circ\Xi_\lambda.
\]
The volume functional is supported on the whole affected collar fluid,
including all moved channel segments and lips. Only its displayed
surface term is aperture-supported. The moment-support neighbourhood
is fixed and carries no local coefficient forcing; this does not make
its solution or entrance-cut data zero.

The housing conormal derivative retains
\[
\partial^\bullet q_H=(\partial^\bullet\nu_H)\cdot\nabla H+
\nu_H\cdot(\nabla\dot H-DW^T\nabla H),\qquad
\partial^\bullet\nu_H=-(I-\nu_H\nu_H^T)DW^T\nu_H.
\]
The Dirichlet trace is the reason its first summand vanishes on the
smooth housing. The area derivative is
\(\dot J^H=J^H(\operatorname{div}_{\Gamma^H}W)\circ\Xi\).

## 2. Spaces and physical scaling

The limiting mouth trace space is
\[
\|\varphi\|_{\mathcal E}^2=
\sum_{j\ge1}\sqrt{\lambda_j}|\varphi_j|^2+
\int_{\mathbb R^2}|\xi||\widehat{E_0\varphi}(\xi)|^2d\xi.
\]
The two terms are the exact energies of the decaying full tube and
half-space harmonic extensions. The inverse \(D_0+\Lambda_H\) has norm
one from \(\mathcal E'\) to \(\mathcal E\), in these energy norms.
This is reproved in PROOF §3 from the complete modal/Fourier extensions.

For actual finite rounded cells, use the trace quotient
\(\mathcal E_p^{\rm fin}\) from PROOF (4.1), retaining every artificial
boundary. Its harmonic extension \(H_p\) is a geometric construction.
It is not identified with the limiting cell without a comparison.
The zero-artificial-trace forced interior component is also retained.

| Object under \(x=x_p+\rho_pt,\ v=A_pV\) | Exact physical factor |
|---|---|
| Gradient bilinear form, test amplitude one | \(A_p\rho_p\) |
| Mass bilinear form | \(A_pk^2\rho_p^3\) |
| Surface density against a test | \(\rho_p^2\), with the actual surface Jacobian |
| Density in the normalized cell equation | \((A_p\rho_p)^{-1}\) times the physical functional |
| Corrected scaled conormal | \((\rho_p/A_p)c_D\) |
| Cut conormal/test pairing | \(A_p\rho_p\) after normalization |
| Reconstructed cap field in Poisson observation | \(A_p\rho_p^2\), times chart/flow area |

Here \(\rho_p=\ell_ph(1+h\beta_p(1))/k\) is a reference length,
not a claim that the transported channel is circular. \(A_p\ne0\)
is solely a bookkeeping field normalization. Changing it alters input
and reconstruction inversely and cannot improve the physical price.

## 3. Explicit induced finite-cell source

For \(E_p\tau(x)=H_p\tau((x-x_p)/\rho_p)\),
\[
\mathfrak f_{p,\lambda}(\tau)=\frac1{A_p\rho_p}
\left[\int_{D_p}(-C'_\lambda\nabla s_\lambda)\cdot\nabla E_p\tau+
k^2j'_\lambda s_\lambda E_p\tau+
\int_{A_0^H\cap D_p}\beta_\lambda E_p\tau\right].
\]
Its direct bound is
\[
\|\mathfrak f_{p,\lambda}\|
\le |A_p|^{-1}\left[
\rho_p^{-1/2}\|C'_\lambda\nabla s_\lambda\|_2+
k^2c_p\rho_p^{1/2}\|j'_\lambda s_\lambda\|_2+
d_p\|\beta_\lambda\|_{L^2(A_0^H\cap D_p)}\right].
\]
The constants \(c_p,d_p\) are the actual finite-cell Poincare and trace
constants, not a declared uniform asymptotic limit. For a cutoff
\(\eta E_p\tau\), the gradient constant becomes
\(\|\eta\|_\infty+\rho_pc_p\|\nabla\eta\|_\infty\).
The formula is for the actual source, but its right side is not
calibrated against the response budget.

The full transport gives
\(e^{-5\lambda A_1}I\le C_\lambda\le e^{5\lambda A_1}I\),
with \(A_1=\|DW\|_\infty\) including the fixed \(f\) derivatives and
\(\delta^{-1}\) cutoff cost. It is legitimate to use this finite-cell
metric exactly. It is not legitimate to replace finite rounding by a
limit without pricing the remaining region, trace identification,
mass term \((k\rho_p)^2j_\lambda\), and incoming high tail.

## 4. Cut and localization ledger

Use the outward normal of EACH piece, not a single unmarked normal.
For \(v=\dot s_\lambda\), the complete local cut data are
\[
\tau_D=v|_{\rm cut},\qquad
c_D=n_D\cdot(C_\lambda\nabla v+C'_\lambda\nabla s_\lambda).
\]

| Location | Values | Corrected flux | Source that remains |
|---|---|---|---|
| Every entrance cut | Same trace from both pieces | \(c_-+c_+=0\) away from a cap | All incoming cavity/moment coupling; no assumed zero cut data |
| Every interior tube cut | Same full trace | \(c_-+c_+=0\) | Both sides of \(P_\lambda=-C'\nabla s\) |
| Every exit cut | Same full trace | \(c_-+c_+=0\) | Full reflected and incoming modal sequences |
| Virtual housing cap used as an interface | Same trace | \(c_-+c_+=\beta_\lambda\) | Cap conormal material derivative and area term, once |
| True material wall | Zero material derivative trace | No artificial flux cancellation | Physical normal wall load in the Eulerian formulation |
| Sphere \(45/k\) | Entire sphere trace | Exact outgoing DtN | Zero new incident load for \(s\) and its derivative |

If a cell spans the cap, its local forcing contains \(\beta_\lambda\)
internally instead; the artificial-cut sum is zero. Do not use both
cap conventions at once.

The full value/conormal sequence norms on a reference disk are
\(\sum\sqrt{\lambda_j}|\tau_j|^2\) and
\(\sum|c_j|^2/\sqrt{\lambda_j}\). Every \(j\ge1\) is included.
Deformed coefficients can mix all these modes.

Localization gives exactly
\[
\mathcal B_\lambda(\eta v,t)-\mathfrak h_\lambda(\eta t)
=\int vC_\lambda\nabla\eta\cdot\nabla t
-\int tC_\lambda\nabla v\cdot\nabla\eta.
\]
An independent norm on each piece charges these terms; they cancel
algebraically only in a correctly assembled common field.

## 5. Receiver and virtual-cap cancellation

There is one receiver containing all outer stubs, rounded mouths and
the full exterior. Its weighted energy is PROOF (5.4). Its actual
right side includes \(\mathfrak h(e^{2\psi}\bar v)\) and full inlet
fluxes. BE009 (6.2) does not give coercivity for arbitrary such forced
fields; its homogeneous limiting equation is an essential hypothesis.

For the actual transpose \(z_{\lambda,\zeta}\), the cap jump is
\(\nabla s_{\rm inside}-\nabla s_{\rm outside}=q_H\nu_H\).
The full stress calculation gives the cap contribution
\(-q_HW\cdot\nabla z\) to \(\mathcal B'(s,z)\).
Together with the actual conormal and area derivative it becomes
\[
\mathfrak h(z)=
\int_{A_\lambda^H}
[(\partial_{\nu_H}H_\lambda^{\rm E})z
-H_\lambda^{\rm E}\partial_{\nu_H}z]
-\int_{\partial E_\lambda}(W\cdot\nu_E)q_s q_z.
\]
The physical cap rim has zero test trace. Artificial cap subdivisions
retain their edge fluxes until cancellation. This removes tangential
transport artifacts but does not bound the normal-stress pairing.
All \(\|\zeta\|_{Y^*}\le1\) must be retained.

## 6. Different matched comparison after the first norm failure

The explicit comparison is (7.1) of PROOF: old exact \(s_0=u_0\)
inside the housing, exact new exterior Poisson solution with the
transported full old trace \(g_0\) outside. Equal traces prove \(H^1\);
the material trace is zero and the complete outgoing sphere condition
is satisfied. No unknown \(s_\lambda\) is used in its construction.

Its weak residual is
\[
\ell_\lambda=-D_\lambda^I s_0+
\operatorname{cap}\left[
\widetilde q_\lambda-\widetilde q_0+
(\widetilde\Lambda_\lambda-\widetilde\Lambda_0)g_0\right].
\]
The equivalent strong volume/cap pair is
\[
f_\lambda=\operatorname{div}[(C_\lambda-I)\nabla s_0]
+k^2(j_\lambda-1)s_0,\qquad
d_\lambda=\widetilde q_\lambda+\widetilde\Lambda_\lambda g_0
-n_I\cdot C_\lambda\nabla s_0.
\]
The difference between the two cap formulas is precisely the flux
created when the strong volume divergence is integrated by parts.
This sign/flux check prevents double-counting an interface defect.

The energy-dual source is (4.2) with
\[
(P,q,\beta)\mapsto
\big(-(C_\lambda-I)\nabla s_0,\ k^2(j_\lambda-1)s_0,\
\widetilde q_\lambda-\widetilde q_0+
(\widetilde\Lambda_\lambda-\widetilde\Lambda_0)g_0\big).
\]
For a cap functional rather than an \(L^2\) density, use its exact
action on \(E_p\tau\); no unwarranted \(L^2\) assumption is made.

The old selector supplies the old-field estimate (8.3) and trace-mass
estimate (8.4). They make the first volume majorant finite but do not
price its cancellation with the conormal defect. The old receiver
estimate cannot be extended to the entire collar band by assumption.

## 7. Reconstruction and what has not been paid

For every \(\lambda\in[0,a]\),
\[
F_\lambda-F_0=
\underbrace{(\mathcal G_\lambda-\mathcal G_0)
-(\mathcal P_\lambda^Y-\mathcal P_0^Y)g_0}_{\text{same-field exterior comparison}}
-\mathcal O\mathcal B_\lambda^{-1}\ell_\lambda.
\]
Each cell output restores its \(A_p\), its full physical area
\(\rho_p^2\), and the exact flow/trace Jacobian. The exterior operator
is common to all mouths. No background, third physical coefficient,
angular mode, conormal jump, or outgoing extension is dropped.

The unpaid item is a useful joint source/cut/receiver price for this
particular residual and its exterior comparison through the frozen
amplitude. The preceding computations supply the exact inputs, not a
certificate that this item is small or large.
