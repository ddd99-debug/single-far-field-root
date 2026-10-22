# Prescribed relative spectral endpoints: the source-lift condition

Execution backend: PHAROS. Author: stage11n. Status: AUTHOR_UNVERIFIED.
This is a complete conditional recovery criterion and a limitation of the
proposed literature transfer. It is not a proof or a counterexample to Q.
No native fact submission is authorized in this round.

## 1. Fixed objects and the original question

Fix \(k_0>0\), \(d\in\mathbb S^2\), and one legal original strictly nested
CB pair \(\overline{D_-}\Subset D_+\). Each material is nonempty, bounded
and path connected; each complete boundary \(\Gamma_\pm\) is connected,
compact, embedded, one-sided and \(C^\infty\); each own exterior
\(G_\pm=\mathbb R^3\setminus\overline{D_\pm}\) is connected. Put
\[
 \Omega=D_+\setminus\overline{D_-},\qquad
 E=\{e\in H^1_0(\Omega;\mathbb C):(\Delta+k_0^2)e=0\},\qquad
 m=\dim_{\mathbb C}E.
\]
All of this eigenspace is retained.

Use ordinary area on the sphere, and the distribution pairing linear in
the test function. For \(\beta\in\mathcal D'(\mathbb S^2)\), let
\[
 H_\kappa\beta(x)=\langle\beta(\theta),e^{i\kappa\theta\cdot x}\rangle.
\]
Let \(s_\pm(\kappa;\beta)\) be the unique outgoing solution on the whole
\(G_\pm\) with boundary value \(-H_\kappa\beta\), and set
\(U_\pm(\kappa;\beta)=H_\kappa\beta+s_\pm(\kappa;\beta)\).
The FF4 far-field operators and scattering operators are
\[
 s_\pm(\kappa;\beta)(r\theta)
  ={e^{i\kappa r}\over4\pi r}(F_\pm(\kappa)\beta)(\theta)+O(r^{-2}),
 \quad c_\kappa={\kappa\over8\pi^2},\quad
 S_\pm(\kappa)=I+ic_\kappa F_\pm(\kappa),
 \quad R(\kappa)=S_+(\kappa)^*S_-(\kappa).
\]
These full operators are mathematical objects of the fixed pair, not
additional measurements or a same-data assumption at other frequencies.

The question Q is: for every nonzero
\[
 \alpha=a\delta_d+b\delta_{-d}+h,\qquad a,b\in\mathbb C,\quad
 h\in C^\infty(\mathbb S^2),\qquad (R(k_0)-I)\alpha=0,
\]
do there exist positive \(\kappa_n\ne k_0\), \(\kappa_n\to k_0\), a fixed
integer \(1\le r\le m\), \(L^2\) eigenvectors \(v_{n,l}\) of
\(R(\kappa_n)\) with eigenvalues
\(\lambda_{n,l}\ne1\), \(\lambda_{n,l}\to1\), and coefficients
\(z_{n,l}\in\mathbb C\), such that
\[
 g_n=\sum_{l=1}^r z_{n,l}v_{n,l}\longrightarrow\alpha
                  \quad\hbox{in }\mathcal D'(\mathbb S^2)?
 \tag{Q}
\]
The pure \(\delta_d\) target is included. No bound on \(\|g_n\|_2\) is assumed.

## 2. Complete source maps

Use the outer-wall spaces and adjoints of fact 2abf707933a28273:
\[
 X=H^{-1/2}(\Gamma_+),\quad Y=H^{1/2}(\Gamma_+),\quad
 J=\Lambda_{+,i}:X\longrightarrow Y,\quad
 (q,r)_J=\langle q,Jr\rangle .
\]
Here \(J\) uses the kernel \(e^{-|x-y|}/(4\pi|x-y|)\), so it is fixed
as \(\kappa\) varies. All Hilbert products in this statement are linear
in the first argument. Let \(G_\kappa:Y\to L^2(\mathbb S^2)\) be the
FF4 far field of the outgoing exterior Dirichlet solution outside \(D_+\).
Let \(\Lambda_\kappa:X\to Y\) be the outgoing boundary single layer and put
\[
 T_\kappa=G_\kappa J,\qquad A_\kappa=J^{-1}\Lambda_\kappa^\dagger,
 \qquad L_\kappa=T_\kappa^*=G_\kappa^\dagger.
\]
The extension of \(L_\kappa\) to distributions is part of the proposition
below. Define the actual outgoing total conormal on the complete outer wall
by
\[
 Q_\kappa\beta=\partial_{\nu_+}U_+(\kappa;\beta)|_{\Gamma_+},
 \qquad q_\alpha=L_{k_0}\alpha .
\]
\(L_\kappa\beta\) and \(Q_\kappa\beta\) are not identified. Their exact
conversion is asserted below.

For \(s\ge0\), use the angular Sobolev norm
\[
 \|\beta\|_{-s}^2=\sum_{\ell=0}^\infty\sum_{j=-\ell}^{\ell}
  (1+\ell(\ell+1))^{-s}|\beta_{\ell j}|^2,\qquad
 \beta_{\ell j}=\langle\beta,\overline{Y_{\ell j}}\rangle,
\]
where \(Y_{\ell j}\) is any area-orthonormal spherical-harmonic basis.

## 3. Candidate proposition

For the fixed pair above the following assertions hold.

**A. Well-defined comparison and actual-source conversion.**
Each \(S_\pm(\kappa)\) is unitary on angular \(L^2\). It and its Hilbert
inverse extend as continuous automorphisms of \(\mathcal D'\), by identity
plus a smooth kernel. Thus \(R(\kappa)\) acts on \(\mathcal D'\) without a
product of distributions. Put \(K_\kappa=T_\kappa^*T_\kappa\). Then
\[
 Q_\kappa=L_\kappa S_+(\kappa)=M_\kappa L_\kappa,\qquad
 M_\kappa=I-ic_\kappa K_\kappa A_\kappa,\qquad
 M_\kappa^{-1}=I+ic_\kappa K_\kappa A_\kappa^* .
 \tag{1}
\]
Both \(L_\kappa\) and \(Q_\kappa\) are injective on \(\mathcal D'\).
For every finite \(s\), they are compact maps \(H^{-s}(\mathbb S^2)\to X\);
they depend continuously on \(\kappa\) in these operator norms locally
on the positive real axis. The operators in (1) and their inverses are
locally uniformly bounded on \(X\).

**B. The prescribed source, not some shell limit.**
Let \(\kappa_n\to k_0>0\), and let \(g_n\in L^2(\mathbb S^2)\) be arbitrary.
For any fixed \(\alpha\in\mathcal D'\), the following are equivalent:
\[
 \begin{split}
 &g_n\to\alpha\quad\hbox{in }\mathcal D';\\
 &\text{there are finite }s\ge0,\ C
   \text{ with }\sup_n\|g_n\|_{-s}\le C
   \text{ and }L_{\kappa_n}g_n\to L_{k_0}\alpha\text{ in }X.
 \end{split}
 \tag{2}
\]
The source convergence in (2) can equivalently use
\(Q_{\kappa_n}g_n\to Q_{k_0}\alpha\). Under these conditions the incident
fields converge in \(C^\infty\) on every compact subset of \(\mathbb R^3\);
the actual scattered and total fields converge in every finite local
Sobolev norm, including bounded collars on the fluid side of each whole
wall. Their complete conormals converge in every finite boundary Sobolev norm.

If \((R(k_0)-I)\alpha=0\), the limiting two outgoing fields agree on
\(G_+\); \(e_\alpha=U_-(k_0;\alpha)|_\Omega\) is the actual member of \(E\),
is nonzero when \(\alpha\ne0\), and
\[
 U_-(\kappa_n;g_n)|_{\overline\Omega}\longrightarrow e_\alpha
                           \quad\hbox{in }C^\infty(\overline\Omega).
 \tag{3}
\]
In particular both whole wall traces and both shell conormals have their
prescribed limits. No shell eigenspace vector is substituted for \(e_\alpha\).

**C. An exact finite-channel criterion.**
Fix any sequences of frequencies and independent orthonormal eigenvectors
as in Q, with \(r\le m\). Write \(V_nz=\sum_l z_lv_{n,l}\),
\(W_n=\operatorname{range}V_n\), and \(q_{n,l}=L_{\kappa_n}v_{n,l}\).
Define the \(r\)-by-\(r\) matrices and vector
\[
 \begin{split}
 A_{n,s}(i,j)&=(v_{n,j},v_{n,i})_{H^{-s}},\\
 B_n(i,j)&=(q_{n,j},q_{n,i})_J,\qquad
 b_n(i)=(q_\alpha,q_{n,i})_J .
 \end{split}
\]
For \(C>0\), set
\[
 d_n(s,C)^2=
 \min_{z^*A_{n,s}z\le C^2}
 \left[z^*B_nz-2\operatorname{Re}(z^*b_n)+\|q_\alpha\|_J^2\right].
 \tag{4}
\]
The matrices \(A_{n,s}\) and \(B_n\) are positive definite. There are
coefficients in these same \(r\) channels giving the prescribed
distributional limit if and only if, for some finite \(s,C\),
\[
                         d_n(s,C)\longrightarrow0 .
 \tag{5}
\]
Consequently Q is exactly the existence of allowed channel sequences
satisfying (5); no greater or infinite number of channels is introduced.
One may replace the adjoint sources in (4) by the actual outgoing
conormals and use the fixed \(X\) norm, with the same existence criterion.

A useful sufficient extra estimate on a proposed channel family is
\[
 \|w\|_{-s}\le C_0\|L_{\kappa_n}w\|_J\quad(w\in W_n),\qquad
 \operatorname{dist}_X(q_\alpha,L_{\kappa_n}W_n)\to0 .
 \tag{6}
\]
This is sufficient, not claimed necessary for one target. Its first
inequality is the finite-matrix inequality \(A_{n,s}\le C_0^2B_n\).
The exact condition (4) allows cancellations between channels which a
termwise normalization can miss.

Every successful recovery with orthonormal \(v_{n,l}\) necessarily pays
the following phase/coefficient condition:
\[
 \sum_{l=1}^r|\lambda_{n,l}-1|^2|z_{n,l}|^2\longrightarrow0 .
 \tag{7}
\]
The facts \(\lambda_{n,l}\to1\) and \(r\le m\) alone do not contain (5)
or, for unbounded coefficients, even the quantitative condition (7).

**D. Atomic and smooth targets, and the limit of the method.**
If \(|a|+|b|>0\), every successful recovery has
\(\|g_n\|_2\to\infty\) and \(\|g_n\|_{H^{-1}}\to\infty\).
In particular no uniform bound in (2), (4), or (6) with \(s\le1\)
can recover that target. Bounds with \(s>1\) are not excluded.
For \(a=b=0\) this atomic obstruction disappears; the proposition does
not assert the existence of a bounded \(L^2\) spectral recovery.

For each fixed \(\kappa>0\) and every finite \(s\), there is no constant
\(C_s\) such that
\[
 \|g\|_{-s}\le C_s\|L_\kappa g\|_J
                       \quad\hbox{for every }g\in C^\infty(\mathbb S^2).
 \tag{8}
\]
This follows from compactness on an infinite-dimensional space. It
refutes a global inference from boundary-source normalization to angular
control. It does not refute (6) on the actual chosen spectral subspaces,
and is not a physical counterexample to Q.

The presently missing assertion is (5), or an estimate such as (6) plus
its target-source approximation, for the actual nearby relative
eigenchannels. Lechleiter--Peters' phase count and boundary compactness
argument do not supply it. Even granting a relative count of \(m\)
channels and a basis of limiting shell sources does not bound the
angular Gram matrices in (4). Q, including the pure \(\delta_d\)
consumer, remains OPEN. A proof of Q would still not exclude that
endpoint or close the original uniqueness theorem.
