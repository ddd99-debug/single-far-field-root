# Complete inverse and finite-order restart: exact source map

**UNVERIFIED source-reading advice, 2026-10-24.** The generic complete weak solver is available in 9c, and W1/W3 explicitly construct the separate incoming56 operator and forward constants. The missing family-endpoint certificate is an application and quantitative bookkeeping bridge, not a license to identify radius45 with radius56. None of the inspected passages already supplies that certificate for the compensated family. This report does not prove it, assess max's proof, or certify a W4 result.

All citations below are inclusive raw-file line numbers. The paths are relative to the project root; independently checked SHA-256 values and exact reading increments are appended to READING.md. Previous reports remain unchanged.

| Key | Bound local source |
|---|---|
| 9c | materials/history/HISTORICAL_CORPUS/80d6ae03e5d0ed33ef97d6c447609e5246f2d583b1791d06ee870d7d6c5c1736.md |
| W1 | materials/history/W1/PROOF.md |
| W3a | materials/history/W3/files/math/frozen_001/author_001/PROOF.md |
| W3table | materials/history/W3/files/math/frozen_001/author_001/STATE_PRICE_TABLE.md |
| W3b | materials/history/W3/files/math/frozen_001/author_002/PROOF.md |
| affc | materials/history/HISTORICAL_CORPUS/564e8b7342aed0d9816ad4a33cc72e218f1a5336e0ecd9ea7997baa16cdc20b4.md |

Write \(D_e\) for the proposed compensated-family endpoint, without choosing or proving any endpoint here. W1's \(D=D^*\), W3's input \(D_0=D_{\mathrm{W2,new}}\), and \(D_e\) are distinct states. Constants attached to the first two do not become constants for the third by renaming.

## 1. The full weak solver that is actually in 9c

**Hypotheses.** The legal body is bounded, with smooth compact embedded one-sided complete wall and connected complete own exterior; the source also assumes connected material and wall. It allows handles and real interior eigenfrequencies. The wave number is real \(k>0\), the physical plane is \(p=e^{ikd\cdot x}\) with coefficient one, and the normal points from material into fluid (9c:18–52,187–207). The fixed-inverse argument below does not require a transverse zero of \(q\); that hypothesis belongs to later control/rank arguments.

