# C004: reconstruction of MAIN002 and the coordinator's joint identity

**CHECKPOINT.** Same C identity, activation, T0 and hard end as FIRST_REPORT_004.md. Participating nonleading challenge, not a fresh final full-branch audit. Requested gpt-6-astra/ultra, backend UNKNOWN, RH_MODE=RETHLAS_ONLY. The immutable first report was saved before any author reply. All older C files are preserved.

The new primary object is the complete frozen MAIN_002/PERSONAL_CONFLUENCE_002.md, SHA256 568d67cda164917e2dbd17cfe9e4b50606f4e56ea29d2a785ad6af460b3cffec. The separately scoped coordinator input is COORDINATOR_JOINT_CONTROL_IDENTITY_002.md, SHA256 2a5a38d13667177989c9f66cecf71e426a7f7fc2b31dcee6571ad821db8f8e01. References to numbered equations below use these exact frozen manuscripts, not a silently repaired copy.

## 1. Hypotheses and dependency boundary

Fix the original k>0, d in S1 and coefficient-one p(x)=exp(ik d.x). Keep both original smooth connected Jordan walls Gamma_j, own connected exteriors G_j, actual total fields U_j=p+s_j, and actual material-normal derivatives q_j. Only s_j is outgoing. The conventions are

\[
L=\Delta+k^2,\quad \Phi(x,y)=\frac i4H_0^{(1)}(k|x-y|),\quad
L\Phi=-\delta_y,\quad W_j=p-S\mu_j,\quad\mu_j=q_j\,ds_{\Gamma_j}.
\tag{C1}
\]

For the conditional contradiction setup assume an actual distinct same-data X0 pair, with G1 intersect G2=E. Its actual fields agree on E and hence define one V on the connected open union O=G1 union G2. Connectedness follows from the connected original G_j and their nonempty overlap E. No extension through K=cl(D1) intersect cl(D2) is implied.

Use exactly the finite R001 geometry supplied downstream: a Lipschitz Jordan envelope Omega with Sigma=partial Omega; finitely many complete connected Lipschitz cells C of Q_j=Omega minus cl(D_j); full exposed arcs A_C and full own-wall arcs B_C, with finite exposed endpoints; both colors disjoint in their interiors in X0. At exposed arcs n_C=nu_*; on own-wall arcs n_C=-nu_j. A common-material ball satisfies cl(B) subset D1 intersect D2. The intersection K is not assumed smooth, connected, or itself a legal obstacle.

The actual v_C=V|C belongs to the entire complex Dirichlet kernel E_k(C), and its full conormal is

\[
b_C=N_Cv_C=q_*\text{ on }A_C,\qquad b_C=-q_j\text{ on }B_C.
\tag{C2}
\]

The actual original fields are smooth to their own walls and smooth across open exposed interfaces. Their gradients vanish at the exposed crossing vertices, so b and the corresponding actual directional-derivative value traces tend to zero there. All original normal zeros inside arcs remain. All B terms are indexed by the original cell/wall, including opposite coincident buried arcs. No hidden-contact finiteness is assumed.

In X0 an opposite-color cell C of color 3-j lies in D_j, not merely almost everywhere in its closure: otherwise an open part of that cell would lie in both fluids inside Omega. First X0 gives C subset cl(D_j); since C is open and a smooth Jordan material satisfies int(cl(D_j))=D_j, the stronger inclusion follows. Thus

\[
W_j=v_C\text{ on its own-color cells},\quad W_j=0
\text{ on opposite-color cells and }B.
\tag{C3}
\]

The same envelope source satisfies W_*=p-S mu_*, W_*=0 in Omega. In particular S mu_*=p throughout Omega and S mu_j=p in D_j.

**Reading limit:** BOUNDARY_ORDER_AND_TRANSFER.md remains absent in this C packet, as explicitly checked. The geometric conclusions above are assumptions of this downstream reconstruction, supported by the supplied conditional geometry/cell texts previously read in C003, not a newly reconstructed BO theorem. MAIN's record of its own reading of that file is not C's reading. The standard trace, compact Dirichlet resolvent, local elliptic regularity, Helmholtz UCP/Rellich and outgoing exterior uniqueness foundations retain their stated assumptions. No new external theorem or historical acceptance label is imported.

