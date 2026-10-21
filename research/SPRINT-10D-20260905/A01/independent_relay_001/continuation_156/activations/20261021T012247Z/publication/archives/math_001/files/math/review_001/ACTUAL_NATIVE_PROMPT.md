Run_id: 20261021T015650Z_8488eb8b26d8. Statement: # C156 frozen scoped statements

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
. Proof:
# C156 frozen scoped author proof packet

The main target remains unresolved. This packet freezes preparation, explicit failed paths and the radiation-annihilator limitation; it claims no new physical exclusion. No independent verifier has run in this author-only turn. The coordinator will arrange distinct native verification after author completion.

The component bodies below are byte-preserved. Each has its own numbered statements, proof, scope and failure boundary. The final component includes the complete fixed carrying proofs.


# Frozen component 1: results/c156/STATEMENT.md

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


# Frozen component 2: results/c156/PHYSICAL_EQUIVALENCE.md

# C156 physical equivalence — author derivation

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY. This file has not
undergone independent verification. All objects below belong to the original
experiment. The signs and converse are supplied explicitly.

## 1. Statement and hypotheses

Let
\[
K=\{x\in\mathbb R^3:\textstyle\sum_j(x_j^4+x_j^2)<1\},\quad
D=\rho K,\quad 0<\rho<1,\quad \Omega=K\setminus\overline D,
\]
\[
\Gamma=\partial D,\quad\Sigma=\partial K,\quad
p(x)=e^{ikd\cdot x},\quad k>0,\quad d\in S^2.
\]
Put \(L=\Delta+k^2\). Use \(L\Phi_k=-\delta\) and
\(S_Aq(x)=\int_A\Phi_k(x-y)q(y)\,dS_y\).
The normals \(\nu_D,\nu_K\) point out of the respective obstacles.
The shell normal is \(-\nu_D\) on \(\Gamma\) and \(\nu_K\) on \(\Sigma\).
Let \(E=\ker(-\Delta_\Omega^{\rm Dir}-k^2)\), the complete complexification
of the real eigenspace, and
\(\mathcal H\phi=S_\Gamma\partial_{\nu_D}\phi|_D\).

**Proposition PE.** Equality of the complete complex far fields for the two
original coefficient-one plane-wave experiments is equivalent to
\(p|_D\in\mathcal H(E)\). The map \(\mathcal H\) is injective.

## 2. Physical foundation and jumps

Both boundaries are smooth, strictly convex and star-shaped: the defining
real polynomial has Hessian \(\operatorname{diag}(12x_j^2+2)>0\), its
gradient is nonzero on the boundary, and every ray has one positive root.
The shell and both exteriors are connected.

We use the fixed-obstacle exterior Dirichlet theorem at every real \(k>0\),
including interior resonances. Its complete carrying proof is
`data/c156.refs/c152_proof.md`, FIXED_PHYSICAL_FOUNDATION §§1–2, also embedded
in the repaired C155 proof. It constructs the solution by
\(\frac12+K_k-i\eta S_k\), uses the interior impedance identity for
injectivity, and retains all outgoing spherical modes in exterior uniqueness.
The exact same-normal single-layer jump is
\[
S^+q=S^-q,\qquad
\partial_\nu^+Sq-\partial_\nu^-Sq=-q.                 \tag{PE.1}
\]
Here plus is the exterior of the obstacle. No bare single-layer inverse is
used. Smooth data give smooth traces; shell Dirichlet eigenfunctions are
smooth up to both walls.

A homogeneous Helmholtz solution with zero value and normal traces on a
boundary patch extends by zero as a weak homogeneous solution across that
patch: both distributional interface terms vanish. Elliptic regularity and
interior analyticity then make it zero in a neighborhood. Analytic unique
continuation makes it zero on a connected domain. Interior analyticity follows
also by the harmonic lift \(e^{kt}u(x)\).

An entire solution outgoing outside a ball is zero. Its full-ball Green flux
has zero imaginary part, whereas the differentiated outgoing expansion gives
\(k\|u^\infty\|_2^2\); hence every outgoing spherical coefficient vanishes.
Unique continuation finishes the argument.

## 3. Actual inner source identity and forward implication

Let \(U_D=p+u_D^s\) be the actual total field and
\(\gamma=\partial_{\nu_D}U_D\). Extend \(U_D\) by zero into \(D\), writing
\(U_D^0\). Integration by parts with its zero Dirichlet trace gives
\[
L U_D^0=\gamma\delta_\Gamma.
\]
Thus \(U_D^0-p+S_\Gamma\gamma\) is a weak entire homogeneous solution,
outgoing outside a ball. The preceding uniqueness result gives
\[
S_\Gamma\gamma=p\text{ in }D,\qquad
U_D=p-S_\Gamma\gamma\text{ outside }\overline D.       \tag{PE.2}
\]
This identity includes the incident-wave compensation of both original
Green terms. Equivalently exterior Green gives
\(u_D^s=-D_\Gamma p-S_\Gamma\gamma+S_\Gamma\partial_\nu p\), and the entire
incident field has \(D_\Gamma p-S_\Gamma\partial_\nu p=0\) outside \(D\).

If the far fields coincide, all-mode Rellich and connected exterior
continuation give \(U_D=U_K\) outside \(K\). Since \(U_D\) is defined across
\(\Sigma\), its trace on that wall is zero. Therefore
\(\phi=U_D|_\Omega\in E\), with inner normal derivative \(\gamma\), and
(PE.2) gives \(\mathcal H\phi=p|_D\).

## 4. Converse: complete Cauchy matching, shell continuation and radiation

Suppose \(\phi\in E\) and \(S_\Gamma q=p\) in \(D\), where
\(q=\partial_{\nu_D}\phi\). Define \(U=p-S_\Gamma q\) outside \(D\).
Its scattered part is outgoing and it solves the original Helmholtz equation.
Continuity of the layer gives \(U|_\Gamma=0\). On the same fixed normal,
(PE.1) gives
\[
\partial_{\nu_D}^+U
=\partial_{\nu_D}p-(\partial_{\nu_D}^-S_\Gamma q-q)=q. \tag{PE.3}
\]
Thus \(U-\phi\) has **both** zero Cauchy traces on \(\Gamma\).
Weak zero extension across an inner-wall patch and unique continuation on
the full connected shell give \(U=\phi\) throughout \(\Omega\).
In particular \(U|_\Sigma=0\). The exterior Dirichlet uniqueness theorem
identifies \(U\) with \(U_D\), and its restriction outside \(K\) with \(U_K\).
The incident wave, frequency, direction, coefficient and radiation condition
are identical. This proves the reverse implication for the full far field.

## 5. Paired layers, complete data and injectivity

Set \(q_\Gamma=\partial_{\nu_D}\phi\),
\(q_\Sigma=\partial_{\nu_K}\phi\), and extend \(\phi\) by zero outside
\(\Omega\). The same distributional calculation yields
\[
L\phi^0=q_\Gamma\delta_\Gamma-q_\Sigma\delta_\Sigma.
\]
Consequently the entire outgoing solution
\(S_\Gamma q_\Gamma-S_\Sigma q_\Sigma+\phi^0\) is zero, so
\[
S_\Gamma q_\Gamma-S_\Sigma q_\Sigma=
\begin{cases}0&x\in D,\\-\phi(x)&x\in\Omega,\\0&x\notin\overline K.
\end{cases}                                                       \tag{PE.4}
\]
The full bounded-domain Green formula has both value and derivative terms
on both walls. Its value terms vanish because \(\phi\) has zero traces;
there are no open source surfaces, end caps, omitted side surfaces or chosen
complex branches in this real closed-surface calculation.

In particular the interior germ \(\mathcal H\phi\) continues through real
\(K\) as \(S_\Sigma q_\Sigma\). This is an identity for **every** \(\phi\in E\),
not a new continuation domain or a plane-specific contradiction.

If \(\mathcal H\phi=0\), the inner layer is zero in \(D\), hence has zero
boundary value. Exterior outgoing uniqueness makes that layer zero outside
\(D\); its normal jump then gives \(q_\Gamma=0\). Shell Cauchy uniqueness
gives \(\phi=0\). This proves injectivity without removing any resonance.

## 6. Scope, first unproved line and reproduction

PE proves an equivalence and injectivity. It does not prove nonmembership.
No complex defect \(J\) is constructed. Reproduce by the displayed
distributional identities, the same-normal jump, and shell Cauchy gluing.
The first open arrow for A156 remains a strictly nonzero actual forcing
residual at a surviving complete block, not any step of this interface.


# Frozen component 3: results/c156/BLOCK_AND_FORCING.md

# C156 complete block and prescribed forcing

Author derivation; independent verification has not run.

## 1. Complete space and conventions

Use the geometry, normals and original \(p=e^{ikd\cdot x}\) of
PHYSICAL_EQUIVALENCE.md. Take a complete real orthonormal basis
\(\phi_1,\ldots,\phi_r\) of the full shell eigenspace at \(k^2\).
All accidental multiplicities, low modes and symmetry sectors are included.
Set \(q_j=\partial_{\nu_D}\phi_j\) and \(h_j=S_\Gamma q_j|_D\).
If \(r=0\), the interface already excludes collision; the unresolved case
has \(r>0\).

For the usual complex orthonormal spherical harmonics define
\[
H_n(t)=\frac{i t^{n+1}}{(2n-1)!!}h_n^{(1)}(t),\quad(-1)!!=1,
\]
\[
t^-_{nm}(y)=|y|^{-n-1}H_n(k|y|)\overline{Y_{nm}(\widehat y)},\qquad
B_{nm,j}=\int_\Gamma q_jt^-_{nm}\,dS,
\]
\[
c_{nm}=\frac{4\pi i^n k^n}{(2n-1)!!}\overline{Y_{nm}(d)}.       \tag{BF.1}
\]
Every \(n\ge0\) and \(-n\le m\le n\) is retained. Integrals defining rows
are complex bilinear. Matrix \(*\) is conjugate transpose. If a Hilbert inner
product linear in its first slot is used, \(\int\gamma e=\langle\gamma,\bar e\rangle\).
This is the repaired C155 convention, not the old followthrough formula.

## 2. Full equations and exact finite candidate

On each strict centered ball inside \(D\), the addition formula is
\[
\Phi_k(x-y)=ik\sum_{n,m}j_n(k|x|)h_n^{(1)}(k|y|)
Y_{nm}(\widehat x)\overline{Y_{nm}(\widehat y)}.
\]
The coefficient follows from \(j_n(h_n^{(1)})'-j_n'h_n^{(1)}=i/t^2\).
The full plane expansion has coefficients \(4\pi i^n\overline{Y_{nm}(d)}\).
Uniform convergence on strict smaller balls permits projection and gives
\[
\sum_jz_jh_j(x)-p(x)=
\sum_{n,m}\frac{(2n-1)!!}{k^n}j_n(k|x|)
 (B_{nm}z-c_{nm})Y_{nm}(\widehat x).                         \tag{BF.2}
\]
Comparison takes place on an **open radial interval**. The analytic function
\(j_n(kr)\) is not identically zero; no division at a chosen Bessel zero is used.
Analytic continuation in connected \(D\) proves
\[
\mathcal H(\textstyle\sum z_j\phi_j)=p|_D\quad\Longleftrightarrow\quad Bz=c.
\]

If \(Bz=0\), (BF.2) without the forcing and PE injectivity give \(z=0\).
The nested finite-dimensional kernels of all rows through degree \(N\)
therefore become zero for some finite \(N\). Thus a full-degree \(B_N\)
has full column rank. This is reused preparation, not a certificate.

Define
\[
z_0=(B_N^*B_N)^{-1}B_N^*c_N,\quad e_N=B_Nz_0-c_N.             \tag{BF.3}
\]
The low residual must first be checked. If it vanishes, \(z_0\) is the only
possible candidate. It is nonzero since \(c_{00}=\sqrt{4\pi}\ne0\).
For a later **complete physical** row block \(N<n\le M\), the required
quantity is
\[
r_{N,M}=B_{(N,M]}z_0-c_{(N,M]}.                              \tag{BF.4}
\]
No value of (BF.3) or (BF.4) for a surviving original quartic event has been
certified in this author turn. \(N\) is existential, not an invented
effective cutoff, and no resonance event has been numerically located.

## 3. Both phases in a real harmonic basis

A unitary change to real orthonormal harmonics \(T_{na}\) preserves every
row. Write \(h_n^{(1)}=j_n+i y_n\). Then the exact matrix splits as
\[
B_n=A_n+iD_n,\quad
A_{na,j}=-\frac{k^{n+1}}{(2n-1)!!}\int_\Gamma q_j y_n(ks)T_{na}\,dS,
\quad
D_{na,j}=\frac{k^{n+1}}{(2n-1)!!}\int_\Gamma q_j j_n(ks)T_{na}\,dS.\tag{BF.5}
\]
Both \(A_n,D_n\) are real. For \(z_0=a+ib\), the real/imaginary rows are
\(A_na-D_nb=\Re c_n\) and \(A_nb+D_na=\Im c_n\).
The forcing alternates with \(i^n\); deleting the smaller Bessel phase
changes these exact equations. Complete rank of \(B_N\) supplies no separate
coercivity for \(A_n\), nor a lower bound for an appended forcing residual.

## 4. Full clusters off the exact eigenvalue

If an entire real Riesz cluster with orthonormal frame \(\psi_j\) is used,
write \(-\Delta\psi_j=\sum_i(H_{\rm cl})_{ij}\psi_i\),
\(\phi=\sum z_j\psi_j\), and
\[
f=(-\Delta-k^2)\phi=\sum_i[(H_{\rm cl}-k^2I)z]_i\psi_i.
\]
The spectral equation \((H_{\rm cl}-k^2I)z=0\) must be imposed, not inferred
from cluster membership. For all \(z\), the exact source identity is
\[
S_\Gamma q_\Gamma-S_\Sigma q_\Sigma=V_k f-\phi^0,
\qquad V_k f(x)=\int_\Omega\Phi_k(x-y)f(y)\,dy.               \tag{BF.6}
\]
Indeed both sides have distributional Helmholtz source
\(-q_\Gamma\delta_\Gamma+q_\Sigma\delta_\Sigma\), and their difference is
entire outgoing. The Green testing identity is
\[
\int_\Gamma q_\Gamma v-\int_\Sigma q_\Sigma v
=\int_\Omega\phi Lv+\int_\Omega vf.                         \tag{BF.7}
\]
The volume term has not been deleted. No off-eigenvalue cluster vector is
used as a homogeneous column in the research below.

## 5. Previously established screens and limitations

The complete C152 proof was read. Its collision implication is the doubled
orbit injection \(2\mathbb C[Gd]\hookrightarrow E\), with every stabilizer
and every irreducible multiplicity. That is existing screening, not C156
progress. The repaired C155 bound excludes \(\rho b_0<r_c\), and its stated
closed all-ratio frequency range is \(k\le k_{\rm new}\). The open ratio
endpoint has not been included. No frozen constant is optimized here.

The problem packet's remaining set keeps
\(\rho\ge r_c/b_0\), \(k>k_{\rm new}\), and
\(k^2R_{\max}^2>\pi^2/(1-\rho)^2+6\), together with the full C152 filters.
C153 global qualitative finiteness is not used as a carrying theorem or
an event list; its full proof was not reread in this turn.

Reproduction: check (BF.1)–(BF.2) against C155 Part C.0, PE injectivity,
and then the finite least-squares identity. These are preparation. The
unpaid step is a strict nonzero value in (BF.3) or (BF.4) for the original
surviving parameters, without adding that inequality as a hypothesis.


# Frozen component 4: results/c156/DEFECT_CONSTRUCTION.md

# C156 actual nonzero attempts and their failure boundary

Author research. Selected mechanism: DIRECT finite physical Hankel residual.
No complex \(J\) passed the required contact/connection/nontriviality entry
gate; none was selected or named as if it existed. There is one correction
of the direct argument below, not a sequence of complex-continuation forks.

Use the original quartic, complete real eigenbasis, bilinear rows and the
same candidate \(z_0\) of BLOCK_AND_FORCING.md. Work on the branch where
\(B_Nz_0=c_N\); the low incompatibility itself has not been decided.
Set \(\phi_0=\sum_j(z_0)_j\phi_j\). There are no free density coefficients.

## 1. First attempt: turn two-wall dilation positivity into a defect

For a smooth solution \(u\) of \((\Delta+k^2)u=0\), define the real stress
vector
\[
\mathscr R(u)=2\Re[(x\cdot\nabla\bar u)\nabla u]
-x(|\nabla u|^2-k^2|u|^2).
\]
Direct differentiation, including the mixed derivative terms, gives
\[
\operatorname{div}\mathscr R(u)=-|\nabla u|^2+3k^2|u|^2.       \tag{DC.1}
\]
For a shell Dirichlet eigenfunction, the tangential derivatives vanish on
both walls, so \(\mathscr R(u)\cdot\nu_\Omega=(x\cdot\nu_\Omega)
|\partial_{\nu_\Omega}u|^2\). Integration and the exact energy identity give
\[
\mathscr Q(\phi_0):=
\int_\Sigma(x\cdot\nu_K)|q_{\Sigma,0}|^2-
\int_\Gamma(x\cdot\nu_D)|q_{\Gamma,0}|^2
=2k^2\|\phi_0\|_2^2=2k^2\|z_0\|_2^2>0.                   \tag{DC.2}
\]
The strict sign is tied to **this same** candidate: \(c_{00}\ne0\) forces
\(z_0\ne0\). Thus this attempt really reaches a candidate-specific positive
quantity, not just nonzero behavior somewhere in \(E\).

The attempted next implication was that (DC.2) obstructs equality of the
interior field with the plane. It fails. It has neither furnished a linear
functional of the continued interior field nor proved annihilation of the
plane. In fact the derivative-only quadratic on the prescribed plane is
explicitly strictly positive:
\[
\mathscr Q(p)=k^2(1-\rho^3)
\int_\Sigma(y\cdot\nu_K(y))(d\cdot\nu_K(y))^2\,dS_y>0.       \tag{DC.3}
\]
Here the normal is unchanged by homothety, the area scales by \(\rho^2\),
and the support factor by \(\rho\). Strict star-shapedness makes
\(y\cdot\nu_K>0\). At a support point in direction \(d\), the normal is
\(d\); continuity gives a patch with positive remaining factor. Thus the
integral is positive for every original \(d\).

The full stress identity does not repair the annihilation:
\[
\mathscr R(p)=2k^2(d\cdot x)d,\qquad
\int_{\partial\Omega}\mathscr R(p)\cdot\nu_\Omega
=2k^2|\Omega|>0.                                           \tag{DC.4}
\]
Dropping its non-Dirichlet boundary terms on \(p\) would be an error.
Moreover \(\phi_0\) is a shell field and \(\mathcal H\phi_0\) is an interior
layer field: they cannot be interchanged in (DC.2). Linearizing the quadratic
against \(\phi_0\) does not prove a plane-annihilation identity either.
No \(J(p)=0\) or \(r_{N,M}\ne0\) follows.

This is a failed certificate construction, not a counterexample to A156.
The exact spherical eigenfield in CALIBRATION.md also has positive (DC.2)
and an entire inner layer, so positivity cannot measure a universal
nonremovable singularity.

## 2. One evidence-based correction: retain the wall-polynomial volume terms

The failure above comes from replacing a forcing-sensitive relation by a
quadratic identity common to every shell eigenfield. The correction keeps
the specified Hankel forcing and tests the exact two-wall equations.

Write \(s^2=x\cdot x\) on real space and
\[
P_a(x)=\sum_i x_i^4+a^2s^2-a^4,\qquad a\in\{1,\rho\}.
\]
The outer wall is \(P_1=0\) and the inner wall is \(P_\rho=0\). Exact
subtraction gives
\[
P_1-P_\rho=(1-\rho^2)(s^2-1-\rho^2).                       \tag{DC.5}
\]
For a homogeneous Helmholtz test \(v\) on the closed shell, put
\[
\mathcal C_a v=(12s^2+6a^2)v+
\sum_i(8x_i^3+4a^2x_i)\partial_i v.
\]
The product rule gives \(L(P_a v)=\mathcal C_a v\). The full bilinear
Green identity, with the normals of PE, is
\[
\int_\Gamma q_{\Gamma,0}w-\int_\Sigma q_{\Sigma,0}w
=\int_\Omega\phi_0 Lw.                                    \tag{DC.6}
\]
No complex conjugation belongs in this identity.

Take \(v=t^-_{nm}\). It is smooth on the shell, which stays away from its
center at zero. Define the actual rows
\[
B^\Gamma_{nm}z_0=\int_\Gamma q_{\Gamma,0}v,\quad
B^\Sigma_{nm}z_0=\int_\Sigma q_{\Sigma,0}v,
\]
\[
Q^A_{nm}z_0=\int_A s^2q_{A,0}v\quad(A=\Gamma,\Sigma),\qquad
V^a_{nm}z_0=\int_\Omega\phi_0\mathcal C_a v.
\]
They are all linear expressions in the **same** \(z_0\), from the full
original eigenbasis. In particular \(V^a\) is not a free loading.
Using (DC.5) on each respective wall in (DC.6) yields
\[
(1-\rho^2)[Q^\Gamma_{nm}-(1+\rho^2)B^\Gamma_{nm}]z_0
=V^1_{nm}z_0,                                               \tag{DC.7}
\]
\[
(1-\rho^2)[Q^\Sigma_{nm}-(1+\rho^2)B^\Sigma_{nm}]z_0
=V^\rho_{nm}z_0.                                            \tag{DC.8}
\]
These formulas retain the whole volume, both wall sources, all angular
indices and the exact outgoing Hankel function.

Thus an appended physical forcing defect has the exact expression
\[
r_{nm}=B^\Gamma_{nm}z_0-c_{nm}
=\frac{Q^\Gamma_{nm}z_0-(1-\rho^2)^{-1}V^1_{nm}z_0}
       {1+\rho^2}-c_{nm}.                                  \tag{DC.9}
\]
Equation (DC.9) binds the correction to the required candidate. It does
not assert that its right side is nonzero.

## 3. Why subtracting the two wall equations gives no new row

For every \(\phi\in E\), (DC.6) with \(w=v\) gives
\(B^\Gamma_{nm}=B^\Sigma_{nm}\). Further,
\[
\mathcal C_1v-\mathcal C_\rho v=(1-\rho^2)(6v+4x\cdot\nabla v),
\qquad L(s^2v)=6v+4x\cdot\nabla v.
\]
Consequently subtracting (DC.8) from (DC.7) gives exactly
\[
(Q^\Gamma_{nm}-Q^\Sigma_{nm})z_0
=\int_\Omega\phi_0(6v+4x\cdot\nabla v),                    \tag{DC.10}
\]
which is (DC.6) with \(w=s^2v\). There is no new forcing row after that
elimination. This is a precise redundancy of this wall-polynomial pair;
it does not say all conceivable physical Hankel tests are redundant.

For a full Riesz cluster off \(k^2\), the right sides of (DC.7) and
(DC.8) have the additional terms \(\int_\Omega fP_1v\) and
\(\int_\Omega fP_\rho v\), respectively, with
\(f=(H_{\rm cl}-k^2I)z\) interpreted in the cluster frame.
The unweighted row difference is \(\int_\Omega fv\); the weighted one is
\(\int_\Omega\phi L(s^2v)+\int_\Omega fs^2v\).
The same subtraction remains valid only with all these terms retained.

## 4. Actual nonzero estimate attempted after the correction

The weight \(1+\rho^2-s^2\) is strictly positive on \(\Gamma\).
One might try to use \(s^2\le\rho^2R_{\max}^2<1+\rho^2\) to dominate
\(Q^\Gamma z_0\) by a strict multiple of \(B^\Gamma z_0\), leaving a
nonzero plane forcing in (DC.9). This step is not justified: both are
oscillatory **bilinear** moments, and \(q_{\Gamma,0}\) is generally complex.
A pointwise weight inequality bounds the integral of absolute values; it
does not bound the absolute value of one signed moment by another.
No positivity theorem for these moments on the full surviving \(E\) is
available in the read dependencies.

