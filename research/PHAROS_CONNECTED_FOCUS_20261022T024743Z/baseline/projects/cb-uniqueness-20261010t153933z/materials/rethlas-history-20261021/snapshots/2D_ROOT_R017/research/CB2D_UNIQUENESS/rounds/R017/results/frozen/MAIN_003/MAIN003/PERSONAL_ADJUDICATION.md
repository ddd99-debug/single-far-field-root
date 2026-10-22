# R017 MAIN003 — actual-source adjudication after the nonleading challenge

Date: 2026-10-21 UTC. Original main 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf; problem cb2d/CB2D-R001-20261016. Activation CB2D-R017-20261021T073820Z-74452e8e. Original T0 07:38:20 UTC and hard end 13:38:20 UTC are unchanged. RH_MODE=RETHLAS_ONLY; TERMINAL_DUAL_TRACK. Requested gpt-6-astra/ultra; backend weights UNKNOWN.

**Verdict: CHECKPOINT.** I recommend bounded freezing of the supplied routes and this numerical seed as current terminal leads. The reason is the explicit compensation and missing physical closure established below, not the authors' returns, the reviewer's recommendation, elapsed time, or a claim of mathematical exhaustion. No new individual pair is excluded here. No second equal-data material, certified near-root, complete N2[2], or terminal U/B candidate has been obtained.

This is the original main's mathematical decision for coordinator assessment. No Goal, publication, shutdown, or subsequent round action is performed or claimed.

## 1. Actual objects, sources, and evidence boundaries

Fix the original \(k>0,d\in S^1,p(x)=e^{ikd\cdot x}\) with coefficient one. For each original legal material \(j\), let \(U_j=p+s_j\), \(q_j=\partial_{\nu_j}U_j\), and \(F_j\) be its actual field, full-wall source and complete complex far field. Only \(s_j\) is outgoing. The physical conventions are

\[
L_k=\Delta+k^2,\qquad \Phi_k=\frac i4H_0^{(1)},\quad
L_k\Phi_k=-\delta,\qquad
U_j=p-S_jq_j,\qquad
F_j(\theta)=-\int_{\partial j}e^{-ik\theta\cdot y}q_j(y)\,ds_y.
\tag{1.1}
\]

All Hankel regular and logarithmic parts and all angular modes are retained. For strict nesting \(\overline D\subset\Omega\), set
\[
A=\Omega\setminus\overline D,\quad \Gamma=\partial D,\quad
\Sigma=\partial\Omega,\quad
\delta=\operatorname{dist}(\Gamma,\Sigma)>0.
\]
The outward annular normal is \(-\nu_D\) on \(\Gamma\) and \(\nu_\Omega\) on \(\Sigma\). A hypothetical equal-data pair has \(U_D=U_\Omega\) in the exterior of \(\Omega\); \(w=U_D|_A\) is then a nonzero complex zero-Dirichlet eigenfield. Its real phases are independent: a real phase vanishing on an open set would continue to the connected exterior of \(D\), where a nonzero real part of the original unit plane cannot be canceled by the decaying scattered field. This uses decay, not an assertion that the conjugate scattered field satisfies outgoing radiation.

N2[2] additionally requires the COMPLETE real Dirichlet kernel of \(A\) to have dimension two. None of the identities below replaces a larger complete kernel by two selected modes. General X2 hidden-fluid fields are not identified by these annular calculations.

The current carrying byte bindings are:

| Object | SHA256 | Evidence used here |
|---|---|---|
| MAIN001 | cb977ba346485615e49c9d4433c2f44e581bec849f5252264ae75fbf54f94dc4 | Prior complete author proof; current §1 attribution check. R003 inspected only its stated ranges. |
| MAIN002 | d8fcdf24784aba07bb807bbe6d85d52ddcd8edb541807f97d4f0455ff7edb666 | Prior complete author proof, current carrying-range recheck; now one R003 scoped analytical reconstruction. |
| P002 proof | 3ea27cdb59c6107c66af1f783d04c115a148f521a9918a823c9d89416e5e2e9c | Fully read this stage; its §§3–8 have the specific R003 analytical reconstruction. |
| R003 first report | 87b75ea3f726a118157acd791728d01a2b4924088e9dd6af484f37bb66b92b93 | Immutable first report frozen 09:10:00.8359517 UTC; not a terminal acceptance. |
| R003 final challenge | ed6b7f9d6ae0e39ed42ef11f236d0391a95a8f2a6465dd27d2fa0be102de9a15 | Complete reconstruction and exact review boundaries read. |
| R003 new addendum | 3f599ab06972126dd0a358dcc326b4743c9dcb67e901a9849d3ac447410c769c | Separate NEW AUTHOR calculation, reconstructed in §2 below; not included in its author's independent PASS. |
| C001 proof | 870c3093df8e098e0b7c485b31510d805572935785eb521a09fde457b54d91c0 | Prior full read reused by exact identity; numerical and analytic scopes separated in §5. |

