# Conditional affine-source interface on a fixed complete nested pair

Fix a real number \(k>0\) and \(d\in\mathbb S^2\) before choosing the
geometry. All sphere integrals use ordinary area \(d\omega\), of total
mass \(4\pi\). For a complex distribution \(\beta\) on \(\mathbb S^2\),
with pairing linear in the test function, define
\[
 H_k\beta(x)=\langle\beta(\omega),e^{ik\omega\cdot x}\rangle,
 \qquad p(x)=H_k\delta_d(x)=e^{ikd\cdot x}.
\]
Here \(\delta_v\) means evaluation at \(v\in\mathbb S^2\); a smooth
function denotes its density relative to \(d\omega\). Define the
antilinear antipodal conjugation \(\mathcal C\) by
\[
 \langle\mathcal C\beta,\varphi\rangle
 =\overline{\langle\beta,\omega\mapsto
                   \overline{\varphi(-\omega)}\rangle},
 \qquad \mathcal C h(\omega)=\overline{h(-\omega)}.
\]

Let \(D_-,D_+\subset\mathbb R^3\) be nonempty bounded open sets with
path-connected materials, connected complete compact \(C^\infty\)
embedded one-sided boundaries \(\Gamma_-,\Gamma_+\), connected own
exteriors \(G_\pm=\mathbb R^3\setminus\overline{D_\pm}\), and strict
nesting \(\overline{D_-}\Subset D_+\). This is one fixed legal original
CB pair. Set
\[
 \Omega=D_+\setminus\overline{D_-},\qquad
 E=\{v\in H^1_0(\Omega;\mathbb C):(\Delta+k^2)v=0
                                      \text{ weakly in }\Omega\}.
\]
The space \(E\) is the complete complex Dirichlet eigenspace; no mode,
kernel, multiplicity, or real-frequency resonance is excluded.
Let \(\nu_\pm\) point out of the respective materials. For every
\(v\in E\), using its smooth representative up to the walls, define
\[
 q_v=\partial_{\nu_-}v|_{\Gamma_-},\qquad
 r_v=\partial_{\nu_+}v|_{\Gamma_+},\qquad
 \Phi_k(z)=\frac{e^{ik|z|}}{4\pi|z|},\qquad
 S_\pm\rho(x)=\int_{\Gamma_\pm}\Phi_k(x-y)\rho(y)\,dS_y.
\]
These derivatives are taken from the shell, in the indicated
material-normal directions. Put \(g_v=(S_+r_v)|_{D_+}\).
Let \(E_{\rm ent}\) consist of those \(v\in E\) for which \(g_v\)
equals \(H_k\alpha_v\) on \(D_+\) for a distribution \(\alpha_v\)
on \(\mathbb S^2\). Such a field has an entire holomorphic extension
to \(\mathbb C^3\) whose restriction to \(\mathbb R^3\) is tempered;
the angular distribution is unique. Define
\[
 \begin{split}
 K&=\{\alpha_v:v\in E_{\rm ent}\},\qquad
 K_0=K\cap C^\infty(\mathbb S^2),\\
 K_d&=K\cap\bigl(\operatorname{span}_{\mathbb C}
          \{\delta_d,\delta_{-d}\}+C^\infty(\mathbb S^2)\bigr),\\
 A_d(a\delta_d+b\delta_{-d}+w)&=(a,b),
 \quad a,b\in\mathbb C,\quad w\in C^\infty(\mathbb S^2).
 \end{split}
\]
The decomposition defining \(A_d\) is unique. All these spaces and
maps refer to this same fixed pair.

Take any \(t\in\mathbb C\setminus\{0\}\) and any
\(h\in C^\infty(\mathbb S^2)\), and put
\[
 \alpha=t\delta_d+h,\qquad f=H_k\alpha=tp+H_kh.
\]
The substantive hypothesis is the existence of **one actual field**
\(s\), smooth on \(G_-\) and smoothly up to its whole boundary,
such that
\[
 (\Delta+k^2)s=0\text{ on all }G_-,\qquad
 \partial_Rs(R\theta)-ik s(R\theta)=o(R^{-1})
                  \text{ uniformly in }\theta\in\mathbb S^2,
 \qquad U:=f+s=0\text{ on all }\Gamma_-\cup\Gamma_+.
 \tag{H}
\]
The restriction of \(s\) to \(G_+\) is this same field. Existence in
(H) is assumed, not proved. No conclusion below asserts that any
\(t,h\), or any pair, satisfies (H).

