# R007 B002 — Holomorphic history evolution at an actual mixed contact

RH_MODE = RETHLAS_ONLY. AUTHOR_RESEARCH. Problem: `cb2d/CB2D-R001-20261016`.

This is new author work. It preserves B001 and all historical originals. The frozen A002 input remains AUTHOR_RESEARCH pending adjudication of its separate reconstruction. The local theorem below is conditional on its complete analytic-reference assertion, whose bearing argument is independently reconstructed here. No theorem in this note has received an independent audit. No whole-target verifier was called.

## 1. Actual object and result boundary

Keep the hypothetical original nested equal-data pair, the original fixed `k>0` and incident direction `d`, the coefficient-one plane `p`, both complete walls and their different actual densities `q_-`, `q_+`. Keep both phases, the regular `E` terms, all `J Log` terms, the actual endpoint paths and integers, every resonant kernel and hidden fluid. Below `q=q_-`; `bar q` is its actual complex conjugate on the physical source wall. The second phase is not pointwise conjugation at a mixed point.

Fix one good regular actual mixed collar of the same normalized `S`, with its prescribed logarithmic lift and locally constant integer `n`. Write

\[
b(t)=\gamma(t),\quad |\gamma'(t)|=1,\quad \tau=b',\quad
g(t)=\phi(b(t)),\qquad c=g(t_*)\in G_-^*.
\]

Here `phi` is holomorphic on the genuine exterior side and smooth to the source arc. Both complete phases vanish on the entire actual one-sided collar. This arc of definition comes from the collar theorem; **the measurable angular arrival set is not asserted to contain an arc**.

Put

\[
A=Q_q,\quad B=Q_{\bar q},\quad
\Delta=qB-\bar qA,\qquad \mathfrak d=|B|^2-|A|^2.
\tag{1.1}
\]

The real rank quantity `mathfrak d` is the quantity called `d` in B001; it is unrelated to the fixed incident direction.

**New local author theorem.** If the full reference at one fixed endpoint is analytic in its two field variables as asserted by frozen A002, and `Delta(t_*) != 0`, then the actual source arc and actual graph `phi` extend analytically through `b(t_*)`. This includes `mathfrak d=0, Delta!=0`. When `q!=0, mathfrak d!=0`, it applies automatically. No lower-order or history term is discarded.

The proof is not an invocation of analytic regularity from a principal symbol or a real smooth ODE. It constructs a **holomorphic** ODE for the full analytic source histories and reflected coordinates on the existing exterior side. Its boundary trace is forced to equal the actual conjugate history. A Schwarz function and graph reflection then follow. The fixed bidisk bounds and boundary-initial construction are proved below.

This gives local continuation, not exclusion of the original positive-angular-mass witness. In particular continuation outside `G_- x G_-^*` does not remove boundary mass of the originally defined `S`.

## 2. What was already paid, and what is new

The complete unchanged R005 `MIXED_BOUNDARY_SYMBOL_001` gives the frozen exterior Hardy block

\[
\begin{pmatrix}-q&A\\-\bar q&B\end{pmatrix},\qquad \det=-\Delta.
\]

Its lower-order statement is explicitly a localized high-frequency statement, not an analytic calculus. The full R005 `PHASE_AND_CURRENT_PROBE_002` proves finite-order fixed-phase source zeros and nonconstancy/angular noncriticality of `B/A` on the actual `S`; it does not control `B/A-bar q/q`. Its local tests are not original-source counterexamples. They are not repeated here.

The unchanged R006 `RATIO_TRANSFER_AND_FORCED_JET_001` keeps

