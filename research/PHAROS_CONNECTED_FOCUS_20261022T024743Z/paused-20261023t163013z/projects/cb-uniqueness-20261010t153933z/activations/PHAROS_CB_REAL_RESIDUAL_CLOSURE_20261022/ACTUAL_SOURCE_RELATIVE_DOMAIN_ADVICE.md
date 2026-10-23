# Actual source and relative larger-domain control

ADVICE_ONLY — speculative helper sub65 — 2026-10-22 UTC.
Activation: PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022. Execution backend: PHAROS.

**Answer.** The sources offer a plausible mechanism, but do **not** already pay a relative larger-domain bound for the original residual. They give an exact signed source representation and absolute approximation bounds. R19 does identify a nonzero leading **local atomic conormal** shape; it does not identify a nonzero leading **outgoing residual** shape in the fixed observation norm. Its charged deletion, raw quadrature error, and passive renormalization are all allowed at order \(s^2\) by the printed estimates. Their signed combination has no established lower bound. The new feedback row is much smaller on a fixed separated observer, but that does not resolve cancellations among the other terms.

The promising probe is to detect the existing deleted-source contribution in the **complete original signed defect**, after accounting for passive normalization, using a fixed bounded observation functional. This need not improve quadrature precision or alter the seed. A uniform noncancellation estimate for that functional is the first missing source-specific estimate. It is proposed below for a worker, not proved or assumed here.

All paths below are project-relative to `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z`. References to equation numbers are to the proof sections of the named source. Historical AUTHOR headers inside accepted fact bodies are preserved provenance: fresh native `fact_get(with_proof=true)` succeeded for **be009316fe50f7a8** and **0344a2af43a272ae**. R19, **11ee2863e7b94db7**, remains AUTHOR_RESEARCH, not a fact.

## 1. Norms, domains, and the original target

The accepted seed fixes \(k,d,p,B,C,\delta,W,V,P\) before accuracy. Here
\[
W=V+Pg,\qquad V=U_C,\quad g=W|_{\Gamma_C},\quad
H^0=(P\Re g,P\Im g,Pf_3),\quad c_0=(1,i,0)^T,
\qquad H^0c_0=Pg.
\tag{A}
\]
The field \(W\) equals the original \(U_B\) on its exterior and is its paid continuation to all \(G_C\). This is be009 P§1 and 0344's fixed-data statement, not an extension into the deep material of \(C\).

To avoid a notation collision, call the historical seed norm \(Y_{\rm seed}\):
\[
\|v\|_{Y_{\rm seed}}
=\max\bigl(\|v\|_{H^\infty(\mathcal O_\eta)},
                   4\pi\|v^\infty\|_{C^0(S^2)}\bigr).
\tag{B}
\]
It includes the entire complex collar and every real far-field direction, with complex field values and the FF4 normalization. It is not automatically the current INTERFACE's full exterior observation norm. **The INTERFACE changed during this reading and was reread before delivery.** Its 18:56 UTC decision now fixes
\[
A=\{50/k<|x|<52/k\},\qquad A^+=\{46/k<|x|<54/k\},
\]
\[
\|v\|_X^2=\|v\|_{H^2(A)}^2+\|F_v\|_{H^2(S^2)}^2,
\qquad
\|v\|_{Y^+}^2=\|v\|_{H^2(A^+)}^2+\|F_v\|_{H^2(S^2)}^2,
\tag{B+}
\]
as real Hilbert norms on the full complex-valued outgoing observations. Here \(F_v=4\pi v^\infty\). Permitted paths are supported in \(|x|<44/k\), and a complete outgoing weak-form sphere may be at \(45/k\). No inward or complex continuation is required by this observer choice. The initial finite design and positive \(h_*\) are still unqualified.

be009 P§1 chooses \(\eta\) with bounded Poisson kernel and one source derivative on \(\mathcal O_{2\eta}\), then states its norm on \(\mathcal O_\eta\). This is an **absolute kernel reserve**, not a relative residual comparison. For the current (B+), the relevant new bookkeeping is finite spatial and angular derivatives of the full Poisson kernel. Neither the old collar norm nor its real-angular \(C^0\) term should simply be renamed \(H^2\). Sup norms over complex angular directions, if required by a separate R18 consumer, would be an additional conversion and are not part of this master observer.

