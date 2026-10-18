# R007 R1 — second frozen source-object review

RH_MODE = AUDIT_RH. Same nonauthor R1 session, problem `cb2d/CB2D-R001-20261016`. This is a bounded review of a mature source object, not either of the two complete-chain reviews required for a future complete M/N2 candidate.

**Scoped finding:** the source theorems in A002 §§2, 5 and 6 pass this reconstruction at **AUDIT_FINDING_ONLY** level. The endpoint system and its two different rank determinants are reconstructed below. There is one arithmetic domain qualification in displayed (1.2): its final quotient is undefined when `A=B=0`. The preceding inequality remains valid, and §4 already retains that zero block. No theorem-bearing gap was found in the reference continuation, additive splitting, plane asymptotics, or entire transition. No graph continuation or mixed-mass exclusion follows from them alone.

## 1. Identity, independence, and adversarial challenge

The sole A002 version reviewed is `input/frozen_reference_v1/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md`, 28,087 bytes, SHA256

`d72e1d8adeb4afcc3f6045e60867ac3c518784b658adddf7a1a15c122f5626cc`.

Its frozen manifest was read first, and a byte/hash comparison succeeded before any proof-body read. The entire 527-line proof was then read. The complete comparator `input/inbox/B_001/B001_ACTUAL_MIXED_SYSTEM.md` was independently hash-checked against its manifest and read in full, SHA256

`f5bc6aa25974d4282eec731f8cbf833bf959bc6b60bc5bd2ea2e27c88ccc5c79`.

The original contact report and its artifacts are immutable. Its SHA256 remains `206f53a390c3ab852a5143d8688fdf158a986e71c3a7e8d047663bce9e6de39e`. Its verdict is not a premise for A002. Native memory was initialized/read for the same problem and new records appended under `R007_R1_002`.

No new author response or C challenge was supplied/read before this report. No later A002 version was substituted. No external read, nested model/agent, Goal/service operation, Git publication, whole-target verifier, or Lean work was performed. The authorized role policy remains `gpt-6-astra / ultra`. The actual clock at entry was `2026-10-18T16:07:48Z`, before the unchanged hard end `2026-10-18T21:21:40.818543Z`.

**Nonleading challenge:** At the artificial source cut, do the two parameter endpoints really join to a smooth logarithmic potential on the chosen exterior lift, or can an endpoint/log period survive the `u→P` limit and invalidate the zero characteristic datum? If the reference extension survives, does its additive splitting still match the original physical germ when separate coordinate turns, rather than only their sum, are recorded? These are necessary steps of the new source theorem, not consequences of the earlier graph-extension theorem.

The checks below resolve these challenges within the frozen proof's assumptions. No new repair theorem is supplied or independently accepted.

## 2. Exact source hypotheses and bearing-read boundary

For one original wall, let `D` be the smooth Jordan material, `G=C\cl(D)`, and `γ:[0,P]→Γ` a counterclockwise arclength parametrization with fixed cut `a*=γ(0)=γ(P)`. Keep the actual source `q=∂νU`, the original unit plane

\[
p=e^{\lambda z+\eta w},\quad \lambda\eta=-\kappa,\quad\kappa=k^2/4,
\]

and only `U-p` outgoing. The two phase choices are `f=q`, with `p_f=p,E_f=E`, and `f=bar q`, with `p_f=p^-1,E_f=E^c=E-iJ/2`. The conjugate density is not independently chosen. Write

\[
J(t)=\sum_{j\ge0}\frac{(-\kappa t)^j}{(j!)^2},\quad
t_s=(z-\gamma(s))(w-\overline{\gamma(s)}),
\]

\[
U_f^{\sigma\rho}=p_f-\int_0^P E_f(t_s)f(s)\,ds
+\frac1{4\pi}\int_0^P J(t_s)
 [\ell_z^\sigma(s;z)+\ell_w^\rho(s;w)]f(s)\,ds.
\tag{R2.1}
\]

Here `E` is the full entire regular Hankel remainder from the original product-source body, not a leading-log approximation. The source logs are those of unchanged N2b:

