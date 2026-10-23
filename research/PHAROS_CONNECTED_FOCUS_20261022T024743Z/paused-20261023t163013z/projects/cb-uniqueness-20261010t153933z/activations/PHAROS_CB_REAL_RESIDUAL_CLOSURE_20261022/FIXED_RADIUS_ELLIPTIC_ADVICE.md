ADVICE_ONLY — sub69, same native home — 2026-10-23 UTC. New argument, not a native fact. [Complete direct ledger](FIXED_RADIUS_ELLIPTIC_READ_LEDGER.md).

**Yes: a fixed-reference commutator/Neumann argument removes the specific repeated elliptic fractional loss, in explicitly stronger norms.** It gives a complete outgoing inverse at one predeclared radius, with a one-derivative DtN loss in Sobolev index. It does not give a same-index DtN bound, free coordinate composition, or actual-profile affordability. The radius and perturbation threshold can depend strongly on the frozen positive h.

**Fixed domain and norms.** Freeze one actual smooth CB body D0, h>0, and its complete truncated exterior Ω0=B_Rout\closure(D0), with Rout=45/k when the activation's geometry permits. Keep the exact outgoing sphere operator T. For the pair, take the direct sum of the two complete exterior problems, never a shell inverse.

Choose finitely many fixed Gevrey-γ vector fields Z_i, γ>1, tangent to Γ0 and identically zero near the outer sphere. On smaller protected patches they are coordinate tangent fields; include interior fields if interior Gevrey regularity is required. Their entire transition/support collars are paid initially. Write L_w for iterated Lie derivatives along a word w; on scalars these are directional derivatives, on forcing densities and tensors they are their natural Lie derivatives. Define the Banach norms

\[
 \|u\|_{\mathcal X_r}=\sum_{n\ge0}\frac{r^n}{(n!)^\gamma}
             \sum_{|w|=n}\|L_wu\|_{H^4(\Omega_0)},
\]
\[
 \|(F,b,g)\|_{\mathcal Y_r}=\sum_{n\ge0}\frac{r^n}{(n!)^\gamma}
 \sum_{|w|=n}\bigl(\|L_wF\|_{H^2}
                         +\|L_wb\|_{H^{7/2}(\Gamma_0)}\bigr)
                         +\|g\|_{H^{5/2}(S_{Rout})}.
                                                        \tag{1}
\]
Boundary norms \(\mathcal B_r^s\) use the analogous sum with H^s. Bulk regularity here is H4 plus all designated tangential derivatives; no unstated all-normal Gevrey estimate is claimed. Scalar coordinate Gevrey norms on the plateaux follow directly, by trace/Sobolev embedding and selecting words representing each multiindex.

For any fixed integer m≥2, the same proof replaces (4,2,7/2,5/2) by (m+2,m,m+3/2,m+1/2). Coefficients then require W^(m+1), and displacement m+2 finite derivatives. A finite list of needed indices uses their maximum constants in (3). This does not assert a same-index nonlinear geometric self-map.

Let A0=(L0,trace,Bout), with L0=−Δ−k² and Bout=∂r−T. Its full unweighted inverse has norm K:Y0→H4. K is obtained from the actual complete weak inverse Kweak, finite trace lifts and finite H4 regularity constants, for example K≤Creg(1+Clift+Cload Kweak). It is not the complementary inverse. All three cavity modes, load/Gram coupling, mouths and hidden fluid remain in K.

**The fixed-radius estimate and proof.** For an operator A define

\[
 C_w(A)=\operatorname{ad}_{Z_{i_1}}\cdots
 \operatorname{ad}_{Z_{i_n}}A,\qquad
 \operatorname{ad}_Z A=L_Z^{Y}A-A L_Z^{X},
\]
\[
 M_R=\sum_{n\ge1}\frac{R^n}{(n!)^\gamma}
       \sum_{|w|=n}\|C_w(A_0)\|_{H^4\to Y_0},\qquad
 E_r=\sum_{n\ge0}\frac{r^n}{(n!)^\gamma}
       \sum_{|w|=n}\|C_w(A_\eta-A_0)\|_{H^4\to Y_0}.       \tag{2}
\]
These involve coefficient derivatives only, not high derivatives of solutions. Pay M_R<∞ at a larger fixed R. If

\[
 0<r<R,\qquad K(r/R)M_R\le\tfrac14,\qquad K E_r\le\tfrac14,
                                                        \tag{3}
\]
then

