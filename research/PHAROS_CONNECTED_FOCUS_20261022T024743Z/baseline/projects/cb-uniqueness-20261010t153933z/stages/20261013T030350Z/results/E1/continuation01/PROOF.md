# E1 continuation01 — complete cross-layer matrix and matched-source Schur remainder

AUTHOR CANDIDATE, not an accepted fact. Same Stage08, original fixed unit plane, model and account. The direct human continuation cancels the former time stop. No native submission, descendants or mathematical computation.

## First actual formula

Let \(\Phi_k(x-y)=e^{ik|x-y|}/(4\pi|x-y|)\), \(S_jq_j=\int_{\Gamma_j}\Phi_k(x-y)q_j(y)\,dS_y\), and \(W_j=\mathbf1_{G_j}U_j=p-S_jq_j\) globally. The last equality will be justified from the exact original source equation below; it is a zero extension, not a physical continuation. Let \(D=V\cdot\nabla+\alpha/2\), with real smooth \(V,\alpha\), and set

\[
 K_{ij}q=\gamma_i^{\rm av}(D S_jq),\qquad a_i=(Dp)|_{\Gamma_i},
 \quad\langle f,g\rangle_i=\int_{\Gamma_i}\bar f g.
\tag{E1C.1}
\]

The average is necessary on coincident original walls. For the actual smooth densities it gives the complete cross-interface pairing

\[
\boxed{Q_{12}=\langle a_1,q_1\rangle_1+\langle q_2,a_2\rangle_2
       -\langle q_2,(K_{21}+K_{12}^{*})q_1\rangle_2.}
\tag{E1C.2}
\]

All original walls occur. On a shared wall the two average-derivative terms sum to \((V\cdot\nu_1)q_1\bar q_2\) for equal normals and zero for opposite normals. No hidden-fluid equality enters.

Away from the kernel diagonal, the symmetric and skew cross blocks have the explicit kernels

\[
\begin{split}
H_{21}(x,y)&=D_x\Phi_k(x-y)+D_y\overline{\Phi_k(x-y)},\\
J_{21}(x,y)&=D_x\Phi_k(x-y)-D_y\overline{\Phi_k(x-y)}.
\end{split}
\tag{E1C.3}
\]

The full proof below specifies their weak meanings and carries out one source-matched elimination. Its explicit result, on a strictly nested original pair, is

\[
\mathscr S_2q_2=q_2,\qquad
\langle p|_{\Gamma_2},\mathscr S_2q_2\rangle_2=-F(d),\qquad
\Im[-F(d)]=-\frac{k}{16\pi^2}\|F\|_2^2<0.
\tag{E1C.4}
\]

The eigenvalue-one kernel of this Schur operator is exactly the ENTIRE shell Dirichlet eigenspace, expressed by its outer normal density. Thus making each individual impedance operator invertible does not remove any shell resonance. This is the evaluated remainder of the proposed elimination, not original-pair exclusion. An opposite inequality for \(2\Re Q_{12}\) has not been established.

## 1. Precise original hypotheses and dependency scope

Fix \(k>0,d\in S^2\) and \(p=e^{ikd\cdot x}\), with coefficient one. Each original \(D_j\) has its complete compact smooth one-sided embedded boundary \(\Gamma_j\), connected own exterior \(G_j\), and actual total field \(U_j=p+s_j\), zero on all its own wall. In the CB application material and boundary connectedness are retained. Assume the two complete complex FF4 far fields are equal to \(F\). Write \(\nu_j\) for the material-outward normal and \(q_j=\partial_{\nu_j}U_j\). No original density is varied independently of these fields.

Only the following accepted scopes are used:

- edce6d1507222d53, statement parts 1–2 and proof §§0,2: smooth own-wall fields, exterior and interior single-layer identities, FF4 source normalization, and complete-plane optical identity.
- 4cd51a75ed22d09d, statement part 6 and proof §7: \(h=W_1-W_2\in H^1_c\), \(Lh=q_1\delta_{\Gamma_1}-q_2\delta_{\Gamma_2}\), and equality only on the unbounded common component \(E\).
- f8b1ea68664329c2, proof §5: the complete variable-multiplier stress convention. Its exact cosine collar is not used.

