# R014 R — actual real control, the adjoint, and the complete planar tail

Verdict: **CHECKPOINT**.

RH_MODE=RETHLAS_ONLY. MODE=TERMINAL_DUAL_TRACK. Role: active nonleading mathematical challenger, with AUTHOR/PARTICIPATING evidence for the calculations below. This is not final independent acceptance, a replacement main, or a terminal proof.

Problem: `cb2d/CB2D-R001-20261016`. Activation: `CB2D-R014-20261020T150352Z-e3558c10`. Hard deadline: 2026-10-20 21:03:52 UTC. Requested model policy: Astra/ultra; actual backend weights UNKNOWN. History visibility: the supplied targeted packet; no P/C drafts were received before this draft.

The original fixed \(k>0,d\in S^1,p(x)=e^{ikd\cdot x}\), coefficient one, all walls and both phases remain unchanged. The results below concern a strictly enclosing trial wall and explicit calibration families. They do not reduce the original admissible class to those families.

## 1. Outcome and exact status

There is a concrete actual-rhs obstruction, stronger than a warning about compact operators:

> Hold a separated enclosing trial wall \(\Sigma\) fixed. If its actual residual \(T=U_D|_\Sigma\) is nonzero, no **real inner shape Euler derivative** can cancel the entire residual exactly: \(W_h|_\Sigma=-T\) is impossible.

The obstructing adjoint density is
\[
 \phi_0=i(b-\Lambda_{\rm in}T),\qquad
 \Re(T,\phi_0)_\Sigma
 =-\frac{\|F_D-F_\Sigma\|_{L^2(S^1,d\theta)}^2}{8\pi}<0.       \tag{1.1}
\]
Here \(b=\partial_{\nu_\Sigma}U_D\), and \(\Lambda_{\rm in}\) is the incoming exterior DtN on \(\Sigma\), the adjoint of the outgoing DtN. This is an auxiliary mathematical operator, not another physical illumination.

When the trial wall also moves, this calculation gives a necessary equation for its **real** displacement:
\[
 \int_\Sigma g\,\Im\!\left(b\,\overline{\Lambda_{\rm in}T}\right)\,ds
 =-\frac{\|F_D-F_\Sigma\|^2}{8\pi}.                         \tag{1.2}
\]
It does not prove that joint correction is impossible. A projected nonlinear method can also respect the curved compatibility constraint; (1.1) does not prohibit such a method.

All annular Dirichlet-kernel residual moments, in contrast, are already zero by the existing PDE. The distinction is derived below without deleting a resonance.

U: no complete uniqueness proof. B: no original counterpair. N: no certified non-diagonal near root. P: no complete general N2/X2 branch exclusion or accepted new original-pair exclusion. D: the exact adjoint/control calculation, disk all-mode tests, and scoped source/transfer tests below. FINITE_FIBER remains the old R013 result, with its old evidence scope.

## 2. Notation, domain, and dependencies

Let \(D\) be an original legal material, \(\Gamma=\partial D\). Let \(\Sigma\) be a smooth embedded Jordan curve whose interior \(D_\Sigma\) strictly contains \(\overline D\), with positive separation. Set
\[
 A=D_\Sigma\setminus\overline D,\quad
 L=\Delta+k^2,\quad U=U_D,\quad
 q=\partial_{\nu_D}U,\quad T=U|_\Sigma,\quad
 b=\partial_{\nu_\Sigma}U.
\]
Normals point from the corresponding material into its exterior. The annular outward normal is \(-\nu_D\) on \(\Gamma\), \(+\nu_\Sigma\) on \(\Sigma\). We use
\[
 (u,v)_C=\int_Cu\overline v\,ds,\quad
 \Phi_k(x,y)=\frac i4 H_0^{(1)}(k|x-y|),\quad L\Phi_k=-\delta_y,
\]
\[
 s(r\theta)=c_k r^{-1/2}e^{ikr}F(\theta)+O(r^{-3/2}),
 \qquad c_k=\frac{e^{i\pi/4}}{\sqrt{8\pi k}}.               \tag{2.1}
\]

Let \(P_D^+f\) be the outgoing solution with trace \(f\) on \(\Gamma\); let
\[
 E f=(P_D^+f)|_\Sigma,\qquad {\cal A}h=E(-hq).
\]
Let \(\Lambda=\Lambda_\Sigma^+\) be the outgoing exterior DtN on \(\Sigma\), and let \(\Lambda^-=\Lambda_\Sigma^-\) be its incoming counterpart. On smooth data Green's identity gives \(\Lambda^*=\Lambda^-\). All formulas first use smooth functions, then the usual trace/dual pairings where appropriate. No bounded \(L^2\)-DtN operator is asserted.

Dependencies actually used:

* The original exterior Dirichlet problem, its smooth boundary regularity, outgoing/incoming uniqueness, and unique continuation.
* Green's identity with the stated normals; outgoing Hankel normalization (2.1).
* Classical shape differentiability in a fixed smooth normal-graph chart, justified in §3.
* Explicit Bessel ODE, Wronskian and series calculations for §9. Exact primary locators are given there. No external uniqueness theorem, C023/R013 finiteness proof, or C095 inverse is used as a carrying premise.

The full original nonnested/hidden-fluid comparison is not modeled by this annulus. No equality across a hidden common-fluid component is inferred.

## 3. The actual derivative and the phase equation, including zero normals

### Statement and hypotheses