All 90 file entries in the two newly delivered frozen manifests match their hashes and sizes. All 18 entries in the original MAIN001/MAIN002 checksum lists remain unchanged. This is byte evidence, not mathematical acceptance. The reading ledger distinguishes current full reads, exact prior-reading reuse, partial reads, and metadata-only checks.

## 2. Personally reconstructed new connection: one obstacle already pays the translation skew

### Statement and scope

For ANY one actual original material \(D\), let \(W=U_D\) in its exterior and \(W=0\) in \(D\). Then \(W\in H^1_{\rm loc}\) and
\[
L_kW=q_D\delta_\Gamma.
\tag{2.1}
\]
Put \(\alpha=(\Re q_D,\Im q_D)\), \(W_{\mathbb R}=(\Re W,\Im W)\), and, for every real translation \(h\),
\[
M(h)_{ij}=\int_\Gamma\alpha_i(x)W_{\mathbb R,j}(x+h)\,ds_x,\qquad
N(h)=M(h)-M(-h)^T.
\]
Define
\[
B_N=N_{11}+N_{22}+i(N_{12}-N_{21}),\qquad
A_N=N_{11}-N_{22}+i(N_{12}+N_{21}).
\]
The R003 addendum asserts, and the following calculation reconstructs,
\[
\boxed{\begin{aligned}
B_N(h)&=\frac i{4\pi}\left[e^{ikd\cdot h}\|F_D\|_2^2
                   -\int_{S^1}e^{ik\theta\cdot h}|F_D(\theta)|^2\,d\theta\right],\\
A_N(h)&=-2i\sin(kd\cdot h)\,F_D(-d).
\end{aligned}}
\tag{2.2}
\]
There is no second material, small-translation requirement, or kernel assumption in (2.2). This is a D-level identity/diagnosis; the new addendum and this main reconstruction remain author work, not a new fresh nonauthor acceptance.

### Proof with both sources and the incident contribution

Choose \(C_R\) enclosing both \(D\) and \(D-h\). Apply weak Green duality to \(W_h(x)=W(x+h)\) and \(W\). Since both source distributions act on \(H^1\) traces, arbitrary coincident arcs, tangencies and crossings cause no additional omitted half-traces. One obtains
\[
\begin{aligned}
B_N(h)
 &=\int_\Gamma \overline{q(x)}W(x+h)\,ds_x
       -\int_\Gamma q(y)\overline{W(y-h)}\,ds_y\\
 &=\int_{C_R}\left[U(x+h)\partial_r\overline U
                      -\overline U\,\partial_r U(x+h)\right]ds,\\
A_N(h)
 &=\int_\Gamma q(x)W(x+h)\,ds_x-\int_\Gamma q(y)W(y-h)\,ds_y\\
 &=\int_{C_R}\left[U(x+h)\partial_r U-U\,\partial_r U(x+h)\right]ds .
\end{aligned}
\tag{2.3}
\]
This is zero extension with a surface source, not physical source-free continuation into \(D\). Both terms in each source difference are essential.

On the exterior of a sufficiently large circle,
\[
z_h(x)=U(x+h)-e^{ikd\cdot h}U(x)
\]
is outgoing, with full far field
\[
H_h(\theta)=(e^{ik\theta\cdot h}-e^{ikd\cdot h})F_D(\theta).
\tag{2.4}
\]
The coefficient \(e^{ikd\cdot h}\) comes from the SAME coefficient-one original plane; it is not a freely adjustable second incidence. In particular \(H_h(d)=0\).