All pairings below are complex bilinear unless a bar is written. The full real kernel basis gives the complexification; none of its modes is deleted. C002's stress/derivative calculations are not receiving fresh independent acceptance from their own author: their local algebra is checked here only to verify MAIN's new use and cross-identity.

## 2. MAIN (3.2): global potential, L2 extension and precise traces

Take a finite point source Pi=sum_l c_l delta_y_l, all y_l in B, with <Pi,p>=1. Put h0=S Pi. MAIN's P1 additionally imposes all exposed endpoint zeros and all one-color kernel moments; those additional properties are not needed in this section. Let f0 be smooth compactly supported in B, and f_C belong to L2(C) for every full cell. Define

\[
F=-\Pi+f_0+\sum_C1_Cf_C,\qquad
H=-SF=S\Pi-Sf_0-\sum_CS(1_Cf_C).
\tag{C4}
\]

The sign is essential: LH=F, so the point part is -Pi. The f_C are independent mathematical controls on the complete original cells, then combined into one global potential. They are not changes to the actual q_j or p.

### Why the L2 extension works

Each zero-extended f_C is an L2 function with bounded support. For bounded x and y sets the logarithmic singularity of Phi is locally square-integrable and integrable. Consequently convolution is locally L2 with a bound by the density's L2 norm. Its distributional equation L(Sf)=-f and interior elliptic regularity then give a bounded map L2 with fixed bounded support to H2 on every fixed compact neighborhood. This is an ambient, constant-coefficient estimate; it does not depend on a boundary regularity theorem for K.

Choose f_C,n in C_c^infinity(C) converging in L2(C). Their zero extensions converge in L2(R2); the potentials converge in H2 locally. Such density holds for any open C; it does not require the kernel projection of f_C to have compact support away from the boundary. The separated point poles are a positive distance from all original walls and all closed cells. Thus H is H2 locally on a neighborhood of every wall and interface, although it need not be smooth across a discontinuity of the volume density.

Ambient H2 in two dimensions gives continuous values (indeed local C^(0,alpha), alpha<1). On every smooth boundary piece the value trace has an L2 tangential derivative, from the trace of the ambient H1 gradient. Across a corner the continuous one-sided values agree. Hence the value trace is H1 in the full arclength coordinate of each finite piecewise smooth curve. The normal trace is at least a legitimate weak H^(-1/2) conormal; the ambient gradient trace is L2 along these curves. No pointwise continuity of the normal derivative at a corner is asserted.

Because H is a single ambient H2 function near A_C, its value and normal traces from the two sides agree; its volume source creates no interface delta. The same remains true when f_C touches A_C or B_C. All these statements persist under the L2 approximation. At a vertex v, the evaluation integral in MAIN (4.1) is meaningful: Phi(v,.) is locally L2 in each cell, so its pairing with f_C is bounded.

### Exterior condition

H is homogeneous in E and is purely outgoing. On a surrounding original physical circle,

\[
(\partial_r-\Lambda_{\rm out})H=0,\qquad
(\partial_r-\Lambda_{\rm out})U_*=g_p
=(\partial_r-\Lambda_{\rm out})p.
\tag{C5}
\]

The nonzero original g_p is not removed. Core poles and f0 lie outside O; no cell or exterior Green integral crosses them.

## 3. MAIN (3.4)--(3.13): all actual sources and all controls

### Three complete original-source pairings

By symmetry of the full Phi and S mu_*=p on the support of every volume control and pole,

\[
P(H):=\langle\mu_*,H\rangle
=1-\int_Bpf_0-\sum_C\int_Cpf_C.
\tag{C6}
\]

Fubini is justified for the actual L2 boundary densities: their L1 norms are finite, and the volume L2 norm of Phi(x,.) on a fixed bounded support is uniformly bounded for x on the bounded wall. No logarithmic-only replacement or discarded regular Hankel remainder occurs.

For the jth original source, use S mu_j=p-W_j and (C3) to obtain

\[
\langle\mu_j,H\rangle
=P(H)+\sum_{C\text{ of color }j}\int_Cv_Cf_C.
\tag{C7}
\]

Thus MAIN (3.5) uses both complete original walls and the actual physical-domain distinction. It is not obtained by merging densities on a buried contact.

