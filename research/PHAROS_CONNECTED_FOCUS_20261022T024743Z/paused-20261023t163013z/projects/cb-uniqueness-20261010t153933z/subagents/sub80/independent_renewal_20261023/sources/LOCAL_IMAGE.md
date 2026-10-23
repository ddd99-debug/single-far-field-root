ADVICE_ONLY — sub68 — 2026-10-23 UTC — execution_backend: PHAROS.

The on-image lead survives as a **coupled smooth-division condition**, not yet a finite-loss theorem for the physical source. The complete operator has an explicit order-zero remainder. At \(T_0\ne0\), its characteristic curve requires a nonlocal trace condition after elliptic inversion. At \(q=T=0\), the value compatibility is automatic for the physical source, but the full first-jet equation retains the nonlocal DtN response. No actual outer transverse chart or successful correction is supplied here.

This continues the previously received PHASE_ZERO_MICROLOCAL advice and sub70's complete synthesis, under user receipt \(71a13ae320149057\). The formulas used from closurephase R1 are bound to AUTHOR \(48f149704fd9023b\), still unverified with no fact_id. Their needed transport, normalization and factorization identities are checked below. This is not its native whole verification or closurephase R2's global correction task.

Fix one actual nested pair, \(\Gamma=\partial D,\Sigma=\partial B\), with the original unit plane, complete outgoing problems, physical area and unchanged master \(X\). Write
\[
 q=q_B,\quad T=U_D|_\Sigma,\quad \Lambda=\Lambda_B^+,\quad
 C_a=(E_D(q_Da))|_\Sigma,\qquad a,b\ \hbox{real}.
\]
All operators below belong to this same frozen pair. Assume, only for the local analysis, \(q(y_0)=0\) and \(\operatorname{rank}_{\mathbb R}D_\Sigma q(y_0)=2\). Native ac6's marked transverse charts are **inner** \(q_D\) charts. Its initial axisymmetric outer torus has rank at most one for \(D_\Sigma q_B\); the moved outer wall has no certified rank-two zero in that statement. Native 9c's genericity permits an empty zero set and does not certify this particular state.

**Exact complete operator.** Use R1's normalized notation
\[
 r=|q|^2,\quad m=\int_\Sigma r>0,\quad \rho=r/m,\quad
 \Pi=\gamma\|F_{U_B-U_D}\|_2^2,\quad c=\Pi/m,\quad
 \Phi=\Im(\bar qT),\quad \Psi=\Phi-cr,\qquad
 P_\rho f=f-\rho\int_\Sigma f,\qquad \gamma=k/(16\pi^2).
\]
The operator considered is the derivative of the pulled **density**
\(\Psi\,dS\) for independent normal velocities, with zero tangential relabeling. Put
\[
 T_2=T-2icq,\qquad
 \alpha=\Im(\bar qT_2)=\Phi-2cr,\qquad
 d_0=\Im(\bar q\Lambda T)+cHr,\qquad
 I a=-\Im(\bar qC_a).
\]
Then the entire R1 centered operator is exactly
\[
 \boxed{\ \mathcal A^\circ(a,b)
 =P_\rho\{I a+d_0b+\Im(\overline{T_2}\Lambda(qb))\}. \ }       \tag{1}
\]
Here \(H=\operatorname{div}_\Sigma N\). In particular, the complete radiation part of \(\Lambda\), the inner transfer, curvature and both normalization integrals remain.

The verification is short. Exterior uniqueness gives
\(\partial_NU_D=q+\Lambda T\). The physical laws are
\(\dot T=-C_a+b(q+\Lambda T)\),
\(\dot q=-\Lambda(qb)-Hbq\), and \(\dot{dS}=Hb\,dS\).
Their product rule gives R1 S4; the curvature in the raw phase density cancels. The density derivative of \(r\) is
\(\mathcal B b=-2\Re(\bar q\Lambda(qb))-Hbr\).
Differentiating \(m\) as well as \(r\) gives
\[
 \mathcal A^\circ=P_\rho(\mathcal A-c\mathcal B).
\]
Expanding \(\Im(\overline{T-2icq}\Lambda(qb))\) proves (1), including its factor two. The optical identity \(\int\Phi=\Pi\) follows from native edce's complete source pairing and the two actual optical laws. A scalar-pullback derivative instead equals \(\mathcal A^\circ-Hb\Psi\); it must not be substituted for this density operator.

Choose once a real, invertible positive elliptic operator \(\mathcal Q\) of order one on the complete surface with principal symbol \(|\xi|_g\), for example \((1-\Delta_\Sigma)^{1/2}\). This is a preconditioner, not a replacement for \(\Lambda\) or the physical observer. Define
\[
 \mathcal E_0=\Lambda+\mathcal Q,\qquad
 Kb=d_0b-\Im\bigl([\overline{T_2},\mathcal Q](qb)\bigr)
                  +\Im\bigl(\overline{T_2}\mathcal E_0(qb)\bigr).       \tag{2}
\]
The commutator means \(M_{\overline{T_2}}\mathcal Q-\mathcal Q M_{\overline{T_2}}\).
Native 9c's full symbol calculation gives \(\Lambda\in\Psi^1\) with principal symbol \(-|\xi|_g\); thus \(\mathcal E_0\) and \(K\) have order at most zero. Its smooth imaginary radiation kernel is still inside \(\mathcal E_0\). Because \(\mathcal Q\) is real,
\[
 d_0b+\Im(\overline{T_2}\Lambda(qb))
       =\mathcal Q(\alpha b)+Kb.                              \tag{3}
\]
Equations (1)–(3) are exact, including low frequencies and global smooth kernel terms. Changing the preconditioner changes \(K\) and all subsequent right sides together.