Use real smooth normal graph velocities \(h\) on \(\Gamma\), \(g\) on \(\Sigma\). Choose their small graph neighborhoods with uniform positive separation and embeddedness. Keep \(p,k,d\) fixed. In these charts the Euler derivative of the actual total field is
\[
 LW_h=0\text{ in }G_D,\quad W_h|_\Gamma=-hq,\quad
 W_h\text{ outgoing},                                     \tag{3.1}
\]
and the moving evaluation trace has derivative
\[
 D T[h,g]={\cal A}h+gb.                                   \tag{3.2}
\]

### Derivation

Extend \(h\nu_D\) smoothly into a compact collar disjoint from \(\Sigma\), and use the induced diffeomorphism to pull the exterior problem back to a fixed domain. The incident wave is fixed, so its Euler derivative is zero. Differentiating the interior PDE gives \(LW_h=0\) away from the moving boundary. Differentiating
\(U_t(x+t h(x)\nu_D(x)+O(t^2))=0\) gives
\(W_h+h\partial_{\nu_D}U=0\).
The diffeomorphism is the identity near infinity, so the derivative of the scattered part remains outgoing.

The local differentiability can be obtained from the actual combined-potential equation \((\frac12I+K-i\eta S)\sigma=-p\), \(\eta>0\), pulled back to the fixed smooth curve. The logarithmic single-layer kernel and the smooth-curve double-layer kernel have differentiable pullbacks in the usual sufficiently high Hölder/Sobolev graph norms. The fixed inverse exists at every real \(k>0\): a homogeneous exterior trace gives a zero outgoing field; the interior jump field has the dissipative impedance condition, whose imaginary Green identity forces zero trace and then zero Cauchy data. Fredholm index zero supplies the inverse. Perturbing this fixed inverse gives differentiability. This argument uses the exterior combined field, not an inverse of the annular Dirichlet problem. Annular or interior resonances therefore do not invalidate (3.1).

Finally evaluate \(U_t\) at \(x+t g\nu_\Sigma\). The chain rule adds \(g b\), proving (3.2). These are normal-graph coordinates. A tangential reparametrization would add its transport term on a nonzero residual; it is not silently discarded.

For the full first-order cancellation, put \(V=T+{\cal A}h\). At \(b\ne0\),
\[
 V+gb=0,\quad g\in\mathbb R
 \quad\Longleftrightarrow\quad
 \Im(V\bar b)=0,\quad
 g=-\frac{\Re(V\bar b)}{|b|^2}.                            \tag{3.3}
\]
Thus the projected real operator is
\[
 L_\perp h=\Im[({\cal A}h)\bar b],\qquad
 r_\perp=-\Im(T\bar b).                                   \tag{3.4}
\]

At \(b=0\), the original equation requires \(V=0\); (3.4) says nothing there. Even (3.4) plus pointwise \(V=0\) at every zero is insufficient to produce a smooth \(g\). The precise requirement is smooth real divisibility:
\[
                    V\in b\,C^\infty(\Sigma;\mathbb R).   \tag{3.5}
\]
For example, in a local real coordinate the smooth algebraic data \(b(s)=s^2\), \(V(s)=s\) satisfy phase collinearity and \(V(0)=0\), but the quotient is \(1/s\). This is a countertest of the division implication, not an assertion that these are traces of an actual scattering configuration. For finite-order zeros the necessary vanishing order must be checked; for flat zeros no finite jet check suffices.

### Scope and first unpaid step

The derivative is an actual forward derivative with datum \(-hq\). It does not allow a freely selected complex loading. Its existence and injectivity do not supply real solvability of (3.3), a bound for that solution, or nonlinear convergence.

## 4. The full adjoint without an annular inverse

Define \(K(h,g)={\cal A}h+gb\), with real domain and complex target viewed as a real space. Its formal real \(L^2(ds)\) adjoint is
\[
 K^*\phi=
 \left(-\Re[q\,\overline{E^*\phi}],\
               \Re[b\bar\phi]\right).                    \tag{4.1}
\]
This follows directly by expanding \(\Re(K(h,g),\phi)\) and pulling \(E\) to its complex adjoint. A necessary compatibility for \(K(h,g)=-T\) is
\[
 \Re(T,\phi)=0\quad\text{for every }\phi\in\ker K^*.        \tag{4.2}
\]
For Hilbert realizations this tests membership in the **closure** of the range. It is not generally sufficient for membership in the range.

There is a concrete Green representation. Let \(G_D^-\) be the incoming Dirichlet Green function in the actual exterior \(G_D\), with \(L G_D^-=-\delta\). For smooth \(\phi\), set
\[
 z(y)=\int_\Sigma G_D^-(y,x)\phi(x)\,ds_x.
\]
Then \(z=0\) on \(\Gamma\), \(z\) is incoming outside \(\Sigma\), is continuous across \(\Sigma\), and
\[
 Lz=-\phi\delta_\Sigma,\quad
 \partial_{\nu_\Sigma}z_{\rm ext}
   -\partial_{\nu_\Sigma}z_{\rm ann}=-\phi,\quad
 E^*\phi=\partial_{\nu_D}z|_\Gamma.                        \tag{4.3}
\]
The sign follows from \(L\Phi=-\delta\). It also follows from the exterior Poisson representation
\(Ef(x)=\int_\Gamma f(y)\partial_{\nu_D(y)}G_D^+(x,y)\,ds_y\)
and conjugate reciprocity.

Thus (4.1) means
\[
 \Re(q\,\overline{\partial_{\nu_D}z})=0\text{ on }\Gamma,
 \qquad \Re(b\bar\phi)=0\text{ on }\Sigma.                 \tag{4.4}
\]
This formulation is valid at every annular resonance and includes exterior matching. It never chooses a complement to an annular kernel.