The total self-flux on \(C_R\) is zero by the real-coefficient Green identity and the zero material-wall value. The remaining sesquilinear cap in (2.3) is
\[
\lim_{R\to\infty}\int_{C_R}
       (z_h\partial_r\overline U-\overline U\,\partial_r z_h)
 =H_h(d)-\frac i{4\pi}\int_{S^1}H_h\overline{F_D}.
\tag{2.5}
\]
To check the sign and constant directly, the plane contribution is
\(\int(-ik\,d\cdot n\,z_h-\partial_nz_h)e^{-ikd\cdot x}=H_h(d)\).
The scattered cross contribution has radial leading factor \(-2ik\);
the original far-field prefactor has squared modulus \(1/(8\pi k)\).
Thus it is exactly \(-i(4\pi)^{-1}\int H_h\overline{F_D}\).
For the bilinear cap the outgoing-outgoing leading terms cancel and its limit is \(H_h(-d)\). Substitution of (2.4) proves both lines of (2.2), including the second phase.

As a separate consistency check, if
\[
G(h)=\int_\Gamma\overline{q(x)}W(x+h)\,ds_x,
\]
then \(L_hG\) is the complete self-source measure
\[
\iint_{\Gamma^2}\overline{q(x)}q(y)\delta(h-y+x)\,ds_xds_y.
\]
The forcing of \(\overline{G(-h)}\) is the same after interchanging \(x,y\). Their difference is homogeneous in \(h\), consistently with the complete characteristic-circle expression in (2.2). This is not the different, nonzero cross-wall source measure from P001.

For \(h=te\), \(e\perp d\), solve the four real scalar relations:
\[
N(te)=\frac1{8\pi}
\begin{pmatrix}S(t)&C(t)\\-C(t)&S(t)\end{pmatrix},\quad
S=\int\sin(kt\theta\cdot e)|F_D|^2,\quad
C=\int(1-\cos(kt\theta\cdot e))|F_D|^2.
\tag{2.6}
\]
Here \(C(t)>0\) for every \(t\ne0\): an actual nonempty material has nonzero analytic \(F_D\), and the factor \(1-\cos(kt\theta\cdot e)\) cannot vanish on an angular open arc. This retains all source zeros; it assumes no pointwise nonvanishing of \(q_D\).

### Join with the second wall

At a hypothetical nested match and \(|h|<\delta\), MAIN002's separate weak identity gives
\[
M_\Sigma(h)=M_\Gamma(h)-M_\Gamma(-h)^T.
\tag{2.7}
\]
The compact annular phase has source \(\alpha\delta_\Gamma-\beta\delta_\Sigma\); pairing it with \(W(\cdot+h)\) yields the translated inner term in (2.7). The second wall is genuinely used here and nowhere in the one-obstacle proof of (2.2). Consequently the positive skew of \(M_\Sigma\) is exactly the inner correlation already paid by one actual obstacle. It is neither zero nor an independently forbidden sign.

The physical discrepancy after a transverse translation of the inner material is
\[
R_h(\theta)=(e^{ik\theta\cdot h}-1)F_D(\theta),\qquad
\|R_h\|_2^2=2C(t).
\tag{2.8}
\]
There is no contradiction with (2.6). The attempted rank implication fails before any matrix rank estimate: \(W(\cdot+h)|_A\) has the shifted source sheet and nonzero fixed-wall traces, so it is not in the fixed Dirichlet kernel. Complete rank two cannot delete these terms. The addendum therefore strengthens the diagnosis of this route without proving existence of a second zero wall or ruling one out.

## 3. Finite-weight source pressure: genuine conditional restriction, no universal finite-weight cancellation