### Complete-cell Green and the unit transfer

Within C, LH=f_C and Lv_C=0, with v_C zero on its entire boundary. Therefore

\[
\int_Cv_Cf_C
=\int_{\partial C}(v_C\partial_nH-H\partial_nv_C)
=-\int_{A_C}q_*H-\int_{B_C}b_Ct_C,\quad t_C=H|_{B_C}.
\tag{C8}
\]

Summing both colors covers all Sigma outside the finite endpoints:

\[
P(H)+\sum_C\int_Cv_Cf_C+\sum_C\int_{B_C}b_Ct_C=0.
\tag{C9}
\]

Substituting (C6) gives MAIN's unit identity with its minus buried sign,

\[
1=\int_Bpf_0+\sum_C\int_C(p-v_C)f_C
-\sum_C\int_{B_C}b_Ct_C.
\tag{C10}
\]

On a color-j cell, p-v_C=S mu_j, with the complete original source Gamma_j. Thus the body terms have not lost the second wall or the full kernel. These are ordinary integrals for the actual bounded conormals and global H; the uncut H needs no endpoint zero.

If all cell controls vanish and all t_C vanish, then integral_B p f0=1 and P(H)=0. The stated stronger vanishing of H on O also follows without assumptions on partial K: sum real energy over E_R and the finitely many cells. A fluxes cancel because H has matching value and normal trace; B contributions vanish by the stipulated value. The imaginary outer flux is

\[
\Im\int_{\partial B_R}\bar H\Lambda_{\rm out}H
=4\sum_{n\in\mathbb Z}\frac{|H_n(R)|^2}{|H_n^{(1)}(kR)|^2},
\tag{C11}
\]

where H_n(R) denotes the Fourier coefficient of the boundary trace, not the Hankel function. The positive Wronskian sign forces all coefficients zero. Outgoing uniqueness and UCP on connected O finish. This does not force the controls to be zero and cannot be applied to the nonoutgoing total V.

If cell controls remain but all t_C vanish, P(H)=-sum integral v_C f_C. Let mathsf(P)_C be the orthogonal projection onto the entire real Dirichlet kernel complexified. Since bar(v_C) is also in that kernel,

\[
\int_Cv_Cf_C=\int_Cv_C\,\mathsf P_Cf_C.
\tag{C12}
\]

Equivalently expand in the full real orthonormal basis. This is a bilinear identity, not an energy sign.

### Exact cost estimates

With V0, M_B, delta_f and delta_B defined in MAIN (3.12), absolute-value Cauchy--Schwarz in (C9) gives

\[
|P(H)|\le
\left(\sum_C\|v_C\|_2^2\right)^{1/2}
\left(\sum_C\|\mathsf P_Cf_C\|_2^2\right)^{1/2}
+\left(\sum_C\|b_C\|_{L^2(B_C)}^2\right)^{1/2}
\left(\sum_C\|t_C\|_{L^2(B_C)}^2\right)^{1/2}.
\tag{C13}
\]

When f_C=0, combine |1-integral p f0|<=M_B delta_B with
|integral p f0|<=|B|^(1/2)||f0||_2, using the original |p|=1. This gives exactly

\[
\|f_0\|_2\ge\frac{(1-M_B\delta_B)_+}{|B|^{1/2}}.
\tag{C14}
\]

These fixed-field estimates require the entire indexed B trace norm and every resonant projection. Smallness only on compact subarcs, or removal of just the two actual phases instead of the full kernel, does not meet the hypotheses. No upper bound, uniform geometry constant, or control-existence theorem follows. There is no new physical exclusion.

Full conjugation of these equations conjugates both the potential kernel and the tests. Keeping outgoing Phi while pairing conjugated actual q retains Phi-bar(Phi)=i J0/2; that regular term has not been removed here.

## 4. MAIN (4.1)--(4.7): endpoint conditions and the exact opposite-color 1

Assume now h0 is the P1 test of a fixed color j, including h0(v)=0 at every exposed vertex. Adding global controls does not preserve those zeros automatically. MAIN (4.1) is exactly the finite constraint

\[
\int_B\Phi(v,y)f_0(y)\,dy+\sum_C\int_C\Phi(v,y)f_C(y)\,dy=h_0(v)=0.
\tag{C15}
\]