In particular, edce's *interior layer identity* says \(S_jq_j=p\) in \(D_j\). Combined with its exterior identity, this proves \(W_j=p-S_jq_j\) globally, including the continuous wall traces. It is an identity for a zero extension; no physical field is extended through material.

The original E1 proof is unverified advice. Its interface expression is rederived below, rather than cited as a fact. The old positive relative energy is used only as an explicitly identified consistency check, not as the new conclusion. D2 continuation02 (C2.1)–(C2.3) was read for coordination; none of its component energy assertions is a premise or re-proved here. New MAIN01 and MAIN03–07 were read as exposure only. Accepted 84c2 is not re-proved or used in this calculation.

The one new external dependency for the Schur implementation is CWGLS2012, precisely recorded in §7 and SOURCE_LEDGER. No star-shapedness or high-frequency coercivity from that paper is used.

## 2. Whole-wall average traces, including both shared orientations

All cross traces initially act on the actual smooth densities, or on smooth test densities. At a point of \(\Gamma_i\) outside \(\Gamma_j\), the layer is smooth and the trace is its ordinary value. At a shared point, use the mean of the two original \(j\)-wall gradient traces. This can be defined without choosing a cross-wall side: convolve the single-layer potential with a smooth even radial approximate identity in the ambient space and pass to the limit.

The layer potential is continuous; its gradient is bounded and smooth up to each side of its own smooth wall. At a wall point, the even approximate identity assigns asymptotic mass one half to each tangent halfspace, so the limit is the average gradient. This remains valid at every shared point, irrespective of the other wall's material side. There is no averaging of the physical fields in hidden common fluid.

The accepted source identity and the standard single-layer jump, with this material normal, give

\[
\begin{split}
 \nabla W_j|_{G_j}&=q_j\nu_j \quad\hbox{on }\Gamma_j,\\
 \nabla W_j|_{D_j}&=0,\qquad W_j|_{\Gamma_j}=0,\\
 \gamma_j^{\rm av}(DW_j)&=\tfrac12\beta_jq_j,\qquad
 \beta_j=V\cdot\nu_j.
\end{split}
\tag{E1C.5}
\]

On an exclusive wall-1 face in \(G_2\), the first mixed traction is \(q_1D\bar U_2\); in \(D_2\) it is zero. The other face is its conjugate-swapped counterpart. On a common wall point, the two average terms add to

\[
\tfrac12\big(V\cdot\nu_1+V\cdot\nu_2\big)q_1\bar q_2.
\tag{E1C.6}
\]

This equals one copy of \((V\cdot\nu_1)q_1\bar q_2\) for equal normals and zero for opposite normals. Intersections with nonparallel tangent planes have surface measure zero; at almost every point of a positive-area intersection the normals are equal or opposite. No finite-component assumption is made.

Consequently the complete mixed interface is

\[
 Q_{12}=\int_{\Gamma_1}q_1\,\overline{\gamma_1^{\rm av}(DW_2)}
            +\int_{\Gamma_2}\bar q_2\,\gamma_2^{\rm av}(DW_1).
\tag{E1C.7}
\]

This recovers all the exclusive and shared contributions just checked. Substitution of \(W_j=p-S_jq_j\) proves (E1C.2).

