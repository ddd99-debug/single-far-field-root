ADVICE_ONLY — primary-literature review by sub76, completed 2026-10-23T11:13:45Z. No new fact, accepted predecessor, gate submission, actor, computation, or Goal change.

**Finding.** There is a usable local, one-derivative division estimate **on the image of real multiplication**. None of the primary results reviewed below supplies the required near-annihilator price for the actual outgoing two-wall control operator in the frozen full \(X\) norm. This is a precise applicability verdict for these sources, not a nonexistence theorem for real-control Runge estimates.

The physical operator under review is
\[
 L(f_D,f_B)=\operatorname{Obs}\{E_D^+(q_Df_D)-E_B^+(q_Bf_B)\},
 \qquad f_D,f_B\ \text{real},
\]
with actual conormals, all walls, and the coefficient-one prescribed incident wave. The observation norm is
\[
 \|w\|_X^2=\|w\|_{H^2(50/k<|x|<52/k)}^2+
                 \|F_w\|_{H^2(\mathbb S^2)}^2
\]
under FF4. Effective balanced phase controls require their separately paid physical realization; none is supplied by the papers below.

A preliminary scope correction matters: native first-H statement **ac6edaca56e3ddfa** includes marked actual \(q_D\) zero charts and actual outer conormal bounds/response. It does **not** assert that every zero of actual \(q_B\) is transverse. The division application below therefore has an additional chart hypothesis. Neither the initial positive \(h\) nor a first same-class return proves that hypothesis at every renewed outer state.

**1. A usable local input: division on an already established real image.** Mostow–Shnider, *Joint continuity of division of smooth functions I*, Corollary 1, p.577, treats \(F=gh\) with real smooth \(g\), \(dg\ne0\) on its zeros. Division is jointly continuous on its image. In coordinates with first coordinate \(g\), its proof uses
\[
 h(g,x')=\int_0^1\partial_1F(tg,x')\,dt;
\]
locally \(r\) derivatives of \(h\) require \(r+1\) derivatives of \(F,g\). [Primary author-uploaded text](https://www.researchgate.net/publication/238873800_Joint_continuity_of_division_of_smooth_functions_I_Uniform_Lojasiewicz_estimates).

Conditional application: if \(q_B\) has a rank-two zero and \(b=q_Bf\) for an **already known smooth real** \(f\), take \(g=\Re q_B\), \(F=\Re b\). On nested chart neighborhoods,
\[
 \|f\|_{C^r(K)}\le C_{r,q_B,K,K'}\|\Re b\|_{C^{r+1}(K')}.
\]
This is advice specializing the proof, not a verified project fact. It estimates recovery after real divisibility; it establishes neither reachability nor observability. Chart constants and any Gevrey-radius bound remain unpaid.

**2. Ultradifferentiable division distinguishes exact quotients from division with remainder.** Thilliez, *A sharp division estimate for ultradifferentiable germs* (2002), Theorem 2.1, assumes an analytic divisor \(\phi\) in two real variables, a strongly regular weight sequence \(M\), and an **existing smooth quotient** \(g\), with \(\phi g\in C_M\). It concludes \(g\in C_{M^{d(\phi)}}\); Example 1.5(v) gives \(d=1\) for homogeneous divisors. The proof combines Puiseux branches, formal-jet division/Borel reduction and derivative bounds controlled by separation from complex zeros. [Primary author PDF](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/vincent_thilliez/publ/PJM2002.pdf).

Thus \(\phi=\xi^2+\eta^2\) can preserve the ultradifferentiable class of an existing quotient. Using \((\xi,\eta)=(\Re q_B,\Im q_B)\) requires suitable regularity of this chart and its inverse, and membership of the transformed numerator. Arbitrary smooth moving walls provide none automatically. Germ membership also supplies no preassigned global control radius.

Thilliez’s 2016 Theorem 4.2.2 instead gives Weierstrass **division with remainder**, with a class loss governed by a root-separation exponent. Its mechanism is almost-holomorphic extension, Whitney gluing and integral division kernels. Remark 4.2.4 explicitly distinguishes that division from regularity of the exact quotient: a good quotient-plus-remainder representation can coexist with a worse exact quotient. Therefore it cannot manufacture \(b=q_Bf\) by discarding a remainder. [Primary author PDF](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/vincent_thilliez/publ/weier.pdf).