Under (C15), the H1 arclength trace proved above vanishes at each exposed endpoint. Its cut H1_A_C, zero on B_C, is therefore H1 on the complete cell boundary and is a legitimate H^(1/2) trace. Its complementary B cut is legitimate as well. Without (C15) an endpoint jump generally prevents H^(1/2) membership. This restriction is needed for the cut/Fredholm construction, not for (C6)--(C14).

For each cell choose the complete real basis phi_Cr and compact open-A tests psi_Ca. The normal restrictions are independent: a kernel vector with zero value and zero conormal on a nonempty smooth open subarc extends by zero as a local homogeneous solution and vanishes by UCP, then vanishes throughout connected C. Thus the moment map is onto its finite coordinate space and one can choose

\[
M_{C,ra}=\langle N_C\phi_{C,r},\psi_{C,a}\rangle
\]

invertible. No geometry-uniform inverse follows. Set

\[
r_{C,r}=\langle N_C\phi_{C,r},H1_{A_C}\rangle,\quad
d_C=\sum_a(M_C^{-1}r_C)_a\psi_{C,a},\quad
\chi=H|_\Sigma-\sum_Cd_C.
\tag{C16}
\]

Each complete cell trace chi on A_C and zero on B_C annihilates the full kernel. The resonant Dirichlet problem for z_C is therefore solvable: lift the full trace, impose every kernel compatibility condition and divide all nonresonant eigen-coefficients. Its entire kernel freedom remains. The outgoing exterior z_E has full Sigma trace chi.

Under actual matching, v_C=sum_r a_Cr phi_Cr, so the actual-source correction is

\[
\langle q_*,d_C\rangle
=a_C^TM_CM_C^{-1}r_C
=a_C^Tr_C=\int_{A_C}q_*H.
\tag{C17}
\]

Consequently sum_C<q_*,d_C>=P(H), and <q_*,chi>=0. The original-wave bilinear exterior Green identity gives

\[
F_{z_E}(-d)=\int_\Sigma(\chi\,\partial_{\nu_*}p-p\,\partial_{\nu_*}z_E)
=\langle q_*,\chi\rangle=0.
\tag{C18}
\]

The second integral remains on the full Sigma even where chi is zero.

For h0 itself, the entire same-color vector r_C is zero by P1, while P(h0)=1 by the full actual-source normalization. Thus

\[
\sum_{C\text{ of color }3-j}\langle q_*,d_C\rangle=1.
\tag{C19}
\]

This verifies MAIN (4.7) as an equality of the sum of all opposite-color correction pairings. It does not say each cell contributes 1, that the correction has norm 1, or that the corrected annihilator has pairing 1.

For general controlled H satisfying (C15), full Green with a kernel basis vector gives

\[
r_{C,r}=-\int_C\phi_{C,r}f_C
-\langle N_C\phi_{C,r},t_C1_{B_C}\rangle.
\tag{C20}
\]

Here the B cut is the legitimate full trace just established. One cannot treat it as multiplication of an arbitrary H^(-1/2) distribution by an indicator. Formula (C20) and (C17) recover (C9), with the same signs.

## 5. MAIN (4.8)--(4.9): normal jump and outgoing energy

The fields z_E and z_C just constructed are homogeneous within their separate domains and have matching values on A_C and zero z_C value on B_C. They are not known to have matching normal derivatives. Define

\[
\gamma_C=\partial_{\nu_*}z_E-N_Cz_C\quad\text{on the open }A_C.
\tag{C21}
\]

For precision, the aggregate pairing with a legal endpoint-compatible trace w means

\[
\sum_C\langle\gamma_C,w\rangle_{A_C}
=\langle\partial_{\nu_*}z_E,w\rangle_\Sigma
-\sum_C\langle N_Cz_C,w1_{A_C}\rangle_{\partial C}.
\tag{C22}
\]

This uses full trace/conormal dualities. It does not assume each sharply truncated conormal is independently an H^(-1/2) distribution.

The real cell/exterior energies satisfy

\[
\sum\int(|\nabla z|^2-k^2|z|^2)
=\int_{\partial B_R}\bar z_E\partial_rz_E
-\sum_C\langle\gamma_C,\bar\chi\rangle_{A_C}.
\]

