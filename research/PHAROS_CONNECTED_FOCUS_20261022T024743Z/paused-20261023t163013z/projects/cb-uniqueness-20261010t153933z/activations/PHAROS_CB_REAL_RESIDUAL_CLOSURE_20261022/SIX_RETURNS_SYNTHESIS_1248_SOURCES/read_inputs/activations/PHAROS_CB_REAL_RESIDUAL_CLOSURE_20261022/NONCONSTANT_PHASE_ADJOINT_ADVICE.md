**ADVICE_ONLY — native helper home sub72 — 2026-10-23 UTC — execution_backend: PHAROS.**

The one mechanism tested here is the **global Picone/ground-state identity for the complete adjoint difference, relative to the actual physical total field**. The test produces a regularized identity on the entire physical exterior, without deleting any zero. It does **not** force optical form and does **not** construct a legitimate non-optical radiating annihilator. The precise missing input is coercivity or phase continuation on the actual coupled admissible class. Positivity is not supplied by the quotient transformation: its nonnegative potential has the wrong sign, and for a radiating adjoint the two nonnegative volume terms diverge with the same explicit coefficient.

This is new advice, not a native fact or an all-pair classification. The previously delivered ordinary-annihilator report and ledger are preserved. Main's complete receipt was independently read as GM 4d6961b1be32dea0, timestamp 2026-10-23T11:41:10.664081+00:00. Patch-constant candidates are outside the question of this probe; their previous rigidity argument is not repeated.

**1. Exact current-pair scope and admissibility.**

Freeze one actual positive-scale nested pair \(D\Subset B\) in the accepted ac6edaca56e3ddfa construction, either its initial state or its actual first output. Write
\[
 \Gamma=\partial D,\quad \Sigma=\partial B,\quad
 \Omega=B\setminus\overline D,\quad G_D=\mathbb R^3\setminus\overline D.
\]
Retain the entire connected fluid, including all cavities and channels, and all original CB conditions. Both material normals point into their own fluid. The incident field is the preassigned coefficient-one \(p=e^{ikd\cdot x}\), \(k>0\). Put
\[
 U=U_D,\quad q_D=\partial_\nu U,\quad q_B=\partial_NU_B,\quad
 \tau=U|_\Sigma,\quad Q=\partial_NU|_\Sigma,\quad
 \gamma=\frac{k}{16\pi^2}.
\]
The actual residual is \(\mathcal R=\operatorname{Obs}(U_B-U_D)\). No parameter refinement, change of seed, or \(h\to0\) limit is made in this investigation.

The master space remains
\[
 X=H^2(\{50/k<|x|<52/k\};\mathbb C)
       \oplus H^2(\mathbb S^2;\mathbb C),
\]
with the specified unweighted sum of squared Cartesian derivatives and spherical covariant derivatives through order two, and complete FF4. Here \(A=\{50/k<|x|<52/k\}\). All geometries lie inside \(|x|<44/k\). Every surface measure below is physical area. Let \(E_E^\pm\) denote the complete outgoing/incoming exterior Dirichlet solvers and \(P_{E,y}\) the outgoing Poisson column per unit physical area.

Start with a **bounded real master-\(X\) functional** \(\lambda\), not a chosen density. Its complexification is
\(\lambda_{\mathbb C}(w)=\lambda(w)-i\lambda(iw)\). With \(O_Eg=\operatorname{Obs}E_E^+g\), define
\[
 a_E(y)=\overline{\lambda_{\mathbb C}(\operatorname{Obs}P_{E,y})},
 \qquad \eta=a_B.
\]
The ordinary annihilator equations are exactly
\[
 \operatorname{Re}(q_D\overline{a_D})=0\text{ on }\Gamma,\qquad
 \operatorname{Re}(q_B\overline\eta)=0\text{ on }\Sigma.       \tag{1}
\]
They hold at every zero. If
\(\mathcal T g=(E_D^+g)|_\Sigma\), then
\[
 O_D=O_B\mathcal T,\qquad a_D=\mathcal T^*\eta.              \tag{2}
\]
No independent inner conormal is available.