Let \(a\in S^1\) be a mathematical weight direction, \(\tau>0\), and \(v=e^{\tau a\cdot x}h\). Write
\[
c=\tau^2+k^2,\quad A_\tau=\Delta+c,\quad
P_\tau=A_\tau-2\tau\partial_a,\qquad P_\tau v=e^{\tau a\cdot x}L_kh.
\]
For a bounded smooth domain \(V\), direct integration by parts gives
\[
2\Re\int_V(A_\tau v)\overline{\partial_av}
 =\int_{\partial V}C_\tau(v,n),\qquad
C_\tau=2\Re(\partial_nv\,\overline{\partial_av})
 -(a\cdot n)|\nabla v|^2+c(a\cdot n)|v|^2.
\tag{3.1}
\]
Thus
\[
\|A_\tau v\|^2+4\tau^2\|\partial_av\|^2
 =\|e^{\tau a\cdot x}L_kh\|^2+2\tau\int_{\partial V}C_\tau.
\tag{3.2}
\]
The normal dependence is odd. When \(h=0\) on the boundary, \(C_\tau=(a\cdot n)e^{2\tau a\cdot x}|\partial_nh|^2\). For \(L_kh=0\), \(A_\tau v=2\tau\partial_av\), so (3.2) has total bulk \(8\tau^2\|\partial_av\|^2\). This checks the factor and the inner-wall minus sign:
\[
\boxed{\mathcal P_\Omega(\tau,a)-\mathcal P_D(\tau,a)
 =4\tau\int_A|\partial_a(e^{\tau a\cdot x}w)|^2>0,\qquad
\mathcal P_j=\int_{\partial j}(a\cdot\nu_j)e^{2\tau a\cdot x}|q_j|^2.}
\tag{3.3}
\]
Strictness follows from compact \(H^1\) zero extension: a compactly supported function whose directional derivative is zero is zero on almost every parallel line. The original phase-independence argument excludes this for every nonzero real projection of \(w\).

In matrix form, with \(\mathbf q_j=(\Re q_j,\Im q_j)^T\) and \(\boldsymbol\phi=(\Re w,\Im w)^T\),
\[
\mathsf P_\Omega-\mathsf P_D
 =4\tau\int_A
 \partial_a(e^{\tau a\cdot x}\boldsymbol\phi)
 \partial_a(e^{\tau a\cdot x}\boldsymbol\phi)^T\,dx\succ0,
\quad
\mathsf P_j=\int_{\partial j}(a\cdot\nu_j)e^{2\tau a\cdot x}
                  \mathbf q_j\mathbf q_j^T\,ds.
\tag{3.4}
\]
This is the physical two-phase span; at multiplicity two it is the complete kernel, otherwise the other kernel modes are not discarded. P002's identity is a standard conjugated PDE balance instantiated on original sources. Its correct conditional sign is retained as a source restriction, not registered as a new actual-class exclusion.

### Exact unmatched-source remainder

For arbitrary strictly nested actual materials, let
\[
T=U_D|_\Sigma,\qquad
J=\partial_{\nu_\Omega}U_D|_\Sigma-q_\Omega.
\]
The outgoing difference \(U_D-U_\Omega\) in the exterior of \(\Omega\) has value \(T\); therefore
\[
J=\Lambda_{\Omega,\mathrm{out}}T .
\tag{3.5}
\]
This is the complete exterior map for the same actual fields, not full measured DtN data and not an interior nonresonance assumption. Use \(\alpha=a\cdot\nu_\Omega\), \(\beta=a\cdot t\), and set
\[
m=J+\tau\alpha T,\qquad n=T_s+\tau\beta T.
\]
The exact outer expression in (3.1) is
\[
C_\tau(v,\nu_\Omega)=e^{2\tau a\cdot x}
 \{\alpha(|q_\Omega+m|^2-|n|^2)
       +2\beta\Re[(q_\Omega+m)\overline n]+c\alpha|T|^2\}.
\]
Consequently the personal cross-check of P002 and MAIN002 yields
\[
\boxed{\mathcal P_\Omega-\mathcal P_D
 =4\tau\int_A|\partial_a(e^{\tau a\cdot x}U_D)|^2
   -\int_\Sigma e^{2\tau a\cdot x}\mathcal E_\tau(T,J)\,ds,}
\tag{3.6}
\]
\[
\mathcal E_\tau=
 \alpha\{2\Re(q_\Omega\overline m)+|m|^2-|n|^2\}
 +2\beta\Re[(q_\Omega+m)\overline n]+c\alpha|T|^2.
\tag{3.7}
\]
There is no sign for this complete correction. At a matched root \(T=J=0\), it vanishes and returns (3.3). Away from a root it includes the actual normal response, tangential transport, both phases, the original source cross terms, and squared trace terms. No small far-field norm or finite-output quadrature error supplied here bounds (3.7).