The inner E normal is -nu_*; the cell A normal is +nu_*. Taking imaginary parts and the specified two-dimensional outgoing normalization gives

\[
\frac{\|F_{z_E}\|_{L^2(S^1)}^2}{8\pi}
=\Im\sum_C\langle\gamma_C,\bar\chi\rangle_{A_C}.
\tag{C23}
\]

Thus the sign in MAIN (4.9) is correct. Adding xi_C in the complete complex kernel changes gamma by -N_Cxi_C. Since chi annihilates every real basis normal, bar(chi) does too; hence its pairing with every complex kernel vector is zero. Kernel freedom therefore does not change (C23).

If chi is nonzero, exterior uniqueness/Rellich imply F_z_E is not identically zero, and some aggregate jump pairing must remain. A zero value at the single observation -d is compatible with this positive total radiation. The construction does not prove that its particular chi is nonzero; if it is zero, both sides of (C23) may vanish. Nothing forces the actual V to vanish, since V has g_p and is not the homogeneous-outgoing test.

### Where the piecewise field's source actually lies

For these zero-B fields define Z=z_E on E, Z=z_C on each cell, and Z=0 on K. This global function is H1 locally: first-derivative integration by parts on the finite known pieces cancels equal A values, while all B values vanish. The finite pieces cover O away from interfaces, and their complement K has zero assigned value; no trace theorem on a hypothetical smooth partial K is needed.

Its source is not zero. For an ambient smooth compact test eta it is the combined conormal functional

\[
\langle LZ,\eta\rangle
=\langle\partial_{\nu_*}z_E,\eta|_\Sigma\rangle
-\sum_C\langle N_Cz_C,\eta|_{\partial C}\rangle.
\tag{C24}
\]

On open A arcs this is gamma; on open B arcs it is -N_Cz_C, retaining each original index. The full formula (C24) includes endpoints without an illegitimate sharp restriction or derivative-delta from a value jump. Omitting these terms before invoking a global source formula would be a false step. This explicit distributional clarification is C's added calculation, not an independently reviewed patch to the frozen source.

## 6. Original-field Green identity and the role of g_p

Let h_E,h_C have common legal values f on A, values t_C on B, body sources F_E,F_C, and outer inhomogeneity g_h=(partial_r-Lambda_out)h_E. For the actual U_*,v_C, full Green and the bilinear symmetry of the circle operator give

\[
\int_{\partial B_R}(h_Eg_p-U_*g_h)
+\int_{E_R}U_*F_E+\sum_C\int_Cv_CF_C
+\sum_C\int_{B_C}b_Ct_C=0.
\tag{C25}
\]

The symmetry is eta_n=eta_-n for its integer Fourier eigenvalues; it is not Hermitian self-adjointness. Interface normal jumps do not appear in (C25) because the *actual* value U_*=v_C=0 on A multiplies them. This is not a proof that those jumps vanish; (C23) explicitly measures their energy contribution. Formula (C25) retains g_p and agrees with MAIN (5.1).

This also explains why merely filling the common-material core with a source-free extension is an extra assumption. The original V exists on O and has the nonzero incoming forcing; no hypothesis makes it an entire outgoing field. The previously reconstructed B all-mode annular approximation gap and A disk diagnostic retain their old limited method-test scopes; neither is a new premise making that extension compulsory.

## 7. The actual-wave derivative and MAIN (6.5)--(6.6)

Let e be a real nonzero constant vector and define

\[
D_e=e\cdot\nabla-ik(e\cdot d),\qquad D_ep=0,\qquad g=D_eV.
\]

This is a derivative of the same actual field, not another physical illumination. It solves Lg=0 in O and is outgoing near infinity because g=D_es there. Its far field is ik(e.theta-e.d)F(theta). On each actual zero wall, with tau=Jn and kappa=div n,

\[
\nabla v=bn,\quad
\operatorname{Hess}v(n,n)=-\kappa b,\quad
\operatorname{Hess}v(n,\tau)=\partial_\tau b.
\]

To see the first Hessian identity, differentiate v=0 twice along the wall: partial_tau tau=-kappa n gives Hess(v)(tau,tau)=kappa b; then Lv=0 at its zero trace gives Hess(v)(n,n)=-kappa b. Hence

