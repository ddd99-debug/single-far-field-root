# R019 entire auxiliary pairs have full order-zero atomic image

Fix a real number \(k>0\) and a vector \(d\in\mathbb S^2\), before selecting
any obstacles, and write \(p(x)=e^{ikd\cdot x}\). Surface measure on
\(\mathbb S^2\) is the ordinary area measure \(d\omega\), of total mass
\(4\pi\). For a complex distribution \(\alpha\) on the sphere define
\[
 H_k\alpha(x)=\langle\alpha(\omega),e^{ik\omega\cdot x}\rangle.
\]
Distributional pairings are linear in their test function. A smooth function
on the sphere is identified with its density relative to \(d\omega\).
The symbol \(\delta_v\), for \(v\in\mathbb S^2\), denotes point evaluation
at \(v\). Define the antilinear antipodal conjugation \(\mathcal C\) by
\[
 \langle\mathcal C\alpha,\varphi\rangle
 =\overline{\langle\alpha,\omega\mapsto\overline{\varphi(-\omega)}\rangle};
 \qquad (\mathcal C h)(\omega)=\overline{h(-\omega)}.
\]

For each pair \(D_-,D_+\subset\mathbb R^3\) of nonempty bounded open sets
with path-connected materials, connected complete compact smooth embedded
one-sided boundaries \(\Gamma_-,\Gamma_+\), connected own exteriors
\(G_\pm=\mathbb R^3\setminus\overline{D_\pm}\), and
\(\overline{D_-}\Subset D_+\), make the following definitions. Put
\[
 \Omega=D_+\setminus\overline{D_-},\qquad
 E=\{e\in H^1_0(\Omega;\mathbb C):(\Delta+k^2)e=0\}.
\]
This is the complete complex Dirichlet eigenspace, with no multiplicity
or nonresonance restriction. Let \(\nu_\pm\) point out of the respective
materials and define, using the same \(e\in E\),
\[
 q_e=\partial_{\nu_-}e|_{\Gamma_-},\quad
 r_e=\partial_{\nu_+}e|_{\Gamma_+},\quad
 S_\pm\rho(x)=\int_{\Gamma_\pm}
        \frac{e^{ik|x-y|}}{4\pi|x-y|}\rho(y)\,dS_y,
 \quad g_e=(S_+r_e)|_{D_+}.
\]
The conormals are taken from the shell in the indicated material-normal
directions. Let \(E_{\rm ent}\) consist of those \(e\in E\) for which
\(g_e\) has an entire tempered Helmholtz extension \(H_k\alpha_e\).
The angular distribution, when it exists, is unique. Put
\[
 K=\{\alpha_e:e\in E_{\rm ent}\},\quad K_0=K\cap C^\infty(\mathbb S^2),
 \quad K_d=K\cap\bigl(\operatorname{span}_{\mathbb C}
     \{\delta_d,\delta_{-d}\}+C^\infty(\mathbb S^2)\bigr),
 \quad A_d(a_0\delta_d+b_0\delta_{-d}+h)=(a_0,b_0).
\]
All these spaces refer to one fixed pair of obstacles at a time.

Here is the historical existence result used in the conclusion below.
It is the entire-incidence theorem of R019, Module I K, equation K10
and its scoped theorem, in the minimal corrected proof of C093--C095
(SHA256 cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff).
Write \(j_\ell,y_\ell\) for the spherical Bessel functions,
\(\mathsf h_\ell=j_\ell+i y_\ell\), \(P_3(z)=(5z^3-3z)/2\), and set
\[
 T_0=\frac{-15+\sqrt{160\pi^2-375}}4,\qquad
 a=-\pi+\sqrt{\pi^2+T_0},\qquad b=a+2\pi.
\]
For \(u\in[2/25,9/100]\), \(\chi\in\mathbb R/(2\pi\mathbb Z)\),
and \(\zeta=u+i/10\), define the globally entire function
\[
 q_{0;k,d}(u,\chi)(x)=e^{i\chi}
 \left[-i\mathsf h_0(a)j_0(k|x|)
       -i\zeta\mathsf h_3(a)j_3(k|x|)
                    P_3\left(\frac{d\cdot x}{|x|}\right)\right],
\]
with its regular value at \(x=0\). R019 proves the existence of
\(\varepsilon>0\) such that for every real \(t\) with
\(0<|t|<\varepsilon\) there are \(u_t\in(2/25,9/100)\), a phase
\(\chi_t\), and two distinct strictly nested positively separated
real-analytic deformations \(D_{-,t},D_{+,t}\) of the balls of radii
\(a/k,b/k\). These are bounded domains diffeomorphic to balls, with
connected complete boundaries and connected own exteriors. There is
one genuine outgoing field \(s_t\) on the complete exterior of
\(D_{-,t}\), smooth up to its wall, such that
\[
 f_t=(1-t)q_{0;k,d}(u_t,\chi_t)+t p,\qquad U_t=f_t+s_t
\]
vanishes on both complete walls. The same \(s_t\), restricted to the
outer exterior, is the scattered field for \(D_{+,t}\). The result is
local in \(t\); it asserts neither \(t=1\) nor a continuous selection of
\((u_t,\chi_t)\). Its complete carrying Module I proof, with the
Leibniz correction and all original certificates, is appended to this
proof. Historical review outcomes are provenance, not proof premises.