Retaining the volume term is decisive as well. Put
\(a=\rho r_*>0\), \(S=R_{\max}\), and \(D_n=(2n-1)!!\).
The exact finite Hankel polynomial gives, uniformly for real \(s\le S\),
\(|H_n(ks)|\le e^{kS}\), \(|H'_n(ks)|\le2e^{kS}\).
The complete harmonic addition identities give
\[
\|v_n(x)\|_{\ell_m^2}\le
e^{kS}a^{-n-1}\sqrt{(2n+1)/(4\pi)},
\]
\[
\|\nabla v_n(x)\|_{\ell_m^2(\mathbb C^3)}\le
C(k,S,a)(n+1)a^{-n-2}\sqrt{2n+1}.                           \tag{DC.11}
\]
For the angular part use
\(\sum_m|\nabla_SY_{nm}|^2=n(n+1)(2n+1)/(4\pi)\); the radial derivative
is bounded by differentiating \(s^{-n-1}H_n(ks)\).
For the fixed candidate its smooth traces have finite \(L^2\) norms.
Cauchy–Schwarz therefore proves only bounds of the form
\[
\|Q^\Gamma_nz_0\|+\|V^1_nz_0\|
\le C(\rho,k,z_0)(n+1)\sqrt{2n+1}\,a^{-n-2}.                \tag{DC.12}
\]
In contrast, the exact nonzero forcing row is
\[
\|c_n\|=\sqrt{4\pi(2n+1)}\frac{k^n}{D_n}>0.                \tag{DC.13}
\]
The upper envelope in (DC.12), divided by (DC.13), has the factor
\(D_n/(ka)^n\), which grows faster than every fixed exponential.
Indeed consecutive ratios of that factor are \((2n+1)/(ka)\).
These estimates therefore do not establish a useful small upper bound
relative to the actual forcing, nor any signed lower bound for (DC.9).
This is an insufficiency of the obtained bounds, not a lower bound for
the actual rows and not evidence of a collision.

We have neither evaluated a surviving exact block nor bounded the
correlated difference in (DC.9) away from \((1+\rho^2)c_n\).
The correction consequently ends without a nonzero certificate. Its
volume terms cannot be discarded, replaced by free coefficients, or
absorbed into an added nonzero hypothesis.

## 5. Scope and reproduction

The result of this research is the displayed failure analysis and the
exact same-candidate volume identity, not new physical exclusion.
The Rellich and Green formulas are standard tools; their reconstruction
and spherical calibration are not counted as main-target progress.
`scripts/exact_checks.py` checks the polynomial and radial identities with
exact rational arithmetic, and `logs/exact_checks.log` retains its output.
Those checks do not verify the analytic proof or A156.

The sole first open arrow is still: from the original complete-block and
plane constraints, prove \(B_{(N,M]}z_0-c_{(N,M]}\ne0\) for an actual finite
\(M>N\) in the claimed surviving parameter range (or prove low-block
incompatibility). No mature full-target proof has been assembled.


# Frozen component 5: results/c156/CALIBRATION.md

# C156 concentric-shell hostile calibration

Author derivation. This section tests proposed implications; it does not
replace the original quartic by spheres or count as a new physical domain.

## 1. An exact nonzero eigenfield with an entire inner layer

Let \(0<a<b\), \(k=m\pi/(b-a)\) for an integer \(m\ge1\), and
\[
\phi(r)=\frac{\sin(k(r-a))}{r},\qquad a<r<b.
\]
The radial equation \(\phi''+2\phi'/r+k^2\phi=0\) and both Dirichlet
conditions hold exactly. Normals out of the inner and outer balls are
both the increasing radial direction, so
\[
q_\Gamma=k/a,\qquad q_\Sigma=k(-1)^m/b.
\]
The constant-density sphere formula, obtained by the complete addition
theorem and its degree-zero projection, is
\[
S_{|y|=a}q(x)=ik a^2q\,h_0^{(1)}(ka)j_0(k|x|)\quad(|x|<a).
\]
Since \(h_0^{(1)}(t)=-ie^{it}/t\), its value is
\[
h(x)=k e^{ika}j_0(k|x|).                                    \tag{CA.1}
\]
The power series of \(j_0\) makes this entire in \(x\in\mathbb C^3\).
It is nonzero. The outer layer inside the outer ball has the same value,
because \((-1)^m e^{ikb}=e^{ika}\). Both exterior layers also agree:
their outgoing coefficient uses
\((-1)^m\sin(kb)=\sin(ka)\). Thus the paired-layer identity holds in all
three regions and is compatible with a nonzero eigenfield.

Here
\[
\|\phi\|_{L^2(\Omega)}^2=2\pi(b-a),\qquad
\mathscr Q(\phi)=4\pi k^2(b-a)>0.
\]
This explicitly refutes a universal inference from nonzero eigenfield or
positive two-wall Rellich form to singularity of its inner field.
It does not refute plane-wave exclusion: (CA.1) is a radial standing wave.

## 2. All spherical multiplicities still give a strict plane residual

For the complete Dirichlet eigenspace of this concentric shell at an
arbitrary fixed \(k\), separation into all spherical harmonics gives radial
Sturm–Liouville equations. A nonzero component of degree \(\ell\) obeys
\[
k^2=\frac{\int_a^b[r^2|f'|^2+\ell(\ell+1)|f|^2]dr}
              {\int_a^b r^2|f|^2dr}
\ge\frac{\ell(\ell+1)}{b^2}.
\]
Thus only finitely many degrees occur. All \(m\), all radial solutions
and all accidental coincidences at \(k^2\) remain included.
Rotational invariance of the sphere layer preserves each harmonic degree.
If \(n(n+1)>k^2b^2\), the entire degree-\(n\) block of \(B\) is zero.
For every direction \(d\), however,
\[
\|c_n(k,d)\|=\sqrt{4\pi(2n+1)}\frac{k^n}{(2n-1)!!}>0.
\]
Consequently \(B_nz-c_n=-c_n\ne0\) for **every** candidate \(z\).
This is an exact finite Hankel certificate for the calibration geometry;
it explains how entire column fields and a plane-specific defect coexist.

## 3. Why its angular cutoff is unavailable on the original quartic

The quartic is invariant under signed coordinate permutations, not all
rotations. For \(X=x_1\partial_2-x_2\partial_1\),
\[
XP_1=4x_1x_2(x_2^2-x_1^2),
\]
which is not identically zero on its wall. At a Dirichlet wall,
\(X\phi=(X\cdot\nu)\partial_\nu\phi\), which need not have zero trace.
Thus the angular generator does not preserve the Dirichlet operator domain.
The full \(SO(3)\) separation used above cannot be imposed on this shell.

There is also a direct boundary test against a finite angular *zero
extension* of any nonzero quartic-shell eigenfield. Choose
\(r\in(\max\{r_*,\rho R_{\max}\},R_{\max})\). This interval is nonempty.
On an open set of directions \(R(\theta)<r\), the zero extension vanishes;
on a nonempty open set \(R(\theta)>r\), the sphere lies in the shell.
A finite sum of spherical harmonics is analytic on \(S^2\) and cannot
vanish on an open patch without vanishing everywhere. If the zero
extension had any finite angular cutoff on almost every such sphere,
it would vanish throughout an open subset of the shell; elliptic
analyticity would force the eigenfield to be zero. This contradicts the
nonzero hypothesis.

This last observation concerns the shell zero extension, **not** a theorem
that \(\mathcal H\phi\) cannot be a finite harmonic entire field. Scattering
can mix angular degrees. It therefore does not by itself give the missing
quartic Hankel residual.

## 4. Dependencies and scope

The radial equation, complete harmonic decomposition, addition theorem and
Wronskian normalization are the same as in the fully read C152/C155 bodies.
Primary formula check: NIST DLMF §10.50.1,
https://dlmf.nist.gov/10.50 ; the Hankel convention is
\(h_n^{(1)}=j_n+i y_n\). No new paper theorem is used.
Reproduce (CA.1) from the exact degree-zero formula and the sign
\(k(b-a)=m\pi\); reproduce the full-plane residual by the addition theorem
\(\sum_m|Y_{nm}(d)|^2=(2n+1)/(4\pi)\).

No universal per-column singularity assertion is made. No finite angular
standing wave has been substituted for the prescribed coefficient-one plane.


# Frozen component 6: results/c156/FOLLOWTHROUGH_RADIATION_DUAL.md

# C156 followthrough: the physical radiation dual at the same candidate

Author derivation, not independently verified. This document responds to
the coordinator's requests to continue the DIRECT Hankel attempt and to
check the same-candidate sphere and convergence issues. It supplements,
and does not change, the files bound by PRE_FOLLOWTHROUGH.sha256.
No new mechanism, complex defect, verifier or model role is introduced.

## FT.1. Exact objects, forcing, and the attempted nonzero argument

Use the original quartic geometry, normals, complete real orthonormal
shell eigenbasis \(\phi_1,\ldots,\phi_r\), and all rows \(B,c\) in
BLOCK_AND_FORCING.md. Write
\[
q_j=\partial_{\nu_D}\phi_j,\qquad q_j^\Sigma=\partial_{\nu_K}\phi_j,
\qquad h_j=S_\Gamma q_j|_D.
\]
There is no independent choice of either wall trace. Let \(B_N\) be the
same complete-degree full-column-rank block and
\[
z_0=(B_N^*B_N)^{-1}B_N^*c_N.
\]
We investigate the still undecided low-compatible branch \(B_Nz_0=c_N\).
This branch condition is not an extra hypothesis in a claim of exclusion.

Define actual physical quantities
\[
F_j(\theta)=\frac1{4\pi}\int_\Gamma
 q_j(y)e^{-ik\theta\cdot y}\,dS_y,\qquad
\mathcal A z=\sum_jz_jF_j,\quad F_z=\mathcal A z,
                                                        \tag{FT.1}
\]
\[
C_{ij}=\int_\Gamma q_i(x)(S_\Gamma q_j)(x)\,dS_x,\qquad
b_i(d)=\int_\Gamma q_i(x)e^{ikd\cdot x}\,dS_x.
                                                        \tag{FT.2}
\]
The weakly singular double integral defining \(C\) is integrable on the
smooth closed surface. All these integrals are bilinear; \(*\) always
denotes conjugate transpose or Hilbert adjoint. In particular
\[
b_i(d)=4\pi\overline{F_i(d)}.                              \tag{FT.3}
\]
The conjugation in this formula uses the reality of \(q_i\), not an
incorrect replacement of a bilinear test by a Hilbert test.

If \(\mathcal H\sum z_j\phi_j=p\), continuity up to \(\Gamma\) implies
\(Cz=b(d)\). Therefore the candidate-specific vector
\[
\delta_C(z_0,d)=Cz_0-b(d)
 =\left(\int_\Gamma q_i(h_{z_0}-p)\,dS\right)_{i=1}^r       \tag{FT.4}
\]
is a genuine necessary forcing test. It is not DC.9, an outer copy of a
Hankel row, or a functional of a freely chosen density.

The attempted argument was to exploit the outgoing imaginary part of
\(C\) to show either that \(b(d)\notin\operatorname{Ran}C\), or that its
real/imaginary compatibility forces a nonzero value of (FT.4). Sections
FT.2–FT.5 prove the exact limitation of the first assertion and test the
second at the same low-compatible candidate. Neither assertion is
silently assumed.

## FT.2. Radiation identity, with its full outgoing phase

Symmetry of \(\Phi_k(x-y)\) gives \(C^T=C\). The elementary spherical
integral, including its continuous value at \(x=y\), is
\[
\int_{S^2}e^{ik\theta\cdot(x-y)}\,d\theta
 =4\pi\frac{\sin(k|x-y|)}{k|x-y|}.
\]
For nonzero \(x-y\), align the polar axis with \(x-y\) and integrate
\(2\pi\int_{-1}^1e^{ik|x-y|t}\,dt\); the zero case follows by continuity.
Consequently
\[
\Im\Phi_k(x-y)=\frac{k}{16\pi^2}
 \int_{S^2}e^{ik\theta\cdot(x-y)}\,d\theta .
\]
Fubini applies to these bounded imaginary kernels. Since the \(q_j\)
are real, it gives the matrix identity
\[
C=R+ikG,\qquad R=R^T\in\mathbb R^{r\times r},\qquad
G=\mathcal A^*\mathcal A=G^T\in\mathbb R^{r\times r},
\qquad \frac{C-C^*}{2i}=kG.                               \tag{FT.5}
\]
The reality of \(G\) also follows directly from the real sinc kernel.
This is the outgoing, rather than static or real-part-only, pairing.

In a complete real orthonormal spherical-harmonic basis \(T_{na}\), put
\[
J_{na,j}=\int_\Gamma q_j(y)j_n(k|y|)T_{na}(\widehat y)\,dS_y,
\quad d_n=(2n-1)!!,\quad a_n=d_n/k^n,\quad\beta_n=k^{n+1}/d_n.
\]
Every \(J_{na,j}\) is real. The old negative-Hankel rows have the exact split
\[
B_n=A_n+i\beta_nJ_n,\qquad
(A_n)_{a,j}=-\beta_n\int_\Gamma q_jy_n(k|y|)T_{na}\,dS .
                                                        \tag{FT.6}
\]
The plane expansion on the bounded source surface is absolutely
convergent, so
\[
F_z(\theta)=\sum_{n=0}^\infty\sum_a(-i)^n(J_nz)_aT_{na}(\theta),
\qquad G=\sum_{n=0}^\infty J_n^TJ_n.                      \tag{FT.7}
\]
For example the power-series bound on \(j_n\) used in FT.7 below gives
factorial convergence for bounded \(k|y|\). Parseval then proves the
second equality. Thus (FT.5) keeps every \(n,a\), the \(j_n\) part of
every outgoing row, and its phase. No angular cutoff is imposed.

## FT.3. Exact kernel and range: the proposed annihilator does not exist

**Proposition FT-A.** For the complete original shell eigenspace,
\[
\ker C=\ker C^*=\ker\mathcal A,\qquad b(d)\in\operatorname{Ran}C
\quad\hbox{for every }d\in S^2.                           \tag{FT.8}
\]
This statement includes singular \(C\), all multiplicities, and every
direction. It asserts solvability of the compressed equations only.

**Proof.** If \(Cz=0\), (FT.5) gives
\(0=\Im(z^*Cz)=k\|\mathcal A z\|_2^2\), so \(\mathcal A z=0\).
If \(C^*z=0\), the same argument with the negative imaginary part of
\(C^*\) gives \(\mathcal A z=0\).

Conversely, if \(\mathcal A z=0\), the outgoing single layer
\(u=S_\Gamma\sum z_jq_j\) has zero far field. The full-mode exterior
Rellich theorem and connected-exterior unique continuation make \(u=0\)
outside \(D\). Continuity gives its zero value on \(\Gamma\); hence
\(Cz=0\). Also \(Gz=\mathcal A^*\mathcal A z=0\), and
\(C^*z=Cz-2ikGz=0\). This proves the three kernel equalities, without
discarding possible nonradiating combinations.

If \(w\in\ker C^*\), then \(F_w\) vanishes in \(L^2(S^2)\).
It is continuous (indeed analytic), and therefore \(F_w(d)=0\).
By the exact forcing conjugation (FT.3),
\[
w^*b(d)=4\pi\overline{\sum_jw_jF_j(d)}
       =4\pi\overline{F_w(d)}=0.
\]
Finite-dimensional range/kernel orthogonality now gives
\(b(d)\in(\ker C^*)^\perp=\operatorname{Ran}C\). QED.

This proves that any left-null dual vector of \(C\) annihilates the
prescribed plane forcing as well. It is a strict failure theorem for
that proposed elimination. It is not a failure theorem for all Hankel
tests, and it does not say that the fixed \(z_0\) solves \(Cz=b\).
Equivalently the complete real system
\[
\begin{pmatrix}R&-kG\\kG&R\end{pmatrix}
\binom{\Re z}{\Im z}=\binom{\Re b}{\Im b}
                                                        \tag{FT.9}
\]
is always consistent; real/imaginary splitting creates no range
obstruction that was absent in (FT.8).

For clarity about singularity, \(\ker\mathcal A\) has a physical
description: it is isomorphic, by restriction to the shell, to the
Dirichlet eigenspace on \(K\) at \(k^2\) whose members also vanish on
\(\Gamma\). Indeed for \(z\in\ker\mathcal A\), the paired-layer identity
and exterior zero of \(S_\Gamma q_z\) show that
\(v=S_\Sigma q^\Sigma_z\) equals \(h_z\) in \(D\), equals \(\phi_z\) in
the shell, and has zero boundary value on \(\Sigma\). It is a homogeneous
smooth solution throughout \(K\), vanishes on \(\Gamma\), and belongs
to that eigenspace. Conversely a \(K\)-Dirichlet eigenfunction vanishing
on \(\Gamma\) has an inner single layer equal to it in \(D\) and zero
outside \(D\), by the two-term Green formula with its zero boundary
value. Its shell restriction is in \(E\) and has zero far field.
Restriction is injective by unique continuation. This also explains
why one may not assume \(C\) invertible merely from injectivity of
\(\mathcal H\).

## FT.4. Both correlated walls and the exact same-candidate scalar

For each column let \(v_j=S_\Sigma q_j^\Sigma\), the already paid
real-\(K\) continuation of \(h_j\). Green's identity for \(\phi_i,v_j\)
on the shell, with normals \(-\nu_D,\nu_K\), gives
\[
\int_\Gamma q_i v_j=\int_\Sigma q_i^\Sigma v_j.
\]
At the walls the paired-layer identity makes \(v_j=S_\Gamma q_j\)
on \(\Gamma\) and \(v_j=S_\Sigma q_j^\Sigma\) on \(\Sigma\). Thus
\[
C_{ij}=\int_\Sigma q_i^\Sigma S_\Sigma q_j^\Sigma,\qquad
b_i=\int_\Sigma q_i^\Sigma p.                            \tag{FT.10}
\]
The same Green identity with \(p\), regular spherical waves, and the
negative-Hankel tests gives, respectively,
\[
b^\Gamma=b^\Sigma,\qquad J^\Gamma=J^\Sigma,\qquad
B^\Gamma=B^\Sigma.                                       \tag{FT.11}
\]
The negative tests are smooth on the closed shell: their center is in
\(D\), not in the integration region. The paired exterior identity
also gives \(F^\Gamma=F^\Sigma\). All these are equalities of matrices
from the same eigenbasis; none supplies independent outer coefficients.

The imaginary part of the candidate-specific scalar residual is
\[
\Im[z_0^*\delta_C(z_0,d)]
 = k\|F_{z_0}\|_{L^2(S^2)}^2+4\pi\Im F_{z_0}(d)
 =:\mathcal O(z_0,d).                                    \tag{FT.12}
\]
Here \(z_0^*b=4\pi\overline{F_{z_0}(d)}\). The second term can have
either sign. No sign estimate for (FT.12) at the original quartic
candidate has been established.

There is an exact way to see why radiation positivity alone cannot
repair this sign issue. Set \(V=(\ker\mathcal A)^\perp\). The matrix
\(C\) maps \(V\) bijectively onto \(V\), by FT-A; denote the restriction
by \(C_V\). Define the finite-rank operator on \(L^2(S^2)\)
\[
T=\mathcal A|_V\,C_V^{-1}(\mathcal A|_V)^* .
\]
All maps here are actual physical trace maps. Using (FT.5),
\[
C_V^{-1}-C_V^{-*}=-2ik C_V^{-*}G|_V C_V^{-1},\qquad
T-T^*=-2ikT^*T.
\]
Hence \(I-2ikT\) is unitary. To see surjectivity as well as isometry,
it is the identity on the orthogonal complement of
\(\operatorname{Ran}\mathcal A\) and acts as an isometry on that finite
dimensional invariant space. For each \(d\), the actual solution
\(z_C=C_V^{-1}b(d)\in V\) of the compressed system satisfies
\(\mathcal O(z_C,d)=0\). This assertion is also immediate from (FT.12)
and requires no use of a Dirac delta as an \(L^2\) input.

It is not claimed that \(z_C=z_0\). The possible difference is precisely
what the unchanged low Hankel block and subsequent rows must test.
If \(B_Nz_0=c_N\), any left-null row \((\alpha^*,\beta^*)\) of
\(\binom{B_N}{C}\) has
\[
\alpha^*c_N+\beta^*b=-\beta^*\delta_C(z_0,d).               \tag{FT.13}
\]
This follows by multiplying its column annihilation by \(z_0\).
Thus the augmented dual does not remove the need to establish a
nonzero correlated value at this very candidate.

## FT.5. Hostile calibration at the same low-compatible coefficient

This is the coordinator's specified calibration of the proposed test,
not a new physical exclusion for the quartic or a new sphere result.
Let the spherical shell have \(0<a<b\), \(k=\pi/(b-a)\), and
\[
L=\sqrt{2\pi(b-a)},\qquad
\phi(r)=\frac{\sin(k(r-a))}{Lr}.
\]
It is normalized in \(L^2\) of the three-dimensional shell and positive
in its interior. The full eigenspace at \(k^2\) is one-dimensional:
for \(g=r u\), the radial Dirichlet Poincare inequality has lower bound
\(\pi^2/(b-a)^2\); the angular energy
\(\int r^{-2}|\nabla_{S^2}g|^2\) is nonnegative and is zero only in
degree zero. Equality in the radial inequality gives just the stated
sine. Thus no higher degree or accidental multiplicity is omitted.

The normals out of both balls point radially outward, and
\[
q_\Gamma=\frac{k}{La},\qquad q_\Sigma=-\frac{k}{Lb},\qquad
h(r)=\frac{k e^{ika}}L j_0(kr).
\]
The same \(B_0\) and coefficient-one plane forcing give
\[
B_{00}=\frac{\sqrt{4\pi}\,k e^{ika}}L\ne0,\qquad
c_{00}=\sqrt{4\pi},\qquad z_0=\frac{Le^{-ika}}k.
                                                        \tag{FT.14}
\]
Consequently \(h_{z_0}=j_0(kr)\), exactly the angular average of the
original plane, not the plane itself. Direct integration gives
\[
C=\frac{4\pi k e^{ika}\sin(ka)}{L^2},\quad
b(d)=\frac{4\pi\sin(ka)}L,\quad
F_{z_0}(\theta)=\frac{e^{-ika}\sin(ka)}k.                  \tag{FT.15}
\]
These formulas imply \(Cz_0=b(d)\) and \(\mathcal O(z_0,d)=0\) exactly
for every direction. They include the degenerate case \(j_0(ka)=0\):
then \(\sin(ka)=0\), \(C=b=F_{z_0}=0\), but \(B_{00}\ne0\) still.
This is the nonradiating kernel allowed by FT-A.

A nonsingular exact choice is \(k=1,a=\pi/4,b=5\pi/4\).
Then \(L=\sqrt2\pi\), and
\[
B_{00}=(1+i)/\sqrt\pi,\quad z_0=\pi(1-i),\quad
C=(1+i)/\pi\ne0,\quad b=2,\quad F_{z_0}=(1-i)/2.
                                                        \tag{FT.16}
\]
Here \(Cz_0=2\) and
\(k\|F_{z_0}\|^2+4\pi\Im F_{z_0}(d)=2\pi-2\pi=0\).
For every \(n\ge1\), however, the full degree-\(n\) block \(B_n=0\),
whereas
\[
\|c_n\|=\sqrt{4\pi(2n+1)}\,k^n/(2n-1)!!>0.
\]
Thus the compressed equations and their radiation sign identity can
vanish at the same unique low-compatible candidate while an appended
physical Hankel block has a strict defect. This refutes sufficiency of
the compressed test. It supplies no value, zero or nonzero, of the
quartic \(\delta_C(z_0,d)\).

## FT.6. Convergence obstacle and the precisely restricted valid expansion

**Rejected boundary argument.** The addition series for
\(S_\Gamma q_j\) centered at zero is directly valid only for
\(|x|<\min_\Gamma|y|=\rho r_*\). A nonspherical \(\Gamma\) contains points
with larger radius. Real analyticity in \(D\) does not justify integrating
that centered series termwise over all of \(\Gamma\). Such an argument
would leave the boundary formula below unproved. It is not used.

There is a valid restricted derivation from the already paid *outer*
representation. Set
\[
r_*=\sqrt{(\sqrt5-1)/2},\quad
R=R_{\max}=\sqrt{(\sqrt{21}-3)/2},\quad s_0=\rho R,\quad
\tau=s_0/r_* .
\]
For this paragraph through FT.7 impose solely the explicit
representation-domain condition
\[
\rho R<r_*.                                               \tag{FT.17}
\]
It is not a physical exclusion hypothesis. All of \(\Gamma\) now lies
strictly inside the real centered ball of radius \(r_*\), while every
source point of \(\Sigma\) has radius at least \(r_*\).
Apply the uniformly convergent addition theorem to
\(S_\Sigma q^\Sigma_z\), whose equality to \(h_z\) in \(D\) and on
\(\Gamma\) follows from the full paired-layer identity. Its coefficients
are \(B^\Sigma_nz=B^\Gamma_nz\), by (FT.11). This proves, with uniform
convergence on \(\Gamma\),
\[
h_z-p=\sum_{n=0}^\infty a_n j_n(k|x|)
 \sum_a(B_nz-c_n)_a T_{na}(\widehat x)
 \quad (x\in\Gamma).                                    \tag{FT.18}
\]
Integrating this now justified series against the actual \(q_i\) gives
\[
\delta_C(z_0,d)=\sum_{n=0}^\infty
 a_nJ_n^T(B_nz_0-c_n)
=\sum_{n>N}a_nJ_n^T(B_nz_0-c_n)                          \tag{FT.19}
\]
on the low-compatible branch. The transpose in (FT.19) is bilinear,
not an adjoint; \(J_n\) is real. Both the regular and negative-Hankel
parts of the actual sources remain present. This is a different
correlated quantity from DC.9, with fixed, physical matrix weights.

For \(\rho R\ge r_*\), no assertion (FT.18) or (FT.19) on the whole
wall is made. The boundary integral (FT.4), FT-A, and FT.10–FT.16
remain valid for all original \(0<\rho<1\). A strict-inner-sphere
pairing would be a different functional, and has not been substituted
for \(C\). No unpaid complex continuation or continuation norm is
hidden in (FT.17).

## FT.7. An actual finite dual row and its complete tail

Under (FT.17), define for \(M>N\)
\[
D_{N,M}=\sum_{n=N+1}^M a_nJ_n^T B_n,\qquad
f_{N,M}=\sum_{n=N+1}^M a_nJ_n^T c_n .
                                                        \tag{FT.20}
\]
This is an explicitly weighted finite set of the original physical
rows, with no freely loaded moments. Put
\(Q=(\sum_i\|q_i\|_{L^1(\Gamma)}^2)^{1/2}\) and
\(Q_\Sigma(z_0)=\|q^\Sigma_{z_0}\|_{L^1(\Sigma)}\).
These are finite, actual trace norms of the same complete block.

For real \(t\ge0\), the full power series yields
\[
|j_n(t)|\le\frac{t^n}{(2n+1)!!}
 \exp\!\left(\frac{t^2}{2(2n+3)}\right)
\le\frac{t^n}{(2n+1)!!}e^{t^2/6}.
                                                        \tag{FT.21}
\]
Indeed after its leading term the \(p\)-th absolute coefficient
is at most \(t^{2p}/[2^pp!(2n+3)^p]\).
The normalized outgoing finite polynomial is
\[
H_n(t)=e^{it}\sum_{s=0}^n(-i)^s a_{ns}t^s,\quad
a_{ns}=\frac{2^s n!(2n-s)!}{s!(n-s)!(2n)!}\le\frac1{s!}.
\]
The inequality follows by writing its factor apart from \(1/s!\)
as \(\prod_{j=0}^{s-1}2(n-j)/(2n-j)\le1\); for \(n=0\) use the empty
product. Hence \(|H_n(t)|\le e^t\). No outgoing \(j_n\) phase was
deleted to obtain this bound.

The complete harmonic addition inequality
\(\sum_a|T_{na}(\widehat x)T_{na}(\widehat y)|
\le(2n+1)/(4\pi)\) follows by Cauchy--Schwarz and the addition
formula. Combining it with (FT.21), for \(x\in\Gamma,y\in\Sigma\),
the sum of absolute values of the degree-\(n\) terms of the outgoing
kernel is at most
\[
\frac{e^{(ks_0)^2/6+kR}}{4\pi r_*}\tau^n .
\]
Therefore its full omitted tail, uniformly in both surfaces, is at most
\[
K_M=\frac{e^{(ks_0)^2/6+kR}}{4\pi r_*}
       \frac{\tau^{M+1}}{1-\tau}.                        \tag{FT.22}
\]
For the plane, Cauchy--Schwarz on all harmonics bounds the absolute
degree-\(n\) contribution by
\(e^{(ks_0)^2/6}(ks_0)^n/(2n-1)!!\).
If \(ks_0<2M+3\), its full tail is bounded by
\[
P_M=e^{(ks_0)^2/6}
 \frac{(ks_0)^{M+1}}{(2M+1)!!}
 \frac1{1-ks_0/(2M+3)} .                                \tag{FT.23}
\]
The consecutive ratios in this positive tail are
\(ks_0/(2n+1)\), starting at \(n=M+1\).
Integrating the two uniform field tails against \(q_i\) proves
\[
\|\delta_C(z_0,d)-(D_{N,M}z_0-f_{N,M})\|_2
\le Q\{Q_\Sigma(z_0)K_M+P_M\}.                           \tag{FT.24}
\]
This pays all surface integration and norm factors in this restricted
domain. It does not estimate a signed value of the left-hand side
away from zero. In particular a bound from above, even tending to zero,
is not the requested nonzero certificate.

If a strictly positive lower bound for the actual
\(\|\delta_C(z_0,d)\|\) were established and exceeded the right side
of (FT.24), then this *particular* finite dual row would certify an
appended physical residual. Such a lower bound has not been established,
and is not inserted as an assumption of any claimed exclusion.

## FT.8. Exact remaining correlation and outcome of the attempt

The radiation-only left-null elimination fails by the proved
\(b(d)\in\operatorname{Ran}C\), for the original quartic itself.
The same-candidate scalar has the exact, unsigned value (FT.12).
The calibration proves that neither compatibility nor the optical
identity is sufficient for full plane matching, even at a unique
low-compatible candidate. It does not prove the quartic value zero.

In the valid domain (FT.17), the precise unpaid vector is
\[
\boxed{\ \sum_{n>N}\frac{(2n-1)!!}{k^n}
 J_n^T(B_nz_0-c_n)\ } .                                  \tag{FT.25}
\]
It is a correlation between the regular \(j_n\) moments and the
negative-Hankel mismatches of the same two-wall eigenfield.
There is no sign in this bilinear sum. Radiation positivity measures
\(\sum_n\|J_nz_0\|^2\); it neither lower-bounds (FT.25) nor prevents its
cancellation against the plane term. Globally the same unpaid vector
is the boundary integral (FT.4). Showing this compressed vector zero
would still leave all uncompressed residuals to test.

No original surviving complete block has been computed or eliminated.
No new quartic physical parameter region, strict nonzero certificate,
or complex \(J\) is obtained. This is a concrete forcing-sensitive
attempt with an exact annihilator failure and a properly limited finite
row/tail construction. It does not assert that A156 is impossible.

The one first open arrow for the main target is unchanged:
derive from the original complete block and coefficient-one plane
data a finite actual residual \(B_{(N,M]}z_0-c_{(N,M]}\ne0\)
(or establish low-block incompatibility), throughout an explicitly
claimed surviving original range. Nonzero is not a hypothesis.

## FT.9. Dependencies and reproduction

The carrying analytic inputs are the full-mode exterior uniqueness,
layer traces/jumps, shell Cauchy uniqueness, Green formula and complete
spherical addition expansion in the fully read repaired C155 and C152
proofs, plus PHYSICAL_EQUIVALENCE.md. The spherical average, matrix
kernel argument, conjugation, tail estimates, and calibration constants
are derived above. Formula conventions can be checked in the primary
[NIST DLMF spherical Bessel formulas](https://dlmf.nist.gov/10.49),
[power series](https://dlmf.nist.gov/10.53), and
[spherical harmonics](https://dlmf.nist.gov/14.30).
No newly retrieved paper theorem is used as a black box.

Reproduce by checking FT.5 from the sphere integral; FT-A by both
kernel inclusions and the conjugated forcing; FT.10 by shell Green;
FT.14–FT.16 by the constant-density sphere addition formula; and
FT.18 only via the outer representation under FT.17.
The finite exact algebra checks are in scripts/exact_checks.py and
logs/exact_checks.log. They do not independently verify the analytic
proof or prove A156.


# Frozen component 7: results/c156/DEPENDENCIES.md

# C156 frozen dependency boundary

No historical acceptance label is a mathematical premise. New claims
have not undergone independent verification. All paths below are inside
the current generation workspace.

## D1. Original experiment and complete physical foundation

Source body: data/c156.refs/c152_proof.md, complete proof read, including
FIXED_PHYSICAL_FOUNDATION and all embedded carrying material. The
corresponding complete foundation is also inside the fully read repaired
data/c156.refs/c155_proof.md.

Exact statements used: for a bounded smooth obstacle with connected
exterior, at every real k>0, the Dirichlet scattering problem with a
smooth incident Helmholtz solution has a unique radiating solution.
Zero outgoing far field implies zero exterior solution. The outgoing
single layer for (Delta+k^2)Phi=-delta has continuous value and
same-obstacle-normal jump

    partial_nu^+ S q - partial_nu^- S q = -q.

Smooth densities have smooth one-sided traces. A homogeneous Helmholtz
solution with both zero Cauchy traces on a smooth boundary patch is zero
on its connected domain, by weak zero extension, interior elliptic
regularity/analyticity, and unique continuation. An entire outgoing
homogeneous field is zero.

The carrying body reconstructs the combined-field existence argument,
interior impedance injectivity, full-mode outgoing uniqueness and trace
mapping. PHYSICAL_EQUIVALENCE.md checks the original quartic's smoothness,
strict convexity, connectedness, signs, distributional source identities
and converse. The followthrough uses only these real physical facts,
not a newly assumed complex continuation theorem.

## D2. Full eigenspace and full-mode harmonic formulas

Source bodies: the same complete C152/C155 proofs. The bounded smooth
shell Dirichlet Laplacian is real self-adjoint with compact resolvent;
its exact eigenspace at k^2 is finite-dimensional and has a complete
real orthonormal basis. No selected symmetry subspace substitutes for it.

Complete used spherical formulas:

    Phi_k(x-y)=ik sum_(n,m) j_n(k|x|) h_n^(1)(k|y|)
                    Y_nm(xhat) conjugate(Y_nm(yhat)), |x|<|y|;
    j_n (h_n^(1))' - j_n' h_n^(1) = i/t^2;
    sum_m |Y_nm(theta)|^2=(2n+1)/(4pi);
    exp(ik d.x)=4pi sum_(n,m) i^n j_n(k|x|)
                    Y_nm(xhat) conjugate(Y_nm(d)).

They are used only on strictly separated radii where convergence is
paid. The exact j_n power series and normalized Hankel polynomial are
written and bounded in FT.7. The latter bound retains the outgoing
phase. The spherical integral proving Im C is derived directly in
FT.2. No boundary Taylor integration on a nonspherical wall is inferred
from real analyticity.

Primary formula source: NIST Digital Library of Mathematical Functions,
sections 10.47, 10.49, 10.50, 10.53, 10.60 and 14.30;
paper_id=NIST_DLMF; theorem_ids=the displayed standard formulas;
arXiv_id=NONE. The relevant primary pages were consulted. These
formulas are also carried in the supplied complete proofs.

## D3. C152 screens, retained with their original quantifiers

For an original physical collision, the complete complexified shell
eigenspace must contain the doubled full physical orbit representation
2 C[Gd], with G the signed-coordinate-permutation group. Every
stabilizer, irreducible sector and multiplicity remains in this
necessary condition. It is not a new C156 theorem or a list of events.

The carried collision energy inequality is

    k^2 Rmax^2 > pi^2/(1-rho)^2 + 6.

This is a constraint on collision-forced data; it is not asserted for
arbitrary shell eigenfields. The full C152 proof, not only the orbit
statement or an acceptance label, was read for these uses.

## D4. Repaired C155 exact statement and limited scope

Source body: data/c156.refs/c155_proof.md, all 2311 lines, including
the embedded older proofs and the corrected normalization/conjugation.
The display affected by initial output truncation was separately read.
The exact statement and dependencies are copied without paraphrase into
CARRYING_PROOFS.md before the complete source bodies.

The original definitions are:

    r_*^2=(sqrt(5)-1)/2, Rmax^2=(sqrt(21)-3)/2,
    q^2=(sqrt(3)-1)/2, G(s)=2s^3-15s^2+24s+1,
    s_* the unique root >3 with 5<s_*<129/25,
    c_*=[sqrt(s_*)(s_*-3)]^(-1/2), rc=sqrt(2)c_*,
    sigma=1/20,
    D0=[7/3-(8/5)(cosh(1/5)-1)]^(1/2),
    Rb=[2/(1+D0)]^(1/2), b0=Rb exp(-1/20),
    rho_new=(147/125)rc,
    k_new=Rmax^-1 sqrt(pi^2/(1-rho_new)^2+6).

For the original actual density gamma=partial_nu U_D, the complete
regular moment vector satisfies

    ||M_l|| <= C(rho,k,d) sqrt(2l+1) (rho b0)^l

for every l, with all m. The physical exclusion is valid when
rho b0<rc, in particular on the conservative closed interval
0<rho<=rho_new, and the stated all-ratio frequency corollary is
0<k<=k_new. The stronger ratio endpoint remains OPEN.
No constant is optimized in C156.

The explicit complete dual construction and strict full-space physical
pairing in C155 are confined to the stated exclusion ranges; they are
not inherited on the remaining region. The full exact statement
preserves their assumptions and quantitative dependence.

The original wrong verdict, repair, patch, actual subsequent return,
report and acceptance mapping were read as provenance. The repaired
bilinear identity is integral gamma e = <gamma,conjugate(e)> for an
inner product linear in its first argument. The old followthrough and
resonance notes were read with their conjugation error identified;
their diagnostic claims inherit no later acceptance.

C155's historical record labels its repaired scoped proof
RETHLAS_VERIFIED_NONFORMAL. This describes that fixed historical
version only. It does not verify any C156 calculation or statement.

## D5. New self-contained author derivations

PHYSICAL_EQUIVALENCE.md proves the exact interface and injectivity.
BLOCK_AND_FORCING.md fixes every negative-Hankel row, both phases,
the full coefficient candidate and the off-eigenvalue volume term.
DEFECT_CONSTRUCTION.md preserves Rellich and polynomial-wall failures.
FOLLOWTHROUGH_RADIATION_DUAL.md derives the new finite-matrix
kernel/range limitation, correlated-wall identities, same-candidate
radiation quantity, exact sphere calibration and restricted tail.
Their substantive conclusions and limits are enumerated in STATEMENT.md.

The range proof uses finite-dimensional linear algebra after the
physical Rellich argument. It does not use a free density, a hidden
positivity assumption, an event list or a complex-J entry.

## D6. Not carrying and not claimed

C153 qualitative finite collision sets are not enumerated, are not an
event list, and are not used as a carrying theorem in this packet.
Its complete proof was not reread. No effective first event is asserted.

Targeted theorem searches returned no new applicable paper theorem
used in the proof. No external paper from those searches is imported,
and no new theorem is inferred from a title or abstract.
Existing C155 paper dependencies are carried through its complete
provided proof and exact dependency text, not silently strengthened.

No native verifier, Horizon or Lean ran. No floating scattering,
optimization or numerical certificate is used. The exact finite algebra
log verifies only the polynomial and calibration constants it names.

## D7. Byte provenance and complete bodies

The fixed task commit supplied by the coordinator is
ec2f68bec5f6a77d96a4e3149f8b3e8c0b0476bd.
FIXED_SOURCE_MAP.json binds all 53 supplied source objects.
INPUT_HASH_AUDIT.json records their local byte-length and SHA-256
comparisons, all matching. A byte match is not a proof acceptance.
Original source commit/path identities are retained in that map.

CARRYING_PROOFS.md embeds the exact C155 statement, dependencies,
repaired complete proof, and complete C152 proof. Frozen source bytes
are not edited. The assembly script records hashes for each embedded
body and checks that the original problem body is embedded verbatim
in the final target section of blueprint.md.


# Frozen component 8: results/c156/SCOPE.md

# C156 scope

The original objects, coefficient-one plane, complete complex far field,
all eigenspace multiplicities, all angular indices, outgoing phase,
and both correlated wall traces are retained.

The new scoped author claim is a mechanism limitation for the actual
radiation matrix: ker C=ker C*=ker A and b(d) is in Ran C for every
direction. It proves the failure of the specified left-null elimination.
It neither proves A156 impossible nor proves C z0=b at the fixed quartic
candidate. The candidate-specific residual remains undecided.

The wall-series and finite-tail construction in FT.6–FT.7 applies only
under rho Rmax<r_*. It uses the paid outer-layer representation, not
the unjustified inner-source expansion on the whole wall. It supplies
no physical exclusion, even in that restricted domain.

The sphere calculations are hostile calibration. They are not a new
quartic theorem. Rebuilt physical equivalence, rank, paired cancellation,
Rellich identities and doubled-orbit screening are preparation or
diagnostics, not counted as new physical progress.

C155's repaired actual-density estimate and its exact physical ranges
are imported in their original scope. The open endpoint rho b0=rc is
not included. C152's complete doubled physical orbit and all spectral
multiplicities are retained. C153 qualitative finiteness is not used as
a carrying theorem or an effective event list; its complete proof was
not reread for this author turn.

New physical exclusions: NONE.
New original collision/counterexample: NONE.
Strict nonzero certificate for the original remaining region: NONE.
Complex-J entry gate: NOT_PAID; no such J selected.
Independent native verification: NOT_RUN in this author-only turn;
coordinator will arrange distinct native verification after author completion.
Formalization/Lean: NONE.
No prior acceptance is inherited by these author claims.


# Frozen component 9: results/c156/FIRST_UNPROVED.md

# C156 first unproved arrow

There is exactly one main open arrow:

For the original remaining parameters and the complete physical
eigenspace, prove low-block incompatibility, or, on the compatible
branch with the fixed
z0=(B_N* B_N)^(-1) B_N* c_N, prove

    B_(N,M] z0 - c_(N,M] != 0

for an actual finite M>N, throughout an explicitly claimed surviving
physical range. Here * means conjugate transpose.

No claimed range satisfying this arrow has been produced.
Finite column rank and positive Gram matrices do not pay it.

The followthrough's exact candidate-sensitive unpaid quantity is
delta_C(z0,d)=Cz0-b(d)=int_Gamma q (h_z0-p).
Only when rho Rmax<r_* does FT.19 identify it with the fully justified
correlated tail sum of actual J_n and negative-Hankel residuals.
Its value is unknown. A zero value would not settle the main arrow;
the exact same-candidate sphere calibration proves that limitation.
The radiation-only range obstruction is absent because b(d) is in
Ran C for every d, as proved in FT-A.


# Frozen component 10: results/c156/NONZERO_CERTIFICATE_FOLLOWTHROUGH.md

# C156 nonzero certificate after the followthrough

NONE.

The original NONZERO_CERTIFICATE.md is preserved byte-for-byte.
The forcing-sensitive followthrough does not change its conclusion.

At the original complete-block candidate, neither Cz0-b(d) nor an
appended Hankel residual has been shown nonzero. The imaginary-part
identity gives an unsigned sum, not the required signed lower bound.
The exact range theorem proves that a left-null annihilator of C alone
cannot separate the plane forcing.

The newly justified finite-row tail is restricted to rho Rmax<r_*.
It bounds an approximation error from above; it supplies no missing
positive value. No illegitimate boundary Taylor integration is used
outside that range.

No new quartic parameter block or domain is excluded. No nonzero
assertion has been moved into the hypotheses of a physical theorem.


# Frozen component 11: results/c156/CARRYING_PROOFS.md

# C156 complete fixed carrying bodies

These are verbatim supplied source bodies. Historical labels describe their own versions only; no C156 acceptance is inherited. Embedded offsets and hashes are in FROZEN_ASSEMBLY.json.


# Frozen component 1: data/c156.refs/c155_statement.md

# C155 scoped author theorem: actual-density rotation bound and new exclusion

AUTHOR_RESEARCH. Independent acceptance: NONE. Formal proof/Lean: NONE.
This statement is unconditional within its stated hypotheses; W and DC
are conclusions in the declared interval, not additional assumptions.
It does not assert the full C155 homothetic target.

Fix K={x in R3:sum_j(x_j^4+x_j^2)<1}, D_rho=rho K, 0<rho<1,
the original k>0, d in S2, and coefficient-one p(x)=exp(ik d.x).
Let U_B=p+u_B^s be the actual exterior sound-soft total field for B=K,D_rho,
with u_B^s(r theta)=exp(ikr)F_B(theta)/r+O(r^-2), and let
gamma=partial_(nu_D)U_D on Gamma=partial D. Normals point out of obstacles.
Every observation direction, frequency, harmonic phase and multiplicity
is retained.

Define

    r_*^2=(sqrt(5)-1)/2, Rmax^2=(sqrt(21)-3)/2,
    q^2=(sqrt(3)-1)/2,
    G(s)=2s^3-15s^2+24s+1,
    s_* is the unique root >3, with 5<s_*<129/25,
    c_*=[sqrt(s_*)(s_*-3)]^(-1/2), r_c=sqrt(2)c_*, rho_*=c_*/q,
    sigma=1/20,
    D0=[7/3-(8/5)(cosh(1/5)-1)]^(1/2),
    Rb=[2/(1+D0)]^(1/2), b0=Rb exp(-1/20),
    rho_new=(147/125)r_c,
    k_new=Rmax^-1 sqrt(pi^2/(1-rho_new)^2+6).

For every l>=0 and -l<=m<=l, using the full usual orthonormal harmonic
basis and exact spherical Bessel function, put

    J_l(t)=(2l+1)!! t^(-l)j_l(t),
    M_lm=int_Gamma gamma(xi)|xi|^l J_l(k|xi|)
                                      conjugate(Y_lm(xihat))dS_xi.

For Claim 3 the exact bilinear test convention is, with s=|xi|,

    H_n(t)=i t^(n+1) h_n^(1)(t)/(2n-1)!!, (-1)!!=1,
    t^+_lm(xi)=s^l J_l(ks) conjugate(Y_lm(xihat)),
    t^-_nnu(xi)=s^(-n-1) H_n(ks) conjugate(Y_nnu(xihat)),
    c_n=4 pi i^n k^n/(2n-1)!!.

Thus M_lm=int_Gamma gamma t^+_lm and
int_Gamma gamma t^-_nnu=c_n conjugate(Y_nnu(d)).
Every residual pairing in Claim 3 is bilinear int gamma e; with the
linear-first Hilbert convention it is <gamma,conjugate(e)>.

Claim 1 (new all-order actual-response bound).
For every fixed rho,k,d there is a finite C(rho,k,d), independent of l,m,
such that

    ||M_l||_(ell2_m)<=C(rho,k,d) sqrt(2l+1)(rho b0)^l, all l>=0.

The same bound holds for rho=1 as a calibration. The constants satisfy

    r_c<b0<125/147<sqrt(2)q,
    rho_*<rho_new<1.

Claim 2 (new proper physical exclusion and a corollary).
For every original k,d, F_(D_rho)!=F_K whenever 0<rho<=rho_new.
In particular the previously unexcluded closed band [rho_*,rho_new]
is included. The stated endpoint is paid by b0<125/147.
Combining this new statement with the unchanged C154 collision energy
inequality gives F_(D_rho)!=F_K for every 0<rho<1 whenever 0<k<=k_new.
The frequency endpoint is included and k_new>k_dagger.
No maximality of the convenient algebraic rho cutoff is claimed;
the proof also works wherever rho b0<r_c.

Claim 3 (complete original dual certificate in the new ratio interval).
For 0<rho<=rho_new, the explicit full operator T and polynomial tests
in PROOF part C give, under the original collision equations,

    t^+_(lm)=sum_(n<=N_l,nu) a_(lm,nnu)t^-_(nnu)
               +int_Sigma beta_(lm)(x)Phi_k(x-xi)dS_x+e_(lm)(xi),

and, for a chosen rho b0<r1<r_c, the combined actual known contribution
and residual satisfy

    ||A_l||_(ell2_m)+(sum_m||e_(lm)||_(L2Gamma)^2)^(1/2)
                                  <=C'(1+l)^(1/2)r1^l.

Every discarded inner degree is covered by an explicit geometric tail.
No quantitative complexity bound on the selected polynomial degree L_l
is asserted. The estimate is for the sum of both known contributions.

Claim 4 (full-space strict actual pairing in either exclusion range).
Let E=ker(-Delta^D_(K\D)-k^2), T_rho w=partial_(nu_K)w|Sigma,
f=U_D|Sigma, and g_K=partial_(nu_K)U_K. Then f!=0,

    int_Sigma conjugate(f)T_rho w=0 for every w in E,
    Im int_Sigma conjugate(f)g_K=-k||F_D-F_K||_2^2<0,
    dist_(L2Sigma)(g_K,T_rho E)>=k||F_D-F_K||_2^2/||f||_2>0.

All eigenspace multiplicities and low modes are included. The bound is
for each actual fixed experiment, not uniform over k,rho,d.

Scope boundary.
The full target remains open. A conservative remaining set is

    rho_new<rho<1, k>k_new,
    k^2 Rmax^2>pi^2/(1-rho)^2+6,

inside the original curved region R. This is not replaced by a rectangle.
At rho=1 the actual diagonal collision is not excluded. No general
atomic-incidence theorem, frequency-independent exact radius theorem,
global W/DC beyond the declared range, C153 high-frequency theorem,
or broader CB/T_QN conclusion is asserted.


# Frozen component 2: data/c156.refs/c155_dependencies.md

# Exact dependency boundary for packet 001

Status: AUTHOR_RESEARCH; no acceptance tag is a mathematical premise.

1. **Original experiment and actual real layer foundation.**
   Local body data/c155.refs/c154_proof.md, fully read, 52251 raw bytes,
   SHA256 4833e2893fe52475c9baa7a6c723922d2830766c514dc613d7eea558d033c592,
   original commit f1f1a023014b1b9318a0a351afb61b9e78dc48f4.
   Its final FIXED_PHYSICAL_FOUNDATION sections 1-2 state and reconstruct:
   exterior radiating uniqueness/Rellich for the full far field;
   existence for a smooth bounded obstacle at every real k>0 through
   1/2+K-i eta S; real H^s->H^(s+1) weak-layer mapping for every finite s;
   smooth trace jumps with (Delta+k^2)Phi=-delta and obstacle-outward nu;
   smoothness of the actual normal trace for an entire plane; Green flux
   and analytic UCP. The new proof explicitly instantiates these on K,
   rho K and the representation sphere. The whole original body is copied
   unchanged into carrying/c154_proof.md and appended in PROOF.md.

2. **Old exact geometry and energy.**
   The same complete c154_proof.md body, Lemmas 1-2, contains the smooth
   complex quartic, radial bounds, exact escape curve, unique global minimum
   c_*, and c_*>9/20. The new proof reconstructs the needed path/minimum.
   The old stronger angular corollary (the first proof portion of that
   body) proves only for a component forced by physical collision that
   k^2 Rmax^2>pi^2/(1-rho)^2+6, with all multiplicities. This exact theorem
   is reused solely for the k_new corollary. It is not inferred from an
   old acceptance and is not promoted to a bound for arbitrary shell data.
   C153 is NOT a carrying dependency.

3. **Exact spherical functions and complete harmonic analysis.**
   Paper/source id NIST DLMF, sections 10.47, 10.49, 10.50; arXiv id NONE.
   Used statements: spherical addition coefficient ik for the outgoing
   fundamental solution; j_l h_l'-j_l' h_l=i/t^2; the exact entire series
   of normalized J_l and finite polynomial for H_l written in PROOF;
   sum_m |Y_lm(theta)|^2=(2l+1)/(4pi). Every required tail bound is derived
   in the new proof. The complete degree-l representation of SO(3) is
   irreducible, with axial generator eigenvalues -l,...,l; its averaged
   matrix is scalar by commutation with the usual raising/lowering matrices.
   No Rayleigh expansion on the obstacle boundary is assumed.

4. **Bernstein finite interpolation.**
   Paper id Queffelec--Zarouf, On Bernstein's inequality for polynomials,
   arXiv:1903.10801, Theorems 1.1-1.2, pp.3-5.
   Complete used statement: if T(t)=sum_(j=-n)^n a_j exp(ijt), n>=1,
   then sup_R |T'|<=n sup_R |T|. The proof gives fixed nodes
   x_r=(2r-1)pi/(2n) and coefficients
   c_r=(-1)^(r+1)/(4n sin^2(x_r/2)), with T'(t)=sum_r c_r T(t+x_r)
   and sum|c_r|=n. The new proof reproduces this identity, extends it by
   scalar duality to vectors, and iterates it for degree four. All
   hypotheses are verified for A(L_t theta)-3/5 and grad_S A(L_t theta).
   Full PDF and extracted text were downloaded and completely read,
   including the proof; copies are in carrying/1903.10801.*.
   Source: https://arxiv.org/abs/1903.10801 .

5. **Regularized determinant conventions and their reconstruction.**
   Paper id Koutsonikos-Kouloumpis--Lesch, The product formula for
   regularized Fredholm determinants: two new proofs,
   arXiv:2202.12923v2, equations (1.1)-(1.5), Lemma 5.
   Complete used content: for a separable Hilbert space and A in Schatten
   S_m, integer m>=1, (I+A)exp(sum_(j=1)^(m-1)(-A)^j/j)-I is traceclass
   and defines det_m(I+A) by its Fredholm determinant. For ||A||<1,
   log det_m(I+A)=-sum_(j>=m)Tr((-A)^j)/j. It is invariant under unitary
   conjugation and zero exactly when I+A is not invertible. For a
   holomorphic S_m family the determinant is holomorphic; the new proof
   explicitly derives this from the traceclass exponential and exterior
   power series. Its nonzero criterion is reconstructed by finite-rank
   splitting and a small infinite block. The hypotheses are paid by the
   elementary full-kernel S3 approximation in PROOF, not asserted by
   pointwise kernel analyticity. No result about holomorphic obstacle
   densities is imported from this paper.
   Full PDF and extracted text were downloaded and completely read,
   including its proofs; copies are in carrying/2202.12923.*.
   Source: https://arxiv.org/abs/2202.12923 .

6. **New author proof, not old reuse.**
   Explicit global complex chord and tangent-metric domain for every axis;
   operator-norm/S3 holomorphy on fixed L2(S2); determinant invariance
   throughout precisely that domain; actual mass-density continuation
   through the bilinear transpose; full-row average including R^l and
   both Bessel phases; ROT; complete continued-field/two-term sphere
   representation and unchanged-plane contradiction; joint polynomial
   dual construction with infinite tail and DC-ROT; expanded range and
   its all-ratio frequency/pairing corollaries. These require independent
   review as one package and inherit no old correctness status.

7. **Read but not carrying new success.**
   All three C154 AUTHOR_RESEARCH notes were read in full. Their exact
   identities, negative diagnostics and unproved W were retained as such.
   c154_post_contact's local premise L, any global finite-cycle hypothesis,
   and a frequency-independent radius theorem are not assumptions here.
   Khavinson--Lundberg arXiv:1309.2042 was retrieved for diagnostic context;
   only the relevant section was read, and no theorem from it carries
   this proof. Coordinator NST1998 source and parked angular source were
   not accessed outside this workspace and do not carry the proof.

All local source bytes, original commit/path bindings and actual read
records are distinct evidence. FIXED_SOURCE_MAP.json and INPUT_BYTE_AUDIT
check bytes only; neither substitutes for a proof. Copy hashes are recorded
in packet CHECKSUMS.sha256 and SOURCE_BINDINGS.json.


# Frozen component 3: data/c156.refs/c155_proof.md

# C155 complete scoped author proof

AUTHOR_RESEARCH. Independent acceptance NONE; formalization NONE.
The exact scope is STATEMENT.md. W/DC are not assumed.


# BEGIN PART A: new actual-density rotation proof

# Actual-density complex rotations: author derivation

Status: AUTHOR_RESEARCH; no independent verification. This is a new
candidate all-order estimate, not an assumption named W. The full C155
target remains open beyond the explicitly stated interval.

## 1. Objects and proposed bound

Put A(theta)=sum theta_j^4, R(theta)=[2/(1+sqrt(1+4A(theta)))]^(1/2),
r_*=[(sqrt(5)-1)/2]^(1/2), Rmax=[(sqrt(21)-3)/2]^(1/2).
For D=rho K, gamma is the ACTUAL obstacle-outward normal derivative of
the total Dirichlet field with p(x)=exp(ik d.x), k>0, |d|=1.
Set J(theta)dtheta=dS_(rho R(theta)theta), g=J gamma, and

    J_l(t)=(2l+1)!! t^(-l) j_l(t),
    M_lm=rho^l int_S2 g(theta) R(theta)^l
                         J_l(k rho R(theta)) conjugate(Y_lm(theta))dtheta.

All harmonics are orthonormal for the usual area measure on S2. Define

    sigma=1/20,
    D0=[7/3-(8/5)(cosh(1/5)-1)]^(1/2),
    Rb=[2/(1+D0)]^(1/2),       b0=Rb exp(-1/20).

The proposed conclusion is, for every fixed rho>0,k>0,d, and EVERY l>=0,

    ||M_l||_2 <= C(rho,k,d) sqrt(2l+1) (rho b0)^l,       (ROT)
    b0 < 125/147 < sqrt(sqrt(3)-1)=sqrt(2)q.

The constant is finite and independent of l and all multiplicities.
It is specified by the inverse norms of the explicit full operator below,
on a compact certified parameter set; no weighted inverse is assumed.

## 2. Exact chart distinction

For a real unit axis n let L_z=exp(z J_n), where J_n x=n cross x.
Then L_z^T L_z=I and det L_z=1 for complex z. For z=t+iy define

    A_z(theta)=A(L_z theta),   R_z=R(A_z),
    H_z(theta)=rho R_z(theta)L_z theta,
    F_z(theta)=L_z^(-1)H_z(theta)=rho R_z(theta)theta.

H_t is a reparametrization of the SAME physical surface for real t.
F_t is its co-rotated chart. Distances and normal contractions of the
Helmholtz kernel may be computed on F_z by complex orthogonal invariance.
The illumination must be p_z=exp(ik d.H_z), not exp(ik d.F_z).

The oriented surface vector and scalar area of F_z are

    N_z=rho^2 R_z^2 (theta-grad_S log R_z),
    J_z=(N_z.N_z)^(1/2),       n_z=N_z/J_z.

The branch of J_z is positive on the real axis. Section 3 proves that
it exists throughout the strip. The physical normal of H_z is L_z n_z
and its area factor is J_z. For real t, J_t(theta)=J_0(L_t theta).

## 3. Uniform complex chord certificate

The trigonometric polynomial t->A_t(theta)-3/5 has degree at most four
and real sup norm <=2/5. The vector-valued polynomial
t->grad_S A_t(theta) also has degree at most four and real norm <=2:
writing u_j=theta_j^2, its squared norm is
16(sum u_j^3-(sum u_j^2)^2)<=16(A-A^2)<=4.
These facts remain true for every rotation axis.

The degree-four Bernstein inequality, iterated, bounds every r-th
t-derivative by 4^r times the real sup norm. The same assertion for
vectors follows by scalar duality. Taylor expansion in iy therefore gives,
uniformly for |y|<=sigma,

    |A_(t+iy)-A_t| <= (2/5)(exp(4sigma)-1),
    |grad A_(t+iy)-grad A_t| <= 2(exp(4sigma)-1),
    Re A_(t+iy) >= 1/3-(2/5)(cosh(4sigma)-1).

One can verify the precise Bernstein input directly: for a trigonometric
polynomial T of degree n>=1, let x_r=(2r-1)pi/(2n), 1<=r<=2n, and
c_r=(-1)^(r+1)/(4n sin^2(x_r/2)). Finite geometric-series differentiation
gives sum_r c_r exp(ij x_r)=ij for -n<=j<=n. Thus
T'(t)=sum_r c_r T(t+x_r). Since sin(n x_r)=(-1)^(r+1), applying this
identity to sin(nt) at t=0 shows sum_r |c_r|=n. Taking the sup norm proves
the needed inequality and permits iteration. This also proves its
vector-valued version by applying each norm-one linear functional.

Only even Taylor derivatives affect the real part in the last line.
The straight segment from A_t to A_(t+iy) satisfies the same real lower
bound. The principal roots in R(A) are thus defined. If D=sqrt(1+4A),
then Re D>=D0 and |R|<=Rb. Differentiation gives

    R'=-R^3/(2D),
    R''=3R^5/(4D^2)+R^3/D^3.

Let C1=Rb^3/(2D0), C2=3Rb^5/(4D0^2)+Rb^3/D0^3, h=exp(1/5)-1.
Along every unit real tangent of S2, the chain rule now proves

    ||d(F_(t+iy)-F_t)|| <= rho D1,
    D1=h[(12/5)C1+(4/5)C2].

Indeed the zeroth radial difference contributes (2/5)h C1;
the gradient difference contributes 2h C1+(4/5)h C2.

For distinct real theta,phi, integrate this differential along a shortest
great-circle arc. Its length is at most (pi/2)|theta-phi|. On the real
surface, |F_t(theta)-F_t(phi)|>=rho r_*|theta-phi|, by the identity
|Rtheta-R'phi|^2=(R-R')^2+RR'|theta-phi|^2. Hence, with a the real chord,

    F_(t+iy)(theta)-F_(t+iy)(phi)=a+e,
    |e|<=epsilon |a|,   epsilon=pi D1/(2r_*) < 2/5.

Here and in these estimates vector norms are Hermitian Euclidean norms;
dots in the kernel radicand remain complex bilinear. It follows that

    Re[(a+e).(a+e)] >= (1-2epsilon-epsilon^2)|a|^2
                           > |a|^2/25.                 (CHORD)

This is a global two-point bound, not merely regularity of F_z.
Taking tangent limits gives positive definite real part of the complex
first fundamental matrix. Such a complex symmetric matrix is invertible:
if Gv=0, then Re(v*Gv)=v*(Re G)v>0 for v!=0, a contradiction.
Thus N_z.N_z never vanishes. The simply connected strip and its real
positive branch define J_z holomorphically. All derivatives in theta
are bounded uniformly on the compact set of axes, real angles modulo
2pi, and |y|<=sigma. Strict margins permit a slightly larger open strip.
More explicitly D0, Rb, D1 and epsilon are continuous functions of the
strip width; the displayed rational inequalities are strict at sigma.
Choose epsilon_width>0 so those positivity/nonvanishing inequalities hold
at sigma+epsilon_width. The same choice works for every axis and real
center because all preceding bounds were independent of them. Hence the
closed strip used in the inverse supremum lies INSIDE the analytic domain.

Here is an exact certificate for the constants, without decimal scans:

    cosh(1/5)<=50/49; D0^2>=1691/735>(151/100)^2;
    Rb^2<200/251<(25/28)^2; h<31/140; r_*>39/50; pi<22/7.

The exponential bound follows from n!>=2*3^(n-2) for n>=2, and the
cosh bound from (2n)!>=2^n. With r=25/28, C1<r^3/3 and
C2<r^5/3+8r^3/27. Rational arithmetic gives

    D1 < 640634375/3252759552,
    epsilon < 176174453125/444001678848 < 2/5.

The complete exact-arithmetic script is scripts/rotation_rationals.cjs.

## 4. One fixed Hilbert space and an operator-norm proof

Use H=L2(S2,dtheta), not a parameter-dependent surface space. Fix eta=1.
For the principal root r_z(theta,phi) of the chord square define
Phi_z=exp(ik r_z)/(4pi r_z). Let

    (C_z f)(theta)=int_S2 [partial_(N_z(phi),F_z(phi)) Phi_z(theta,phi)
                           -i eta Phi_z(theta,phi) J_z(phi)] f(phi)dphi,
    B_z=1/2 I+C_z.

The directional derivative in this formula is with respect to the source
point, with vector N_z (there is no additional area factor in that term).
This is the pulled-back combined-field Dirichlet operator.

The kernel is holomorphic off the diagonal. More is needed, and follows
as follows. CHORD bounds its square root below by a constant times
|theta-phi|. The analytic normal vector annihilates every source tangent,
so Taylor's formula gives

    N_z(phi).(F_z(theta)-F_z(phi))=O(|theta-phi|^2).

Consequently both layer kernels are bounded by C/|theta-phi| uniformly
on each compact parameter subset. This bound also holds on small complex
parameter circles. Cauchy's formula then bounds the Taylor coefficients
by C R^(-j)/|theta-phi|. Schur's test sums the Taylor series in operator
norm, proving operator-norm holomorphy with the same weak diagonal
singularity. No inference from pointwise analyticity alone is made.

For completeness this kernel estimate also proves the precise trace-ideal
regularity used below without a pseudodifferential extension theorem.
Delete pairs of distance<delta. The remaining kernel is Hilbert--Schmidt
with norm <=C sqrt(1+|log delta|). The deleted kernel has Schur norm
<=C delta. Approximation by these compact operators proves compactness,
and the singular-value bound, with delta=n^(-1/2), is

    s_n(C_z)<=C(1+sqrt(log(n+1)))/sqrt(n).

Thus C_z belongs to every Schatten class S_p, p>2, uniformly on compact
parameter sets. The same estimates apply to the deleted part. Taking
p=5/2 gives

    ||deleted||_3^3 <= ||deleted||^(1/2)||deleted||_(5/2)^(5/2)->0.

The cutoff operators are holomorphic in Hilbert--Schmidt norm; therefore
their locally uniform S3 limit C_z is S3-holomorphic. This pays the full
infinite operator tail. The leading operator is exactly 1/2 I throughout.

## 5. Invertibility through the WHOLE certified strip

For real t let (U_t f)(theta)=f(L_t theta). Orthogonal invariance of
distances, normals and area, with the chart distinction in section 2,
gives B_t=U_t B_0 U_t^(-1). U_t is unitary on the fixed H.

B_0 is invertible for every positive real k, including every interior
Dirichlet eigenfrequency. Here is the actual standard proof with signs.
On a real C-infinity compact surface the single and double boundary layers
map H^s continuously to H^(s+1) for each finite s. This precise real
mapping statement is carried by c154_proof.md, FIXED_PHYSICAL_FOUNDATION
section 2, whose proof uses smooth graph charts, the homogeneous degree
-1 leading kernels and their order -1 Fourier symbols, and Taylor
subtraction for smoother remainders. In the double layer the normal chord
vanishes quadratically. This uses the full smooth geometric kernel
structure, not merely the weak size estimate of section 4. It applies to
the fixed real quartic and the smooth positive pullback J. In particular
B_0 mu=0 with mu in L2 implies mu=-2C_0 mu in H1, then in H2, and by
iteration in every H^s. The classical smooth trace jumps can therefore
be applied to every kernel vector on the chosen L2 space. No complex
H^s->H^(s+1) mapping assertion is needed in this proof.
The double layer has traces (1/2+K) exterior and (-1/2+K) interior;
the normal traces of the single layer are (-1/2+K') exterior and
(1/2+K') interior. If B_0 mu=0, real weak-layer smoothing first makes
mu smooth. The exterior radiating potential (D-i eta S)mu has zero
Dirichlet trace and hence vanishes. Inside, its traces are v=-mu and
partial_nu v=-i eta mu=i eta v. Imaginary Green identity gives
eta int|v|^2=0 on the wall; both Cauchy data vanish, so v=0 and mu=0.
Since B_0 is identity/2 plus compact on H, it is invertible there.

Set A_z=2C_z and

    E_z=(I+A_z) exp(-A_z+A_z^2/2)-I,
    Delta(z)=det_F(I+E_z)=det_3(I+A_z).

The entire scalar series defining E starts at degree three. Schatten
Holder bounds show local uniform convergence in trace norm and trace-norm
holomorphy. The Fredholm determinant is holomorphic there, invariant
under unitary conjugation, and nonzero exactly when I+A_z is invertible:
the exponential is invertible, so I+E_z is invertible exactly then.

These determinant facts can be obtained directly from the trace-class
definition det_F(I+E)=sum_(j>=0) Tr(wedge^j E). The bound
|Tr(wedge^j E)|<=||E||_1^j/j! gives local uniform convergence. Finite-rank
approximation gives invariance and the product identity. For the zero
criterion, split by a finite orthogonal projection so that the infinite
diagonal block of E has norm<1. Its determinant is the nonzero exponential
of the convergent trace logarithm; the block factorization leaves a
finite-dimensional Schur determinant, which vanishes exactly when the
full operator is singular. This also proves the criterion for nonnormal E.

For every real t, Delta(t)=Delta(0)!=0 by unitary conjugacy. The identity
theorem makes Delta constant and nonzero on the connected strip where
section 4 constructed the family. Thus B_z^(-1) exists and is holomorphic
through that strip. No extension beyond its certified kernel domain is
claimed. This is the new input that a mere bounded real inverse or local
analyticity did not supply.

## 6. Continuation of the ACTUAL gamma with the correct surface form

For the physical total field, zero extension and outgoing uniqueness give
S_Gamma gamma=p throughout D and u^s=-S_Gamma gamma outside D.
Taking the INTERIOR normal trace gives

    (1/2+K'-i eta S)gamma=partial_nu p-i eta p.          (GAMMA)

No interior Dirichlet inverse occurs. Multiplying its pullback by J gives
the B_0 transpose equation on H with bilinear transpose (not adjoint).
For the full family define

    b_z(theta)=[ik d.L_z N_z(theta)-i eta J_z(theta)]
                                   exp(ik d.H_z(theta)),
    g_z=(B_z^tr)^(-1)b_z.

The transpose means int(Bf)h=int f(B^tr h); it is a bounded complex-linear
operation on operator space (real conjugation composed with Hilbert
adjoint). It preserves invertibility and holomorphy. Formula GAMMA and
uniqueness show g_t=U_t g_0 for real t. Thus g_z is a continuation of the
actual normal density TIMES its physical surface factor. No hypersingular
trace claim is needed. Both normals and illumination are those of H_z.

Continuity in the compact axis/angle/imaginary-parameter set and
invertibility give a finite constant

    Cg=sup_(n,0<=t<=2pi,|y|<=sigma) ||(B_(t+iy)^tr)^(-1)b_(t+iy)||_2.

This bound is allowed to depend on rho,k,d; no high-frequency uniformity
or artificial low spectral block is required.

## 7. The full degree-l row, including the radial growth

The exact entire Bessel series yields

    J_l(w)=sum_(j>=0) (-1)^j w^(2j)
               /[2^j j! product_(h=1)^j(2l+2h+1)],
    |J_l(w)|<=exp(|w|^2/6),       l>=0.

For each l define f_l=g R^l J_l(k rho R) and its axis-dependent orbit
f_(l,z)=g_z R_z^l J_l(k rho R_z). This is an H-valued holomorphic family,
equals U_t f_l for real t, and satisfies

    ||f_(l,z)||_2<=Cg exp((k rho Rb)^2/6) Rb^l = C0 Rb^l.

Let P_l be the complete degree-l orthogonal projection, with dimension
2l+1. It commutes with real rotations. Analytic continuation of its
finite-dimensional representation gives

    P_l f_(l,i sigma,n)=exp(-sigma H_l(n)) P_l f_l,

up to a harmless convention for the sign of the Hermitian generator
H_l(n), whose eigenvalues are all integers -l,...,l. Average the SQUARED
norm over axes. Conjugating a fixed-axis matrix by all real rotations,
irreducibility of harmonic degree l gives the scalar identity

    average_n exp(-2sigma H_l(n))
        = [sum_(m=-l)^l exp(-2sigma m)/(2l+1)] I
        >= exp(2sigma l)/(2l+1) I.

The scalar conclusion also follows directly from commutation with all
rotations and the usual raising/lowering matrices on the full harmonic
basis. All multiplicities are present. Therefore

    ||P_l f_l||_2<=sqrt(2l+1) exp(-sigma l) C0 Rb^l.

Since M_l is precisely rho^l times this entire coefficient row, this is
ROT. This argument quantifies harmonic amplification and radial growth
together; an unspecified positive strip would not suffice.
The exact J_l retains both exponential phases of j_l, including l=0;
the Helmholtz kernel throughout is the original outgoing kernel.
No phase, Gaunt coupling, or low resonance is deleted.

Finally Rb<25/28 and exp(-1/20)<20/21 give b0<125/147.
The other strict inequality is equivalent to
(37234/21609)^2<3, checked by exact integer arithmetic.

For each actual obstacle E used here, write

    alpha_E(k,d)=limsup_(l->infinity) ||M_l(E;k,d)||_2^(1/l),

where M_l is the complete degree-l moment row of its actual normal density,
with the exact normalization above. A zero row has root zero; l=0 is not
part of this limsup. This notation asserts no frequency independence.

## 8. Prospective physical range and remaining task

Let c_* and r_c=sqrt(2)c_* have the fixed C154 definitions. Put

    rho_new=(147/125)r_c.

Then rho_new>rho_*=c_*/q by section 7. Also rho_new<1:
s_*>5 gives r_c^2<1/sqrt(5)<1/2, while 125/147>4/5.
For EVERY 0<rho<=rho_new, ROT gives an actual effective radius
rho b0<r_c, including the stated endpoint. The complete continued-field,
two-term sphere Green, and quartic same-branch argument is reconstructed
in PHYSICAL_BRIDGE.md as part of this same author proof.

At rho=1 this estimate only gives alpha_K<=b0, which exceeds r_c;
it does NOT give W. It is compatible with alpha_(rho K)>=rho r_c.
The strict input for the proposed collision range is rho b0<r_c,
not abstract operator contraction. It supplies no full-R bound as rho->1.

The generic finite-atomic-incidence countermodel remains intact: ROT is
specific to this quartic chart, and the final growth contradiction uses
one noncancelling coefficient-one plane. No atom-free general principle
is inferred from determinant or analyticity.

## Sources used and proof status

The real physical layer construction/signs are reconstructed from the
fully read c154_proof.md foundation (sections 1-2 at its end); its old
verification tag is not a proof of this new complex family.
Bernstein's degree-n derivative inequality and its finite interpolation
proof are in Queffelec--Zarouf, arXiv:1903.10801, Theorems 1.1-1.2,
pp.3-5. The vector extension and complex estimates above are new derivations.
Regularized determinant conventions are in Koutsonikos-Kouloumpis--Lesch,
arXiv:2202.12923v2, equations (1.1)-(1.5), Lemma 5. The operator-family
and invariance argument is derived above, not imported from a shape theorem.
Both downloaded primary sources are in downloads/c155/ with extracted text.
Author stress checks are recorded in native memory. Independent verification
must take place after this author turn; no formal proof or independent
acceptance exists.

# END PART A: new actual-density rotation proof

# BEGIN PART B: full actual physical bridge

# Complete actual-field bridge for the rotation candidate

AUTHOR_RESEARCH. This reconstructs the full physical implication; it is not
an independent verification and does not assume W for the unresolved range.
Use the actual moment estimate ROT of ROTATION_DRAFT.md only in its stated
range. All physical normals point out of the obstacle; (Delta+k^2)Phi=-delta.

## 1. Original experiment and complete moments

Let U_D=p+u_D^s solve the exterior sound-soft problem, p=exp(ik d.x),
with its original fixed k>0,d in S2 and coefficient one. Its zero extension
obeys (Delta+k^2)U_D^0=gamma delta_Gamma. Consequently
U_D^0-p+S_Gamma gamma is an entire outgoing homogeneous solution and is zero.
For clarity, an entire outgoing homogeneous solution is zero by applying
Green's imaginary identity on a large ball, obtaining zero far-field
norm, and then all-mode Rellich uniqueness. Thus

    S_Gamma gamma=p in D,
    u_D^s=-S_Gamma gamma outside D.                    (P1)

For |x|>rho Rmax the full spherical addition expansion is

    Phi(x-xi)=ik sum_(l>=0,m) j_l(k|xi|)h_l^(1)(k|x|)
                                 Y_lm(xhat) conjugate(Y_lm(xihat)).

The coefficient ik is fixed by the radial Wronskian
j_l h_l'-j_l' h_l=i/t^2 and (Delta+k^2)Phi=-delta.
P1 gives b_lm=-ik^(l+1)M_lm/(2l+1)!!. With
H_l(t)=i t^(l+1)h_l^(1)(t)/(2l-1)!! (and (-1)!!=1), the exact series is

    u_D^s(r theta)=-sum_(l,m) M_lm H_l(kr)Y_lm(theta)
                                      /[(2l+1)r^(l+1)].           (P2)

No low degree or phase has been discarded.

## 2. Complete infinite tail and continuation of the same outgoing germ

The finite Hankel identity is

    H_l(t)=exp(it) sum_(j=0)^l b_lj(-it)^j,
    b_lj=(1/j!) product_(h=0)^(j-1) 2(l-h)/(2l-h),
    0<=b_lj<=1/j!.

At l=0 the empty polynomial is one. On every fixed bounded real t interval,
every fixed derivative order a is bounded uniformly in l: differentiating
the finite polynomial and using b_lj<=1/j! bounds its a-th derivative by
exp(|t|), and the product with exp(it) costs at most 2^a.

Suppose the actual complete row satisfies ||M_l||<=C sqrt(2l+1) r0^l.
For any R>r0, (P2) and every fixed number of spatial derivatives converge
absolutely and locally uniformly for r>=R. The addition identity
sum_m |Y_lm(theta)|^2=(2l+1)/(4pi), and its differentiated versions (or
the finite-dimensional spherical Laplacian estimate), cost only a fixed
power of (1+l). Radial derivatives of r^(-l-1) likewise cost only powers.
More explicitly a derivative of fixed total order a on a compact annulus
has its tail after L bounded by

    C_(a,R,R') sum_(l>L) (1+l)^(2a+2) (r0/R)^l.        (P3)

The harmless exponent 2a+2 is an overestimate. This is a complete infinite
geometric tail, not a finite fit. It defines a smooth Helmholtz solution
v for r>r0. It agrees with u_D^s in the original region r>rho Rmax by P2,
and therefore continues that actual germ. It is outgoing because it equals
the actual outgoing field outside a large sphere.

In the collision range of ROT, r0=rho b0<r_c. Choose a real s with
r0<s<r_c. The continued v has smooth traces psi=v|_(|xi|=s),
chi=partial_r v|_(|xi|=s). Green's identity in a truncated exterior
and the outgoing condition give the complete representation

    v(z)=int_(|xi|=s) [psi(xi) partial_(nu_xi)Phi(z-xi)
                                      -Phi(z-xi)chi(xi)]dS_xi.   (P4)

Both terms are retained. This sphere represents an already continued
field; it is not a substitute obstacle or a new freely chosen density.

## 3. Exact quartic escape and its minimum

Let P(z)=sum(z_j^4+z_j^2)-1 and Q={P=0}. Q is smooth: if all
P_j=2z_j(2z_j^2+1) vanish, each z_j^2 is 0 or -1/2, and P=-1-m/4!=0.
Define, for b>=0,

    a(b)^2=[6b^2-1+sqrt(32b^4-8b^2+3)]/2,
    Z(b)=(a(b)+ib,a(b)-ib,0).

The roots are positive real. The inner discriminant is >=5/2.
One has a>b, P(Z(b))=0, a(0)=q, and
a(b)=(1+sqrt(2))b+O(b^-1). To check a>b when b^2<1/4, use
32b^4-8b^2+3-(1-4b^2)^2=16b^4+2>0; the other case is immediate.

For completeness the global minimum is determined without a plot.
Let u=a+b,v=a-b. Substitution gives

    -u^4/2+3u^2v^2-v^4/2+2uv-1=0.

The positive v tends to infinity, v(0)=q and v'(0)=-1, so its minimum
is attained at an interior stationary point. There u'=2,v'=0, hence
u^3=3uv^2+v. With w=u/v this implies w>sqrt(3),
v^2=1/[w(w^2-3)], and G(w^2)=0 for G(s)=2s^3-15s^2+24s+1.
Since G'(s)=6(s-1)(s-4), G<0 on [3,4], and G increases thereafter
from G(5)=-4 to G(129/25)=3628/15625>0, there is exactly one root
s_*>3. Every stationary point is therefore the same one, and

    min_(b>=0)(a-b)=c_*=[sqrt(s_*)(s_*-3)]^(-1/2).

Put r_c=sqrt(2)c_*. The strict inequality r_c<r_* follows from
s_*>5: r_c^2<1/sqrt(5)<(sqrt(5)-1)/2.
Thus the WHOLE real outer wall is outside the sphere used in P4.

## 4. One holomorphic representation on the whole path

For any signed coordinate permutation H and z=HZ(b)=X+iY,

    |X|-|Y|=sqrt(2)(a-b)>=r_c>s.

For every source |xi|=s this gives

    Re[(z-xi).(z-xi)]=|X-xi|^2-|Y|^2>0.              (P5)

Define T_s={z: Re[(z-xi)^2]>0 for all |xi|=s}. It is open by compactness.
On T_s use the principal square root w_xi(z) of (z-xi)^2. Both kernels
in P4 are holomorphic there, their derivatives are locally uniformly
bounded over the sphere, and this is the same positive-root physical
branch at every real exterior point. Hence P4 defines one holomorphic
function V on T_s, with no sheet switches or discarded periods.

Under a full far-field collision, the outgoing difference u_D^s-u_K^s
has every spherical outgoing coefficient zero; it vanishes outside K
by Rellich/UCP. Thus U_D=U_K there and U_D=0 on the entire outer Sigma.
The holomorphic function p+V agrees with U_D near this real wall: both
are the same outgoing germ in their common connected real exterior.

Near HZ(0), the smooth complex wall Q has two complex local coordinates
whose real values parametrize a real outer wall patch. The restriction of
p+V vanishes on that real two-dimensional patch. Applying the one-variable
identity theorem in each coordinate proves a full complex surface zero
germ. The path HZ([0,infinity)) lies in a single connected component of
Q intersect T_s; the identity theorem on this complex manifold propagates
that SAME zero germ along the entire path. Therefore

    p(HZ(b))+V(HZ(b))=0 for every b>=0.                (P6)

## 5. Both Green terms versus the original coefficient-one plane

Let Vlead=(1+sqrt(2)+i,1+sqrt(2)-i,0) and
slead=sqrt(Vlead.Vlead)=2sqrt(1+sqrt(2))>0. Uniformly on the compact
source sphere,

    w_xi(HZ(b))=b slead-(HVlead).xi/slead+O(b^-1).

This is the principal root because the normalized radicand is
1+O(b^-1), the leading b slead is positive, and P5 already fixed the
branch. Its modulus is comparable to b and its imaginary part is bounded.
Thus Phi=O(1/b) at fixed original k. Also

    partial_(nu_xi)Phi
      =-exp(ikw)/(4pi w)(ik-1/w) ((z-xi).nu_xi)/w=O(1/b).

Both estimates are uniform on the source sphere; psi,chi have finite
integral norms. The complete V in P4 is therefore O(1/b).

Choose two distinct coordinates i,j with at least one d_i,d_j nonzero.
A signed permutation H can make
d.H(e1-e2)=-|d_i|-|d_j|=-beta<0. This only selects an allowed quartic
path, not a new experiment. Then |p(HZ(b))|=exp(k beta b).
This contradicts P6 and V=O(1/b). Together with the proved steps of the
author ROT derivation, it gives actual noncollision for every
0<rho<=rho_new=(147/125)r_c. The whole new proof remains subject to
independent checking; no earlier acceptance covers this assertion.

## 6. Full resonance-space pairing follows from the actual exclusion

Let E=ker(-Delta^D_(K\D)-k^2) be the entire Dirichlet eigenspace,
T w=partial_(nu_K)w|Sigma, f=U_D|Sigma, h=partial_(nu_K)U_D|Sigma,
and g_K=partial_(nu_K)U_K. Green's identity in the shell gives
int_Sigma conjugate(f)Tw=0 for every w in E, and
Im int_Sigma conjugate(f)h=0. Its inner normal is -nu_D.
For the outgoing exterior difference U_D-U_K, exterior Green flux gives

    Im int_Sigma conjugate(f)(h-g_K)=k||F_D-F_K||_2^2.

Consequently f!=0 in the exclusion range and

    Im int_Sigma conjugate(f)g_K=-k||F_D-F_K||_2^2<0,
    dist_(L2(Sigma))(g_K,T E)>=k||F_D-F_K||_2^2/||f||_2>0.

This quantifies over ALL multiplicities, including all low modes and
accidental crossings. There is no moving-spectrum inverse.

## 7. Calibrations and accurate scope

Applying exactly sections 2-5 to the ONE obstacle K and its own zero wall
shows alpha_K(k,d)>=r_c: otherwise its actual outgoing field would have
a representation sphere below r_c and the same plane contradiction.
Exact physical scaling gives

    gamma_(rho K;k,d)(rho y)=rho^-1 gamma_(K;rho k,d)(y),
    M_l(rho K;k,d)=rho^(l+1) M_l(K;rho k,d),
    alpha_(rho K)(k,d)=rho alpha_K(rho k,d)>=rho r_c.

No frequency independence or noncancellation theorem is inferred.
The rotation estimate is compatible with this lower bound because
b0>r_c: indeed Rb>=Rmax, exp(-1/20)>19/20,
Rmax^2>3/4, so b0^2>(3/4)(19/20)^2>1/2>r_c^2.
At rho=1 the true diagonal collision therefore remains unexcluded.

The coordinator's source-specific failed dual ansatz is now rigorously
diagnosed. If beta_out=gamma_K and a volume beta_in supported in
B_a, a=rho r_*/2, gave a homogeneous dual pair, v=Phi*beta_in would
have v=-p on Gamma because S_Sigma gamma_K=p throughout K.
Exterior uniqueness gives v=u_D^s outside D. Its volume-source moments
are the negatives of M_l, by P1 and uniqueness of each outgoing coefficient.
Their complete rows have root <=a, by the addition theorem and
Cauchy--Schwarz on the compact
volume source, whereas the preceding own-wall argument gives
alpha_D>=rho r_c>a. The strict last inequality follows from
r_*/2<r_c (for example c_*>9/20, r_*<1). Thus this particular actual
outer-density ansatz fails. It proves neither ker T*=0, DC false, nor
collision exclusion by itself. Arbitrary other dual densities remain.

The full C155 target remains open on the portion of the ORIGINAL curved
region with rho>rho_new. This proof does not replace it by a rectangle,
does not assert general atomic-incidence rigidity, and does not infer a
density singularity from the quartic characteristic point.

# END PART B: full actual physical bridge

# BEGIN PART C: explicit full joint dual and infinite tail

This records the exact dual construction before ROT was available. Its OPEN-D is paid by Part D only in the newly proved interval.

# Explicit joint-wall dual approximants and their exact limitation

AUTHOR_RESEARCH. This constructs the tests in (D), with an infinite-tail
bound. It does not prove (DC), W, or a physical exclusion. No inverse,
moving spectrum, free low block, or surrogate physical density is used.

## 0. Complete test definitions and actual known moments

All surface test pairings below are complex bilinear, int_Gamma gamma t.
Hilbert inner products, when explicitly bracketed, are linear in their
first variable. Set s=|xi|>=rho r_*>0 and use the exact functions

    J_l(t)=(2l+1)!! t^(-l)j_l(t),
    H_n(t)=i t^(n+1)h_n^(1)(t)/(2n-1)!!, with (-1)!!=1,
    t^+_lm(xi)=s^l J_l(ks) conjugate(Y_lm(xihat)),
    t^-_nnu(xi)=s^(-n-1) H_n(ks) conjugate(Y_nnu(xihat)),
    mu_nnu=conjugate(Y_nnu(d)),
    c_n=4 pi i^n k^n/(2n-1)!!.

The first pairing equals M_lm by definition. To prove the second, expand
the actual identity S_Gamma gamma=p in any strict ball |x|<rho r_*.
The uniformly convergent separated addition theorem gives, for each n,nu,

    i k j_n(kr) int_Gamma gamma(xi) h_n^(1)(ks)
                       conjugate(Y_nnu(xihat))dS_xi
       =4 pi i^n j_n(kr) mu_nnu.

Since j_n(kr) is a nonzero analytic function of r, equality on an open
radial interval implies the coefficient identity without division at any
selected Bessel zero. Therefore the Hankel moment is
4 pi i^(n-1) mu_nnu/k. Multiplying by i k^(n+1)/(2n-1)!! proves

    int_Gamma gamma t^-_nnu=c_n mu_nnu.

This uses the actual original interior single-layer identity, not an
auxiliary incidence or a freely chosen density. Both phases in J_l and
the original outgoing phase in H_n are retained. All n and nu, including
n=0, are included. For the inner expansion in section 3, substituting
H_n shows explicitly that the coefficient (2n-1)!!/k^n times j_n(kr)
multiplies t^- to give exactly i k j_n(kr) h_n^(1)(ks), as required.

## 1. One fixed actual observation operator

Set s_min=rho r_*, S=rho Rmax, a=s_min/2, B=B_a(0), and
delta=(1-rho)r_*>0. Convexity and B_(r_*) subset K give
rho K+B_delta subset K; hence dist(Gamma,Sigma)>=delta.
Define, with the original outgoing kernel,

    T:L2(Gamma)->Y=L2(B,dy) direct-sum L2(Sigma,dS),
    Tf=(S_Gamma f|B, S_Gamma f|Sigma).

The full kernel is retained. Under collision the same actual gamma obeys
T gamma=y=(p|B,p|Sigma). The ball is only an observation region for the
already known interior identity. No ball Dirichlet inverse or artificial
eigenvalue exclusion is involved.

T is Hilbert--Schmidt, with

    ||T||^2 <= C0 := |Gamma|/(16 pi^2) *
                  (|B|/(s_min-a)^2 + |Sigma|/delta^2).

T is injective. If Tf=0, the single layer is zero in B, then throughout D
by analytic unique continuation. Its zero interior trace is also its
exterior Dirichlet trace. Exterior radiating uniqueness makes it zero
outside D; the normal jump gives f=0. This works for L2 densities in weak
trace spaces, including at every interior Dirichlet eigenfrequency.

Choose the explicit positive number C=1+C0 and Q=I-T* T/C on L2(Gamma).
Inner products are linear in their first variable. Q is positive with
||Q||=1. The equality follows because T* T is compact on the infinite
dimensional space. In particular strict wall separation does NOT produce
an ordinary uniform contraction factor for Q. Nevertheless Q^L tends
strongly to zero: each positive eigenvalue lambda of T* T gives the
factor (1-lambda/C)^L, and injectivity removes a zero eigenspace.
Dominated convergence in the complete spectral expansion proves the claim.
This is not a truncation of the actual low or high spectrum.

## 2. Explicit polynomial tests

For tau_lm=conjugate(t^+_lm) and an integer L>=1 define

    h_(L,lm) = C^-1 sum_(j=0)^(L-1) T Q^j tau_lm.

All operations are finite powers of one specified integral operator;
T* uses the conjugated kernel. Telescoping gives the exact Hilbert identity

    tau_lm = T* h_(L,lm) + Q^L tau_lm.

On conjugating it, the dual kernels have the required nonconjugated Phi.
Write beta_in=conjugate(h_in), beta_out=conjugate(h_out). The identity is

    t^+_lm(xi) = integral_B beta_in(y) Phi(y-xi)dy
               + integral_Sigma beta_out(x) Phi(x-xi)dS_x
               + conjugate(Q^L tau_lm)(xi).

All these coefficients depend only on the original geometry and k and
the prescribed target test, not on a freely chosen replacement gamma.

For any finite row of m, ||(Q^L tau_lm)_m||_(L2 row) tends to zero.
Also

    ||h_(L,lm)||_Y <= sqrt(L/C) ||tau_lm||_2.

Indeed the scalar filter is (1-(1-lambda/C)^L)/sqrt(lambda), bounded by
sqrt(L/C) using 1-(1-t)^L<=min(Lt,1) for 0<=t<=1.
This bound allows growth with L; it is not an exponential angular estimate.

## 3. Finite inner Hankel coefficients and the full discarded tail

For every n,nu define the explicit coefficient

    a_(lm,nnu) = (2n-1)!!/k^n *
        integral_B beta_in(y) j_n(k|y|) Y_nnu(yhat)dy.

The value at y=0 is interpreted by continuity, a measure-zero issue.
The spherical addition theorem, with |y|<=a<s_min<=|xi|, gives
the inner volume potential as sum a_(lm,nnu)t^-_nnu(xi).
For a finite cutoff N take I_l={(n,nu):0<=n<=N, |nu|<=n}; the entire
tail remains in e_lm, together with conjugate(Q^L tau_lm).

Here is a uniform bound that pays that infinite tail. The Bessel series
and the exact finite Hankel polynomial give, for positive r<=a, s<=S,

    |j_n(kr)| <= (kr)^n/(2n+1)!! * exp((ka)^2/6),
    |H_n(ks)| <= exp(kS).

For the second inequality, the coefficient of (-it)^j in exp(-it)H_n(t)
is b_nj=(1/j!)*product_(h=0)^(j-1) 2(n-h)/(2n-h), between zero and 1/j!.
This includes n=0. The harmonic addition bound is
|sum_nu Y_nnu(omega) conjugate(Y_nnu(theta))|<=(2n+1)/(4pi).
Therefore, putting E=exp((ka)^2/6+kS), the kernel tail after degree N is

    sup_(y in B, xi in Gamma) |tail_N Phi(y-xi)|
        <= E/(4pi s_min) * (a/s_min)^(N+1)/(1-a/s_min)
        = E/(4pi s_min) * 2^(-N).

Its contribution to the complete row of residuals is at most

    |Gamma|^(1/2)|B|^(1/2) E/(4pi s_min) * 2^(-N)
       * ||(h_(L,lm),in)_m||_(Y row).

This is a bound on every omitted degree and every multiplicity, not a
finite fit. The two-phase Hankel/Bessel definitions are unchanged.

For any chosen r0>0 and fixed l one can first choose L large enough that
the Q^L residual row is <=r0^l/2, then choose N by the displayed explicit
geometric bound to make its tail <=r0^l/2. Thus the residual part of (D)
can be made this small. No useful all-order cost or bound on A follows.
There is no claim that the resulting L_l is polynomial or exponential in l.

## 4. Actual correlation and first unpaid estimate

Pairing the finite identity with the actual gamma gives exactly

    M_lm = A_lm + integral_Gamma gamma e_lm,
    A_lm = sum_(n<=N,nu) a_(lm,nnu)c_n conjugate(Y_nnu(d))
           + integral_Sigma beta_out p.

Without truncating the inner potential, its combined known value is

    A_full,lm = <y,h_(L,lm)>_Y.

The equality follows from the full plane expansion on B: multiplication
of the displayed a coefficient by c_n cancels both double factorials
and powers of k, giving the coefficient 4pi i^n j_n. It retains the same
original direction and coefficient in both terms. The finite A differs
by the explicit inner plane-series tail; no sign is dropped.

The first unpaid bound for this construction is, for a joint selection
L_l,N_l that pays the residual bound,

    ||(A_lm)_m|| <= C1 (1+l)^q r0^l,  with r0<r_c.       (OPEN-D)

The elementary estimate gives only
||A_full,l||<=||y|| sqrt(L_l/C)||tau_l||_(L2 row), whose unfiltered root
is S=rho Rmax. Under the collision assumption one can instead use
<T gamma,h>=<gamma,(I-Q^L)tau>, but that yields the same ordinary radius.
It does not exploit or prove the required cancellation. Thus this is a
concrete dual construction with a certified representation tail, not DC.

At rho=1 the separation estimate and outer Hilbert--Schmidt construction
degenerate. For every strict rho<1 they are finite, but ||Q|| remains one.
This pinpoints why strict geometric separation alone does not pay OPEN-D.

## Dependencies and scope

The physical layer conventions/UCP/exterior uniqueness are reconstructed
in the fully read C154 carrying foundation. Spherical addition and finite
Hankel polynomials use DLMF 10.47, 10.49 and 10.50, with the explicit
normalizations and bounds above. The compact positive spectral theorem
is applied to the specified full T* T; all eigenvectors are retained.
No numerical scattering, scan, optimization, or model verification occurs.
The generic atomic-incidence countermodel in c154_diagnostics is not
excluded: density-range approximation alone says nothing about its A row.

# END PART C: explicit full joint dual and infinite tail

# BEGIN PART D: paid joint correlation and precise boundary

# Interaction with the actual two-wall relation after ROT

AUTHOR_RESEARCH. The new analytic input is ROTATION_DRAFT.md. This note
checks what it adds to the original joint dual problem, and what it does not.

## 1. A genuine dual certificate in the newly covered interval

Use exactly T,Q,h_(L,lm), finite inner coefficients a_(lm,nnu), beta_out,
and the complete tail estimate in DUAL_CONSTRUCTION.md. These are explicit
polynomials in the original full joint observation operator

    T gamma=(p|B,p|Sigma), B=B_(rho r_*/2),
    Q=I-T*T/C, C=1+C0.

They retain the same actual gamma, the whole outer trace, both phases,
all multiplicities, and every degree up to each cutoff. No inverse is
introduced and ||Q||=1 is still acknowledged.

Fix 0<rho<=rho_new and choose any r1 with rho b0<r1<r_c. For each l let
L_l be the least positive integer for which the complete row obeys

    (sum_m ||Q^(L_l) tau_lm||_2^2)^(1/2)<=r1^l/2.

It exists by the proved strong convergence, for this finite row of target
tests. This is an exact definition by a specified integral operator norm,
not a numerical fit or a claim of a cheap search. After L_l is fixed,
let N_l be the least nonnegative integer for which the explicit full
inner-kernel tail bound in DUAL_CONSTRUCTION.md is <=r1^l/2. It exists
by that geometric bound. Thus the representation has

    ||e_l||_(L2 row)<=r1^l.

Under collision, pairing this SAME representation with the SAME gamma
gives, componentwise,

    M_lm=A_lm+int_Gamma gamma e_lm
          =A_lm+<gamma,conjugate(e_lm)>.

Thus the row residual is the vector of these bilinear integrals, not
<gamma,e_lm>. Its norm is bounded by ||gamma||_2 ||e_l||_(L2 row) by
Cauchy--Schwarz. The new independently obtained ROT then gives

    ||A_l||+||e_l||_(L2 row)
      <= C_ROT sqrt(2l+1)(rho b0)^l+(||gamma||_2+1)r1^l
      <= C'(1+l)^(1/2)r1^l,                  r1<r_c.    (DC-ROT)

This pays the combined known contribution, without requiring the inner
and outer terms separately small. Constants are finite at every fixed
original k,rho,d; the coefficients use the actual fixed geometry and k.
No unproved rate for L_l is asserted. DC-ROT is mathematically supported
by the new actual-response bound; it is not a new exclusion beyond ROT.
Its logical order is ROT -> dual pairing -> DC-ROT -> physical bridge,
so it does not assume the physical noncollision it is intended to prove.

## 2. Why the new strip does not yet solve the remaining joint problem

Simultaneous real rotations of the inner and outer walls make the full
cross-wall kernel composition-conjugate too. Let

    H_(rho,z)(theta)=rho R(L_z theta)L_z theta,
    H_(1,z)(phi)=R(L_z phi)L_z phi.

Under collision the exact analytic identity on any common kernel domain is

    int_S2 Phi(H_(1,z)(phi)-H_(rho,z)(theta)) g_z(theta)dtheta
                                      =exp(ik d.H_(1,z)(phi)).   (J1)

It holds for real z by the original outer trace and extends only while
the full cross-wall operator is defined. A simple safe cross-wall domain
shrinks with 1-rho: the real separation is >=(1-rho)r_*, whereas the
complex source/target displacement is O(|Im z|) uniformly. Thus the
previous self-chord certificate cannot silently be reused for these cross
chords. Equation J1 is a real additional constraint, but estimating it in
ordinary or the currently established analytic norms does not invert its
smoothing singular values and yields no smaller moment radius.

The exact scaling/collision identity, with every row retained, is

    M_l(K;k,d)=rho^(l+1) M_l(K;rho k,d).                (J2)

The new bound supplies alpha_K(omega,d)<=b0 at BOTH original frequencies,
and the own-wall argument gives alpha_K(omega,d)>=r_c. A collision gives
alpha_K(k,d)=rho alpha_K(rho k,d); combining these facts yields precisely
rho b0>=r_c as a necessary condition. It gives no further factor of rho.
J2 at k is NOT J2 at rho k, so iterating it is unsupported.

Nor can the rotation strip be stacked around imaginary centers. At a
complex center its kernel chords and tangent metric must be checked anew.
Real composition-conjugacy fixes the determinant only on the connected
domain where a valid operator family has first been established. No
uniform strip certificate at complex centers was proved here.

The characteristic identity at the minimizer of a-b is also insufficient.
If a holomorphic total field locally divides as U=P h, then on P=0 the
Helmholtz equation gives

    2 grad P.grad h+(Delta P)h=0.

At grad P.grad P=0 this is a tangential compatibility constraint, but it
does not fix h, establish its continuation to that point, or force a
nonzero singular amplitude for the actual plane. No upper radius theorem
or frequency-independent exact radius follows from this local equation.

## 3. One precise first open inequality

For the still unresolved portion of the retained original curved region,
the first unpaid claim for full C155 is still the ACTUAL correlated estimate

    ||M_l(rho K;k,d)||_2 <= C(1+l)^N r0^l,
    some r0<r_c, all l>=0,                            (OPEN-C155)

under the full two-wall relation. Equivalently one may pay the combined
A and residual pairing for the displayed joint dual operator. The new
unconditional bound has radius rho b0; when this is >=r_c it does not
pay OPEN-C155. The failure to improve J1/J2 is missing evidence, not a
counterexample to W, DC, or the homothetic target.

The closed algebraic cutoff rho_new is conservative, not asserted maximal:
the displayed b0 itself pays every ratio with rho b0<r_c. No claim that
all ratios immediately above rho_new lack an estimate is intended.

A mathematically concrete alternative remains: prove an actual source
continuation domain beyond the certified rotation tube, checking every
complex chord and its surface form, or establish a singularity/amplitude
theorem making alpha_K(k,d) frequency independent and positive. Either
would need genuinely new global input; neither is supplied by the
characteristic identity, bounded inverse, or the current determinant.

## 4. Further exact corollary using the old curved energy bound

The fully read C154 proof shows that a collision forces

    k^2 Rmax^2 > pi^2/(1-rho)^2+6.

This is a claim about a symmetry component forced by collision, not about
every shell function. Combining it with the new closed ratio interval
gives the all-ratio cutoff

    k_new=Rmax^-1 sqrt(pi^2/(1-rho_new)^2+6).

For 0<k<=k_new no 0<rho<1 can collide: rho<=rho_new is covered by ROT;
rho>rho_new makes the strict curved lower bound exceed k_new^2. The
frequency endpoint is included. This is a corollary of new ROT plus old
energy, not a new angular-energy result or numerical optimization.
The remaining set is kept curved:

    rho_new<rho<1, k>k_new,
    k^2 Rmax^2>pi^2/(1-rho)^2+6.

The earlier original R is preserved as the comparison domain; no claim
is made on a larger rectangular surrogate.

# END PART D: paid joint correlation and precise boundary

# BEGIN COMPLETE UNCHANGED C154 CARRYING BODY

This embedded old body supplies only the exact dependencies declared above.
Its old statements/verdicts do not certify the new proof.

# C154 candidate_002: complete author packet for independent native review

AUTHOR_RESEARCH. No independent review has run in this author activation. The coordinator owns the subsequent native review. Review the final scoped statement and every carrying proof body as a whole; old status labels are not mathematical premises. Conditional research notes outside this folder are not hypotheses of the physical theorem.


# BEGIN FINAL STATEMENT.md

# C154 regional source exclusion with a short angular corollary

AUTHOR_RESEARCH. Complete scoped candidate for whole-package independent
native review by the coordinator. No review has been invoked by this author.
RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.

Fix the original \(k>0\), \(d\in S^2\), and coefficient-one plane
\(p(x)=e^{ikd\cdot x}\). Let
\[
 K=\{\sum_{j=1}^3(x_j^4+x_j^2)<1\},\quad D_\rho=\rho K,\quad
 \Omega_\rho=K\setminus\overline{D_\rho},\quad0<\rho<1.
\]
Let \(U_B=p+u_B^s\) be the actual sound-soft total field for \(B=K,D_\rho\),
with outgoing normalization
\(u_B^s(r\theta)=r^{-1}e^{ikr}F_B(\theta)+O(r^{-2})\).
The complete complex far fields and all observation angles are retained.

Define
\[
 q=\sqrt{(\sqrt3-1)/2},\quad
 G(s)=2s^3-15s^2+24s+1,\quad
 s_*\in(5,129/25),\ G(s_*)=0,
\]
\[
 c_*=[\sqrt{s_*}(s_*-3)]^{-1/2},\quad
 \rho_*=c_*/q,\quad R_{\max}=\sqrt{(\sqrt{21}-3)/2},
\]
\[
 k_\dagger={1\over R_{\max}}
       \sqrt{{\pi^2\over(1-\rho_*)^2}+6}.
\]
The root is unique; \(c_*>9/20\) and \(0<\rho_*<1\).

1. For every original \(k,d\), all \(0<\rho<\rho_*\) satisfy
   \(F_{D_\rho}\ne F_K\). The explicit subrange
   \(0<\rho\le9/(20q)\) is included.
2. A hypothetical collision for the original plane forces a nonzero
   symmetry component \(w\) in the complete shell eigenspace with no
   spherical harmonics of degree 0 or 1 on almost every sphere. Consequently
   \[
     k^2>{1\over R_{\max}^2}
                   \left({\pi^2\over(1-\rho)^2}+6\right).
   \]
   Combined with claim 1, this excludes every \(0<\rho<1\) whenever
   \(0<k\le k_\dagger\), including the frequency endpoint.
3. In either exclusion range put
   \(E_{\rho,k}=\ker(-\Delta^D_{\Omega_\rho}-k^2)\),
   \(T_\rho w=\partial_{\nu_K}w|_{\partial K}\),
   \(f_\rho=U_{D_\rho}|_{\partial K}\), and \(g_K=\partial_{\nu_K}U_K\).
   Normals point out of the obstacles. Then \(f_\rho\ne0\), and
   \[
   \int_{\partial K}\overline{f_\rho}\,T_\rho w\,dS=0
                         \quad(w\in E_{\rho,k}),
   \]
   \[
   \Im\int_{\partial K}\overline{f_\rho}g_K\,dS
          =-k\|F_{D_\rho}-F_K\|_{L^2(S^2)}^2<0,
   \]
   \[
   \operatorname{dist}_{L^2(\partial K)}(g_K,T_\rho E_{\rho,k})
    \ge {k\|F_{D_\rho}-F_K\|_2^2\over\|f_\rho\|_2}>0 .
   \]
   This quantifies over the entire eigenspace, with all multiplicities.

All of candidate_001's claims remain included through the unchanged
regional proof and the stronger all-ratio frequency corollary above.
The angular lower bound is asserted for a component forced by a collision,
not for every shell test function.
A154 for arbitrary measures and the remaining original-plane regime
\(\rho\ge\rho_*,\,k>k_\dagger\) are not proved.

# END FINAL STATEMENT.md

# BEGIN FINAL PROOF.md

# Complete proof boundary and angular corollary

AUTHOR_RESEARCH. The full unchanged candidate_001, including its carrying
physical foundation, is supplied in `carried_candidate_001/`.
Its proof is consumed in full, not its author status or any historical verdict.
The regional source estimate, threshold algebra, principal branches,
physical zero propagation, and complete-space pairing are proved there.
This file supplies the only refinement.

## Lemma: a collision forces a nonzero component with angular degree at least two

Assume a collision for the original plane \(p\). The actual field \(U_D\)
vanishes on both walls. Signed coordinate permutations preserve both walls,
the Helmholtz equation, and the outgoing condition. Thus every finite
linear combination of spatial transforms of \(U_D\) is still zero on
both walls and is the actual field for the corresponding transformed
incident combination. These are consequences of the assumed original
collision; no new illumination measurement is hypothesized.

If at least two coordinates \(d_i,d_j\) are nonzero, apply the odd parity
projectors in \(x_i,x_j\) and the even projector in the remaining coordinate.
The projected incident field is
\[
 -\sin(kd_i x_i)\sin(kd_j x_j)\cos(kd_h x_h),
\]
which is not identically zero. The projected total field is odd in both
\(x_i,x_j\). No spherical harmonic of degree 0 or 1 has these parities.
Orthogonality under the two sign changes therefore removes those degrees
on every sphere where the field is defined.

If only one coordinate of \(d\) is nonzero, say \(d_i=\pm1\), first take
the even projection in all coordinates and then subtract its transform
under the swap of coordinates \(i,j\), with \(j\ne i\). The resulting
incident field is
\[
 \cos(kx_i)-\cos(kx_j)\ne0.
\]
The total field is even in all coordinates, so has no degree-one part.
Its spherical average is zero, since a coordinate swap preserves spherical
measure and the field is a difference under that swap. Thus it also has
no degree-zero part.

Call the projected shell field \(w\). It is nonzero. Otherwise unique
continuation would make its total field zero in the connected exterior
of \(D\), so its nonzero entire incident combination would be outgoing.
The entire outgoing uniqueness theorem from the carried foundation
forbids that. Therefore \(w\in H^1_0(\Omega_\rho)\) is a nonzero
Helmholtz eigenfunction at the original \(k^2\).

Extend \(w\) by zero outside the shell. Zero trace makes this an
\(H^1(\mathbb R^3)\) function. The extension preserves every parity and
permutation used above, because the shell is invariant. For almost every
radius its angular slice belongs to \(H^1(S^2)\) and has no degree 0 or 1.
This justifies using the full-sphere angular inequality even where a
sphere only partly intersects the shell.

## Lemma: adding the retained angular energy

The spherical harmonic eigenvalues of \(-\Delta_{S^2}\) are
\(\ell(\ell+1)\). The preceding degree exclusion gives
\[
 \int_{S^2}|\nabla_S w(r,\theta)|^2\,d\theta
        \ge6\int_{S^2}|w(r,\theta)|^2\,d\theta
\]
for almost every \(r\), using the zero extension.
Consequently
\[
 E_{\rm ang}:=\int_0^\infty\!\int_{S^2}|\nabla_S w|^2\,d\theta\,dr
       \ge {6\over R_{\max}^2}\|w\|_{L^2(\Omega_\rho)}^2 .          \tag{A1}
\]
The last step uses \(r\le R_{\max}\) on the support.

The calculation in Lemma 6 of the carried regional proof applies to the
RADIAL energy alone:
\[
 E_{\rm rad}:=\int\!\int r^2|\partial_r w|^2\,dr\,d\theta
  \ge\int_{\Omega_\rho}
       {\pi^2|w(x)|^2\over(1-\rho)^2R(\widehat x)^2}\,dx
  >{\pi^2\over(1-\rho)^2R_{\max}^2}\|w\|_2^2.                    \tag{A2}
\]
Strictness uses \(R<R_{\max}\) away from the eight body-diagonal
directions, which have volume measure zero. A nonzero \(L^2\) function
cannot be supported there. Density from compactly supported smooth
functions justifies A2 for \(H^1_0\), as in the carried proof.

The exact energy decomposition is
\(\int|\nabla w|^2=E_{\rm rad}+E_{\rm ang}\).
Since \(w\) is a nonzero shell eigenfunction, A1--A2 prove
\[
 k^2>{\pi^2/(1-\rho)^2+6\over R_{\max}^2}.                         \tag{A3}
\]
No angular energy was counted twice.

## Theorem

### statement

The complete scoped theorem is the three claims in `STATEMENT.md`.
It retains the original plane, physical object, and every eigenspace
multiplicity. It is not a claim to solve the unresolved full C154 target.

### proof

The complete carried regional proof proves claim 1 at every positive \(k\).
Thus a remaining collision must have \(\rho\ge\rho_*\).
In that interval the right side of A3 is at least \(k_\dagger^2\),
contradicting \(k\le k_\dagger\). The strict A3 proves the closed frequency
endpoint. This proves claim 2.

Lemma 7 of the carried proof is an identity for the actual full responses
and the entire eigenspace. Its strictness requires only noncollision,
which claims 1--2 now provide in the stated ranges. It therefore proves
claim 3 with exactly the same signs and complete-space distance bound.

No unproved local-density or source-cycle theorem enters this proof.
The remaining-regime research notes are explicitly outside its premises.

# END FINAL PROOF.md

# BEGIN FINAL DEPENDENCIES.md

# Dependency boundary

AUTHOR_RESEARCH, pending independent native review of the WHOLE candidate.

1. `carried_candidate_001/` contains the exact unchanged statement, proof,
   dependencies, scope, unproved boundary, carrying foundation, and freeze
   receipt of candidate_001. Its complete proof is consumed for the actual
   regional source estimate and the Green pairing. Every carrying old
   physical result and its assumptions are included there. Old correctness
   labels and the author's conclusions are not proof premises.
2. The only further mathematical input is the complete spherical harmonic
   decomposition on the unit sphere, with eigenvalues \(\ell(\ell+1)\).
   Its precise consequence used here is: an \(H^1(S^2)\) function
   orthogonal to degrees 0 and 1 has Dirichlet energy at least six times
   its squared \(L^2\) norm. This follows by expanding its energy and norm
   in the full orthonormal spherical harmonic basis.
3. Zero extension of \(H^1_0(\Omega)\) belongs to \(H^1(\mathbb R^3)\);
   this follows by extending compactly supported approximants by zero.
   Fubini and the polar-coordinate energy formula apply here because
   the shell is bounded away from the origin.
4. The group projections and their nonzero incident fields are proved
   in `PROOF.md`. They use only symmetry covariance and linearity of the
   same actual exterior problem. There is no uncontrolled inverse,
   missing eigenspace, spectral truncation, or high-frequency asymptotic.

The conditional source-cycle construction, analytic-density premise L,
and multipole estimate W in the research notes are NOT dependencies.
No external paper retrieval declined by the activation client is consumed.

Reproduce the new corollary by checking the two explicit projections and
adding the angular energy to the radial-only inequality already proved.
The source identities and threshold polynomial checks can be reproduced
with `node results/c154/scripts/exact_checks.cjs`; those checks are
author-side exact algebra, not independent proof verification.

# END FINAL DEPENDENCIES.md

# BEGIN FINAL SCOPE.md

# Scope and physical contribution

AUTHOR_RESEARCH. This separate candidate preserves candidate_001 and adds
only the short universally forced angular-energy corollary.

The substantive actual-source result remains the all-frequency exclusion
\(0<\rho<\rho_*\), where \(\rho_*\) is the exact algebraic threshold in
STATEMENT.md (approximately 0.747887, descriptive only).
It exceeds the old explicit small-ratio threshold
\(\rho_0=\sqrt2/(5r_*)\), approximately 0.359782.
The full exact old-coverage comparison is carried in candidate_001/SCOPE.md.
No novelty claim over every old spectral filter or the non-effective
fixed-direction high-frequency threshold is made.

The all-ratio frequency cutoff is increased from
\(\pi/[R_{\max}(1-\rho_*)]\) to
\(R_{\max}^{-1}\sqrt{\pi^2/(1-\rho_*)^2+6}\).
Both endpoints are included. This uses a nonzero symmetry component
necessarily generated by an assumed original collision. It does not
change the measured incident wave or infer a finite-mode physical field.
No effort is spent here optimizing higher symmetry-sector constants.

Complete eigenspace pairing and strict per-pair distance hold in exactly
the exclusion ranges. No uniform positive gap as \(\rho\to1\) is claimed.

The main remaining work was actually attempted in two different ways:
finite actual-density continuation after contact, and exact outgoing
multipole moment/high-low response equations. Their derivations and
failures are persisted separately. They are not part of the physical
exclusion claim and have not been used to close the remaining regime.

The global atom-free A154 estimate remains unproved. General CB and
nonhomothetic competitors are outside this candidate.
Independent native review of this complete candidate is coordinator-owned.

# END FINAL SCOPE.md

# BEGIN FINAL UNPROVED.md

# Exact remaining arrow

The three scoped claims in STATEMENT.md have complete author proofs and
are pending independent review. They do not solve all of C154.

For the remaining \(\rho\ge\rho_*,\,k>k_\dagger\), the selected continuation
route's first unpaid actual estimate is equation W in
`../ACTUAL_MULTIPOLE_ATTACK.md`:
\[
 \|({\cal F}_{\ell L}
  -{\cal F}_{\ell H}{\cal A}_{HH}^{-1}{\cal A}_{HL})\varphi_L
       -{\cal F}_{\ell H}{\cal A}_{HH}^{-1}p_H\|
 \le C(1+\ell)^M r_0^\ell,\qquad r_0<\sqrt2\,c_* .
\]
Here \({\cal A}\) is the full actual combined-field operator,
\(\varphi_L\) is fixed by its exact Schur complement, and \({\cal F}_\ell\)
is the normalized outgoing moment functional. All are explicitly defined
in that note. The ordinary high-block inverse is proved bounded, but
that does not bound this weighted, correlated expression. The raw source
moment norm has exact root growth \(\rho R_{\max}\), also proved there.
This is not an unspecified request for “more regularity.”

The alternative source-cycle route remains conditional on an actual
finite compact continued history with every period retained. A local
source chart and no critical real source are not that history.
The threshold contact can be removed under the provisional local-density
premise L, but L is not imported here and that implication does not
justify arbitrary ratios. The explicit finite displacement C7 tests the
larger-ratio obstruction for one proposed deformation, without declaring
a field singularity or excluding other paths.

The general measure estimate A154 remains unproved. Unknown collisions
have not been enumerated, and no verifier return has been received.

# END FINAL UNPROVED.md

# BEGIN UNCHANGED CARRIED CANDIDATE_001 STATEMENT.md

# C154 regional physical source exclusion

Status: AUTHOR_RESEARCH. This is a complete scoped candidate, not an independent
verification return. RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.

Fix the original \(k>0\), \(d\in S^2\), and coefficient-one incident field
\(p(x)=e^{ikd\cdot x}\). Put
\[
 K=\{x\in\mathbb R^3:\sum_{j=1}^3(x_j^4+x_j^2)<1\},\quad
 D_\rho=\rho K,\quad \Omega_\rho=K\setminus\overline{D_\rho},\quad 0<\rho<1.
\]
For \(B=K,D_\rho\), let \(U_B=p+u_B^s\) be the actual sound-soft total field,
with outgoing scattered field normalized by
\(u_B^s(r\theta)=e^{ikr}F_B(\theta)/r+O(r^{-2})\).
All observation directions and the complete complex far field are retained.

Define the exact constants
\[
 q=\sqrt{\frac{\sqrt3-1}{2}},\qquad
 G(s)=2s^3-15s^2+24s+1,\qquad
 s_*\in(5,129/25),\quad G(s_*)=0,
\]
\[
 c_*=\frac1{\sqrt{\sqrt{s_*}(s_*-3)}},\qquad
 \rho_*=\frac{c_*}{q},\qquad
 R_{\max}=\sqrt{\frac{\sqrt{21}-3}{2}},\qquad
 k_*=\frac{\pi}{R_{\max}(1-\rho_*)}.
\]
The specified root is unique. In particular
\[
 0<\rho_*<1,\qquad c_*>\frac9{20},\qquad
 \rho_*>\frac9{20q}>\frac{\sqrt2}{5r_*},
 \quad r_*=\sqrt{\frac{\sqrt5-1}{2}}.
\]
The decimal \(\rho_*\approx0.747887\) is descriptive only.

The claims submitted for later independent review are:

1. **New regional physical exclusion.** For every \(k>0,d\in S^2\) and
   \(0<\rho<\rho_*\), \(F_{D_\rho}\ne F_K\). Equivalently the original
   \(\delta_d\) is excluded from the true two-wall measure collision kernel.
   This includes the explicit closed subrange \(0<\rho\le9/(20q)\).
2. **Complete-shell consequence.** For every nonzero
   \(w\in H^1_0(\Omega_\rho)\),
   \[
   \frac{\int_{\Omega_\rho}|\nabla w|^2}
        {\int_{\Omega_\rho}|w|^2}
   >\frac{\pi^2}{(1-\rho)^2R_{\max}^2}.
   \]
   Consequently a hypothetical physical collision must obey both
   \(\rho\ge\rho_*\) and \(k(1-\rho)>\pi/R_{\max}\).
   In particular **all** \(0<\rho<1\) are excluded when \(0<k\le k_*\).
3. **Strict pairing on the entire eigenspace.** In either exclusion range,
   let
   \[
   E_{\rho,k}=\ker(-\Delta^D_{\Omega_\rho}-k^2),\quad
   T_\rho w=\partial_{\nu_K}w|_{\partial K},\quad
   f_\rho=U_{D_\rho}|_{\partial K},\quad
   g_K=\partial_{\nu_K}U_K.
   \]
   Then \(f_\rho\ne0\),
   \[
   \int_{\partial K}\overline{f_\rho}\,T_\rho w=0
       \quad(w\in E_{\rho,k}),
   \qquad
   \Im\int_{\partial K}\overline{f_\rho}g_K
       =-k\|F_{D_\rho}-F_K\|_{L^2(S^2)}^2<0,
   \]
   and
   \[
   \operatorname{dist}_{L^2(\partial K)}(g_K,T_\rho E_{\rho,k})
   \ge\frac{k\|F_{D_\rho}-F_K\|_{L^2(S^2)}^2}
            {\|f_\rho\|_{L^2(\partial K)}}>0.
   \]
   No eigenvalue multiplicity or low channel is discarded.

These claims do not establish A154 for arbitrary measures, do not exclude
every remaining pair with \(\rho\ge\rho_*, k>k_*\), and do not solve general CB.
No full-target verified blueprint is asserted.

# END UNCHANGED CARRIED CANDIDATE_001 STATEMENT.md

# BEGIN UNCHANGED CARRIED CANDIDATE_001 PROOF.md

# C154 source estimate and complete physical consequences

AUTHOR_RESEARCH. Independent verification is coordinator-owned and has not
been invoked. The theorem is the scoped statement in STATEMENT.md.

## Fixed hypotheses and dependencies

All objects, frequency, direction, incidence coefficient, boundary conditions,
and radiation normalization are those in STATEMENT.md. The ordinary fixed
smooth-obstacle exterior Dirichlet theorem, all-mode Rellich implication,
interior analytic unique continuation, Green representation, and smoothness
of the actual normal traces are used with their exact scope in DEPENDENCIES.md.
No high-frequency theorem, old verdict, arbitrary density, or inverse
Herglotz map is a premise. Every new geometric and source estimate is below.

## Lemma 1: real and complex quartic geometry

Write \(P(z)=\sum(z_j^4+z_j^2)-1\) with bilinear complex squares.
On real space its Hessian is \(\operatorname{diag}(12x_j^2+2)>0\).
The real zero surface is compact, smooth, strictly convex, and encloses zero;
its dilates and their shells have connected exteriors and connected shells.
Its radial function \(R(\theta)>0\) satisfies
\[
 A(\theta)R^4+R^2=1,\qquad A(\theta)=\sum\theta_j^4\in[1/3,1].
\]
Thus \(r_*^2\le R^2\le R_{\max}^2\), with the constants in STATEMENT.md.
Equality \(R=R_{\max}\) occurs only at the eight body-diagonal directions,
because equality in \(\sum\theta_j^4\ge(\sum\theta_j^2)^2/3\) requires equal
coordinate squares.

The complex surface \(Q=\{P=0\}\) is smooth: simultaneous vanishing of all
\(P_j=2z_j(2z_j^2+1)\) would make each \(z_j^2\) either \(0\) or \(-1/2\).
Then \(P=-1-m/4\), \(m\in\{0,1,2,3\}\), never zero.
No global connectedness of \(Q\) is needed.

If \(\xi\in\rho\partial K\) and \(\xi_1=\xi_2=\tau\), the actual inner-wall
equation gives
\[
 2[(\tau/\rho)^4+(\tau/\rho)^2]
 +(\xi_3/\rho)^4+(\xi_3/\rho)^2=1.
\]
Consequently \(|\tau|\le\rho q\). Equality at the positive end is attained
only at \((\rho q,\rho q,0)\). This uses the actual homothetic source wall.

## Lemma 2: a global path and its exact minimum

For \(b\ge0\), define
\[
 D(b)=32b^4-8b^2+3,\qquad
 a(b)=\sqrt{\frac{6b^2-1+\sqrt{D(b)}}2},\qquad
 Z(b)=(a(b)+ib,a(b)-ib,0).
 \tag{1}
\]
Both roots in (1) are positive real roots. First \(D\ge5/2\).
Further
\[
 a(b)^2-b^2=\frac{4b^2-1+\sqrt{D(b)}}2>0.
\]
For \(b^2\ge1/4\) this is immediate; for \(b^2<1/4\), square positive
quantities and use \(D-(1-4b^2)^2=16b^4+2>0\).
Thus \(a>b\), and the roots define a real analytic path, holomorphic in a
neighborhood of each finite real parameter. Direct substitution gives
\[
 2(a^4-6a^2b^2+b^4)+2(a^2-b^2)-1=0,\quad P(Z(b))=0.
 \tag{2}
\]
At \(b=0\), \(a=q\), so the path starts on the original real wall.
As \(b\to\infty\),
\[
 a(b)=(1+\sqrt2)b+O(b^{-1}),\qquad a(b)-b=\sqrt2 b+O(b^{-1}).
 \tag{3}
\]

Let \(v(b)=a(b)-b>0\). It tends to infinity, while \(v(0)=q\) and
\(v'(0)=-1\). Therefore its global minimum is attained at an interior
stationary point. At any such point put \(u=a+b\), \(v=a-b\).
Equation (2) becomes
\[
 F(u,v)=-u^4/2+3u^2v^2-v^4/2+2uv-1=0.
 \tag{4}
\]
There \(v'=0\) means \(a'=1\), hence \(u'=2\), and differentiation gives
\[
 F_u=0,\qquad u^3=3uv^2+v.
 \tag{5}
\]
For \(w=u/v>1\), (5) implies \(w>\sqrt3\) and
\(v^2=1/[w(w^2-3)]\). Substituting this expression into (4) gives
\[
 2w^6-15w^4+24w^2+1=0.
 \tag{6}
\]
For \(s=w^2>3\), \(G'(s)=6(s-1)(s-4)\). The function is negative on
\([3,4]\), increases strictly for \(s>4\), and
\[
 G(3)=-8,\quad G(4)=-15,\quad G(5)=-4,\quad
 G(129/25)=3628/15625>0.
\]
It has exactly one root \(s_*>3\). Equations (5)-(6) determine uniquely
the positive \(v=c_*\), then \(u=\sqrt{s_*}c_*\), and then \(b=(u-v)/2\).
Every stationary point is therefore this same point. Since an interior
minimum exists, this proves
\[
 \min_{b\ge0}(a(b)-b)=c_*.
 \tag{7}
\]
In particular \(0<c_*<q\), and \(0<\rho_*<1\).
This argument checks all stationary possibilities; it does not infer a
global minimum from a plot or a selected numerical root.

For an explicit conservative bound set \(c=9/20\). Substitution of
\(a=b+c\) into the left side of (2) gives \(-f(b)\), where
\[
 f(b)=8b^4+\frac{36}5b^3-\frac{2529}{1000}b+\frac{41039}{80000}.
\]
The exact identity
\[
 f(b)=\left(b-\frac{23}{80}\right)^2
       \left(8b^2+\frac{59}5b+\frac{4899}{800}\right)
       +\frac{269}{16000}b+\frac{1397}{204800}>0
       \quad(b\ge0)
 \tag{8}
\]
is a positive rational certificate. For fixed \(b\), the left side of (2)
is a quadratic in \(a^2\) with positive leading coefficient, whose larger
root is \(a(b)^2\). A negative value at \((b+c)^2\) is strictly between
the two roots, hence \(a(b)>b+c\). Taking the attained minimum proves
\(c_*>9/20\), not merely a non-strict bound.

## Lemma 3: a legal source domain for the entire path

Fix \(0<\rho<\rho_*\) and the true inner wall \(\Gamma=\rho\partial K\).
For a real source \(\xi\in\Gamma\) write
\[
 Q_\xi(z)=(z-\xi)\cdot(z-\xi).
\]
Along (1),
\[
 Q_\xi(Z(b))
 =2(a^2-b^2)-2a(\xi_1+\xi_2)+|\xi|^2
   -2ib(\xi_1-\xi_2).
 \tag{9}
\]
At \(b=0\), all these numbers are positive real squared distances:
\((q,q,0)\notin\overline{D_\rho}\).
For \(b>0\), a radicand can be real only if \(\xi_1=\xi_2=\tau\).
Then Lemma 1 and (7) give
\[
 a-\tau\ge a-\rho q>b,\qquad
 Q_\xi(Z(b))=2(a-\tau)^2+\xi_3^2-2b^2>0.
 \tag{10}
\]
Thus no source radicand on this entire path lies in \((-\infty,0]\).

Define, without reference to a formally inverted operator,
\[
 \mathcal T_\Gamma=
 \{z\in\mathbb C^3: Q_\xi(z)\notin(-\infty,0]\text{ for every }\xi\in\Gamma\}.
 \tag{11}
\]
This is open: a compact source image disjoint from the closed cut has
positive distance from it, stable in a neighborhood of the target.
On it use the principal square root of every \(Q_\xi\). The choices are
holomorphic, jointly continuous in the real source, and agree with the
positive physical distance at real exterior points. On each compact target
subset, the radicands and roots stay uniformly away from their singular
sets, so the kernels and any fixed number of target derivatives are
uniformly bounded over the full source surface.

The signed coordinate permutation group preserves both \(K\) and \(\Gamma\).
Hence every \(H Z(b)\), with \(H\) in that group, also lies in
\(\mathcal T_\Gamma\): replace \(\xi\) by \(H^{-1}\xi\) in (9)-(10).
This changes the path only, not the incident wave or physical experiment.

## Lemma 4: the actual source representation and its zero propagation

Let \(\gamma=\partial_{\nu_D}U_D|_\Gamma\) be the actual normal derivative
of the fixed physical field. It is smooth, hence has finite \(L^1(\Gamma)\)
norm, for every fixed positive \(k,\rho\); interior Dirichlet resonances do
not invalidate the exterior problem.

With \(\Phi_k(z)=e^{ik\sqrt{z\cdot z}}/(4\pi\sqrt{z\cdot z})\), the exterior
Green formula and the bounded-domain Green identity for the entire \(p\) give
\[
 u_D^s=-D_kp-S_k\gamma+S_k\partial_{\nu_D}p,\quad
 D_kp-S_k\partial_{\nu_D}p=0\quad\hbox{outside }\overline D,
\]
and therefore
\[
 U_D(x)=p(x)-\int_\Gamma\Phi_k(x-\xi)\gamma(\xi)\,dS_\xi.
 \tag{12}
\]
The convention is \((\Delta+k^2)\Phi_k=-\delta\), with \(\nu_D\) outward
from the obstacle. Thus both original Green terms and their incident-wave
compensation have been retained. The density in (12) is never chosen freely
and no resonant single-layer inverse is used.

Use the principal roots from (11) to define the right side of (12) as a
single holomorphic function \(\mathcal U\) on \(\mathcal T_\Gamma\).
The uniform compact-set bounds in Lemma 3 and \(\|\gamma\|_{L^1}<\infty\)
justify holomorphy and differentiation under the complete integral.
It equals the physical total field on real exterior points.

Suppose the original complete far fields coincide. Their difference is
outgoing; the all-mode Rellich implication gives \(U_D=U_K\) outside \(K\).
The actual \(U_D\) is smooth across \(\partial K\), so its trace there is zero.
At \(HZ(0)\), the implicit function theorem represents \(Q\) by two complex
coordinates, with real parameter values describing an open real wall patch.
The restriction of \(\mathcal U\) to this graph vanishes on that real patch.
Applying the one-variable holomorphic identity theorem successively in the
two coordinates proves vanishing on an open complex surface neighborhood.

Now \(Q\cap\mathcal T_\Gamma\) is a complex manifold, and the continuous
image of \(b\in[0,\infty)\mapsto HZ(b)\) lies in one connected component.
The identity theorem for a holomorphic function on that component yields
\[
 \mathcal U(HZ(b))=0\qquad\hbox{for every }b\ge0.
 \tag{13}
\]
This uses a full complex surface zero germ, not one value at a curve endpoint.
It uses no extension across an unpaid source contact and no unproved global
connectedness or single-valuedness assertion.

## Lemma 5: the whole-source tail at the fixed original frequency

Put \(\alpha=1+\sqrt2\) and
\[
 V=(\alpha+i,\alpha-i,0),\qquad
 s_0=\sqrt{V\cdot V}=2\sqrt{1+\sqrt2}>0.
\]
By (3), \(HZ(b)=bHV+O(b^{-1})\). Uniformly for the fixed compact real
source surface,
\[
 Q_\xi(HZ(b))=b^2s_0^2-2b(HV)\cdot\xi+O(1),
\]
\[
 \sqrt{Q_\xi(HZ(b))}
   =bs_0-\frac{(HV)\cdot\xi}{s_0}+O(b^{-1}).
 \tag{14}
\]
To justify the branch and uniformity, divide the first identity by
\(b^2s_0^2\). It is \(1+O(b^{-1})\) uniformly; its analytic square-root
series near 1 has a uniform quadratic remainder. Since \(bs_0>0\), this
is precisely the same principal root as in (11), not a new tail branch.
In particular for some fixed \(B,C>0\), all \(b\ge B\) and \(\xi\in\Gamma\)
obey
\[
 |\sqrt{Q_\xi(HZ(b))}|\ge s_0 b/2,\qquad
 |\Im\sqrt{Q_\xi(HZ(b))}|\le C.
\]
Consequently the **complete actual source** satisfies
\[
 \left|\int_\Gamma \Phi_k(HZ(b)-\xi)\gamma(\xi)\,dS_\xi\right|
 \le \frac{e^{kC}}{2\pi s_0 b}\|\gamma\|_{L^1(\Gamma)}.
 \tag{15}
\]
All constants may depend on the fixed \(k,\rho\) and its actual response.
They are finite by the real exterior theorem and the displayed geometry;
no effective numerical density bound is needed for this contradiction.
There is no modal truncation and no \(k\to\infty\) limit.

Choose distinct indices \(i,j\) with at least one of \(d_i,d_j\) nonzero.
Choose a signed permutation \(H\) so
\[
 d\cdot H(e_1-e_2)=-|d_i|-|d_j|=-\beta<0.
\]
This is possible by choosing the two column signs independently, including
when one coordinate of \(d\) vanishes. Along this path the unchanged original
plane has modulus
\[
 |p(HZ(b))|=\exp(k\beta b).
 \tag{16}
\]
Equations (12)-(13) would equate (16) to the source in (15), impossible as
\(b\to\infty\). This proves the regional physical exclusion.

The extra structure is used exactly at (10) and (14): the homothetic quartic
source-plane bound excludes every kernel cut, and the quartic escape has
positive real leading squared radius. Estimate (15) avoids Hankel inversion
altogether. It does not assert that analytic angular decay pays a factorial loss.

## Lemma 6: strict complete-shell lower bound

For \(w\in C_c^\infty(\Omega_\rho)\), fix \(\theta\) and put
\(A=\rho R(\theta)\), \(B=R(\theta)\), \(h(r)=rw(r\theta)\).
Integration by parts, with \(h(A)=h(B)=0\), gives
\[
 \int_A^B r^2|\partial_rw|^2\,dr=\int_A^B|h'|^2\,dr,\qquad
 \int_A^B r^2|w|^2\,dr=\int_A^B|h|^2\,dr.
\]
The cross term \(-\int (|h|^2)'/r\) cancels the \(|h|^2/r^2\) term.
The one-dimensional Dirichlet inequality, integrated in \(\theta\), yields
\[
 \int_{\Omega_\rho}|\nabla w|^2
 \ge\int_{\Omega_\rho}
       \frac{\pi^2}{(1-\rho)^2R(\widehat x)^2}|w(x)|^2\,dx.
 \tag{17}
\]
Density extends (17) to \(H^1_0\); the weight is bounded and positive since
\(r_*\le R\le R_{\max}\).
By Lemma 1, this weight is strictly greater than
\(\pi^2/[(1-\rho)^2R_{\max}^2]\) away from finitely many rays, a set of full
three-dimensional measure in the shell. A nonzero \(L^2\) function cannot
be supported on those rays. Thus (17) is strictly greater than that constant
times \(\|w\|^2\) for every nonzero \(w\in H^1_0\).

Under a physical collision, \(w=U_D|_{\Omega_\rho}\) has zero values on both
walls and solves Helmholtz. It is nonzero: otherwise analytic unique
continuation gives \(U_D=0\) on the connected exterior, contradicting
\(p=-u_D^s=O(|x|^{-1})\) on real infinity. Green's identity gives its Rayleigh
quotient \(k^2\). Therefore
\[
 k(1-\rho)>\pi/R_{\max}.
 \tag{18}
\]
For \(0<k\le k_*\), (18) is incompatible with \(\rho\ge\rho_*\);
the complementary \(\rho<\rho_*\) range is excluded by Lemma 5.
This proves the closed frequency endpoint in STATEMENT.md. Strictness is
newly justified here, not silently inherited from an older non-strict bound.

## Lemma 7: all eigenspace multiplicities and the signed pairing

Let \(f=U_D|_{\partial K}\), \(h=\partial_{\nu_K}U_D|_{\partial K}\).
For any \(w\) in the complete Dirichlet eigenspace \(E_{\rho,k}\), Green's
identity in \(\Omega_\rho\) for \(\overline{U_D}\) and \(w\) gives
\(\int_{\partial K}\overline f\,T_\rho w=0\). On the inner wall both
Dirichlet values vanish; on the outer wall \(w=0\). The inner shell normal
is \(-\nu_D\) and the outer normal is \(\nu_K\).
The imaginary part of the energy identity for \(U_D\) in this shell is
\[
 \Im\int_{\partial K}\overline f\,h=0.
\]
In the exterior of \(K\), \(V_0=U_D-U_K\) is outgoing, has value \(f\),
normal derivative \(h-g_K\), and complete far field \(F_D-F_K\).
Green's identity in a large truncated exterior, whose inner normal is
\(-\nu_K\), and the differentiated outgoing asymptotic give
\[
 \Im\int_{\partial K}\overline f\,(h-g_K)
       =k\|F_D-F_K\|_{L^2(S^2)}^2.
\]
Subtracting proves the negative pairing in STATEMENT.md. It is strictly
negative because of Lemmas 5-6, not because a residual has been named.
If \(f=0\), exterior uniqueness for \(V_0\) would make the far-field
difference zero, so \(f\ne0\). Cauchy-Schwarz applied to
\(\ell(g_K-T_\rho w)=\ell(g_K)\), where
\(\ell(h)=\int\overline f h\), gives the stated distance bound.
This holds for every vector in the full eigenspace, including all crossings,
accidental multiplicities, and low angular channels.

## Theorem: regional original-plane-wave exclusion and frequency corollary

### statement

The complete scoped statement is STATEMENT.md, reproduced there with all
constants and quantifiers; it is not the unresolved full C154 target.

### proof

Lemmas 1-5 prove its regional physical exclusion and its explicit subrange.
Lemma 6 proves the strict complete-shell bound and the closed all-ratio
frequency corollary. Lemma 7 proves its complete-space strict pairing.

## Scope limitations, first open arrow, and reproduction

This proof is complete only for its declared regional theorem and corollary.
For the original main target the first open arrow is an actual source
continuation/tail estimate beyond the paid source domain for the remaining
\(\rho\ge\rho_*, k>k_*\) regime. A fixed-source kernel contact does not prove
an actual field singularity or exclude another path. UNPROVED.md gives the
precise estimate and the required further attack.

Reproduce the geometric identities and rational certificate directly from
(1)-(10); `node results/c154/scripts/exact_checks.cjs` independently checks
the polynomial identities using BigInt fractions and verifies restored
input hashes. Its computation is not a substitute for the analytic proof
and is not independent mathematical verification. No numerical optimization
or external paper theorem is needed for the theorem above.

# END UNCHANGED CARRIED CANDIDATE_001 PROOF.md

# BEGIN UNCHANGED CARRIED CANDIDATE_001 DEPENDENCIES.md

# Exact dependency boundary

Status: AUTHOR_RESEARCH. No correctness verdict is a mathematical premise.

## Carrying fixed physical theorem

**local-C152 / FIXED_PHYSICAL_FOUNDATION, sections 1–2** (no arXiv id).
Immutable carrier: `data/c154.refs/c153_proof.md`, commit
`7c5dbf5918ec50e930b9e90f4786c6d560f41dd3`, SHA-256
`7ad24b4542f9e7581381bdfb458b013c3982c772bcaaf77a5a3126ab1c0c533a`.
The complete embedded foundation body was read. Its complete body is also
included in `CARRYING_FOUNDATION.md` for the later independent reader.

The precise used statement is: for a fixed bounded \(C^\infty\) obstacle with
connected exterior in \(\mathbb R^3\), every fixed real \(k>0\) and smooth
Dirichlet datum have a unique outgoing exterior Helmholtz solution, smooth
up to the boundary. Its actual normal trace is smooth. It has the complete
differentiated far-field expansion \(u^s=e^{ikr}F/r+O(r^{-2})\),
\(\partial_ru^s=ik e^{ikr}F/r+O(r^{-2})\). Zero complete far field implies
zero outgoing field in the connected exterior. Its exterior Green formula,
with \((\Delta+k^2)\Phi=-\delta\) and obstacle-outward normals, is
\(u^s=D(u^s|_\Gamma)-S(\partial_\nu u^s)\).
Interior Dirichlet resonances are allowed.

The supplied body proves these facts using complete outgoing spherical modes,
Green flux, the all-frequency combined-field construction, its interior
impedance uniqueness argument, and boundary layer regularity. It does not
assume a simple eigenvalue or invert a resonant single-layer operator.
Both \(K\) and \(\rho K\) satisfy its hypotheses by Lemma 1 of PROOF.md.
The original plane wave has smooth boundary data.

## Elementary classical inputs with their used statements

1. A Helmholtz solution is real analytic in its open real domain. One proof
   is the harmonic lift \(e^{kt}u(x)\) in one higher dimension; harmonic
   derivative estimates give local factorial bounds. Consequently a solution
   zero on an open set vanishes on its connected domain.
2. The holomorphic implicit function theorem applies where a defining
   derivative is nonzero. A holomorphic function on a connected complex
   manifold that vanishes on a nonempty complex-open subset vanishes there
   identically. To obtain that subset from the real wall, PROOF.md explicitly
   uses two successive one-variable identity theorems.
3. For \(h\in H^1_0(A,B)\),
   \(\int|h'|^2\ge\pi^2(B-A)^{-2}\int|h|^2\). This follows from the complete
   sine expansion, or the one-dimensional Dirichlet variational principle.
   Density of compact smooth functions gives the stated Sobolev form.
4. On a bounded smooth shell, a Dirichlet eigenfunction is smooth up to the
   boundary; Green's identity is valid. Its full eigenspace is used throughout.
   The proof of the estimate does not require a list of eigenvalues.
5. Cauchy-Schwarz and compact-set differentiation under an integral with a
   fixed \(L^1\) density are used with the uniform kernel bounds displayed
   in PROOF.md.

## New carrying derivations

All of the following are proved in PROOF.md: the actual source-plane support
bound, the smooth global conjugate-coordinate path, its exact global minimum,
the positive rational certificate, cut avoidance for all source points, the
principal-root domain, full complex-surface zero propagation, the actual
\(O(b^{-1})\) source estimate, the unchanged-plane exponential contradiction,
strictness of the full-shell inequality, and complete-space pairing signs.
The exact arithmetic script checks identities; it is not an analytic proof
oracle or independent reviewer.

The coordinator's `ACTUAL_QUARTIC_PATH_001.md` and
`ACTUAL_QUARTIC_PATH_002.md` are author-side candidate inputs, not accepted
dependencies. Their equations have been reconstructed. The first note was
received after the author's initial diagnostic path computation; that
chronology does not establish novelty or independence of the final proof.

## Read context that is not a proof premise

The fixed seven-file task packet and the problem statement were read completely.
Complete old embedded bodies read for context or scope comparison include
PHYSICAL_TRACE_MATCH, RESONANCE_LEDGER, ATOMIC_AND_TWO_COPY,
PHYSICAL_EXCLUSION_SMALL_RHO, C143_PROOF_002, C143_DEPENDENCIES_002, and
C143_PROOF_007. Both retained C152 author diagnostics were also read completely.
The C143 entire-rigidity theorem is not needed by the frozen regional proof.

C153's high-frequency theorem and its acceptance are not carrying premises.
No numerical \(H(d)\), finite enumeration of actual collision points, old Xi
extension, or hidden multiplicity bound is used. The full C153 archive has
not been re-audited; reading selected complete embedded bodies is not claimed
to be reading the whole archive.

## External retrieval

Two native theorem searches returned unrelated results and supplied no theorem
used in this candidate. Built-in web search supplied no carrying scattering
theorem. The diagnostic Hankel discussion outside this candidate checks NIST
DLMF §§10.47, 10.50, and 10.19(i); those facts do not carry the regional proof.
No paper result has been substituted for the new actual source estimate.

# END UNCHANGED CARRIED CANDIDATE_001 DEPENDENCIES.md

# BEGIN UNCHANGED CARRIED CANDIDATE_001 SCOPE.md

# Scope, old coverage, and evidence status

This is a delta_d-specific physical exclusion for the original quartic and its
strict dilates, at the original fixed frequency and direction with coefficient
one. The measure collision operator is unchanged; the theorem excludes its
particular element delta_d. It does not prove A154 or atom-freeness of that
kernel for all finite measures.

The new source estimate is the whole-integral bound (15) in PROOF.md. It
includes the actual complete inner-wall response. The final Green pairing
annihilates the entire shell eigenspace, without finite-mode replacement.

## Comparison with the completely read older bodies

* C152 PHYSICAL_EXCLUSION_SMALL_RHO states the explicit all-frequency range
  \(0<\rho\le\rho_0=\sqrt2/(5r_*)\). Its coordinate path and halfspace tube
  do not give the conjugate-coordinate source-plane bound in this candidate.
* C143 packet002's unconditional central theorem requires the competitor to
  lie in the ball of radius \(3/10\). For a dilate this gives
  \(\rho R_{\max}\le3/10\) (with the source's stated containment convention).
  It is not the present range.
* C143's further source-contact theorem is necessary/conditional; it does
  not establish that all contacts are field singularities or provide an
  unconditional exclusion for the new band.
* C152's explicit all-ratio sector bounds are \(k^2\le19c_{\rm cube}\),
  and \(k^2\le24c_{\rm cube}\) for body-diagonal directions, with
  \(c_{\rm cube}=\pi^2/(4r_*^2)\). Its complete-shell Poincare argument is
  reused with strictness newly derived here; the new corollary depends on
  the new source cutoff, not on rebranding that spectral identity.

The increment is nonempty in exact arithmetic. Since \(q<5/8\) and \(r_*>3/4\),
\[
 \rho_*>\frac9{20q}>\frac{18}{25},
 \qquad \rho_0<\frac{4\sqrt2}{15}<\frac25<\frac{18}{25}.
\]
Thus \(\rho=2/3\), for example, lies strictly inside the new source range
and outside both old explicit small-source ranges. This is an illustration,
not a replacement of the theorem's arbitrary original parameters.

Also \(R_{\max}<1\) gives \(k_*>25\pi/7\), while even the larger old
body-diagonal threshold satisfies
\[
 \frac{\pi\sqrt{24}}{2r_*}<\frac{10\pi}{3}<\frac{25\pi}{7}.
\]
Therefore the explicit all-ratio low-frequency certificate strictly extends
the older stated one. No unknown spectral event is asserted to exist.

The new ratio theorem holds at every positive frequency independently of the
non-effective C153 \(H(d)\). We neither claim that a displayed frequency is
below an unknown \(H(d)\), nor that every point of the new band escaped every
possible old parameter-specific spectral filter. The increment is a new
unconditional, uniformly stated source certificate and an explicit larger
all-ratio frequency interval. It is not a new enumeration of collision points.

## Endpoint and remaining regime

The regional source theorem is open at \(\rho=\rho_*\). At the minimum point
of the path, the actual source \((\rho_*q,\rho_*q,0)\) has zero radicand.
This diagnoses that representation on that path only. It does not prove an
actual field singularity. The all-ratio frequency corollary includes \(k=k_*\)
because the shell lower bound is strictly stronger for every nonzero function.

Candidate_001 does not claim any regional-source exclusion for
\(\rho\ge\rho_*\) at arbitrary high fixed \(k\). The subsequent remaining-regime
research is recorded separately; it does not inherit acceptance from this file.

## Verification and novelty

Independent review: NOT_RUN, by the explicit coordinator-owned separation.
Lean/Horizon: NOT_RUN. No blueprint_verified.md is written.
The exact arithmetic log checks identities and input bytes only.
The exploratory floating computation is preserved but carries no theorem.
No literature-priority or world-first claim is made. Canonical/control state,
branches, PR91, old Goal, and other projects are untouched.

# END UNCHANGED CARRIED CANDIDATE_001 SCOPE.md

# BEGIN UNCHANGED CARRIED CANDIDATE_001 UNPROVED.md

# Explicit unresolved obligation

A154 is UNPROVED. The full C154 target is not solved by the regional theorem.

After candidate_001 the sole first open mathematical arrow is:

> For a hypothetical collision at a remaining fixed
> \(\rho\ge\rho_*,\ k>k_*,\ k(1-\rho)>\pi/R_{\max}\), obtain a continuation of
> the same actual zero-wall germ along a suitable unbounded complex quartic
> path, with its complete correlated source representation bounded by
> \(C/b\) (or another bound strictly smaller than the unchanged plane), through
> the interval not covered by the fixed-source principal-root domain.

This is a concrete source estimate, not the assertion that individual kernel
contacts are genuine field singularities. The continued object may need both
Green traces or a legal compact complex source cycle with the actual traces.
One must prove its existence, branch tracking, norm bound, and terminal branch
rather than declare a formal contour deformation.

The equivalent angular attack still lacks control of the complete correlated
high-order Cauchy extraction after the fixed-\(k\) factorial Hankel multiplier,
including low-to-high coupling. The literal homothetic operator identity does
not supply that estimate. These are alternative approaches to the same open
physical arrow, not additional hypotheses of the frozen theorem.

The frozen regional proof has no claimed unproved line within its declared
scope. Whether that proof passes independent review remains a separate gate.
Any later source-contact or deformation observations are author research
unless separately frozen and reviewed.

# END UNCHANGED CARRIED CANDIDATE_001 UNPROVED.md

# BEGIN UNCHANGED CARRIED CANDIDATE_001 CARRYING_FOUNDATION.md

# BEGIN COMPLETE BODY: results/c152/FIXED_PHYSICAL_FOUNDATION.md
Role: carrying_derivation

# Fixed-obstacle physical and analytic foundation

AUTHOR_RESEARCH. This reconstructs the real physical inputs used below;
it imports no C150/C151 complex field domain. The obstacle in this file
is any fixed bounded C-infinity obstacle B with connected exterior in R^3;
the application is B=K or a fixed positive dilate of K. k is positive
real unless a local complex neighborhood is explicitly mentioned.

## 1. Conventions, uniqueness, and all radiation modes

Let Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|), so
(Delta_x+k^2)Phi_k=-delta_y. The normal nu points out of B.
The total field is U_B=exp(ik delta.x)+u_B^s, with zero Dirichlet trace
and outgoing scattered field. The far-field normalization is

    u_B^s(r theta)=exp(ikr) A_B(theta;k,delta)/r+O(r^-2),
    partial_r u_B^s=ik exp(ikr) A_B/r+O(r^-2).

These expansions and their differentiated versions follow from the
outgoing Green representation on any enclosing sphere: expand its
smooth kernel for large r, uniformly with all angular derivatives.
No physical field is truncated in this argument.

For completeness the outgoing uniqueness input retains all spherical
harmonics. Outside an enclosing sphere every outgoing Helmholtz solution
has a complete expansion in h_l^(1)(kr)Y_lm(theta), obtained by projecting
the equation onto the orthonormal spherical harmonics and using the
radiation condition in each radial ODE. On spheres outside that initial
sphere the series and its derivatives converge in the required Sobolev
spaces. The nonzero outgoing leading coefficient of h_l^(1) shows that
zero complete far field forces every coefficient to be zero. Interior
analytic continuation on the connected exterior then makes the solution
zero everywhere. This is the version of Rellich's implication used here.

For zero exterior Dirichlet data Green's identity on a truncated exterior
has real volume terms. Its imaginary part, followed by the far-field
expansion, gives k||A||^2=0. The preceding all-mode argument proves
uniqueness at EVERY positive k, with no interior eigenvalue exclusion.

Interior analyticity/UCP can be seen without a boundary continuation
theorem: if (Delta+k^2)u=0, then exp(kt)u(x) is harmonic in (x,t).
Local harmonic derivative estimates give factorial bounds and hence real
analyticity. Zero Dirichlet and normal traces on a smooth surface allow
weak zero extension across that surface: integration by parts has neither
a value nor a derivative jump distribution. Interior elliptic regularity
and the same analyticity then give boundary Cauchy uniqueness.

## 2. Fixed-boundary combined-field construction

Write S_k phi=int_Gamma Phi_k phi and
D_k phi=int_Gamma partial_nu_y Phi_k phi. On Gamma the two traces are

    gamma_+ D=(1/2+K_k), gamma_- D=(-1/2+K_k),
    gamma_+ S=gamma_- S=S_k,
    partial_nu,+ S=(-1/2+K'_k),
    partial_nu,- S=(1/2+K'_k),
    partial_nu,+ D=partial_nu,- D.

Here + means the exterior side and all derivatives use the SAME nu.
The jump signs follow by comparison with the flat-plane Laplace kernel,
whose flux is -delta; the smooth Helmholtz remainder has no jump.
For a C-infinity compact surface the boundary S_k and K_k map H^s
continuously into H^(s+1), for each finite s. The specific reason is their
weak order-one singularity: in a smooth graph chart the single-layer
kernel has leading term a smooth coefficient times |t-t'|^-1 on a
two-dimensional tangent plane. The double-layer numerator
nu_y.(x-y)=O(|x-y|^2) gives the same order. Fourier transformation in
the tangent variables gives order -1 symbols; Taylor subtraction of
the smooth chart coefficients gives successively smoother remainders.
A finite partition of unity gives the stated Sobolev bound. In particular
they are compact on H^s by compact Sobolev embedding on Gamma.
These are local real layer-potential facts, not assumptions about a
continued complex density.

Fix any eta>0, independent of k, and seek

    u^s=(D_k-i eta S_k)phi,
    B(k)phi:=(1/2+K_k-i eta S_k)phi=-p|Gamma.             (F1)

B(k) is one half identity plus a compact operator on H^(1/2), hence
Fredholm of index zero. Its kernel is zero for every positive real k.
Indeed, if B(k)phi=0, compact-operator smoothing in this equation first
bootstraps phi to every Sobolev order, so the following traces are smooth.
The exterior potential v vanishes by section1. The jumps then give

    v_int=-phi, partial_nu v_int=-i eta phi=i eta v_int.

The imaginary part of the bounded-domain Green identity implies
eta int_Gamma |v_int|^2=0. Thus both Cauchy traces vanish, and UCP gives
v_int=0 and phi=0. This argument does not require invertibility of the
interior Dirichlet problem. Fredholm alternative proves invertibility
of B(k), and (F1) constructs the unique physical solution.
The same smoothing argument for smooth -p makes phi and the actual
normal derivative smooth. General H^(1/2) data give the usual local
H^1 solution and H^(-1/2) normal trace by the layer mapping bounds;
only smooth plane data are used in the subsequent derivations.

## 3. Analyticity in frequency of the COMPLETE far field

On the fixed compact Gamma, the power series for exp(ik|x-y|) and all
its k derivatives converge in the layer-operator norms just used, locally
uniformly in complex k. The leading singularity is independent of k,
and the compact source diameter bounds the remaining power-series
coefficients by C^n/n! with the corresponding finite derivative factors.
Consequently k->B(k) is operator-holomorphic. At any positive k0 its
inverse is locally holomorphic by the convergent Neumann series

    B(k)^-1 = [I+B(k0)^-1(B(k)-B(k0))]^-1 B(k0)^-1.

The boundary datum -exp(ik delta.y) is holomorphic in every H^s.
Formula (F1) therefore gives a locally holomorphic density in every
fixed Sobolev order. Its actual far field is

    A_B(theta;k,delta)
      =(1/(4pi)) int_Gamma
           [-ik theta.nu_y-i eta] exp(-ik theta.y) phi(k,y) dS_y. (F2)

This follows by expanding the same actual combined-field potential at
infinity. The map k->A_B(.;k,delta) is holomorphic into L^2(S^2), and
indeed into every fixed angular C^m space, near every positive real k0.
No assertion of one complex inverse neighborhood uniform in all k is
needed. The construction retains every observation angle and all modes.

## 4. Exact scale covariance with the original unit incident coefficient

Uniqueness applied after x=rho y gives

    U_{rho K}(x;k,delta)=U_K(x/rho;rho k,delta),
    A_{rho K}(theta;k,delta)=rho A_K(theta;rho k,delta).   (F3)

The incident plane on the right is exp(i rho k delta.(x/rho))=p(x).
The far-field factor rho comes from |x/rho|^-1 in dimension three.
This identity is valid at every positive k and each fixed rho>0.
An equality A_K(k)=rho A_K(rho k) at a single k is not an identity at
all k, nor can it be iterated with the same rho without additional data.

## Dependency boundary

Used foundational facts are the compact Sobolev embedding on a smooth
compact surface, the Fredholm alternative for identity plus compact,
Fourier characterization of local weakly singular kernels and standard
weak elliptic regularity. Their hypotheses and carrying layer arguments
are displayed here. No advanced external paper theorem or unread C151
ancestor is a premise. This file does not prove a high-frequency estimate.


# END COMPLETE BODY: results/c152/FIXED_PHYSICAL_FOUNDATION.md
# END UNCHANGED CARRIED CANDIDATE_001 CARRYING_FOUNDATION.md


# Coordinator carrying clarification: entire outgoing uniqueness

This short standard implication is supplied explicitly for the symmetry
projection argument. It is an author-side mathematical contribution and is
part of the proof being submitted, not an independent verdict or a new
hypothesis.

Let \(h\) solve \((\Delta+k^2)h=0\) on all of \(\mathbb R^3\), \(k>0\),
and be outgoing outside a ball. Green's identity on a full real ball gives
\(\Im\int_{\partial B_R}\overline h\,\partial_rh=0\), because the volume
energy is real and there is no inner boundary or singular source. The complete
differentiated outgoing expansion supplied in the carrying foundation then
gives \(k\|h^\infty\|_{L^2(S^2)}^2=0\). All-mode Rellich implies \(h=0\)
outside that ball, and analytic unique continuation gives \(h=0\) everywhere.
Every finite signed-coordinate transform of an entire plane combination
remains entire; every such transform of an outgoing scattered field remains
outgoing. Hence the nonzero incident combinations displayed in candidate_002
cannot be the negatives of outgoing fields on the connected exterior.

# END COMPLETE UNCHANGED C154 CARRYING BODY

# Main scoped theorem

## statement

# C155 scoped author theorem: actual-density rotation bound and new exclusion

AUTHOR_RESEARCH. Independent acceptance: NONE. Formal proof/Lean: NONE.
This statement is unconditional within its stated hypotheses; W and DC
are conclusions in the declared interval, not additional assumptions.
It does not assert the full C155 homothetic target.

Fix K={x in R3:sum_j(x_j^4+x_j^2)<1}, D_rho=rho K, 0<rho<1,
the original k>0, d in S2, and coefficient-one p(x)=exp(ik d.x).
Let U_B=p+u_B^s be the actual exterior sound-soft total field for B=K,D_rho,
with u_B^s(r theta)=exp(ikr)F_B(theta)/r+O(r^-2), and let
gamma=partial_(nu_D)U_D on Gamma=partial D. Normals point out of obstacles.
Every observation direction, frequency, harmonic phase and multiplicity
is retained.

Define

    r_*^2=(sqrt(5)-1)/2, Rmax^2=(sqrt(21)-3)/2,
    q^2=(sqrt(3)-1)/2,
    G(s)=2s^3-15s^2+24s+1,
    s_* is the unique root >3, with 5<s_*<129/25,
    c_*=[sqrt(s_*)(s_*-3)]^(-1/2), r_c=sqrt(2)c_*, rho_*=c_*/q,
    sigma=1/20,
    D0=[7/3-(8/5)(cosh(1/5)-1)]^(1/2),
    Rb=[2/(1+D0)]^(1/2), b0=Rb exp(-1/20),
    rho_new=(147/125)r_c,
    k_new=Rmax^-1 sqrt(pi^2/(1-rho_new)^2+6).

For every l>=0 and -l<=m<=l, using the full usual orthonormal harmonic
basis and exact spherical Bessel function, put

    J_l(t)=(2l+1)!! t^(-l)j_l(t),
    M_lm=int_Gamma gamma(xi)|xi|^l J_l(k|xi|)
                                      conjugate(Y_lm(xihat))dS_xi.

For Claim 3 the exact bilinear test convention is, with s=|xi|,

    H_n(t)=i t^(n+1) h_n^(1)(t)/(2n-1)!!, (-1)!!=1,
    t^+_lm(xi)=s^l J_l(ks) conjugate(Y_lm(xihat)),
    t^-_nnu(xi)=s^(-n-1) H_n(ks) conjugate(Y_nnu(xihat)),
    c_n=4 pi i^n k^n/(2n-1)!!.

Thus M_lm=int_Gamma gamma t^+_lm and
int_Gamma gamma t^-_nnu=c_n conjugate(Y_nnu(d)).
Every residual pairing in Claim 3 is bilinear int gamma e; with the
linear-first Hilbert convention it is <gamma,conjugate(e)>.

Claim 1 (new all-order actual-response bound).
For every fixed rho,k,d there is a finite C(rho,k,d), independent of l,m,
such that

    ||M_l||_(ell2_m)<=C(rho,k,d) sqrt(2l+1)(rho b0)^l, all l>=0.

The same bound holds for rho=1 as a calibration. The constants satisfy

    r_c<b0<125/147<sqrt(2)q,
    rho_*<rho_new<1.

Claim 2 (new proper physical exclusion and a corollary).
For every original k,d, F_(D_rho)!=F_K whenever 0<rho<=rho_new.
In particular the previously unexcluded closed band [rho_*,rho_new]
is included. The stated endpoint is paid by b0<125/147.
Combining this new statement with the unchanged C154 collision energy
inequality gives F_(D_rho)!=F_K for every 0<rho<1 whenever 0<k<=k_new.
The frequency endpoint is included and k_new>k_dagger.
No maximality of the convenient algebraic rho cutoff is claimed;
the proof also works wherever rho b0<r_c.

Claim 3 (complete original dual certificate in the new ratio interval).
For 0<rho<=rho_new, the explicit full operator T and polynomial tests
in PROOF part C give, under the original collision equations,

    t^+_(lm)=sum_(n<=N_l,nu) a_(lm,nnu)t^-_(nnu)
               +int_Sigma beta_(lm)(x)Phi_k(x-xi)dS_x+e_(lm)(xi),

and, for a chosen rho b0<r1<r_c, the combined actual known contribution
and residual satisfy

    ||A_l||_(ell2_m)+(sum_m||e_(lm)||_(L2Gamma)^2)^(1/2)
                                  <=C'(1+l)^(1/2)r1^l.

Every discarded inner degree is covered by an explicit geometric tail.
No quantitative complexity bound on the selected polynomial degree L_l
is asserted. The estimate is for the sum of both known contributions.

Claim 4 (full-space strict actual pairing in either exclusion range).
Let E=ker(-Delta^D_(K\D)-k^2), T_rho w=partial_(nu_K)w|Sigma,
f=U_D|Sigma, and g_K=partial_(nu_K)U_K. Then f!=0,

    int_Sigma conjugate(f)T_rho w=0 for every w in E,
    Im int_Sigma conjugate(f)g_K=-k||F_D-F_K||_2^2<0,
    dist_(L2Sigma)(g_K,T_rho E)>=k||F_D-F_K||_2^2/||f||_2>0.

All eigenspace multiplicities and low modes are included. The bound is
for each actual fixed experiment, not uniform over k,rho,d.

Scope boundary.
The full target remains open. A conservative remaining set is

    rho_new<rho<1, k>k_new,
    k^2 Rmax^2>pi^2/(1-rho)^2+6,

inside the original curved region R. This is not replaced by a rectangle.
At rho=1 the actual diagonal collision is not excluded. No general
atomic-incidence theorem, frequency-independent exact radius theorem,
global W/DC beyond the declared range, C153 high-frequency theorem,
or broader CB/T_QN conclusion is asserted.

## proof

Part A proves claim 1 on the explicit strip. Part B sections 1-5 completes claim 2
for the ratio interval, including the strict endpoint. Part D section 4 and the
complete carried C154 energy proof give its frequency corollary. Parts C and D
section 1 prove claim 3 with the full tail. Part B section 6 proves claim 4 for
the entire eigenspace in both exclusion ranges. This proves only the stated
scoped author theorem; FIRST_UNPROVED.md records the remaining full target.


# Exact author arithmetic material supplied to this review

This code and its recorded output only check the stated rational inequalities; they do not independently prove the analytic or physical theorem. They are supplied as complete author dependencies.

```javascript
// Exact rational inequalities only. No floating-point scattering or scan.
const fs=require('fs');
const gcd=(a,b)=>b?gcd(b,a%b):a;
function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0){a=-a;b=-b}const g=gcd(a<0?-a:a,b);return {a:a/g,b:b/g}}
const add=(x,y)=>R(x.a*y.b+y.a*x.b,x.b*y.b);
const mul=(x,y)=>R(x.a*y.a,x.b*y.b);
const pow=(x,n)=>R(x.a**BigInt(n),x.b**BigInt(n));
const lt=(x,y)=>x.a*y.b<y.a*x.b;
const show=x=>`${x.a}/${x.b}`;
const r=R(25,28),c1=mul(pow(r,3),R(1,3));
const c2=add(mul(pow(r,5),R(1,3)),mul(pow(r,3),R(8,27)));
const D=mul(R(31,140),add(mul(R(12,5),c1),mul(R(4,5),c2)));
const eps=mul(R(550,273),D);
const checks={
  D0_lower:lt(pow(R(151,100),2),R(1691,735)),
  Rstrip_upper:lt(R(200,251),pow(r,2)),
  rstar_lower:lt(pow(add(mul(pow(R(39,50),2),R(2)),R(1)),2),R(5)),
  chord_relative_error:lt(eps,R(2,5)),
  root_improves_old:lt(pow(R(37234,21609),2),R(3)),
  root_upper:show(R(125,147)),
  epsilon_upper:show(eps), D_upper:show(D)
};
if(Object.values(checks).some(x=>x===false))throw new Error(JSON.stringify(checks));
fs.writeFileSync('results/c155/ROTATION_RATIONAL_CERTIFICATE.json',JSON.stringify(checks,null,2)+'\n');
process.stdout.write(JSON.stringify(checks,null,2)+'\n');

```

Recorded output:
```json
{
  "D0_lower": true,
  "Rstrip_upper": true,
  "rstar_lower": true,
  "chord_relative_error": true,
  "root_improves_old": true,
  "root_upper": "125/147",
  "epsilon_upper": "176174453125/444001678848",
  "D_upper": "640634375/3252759552"
}

```


# Frozen component 4: data/c156.refs/c152_proof.md

# Complete consumed proof for C152 review_001

Independently review claims1--5 in the statement for mathematical correctness, dependency sufficiency, novelty scope, actual physical contribution and exclusions. All carrying bodies follow IN THIS PROOF FIELD. File names and hashes are identifiers, not substitutes for those bodies. No old verdict is a premise. The high-frequency conditional proposal is not submitted.


# BEGIN COMPLETE BODY: results/c152/FIXED_PHYSICAL_FOUNDATION.md
Role: carrying_derivation

# Fixed-obstacle physical and analytic foundation

AUTHOR_RESEARCH. This reconstructs the real physical inputs used below;
it imports no C150/C151 complex field domain. The obstacle in this file
is any fixed bounded C-infinity obstacle B with connected exterior in R^3;
the application is B=K or a fixed positive dilate of K. k is positive
real unless a local complex neighborhood is explicitly mentioned.

## 1. Conventions, uniqueness, and all radiation modes

Let Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|), so
(Delta_x+k^2)Phi_k=-delta_y. The normal nu points out of B.
The total field is U_B=exp(ik delta.x)+u_B^s, with zero Dirichlet trace
and outgoing scattered field. The far-field normalization is

    u_B^s(r theta)=exp(ikr) A_B(theta;k,delta)/r+O(r^-2),
    partial_r u_B^s=ik exp(ikr) A_B/r+O(r^-2).

These expansions and their differentiated versions follow from the
outgoing Green representation on any enclosing sphere: expand its
smooth kernel for large r, uniformly with all angular derivatives.
No physical field is truncated in this argument.

For completeness the outgoing uniqueness input retains all spherical
harmonics. Outside an enclosing sphere every outgoing Helmholtz solution
has a complete expansion in h_l^(1)(kr)Y_lm(theta), obtained by projecting
the equation onto the orthonormal spherical harmonics and using the
radiation condition in each radial ODE. On spheres outside that initial
sphere the series and its derivatives converge in the required Sobolev
spaces. The nonzero outgoing leading coefficient of h_l^(1) shows that
zero complete far field forces every coefficient to be zero. Interior
analytic continuation on the connected exterior then makes the solution
zero everywhere. This is the version of Rellich's implication used here.

For zero exterior Dirichlet data Green's identity on a truncated exterior
has real volume terms. Its imaginary part, followed by the far-field
expansion, gives k||A||^2=0. The preceding all-mode argument proves
uniqueness at EVERY positive k, with no interior eigenvalue exclusion.

Interior analyticity/UCP can be seen without a boundary continuation
theorem: if (Delta+k^2)u=0, then exp(kt)u(x) is harmonic in (x,t).
Local harmonic derivative estimates give factorial bounds and hence real
analyticity. Zero Dirichlet and normal traces on a smooth surface allow
weak zero extension across that surface: integration by parts has neither
a value nor a derivative jump distribution. Interior elliptic regularity
and the same analyticity then give boundary Cauchy uniqueness.

## 2. Fixed-boundary combined-field construction

Write S_k phi=int_Gamma Phi_k phi and
D_k phi=int_Gamma partial_nu_y Phi_k phi. On Gamma the two traces are

    gamma_+ D=(1/2+K_k), gamma_- D=(-1/2+K_k),
    gamma_+ S=gamma_- S=S_k,
    partial_nu,+ S=(-1/2+K'_k),
    partial_nu,- S=(1/2+K'_k),
    partial_nu,+ D=partial_nu,- D.

Here + means the exterior side and all derivatives use the SAME nu.
The jump signs follow by comparison with the flat-plane Laplace kernel,
whose flux is -delta; the smooth Helmholtz remainder has no jump.
For a C-infinity compact surface the boundary S_k and K_k map H^s
continuously into H^(s+1), for each finite s. The specific reason is their
weak order-one singularity: in a smooth graph chart the single-layer
kernel has leading term a smooth coefficient times |t-t'|^-1 on a
two-dimensional tangent plane. The double-layer numerator
nu_y.(x-y)=O(|x-y|^2) gives the same order. Fourier transformation in
the tangent variables gives order -1 symbols; Taylor subtraction of
the smooth chart coefficients gives successively smoother remainders.
A finite partition of unity gives the stated Sobolev bound. In particular
they are compact on H^s by compact Sobolev embedding on Gamma.
These are local real layer-potential facts, not assumptions about a
continued complex density.

Fix any eta>0, independent of k, and seek

    u^s=(D_k-i eta S_k)phi,
    B(k)phi:=(1/2+K_k-i eta S_k)phi=-p|Gamma.             (F1)

B(k) is one half identity plus a compact operator on H^(1/2), hence
Fredholm of index zero. Its kernel is zero for every positive real k.
Indeed, if B(k)phi=0, compact-operator smoothing in this equation first
bootstraps phi to every Sobolev order, so the following traces are smooth.
The exterior potential v vanishes by section1. The jumps then give

    v_int=-phi, partial_nu v_int=-i eta phi=i eta v_int.

The imaginary part of the bounded-domain Green identity implies
eta int_Gamma |v_int|^2=0. Thus both Cauchy traces vanish, and UCP gives
v_int=0 and phi=0. This argument does not require invertibility of the
interior Dirichlet problem. Fredholm alternative proves invertibility
of B(k), and (F1) constructs the unique physical solution.
The same smoothing argument for smooth -p makes phi and the actual
normal derivative smooth. General H^(1/2) data give the usual local
H^1 solution and H^(-1/2) normal trace by the layer mapping bounds;
only smooth plane data are used in the subsequent derivations.

## 3. Analyticity in frequency of the COMPLETE far field

On the fixed compact Gamma, the power series for exp(ik|x-y|) and all
its k derivatives converge in the layer-operator norms just used, locally
uniformly in complex k. The leading singularity is independent of k,
and the compact source diameter bounds the remaining power-series
coefficients by C^n/n! with the corresponding finite derivative factors.
Consequently k->B(k) is operator-holomorphic. At any positive k0 its
inverse is locally holomorphic by the convergent Neumann series

    B(k)^-1 = [I+B(k0)^-1(B(k)-B(k0))]^-1 B(k0)^-1.

The boundary datum -exp(ik delta.y) is holomorphic in every H^s.
Formula (F1) therefore gives a locally holomorphic density in every
fixed Sobolev order. Its actual far field is

    A_B(theta;k,delta)
      =(1/(4pi)) int_Gamma
           [-ik theta.nu_y-i eta] exp(-ik theta.y) phi(k,y) dS_y. (F2)

This follows by expanding the same actual combined-field potential at
infinity. The map k->A_B(.;k,delta) is holomorphic into L^2(S^2), and
indeed into every fixed angular C^m space, near every positive real k0.
No assertion of one complex inverse neighborhood uniform in all k is
needed. The construction retains every observation angle and all modes.

## 4. Exact scale covariance with the original unit incident coefficient

Uniqueness applied after x=rho y gives

    U_{rho K}(x;k,delta)=U_K(x/rho;rho k,delta),
    A_{rho K}(theta;k,delta)=rho A_K(theta;rho k,delta).   (F3)

The incident plane on the right is exp(i rho k delta.(x/rho))=p(x).
The far-field factor rho comes from |x/rho|^-1 in dimension three.
This identity is valid at every positive k and each fixed rho>0.
An equality A_K(k)=rho A_K(rho k) at a single k is not an identity at
all k, nor can it be iterated with the same rho without additional data.

## Dependency boundary

Used foundational facts are the compact Sobolev embedding on a smooth
compact surface, the Fredholm alternative for identity plus compact,
Fourier characterization of local weakly singular kernels and standard
weak elliptic regularity. Their hypotheses and carrying layer arguments
are displayed here. No advanced external paper theorem or unread C151
ancestor is a premise. This file does not prove a high-frequency estimate.


# END COMPLETE BODY: results/c152/FIXED_PHYSICAL_FOUNDATION.md


# BEGIN COMPLETE BODY: results/c152/PHYSICAL_TRACE_MATCH.md
Role: carrying_derivation

# Actual physical trace interface and current block

Status: AUTHOR_RESEARCH. Correct physical datum, complete modes, no claimed
strict separation of the generic surviving block.

## Statement, hypotheses and old/new distinction

For the frozen K, D=rho K, kappa and delta, let U_K=p+u_K^s be the
unique exterior sound-soft total field and g_K=partial_nuK U_K.
Let E=H^2(Omega) intersect H_0^1(Omega) solutions of
(-Delta-kappa^2)w=0; T w=partial_nuK w on the OUTER wall.
Then

    g_K in TE iff A_D(omega;kappa,delta)=A_K(omega;kappa,delta) for all omega.

This is the old correct q_plus interface (SRC_008 and SRC_010), reconstructed
here for arbitrary multiplicity without consuming their Schur operator.
It is not a C152 novelty claim.

## Complete gluing proof and normal signs

Equal far fields imply U_D=U_K on the connected K exterior by outgoing
Rellich uniqueness. U_D is smooth across partial K, since that wall is
strictly separated from D. Therefore w=U_D|Omega has zero values on both
walls and T w=g_K. It is an element of the COMPLETE E.

Conversely suppose T w=g_K. On Omega use w and on the K exterior use U_K.
Their value traces both vanish. They glue into H^1_loc in the full D
exterior. For a test function supported there, integrate grad U.grad test
-kappa^2 U test on each side. The shell normal on partial K is nu_K;
the exterior-region normal there is -nu_K. The sum of interface terms is
(T w-g_K)test=0. The glued field is a weak Helmholtz solution across
the artificial wall; interior elliptic regularity makes it smooth there.
It is zero on partial D and equals p+outgoing outside K. Exterior
Dirichlet uniqueness identifies it with the original coefficient-one U_D.
All observation directions then have the identical complex far field.

The trace map T:E->H^{1/2}(partial K) is injective: zero value and
normal traces allow local zero extension across partial K as a weak
Helmholtz solution. Analytic UCP on the connected shell makes w=0.
The smooth traces also belong to L^2(partial K).
No inverse of a resonant interior Dirichlet operator is used.

## Complete finite-dimensional trace distance

At the exact rho_* in RESONANCE_LEDGER, take ANY complete basis phi_1,...,phi_m
of E_*. Write h_j=T phi_j, inner product <f,g>=integral conjugate(f)g.
Set G_ij=<h_i,h_j>, b_i=<h_i,g_K>. Injectivity makes G positive definite.
Orthogonal projection gives the identity

    Delta_*=||g_K||^2-b^*G^-1 b
           =dist(g_K,T_*E_*)^2 >=0.

The inequality Delta_*>0 is NOT derived from G>0. The physical task is
to prove it, or prove an exact matching including all coefficients.
No residual is defined to be its own supposedly nonzero annihilator.

## Concrete proposition frozen before the three-hour gate

For each fixed symbolic (kappa,delta) for which the fully stated survivor
set is nonempty, use its least rho_* and COMPLETE I_* and E_*.
Proposition PT*: the actual outer-obstacle datum g_K is outside T_*E_*.
An acceptable proof must construct a continuous annihilator of the ENTIRE
space with actual nonzero g_K pairing, give a rigorous positive complete
distance bound, or use an independently established equivalent physical
noncollision. A zero-distance claim must instead provide complete gluing.

This symbolic selection does not assume that an event of any prescribed
large multiplicity exists. Its existence and nonexistence cases remain
separate, and every multiplicity is retained.


# END COMPLETE BODY: results/c152/PHYSICAL_TRACE_MATCH.md


# BEGIN COMPLETE BODY: results/c152/RESONANCE_LEDGER.md
Role: carrying_derivation

# Ordered spectral event ledger

Status: AUTHOR_RESEARCH. This is a complete analytic derivation of the
preparation claims, not an independent acceptance or full trace decision.

## Fixed geometry and hypotheses

Put a(omega)=sum omega_j^4 for omega in S^2. It lies in [1/3,1].
The radial boundary R(omega) is the positive solution
a R^4+R^2=1. Thus

    r_*^2=(sqrt(5)-1)/2 <= R(omega)^2 <= R_max^2=(sqrt(21)-3)/2.

The real Hessian of P is positive definite. Its only critical point is
0, where P=-1. Thus the boundary is compact analytic, strictly convex,
and radial about 0. Each shell is connected and smoothly diffeomorphic
to S^2 x (0,1); both obstacle exteriors are connected.

Let lambda_n(rho), n>=1, be the Dirichlet spectrum of Omega_rho in
nondecreasing order, WITH multiplicity. Its form is integral |grad u|^2
on H_0^1(Omega_rho); compactness of the H_0^1 to L^2 embedding gives a
complete orthonormal eigenbasis. Smooth boundary elliptic regularity
gives operator domain H^2 intersect H_0^1. No branch simplicity is used.

## Continuity

Fix rho_0 in (0,1). In polar coordinates pull Omega_rho0 to Omega_rho by

    (r,omega) -> ( R(omega)[rho+(1-rho)(r/R(omega)-rho0)/(1-rho0)], omega).

For rho near rho0 this is a smooth diffeomorphism with Jacobian bounded
above/below and coefficients converging uniformly with their inverses.
The pulled-back energy and mass forms a_rho,b_rho obey
(1-epsilon)a_rho0<=a_rho<=(1+epsilon)a_rho0 and the analogous inequalities
for b, with epsilon->0. Applying min-max to each fixed n proves continuity
of the ORDERED eigenvalue. This does not require analytic ordered branches.

## Strict domain monotonicity, including repeated eigenvalues

For connected smooth G and proper open subdomain F with G\closure(F)
containing an open set, zero extension embeds H_0^1(F) into H_0^1(G).
Min-max gives lambda_n(G)<=lambda_n(F).
Suppose equality lambda. Let V be the span of the first n eigenfunctions
of F, extended by zero, and let L be the G spectral subspace below lambda.
Since lambda_n(G)=lambda, dim L <= n-1. Choose nonzero v in V orthogonal
to L. The F spectral expansion gives a(v,v)<=lambda ||v||^2.
The complete G expansion and orthogonality give the reverse inequality.
Equality implies that every G coefficient of v above lambda is zero.
Thus v is a G eigenfunction at lambda, but vanishes on the removed open
set. A Helmholtz solution is real analytic on the connected G; analytic
identity gives v=0, contradiction. This proves strict inequality for
every n, without discarding multiplicities.

Apply this to Omega_rho2 inside Omega_rho1 for rho2>rho1, and also to
Omega_rho inside K. Hence lambda_n(rho) is strictly increasing and
lambda_n(rho)>lambda_n(K).

## Small-hole limit

For epsilon>rho R_max choose a radial Lipschitz cutoff eta_epsilon:
zero on B_epsilon, one outside B_2epsilon, linear in between.
Then ||grad eta||_L2^2 <= C epsilon, and the support of 1-eta has
volume O(epsilon^3). On the finite span V_n of the first n K eigenfunctions,
local smoothness near 0 makes ||u||_Linfty+||grad u||_Linfty bounded by
C_n||u||_L2. Consequently

    ||eta_epsilon u-u||_H1 <= C_n sqrt(epsilon)||u||_L2

uniformly for u in V_n (after epsilon is small). The cutoff map is
injective on V_n for small epsilon, and its range lies in H_0^1(Omega_rho).
Min-max gives limsup lambda_n(rho)<=lambda_n(K). Domain monotonicity
gives the reverse bound. Take epsilon=2rho R_max as rho tends to zero.
This is the needed three-dimensional capacity estimate, not a volume argument.

## Thin-shell bound with the exact three-dimensional radial weight

First use u smooth and compactly supported in the shell. For a fixed omega,
write A=rho R(omega), B=R(omega), and v(r)=r u(r omega). Since v(A)=v(B)=0,
integration by parts gives

    integral_A^B r^2 |partial_r u|^2 dr
      = integral_A^B |v'|^2 dr,
    integral_A^B r^2 |u|^2 dr = integral_A^B |v|^2 dr.

Indeed expanding |v'-v/r|^2 leaves a cross term
-[|v|^2/r]_A^B-integral |v|^2/r^2, cancelling the last square term.
The endpoint term is zero. One-dimensional Dirichlet Poincare therefore gives

    integral r^2 |partial_r u|^2
       >= pi^2/((1-rho)^2 R(omega)^2) integral r^2 |u|^2.

Integrate in omega, use |partial_r u|<=|grad u|, and pass by H_0^1 density:

    lambda_1(rho) >= pi^2/((1-rho)^2 R_max^2) -> infinity.

This stronger estimate is valid for every rho in (0,1). In particular a
resonant rho must satisfy rho <= 1-pi/(kappa R_max); if the right side
is nonpositive there are no resonances.

## Exact finite symbolic event list and total multiplicity

Set N=N_<(K;kappa^2)=#{n:lambda_n(K)<kappa^2}. For each n<=N,
continuity, strict increase and the two limits give a UNIQUE

    rho_n in (0,1), lambda_n(rho_n)=kappa^2.

No n>N has a root, INCLUDING lambda_n(K)=kappa^2.
Define distinct events R_kappa={rho_n:1<=n<=N}. For each event rho let

    I(rho)={n<=N:rho_n=rho}, m(rho)=|I(rho)|,
    E(rho)=ker(-Delta^D_Omega_rho-kappa^2).

This is the COMPLETE eigenspace; dim_C E(rho)=m(rho).
No individual root in a Riesz cluster is identified without the equality above.
Every index is counted once, hence

    sum_{rho in R_kappa} m(rho)=N,  #R_kappa<=N.

K is inside (-r_*,r_*)^3. Cube separation and domain monotonicity give
N <= #{n in positive integers^3: pi^2 |n|^2/(4r_*^2)<kappa^2}.
This only bounds the count; it does not locate any event numerically.

## Full symmetry screening and all stabilizers

H consists of the 48 signed permutation matrices, acting by (h.f)(x)=f(h^-1 x).
For O=H delta let z be the number of zero coordinates of delta, and let
m_1,...,m_s be multiplicities of its distinct positive absolute coordinates.

    |Stab(delta)|=2^z z! product_j m_j!, q=48/|Stab(delta)|.

Up to H there are exactly these types:

| Absolute-coordinate type | stabilizer size | q |
|---|---:|---:|
| (a,0,0) | 8 | 6 |
| (a,a,0) | 4 | 12 |
| (a,b,0), a!=b>0 | 2 | 24 |
| (a,a,a) | 6 | 8 |
| (a,a,b), a!=b>0 | 2 | 24 |
| (a,b,c), all positive distinct | 1 | 48 |

The values are normalized by |delta|=1. Reflections preserve both the
scalar equation and Sommerfeld condition. Uniqueness gives
U_{D,h delta}(x)=U_{D,delta}(h^-1 x). Thus original collision implies
collision for every e in O, and w_e=U_{D,e}|Omega belongs to E.

If sum c_e w_e=0, analytic UCP on the connected D exterior gives
sum c_e exp(i kappa e.x)=O(1/|x|). On x=R omega its normalized spherical
square mean is

    sum_{e,f} c_e conjugate(c_f) sinc(kappa R|e-f|),
    sinc(t)=sin(t)/t, sinc(0)=1.

It tends to sum |c_e|^2, whereas the O(1/R) field gives limit zero.
Hence all c_e=0. The map e->w_e is an H-equivariant injection
C[O] -> E, with the full permutation representation, not just its dimension.

For each irreducible complex H representation sigma, its multiplicity in
C[O] is a_sigma=dim(sigma^Stab(delta)). A necessary event condition is
mult_sigma(E)>=a_sigma for EVERY sigma. Therefore at most floor(N/q)
events can pass even the dimension test. Accidental multiplicities remain.

## First complete unresolved block (symbolic, not asserted to exist)

Let S_1(kappa,delta) be the subset of the finite R_kappa passing all
representation inequalities above. If S_1 is empty, the corresponding
parameter pair has a full-family exclusion. If not, freeze

    rho_* = min S_1(kappa,delta),
    I_* = {n<=N:lambda_n(rho_*)=kappa^2},
    E_* = span of ALL eigenfunctions at kappa^2,
    m_* = |I_*|, T_*w=partial_nuK w.

This is an exact conditional symbolic complete block, not a claimed
numerical event or an assertion that the survivor set is nonempty.
The actual question at this block is g_K in T_*E_*.
The physical proposition being attacked is dist_L2(partial K)(g_K,T_*E_*)>0,
or an exact matching w if it is zero. No Gram-positivity shortcut is used.
A stronger two-copy physical filter is under separate investigation.

## Dependencies, limits and reproducibility

Used standard bounded smooth-domain Dirichlet form spectral theory,
min-max, interior analytic Helmholtz UCP, and physical exterior uniqueness
with its O(1/r) outgoing expansion. All problem-specific arguments are
given above; the physical interface is derived separately.
The first unpaid line after this preparation is the strict physical trace
separation (or exact matching) at the complete surviving block.
Reproduce by the displayed diffeomorphism, the finite-dimensional equality
argument, the explicit cutoff, radial integration by parts, and spherical
mean. No floating computations or spectral simplicity assumptions occur.


# END COMPLETE BODY: results/c152/RESONANCE_LEDGER.md


# BEGIN COMPLETE BODY: results/c152/ATOMIC_AND_TWO_COPY.md
Role: carrying_derivation

# Exact finite-atomic exclusion and doubled physical orbit

Status: AUTHOR_RESEARCH; independent derivation of the coordinator001 test.
The argument below avoids an unproved algebraic-to-analytic connectedness
step: it uses an explicit open family of quartic paths instead.

## 1. Finite incident exponential sums cannot vanish on this wall

Statement. If e_1,...,e_q are distinct real unit vectors, k>0, and
F(z)=sum c_j exp(i k e_j.z) vanishes on the complete real partial K,
then every c_j=0. The same holds on partial(a K) for every a>0.
No assertion about arbitrary Herglotz incident waves is needed in this
specialized proof. Historical correction: restored C143 packet007 proves
a stronger bounded-entire rigidity statement and therefore already implies
this finite-atomic conclusion. Section1 is a shorter independent proof,
not a new rigidity theorem.

Proof. Near (r_*,0,0), the implicit-function theorem solves P=0 for
z_1. Restrict F to that holomorphic graph. Its vanishing on the real
boundary patch, followed by successive one-variable identity in the
two tangential variables, makes it zero on the complex graph patch.

Let a=exp(i pi/4). Choose complex parameters b,c in a sufficiently small
open neighborhood of (a,0) such that

    |b^4+c^4+1|<1/4, |Re(b^2+c^2)|<1/4.

For t>=0 define

    z_2=t b, z_3=t c,
    z_1=sqrt((-1+sqrt(5-4t^4(b^4+c^4)-4t^2(b^2+c^2)))/2).       (A)

Choose both roots principal from t=0. The inner radical has real part
at least 5+3t^4-t^2 >=59/12>4. Its principal square root therefore
has real part >2, so the outer-root argument has positive real part.
Both roots are holomorphic near every real t>=0, and the path lies
on P=0, starts at (r_*,0,0), and stays on that continued graph branch.
The one-variable identity theorem along t gives F(z(t))=0 for all t.
Only F, an ENTIRE finite sum, is being continued here; no physical
scattered field or old Cauchy continuation is involved.

Put v_1(b,c)=(-b^4-c^4)^(1/4), the holomorphic branch near 1, and
v=(v_1,b,c). Expansion of (A) gives z(t)=t v+O(t^-1).
We can choose (b,c) in the indicated open set so the real growth rates
Re(i k e_j.v) are pairwise distinct. To check this crucial step, for a
nonzero REAL difference d=e_j-e_l consider the holomorphic function
d_1 v_1+d_2 b+d_3 c. If its imaginary part were identically zero on an
open set, it would be constant there. At (a,0), its derivatives would give

    d_3=0, d_2-d_1 a^3=0.

Since a^3 is nonreal and d_1,d_2 are real, this forces d=0, contradiction.
Thus the zero set of each rate difference has empty interior. It is
closed and real analytic locally. The complement of the finite union
is nonempty (successively intersect the open dense complements).
Fix such a parameter pair.

If any coefficient is nonzero, take among those the unique maximal
growth rate. Divide F(z(t))=0 by its exponential. Its own term is the
nonzero constant c_j; every other term tends to zero exponentially,
since z(t)=t v+O(t^-1). Contradiction.
For a scaled wall, apply the proven assertion to F(a z), with the
same distinct directions and positive frequency ak. This scaling is
only a proof of the wall lemma, not a change of the original experiment.

## 2. Actual non-scattering exclusion on finite atomic inputs

For a fixed obstacle aK, consider a finite linear combination of its
ACTUAL outgoing plane-wave scattering solutions, with distinct directions.
If its scattered far field is zero, outgoing Rellich implies that its
scattered field is zero in the connected exterior. The total combination
is then just F and has zero boundary trace. Section1 forces every
coefficient to be zero. Thus the actual scattering map is injective on
these finite atomic inputs. This statement uses linear combinations
only to test relations forced by a putative original single-wave collision.
It does not replace the prescribed incident datum by a freely chosen sum.

## 3. Unconditional independence of the doubled OUTER physical trace orbit

Let O=H delta, U_e the actual K total field for incident exp(i kappa e.x),
and g_e=partial_nuK U_e. The 2q functions

    {g_e:e in O} union {conjugate(g_e):e in O}

are complex-linearly independent.
Indeed assume sum(alpha_e g_e+beta_e conjugate(g_e))=0.
The corresponding total field combination has zero value and derivative
on partial K. Local weak zero extension and UCP give zero throughout
the real K exterior. Its nondecaying incident coefficients are
alpha_e+beta_{-e}, since -O=O. Spherical mean square, with cross terms
sinc(kappa R|e-f|), forces alpha_e+beta_{-e}=0 for every e.
The remainder is an outgoing field plus an incoming field, identically zero.
Writing its leading expansion as

    exp(i kappa R) A(omega)+exp(-i kappa R) B(omega)=O(R^-1)

and using radial sequences with exp(2i kappa R)=+1 and -1 gives A=B=0.
Outgoing Rellich applied to sum alpha_e u_e^s makes it zero. The total
sum alpha_e U_e is consequently the finite incident sum, zero on
partial K. Section1 gives alpha=0 and then beta=0.

In particular conjugate fields were used as INCOMING solutions; they
were never identified with the independent outgoing -e fields.

## 4. Equivariant doubled injection at a collision

The real Dirichlet shell operator commutes with every h in H and with
complex conjugation. Its outer normal trace intertwines the H action
and conjugation. If g_delta belongs to TE, covariance therefore puts
every g_e and every conjugate(g_e) in TE. Section3 and trace injectivity
give an H-equivariant injection

    C[H delta] direct-sum C[H delta] -> E_{rho,kappa}.             (B)

Both copies carry the usual real permutation matrices; scalar conjugation
of coefficients is not built into this complex-linear map. Therefore for
every irreducible complex sigma,

    mult_sigma(E)>=2 dim(sigma^Stab(delta)),
    dim_C E>=2q.

All stabilizers and accidental eigenvalue multiplicities remain.
The total multiplicity budget gives at most floor(N_</(2q)) events passing
even the doubled dimension test. Representation tests may remove more.
This is a strictly stronger NECESSARY CONDITION than the one-copy test.
We have not located a particular event which passes the old test but fails
this one; that stronger factual assertion is not needed or made.

## 5. Explicit sector exclusion for all radii

Let C=(-r_*,r_*)^3 and c_cube=pi^2/(4r_*^2).
Zero extension from Omega_rho into C is H-equivariant. In each complete
isotypic sector apply scalar min-max with multiplicity. The strictness
proof is exactly the finite-dimensional intersection/UCP proof in
RESONANCE_LEDGER, restricted to that sector: if equality held, a nonzero
extended vector orthogonal to lower ambient sector eigenmodes would be
an ambient eigenfunction vanishing on an open subset of C. This is
impossible. Thus every ORDERED sector eigenvalue of Omega_rho is strictly
larger than the same ordered sector eigenvalue of C.

If delta's squared coordinates are not all equal, its orbit module contains
V_even, the two-dimensional standard S3 module with coordinate sign flips
acting trivially. Explicitly, the functions
e->sum_j a_j e_j^2 for real sum a_j=0 give a nonzero S3-equivariant map
from the irreducible standard module, hence an injection.
Nonzero follows because some squared coordinates differ and permutations
place them in different positions.

Cube modes are separated products. Coordinate-flip-even modes have all
three indices positive odd integers. Up to energy19 c_cube the only index
orbits are (1,1,1), (3,1,1) and (3,3,1), at energies3,11,19 respectively.
The first is trivial. Each three-element permutation orbit at11 and19
is one trivial line plus one V_even. Hence scalar sector eigenvalues
1 and2 for V_even are11 c_cube, and3 and4 are19 c_cube.
Two copies of V_even in E require at least four scalar sector eigenvectors
at kappa^2, so

    kappa^2 >= lambda_4^{V_even}(Omega_rho)
             > lambda_4^{V_even}(C)=19 c_cube.                    (C)

If all |delta_j|=1/sqrt(3), the orbit contains the character chi of H
given by the product of coordinate signs, trivial on permutations.
The nonzero function e->e_1 e_2 e_3 realizes it.
Its cube sector consists of functions odd in all three coordinates
and symmetric under permutations, hence even positive indices.
The first symmetric product is(2,2,2), energy12 c_cube.
The next is the symmetric sum over(4,2,2), energy24 c_cube.
There are no intervening even-index orbits. The first two scalar chi
sector eigenvalues are therefore12 and24 c_cube.
Two copies of chi in E force

    kappa^2 >= lambda_2^chi(Omega_rho)>24 c_cube.                   (D)

Consequently ALL rho in(0,1) are excluded for every delta whenever
kappa^2<=19 c_cube. For diagonal directions the exclusion extends to
kappa^2<=24 c_cube. Equality is included because sector comparison is
strict. This is an explicitly declared parameter range, not a substitution
for an arbitrary original fixed kappa.

## 6. Nonempty resonant range and honest scope

The ball B_{r_*} is inside K. Its first Dirichlet eigenfunction is
sin(pi r/r_*)/r with regular value at0, and eigenvalue pi^2/r_*^2=4 c_cube.
The strict domain argument gives lambda_1(K)<4 c_cube.
Thus for EVERY kappa^2 in[4 c_cube,19 c_cube], the first shell eigenvalue
has a unique resonant radius, yet the whole family is excluded for all
delta by sections3--5. This certifies that the stated exclusion range is
not merely an empty-resonance range.
The first event alone is already incompatible with simpler tests; its
existence is not evidence of a newly eliminated old-filter survivor.

Old G003/G004 gives only real/imaginary independence for one field.
The supplied MATH-004 is the trace-source correction; MATH-005 concerns a
local toroidal family. These three statements do not contain the explicit
doubled sector bound. The subsequently restored C143 packet007 DOES
subsume the finite-atomic wall-rigidity conclusion; its full proof has now
been read. The finite atomic proof here is only a shorter specialized
derivation. The doubled equivariant injection and explicit cube-sector
consequences must be judged separately, without claiming a new general
non-scattering mechanism.
No exhaustive primary-literature novelty audit or world-first claim is made.

Outside these parameter ranges, (B) remains only a necessary condition.
The complete survivor set may be empty or nonempty; no accidental
multiplicity bound has been assumed. Full physical trace separation
still needs proof for any surviving high block.

Reproduction uses the displayed root family and maximum exponential
comparison, the spherical mean, two radiation sequences, and exact
cube product modes. No numerical search or finite-mode approximation
of a physical field occurs.


# END COMPLETE BODY: results/c152/ATOMIC_AND_TWO_COPY.md


# BEGIN COMPLETE BODY: results/c152/PHYSICAL_EXCLUSION_SMALL_RHO.md
Role: carrying_derivation

# A physical all-mode exclusion from an explicit complex quartic path

Status: AUTHOR_RESEARCH, full candidate derivation, awaiting independent review.
Historical correction after full reading of restored C143 packet002:
the physical small-source continuation method is already present there.
The present explicit path and coordinate-support bound are a rederivation
and numerical-radius increment for this homothetic family, not a new
mechanism. They do not use the unproved C151 continuation or any old
accepted complex transport.

## Statement

Let K, kappa>0, delta in S^2 and D_rho=rho K be exactly the frozen physical
objects. Define

    r_* = sqrt((sqrt(5)-1)/2), c_* = sqrt(2)/5,
    rho_0 = c_*/r_*.

For every 0<rho<=rho_0, and for every original fixed kappa and delta,
the actual outer-obstacle trace g_K is NOT in the complete shell
eigentrace space T_rho E_{rho,kappa}. No restriction on shell resonance,
multiplicity, representation, or frequency is imposed.

More concretely let

    f_rho=U_{D_rho}|partial K,
    ell_rho(h)=integral_partialK conjugate(f_rho) h dS.

Then ell_rho annihilates ALL T_rho E_{rho,kappa}, and

    Im ell_rho(g_K)
      = -kappa ||A_{D_rho}-A_K||_L2(S^2)^2 < 0.

Consequently f_rho is nonzero and

    dist_L2(g_K,T_rho E) >=
      kappa ||A_{D_rho}-A_K||_L2(S^2)^2 / ||f_rho||_L2(partial K) > 0.

The positivity is proved independently below using the explicit path.
It is not inferred from the distance formula or a residual definition.
The inner field occurs only as an annihilator test field. The membership
datum remains the actual g_K of the OUTER obstacle.

## Hypotheses and dependencies

The physical solutions are the original unit-plane-wave sound-soft
solutions with Sommerfeld radiation. Their smooth boundary normal traces,
the physical exterior Green formula, real Helmholtz UCP, outgoing Rellich
uniqueness and the far-field expansion are the standard physical framework.
The trace/gluing equivalence and normal conventions are proved in
PHYSICAL_TRACE_MATCH.md. Below the layer formula, allowed complex domain,
all root choices, polynomial estimate, infinity comparison and annihilator
are derived. No imported C150/C151 field domain or source density is used.

## 1. Actual layer formula on an explicitly paid domain

Write gamma_D=partial_nuD U_D on partial D and
Phi_k(z,S)=exp(i kappa sqrt((z-S).(z-S)))/(4pi sqrt((z-S).(z-S))).
At real exterior points the root is the positive distance.
Exterior Green representation for the scattered field, with nu_D outward
from D, is

    u_D^s = -D_k p - S_k gamma_D + S_k partial_nuD p.

The bounded-domain Green formula for the entire incident plane gives
D_k p-S_k partial_nuD p=0 outside closure(D). Thus

    U_D = p-S_k gamma_D                                      (1)

on the real exterior. This is the ACTUAL normal density, not a freely
chosen single-layer representative or a resonant density coset.

Every S in closure(D_rho) has S_1<=rho r_*.
Consider the open complex domain

    T_rho = {z=x+i y in C^3: x_1>rho r_*+sqrt(y_2^2+y_3^2)}.

For every real S in partial D, q=(z-S)^2 avoids the nonpositive real axis
on T_rho. Indeed q<=0 real would give a.y=0 and |a|<=|y| for a=x-S.
If y!=0, the maximal first component of a vector perpendicular to y
with length <=|y| is sqrt(y_2^2+y_3^2), contradicting
a_1>sqrt(y_2^2+y_3^2). If y=0 then a_1>0, also impossible.
Therefore the principal square root of q is holomorphic and nonzero
throughout T_rho. Compactness of the real source surface gives uniform
kernel bounds on every compact subset, so (1) defines a holomorphic
function there. It agrees with the physical field on the real open
half-space x_1>rho r_*. All sources, roots and plane terms are explicit.

## 2. Exact quartic path and its root labels

Choose sigma in {+1,-1} with sigma delta_2<=0 (either if delta_2=0).
For t>=0 put

    z_2(t)=sigma exp(i pi/4)t, z_3(t)=0,
    z_1(t)=sqrt( (-1+sqrt(5+4t^4-4i t^2))/2 ).             (2)

Both displayed square roots are principal, continued from positive real
values at t=0. The inner radical has positive real part; its square root
has real part at least sqrt(5+4t^4)>1. Thus the argument of the outer
root has positive real part, and both choices are analytic near every
t>=0, with z_1(0)=r_*.
Direct substitution gives

    z_1^4+z_1^2+z_2^4+z_2^2=1,

so the whole path lies on the complexified ORIGINAL quartic Q.
The sign sigma does not alter that identity.

## 3. A global exact bound putting the whole path in T_rho

Let u(t)=Re z_1(t). The principal-root formula gives

    u(t) >= sqrt( (-1+sqrt(5+4t^4))/2 ) =: b(t).

The positive b solves b^4+b^2=1+t^4. Let
a(t)=(t+2/5)/sqrt(2). Exact expansion gives

    a^4+a^2-1-t^4
      = -3t^4/4 + 2t^3/5 +37t^2/50 +58t/125 -571/625.

Use t^3<=(t^4+t^2)/2 and t<=(t^2+1)/2, valid for t>=0.
The right side is at most

    -11t^4/20 +293t^2/250 -426/625
      = -(11/20)(t^2-293/275)^2 -7871/137500 <0.          (3)

Since x^4+x^2 is strictly increasing for positive x,
b(t)>a(t). Therefore, for EVERY t>=0,

    Re z_1(t)-|Im z_2(t)| > sqrt(2)/5 = c_*.

For rho<=rho_0, c_*>=rho r_*. Hence (2) remains in the actual domain
T_rho for its ENTIRE unbounded history, including the endpoint rho=rho_0.
There is no assumed Cauchy continuation through an unpaid kernel contact.

## 4. Consequence of a hypothetical collision

If the far fields agree, Rellich gives U_D=U_K on the K exterior and
the physical U_D is zero on the complete real partial K.
Near (r_*,0,0), U_D is holomorphic by (1). The implicit-function theorem
solves Q for z_1 as a holomorphic function of (z_2,z_3) there.
Restriction of U_D to this graph vanishes for real (z_2,z_3) in an
open real rectangle. Apply the one-variable holomorphic identity theorem
successively in z_2 and z_3: its restriction vanishes on the complex
graph neighborhood. This includes (2) for small t.

Equation (1) and (2) are holomorphic near every finite t>=0. Their
composition vanishes near t=0, so the one-variable identity theorem
continued along the connected positive real t-axis gives

    U_D(z(t))=0 for all t>=0.                              (4)

This only uses the explicitly paid T_rho domain. It does not assume
connectedness of all Q, irreducibility of P, or a global continuation of U_D.

## 5. Physical infinity comparison contradicts (4)

Expanding the exact roots in (2) yields

    z_1(t)=t-(1+i)/(4t)+O(t^-3),
    z(t)=t v+O(t^-1),  v=(1,sigma exp(i pi/4),0).

Here v.v=1+i. Let s=sqrt(1+i) be principal, so Im s>0.
Uniformly for S on the compact real partial D,

    sqrt((z(t)-S)^2)=t s-(v.S)/s+O(t^-1).                 (5)

This is the same principal root as in section1: q/t^2 converges to
1+i in its cut-free neighborhood. Thus, for all large t, the kernel
is bounded in modulus by C exp(-kappa (Im s)t/2)/t.
The fixed actual gamma_D is integrable, so

    S_k gamma_D(z(t)) -> 0 exponentially.

In contrast,

    |p(z(t))|
      =exp[-kappa(delta_1 Im z_1(t)+sigma delta_2 t/sqrt(2))].

Im z_1(t)=O(t^-1) and sigma delta_2<=0. Therefore
liminf |p(z(t))|>=1, and it tends to infinity when sigma delta_2<0.
Equation (1) cannot be zero for all large t, contradicting (4).
Hence the full far fields are unequal. This argument keeps the original
fixed kappa, delta and coefficient one for BOTH obstacles.

## 6. A genuine annihilator of the complete shell trace space

Let f=U_D|partial K, qtilde=partial_nuK U_D|partial K.
For any w in the FULL E, apply Green's identity in the real shell to
w and conjugate(U_D). On the inner wall both values are zero; on the
outer wall w=0. Thus

    ell_rho(Tw)=integral_partialK conjugate(f) Tw=0.        (6)

The physical energy identity for U_D in the same shell gives
Im integral_partialK conjugate(f) qtilde=0.
Outside K, v=U_D-U_K is outgoing, with boundary trace f and derivative
qtilde-g_K. Green on a large truncated exterior, with the inner domain
normal -nu_K, and the outgoing far-field expansion give

    Im integral_partialK conjugate(f)(qtilde-g_K)
       =kappa integral_S2 |A_D-A_K|^2.

Subtracting gives the stated imaginary pairing, strictly negative by
sections2--5. This supplies nonzero pairing with the ACTUAL g_K.
Since ell has L^2 operator norm ||f|| and annihilates TE, Cauchy--Schwarz
gives the strict distance estimate in the statement. This covers every
mode and every multiplicity and does not compute with a truncated basis.

## Scope, first unpaid line and reproduction

The scoped claim excludes the entire radius interval (0,rho_0] for
every kappa and delta, including ALL resonant blocks in that interval.
It does not exclude rho>rho_0, solve arbitrary-k P152 for all radii,
or prove general T_QN/CB. No old Xi interval or C0!=0 theorem is changed.

The exact remaining block is the first full event with rho>rho_0 passing
the applicable representation filters, if that set is nonempty.
Its first unpaid proposition is nonzero actual physical annihilator
pairing (or exact matching) for that COMPLETE block.

Reproduction: substitute (2) into P; verify polynomial expansion (3);
check the two elementary square inequalities; check principal roots and
the uniform expansion (5); then apply the two real Green identities with
the displayed normals. No floating scan, auxiliary illumination, arbitrary
density, spectral simplicity, or free complex loading appears.


# END COMPLETE BODY: results/c152/PHYSICAL_EXCLUSION_SMALL_RHO.md


# BEGIN COMPLETE BODY: results/c152/JOINT_COLLISION_FINITENESS.md
Role: carrying_derivation

# Actual physical collisions are locally finite in the joint parameters

AUTHOR_RESEARCH. Complete candidate proof for fixed delta, independently
testing coordinator005/006. This is not a pointwise answer at an isolated
surviving resonance and is not an accepted result.

## Statement

For the original quartic K and a fixed delta in S^2 define

    C_delta = {(rho,k):0<rho<1, k>0,
               g_K(k,delta) in T_rho E_{rho,k}}.

For every 0<k_-<=k_+<infinity, the set

    C_delta intersect ((0,1) x [k_-,k_+])

is FINITE. The statement includes every multiplicity and every observation
direction. In particular no continuous collision branch exists; all but
finitely many frequencies in each compact positive band exclude the entire
rho family. No assertion says that the finite exceptional set is nonempty,
explicitly located, or already eliminated.

## Dependencies

1. Full physical gluing equivalence in PHYSICAL_TRACE_MATCH.md.
2. The complete ordered spectral construction, small-hole limit and
   thin-shell bound in RESONANCE_LEDGER.md.
3. The independently derived all-frequency physical exclusion for
   0<rho<=rho_0=sqrt(2)/(5r_*) in PHYSICAL_EXCLUSION_SMALL_RHO.md.
   C143 packet002 is its method provenance; no inherited verdict is used.
4. The fixed-K real-analytic complete far field, reconstructed in
   FIXED_PHYSICAL_FOUNDATION.md.

Every carrying proof body will be supplied inside the frozen review proof.
The spectral branch argument needed beyond those bodies is given next.

## 1. Complete local analytic spectral branches

Fix a in (0,1) and use the radial diffeomorphism F_rho from Omega_a to
Omega_rho displayed in RESONANCE_LEDGER. Its coefficients and all spatial
derivatives are real analytic in rho near a; its Jacobian J_rho is positive
and bounded away from zero there. The unitary identification

    (V_rho u)(x)=J_rho(x)^(1/2) u(F_rho(x))

pulls -Delta^D_Omega_rho to a real self-adjoint operator L(rho) on the
fixed L^2(Omega_a). Its common domain is H^2 intersect H_0^1, because
F_rho and its inverse are smooth boundary diffeomorphisms and the
Dirichlet Laplacian has that domain on a smooth bounded shell.
As a map from this domain with its H^2 norm to L^2, L(rho) is analytic.
It has compact resolvent.

Here the standard smooth-domain H^2 estimate has its exact usual
hypotheses: a strongly elliptic second-order divergence operator with
smooth coefficients, homogeneous Dirichlet boundary, and L^2 right side
on a bounded smooth domain. It gives ||u||H2<=C(||Lu||2+||u||2).
It follows locally by tangential difference quotients in flattened
boundary charts and solving the equation for the second normal
derivative, whose ellipticity coefficient is bounded below; interior
difference quotients handle interior charts. A finite partition of unity
absorbs first derivative terms. This applies uniformly for rho near a.

If z is in the resolvent of L(a), factor L(rho)-z through L(a)-z.
The difference composed with (L(a)-z)^-1 tends to zero in L^2 operator
norm. The Neumann series therefore proves analytic resolvent dependence.
For a contour enclosing any finite isolated cluster of L(a), the Riesz
projection is analytic, finite rank, and maps analytically into H^2.
For real rho it is a real orthogonal projection. Project a real basis
of its range at a and multiply by the inverse square root of its analytic
Gram matrix. This produces a real analytic orthonormal frame of the
ENTIRE cluster. The operator restricted to that frame is a real symmetric
analytic finite matrix.

For clarity the local diagonalization fact for such a matrix does not
need a simplicity premise. It follows by induction on its dimension.
If the matrix at a has distinct eigenvalue groups, analytic Riesz
projections and the preceding Gram construction split it into smaller
analytic symmetric blocks. If it is scalar at a, subtract its analytic
scalar trace/dimension. If the remainder is identically zero, any fixed
frame suffices. Otherwise divide by the first nonzero power of rho-a.
The resulting analytic symmetric matrix has nonscalar value at a, so
it splits into strictly smaller blocks. Induction diagonalizes them.
Multiplying back and restoring the scalar term gives analytic eigenvalues
and a complete analytic orthonormal eigenbasis locally, including all
crossings and all repeated eigenvalues.

Thus every local resonance near any fixed positive (rho,k) is on one
of finitely many curves k=sqrt(lambda_j(rho)). These are analytic
BRANCHES, not a false claim that globally ordered eigenvalues are analytic.

## 2. Positive Hadamard matrix, including multiplicity

Let w(rho) be a normalized analytic eigenfunction branch in the physical
shell, obtained by the preceding pullback. Differentiating in the
Eulerian sense gives

    (-Delta-lambda) dot w=lambda' w,
    dot w=-(V.nu_Omega) partial_nuOmega w on the boundary.

The outer wall is fixed. The velocity of x in the inner wall is V=x/rho,
and its outward SHELL normal is -nu_D. Green's identity between dot w
and w (or their complex conjugates for a complex frame) yields

    lambda'(rho)
      =int_partial(rho K) (x.nu_D/rho) |partial_nuD w|^2 dS.  (J1)

The sign is positive. K is strictly star-shaped and x.nu_D/rho>0
everywhere on this compact wall. If the integral vanished, w and its
normal derivative would vanish there. Weak zero extension and UCP
would imply w=0, contradicting normalization. Hence lambda'>0.

At a multiple eigenvalue the full Hermitian form

    Q(w,v)=int_partial(rho K) (x.nu_D/rho)
                      partial_nuD w conjugate(partial_nuD v) dS

is positive definite on the COMPLETE eigenspace by the same argument.
The derivatives of analytic branches are the diagonal values in a frame
diagonalizing this first variation, so none is lost or made zero by a
crossing. Equation (J1) was derived for each analytic branch directly;
no generic multiplicity assumption enters.

## 3. Continuing a branch to a fixed smaller positive rho

Take any local branch through (b,lambda_b), with b>rho_0, and fix
a_0=rho_0/2. Continue it left wherever possible using section1.
By (J1) its eigenvalue remains at most a fixed finite M and at least
lambda_1(K)>0. Only finitely many ordered indices can occur below M:
lambda_n(Omega_rho)>lambda_n(K) and the latter tend to infinity.

Suppose maximal continuation stopped at some c in [a_0,b). Monotonicity
gives a finite limiting eigenvalue lambda_c as rho decreases to c.
Continuity of the finitely many relevant ordered eigenvalues implies
that lambda_c belongs to the spectrum at c. A neighborhood of that
finite cluster has a complete list of analytic branches across c by
section1. Distinct analytic functions in this finite list either agree
identically near c or have no intersections on a sufficiently small
punctured one-sided interval next to c: zeros of their nonzero analytic
differences cannot accumulate at c. On that interval the continued branch
must therefore agree with one of those local analytic branches, throughout
the interval. It extends across c, a contradiction.

The same argument at a_0 extends to a neighborhood of that endpoint.
Hence each branch can be continued real analytically along an interval
containing [a_0,b]. Choices among identical branches do not alter lambda
or the residual used next. There is no assumption of a global ordered
analytic labelling and no uncontrolled passage through infinitely many
crossings accumulating at an interior endpoint.

## 4. Actual full physical residual and nonidentity

Along such a branch put k(rho)=sqrt(lambda(rho)) and define, in L^2(S^2),

    R(rho)=rho A_K(.;rho k(rho),delta)-A_K(.;k(rho),delta).   (J2)

This is exactly A_(rho K)-A_K by physical scale covariance. It uses the
ONE fixed obstacle K and the SAME prescribed direction and unit incident
coefficient at each point. The fixed-K frequency analyticity makes R
real analytic into L^2 locally along the entire continued branch.
Both frequency arguments stay positive. No analytic inverse for an
uncontrolled class of moving obstacles is assumed.

If R vanished on a nonempty open subinterval, the Banach-valued analytic
identity theorem would propagate zero along the continued branch to a_0.
That theorem follows simply by applying continuous linear functionals,
using the scalar identity theorem, and separating points of L^2.
At a_0 the independent small-radius physical theorem forbids exact far
field equality at EVERY positive frequency, including k(a_0).
This contradiction proves that R is not identically zero on any local
resonance branch.

The argument continues a HYPOTHETICAL INTERVAL of equalities by an analytic
identity theorem. It does not continue or iterate one isolated-frequency
equality, differentiate a zero equality away from its actual parameter,
or replace the physical residual by arbitrary spectral coefficients.

## 5. Isolated zeros and compactness

A nonidentically zero real analytic map from an interval to L^2 has
isolated zeros. At any zero, unless all Taylor coefficients vanish,
there is a first nonzero vector coefficient v_m, and
R(t)=(t-t0)^m(v_m+O(t-t0)) in norm. The factor in parentheses stays
nonzero nearby. If all coefficients vanished, identity would give the
already excluded identically-zero case.

Every collision is a shell resonance by gluing. In a neighborhood of
each positive pair, only finitely many complete local spectral branches
can meet a bounded frequency interval, by section1 and the finite
ordered-index bound. Each branch has isolated physical zeros by sections
3--4, even at a repeated eigenvalue. Thus C_delta is locally finite in
(0,1)x(0,infinity).

Finally the small-radius theorem and the thin-shell bound place every
collision in the band [k_-,k_+] inside the compact rectangle

    [rho_0, 1-pi/(k_+ R_max)] x [k_-,k_+].               (J3)

If the right rho endpoint is <=rho_0 the set is empty. Otherwise this
rectangle lies strictly inside the open parameter domain. A locally
finite set has finite intersection with a compact set: finitely many
neighborhoods each meeting it in finitely many points cover the rectangle.
This proves the statement.

## Scope, novelty and first unpaid proposition

This is an actual complete-physical residual result: it rules out a
continuous family of collisions and excludes the entire rho family for
all but finitely many frequencies in each fixed compact positive band.
It does not compute the exceptional frequencies, rule out one isolated
pair, or solve arbitrary fixed-k C152.

The analytic isolation principle is classical. Coordinator006's discussion
of Liu arXiv:2408.10132 concerns a fixed pair of obstacles before an
almost-sure assertion and is only a quantifier diagnostic, not a theorem
used here. No worldwide novelty claim is made.

The first unpaid main-target proposition remains strict nonzero pairing
of the actual annihilator with g_K at the first complete surviving
isolated block, or exact matching with full physical gluing if it vanishes.
No high-frequency theorem is used in this proof.


# END COMPLETE BODY: results/c152/JOINT_COLLISION_FINITENESS.md


# BEGIN COMPLETE BODY: data/c152.refs/C143_PROOF_002.md
Role: provenance_only

# Actual competitor sources: original-branch exclusion and first contact

Author proof for STATEMENT_PACKET_002.md. No independent acceptance.
All pairings below are bilinear; complex dots are bilinear and ||.|| is
Hermitian. Norms of actual real data are not complex continuation inputs.

## 1. Fixed physical foundation and both sources

The sole imported local physical theorem is local-C048, Appendix F section
2, in data/c143.refs/C048_P.md, lines 1-46, read in full. Its used statement:
for a fixed smooth bounded obstacle with connected exterior and fixed real
kappa>0, the outgoing exterior Dirichlet problem has a unique solution for
each H^(1/2) boundary datum, bounded in H1 on a fixed enclosing annulus,
with bounded H^(-1/2) normal trace. Smooth data have smooth traces; the
actual differentiated far-field expansion and the Rellich implication hold.
No interior nonresonance or uniform inverse over changing obstacles is
required. The complete fixed source and exact binding are in the dependency
packet. Its proof uses the entire outgoing spherical DtN and positive
imaginary flux in every mode, not a frequency exclusion.

Normalize the physical field by

    y=O^T(x-c)/a, kappa=ka, delta=O^T d,
    u_D(y)=exp(-ik d.c)U_D(c+aOy), p(y)=exp(i kappa delta.y).

Let Gamma_D=partial D in these coordinates, nu point into its own connected
exterior G_D, gamma=partial_nu u_D, s=u_D-p and t=gamma-partial_nu p.
For real exterior points define Phi_+=exp(i kappa r)/(4pi r),
S_+g=<g,Phi_+> and D_+f=integral f partial_nu_v Phi_+. The convention is
(Delta+kappa^2)Phi_+=-delta. Exterior Green identity with the actual outgoing
asymptotics gives the COMPLETE formula

    s=D_+(-p)-S_+t=-D_+p-S_+gamma+S_+(partial_nu p).       (1.1)

The entire plane solves Helmholtz on all of D, whatever its shape. Bounded
domain Green identity therefore gives

    D_+p-S_+(partial_nu p)=0 outside closure(D),
    D_+p-S_+(partial_nu p)=-p inside D.                  (1.2)

The exterior line alone yields

    u_D=p-S_+gamma on G_D.                              (1.3)

It is an identity of physical exterior germs. Its piecewise interior
evaluation is not used as continuation. On any continuation chain common
to the two full source terms, (1.2)'s exterior zero identity continues as
zero. Thus using (1.3) on such a chain retains the compensation in (1.1).

Define the FULL reflected initial germ u_D^sharp(y)=conjugate(u_D(conjugate y))
near a real exterior point. Since sources are real and the initial distance
is positive,

    u_D^sharp=p^- - S_- bar(gamma),  p^-=exp(-i kappa delta.y),
    Phi_-=exp(-i kappa r)/(4pi r).                       (1.4)

This is a reflection of the actual germ, not a second illumination. The
incoming bounded-plane identity has the same signs as (1.2).

For the fixed D let N_D=||gamma||H^(-1/2)(Gamma_D). With compatible surface
Sobolev norms, the actual outgoing DtN gives

    N_D<=sqrt(area(Gamma_D))[kappa+C_nu,D sqrt(1+kappa^2)]. (1.5)

Here C_nu,D is paid by the fixed positive real problem in C048: an annular
form bound C_b, fixed collar lift C_E and its inverse bound 1/beta give
C_nu,D<=C_b C_E^2(1+C_b/beta). These are fixed real-problem inputs. The
existence of a finite bound, not a numerical value or uniform class bound,
is all that the contradiction uses. Radii below are paid separately by
explicit source geometry.

## 2. Two actual wall parameters and the escape germ

The real quartic has Hessian diag(2+12y_i^2)>0. Each ray crosses it once,
rho<=|y|<1 on its boundary, and rho^2+rho^4=1. In particular rho>3/4.
For the central theorem closure(D) is strictly inside K, hence G_K is a
connected subset of G_D. Equal far fields and Rellich identify the actual
fields on G_K. Since u_D is defined in a full real neighborhood of Gamma_K,
its trace is zero on that entire wall. For the broader theorem the stipulated
visible collar gives precisely the same conclusion on V, with no assertion
in a hidden common-fluid component.

Constant-coefficient interior Helmholtz solutions are real analytic: the
function exp(kappa t)u(y) is harmonic in one extra real variable, and the
harmonic mean-value derivative estimates yield factorial derivative bounds.
Thus u_D has a full holomorphic germ near the real fluid point b. This is
INTERIOR regularity of D's actual field. No analytic boundary regularity of
D or of the reference's normal quotient is being used.

First take Q=I, b=rho e1. Since P_1(b)>0, the implicit theorem writes the
complex quartic as y1=g(s,t) for independent complex s=y2,t=y3 near zero.
Both u_D(g(s,t),s,t) and u_D^sharp(g(s,t),s,t) vanish for all small real s,t.
The one-variable identity theorem in s, and then in t, gives vanishing on
the FULL two-variable complex wall germ. A scalar curve identity alone
would not justify this step.

For

    f(z)=(1-z^2-z^4)/(2z^4), Lambda^4=f(z),
    Y(z)=z(1,Lambda(z),i Lambda(z)),                     (2.1)

direct substitution gives P(Y)=0 and Y.Y=z^2. At (z,lambda)=(rho,0), the
equation z^2+z^4(1+2lambda^4)=1 has nonzero z derivative. Hence it gives
z=zeta(lambda); the resulting curve lies in the full wall germ. This pays
the attachment at the apparent fourth-root endpoint.

The only zeros of f are +/-rho and +/-i eta, eta^2=(1+sqrt(5))/2; its only
pole is zero. A logarithm on Re z>rho defines Lambda there, chosen on the
positive ray as Lambda=exp(i pi/4)L, L=(-f)^(1/4)>0. It attaches to the
preceding wall germ. On this ray

    L^4=1/2+1/(2z^2)-1/(2z^4)<=5/8,
    omega=Y/z,
    ||omega||^2=1+2L^2<(13/8)^2,
    ||Re omega||^2=1+L^2<(27/20)^2.                     (2.2)

The maximum 5/8 follows by differentiation, at z=sqrt(2). The last two
strict rational bounds follow by squaring positive quantities. Also
Y=R+iI has R.I=0, R=z(1,L/sqrt(2),-L/sqrt(2)) and
I=z(0,L/sqrt(2),L/sqrt(2)). A signed coordinate permutation preserves all
these norms, P, and the argument with b=Q rho e1. The original incident
phase is retained; no restriction on delta is used.

## 3. Central competitors: a full principal-root tube

Assume closure(D) is contained in B_(3/10)(0). Put r0=3/10. Every real source
v in Gamma_D satisfies |v|<=r0. For the target center Y(z), |R|>=z>rho>r0.
Minimizing |v-R|^2 over the closed real source ball gives exactly

    Re q_v(Y)=z^2-2R.v+|v|^2
       >=z^2-2r0|R|+r0^2,
    q_v(y)=(y-v).(y-v).                               (3.1)

This is not an invalid replacement of |v|^2 by r0^2; it is the minimum of
the WHOLE quadratic over the ball, attained in the direction of R.
Write t=r0/z<2/5. By (2.2),

    Re q_v(Y)/z^2>=1-(27/10)t+t^2>=2/25.              (3.2)

The quadratic decreases on [0,2/5]. For every full complex displacement
||h||<z/100,

    |q_v(Y+h)-q_v(Y)|
       <=2||Y-v||||h||+||h||^2
       <[2(13/8+2/5)/100+1/10000]z^2
       =(203/5000)z^2.

It follows that, on every THREE-dimensional complex ball B(Y(z),z/100),

    Re q_v> (197/5000)z^2,
    m z<|sqrt(q_v)|<M z,
    m=sqrt(197/5000), M=407/200.                       (3.3)

The upper bound uses ||Y+h-v||<(13/8+1/100+2/5)z=M z.
The principal square root is holomorphic for Re q>0, jointly smooth in the
actual real source, and compatible on ALL overlaps. In this particular
tube it is a single-valued function on the geometric union, because one
global principal-root choice is available. This is a proved additional
feature of (3.3), not the convention for an arbitrary chain or packet 001's
nontrivial loop. The conjugate tube obeys the same bound. The union contains
b for centers sufficiently near rho and the root there is the positive
physical distance for every source.

For clarity, the tube has an actual transverse norm bound as well. On a
compact segment rho<z<=Z, set r_*=m rho, R_*=M Z and

    C0=exp(kappa R_*)/(4pi r_*),
    C1=C0(kappa+1/r_*)R_*/r_*.

Then |Phi_+/-|<=C0 and ||grad_v Phi_+/-||<=C1. The source H^(1/2) norm is
at most sqrt(area(Gamma_D))sqrt(C0^2+C1^2). By (1.5) this pays the norm of
the actual source integral, and

    |u_D|, |u_D^sharp|
      <=exp(327 kappa Z/200)+N_D sqrt(area(Gamma_D))sqrt(C0^2+C1^2). (3.4)

The plane bound uses ||Im(Y+h)||<327z/200. At each center, a polydisk of
radius z/(200sqrt(3)) lies in its ball, so Cauchy bounds give all transverse
derivatives, with factor alpha!(200sqrt(3)/z)^|alpha|. Uniform source C1
bounds justify holomorphy and differentiation under the actual dual pairing.
No continuation of a density, no analytic source cutoff, and no uniform
inverse over D are postulated.

Equations (1.3)-(1.4) now define the continuation of the INITIAL physical
germs on the tube. Their restrictions to Y vanish near the start by section
2. Holomorphic identity on overlapping neighborhoods of each real z>rho
propagates both zero identities along the entire positive ray. An all-Q
angular product domain is neither defined nor used.

## 4. The paid tail and the central contradiction

Here and for the broader theorem choose R_D=max(1,sup_(Gamma_D)|v|).
For z>48R_D and ||omega||<=2, omega.omega=1, put

    h0^2=1-2omega.v/z+|v|^2/z^2,  h0 near 1,
    psi=z(h0-1)=(-2omega.v+|v|^2/z)/(h0+1).

Then |h0^2-1|<=193/2304, |h0|>1/2, |h0+1|>=1 and |psi|<5R_D.
For each sign,

    z exp(-/+i kappa z)Phi_+/-=exp(+/-i kappa psi)/(4pi h0).

The source derivatives satisfy ||grad_v psi||<5 and ||grad_v h0||<5/z.
Thus the normalized kernels have C1 source bounds

    C_tail=exp(5kappa R_D)/(2pi),
    ||grad_v K_+/-||<=C_tail(5kappa+1).

With

    B_D=N_D sqrt(area(Gamma_D)) C_tail sqrt(1+(5kappa+1)^2),

we obtain

    |S_+/-gamma(z omega)|, |S_+/-bar(gamma)(z omega)|<=B_D/z. (4.1)

The equal norm of gamma and its conjugate is used; z is real, so the
removed phases have modulus one. These are complete source integrals.
For the central tube its principal root equals z h0 on the tail, since
both are the principal root with positive real part. The two zero equations
are consequently p=S_+gamma and p^-=S_-bar(gamma). Multiplication yields

    1=|p(Y)p^-(Y)|<=B_D^2/z^2,

impossible for z>max(48R_D,B_D). This proves T_central_Q1 at every positive
kappa, including every interior resonance. Scaling back gives exactly the
physical ball stated in the theorem and the original coefficient-one plane.

## 5. Absence of source incidence would suffice for a visible competitor

Now drop the central-ball hypothesis. Retain the visible real patch at b,
and suppose for contradiction that q_v(QY(z))!=0 for every z>rho and every
actual source v in Gamma_D. At z=rho the positive real distances are also
nonzero, since b lies in the open fluid G_D. Compactness and continuity give
a positive initial gap and a physical holomorphic source germ at b.

For any compact parameter interval I contained in (rho,infinity), define
the CONCRETE geometric quantities

    eta_I=min_(z in I,v in Gamma_D)|q_v(QY(z))|>0,
    M_I=max_(z in I,v in Gamma_D)||QY(z)-v||,
    r_I=min(1,eta_I/[4(M_I+1)]).

On each ball of radius r_I about this segment, variation of q is bounded
by (2M_I+1)r_I<=eta_I/2. Thus |q|>=eta_I/2 and |sqrt(q)|>=sqrt(eta_I/2).
A finite chain of overlapping such balls transports the initially positive
root, smoothly in v, and both full field germs. Local square roots on each
ball exist because it is simply connected and q has no zero. Their signs
on overlaps are fixed by the preceding germ and vary continuously in v.
The initial global source root trivializes this choice along the interval.

These are explicit conditional geometric radii, not hidden analytic norms.
Putting r_*=sqrt(eta_I/2), R_*=M_I+1 in the kernel bounds of section 3,
and using (1.5), gives a finite actual full-germ norm on every compact
segment. The statement is about compatible germs along the path. If a
projected ball is revisited, its continued germ need not equal its earlier
germ. No geometric-union single-valuedness is inferred.

The two-variable initial zero identities from section 2 therefore propagate
along this chain. On the large positive tail compare the transported root
r(z,v) with the standard root z h0 of section 4. The quotient is in {+1,-1}
and is continuous in (z,v). Because the CB wall Gamma_D is connected and
the tail interval is connected, it is one constant sigma. It follows that

    u_D^path=p-sigma S_sigma gamma,
    (u_D^sharp)^path=p^- -sigma S_(-sigma)bar(gamma).    (5.1)

This accounts for the denominator sign as well as the exponential sign.
For sigma=-1 the outgoing kernel returns as -Phi_-, exactly as in packet
001; it is not an outgoing physical germ on the tail, but (4.1) bounds it.
Both expressions in (5.1) are zero. Their product and (4.1) again imply
1<=B_D^2/z^2. This is a contradiction for either sigma. Thus a finite real
source incidence is NECESSARY under the stated visibility hypothesis.

The proof does not identify incidence with a singularity. It proves that
a hypothetical absence of all incidence would be strong enough to force
an impossible original-branch zero continuation with its actual sources.

## 6. The first contact is a real-cycle tangency

There is a source-free interval immediately after rho, since b is a real
fluid point at positive distance from Gamma_D. There are no incidences
for z>48R_D by the estimate for h0 in section 4. The nonempty incidence
parameter set is closed in the remaining compact interval, so its minimum
z_*>rho is attained at a source v_*.

Write QY(z_*)=R+iI. Then I!=0, R.I=0 and incidence says

    |v_*-R|^2=|I|^2, (v_*-R).I=0.                    (6.1)

Use a smooth real chart on Gamma_D and define F=(Re q,Im q). If its source
derivative were invertible at (z_*,v_*), the real implicit function theorem
would give a source zero for nearby z BOTH before and after z_*, contradicting
minimality. Thus its rank is less than two. Rank zero is impossible: the
two ambient source gradients 2(v_*-R) and -2I are nonzero orthogonal vectors
and cannot both be normal to the same real two-dimensional tangent plane.
The rank is exactly one. A nonzero real linear combination of v_*-R and I
is normal to the source wall. Equivalently,

    nu_D(v_*).[(v_*-R) cross I]=0.                    (6.2)

This is only real-cycle tangency. The complex-linear differential of q on
the complexified REAL tangent plane is nonzero: otherwise both real and
imaginary parts of Y-v would be parallel to the same real normal, contrary
to (6.1). This linear-algebra statement makes no claim that smooth D has
been holomorphically complexified. It certainly does not identify chi(Y)
with a source characteristic condition.

For Q=I the incidence equations reduce explicitly to

    v2+v3=0, v=(x,t,-t),
    (x-z)^2+2(t-zL/sqrt(2))^2=z^2 L^2.

There is no quartic equation on v here: these are the ACTUAL competitor's
sources, which lie on Gamma_D. Imposing P(v)=0 would change the object.

## 7. Hostile tests, dependency boundary and first open arrow

The central result does not assume D contains the origin. The quadratic
minimum in (3.1) uses the whole real ball, so cavities of that source set,
arbitrary smooth shape, and all directions delta are covered. The field
is continued using D's actual density and full plane-source compensation.
Analyticity at the starting wall is interior analyticity of u_D, fully
paid by b in G_D; it is not an analytic-boundary theorem for u_K or D.

The contact necessity is not, by itself, the missing specifically sound-soft
argument. A compact representation surface with BOTH actual trace terms
also has a bounded-angle O(1/z) tail whenever a full nonincident source
chain is paid. A hypothetical absence theorem for every smaller interior
representation surface would therefore contradict the analytic-collar
hostile test once its regularity premise is paid. We assert no such absence
theorem. The actual zero trace on D justifies (1.3), but the remaining
source-period problem must use more than this geometric contact necessity.

For an arbitrary equal-data pair the required visible patch may fail.
In particular the theorem cannot be applied to D=K: b is then on the actual
source wall, not in G_D, and diagonal incidence is present at the start.
For closure(D) contained in K, visibility is paid, but source incidences
can occur. No deformation within an arbitrarily small collar is asserted
to remove them. Rank-one first contact is not a nondegenerate fold theorem,
and no actual branch singularity follows from it. Additional period data
or cancellation may matter.

Only C048 Appendix F is imported as a physical theorem. The coordinator's
central note supplied the proposed estimate, which sections 2-4 derive and
check independently. The source-incidence and primary-source-screen notes
are diagnostic context, not imported analytic-continuation theorems. All
new carrying reasoning is displayed here; no unarchived regularity source,
Fredholm determinant expansion, geometry scan or symbolic computation is
required. No global literature novelty is asserted.

The first open arrow for arbitrary CB is now concrete: continue or otherwise
control the ACTUAL physical germ through its required real-source incidences
while also paying visibility when the reference wall is hidden. Neither
step is supplied here. T_Q1 and general CB remain UNRESOLVED.

# theorem T_central_Q1 and T_visible_source_contact

## statement

The two intermediate statements are exactly STATEMENT_PACKET_002.md.
They restrict the scope of these results explicitly and do not alter T_Q1.

## proof

Sections 1-4 prove the central exclusion. Sections 1-2 and 4-6 prove the
necessary source contact and its first-contact condition. Section 7 records
the limitations. Independent review is a coordinator-owned later gate.


# END COMPLETE BODY: data/c152.refs/C143_PROOF_002.md


# BEGIN COMPLETE BODY: data/c152.refs/C143_DEPENDENCIES_002.md
Role: provenance_only

# C143 packet 002 dependency boundary

Review target: T_central_Q1, with the explicitly conditional
T_visible_source_contact and its first-contact condition. CHECKPOINT;
independent acceptance absent. T_Q1 and general CB remain UNRESOLVED.

## Carrying sources

1. STATEMENT_PACKET_002.md and PROOF_PACKET_002.md, complete. The proof
   includes both source terms, their exact plane compensation, full source
   bounds and actual sharp, the two-parameter wall identity, principal tube,
   complete two-sign tail, and all first-contact arguments. No assertion
   from packet 001 is needed as an unproved premise.
2. local-C048, theorem_id=Appendix F section 2, arXiv_id=not applicable:
   data/c143.refs/C048_P.md, lines 1-46, the complete carrying Appendix F.
   Fixed ref 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848; upstream path
   research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/P.md.
   Whole-file SHA-256
   869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd.
   Full used theorem: a fixed smooth bounded obstacle with connected
   exterior has a uniquely solvable outgoing exterior Dirichlet problem
   at each fixed real kappa>0, for arbitrary H^(1/2) data; the annular H1
   solution and H^(-1/2) normal trace are bounded, smooth data give smooth
   traces, differentiated radiation asymptotics hold, and a zero full far
   field forces a zero outgoing field. Interior resonances are allowed.
   The Appendix's complete outgoing DtN/flux/regularity proof was read.

The elementary interior-analyticity argument is given in the proof. The
implicit and identity theorems, square-root lifting on nonzero balls,
Sobolev duality, and compactness are applied with their hypotheses displayed.
No analytic-boundary theorem is used: the starting point is in D's actual
OPEN fluid. In particular no excluded quotient-pole supplement is restored.

## Context and provenance, not imported theorems

COORDINATOR_CENTRAL_COMPETITOR_003.md proposed the central-ball estimate.
The full candidate was read and each numerical/geometric step was checked
in PROOF_PACKET_002.md. The theorem is not claimed globally first.

COORDINATOR_SOURCE_BOUNDARY_004.md was read before freezing this packet.
Its warning is retained: smaller representation surfaces need not avoid
incidence; a two-trace representation surface is not a physical zero wall.
The necessary-contact theorem does not overcome that distinction and is
not relabeled uniqueness. Even a general compact two-trace representation,
if it has the same initial zero germ and an incidence-free path, has an
O(1/z) two-sign tail; therefore the contact condition alone cannot supply
the specifically sound-soft step still missing for the general problem.

COORDINATOR_SOURCE_GEOMETRY_001.md and
COORDINATOR_PRIMARY_SOURCE_SCREEN_002.md are diagnostics only. No unexamined
Fredholm determinant formula, common-cycle bound or cycle surgery is used.
No download refusal or native retrieval refusal was retried.

The C142 extension's exact accepted scope remains the product-continuation
obstruction and conditional criterion already logged for packet 001. Its
escape curve is rederived here, not imported with a continuation premise.
Packet 001 is an immutable earlier intermediate, not acceptance for this one.

## Evidence, limits and exact remaining arrow

The rational arithmetic and analytic estimates are displayed in full; no
new computation or geometry search was executed for this packet. The actual
real trace norm comes from the fixed positive problem, while the central
radius is explicitly z/100 and the source gap is 197z^2/5000. For the contact
theorem the conditional radius uses only the actual geometric minimum eta_I,
not an unknown analytic norm. No uniform inverse over all D is asserted.

The central result excludes a genuine class of original-branch competitors
at every kappa, without demanding return preservation. The contact result
is a necessary geometric condition under paid visibility, not a sufficient
condition for physical singularity or nonuniqueness. The first contact is
rank one, but nondegeneracy, a residue, and the actual continued source period
have not been proved.

First open arrow: control actual incidences (or exploit the physical zero
trace in another way), together with hidden reference-wall accessibility,
to exclude EVERY distinct complete original-branch zero wall. This packet
does not prove that arrow. Coordinator-owned independent review is required
before any accepted label; at most one review may be in flight.


# END COMPLETE BODY: data/c152.refs/C143_DEPENDENCIES_002.md


# BEGIN COMPLETE BODY: data/c152.refs/C143_PROOF_007.md
Role: provenance_only

# Complete proof candidate: bounded entire rigidity and paid full-Green periods

AUTHOR_RESEARCH / CHECKPOINT. No previous review is a premise. All variables
below are the normalized variables for the SAME epsilon=1 quartic. The
proof is analytic; no floating computation, geometry search or Lean claim
is used. We prove the regularity input needed here rather than assume a
nonresonance condition or import an unread boundary theorem.

## 1. The full complex quartic is smooth and connected

Write Q={z in C^3:P(z)=0}. Since
P_j=2z_j(1+2z_j^2), simultaneous vanishing of its three derivatives forces
each z_j to be 0 or to have square -1/2. At such a point P=-1-m/4, with
m in {0,1,2,3}, never zero. Thus Q is a smooth complex hypersurface.

Here is a direct connectedness proof, avoiding any implicit irreducibility
assumption. Put B(z_2,z_3)=z_2^4+z_2^2+z_3^4+z_3^2-1 and
V=C^2 minus {B=0 or B=1/4}. Any two points of V can be joined on their
complex affine line with finitely many parameter values removed: the
polynomial B(B-1/4) on that line is not identically zero, since its endpoint
values are nonzero. Hence V is path connected. Over V the equation
z_1^4+z_1^2+B=0 is an unramified four-sheet cover, with roots

 z_1=+/-sqrt(u_+), +/-sqrt(u_-),
 u_+/-=(-1+/-sqrt(1-4B))/2.                         (1.1)

Its monodromy is transitive. To see actual base loops, restrict to z_3=0
and use z_2(B)=sqrt((-1+sqrt(5+4B))/2), which is single-valued near a
thin simply connected neighborhood of [0,1/4]. At a base B_* in (0,1/4),
a small loop around B=0 exchanges the two square roots of u_+ and leaves
the two roots of u_- fixed. A loop around B=1/4 interchanges the u_+ and
u_- groups. Both loops lift to CLOSED loops in the (z_2,z_3) base using
the displayed z_2(B). The first transposition and its conjugate under the
second loop, together with the second loop, act transitively on all four
roots. A cover over a path-connected base with transitive monodromy is
connected: lift a base path to a fixed fiber and then these loops to reach
each sheet. Thus Q over V is connected.

Every point of Q over B=0 or 1/4 is a limit of this connected open subset.
Indeed the critical values of B are -1,-5/4,-3/2, so B is a submersion on
these two exceptional fibers, and all polynomial roots are limits of roots
over neighboring nonexceptional B. Therefore Q is connected.

At every real point of Gamma, some P_j is nonzero. The implicit function
chart on Q with the other two complex coordinates as parameters maps the
real parameters to Gamma. A holomorphic function zero on an open real
two-parameter patch is zero on the complex chart: apply the one-variable
identity theorem successively to the two variables on a small polydisk.
Analytic uniqueness on the connected complex manifold Q now shows that
w=0 on ALL of Q if it vanishes on the stated real patch. Since dP is
nowhere zero on Q, local coordinates (P,z_j,z_l) show that

                         w=P f                              (1.2)

with f holomorphic locally across Q. Off Q put f=w/P; these local definitions
agree. Thus f is entire on C^3. This is full three-variable division, not
division merely along a scalar escape curve.

## 2. Exact exponential type and its preservation under division

Use the Fourier convention hat g(xi)=integral exp(-i x.xi)g(x) dx, with
inverse factor (2 pi)^-3. Bounded real w is tempered. Its real Helmholtz
equation gives (kappa^2-|xi|^2)hat w=0, so hat w is supported on S_kappa.
There are no normal derivatives of a sphere delta in this distribution:
in local coordinates (rho,t) with rho=|xi|^2-kappa^2, every test function
whose restriction to rho=0 is zero is rho times a smooth test function.
The multiplier equation annihilates it. A partition of unity and a radial
cutoff therefore identify hat w with a distribution a on S^2, acting only
on restriction xi=kappa theta. Compactness gives a finite order N, so its
inverse transform has the entire extension

 w(z)=(2 pi)^-3 <a(theta),exp(i kappa theta.z)>,
 |w(z)|<=C(1+|z|)^N exp(kappa |Im z|).              (2.1)

The extension agrees with the original w on real R^3 as distributions and
then pointwise. Successive one-variable uniqueness makes them identical
on C^3. No L2 or measure assumption on a is made; a plane wave is allowed.

The quotient f in (1.2) has the SAME bound (2.1), with a changed constant.
For fixed z_2,z_3 let r_1,...,r_4 be the four roots of P as a monic
polynomial in z_1, counted with multiplicity. For each z choose R in [1,2]
whose distance from every |r_j-z_1| is at least eta=1/16. Four forbidden
intervals have total length at most 8 eta=1/2, so such R exists. On the
circle |zeta-z_1|=R all four factors have modulus at least eta, hence
|P(zeta,z_2,z_3)|>=eta^4. Cauchy's formula for the ENTIRE f gives

 |f(z)|<=eta^-4 sup_{|zeta-z_1|=R}|w(zeta,z_2,z_3)|
       <=C'(1+|z|)^N exp(kappa |Im z|).            (2.2)

The bounded radius changes the exponential constant only by exp(2 kappa).
For real r=|x|>=2, sum x_j^4>=r^4/3, so P(x)>=r^4/4. Real boundedness
of w and (1.2) imply f(x)=O(r^-4). On compact sets f is smooth. Consequently

             x^alpha f in L2(R^3) for |alpha|<=2.             (2.3)

The borderline next integer moment is NOT asserted at this point.

## 3. Fourier support, H2 clamping and the full operator

For clarity the support consequence of (2.2) is proved here. Let psi be a
smooth compactly supported frequency test function in a halfspace
theta.xi>=kappa+epsilon, |theta|=1, epsilon>0. Its inverse-sign testing
kernel g(z)=integral exp(-i z.xi)psi(xi) dxi obeys, for every integer M,

 |g(x-it theta)|<=C_M (1+t)^M (1+|x|)^-M
                         exp(-(kappa+epsilon)t), t>=0.       (3.1)

This follows by integration by parts in xi; derivatives of exp(-t theta.xi)
cost only powers of t. Shift the entire integrand f(z)g(z) from real R^3
to R^3-it theta. Integrate first over finite boxes in coordinates with one
axis theta. Their vertical faces tend to zero by (2.2),(3.1), taking
M>N+4; for any fixed t the same estimates hold on the intermediate faces.
Thus the pairing is unchanged by the shift. Its shifted absolute value
is bounded by a polynomial in t times exp(-epsilon t), and hence is zero.
Any compact set outside the closed ball Bbar_kappa is covered by finitely
many such halfspaces, and a partition of unity proves

 T=hat f has support in Bbar_kappa.                           (3.2)

By Plancherel and (2.3), T belongs to H2(R^3). All Fourier normalization
constants cancel in the following equations. Multiplication by P gives

 L T=hat w,     L=sum_j partial_j^4-Delta-1,
 (|xi|^2-kappa^2)L T=0,       L T=0 in B_kappa.               (3.3)

The minus Delta and minus 1 are retained. If T_s(xi)=T(xi/s), 0<s<1,
then T_s has support strictly inside B_kappa and converges to T in H2 as
s increases to 1. Mollifying T_s with radius less than kappa(1-s) yields
compactly supported smooth approximations. It follows that the restriction
T|B_kappa belongs to H2_0(B_kappa), the closure of C_c^infinity in H2.
In particular its value and first normal trace vanish. This is a clamped
weak problem; it is not assumed to be invertible at the chosen kappa.

## 4. The exact boundary regularity needed: H4, without a spectral gap

We give the local proof used below. Its conclusion is: on a smooth bounded
domain, a weak H2_0 solution of L u=0, for this L, is H4 up to the boundary.
More generally the same proof works for smooth strongly elliptic scalar
fourth-order operators with the clamped complementing condition. Only the
specific positive principal form here is required. No assertion that the
global clamped operator L has zero kernel is involved.

### 4.1 Constant halfspace model

Rotate a boundary point so the inward normal coordinate is r>0 and the
two tangential coordinates are t. Under this real orthogonal change the
principal symbol is a(eta,tau)=sum_j ((R(eta,tau))_j)^4. It satisfies

 (|eta|^2+tau^2)^2/3 <= a(eta,tau)
                       <= (|eta|^2+tau^2)^2                 (4.1)

for real arguments. Consider A_0=a(D_t,D_r)+1, where D=-i partial, with
v|r=0=partial_r v|r=0=0. We prove that its inverse maps L2 to H4 and
H^-1 to H3 with these two traces, and is the weak coercive inverse on H2_0.
Here H^-1 on the halfspace is the dual of H1_0.

First solve in the full space by the Fourier multiplier (a+1)^-1. It maps
H^{s-4} to H^s for s=3,4 by (4.1). An L2 forcing on the halfspace has its
zero extension in L2. An H^-1 forcing has an H^-1 full-space extension:
identify H1_0 with its zero extension subspace of H1(R^3) and extend the
continuous functional by Hahn--Banach. Take a full-space particular
solution v_p and cancel its two boundary traces by a decaying homogeneous
solution h on r>0, after tangential Fourier transform.

For each real eta, the polynomial a(eta,tau)+1 has no real root, real
coefficients and degree four with leading coefficient sum nu_j^4>=1/3.
It therefore has precisely two upper and two lower half-plane roots,
counting multiplicities. The two-dimensional decaying solution space is
spanned by exp(i tau r), with r exp(i tau r) when a root repeats. The map

             h -> (h(0), lambda^-1 h'(0)),
             lambda=(1+|eta|^2)^{1/2},                       (4.2)

is invertible on that space. Indeed a decaying solution with both traces
zero has an H2 zero extension; multiplying A_0 h=0 by bar h and integrating
in r gives the positive Fourier energy of that extension, so h=0. The
two-dimensional injective map is bijective.

These inverses and decay bounds are uniform after scaling r by lambda.
To verify this instead of assuming simple roots, put eta'=eta/lambda and
tau'=tau/lambda. The normalized polynomial is

 a(eta',tau')+(1-|eta'|^2)^2,       |eta'|<=1.                 (4.3)

For all real tau' it is strictly positive, uniformly away from zero on
bounded tau': at |eta'|=1 the first term is positive, and at eta'=0 the
last term is 1. Its leading coefficient is bounded below. On this compact
parameter set all roots are bounded and stay a positive distance from
the real axis. The stable two-dimensional spectral subspace of its
companion matrix varies continuously (use a fixed contour separating the
upper and lower spectra). The injective trace map (4.2) therefore has a
uniformly bounded inverse. The matrix exponential on this subspace has
uniform bounds C_j exp(-c lambda r) for any fixed number j of scaled
derivatives. This follows, also at repeated roots, from the resolvent
contour formula on a contour uniformly separated from the spectrum.

For h(0)=g_0, h'(0)=g_1, integration of these exponential bounds gives,
for s=3,4, the tangential-frequency Sobolev estimate

 ||h||_{H^s_eta(r>0)} <= C[lambda^{s-1/2}|g_0|
                          +lambda^{s-3/2}|g_1|].             (4.4)

The ordinary trace estimates for v_p are obtained by Cauchy--Schwarz in
its normal Fourier variable: integration of
(lambda^2+tau^2)^-s, or tau^2 times that function, gives respectively the
weights lambda^{1-2s}, lambda^{3-2s}. Thus (4.4), integrated in eta,
controls h in H^s by ||v_p||H^s. The corrected v=v_p-h is the claimed H^s
solution with zero value and first derivative traces.

For completeness its weak uniqueness is coercivity, not a regularity
assumption. A clamped H2 function has an H2 zero extension, and the form
of A_0 on it is bounded below by c||v||H2^2 by the full-space Fourier
inequality (4.1) and the +1 term. Density of compact interior tests then
gives uniqueness of a weak H2_0 solution. Existence also follows from this
coercive form; the constructed H^s solution is that same weak solution.

### 4.2 Flatten, shrink, localize, and recover all derivatives

Use a smooth boundary chart, flatten it, and rescale its radius to a unit
halfball. Multiply by the positive Jacobian so that the transformed weak
operator B remains in Hermitian divergence form. Multiplication by the
fourth power of the original chart radius normalizes its principal part.
At the chart center its frozen principal operator is the rotated one in
4.1. As the chart radius tends to zero, all principal coefficient
differences and their first two derivatives in the RESCALED variables
are arbitrarily small. Terms from chart curvature have correspondingly
small coefficients; the original order-two and order-zero terms acquire
the factors radius^2 and radius^4. These statements follow directly by
the chain rule for a fixed smooth flattening map with derivative an
orthogonal map at the center.

Extend the coefficients from a slightly smaller halfball by blending
their Hermitian forms with the frozen constant form, using a fixed smooth
cutoff. The coefficient differences remain small in C2. Add the identity
operator and call the result A_tilde. On the halfball in question it
equals B+1. Its difference from A_0 is arbitrarily small both as

 X_3 -> H^-1, and X_4 -> L2,
 X_s={v in H^s(r>0):v|0=partial_r v|0=0}.                    (4.5)

For the first mapping, a principal divergence term
partial^alpha(a partial^beta v), |alpha|=|beta|=2, has H^-1 norm bounded
by C||a||C1||v||H3; for the second, expansion costs at most two coefficient
derivatives and has L2 norm bounded by C||a||C2||v||H4. Lower-order terms
have the same or better bounds. A Neumann series using 4.1 therefore gives
inverses H^-1->X_3 and L2->X_4 for A_tilde. Its Hermitian weak form is a
small perturbation of the coercive form of A_0, hence is still coercive on
H2_0. Thus these inverses agree with its weak H2_0 inverse whenever the
forcing is the same. This comparison prevents an unproved regularity
assumption about the original solution.

Let chi be a cutoff supported in this chart and equal to one on a smaller
chart. Its product with the flattened u is clamped, extended by zero
laterally, and satisfies as an interior distribution

 A_tilde(chi u)=chi u+[B,chi]u,               since B u=0.     (4.6)

The commutator has order at most three, with smooth bounded coefficients.
Starting with u in H2, its right side belongs to H^-1. Weak uniqueness
and the H^-1 inverse in (4.5) give chi u in H3. Choose a second cutoff
supported where the first is one. Now its commutator is L2, so the L2
inverse gives H4 on the still smaller chart. No derivative in the normal
direction has been omitted: (4.5) is an isotropic H^s estimate. The
clamped property used here follows either from the two traces or directly
from the H2_0 approximation under the smooth chart and cutoff. Interior
charts use the same multiplier and localization proof without Poisson
correction. A finite cover of the compact boundary and interior yields

                         T|B_kappa in H4(B_kappa).           (4.7)

The elementary Sobolev facts used in this proof have their usual weak
derivative meaning. In a halfspace, zero extension of a function with
zero traces through order m-1 is H^m, by integration by parts in each
normal derivative; approximation follows by inward translation followed
by mollification. Smooth coordinate changes give the corresponding
local statement on the sphere. The trace estimates themselves were
given above by the normal Fourier Cauchy--Schwarz calculation. This also
justifies their use at intermediate noninteger boundary Sobolev orders.

This completes the regularity proof actually needed. We do not invoke
global invertibility of L, do not discard its possible clamped eigenfunctions,
and do not need C-infinity regularity up to the boundary.

## 5. The full boundary distribution and the extra normal trace

All integrals in this section are in the Fourier variable xi. Let nu be
the OUTWARD unit normal of B_kappa. The H4 restriction in (4.7) has traces
through order three. Its value and first normal trace vanish, so all first
derivative traces vanish. Tangential differentiation of those zero traces
then shows that its Hessian trace is

          T_{ij}|boundary = T_{nu nu} nu_i nu_j.             (5.1)

This holds in the corresponding Sobolev trace spaces, not just formally.
The already existing global T is the zero extension of this restriction.
For a smooth test phi, integrating the FOURTH derivatives twice and then
twice again gives the complete boundary functional

 <LT,phi>=integral_boundary [sum_i nu_i T_{ii} phi_i
                               -sum_i nu_i T_{iii} phi] dS. (5.2)

The interior term is zero by (3.3). For the order-two term the boundary
terms are -T partial_nu phi+partial_nu T phi and vanish. The order-zero
term contributes none. Thus no lower-order contribution has been dropped.

Let a_4(nu)=sum_i nu_i^4>=1/3 and b=nu^{[3]}-a_4(nu)nu, a tangent vector
on the sphere. Substituting (5.1) and integrating only its tangential part
on the closed boundary rewrites (5.2) as

 <LT,phi>=integral_boundary [A partial_nu phi+B_0 phi] dS,
 A=a_4(nu)T_{nu nu},
 B_0=-div_boundary(T_{nu nu} b)-sum_i nu_i T_{iii}.            (5.3)

In particular derivatives of the variable normal and all tangential
coefficient derivatives are included in div_boundary. No sign convention
for a formal delta-prime is needed: (5.3) fixes the functional itself.

Put rho=|xi|^2-kappa^2. Since rho=0 and partial_nu rho=2 kappa on the
boundary, the exact multiplier equation in (3.3) and (5.3) give

 0=<rho LT,phi>=<LT,rho phi>
                  =2 kappa integral_boundary A phi dS.     (5.4)

Hence A=0 and T_{nu nu}=0. This step is valid for the original distribution
hat w even if it is a highly singular angular distribution. It does not
replace a plane delta by an L2 amplitude. All second derivative traces
now vanish by (5.1). Zero extension therefore has three weak derivatives
in L2: integrate by parts in the third derivative, whose possible boundary
term is precisely a trace of a second derivative, now zero. Thus

                         T in H3(R^3).                      (5.5)

This is the extra regularity unavailable merely from f=O(r^-4).

## 6. Strict dilation identity with all terms and signs

For H2 functions supported in the ball define the Hermitian form

 q(V,W)=sum_i integral V_{ii} overline{W_{ii}}
            +integral grad V.overline{grad W}-integral V overline W.

Set A4=sum_i||T_{ii}||2^2, A2=||grad T||2^2 and M=||T||2^2. Compact
interior H2 approximations and LT=0 in the ball give q(T,T)=0, or

                         A4+A2-M=0.                         (6.1)

For 0<s<1, T_s(xi)=T(xi/s) has support strictly inside the ball. Mollifying
there and testing the interior equation gives q(T,T_s)=0. Compact support
and (5.5) imply differentiability of s->T_s in H2 at s=1, with derivative
-xi.grad T. This follows first for smooth functions by the chain rule,
then for compact H3 functions by H3 approximation and continuity of
dilation near s=1; multiplication by xi on the fixed compact support is
bounded in the required norms. It follows that Re q(T,xi.grad T)=0.
Equivalently the derivative at 1 of q(T_s,T_s) is zero. Direct change of
variables in three dimensions gives

 q(T_s,T_s)=s^-1 A4+s A2-s^3 M,
                         -A4+A2-3M=0.                       (6.2)

Combining (6.1),(6.2) gives 4A4+2A2=0. Therefore grad T=0 and, since T
has compact support and is in L2, T=0. Fourier inversion and w=P f give
f=w=0. This proves statement A at every kappa>0. It is not positivity
of the indefinite original Helmholtz energy; the second dilation identity
and the additional normal trace are indispensable.

## 7. Full-Green J-period amplitude, both source terms and actual norms

For real theta on S^2 and complex y,v, elementary spherical integration
first for a real displacement and then entire continuation gives

 J_kappa(y-v)=i kappa/(8 pi^2)
                     integral_{S^2} exp(i kappa theta.(y-v)) dtheta.
                                                               (7.1)

Indeed integral exp(i kappa theta.z) dtheta=4 pi sin(kappa sqrt(z^2)) /
(kappa sqrt(z^2)); the power series removes the null divisor. This is
Phi_+-Phi_-, not the singular even-sheet sum.

Because C is fixed, compact and piecewise C^1 of finite area, and each
piece carries the paid holomorphic U and its derivatives on a neighborhood
of its compact image, differentiation and the finite sum of integrals
commute on each compact target set. At a geometric self-intersection the
specified lifted germs need not agree; only prescribed gluing edges require
compatibility. Every expression below is the signed sum over these pieces,
with the trace belonging to that piece. Keeping BOTH terms
of the Green form and the source derivative direction gives

 Pi_C(y)=integral_{S^2} A_C(theta) exp(i kappa theta.y) dtheta,
 A_C(theta)=i kappa/(8 pi^2) integral_C exp(-i kappa theta.v)
                  iota_{-i kappa theta U(v)-grad_v U(v)} Omega_v. (7.2)

The minus sign before i kappa theta is from grad_v, not grad_y. Chart
orientations are those of the original full form; matched boundary pieces
are counted with their signed multiplicities. This calculation neither
deforms a source cycle nor replaces its actual density by a free one.

For an explicit finite bound, parameterize the pieces by v=v(s,t) and put
N_C=sum_pieces integral (|U|+|grad_v U|)|v_s cross v_t| ds dt,
R_C=sup_C |v| and I_C=sup_C |Im v|. These are norms of the actual traces
on the paid compact cycle, and are finite. With the Euclidean norm on
complex vectors and the complex bilinear cross product, (7.2) gives

 ||A_C||infinity <= kappa(1+kappa)/(8 pi^2) exp(kappa I_C) N_C,
 ||grad_{S^2} A_C||infinity
 <= kappa/(8 pi^2) exp(kappa I_C)
                  [kappa R_C(1+kappa)+kappa] N_C.             (7.3)

Higher derivatives have the same finite polynomial bounds, so A_C is
smooth. In particular Pi_C is entire Helmholtz, bounded on real R^3 by
4 pi||A_C||infinity, and obeys
|Pi_C(y)|<=4 pi||A_C||infinity exp(kappa|Im y|).
No unknown analytic norm is renamed as a proven global transport bound:
N_C is explicitly a hypothesis-paid actual finite-cycle norm, and existence
of such a cycle in the later branch problem remains open.

For completeness the real far bound is uniform. For x=r omega write

 b_omega(t)=integral_0^{2 pi}
 A_C(t omega+sqrt(1-t^2)e_phi) dphi,  -1<=t<=1,

where e_phi parametrizes the perpendicular unit circle. This function is
absolutely continuous, with endpoint values 2 pi A_C(+/-omega) and
|b'_omega(t)|<=2 pi||grad_{S^2}A_C||infinity/sqrt(1-t^2).
One integration by parts in
Pi_C(r omega)=integral_-1^1 exp(i kappa r t)b_omega(t)dt gives

 |Pi_C(r omega)|<= [4 pi||A_C||infinity
                    +2 pi^2||grad_{S^2}A_C||infinity]/(kappa r). (7.4)

If Pi_C has zero trace on the quartic patch, statement A applies and
Pi_C=0. Finite sums have the same properties. If two actually continued
zero-wall germs differ there by such a sum, that sum has zero trace and
is zero, proving exactly statement B. A scalar period c(S_+-S_-)gamma
is one instance; it is not the definition of the whole class here.

## 8. Hostile tests, novelty correction and first unproved arrow

1. A sphere can be the zero set of a nonzero bounded entire spherical
   Helmholtz wave at special frequencies. This does not contradict the
   proof: division by a quadratic sphere polynomial yields only r^-2
   for a bounded wave (r^-3 for the radial O(1/r) wave), so the required
   fourth-order H2 quotient argument is absent. The actual quartic degree
   and its positive quadratic term are both used in (6.1),(6.2).
2. Replacing P by a reducible quartic with a sphere factor does not give
   this theorem. Vanishing on the real sphere need not imply vanishing
   on the other complex component; step1 would fail. Connectedness and
   smoothness of the actual complex quartic were explicitly proved.
3. A clamped fourth-order eigenfunction at eigenvalue 1 is not ruled out
   by (6.1) alone. Step5 uses the extra Helmholtz multiplier equation to
   kill its second normal trace. Resonance is retained through step4.
4. For a bounded plane-containing wave, f=O(r^-4) gives H2, not H3.
   The normal-trace argument cannot be skipped; no L2 assertion about
   the plane's angular delta is made.
5. An anti-invariant/vanishing-cycle kernel cos(kappa sqrt q)/sqrt q is
   singular at q=0 and need not yield a bounded entire wave after source
   integration. No assertion here makes every such singularity actual,
   or proves it removable. The theorem is not a cycle classification.
6. Packet001 section7 already proves that the actual E=2p-H_gamma has no
   open quartic zero patch for every kappa/delta. The application of A to
   E is OLD as a physical consequence, only an alternative derivation.
   Coordinator041 is retained as the correction to039's novelty phrase.
7. Coordinator042 records the polynomial/PDE and Paley--Wiener predecessor
   method of Rigat--Wielonsky. We claim no new general framework or global
   novelty. The candidate C143 increment is the complete all-kappa bounded
   class on THIS quartic and the stated full-Green J-period restriction.

Nothing in the proof equates an interior real-source formula with the
exterior physical germ. It assumes neither zero trace after an unpaid
crossing nor independently specifiable moved value data. Existence makes
analytic continuation unique; its later branch and cycle still need proof.
For an actual post005 difference, the first unproved arrow is precisely
membership in the bounded-entire/paid compact J-period class (or a different
paid own-cycle far estimate). No new arbitrary-D necessary condition is
asserted without that membership. Hidden-start accessibility is also not
supplied. T_Q1 and general CB remain UNRESOLVED.

All statements above concern the full three-variable field. They require
no new geometry family, parameter scan, full-product extension, universal
elliptic flow or assumption excluding interior eigenvalues. The original
coefficient-one plane p is unchanged whenever the result is applied to
the scattering problem; no artificial illumination is substituted.


# END COMPLETE BODY: data/c152.refs/C143_PROOF_007.md


# BEGIN COMPLETE BODY: data/c152.refs/SRC_080
Role: provenance_only

# G-003 and G-004 — real/complex multiplicity chain

Fix the valid physical component `\(G\)` and index `\(i\)` from G-002, and
write

\[
z=u_i|_G,
\qquad v=\Re z,
\qquad w=\Im z.
\tag{M1}
\]

## 1. Real form-domain membership and weak equations

G-002 supplies a sequence
`\(\phi_n\in C_c^\infty(G;\mathbb C)\)` with
`\(\phi_n\to z\)` in `\(H^1(G;\mathbb C)\)`.  Taking real and imaginary
parts is continuous in the `\(H^1\)` norm, and
`\(\Re\phi_n,\Im\phi_n\in C_c^\infty(G;\mathbb R)\)`.  Therefore

\[
v,w\in H_0^1(G;\mathbb R).
\tag{M2}
\]

For a real test function `\(\psi\in H_0^1(G;\mathbb R)\)`, take real and
imaginary parts of the complex weak identity from G-002.  This gives

\[
\int_G\nabla v\cdot\nabla\psi
=k^2\int_Gv\psi,
\qquad
\int_G\nabla w\cdot\nabla\psi
=k^2\int_Gw\psi.
\tag{M3}
\]

By writing a complex test function as the sum of its real and imaginary
parts, the same real-valued `\(v,w\)`, regarded as complex functions, also
satisfy the complex weak eigen-equation.

Define only the weak form-domain eigenspaces needed here:

\[
\begin{aligned}
E_{k,\mathbb R}(G)
&=\{f\in H_0^1(G;\mathbb R):
\int_G\nabla f\cdot\nabla\psi
=k^2\int_Gf\psi\ \forall\psi\in H_0^1(G;\mathbb R)\},\\
E_{k,\mathbb C}(G)
&=\{f\in H_0^1(G;\mathbb C):
\int_G\nabla f\cdot\nabla\overline\psi
=k^2\int_Gf\overline\psi\ \forall\psi\in H_0^1(G;\mathbb C)\}.
\end{aligned}
\tag{M4}
\]

Thus `\(v,w\in E_{k,\mathbb R}(G)\)` and, after complexification,
`\(v,w\in E_{k,\mathbb C}(G)\)`.

## 2. G-003: real-linear independence

Assume that real constants `\(a,b\)` satisfy

\[
av+bw=0\quad\text{on }G.
\tag{M5}
\]

On the connected physical exterior `\(X_i\)`, set

\[
F=a\Re u_i+b\Im u_i.
\tag{M6}
\]

The coefficients of the Helmholtz equation are real, so `\(F\)` is a real
`\(H^1_{\mathrm{loc}}\)` Helmholtz solution on `\(X_i\)`.  Equality (M5)
holds almost everywhere in `\(G\)`; the analytic representative is therefore
zero on that nonempty open set.  Merged UCP-SELF-001, applied in the single
connected set `\(X_i\)` and never through `\(D_i\)`, yields

\[
F\equiv0\quad\text{on }X_i.
\tag{M7}
\]

Along `\(x=td\)` and for large `\(t\)`, write the exact coefficient-one
asymptotics as

\[
u_i(td)=e^{ikt}+r(t),
\qquad |r(t)|\le C/t.
\tag{M8}
\]

Equations (M6)--(M8) give

\[
0=a\cos(kt)+b\sin(kt)
+a\Re r(t)+b\Im r(t).
\tag{M9}
\]

First take

\[
t_j=\frac{2\pi j}{k}.
\tag{M10}
\]

Then `\(t_j\to\infty\)`, `\(\cos(kt_j)=1\)`, and
`\(\sin(kt_j)=0\)`, while

\[
|a\Re r(t_j)+b\Im r(t_j)|
\le (|a|+|b|)C/t_j\longrightarrow0.
\tag{M11}
\]

Letting `\(j\to\infty\)` in (M9) gives `\(a=0\)`.  Next take

\[
s_j=\frac{\pi/2+2\pi j}{k}.
\tag{M12}
\]

Here `\(\cos(ks_j)=0\)`, `\(\sin(ks_j)=1\)`, and the same error estimate
tends to zero.  Equation (M9) gives `\(b=0\)`.  Hence

\[
\boxed{\ v,w\text{ are real-linearly independent}.\ }
\tag{M13}
\]

This proves G-003.  The coefficient one in (M8) is essential: it fixes the
two limiting coefficients as exactly `\(a\)` and `\(b\)`.

## 3. G-004: real and complex dimensions

Since `\(v,w\in E_{k,\mathbb R}(G)\)` and are real-linearly independent,

\[
\dim_{\mathbb R}E_{k,\mathbb R}(G)\ge2.
\tag{M14}
\]

For the complex statement, do not infer it without checking scalar typing.
Suppose `\(\alpha,\beta\in\mathbb C\)` and

\[
\alpha v+\beta w=0.
\tag{M15}
\]

Write `\(\alpha=a+ic\)` and `\(\beta=b+id\)` with
`\(a,b,c,d\in\mathbb R\)`.  Because `\(v,w\)` are real-valued, the real and
imaginary parts of (M15) are

\[
av+bw=0,
\qquad
cv+dw=0.
\tag{M16}
\]

Real independence (M13) gives `\(a=b=c=d=0\)`.  Thus
`\(\alpha=\beta=0\)`, so `\(v,w\)` are also complex-linearly independent
inside `\(E_{k,\mathbb C}(G)\)`.  Therefore

\[
\boxed{
\dim_{\mathbb R}E_{k,\mathbb R}(G)\ge2,
\qquad
\dim_{\mathbb C}E_{k,\mathbb C}(G)\ge2.}
\tag{M17}
\]

This is exactly G-004.  No conclusion about ordered eigenvalues, volume,
width, exposed traces, products of components, strict nesting, collisions,
or the terminal problem is drawn.


# END COMPLETE BODY: data/c152.refs/SRC_080


# Final restricted theorem

## statement
# C152 restricted complete physical results for independent review

Activation C152_20261020T142647Z. AUTHOR_RESEARCH, no acceptance inherited.
Review mathematical correctness, dependency sufficiency, historical novelty
scope, physical contribution and every exclusion below. The coordinator
and author are both contributors; neither substitutes for native independent
verification. Requested model gpt-6-astra, ultra, priority; actual backend
attestation is UNKNOWN.

## Fixed hypotheses and definitions

K={x in R^3:sum_j(x_j^4+x_j^2)<1}, D_rho=rho K, 0<rho<1,
Omega_rho=K\overline{D_rho}. k>0 and delta in S^2 are real, and BOTH
obstacles use the SAME coefficient-one incident plane exp(ik delta.x).
U_B is the actual sound-soft total field outside B, with outgoing
scattered field and full far field A_B under the normalization
u_B^s(r theta)=e^(ikr) A_B(theta;k,delta)/r+O(r^-2).
g_K=partial_nuK U_K on the OUTER obstacle. E_rho,k is the complete complex
Dirichlet eigenspace at k^2 on Omega_rho and T_rho its outer normal trace.
Define a physical collision by g_K in T_rho E_rho,k; the proof establishes
its equivalence to A_Drho=A_K at ALL observation angles.

Write

    r_*^2=(sqrt(5)-1)/2, R_max^2=(sqrt(21)-3)/2,
    c_cube=pi^2/(4r_*^2), rho_0=sqrt(2)/(5r_*).

## Restricted claims submitted

1. The ordered shell eigenvalues, with all multiplicities, are continuous
   and strictly increasing in rho, approach lambda_n(K) as rho decreases
   to zero, and obey lambda_1>=pi^2/((1-rho)^2 R_max^2).
   Consequently the complete finite resonance list satisfies
   sum_{rho in R_k} dim E_rho,k=N_<(K;k^2). All multiplicities are retained.
   This is preparatory, not itself physical trace separation.

2. Let H be the 48 signed permutation matrices and O=H delta. At every
   physical collision there is an H-equivariant complex-linear injection

       C[O] direct-sum C[O] -> E_rho,k.

   Equivalently each irreducible sigma occurs at least
   2 dim(sigma^Stab(delta)) times. Every stabilizer type is included.
   Conjugate fields are incoming; they are not identified with outgoing
   opposite-direction fields. No accidental multiplicity bound is assumed.

3. For ALL 0<rho<1 and ALL delta, no physical collision is possible when
   k^2<=19 c_cube. For |delta_1|=|delta_2|=|delta_3|=1/sqrt(3) this extends
   to k^2<=24 c_cube. The interval 4c_cube<=k^2<=19c_cube contains actual
   shell resonance events for every k in it, so the exclusion range is not
   an empty-spectrum statement. No particular event passing an earlier
   filter is claimed to have been located.

4. For EVERY k>0, EVERY delta, and 0<rho<=rho_0, no physical collision
   is possible. More concretely, with the actual inner-obstacle field

       f_rho=U_Drho|partial K,
       ell_rho(h)=int_partialK conjugate(f_rho) h dS,

   one has ell_rho(T_rho E_rho,k)=0 and

       Im ell_rho(g_K)=-k||A_Drho-A_K||L2(S2)^2<0.

   Hence dist_L2(g_K,T_rho E)>=k||A_Drho-A_K||^2/||f_rho||>0.
   Strictness is independently proved by a fully paid principal-root
   source tube and explicit quartic path, not inferred from nonnegativity
   or from defining a residual.

5. For each FIXED delta and every compact positive frequency band
   [k_-,k_+], the set of ALL physical collision pairs (rho,k) with
   0<rho<1 and k in that band is finite, possibly empty. Thus continuous
   collision branches are excluded. The proof uses complete analytic
   spectral clusters at all multiplicities, a positive full Hadamard
   matrix, continuation to the independently excluded small-rho region,
   and the actual Banach-valued residual

       rho A_K(.;rho sqrt(lambda(rho)),delta)
         - A_K(.;sqrt(lambda(rho)),delta).

   It does not propagate an isolated one-frequency equality.

## Honest novelty and dependency scope

The gluing interface and single-wave real/imaginary independence are old.
C143 packet002 already contains the physical small-source continuation
method; claim4 is a specialized new explicit path/radius increment, not
a new general mechanism. C143 packet007 already implies finite-plane-sum
wall rigidity; our proof of that lemma is a shorter specialized derivation.
The doubled injection and exact sector consequences, and the joint physical
finiteness claim, are proposed increments within the supplied history.
The analytic isolation principle and foundational scattering theory are
classical. No worldwide firstness or independent acceptance is asserted.

The proof field contains every new carrying derivation and the complete
old C143 provenance bodies used for the novelty comparison. Old proof
verdicts are not premises. C150/C151 complex continuation is not used.

## Exclusions and first open arrow

Claims1--5 do NOT decide an isolated surviving collision at arbitrary
original fixed k, do not prove all-rho exclusion at all k, do not construct
a counterexample, and do not prove general T_QN or CB. No high-frequency
GO theorem, numerical certificate, Lean proof or formal verification is
claimed. The conditional high-frequency draft is OUTSIDE this packet.
The old Xi interval [b,b+s_tr] with C0!=0 is unchanged; the homothetic
coordinate support has C0=0 and consumes none of that transport theorem.

First open arrow for the main target: strict nonzero pairing of an actual
annihilator with g_K at the first COMPLETE surviving resonance block,
or exact matching there with all physical gluing conditions.


## proof
The complete carrying bodies above prove the claimed chain: real physical foundation and gluing; complete ordered spectrum; genuine doubled physical orbit and exact sector comparison; independent small-radius physical separation; complete analytic branches and nonidentical full physical residual, followed by compactness. The C143 bodies and old multiplicity proof are supplied for provenance comparison only. Isolated surviving physical collisions remain open.


Use AGENTS.md to verify the above proof for the statement.