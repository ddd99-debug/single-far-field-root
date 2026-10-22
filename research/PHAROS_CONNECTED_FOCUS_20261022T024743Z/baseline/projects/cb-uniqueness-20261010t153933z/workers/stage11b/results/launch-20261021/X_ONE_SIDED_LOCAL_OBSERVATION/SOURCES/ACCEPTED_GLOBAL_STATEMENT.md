# Complete propagation and outgoing-tail budget for the original plane

Worker: stage11r2b. Execution backend: PHAROS.
Status: **AUTHOR_UNVERIFIED. No native gate was authorized or called.**

This is one integrated proposed transfer theorem. Its local observations
are hypotheses. The earlier X_LOCAL_OBSERVATION_STABILITY candidate is
not a predecessor and is not used in the proof.

## Fixed operators, fields, geometry, and the sole forward input

Fix \(k>0\), \(d\in\mathbb S^2\), a point \(o\in\mathbb R^3\), a unit
axis \(a\), and the coefficient-one plane \(p(x)=e^{ikd\cdot x}\).
Keep these fixed. Let \(R_{\rm ref}>0\) be the C046 reference wall
radius, put \(K=(kR_{\rm ref})^2\), and define
\[
 F_K=\{m\in\mathbb Z:K=3m^2+6n^2+36n+165/4
                   \text{ for some }n\in3\mathbb N_{>0}\},
\]
\[
 Z=[a\times(x-o)]\cdot\nabla,\qquad
 P(t)=\prod_{m\in F_K}(t-im),\qquad
 Q(t)=\prod_{\substack{m>0\\m\in F_K}}\frac{t^2+m^2}{m^2}.
 \tag{1}
\]
The set is finite and symmetric; the polynomials are real, empty
products equal one, and \(Q(0)=1\). All operators below are in the
original physical coordinates.

Fix also \(R>0\). For \(j=1,2\), let \(D_j\) be a nonempty bounded open
subset of \(\mathbb R^3\), with its complete smooth embedded one-sided
boundary and \(\overline{D_j}\subset B_R(o)\), and let
\(G_j=\mathbb R^3\setminus\overline{D_j}\) be its own fluid domain.
Assume \(G_j\) is connected. The original CB class additionally
requires each material and complete boundary to be connected.
The analytic transfer itself needs only the domains, corridors, and
fields specified here, not material or boundary connectedness. Let
\[
 U_j=p+s_j,\qquad (\Delta+k^2)U_j=0\quad\hbox{in }G_j.
 \tag{2}
\]
The fields are locally \(H^1\); each \(s_j\) is the complete outgoing
field. Concretely, the outgoing conditions used are
\(s_j=O(|x-o|^{-1})\) and
\((\partial_{|x-o|}-ik)s_j=o(|x-o|^{-1})\), uniformly in direction.
Actual sound-soft fields with the stated FF4 convention satisfy these
conditions. They retain their complete original walls and responses.
No equality of the two fields, or extra boundary condition for their
derivatives, is needed by this transfer theorem.

Choose the following data before making a matching assumption:
\[
 r>0,\quad b>R+64r,\quad S\ge b,\quad N\in\mathbb N_0,\quad
 e\in\mathbb S^2,\quad c_*\in\mathbb R^3,
 \qquad c_b=o+be.
\]
Let \(W\) be a fixed bounded open set with
\(\overline W\subset G_1\cap G_2\) and
\(\overline{B_r(c_*)}\subset W\). For each \(j\) require a chain
\[
 c_{j,0}=c_*,\ldots,c_{j,n_j}=c_b,\quad n_j\le N,\quad
 |c_{j,l+1}-c_{j,l}|\le r,\quad |c_{j,l}-o|\le S,
 \tag{3}
\]
\[
 \operatorname{dist}(c_{j,l},\overline{D_j})\ge17r.
 \tag{4}
\]
Thus the buffered balls have radius \(16r\) and clearance at least
\(r\) from every part of the actual own material; consecutive
radius-\(r\) balls overlap in a ball of radius at least \(r/2\).
The chain for \(G_j\) is not asserted to lie in the other configuration's
fluid. If clearance from both configurations is desired, impose (4)
with their union; that stronger class also satisfies the theorem.

