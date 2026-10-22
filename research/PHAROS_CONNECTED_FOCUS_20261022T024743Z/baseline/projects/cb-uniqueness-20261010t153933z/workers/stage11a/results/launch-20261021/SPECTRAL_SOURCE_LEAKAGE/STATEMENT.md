# Full near-one projection: source leakage and the remaining finite defect

Worker: stage11a. Execution backend: PHAROS. Date: 2026-10-21.

**AUTHOR_UNVERIFIED. The requested leakage rate is NOT PROVED and is NOT
REFUTED.** This is one integrated first-probe derivation and diagnosis, not
a fact-graph submission. The accepted inputs are `daf802c55518691c` and
`2abf707933a28273`. No claim from the pending full-shell source-frame work
is a premise.

## 1. Complete fixed setting

Fix \(k_0>0\), \(d\in\mathbb S^2\), and the original coefficient-one
plane \(p(x)=e^{ik_0d\cdot x}\). Let \(D_-,D_+\subset\mathbb R^3\) be
one fixed legal strictly nested CB pair: nonempty bounded open materials,
path-connected materials, connected complete smooth embedded one-sided
boundaries \(\Gamma_-,\Gamma_+\), connected own exteriors, and
\(\overline{D_-}\Subset D_+\). All original walls, interior and shell
resonances, and multiplicities remain. Nearby real \(k\) are operator
tests on this same pair, not additional measured data.

Write \(\Omega=D_+\setminus\overline{D_-}\) and
\[
E=\{v\in H_0^1(\Omega;\mathbb C):
                  (\Delta+k_0^2)v=0\ \text{weakly in }\Omega\}.
\]
This is the full shell Dirichlet eigenspace, and \(m=\dim E\).
It is not identified with a middle-operator kernel below.

