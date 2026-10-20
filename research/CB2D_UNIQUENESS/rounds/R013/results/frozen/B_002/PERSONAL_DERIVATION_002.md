# R013 B002: actual shape work and the original plane-wave gauge

Author B; RH_MODE=RETHLAS_ONLY. This continues the same B role after its independent first freeze. Requested/current native label: Astra/ultra. Backend weights: UNKNOWN. Original T0: 2026-10-20T07:40:14Z; hard end: 2026-10-20T13:40:14Z. Neither clock nor task is reset.

**Terminal verdict: CHECKPOINT.** Two concrete calculations are developed below. The first computes the normalized shape generator and the complete endpoint loop term. That route stops at an unpaid endpoint-to-area implication. The second, materially different calculation uses the nowhere-zero original plane wave to obtain an exact weighted exterior energy. Its proposed positive-energy step is false: the complete weighted form vanishes on the whole comparison-cell eigenspace. Neither calculation gives a new actual configuration exclusion.

These are author derivations and exact method diagnostics, not a whole-target proof or independent nonauthor acceptance. No whole-problem verifier was called.

## 1. Exact setting, dependencies, and the questions being tested

Fix the original \(k>0\) and \(d\in S^1\) before either obstacle. The incident field is exactly
\[
p(x)=e^{ikd\cdot x}.
\tag{1.1}
\]
Each material \(D\) is a nonempty bounded connected open subset of \(\mathbb R^2\), with the complete smooth embedded connected Jordan wall and the connected exterior required by the original problem. No convexity, analyticity of the wall, smallness, nonresonance, simple eigenvalue, or sign assumption on its actual normal source is imposed. Write
\[
G=\mathbb R^2\setminus\overline D,\quad
L=\Delta+k^2,\quad
U=p+s,\quad U|_\Gamma=0,\quad q=\partial_\nu U,
\tag{1.2}
\]
where \(\nu\) points from material into fluid. Only \(s\) is outgoing.

The fixed convention is
\[
\Phi(x,y)=\frac i4H_0^{(1)}(k|x-y|),\quad L\Phi=-\delta_y,\qquad
s(r\theta)=c_k\frac{e^{ikr}}{\sqrt r}F(\theta)+O(r^{-3/2}),
\quad c_k=\frac{e^{i\pi/4}}{\sqrt{8\pi k}}.
\tag{1.3}
\]
Thus \(F(\theta)=-\int_\Gamma e^{-ik\theta\cdot y}q(y)\,ds_y\).
All sources in the original comparison remain these actual \(q_j\).

For a putative equal-data pair, \(U_1=U_2\) only on the unbounded common fluid \(E\), unless another argument expressly proves more. The R001 complete-cell theorem supplies the nonempty bounded components \(C\) of \(Q_j=G_j\setminus\overline E\), with
\[
U_j|_C\in\mathcal E_k(C):=
\{\xi\in H_0^1(C;\mathbb C):L\xi=0\text{ weakly}\}.
\tag{1.4}
\]
Use the entire space \(\mathcal E_k(C)\). In the nested case the relevant complete cell can be an annulus; in the nonnested case the supplied complete cells include the hidden-fluid portions. No equality between the two fields in hidden common fluid is used. Their real and imaginary phases and every normal zero are retained.

The two questions tested are:

1. Does positivity of the actual fixed-input wall form along a geometric path turn equality of the endpoint original columns into a contradiction? Sections 2–5 calculate the exact term that prevents this inference.
2. Does the nonvanishing, constant-modulus, one-sided original \(p\) produce a positive comparison energy after dividing \(U\) by \(p\)? Sections 6–9 calculate the exterior identity, all infinity terms, and the entire cell form. The proposed positivity fails exactly.

The full original statement remains the hash-bound input
`data/cb2d/CB2D-R001-20261016.md`,
SHA256 `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`.
There is no purported final target theorem below and no altered surrogate target.

Dependencies actually read:

- B001 §§2–4 and §7: distributional incident map, exterior forward problem, full-cell injection, and exact scattering normalization. Its frozen draft SHA256 is `2a97059d96e60d8830e652465c58631a43d0aa5b3fec5ca032358146fc3d853c`.
- R001 `ROOT_FULL_SOURCE_RADIATION_001.md`, its errata, and the complete self-contained planar proofs `BOUNDARY_ORDER_AND_TRANSFER.md`, `EXPOSED_GEOMETRY_DRAFT.md`, `ACTIVE_FILLED_CELLS.md`, already read in B001 and identity checked in this stage.
- Frozen R013 A001, MAIN001, and C001 proof bodies; coordinator 002–004. These are author-level evidence with their stated limitations. No finite-fiber theorem is assumed.
- The three newly supplied targeted R012 proof bodies, read completely for deduplication: A001, B002, and MAIN003. Their exact scopes are discussed in §10. C001's external-source discussion was read as C's diagnostic; its underlying external paper was not thereby read by B.

No new external paper theorem is imported in this draft. The calculations below use the fixed forward construction and elementary Green identities, with the needed limiting estimates supplied explicitly.

## 2. A fixed-input shape derivative with its actual hypotheses

### 2.1 Statement and forward dependence

