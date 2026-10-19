# C003 later-input addendum: B002

**CHECKPOINT.** Separate scope added after the immutable FIRST_REPORT_003.md. At the one post-core check, 2026-10-19T14:10:32Z, input/R012_INBOX_STATUS.json had SHA256 ca05e05c0b86afdc7a11d9a9410f477e5d858ac56534e97e4e734f927cacbd81. It listed B_002 as FROZEN_READY, manifest 3686fe7a1d59a39e73ecd8d5b16c284549f576fa0bde0bc963b17b712d286471. MAIN_002 was absent and has not been read or reviewed. No status polling loop was used.

The complete B_002/PERSONAL_DERIVATION_002.md, SHA256 729e6a765871f77936389b7114ab51b210073915317575ce60ba69f1de43ef84, and its manifest, case coverage, result and state/scope text were read. This is a participating nonleading reconstruction of the actual delivered proof, not reliance on its CHECKPOINT label. The finite R001 geometry is audited under the same explicit dependency boundary as RECONSTRUCTION_003.md: the BO bridge is not supplied in this C packet. Nothing here independently accepts C002 or rewrites the primary first report.

## 1. B's whole-kernel cross-cell null pairing

Assume the complete X0 geometry, with disjoint interiors of all cells across both colors. For any complex kernel element xi_C define e_C=xi_C 1_C in H1(R2). Its weak source is

\[
\lambda_C=Le_C=-N_C\xi_C\,\delta_{\partial C}.
\tag{B1}
\]

Indeed testing the weak eigenfunction against a smooth ambient function gives minus its outward conormal pairing. Since L S lambda=-lambda, both S lambda_C and -e_C have the same source and are outgoing. Their difference is entire homogeneous and outgoing, hence zero:

\[
S\lambda_C=-e_C.
\tag{B2}
\]

For any homogeneous t near cl(C), distributional integration by parts with a cutoff equal to one there gives <lambda_C,t>=<e_C,Lt>=0. For two different cells, zero extensions and their weak gradients have disjoint supports almost everywhere, giving

\[
\langle\lambda_C,e_D\rangle
=-\int\nabla e_C\cdot\nabla e_D+k^2\int e_Ce_D=0.
\tag{B3}
\]

For the same cell, the bilinear kernel equation gives the same zero (also for two different vectors in that kernel). Thus <lambda_C,S lambda_D>=0 for all entries. This is an H^(-1)/H1 pairing; it is not a product of singular boundary sources. Shared corners and coincident arcs cause no undefined product.

Similarly W_* has support on the other side of the exposed interfaces and full zero value trace, so <mu_*,e_C>=0 and <lambda_C,W_*>=0. Since S mu_*=p-W_* and Lp=0,

\[
\langle\mu_*,S\lambda_C\rangle
=\langle\lambda_C,S\mu_*\rangle=0.
\tag{B4}
\]

The complete null matrix is therefore correct. Its vanishing for *every* choice of kernel vectors, before actual matching, shows why it does not discriminate the actual source. Under general X2, the right side of (B3) retains its overlap integral on hidden fluid; it cannot be set to zero. No equality of the two actual fields there has been paid.

## 2. Original-source moment and both complete buried-wall collections

Choose a in the common-material ball. Because S mu_*=p at a and Phi is symmetric,

\[
\langle\mu_*,\Phi(a,\cdot)\rangle=p(a).
\]

The pole is outside each closed cell. Green on each complete cell gives
integral_A_C q_* Phi+integral_B_C b_C Phi=0, where b_C=N_Cv_C=-q_j on B_C. Only after summing both colors do all A_C cover Sigma, giving

\[
\sum_C\int_{B_C}b_C\Phi(a,\cdot)=-p(a).
\tag{B5}
\]

The full residual source mu_1+mu_2-mu_* consequently equals -sum_C b_C delta_B_C, with separately indexed buried contributions, and its layer at a is p(a). In X0 its support lies in K=cl(D1) intersect cl(D2). This does not turn K into a smooth legal obstacle. Opposite normals do not cancel the two actual source densities.