Where \(b\ne0\), the second equation in (4.4) writes \(\phi=i b\lambda\), \(\lambda\) real. Correspondingly
\[
 L_\perp^*\lambda=-\Re\!\left[q\,
             \overline{E^*(i b\lambda)}\right].            \tag{4.5}
\]
At zeros of \(b\), this parametrization can miss dual tests; the full (4.1), including appropriate distributional duals for stronger target spaces, must be retained.

For orientation, the residual pairing has the exact physical-source interpretation
\[
 (T,\phi)_\Sigma=F_{\bar z}(-d).                           \tag{4.6}
\]
Indeed \(\bar z\) is outgoing and has source \(-\bar\phi\delta_\Sigma\), while both \(U\) and \(\bar z\) vanish on \(\Gamma\). Bilinear Green integration gives
\(-\int_\Sigma U\bar\phi\) at the source. At infinity the outgoing/outgoing cross term cancels; the remaining plane/outgoing term is \(-F_{\bar z}(-d)\) in (2.1). The direction \(-d\) here is an observation of a mathematical test field, not an extra physical experiment.

No argument supplied so far forces the real part of (4.6) to vanish for every nonresonant adjoint test. Section 6 constructs an explicit test showing why this distinction matters.

## 5. All annular resonances: what is forced and what is not

Let
\[
 {\cal E}_k(A)=\{\psi\in H^1_0(A;\mathbb C):L\psi=0\}.
\]
This is the full kernel, of any multiplicity. Smooth boundaries give smooth eigenfunctions. For every \(\psi\) put
\[
 \alpha_\psi=\partial_{\nu_D}\psi|_\Gamma,\qquad
 \beta_\psi=\partial_{\nu_\Sigma}\psi|_\Sigma.
\]
Green's identity with the existing \(U\) gives
\[
                   (T,\beta_\psi)_\Sigma=0.              \tag{5.1}
\]
Proof: \(U=0\) on the inner boundary, \(\psi=0\) on both boundaries, and both solve the homogeneous PDE in the entire annulus. The only remaining boundary term is the one in (5.1). It is a **complex** equality, not just a real moment.

Likewise for an arbitrary outgoing \(w=P_D^+f\),
\[
 (Ef,\beta_\psi)_\Sigma=(f,\alpha_\psi)_\Gamma,\qquad
                     E^*\beta_\psi=\alpha_\psi.          \tag{5.2}
\]
Equivalently, extend \(\psi\) by zero outside \(\Sigma\) in \(G_D\). It is an incoming field with the source \(-\beta_\psi\delta_\Sigma\) in (4.3).

If \(K(h,g)=-T\), substituting (5.1)–(5.2) gives
\[
 \int_\Gamma hq\,\overline{\alpha_\psi}\,ds
 -\int_\Sigma gb\,\overline{\beta_\psi}\,ds=0
 \quad\text{for every }\psi\in{\cal E}_k(A).               \tag{5.3}
\]
These are genuine necessary restrictions on the proposed controls. They are not new nonzero residual obstructions: the actual rhs term that one might place on the right of (5.3) is identically zero.

Conversely, satisfying the kernel moments solves at most a local annular Dirichlet compatibility problem. At resonance that problem also has a whole homogeneous kernel. Its solutions must still match the outgoing exterior Cauchy data
\[
             \partial_{\nu_\Sigma}w=\Lambda(w|_\Sigma).
\]
For example, \(-U|_A\) solves the local PDE with boundary values \(0,-T\), but its full continuation \(-U=-p-s_D\) is not outgoing. Replacing the physical response by this local solution is an invalid correction.

At a hypothetical true second zero wall, \(T=0\), the actual \(U|_A\) belongs to the kernel. Its real and imaginary parts are independent: a fixed-phase real total field in an open set would extend as such to \(G_D\), whereas along points tending to infinity with arbitrary fixed \(d\cdot x=t\), \(p+s_D\) cannot have one fixed phase for all \(t\). The kernel is not assumed simple.

Taking \(\psi=iU|_A\) gives \(\alpha_\psi=iq,\ \beta_\psi=ib\). This is the familiar flux adjoint. It is included, not added as an independent measurement.

## 6. A concrete actual-rhs obstruction and its exact moving-wall repair cost

### 6.1 An adjoint identity that holds at a trial wall

For any outgoing \(w=P_D^+f\), Green's identity in the entire annulus gives
\[
 (Ef,b)_\Sigma-(\Lambda Ef,T)_\Sigma=(f,q)_\Gamma.
\]
The signs at the inner boundary use its normal \(-\nu_D\). Therefore
\[
 \boxed{E^*(b-\Lambda^-T)=q.}                             \tag{6.1}
\]
This proof does not invert \(L\) in \(A\). In the transmission description, take \(z=U\) in \(A\), and take the incoming exterior solution with trace \(T\) outside \(\Sigma\). Its derivative jump is \(\Lambda^-T-b\). Equation (4.3) gives exactly (6.1), including all resonances.

Since \(h\) is real,
\[
 \phi_0=i(b-\Lambda^-T)
 \quad\Longrightarrow\quad
 \Re({\cal A}h,\phi_0)
 =\Re(-hq,iq)=0.                                        \tag{6.2}
\]
No division by \(q\) or \(b\) is involved.

### 6.2 Its pairing with the actual residual is not zero