Under these hypotheses the following conclusions hold together.

1. Put \(e=U|_\Omega\). Then \(e\in E_{\rm ent}\) and
\(\alpha_e=\alpha\). The complete layer identities, on both sides
of both walls, are
\[
 \begin{array}{ll}
 S_+r_e=f\text{ on }D_+, & S_+r_e=-s\text{ on }G_+,\\
 S_-q_e=f\text{ on }D_-, & S_-q_e=-s\text{ on }G_-.
 \end{array}                                                   \tag{1}
\]
For every \(v\in E\), the full shell identity is
\[
 v=S_+r_v-S_-q_v\text{ in }\Omega,\qquad
 0=S_+r_v-S_-q_v\text{ on }\mathbb R^3\setminus\overline\Omega.
 \tag{2}
\]
No inverse of a real-frequency boundary layer operator is used.

2. The common complete complex FF4 far field of \(s\) is the smooth
function
\[
 F(\theta)=-\int_{\Gamma_-}e^{-ik\theta\cdot y}q_e(y)\,dS_y
           =-\int_{\Gamma_+}e^{-ik\theta\cdot y}r_e(y)\,dS_y,
 \qquad
 s(R\theta)=\frac{e^{ikR}}{4\pi R}F(\theta)+O(R^{-2}).          \tag{3}
\]
Set
\[
 c_k=\frac{k}{8\pi^2},\qquad
 \widetilde h=\mathcal C h-i c_k\mathcal C F,\qquad
 \alpha^\sharp=\overline t\,\delta_{-d}+\widetilde h,
 \qquad f^\sharp=H_k\alpha^\sharp.
 \tag{4}
\]
Then \(\widetilde h\) is smooth and
\[
 \overline e\in E_{\rm ent},\qquad
 \alpha_{\overline e}=\alpha^\sharp.                          \tag{5}
\]
The actual new outgoing field is
\[
 s^\sharp=-S_-\overline{q_e}\quad\text{on }G_-,\qquad
 s^\sharp=-S_+\overline{r_e}\quad\text{on }G_+,
 \qquad f^\sharp+s^\sharp=\overline U\quad\text{on }G_-.
 \tag{6}
\]
It has FF4 far field \(\mathcal C F\). In addition,
\(S_+\overline{r_e}=f^\sharp\) on \(D_+\) and
\(S_-\overline{q_e}=f^\sharp\) on \(D_-\).
The smooth correction in (4) is retained in full; \(\overline s\)
is not used as the new outgoing field.

3. On this same geometry,
\[
 A_d\alpha=(t,0),\qquad A_d\alpha^\sharp=(0,\overline t),
 \qquad A_d(K_d)=\mathbb C^2.                                 \tag{7}
\]
For an area-orthonormal spherical-harmonic basis \(Y_{\ell m}\)
of degree \(\ell\), \(-\ell\le m\le\ell\), set
\(\beta_{\ell m}=\langle\beta,\overline{Y_{\ell m}}\rangle\).
For the two fixed profiles \(\beta_1=\alpha,\beta_2=\alpha^\sharp\)
and each integer \(L\ge2\), define
\[
 G_L(i,j)=\sum_{\ell=0}^L\sum_{m=-\ell}^{\ell}
   \frac{(\beta_i)_{\ell m}\overline{(\beta_j)_{\ell m}}}
        {1+\ell(\ell+1)},\qquad i,j\in\{1,2\}.
\]
Then
\[
 \det G_L=\frac{|t|^4}{4\pi^2}(\log L)^2+O(\log L).            \tag{8}
\]
The implied constant may depend on the fixed data and pair, including
\(t,h,s\). No uniform assertion as those data vary is made.

4. The exact same-pair pure-plane condition is
\[
 \delta_d\in K\quad\Longleftrightarrow\quad h/t\in K_0.       \tag{9}
\]
Neither membership in (9) is asserted. This is a conditional
source-to-rank theorem; it supplies no instance of (H), no
unconditional counterexample to a universal rank assertion, and no
counterexample or proof for the original coefficient-one pure-plane
CB uniqueness problem.