\[
 \boxed{\|A_0^{-1}\|_{\mathcal Y_r\to\mathcal X_r}\le4K/3,
 \qquad\|A_\eta^{-1}\|_{\mathcal Y_r\to\mathcal X_r}\le2K.} \tag{4}
\]

To prove this, commute each word through A0 and apply its unweighted inverse. Terms with j commutators have weighted coefficient
\(\binom nj(j!)^\gamma((n-j)!)^\gamma/(n!)^\gamma
=\binom nj^{1-\gamma}\le1\).
Summing words and orders gives
\(U\le K(V+M_rU)\), with \(M_r\le(r/R)M_R\).
Finite partial sums justify absorption; tangential difference quotients establish the differentiated equations before taking their monotone limit. Thus no prior Gevrey regularity of the solution is assumed. The same convolution proves
\(\|(A_\eta-A_0)u\|_{\mathcal Y_r}\le E_r\|u\|_{\mathcal X_r}\).
The Neumann-series ratio is at most (4K/3)E_r≤1/3, proving (4). Both trace commutators vanish: the fields are tangent at Γ0 and zero in the outer collar. No localized shrinking-domain recurrence occurs.

Moreover,
\[
 \|A_\eta^{-1}-A_\zeta^{-1}\|_{\mathcal Y_r\to\mathcal X_r}
 \le4K^2\|A_\eta-A_\zeta\|_{\mathcal X_r\to\mathcal Y_r}. \tag{5}
\]
This is a quantitative fixed-radius stability statement, not merely qualitative regularity.

**Coefficient payment, algebra and pullback.** Put Φη=Id+η, a full ambient map supported inside the outer sphere, Fη=DΦη, Jη=det Fη>0. Impose global ||Dη||∞<1/2 and the fixed C² reach/channel/gap guard, besides (3). The exact pulled differential expression is

\[
 L_\eta u=-\operatorname{div}(A_\eta^{\rm mat}\nabla u)-k^2J_\eta u,
 \qquad A_\eta^{\rm mat}=J_\eta F_\eta^{-1}F_\eta^{-T}.  \tag{6}
\]
The symbol Aη in (2) denotes the complete boundary problem; (6) specifies its interior coefficients. There is no composition with an unknown physical inverse map in (6).

For a tensor c set
\( |c|_{R,3}=\sum_n R^n/(n!)^\gamma\sum_{|w|=n}
\|L_wc\|_{W^{3,\infty}}\), summing every component. A fixed norm rescaling makes tensor products/contractions submultiplicative. Lie derivatives obey Leibniz, so the preceding factorial inequality proves the algebra property without changing radius.

A convenient exact coefficient bookkeeping uses forms:
\(L_\eta u=-d(\mathsf H_\eta du)-k^2\mathsf V_\eta u\),
where H is the metric flux map and V the volume density. Since Lie derivatives commute with d,
\[
 C_w(L_\eta)u=-d((L_w\mathsf H_\eta)du)
                         -k^2(L_w\mathsf V_\eta)u.       \tag{7}
\]
Consequently their H4→H2 norms are bounded by a fixed product constant times the W3∞ coefficient norms. This pays (2) directly; no normal-derivative induction is hidden there.

The geometric input requires \(|d\eta|_{R,3}\), hence **four finite derivatives of η**, together with all weighted tangential derivatives. Smallness merely of its scalar zero-index Gevrey norm is insufficient. With gη=Φη*geucl, pay the fixed background tensor norms and require
\( |g_0^{-1}(g_\eta-g_0)|_{R,3}\le1/28\).
The matrix inverse is its geometric series. The determinant difference has norm ≤7/28; the square-root series then converges absolutely. These explicit series and (7) give
\(E_r\le C_{\rm geom}|d\eta|_{R,3}\), with Cgeom determined by those fixed tensor/product norms. This is a coefficient test, not an assumed Gevrey inverse theorem. Geometry can instead be tested directly by E_r at r.

**Complete conormal and Poisson estimates.** For u=(Eηb)∘Φη, physical normal and area give exactly

