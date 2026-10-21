# C156 frozen scoped statements

Status: AUTHOR_DERIVATION; independent verification NOT_RUN.
Terminal task verdict is recorded only in RESULT.md.
No assertion here proves A156, a new quartic exclusion, or general CB.

## 1. Hypotheses and conventions

Fix
\[
K=\{x\in\mathbb R^3:\sum_j(x_j^4+x_j^2)<1\},\quad
D=\rho K,\quad 0<\rho<1,\quad k>0,\quad d\in S^2,\quad
p(x)=e^{ikd\cdot x}.
\]
Let \(\Omega=K\setminus\overline D\), \(\Gamma=\partial D\),
\(\Sigma=\partial K\), and
\(E=\ker(-\Delta_\Omega^{Dir}-k^2)\), with every multiplicity.
Take a full real orthonormal basis \(\phi_j\), set
\(q_j=\partial_{\nu_D}\phi_j\) and \(q_j^\Sigma=\partial_{\nu_K}\phi_j\).
Both normals point out of the obstacles, so the shell normal on
\(\Gamma\) is \(-\nu_D\).
The outgoing kernel is \(e^{ik|x-y|}/(4\pi|x-y|)\), with
\((\Delta+k^2)\Phi=-\delta\).
All surface moments below are bilinear; matrix adjoints conjugate.

## 2. Scoped statement S1: physical equivalence (preparation)

The original complete complex far fields coincide if and only if
\(p|_D\in\mathcal H(E)\), where
\(\mathcal H\phi=S_\Gamma\partial_{\nu_D}\phi|_D\).
The map \(\mathcal H\) is injective. For every \(\phi\in E\),
the paired layers equal zero in \(D\) and outside \(K\), and equal
\(-\phi\) in the shell. The real-\(K\) continuation furnished by the
outer layer is existing preparation, not a new domain.

Proof: PHYSICAL_EQUIVALENCE.md §§1–5, including jumps, both Cauchy
traces, full-shell uniqueness and radiation.

## 3. Scoped statement S2: full block and forcing (reused preparation)

With every negative-Hankel row and exact phase as in BF.1,
\(\mathcal H\phi_z=p\) if and only if \(Bz=c\).
Some finite complete-degree \(B_N\) has full column rank. Its
least-squares coefficient is
\(z_0=(B_N^*B_N)^{-1}B_N^*c_N\).
If the low block is compatible, only this coefficient can match the
whole plane. No compatibility or incompatibility of an actual
surviving quartic block is asserted.

Proof: BLOCK_AND_FORCING.md §§1–4. Full clusters off \(k^2\) retain
\((H_{\rm cl}-k^2I)z\) volume forcing and are not homogeneous columns.

## 4. Scoped statement S3: exact limitation of the radiation annihilator

Define
\[
F_j(\theta)=(4\pi)^{-1}\int_\Gamma q_j e^{-ik\theta\cdot y},\quad
\mathcal Az=\sum_jz_jF_j,\quad
C_{ij}=\int_\Gamma q_i S_\Gamma q_j,\quad
b_i(d)=\int_\Gamma q_i p=4\pi\overline{F_i(d)}.
\]
Then \(C^T=C\), \((C-C^*)/(2i)=k\mathcal A^*\mathcal A\), and
\[
\ker C=\ker C^*=\ker\mathcal A,\qquad
b(d)\in\operatorname{Ran}C\quad(d\in S^2).
\]
Thus no left-null annihilator of this compressed matrix separates
the prescribed plane. These statements hold for the original quartic
at all \(0<\rho<1,k>0\), including singular matrices and nonradiating
combinations. They do not assert \(Cz_0=b\).

The exact necessary candidate-specific vector is
\(\delta_C=Cz_0-b\). Its scalar imaginary pairing is
\[
\Im(z_0^*\delta_C)=k\|F_{z_0}\|_2^2+4\pi\Im F_{z_0}(d).
\]
Both walls give the same \(C,b,F,J,B\), with their correlated traces.
The value and sign of this scalar on the surviving quartic candidate
are undetermined.

Proof: FOLLOWTHROUGH_RADIATION_DUAL.md FT.1–FT.4.

## 5. Scoped statement S4: rigorously restricted finite Hankel dual

Set \(r_*=\sqrt{(\sqrt5-1)/2}\),
\(R=\sqrt{(\sqrt{21}-3)/2}\). Only when \(\rho R<r_*\), the already
paid outer representation justifies integration of its centered
addition series over \(\Gamma\). With
\(J_{na,j}=\int_\Gamma q_jj_n(k|y|)T_{na}(\widehat y)\), on the
low-compatible branch,
\[
Cz_0-b=\sum_{n>N}\frac{(2n-1)!!}{k^n}J_n^T(B_nz_0-c_n).
\]
The finite partial sum has the explicit full-tail bound FT.24, with
the actual inner and outer trace norms and geometric/factorial tails.
This is a representation and upper-bound statement; it is not a
positive lower bound. For \(\rho R\ge r_*\), no such boundary series
is asserted, and the exact wall integral remains the definition.

Proof: FOLLOWTHROUGH_RADIATION_DUAL.md FT.6–FT.7. The invalid
inner-source boundary expansion is recorded and not used.

## 6. Scoped statement S5: same-candidate hostile calibration

In a concentric shell at its first radial Dirichlet eigenvalue,
the full eigenspace is one-dimensional. Its unique \(B_0\)-compatible
candidate has inner layer \(j_0(kr)\). It satisfies \(Cz_0=b\) and
the radiation scalar identity exactly, whereas every positive-degree
plane block has a nonzero residual. The formulas include
\(j_0(ka)=0\), and FT.16 gives a nonsingular example.

Proof: FOLLOWTHROUGH_RADIATION_DUAL.md FT.5. This is calibration
of S3, not a substituted target or new physical parameter region.

## 7. Preserved failed attempts

The candidate-specific positive Rellich expression fails plane
annihilation. The polynomial-wall correction retains its volume
terms and its wall subtraction is an exact Green identity; the
obtained upper bounds do not prove a nonzero residual. Their complete
derivations remain in DEFECT_CONSTRUCTION.md. No frozen earlier
artifact is overwritten by S3–S5.

## 8. Original target and first unproved arrow

A156 remains the strict nonmembership \(p|_D\notin\mathcal H(E)\)
throughout the remaining original parameter region after the exact
C152–C155 screens, or a truly new explicit physical block/domain.
No such block or domain is obtained here.

First unproved arrow: the original complete block and coefficient-one
plane constraints imply a strictly nonzero finite appended Hankel
residual at this same \(z_0\), unless the low block is already
incompatible. This is a conclusion to prove, not a hypothesis.

The final target section in blueprint.md reproduces the complete
data/c156.md body verbatim. No blueprint_verified.md is produced.