**Operator and spaces.** Choose \(R\) enclosing the body and deformation support, with a free neighborhood of the sphere. On
\[
 X_R=B_R\setminus\overline D,\qquad
 \mathcal V_R=\{u\in H^1(X_R):u|_{\partial D}=0\},
\]
9c defines the entire outgoing form
\[
 \mathfrak a_R^+(u,z)=
 \int_{X_R}(\nabla u\cdot\nabla\overline z-k^2u\overline z)
 -\langle T_R^+\gamma_Ru,\gamma_Rz\rangle .
\]
Every spherical harmonic is retained, with
\[
 (T_R^+)_\ell=k\frac{(h_\ell^{(1)})'(kR)}{h_\ell^{(1)}(kR)},\quad
 \operatorname{Im}(T_R^+)_\ell=
 \frac{1}{kR^2|h_\ell^{(1)}(kR)|^2}>0,\quad \ell\ge0.
\]
The statement and the large-\(\ell\) estimate are at 9c:319–348; the form and invertibility argument are at 350–373.

**Proof mechanism.** Replace \(T_R^+\) by the real diagonal \(-(\ell+1)/R\) and remove the negative mass term. The resulting gradient/positive-sphere form is coercive. The volume mass is compact relative to \(H^1\), and the sphere difference is compact \(H^{1/2}\to H^{-1/2}\) because its multipliers are \(O((\ell+1)^{-1})\). The complete truncated fluid is connected by rerouting exterior excursions in the free spherical collar. Thus the original form has Fredholm index zero. Imaginary energy kills every outer trace coefficient of a homogeneous solution; full outgoing extension and continuation in the actual connected fluid kill its kernel (9c:350–373).

This is an inverse \(\mathcal V_R^*\to\mathcal V_R\), with the full weak dual as data space. A boundary lift also solves nonzero Dirichlet trace data. The source explicitly records \(H^1\) data bounds and, in smaller complete wall collars, \(H^{N+2}\) estimates from \(H^N\) local forcing plus the weak \(H^1\) bound, at each fixed finite \(N\) (9c:375–385). W1:76–84 spells out the supported \(H^{1/2}\to H^1\) lift and its solution formula. No interior single-layer invertibility is needed.

**What can be inherited:** a complete arbitrary-enclosing-radius solver mechanism on a specified legal body. **What is not written here:** a numerical norm, a radius45-to-radius56 comparison, or a uniform norm for the proposed family.

## 2. Incoming56: direct sources and the radius distinction

W1:224 defines \(K_{D,56}\) as the norm of the complete incoming inverse on
\[
 \{u\in H^1(B_{56/k}\setminus\overline D):u|_{\partial D}=0\}.
\]
It uses all conjugated outgoing sphere56 multipliers, repeats the complete Fredholm/energy argument, and explicitly distinguishes \(K_{D,56}\) from \(K_{D,45}\). It asserts no bound uniform in \(h\). Its actual state is the frozen \(D=D^*\) (W1:212–224).

W3a:21–31 repeats the construction on the actual W2 endpoint and separately defines
\[
 M_{45}=\|(\mathcal A_{45}^+)^{-1}\|,\qquad
 M_{56}=\|(\mathcal A_{56}^-)^{-1}\|.
\]
W3a:31 expressly limits equality of incoming/outgoing inverse norms under conjugation to the **same radius** and same body, with the corresponding conjugate data and identical norm conventions. It expressly rejects obtaining \(M_{56}\) from \(M_{45}\) or W2's radius45 Neumann estimate.

Conjugation concerns the auxiliary solver and its data. It does not replace the fixed physical incident plane in the outgoing total-field problem. At radius56 the same-radius outgoing inverse can pay the original-plane total-field norm used in the adjoint propagation bound (W1:257–259); the physical load still has to be the original plane's load.

**Endpoint reading:** 9c supplies the general outgoing solver mechanism at \(R=56/k\); W1/W3 show exactly how the incoming inverse is then defined. Applying this to \(D_e\) requires binding that actual body's legality, complete domain, sphere clearance, spaces and norm conversions. Copying the old \(K_{D^*,56}\) or \(M_{56}(D_0)\) is not that application.

## 3. Local neighborhoods, compact families, and what counts as a bound

9c II.1 uses a fixed compact support \(K\Subset B_R\) and a small \(C^6\) displacement \(b\), identity near the entire sphere. It defines
\[
 F_b=I+Db,\quad j_b=\det F_b,\quad C_b=j_bF_b^{-1}F_b^{-T}.
\]
The full pulled form uses \(C_b,j_b\) and the unchanged exact sphere operator. Its original-plane load is fixed (9c:1005–1077). Finite matrix differentiation gives ellipticity and coefficient bounds, then
\[
 \|\mathcal A(b)-\mathcal A(c)\|_{\mathcal V_R\to\mathcal V_R^*}
 \le c_R\|b-c\|_{C^1}.
\]
The source applies a Neumann series about the actual reference inverse (9c:1079–1137). These are local estimates on a specified fixed space, not compactness of an infinite-dimensional bounded ball.

W3a:33–38 makes the quantitative local choice explicit: separately require \(M_{45}c_{45}b_{\rm safe}\le1/4\) and \(M_{56}c_{56}b_{\rm safe}\le1/4\), together with its geometric restrictions. Both **pulled** inverses are then bounded by \(4M_a/3\). Physical/reference conversions are separately charged. W3table:11–13 records these distinct bounds.

The following three statements must remain separate:

| Scope | What the inspected sources provide | What remains for the family use |
|---|---|---|
| One actual endpoint | Generic full solver plus an independently defined inverse norm; finite-order local estimates. | Instantiate on \(D_e\), record its forward constants and conversions, and assemble the restart data. |
| One small neighborhood of a reference state | A coefficient perturbation estimate and a Neumann condition giving the displayed local bound. | Prove the relevant family portion lies in that particular neighborhood; no whole-path inclusion is inherited. |
| A compact fixed-\(h\) family | Local mechanisms that could support a finite-cover argument once parameter continuity, legal domains and nondegenerate pullbacks are supplied. | A compactness assertion alone does not supply the requested bound: exhibit the local reference norms, perturbation constants, admissible neighborhoods/cover, physical/reference norm factors and the finite maximum actually used. |

The last row describes a worker obligation, not a family-bound proof in this report. In particular, naming \(\sup_\tau M_{56}(D_{\rm fam}(\tau))\) does not record its finiteness mechanism or the paid constants. A reference inverse norm is a legitimate independent forward datum once its operator, spaces and finiteness have been established; it is not defined by success of a control. It need not be presented as a computed numerical value.

The source's finite-family higher-order comment is explicitly local, and it disclaims compactness of an obstacle class (9c:1354–1367). Affc's finite regraph partition likewise prevents any automatic inference that the entire radius path stays in W3's original small graph ball (affc:1175–1185). No cover or radius-transfer bridge is constructed here.

## 4. Exact elliptic and kernel inputs for a finite-order restart

**Complete collar estimate.** 9c II.2 fixes nested complete fluid-side collars, away from the artificial sphere, with a finite smooth flattened atlas and positive separations. For zero wall trace it establishes
\[
 \|w\|_{H^4(W_i)}
 \le C_4\big(\|L_bw\|_{H^2(W_{i+1})}+\|w\|_{H^1(X_R)}\big).
\]
Its dependencies are the charts, collar separations, \(k\), a lower ellipticity bound and finite \(W^{3,\infty}\) coefficient bounds (9c:1139–1170). Tangential difference quotients and recovery of the highest normal derivative, including the weak-solution and complex-valued cases, are detailed at 1172–1232. Leibniz bounds for difference forcing are at 1234–1243. This is stronger than saying \(H^1\) convergence gives strong conormal convergence.

9c II.3 derives the strong field/difference/derivative bounds from the weak inverse and these estimates, rather than assuming the strong norms are finite (1269–1358). For each fixed higher \(s\), it specifies forcing in \(H^{s-2}\), coefficient bounds through \(s-1\), and a sufficiently high finite displacement norm (1360–1367). W3a:56 uses \(H^{m+4}\), coefficients through \(m+3\), and conservative \(C^{m+6}\) displacement input. Neither text gives all high-order prices uniformly from a \(C^6\) safety bound.

**Scalar normal and area.** 9c:1371–1431 proves
\[
 q_{\Phi D}\circ\Phi=|D\Phi^{-T}\nu|\,\partial_\nu(U_{\Phi D}\circ\Phi)
\]
and the \(H^4\to H^{5/2}(\partial D)\to C^1\) normal-trace route. There is no area factor in that scalar identity. Physical area instead transforms by \(J_{\rm surf}=\det(D\Phi)|D\Phi^{-T}\nu|\) (W1:54–60; W3a:50–58). A restart needs its actual chart density and reciprocal derivatives as well as its scalar conormal bounds.

**Poisson/FF4 kernels.** 9c:472–546 defines the complete Green kernel by the full solver, obtains transpose reciprocity without conjugation, and gives
\[
 E_D^+g(x)=\int_{\partial D}P_y(x)g(y)\,dS_y.
\]
It proves separated smoothness, including any fixed mixed boundary/observation derivatives, and the complete FF4 kernel with the stated \(4\pi\) convention. W3a:210–215 records how finite source-kernel orders are priced from actual DtN/trace, normal and atlas bounds, with observation derivatives taken first. The kernel is a complete-solver kernel, not a three-column surrogate.

## 5. Independently defined forward constants and their consumers

| Quantity | Exact source definition or estimate | Endpoint qualification still needed |
|---|---|---|
| Weak inverse, load and lifted Dirichlet solver | W1:23–41,76–84: \(P=\|\ell_p\|\), \(K_B\), \(C_{\rm lift}\), \(C_{\rm Aext}\), and \(Lg-A^{-1}\mathcal A(Lg,\cdot)\). The observation bound uses \(C_{\rm obs}(1+K_BC_{\rm Aext})C_{\rm lift}\). | These displayed constants are macro-body constants. Rebuild inner-body versions on \(D_e\); the fixed outer \(B\) keeps its own constants. |
| Strong collar and conormal bounds | W1:34–60 gives \(U_4=C_4K_BP\), \(D_4=C_4(C_LU_4+K_B^2c_AP)\), and the separate normal/area multipliers. 9c II.2 supplies the elliptic dependencies. | Use the actual endpoint atlas/coefficient bounds and the orders consumed. |
| Incoming weak surface-source operator | W1:224–230; W3a:123: pull an arbitrary real \(X^*\) functional through sphere48 outgoing extension, obtaining \(\psi\in H^{-1/2}(S_{48/k})\); solve \((\Delta+k^2)v=-\psi\delta_S\) with zero whole-wall trace and incoming condition. \(C_v=M_{56}C_{\rm tr,48}C_{\rm obs,48}\). | Define the endpoint \(M_{56}\) and trace constants on the full domain. The source is in the weak dual; no global high regularity is asserted across its jump. |
| Adjoint normal trace | W1:230; W3a:123: the source vanishes near the whole wall, so a source-free \(H^6\) collar estimate and normal trace give \(\|a_\xi\|_{H^4}\le C_aC_v\|\xi\|\). | Pay the endpoint \(H^6\) elliptic/trace factors and collar-source separation. |
| Physical \(H^4\) tests and propagation | W1:214–216,241–275,279–298; W3a:58,66,130–144: actual \(q\)-chart, \(q^{-1}\) only on support, physical density, \(C_{\rm test},C_0,D_0,A_0\), cap solve, finite fluid corridors, square-root recursion and \(C_Q\). | Incoming invertibility alone does not provide these constants. Record actual nonzero support, cap/corridor margins, step count and norm comparisons. Old corridors need not cover the whole family. |
| Smoothing and all used profile orders | W1:302–334; W3a:146–167: \(C_{\rm sm}\) from first source derivatives of the physical kernels; \(C_{\rm mol,4}\) and each \(C_{\rm mol,m}\) from density/chart derivatives. | Rebuild the actual density and support. \(H^4\) pays its stated lower orders, not \(C^6\) for free. |
| Upstream \(Y_2\) and stronger-observation restart | W3a:364–380; W3table:41: sphere45 outgoing extension to \(Y_2\) has gap \(0.5/k\); for a \(Y^*\) dual use source45.75, pairing45.625, newly paid collars/corridors and the same separately defined incoming56 inverse. | Rebuild \(C_{\rm obs},C_{\rm tr},C_Z,C_{\rm prop},\beta_2,C_{Q,2}\) and actual upstream ratio at \(D_e\). Do not represent an arbitrary \(Y^*\) dual directly by an unproved regular volume source. |

W3b:88–139 provides independently defined stronger observer kernels on the original housing and the complete fixed-\(h\) transfer constants. Its line 119 expressly uses the source representation only on the initial body; it is not a ready-made family-endpoint \(Y_2/e\) bound. The generic full-solver bound is a different possible forward input, with its actual norm and positive denominator paid. W3a:115 explicitly allows such a direct full-solver initialization at its own \(D_0\). No endpoint ratio is established in this report.

The optical denominator and residual positivity are additional restart obligations, not consequences of the incoming inverse. W3a:91–104 uses fixed-\(B\) data together with its descending-endpoint residual reserve. Any use at \(D_e\) must check the corresponding hypotheses. If the actual endpoint residual is zero, the task requires the exact-match branch instead of normalized division (PROBLEM:110).

## 6. Complete inverse versus reduced inverses

Affc:1143–1155 reconstructs the complete weak inverse from the infinite complement \(W\), its inverse \(M_W\), all lift/moment map norms, and the three-dimensional matrix inverse. Its actual full bound is
\[
 \|\mathcal B_{\rm full}^{-1}\|_{H^1{}^*\to H^1}
 \le C_m\left(1+\frac{2}{kg_Kt_h^2}\right)=M_{\rm full}(h).
\]
The small matrix estimate alone is not this bound. The fixed-\(h\) constant retains the complement, receiver and resonances; it can be very large. Its finite-order recursion is at 1156–1173. This is the historical outgoing-family input; it is not a separately constructed incoming56 bound.

9c:712–737 constructs only an elliptic left parametrix \(ES=I+R_\infty\) for the layer operator and explicitly allows a resonant finite-dimensional kernel. Therefore it neither asserts nor needs \(S^{-1}\). The complete weak inverse in §1 is the solver that pays the global correction. No three-mode truncation, single-layer nonresonance, deletion of hidden fluid, or removal of angular modes is justified.

## 7. Precisely the remaining worker bridge

For an **endpoint-only** restart certificate, the new work is to bind the actual \(D_e\) and its finite-order geometry to the full \(45/56\) weak spaces, define and justify its separate forward inverse norms and physical/reference conversions, then carry the collar, trace, kernel, actual \(q\)/density, corridor, optical and upstream data listed above. The source passages identify all of those ingredients; none records their completed assembly for this endpoint.

If the worker instead asserts a **whole-family** incoming56/restart bound, it additionally owes the common finite-order parameter/pullback control and a paid family bound or explicit finite collection of local estimates. Endpoint existence, continuity, and a compact interval are not interchangeable with that recorded certificate. Conversely, PROBLEM:125–133 permits an endpoint certificate when incoming/control machinery is not consumed earlier; there is no source-based reason here to impose a whole-family control-price theorem solely to state an endpoint restart.

This source map does not establish the family endpoint, a residual comparison, a budget, or any of these new bridges. Historical source/six-root evidence and native BLOCKED boundaries are unchanged.