Equivalently, subtracting a lift \(\ell T\) creates the body source \(f=-L_k(\ell T)\) and changes the normal traces. For a zero-trace \(h\) with \(L_kh=f\), (3.1) becomes
\[
\int_{\partial V}(a\cdot n)e^{2\tau a\cdot x}|\partial_nh|^2
 =4\tau\|\partial_av\|^2+
   2\Re\int_V\partial_av\,\overline{e^{\tau a\cdot x}f}.
\tag{3.8}
\]
One cannot replace the unmatched fields by zero-trace eigenfields and omit this term. Equations (3.6)–(3.8) are the explicit common compensation with MAIN002, not a newly reviewed theorem or a nonlinear correction construction.

### Why the large-weight limit gives no separator

For ANY strictly nested pair of actual materials, without equal data, let \(H=\max_{\overline\Omega}a\cdot x\) and \(H_D=\max_{\overline D}a\cdot x<H\). All outer support maxima have outward normal \(a\). A neighborhood of their compact set has \(a\cdot\nu_\Omega>1/2\); the complementary compact set has height \(H_c<H\). Choose \(\varepsilon>0\) so \(H_D,H_c\le H-3\varepsilon\). On a nonempty open outer arc with height \(>H-\varepsilon\), no real phase of the actual \(q_\Omega\) can vanish identically: zero value and zero normal data would extend that real phase by zero and contradict continuation and the original incident plane. Thus its arc Gram matrix is positive definite, even if the source vanishes at the support points themselves.

For each fixed pair and direction, this gives
\[
\mathsf P_\Omega-\mathsf P_D
 \succeq e^{2\tau(H-\varepsilon)}G_0
          -C_0e^{2\tau(H-3\varepsilon)}I\succ0
\quad\text{for sufficiently large }\tau,\qquad G_0\succ0.
\tag{3.9}
\]
No threshold uniform over geometries or directions has been proved. Most importantly, (3.9) says NOTHING about universal compatibility at every finite weight. Small and intermediate weights remain conditional tests. No supplied calculation gives an opposite finite-weight bound for the same original sources on every possible matched geometry, or an actual violating physical configuration needed by this route.

### The outgoing cap has not disappeared

At finite \(R\), the two exterior identities are \(Q_j(R)=2\tau(I_j(R)-\mathcal P_j)\). Equal fields outside \(\Omega\) cancel identical caps and exterior bulk together, leaving
\[
2\tau(\mathcal P_\Omega-\mathcal P_D)=Q_D(R)-Q_\Omega(R)=Q_A,
\tag{3.10}
\]
not zero.

The legitimate spatial plane annihilator is \(z=\partial_eU=\partial_es\), \(e\perp d\), with \(H(\theta)=ik(\theta\cdot e)F(\theta)\not\equiv0\). It supplies no new illumination. On a material wall, with CCW tangent \(t\), \(\partial_s\nu=\kappa t\), \(A_e=e\cdot\nu\), \(B_e=e\cdot t\),
\[
z=A_eq,\qquad \partial_\nu z=-\kappa A_eq+B_eq_s,\qquad
\partial_s z=\kappa B_eq+A_eq_s.
\tag{3.11}
\]
The tangential Hessian is \(\kappa q\), its normal counterpart is \(-\kappa q\), which verifies the curvature signs. For the weighted field the normal/tangent factors are
\[
M=-\kappa A_eq+B_eq_s+\tau(a\cdot\nu)A_eq,\quad
N=\kappa B_eq+A_eq_s+\tau(a\cdot t)A_eq.
\]
Its complete wall term is
\[
e^{2\tau a\cdot x}\{(a\cdot\nu)(|M|^2-|N|^2)
  +2(a\cdot t)\Re(M\overline N)+c(a\cdot\nu)A_e^2|q|^2\}.
\tag{3.12}
\]
It is not the original zero-trace pressure; \(q_s\) survives at a normal zero.

