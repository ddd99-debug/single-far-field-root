# Complete exposed spectral source image and constant-norm interference

execution_backend: PHAROS
worker: stage11a
assignment: X_COMPLETE_SPECTRAL_IMAGE_PROBE, round11
status: AUTHOR_UNVERIFIED — integrated candidate, no fact_submit authorization

## Fixed original objects

Fix k>0 and d in the unit sphere in R^3 before choosing the obstacles, and put
p(x)=exp(ik d.x), with coefficient exactly one. For j=1,2 let D_j be
nonempty bounded path-connected open sets, with complete connected compact
embedded one-sided C-infinity boundaries Gamma_j and connected own exteriors
G_j=R^3\overline{D_j}. Keep every original wall and every component. Let
U_j=p+s_j solve (Delta+k^2)U_j=0 on G_j, U_j=0 on Gamma_j, with s_j outgoing,
and suppose their complete complex far fields coincide in FF4:
s_j(R omega)=exp(ikR)F_j(omega)/(4 pi R)+O(R^-2).

Assume D_1 and D_2 are distinct and in branch X of fact e069ec44db95bf21.
Let E be the unbounded component of G_1 intersect G_2, Sigma=boundary E,
T=Gamma_1 intersect Gamma_2 intersect Sigma, and
A_j=(Gamma_j intersect Sigma)\T. Thus Sigma=A_1 disjoint-union A_2
disjoint-union T; T is the finite union of transverse smooth circles supplied
by that fact, and there are no common exposed wall components. Let nu_j
point from D_j into G_j. On A_j this is the normal from the filled side
into E. No equality in hidden common fluid is assumed.

Fix an open ball B with closure compactly contained in D_1 intersect D_2,
whose existence follows from e069ec44db95bf21. Define the COMPLETE spaces
\[
 O_j=G_j\setminus\overline E,\qquad
 {\cal E}_j=\{e\in H^1_0(O_j;\mathbb C):(\Delta+k^2)e=0\},\qquad
 m_j=\dim_{\mathbb C}{\cal E}_j.
\]
The variational meaning of H^1_0 is closure of compactly supported smooth
functions. Fact 4cd51a75ed22d09d supplies finite dimensionality, with every
multiplicity retained, and u_j=U_j|_{O_j} in this space. In X, O_j is
nonempty on both sides, and m_j>=1. No finiteness of hidden components,
global H^2 regularity, analytic wall, or simple eigenvalue is imposed.

Put L=Delta+k^2 and Phi_k(x)=exp(ik|x|)/(4 pi |x|), so L Phi_k=-delta_0.
Surface distributions use surface area. All assertions below belong to ONE
candidate; none is a separately accepted premise.

## Integrated candidate

1. **Entire-space source interface.** For every (e_1,e_2) in
   E_1 direct-sum E_2 there are canonical weak normal traces
\[
 R_1 e_2=\partial_{\nu_1}e_2|_{A_1}\in L^2(A_1),\qquad
 R_2 e_1=\partial_{\nu_2}e_1|_{A_2}\in L^2(A_2).
\]
They use the O_2 and O_1 sides, respectively, and the normals displayed
above. They obey fixed-pair bounds by the corresponding H^1(O_j) norms.
Their zero extensions to Sigma define
\[
 r_e=1_{A_1}R_1e_2+1_{A_2}R_2e_1\in L^2(\Sigma),\quad
 v_e(x)=\int_\Sigma\Phi_k(x-y)r_e(y)\,dS_y,\quad
 {\cal G}e=v_e|_B.
\]
The potential is understood distributionally globally and by the integral
off Sigma. It is in H^1_loc(R^3), is outgoing, and satisfies
L v_e=-r_e delta_Sigma. The weak definition determines all edge behavior;
there is no added edge measure or freely chosen edge extension.

For each j let tilde e_j be its H^1 zero extension to R^3. The exact
complete weak-source bookkeeping is
\[
 L\widetilde e_j=-r_{3-j,e}\delta_\Sigma+\sigma_j,\qquad
 r_{1,e}=1_{A_1}R_1e_2,\quad r_{2,e}=1_{A_2}R_2e_1,\qquad
 \sigma_j:=L\widetilde e_j+r_{3-j,e}\delta_\Sigma,\quad
 \operatorname{supp}\sigma_j\subset\Gamma_j.                 \tag{1}
\]
Here sigma_j is a compact H^-1(R^3) distribution, not a density
freely selected independently of e_j. Equation (1) retains the whole
eigenfunction, its original-wall source and every hidden contribution.
It makes no regularity claim about the hidden boundary.

2. **Kernel and physical normalization.** Both R_j are injective on their
indicated complete spaces, and the full map G is injective. In particular
the zero-image kernel is explicitly
\[
 \ker{\cal G}=\ker R_2\oplus\ker R_1=\{0\}.                    \tag{2}
\]
This conclusion is proved component by component, without counting them.
For the actual vector u=(u_1,u_2),
\[
 r_u|_{A_j}=\partial_{\nu_j}U_j,\qquad {\cal G}u=p|_B.         \tag{3}
\]
There is no extra factor or sign in (3). With W_E=1_E U, where U is the
common actual field only on E, the stronger exact distributional identity
is
\[
 W_E=p-v_u\quad\hbox{on R^3}.                                \tag{4}
\]
This is a mathematical zero extension, not a continuation of actual U
through material.