Use ordinary area on the sphere, FF4, and Hilbert inner products linear
in the first argument. Put \(X=H^{-1/2}(\Gamma_+)\), and let
\(J:X\to H^{1/2}(\Gamma_+)\) be the Yukawa single layer with kernel
\(e^{-|x-y|}/(4\pi|x-y|)\); \( (q,q')_J=\langle q,Jq'\rangle\).
Let \(G_{\pm,k}\) be the complete outgoing Dirichlet-to-FF4-far-field
maps, \(\Lambda_{\pm,k}\) the outgoing boundary single layers, and
\(\mathcal P_k\) the outgoing inner-wall-to-outer-wall trace map.
Dual adjoints are \(\dagger\); Hilbert adjoints are \( * \). Set
\[
\begin{split}
T_k&=G_{+,k}J,\qquad A_{+,k}=J^{-1}\Lambda_{+,k}^{\dagger},\\
B_k&=J^{-1}(\Lambda_{+,k}^{\dagger}
             -\mathcal P_k\Lambda_{-,k}^{\dagger}\mathcal P_k^{\dagger}),\\
c_k&=k/(8\pi^2),\qquad
B_{c,k}=B_k+i c_k A_{+,k}^{*}T_k^{*}T_kB_k,\\
Q_k&=\operatorname{Re}B_{c,k},\qquad
S_{\pm,k}=I+i c_k F_{\pm,k},\qquad R_k=S_{+,k}^{*}S_{-,k},\\
C_k&=(R_k-I)/(i c_k)=T_kB_{c,k}T_k^*,\qquad
A_k=\operatorname{Re}C_k=T_kQ_kT_k^* .
\end{split}                                                    \tag{1}
\]
Here \(F_{\pm,k}\) are the actual full far-field operators. These are
exactly the normalized objects in the accepted facts. In particular
\(R_k\) is unitary, \(R_k-I\) is compact and smoothing, and
\(Q_k=I+\) compact self-adjoint.

Fix \(0<\eta<1\), and, on the fixed \(J\)-Hilbert space, put
\[
P=1_{(-\infty,\eta)}(Q_{k_0}),\quad
\mathcal B=PX,\quad W=P(\eta I-Q_{k_0})P,\quad
D_k=Q_k+W,\quad M_k=T_kD_kT_k^*,\quad Z_k=T_kW^{1/2}|_{\mathcal B}.
                                                               \tag{2}
\]
The space \(\mathcal B\) is finite dimensional. On a fixed compact
interval \(I\) about \(k_0\), fact `daf802c55518691c` gives
\(\eta I/2\le D_k\le C_DI\). Thus \(A_k=M_k-Z_kZ_k^*\).

Fix a nonzero distribution
\[
\alpha=a\delta_d+b\delta_{-d}+h,\qquad a,b\in\mathbb C,\quad
h\in C^\infty(\mathbb S^2),\qquad R_{k_0}\alpha=\alpha.          \tag{3}
\]
All smoothing identities are extended to distributions. Define
\[
q_k=T_k^*\alpha,\quad b_k=W^{1/2}q_k\in\mathcal B,
\quad r_k=Q_kq_k,\quad t=|k-k_0|,
\]
\[
\mathscr R_{x,k}=(M_k+xI)^{-1},\quad
f=f_{\tau,k}=\mathscr R_{\tau,k}T_kD_kq_k,
\quad L_\tau=\frac{\log(1/\tau)}{\log\log(1/\tau)}.
                                                               \tag{4}
\]
The distribution \(\alpha\) is never assigned an \(L^2\) norm.

Choose a fixed \(0<\delta<\pi/2\) with no spectrum of \(R_{k_0}\)
in \( -\delta<\arg\lambda<0\), and with \(e^{-i\delta}\) outside its
spectrum. Let
\[
\Pi_k=1_{\{e^{i\theta}:-\delta<\theta<0\}}(R_k),\quad
g=\Pi_kf,\quad z=(I-\Pi_k)f,\quad \rho=\|T_k^*z\|_J .          \tag{5}
\]
This is the entire actual \(R_k\) arc projection. No interval projection
of \(A_k\) is substituted for it. In particular, the \(R=-1\) channels
and old negative channels are kept separate. The proved finite bound is
only \(\operatorname{rank}\Pi_k\le\dim\mathcal B\), not a shell
multiplicity bound.

## 2. Completed author derivation

The proof below derives the following statements together. Constants are
uniform for \(k\) sufficiently near \(k_0\) and small \(\tau>0\), but
may depend on the fixed pair and complete source.

**Angular consumer.** For every fixed \(s>1\) and integer \(N\ge1\),
\[
\|g-\alpha\|_{H^{-s}}
 \le C_s L_\tau^{1-s}
 +C_s e^{N\log(N+1)+C(N+1)}\rho
 +C_s N^{-s}L_\tau .                                          \tag{6}
\]
The low-degree projection is applied after multiplication by
\(e^{ik\omega\cdot x_*}\), where \(x_*\) is the actual center of the
two balls in `daf802c55518691c`. If \(\tau_n=t_n^\beta\) and
\(\rho_n\le Ct_n^\gamma\), with fixed positive \(\beta,\gamma\),
then \(g_n\to\alpha\) in every fixed \(H^{-s}\), \(s>1\).
A more general sufficient condition, for one fixed \(s>1\), is
\[
u_n=\log(1/\rho_n)\to\infty,\qquad
L_{\tau_n}\left(\frac{\log u_n}{u_n}\right)^s\longrightarrow0.
                                                               \tag{7}
\]

**Actual spectrum away from \(1\).** If
\(E_{\mathrm{far},k}=1_{\{|\arg\lambda|\ge\delta\}}(R_k)\), then
\[
\|E_{\mathrm{far},k}f\|_2+
\|T_k^*E_{\mathrm{far},k}f\|_J
       \le C(t+\sqrt\tau L_\tau).                              \tag{8}
\]
This includes every channel near \(R=-1\), even when its \(A_k\)
eigenvalue is close to zero. The remaining issue is near \(R=1\).

**A uniform reduction to the complete finite coefficient defect.** Put
\[
e=T_k^*f-q_k,\qquad
d_{\tau,k}=b_k-Z_k^*\Pi_k f .                                  \tag{9}
\]
Then \(r_k=O(t)\), \(\|e\|_J\le C\sqrt\tau L_\tau\), and
\[
\boxed{\begin{split}
\|d_{\tau,k}\|_J&\le C\rho+C\sqrt\tau L_\tau,\\
\rho&\le C\bigl(\|d_{\tau,k}\|_J+t+\sqrt\tau L_\tau\bigr).
\end{split}}                                                  \tag{10}
\]
The proof uses \(D_k\ge\eta I/2\) and exact \(Q_k\)-orthogonality of
the two projected sources. It does not assume a uniform positive
lower bound for \(Q_k\) on a moving source complement.

Here is the exact finite matrix in (9). Suppress \(k\). For every
distinct \( -\varepsilon_i<0\) of \(A\) represented in the actual arc,
let the columns of \(\mathbf B_i\) be \(Z^*v\) for a basis of its
**arc-selected** eigenspace. Put
\[
K(x)=I_{\mathcal B}-Z^*\mathscr R_xZ,\quad
Y_i=\mathscr R_{\varepsilon_i}Z\mathbf B_i,\quad
Y=[Y_i],\quad\mathbf B=[\mathbf B_i],\quad
G=Y^*Y=\bigoplus_i\mathbf B_i^*K'(\varepsilon_i)\mathbf B_i,
                                                               \tag{11}
\]
\[
\ell=Y^*f,\quad
\mathscr L_\tau=Y^*\mathscr R_\tau Z,\quad
\mathscr S_\tau=Y^*\mathscr R_\tau Y,\quad
\mathsf E=\bigoplus_i\varepsilon_i I.
                                                               \tag{12}
\]
One has \(G>0\), \(\Pi=YG^{-1}Y^*\), \(Z^*Y=\mathbf B\), and
\[
d_{\tau,k}=b_k-\mathbf BG^{-1}\ell.                            \tag{13}
\]
All matrices act in the actual full badspace or actual selected channel
space. An empty arc uses zero-column matrices and \(d_{\tau,k}=b_k\).

The compatibility remainder is controlled after the whole projection:
\[
f=\mathscr R_\tau Zb_k+\mathscr R_\tau T_kr_k,\qquad
\|\mathscr R_\tau T_kr_k\|_2\le C t/\sqrt\tau .                \tag{14}
\]
Consequently, for
\[
\widehat d_{\tau,k}
       =(I_{\mathcal B}-\mathbf BG^{-1}\mathscr L_\tau)b_k,
\]
\[
\|d_{\tau,k}-\widehat d_{\tau,k}\|_J\le Ct/\sqrt\tau,
\quad
\rho\le C\bigl(\|\widehat d_{\tau,k}\|_J
                  +t+\sqrt\tau L_\tau+t/\sqrt\tau\bigr).       \tag{15}
\]
Thus along \(\tau=t^\beta\), \(0<\beta<2\), the compatibility
remainder has an explicit positive power rate. It is estimated, not
deleted. For any \(\beta>0\), (10) says that a positive power bound
for \(\rho\) is equivalent to some positive power bound for the
**exact** \(d_{\tau,k}\). For \(0<\beta<2\) the same equivalence
holds with \(\widehat d_{\tau,k}\), allowing different positive
exponents in the two directions.

**The remaining scale and spanning defect.** The exact block identity is
\[
\boxed{\mathscr L_\tau\mathbf B
       =G+\mathscr S_\tau(\mathsf E-\tau I).}                  \tag{16}
\]
The columns of \(\mathbf B\) are independent. When the arc is nonempty,
define
\[
a_B=(\mathbf B^*\mathbf B)^{-1}\mathbf B^*b_k,\qquad
b_\perp=b_k-\mathbf B a_B.
\]
Then
\[
\boxed{\widehat d_{\tau,k}
 =(I-\mathbf BG^{-1}\mathscr L_\tau)b_\perp
 -\mathbf BG^{-1}\mathscr S_\tau(\mathsf E-\tau I)a_B.}         \tag{17}
\]
In particular \(\|\widehat d_{\tau,k}\|_J\ge\|b_\perp\|_J\).
Even exact spanning \(b_k\in\operatorname{ran}\mathbf B\) leaves
the second term. Neither its smallness nor uniform bounds for the
individual inverses in (17) are asserted. The off-diagonal blocks of
\(\mathscr S_\tau\), \(\mathbf B^*\mathbf B\), and the angular/source
Sobolev Gram matrices are all retained.

## 3. First unproved arrow and status

For the actual fixed pair and full compatible \(\alpha\), no estimate
has been obtained that makes (13), or (17) in the regime \(0<\beta<2\),
small at a sufficient rate along one side of \(k_0\). Establishing such
a bound is the remaining arrow. A source-frame spanning statement alone
does not supply the second term of (17) or the amplification of
\(b_\perp\). The actual crossing side and the count of all near-one
channels are separate unproved inputs when needed.

This derivation does not refute the requested estimate. It proves no
atomic rank bound, no pure-\(p\) exclusion, no full-shell identification
\(\ker Q_{k_0}=E\), and no N/X/CB/SC uniqueness theorem. The complete
smooth remainder and the same-pair time-reversal mechanism of fact
`80586ba8c9e84cbe` remain admissible. There is no new geometry, physical
incidence, abstract counterexample sequence, computation, or gate call.