Equivalently, if a future candidate is presented by its smooth \(\eta\), its master representability must still satisfy
\[
 \left|\int_\Sigma g\overline\eta\,dS\right|
       \le C_\lambda\|O_Bg\|_X
 \quad\text{for every smooth complex }g,                  \tag{3}
\]
for a finite \(C_\lambda\). For the present construction one can take
\(C_\lambda=\|\lambda\|_{X'_{\mathbb R}}\). Bounded extension from the physical observation range gives the converse. Functionals vanishing on that range are physically invisible and do not furnish witnesses.

**2. The complete adjoint really permits a global physical-exterior calculation.**

The Riesz representation of \(\lambda_{\mathbb C}\) retains all terms
\[
 \sum_{|\alpha|\le2}\int_A\partial^\alpha w\,\overline{h_\alpha}
 +\sum_{j=0}^2\int_{\mathbb S^2}\nabla^jF_w:\overline{g_j}.
\]
The adjoint field \(H_\lambda\) consists of the incoming potentials of these volume derivative densities, including the boundary distributions of the zero extension from \(A\), **and** the entire angular field obtained from
\(g_\lambda=\sum_{j=0}^2(\nabla^j)^*g_j\).
Explicitly, near the physical walls,
\[
 H_\lambda(x)=
 \sum_{|\alpha|\le2}\int_A\partial_y^\alpha
       \frac{e^{-ik|x-y|}}{4\pi|x-y|}h_\alpha(y)\,dy
       +\langle g_\lambda(\theta),e^{ik\theta\cdot x}\rangle .
\]
The separated kernels from native 9c6765dbbdd8695f give
\[
 v_E=H_\lambda-E_E^-(H_\lambda|_{\partial E}),\qquad
 v_E|_{\partial E}=0,\qquad \partial_{\nu_E}v_E=a_E.
\]
These are mathematical adjoints, not extra physical illuminations. The two \(v_E\)'s have the same observation source and angular incident part.

Consequently the piecewise difference
\[
 z=\overline{v_D}\quad\hbox{in }\Omega,\qquad
 z=\overline{v_D-v_B}\quad\hbox{in }G_B
\]
is continuous, purely outgoing, and satisfies
\[
 (\Delta+k^2)z=-\overline\eta\,\delta_\Sigma,\quad
 z|_\Gamma=0,\quad
 [\partial_Nz]_{\rm out-in}=-\overline\eta,\quad
 z(x)=\int_\Sigma G_D^+(x,y)\overline{\eta(y)}\,dS_y.       \tag{4}
\]
The cancellation is exact also across the observation annulus. Thus this \(z\), unlike an individual \(v_E\), can be used on the **entire** \(G_D\) without an unaccounted dual source. Neither \(U_B\) nor \(v_B\) is continued through the material \(B\).

Let \(\zeta=z|_\Sigma\). The full Green/FF4 kernels yield
\[
 \lambda(\mathcal R)
 =-\operatorname{Re}F_z(-d)
 =-\operatorname{Re}\int_\Sigma\tau\overline\eta
 =-\operatorname{Re}\int_\Sigma q_B\zeta,                 \tag{5}
\]
\[
 \gamma\|F_z\|_{L^2(\mathbb S^2)}^2
       =\operatorname{Im}\int_\Sigma\eta\zeta.            \tag{6}
\]
In particular no matching-pair backscatter zero is imported here. The present pair has a nonzero residual.

**3. Local quotient continuation already has a nonconstant-phase forcing term.**

On a regular wall patch for either \(E\), write \(a_E=i b_Eq_E\), with real smooth \(b_E\), and use inward-to-fluid normal distance \(r>0\). The quotient
\(\chi_E=-iv_E/U_E\) has wall limit \(b_E\) and
\(\partial_r\chi_E|_{r=0}=0\). These two facts do not make it real in a collar.

Indeed, writing the Fermi Laplacian as
\(\partial_r^2+H(y,r)\partial_r+\Delta_{\Gamma_r}\), any zero-Dirichlet Helmholtz field with conormal \(q\) has expansion
\[
 rq-\frac{H_0}{2}r^2q+
 \frac{r^3}{6}\{(H_0^2-\partial_rH|_0-k^2)q-\Delta_\Gamma q\}
 +O(r^4).
\]
Applying this to both \(U_E\) and \(v_E\) gives, on every compact patch with \(q_E\ne0\),
\[
 \chi_E=b_E-\frac{r^2}{6}
 \left(\Delta_\Gamma b_E+
               2\frac{\nabla_\Gamma q_E}{q_E}\cdot\nabla_\Gamma b_E\right)
               +O(r^3),
\]
\[
 \operatorname{Im}\chi_E
   =-\frac{r^2}{3|q_E|^2}\,
       j_{q_E}\cdot\nabla_\Gamma b_E+O(r^3),\qquad
 j_{q_E}=\operatorname{Im}(\overline{q_E}\nabla_\Gamma q_E). \tag{7}
\]
The exact coefficient \(1/3\) agrees with the undivided collar calculation in native ccec61f8b1a236b2, proof §7. The displayed expansion is derived here from the local equations and does not use that fact's matching-pair hypotheses.

Thus boundary phase locking can leak at order \(r^2\) in the quotient. A candidate satisfying \(j_q\cdot\nabla b=0\) avoids this first coefficient, but no all-order continuation follows. Neither a nonzero leakage coefficient nor such an exceptional candidate has been established for an actual non-optical annihilator. This is a diagnostic formula, not a manufactured witness.

At every certified transverse inner zero, the undivided equation (1) still gives a smooth local \(b_D\) and \(a_D=ib_Dq_D\): in coordinates \(q_D=x+iy\), writing \(a_D=u+iv\) gives \(xu+yv=0\), hence \(u=yh\), \(v=-xh\), and \(b_D=-h\) by smooth division in one real variable. At an initial outer-torus zero, with meridional coordinate \(s\),
\[
 q_{B_0}(s)=s^m\rho(s),\quad \rho(0)\ne0,\qquad
 \eta=i\beta(s,\varphi)\rho(s),\quad \beta\text{ real smooth}. \tag{8}
\]
It need not give \(\beta(0,\varphi)=0\); the quotient \(b_B=\beta/s^m\) may have a pole. No global smooth \(b_B\) is imposed. At the actual moved first output, the torus factorization is not presumed: all actual outer zeros retain (1).

**4. The complex-weight identity and an actual obstruction to rotating its sign.**

In the shell set
\[
 \psi=\frac{iz}{\overline U}
\]
only where \(U\ne0\). It is the conjugate of \(\chi_D\), so its inner-wall limit is \(b_D\) on regular patches. The quotient satisfies
\[
 \operatorname{div}(\overline U^{\,2}\nabla\psi)=0.        \tag{9}
\]
Its undivided current is
\(\overline U^{\,2}\nabla\psi
   =i(\overline U\nabla z-z\nabla\overline U)\).
That current is smooth through zeros inside each fluid piece; multiplying it by a singular quotient to form an energy is a separate, unjustified step.

There is an actual reason no constant phase rotation makes the coefficient in (9) nonnegative throughout this seed. On a small loop around a certified transverse zero of \(q_D\), its phase has degree one. If \(m_0=\min_{\rm loop}|q_D|>0\) and
\[
 M_0=\tfrac12\sup_{\rm loop,\ 0\le r\le r_0}|\partial_r^2U|,
\]
then \(|U(y+r\nu)/r-q_D(y)|\le M_0r\). For
\(0<r<\min(r_0,m_0/(2M_0))\), with the evident convention when \(M_0=0\), the physical \(U/r\) on that loop is nonzero and still has degree one. Hence \(\overline U^{\,2}\) has degree minus two, and
\(\operatorname{Re}(e^{i\alpha}\overline U^{\,2})\) takes both signs for **every** constant \(\alpha\).

Native be009 supplies actual degree-one conormal loops, with its explicit
\(|q_D|\ge a_mr_m/(4t_h)\) and angular-phase derivative at least \(1/2\) on the certified annuli. Native ac6 retains the same inner material during its executed first outer step. Thus this sign obstruction applies to the frozen initial state and that first output; it is not an assumption about arbitrary CB pairs.

There is also a boundary obstruction: on \(\Sigma\),
\(\psi=i\zeta/\overline\tau\), when that expression exists. Equation (1) controls the **derivative jump** through \(\eta\), not the reality or constancy of this quotient trace. One cannot treat both boundaries of the shell as homogeneous real quotient boundaries.

Writing \(A_U=|U|^2\) and \(J=\operatorname{Im}(\overline U\nabla U)\), equation (9), on its legitimate open set, is
\[
 \operatorname{div}(A_U\nabla\psi)-2iJ\cdot\nabla\psi=0.
\]
On a smooth subdomain avoiding zeros it therefore gives
\[
 \int \{A_U|\nabla\psi|^2
           -2J\cdot\operatorname{Im}(\overline\psi\nabla\psi)\}
 =\operatorname{Re}\int_{\partial}A_U\overline\psi\,\partial_n\psi.
\]
The integrand is exactly
\[
 A_U\left|\nabla\psi-i\frac{J}{A_U}\psi\right|^2
             -\frac{|J|^2}{A_U}|\psi|^2.                 \tag{10}
\]
Thus replacing the complex coefficient by its modulus restores an indefinite phase-current term; it does not establish positivity.

**5. A global regularization retaining every zero.**

For **any fixed \(\epsilon>0\)**, independent of the physical \(h\), put
\[
 A_\epsilon=|U|^2+\epsilon^2,\quad \rho_\epsilon=\sqrt{A_\epsilon},
\]
\[
 V_\epsilon=k^2+
       \frac{\Delta\rho_\epsilon}{\rho_\epsilon}
 =\frac{k^2\epsilon^2}{A_\epsilon}
       +\frac{|J|^2+\epsilon^2|\nabla U|^2}{A_\epsilon^2}
 \ \ge0.                                                \tag{11}
\]
No quotient by \(U,q_D,q_B\), or \(\tau\) occurs. The equality uses only
\[
 \Delta|U|^2=2|\nabla U|^2-2k^2|U|^2,\qquad
 |U|^2|\nabla U|^2-\tfrac14|\nabla|U|^2|^2=|J|^2.
\]
In each region off \(\Sigma\), direct differentiation gives
\[
 \operatorname{div}
 \{\operatorname{Re}(\overline z\nabla z)
                   -|z|^2\nabla\log\rho_\epsilon\}
 =A_\epsilon|\nabla(z/\rho_\epsilon)|^2
                    -V_\epsilon|z|^2.                 \tag{12}
\]
This is the promised concrete PDE mechanism.

Let \(L>44/k\), \(G_{D,L}=G_D\cap\{|x|<L\}\), and
\(S=\int_\Sigma\eta\zeta\,dS\). Summing the piecewise divergence identities, using the exact jump (4), yields the **global, zero-preserving identity**
\[
 \begin{split}
 &\int_{G_{D,L}}\!A_\epsilon|\nabla(z/\rho_\epsilon)|^2
     -\int_{G_{D,L}}\!V_\epsilon|z|^2\\
 &\qquad =
 \int_{|x|=L}
 \{\operatorname{Re}(\overline z\,\partial_rz)
                -|z|^2\partial_r\log\rho_\epsilon\}\,dS
       +\operatorname{Re}S.                              \tag{13}
 \end{split}
\]
The complete inner-wall term is zero because \(z|_\Gamma=0\). The interface contribution has the plus sign shown: the distributional divergence in (12) acquires
\(-\operatorname{Re}(\eta\zeta)\delta_\Sigma\). Every integral is finite for finite \(L,\epsilon>0\). The layer field is locally \(H^1\) and smooth up to each interface side, so this calculation can equally be made by ordinary integration on the two regions.

For comparison, the exact shell boundary term in (12) is
\[
 \operatorname{Re}\int_\Sigma
       \overline\zeta(\Lambda_B^+\zeta+\overline\eta)\,dS
 -\int_\Sigma|\zeta|^2
       \frac{\operatorname{Re}(\overline\tau Q)}
                          {|\tau|^2+\epsilon^2}\,dS.      \tag{14}
\]
Here
\[
 Q=q_B+\Lambda_B^+\tau,\qquad
 \partial_Nz_{\rm in}=\Lambda_B^+\zeta+\overline\eta.
\]
These are the actual complete DtN/transfer quantities. Neither term in (14) has a sign or vanishes by (1). In particular replacing \(Q\) by \(q_B\), or replacing \(\zeta\) by a chosen density, would change the identity.

Equation (13) is valid for the admissible \(\lambda\) fixed in §1 and for all retained zero sets. It is not an existence theorem for any additional \(\lambda\).

**6. The precise sign and radiation obstruction.**

The two integrals on the left of (13) are nonnegative **separately**, but the second is subtracted. On \(U\ne0\), its zero-regularization potential is
\[
 V_0=\frac{|J|^2}{|U|^4}=|\nabla\arg U|^2.
\]
A global argument would have to control this term and (14) on the actual coupled kernel. No such bound is present in the hypotheses. At a zero of \(U\), taking \(\epsilon\downarrow0\) also requires an additional divisibility or integrability argument for \(z\); smoothness of \(z\) and the undivided wall products alone do not provide it. The regularized equality avoids any unproved assertion about flux through a deleted nodal set.

The radiation obstruction is even explicit without taking \(\epsilon\downarrow0\). The physical source normalization and FF4 imply, uniformly in direction as \(r\to\infty\),
\[
 U=e^{ikd\cdot x}+O(r^{-1}),\quad
 J=kd+O(r^{-1}),\quad
 \nabla\log\rho_\epsilon=O_\epsilon(r^{-1}),\quad
 V_\epsilon=k^2+O_\epsilon(r^{-1}),
\]
\[
 z=\frac{e^{ikr}}{4\pi r}F_z(\theta)+O(r^{-2}),\qquad
 \nabla z=ik\theta\,z+O(r^{-2}).
\]
Consequently the outer real flux in (13) is \(O_\epsilon(L^{-1})\) and tends to zero. But the positive terms themselves satisfy
\[
 \int_{G_{D,L}}A_\epsilon|\nabla(z/\rho_\epsilon)|^2
  =\frac{k^2}{16\pi^2}\|F_z\|_2^2\,L+O_\epsilon(\log L),
\]
\[
 \int_{G_{D,L}}V_\epsilon|z|^2
  =\frac{k^2}{16\pi^2}\|F_z\|_2^2\,L+O_\epsilon(\log L).   \tag{15}
\]
All remainder constants here are finite constants of the fixed actual pair, \(k,\lambda,\epsilon\); no uniformity as physical \(h\) varies is claimed. If \(F_z\ne0\), both integrals diverge linearly. Their **difference**, not either integral, tends to \(\operatorname{Re}S\).

The independent imaginary Green identity is precisely (6):
\(\operatorname{Im}S=\gamma\|F_z\|_2^2\).
Thus the regularized quotient method retains the ordinary real Helmholtz energy and the original radiation pairing. It does not turn a vanishing real boundary flux into a zero-radiation conclusion.

If \(F_z=0\), Rellich gives \(z=0\) on \(G_B\), and (5) gives actual-target compatibility. No shell inverse or nonresonance was used: the full shell Dirichlet eigenspace remains available, subject to (1)–(3), and this observation does not classify it as optical.

For a real smooth cutoff \(\chi\) supported in a regular chart where
\(\eta=ib_Bq_B\), define only the localized quantity
\(S_\chi=\int_\Sigma\chi\eta\zeta\). Then
\[
 \operatorname{Re}S_\chi=-\operatorname{Im}\int\chi b_Bq_B\zeta,\qquad
 \operatorname{Im}S_\chi=\operatorname{Re}\int\chi b_Bq_B\zeta .
\]
The corresponding contribution to the target pairing is
\(-\operatorname{Re}\int\chi q_B\zeta\); it lacks \(b_B\).
No positivity of the pointwise factor \(q_B\zeta\) is known. On an initial zero chart (8) the valid formula is instead
\(S_\chi=i\int\chi\beta\rho\zeta\), without division by \(s^m\).
The global \(S\) and target remain the complete undivided expressions (5)–(6); these local formulas are not substituted for them or assembled into a global smooth \(b_B\).

**7. Outcome and exact remaining question.**

The tested scalar quotient/energy route stops at the explicit identities (7), (10), and (13)–(15). They expose three concrete obligations: control the phase-current potential, pay the genuine outer interface term, and justify any limit through total-field zeros. They do not supply a positive bulk identity forcing a constant multiplier. This is a failure of the proposed automatic positivity/continuation inference, **not** a proof that every possible restricted coercivity estimate is false.

No non-optical radiating witness has been produced. Such a witness must simultaneously come from one bounded master-\(X\) dual (3), obey the complete transfer (2), satisfy both undivided equations (1) with every outer phase-line zero, and solve (4) with \(F_z\ne0\). To obstruct the actual residual it must additionally have
\(\operatorname{Re}F_z(-d)\ne0\). Formal compatibility of the energy identities with nonzero radiation establishes none of those existence assertions.

For the **frozen initial state**, (8) uses the actual analytic axisymmetric \(q_{B_0}\); no additional initial parameter selection is made. For the **actual first output**, all fields, \(\Sigma,q_B,\eta,\mathcal T,\Lambda_B^+\) are recomputed for the moved body. Equations (1)–(7) and (9)–(15) remain valid pointwise in that state; the inner sector obstruction remains because the executed ac6 step leaves \(D\) unchanged. The initial meridional-zero description is not transferred to the new outer wall. No uniform kernel classification, invariant renewal, control price, all-pair statement, or exact CB pair follows.

The useful increment over the previous report is the complete zero-preserving global identity and its exact radiation asymptotic, rather than another range/Fredholm reformulation. A next proof would need a new actual-source sign or phase-continuation input that survives these terms. This report supplies no such input.

**Source status and complete ledger.** The new differentiations and conclusions above are ADVICE_ONLY. Accepted native inputs are used only at the exact scopes recorded in the [complete read ledger](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub72/NONCONSTANT_PHASE_READ_LEDGER.md). Every consulted source and documentary binding has a full-file SHA-256 in the [source manifest](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub72/NONCONSTANT_PHASE_SUPPORT/SOURCE_SHA256.txt). The earlier ordinary report, R1/R2 author packets, accepted snapshots, and previous ledgers were not edited. This helper performed no fact submission, actor/worker operation, Goal action, model/account change, mathematical computation, worker-private-memory read, other-project access, or external publication. The refreshed common note's current-login instruction is preserved; no credentials were read and no account rollback was attempted.