The original current is divergence free. Its inner flux is zero, so
\[
                   \Im(T,b)_\Sigma=0.                   \tag{6.3}
\]
Let \(v=P_\Sigma^+T\). Since \(U_D-U_\Sigma\) is outgoing outside \(\Sigma\) with trace \(T\),
\[
 v=U_D-U_\Sigma,\qquad F_v=F_D-F_\Sigma .
\]
The imaginary outgoing Green identity and (2.1) give
\[
 Q(T):=\Im(\Lambda T,T)_\Sigma
 =k|c_k|^2\|F_v\|^2
 =\frac{\|F_D-F_\Sigma\|^2}{8\pi}.                        \tag{6.4}
\]
It is strictly positive for nonzero \(T\), by exterior uniqueness and unique continuation. The adjoint relation gives
\[
 (T,\Lambda^-T)=(\Lambda T,T).
\]
Together with (6.3),
\[
 \boxed{\Re(T,\phi_0)
 =\Im(T,b-\Lambda^-T)=-Q(T).}                            \tag{6.5}
\]
Thus \(-T\) fails an actual adjoint compatibility for \({\cal A}\) whenever \(T\ne0\). This proves the fixed-trial-wall statement (1.1).

An independent sign check uses the full original-column Green identity
\[
 \int_\Gamma f\bar q
 =F_w(d)-\frac{i}{4\pi}(F_w,F_D)_{S^1}.                  \tag{6.6}
\]
The plane term comes from the full representation; the outgoing/conjugate-outgoing term is \(2ik|c_k|^2=i/(4\pi)\). For \(f=-hq\), the left side is real. If \(w|_\Sigma=-T\), then \(F_w=F_\Sigma-F_D\). Using the optical theorem
\(\Im F_j(d)=\|F_j\|^2/(8\pi)\), the imaginary part of the right side is
\(\|F_\Sigma-F_D\|^2/(8\pi)\).
It can vanish only when \(T=0\). This reproduces (6.5) with the correct sign for the rhs \(-T\).

### 6.3 What joint motion must pay

Pair \(K(h,g)=-T\) with \(\phi_0\). The inner contribution vanishes, while
\[
 \Re(gb,\phi_0)
 =-\int_\Sigma g\,\Im[b\overline{\Lambda^-T}]\,ds .
\]
Hence precisely
\[
 \boxed{\int_\Sigma g\,\Im[b\overline{\Lambda^-T}]\,ds
                 =-Q(T).}                              \tag{6.7}
\]
This is a test on the actual rhs and actual real control. In particular, if
\(\ell=\Im[b\overline{\Lambda^-T}]\) were identically zero while \(T\ne0\), the full linear correction would be impossible. Otherwise the scalar equation alone can be solved by some real \(g\); it is not sufficient for the remaining functional equations or for acceptable size of \(g\). In a norm with dual norm \(\|\ell\|_*\), it requires
\(\|g\|\|\ell\|_*\ge Q(T)\).
This is a geometry-specific necessary cost, not a uniform inverse estimate.

One must distinguish the normal \(b\) used by this trace derivative from the actual normal \(q_\Sigma\) of the trial outer obstacle:
\[
                     b=q_\Sigma+\Lambda T.              \tag{6.8}
\]
Replacing \(b\) by \(q_\Sigma\) away from a root changes the derivative.

At \(T=0\), (6.1) reduces to \(E^*b=q\); consequently
\[
 L_\perp^*1=0,\qquad \int_\Sigma L_\perp h\,ds=0.          \tag{6.9}
\]
Away from a root the mean of the actual phase rhs still vanishes by (6.3), but the projected derivative does not necessarily have zero mean:
\[
 \int_\Sigma L_\perp h\,ds
 =\Im(\Lambda{\cal A}h,T)_\Sigma.                         \tag{6.10}
\]
Equation (6.10) follows from the first line of §6.1 and the reality of \((-hq,q)\). Omitting its \(T\)-dependent term incorrectly promotes a root identity to an identity throughout a Newton neighborhood.

### 6.4 Scope

The fixed-wall theorem rules out an exact **single Euler correction** in the real inner controls. It does not rule out an actual nonlinear deformation from \(D\) to the trial obstacle, much less a jointly moving pair with varying common far field. A nonlinear residual manifold has curvature; a physical chord need not lie in its tangent space. A projected Newton/degree construction can legitimately use compatibility to restore a missing nonlinear row, but must prove that restoration rather than assume an unrestricted right inverse.

This new use of the old optical/Green identity is a D-level mechanism result. It is not a proof of N2.

## 7. Injectivity, smoothing, and the particular rhs

### 7.1 What injectivity actually gives

The unprojected map \(h\mapsto{\cal A}h\) on real smooth functions is injective. If its trace is zero on \(\Sigma\), exterior uniqueness gives \(W_h=0\) outside \(\Sigma\); unique continuation gives \(W_h=0\) on all \(G_D\). Thus \(hq=0\) on \(\Gamma\). The actual \(q\) cannot vanish on a boundary open arc, since \(U\) would have zero Cauchy data there and hence vanish in its entire connected exterior, contradicting the incident plane. The nonzero set of \(q\) is dense, so continuity gives \(h=0\).

The same reasoning applies to the far-field shape derivative. It does not prove that \(L_\perp\) or the joint derivative \(K\) is injective: projection or the additional \(g\)-term can cancel information.

### 7.2 Why neither injectivity nor compatibility is an inverse

The separated kernel of \(E\) is smooth in both boundary variables. Thus \(E\), and the projected inner-control map in fixed Sobolev realizations, are smoothing and compact. An infinite-rank compact operator has no bounded inverse on an infinite-dimensional closed range. Even dense range and all adjoint moments zero do not imply exact solvability.