3. **Two source-side subspaces.** Define
\[
 V_1=\{v_{(0,e_2)}|_B:e_2\in{\cal E}_2\},\qquad
 V_2=\{v_{(e_1,0)}|_B:e_1\in{\cal E}_1\},\quad V=V_1+V_2.
\]
The index on V_j names its exposed source wall Gamma_j. Then
\[
 V=V_1\oplus V_2,\quad \dim V_1=m_2,\quad \dim V_2=m_1.
\]
No nonzero member of either V_j can be the restriction of a solution of
L f=0 on all of R^3. In fact, for every density in this source-side
construction, its ACTUAL closed support K is contained in
overline A_j, misses a nonempty open part of the complete Gamma_j, and
R^3\K is path connected. The same assertion holds for K=overline A_j.
The proof uses connected material and own exterior, the X gap in each
wall, and the absence of common exposed components.

4. **Constant-norm extension and exact rank restriction.** Choose any
basis g_1,...,g_M of V, where M=m_1+m_2, with its first m_2 functions a
basis of V_1 and its last m_1 functions a basis of V_2. Regard
g(x)=(g_1(x),...,g_M(x))^T as a column. Suppose A is a Hermitian positive
semidefinite M by M matrix and
\[
 g(x)^*A g(x)=1\qquad(x\in B).                               \tag{5}
\]
Put F=A^{1/2}g and r=rank A. Every component of F has a holomorphic
extension to C^3 solving sum_i partial_{z_i}^2 F+k^2 F=0. On real R^3
its vector norm remains one. For every integer n>=0 the real Cartesian
derivatives satisfy
\[
 \sum_{i_1,\ldots,i_n=1}^3
       |\partial_{i_1}\cdots\partial_{i_n}F(x)|_{\mathbb C^M}^2
   =\sum_{|\beta|=n}\frac{n!}{\beta!}
       |\partial^\beta F(x)|_{\mathbb C^M}^2
   =k^{2n}.                                                 \tag{6}
\]
The ordered-derivative convention in (6) is essential. For x,y real,
the extension also obeys |F(x+iy)|<=exp(k|y|).

Define the effective function space
H_A={c^*g:c in Ran A}. It has complex dimension r, consists of entire
Helmholtz restrictions, and satisfies
\[
 H_A\cap V_1=H_A\cap V_2=\{0\},\qquad
 1\le r\le\min(m_1,m_2).                                    \tag{7}
\]
Both projections of H_A to the two summands of V are injective.
For the source-side block decomposition A=(A_ij)_{i,j=1,2},
\[
 \operatorname{rank}A_{11}
 =\operatorname{rank}A_{22}
 =\operatorname{rank}A_{12}
 =\operatorname{rank}A=r.                                   \tag{8}
\]
Thus (5) admits no block-diagonal positive semidefinite A. It still admits
rank one at the level of this necessary restriction. The actual equality
(3) supplies precisely a rank-one A: if p=t^T g, take A=bar t t^T.

5. **Finite relaxation and its optional separation certificate.** The
space
\[
 {\cal W}=\operatorname{span}_{\mathbb R}
 \{1,|g_a|^2,\Re(\overline{g_a}g_b),
                  \Im(\overline{g_a}g_b):a<b\}
\]
is exact, of dimension at most M^2+1, and includes all cross terms.
The cone C={g^*A g:A>=0} is closed in this finite real space; closedness
is proved rather than assumed. Fix any nonzero chi>=0 in C_c^\infty(B).
If 1 is outside C, there is a real h=chi w in C_c^\infty(B), w in W,
such that
\[
 \int_B h>0,\qquad
 H_{ab}:=\int_B h\,\overline{g_a}g_b,\qquad H\preceq0.         \tag{9}
\]
Conversely (9) excludes (5). With the displayed entry convention the
pairing is integral h g^*Ag=tr(A H^T), not tr(AH); transpose preserves
the sign of a Hermitian matrix. No universal certificate or
infeasibility is asserted. Under the hypothetical original matching
assumptions, (3) makes (5) feasible.

## Scope and consumer

Items 1–4 settle the proposed first-probe interfaces at the level of this
unverified proof attempt. The new candidate restriction is compulsory
two-side interference, with the complete kernel audit and the rank bound
(7)–(8). The exact cone observation does not provide a new exclusion.

The missing input is an independent geometric/source restriction ruling
out even the mixed rank-one constant representation with the prescribed
direction d, or otherwise proving a separator for every putative X pair.
No such input is supplied. General X, N, CB and SC uniqueness remain open.

The historical C093–C095 model has complete COMMON exposed wall components
on its finite remote material. Those sources do not arise from the
opposite bounded eigenfield and cannot be deleted from (3). Its complete
materials/boundaries are disconnected. Consequently neither the
source completeness hypothesis nor the connected-complement proof above
applies to that model. SOURCE_SCOPE.md records the exact full-source test.
