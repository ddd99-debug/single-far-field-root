# Conditional interface for a supplied actual pair

AUTHOR_UNVERIFIED CONDITIONAL CONSUMER. This version has not been separately submitted and is not a fact. The sole native submission of the existence-based theorem was rejected with zero critical errors and three source-certificate gaps. The reviewer found no error in the conditional interface calculations, but no accepted fact was created.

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

The following field is the one used by the historical R019 K10 theorem. Here the pair and actual common field are explicit hypotheses; their existence is not proved or asserted.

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
with its regular value at \(x=0\). Assume that a nonzero real number
\(t\), a number \(u_t\in(2/25,9/100)\), a phase
\(\chi_t\in\mathbb R/(2\pi\mathbb Z)\), and one fixed legal pair as
defined above are supplied. Denote that single pair also by
\(D_{-,t},D_{+,t}\); the subscript does not assert a parameter family.
Assume that a genuine outgoing Helmholtz field \(s_t\), smooth up to
the inner wall, is supplied on the whole \(G_{-,t}\), and that
\[
 f_t=(1-t)q_{0;k,d}(u_t,\chi_t)+tp,\qquad U_t=f_t+s_t
\]
vanishes on both complete walls. Its restriction to \(G_{+,t}\)
uses the same outgoing field. These are substantive assumptions.
The historical origin of a proposed instance does not discharge
them in this conditional statement.

**Conditional theorem.** Under these supplied-pair assumptions, define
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
profiles. Consequently such a supplied actual pair violates
\(\dim_{\mathbb C}A_d(K_d)\le1\) and the corresponding
\(o((\log L)^2)\) Gram determinant assertion for fixed compatible
profiles. This conditional theorem does not by itself establish
an instance or an unconditional counterexample to a universal claim.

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