\[
g|_{\partial C}=(e\cdot n)b,\qquad
N_Cg=-\kappa(e\cdot n)b+(e\cdot\tau)\partial_\tau b-ik(e\cdot d)b.
\tag{C26}
\]

The same formula holds on all own-wall arcs with their actual outward cell normals. On B_C, n=-nu_j, tau=-tau_j, b=-q_j and partial_tau b=partial_tau_j q_j. No normal zero is divided out.

### Why the earlier Hermitian sign does not sign the new bilinear terms

Directly,

\[
\Im(\bar gN_Cg)
=(e\cdot n)(e\cdot\tau)\Im(\bar b\,\partial_\tau b)
-k(e\cdot d)(e\cdot n)|b|^2.
\tag{C27}
\]

Curvature is present in (C26) but contributes only a real multiple of |b|^2 to (C27). Combining the original full-wall force
Q_j=-(k/(4 pi)) integral(d-theta)|F|^2 with the derivative's radiation yields, writing a=e.theta and c=e.d,

\[
H_j(e)=\frac{k^2}{8\pi}\int[(a-c)^2+2c(a-c)]|F|^2
=\frac{k^2}{8\pi}\int(a^2-c^2)|F|^2.
\tag{C28}
\]

In particular H_j(d)<0 for the actual nonzero smooth F. On the complete cells the orientation reversal turns B contributions into the corresponding subtraction of the original-wall expression; full cell flux and translation force balance transfer the same value. No opposite sign for the other physical wall follows.

Similarly div T[V]=0 for the stress tensor in MAIN (6.1), and contraction with DX splits into the traceless strain and k^2(div X/2)|V|^2 terms. At a zero wall Tn=|b|^2 n/2. A dilation gives the stated stored-energy difference, not equality of wall moments; a geometric cutoff retains the strain term. These checks verify the signs used in the join and do not independently re-audit C002 as a new nonauthor result.

### Derivative Green sum for the piecewise corrected test

Use g and z_E in E_R, and g and z_C in each C. The outer bilinear Wronskian is zero because both fields are outgoing, equivalently by circle-DtN symmetry. On each A, g and its actual normal derivative are the same from both sides; thus the chi times normal-g terms cancel, leaving -gamma_C g. On B, z_C=0 but N_Cz_C is not zero. The sum gives

\[
\sum_C\langle\gamma_C,(e\cdot\nu_*)q_*\rangle_{A_C}
=\sum_C\langle N_Cz_C,((e\cdot n_C)b_C)1_{B_C}\rangle_{\partial C}.
\tag{C29}
\]

This is MAIN (6.5), with its right side written explicitly as a weak full-boundary pairing rather than an unjustified pointwise conormal integral. It is well-defined: the actual g trace is piecewise smooth, zero at the exposed vertices because q vanishes there, and hence its A and B cuts are H1 full traces. Normal traces of g across open A agree because A is an interior curve of O. The formula needs these actual geometric/regularity facts. Finite exposed endpoints introduce no extra terms.

### Derivative Green for the one global controlled H

For H from (C4), the normal jumps across A are zero and LH=f_C in C, zero in E. The identical sum gives

\[
\sum_C\int_C(D_ev_C)f_C
=\sum_C\int_{B_C}
\left[(e\cdot n_C)b_C\,N_CH-t_C\,N_C(D_ev_C)\right].
\tag{C30}
\]

Substituting the entire (C26), the bracket is

\[
(e\cdot n)b_C N_CH
+\kappa(e\cdot n)b_Ct_C
-(e\cdot\tau)t_C\partial_\tau b_C
+ik(e\cdot d)b_Ct_C.
\tag{C31}
\]

Every buried normal derivative, curvature term, tangential-source derivative and original-plane term remains. Global H has the traces needed for these integrals by section 2; its endpoint values need not vanish because no conormal is being paired with an artificial cut trace here. Core poles and f0 stay outside the integration domains. This verifies MAIN (6.6).

For clarity, if a wider piecewise test has jump gamma, body sources and outer control, the same calculation reads