Use \(s=2\pi/n\) only for R19's mesh. Its physical source length, also called \(e\) in R19, is \(e_{\rm src}=s^3/k\). The current residual size is instead
\[
e_{\rm res}=\|R_{n,h}\|_X,\qquad R_{n,h}=U_B-U_{D_{n,h}}.
\]
Neither \(e_{\rm res}\asymp s^2\) nor a numerical value of \(e_{\rm res}\) is supplied by R19.

## 2. Exact reused source and error bookkeeping

**Quadrature before physical realization.** be009 (3.1)–(3.2) gives
\[
\left\|\sum_pP_{y_p}v_p^T-H^0\right\|_{\mathbb C^3\to Y_{\rm seed}}
\le K_{Y,1}\tau\int_{\Gamma_C}|f|_2\,dS,
\]
with additional row-perturbation cost \(K_{Y,0}\sum_p|r_p-v_p|\). These are norm upper bounds. R19 P§2 specializes to its fixed shifted positive periodic rule and proves only the estimate it actually uses:
\[
\|H_n^{\rm raw}-H^0\|\le C s^2,\qquad
\sum_p|r_p^{\rm old}-v_p|\le s^8,
\qquad \|H_n^--H^0\|\le Cs^2.
\tag{C}
\]
The deleted row is exactly \(p_0=(n/2-1,n/2-1)\); its deletion cost is \(O(s^2)\). R19's proof sums Taylor remainder **norms** in (2.1). It does not extract the signed normalized quadrature defect or its cancellation with this deletion. No sharper quadrature estimate is imported here.

**Passive retuning is coupled to those same columns.** be009 (8.1)–(8.3), 0344 (2.1)–(2.10), and R19 (6.1), (6.7)–(6.8) retain
\[
F=H^\infty,\quad G=F^*F,\quad b_j=4\pi H_j^\infty(-d),\quad
\rho(H)=-\frac{\Im(c_0^*b)}{k\,c_0^*Gc_0},\quad c=\rho c_0,
\]
\[
\Im(c^*b)+kc^*Gc=0,\qquad (A-ikG)c=b.
\tag{D}
\]
The matrix \(A\) is recomputed as the full real symmetric interpolation matrix of be009 (8.3)/0344 (4.8), including its third equation. In R19's finite coefficient family,
\[
G\ge \tfrac12\lambda_0 I,\quad \tfrac34<\rho<\tfrac54,\quad
|\rho-1|\le Cs^2,\quad \|A\|\le C,\quad
\|(A-ikG)^{-1}\|\le \frac2{k\lambda_0}.
\tag{E}
\]
The constants here are for the fixed housing/target data, uniformly in R19's sufficiently large \(n\). This is a three-dimensional dissipative matrix inverse. It is not a uniform physical scattering inverse or a uniform inverse of the six geometric tuning controls.

**The feedback row is not a free source.** With \(y_*\) and the remaining rows fixed, 0344 (4.1)–(4.7), specialized in R19 (6.1)–(6.5), gives
\[
H_n(\zeta)=H_n^-+P_{y_*}(\Re\zeta,\Im\zeta,0),
\]
\[
S_n(x)=\sum_{p\ne p_0}(r_{p1}^{\rm old}+ir_{p2}^{\rm old})K_{y_p}(x),
\qquad
\zeta=-2\pi e_{\rm src}^3
       \left[\frac{q_C(y_*)}{\rho(\zeta)}+S_n(y_*)\right],
\]
\[
\rho_n\zeta_n=-2\pi e_{\rm src}^3 B_n,\qquad
B_n=q_C(y_*)+\rho_n S_n(y_*).
\tag{F}
\]
All far-field cross terms are inside \(\rho(\zeta)\) before this equation is solved. R19 claims
\[
|B_n|\asymp s^{-1},\quad |\zeta_n|\asymp s^8,\quad
|\rho_n-\rho_{0,n}|\le Cs^8,
\quad
\|\rho_nH_nc_0-Pg\|_{Y_{\rm seed}}\le C_Ys^2.
\tag{G}
\]
The last expression is R19 (6.6)/S5. It is an upper bound, not an asymptotic equivalence.