Here is the weak-interface justification connecting this expression to the actual mixed stress. Form
\[
\begin{split}
\mathcal T_{12}&=\nabla W_1\otimes\nabla\bar W_2+
\nabla\bar W_2\otimes\nabla W_1
-(\nabla W_1\cdot\nabla\bar W_2-k^2W_1\bar W_2)I,\\
\mathcal J_{12}&=\mathcal T_{12}V+
\tfrac{\alpha}{2}(\bar W_2\nabla W_1+W_1\nabla\bar W_2)
-\tfrac12W_1\bar W_2\nabla\alpha .
\end{split}
\]
Locally it is the indicator of \(G_1\cap G_2\) times a \(C^1\) coefficient, using \(C^2\) extensions solely to represent the coefficient. Along almost every coordinate line the two compact smooth walls have finitely many transverse crossings. At an exclusive crossing the indicator product has the single active-wall jump. At a same-sided simultaneous crossing it has one jump; at an opposite-sided crossing it has none. Integrating these one-dimensional formulas over transverse lines gives exactly the surface terms (E1C.6)–(E1C.7). Their variation is bounded by the two individual wall areas; there is no additional line or contact measure. The exceptional nontransverse lines have measure zero by the smooth surface projection theorem. This is the same elementary slicing justification as in the saved E1 proof, now applied to the complete layer-defined traces.

For real \(V,\alpha\) equal to \(d,0\) outside a ball, let
\[
 M=2\,\mathrm{sym}\,DV+(\alpha-\mathrm{div}V)I,\qquad
 w=k^2(\mathrm{div}V-\alpha)-\tfrac12\Delta\alpha .
\]
Classical differentiation in common fluid gives
\(\mathrm{div}\mathcal J_{12}=\nabla\bar U_2\cdot M\nabla U_1+wU_1\bar U_2\).
Thus the entire integrated identity contains
\[
\int_E B(U)+\int_H
 [\nabla\bar U_2\cdot M\nabla U_1+wU_1\bar U_2]+Q_{12}
=-\mathrm{Fwd},
\]
where \(H\) is the union of all bounded common-fluid components. Both fields remain separate on every component of \(H\). The outer current is the common original own-field current; its value is also calibrated directly from the complete source matrix in §5. This establishes the interface normalization without deriving component energies or discarding their resonant contents.

Here \(K_{12}^{*}\) in a cross expression denotes the sesquilinear form transpose:
\(\langle q_2,K_{12}^{*}q_1\rangle_2=\langle K_{12}q_2,q_1\rangle_1\).
An unproved bounded cross-interface Cauchy operator on arbitrary \(L^2\) inputs is not being assumed. The *combined symmetric block* will have a genuine bounded kernel below. The skew block is retained on its stated smooth/form domain.

## 3. Reciprocity, symmetric block, and skew block

Let \(R_k=\Re\Phi_k=\cos(kr)/(4\pi r)\), \(I_k=\Im\Phi_k=\sin(kr)/(4\pi r)\), \(r=|x-y|\). Write \(D_x=V(x)\cdot\nabla_x+\alpha(x)/2\), and similarly for \(D_y\). The bilinear transpose, denoted \(T\), does not conjugate the kernel. Reciprocity \(\Phi_k(x-y)=\Phi_k(y-x)\) gives

\[
\begin{array}{ll}
 T_{21}:=K_{21}+K_{12}^{T},&
 T_{21}(x,y)=D_x\Phi_k+D_y\Phi_k,\\
 U_{21}:=K_{21}-K_{12}^{T},&
 U_{21}(x,y)=D_x\Phi_k-D_y\Phi_k.
\end{array}
\tag{E1C.8}
\]

The letter \(U_{21}\) here denotes a kernel, not a physical total field. For clarity, the Hermitian and skew-Hermitian blocks relevant to the sesquilinear stress are

\[
\begin{split}
H_{21}&=K_{21}+K_{12}^{*}\\
 &=\big[(V(x)-V(y))\cdot\nabla_x+\tfrac12(\alpha(x)+\alpha(y))\big]R_k\\
 &\quad+i\big[(V(x)+V(y))\cdot\nabla_x+\tfrac12(\alpha(x)-\alpha(y))\big]I_k,\\
J_{21}&=K_{21}-K_{12}^{*}\\
 &=\big[(V(x)+V(y))\cdot\nabla_x+\tfrac12(\alpha(x)-\alpha(y))\big]R_k\\
 &\quad+i\big[(V(x)-V(y))\cdot\nabla_x+\tfrac12(\alpha(x)+\alpha(y))\big]I_k .
\end{split}
\tag{E1C.9}
\]