\[
\int_{E_R}gF_E+\sum_C\int_CgF_C
=\int_{\partial B_R}g\,g_h
-\sum_C\langle\gamma_C,g\rangle_{A_C}
+\sum_C\langle gN_Ch_C-t_CN_Cg,1\rangle_{B_C}.
\tag{C32}
\]

This is a Green-identity clarification derived here, not a new source exclusion. It reduces to (C29) and (C30) in their respective classes. Replacing g by V would require (C25) and its g_p term; the annihilation D_ep=0 is the reason no original incoming term appears in (C29)--(C32).

## 8. Exact pressure tests of the tempting extra implications

### Endpoint zeros are not automatic

Choose a vertex v and y0 in B. Phi(v,y0) is nonzero: for a positive real argument, J0 and Y0 cannot vanish together by their Wronskian. Choose a nonnegative smooth bump rho with integral 1 and sufficiently small support near y0 that
|Phi(v,y)-Phi(v,y0)|<|Phi(v,y0)|/2 there. Then integral Phi(v,y)rho(y)dy is nonzero. Taking f0=rho and no cell controls changes H(v) away from zero even if h0(v)=0. This is an exact mathematical-control test showing why (C15) cannot be omitted; it does not challenge the uncut source identities or change the original physical p.

### Full-kernel orthogonality does not remove the derivative body term

For any e nonzero, some smooth open boundary subarc of bounded C has e.n nonzero: otherwise the divergence identity
integral_partial C (e.x)(e.n)=|e|^2|C| would fail. On such an arc, the actual nonzero v_C cannot have b_C identically zero, by zero-Cauchy UCP. Hence g=D_ev_C has a nonzero boundary trace and is not in E_k(C). Its actual smooth-wall regularity gives g in H1(C).

Let P be the full real-kernel projection and choose the allowed mathematical L2 control

\[
f_C=(I-P)\bar g.
\]

The real basis ensures P commutes with conjugation. Thus Pf_C=0, while

\[
\int_Cg f_C=\|g\|_2^2-\|Pg\|_2^2=\|(I-P)g\|_2^2>0.
\tag{C33}
\]

This is the first exact failure of the proposed inference “P_C f_C=0 makes the derivative pairing in (6.6) zero.” The positive quantity in (C33) results from an explicitly conjugated test choice; no arbitrary bilinear pairing has been declared positive. This is C's additional author-side diagnostic, not an independently accepted patch and not an actual obstacle counterexample.

### Vanishing outside the common ball is compatible with the full compensation

As a standard localization diagnostic, take a smooth cutoff eta compactly supported in B and equal to 1 near all poles of h0. Let H=eta h0. Distributionally

\[
LH=-\Pi+f_0,\qquad
f_0=2\nabla\eta\cdot\nabla h_0+(\Delta\eta)h_0\in C_c^\infty(B).
\]

Whole-space outgoing uniqueness gives H=h0-Sf0. It is zero outside B, including all walls and O. Pairing LH with p gives -<Pi,p>+integral pf0=0, so integral pf0=1, exactly (C10). This explicitly realizes cancellation in the mathematical test class and defeats any suggestion that zero exterior test response forces the control to be zero. It is the familiar compact-source phenomenon, not a new attack or physical matching experiment.

## 9. Coordinator J1/J2: exact class and relation to MAIN

The coordinator defines W=W1+W2-W_*=p-S sigma, where

\[
\sigma=\mu_1+\mu_2-\mu_*=-\sum_C b_C\,ds_{B_C}.
\]

In X0, W=v_C on each disjoint cell and W=0 in the common material. For the stated global smooth f compactly supported in Omega, h=-Sf has Lh=f. Symmetry of the complete kernel gives

\[
\langle\sigma,h\rangle=-\int fS\sigma
=-\int fp+\int fW
=-\int fp+\sum_C\int_Cfv_C.
\]

The same pairing from the complete indexed source sigma is -sum integral_B b_C h. Thus J1 is exactly

\[
\int_\Omega fp=\sum_C\int_Cfv_C+\sum_C\int_{B_C}b_Ch.
\tag{C34}
\]

There is no integration over partial K. Its possible singular topology is irrelevant to this computation. Smooth f may cross buried interfaces; it is one globally prescribed source and its potential has matched traces. For the explicitly allowed finite core point sources, the poles are separated from all cells/walls, W vanishes near them, and <f,p> is an ordinary finite evaluation contribution. The original normalized h0 corresponds to f=-Pi and moment -1, not +1.