**The same physical root and all three actual coefficients.** be009 (4.5), (5.1)–(5.4), (7.3)–(7.5), and (8.5)–(8.9), reused completely in 0344 P§6, give
\[
t_h=h^3e^{-\mu/h},\quad \Re Z(h,u_h)=t_h^2A,\quad
Z=\Re Z-ikG_h,\quad Z\alpha_h=b_h,
\quad b_h=4\pi F_h(-d),
\]
\[
U_{D_h}=w_h^{\rm phys}\alpha_h+v_h^{\rm phys},\qquad
\gamma_h=t_h\alpha_h\longrightarrow c.
\tag{H}
\]
The lift volume forcings and complementary forcing cancel in this exact physical field. The full outgoing receiver and higher transverse/cavity modes are not replaced by a three-mode physical PDE. Three moments specify the Schur coordinates; the complementary field is still present.

For each frozen finite design,
\[
\mu_{h,j}=t_h^{-1}\operatorname{Tr}_{\Gamma_C}w_{h,j}^{\rm phys}\,dS,
\quad
\nu_h=\sum_{j=1}^3\gamma_{h,j}\mu_{h,j}+\nu_{{\rm bg},h},
\qquad U_{D_h}=V+P\nu_h\quad\hbox{on }G_C.
\tag{I}
\]
These are 0344 (7.1)–(7.2), reproduced in R19 (9.1)–(9.2). The actual \(\gamma_{h,3}\) is retained even though \(c_3=0\). If \(w_p=r_p\cdot c\), their complete error ledger is
\[
M_\nu(h)=\sqrt3\|\gamma_h\|M_{\rm TV}+C_{\rm bg}h^3,
\]
\[
e_\nu(h)=\sum_p|\nu_h(A_p(h))-w_p|
\le \sqrt3\|\gamma_h\|e_{\rm mass}(h)
       +e_c(h)\sum_p|r_p|+C_{\rm bg}h^3\longrightarrow0.
\tag{J}
\]
This is concentration with bounded total variation, not total-variation convergence to atomic measures. In particular, subtracting the atomic measure and then claiming its total variation tends to zero would invalidate the argument.

The accepted full observation estimate is
\[
e_H(h)=\sqrt3[K_{Y,0}e_{\rm mass}(h)+K_{Y,1}d_hM_{\rm TV}],
\]
\[
e_c(h)=\frac{2}{k\lambda_{\min}G}
          [\Delta_b(h)+k\Delta_G(h)\|c\|],
\quad \Delta_b=\|t_h^{-1}b_h-b\|,\quad
\Delta_G=\|t_h^{-2}G_h-G\|,
\]
\[
E(h)=C_{\rm bg}K_{Y,0}h^3+e_H(h)\|c\|
                     +(\|H\|+e_H(h))e_c(h)\longrightarrow0,
\quad \|U_{D_h}-W\|_{Y_{\rm seed}}\le Q+E(h).
\tag{K}
\]
The load and Gram errors come from the same full physical columns; they are not independently selectable. The relative estimate in be009 (7.4), of size \(O(ht_h)\) for the retuned lift traces, is relative to **transmission scale \(t_h\)**. It is not relative to \(e_{\rm res}\).

## 3. Where a leading outgoing shape could occur—and what can cancel it

The following is bookkeeping from (A), (F), and (I), not a new asymptotic theorem. Define the exact finite source-limit residual and atomic measure by
\[
\mathcal R_n:=Pg-\rho_nH_nc_0,
\qquad \nu_n^{\rm at}=\sum_p\rho_n(r_{p1}+ir_{p2})\delta_{y_p}.
\]
On the common physical exterior, and on the specified continuation domain,
\[
R_{n,h}=\mathcal R_n-P(\nu_{n,h}-\nu_n^{\rm at}).
\tag{L}
\]
This keeps the sign \(R=U_B-U_D\) of the current INTERFACE. It does not replace the original residual by a prepared one.

For the exact R19 list put
\[
\mathcal Q_n=(H_n^{\rm raw}-H^0)c_0,\quad
\mathcal D_n=(H_n^{\rm old}-H_n^{\rm raw})c_0,\quad
a_n^{\rm del}=r_{p_0,1}^{\rm old}+ir_{p_0,2}^{\rm old},
\quad y_n^{\rm del}=y_{p_0}.
\]
Then the entire signed finite defect is
\[
\boxed{\mathcal R_n=(1-\rho_n)Pg
 -\rho_n\mathcal Q_n-\rho_n\mathcal D_n
 +\rho_n a_n^{\rm del}P_{y_n^{\rm del}}
 -\rho_n\zeta_nP_{y_*}.}
\tag{M}
\]
Thus the natural possible leading shape is a deleted Poisson field, minus the signed raw quadrature defect, minus a real passive-rescaling component along \(Pg\). The sources do not establish convergence of any normalized combination in (M), or its nonvanishing. In particular:

- **The raw quadrature term is not certified negligible at the deletion scale.** Its printed bound is \(O(s^2)\), just like the deletion. Periodicity or analyticity is not used here to insert an unproved stronger remainder or a zero leading coefficient.
- **The passive term is also \(O(s^2)\).** \(\rho_n\) is determined by the full linked load and radiation Gram, not an independent knob. It may change or cancel a component parallel to \(Pg\). The lower bound on \(G_n\) controls independence of its three radiation columns, not their distance from the target \(Pg\).
- **A nonzero deleted three-row vector does not ensure a nonzero \(s^2\) deleted contribution to this target.** R19's actual deleted node is
  \(y_n^{\rm del}=Y(\theta_*+\pi-s/2,\pi-s/2)\).
  Its raw target coefficient is \(s^2J(\theta_*+\pi-s/2)g(\theta_*+\pi-s/2)\). R19 proves \(g(\theta_*)\ne0\), not \(g(\theta_*+\pi)\ne0\). The third profile tends to \(-1\) at this deleted node, but \(c_{0,3}=0\). The perturbation makes the first coordinate nonzero for each finite list; it gives no \(cs^2\) lower bound on this complex target coefficient. No claim that the actual value vanishes is made; it is an unchecked quantity.
- **The full third column must still be retained.** Its deletion changes \(G,b,A\) and the geometric root. The scalar \(\rho\) uses only the \(c_0\)-contraction, but the physical solve uses all three equations. A finite-h third component could affect the residual at the proposed leading scale unless its actual error in (J)–(K) is paid at that scale.
- **The feedback is locally large in consequence, globally small in coefficient.** Its \(s^8\) coefficient creates the conormal-zero mechanism at distance \(e_{\rm src}\asymp s^3\). On a fixed separated observation set its contribution has the \(O(s^8)\) upper bound supplied by the bounded Poisson kernel. It is still part of (M); if the \(s^2\) terms cancel, it cannot be discarded merely because it was smaller than an unsuccessful proposed scale.
- **Physical error has no known sign.** The actual mass error, aperture displacement, background, and coefficient retuning can add to or cancel \(\mathcal R_n\). An upper estimate \(Q_n+E_n(h)\) gives no lower estimate for their sum.

R19 P§4 does provide the different, explicitly nonzero local asymptotic
\[
s\beta_n(y_*)=a_*g_*+O(s\log(2/s)),\qquad
\Im(d\beta_n/\beta_n)(y_*)
 =\chi_*\omega_*\,d\theta+O(s\log(2/s)).
\tag{N}
\]
This is the full atomic **conormal background** on a cell whose source clearance shrinks like \(s\). It is not \(\mathcal R_n\) in a fixed exterior norm. The ratio in R19 (4.9) is a local logarithmic derivative of that background, not \(\|R\|_{Y^+}/\|R\|_X\). Neither the \(s^{-1}\) conormal size nor the positive phase gradient can be transferred to a fixed remote residual lower bound without further work.

## 4. One source-specific mechanism and its smallest probe

**Mechanism to investigate: detect the existing deletion in a signed observation that removes the passive \(Pg\) direction.** Keep exactly R19's list, designated deleted row, feedback equation, and original fields. Seek one explicitly constructed bounded real-linear observation functional \(\ell\in X^*\), fixed independently of \(n,h\), with
\[
\|\ell\|_{X^*}\le1,\qquad \ell(Pg)=0.
\tag{P0 — requested witness}
\]
The real part of a fixed complex linear combination of exterior field averages or evaluations inside \(A\) is a possible form to test. Its norm must be bounded in the actual \(H^2\) observation topology. It is a mathematical observation of the retained full field, not extra physical incident data or a restriction of the norm. The witness must be constructed and its noncancellation checked; its existence with the needed property is not asserted.