For a real smooth nonnegative rho supported in a common-material ball with integral rho=1, let f0=bar(p)rho and h0=-S_vol f0. Lh0=f0. Symmetry and the original material-interior source identity give

\[
\langle\mu_*,h_0\rangle=-\int f_0p=-\int\rho=-1.
\tag{B6}
\]

The coefficient-one original plane supplies this value. The conjugate in f0 is only a mathematical volume weight; no conjugated or opposite physical illumination is introduced.

## 3. Common-material control: exact zero and quantitative approximate cost

### Statement and proof

For f smooth compactly supported in D1 intersect D2 let h=-S_vol f. Suppose h has zero value on every indexed B_C of both colors. Then h vanishes on O=G1 union G2, <mu_*,h>=0 and integral fp=0.

The set O is connected: the original G_j are connected open sets with nonempty intersection E, and in X0 that is their entire intersection. The function h is homogeneous throughout O and smooth near all the known interfaces, regardless of the regularity of K. On E_R=E intersect B_R and every complete cell, Green's Hermitian energy gives, after summation,

\[
\int_{E_R\ \cup\ \bigcup C}(|\nabla h|^2-k^2|h|^2)
=\int_{\partial B_R}\bar h\,\partial_rh.
\tag{B7}
\]

Opposite A normals cancel for the single smooth h. Every B term is zero by its *own* zero trace, including coincident indexed B terms. The integration is over finitely many known Lipschitz regions, not a guessed smooth boundary of K. Exposed endpoints add no atoms.

For the exact outgoing circle operator,

\[
\eta_n=k\frac{H_n^{(1)\prime}(kR)}{H_n^{(1)}(kR)},\qquad
\Im\eta_n=\frac{2}{\pi R|H_n^{(1)}(kR)|^2}.
\]

This is the direct real-argument Wronskian calculation. With h(R,theta)=sum h_n exp(in theta), the entire imaginary boundary flux is

\[
4\sum_{n\in\mathbb Z}\frac{|h_n|^2}{|H_n^{(1)}(kR)|^2}.
\tag{B8}
\]

Every term is strictly positive unless its coefficient vanishes. The left side of (B7) is real, so the full trace is zero. Outgoing uniqueness gives h=0 exterior to the circle and then UCP gives h=0 in connected O. Finally

\[
\langle\mu_*,h\rangle=-\int fS\mu_*=-\int fp=0.
\tag{B9}
\]

Thus a correction f1 to f0 that achieves these wall zeros must satisfy integral f1 p=-1. The correction cancels the intended moment exactly. This is a valid theorem about the specified control class; it is not a theorem saying that the actual original field vanishes.

### Approximate control and its exact norm

Without imposing zero B trace, summing full-cell Green gives

\[
\sum_C\int_{B_C}b_Ch=\int fp.
\tag{B10}
\]

The actual b_C are L2 along the indexed B arcs by original smooth-wall regularity. Cauchy--Schwarz yields

\[
\left(\sum_C\|h\|_{L^2(B_C)}^2\right)^{1/2}
\ge \frac{|\int fp|}{M_B},\qquad
M_B^2=\sum_C\|b_C\|_{L^2(B_C)}^2.
\tag{B11}
\]

M_B>0 follows by testing f0. Thus unit-moment controls cannot approach zero in the complete indexed B trace norm. There is no cross-geometry uniform M_B and no conclusion from smallness on only compact subarcs with unbounded endpoint concentration. The normal zeros are counted in the integrals and never divided out.

The source itself need not vanish: if g is nonzero smooth compactly supported in the common ball, f=Lg is nonzero and -S_vol f=g. Indeed their difference is whole-plane homogeneous outgoing; compactly supported UCP also rules out Lg=0 unless g=0. This counterexample is at the mathematical-control level. It does not construct a same-data obstacle pair.