\[
(\partial_z\partial_w+\kappa)(U^\#-hU)=-h'U_w,
\qquad \kappa=k^2/4,
\tag{2.1}
\]

and its nonzero mixed and physical quadratic jets. Those facts prohibit a homogeneous-Cauchy-uniqueness shortcut. Nothing below changes (2.1), drops the entire `H#` term in that formula, or turns an ambient forcing into zero because its pullback vanishes. Likewise the previously retained physical formula `L(ph)=4 eta p h'` is unchanged.

B001 independently differentiated the original fixed endpoint formulas and obtained the real-rank reduction plus a remaining complex residual. A real solution of the conjugacy sum alone does not solve both original equations. Here both equations, both histories and the actual conjugacy are evolved together. The new analytic reference, followed by bounded holomorphic history evolution and reflection, is the added ingredient.

## 3. Independent reconstruction of the bearing analytic reference

This section records what is used from frozen
`input/frozen_reference_v1/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md`,
SHA256 `d72e1d8adeb4afcc3f6045e60867ac3c518784b658adddf7a1a15c122f5626cc`.
It is a reconstruction within the author session, not an independent adjudication.

The unchanged fixed-cut N2b body has

\[
J(v)=\sum_{j\ge0}\frac{(-\kappa v)^j}{(j!)^2},\qquad
vJ''+J'+\kappa J=0,\qquad J(0)=1.
\tag{3.1}
\]

For either original phase density `f=q,bar q`, the complete interior branch is zero on `D_- x D_-^*`. This is the actual interior identity `S_- q_-=p` and its actual reflected companion, not a free choice of density. On the matching fixed-cut side its characteristic jump gives

\[
U_f^{ie}(z,\overline{\gamma(u)})
=\frac i2\int_u^P J((z-\gamma(s))
(\overline{\gamma(u)}-\overline{\gamma(s)}))f(s)\,ds.
\tag{3.2}
\]

Consequently `V_f(z,w)=U_f^{ie}(z,w)` has zero trace at `w_*=bar gamma(P)` locally uniformly for `z` in the interior. The opposite cut side differs by the actual full-wall period; it is not silently identified with this side.

For `z_0 in D_-`, let `h(w)=V_f(z_0,w)`. The Goursat formula for `u_zw+kappa u=0`, obtained by differentiating (3.1), has its horizontal datum `g_epsilon(z)=V_f(z,w_epsilon)` and vertical datum `h`. As `w_epsilon` tends to the indicated `w_*`, `g_epsilon` and its derivative tend to zero on compact interior `z` sets (the derivative by Cauchy's formula). The limiting formula is

\[
\widehat V_f(z,w)
=\int_{w_*}^{w}J((z-z_0)(w-\eta))h'(\eta)\,d\eta
=h(w)+(z-z_0)\int_{w_*}^{w}J'((z-z_0)(w-\eta))h(\eta)\,d\eta.
\tag{3.3}
\]

The path is a fixed finite actual path followed by a small endpoint segment; `h(w_*)=0`. Integration by parts makes the limiting formula legitimate using the continuous endpoint trace. Uniform convergence of the entire `J` series on compact `z` sets and that finite path makes (3.3) entire in `z`, locally holomorphic in exterior `w`. Goursat uniqueness follows directly from the Taylor recurrence `(a+1)(b+1)c_(a+1,b+1)=-kappa c_(a,b)`, and identifies (3.3) with the original `V_f` on the interior product. Actual `w` turns add their prescribed `i m B_f/2` entire periods. There is no assertion uniform over arbitrarily long paths or all sheets.

Define, with the entire continuation of this complete reference,

\[
\begin{split}
F_f(t;z,w)&=\widehat V_f(z,w)-\frac i2 A_f(t;z,w)
                         +\frac {in}2 B_f(z,w),\\
A_f(t;z,w)&=\int_t^P J((z-b(s))(w-\bar b(s)))f(s)\,ds,\\
B_f(z,w)&=\int_0^P J((z-b(s))(w-\bar b(s)))f(s)\,ds.
\end{split}
\tag{3.4}
\]

All original regular/reference terms and full-wall terms remain in this definition. For fixed `t`, it is holomorphic on a full bidisk around the mixed point. Direct fixed-field differentiation, before substituting the graph, gives

\[
\partial_tF_f(t;z,w)=\frac i2J((z-b(t))(w-\bar b(t)))f(t).
\tag{3.5}
\]

At the boundary the exact source equation is

\[
F_f(t;b(t),g(t))=0.
\tag{3.6}
\]

Thus the entire moving arc is retained equivalently as

\[
0=R_f(b(t),g(t))+
\frac i2\int_{t_*}^t
J((b(t)-b(s))(g(t)-\bar b(s)))f(s)\,ds,
\quad R_f=F_f(t_*;\cdot).
\tag{3.7}
\]

This is the part of A002 used for the new theorem. Both the reference analyticity and its **exact evolution** are essential. A collection of analytic roots with arbitrary smooth parameter dependence would not suffice.

## 4. Principal determinant and the surviving integral

Let `P_f=partial_z F_f`, `Q_f=partial_w F_f`, evaluated at `(t;b(t),g(t))`. In particular `Q_f` is the actual full `ee` phase's `w` derivative. The original fixed-cut endpoint contributes to its `z` derivative:

\[
(U_f^{ee})_z=P_f+\frac{i f}{2\tau},
\qquad (U_f^{ee})_w=Q_f.
\tag{4.1}
\]

Differentiate (3.6), using (3.5), to obtain

\[
\tau P_f+g'Q_f+\frac i2 f=0.
\tag{4.2}
\]

Writing `F=(F_q,F_barq)^T`, its derivative with respect to its two **field** variables at the boundary root has determinant

\[
\det D F=P_q B-P_{\bar q}A=-\frac{i\Delta}{2\tau}.
\tag{4.3}
\]

There is no subtraction of the actual `n` terms or reference derivatives in (4.2)-(4.3). The elementary bound

\[
|\Delta|\ge |q|\,\big||B|-|A|\big|
=\frac{|q|\,|\mathfrak d|}{|A|+|B|}
\tag{4.4}
\]

applies when the denominator is nonzero. It pays transversality for `q!=0, mathfrak d!=0` and nothing about which arrivals satisfy that condition.

For comparison, adding the conjugate of the first equation (3.7) to the second leaves

\[
R_{\bar q}(b,g)+\overline{R_q(b,g)}
+\frac i2\int_{t_*}^t(K(t,s)-\overline{K(t,s)})\bar q(s)\,ds=0.
\tag{4.5}
\]

The integral is not zero. Since `J'(0)=-kappa`, its kernel has diagonal expansion

\[
K(t,s)-\overline K(t,s)
=-\kappa(t-s)\{\tau(t)(g(t)-\bar b(t))
-\bar\tau(t)(\bar g(t)-b(t))\}+O((t-s)^2).
\tag{4.6}
\]

Vanishing on the diagonal gives one integration gain but not a uniform factorial estimate for an unknown smooth wall. Rather than treating (4.5) as an analytic algebraic boundary manifold, the following proof keeps the whole history as an analytic function-valued unknown. It thereby avoids an unjustified analytic pseudodifferential or quasianalyticity assertion.

## 5. Full-history reflection theorem

### Statement and hypotheses

On a `C^2` source arc `b(t)` with nonzero tangent, suppose:

1. `X(z)=(z,phi(z))` is holomorphic on one side and `C^1` to the arc, with the higher smoothness already supplied by the actual collar.
2. Two actual function-valued histories `F_t=(F_q,F_barq)` are holomorphic on one fixed full bidisk `B_x`, continuous in its sup norm and differentiable in the arc parameter, and satisfy (3.5)-(3.6) with actual conjugate densities.
3. `det DF_(t_*)(X(b(t_*))) != 0`.

Then `b` is a locally real analytic arc and `phi` extends holomorphically through `b(t_*)`. In the actual application these hypotheses are (3.4)-(4.3), conditional on the independently reconstructed A002 reference. They require no spectral inverse or global property of the projection.

### 5.1. Complexify the reflected state, not the physical density

Let `Pi=[[0,1],[1,0]]`. For field variables `eta` in the reflected bidisk `B_y=overline B_x`, define the analytic function

\[
C_t(\eta)=\overline{F_t(\bar\eta)},\qquad
Y(t)=(\bar b(t),\bar g(t)).
\tag{5.1}
\]

This is an auxiliary reflection of a frozen analytic reference, not a claim that `U#(b,g)=bar U(b,g)`. On the real source parameter

\[
\partial_tC_t(\eta)=-\frac i2
J((\eta_1-\bar b)(\eta_2-b))\Pi\binom q{\bar q},
\qquad C_t(Y(t))=0.
\tag{5.2}
\]

The real coefficients of `J` and the **actual** density conjugacy give the swap matrix and the negative sign. Both are needed.

Use the physical coordinate `z=b(t)` for differentiation along this nonzero tangent; no analytic parametrization of the wall is presumed. Put

\[
v(z)=X'(z)=\binom1{\phi'(z)},\qquad
a(t)=\binom{q(t)/\tau(t)}{\bar q(t)/\tau(t)}.
\]

Dividing (4.2) by `tau` gives the exact identity

\[
a=2i\,DF_t(X)v.
\tag{5.3}
\]

In particular the second component of `a` is **not** the conjugate of the first; both were divided by the same `tau`. Keeping this distinction is what produces the following signs correctly.

For unknown states `F,C,Y`, and the already known exterior holomorphic `X(z)`, set `L=DF(X(z))v(z)`. Define

\[
\boxed{\begin{split}
\frac{dF(\xi)}{dz}
&=-J((\xi_1-z)(\xi_2-Y_1))L,\\
\frac{dC(\eta)}{dz}
&=+J((\eta_1-Y_1)(\eta_2-z))\Pi L,\\
\frac{dY}{dz}
&=-[DC(Y)]^{-1}\Pi L.
\end{split}}
\tag{5.4}
\]

At `z=b(t_*)` prescribe the full original `F_(t_*), C_(t_*), Y(t_*)`. Dividing the actual state derivatives by `tau` verifies the first two equations from (3.5), (5.2), (5.3). Differentiating `C_t(Y(t))=0` verifies the third. Its inverse exists initially because

\[
DC_{t_*}(Y(t_*))=\overline{DF_{t_*}(X(b(t_*)))}.
\tag{5.5}
\]

The zeros are also preserved directly by (5.4): at `xi=X(z)` and `eta=Y(z)` the respective kernels equal `J(0)=1`, and the chain-rule contributions cancel. We have not retained just the conjugacy sum and discarded B001's complex residual.

The complete Helmholtz equations in the field variables are preserved as well: each right side in the first two lines is a scalar entire `J` kernel solving that same field-variable equation, times a vector independent of the field variables. The initial histories are the original full Helmholtz references. This does not invert or eliminate any resonant kernel.

### 5.2. Fixed function spaces and actual bounds

Choose full bidisks with closures contained in the analytic reference domain and slightly larger than the initial roots. Use

\[
\mathcal E=H^\infty(B_x;\mathbb C^2)
\times H^\infty(B_y;\mathbb C^2)\times\mathbb C^2
\tag{5.6}
\]

with the product sup norm. Shrink the source arc and state neighborhood so `X(z)` and `Y` remain in smaller closed bidisks at distance at least `delta>0` from their respective boundaries. Cauchy's formula gives

\[
|DF(X)v|\le C\delta^{-1}\|F\|_\infty|v|,
\qquad |D^2C(Y)|\le C\delta^{-2}\|C\|_\infty.
\tag{5.7}
\]

Thus field-derivative **evaluation** is bounded; no differentiation operator on the whole `H^infinity` space is being asserted bounded. The kernels in (5.4) and all their state derivatives are bounded on these fixed bounded bidisks, since the full series `J` is entire. The determinant in (5.5) stays bounded away from zero on a sufficiently small state neighborhood. Matrix inversion there is analytic and locally Lipschitz. Therefore the right side of (5.4) is a bounded, locally Lipschitz analytic map of the Banach state. It is holomorphic in the existing exterior `z`, and continuous to its source boundary, because `X` and `v` have those properties.

These bounds pay precisely the lower-order/nonlocal issue: the entire full-wall reference is in the initial state; the entire moving `J` kernel remains in the evolution; and its evolution takes values in the same fixed function space. No truncation of moments, deletion of `K-bar K`, or unproved factorial estimate in the smooth arclength variable is used.

### 5.3. A holomorphic solution with initial point on the source boundary

Here is the needed boundary-initial argument. In local real coordinates make the source arc `y=h(x)`, with `h(0)=h'(0)=0`. A small one-sided cap bounded by this graph, two short vertical sides and a horizontal line is simply connected. Its diameter is `O(r)`, and any point can be joined to the initial boundary point by paths in its closure of length at most `C r`; the same graph construction gives a uniform local quasiconvex bound. The reflected orientation is treated identically.

For a bounded holomorphic Banach-valued function `G`, continuous to this cap, its primitive with zero value at the initial boundary point is well defined: take interior primitives and their limit to the point. Path independence follows on the simply connected interior, and the path-length bound gives

\[
\|\mathcal P G\|_\infty\le Cr\|G\|_\infty.
\tag{5.8}
\]

Continuity and the same local bound give continuous boundary traces. On the smooth source edge, the trace derivative is `G(b(t))tau(t)`, by the fundamental theorem of line integration (equivalently take parallel interior curves and pass to their limit).

Let `M,L_0` be a bound and Lipschitz constant for the right side of (5.4) on a state ball of radius `rho`. On the Banach space of continuous-to-the-cap holomorphic state functions, the map

\[
\mathcal T Z=Z_*+\mathcal P\,\mathcal G(z,Z(z))
\tag{5.9}
\]

preserves that ball and is a contraction if `CrM<rho` and `CrL_0<1`. Uniform Picard convergence gives a holomorphic interior state with continuous trace; (5.4) then gives its continuous first derivative. This proves existence and uniqueness without assuming an analytic boundary or evaluating `X` across it.

Along the actual source edge the resulting trace solves
`dZ/dt=tau(t) G(b(t),Z)`. The actual histories (3.4), their conjugates and `(bar b,bar g)` solve the same real-parameter Banach ODE with the same initial values, by the exact calculation in §5.1. Lipschitz uniqueness, applied in each direction on a smaller arc, gives

\[
Y_1(b(t))=\bar b(t),\qquad
Y_2(b(t))=\overline{\phi(b(t))}.
\tag{5.10}
\]

The decisive outcome is the existence of these reflected coordinates as **holomorphic exterior functions**. Smooth real ODE solvability alone would not give this.

### 5.4. Schwarz function and graph extension

Set `sigma_0(z)=Y_1(z)`. This Schwarz-function notation is separate from the original normalized surface `S`. From (5.10)

\[
\sigma_0(b(t))=\bar b(t),\qquad \sigma_0'(b(t))=\bar\tau/\tau\ne0.
\tag{5.11}
\]

It is locally injective up to the source edge: shrink until `sigma_0'` is uniformly close to its nonzero value at the base point, and integrate along the cap's quasiconvex paths. The error in the affine approximation is at most `C sup|sigma_0'-sigma_0'(b_*)| |z-zeta|`, which is smaller than the affine term. The real map `z -> bar sigma_0(z)` fixes the source edge, fixes its tangent and reverses its normal. Hence it maps the exterior side onto an interior-side neighborhood after shrinking.

The holomorphic inverse of `sigma_0` on its image therefore defines, on the interior side,

\[
\sigma_i(z)=\overline{\sigma_0^{-1}(\bar z)}.
\tag{5.12}
\]

Both traces equal `bar z` on the source edge. The piecewise function glues holomorphically across a `C^1` arc: subdivide a triangle along the arc, apply Cauchy's theorem on the two sides, and let the cutting curves approach the arc; their continuous traces cancel. This is the elementary Morera gluing argument. Denote the full holomorphic extension by `sigma`.

For completeness the wall is actually analytic, not just a smooth set with a formal Schwarz function. With `tau_*` the unit tangent, the full holomorphic coordinate

\[
H(z)=\frac12\left\{\frac{z-b_*}{\tau_*}
+\frac{\sigma(z)-\bar b_*}{\bar\tau_*}\right\}
\tag{5.13}
\]

is real on the wall and has derivative `1/tau_*` at the base point. Its local inverse takes the real axis to precisely this wall arc.

On the interior side let `r(z)=bar sigma(z)`, whose values lie on the exterior side. Then

\[
\phi_i(z)=\overline{Y_2(r(z))}
\tag{5.14}
\]

is holomorphic there and has the same continuous boundary trace as `phi`, by (5.10). The same Morera argument gives its full holomorphic extension. This proves the stated local theorem.

### 5.5. Actual density regularity and factorial bounds

After this reflection, `X` and `v` extend holomorphically to a full disk. The same bounded analytic ODE (5.4), now with full-disk coefficients, has a full-disk Picard solution from the same initial state. Its exterior restriction equals the solution already constructed by the uniqueness in §5.3. Thus the **full histories**, as well as `Y`, extend holomorphically in the endpoint coordinate. Formula (5.3) gives holomorphic extensions of `q/tau` and `bar q/tau` along the complexified wall.

By (5.11), `sigma'(b)=1/tau(b)^2`. Choose the local analytic square root `T(z)=(sigma'(z))^(-1/2)` agreeing with `tau_*`. On the source arc it agrees with the actual `tau` by continuity. Consequently

\[
q_{\mathrm{an}}(z)=2iT(z)[DF(X(z))v(z)]_1,
\qquad \bar q_{\mathrm{an}}(z)=2iT(z)[DF(X(z))v(z)]_2
\tag{5.15}
\]

are extensions of the two original density traces. The notation in the second expression means the holomorphic extension of the conjugate **boundary** density; no conjugation at a complex mixed point is asserted. Analytic arclength follows from the analytic wall and its nonzero tangent. On smaller disks Cauchy's formula now gives actual point-dependent bounds `C m! r^(-m)` for all these extended functions (and, after analytic arclength reparametrization, for the source traces). These are consequences of the constructed continuation, not assumptions about the old smooth source. The constants can deteriorate as `Delta` tends to zero.

### Dependencies, scope and reproduction

The proof uses the exact source reference/evolution (3.4)-(3.6), the actual exterior holomorphic graph, actual conjugacy, and `Delta!=0`. The analytic-ODE and reflection steps are proved here rather than imported as a black-box theorem. Reproduce the swap/sign calculation (5.2)-(5.4), the bounded evaluation estimates (5.7), the contraction conditions (5.8)-(5.9), and the inverse gluing (5.12)-(5.14). All are exact; no numerical claim is made.

The constants and neighborhoods depend on the actual point, bidisks, original history and inverse determinant. They need not be uniform across sheets or as `Delta -> 0`. No global finite degree, proper projection, compact filling, source-free crossing, or original-measure assertion is hidden in this local result.

## 6. Full phase and physical continuation on the actual sheet

The optional A001 author body was read in full, together with the complete scoped R1 report. The frozen author hash is `7f5a70a42934ebe39cff599975e24a024f950e4e1196cf2b807d1f86709736c5`; the R1 report hash is `206f53a390c3ab852a5143d8688fdf158a986e71c3a7e8d047663bce9e6de39e`. R1 finds no unsupported implication **within the conditional contact equivalence**; it does not supply an extendibility premise or any null-mass conclusion. Our new §5 is author work, not an extension of that audit.

For precision, the bearing direction of A001 can be reconstructed as follows. For either full phase `u`, choose an exterior `z_1` and a vertical datum `h(w)=u(z_1,w)` near `c`. Set `g(z)=u(z,c)`. Its Goursat formula, after integration by parts, is

\[
u(z,w)=g(z)+\int_{z_1}^z(w-c)J'((z-\zeta)(w-c))g(\zeta)\,d\zeta
+\int_c^w J((z-z_1)(w-\eta))h'(\eta)\,d\eta.
\tag{6.1}
\]

Once §5 has extended `phi`, substitution `w=phi(z)` gives a second-kind Volterra equation with an analytic kernel on a full disk. If the kernel is bounded by `M`, its iterates on straight segments are bounded by `M^j|z-z_1|^j/j!`. Thus its analytic solution exists on that disk and agrees with the old exterior `g` by local Volterra uniqueness and then the identity theorem. Formula (6.1) supplies a full bidisk extension for **each** phase on the specified arriving germ.

To reach the physical corner, retain a smaller `z` disk while transporting along one fixed finite exterior `w` path; entire `J` keeps this transverse disk fixed. Reflect the second full phase with exchanged coordinates and its actual reflected logarithm, producing the other characteristic arm. Transport its retained `w` disk along a fixed finite exterior `z` path. Choose an exterior physical intersection `(z_1,bar z_1)` in the two retained disks. The transported logarithms differ from the physical logarithm by their actual integers `m_h,m_v`. Their fields equal `U_phys-i m_h H/2` and `U_phys-i m_v H/2`. Adding the prescribed entire corrections supplies matching physical characteristic data. Goursat uniqueness fills their product and identifies the result with the original physical field on the exterior overlap. No integer is selected to manufacture a zero, and no claim uniform in all paths is made.

Therefore, with the same explicit regular-collar hypotheses, the new local theorem also supplies local analytic continuation of the original physical field. The inner wall's analyticity was already proved directly in §5.4; it was not assumed from outer-wall analyticity. The original exterior continuation through the wall is **not** the zero interior source branch. Its complete source formula retains the continued moving endpoint and its full-wall period, as in A001 §6 and original N2b.

## 7. Degenerate sectors and the original angular measure

### 7.1. Exact sector coverage

The following table is pointwise on the actual regular source mixed collar. None of its rows is silently deleted.

| Sector | What is now obtained | What remains |
|---|---|---|
| `q!=0, mathfrak d!=0` | (4.4) gives `Delta!=0`; §5 gives analytic wall and graph continuation | No original-mu exclusion or global passage |
| `mathfrak d=0, Delta!=0` | §5 still applies; B001's real vertical inverse was unnecessary here | No original-mu exclusion |
| `q!=0, Delta=0` | Necessarily `mathfrak d=0`; the history inverse in (5.4) is singular | No continuation theorem at these points from §5 |
| `q=0` | `Delta=0`; no use of (4.4) or division by `q` | Covered only by the separately stated finite-source-zero measure fact below, not by §5 |
| `A=B=0` | `Delta=0`; determinant vanishes even if `q!=0` | No replacement of the singular inverse by a genericity assertion |

There is a precise actual reason that the singular inverse cannot be replaced by a compatibility slogan. At a good rank-one point with `qA!=0` and `Delta=0`, put `h=B/A=bar q/q`, so `|h|=1`. By (4.2), the second row of `DF` is `h` times its first. The second row of `DC` is consequently `bar h` times its first. If `L=DF X'`, then `L_2=hL_1`, and

\[
\Pi L=(hL_1,L_1)\in\operatorname{image}DC
\tag{7.1}
\]

because `bar h h=1`. Thus the solvability condition for the third line of (5.4) is automatic at this actual rank-one point. It adds no new exclusion. Its solution retains the complex kernel of `DC`; a kernel vector is `(bar A,-bar P_q)`, with nonzero first component. The undetermined direction therefore moves the reflected **physical coordinate** `Y_1` needed for the Schwarz function. This is not a free-density model; it is the exact singular limit of the same original histories. The nonzero `h'` and the R006 forced jets remain and do not turn this compatibility into a homogeneous uniqueness theorem.

### 7.2. What C and the existing measure localization supply

R005 C is used only at its audited scope: under hypothetical N2, the same actual source, same normalized `S` and same original disk angular measure `mu` have `mu(Mixed)>0`. Its full proof and same-S localization bodies were read in the first stage and checked unchanged by SHA256 here. No corners have been removed by C, and no new disk measure is introduced.

On a countable family of the actual fixed-sheet regular collars, define the measurable portions

\[
E_{\ne0}=E\cap\{\Delta\ne0\},\qquad
E_0=E\cap\{\Delta=0\}.
\tag{7.2}
\]

The new theorem applies to every point of `E_ne0`; continuity of the determinant lets one shrink its individual collar before invoking §5. Countable subcovers may localize these points, but are not a claim of uniform radius or bounded sheets. The theorem gives the source-valid implication

\[
\{\hbox{regular mixed contacts where the graph does not extend}\}
\subseteq\{\Delta=0\}.
\tag{7.3}
\]

It does **not** assert `mu(E_ne0)=0`, `mu(E_0)=0`, or that either set contains an arc. In particular positive mass can remain in the analytically continuable part as far as this argument establishes.

For completeness, the old exceptional-zero facts have the following exact measure scope. The full R001 `BOUNDARY_JET_PROOF_001` was read here: conformal flattening, the half-integer Fourier Carleman estimate, finite boundary order, and the planar harmonic first jet give finitely many zeros of the actual `q` on its compact wall. The original fixed unit plane ensures the real physical phase used there is nontrivial. R006's original-measure harmonic domination proof gives, for nonnegative continuous `a` on the source wall,

\[
\int_{\mathrm{source\ face}}a(z_b)\,d\mu
\le H_a(z_0).
\tag{7.4}
\]

Indeed `H_a(z o pi)` is bounded harmonic on the **original** disk cover, its full mean is `H_a(z_0)`, and all other boundary contributions are nonnegative. The smooth-wall harmonic measure has no atoms (locally the smooth conformal boundary chart gives a bounded Poisson density). Thus the finite `q=0` base set is null for this original source marginal. The full R005 phase body similarly uses actual holomorphic disk functions with finite angular limits and nontriviality from the original plane to pay its scoped `A,B,h'` exceptional sets. These are inherited results, not new proof of `Delta` genericity. Even after all those already justified null sets are removed, the good rank-one sector `qABh'!=0, Delta=0` is unaccounted for. None of this controls joint endpoint correlations by a marginal bound.

### 7.3. Why local continuation is not a measure exclusion

The original normalization and its disk cover were defined in the original exterior product. A locally continued graph crossing the source wall leaves that ambient domain. The old boundary end is still a boundary end of the old `S`. Appending an analytic germ does not change the already specified `mu`, its harmonic mean, or its other ends. A new extended surface would require a separately justified comparison, including artificial cuts, returns, sheet increments, and every source/infinity end. No such comparison is paid here. Local finite roots and the pointwise inverse in §5 do not provide global properness or finite degree.

## 8. Distinct whole-source continuation/elimination attempt

After the local reflection calculation, I tested whether A002's two-component/entire-transition structure supplies the missing exclusion independently of the singular ODE. This uses the same actual `q_-`, `q_+`, not adjustable densities.

Independently checking the bearing splitting is short: the entire-in-`w` continuation of `U_f^{ei}` has on `z=b(t)` the trace `-i A_f(t;b,w)/2`; identify this first on the interior `w` side by the other original fixed-cut jump, then everywhere by its entire `w` dependence. Adding it to the entire-in-`z` continuation of `U_f^{ie}` matches the full exterior trace. One-variable Morera gluing and identity continuation yield `U_f=X_f+Y_f` on the individual log covers. Each has its actual half-period; only their sum descends to the total-log cover without a choice of refinement.

For the two original walls, equality of their full exterior fields and far fields gives the same entire `B_f` for each phase and cancels the individual periods in their differences. On the common exterior product,

\[
X_{-,f}-X_{+,f}=K_f,\qquad
Y_{-,f}-Y_{+,f}=-K_f.
\tag{8.1}
\]

The first difference is entire in `z`, exterior-holomorphic in `w`; the negative second difference has the opposite property. To check the full entire extension without a filling assumption, integrate the first difference on a large exterior `w` circle:

\[
K_f(z,w)=\frac1{2\pi i}\int_{|\eta|=R}
\frac{X_{-,f}(z,\eta)-X_{+,f}(z,\eta)}{\eta-w}\,d\eta.
\tag{8.2}
\]

For exterior `z`, the second difference is entire in `eta`, so Cauchy's formula identifies (8.2) with it. Identity in entire `z` identifies it with the first difference where both were defined. Increasing `R` gives compatible entire functions; their Helmholtz equation follows by identity. This checks the part of A002 used here, without presuming a full global extension of the original field.

The attempted extra equation was to transplant the outer component pair into the inner actual mixed zero equation. Substitution gives exactly

\[
(X_{-,f}-K_f)+(Y_{-,f}+K_f)=X_{-,f}+Y_{-,f}=0.
\tag{8.3}
\]

The cancellation also holds after every field derivative. It yields no independent row for the singular system (7.1), no additional residual in the nonsingular system, and no positive quantity on the mixed set. The outer and inner *fixed endpoint* reference states cannot instead be identified: their actual arc integrals have different walls and endpoints. Doing so would delete precisely the terms still present in (3.4). Formula (8.3) is an existing full-source identity, not a new theorem of exclusion.

Nor does the known separate square-root-exponential growth force `K_f=0`: the existing nonzero entire original `B_q` solves the same PDE in that growth class. Its nonzero character follows from the actual far field: a zero far field would leave the nowhere-zero coefficient-one incident plane as a Dirichlet total field, an impossibility. This diagnostic uses an existing original-source function, not an artificial density or new scattering construction. It only defeats that growth-only inference; it does not assert `K_f` itself nonzero.

Thus this specific distinct elimination attempt has been executed and fails at an exactly checked cancellation. There is no extra consequence of it to promote. Equal-data two-wall optical/radiation quantities likewise have equal values, so their subtraction offers no positive difference. Main's separate plane-annihilation and annular-resonance attacks are neither duplicated nor claimed resolved here.

## 9. Status, first unpaid arrow and reproduction record

New work: §§5.1-5.4 give a complete author derivation of analytic continuation at `Delta!=0` for the actual full-reference/evolution system, conditional on frozen A002. This pays the nondegenerate analytic-regularity step that R005's symbol explicitly left open, including the exact nonlocal remainder. Section 6 states its complete-source physical consequence with the bearing A001 proof reconstructed. Section 7 identifies the unremoved singular direction at the actual rank-one points. Section 8 preserves the failed independent two-component elimination attempt.

**Exactly one first unpaid arrow in the attempted path to M:** local analytic continuation of the actual `Delta!=0` mixed collars implies zero mass of those arrivals for the **original** `S,mu`, with all original source and end data retained. This implication has not been established and is not assumed. Even if it were separately supplied, the good `Delta=0` sector and its original-mu coverage would still need a further argument. This is not an assertion that continuation by itself ought to imply that arrow.

M, N2, X2 and CB2D remain open. There is no full M or whole-target proof candidate. C keeps only its old AUDIT_FINDING_ONLY. The new theorem is an author candidate requiring a fresh nonauthor reconstruction; the R1 contact report does not audit it.

For reproduction, use `READ_LEDGER_002.json` and the unchanged-source hashes, then check (3.2)-(3.5) from the original fixed-end formula, (4.3) from the along-graph chain rule, and every sign/space/domain in (5.4)-(5.14). The principal comparison and the failed (8.3) route are exact identities. Native literature retrieval was diagnostic; no returned theorem was imported. A later targeted query returned `2104.11988` Theorem 2.3 (a different linear boundary problem), `2306.13391` Theorem 4.3 (planar elasticity with a pre-existing biholomorphic boundary map), and `math/0109124` Corollary 2.12 (ODE continuation assuming the RHS is holomorphic at the endpoint). None supplies the specific boundary-initial full-history reflection proved here, and no proof from those papers is used. The raw last retrieval is preserved as `SEARCH_002_REFLECTION.json`.

The fixed HARD_END remains `2026-10-18T21:21:40.818543Z`. Returning this role's completed stage does not end R007.

Terminal verdict: CHECKPOINT.