Equation (M) identifies the exact scalar to test:
\[
\ell(\mathcal R_n)=\rho_n\ell\left[
a_n^{\rm del}P_{y_n^{\rm del}}
-\mathcal Q_n-\mathcal D_n
-\zeta_nP_{y_*}\right].
\tag{P1 — exact bookkeeping}
\]
This avoids pretending \(\rho_n=1\): it removes its \(Pg\) component exactly and leaves its actual positive factor. It also avoids assuming the raw quadrature is more accurate than R19 proves. The smallest meaningful **new worker-probe estimate** is
\[
\left|\ell\left[a_n^{\rm del}P_{y_n^{\rm del}}
-\mathcal Q_n-\mathcal D_n
-\zeta_nP_{y_*}\right]\right|\ \ge c_*s^2,
\qquad c_*>0\text{ independent of }n.
\tag{P2 — UNPROVED probe}
\]
This is a concrete signed scalar question about the actual source; it is not an assumption to attach to H. It is smaller than deriving a full leading profile or a Runge theorem. The first checks are the actual deleted coefficient near \(\theta_*+\pi\), and whether the signed raw defect cancels the witness. If the \(s^2\) scale fails, report that failure and its cause; do not add a defect, move \(B\), change the deletion, or replace the original target to manufacture a signal.

For this probe to supply the desired ratio, two additional, explicitly scoped upper/transfer estimates must accompany it:
\[
\|\mathcal R_n\|_{Y^+}\le C_*s^2,
\tag{P3 — required fixed-domain source bound}
\]
\[
\|P(\nu_{n,h}-\nu_n^{\rm at})\|_{Y^+}
\le K^+_0 e_{\nu,n}(h)
       +K^+_1 d_{{\rm ap},n}(h)M_{\nu,n}(h),
\tag{P4 — required instantiation of the source-kernel estimate}
\]
with the restriction map \(Y^+\to X\) and the last bound small enough relative to the witness margin \(c_*s^2\). Under the usual inherited Sobolev norms in (B+) this restriction has norm at most one. The form of (P4) is the same mass/displacement bookkeeping as accepted 0344 (7.3); its constants for (B+) must actually be supplied. Concretely, the source calculation should record
\[
K_j^+=\sup_{y\in\Gamma_C}\|\nabla_y^j(P_y,4\pi P_y^\infty)\|_{H^2(A^+)\oplus H^2(S^2)},
\qquad j=0,1,2,
\tag{P5 — kernel quantities to bound}
\]
using fixed source charts/metric. Orders zero and one serve (P4); order two serves the unchanged \(O(s^2)\) periodic-rule certificate in (P3), together with the fixed derivatives of \(f,J\). The seed housing lies in \(|y|\le40/k-\delta\), so this observer has a fixed source separation of at least \(6/k+\delta\). Establishing these finite-order bounds would instantiate the existing mechanism on the selected norm, not improve seed precision. R19 (9.7)'s stronger \(s^{17}\), \(s^{20}\) demands would be useful here **if** they and fixed \(K^+_j\) were paid on the same body. This note does not assert (P2)–(P5) as new established estimates.

Together these would isolate a nonvanishing outgoing component on \(X\) while controlling the entire field on \(Y^+\), without requiring the existence of one limiting shape. They are the minimal source-side substitute for the unproved normalized-shape claim. They would concern the original \(R\), with its physical remainder, rather than a padded or shifted residual. No new quadrature, precision improvement, or N48 external shift is proposed.

## 5. Uniformity, geometry, and the Runge consumer

There are three distinct levels of constants:

1. **Fixed housing/observer.** The Poisson operator, actual \(g\), finite Gram margin, and kernels on a fixed positively separated observation set can have constants independent of the mesh and aperture. This is the plausible source of a useful upper bound in (P3)–(P5). The current master \(A^+\) is already fixed and separated; it does not follow the shrinking source-zero disks. No such disk is substituted for it.
2. **Frozen finite design, then \(h\to0\).** be009/0344 prove that the full physical residual converges to the corresponding finite source bias in their norm. At a frozen design, a separately established nonzero \(\|\mathcal R_n\|_X\), a paid \(Y^+\) norm, and a sufficiently small physical remainder could yield a finite ratio. This does not estimate that denominator or the ratio as the design changes. Writing \(L_n=\|\mathcal R_n\|_{Y^+}/\|\mathcal R_n\|_X\) merely names the missing price.
3. **Changing designs and physical geometry.** R19 supplies no uniform routing, inner-direction separation, six-control inverse, receiver/cell modulus, or \(h(n)\). Its \(\lambda_n\asymp s^2\), \(r_n\asymp s^3\), annular reserve \(\asymp s^5\), chart diameter \(O(s^6/k)\), inscribed radius \(cs^9/k\), and physical requirements
   \(e_{\nu,n}(h)\le cs^{17}\),
   \(d_{{\rm ap},n}(h)M_{\nu,n}(h)\le cs^{20}\)
   are different obligations. The channel/reach bounds still have design constants and scale with positive \(h\); the tuning parameters include
   \(\mu^{-1}\log(|r_p|/[\gamma\sqrt{3/(4\pi)}\ell_p^3])\).
   A bounded finite \((A-ikG)^{-1}\) or a bounded observation ratio would not remove these costs.