\[
 (\Lambda_\eta b)^\#=
 \frac{\nu_0\cdot A_\eta^{\rm mat}\nu_0\,\partial_{\nu_0}u
       +\nu_0\cdot A_\eta^{\rm mat}\nabla_{\Gamma_0}b^\#}
       {J_{\partial,\eta}},\qquad
 J_{\partial,\eta}=J_\eta|F_\eta^{-T}\nu_0|.             \tag{8}
\]
Thus the tangential term for nonzero Dirichlet data is retained. Coefficient algebra, trace and (4) give

\[
 \|E_\eta b\|_{\mathcal X_r}\le2K\|b^\#\|_{\mathcal B_r^{7/2}},
 \quad\|\Lambda_\eta b\|_{\mathcal B_r^{5/2}}
       \le2K C_\nu\|b^\#\|_{\mathcal B_r^{7/2}}.          \tag{9}
\]
Here Cν is the coefficient/trace bound from (8), including fixed normal tensors. For the actual original plane, use b=0 and the unchanged outer datum gp=∂rp−Tp; then \(\|q_\eta^\#\|_{\mathcal B_r^{5/2}}
\le2KC_\nu\|g_p\|_{H^{5/2}}\).

For separated observers use the **entire** Green correction
\(G_\eta(o,y)=\Phi_k(y-o)-E_\eta[\Phi_k(\cdot-o)|_{\Gamma_\eta}](y)\)
and its material conormal. Select R initially also below the free-kernel pullback majorant radius on the separated sets. Then its complete trace has bounded (1) norm, uniformly in the small geometry ball. Equations (4),(8) give the Poisson source norm at the same r. Observer derivatives use separate separation margins. The complete FF4 kernel follows by applying the same bound to the mathematical test-plane load, as in R18 P.6. This adds no physical incidence. It controls master X/Yplus observations without discarding angular data or radiative remainders.

All bounds in (4),(9) use pulled norms. Physical Sobolev bounds multiply by the solution pushforward and data pullback norms; 2K alone is not a physical cap. Transporting the fixed vector fields by Φη intertwines their derivatives exactly.

**Where width is still spent.** General composition in fixed coordinate norms is not bounded at identical radius: even x↦(1+ε)x increases the exponential Gevrey weight of cos(Nx) without a uniform bound as N grows. For a paid larger-width function, the real Faà-di-Bruno majorant gives composition when r+V(r)<R; the inverse majorant y=r+V(y) closes when V'(y)<1 and y<R. These are explicit buffer tests, not assertions of analytic walls. Matrix inverses in (6) do not require this coordinate operation. Regraphing and inversion of the actual q chart do; their buffers remain separate.

**Occupancy and scope.** Native be009316fe50f7a8 supplies actual finite-positive-h, three-mode CB bodies with protected spherical charts Ψ± and positive mouth/tuning/collar separation. Fix one such member. Choose d below one eighth of its actual protected-chart separation and c_m h²/k tubular radius from S4. Local frames fit inside these buffers. Gevrey cutoffs built from \(e^{-t^{-1/(\gamma-1)}}\) have derivatives ≤Cγ(Cγ/d)^n(n!)γ, by sector Cauchy estimates. Expanding repeated Lie derivatives, the factorial product inequality bounds their W3 coefficient jets by C0 C1^n(n!)γ. With a fields, R<1/(2aC1) makes the word sum geometric; finite derivative offsets are absorbed in C1. These constants concern geometry only. Remote arbitrary smooth wall enters the unweighted inverse and finite norms, not fictitious global Gevrey regularity.

This establishes **local Gevrey occupancy with a full global solver**. Covering every wall by such frames requires a separately qualified whole-wall Gevrey reference/cutoff package: **UNPAID for frozen ac6**. Identification and evaluation of these constants for its actual renewed profile are also unpaid. No old smooth junction is relabeled Gevrey, and no one-mode reference replaces its three-mode inverse.

The new bound spends R→r once, before the perturbation family, then preserves r throughout (4)–(9). If a previously declared r fails (3), it is not certified. Small h may force r and the allowable metric perturbation extremely small. Actual carrier/profile norms, the c/b window, ε=θB(e), complete mixed errors, q-inverse/regraph buffers and spent geometry are not supplied by this operator result.

C095 is reused only at its reviewed controlled-class scope: its corrected same-width mapping loses one derivative, Aτ^(r+1/4)→Aτ^(r−3/4). Its special two-wall inverse, additive analytic-width scheme and quadratic residual law are not imported. This report removes a particular elliptic certificate loss; it proves no physical reentry, trajectory or endpoint.
