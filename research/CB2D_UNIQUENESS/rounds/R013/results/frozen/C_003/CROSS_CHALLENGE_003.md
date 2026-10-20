# R013 C_003 — second source calculations and the finite-fiber continuation test

2026-10-20. Same participating C role; `RH_MODE=RETHLAS_ONLY`. Requested native Astra/ultra; backend weights UNKNOWN. Original activation and T0 `07:40:14Z`, hard end `13:40:14Z`, remain unchanged.

**Scoped stage verdict: CHECKPOINT.** B002's displayed source identities survive this reconstruction. They are method diagnostics, not a singleton theorem. The finite original-fiber result remains an author candidate in this role; the two fresh nonauthor reviews of frozen MAIN002 are separate and have not been received or read.

FIRST_REPORT_003.md was saved before the additional arguments below. C001/C002 and all input files remain unchanged. A002 was read **only at §10, lines 386–452**, not in full. B002 and MAIN002 were read in full.

The recommendation is a checkpoint **after the pending fresh reviews**, for a mathematical reason: the executed connections retain a nonzero signed loop area, annihilate the whole weighted cell matrix, retain the exact positive stored mass, or fail to produce a strictly larger admissible material. No currently executable step among these calculations excludes a second isolated member. This is not a claim that every other method must fail, nor an operation stopping the round.

## 1. Exact problem and audit scope

Fix the original \(k>0,d\in S^1\) and \(p=e^{ikd\cdot x}\) with coefficient exactly one. An original admissible material is a bounded smooth Jordan interior with connected exterior. Its actual total field is \(U=p+s\), zero on the complete wall, with only \(s\) outgoing. Let \(\nu\) point from material to fluid and \(q=\partial_\nu U\).

We use
\[
 L=\Delta+k^2,\qquad \Phi_k=\frac i4H_0^{(1)}(k|x-y|),\qquad L\Phi_k=-\delta_y,
\]
\[
 s(r\theta)=c_k r^{-1/2}e^{ikr}F(\theta)+O(r^{-3/2}),
 \qquad c_k=\frac{e^{i\pi/4}}{\sqrt{8\pi k}},
 \qquad |c_k|^2=\frac1{8\pi k}.
 \tag{1.1}
\]
All angular integrals below use ordinary \(d\omega\), not normalized measure. Hilbert inner products are linear in the first entry.

For an equal-data pair, only the fields in the unbounded common fluid \(E\) are initially identified. The complete bounded comparison regions are \(Q_j=G_j\setminus\overline E\). Their complete cells carry the actual own-exterior \(U_j\) in the entire space
\[
 \mathcal E_k(C)=\{\xi\in H^1_0(C;\mathbb C):L\xi=0\}.
 \tag{1.2}
\]
Hidden fluid is contained in the appropriate \(Q_j\)'s and may carry different fields for the two colors. It is never cancelled pointwise here.

The full original-source, errata, boundary-order, exposed-geometry and complete-cell foundations were previously read by this same role and are identity checked in this stage. They are not falsely recorded as newly reread. All kernel tests and shape families below are mathematical forward constructions. Equality of extra physical incident columns is never assumed.

## 2. Bilinear boundary far field: sign and normalization reconstructed

Let \(w\) be an outgoing homogeneous solution in one actual exterior, with full wall trace \(b\), material-normal derivative \(g_w\), and far field \(A\). Its exterior representation is
\[
 w(x)=\int_\Gamma\big[b(y)\partial_{\nu_y}\Phi_k(x,y)
                      -\Phi_k(x,y)g_w(y)\big]\,ds_y.
 \tag{2.1}
\]
Taking the stated far-field normalization gives
\[
 A(\theta)=\int_\Gamma
       [-ik(\theta\cdot\nu)b-g_w]e^{-ik\theta\cdot y}\,ds_y.
 \tag{2.2}
\]

Let \(U_{-\theta}=p_{-\theta}+s_{-\theta}\) be the mathematically defined direct solution on this same obstacle for \(p_{-\theta}=e^{-ik\theta\cdot x}\), and \(q_{-\theta}=\partial_\nu U_{-\theta}\). The outgoing/outgoing bilinear Wronskian of \(w,s_{-\theta}\) tends to zero on a large circle. Hence
\[
 0=\int_\Gamma
 \big[b\,\partial_\nu s_{-\theta}-s_{-\theta}g_w\big]
 =\int_\Gamma\big[b\,\partial_\nu s_{-\theta}+p_{-\theta}g_w\big].
 \tag{2.3}
\]
Using \(\partial_\nu p_{-\theta}=-ik(\theta\cdot\nu)p_{-\theta}\) in (2.2) yields
\[
 \boxed{A(\theta)=\int_\Gamma b\,q_{-\theta}\,ds.}
 \tag{2.4}
\]
Thus B002 (2.2) has the correct positive sign. Equivalently, the outer integral of
\(U_{-\theta}\partial_rw-w\partial_rU_{-\theta}\)
is \(-A(\theta)\); the same material-normal wall expression is \(-\int bq_{-\theta}\).

The \(q_{-\theta}\)'s are determined by individual mathematical direct problems. They define the test kernel in (2.4). No relation between two obstacles at incident direction \(-\theta\) is inferred.

As a constant check on a circle of radius \(a\), a constant trace gives
\[
 w(r)=b\frac{H_0^{(1)}(kr)}{H_0^{(1)}(ka)},\qquad
 A=-\frac{4ib}{H_0^{(1)}(ka)}.
\]
The zero Fourier mode of \(q_{-\theta}\) is
\(-2i/(\pi aH_0^{(1)}(ka))\); multiplying by the circumference in (2.4) gives the same value. This is an exact mathematical calibration, not an additional measured experiment.

## 3. Shape dependence and the Hermitian identity

### 3.1 What path is actually assumed