For the actual V on O the outer condition is partial_rV=Lambda_out V+g_p with g_p=(partial_r-Lambda_out)p. Its version of (B7) contains integral bar(V)g_p. Dropping this term is the first false step in trying to apply the control theorem to the actual total field.

## 4. B's generalized identity and complete-kernel factorization

Take compatible full H^(1/2) traces of H1 test fields h_E,h_C, with Lh_E=F_E and Lh_C=F_C in L2. Let f be their common value on exposed interfaces, t_C their values on B_C, and g_h=(partial_r-Lambda_out)h_E. The outgoing circle operator is symmetric for the *bilinear* pairing because eta_n=eta_-n; this is not its Hermitian self-adjointness. Green with the actual U_* and v_C gives

\[
\int_\Sigma fq_*=\int_{E_R}U_*F_E+
\int_{\partial B_R}(h_Eg_p-U_*g_h),
\tag{B12}
\]
\[
\int_{A_C}fq_*=-\int_Cv_CF_C-\int_{B_C}t_Cb_C.
\tag{B13}
\]

The inner normal in E_R is -nu_*; this fixes the sign of fq_* in (B12). Consequently

\[
\int_{\partial B_R}(h_Eg_p-U_*g_h)
+\int_{E_R}U_*F_E+\sum_C\int_Cv_CF_C
+\sum_C\int_{B_C}t_Cb_C=0.
\tag{B14}
\]

Every relaxation of the homogeneous common-material control has a displayed term: exterior source, all cell sources, original outer inhomogeneity, outer control or buried trace. None may be discarded by calling h an adjoint.

For zero t_C the local inhomogeneous Dirichlet problem is solvable exactly when

\[
\int_C\xi F_C=-\langle N_C\xi,f1_{A_C}\rangle
\quad\text{for every }\xi\in E_k(C).
\tag{B15}
\]

Use legitimate endpoint-compatible full traces, for example compact support in open A_C. Necessity follows from Green; sufficiency follows by lifting the trace and dividing every nonresonant Dirichlet coefficient, imposing all equality-mode conditions and retaining the whole kernel as freedom. This matches A's characterization and MAIN's signed body forcing.

For the direct sum T of all open-arc compactly supported test spaces, let M map f to the finite list of all conormal moments. If a functional ell vanishes on ker M, define a functional on im M by ell_tilde(Mf)=ell(f); this is well-defined. Extend it to the finite-dimensional ambient space to obtain a linear combination of the rows of M. Applied to ell(f)=integral f q_*, this proves precisely

\[
[\ell=0\text{ on all full-kernel annihilators}]
\quad\Longleftrightarrow\quad
[q_*|_{A_C}\in R_C\text{ for every cell}].
\tag{B16}
\]

This is not a proof that ell is nonzero on the annihilator space. It is the same membership question in exact dual form. Under hypothetical matching, choosing F_E=g_h=t_C=0 and F_C orthogonal to the whole kernel in (B14) yields integral h_E g_p=integral f q_*=0. Any proposed density/controllability step producing a nonzero last pairing must independently supply the missing source incompatibility; the factorization cannot supply it.

## 5. Exact whole-disk approximation gap

On an annulus R1<r<R2 surrounding Omega, take h regular and homogeneous on a disk larger than B_R2. The original p is regular there, so

\[
h-p=\sum_{n\in\mathbb Z}a_nJ_n(kr)e^{in\theta},\qquad
s_*=\sum_{n\in\mathbb Z}b_nH_n^{(1)}(kr)e^{in\theta}.
\]

Comparing each angular Fourier coefficient in the prescribed outgoing normalization gives

\[
b_n=\frac{i^{n+1}}4F_n,\qquad
F_n=\frac1{2\pi}\int F(\theta)e^{-in\theta}\,d\theta.
\tag{B17}
\]

The radial Hilbert norm uses r dr. Projection of H_n=J_n+iY_n onto the complex span of J_n leaves i(Y_n-c_nJ_n), where