**3. A genuine real-boundary observability theorem uses temporal phase rotation.** Beauchard–Laurent (2017), Theorem 3 and Propositions 17–19, obtain exact control of the complex Dirichlet Schrödinger equation on their bounded two-dimensional domain by real boundary inputs, assuming weak observability on a shorter time interval. The decisive estimate observes only \(\Im\partial_\nu e^{it\Delta_D}\phi_0\). Its proof controls the unwanted square of the boundary trace by integrating oscillations with frequencies \(\lambda_j+\lambda_l\), obtains a compact remainder, then removes the finite-dimensional kernel using time translations and nonzero Dirichlet eigenfrequencies. Real-Hilbert HUM finishes. [Primary published paper](https://www.numdam.org/articles/10.5802/jep.44/).

This establishes that real inputs can control a complex system when its dynamics provide the missing component. Fixed-frequency outgoing Helmholtz has no time interval or spectral phase rotation available here. The theorem contains neither the multiplier \(q_B\), its zero charts, nor the prescribed target/optical constraint. Extracting a temporal Fourier component would not preserve the specified scalar-real shape-control space.

**4. The closest outgoing coupled-boundary paper prevents a false import.** Ivanyshyn–Kress–Serranho (2010), §§2–3, distinguishes a frozen-density far-field derivative from the actual shape derivative. Theorem 3.1 proves qualitative \(L^2\) density for the former using a full complex adjoint equation and interior Neumann nonresonance. Theorem 3.2 explicitly identifies it as only the first term of the actual derivative. Theorem 3.3 recovers the actual Newton equation from coupled shape/density equations after imposing the field equation, using a Dirichlet-nonresonant single-layer inverse. The density variable is then constrained, not an additional physical control. [Primary published paper](https://link.springer.com/article/10.1007/s10444-009-9135-6).

This proof does not establish an estimate for the real transpose \(\Re(q_B\bar a_\lambda)\). Its global sphere parametrization also does not directly cover the actual toroidal wall. Neither Theorem 3.1 nor Corollary 3.4 gives a quantitative price in \(X\). These are scope mismatches, not allegations that their stated results are false.

| Required interface | Primary evidence | Actual fixed-positive-\(h\) pair |
|---|---|---|
| One real scalar per wall point | Real HUM exists for time-dependent Schrödinger; division acts on an existing image | Must retain \(q_Df_D,q_Bf_B\), not independently prescribe their real and imaginary parts |
| Transverse complex zeros | Local submersion division is applicable conditionally | Verify actual \(q_B\) rank and chart constants; marked \(q_D\) charts do not transfer |
| Complete outgoing physical domains | Scattering paper includes outgoing fields but changes operator in its first density theorem | Retain every wall/fluid component and both complete solvers; interior nonresonance and sphere topology are unverified extra hypotheses |
| Optical functional | None of these sources estimates the project's optical direction | Keep the exact optical pairing and actual outer multiplier; do not substitute \(Q=\partial_NU_D\) for \(q_B\) |
| Near-annihilator price | Qualitative density, germ regularity, and time-domain observability concern different operators | A target-specific quantitative real-adjoint estimate is still needed |
| Whole \(X\)/FF4 | Scattering density is in \(L^2\) far field; other norms concern traces, jets or time evolution | No free upgrade to the annular \(H^2\) plus all-angle \(H^2\) FF4 norm |
| Renewal | Division has local constants; control results have fixed systems | Pay chart/inverse/target constants at each actual state; first qualification is not uniform renewal |

For the optical comparison, native A36 statement **3079f11ab880c409** concerns its explicitly enlarged inner control space and an observation surface \(\Sigma\). It records
\[
 \lambda_*=i(Q-\Lambda_B^-T),\qquad
 \ell_*(-T)=\frac{k}{16\pi^2}\|F_{E_B^+T}\|_{L^2}^2.
\]
Its ordinary outer column is \(Q\sigma\), whereas the physical pair uses actual \(q_B\) through its outgoing response. That distinction survives every literature import above. A36's compatibility/range statement cannot be relabeled as quantitative control of the present \(L\), and none of the reviewed theorems estimates the corresponding small-but-nonzero adjoint directions.

An illustrative form of the **missing estimate**, not a claimed result, is
\[
 |[Z,\lambda]_{\mathbb R}|
 \le \eta\|Z\|_X\|\lambda\|_{X^*}
       +B(e,\eta)\|L^*\lambda\|_{\mathcal U^*}
 \quad\text{for all real-dual }\lambda,
\]
where \(\mathcal U\) carries the actually paid physical control norm. This explicitly includes near-annihilators. Exact-annihilator compatibility alone does not supply it. A \(C^r\) multiplier-division estimate would price only one local stage after \(b\in q_B C^\infty_{\mathbb R}\) had been established; it does not estimate the adjoint of the complete PDE observation map.

Full-angle \(H^2(\mathbb S^2)\) also makes point evaluation continuous, unlike \(L^2(\mathbb S^2)\). Accordingly a far-field \(L^2\) density assertion cannot silently erase an optical functional involving forward evaluation. A separate stronger-norm argument and its cost would be necessary.

**Actionable advice.** Retain Mostow–Shnider Corollary 1 as a conditional local division input for a worker's later complete proof. Do not present it as a Runge price. The distinct literature questions resolved here are: real control needs an actual real-adjoint argument; coupled density/shape formulations do not grant free complex controls; smooth divisibility and quantitative PDE reachability are different requirements. No reviewed theorem closes the latter requirement for the actual pair.

The [full source/read ledger](../../literature/notes/sub76_real_controls/SOURCE_READ_LEDGER.md) records versions, exact sections, unread material and failed PDF retrievals. The [SHA-256 ledger](../../literature/notes/sub76_real_controls/SOURCE_HASHES.sha256) binds downloaded PDFs, extracted text, source readbacks, native statement snapshots and project context. Native proofs were not reverified. This bounded review neither repeats Rüland–Salo's previously reviewed theorem nor derives helper69's target-price architecture.