For a complete mean-zero density target \(w\), the whole equation is equivalent to
\[
 \alpha b+Sb=g_{a,\lambda},\qquad
 S=\mathcal Q^{-1}K,\qquad
 g_{a,\lambda}=\mathcal Q^{-1}(w-Ia+\lambda\rho),\quad \lambda\in\mathbb R .
                                                                    \tag{4}
\]
The scalar is ultimately \(\lambda=\int_\Sigma(Ia+\mathcal Q(\alpha b)+Kb)\); it is not an arbitrary function. The separated inner map is smoothing at this fixed positive gap, with its full inverse and gap-dependent constants.

**When \(T_0\ne0\).** In exact coordinates \(z=q=x+iy\), writing \(T=u+iv\),
\[
 \alpha=xv-yu-2c(x^2+y^2),\qquad
 d\alpha(0)=v_0\,dx-u_0\,dy\ne0 .
\]
Thus \(\mathcal C=\{\alpha=0\}\) is one smooth local curve. For fixed complete controls/data, the precise smooth-division compatibility is
\[
 \operatorname{tr}_{\mathcal C}(g_{a,\lambda}-Sb)=0,\qquad
 b=\frac{g_{a,\lambda}-Sb}{\alpha}\quad\hbox{smoothly across }\mathcal C .
                                                                    \tag{5}
\]
Vanishing of the numerator on the entire curve is sufficient for its smooth division: in coordinates \(t=\alpha,s\),
\(h(t,s)=t\int_0^1\partial_t h(\theta t,s)\,d\theta\).
The quotient must still equal the same \(b\) entering \(Sb\). This is an equivalent coupled division/trace system for the preconditioned equation, **not a source-only range criterion or a solved inverse**.

The distinction between local and complete data matters. Equations (4)–(5) describe the chart restriction of a complete equation with global extensions fixed. \(S\), \(\mathcal Q^{-1}w\), the inner transfer and \(\lambda\) retain exterior-chart information. Local divisibility alone does not establish the original equation on the whole wall, or even allow one to discard its nonlocal tails. A cutoff calculation must retain its commutators and the contributions of the controls outside the chart.

The previous one-derivative estimate applies on the multiplication image:
\[
 \|b\|_{H^s}\le C_s\|\alpha b\|_{H^{s+1}}
\]
for fixed integer \(s\ge0\) and smooth controls compactly supported in this chart, with chart/metric constants included. In \(t=\alpha\) coordinates its elementary proof uses
\(\Re\langle\partial_t(tb),b\rangle=\|b\|_2^2/2\); differentiated versions have positive shift \(j+\tfrac12\). For the **complete** operator, (4) instead leaves the debit \(\|Kb\|_{H^s}\) on the right, alongside \(w,Ia,\lambda\rho\) and localization terms. Since \(K:H^s\to H^s\), this term has not been absorbed. Equivalently, \(S\) gains one derivative and division spends it. Its being lower order before division does not automatically make the correction small or compact in the desired estimate. A coercive estimate on the compatible subspace, with any kernel handled, is the missing finite-loss step. Constants already depend on inverse transversality and \(|T_0|^{-1}\).

Here is the **physical source test**. For the centered correction \(w=-\Psi\),
\[
 g_{a,\lambda}
 =\mathcal Q^{-1}\{-\alpha+(\lambda-\Pi)\rho-Ia\}.             \tag{6}
\]
On the characteristic curve,
\[
 \Psi|_{\mathcal C}=cr,\qquad \Phi|_{\mathcal C}=2cr.         \tag{7}
\]
If the actual residual is nonzero, Rellich and the complete FF4 imply \(\Pi>0\), so these do not vanish on the punctured curve. Both vanish at \(y_0\), but their zero curves differ from \(\mathcal C\) at quadratic order. Choosing the scalar \(\lambda=\Pi\) would remove the raw difference in (6); it does **not** imply \(\mathcal Q^{-1}\alpha\) vanishes on \(\mathcal C\), and that scalar choice must still agree with the global control equation. For the uncentered operator the analogous formula has characteristic coefficient \(\Phi\), no optical projection, and no \(\lambda\). Even there, \(\Phi|_{\{\Phi=0\}}=0\) does not imply the required trace of \(\mathcal Q^{-1}\Phi\) vanishes.