This can be tested in the actual circle transfer, without an abstract surrogate PDE. On radii \(a<R\),
\[
 (Ef)_n=\rho_n f_n,\qquad
 \rho_n=\frac{H_n^{(1)}(kR)}{H_n^{(1)}(ka)}
       \sim(a/R)^{|n|}.                                 \tag{7.1}
\]
All \(\rho_n\ne0\), so the complex transfer is injective and has dense range. Define \(y_n=\rho_n/\sqrt n\) for \(n\ge1\), zero for other modes. Then \(y\) is in every Sobolev space, but its only possible preimage has coefficients \(1/\sqrt n\), which are not square summable. This refutes “smooth plus adjoint-compatible plus injective implies a bounded/full inverse” for this very propagation operator.

This \(y\) is a mathematical range countertest, **not the actual original residual**. The circle's actual \(T\) has a factorially decreasing tail, so \(E^{-1}T\) exists as a smooth complex boundary datum. Section 6 still forbids its realization as \(-hq\), \(h\) real, when \(T\ne0\). Thus smoothing alone neither proves nor disproves the particular physical correction.

In analytic sequence spaces (7.1) loses an inverse strip width \(\log(R/a)\). A successful planar construction must show how its actual rhs, real constraints, critical normals, and nonlinear remainders fit the chosen widths. No such section is supplied by an injectivity calculation.

## 8. Classification of compatibility conditions

| Proposed condition | Exact calculation | Status for the actual rhs |
|---|---|---|
| Total current through a trial enclosing wall | \(\Im(T,b)=0\) | Identically forced by original PDE and inner zero trace |
| Every annular kernel moment | \((T,\beta_\psi)=0\) for all \(\psi\) | Identically forced; no extra residual obstruction |
| Resonant local correction compatibility | (5.3) | Real constraint on controls; does not give outgoing matching |
| Mean phase compatibility at a true zero wall | \(L_\perp^*1=0\) | Forced root identity; actual rhs also has zero mean |
| Same mean identity at a nonzero trial residual | Extra term (6.10) | Cannot drop that term |
| Fixed trial wall, actual real inner correction | (6.5) | Fails exactly when \(T\ne0\) |
| Joint real correction | (6.7), plus (4.2), (3.5), and range membership | Genuinely additional obligations; no general impossibility shown |
| Annular solution chosen modulo its kernel | Exterior Cauchy matching still required | Local solvability is insufficient |
| Positive/complex plane-gauge energy | R013 MAIN003 retains full annular mass and complex cancellations | Old failure remains; no new contradiction supplied |

## 9. Physical calibration: the original plane on a disk

### 9.1 Complete field, density and radiation constants

Take \(D_a=\{|x|<a\}\). Rotate coordinates so the already fixed \(d\) is the polar direction \(\theta=0\); \(k\) remains arbitrary. This changes labels, not the incident amplitude or measurement. Write \(H_n=H_n^{(1)}\). The exact unit plane and actual solution are
\[
 p(r,\theta)=\sum_{n\in\mathbb Z}i^nJ_n(kr)e^{in\theta},
\]
\[
 U_a(r,\theta)=\sum_{n\in\mathbb Z}i^n
 \left[J_n(kr)-\frac{J_n(ka)}{H_n(ka)}H_n(kr)\right]e^{in\theta}.
                                                               \tag{9.1}
\]
Each mode is regular plus outgoing, the whole boundary trace is zero, and exterior uniqueness identifies this with the actual solution. There is no finite-mode illumination. For positive real arguments \(H_n\ne0\), since real \(J_n,Y_n\) have nonzero Wronskian.

The Wronskian \(J_nH_n'-J_n'H_n=2i/(\pi z)\) gives
\[
 q_n=-\frac{2i}{\pi a}\frac{i^n}{H_n(ka)}.                 \tag{9.2}
\]
Using \(H_n(kr)\sim\sqrt{2/(\pi kr)}
 e^{i(kr-n\pi/2-\pi/4)}\) in normalization (2.1),
\[
 F_a(\theta)=4i\sum_{n\in\mathbb Z}
                  \frac{J_n(ka)}{H_n(ka)}e^{in\theta}.    \tag{9.3}
\]
The sign and constant check is exact:
\[
 \Im F_a(0)=4\sum_n\frac{J_n(ka)^2}{J_n(ka)^2+Y_n(ka)^2}
          =\frac{\|F_a\|^2}{8\pi}.
\]
There is no interchange of an infinite sum with a fixed-order large-radius asymptotic hidden here. Alternatively insert (9.2) into the complete source formula
\(F_a(\theta)=-a\int_0^{2\pi}e^{-ika\cos(\varphi-\theta)}q(\varphi)\,d\varphi\).
The absolutely convergent plane-wave series gives
\(-2\pi a\sum_n(-i)^nJ_n(ka)q_n e^{in\theta}\), which is exactly (9.3).
For a disk centered at \(z\), translate the field with the factor \(e^{ikd\cdot z}\); the far field acquires \(e^{ik(d-\theta)\cdot z}\). Nothing requires choosing a new \(k,d\).