**Theorem.** For every fixed \(k,d\) above, every sufficiently small
nonzero real \(t\), and every fixed pair and field supplied by this
R019 theorem, define
\[
 \begin{split}
 h_t(\omega)&=\frac{(1-t)e^{i\chi_t}}{4\pi}
   \left[-i\mathsf h_0(a)
       +(u_t+i/10)\mathsf h_3(a)P_3(d\cdot\omega)\right],\\
 \alpha_t&=t\delta_d+h_t,\qquad
 e_t=U_t|_{\Omega_t},\qquad \Omega_t=D_{+,t}\setminus\overline{D_{-,t}},\\
 F_t(\theta)&=-\int_{\Gamma_{+,t}}e^{-ik\theta\cdot y}r_{e_t}(y)\,dS_y
             =-\int_{\Gamma_{-,t}}e^{-ik\theta\cdot y}q_{e_t}(y)\,dS_y,\\
 c_k&=\frac{k}{8\pi^2},\qquad
 \widetilde h_t=\mathcal C h_t-i c_k\mathcal C F_t,\qquad
 \alpha_t^\sharp=\overline t\,\delta_{-d}+\widetilde h_t.
 \end{split}                                                    \tag{S1}
\]
Then \(h_t,\widetilde h_t\in C^\infty(\mathbb S^2)\), and the actual
shell fields satisfy
\[
 e_t,\overline{e_t}\in E_{\rm ent},\qquad
 \alpha_{e_t}=\alpha_t,\qquad
 \alpha_{\overline{e_t}}=\alpha_t^\sharp.                         \tag{S2}
\]
In particular, on this same fixed geometry,
\[
 A_d\alpha_t=(t,0),\quad A_d\alpha_t^\sharp=(0,\overline t),
 \qquad A_d(K_d)=\mathbb C^2,\qquad \dim_{\mathbb C}A_d(K_d)=2.   \tag{S3}
\]
The layer identities include their domains and their complete sources:
\[
 S_+r_{e_t}=f_t\text{ in }D_{+,t},\qquad
 S_+r_{e_t}=-s_t\text{ in }G_{+,t},\qquad
 S_-q_{e_t}=f_t\text{ in }D_{-,t},\qquad
 S_-q_{e_t}=-s_t\text{ in }G_{-,t}.                              \tag{S4}
\]
Here \(F_t\) is exactly the common complete complex FF4 far field,
\(s_t(R\theta)=e^{ikR}F_t(\theta)/(4\pi R)+O(R^{-2})\).
The outgoing field associated with \(\overline{e_t}\) is
\(-S_-\overline{q_{e_t}}\) on \(G_{-,t}\); its incidence is
\(H_k\alpha_t^\sharp\), and its total field is \(\overline{U_t}\).
Thus no incoming scattered field is mislabeled as outgoing.

For an orthonormal basis \(Y_{\ell m}\) of spherical harmonics in
\(L^2(\mathbb S^2,d\omega)\), set
\(\beta_{\ell m}=\langle\beta,\overline{Y_{\ell m}}\rangle\).
For the two fixed profiles \(\beta_1=\alpha_t,\beta_2=\alpha_t^\sharp\)
and integers \(L\ge2\), define the critical truncated Gram matrix
\[
 G_L(i,j)=\sum_{\ell=0}^L\sum_{m=-\ell}^{\ell}
 \frac{(\beta_i)_{\ell m}\overline{(\beta_j)_{\ell m}}}
      {1+\ell(\ell+1)}.
\]
One has
\[
 \det G_L=\frac{|t|^4}{4\pi^2}(\log L)^2+O_t(\log L),          \tag{S5}
\]
where the implied constant may depend on the chosen fixed pair and
profiles. Consequently the universal C135 candidate
\(\dim_{\mathbb C}A_d(K_d)\le1\), and the universal corresponding
\(o((\log L)^2)\) Gram determinant assertion for fixed compatible
profiles, are false even for these analytic ball-shaped CB pairs.

The exact remaining pure-plane distinction is
\[
 \delta_d\in K\quad\Longleftrightarrow\quad h_t/t\in K_0       \tag{S6}
\]
on the same fixed deformed pair. Neither side of (S6) is asserted here.
In particular (S3) is not a claim of equal far fields for the sole unit
plane \(p\). No compatibility of \(q_0\) on the undeformed base pair is
transported to the deformed pair, and no extension to \(t=1\) is made.
The general N/X exclusions and the original CB/SC uniqueness targets
remain open.