Put
\[
 {\cal C}_b=\{b-32r<|x-o|<b+32r\}.
\]
Specify finite open own-fluid norm regions \({\cal K}_j\), with
\[
 {\cal C}_b\ \cup\!
 \bigcup_{l=0}^{n_j}B_{16r}(c_{j,l})
 \ \subset {\cal K}_j\subset G_j\cap B_{S+32r}(o).
 \tag{5}
\]
One may take the union on the left, or prescribe larger regions,
including the complete local sides needed by a later local estimate.
No boundary regularity of these artificial norm regions is required.
The sole forward hypothesis is an independently supplied number
\[
 A\ge1,\qquad
 \sum_{j=1}^2\|U_j\|_{H^1({\cal K}_j)}\le A,\qquad
 \|v\|_{H^1(V)}^2=\int_V(|v|^2+|\nabla v|^2).
 \tag{6}
\]
It must bound both complete coefficient-one forward solutions without
using far-field matching or a second zero wall to obtain the bound.
No high derivative, exterior tail, source-image distance, or freely
renormalized amplitude is part of (6). Existence of such an independently
usable bound on general CB classes is not asserted.

## Constants determined by these inputs

The following definitions make every constant independent of the
unknown fields. Their finiteness and all estimates are proved in
PROOF.md.
Once the displayed fixed parameters and the independent bound \(A\)
are fixed, the estimates and thresholds are uniform over all obstacle
pairs, chains, and norm regions satisfying (2)--(6). Their constants
use only the declared chain bounds, not the individual center
locations or an unrecorded regularity constant of a physical wall.

Let \({\cal P}_1(z,\zeta)=(1-|z|^2)/
(|\mathbb S^3||z-\zeta|^4)\) be the unit four-dimensional Poisson
kernel. For a three-dimensional multiindex \(\alpha\), set
\[
 c_\alpha=\sqrt{2|\mathbb S^3|}\,2^{|\alpha|+3/2}
       \max_{\zeta\in\mathbb S^3}
       |\partial_z^{(\alpha,0)}{\cal P}_1(0,\zeta)|,
\]
\[
 E_q(k,t)=\sqrt2 e^{kt}
       \sum_{|\alpha|\le q}c_\alpha t^{-|\alpha|-3/2},
 \qquad c_3=2e^{8kr},\qquad H=c_3^{3/2},\qquad
 V_8=|B_{8r}(0)|.
 \tag{7}
\]
For \(T=P,Q\), write its finite differential expansion as
\(T(Z)=\sum_{|\alpha|\le m_T}a_{T,\alpha}(x)\partial^\alpha\),
where \(m_T=\deg T\), and put
\[
 A_T(B)=\sum_{|\alpha|\le m_T}
       \max_{|x-o|\le B}|a_{T,\alpha}(x)|,\qquad
 D_T=\max\{1,V_8^{1/2}A_T(S+8r)E_{m_T}(k,4r)\}.
 \tag{8}
\]

For the full outgoing bound define
\[
 \rho=b-24r,\qquad r_*=b-16r,\qquad
 C_{\rm cau}=2(4\pi\rho^2)^{1/2}
              [E_1(k,4r)+1+k].
 \tag{9}
\]
For \(0\le t\le r_*^{-1}\), \(\theta\in\mathbb S^2\), and \(y\) near
\(S_\rho(o)\), let \(\eta=y-o\) and define the explicit smooth kernel
\[
 g=(1-2t\theta\cdot\eta+t^2|\eta|^2)^{1/2},\qquad
 {\cal A}(t,\theta,y)=
 \frac{1}{4\pi g}
 \exp\left(ik\,\frac{-2\theta\cdot\eta+t|\eta|^2}{g+1}\right).
 \tag{10}
\]
This formula includes \(t=0\). Let \(\nu_y=(y-o)/\rho\) on the source
sphere, and let \(Z_y=[a\times(y-o)]\cdot\nabla_y\). Set
\[
 G_T=\max_{\substack{0\le t\le1/r_*\\\theta\in\mathbb S^2}}
 \left[
 \|T(-Z_y){\cal A}(t,\theta,\cdot)\|_{L^2(S_\rho)}
 +\|T(-Z_y)\partial_{\nu_y}{\cal A}(t,\theta,\cdot)\|_{L^2(S_\rho)}
 \right],\qquad T_T=C_{\rm cau}G_T.
 \tag{11}
\]
The normal derivative is the radial derivative in a neighborhood of
the sphere. These are maxima of a known kernel on compact parameter
sets, not unknown solution norms. In particular they retain all
angular modes.