For this section suppose a path is **given** by smooth ambient diffeomorphisms \(\Psi_t\), \(0\leq t\leq T\), equal to the identity outside one fixed ball, with \(\Psi_0=I\), and with smooth dependence on \(t\). Put
\[
D_t=\Psi_t(D_0),\qquad
V_t=\partial_t\Psi_t\circ\Psi_t^{-1},\qquad
h_t=V_t\cdot\nu_t\quad\hbox{on }\Gamma_t.
\]
The path remains in the legal smooth class. Its incident field is the same original \(p\) at every \(t\). This is an auxiliary mathematical family, not additional measured data. No assertion is made that an arbitrary nonnested pair admits a path with \(h_t>0\); no such path is needed for the second calculation.

The Eulerian derivative \(w_t=\partial_t U_t\), taken at fixed exterior points, exists, is outgoing, and is the unique solution
\[
Lw_t=0\text{ in }G_t,\qquad w_t|_{\Gamma_t}=-h_tq_t.
\tag{2.1}
\]
In particular its far field is \(\dot f_t\), where \(f_t=F_{D_t}(\,\cdot\,;d)\) is the actual original column.

Here is the forward-dependence justification, including why interior resonance is harmless. Use the combined potential \(D_k-i\eta S_k\), with fixed real \(\eta\ne0\), and the invertible exterior Dirichlet boundary operator established in B001. Pull its density and trace back by \(\Psi_t\) to \(\Gamma_0\). In smooth boundary coordinates its single-layer singularity is a smooth coefficient times \(\log|s-s'|\); the double-layer kernel and its parameter derivatives have the usual weak logarithmic singularities or smoother terms. Differentiating the moving distance does not create an uncompensated diagonal pole: \(V_t(x)-V_t(y)=O(|x-y|)\). The normal and Jacobian coefficients also vary smoothly. Splitting near and away from the diagonal gives continuously differentiable bounded operators on each fixed Hölder scale on which the Dirichlet equation is solved. Smooth data and elliptic regularity supply the higher spatial derivatives needed here.

At every fixed \(t\) the combined operator has a bounded inverse without assuming that \(k^2\) avoids the interior Dirichlet spectrum. The resolvent identity
\[
B_{t+\varepsilon}^{-1}-B_t^{-1}
=-B_{t+\varepsilon}^{-1}(B_{t+\varepsilon}-B_t)B_t^{-1}
\]
therefore gives its local differentiability. Differentiating its density equation gives differentiability of the potentials off the moving wall and of the pulled-back traces. This also yields differentiation of their smooth far-field kernels. This argument is local in \(t\); compactness of the given parameter interval permits a finite cover. It supplies no geometric inverse estimate.

Differentiate \(U_t(\Psi_t(y))=0\). The tangential derivative of \(U_t\) is zero on the whole wall, including points where \(q_t=0\). Consequently
\[
w_t+V_t\cdot\nabla U_t=w_t+h_tq_t=0.
\]
Differentiating \(LU_t=0\) at a fixed exterior point gives \(Lw_t=0\). Since \(p\) is fixed, \(w_t=\partial_ts_t\), and the differentiated outgoing potential proves its radiation condition. This proves (2.1), rather than imposing radiation on \(U_t\).

### 2.2 Exact bilinear wall kernel

For an outgoing solution \(w\) on \(G\) with trace \(b\), let \(A\) be its normalized far field. Let \(U_{-\theta}\) be the mathematical forward solution with incident \(e^{-ik\theta\cdot x}\), and let \(q_{-\theta}\) be its actual normal trace. Exterior bilinear Green, with the outgoing/outgoing Wronskian tending to zero, gives
\[
\boxed{A(\theta)=\int_\Gamma b(y)q_{-\theta}(y)\,ds_y.}
\tag{2.2}
\]
The source densities \(q_{-\theta}\) here define an analytic test kernel. They are not additional known columns, and equality between two obstacles is not asserted for them.

For completeness, the outer-circle integral of
\(U_{-\theta}\partial_rw-w\partial_rU_{-\theta}\)
is \(-A(\theta)\): the scattered portion has zero bilinear outgoing Wronskian, and the plane-wave portion is the negative of the exterior representation formula. The inner material-normal expression is \(-\int_\Gamma bq_{-\theta}\). These signs give (2.2).

Substituting the actual derivative trace from (2.1) yields
\[
\boxed{\dot f_t(\theta)=-\int_{\Gamma_t}h_tq_tq_{t,-\theta}\,ds.}
\tag{2.3}
\]
This is not a positive quadratic form at an individual observation angle.

An exact normalization check is the outgoing constant-trace solution on a circle of radius \(a\):
\[
w(r)=b\,H_0^{(1)}(kr)/H_0^{(1)}(ka),\qquad
A=-4ib/H_0^{(1)}(ka).
\]
The zeroth Fourier coefficient of \(q_{-\theta}\) is
\(-2i/(\pi aH_0^{(1)}(ka))\), so (2.2) gives the same value after integration around the circle. This is a mathematical sign check, not a new physical incident experiment or matching calculation.

## 3. The Hermitian wall form and the normalized generator

Use ordinary angular measure \(d\omega\), and inner products linear in the first entry:
\[
(a,b)=\int_{S^1}a(\omega)\overline{b(\omega)}\,d\omega.
\]
For mathematical densities \(g\), write \(H_g=\langle g,e^{ikx\cdot\omega}\rangle\) and \(\mathcal F_tg\) for the far field of its scattered solution. The original density is exactly \(\delta_d\), not an \(L^2\) vector.

The spaces and extensions are those proved in B001: \(g\in\mathcal D'(S^1)\), bilinear distribution pairing, \(H_g\) entire, and \(g\mapsto q_{t,g}\) continuous from distributions to smooth wall functions for each fixed smooth wall. The far-field operator is smoothing with its actual analytic kernel. On \(L^2(S^1,d\omega)\),
\[
S_t=I+\frac{i}{4\pi}\mathcal F_t
\tag{3.1}
\]
is unitary. To check this coefficient, stationary phase for smooth \(g\) gives
\[
H_g(r\theta)=\sqrt{\frac{2\pi}{kr}}
\left[e^{ikr-i\pi/4}g(\theta)+e^{-ikr+i\pi/4}g(-\theta)\right]
+O(r^{-3/2}).
\]
Its outgoing coefficient relative to \(c_k\) is \(-4\pi i g\). Adding the scattered coefficient \(\mathcal F_tg\) gives (3.1). Conservation of incoming and outgoing flux gives the isometry; time reversal, as reconstructed in B001, gives surjectivity. This normalization is not the one obtained by silently changing the density measure to \(d\omega/(2\pi)\).

There is a convenient Green derivation that avoids guessing the adjoint time-reversal factors. For arbitrary outgoing \(w\) with trace \(b\) and far field \(A\), pair it against \(\overline{U_{t,g}}\). The exterior Green identity gives
\[
\int_{\Gamma_t}b\overline{q_{t,g}}
= (A,g)-\frac{i}{4\pi}(A,\mathcal F_tg)
= (A,S_tg).
\tag{3.2}
\]
Indeed, the plane-wave contribution is \((A,g)\) by the exterior representation formula. The outgoing/conjugate-outgoing part contributes
\[
\lim_{R\to\infty}\int_{|x|=R}
\left(w\partial_r\overline{s_{t,g}}-\overline{s_{t,g}}\partial_rw\right)
=-2ik|c_k|^2(A,\mathcal F_tg)
=-\frac{i}{4\pi}(A,\mathcal F_tg).
\]
This explicitly accounts for the nonzero infinity term.

Apply (3.2) to the shape derivative for incident \(g\), with \(b=-h_tq_{t,g}\), and test with an independent mathematical density \(a\):
\[
(\dot{\mathcal F}_tg,S_ta)
=-\int_{\Gamma_t}h_tq_{t,g}\overline{q_{t,a}}\,ds.
\tag{3.3}
\]
Therefore the right logarithmic generator is
\[
K_t=iS_t^*\dot S_t,\qquad
\boxed{(K_tg,a)=\frac1{4\pi}
\int_{\Gamma_t}h_tq_{t,g}\overline{q_{t,a}}\,ds,}
\qquad \dot S_t=-iS_tK_t.
\tag{3.4}
\]
The sign in the evolution is negative in this convention. Reusing a formula for an evolution with \(+iK\) without changing the loop sign would be wrong.

All these identities extend to distributions. For a smooth \(v\) and a distribution \(g\), set
\((v,g)=\overline{\langle g,\overline v\rangle}\).
For example, \((A,\delta_d)=A(d)\). Both \(\dot{\mathcal F}_t\) and \(K_t\) are smoothing. Smooth regularizations of distributions converge weakly with a fixed finite-order bound, while the forward maps and their differentiated kernels converge in every required smooth norm. Thus the pairings and wall integrals in (3.3)–(3.4) have the claimed limits. No undefined norm of \(\delta_d\) occurs.

If \(h_t>0\) on the whole wall, the form in (3.4) is strictly positive on every nonzero distribution. If its value on \(g\) were zero, the smooth \(q_{t,g}\) would vanish on the entire wall. The total field would have zero Dirichlet and Neumann data, hence vanish in the connected exterior by continuation. Its entire \(H_g\) would then be outgoing. The entire-outgoing uniqueness and Herglotz injectivity proved in B001 force \(g=0\). This establishes strictness, but it establishes **no uniform lower bound in a distribution norm**. It also does not remove pointwise zeros of any nonzero actual \(q_{t,g}\).

There is also a direct all-integer-mode sign check, with no eigenmode deleted. On the circle of radius \(a\), the complete forward series gives the scattering-matrix multiplier
\[
\lambda_n(a)=1-2J_n(ka)/H_n^{(1)}(ka)
=-\overline{H_n^{(1)}(ka)}/H_n^{(1)}(ka).
\]
The Wronskian \(J_nY_n'-J_n'Y_n=2/(\pi ka)\) gives
\[
i\overline{\lambda_n}\,\partial_a\lambda_n
=\frac4{\pi a|H_n^{(1)}(ka)|^2}>0.
\tag{3.5}
\]
For the mathematical density \(g(\omega)=e^{in\arg\omega}\), the corresponding normal trace is
\(-4i\,i^ne^{in\arg y}/(aH_n^{(1)}(ka))\). Hence
\((4\pi)^{-1}\int_\Gamma|q_g|^2=8/(a|H_n^{(1)}(ka)|^2)\),
which equals (3.5) times \(\|g\|_2^2=2\pi\). This checks both the sign and factor in (3.4), including radii where \(J_n(ka)=0\). It is a mathematical forward-operator calibration, not extra measured columns.

## 4. The original returning column: the endpoint term is a loop area

Now specialize (3.2) directly to the original \(\delta_d\), keeping its actual source:
\[
Q_t:=\int_{\Gamma_t}h_t|q_t|^2\,ds,\qquad
\boxed{\dot f_t(d)-\frac{i}{4\pi}(\dot f_t,f_t)=-Q_t.}
\tag{4.1}
\]
Suppose only that the two endpoint original far fields agree:
\(f_T=f_0\).
No equality is assumed or differentiated at any other incident direction or at intermediate times. Integrating (4.1) gives the exact relation
\[
\boxed{\int_0^TQ_t\,dt
=\frac{i}{4\pi}\int_0^T(\dot f_t,f_t)\,dt.}
\tag{4.2}
\]
The integral on the right is purely imaginary before multiplication by \(i\), because
\[
\operatorname{Re}\int_0^T(\dot f_t,f_t)\,dt
=\tfrac12(\|f_T\|_2^2-\|f_0\|_2^2)=0.
\]
It need not be zero.

Equivalently define the entirely smooth loop
\[
z_t=S_t\delta_d-S_0\delta_d
=\frac{i}{4\pi}(f_t-f_0),\qquad z_0=z_T=0.
\]
The singular part cancels in this definition, and
\[
\boxed{\frac1{4\pi}\int_0^TQ_t\,dt
=i\int_0^T(\dot z_t,z_t)\,dt.}
\tag{4.3}
\]
To check the factor, the right side equals
\(i(16\pi^2)^{-1}\int(\dot f_t,f_t-f_0)\);
the constant-\(f_0\) term integrates to zero. Formula (4.2) then gives (4.3).

In real coordinates \(z_t=u_t+iv_t\), the remaining quantity is
\[
i\int(\dot z_t,z_t)
=\int\big[(\dot u_t,v_t)-(\dot v_t,u_t)\big]\,dt.
\tag{4.4}
\]
It is the signed area integral of the smooth loop, not a difference of endpoint norms. If \(h_t>0\), \(Q_t>0\) for the actual original wave; consequently a hypothetical return of this original column would require precisely the nonzero orientation and area prescribed by (4.3).

For each original intermediate obstacle \(f_t\ne0\): otherwise Rellich gives \(s_t=0\), and the nowhere-zero \(p\) could not have zero wall trace. The original total field also retains its two independent real phases. Neither fact changes the algebra of the retained area.

### First unpaid implication for this route

The additional implication needed to turn (4.2) into an exclusion is an independently justified restriction on that **original-column** loop area—for example its vanishing—that is incompatible with the positive wall integral. Endpoint equality alone proves only the integral of \(\dot f_t\) is zero. It does not prove
\[
\int_0^T(\dot f_t,f_t)\,dt=0.
\tag{4.5}
\]
No upper bound opposing the actual wall cost has been obtained. Equations (4.2)–(4.3) therefore close this attempted positivity argument as a diagnostic. I do not rename the missing bound as a new inverse theorem.

## 5. Dangerous-step test and the decision to change calculation

The already frozen B001 §5 example and coordinator 003 provide the mandatory test of an unrestricted version of (4.5): the same antipodal-plus-smooth distribution has identical endpoint scattering under a strictly increasing smooth path between its two known nodal ovals. I use that existing example without constructing another variant.

For that mathematical test input \(g\), apply the same derivation with \(\mathcal F_tg\) in place of \(f_t\). The linear term is \((\partial_t\mathcal F_tg,g)\), whose integral is zero at the equal endpoints; (3.3) leaves the same quadratic loop term. Strictness in (3.4) implies a positive integrated wall cost. Thus the loop area is nonzero. The formula passes the example; discarding the area would fail it.

The example has a different, nonoriginal incident density and does not settle the original one-sided case. It is not a physical obstacle counterexample to CB2D. In particular, none of the following is inferred:

- that a returning original column exists;
- that time reversal implies \((\mathcal F_1-\mathcal F_2)\delta_{-d}=0\);
- that an autonomous smoothing-generator theorem extends to this noncommuting path.

The corrected B001 relation still contains its smooth term:
\[
(\mathcal F_1-\mathcal F_2)\delta_{-d}
=\frac{i}{4\pi}(\mathcal F_1-\mathcal F_2)[J\overline f].
\]

The shape route is therefore stopped here. Continuing it only by asserting a new coercivity or path inverse estimate would repeat the frozen positivity-cost mistake. The next calculation uses no geometric path and no angular return-kernel regularity.

## 6. A different input-specific transformation and an exact exterior identity

### 6.1 Statement

For **every single legal obstacle with the original coefficient-one incident wave**, put
\[
v=e^{-ikd\cdot x}U=U/p=1+p^{-1}s,\qquad
a=p^2=e^{2ikd\cdot x}.
\tag{6.1}
\]
Then, with concentric circular truncation of the actual exterior,
\[
\boxed{\lim_{R\to\infty}
\int_{G\cap B_R} e^{2ikd\cdot x}
\left|\nabla(e^{-ikd\cdot x}U)\right|^2\,dx
=-F(-d).}
\tag{6.2}
\]
Here \(-d\) is an **observation direction in the original column**, not a second incident direction. The integral is generally only conditionally convergent in this specified exhaustion.

This step genuinely uses the special original input: \(p\) has no zeros, \(Lp=0\), \(\nabla p=ikdp\), \(|p|=1\), and \(U/p\to1\). No division by \(U\), by \(q\), or by either real phase is made.

### 6.2 The transformed equation and the full outer term

The exact algebra is
\[
a\nabla v=p\nabla U-U\nabla p,\qquad
\operatorname{div}(a\nabla v)=p\Delta U-U\Delta p=0.
\tag{6.3}
\]
The wall trace is \(v=0\), with \(\partial_\nu v=q/p\). Testing (6.3) with \(\overline v\) on \(G\cap B_R\) gives, with no contribution from the complete wall,
\[
\int_{G\cap B_R}a|\nabla v|^2
=\int_{|x|=R}a\overline v\,\partial_rv\,ds.
\tag{6.4}
\]
Define \(D_rs=\partial_rs-ik(d\cdot\theta)s\). Since \(\overline v=1+p\overline s\) and \(\partial_rv=p^{-1}D_rs\), the right side is exactly
\[
B_1(R)+B_2(R)
=\int_{|x|=R}pD_rs\,ds
+\int_{|x|=R}p^2\overline sD_rs\,ds.
\tag{6.5}
\]
The first term must not be declared zero by outgoingness: \(p\) is not outgoing. Exterior bilinear Green for \(p,s\), using \(s=-p\) and \(\partial_\nu s=q-\partial_\nu p\) on the whole wall, gives for every sufficiently large \(R\)
\[
\begin{aligned}
B_1(R)
&=\int_{|x|=R}(p\partial_rs-s\partial_rp)\,ds\\
&=\int_\Gamma(p\partial_\nu s-s\partial_\nu p)\,ds
=\int_\Gamma pq\,ds
=-F(-d).
\end{aligned}
\tag{6.6}
\]
This already identifies the actual full original source moment.

The second term is not identically zero. The differentiated outgoing expansion, uniformly in angle, gives
\[
D_rs=ik(1-d\cdot\theta)c_kR^{-1/2}e^{ikR}F(\theta)
+O(R^{-3/2}).
\]
Consequently
\[
\boxed{B_2(R)=\frac{i}{8\pi}\int_{S^1}
e^{2ikR\,d\cdot\theta}(1-d\cdot\theta)|F(\theta)|^2\,d\theta
+O(R^{-1}).}
\tag{6.7}
\]
The factor is \(ik|c_k|^2=i/(8\pi)\); no three-dimensional normalization has entered.

To justify its limit without an unproved cancellation claim, rotate angular coordinates so \(d\cdot\theta=\cos t\). The smooth amplitude in (6.7) is bounded with bounded derivatives. Split into neighborhoods of \(t=0,\pi\) of width \(\varepsilon=R^{-1/2}\) and their complement. The small neighborhoods have integral \(O(\varepsilon)\). On the complement integrate \(e^{2ikR\cos t}\) by parts using \(-2ikR\sin t\); the boundary terms and the integral of the derivative of the divided amplitude are \(O((R\varepsilon)^{-1})+O(R^{-1}|\log\varepsilon|)\). Hence the entire integral is \(O(R^{-1/2})\), in particular it tends to zero. This estimate does not require \(F\) to vanish at either stationary direction.

Equations (6.4)–(6.7) prove (6.2) with its actual infinity term retained and evaluated.

### 6.3 Why absolute convergence or a positive exterior energy cannot be substituted

The same outgoing expansion, including tangential derivatives, gives
\[
\nabla v
=p^{-1}ik(\theta-d)c_kR^{-1/2}e^{ikR}F(\theta)+O(R^{-3/2}).
\]
Integrating its squared modulus in polar coordinates yields
\[
\boxed{\int_{G\cap B_R}|\nabla v|^2\,dx
=C_D R+O(\log R),\quad
C_D=\frac{k}{8\pi}\int_{S^1}|\theta-d|^2|F(\theta)|^2\,d\theta
=\frac{k}{4\pi}\int_{S^1}(1-d\cdot\theta)|F(\theta)|^2\,d\theta>0.}
\tag{6.8}
\]
The error follows from the pointwise squared-norm remainder \(O(R^{-2})\). The constant is positive because \(F\) is smooth and nonzero for the original nonempty obstacle, while \(1-d\cdot\theta\) vanishes only at one direction.

Thus the complex weight in (6.2) does essential work. Replacing it by its modulus would produce a linearly divergent quantity, not the same source identity. The angular expression in \(C_D\) is the already familiar original forward-momentum expression; its appearance here is not advertised as a new stress restriction.

## 7. The whole comparison-cell form vanishes, including every cross-pairing

### 7.1 Exact full-kernel statement

Let \(C\) be any bounded cell for which the weak space \(\mathcal E_k(C)\) in (1.4) is defined. In particular this covers every complete comparison cell supplied by R001, including annuli and cells containing hidden common fluid. For **all** \(\xi,\eta\in\mathcal E_k(C)\),
\[
\boxed{\mathfrak b_C(\xi,\eta):=
\int_Cp^2\nabla(\xi/p)\cdot
\overline{\nabla(\eta/p)}\,dx=0.}
\tag{7.1}
\]
The proof requires neither a normal trace on a cut subarc nor any restriction on multiplicity.

Multiplication by the smooth nowhere-zero \(p^{-1}\) maps \(H_0^1(C)\) into itself. Equation (6.3), now with \(U=\xi\), is a weak divergence equation on \(C\). Test it with \(\overline{\eta/p}\in H_0^1(C)\). This gives (7.1) directly.

One can also check it completely in the original variables, making the cancellation visible. Set
\[
M=\int_Cp^2\xi\overline\eta,\quad
X=\int_Cp^2\overline\eta\,d\cdot\nabla\xi,\quad
Y=\int_Cp^2\xi\,d\cdot\nabla\overline\eta.
\]
Because \(|p|=1\), expansion of the integrand gives
\[
\mathfrak b_C(\xi,\eta)
=\int_Cp^2\nabla\xi\cdot\nabla\overline\eta
+k^2M+ik(X-Y).
\]
Testing \(L\xi=0\) with \(p^2\overline\eta\) gives
\(\int_Cp^2\nabla\xi\cdot\nabla\overline\eta=k^2M-2ikX\).
The zero traces give \(X+Y=-2ikM\). Therefore
\[
\mathfrak b_C(\xi,\eta)
=2k^2M-ik(X+Y)
=2k^2M+(-ik)(-2ik)M=0.
\tag{7.2}
\]
The integrations are valid by \(H_0^1\) approximation and bounded smooth multipliers on \(C\).

This calculation is stronger than an accidental cancellation for one actual field. The entire matrix of the form in any full Dirichlet eigenbasis is zero. Applying it separately to the two actual phases, or polarizing between them, cannot recover a missing sign or a new compatibility condition.

### 7.2 The actual two-wall comparison and hidden fluid

For each color \(j\), apply (7.1) to its actual \(\xi=\eta=U_j|_C\):
\[
\int_Cp^2|\nabla(U_j/p)|^2=0.
\tag{7.3}
\]
The restricted field is nonzero whenever the complete cell is nonempty: otherwise unique continuation in the connected \(G_j\), followed by the original behavior at infinity, would force \(U_j=0\) everywhere. Thus this is a zero complex weighted integral of a nonzero nonnegative unweighted density.

For any \(R\) containing both materials and all bounded comparison cells, decompose each actual exterior into \(E\) and its own complete \(Q_j\). Boundaries have measure zero, and the full cells are bounded; no conditional convergence is involved in this finite decomposition. Equation (7.3) yields
\[
\int_{G_j\cap B_R}p^2|\nabla(U_j/p)|^2
=\int_{E\cap B_R}p^2|\nabla(U_E/p)|^2.
\tag{7.4}
\]
For \(j=1,2\) these right sides agree. In a hidden common-fluid region, \(U_1\) and \(U_2\) may differ; I have not cancelled their integrands against each other. Instead, their separate complete-cell integrals vanish by (7.3). This is exactly where using the complete cells matters.

Taking the already justified circular limits in (7.4) returns
\(-F_1(-d)=-F_2(-d)\), a component of the given original far-field equality. In strict nesting, (7.3) is the same exact zero identity on the entire actual annulus. There is no residual positive annular energy.

### First false line for this route

The proposed inference
\[
\int_Cp^2|\nabla(U_j/p)|^2=0
\quad\Longrightarrow\quad U_j|_C=0
\tag{7.5}
\]
is false as a general coercivity statement. The coefficient \(p^2\) has rotating complex phase. For any nonzero \(\xi\in\mathcal E_k(C)\), (7.1) gives zero while
\(\int_C|\nabla(\xi/p)|^2>0\).
If that last integral were zero, \(\xi/p\) would be constant on each connected cell and its zero trace would force \(\xi=0\).

This is an exact eigenfunction stress test of the proposed inference. It is not the construction of two physical obstacles with the original data. Under a putative original pair it applies to their actual nonzero restricted fields, so the identity is compatible with the very situation it was meant to exclude.

### 7.3 The positive replacement leaves an exact stored-mass term

It is also possible to calculate, rather than merely criticize, the tempting replacement of \(p^2\) by \(1\). For every \(\xi,\eta\in\mathcal E_k(C)\),
\[
\boxed{\int_C\nabla(\xi/p)\cdot\overline{\nabla(\eta/p)}
=2k^2\int_C\xi\overline\eta.}
\tag{7.6}
\]
Indeed, \(x_d\xi=(d\cdot x)\xi\) belongs to \(H_0^1(C)\) and
\(L(x_d\xi)=2d\cdot\nabla\xi\) weakly. Pairing this equation with \(\overline\eta\), and using both zero traces and \(L\eta=0\), gives
\(\int_C\overline\eta\,d\cdot\nabla\xi=0\).
The conjugate swapped identity gives
\(\int_C\xi\,d\cdot\nabla\overline\eta=0\).
Expand the left side of (7.6); these two drift terms disappear, while
\(\int_C\nabla\xi\cdot\nabla\overline\eta=k^2\int_C\xi\overline\eta\).
The additional \(k^2\) term from differentiating \(p^{-1}\) gives (7.6).
This argument again uses the whole eigenspace, including all degeneracies.

Consequently, for equal-data original fields and any circle containing all comparison cells, the exact finite difference is
\[
\begin{aligned}
&\int_{G_1\cap B_R}|\nabla(U_1/p)|^2
-\int_{G_2\cap B_R}|\nabla(U_2/p)|^2\\
&\qquad=2k^2\left[
\sum_{C\subset Q_1}\|U_1\|_{L^2(C)}^2
-\sum_{C\subset Q_2}\|U_2\|_{L^2(C)}^2\right].
\end{aligned}
\tag{7.7}
\]
Only the common unbounded-fluid integrals cancel. Hidden-fluid contributions remain in their own complete-cell masses. In strict nesting \(\overline D_1\subset D_2\), this reduces to
\[
\int_{G_1\cap B_R}|\nabla(U_1/p)|^2
-\int_{G_2\cap B_R}|\nabla(U_2/p)|^2
=2k^2\int_{D_2\setminus\overline D_1}|U_1|^2>0.
\tag{7.8}
\]
Equal original far fields give the same coefficient of the linear divergence in (6.8), not equality of these two finite-radius energies or of their finite difference. Setting the left side of (7.7) to zero would delete exactly the displayed stored mass. This is consistent with MAIN001's retained annular energy, not a new opposing bound on it. Thus both the complex-weight argument and its positive-weight replacement have explicit, different failure calculations.

## 8. A second dangerous-step test using only the original plane wave

The phase obstruction can also be seen from exact translation covariance, without any nodal-oval variant or modified illumination. For a translated legal material \(D+b\), still with the same coefficient-one original \(p\),
\[
U_{D+b}(x)=e^{ikd\cdot b}U_D(x-b),\qquad
F_{D+b}(\theta)=e^{ik(d-\theta)\cdot b}F_D(\theta).
\tag{8.1}
\]
To prove it, the displayed total field solves the translated Dirichlet problem; its incident term is
\(e^{ikd\cdot b}p(x-b)=p(x)\).
The remainder is outgoing, so forward uniqueness identifies the actual field. Its far field follows by expanding \(|x-b|=|x|-\theta\cdot b+O(|x|^{-1})\).

In particular
\[
-F_{D+b}(-d)=e^{2ikd\cdot b}[-F_D(-d)].
\tag{8.2}
\]
Whenever the backscatter value is nonzero, its phase can therefore rotate through the full circle while all original physical assumptions are preserved. Formula (6.2) has the same covariance by its proved equality to this actual far-field value. This argument does not assume that a conditionally convergent integral is invariant under shifting its truncation center.

There are original legal obstacles with nonzero backscatter, so this is not a vacuous conditional test. For a sufficiently small circular material, the complete plane-wave series read in R012 A001 is
\[
F(\theta;d)=4i\sum_{n\in\mathbb Z}
\frac{J_n(z)}{H_n^{(1)}(z)}e^{in(\theta-\arg d)},\qquad z=ka.
\]
At \(\theta=-d\), its \(n=0\) contribution has magnitude comparable to \(1/|\log z|\):
\(J_0(z)=1+O(z^2)\) and
\(Y_0(z)=\frac2\pi(\log(z/2)+\gamma)+O(z^2|\log z|)\).
The sum of the remaining modes is \(O(z^2)\). For clarity, this last bound is uniform for small \(z\): the power series for \(J_n\) gives
\(|J_n(z)|\le C(z/2)^n/n!\); the leading finite inverse-power part of the integer \(Y_n\) series, with its bounded small-\(z\) remainder, gives
\(|H_n^{(1)}(z)|\ge c(n-1)!(2/z)^n\), for \(n\ge1\), after choosing one sufficiently small fixed upper bound on \(z\). Summing
\(C(z/2)^{2n}/(n!(n-1)!)\) gives \(O(z^2)\).
Thus the full series, not a numerical truncation, is nonzero for all sufficiently small \(z>0\).

This is a mathematical test of a universal sign claim for a single actual original-source identity. It is not a matching search, a second equal-data obstacle, or an extra illumination. In particular it shows why no fixed real or imaginary sign of (6.2) follows from \(|p|=1\).

## 9. What the second calculation has and has not paid

The original one-sided pure plane wave has supplied an exact transformation unavailable in this form for an incident field with zeros:
\[
U\longmapsto U/p,\quad
L U=0\longmapsto\operatorname{div}(p^2\nabla(U/p))=0.
\]
It has also supplied an actual full-source moment at infinity, \(-F(-d)\), with its error term explicitly computed. These are expanded mathematical steps, not a renamed claim that \(\delta_d\) is absent from a kernel.

The attempt to turn them into uniqueness fails for a precise reason:

- the exterior weight is complex, and dropping it changes a finite conditional limit into the divergent quantity (6.8);
- on every full comparison-cell eigenspace, the complete weighted form is identically zero, including cross-pairings;
- comparison of the two exterior identities therefore returns a supplied observation value, not an additional source restriction.
- the positive replacement has the exact full-cell stored-mass difference (7.7), which equal leading radiation asymptotics do not remove.

No favorable eigenmode was selected, no resonance was removed, no pointwise \(q\) was divided out, and no hidden-fluid equality was inserted. The failure persists while retaining both original phases. A possible different inequality that uses more of the actual wall realization is not refuted by this calculation, but no such inequality is asserted.

## 10. Novelty, cross-input contact, and what is deliberately not recycled

| Checked source | Bearing result actually read | Relationship to this draft |
|---|---|---|
| R013 B001 | Distributional forward map, full-cell injection, nodal diagnostic, corrected time reversal | Reused with identity check. No unrestricted return-kernel regularity claim or new nodal construction. |
| R013 A001 | Local isolation using actual boundary germs; buried-source obstruction for geometric gluing | Does not control the loop area. Its local-isolation result does not imply a singleton fiber. The gauge calculation applies to its actual fields without assuming additional continuation. |
| R013 MAIN001 | Dilation/annulus correction and the nonzero retained far-field functional | Its retained correction is analogous in logical role to (4.2), but (2.1)–(4.3) compute a different shape path and its exact source form. No identification of its auxiliary corrections is made. |
| R013 C001 | Exact operator diagnostic; contrast-based external argument loses its forcing at the original common coefficient | No contrast is introduced here. Its external literature is not used as an unexamined theorem. |
| Coordinator 002–003 | Shape probe and existing nodal-path restriction | Equations (3.4), (4.2)–(4.4) fill in the normalization, sign, and retained loop term. The general path lemma stays rejected. |
| Coordinator 004 | Proposed finite graph/germ/finite-fiber argument | Read for context, not assumed or sharpened. Even a valid finite fiber would leave a second isolated member possible. |
| R012 A001, full body | Complete kernel correction, exact original source moments, full original disk series | Its bilinear moment and disk series are reused openly in (6.6), §8. The gauge energy, infinity remainder, and whole-kernel annihilation are explicitly derived here; no claim that the source moment itself is new. |
| R012 B002, full body | Two-color control costs, hidden-fluid cautions, complete annular Herglotz obstruction | No control source, matching construction, or filling of the material core is used. Complete cells and their own actual fields remain separate. |
| R012 MAIN003, full body | Full compensation accounting; derivative/stress remainder; exact first unpaid source condition | The shape route is stopped at its comparable unpaid cost. The second route changes the mathematical operation to a plane-wave gauge, then derives its exact failure rather than dropping terms. |

Relative to these checked proof bodies, the new recorded computations are the fully normalized distribution-compatible shape work/loop formula and the original-plane gauge exterior/cell calculation. They are diagnostics, not new obstacle exclusions. Broader historical or literature novelty remains **UNKNOWN**. R009 stays frozen, and R012 point-pole/full-kernel/other-color compensation is not reopened.

## 11. Reproduction and nonleading challenge

All claims here are analytic calculations. There is no numerical certificate, optimizer, truncated-mode evidence, or executable mathematical experiment.

Reproduce the first calculation by fixing (1.3), deriving (2.2) with the material normal, deriving (3.2) with the conjugated scattered field retained at infinity, and only then substituting the shape trace. Check \(iS^*\dot S\) rather than guessing the evolution sign. Integrate the **original** column equation and retain the smooth-loop area. Test it against the already frozen nodal path without altering that example.

Reproduce the second by expanding \(p^2\nabla(U/p)\), retaining both terms of (6.5), evaluating the first with the complete original wall, and estimating the second on the whole observation circle. Check the absolute-energy growth independently. On every complete cell, test the transformed weak equation with every transformed eigenfunction, or follow (7.2); do not substitute a one-mode truncation.

A fresh challenger should decide the following without being asked to agree:

1. Are the signs and factors in (3.2), (3.4), and (4.3) consistent with the stated Hankel normalization and ordinary angular measure?
2. Does the shape-dependence argument cover the stated smooth path without an interior spectral exclusion? If a stronger function-space estimate is needed, identify it exactly rather than silently assuming it.
3. Does the full \(B_2(R)\) in (6.7) tend to zero with the stated cutoff, while the unweighted energy grows as (6.8)?
4. Does (7.1) really vanish for the whole eigenspace and every cross-pairing, and does (7.4) retain hidden fluid correctly?
5. Is there any additional original-source condition in these calculations that survives the exact cell cancellation? If so, name the term and derive it. Agreement with the author is not acceptance.

**Single first open arrow retained for this B002 mechanism:** for a legitimately supplied strictly increasing path between putative equal-data original endpoints, derive an independent original-source restriction on the area in (4.2) that contradicts its actual wall cost. No such restriction is proved here. This is a route-local gap, not a claim that such paths exist for every original pair or that closing this arrow alone proves general CB2D. The different gauge route has a demonstrated false coercivity step, not an additional unexplained open lemma.

Original CB2D, N2, X2, X0, and M remain unproved here. Actual new configuration exclusions: **0**. The stage may be frozen for coordinator challenge; it does not stop the whole round, promote any canonical claim, or authorize further models or services.