Thus \(H_{12}=H_{21}^{*}\), \(J_{12}=-J_{21}^{*}\), and the full matrix \(J/(2i)\) is Hermitian wherever the displayed forms are defined. Replacing the transpose by the adjoint without conjugating \(\Phi_k\) would lose precisely the radiation terms in (E1C.9).

These identities, including at arbitrary contacts, admit a direct regularization proof. Replace \(\Phi_k\) by its even radial convolution \(\Phi_{k,\epsilon}\). All double integrals are then ordinary integrals and Fubini proves (E1C.8)–(E1C.9). For smooth densities the regularized gradients converge to the average traces in §2 and stay bounded on a fixed enclosing ball, since they are averages of the bounded piecewise-smooth layer gradient. This gives convergence of all the paired \(K\) entries.

In the symmetric kernel the singular part has the factor \(V(x)-V(y)=O(r)\). Uniform estimates
\(|R_{k,\epsilon}|\le C/(r+\epsilon)\), \(|\nabla R_{k,\epsilon}|\le C/(r+\epsilon)^2\), and the smoothness of \(I_k\) show

\[
 |H_{21,\epsilon}(x,y)|\le C(1+r^{-1}).
\tag{E1C.10}
\]

The two compact smooth surfaces have a uniform area bound \(O(\rho^2)\) in balls of radius \(\rho\). Hence \(1/r\) is integrable over either surface, uniformly in the point on the other. Dominated convergence proves (E1C.9) for \(H_{21}\) as an absolutely integrable kernel, with no additional contact distribution. This also proves its boundedness on \(L^2(\Gamma_1)\to L^2(\Gamma_2)\). The skew kernel is defined by the same paired regularized limit; no unnecessary cross-wall \(L^2\) bound is asserted.

For the fixed local dilation \(V=x-x_0,\alpha=2\), (E1C.8)–(E1C.9) become

\[
\begin{split}
T_{21}(x,y)&=\frac{e^{ikr}(1+ikr)}{4\pi r},\\
U_{21}(x,y)&=(x+y-2x_0)\cdot\nabla_x\Phi_k(x-y),\\
H_{21}(x,y)&=\frac{\cos(kr)-kr\sin(kr)}{4\pi r}
       +i(x+y-2x_0)\cdot\nabla_x\frac{\sin(kr)}{4\pi r},\\
J_{21}(x,y)&=(x+y-2x_0)\cdot\nabla_x\frac{\cos(kr)}{4\pi r}
       +i\frac{\sin(kr)+kr\cos(kr)}{4\pi r}.
\end{split}
\tag{E1C.11}
\]

The real symmetric kernel changes sign as \(kr\) varies. This observation alone is not a counterexample to a bound on physical densities, and none is claimed. It explains why a pointwise favorable kernel sign is not available as the proposed comparison argument.

## 4. Actual correlated diagonal equations and the plane term

The complete own-material identity \(S_jq_j=p\), with (E1C.5), yields the exact diagonal row

\[
 K_{jj}q_j+\tfrac12\beta_jq_j=a_j,\qquad
 a_j=\big(ikV\cdot d+\alpha/2\big)p|_{\Gamma_j}.
\tag{E1C.12}
\]

This row contains the actual coefficient-one plane. It is not a homogeneous wall-density equation, and it does not invert the real-frequency Dirichlet single layer.

Let \(R_j=\int_{\Gamma_j}\beta_j|q_j|^2\). Substituting both rows in (E1C.2), without dropping their imaginary parts, gives

\[
 Q_{12}-\tfrac12(R_1+R_2)
 =\langle K_{11}q_1,q_1\rangle_1+\langle q_2,K_{22}q_2\rangle_2
       -\langle q_2,H_{21}q_1\rangle_2.
\tag{E1C.13}
\]