On any angular arc with \(a\cdot\theta>c_1>0\) and \(|H|\) bounded below, the full outgoing expansion gives
\[
\partial_a(e^{\tau a\cdot x}z)(r\theta)
 =C_k e^{\tau r a\cdot\theta}e^{ikr}r^{-1/2}
       [(\tau+ik\,a\cdot\theta)H(\theta)+O(r^{-1})],
\quad |C_k|^2=(8\pi k)^{-1}.
\tag{3.13}
\]
Such an arc exists for every \(a\) by analyticity and nonzero \(H\). Since the modulus of the bracket's prefactor is at least \(\tau\), its shell bulk grows at least exponentially. The exterior identity with the fixed complete wall term (3.12) forces \(I_z(R)\to+\infty\). If \(H(a)\ne0\), the leading cap is more specifically
\[
I_z(R)\sim\frac{\tau^2+k^2}{4\pi k}|H(a)|^2
                  e^{2\tau R}\sqrt{\frac{\pi}{\tau R}}.
\tag{3.14}
\]
This coefficient comes from \(2(\tau^2+k^2)(a\cdot\theta)|H|^2/(8\pi kR)\) before arc integration. The cone proof, not (3.14), covers \(H(a)=0\). Thus the vanishing-cap inference is false for the original physical field itself.

## 4. Physical detuning remains compensated by recomputed sources

For a hypothetical matched endpoint let \(\widetilde w\) be its annular zero extension. Its full source equation gives, at all real Fourier vectors,
\[
Q_D^k(\xi)-Q_\Omega^k(\xi)=(k^2-|\xi|^2)\widehat w(\xi).
\tag{4.1}
\]
To change physical geometry by the common dilation \(\rho=\lambda/k\), retain the original \(k,d,p\). The exact pullback bookkeeping uses \(U_{\rho j}^k(\rho x)=U_j^\lambda(x)\), \(q_{\rho j}^k(\rho y)=\rho^{-1}q_j^\lambda(y)\); the arclength factor cancels in \(F\). Hence
\[
R_\lambda(\theta)
 =(\lambda^2-k^2)\widehat w(\lambda\theta)
      -\Delta Q_D(\lambda,\lambda\theta)
      +\Delta Q_\Omega(\lambda,\lambda\theta),
\quad
\Delta Q_j=\int_{\partial j}e^{-i\xi\cdot y}(q_j^\lambda-q_j^k)\,ds.
\tag{4.2}
\]
The two \(\Delta Q_j\) are responses of the entire actual forward problems. They are not adjustable coefficients or sources frozen at the old geometry.

With \(w_\lambda=U_D^\lambda|_A\), \(T_\lambda=U_D^\lambda|_\Sigma\), and
\(\mathcal B_\lambda(H)=H(d)-i(4\pi)^{-1}\int H\overline{F_\Omega(\lambda)}\),
the already executed exact closure is
\[
\mathcal B_\lambda(R_\lambda)
 =(\lambda^2-k^2)\int_Aw_\lambda\overline w
       +\int_\Sigma T_\lambda(\overline{q_\Omega^\lambda}-\overline{q_\Omega^k}),
\qquad
\Im\mathcal B_\lambda(R_\lambda)=\frac{\|R_\lambda\|_2^2}{8\pi}.
\tag{4.3}
\]
Subtracting the two full optical rows proves the last sign directly. Combining (4.2) and (4.3), with \(D_\lambda=\Delta Q_D-\Delta Q_\Omega\), gives the retained source susceptibility:
\[
\mathcal B_\lambda(D_\lambda)
 =(\lambda^2-k^2)
    \left[\mathcal B_\lambda(\widehat w(\lambda\cdot))
                  -\int_Aw_\lambda\overline w\right]
       -\int_\Sigma T_\lambda
              (\overline{q_\Omega^\lambda}-\overline{q_\Omega^k}).
\tag{4.4}
\]
No supplied inequality bounds this by the sign needed for a contradiction. At the endpoint, differentiating gives
\(\mathcal B_k(\partial_\lambda R|_k)=2k\int_A|w|^2>0\).
An isolated zero with a nonzero derivative is compatible with this fact. The positive derivative is not an exclusion of its base root.