A useful necessary check before (5) is the exact value equation. Put \(V_0=\Lambda(qb)(y_0)\). For \(w=-\Psi\),
\[
 \mathcal A^\circ(a,b)(y_0)=\Im(\overline{T_0}V_0)=0,
 \quad\text{equivalently } V_0/T_0\in\mathbb R.              \tag{8}
\]
It is a constraint on the entire DtN response, not on \(b(y_0)\). R1's genuine real supported directions, or directly 9c's leading kernel with transverse \(Dq\), show this value response is not identically zero. At transverse \(q=0\), two nearby punctured point-kernel values have independent real directions; fixed small real bumps preserve that determinant. This checks the use of real controls without assigning complex velocities. It neither separates the physical source nor pays a spatial inverse. No condition in (5) has been verified on the actual source by (7) or (8).

**When \(q=T=0\).** The exact value of every first variation in (1) is zero, and the physical target also vanishes there. There is a further concrete jet test. Write, in \(z=q\) coordinates,
\[
 T(z)=A_1z+A_2\bar z+O(|z|^2),\quad
 C_0=C_a(y_0),\quad L_0=(\Lambda T)(y_0),\quad b_0=b(y_0).
\]
Since \(r,\rho,\Psi=O(|z|^2)\), differentiation of (1) gives, for every \(\zeta=dz\),
\[
 d\mathcal A^\circ(y_0)(\zeta)
 =\Im\!\left[\bar\zeta\{
       -C_0+b_0L_0+(\overline{A_1}+2ic)V_0-A_2\overline{V_0}
                         \}\right].                       \tag{9}
\]
The projection and curvature terms have zero first jet here; the \(2icV_0\) term survives from differentiating the conormal normalization. The actual target \(-\Psi\) has zero first jet. Therefore any exact correction must satisfy the two-real-component equation
\[
 \boxed{\,C_0=b_0L_0+(\overline{A_1}+2ic)V_0-A_2\overline{V_0}\,}.       \tag{10}
\]
Neither \(L_0\) nor \(V_0\) is determined by \(T_0,q_0\). Nor is \(C_0\) a freely assigned complex actuator. This is a necessary control-compatibility equation, not a claim that the actual source fails it.

The characteristic multiplier now starts with
\[
 \alpha_2=(\Im A_1-2c)|z|^2+\Im(A_2\bar z^2).              \tag{11}
\]
Its quadratic eigenvalues are \(\Im A_1-2c\pm|A_2|\). Conditional on these values, it can have a definite isolated quadratic zero, two crossing branches, or a degenerate leading form requiring higher jets. For a nondegenerate saddle, smooth multiplication divisibility requires vanishing on both local branches. For a definite quadratic zero, value or first-jet vanishing alone is insufficient; the smooth quotient imposes higher-jet conditions as well. Transversality of \(q\) supplies none of these \(T\)-jet classifications or a uniform loss order. In every case the condition is still \(g_{a,\lambda}-Sb\in\alpha C^\infty\), with the complete \(S\), not divisibility of \(\Psi\) itself. In particular the complete phase output may have a linear term (9) even though its principal coefficient and physical source vanish quadratically.

The R1 mixed identity also survives:
\[
 \mathcal M^\circ(a,b)(y_0)=\Im(C_0\overline{V_0}).
\]
This follows by differentiating the inner density \(-\Im(\bar q C_a)dS\); at \(q=0\) the optical mixed corrections vanish. R1 constructs actual real directions making it nonzero. It prevents promoting the linear value condition at a common zero into a nonlinear obstruction, and gives no automatic linear or nonlinear correction price.

The concrete next test needs **one certified actual outer chart** on the frozen first-output pair, including \(q=0\), a lower bound for the least singular value of \(Dq\), the physical metric/area and chart size. It then needs the actual \(T_0\) and \(T\)-jets, \(H,m,\Pi,\Lambda T\), the complete outgoing \(\Lambda\), and the inner transfer kernel. For \(T_0\ne0\), evaluate the trace equation (5) with the exact finite-source \(T\), the global scalar and all tails retained, then test an on-image estimate controlling the order-zero debit. For a common zero, begin with (10)–(11) and retain the higher compatibility conditions. Any chosen supported directions require their actual determinant and ordinary high-derivative costs. None of this data is replaced by an inner ac6 chart, a leading-source surrogate, or a vanishing point value.

This return supplies the explicit complete compatibility system and its physical-source/jet tests. Actual occupancy, satisfaction of the nonlocal condition, a finite-loss estimate, affordable geometry and a favorable master-\(X\) residual pairing remain unresolved. Boundary diagnostic compatibility is not the residual-price inequality; no bounded \(X'\) lift or point-concentration separator is asserted.

Complete attached evidence: [read/source ledger](PHASE_LOCAL_IMAGE_READ_LEDGER.md), [every input SHA-256](PHASE_LOCAL_IMAGE_SOURCES/SOURCE_HASHES.sha256), and [native/source binding checks](PHASE_LOCAL_IMAGE_SOURCES/NATIVE_BINDINGS.json). Source snapshots and exact native payloads are retained under [PHASE_LOCAL_IMAGE_SOURCES](PHASE_LOCAL_IMAGE_SOURCES/). No theorem becomes a fact from this advice.