In particular

\[
 2\Re Q_{12}-(R_1+R_2)
 =\langle q_1,H_{11}q_1\rangle_1+
  \langle q_2,H_{22}q_2\rangle_2-
  2\Re\langle q_2,H_{21}q_1\rangle_2.
\tag{E1C.14}
\]

For \(A_{jj}=J_{jj}/(2i)\), the independent imaginary accounting is
\(\Im Q_{12}=-\langle q_1,A_{11}q_1\rangle+
\langle q_2,A_{22}q_2\rangle-\Im\langle q_2,H_{21}q_1\rangle\).
Thus the skew diagonal rows are retained as well.

Equation (E1C.14) is a matrix audit of the earlier positive relative-energy identity. It is not counted as a new opposite bound. In particular neither Cauchy–Schwarz in an unproved positive matrix nor deletion of a resonant row is justified by (E1C.12).

The surviving plane term in the dilation pairing can be displayed exactly. Define, with the actual fixed densities,

\[
\begin{split}
 f_j(\omega)&=\int_{\Gamma_j}e^{-ik\omega\cdot y}q_j(y)\,dS_y=-F(\omega),\\
 m_j(\omega)&=\int_{\Gamma_j}(y-x_0)e^{-ik\omega\cdot y}q_j(y)\,dS_y,\qquad
 \tau_j=d\cdot m_j(d).
\end{split}
\]

Then

\[
\begin{split}
P_{\rm dil}&:=\langle a_1,q_1\rangle_1+\langle q_2,a_2\rangle_2\\
 &=-2\Re F(d)-ik\tau_1+ik\bar\tau_2,\\
\Re P_{\rm dil}&=-2\Re F(d)+k\Im(\tau_1+\tau_2).
\end{split}
\tag{E1C.15}
\]

The normal, off-shell source moments \(\tau_j\) are not supplied by observation-angle derivatives of the one given far field. They are explicitly retained. No incident-angle or frequency derivative is introduced as extra data.

There is also an exact check of the smooth radiation part of \(H_{21}\). Since
\(I_k(x-y)=c\int_{S^2}e^{ik\omega\cdot(x-y)}\,d\omega\), \(c=k/(16\pi^2)\),
its dilation contribution to \(\langle q_2,H_{21}q_1\rangle\) is

\[
 -kc\int_{S^2}\!
 \left[(\omega\cdot\bar m_2)f_1+\bar f_2(\omega\cdot m_1)\right]d\omega.
\tag{E1C.16}
\]

Thus both complete cross-wall moments remain, even though \(f_1=f_2\).
For the signed doubled density \((q_1,-q_2)\), the entire radiation contribution in (E1C.14) cancels because it contains a factor \(f_1-f_2\). The real-frequency cosine kernel still remains. This is cancellation of a fully calculated block, not an estimate on the remaining block.

## 5. Exact full-source calibration by translation

For \(V=d,\alpha=0\) the symmetric kernel is particularly simple:

\[
 H_{21}(x,y)=2i\,d\cdot\nabla_x I_k(x-y).
\]

The actual equal-far-field equations give

\[
\begin{split}
P_{\rm tr}&=-2k\Im F(d),\\
\langle q_2,H_{21}q_1\rangle_2
 &=-2kc\int_{S^2}(d\cdot\omega)|F(\omega)|^2\,d\omega,\\
Q_{12}[d,0]
 &=-2kc\int_{S^2}(1-d\cdot\omega)|F|^2
   =-\mathrm{Fwd}.
\end{split}
\tag{E1C.17}
\]

The first line comes from \(a_j=ikp\) and
\(\int_{\Gamma_j}\bar p q_j=-F(d)\); the second follows by differentiating the displayed integral for \(I_k\); the last uses the accepted optical identity \(\Im F(d)=c\|F\|_2^2\). This is a direct source-matrix calculation with the correct plane constant and both full walls. Omitting the cross response would leave \(-2k\Im F(d)\), which is not \(-\mathrm{Fwd}\).