\[
\ell_z(s;z)=\log(z-a_*)+\int_0^s\frac{\gamma'(v)}{\gamma(v)-z}\,dv,
\quad
\ell_w(s;w)=\log(w-\bar a_*)+\int_0^s
\frac{\overline{\gamma'(v)}}{\overline{\gamma(v)}-w}\,dv.
\]

The complete N2b, full product-source/growth, one-sided smooth-source regularity, global log/normalization interface, R003 collar, R006 same-measure entrance, and original monodromy pairing bodies were fully read in the first review and **explicitly hash-reused in this same session**. The new ledger records their exact bindings and earlier reading scopes. R005 A/MIXED_BOUNDARY_SYMBOL_001, PHASE_AND_CURRENT_PROBE_002, and INTERIOR_ALL_MODE_INTERCHANGE_006 were newly read in full. The full B001 proof was newly read, including its countertests and stated scope.

The historical phase and symbol bodies are used to identify their exact claims and limitations, not to re-certify every prerequisite of their genericity conclusions. A002's source theorems do not need those stronger genericity assertions. Likewise C's positive mixed mass, the original `S`, and the fixed original disk angular measure retain their prior scoped **AUDIT_FINDING_ONLY**. Neither C nor its nineteen dependencies is re-audited or promoted here. The endpoint application is conditional on the same actual regular fixed-sheet collar; no new arrival measure is constructed.

## 3. Interior zero, fixed-cut trace, and endpoint regularity

### Full interior identity and jump sign

The original source identity `S q=p` inside `D`, and its physical conjugate using `E^c`, give `U_f^{ii}=0` on the physical interior diagonal. In the complex linear coordinates `z=x+iy,w=x-iy`, a holomorphic function vanishing for real `x,y` on an open disk has all Taylor coefficients zero. Identity continuation therefore gives

\[
U_q^{ii}=U_{\bar q}^{ii}=0\quad\hbox{on }D\times D^*.
\]

This is an identity of the **complete** source fields; it is not a statement that their regular kernel or incident term vanishes separately. It does not identify the interior zero extension with the exterior physical field.

The conjugated source contour has negative orientation. For `w=bar γ(u)`, away from the cut, its compatible exterior-minus-interior log jump is `+2πi 1_{s>u}`. Thus, with

\[
A_f(u;z,w)=\int_u^P J(t_s)f(s)\,ds,
\]

the full fixed-cut relation is

\[
V_f(z,\overline{\gamma(u)})=U_f^{ie}(z,\overline{\gamma(u)})
=\frac i2 A_f(u;z,\overline{\gamma(u)}),\qquad z\in D.
\tag{R2.2}
\]

All `E_f`, plane, and z-log terms are present before the subtraction; their cancellation in the jump is algebraic. The identity `U_f^{ii}=0` is the additional source-specific input.

### The cut is not an extra logarithmic singular source

For a compact `K⊂D`, the z factors remain separated from the source. Near the geometric point `bar a*`, join the two small parameter pieces near `0` and `P` into one signed smooth source coordinate. On an exterior w half-chart the source log has zero total increment around the full source contour. Its two endpoint values therefore match on a chosen local lift. The singular w-log term in (R2.1) has the smooth closed-curve density `J(t_s)f(s)`. The z-log term is regular as a function of w; importantly, the formula contains a **sum of single logs, not their product**. The interior z-log's source-parameter increment consequently does not introduce a discontinuous density multiplying the singular w-log.

The usual direct smooth-contour proof applies also at this cut: local logarithmic integrals over length `δ` are `O(δ(1+|log δ|))`, uniformly for `z∈K`; a w derivative splits into a smooth-density Cauchy integral, logarithmic terms, and regular terms. Subtracting the local density value gives continuous one-sided limits; repeated source integration by parts gives each fixed finite derivative order. These estimates use smoothness only. They are uniform on compact interior z sets, and do not assert analytic boundary jets.

On the lift obtained by approaching `u=P` in (R2.2), compactness of the kernel arguments gives

\[
\sup_{z\in K}|A_f(u;z,\overline{\gamma(u)})|
\le C_K(P-u)\longrightarrow0.
\]

The preceding continuous exterior trace identifies the value at `w*=bar a*` with zero on precisely that lift. A different sheet may have nonzero trace `im B_f(z,w*)/2`; it is not the same initial datum. This resolves the cut challenge while keeping the entire period

\[
B_f(z,w)=\int_0^P J(t_s)f(s)\,ds
\]

and both physical phases.

## 4. Characteristic limit and entire-in-z reference

Fix `z_0∈D`, take `w_ε∈G*` approaching `w*` on the selected exterior lift, and put `g_ε(z)=V_f(z,w_ε)`, `h_f(w)=V_f(z_0,w)`. The exact characteristic formula is

\[
\begin{aligned}
V_f(z,w)={}&h_f(w_\epsilon)J((z-z_0)(w-w_\epsilon))\\
&+\int_{z_0}^z J((z-\zeta)(w-w_\epsilon))g_\epsilon'(\zeta)\,d\zeta\\
&+\int_{w_\epsilon}^w J((z-z_0)(w-\eta))h_f'(\eta)\,d\eta.
\end{aligned}
\tag{R2.3}
\]

For completeness, `tJ''+J'+κJ=0`, `J(0)=1`; differentiating the integrals with endpoints verifies the PDE and both characteristic data. A zero-data difference satisfies `(m+1)(n+1)a_{m+1,n+1}=-κa_{mn}`, so all coefficients vanish. This verifies the formula independently of A001's verdict.

For each fixed interior z path choose a compact neighborhood still inside `D`. The trace above gives `g_ε→0` uniformly there. Cauchy's formula on a slightly larger compact neighborhood gives `g_ε'→0` uniformly on the path. Thus the first two terms in (R2.3) vanish. This step is performed in the original interior domain, before any entire continuation is claimed.

Integrating the last term by parts gives

\[
h_f(w)-J((z-z_0)(w-w_\epsilon))h_f(w_\epsilon)
+(z-z_0)\int_{w_\epsilon}^w
J'((z-z_0)(w-\eta))h_f(\eta)\,d\eta.
\]

The endpoint term tends to zero because `h_f(w*)=0`. Hence the extension is exactly

\[
X_f(z,w)=h_f(w)+(z-z_0)\int_{\ell}
J'((z-z_0)(w-\eta))h_f(\eta)\,d\eta,
\tag{R2.4}
\]

equivalently A002 (2.1). Continuity at the starting endpoint suffices for this integration-by-parts limit. The one-sided derivative regularity also justifies the derivative-integral version; neither analytic geometry nor analytic density is assumed.

For a finite piecewise smooth lifted path, the compact path and its endpoint chart give bounded `h_f` and bounded `|w-η|`. The entire J series converges uniformly on compact z sets and may be differentiated there. This proves entire dependence on z and holomorphy in an **interior** w endpoint chart. Equality on `D` identifies overlapping continuations by the identity theorem in z. Every prescribed finite path/lift is reached by a connector from the chosen cut lift followed by that path, with its actual winding retained.

The Helmholtz PDE also extends from `D×chart` to the entire z-plane by this same identity theorem. The claim is **not** holomorphy in a full w neighborhood of the boundary starting point `w*`. That point supplies a continuous characteristic datum; all endpoint neighborhoods in the theorem are inside the logarithmic cover of `G*`.

Directly from the series,

\[
|J(t)|\le e^{2\sqrt{\kappa|t|}},\qquad
|J'(t)|\le\kappa e^{2\sqrt{\kappa|t|}}.
\]

Equation (R2.4) then gives the stated bound `C(1+|z|)^N exp(C sqrt(1+|z|))`, locally uniformly on the fixed endpoint chart. Constants depend on the full data and the finite lifted path. A positive w-coordinate turn adds `im B_f/2`; this follows first on `D` from the original log integral, then for every z by identity continuation. The period is entire and of the same separate growth type. The symmetric argument gives `Y_f`, entire in w, from `U_f^{ei}`. Nothing is uniform over unlimited winding, path length, or source-approaching endpoints.

## 5. Additive splitting, physical lift, and cut shifts

For the symmetric construction use a fixed interior `w_0` and datum `g_f(z)=U_f^{ei}(z,w_0)`. Its characteristic representation has the form

\[
Y_f(z,w)=g_f(z)+(w-w_0)\int_{a_*}^{z}
J'((z-\zeta)(w-w_0))g_f(\zeta)\,d\zeta
\]

on the specified cut-side starting lift and continued z path. Smooth one-sided source data and compact path integration give smooth z traces, locally uniformly on compact subsets of the entire w-plane. In particular the boundary trace itself is entire in w. N2b gives, initially for `w∈D*`,

\[
Y_f(\gamma(t),w)=-\frac i2A_f(t;\gamma(t),w).
\]

Both sides are entire in w, so this equality holds for **all** w. This establishes the missing trace domain before using it in the exterior.

The entire-in-z reference `X_f` agrees with `U_f^{ie}` in `D` and with its continuous boundary trace. The full z jump therefore gives, on any source subarc away from the cut,

\[
U_f^{ee}(b,w)=X_f(b,w)+Y_f(b,w),\qquad w\in G^*.
\]

For fixed w in an exterior chart, the difference is holomorphic on the genuine exterior z side and continuously zero on the entire local source arc. Extending it by zero to the interior side gives a holomorphic function by Morera: split a small triangle along the smooth arc and let the offset shrink; the boundary contributions cancel by the zero trace. The extension is zero on an interior open set and hence zero. The estimates are locally uniform in w, so equality holds on an exterior product and then on its connected product cover. This proves

\[
U_f^{ee}=X_f+Y_f.
\tag{R2.5}
\]

There is no inference from a positive-measure arrival set to a source arc here. The full trace identity is known on the source arc independently of any arrival measure. Also, the incident exponential has not disappeared: two mixed references each contain complete source contributions, and (R2.5) is proved by matching those full contributions, not by adding their bare plane terms.

The splitting is naturally on the **product of the individual coordinate covers**. A positive w turn adds `im B_f/2` to X; a positive z turn adds `im B_f/2` to Y. Their sum has the actual total-log increment. A change `(m,-m)` preserves the sum and changes the components by opposite entire fields. Thus the individual components are not asserted to descend to the total-log cover. The physical starting lift is fixed by the compatible original source logs; an actual path fixes its refinement.

A cut shift can also be checked explicitly. Move the source cut from `0` to `r`, transporting the initial source log values. The new interior z log differs by `+2πi` on the old interval `[0,r]`, and the new interior w log by `-2πi` there. Exterior source logs have zero source winding. Consequently, for this compatible transport,

\[
X_f^{\rm new}-X_f^{\rm old}=\frac i2\int_0^rJ(t_s)f(s)\,ds,
\quad
Y_f^{\rm new}-Y_f^{\rm old}=-\frac i2\int_0^rJ(t_s)f(s)\,ds.
\]

These signs describe transport of the old source-initial log values. Reimposing the **new** cut's `u→P` zero-trace normalization also requires its determined coordinate periods. In the matching local chart this subtracts `iB_f/2` from X and adds it to Y, equivalently giving the shifts `-iA_f(r)/2` and `+iA_f(r)/2`; their new cut-side traces then vanish. The two descriptions differ by recorded opposite coordinate periods and have the same physical sum. No period is silently omitted or selected to cancel a contact residual. These are entire arc/period terms, not permission to reset the reference field or plane.

## 6. Original-plane growth and constant linear independence

The compact-source estimate in the full historical product-source body includes the entire regular Hankel remainder, the complete logarithm, and the actual source density. On a fixed sector and sheet, with the other coordinate fixed in its exterior, `U_f^{ee}-p_f` has at most polynomial times square-root exponential growth. The new reference bound was obtained from (R2.4), using the already integrated complete source datum.

Subtract X from (R2.5) when z tends to infinity, and subtract Y when w tends to infinity. This gives exactly A002 (5.4)–(5.5): Y retains the original `e^{±(λz+ηw)}` leading term in the first situation, and X retains it in the second. Its coefficient is one, with no selectable amplitude or new illumination.

If `a X_q+b X_barq=0` with constant coefficients on an open domain, identity continuation makes it a relation on the connected lifted domain. Fix an exterior z. Along a fixed-sheet ray with `Re(ηw)` increasing linearly, divide by `e^{λz+ηw}`; the opposite plane and the square-root exponential errors vanish relative to it, forcing `a=0`. The opposite ray forces `b=0`. The same proof with λ and z gives the Y phase independence. This is constant linear independence of the component fields, not pointwise nonvanishing of either mixed determinant.

The historical interior cylindrical addition series is not used. Its sourcewise divergence at genuine mixed points does not apply to compact path integrals of the **entire** J kernel after the full source identity has been established. No interior mode sum is interchanged with a source integral beyond its convergence domain.

## 7. Two actual walls and the entire transition

For the hypothetical nested pair retain the different actual `q_-` and `q_+`. The physical annular identity is `U_-=S_+q_+-S_-q_-`; the distributional equation for its zero extension from the annulus is

\[
(\Delta+k^2)(U_-1_A)=q_-\delta_{\Gamma_-}-q_+\delta_{\Gamma_+}.
\]

The signs follow from the annular outward normals `-ν_-` and `ν_+`. No annular eigenspace is removed or inverted.

The angular J representation and equality of the original complete far field give `B_{-,f}=B_{+,f}` as entire functions for both phases. This equates whole-wall periods only. On the common exterior, match each splitting to the same actual physical germ and fix its individual-coordinate refinement. The two differences

\[
K^{(1)}=X_{-,f}-X_{+,f}\quad\hbox{on }\mathbb C\times G_+^*,
\qquad
K^{(2)}=Y_{+,f}-Y_{-,f}\quad\hbox{on }G_+\times\mathbb C
\]

have zero coordinate monodromy, since their corresponding B periods cancel. The exterior is a Jordan exterior, so these differences descend from the coordinate covers. The matched sums prove `K^(1)=K^(2)` on `G_+×G_+*`, before either difference is extended.

Choose a circle `|η|=R` containing the closed conjugate outer material strictly inside. For `|w|<R` define

\[
K_f(z,w)=\frac1{2\pi i}\int_{|\eta|=R}
\frac{K^{(1)}(z,\eta)}{\eta-w}\,d\eta.
\tag{R2.6}
\]

The **difference** is single valued on the circle. It is holomorphic in z and on an annular neighborhood of the contour, hence bounded uniformly on every compact z set times that contour. Finite covering by lifted path charts supplies the same uniformity for the square-root exponential estimates; individual multivalued reference components need not admit one closed global branch there.

For `z∈G_+`, the integrand equals the entire-in-η function `K^(2)(z,η)`. Cauchy's formula identifies (R2.6) with `K^(2)`. For fixed `w∈G_+*` inside the circle, the two entire-in-z functions then agree for `z∈G_+`, hence for all z. Increasing R gives compatible extensions by the same identity argument and covers `C²`. The PDE holds on the original open domain and therefore everywhere. Uniqueness is equally by identity continuation. This proves the determined entire Helmholtz transition with opposite signs in the two components.

For growth in z, use (R2.6) with w in a compact subset strictly inside the chosen circle. The Cauchy denominator is uniformly separated from zero and (2.4) bounds the contour integrand. The symmetric Cauchy construction gives growth in w. These are separate-coordinate, compact-other-coordinate estimates, not a global boundedness theorem.

They cannot force `K_f=0`. The actual entire `B_q=-H` has the same growth and solves the same PDE. To verify its nonvanishing rather than merely assert it, use the original source pairing

\[
\int_\Gamma q\overline H\,ds=-\frac1{2\pi}\|F\|_{L^2(S^1)}^2.
\]

It follows directly from the displayed angular representation and `F(θ)=-∫e^{-ikθ·a}q(a)ds`. The original far field is nonzero: otherwise the outgoing scattered field is zero by Rellich, leaving the nowhere-zero unit plane to satisfy zero wall trace. Thus the pairing is nonzero and `B_q` is a nonzero example **from the existing actual source**, not a newly constructed obstacle model. The companion follows by reflection.

Only the difference of reference fields has been extended in (R2.6). Near a finite z-mixed contact, X is analytic in z, so the z obstruction of the full field is precisely that of Y. The continued outer Y differs from the inner Y by the determined entire K, which cannot remove a nonextendible germ. No continuation of `U_-` through the inner wall or filling of `S` follows.

## 8. Moving endpoint system, determinants, and every zero case

Set

\[
F_f(t;z,w)=X_f(z,w)-\frac i2A_f(t;z,w)+\frac{in}2B_f(z,w),
\quad P_f=\partial_zF_f,\quad Q_f=\partial_wF_f,
\]

where the field derivatives hold real t fixed and include the full source logs of the actual branch. Since the fixed reference and whole-wall term do not depend on t,

\[
\partial_tF_f=\frac i2J((z-b(t))(w-\bar b(t)))f(t).
\]

At the actual moving root `(b(t),g(t))`, the kernel endpoint is exactly one, so

\[
\tau P_f+g'Q_f+\frac i2f=0,\qquad \tau=b',\quad |\tau|=1.
\tag{R2.7}
\]

These are full-field equations. The fixed-w exterior derivative has the extra endpoint `if/(2τ)`, as in B001; it is not just `P_f`.

Put `A=Q_q`, `B=Q_barq` and `C=-τP_barq-barτ overline(P_q)`. Adding the conjugate of the q equation to its companion gives

\[
B g'+\bar A\overline{g'}=C,\qquad d=|B|^2-|A|^2.
\]

This is a real two-dimensional linear system. If `d≠0`, its inverse gives

\[
g'=\frac{\bar B C-\bar A\bar C}{d}.
\]

The remaining complex equation `τP_q+A g'+iq/2=0` is indispensable. With initial common zero, the real equation and this residual make the derivative of each full zero equation vanish; without the residual only the conjugacy combination is preserved. B001's affine countercheck verifies this algebra: `Z_q=w+t,Z_barq=2w-t` has `d=3` and the unique conjugacy-combination root `w=0`, but its first residual is one. That test is not a Helmholtz or actual-source construction.

If `d=0` and `(A,B)≠(0,0)`, both moduli are equal and nonzero, the real rank is one, and consistency is precisely `bar B C-bar A bar C=0`. One real velocity is unassigned by this equation; the full residual and the actual graph/source constraints remain. If `A=B=0`, consistency is `C=0` and the two equations (R2.7) must still be imposed separately. No division by either Q or d is valid in that case.

The other determinant is

\[
P_qB-P_{\bar q}A=-\frac i{2\tau}\Delta,
\qquad \Delta=qB-\bar qA.
\]

Substitute (R2.7) to see the `g'AB` terms cancel. This determinant controls transversality of the two frozen-t holomorphic field equations, not the real rank above and not analyticity in the real parameter t.

The reverse-triangle estimate is

\[
|\Delta|\ge |q|\,\big||B|-|A|\big|.
\]

For `|A|+|B|>0` the last factor equals `|d|/(|A|+|B|)`. **Literal formula qualification:** A002 line 63, the final quotient in (1.2), is undefined at `A=B=0`; there the first inequality reads `0≥0` and `Δ=d=0`. No quotient is needed. The implications on lines 65–66 retain the preceding `q≠0` qualifier. At `q=0`, `Δ=0` regardless of d, so no implication `Δ=0⇒d=0` is certified there. This is not a gap in the source theorems; it is the exact arithmetic domain of that comparison display.

As pure algebra checks, `q=1,A=1,B=-1` has `d=0,Δ=-2`, while `q=0,A=1,B=2` has `Δ=0,d=3`. These are only evaluations of the two determinant formulas, not proposed physical sources. No degenerate or critical-source portion is discarded, and no original-μ nullity follows from these calculations. In particular a nonconstant holomorphic normal ratio can have a unit-modulus boundary level set; the historical phase theorem does not control its mismatch with the original smooth density phase.

### Reconstructing (4.5)–(4.7)

At fixed field variables integrate `∂t F_f` from `t_0` to t, and then substitute `z=b(t),w=g(t)`. This gives exactly

\[
0=R_f(b(t),g(t))+\frac i2\int_{t_0}^t
J((b(t)-b(s))(g(t)-\bar b(s)))f(s)\,ds,
\quad R_f=F_f(t_0;\cdot).
\tag{R2.8}
\]

The reference, entire plane and actual full-circle term are still in `R_f`. Choosing `t_0` has not moved the original source cut.

Conjugate the q equation and add the bar-q equation. Conjugation reverses the sign of i, giving

\[
0=R_{\bar q}(b,g)+\overline{R_q(b,g)}
+\frac i2\int_{t_0}^t[K(t,s)-\overline{K(t,s)}]\bar q(s)\,ds.
\]

At `s=t`, `K=1`, so the endpoint density cancels only in this combined equation. With `δ=t-s`, smooth Taylor expansion gives

\[
K-\bar K=-\kappa\delta
[\tau(t)(g(t)-\bar b(t))-\bar\tau(t)(\bar g(t)-b(t))]+O(\delta^2).
\]

This verifies both the sign and coefficient of (4.7). The off-diagonal remainder survives, and the full integral, not this Taylor truncation, is the equation. Vanishing of its endpoint factor gains an integration order; it does not make the dependence on the original smooth geometry and density analytic.

Finally, A002's abstract frozen-parameter test works: `K_1(v)=Σ(-κ)^jv^j/[j!(j+1)!]` satisfies `vK_1''+2K_1'+κK_1=0`. Thus `ZK_1(ZW)` and `WK_1(ZW)` solve Helmholtz, have identity Jacobian at their common zero, and move with the chosen smooth nonanalytic `a(t)`. It refutes only analytic dependence inferred from transversality with smooth parameter dependence. It does not satisfy (R2.8)'s actual source realization. Likewise B001's separately checked fat-Cantor construction concerns a holomorphic phase and an unrelated smooth trace, not the actual source system. None of these distinct diagnostic tests is combined into a physical model or a refutation of stronger regularity for (R2.8).

## 9. Verdict, first open arrow, and reproduction

The frozen source-object claims accepted at scoped **AUDIT_FINDING_ONLY** are: entire continuation of the complete mixed reference in its interior coordinate on every specified finite exterior path/lift; the complete additive splitting on the required coordinate-cover refinement; the original-plane asymptotics and constant phase independence; and the determined entire two-wall transition for the **difference** of reference fields. The source kernels, both physical phases, densities, cut/period terms, and actual physical starting germ remain fixed throughout.

No unsupported implication was found inside those source theorem proofs. The only literal formula issue identified is the zero denominator in (1.2), with the exact domains and zero cases recorded in §8. This does not accept a corrected global regularity theorem or any reviewer-authored repair proof.

**Exactly one first open arrow:** the complete original endpoint/holomorphic-graph system (4.5), with its actual two-wall source realization and all rank-degenerate cases, excludes the same-S witness carrying positive original μ mass. Neither reference analyticity nor the entire transition establishes graph continuation or a global end argument that would supply that exclusion. A continuation outside the original ambient product does not silently replace `S` or its original measure.

M, general N2, X2 and CB2D remain open. Full walls, all resonances, hidden-fluid obligations, corner coexistence and unbounded coordinate/sheet possibilities are unchanged. No forcing in `V_h` or `ph` is removed. The bounded R1 review may finish before its soft handoff; it does not end the overall R007 round.

Reproduction: verify the two frozen proof hashes and the ledger's historical hash reuses; repeat the full ii identity and signed fixed-cut jump; join the two source endpoint pieces and take the compact interior trace limit; apply Cauchy's derivative estimate before passing to the characteristic limit; integrate by parts with the actual endpoint; establish the entire other-coordinate trace before Morera gluing; track both coordinate turns and source-cut arc shifts; use the full compact-source estimate for the plane rays; cancel actual periods before applying the cross-domain Cauchy formula; and recompute the real matrix, complex determinant, and full moving-endpoint remainder. These are exact analytic arguments. Package hashes and raw integrity logs establish file bindings only, not a numerical/formal certificate.

This first report is to be SHA256-frozen before any new author response. Any later response or repaired source version requires a separate appended review and cannot replace this record.

**Terminal verdict: CHECKPOINT.**