The present \(A^+\) lies wholly in the actual exterior, so (B+) introduces no need for deep inward continuation of \(U_B\). There remains a domain boundary if a quantitative Runge argument calls on more than (B+): the source formula pays no continuation through \(\Gamma_C\) into the deep cavity or through all of the actual drilled wall. Such an additional target domain would need its own proof. After subsequent motion of \(B\), its new field does not automatically inherit the old continuation \(W\), even though the common exterior observer remains available under the declared path support.

RUNGE_PRICE_ADVICE correctly asks for a **relative** input \(\|Z\|_{Y^+}\le L(e,\mathcal C)e\), followed by a price in the actual physical profile norm. Even a successful source-ratio probe is only one input to that task. If \(Z\) is a flux-projected target, an \(O(e^2)\) error measured only in \(X\) does not itself control the projection error in \(Y^+\). The projection, \(\|Z\|_X/e\), restricted-real-control price, R18 realization, full-wall geometry, and first reentry remain separate payments. No bound for the first seed is claimed to persist throughout a double-wall iteration.

**Conclusion for stage11n:** no relative ratio is already paid. The useful source information is the exact signed decomposition (M), the full same-root physical remainder (I)–(K), and the smaller separated-observer feedback contribution. The decisive next question is a noncancelling observation of that signed source defect, not another absolute seed-error estimate. The existing R19 local conormal shape and positive Gram cannot supply the missing denominator by themselves.

## Reading and provenance ledger

- Read PROBLEM.md; OPERATOR.md current activation and context; current expert_guidance/GUIDANCE.md activation/source-scope entries. No project-control action was taken.
- Read the complete current RUNGE_PRICE_ADVICE.md and activation-owned TASK_stage11n.md. Reread the entire INTERFACE.md after its 18:56 UTC observer decision appeared during this work; the current radii/topology, rather than the earlier provisional observer, are used above.
- Fresh native `fact_get(with_proof=true)` readback succeeded for be009 and 0344 using the project-bound default. Initial calls with an explicit project-name argument returned tool errors; no service or configuration was changed.
- Direct accepted-source reading: be009 complete statement; complete P§§1–2, quadrature/source-design portion of §3 through the protected controls, complete §§4–5 and §§7–8, and final simultaneous/error-scope ledger of §9. The detailed curved transmission proof §6 was not reread or reverified; its full accepted same-root measure consequence is the scope reused here.
- Direct accepted-source reading: 0344 complete statement and complete P§§1–9, including its complete kernel, feedback, physical transfer, and final finite-design scope. No fresh correctness verdict is claimed.
- Read R19 complete S.md and P.md, RESULT.md and SELF_AUDIT.md; its source-readings conclusion and GM_BINDING/CONTENTS records were consulted. This is mechanism reading of an AUTHOR candidate, not independent acceptance.
- No theorem was submitted or proved here. No new actors, dispatch, mathematical computation, Goal action, GM mutation, worker-local memory access, frozen-file edit, or external publication occurred. Only this requested advice artifact was written.

Read-version SHA-256 bindings:

| Source | SHA-256 |
|---|---|
| fact_graph/facts/be009316fe50f7a8.md | `289b44b640c9577ccd2abda2601b3755d4131bce0935cb7ff6e1dd738dd4bf67` |
| fact_graph/facts/0344a2af43a272ae.md | `c524ca7fb157b9fd6d1ead3c1aba1cc7d911abce25f5d6466b2560004d367c0d` |
| workers/stage11r2a/public/atomic_source_margins/S.md | `b37f1dc9af33ed58e127e4d2d8335fbf8acbbe99975de0aeb9d0ccf2f5992028` |
| workers/stage11r2a/public/atomic_source_margins/P.md | `31513a86bc13541c8a0d228b83f83e6df2847768581a37d836b78e6e3e0d49b1` |
| activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/INTERFACE.md (reread after the 18:56 UTC observer decision) | `943c301372924a7a58b647f88e05fa89d27cf90f9ee8cb004bee5a030f4876e1` |
| activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/RUNGE_PRICE_ADVICE.md | `ace2301c6a181759867e00312127abb31ddeb322db1f0e3a4d08965f716da183` |