There is no hidden-fluid identification in this computation: the source integrals already represent each full zero extension. No mixed-current term on a bounded common component has been set to zero.

## 6. A genuine finite source bound, and its failure to close the desired comparison

For any fixed \(V,\alpha\), define the finite geometric kernel constant

\[
 C_H=\left[
 \sup_{x\in\Gamma_2}\int_{\Gamma_1}|H_{21}(x,y)|\,dS_y\
 \sup_{y\in\Gamma_1}\int_{\Gamma_2}|H_{21}(x,y)|\,dS_x
 \right]^{1/2}.
\tag{E1C.18}
\]

It is finite by (E1C.10), including shared walls. Weighted Cauchy–Schwarz under the integral proves the Schur-test bound
\(|\langle q_2,H_{21}q_1\rangle|\le C_H\|q_1\|_2\|q_2\|_2\).

Use the actual full-wall impedance operators \(\mathcal A_j\) and loads \(b_j\) from §7, with a fixed \(\sigma>0\). Put

\[
 C_j=\|\mathcal A_j^{-1}\|_{L^2\to L^2},\qquad
 B_j=\|b_j\|_2=\left(\int_{\Gamma_j}(k\,d\cdot\nu_j+\sigma)^2dS\right)^{1/2}.
\]

Their exact original source equations give \(\|q_j\|_2\le C_jB_j\). Consequently the whole source pairing satisfies the actual inequality

\[
 2\Re Q_{12}-(R_1+R_2)
 \le 2\Re P-(R_1+R_2)+2C_HC_1C_2B_1B_2.
\tag{E1C.19}
\]

This is a finite, valid bound retaining the plane term, both responses, and every geometric constant. It supplies no bound with right side zero. The inverse norms need not be small; the signed \(\beta_j\) have no CB-implied sign; and (E1C.15) still contains its actual source moments. Replacing this right side by zero or by a measured strict loss would be a new unpaid assertion.

The next section tests an explicit correlated elimination instead of treating this norm bound as sufficient.

## 7. An invertible full-wall impedance row, without shell nonresonance

