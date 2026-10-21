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