Using bar(v_C) in the complete kernel gives integral fv_C=integral (P_C f)v_C. Absolute-value Cauchy--Schwarz then proves J2 with exactly the two displayed fixed-field norms. It is a cost for the original moment of that global source class.

### L2 extension, rather than an assumed identification of classes

For a volume f in L2(Omega), choose global smooth compactly supported approximants in Omega. The local H2 estimates from section 2 imply convergence of their potentials and the complete wall value traces. Pairings with fixed p,v_C,b_C converge. Therefore (C34) and J2 extend to this global L2 volume class; fixed core atoms can be added separately by their exact finite sums.

Now set f=-Pi+f0+sum 1_C f_C as in (C4). Its volume part is L2, but generally not globally smooth across cell boundaries. After this proved extension,

\[
\langle f,p\rangle=-1+\int_Bpf_0+\sum_C\int_Cpf_C=-P(H).
\]

Equation (C34) becomes (C9), and J2 becomes (C13). This is the exact class/sign link to MAIN's single global H. There is no extra incompatibility concealed by changing the notation of the moment.

In contrast, MAIN's separate z_E,z_C are not obtained by inserting only their zero body sources into the root's J1/J2. Their distributional source is (C24), which includes gamma on A and the buried conormals on B. The root's L2 kernel projections do not apply to a surface distribution after one deletes it. Values on the interfaces being equal only removes value-jump derivative sources; it does not remove the normal-jump source. No smoothness of K can fix that omitted term.

## 10. Findings, keep/drop and first open arrow

No core false formula was found in the asserted MAIN (3.2)--(3.13), (4.1)--(4.9), (6.5)--(6.6), or root J1/J2 under their explicit finite-geometry and test-class hypotheses. The L2 extension, endpoint-compatible traces, interface weak pairing and derivative boundary terms have been supplied in detail here. These are justifications of the stated formulas, not silent rewrites of the frozen source. C's extra clarifications (C24), (C32), and diagnostic (C33) are new author-side calculations and are not thereby independently audited.

The precise false or unsupported next lines are:

- H(v)=0 follows automatically after arbitrary controls: false by the bump test.
- Full Dirichlet-kernel orthogonality kills integral (D_ev_C)f_C: false by (C33).
- Zero B value also means zero buried conormal, or matching A values imply gamma=0: unsupported and incompatible with nonzero radiation in (C23) if imposed for a nonzero test.
- The actual V has the homogeneous outgoing outer condition: false; its g_p must remain.
- The opposite-color correction cannot equal 1, or a cost lower bound has an opposing small upper bound: no independent supporting estimate is supplied.
- The root's smooth/global source formulas apply to the separate piecewise fields after their interface source is omitted: a false change of source class.

Keep the exact joint compensation and fixed-field costs as method diagnostics. They show where the independently normalized original-source moment is spent. No new physical configuration is excluded, and no genuinely new original-source input enabling a further exclusion attack emerged from this join. The extra executable tests above clarify failures; they do not create a new physical constraint or justify manufacturing another task.

Complete X0, general X2, N2, M and original CB2D remain separately unproved. X2 cannot inherit disjoint-color volume/source decompositions or a single actual V on hidden common fluid. N2 and M have their own untouched obligations. High spectral indices and every legal geometry in the intended X0 target remain; no extra convexity, shape, mode cutoff or zero-free normal assumption was used.

One first open arrow: original fixed-source and both complete original-wall data force failure of simultaneous full exposed conormal membership for all cells of both colors. R005 C, R011 limited S and all older review scopes remain unchanged. This report is not round control closure, a complete candidate, a fresh final audit of C002, or a whole-verifier submission.

Reproduction is analytic: check the distributional sign (C4); use L2-to-local-H2 estimates before traces; insert p-W_j in the three source pairings; sum full-cell Green with every B term; impose (C15) before cutting; perform the full real-basis correction; calculate the inner-normal sign in (C23); use the actual derivative boundary formula (C26) in the two complete Green sums; finally match the root's source moment to -P(H). No numerical certificate, truncation of physical data, external experiment or additional illumination is involved.