Equations (2.7), (3.6), and (4.4) share a precise failure pattern: transport outside the fixed zero-trace homogeneous domain introduces the actual trace, source-sheet, body, or density-update terms which pay the proposed defect. Complete rank two controls none of those off-domain terms merely by dimension. This diagnosis does not show that all possible additional original-source inequalities are exhausted.

## 5. C001: finite legal geometry is not a full physical endpoint certificate

The C001 shear maps and their decimal-rational endpoints remain legal \(C^\infty\) finite geometries with positive separation/reach, a common core, and different materials. Absence of the screened Euclidean symmetry is not a resonance or matching theorem. R003's analytical checks support only its listed geometry, exact continuous equations, and specific transported/common-amplitude obstructions. They do not exclude general non-scalar corrections or all annular eigenspaces.

The actual separate approximate original-response computations report
\[
32.309189092496304\ \longrightarrow\ 32.04225156039576
\]
at the fixed N2048 endpoint. This is discovery evidence for a finite decrease, not a rigorous continuum response interval and not a near-root. The approximate angular tail controls the finite output only. In particular,
\[
\|R_{\rm actual}-R_{\rm app}\|_{L^2(S^1)}
 \le\sqrt{2\pi}\bigl(\sqrt{|\Gamma|}\,\epsilon_D
                    +\sqrt{|\Sigma|}\,\epsilon_\Omega\bigr)
       +\eta_D+\eta_\Omega
\tag{5.1}
\]
still needs actual density errors \(\epsilon_j\) and the complete surface/kernel/arithmetic errors \(\eta_j\). A tiny discrete residual and an exact angular quadrature statement do not bound the continuous inverse or those errors. Complete annular multiplicity, whole source-normal matching, and a controlled nonlinear correction remain unknown.

R003 did not receive C's raw programs or coefficients and did not replay the numerical calculations. Its statement of reported numbers and analytical quadrature structure is not numerical acceptance. This main's prior MAIN002 full code reading and selected scalar-output reading are also not a replay or continuous certificate.

The newly delivered SOURCE_VERSION_HISTORY, SOURCES and EVENTS explicitly distinguish the current final source from earlier source versions reconstructed from visible patches. Those reconstructions are not contemporaneous snapshots. No missing historical hash is supplied by this adjudication. Their current byte hashes are recorded only as current bindings. No code or source solver was executed in this stage.

Certifying this far-from-zero decrease without a full-response correction mechanism would not pay (3.7), exact resonance, or the original full-wall normal match. This is the mathematical reason not to allocate another certificate or continuation stage to this seed on the evidence now available; it is not proof that the seed has no exact root under all possible later deformations.

## 6. Root adjudication of the delivered review

| Claim or object | Adopted status and exact limitation |
|---|---|
| MAIN002 translation/contact and finite physical-dilation identities; the specified MAIN001 ranges | One R003 scoped nonauthor analytical reconstruction, AUDIT_FINDING_ONLY. The proof and source constants check; no carrying repair found. No whole-MAIN001 or terminal acceptance. |
| P002 §§3–8 | One R003 scoped nonauthor analytical reconstruction, AUDIT_FINDING_ONLY. Retain finite-weight restrictions, all off-root terms, eventual large-weight compatibility, and the growing outgoing cap. |
| P002 rectangle checker | Author algebra evidence only; the PDE and cap conclusions do not depend on replaying it. No execution by this main. |
| R003 single-obstacle addendum | NEW AUTHOR_RESEARCH, personally reconstructed in §2. Not independently accepted by R003 or promoted by agreement here. No new pair exclusion. |
| This stage's explicit expansion (3.6)–(3.8) and cross-draft adjudication | MAIN_AUTHOR_RECONSTRUCTION; not retroactively covered by R003. It spells out the already retained unmatched traces/body terms. |
| Narrow geometric antipodal exclusion | Retain exactly one R002 scoped nonauthor PASS: a common material isometry reversing \(d\) forces at least four real annular phases and excludes that N2[2] subclass. General time reversal retains its smooth incoming correction. |
| R001 time reversal/operator examples | AUTHOR-grade; no new acceptance from R003 or this adjudication. No second material constructed. |
| P001 outer zero-wall analyticity | Reuse of the exact historical R002 interface, not a new R017 exclusion. Arbitrary inner walls remain merely smooth. |
| C001 geometry and formulation | R003 analytical scope only; no general correction theorem or exact spectrum. |
| C001 numerical decrease/tails | AUTHOR_DISCOVERY; no reviewer raw-code audit/replay or continuous-source acceptance. |
| R001_ERRATA citation in MAIN001 §1 | Attribution finding accepted. Corrected only in the new ATTRIBUTION_CORRECTION.md. No old proof byte changed. |