Fix a mathematical parameter \(\sigma>0\), at the unchanged physical \(k\). On each original wall let \(V_{jj}=\gamma_jS_j\) and \(K'_{jj}=\gamma_j^{\rm av}\partial_{\nu_j}S_j\), and define

\[
\begin{split}
\mathcal B_j&=\partial_{\nu_j}+i\sigma,\\
\mathcal A_j&=\tfrac12I+K'_{jj}+i\sigma V_{jj},\\
b_j&=(\partial_{\nu_j}+i\sigma)p
   =i(k\,d\cdot\nu_j+\sigma)p,\\
\mathcal A_jq_j&=b_j.
\end{split}
\tag{E1C.20}
\]

The last row is simply \(\mathcal B_j^-(S_jq_j)=\mathcal B_jp\), using the *actual interior source identity*. The parameter changes a mathematical combination of two trace equations; it changes no physical boundary condition or incidence.

External input, in exact scope: Chandler-Wilde–Graham–Langdon–Spence (2012), equation (2.41), printed p.115, gives
\(\partial_\nu^\pm S=\mp I/2+K'\). Their (2.69), Theorem 2.27 and proof, printed pp.124,126–127, establish invertibility of
\(I/2+K'-i\eta V\) on \(L^2(\Gamma)\) for \(k>0,\Re\eta\ne0\).
Their Theorem 2.46, (2.114), pp.140–141, gives its actual total-field source row.
Here \(\eta=-\sigma\); each complete smooth wall and its connected own exterior satisfy their Lipschitz hypotheses, the normal orientation agrees, and \(s=1/2\) in their Sobolev statement gives \(L^2\). No part of the star-shaped specialization is used.

For transparency, the injectivity mechanism is elementary. If \(\mathcal A_jq=0\), the potential \(S_jq\) has homogeneous interior condition
\(\partial_\nu v+i\sigma v=0\). The imaginary part of its interior Green identity forces its Dirichlet trace to vanish, then its Neumann trace vanishes. The potential is zero in the material and, by the continuous trace and outgoing Dirichlet uniqueness, in the own exterior. The derivative jump gives \(q=0\). The quoted Fredholm theorem supplies surjectivity. This reasoning does not invert an interior Dirichlet operator or delete any of its eigenmodes.

The choice of the *plus* sign \(+i\sigma\) is deliberate for §8: the same condition in the own exterior, with material-outward normal, is dissipative. Its homogeneous outgoing solution is zero because
\(c\|F_v\|_2^2=-\sigma\|v|_\Gamma\|_2^2\).

## 8. One explicit matched-source Schur combination and its complete remainder

This section is scoped to a strictly nested original pair,
\(\overline{D_1}\Subset D_2\), with shell \(\Omega=D_2\setminus\overline{D_1}\).
The two walls are separated, so cross kernels below are smooth and all compositions are bounded. The general-contact matrix in §§2–6 does not rely on an unproved composition of cross Cauchy traces for touching walls.

Define the full cross impedance operators and one explicit Schur complement:

\[
\begin{split}
\mathcal A_{ij}\varphi
 &=\left.(\partial_{\nu_i}+i\sigma)S_j\varphi\right|_{\Gamma_i},
 \quad i\ne j,\\
\mathscr S_2
 &=\mathcal A_2-\mathcal A_{21}\mathcal A_1^{-1}\mathcal A_{12}.
\end{split}
\tag{E1C.21}
\]

Every integration in these operators uses a complete original wall. There is no projection onto a complement of a resonant space.

For the actual physical densities, \(S_2q_2=p\) throughout \(D_2\), hence
\(\mathcal A_{12}q_2=b_1=\mathcal A_1q_1\). Near \(\Gamma_2\), the original inner field \(U_1\) is smooth on both sides of that wall and equals \(U_2\) on its exterior side. Therefore it has zero value and material-normal derivative \(q_2\) on \(\Gamma_2\). Since \(S_1q_1=p-U_1\) there,

\[
\begin{array}{ll}
\mathcal A_1q_1=\mathcal A_{12}q_2=b_1,&
\mathcal A_2q_2=b_2,\\
\mathcal A_{21}q_1=b_2-q_2.&
\end{array}
\tag{E1C.22}
\]

Eliminating \(q_1\) in these actual rows gives

\[
\boxed{\mathscr S_2q_2=q_2.}
\tag{E1C.23}
\]

This is the surviving remainder, fully calculated. Replacing its right side by zero would remove the complete normal response of \(U_1\) on the outer original wall.

Its original-plane consumer is also explicit:

\[
\boxed{
\langle p|_{\Gamma_2},\mathscr S_2q_2\rangle_2
=\int_{\Gamma_2}\bar p q_2
=-F(d),\quad
\Im\langle p,\mathscr S_2q_2\rangle_2=-c\|F\|_2^2<0.}
\tag{E1C.24}
\]

The strictness uses the actual nonempty obstacle and coefficient-one plane: \(F=0\) would imply \(s=0\) by exterior uniqueness and then contradict \(p|_{\Gamma_2}\ne0\). Thus neither the full complex source value nor its nonzero imaginary part disappears in this elimination.

There is an exact description of all the resonances still present:

\[
\boxed{
\ker(\mathscr S_2-I)
\ \simeq\
\{e\in H_0^1(\Omega;\mathbb C):(\Delta+k^2)e=0\},
\quad r=\partial_{\nu_2}e.}
\tag{E1C.25}
\]

Proof, forward direction. Given \(r\in\ker(\mathscr S_2-I)\), put
\(q=\mathcal A_1^{-1}\mathcal A_{12}r\) and
\(e=S_2r-S_1q\) globally. In \(D_1\), \(\mathcal B_1e=0\); interior impedance uniqueness gives \(e=0\) there. At \(\Gamma_2\),
\(\mathcal B_2^-e=\mathscr S_2r=r\). The single-layer jump gives
\(\mathcal B_2^+e=\mathscr S_2r-r=0\).
The outgoing exterior uniqueness for the plus-sign impedance from §7 gives \(e=0\) in \(G_2\). Continuity now gives zero Dirichlet trace on both shell walls, so \(e\in H_0^1(\Omega)\) and \(Le=0\). The jumps identify its material-normal derivatives as \(q,r\). If \(e=0\), both derivatives vanish and \(r=0\), proving injectivity.

Conversely, let \(e\) be ANY element of the complete shell eigenspace. It is smooth up to both separated smooth walls by ordinary boundary regularity. Put \(q=\partial_{\nu_1}e\), \(r=\partial_{\nu_2}e\). The zero extension has
\(L\widetilde e=q\delta_{\Gamma_1}-r\delta_{\Gamma_2}\); Green representation gives
\(\widetilde e=S_2r-S_1q\).
Its vanishing in \(D_1\) implies \(\mathcal A_1q=\mathcal A_{12}r\); its zero exterior trace and the outer jump imply
\(\mathscr S_2r=r\). These two constructions are inverse. If desired all steps may first use the weak trace spaces of (2.41); shell smoothness is a conclusion, not an assumption on an arbitrary cross-interface output.

Thus every shell mode and every multiplicity survives as eigenvalue one. The Schur operator itself need not be self-adjoint, and no spectral sign is inferred from its individual invertible factors.

For the actual nested pair, the full stress pairing also reduces directly to \(Q_{12}=R_2\): the inner other-field trace is zero, and on the outer wall \(U_1=0,\nabla U_1=q_2\nu_2\). Consequently the desired opposite dilation bound would require \(R_2\le R_1\). Equations (E1C.22)–(E1C.25) supply no such ordering. This last observation is a check of the proposed consumer, not a repeated derivation of component energies owned by D2.

## 9. First unpaid step and what this calculation adds

The complete off-diagonal matrix is now explicit, including its bilinear reciprocity, Hermitian and skew-Hermitian cross blocks, same- and opposite-sided shared walls, compulsory original-plane term, and full smooth radiation response. For arbitrary contacts its symmetric block is a genuine weak-singularity \(L^2\) operator; no unsupported all-contact Cauchy inverse is used.

The concrete matched-source Schur test is complete on strict nesting. It pays the nonzero density \(q_2\), whose plane pairing is exactly \(-F(d)\), and retains precisely the entire shell resonant space at eigenvalue one. This is an implementation outcome, not a claim that all Schur approaches or all layer-based source comparisons fail.

The first unpaid arrow is an independent sign or sufficiently small upper bound for the actual dilation expression (E1C.2), with the complete kernel (E1C.11) and plane term (E1C.15), relative to \(R_1+R_2\). The norm estimate (E1C.19) does not pay it. On the explicit nested Schur implementation, a further step would have to use BOTH
\[
r\in\ker(\mathscr S_2-I),\qquad \mathcal A_2r=b_2
\]
to estimate a signed whole-wall form; invertibility of \(\mathcal A_2\) alone and knowledge of the complete resonant kernel separately are insufficient.

Concrete next input: source-sensitive control of the real cosine-kernel block plus the retained sum of longitudinal source moments in (E1C.15)–(E1C.16), or an explicit adjoint test for the displayed constrained Schur system that still evaluates its nonzero remainder (E1C.24). Any such estimate must retain the full original density and cannot set the remainder to zero. No extra physical incidence, material extension, nonresonance, genus restriction, or hidden-fluid equality is available.

General N, X, CB and SC remain OPEN. Every formula newly derived here is AUTHOR-UNVERIFIED pending the existing verifier gate. No fact submission was made.