\[
c_n=\frac{\int J_nY_n r\,dr}{\int J_n^2 r\,dr},\qquad
D_n=\int Y_n^2r\,dr-\frac{(\int J_nY_n r\,dr)^2}{\int J_n^2r\,dr}>0.
\tag{B18}
\]

The denominator is positive and strictness is the Wronskian obstruction to proportional J_n,Y_n on a radial interval. Parseval then gives

\[
\inf_h\|U_*-h\|_{L^2(\text{annulus})}^2
=2\pi\sum_n|b_n|^2D_n
=\frac\pi8\sum_n|F_n|^2D_n>0.
\tag{B19}
\]

For equality of the infimum, use the finite sums of the individually minimizing J_n coefficients. Each is globally regular; the remaining tail tends to zero because the full actual s_* has finite annular L2 norm and orthogonal projection decreases norm. There is no assertion that the infinite minimizing series extends through the disk. No finite-mode truncation is used in the value of the infimum.

The sum is finite since D_n<=norm(H_n)^2 on the radial interval. It is positive because the actual F is not identically zero. For an explicit dual test choose an n with F_n nonzero and
psi_n=e^(in theta)(Y_n-c_nJ_n). Every regular disk solution, including p, pairs to zero with this annular L2 function, while

\[
\int s_*\bar\psi_n=2\pi i b_nD_n\ne0.
\tag{B20}
\]

Zero extension of psi_n would have radial boundary sources and is not being used as a global homogeneous test. This exactly rejects the claimed approximation by fields regular across the whole enclosed disk. It already applies to one actual obstacle. The actual X0 field is required only on O=R2 minus K; no hypothesis asks it to extend through K. Allowing sources/singularities in K changes the approximation class and removes the premise of (B19). Thus (B19) supplies no actual two-wall exclusion.

## 6. Executed MAIN/B connection and decision

For MAIN's normalized point-pole h_j, sum the full-cell Green identities directly. There is no need to apply B's smooth-volume theorem to delta sources: h_j is smooth near every closed cell and pole separation justifies each Green calculation. Equations (6) and (8) of RECONSTRUCTION_003.md imply

\[
\sum_{\text{all }C}\int_{B_C}b_Ch_j=-1,\qquad
\sum_{C\text{ of color }j}\int_{B_C}b_Ch_j=0.
\]

Consequently, for the opposite color ell=3-j,

\[
\sum_{C\text{ of color }\ell}\int_{B_C}b_Ch_j=-1,\qquad
\left(\sum_{C\text{ of color }\ell}\|h_j\|_{L^2(B_C)}^2\right)^{1/2}
\ge\frac1{M_{B,\ell}},
\quad M_{B,\ell}^2=\sum_{C\text{ of color }\ell}\|b_C\|_2^2>0.
\tag{B21}
\]

This is an exact quantitative form of the main's compensation, preserving the complete second wall and its actual normal zeros. A future claim that these same normalized tests tend to zero on those entire walls would contradict (B21), but no such upper bound or attainable control has been provided. Equation (B21) is C's newly executed cross-calculation, not an independently accepted patch or a new physical configuration exclusion.

**Keep:** B's full-kernel null matrix, normalized original-source control, exact cancellation and fixed-field trace cost, complete generalized identity, and all-mode annular gap, at the stated method-diagnostic scope. No defect was found in these scoped proofs under the explicit finite geometry.

**Drop as closure steps:** deletion of g_p; assertion that the cell reciprocal null matrix yields positive coupling; use of (B16) as an independent nonmembership proof; treating a source-free whole-disk extension as required by X0; or treating the positive trace cost (B11)/(B21) as a contradiction without an independent opposing estimate.

The additional scope does not change the primary decision. P1 remains an executable source-linked test construction. B shows why one concrete proposed two-color wall-canceling control loses the normalization and quantifies its cost. It does not rule out every other bounded adjoint or prove simultaneous matching possible. Complete X0, X2, N2, M and original CB2D remain unproved, with the same single first open arrow. No review of unseen MAIN002, no round closure, no whole verifier, and no fresh final full-branch acceptance are claimed.