Let
\[
 N_0=N+\lceil\pi b/r\rceil+2,\quad \theta_0=3^{-N_0},\quad
 C_\Lambda=k+1+b^{-1},
\]
\[
 C_P=\max\{1,(4\pi b^2)^{1/2}(1+C_\Lambda)
                         E_1(k,r)H D_P\}.
 \tag{12}
\]
For the axial branch also let
\[
 D_Q^{\rm ext}=V_8^{1/2}\left(1+\frac{T_Q}{b-8r}\right),\qquad
 M_Q=\max\{D_Q,D_Q^{\rm ext},1\},\qquad
 C_Q=\max\{1,E_0(k,r)H M_Q\},
 \tag{13}
\]
and, for \(L\ge2b\), define
\[
 N_L=N_0+\left\lceil\frac{2L-b}{r}\right\rceil+2,\qquad
 \theta_L=3^{-N_L},\qquad
 {\cal A}_L=\{L<|x-o|<2L\},\qquad
 \|v\|_{{\rm av},{\cal A}_L}=|{\cal A}_L|^{-1/2}\|v\|_{L^2({\cal A}_L)}.
 \tag{14}
\]
The constants \(D_T,T_T,C_P,C_Q\) do not depend on \(L\).
The deterioration caused by propagation to larger \(L\) is explicitly
retained in \(\theta_L\).

## Integrated transfer theorem

**Full outgoing and derivative budget.** For \(T=P,Q\), both complete
scattered fields obey
\[
 |T(Z)s_j(x)|\le\frac{T_T A}{|x-o|}
       \quad (|x-o|\ge r_*).
 \tag{15}
\]
Each \(T(Z)s_j\) is outgoing. In particular
\[
 \|Q(Z)s_j\|_{{\rm av},{\cal A}_L}\le \frac{T_Q}{L}A.
 \tag{16}
\]
The proof derives (15) from (6) and the complete Cauchy data on
\(S_\rho\), including every fixed rotation derivative in \(T\).
No far-field truncation or local-\(W\)-to-tail assertion is used.

**The \(P\) comparison.** On \(S_b(o)\) define the complete outgoing
Dirichlet-to-Neumann operator by its multipliers
\[
 \Lambda_b^{\rm out}Y_{\ell m}^b
       =\lambda_\ell Y_{\ell m}^b,\qquad
 \lambda_\ell=k\,\frac{h_\ell^{(1)\prime}(kb)}{h_\ell^{(1)}(kb)},
 \quad \ell=0,1,\ldots,\quad -\ell\le m\le\ell.
 \tag{17}
\]
Here \(Y_{\ell m}^b\) are orthonormal for ordinary area on \(S_b\),
and \(h_\ell^{(1)}\) is the outgoing spherical Hankel function.
Use the exact spectral Sobolev norms
\[
 \|f\|_{H^s(S_b)}^2=
 \sum_{\ell,m}(1+\ell(\ell+1)/b^2)^s|f_{\ell m}|^2.
 \tag{18}
\]
Then \(\|\Lambda_b^{\rm out}\|_{H^{1/2}\to H^{-1/2}}\le C_\Lambda\).
Write \({\cal B}_b v=\partial_r v|_{S_b}
-\Lambda_b^{\rm out}(v|_{S_b})\).