Primary special-function locators: NIST DLMF, paper_id `DLMF`, no arXiv id, [10.5.E3](https://dlmf.nist.gov/10.5.E3) for the displayed Wronskian, [10.12](https://dlmf.nist.gov/10.12) for the plane-wave generating series, and [10.17.E5](https://dlmf.nist.gov/10.17.E5) for the outgoing Hankel asymptotic. These apply to integer orders and positive real radial arguments. The scattering conclusions are the calculations above, not claims taken from DLMF.

### 9.2 No second concentric circle: the full tail is decisive

For \(R>a\), put
\[
 C_n(a,r)=J_n(kr)Y_n(ka)-Y_n(kr)J_n(ka)\in\mathbb R.
\]
The trace coefficient is
\[
 t_n(R)=\frac{i^{n+1}}{H_n(ka)}C_n(a,R),\qquad
 C_n(a,a)=0,\quad \partial_r C_n(a,a)=-\frac2{\pi a}.      \tag{9.4}
\]
A second concentric zero wall would require \(C_n(a,R)=0\) for **every** integer \(n\).

Choose any integer \(n>kR\). Its real radial equation is
\[
 (rC_n')'+(k^2r-n^2/r)C_n=0.
\]
If it vanished at both \(a,R\), integration by parts would give
\[
 \int_a^R\left[r|C_n'|^2+(n^2/r-k^2r)|C_n|^2\right]dr=0.
\]
Both terms are nonnegative, the second strictly weighted on \([a,R]\), so \(C_n=0\), contradicting its nonzero derivative at \(a\). Therefore every such high mode is nonzero. This proves absence of a second **concentric circular** wall for the original plane, at every radius and every fixed \(k\). No annular resonance in low modes changes the argument.

The actual tail size and transfer can also be read quantitatively:
\[
 J_n(z)=\frac{(z/2)^n}{n!}(1+O_z(n^{-1})),\quad
 Y_n(z)=-\frac{(n-1)!}{\pi}(2/z)^n(1+O_z(n^{-1})).
                                                               \tag{9.5}
\]
These estimates hold uniformly for \(z\) in a fixed compact positive interval. To see the error rather than assume uniform fixed-order asymptotics, divide the regular power series by its leading term: the absolute remaining series is at most
\(\exp(z^2/[4(n+1)])-1\).
For the integer \(Y_n\) series, its finite negative sum has leading term shown in (9.5). The ratios of the remaining finite terms are \(O_z(1/n)\): split at \(n/2\), bound successive factorial ratios by \((2/n)^m\) below that index and by a factorially small tail above it. The logarithmic \(J_n\) term and the digamma series are factorially small relative to the leading negative term. This proves the estimates used here from the full series.

The exact series and asymptotic locators are [DLMF 10.8.E1](https://dlmf.nist.gov/10.8.E1), [10.19.E1–E2](https://dlmf.nist.gov/10.19). Their regime is fixed positive argument, order tending to infinity; it is not a uniform large-radius assertion.

Consequently, with fixed \(a,R,k\) and \(n\to+\infty\),
\[
 \frac{J_n(ka)H_n(kR)}{H_n(ka)J_n(kR)}
  =(a/R)^{2n}(1+O(n^{-1})),
\]
\[
 t_n(R)=i^nJ_n(kR)
       [1-(a/R)^{2n}(1+O(n^{-1}))].                      \tag{9.6}
\]
The tail can be extremely small and still cannot be omitted.

### 9.3 Actual radius and unrestricted shape response

The actual radius derivative, with the incident wave fixed, is
\[
 a_n(R):=\partial_a t_n(R)
       =\frac{2i\,i^n}{\pi a}\frac{H_n(kR)}{H_n(ka)^2},
\quad
 b_n(R):=\partial_R t_n(R)
       =k i^n\left[J_n'(kR)-\frac{J_n(ka)}{H_n(ka)}H_n'(kR)\right].
                                                               \tag{9.7}
\]
It agrees with \(W=-hq\) for a constant inner speed \(h=1\).
The full linear correction using only two radius changes \(H,G\in\mathbb R\) would require
\[
                   t_n+H a_n+G b_n=0\quad\text{for all }n.
\]
The complete tail gives
\[
 \frac{a_n}{t_n}
  =-\frac{2n}{a}(a/R)^{2n}(1+O(n^{-1})),\qquad
 \frac{b_n}{t_n}=\frac nR+O(n^{-1})+o(1).                \tag{9.8}
\]
Divide the purported equation by \(nt_n\) and pass to large \(n\): \(G=0\). Then divide by \(t_n\): its limit is \(1=0\). Thus no exact first-order radius correction exists at any separated pair \(a<R\), even if finitely many rows are solved. The conclusion would also hold for constant complex \(H,G\); the physical controls here are real.

For general real smooth shape functions \(h(\theta),g(\theta)\), the exact all-mode derivative is instead
\[
 ({\cal A}h)_n=-\rho_n\sum_{j\in\mathbb Z}h_jq_{n-j},
 \qquad (gb)_n=\sum_{j\in\mathbb Z}g_j b_{n-j},\qquad
 h_{-j}=\bar h_j,\quad g_{-j}=\bar g_j.                   \tag{9.9}
\]
The radius obstruction does not settle (9.9). Multiplication by the actual complex normal couples modes, and realness couples positive and negative indices. Treating each outgoing coefficient as an independently adjustable complex physical control changes this system.

For comparison, the unconstrained complex datum \(f=-E^{-1}T\) has rapidly decreasing coefficients by (9.6)–(7.1). It is exactly the inward continuation to \(r=a\) of \(U_R-U_a\), whose Hankel series converges for every \(r>0\). Nevertheless (6.5) proves that \(f=-hq\) is impossible for real \(h\), since \(T\ne0\). This explicitly tests the actual rhs, not just an arbitrary bad tail.

### 9.4 The full second phase is small near the diagonal but is not zero

Write \(R=a+\delta\), \(\delta>0\). The radial PDE at the actual disk wall gives
\[
 U_r(a,\theta)=q,\quad U_{rr}(a,\theta)=-q/a,\quad
 U_{rrr}(a,\theta)=(2/a^2-k^2)q-a^{-2}q_{\theta\theta}.
\]
Expanding the **complete** solution and its radial derivative, and taking the imaginary part, yields
\[
 \boxed{\Im[T\bar b]
 =\frac{\delta^3}{3a^2}\,\partial_\theta
       \Im(\bar q\,q_\theta)+O(\delta^4).}               \tag{9.10}
\]
The \(O(\delta)\) and \(O(\delta^2)\) terms are real. At cubic order,
\(\frac12 q\overline{U_{rrr}}+\frac16U_{rrr}\bar q\)
has imaginary part \(\frac13\Im(q\overline{U_{rrr}})\), which gives (9.10). The expansion holds in every fixed smooth angular norm for this analytic disk solution.

Its leading coefficient is not identically zero. The original disk solution is even in \(\theta\), so \(q_\theta(0)=0\). If
\(\partial_\theta\Im(\bar q q_\theta)\equiv0\), the angular current is identically zero. On a nonzero arc of \(q\), its phase is then constant. Real analyticity of \(q\) propagates that fixed phase around the entire circle. The imaginary part of the correspondingly rotated \(U\) has zero Cauchy data and therefore vanishes throughout the exterior. This contradicts the original plane plus outgoing decay, by the fixed-\(d\cdot x=t\) argument in §5. Hence (9.10) is nonzero somewhere for all sufficiently small positive \(\delta\). At such a point \(q\ne0\), so \(b\ne0\) for small \(\delta\) and the phase projection is valid there.

The integral of (9.10) vanishes, consistently with exact flux conservation. A small mean or a small phase residual near \(\delta=0\) is therefore particularly weak evidence for a non-diagonal pair. The leading real outer correction has \(g\approx-\delta\) where \(q\ne0\), pointing back toward the diagonal. This observation does not exclude other shapes or a protected joint construction.

## 10. A different calibration: one core monopole has no complete wall

### Statement

For any fixed \(k>0,d\in S^1,z\in\mathbb R^2\) and \(c\in\mathbb C\), the field
\[
             U(x)=e^{ikd\cdot x}+c\,\Phi_k(x,z)           \tag{10.1}
\]
has no smooth Jordan zero wall avoiding \(z\). In particular a single mathematical core monopole cannot supply even one original legal sound-soft material with that total field.

### Proof

If \(c=0\), \(|p|=1\) gives the conclusion. Otherwise a zero wall would satisfy
\[
 |H_0^{(1)}(k|x-z|)|=4/|c|.
\]
The squared modulus \(J_0(kr)^2+Y_0(kr)^2\) is real analytic and nonconstant on \(r>0\): it is positive by the Wronskian and tends to zero at infinity. A level set has no interval. The continuous image of the connected wall under \(x\mapsto|x-z|\) is an interval, hence must be a single radius \(r_0\). An embedded Jordan curve contained in that circle must be the whole circle. But (10.1) would then make \(e^{ikd\cdot(z+r_0(\cos\theta,\sin\theta))}\) constant in \(\theta\), impossible because its derivative has the nonidentically-zero factor \(ikr_0\,d\cdot(-\sin\theta,\cos\theta)\).

No monotonicity claim or finite numerical sampling was needed. This does not exclude two or more core sources, infinite source representations, or arbitrary actual obstacle fields. It is a full two-phase test of a precise representation, not an original counterpair exclusion.

## 11. What C093/C095 does and does not transfer

The supplied C093 result was read in full. Its claimed endpoint is in \(\mathbb R^3\) with two nested central components and a **finite collection of separated solid tori** common to both obstacles. The C095 excerpt contains the introductory map and original lines 1594–2044, Modules II–V. Those supplied modules were read fully. The embedded Module I inverse is deliberately absent; no proof or acceptance of it is inferred from a hash, favorable review, or the excerpt's references to it.

### 11.1 Exact carrying gaps in a planar transfer

1. **Local inverse:** Module II requires the old actual all-mode projected real inverse, exact analytic-width propagation, full nonlinear estimates, and the two-control winding from Module I. It does not derive a Fourier-circle inverse for one planar Jordan material. Its assertion of a general local analytic input section is an additional theorem even in its own setting; the planar analogue is not supplied.
2. **Physical illumination:** Module III uses a three-dimensional torus surface area proportional to its large major radius, together with a \(1/R\) free-space kernel, to keep an order-one local illumination coefficient. Its axisymmetric ring average is a Bessel beam. A planar point/disk has no such area factor; a planar circular material ring has an inadmissible bounded fluid hole. The meridian cross-section of a torus is not a single Jordan material representing that three-dimensional operator.
3. **Topology:** Separated disks would violate connected material and connected full boundary. Adding a connector creates new actual wall segments and changes every actual response. Their trace equations and both phases have to be solved. No exact zero-wall-preserving connector is supplied.
4. **Tail/degree:** The abstract finite-projection degree argument with compact tails can be reused only after a **planar** continuous section, actual feedback map, complete tail estimate, and nonzero boundary degree have been established. The old real two-control dimension and Legendre tail estimates cannot be assumed for (3.4)/(9.9).

These are transfer findings, not a retroactive verdict that the complete three-dimensional proof is false. Since the absent inverse is not carrying any conclusion here, no request for it is needed at this stage.

### 11.2 An actual original-plane calculation of the dimensional difference

Take one fixed-radius disk \(B_a(Rv)\), \(|v|=1\), very far from a fixed central compact. Translation of the actual disk solution under the **same original plane** gives, uniformly on that compact,
\[
 s_{B_a(Rv)}[p](x)
 =c_k R^{-1/2}e^{ikR(1+d\cdot v)}
       F_a(-v;d)\,e^{-ikv\cdot x}+O(R^{-3/2}).           \tag{11.1}
\]
The factors follow from \(p(Rv)=e^{ikR d\cdot v}\),
\(|x-Rv|=R-v\cdot x+O(R^{-1})\), and the complete disk far field (9.3). The source coefficient is the disk's actual scattering response, not a free complex density.

For any fixed finite number of fixed-radius disks with mutual distances comparable to \(R\), their off-diagonal combined-field blocks are \(O(R^{-1/2})\). The isolated fixed-disk inverses are bounded; a block Neumann series therefore retains all interactions and changes the leading local field by \(O(R^{-1})\). The total generated local illumination remains \(O(NR^{-1/2})\) and tends to zero for fixed \(N\).

A bounded central outgoing field reaches each such disk at order \(R^{-1/2}\), and its response returns to the central compact at order \(R^{-1}\). Thus small feedback survives, but order-one prescribed illumination does not survive the C095 order of choices “fix a finite collection, then take the distance arbitrarily large.”

This refutes that specific planar analogue, not all physical synthesis. Letting the count or sizes grow requires new uniform interaction, topology, tail and endpoint estimates. In particular, putting these separated disks into the final materials already violates the present single-Jordan class before a connector is analyzed.

## 12. Old failures, new calculations, and precise keep/drop tests

Old statements retained:

* R013 finite fibers are not singleton fibers; no finiteness proof was repeated.
* MAIN002 §9 already proves conditional physical realization of a whole outer complex zero wall and the nonzero annular layer-potential remainder.
* MAIN003's path area, complex gauge form, positive mass and source compensation do not produce a contradiction. No endpoint area or stored mass was set to zero here.
* R012's opposite-color correction and full-kernel costs remain recorded failures. No hidden-fluid identification or stronger source annihilation was added.
* C023 is historical three-dimensional finite-fiber input only.

New in this draft, without a project/global novelty claim:

* The explicit actual-rhs adjoint \(i(b-\Lambda^-T)\), its exact positive far-field defect, and the necessary joint-wall cost (6.7).
* The separation between forced annular kernel moments and the real outgoing correction conditions.
* The exact all-mode radius derivative test, the actual smooth complex preimage versus impossible real inner preimage, and the cubic near-diagonal phase defect.
* The single-monopole full-wall exclusion and the finite remote-disk illumination scaling test, each narrowly scoped.

Keep/drop tests for a later precise P/C equation:

| If a draft asserts… | Required test and disposition |
|---|---|
| A resonant normal moment of \(T\) is newly nonzero | Recompute (5.1). Drop an argument contradicting that forced zero. |
| Flux means \(L_\perp h\) always has mean zero near a root | Check (6.10); keep the residual-dependent term. |
| Solve \({\cal A}h=-T\) with a real shape and fixed outer wall | Apply (6.5). Drop unless \(T=0\), or the algorithm actually solves a projected/nonlinear equation and says so. |
| Move both walls to cancel the actual rhs | Require (6.7), full range/divisibility, all tails and real controls; no automatic rejection. |
| An injective derivative gives a right inverse | Apply §7's exact propagation countertest; require an actual rhs estimate. |
| A finite circular modal match is a second full wall | Test an integer \(n>kR\) and (9.8). Drop the circular claim if that tail is absent. |
| A near-diagonal small phase residual is a non-diagonal near root | Check (9.10), the displacement direction, and a positive independent separation certificate. |
| One source creates the closed wall | Apply §10. |
| C095's fixed finite remote illumination device transfers directly | Compare (11.1), connected topology, and the absent planar inverse. |

No P/C precise equations are being judged yet: their first frozen drafts were not in this packet. This draft is frozen independently of them. Any later repair contributed by R will remain participating evidence.

## 13. First open arrow, verification, and reproducibility

**Exactly one first open arrow for the active joint-control mechanism:**
\[
 \boxed{\text{a separated original-plane trial with its actual }T,q,b
 \ \Longrightarrow\
 \text{an admissible real joint correction solving the full functional
 equation, with controlled tails and nonlinear cost}.}          \tag{13.1}
\]
Equation (6.7) is a necessary test on that arrow, not its solution or a global obstruction to it. No certified non-diagonal seed satisfying the endpoint safety obligations has been constructed here.

Reproduce the derivations by: fix the normals in §2; apply Green in the complete annulus; use the exterior incoming adjoint rather than an annular inverse; compute (6.4) from \(k|c_k|^2=1/(8\pi)\); check the disk coefficients by the Wronskian; test all high modes by the positive radial energy in §9.2; expand the full PDE to cubic order in §9.4. The large-order statements use complete convergent Bessel series, not sampled modal residuals.

There are no numerical existence, interval, or executable-computation claims in this draft. No mathematical code or numerical log is needed for the hand calculations. File hashes certify bytes only.

Whole verification: NOT_SUBMITTED, because there is no complete exact U/B candidate. No native-service or Lean certificate is claimed; the supplied unavailable-health receipts were not repaired or retried. Old missing memory persistence and search rejections remain unchanged. All new records are ordinary authorized files under `results/R014_R/`.

General N2, X2, X0, M and the original target remain UNPROVED. This lane's stage completion is not a decision to terminate the round. A later challenge must bind the actual frozen P/C equations before assessing them.