B assumes a given smooth path \(D_t=\Psi_t(D_0)\), where \(\Psi_t\) are smooth ambient diffeomorphisms equal to the identity outside a common fixed ball. Write
\[
 V_t=\partial_t\Psi_t\circ\Psi_t^{-1},\qquad
 h_t=V_t\cdot\nu_t.
\]
This is a substantive path hypothesis. An outward path \(h_t>0\) is not supplied for every nonnested pair, and B does not claim it is.

The combined potential \(D_k-i\eta S_k\), with real \(\eta\ne0\), has the invertible boundary operator established in the previously read B001 direct construction, including at interior Dirichlet eigenfrequencies. Pulling this equation to a fixed parametrization of \(\Gamma_0\) gives a differentiable operator family on a fixed Hölder space.

Here is an explicit check of the diagonal issue in that assertion. Locally,
\[
 \gamma_t(s)-\gamma_t(s')
 =(s-s')A_t(s,s'),\qquad |A_t|\ge c>0.
\]
Thus
\(\log|\gamma_t(s)-\gamma_t(s')|
=\log|s-s'|+\log|A_t(s,s')|\).
The second term and its parameter derivatives are smooth. The leading double-layer numerator is quadratic in \(s-s'\), because the normal is orthogonal to the tangent at \(s'\). Its quotient by distance squared is consequently smooth. The higher two-dimensional Helmholtz terms have smooth coefficients multiplying the same weak logarithmic kernel. After a partition of unity, the pulled-back operators and their parameter derivatives therefore have uniformly controlled smooth coefficients multiplying a fixed logarithmic kernel, plus smooth kernels.

These kernel estimates give differentiability in bounded-operator norm on a fixed \(C^{m,\alpha}\) scale, \(0<\alpha<1\); the parameter Taylor remainder has the same integrable kernel bounds. Spatial derivatives can be transferred to the smooth coefficients and density by integration by parts in the fixed coordinate. Inverse differentiability follows from the resolvent identity. Smooth incident traces and boundary regularity give the needed smooth field and far-field derivatives. This expands B's given smooth-path justification; it introduces no spectral exclusion or stronger path assumption.

Differentiating the actual zero trace \(U_t(\Psi_t(y))=0\) gives
\[
 w_t:=\partial_tU_t,\qquad
 Lw_t=0,\qquad w_t|_{\Gamma_t}=-h_tq_t.
 \tag{3.1}
\]
Tangential derivatives of the total field vanish on its full zero wall, including at normal zeros. Since \(p\) is fixed, \(w_t=\partial_ts_t\) is outgoing. Differentiation of the outgoing potential, not a radiation condition on \(U_t\), supplies this fact. Formula (2.4) then gives
\[
 \dot f_t(\theta)=-\int_{\Gamma_t}h_tq_tq_{t,-\theta}\,ds.
 \tag{3.2}
\]
This is a bilinear identity, not a positive integrand at a fixed observation angle.

### 3.2 Full Hermitian outer-circle term

For a mathematical angular density \(g\), let \(U_g=H_g+s_g\), with far field \(\mathcal Fg\), and normal trace \(q_g\). Green's identity in the actual truncated exterior, with its inner normal \(-\nu\), gives
\[
 \int_\Gamma b\,\overline{q_g}
 =\lim_{R\to\infty}\int_{C_R}
 \big[w\,\partial_r\overline{U_g}
          -\overline{U_g}\,\partial_rw\big]\,ds.
 \tag{3.3}
\]
The plane-wave part equals \((A,g)\), by (2.2) integrated against \(\overline g\). The scattered part is not zero:
\[
 \begin{aligned}
 &\lim_{R\to\infty}\int_{C_R}
       (w\partial_r\overline{s_g}-\overline{s_g}\partial_rw)\,ds\\
 &\qquad=-2ik|c_k|^2\int_{S^1}A\,\overline{\mathcal Fg}\,d\theta
 =-\frac{i}{4\pi}(A,\mathcal Fg).
 \end{aligned}
 \tag{3.4}
\]
Both the sign and the factor follow from differentiating the conjugate outgoing phase as \(-ik\).

With ordinary angular measure,
\[
 S=I+\frac{i}{4\pi}\mathcal F,
 \qquad
 \boxed{\int_\Gamma b\,\overline{q_g}
 =(A,g)-\frac{i}{4\pi}(A,\mathcal Fg)=(A,Sg).}
 \tag{3.5}
\]
The coefficient in the last equality is conjugated because the inner product is linear in its first argument. This checks B002 (3.2) without guessing a time-reversal sign.

Stationary phase provides a second normalization check:
\[
 H_g(r\theta)=\sqrt{\frac{2\pi}{kr}}
 \big[e^{ikr-i\pi/4}g(\theta)+e^{-ikr+i\pi/4}g(-\theta)\big]
 +O(r^{-3/2}).
 \tag{3.6}
\]
The outgoing coefficient relative to \(c_k\) is \(-4\pi i g\). Adding \(\mathcal Fg\) yields the stated \(S\). Flux conservation and the direct problem's time-reversal bijection give unitarity on \(L^2(d\omega)\).

For a smooth \(A\) and \(g\in\mathcal D'\), use
\((A,g)=\overline{\langle g,\overline A\rangle}\); in particular \((A,\delta_d)=A(d)\).
The boundary and far-field kernels are smooth in angle and in the given path parameter. Distribution regularizations with a fixed finite-order bound therefore pass to all pairings above. The singular input remains \(\delta_d\); no \(L^2\) norm of it is used.

## 4. Generator and exact returning-column work

Applying (3.5) to the shape derivative for incident \(g\), and testing against a mathematical density \(a\), gives
\[
 (\dot{\mathcal F}_tg,S_ta)
 =-\int_{\Gamma_t}h_tq_{t,g}\overline{q_{t,a}}\,ds.
 \tag{4.1}
\]
Consequently
\[
 K_t=iS_t^*\dot S_t=-\frac1{4\pi}S_t^*\dot{\mathcal F}_t,
 \qquad
 \boxed{(K_tg,a)=\frac1{4\pi}
       \int_{\Gamma_t}h_tq_{t,g}\overline{q_{t,a}}\,ds,}
 \qquad \dot S_t=-iS_tK_t.
 \tag{4.2}
\]
This is the correct sign for B's convention. It is compatible with the circular multiplier
\[
 \lambda_n(a)=-\frac{\overline{H_n^{(1)}(ka)}}{H_n^{(1)}(ka)},
 \qquad i\overline{\lambda_n}\,\partial_a\lambda_n
 =\frac4{\pi a|H_n^{(1)}(ka)|^2}>0.
 \tag{4.3}
\]
For density \(e^{in\omega}\), the normal trace is
\(-4i\,i^ne^{in\arg y}/(aH_n^{(1)}(ka))\).
The wall integral divided by \(4\pi\) is \(8/(a|H_n^{(1)}|^2)\), equal to (4.3) times its angular norm squared \(2\pi\). No zero of \(J_n\) has been removed.

If \(h_t>0\), the diagonal form is strictly positive for every nonzero distribution \(g\). Vanishing would give \(q_{t,g}\equiv0\); the full zero Dirichlet and Neumann traces force the total field to vanish in its connected exterior. The entire \(H_g\) would then be outgoing and zero, and Herglotz injectivity gives \(g=0\). This proves strictness, not a uniform coercive estimate in a distribution norm.

For the original column \(f_t=\mathcal F_t\delta_d\), define
\(Q_t=\int_{\Gamma_t}h_t|q_t|^2\). Equation (3.5) with the actual derivative trace gives
\[
 \dot f_t(d)-\frac{i}{4\pi}(\dot f_t,f_t)=-Q_t.
 \tag{4.4}
\]
Only the endpoint original columns are assumed equal: \(f_T=f_0\). Integrating gives
\[
 \boxed{\int_0^TQ_t\,dt
 =\frac{i}{4\pi}\int_0^T(\dot f_t,f_t)\,dt.}
 \tag{4.5}
\]
The real part of the integral before multiplication by \(i\) is the zero endpoint norm difference. Its imaginary part is unconstrained by that observation.

The smooth loop
\[
 z_t=S_t\delta_d-S_0\delta_d
 =\frac{i}{4\pi}(f_t-f_0),\qquad z_0=z_T=0
\]
has
\[
 \boxed{\frac1{4\pi}\int_0^TQ_t\,dt
 =i\int_0^T(\dot z_t,z_t)\,dt.}
 \tag{4.6}
\]
If \(z=u+iv\), the right side is
\[
 \int_0^T\big[(\dot u,v)-(\dot v,u)\big]\,dt,
 \tag{4.7}
\]
with the endpoint derivative of \(\|z\|^2\) already integrated out. This is the signed area integral, with its actual orientation and factor, not a difference of endpoint norms.

The first unsupported step in an attempted exclusion is **B002 (4.5)** if asserted as a consequence: \(\int(\dot f_t,f_t)=0\). B correctly marks it unpaid rather than using it. A positive \(Q_t\) requires nonzero oriented area; it does not contradict the existence of such area.

The already read B001 nodal-oval path checks the unrestricted statement: a different singular input has a genuine returning endpoint response along an outward path, so its retained area must be nonzero. It remains a one-phase, antipodal-plus-smooth input, not an original counterexample. No equality of unmeasured columns or removal of B001's time-reversal correction is made in B002.

## 5. Plane-wave gauge: both outer terms and the exact limit

Put
\[
 v=U/p=1+p^{-1}s,\qquad a=p^2.
\]
Because \(p\) is nowhere zero, solves the same Helmholtz equation, and has \(\nabla p=ikdp\),
\[
 a\nabla v=p\nabla U-U\nabla p,\qquad
 \operatorname{div}(a\nabla v)=p\Delta U-U\Delta p=0.
 \tag{5.1}
\]
This is an actual original-input identity. No division by \(U\), \(q\), or a real phase occurs.

On the complete wall \(v=0\), so integration against \(\overline v\) on the actual truncated exterior gives
\[
 \int_{G\cap B_R}p^2|\nabla v|^2
 =\int_{C_R}p^2\overline v\,\partial_rv\,ds.
 \tag{5.2}
\]
Writing \(D_rs=\partial_rs-ik(d\cdot\theta)s\), use
\(\overline v=1+p\overline s\) and \(\partial_rv=p^{-1}D_rs\) to obtain **both** terms:
\[
 B_1(R)=\int_{C_R}pD_rs\,ds,\qquad
 B_2(R)=\int_{C_R}p^2\overline sD_rs\,ds.
 \tag{5.3}
\]

### 5.1 The full source term \(B_1\)

Bilinear Green for the two homogeneous fields \(p,s\) gives, for every sufficiently large \(R\),
\[
 \begin{aligned}
 B_1(R)
 &=\int_{C_R}(p\partial_rs-s\partial_rp)\,ds\\
 &=\int_\Gamma(p\partial_\nu s-s\partial_\nu p)\,ds\\
 &=\int_\Gamma pq\,ds=-F(-d).
 \end{aligned}
 \tag{5.4}
\]
At the wall \(s=-p\), \(\partial_\nu s=q-\partial_\nu p\), so the two plane derivative terms cancel exactly. Outgoingness never made \(B_1\) zero. Here \(-d\) is an **observation direction of the given original column**.

### 5.2 The oscillatory source term \(B_2\)

The differentiated outgoing expansion gives, uniformly in angle,
\[
 D_rs=ik(1-d\cdot\theta)c_kR^{-1/2}e^{ikR}F(\theta)
 +O(R^{-3/2}).
\]
Hence
\[
 B_2(R)=\frac{i}{8\pi}\int_{S^1}
 e^{2ikR\,d\cdot\theta}(1-d\cdot\theta)|F(\theta)|^2\,d\theta
 +O(R^{-1}).
 \tag{5.5}
\]
The coefficient is \(ik|c_k|^2=i/(8\pi)\). This term is generally nonzero at finite \(R\).

For a direct limit estimate, let \(d\cdot\theta=\cos t\) and denote the smooth amplitude by \(A(t)\). Remove intervals of width \(\epsilon=R^{-1/2}\) about \(0,\pi\); their integrals are \(O(\epsilon)\). On the remainder,
\[
 e^{2ikR\cos t}
 =\frac{1}{-2ikR\sin t}\frac{d}{dt}e^{2ikR\cos t}.
\]
Integration by parts gives boundary terms \(O((R\epsilon)^{-1})\). The differentiated amplitude is bounded by a constant times
\(|\sin t|^{-1}+|\sin t|^{-2}\), whose integrals on the remainder are respectively \(O(|\log\epsilon|)\) and \(O(\epsilon^{-1})\). Therefore
\[
 |B_2(R)|\le C\big[\epsilon+(R\epsilon)^{-1}
                 +R^{-1}|\log\epsilon|+R^{-1}\big]
 =O(R^{-1/2}).
 \tag{5.6}
\]
No vanishing of \(F\) at either stationary direction is assumed.

Combining (5.2)–(5.6) proves B002's exact circular-exhaustion limit
\[
 \boxed{\lim_{R\to\infty}
   \int_{G\cap B_R}p^2|\nabla(U/p)|^2=-F(-d).}
 \tag{5.7}
\]

### 5.3 The unweighted energy is a different, divergent object

The full gradient satisfies
\[
 \nabla v=p^{-1}ik(\theta-d)c_k r^{-1/2}e^{ikr}F(\theta)
 +O(r^{-3/2}).
\]
Squaring gives the leading \(r^{-1}\) density and an \(O(r^{-2})\) remainder. Integrating in polar coordinates outside a fixed ball yields
\[
 \boxed{\int_{G\cap B_R}|\nabla v|^2=C_D R+O(\log R),}
\]
\[
 C_D=\frac{k}{8\pi}\int_{S^1}|\theta-d|^2|F(\theta)|^2\,d\theta
 =\frac{k}{4\pi}\int_{S^1}(1-d\cdot\theta)|F(\theta)|^2\,d\theta>0.
 \tag{5.8}
\]
The original nonempty obstacle has \(F\not\equiv0\): otherwise its scattered field vanishes and its zero wall would force \(p=0\). A nonzero smooth \(F\) cannot be supported solely at \(\theta=d\), so \(C_D>0\).

Since \(|p^2|=1\), (5.8) also proves that the integral in (5.7) is not absolutely convergent. The circular exhaustion and the oscillatory weight cannot be replaced by an unsigned positive integral.

## 6. Every complex cell cross-pairing, and the positive replacement

### 6.1 The weighted matrix is exactly zero

For \(\xi,\eta\in\mathcal E_k(C)\), smooth multiplication by \(p^{-1}\) preserves \(H^1_0(C)\). The weak version of (5.1) for \(\xi\), tested against \(\overline{\eta/p}\), gives
\[
 \boxed{\mathfrak b_C(\xi,\eta)=
 \int_Cp^2\nabla(\xi/p)\cdot\overline{\nabla(\eta/p)}=0.}
 \tag{6.1}
\]
The form is sesquilinear with a complex coefficient; it is not a positive Hermitian energy.

For an independent algebraic check, let
\[
 M=\int_Cp^2\xi\overline\eta,\quad
 X=\int_Cp^2\overline\eta\,d\cdot\nabla\xi,\quad
 Y=\int_Cp^2\xi\,d\cdot\nabla\overline\eta.
\]
Expansion gives
\[
 \mathfrak b_C
 =\int_Cp^2\nabla\xi\cdot\nabla\overline\eta+k^2M+ik(X-Y).
\]
The weak eigenfunction equation tested with \(p^2\overline\eta\) gives the first integral as \(k^2M-2ikX\). Integration by parts with zero trace gives \(X+Y=-2ikM\). Therefore
\[
 \mathfrak b_C=2k^2M-ik(X+Y)
 =2k^2M+(-ik)(-2ik)M=0.
 \tag{6.2}
\]
The product of the two minus imaginary factors is \(-2k^2\), not \(+2k^2\). All integrations are justified by \(H^1_0\) approximation and bounded smooth multipliers on the bounded cell.

This proves every matrix entry in a full complex eigenbasis, not just one diagonal value or one actual phase. In fact the divergence test permits any \(H^1_0\) test in the second slot after the same multiplication. Polarization cannot recover an omitted positive term.

B002 (7.5), if asserted, is the first **false coercivity step**:
\(\mathfrak b_C(\xi,\xi)=0\Rightarrow\xi=0\).
A nonzero Dirichlet eigenfunction has \(\mathfrak b_C(\xi,\xi)=0\), whereas
\(\|\nabla(\xi/p)\|_2^2>0\); zero gradient and zero trace would force \(\xi=0\).
This is an eigenfunction test of a general implication, not an original same-data obstacle construction.

### 6.2 Full positive mass form

Let \(x_d=d\cdot x\). Multiplication by \(x_d\) preserves \(H^1_0(C)\), and
\[
 L(x_d\xi)=2d\cdot\nabla\xi.
\]
Testing this weak equation with \(\overline\eta\), and testing \(L\overline\eta=0\) with \(x_d\xi\), gives
\[
 2\int_C\overline\eta\,d\cdot\nabla\xi=0.
 \tag{6.3}
\]
Equivalently both evaluations are the same symmetric weak Dirichlet form, one zero. Interchanging and conjugating gives \(\int_C\xi\,d\cdot\nabla\overline\eta=0\).

Expanding the **unweighted** transformed gradients now yields
\[
 \begin{aligned}
 \int_C\nabla(\xi/p)\cdot\overline{\nabla(\eta/p)}
 &=\int_C\nabla\xi\cdot\nabla\overline\eta
   +k^2\int_C\xi\overline\eta\\
 &\quad+ik\int_C
       (\overline\eta\,d\cdot\nabla\xi-\xi\,d\cdot\nabla\overline\eta)\\
 &=\boxed{2k^2\int_C\xi\overline\eta.}
 \end{aligned}
 \tag{6.4}
\]
Thus on an \(L^2\)-orthonormal full eigenbasis the weighted matrix is zero and the unweighted matrix is \(2k^2 I\). There is no simplicity or nonresonance assumption.

### 6.3 Complete-cell separation and hidden fluid

For each color separately, (6.1) gives
\[
 \int_Cp^2|\nabla(U_j/p)|^2=0
 \quad(C\subset Q_j).
\]
For \(R\) enclosing every complete bounded cell, the finite-domain decomposition consequently gives
\[
 \int_{G_j\cap B_R}p^2|\nabla(U_j/p)|^2
 =\int_{E\cap B_R}p^2|\nabla(U_E/p)|^2.
 \tag{6.5}
\]
Every bounded cell integral is absolutely finite before the unbounded limit is taken. The only identified integrand is the one in \(E\). In overlapping hidden fluid, the two actual fields may differ; their contributions disappear only as parts of their **separate complete cell integrals**, never by pointwise cross-color cancellation. This is B's legitimate separation.

Taking the circular limit in (6.5) returns the already supplied equality \(F_1(-d)=F_2(-d)\). There is no new source constraint left over.

For the positive unweighted energies \(\mathscr E_j(R)=\int_{G_j\cap B_R}|\nabla(U_j/p)|^2\), equation (6.4) instead yields
\[
 \boxed{\mathscr E_1(R)-\mathscr E_2(R)
 =2k^2\left[
   \sum_{C\subset Q_1}\|U_1\|_{L^2(C)}^2
   -\sum_{C\subset Q_2}\|U_2\|_{L^2(C)}^2\right].}
 \tag{6.6}
\]
This finite difference is exactly constant for all sufficiently large \(R\), because the exterior fields agree outside the fixed comparison region. Equal asymptotic divergence coefficients do not make that constant zero.

In strict nesting \(K_1\subset D_2\), it is
\[
 \mathscr E_1(R)-\mathscr E_2(R)
 =2k^2\int_{D_2\setminus K_1}|U_1|^2>0.
 \tag{6.7}
\]
The annular field is nonzero by own-exterior continuation. Hidden masses in a nonnested pair remain signed by color in (6.6); no global sign is manufactured for their difference.

## 7. Additional exact connection: the positive gauge offset is the old wall dilation difference

**NEW PARTICIPATING-ROLE PROOF — a diagnostic cross-connection, requiring separate checking if made load-bearing.** This is not a new configuration exclusion or an independent acceptance of a previous C proof.

Define the real symmetric Helmholtz stress of the actual complex field by
\[
 T[U]=\operatorname{Re}(\nabla U\otimes\nabla\overline U)
 -\frac12(|\nabla U|^2-k^2|U|^2)I.
 \tag{7.1}
\]
Direct differentiation using \(LU=0\) gives \(\operatorname{div}T=0\). In two dimensions,
\(\operatorname{tr}T=k^2|U|^2\).
For \(X=x-o\), integration of \(\operatorname{div}(TX)\) on the actual exterior truncated by a common physical circle gives
\[
 k^2\int_{G_j\cap B_R}|U_j|^2
 =\int_{C_R}X\cdot T[U_j]n
 -\frac12\int_{\Gamma_j}(X\cdot\nu_j)|q_j|^2.
 \tag{7.2}
\]
At the full zero wall, \(\nabla U_j=q_j\nu_j\), so \(T\nu_j=\tfrac12|q_j|^2\nu_j\). This remains true at normal zeros. The minus sign in (7.2) is the fluid's inner normal.

Put
\[
 M_j(o)=\int_{\Gamma_j}(X\cdot\nu_j)|q_j|^2.
\]
For equal original far fields, the full fields and their derivatives agree on the outer circle. Subtracting (7.2) gives
\[
 M_2(o)-M_1(o)
 =2k^2\left[
  \sum_{C\subset Q_1}\|U_1\|_{L^2(C)}^2
  -\sum_{C\subset Q_2}\|U_2\|_{L^2(C)}^2\right].
 \tag{7.3}
\]
Only \(E\) was cancelled. This reproduces the exact R012 C002 §3.1 (3.8)–(3.10) storage relation, including its X2 hidden-fluid limitation. The full predecessor was read in C002; its lines 197–241 were selectively checked again here.

Combining with B's independently reconstructed (6.6) yields
\[
 \boxed{\mathscr E_1(R)-\mathscr E_2(R)=M_2(o)-M_1(o).}
 \tag{7.4}
\]
This is the concrete connection between the positive gauge replacement and the already frozen dilation budget. It does not supply an equality \(M_1=M_2\), an upper bound against the positive annular mass, or an extra source constraint. In strict nesting both sides are the same strictly positive storage. In the nonnested case both retain the same color-signed masses.

Thus even identifying the finite gauge offset with a full-wall quantity leaves exactly the old paid residual. Calling equal exterior asymptotics equal “renormalized energy” would erase (7.4), not prove it zero. No new frequency derivative, full DtN map, or auxiliary physical input enters this calculation.

## 8. MAIN002 outer-loop source test and A002 maximal filling

### 8.1 Conditional realization of an outer zero wall

Suppose the actual \(U_0\) of an original \(D_0\) has a full smooth Jordan zero loop \(\Sigma\) in its own exterior, with \(K_0\subset D_\Sigma\). This is a conditional hypothesis, not an assertion that such a loop exists.

Restriction of \(U_0=p+s_0\) to \(G_\Sigma\) satisfies the complete zero wall condition and the same original radiation problem. Exterior uniqueness gives
\[
 U_{D_\Sigma}=U_0|_{G_\Sigma},\quad
 F_{D_\Sigma}=F_{D_0},\quad
 q_\Sigma=\partial_{\nu_\Sigma}U_0 .
 \tag{8.1}
\]
Thus the density is determined by the original field. MAIN002 correctly pays this conditional realization before asking whether the source equations exclude the loop.

Let \(A_\Sigma=D_\Sigma\setminus K_0\), \(v=U_0|_{A_\Sigma}\), and \(\widetilde v\) its zero extension. Since \(v\in H^1_0(A_\Sigma)\),
\[
 L\widetilde v=-\partial_{n_A}v\,\delta_{\partial A_\Sigma}
 =q_0\delta_{\Gamma_0}-q_\Sigma\delta_\Sigma=:\mu.
 \tag{8.2}
\]
The annular normals are \(-\nu_0\) and \(+\nu_\Sigma\). There are no omitted normal jumps. Since \(L\Phi=-\delta\),
\[
 \widetilde v=-S\mu
 =S_\Sigma q_\Sigma-S_{\Gamma_0}q_0 .
 \tag{8.3}
\]
Indeed \(\widetilde v+S\mu\) is an entire outgoing homogeneous field, hence zero. Equivalently use the two full zero-extension formulas \(W_j=p-S_jq_j\).

The exact domain-wise result is
\[
 S_\Sigma q_\Sigma-S_{\Gamma_0}q_0
 =\begin{cases}
 U_0,&x\in A_\Sigma,\\
 0,&x\in D_0\ \text{or}\ G_\Sigma.
 \end{cases}
 \tag{8.4}
\]
Both wall value traces are zero; their normal jumps are exactly (8.2). The entire Hankel potential, including its regular and logarithmic parts, is used.

If \(\phi\) is smooth near the closed annulus, distributional integration gives
\[
 \int_{\Gamma_0}q_0\phi-\int_\Sigma q_\Sigma\phi
 =\int_{A_\Sigma}U_0L\phi .
 \tag{8.5}
\]
One may multiply \(\phi\) by a compact cutoff equal to one near the annulus to make this a literal compact-test formula. For homogeneous \(\phi\), the two full source moments are equal, not individually zero. In particular,
\[
 \int_{\Gamma_0}q_0\overline p
 =\int_\Sigma q_\Sigma\overline p=-F(d),
 \qquad \operatorname{Im}F(d)=\frac{\|F\|_2^2}{8\pi}>0 .
 \tag{8.6}
\]
They are the same nonzero quantity. With \(\phi=\overline p\,h\),
\[
 L(\overline p\,h)=\overline p(\Delta h-2ikd\cdot\nabla h).
 \tag{8.7}
\]
For \(h=(x-o)\cdot d\), the volume term is
\(-2ik\int_{A_\Sigma}U_0\overline p\), with no supplied sign or vanishing. With \(ph\), the drift sign changes but the forcing remains.

**First unsupported continuation:** equality of the layer potentials outside \(\Sigma\) is propagated through their nonzero source wall, or all the homogeneous test moments are taken to force \(\widetilde v=0\). Equation (8.4) displays the exact retained nonzero annular field. Nonradiating compact Dirichlet-eigenfunction sources satisfy those moments. Deleting them deletes the full resonant kernel.

This is the correct scope of MAIN002 §9 and coordinator 005 §3. The source test closes as a compatible conditional identity; it does not close uniqueness. Inward loops are different because the old field is not initially defined throughout their new exterior, which includes old material.

### 8.2 A002 §10: all sources in maximal-envelope filling

Assume the finite-fiber candidate is correct and choose an area-maximal original member. For a distinct rival let \(E\) be the common unbounded fluid and \(\Omega=\mathbb R^2\setminus\overline E\) the filled envelope. On each complete cell \(C\subset Q_j\), put
\[
 v_C=U_j|_C,\quad b_C=\partial_{n_C}v_C,\quad Y_C=1_Cv_C.
\]
The zero extension satisfies
\[
 LY_C=-b_C\delta_{\partial C}
 \tag{8.8}
\]
in the full weak-conormal sense. The proof is
\(\int_Cv_CL\phi=-\langle b_C,\phi|_{\partial C}\rangle\);
the full zero trace removes the other Green term. It neither cuts an abstract conormal by an arc indicator nor creates a separate vertex atom.

Filling all cells of one color gives the exact distribution
\[
 W_*=W_j-\sum_{C\subset Q_j}Y_C,\qquad
 LW_*=q_j\delta_{\Gamma_j}+\sum_Cb_C\delta_{\partial C}
 =q_*\delta_{\partial\Omega}.
 \tag{8.9}
\]
On own buried arcs \(n_C=-\nu_j\), \(b_C=-q_j\), so their original sources cancel. On other-wall exposed arcs \(n_C=\nu_*\), \(b_C=q_*\), giving the envelope source. Own exposed arcs remain. Hidden-fluid portions are filled separately in each color; their two actual fields have not been identified.

The resulting exterior field and complete source have the same original far field:
\[
 W_*=p-S_{\partial\Omega}q_*,\qquad
 F(\theta)=-\int_{\partial\Omega}e^{-ik\theta\cdot y}q_*(y)\,ds_y.
 \tag{8.10}
\]
This is a source-preserving operation on the filled comparison geometry, not proof that \(\Omega\) is an original admissible member.

For a noncontained rival, the envelope has strictly larger area, because the rival contributes an open region outside the reference closure. But exposed transverse crossings give distinct tangent directions; switching colors there gives a corner. The actual vanishing of both \(q_j\)'s at a vertex does not change the angle. A \(C^\infty\) wall cannot make that switch between distinct tangent lines.

Rounding would move the wall off the demonstrated zero arcs. Smallness of a field or of a resulting far-field change is not exact zero trace or exact equality of the original column. Neither local isolation nor finite ambiguity upgrades approximate equality at such a nonadmissible limit to exact equality.

For a strictly nested rival inside the maximal member, filling the annulus merely returns that maximal member; there is no strict enlargement at all.

Therefore A002's identified first unsupported line is exact:

> Every distinct rival of a maximal fiber member produces by filling a strictly larger **original smooth admissible** same-data member.

For nonnested rivals, admissibility is missing; for nested rivals, strict enlargement fails. Allowing cornered obstacles would enlarge the class, and maximality within the original class would no longer apply. This does not prove all other surgeries impossible; it defeats this particular executed bridge.

## 9. Independent test of the keep/drop decision

### 9.1 Finiteness does not remove the returning-loop area

Even if MAIN002's theorem survives the pending reviews, it says a given original far field has finitely many admissible realizations. Along a given path with distinct same-data endpoints, those endpoints can simply be two isolated preimages. The theorem does not say the intervening columns are equal, nor identify the path's oriented area.

**NEW PARTICIPATING-ROLE PROOF — narrow logical countertest only.** For a nonzero smooth angular function \(w\), consider the smooth function-space loop
\[
 z_t=r(e^{-it}-1)w,\qquad 0\le t\le2\pi.
\]
It has only the two endpoint preimages of zero and one preimage of every other point on its image, while
\[
 i\int_0^{2\pi}(\dot z_t,z_t)\,dt
 =2\pi r^2\|w\|_2^2>0.
 \tag{9.1}
\]
Indeed \((\dot z_t,z_t)=-ir^2(1-e^{-it})\|w\|^2\), whose integral is \(-2\pi i r^2\|w\|^2\). Thus finite preimages and local nonconstant motion do not force the area term to vanish.

No obstacle, scattering matrix, physical input, or realization is asserted for this elementary loop. It tests only the proposed topological inference from finite fibers to zero signed area. B's original-source formula remains (4.5); a missing obstacle-specific restriction on that area has not been supplied.

Strict positivity of the source form along an outward path also does not manufacture a uniform lower bound on the size of a far-field excursion or a competing upper bound on its signed area. In particular no inverse estimate is inferred from a positive but smoothing form. B correctly stops at that exact interface.

### 9.2 Translation does not generate a same-data orbit

B's exact covariance preserves the coefficient-one incident field:
\[
 U_{D+b}(x)=e^{ikd\cdot b}U_D(x-b),\qquad
 F_{D+b}(\theta)=e^{ik(d-\theta)\cdot b}F_D(\theta).
 \tag{9.2}
\]
It is therefore a legitimate original-source phase test. At observation \(-d\), it rotates the value by \(e^{2ikd\cdot b}\). B's full small-disk Bessel estimates establish a nonzero backscatter value for some legal original materials; this defeats a universal real or imaginary sign for (5.7). It does not exhibit same-data translated materials.

The all-mode bound in that check can be made explicit. For \(0<z\le z_0\), the power series gives \(|J_n(z)|\le C(z/2)^n/n!\). In the integer \(Y_n\) series, \(n\ge1\), the finite inverse-power sum has coefficients of one sign and magnitude at least \((n-1)!(2/z)^n/\pi\). The remaining logarithmic and infinite-series terms, divided by this leading magnitude, are bounded by
\[
 C(1+|\log z|+n)\,
       \frac{(z/2)^{2n}}{n!(n-1)!}
 \le C' z^2(1+|\log z|)
\]
uniformly in \(n\ge1\); the factorial denominator controls the factor \(n\). Choose one sufficiently small \(z_0\) to make this at most \(1/2\). Thus
\(|H_n^{(1)}(z)|\ge c(n-1)!(2/z)^n\), and the full sum of the nonzero modes \(J_n/H_n^{(1)}\), including negative \(n\), is \(O(z^2)\). The zero mode has magnitude comparable to \(1/|\log z|\), so it cannot be cancelled by that tail. This verifies the nonvacuity of B's phase test without a finite-mode approximation.

**NEW PARTICIPATING-ROLE PROOF — exact narrow orbit check.** If \(F_{D+b}=F_D\), then on an open angular arc where the nonzero smooth \(F_D\) is nonzero,
\[
 e^{ik(d-\theta)\cdot b}=1.
\]
The continuous real phase is a constant multiple of \(2\pi\) on that arc. Differentiating in its angular parameter gives \(\theta^\perp\cdot b=0\) throughout an open arc, hence \(b=0\). Thus a nontrivial translation cannot supply an infinite same-data orbit from one original member.

This elementary subclass check is not a new general uniqueness mechanism or priority claim. It gives a precise reason the translation test cannot turn a hypothetical second member into infinitely many members. No translated obstacle was optimized or physically measured.

### 9.3 No surviving scalar or operation among the executed connections

The checks give the following concrete alternatives:

| Attempted connection | Exact retained object | Why finite ambiguity adds no contradiction here |
|---|---|---|
| Original shape path plus positive source work | \(i\int(\dot z,z)\), with the sign in (4.6) | A finite number of returning preimages does not make loop area zero. |
| Plane-wave gauge with complex weight | Zero matrix \(\mathfrak b_C\) on the full complex kernel | There is no unused diagonal or cross-pairing to polarize into a sign. |
| Positive gauge replacement | \(2k^2\) times complete cell masses, equivalently \(M_2-M_1\) | This is the old exact storage; no opposing source bound appears. |
| Complete outer-loop source potential | \(U_0\,1_{A_\Sigma}\) and its two full wall jumps | Homogeneous test moments are compatible with a nonzero resonant annular field. |
| Maximal-envelope filling | Same exterior data on a cornered envelope, or the original outer member | No strictly larger original smooth member is produced in all cases. |
| Translation covariance | Nonconstant directional phase except at zero translation | No nontrivial same-data orbit is generated. |

For a single strict nested pair, the annular lower area bound \(\pi/k^2\) is compatible with any sufficiently large reference area. It excludes arbitrarily many disjoint annuli in a fixed bounded material, not one annulus. This is exactly the limited use recorded in coordinator 005.

No overlooked concrete term was found that supplies a singleton exclusion. The new identity (7.4) and the two narrow tests (9.1)–(9.2) strengthen the failure diagnosis rather than repairing it. They are new participating-role arguments, not independently accepted results.

## 10. Scoped verdicts, first unsupported lines, and recommendation

In this table, PROVED means the specified formula or diagnostic is reconstructed here under its stated hypotheses. It is not project acceptance, a full-branch review, or a whole-problem verification.

| Claim or attempted implication | Scoped verdict | Exact evidence / first unsupported line |
|---|---|---|
| Bilinear far-field trace identity with ordinary angular measure | PROVED | (2.1)–(2.4), with the full outgoing/outgoing Green term. |
| Hermitian trace identity | PROVED | (3.3)–(3.5), retaining \(-i(A,\mathcal Fg)/(4\pi)\) at infinity. |
| Smooth-path derivative under B's stated diffeomorphism hypothesis | PROVED | §3.1; no interior nonresonance or arbitrary monotone-path existence asserted. |
| \(iS^*\dot S\), its sign and full source form | PROVED | (4.1)–(4.3), including distribution pairings and circular normalization. |
| Exact original-column returning-loop identity | PROVED | (4.4)–(4.7). The next step “endpoint equality makes its signed area zero” is unsupported. |
| Finite preimages force zero loop area | REFUTED | New narrow function-space calculation (9.1), with no obstacle realization claim. |
| Gauge divergence equation, both circle terms and limit \(-F(-d)\) | PROVED | (5.1)–(5.7). \(-d\) is an observation direction. |
| Positive unweighted exterior energy is finite or equals that limit | REFUTED | Exact positive linear divergence (5.8). |
| Whole complex weighted cell form, including cross-pairings, vanishes | PROVED | Weak test and explicit cancellation (6.1)–(6.2). |
| Its zero value forces a kernel vector to vanish | REFUTED | Any nonzero Dirichlet kernel vector; B002 (7.5) is the false general coercivity line. |
| Positive replacement equals full \(2k^2\) mass form | PROVED | Weak commutator calculation (6.3)–(6.4). |
| Hidden-fluid separation and finite stored-mass difference | PROVED | (6.5)–(6.7); own-color complete cells only. |
| Gauge finite offset equals dilation-moment difference | PROVED | NEW PARTICIPATING-ROLE PROOF (7.1)–(7.4); no new source exclusion. |
| MAIN002 conditional outer-loop realization and source identities | PROVED | (8.1)–(8.7). The unsupported step would remove the annular field or cross a nonzero source wall. |
| A002 §10 filling automatically contradicts maximality | CHECKPOINT | Complete source bookkeeping is valid; admissibility is missing in nonnesting and strict enlargement fails in nesting. |
| Finite original fiber implies singleton using these calculations | CHECKPOINT | No supplied inequality or legal iteration excludes the second member. |
| Frozen MAIN002 partial finite-fiber theorem independently accepted by this role | CHECKPOINT | This role is a participant; fresh reviews have not been read. |
| Full M/N2/X2/X0/CB2D | CHECKPOINT | Unproved; no new accepted individual-pair exclusion. |

No critical error was found in B's asserted formulas or in the specified source/surgery diagnostics. The failed uniqueness implications are already kept out of their asserted conclusions. Consequently this challenge requires no correction to B002 or MAIN002 and no alteration of the frozen finite-fiber proof. The additional calculations in §§7 and 9 do not repair or certify that partial theorem.

**One nonleading recommendation:** checkpoint this executed research package after the pending fresh reviews resolve the exact frozen MAIN002 partial theorem. The mathematical basis is the explicit list of retained terms above, not author return, elapsed time, quota, or review delay. Advancing the same shape/gauge/source/filling formulas without a concrete new original-source restriction would repeat a demonstrated cancellation or the old storage budget. No broad invented lemma is offered as a next task.

This recommendation does not operate round controls, declare the main stopped, or prejudge the fresh review findings. A concrete error exposed by those reviews remains a concrete repair obligation for its actual author. No report from either fresh reviewer was used to form this recommendation.

**Exactly one first open arrow toward the original target:**
\[
 \text{original fixed unit-plane-wave constraints, even with finite ambiguity}
 \quad\Longrightarrow\quad
 \text{no second isolated original admissible member}.
 \tag{OPEN}
\]
For nesting the retained object is the nonzero full annular field; for nonnesting the complete original walls, both colors and hidden fluid remain. No auxiliary physical incidence, free actual density, deletion of normal zeros or resonance modes, or same-data perturbation is supplied.

## 11. Reproducibility and reading boundary

Reproduce the source calculations by:

1. Deriving (2.2) from the full \((i/4)H_0^{(1)}\) potential, then (2.4) by outgoing/outgoing Green.
2. Deriving the conjugated-scattered outer term before inserting the shape trace; only then compute \(iS^*\dot S\) and its negative evolution sign.
3. Integrating only the original column and retaining the full complex inner product, rather than its endpoint norm derivative.
4. Expanding \(p^2\nabla(U/p)\), evaluating \(B_1\) from the full original wall, and estimating \(B_2\) at both stationary directions.
5. Checking every \((\xi,\eta)\) entry of the complex and positive cell forms, then decomposing each own exterior separately into \(E\) and its complete cells.
6. Checking the actual material/annular normals in (7.2) and (8.2), and the source cancellation in (8.9), before any global continuation or maximality inference.

All mathematical calculations are analytic. There is no optimization, numerical certificate, truncated-mode proof, or formal verification. Artifact checks certify bytes and read/freeze bindings only.

READ_LEDGER_003.md records the full B/MAIN reading, the limited A §10 reading, the prior foundations reused by identity check, and the selective R012 formula reread. Coordinator 006 is a dated transcription erratum to the already frozen nonoriginal-input diagnostic; it creates no new input or source result. The C001 plus-sign errata remain exactly where C002 recorded them.

Only new 003 files under results/R013_C are written. No earlier C artifact, memory store, shared control, service, permission, Git state, or Goal is changed. No model, theorem-search/memory retry, external retrieval, fresh-review report, or whole-problem verifier is invoked in this stage.