Suppose \(P(Z)p\ne0\), and let \(\varepsilon_P\ge0\) be an upper bound
for the actual local observations:
\[
 \max_j\|P(Z)U_j\|_{H^1(W)}\le\varepsilon_P.
 \tag{19}
\]
Set \(t_P=\min\{\varepsilon_P/A,1\}\). The full cancellation and
propagation estimates give
\[
 {\cal B}_b(P(Z)U_j)={\cal B}_b(P(Z)p),\qquad
 0<b_P:=\|{\cal B}_b(P(Z)p)\|_{H^{-1/2}(S_b)}
       \le C_P A\,t_P^{\theta_0}.
 \tag{20}
\]
The number \(b_P\) is determined solely by the known plane, operator,
and sphere. The condition \(P(Z)p\ne0\) always holds when \(d\) is
not parallel to \(a\); it also holds for axial incidence when
\(0\notin F_K\), including \(F_K=\varnothing\).
Consequently no fields satisfying all these hypotheses can have
\[
 \varepsilon_P\le
 \varepsilon_P^*
 :=A\min\left\{1,\left(\frac{b_P}{2C_PA}\right)^{1/\theta_0}\right\}>0.
 \tag{21}
\]

**The exceptional axial \(Q\) comparison.** Suppose
\(d\parallel a\) and \(0\in F_K\). Then \(P(Z)p=0\) and \(Q(Z)p=p\).
Let \(\varepsilon_Q\ge0\). Suppose there is ONE spatially constant
\(\beta\in\mathbb R/(\pi\mathbb Z)\), common to both fields, such that
\[
 \max_j\|\operatorname{Im}(e^{-i\beta}Q(Z)U_j)\|_{H^1(W)}
       \le\varepsilon_Q.
 \tag{22}
\]
If \(\varepsilon_Q\) is defined by minimizing this expression over
\(\beta\), the minimum is attained. Fix one representative once.
For \(t_Q=\min\{\varepsilon_Q/A,1\}\) and every \(L\ge2b\),
\[
 \|\operatorname{Im}(e^{-i\beta}Q(Z)U_j)\|_{{\rm av},{\cal A}_L}
       \le C_Q A\,t_Q^{\theta_L},
 \tag{23}
\]
\[
 0<b_{\rm ph}(L)
 :=\min_{\gamma\in\mathbb R/(\pi\mathbb Z)}
       \|\sin(kd\cdot x-\gamma)\|_{{\rm av},{\cal A}_L}
 \le C_Q A\,t_Q^{\theta_L}+\frac{T_Q A}{L}.
 \tag{24}
\]
For \(t=2kL\), its known-plane value is
\[
 b_{\rm ph}(L)^2=\frac{1-|J(t)|}{2},\qquad
 J(t)=\frac{3[\sin(2t)-2t\cos(2t)-\sin t+t\cos t]}{7t^3}.
 \tag{25}
\]
In particular \(b_{\rm ph}(L)\ge1/2\) for \(L\ge k^{-1}\).
Choose, in this order,
\[
 L_*=\max\{2b,k^{-1},8T_QA\},\qquad
 \theta_*=\theta_{L_*},\qquad
 \varepsilon_Q^*
       =A(4C_QA)^{-1/\theta_*}>0.
 \tag{26}
\]
No fields satisfying the hypotheses can have
\(\varepsilon_Q\le\varepsilon_Q^*\): the right side of (24) is then
at most \(3/8\), while its left side is at least \(1/2\).
The same \(\beta\) is used from \(W\) to the last annulus.
No outgoing cancellation is applied to an imaginary part.

The comparisons exclude the simultaneous stated inputs; they do not
assert those inputs for every original CB pair. They introduce no
physical incident direction, frequency, or measurement. The constants
may be extremely unfavorable, particularly after the axial choice of
\(L_*\), but are all fixed before testing the local error.

RESULT.md describes precisely how an eventual accepted local modulus
could supply (19) or (22), and which original-CB obligations remain.