No service verification, Lean result, two-fresh full-branch reconstruction, or original-problem acceptance exists here. R005 C retains only its original same-source/same-\(S\)/same-original-\(\mu\) positive mixed-witness scope under hypothetical N2. These boundary pressure measures do not replace that angular measure. All R007/R008/R010/R011/R013/R014/R015/R016 limited scopes remain unchanged; the denied R016 full evaluator replay remains missing.

## 7. First open arrow, branch status, and one allocation decision

For N2[2], an exact endpoint requires, on the ENTIRE actual outer wall,
\[
\boxed{
\binom{\Re q_\Omega}{\Im q_\Omega}
 =C\binom{\partial_{\nu_\Omega}\phi_1}{\partial_{\nu_\Omega}\phi_2},
\qquad C\in GL(2,\mathbb R),
}
\tag{7.1}
\]
where \((\phi_1,\phi_2)\) spans the complete real kernel of the same legal annulus, with zero traces on both walls, and \(q_\Omega\) is its original-plane actual outer source. The existing endpoint equivalence supplies physical closure only after this full equality, not from its moments. Higher-multiplicity kernels keep the full coefficient system.

**One first unpaid terminal arrow:** exclude (7.1) for every legal N2[2] pair, or actually realize it on a distinct legal pair with the complete physical source, spectrum and outgoing condition. No retained identity, finite-weight sign, abstract operator example, or approximate finite geometry has paid that arrow.

| Target | Current result |
|---|---|
| Complete N2[2] | UNPROVED. The limited antipodal subclass remains excluded at its prior scope; unrestricted pairs survive. |
| U / original CB2D uniqueness | UNPROVED. |
| B / exact original-plane counterpair | NOT_CONSTRUCTED. |
| Certified near-root | NONE. |
| General N2 | UNPROVED; all kernel multiplicities retained. |
| General X2 | UNPROVED; hidden-fluid fields not identified. |
| X0 | UNPROVED. |
| M | UNPROVED; old same-source/\(S\)/original-\(\mu\) scopes unchanged. |
| New individual-pair exclusions from MAIN003 | ZERO. |
| New stage classification | D: exact compensation, source identities, scope/provenance correction and allocation diagnosis. No complete-branch, U/B/N or nonlinear progress claim. |

**Single next decision: recommend a bounded CHECKPOINT, with NO-GO for further allocation to the supplied translation-rank, frozen-source detuning, vanishing-weighted-cap closures, or certification/continuation of C001 merely from its present decrease.** The actual different attacks and nonleading challenge are now evaluated, and no untested original-source separating input or controlled nonlinear step emerges from them. The finite-weight inequalities are preserved as conditional tests; their universal finite-weight compatibility is not proved. Future mathematics could supply a genuinely different input. This decision is not a proof of impossibility or an instruction already executed by the coordinator.

## 8. Reproducibility and preservation

Reproduce §2 by the two distributional Green identities and the original far-field prefactor, retaining both translated source sheets before evaluating the large-circle limits. Reproduce §3 on bounded domains before taking any infinity limit; expand normal and tangent components before setting \(T,J\) to zero. Reproduce §4 by inserting both actual density changes in (1.1), then using the two optical rows. No sampled calculation, optional executable, external theorem, or historical failed launch is a premise.

READ_LEDGER.json and INPUT_BYTE_CHECK.json identify actual full/partial reads and unchanged hashes. ATTRIBUTION_CORRECTION.md preserves the present-dated citation correction. FAILURES_AND_PROVENANCE.md records precise mathematical failures and minor current display/path errors. The manifest and checksum file bind these new artifacts only. No missing native memory, denied evaluator, original source snapshot, publication, Goal pause, or process stop is manufactured.
