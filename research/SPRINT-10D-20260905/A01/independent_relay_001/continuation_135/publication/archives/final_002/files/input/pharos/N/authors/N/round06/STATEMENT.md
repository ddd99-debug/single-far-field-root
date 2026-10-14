# Original-source regularity and the exact full-resonance trace cost

Stage 20261014T075449Z; worker stage11r2n; controlled round04.
Execution backend: PHAROS. **AUTHOR_UNVERIFIED — one complete candidate.**
No fact_submit is authorized or made in this preparation. The proof is
PROOF.md; no main note, helper opinion, or earlier author draft is a premise.

## Fixed physical setting and definitions

Fix \(k>0\) and \(d\in S^2\) before choosing the obstacles, and retain
\(p(x)=e^{ikd\cdot x}\), with coefficient exactly one. Let \(D_-,D_+\)
be nonempty bounded open subsets of \(\mathbb R^3\), with path-connected
materials, connected complete compact embedded one-sided \(C^\infty\)
boundaries \(\Gamma_-,\Gamma_+\), and connected own exteriors
\(G_\pm=\mathbb R^3\setminus\overline{D_\pm}\). Assume
\(\overline{D_-}\Subset D_+\). Let the actual fields \(U_\pm=p+s_\pm\)
solve \((\Delta+k^2)U_\pm=0\) in their complete own exteriors, vanish on
their complete walls, and have outgoing scattered fields with equal
complete complex far fields in the normalization
\[
s_\pm(R\omega)=\frac{e^{ikR}}{4\pi R}F_{\rm far}(\omega)+O(R^{-2}).
\]
Set \(\Omega=D_+\setminus\overline{D_-}\), \(L=\Delta+k^2\), and
\(U=U_-\). The actual matching field is smooth on \(\overline\Omega\),
vanishes on both walls, and equals \(U_+\) in \(G_+\). Put
\[
q=\partial_{\nu_-}U,\qquad r=\partial_{\nu_+}U,
\]
where \(\nu_\pm\) point out of the respective materials. The shell normal
is \(-\nu_-\) at the inner wall and \(\nu_+\) at the outer wall.

Let \(Z=\{x\in\Omega:U(x)=0\}\), \(\rho=|U|\) on \(\Omega\), and let
\(\widetilde\rho\) denote its zero extension to \(\mathbb R^3\). Define
\[
J=\operatorname{Im}(\overline U\nabla U),\qquad
a=|J|^2/\rho^3\ \hbox{on }\Omega\setminus Z,\quad a=0\ \hbox{on }Z,
\qquad \mu=\rho a.
\]
Here \(\mu\) is a function, not the positive-part measure used in other
project statements. Let \(\mathcal R\) be the set of interior zero
points near which \(Z\) is an embedded real analytic hypersurface and
\(\nabla U\ne0\). For either orientation put
\(a_{\mathcal R}=\partial_{n_{\mathcal R}}U\), and define
\[
\begin{split}
\sigma_{\mathcal R}&=2|a_{\mathcal R}|\mathcal H^2|_{\mathcal R},\\
\sigma&=\sigma_{\mathcal R}+|q|\,dS|_{\Gamma_-}
                           +|r|\,dS|_{\Gamma_+},\\
\nu&=a\,1_\Omega dx+\sigma.
\end{split}
\]
The accepted amplitude input is
\(L\widetilde\rho=\nu\ge0\), with \(\widetilde\rho\) compactly supported
and Lipschitz, \(a\in L^1(\Omega)\), and no additional measure on
\(Z\setminus\mathcal R\) or either wall-critical set.
The locus \(\mathcal R\) is allowed to be empty.

Let
\[
\mathcal E=\{z\in H^1_0(\Omega;\mathbb C):Lz=0\}
\]
be the entire complex Dirichlet eigenspace, retaining every multiplicity.
For \(z\in\mathcal E\), set
\(q_z=\partial_{\nu_-}z|_{\Gamma_-}\) and
\(r_z=\partial_{\nu_+}z|_{\Gamma_+}\), using the same material normals.
Write \(\operatorname{Tr}_\pm\) for the two wall traces.
Write \(\vartheta=U/|U|\in S^1\) off \(Z\), with an arbitrary value on
the zero \(a\,dx\)-measure set \(Z\). In
\(H_a=L^2(\Omega,a\,dx;\mathbb C)\), let \(T_a\) be the closed subspace
of functions of \(\vartheta\), and let \(P_a\) be its orthogonal
conditional expectation. All Hermitian pairings are linear first.
Consider the minimization over the entire \(\mathcal E\)
\[
\min_{e\in\mathcal E}\|(I-P_a)(p-e)\|_{H_a}^2.
\]
The unique minimizer asserted below is denoted \(e_a\). Set
\[
\phi_a=P_a(p-e_a),\quad
\psi_a=p-e_a-\phi_a,\quad f_a=a\psi_a,\quad
\delta_a^2=\|\psi_a\|_{H_a}^2,\quad
F_a(w)=\int_\Omega a\psi_a\overline w\,dx.
\]
The function \(\phi_a\) here means its pullback to \(\Omega\); a circle
representative is only determined almost everywhere for
\(\vartheta_*(a\,dx)\).

Let \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\), so \(L\Phi_k=-\delta_0\), and
let \(K_-\) be the complete outgoing Dirichlet solution operator in
\(G_-\). Let \(\mathcal G_-(x,y)\) be its outgoing Dirichlet Green
kernel, normalized by \(L_x\mathcal G_-(x,y)=-\delta_y\).
With \(f_a\) extended by zero, define
\[
W=\Phi_k*f_a,\qquad v_a=W-K_-(\operatorname{Tr}_-W).
\]
Let \(t_a=\operatorname{Tr}_+v_a\), let \(\mathcal A_a\) be the FF4 far
field of this outgoing response, and let \(\Lambda_+^{\rm out}\) be the
material-normal outgoing exterior Dirichlet-to-Neumann map at \(\Gamma_+\).
Weak conormals \(q_{v_a},r_{v_a}\) use the full functional \(F_a\)
specified above, not an arbitrary extension of an \(H^{-1}(\Omega)\)
functional.

For \(\varepsilon>0\), put on the closed shell
\[
\begin{split}
\rho_\varepsilon&=(\rho^2+\varepsilon^2)^{1/2},\\
V_\varepsilon&=(\Delta\rho_\varepsilon+k^2\rho_\varepsilon)/
                    \rho_\varepsilon\\
&=\frac{\mu}{\rho^2+\varepsilon^2}
 +\frac{\varepsilon^2|\nabla\rho|^2}{(\rho^2+\varepsilon^2)^2}
 +\frac{k^2\varepsilon^2}{\rho^2+\varepsilon^2},\\
\mathscr E_\varepsilon(w)&=\int_\Omega
       \rho_\varepsilon^2|\nabla(w/\rho_\varepsilon)|^2\,dx,\\
\mathscr P_\varepsilon(w)&=\int_\Omega V_\varepsilon|w|^2\,dx,\\
Q(w,z)&=\int_\Omega(\nabla w\cdot\nabla\overline z-k^2w\overline z)\,dx,
\qquad Q(w)=Q(w,w),\\
dm_\varepsilon&=1_\Omega
  \frac{\varepsilon^3|\nabla\rho|^2}
       {(\rho^2+\varepsilon^2)^2}\,dx.
\end{split}
\]
The displayed expression for \(V_\varepsilon\) is an almost-everywhere
identity; its left side is smooth and bounded for each fixed positive
\(\varepsilon\). **The regulator \(\rho_\varepsilon\) is not zero
extended.** If an ambient extension is wanted it is
\((\widetilde\rho^2+\varepsilon^2)^{1/2}\), equal to \(\varepsilon\)
outside the shell. It equals \(\varepsilon\) and has zero normal
derivative on both physical walls.

## Theorem

**A. Complete original-source entrance.**
The minimizer \(e_a\) exists and is unique,
\(\psi_a\in L^\infty(a\,dx)\), and
\[
\delta_a^2>0,\qquad F_a(\mathcal E)=0,\qquad
P_a\psi_a=0,\qquad F_a(p)=\delta_a^2.
\]
The source is precisely \(f_a\in L^1(\Omega)\); its zero extension is a
compactly supported member of \(H^{-1}(\mathbb R^3)\).
Its literal integral \(F_a(w)\) is absolutely convergent and continuous
on **all** \(H^1(\Omega)\). In fact there are continuous trace maps for
\(\nu,a\,dx,\sigma\), independent of the chosen bounded \(H^1\) shell
extension, satisfying
\[
\|\operatorname{Tr}_\nu w\|_{L^2(\nu)}^2\le C\|w\|_{H^1(\Omega)}^2.
\]
The \(a\,dx\) trace is the Lebesgue representative; the surface traces
are the ordinary traces on the complete walls and on every regular
interior sheet. For all centers \(x\) and \(0<s\le1\),
\[
\nu(B_s(x))\le Cs^2,\qquad
\int_{\Omega\cap B_s(x)}|f_a|\le C_as^2,\qquad
\int_{|x-y|<s}\frac{|f_a(y)|}{|x-y|}\,dy\le2C_as.
\]
The field \(v_a\) is the unique outgoing response in \(G_-\) belonging
to \(H^1\) on every bounded fluid truncation, including the inner-wall
collar, with \(Lv_a=-f_a\) and zero complete inner trace. Global
\(H^1(G_-)\) membership is not asserted. For every compact
\(K\Subset G_-\), for sufficiently small
\(h=|x-x'|>0\) and \(x,x'\in K\),
\[
|v_a(x)-v_a(x')|\le C_Kh(1+|\log h|).
\]
It has a continuous representative throughout \(G_-\). This includes
a neighborhood of the **entire** \(\Gamma_+\), including \(r=0\), and
every compact interior nodal set. The actual outgoing Green integral
\[
v_a(x)=\int_\Omega \mathcal G_-(x,y)f_a(y)\,dy
\]
is absolutely convergent there and has this literal meaning.
No global \(C^1\) assertion is made.

With the duality linear in its conormal slot, the full weak Green law is
\[
Q(v_a,w)-F_a(w)
 =\langle r_{v_a},\operatorname{Tr}_+w\rangle
   -\langle q_{v_a},\operatorname{Tr}_-w\rangle,\qquad
r_{v_a}=\Lambda_+^{\rm out}t_a.                         \tag{A}
\]
In particular
\[
\int_{\Gamma_+}t_a\overline{r_z}\,dS=0\quad(z\in\mathcal E),\qquad
Q(v_a)=\operatorname{Re}F_a(v_a)+
 \operatorname{Re}\langle\Lambda_+^{\rm out}t_a,t_a\rangle.
\]
All shell eigenvalues below, at, and above \(k^2\) remain in the
spectral reconstruction in the proof.

**B. Closed-shell regulator measures and every fixed \(H^1\) function.**
As measures on \(\mathbb R^3\) supported on \(\overline\Omega\),
\[
m_\varepsilon\rightharpoonup\frac\pi4\sigma,\qquad
\varepsilon V_\varepsilon1_\Omega dx
                  \rightharpoonup\frac\pi4\sigma.       \tag{B1}
\]
For \(0<\varepsilon\le1\), uniformly in \(\varepsilon\),
\[
\int_\Omega|w|^2\,dm_\varepsilon+
 \varepsilon\mathscr P_\varepsilon(w)
 \le C\|w\|_{H^1(\Omega)}^2,\qquad w\in H^1(\Omega).
\]
For **every fixed** \(w\in H^1(\Omega;\mathbb C)\),
\[
\begin{split}
\mathscr E_\varepsilon(w)-\mathscr P_\varepsilon(w)&=Q(w),\\
\lim_{\varepsilon\downarrow0}\int|w|^2dm_\varepsilon
=\lim_{\varepsilon\downarrow0}\varepsilon\mathscr P_\varepsilon(w)
=\lim_{\varepsilon\downarrow0}\varepsilon\mathscr E_\varepsilon(w)
&=\frac\pi4\|\operatorname{Tr}_\sigma w\|_{L^2(\sigma)}^2. \tag{B2}
\end{split}
\]
These also have polarized versions for two fixed \(H^1\) functions.
The right side includes
\(\frac\pi4\int_{\Gamma_-}|q||\operatorname{Tr}_-w|^2\),
\(\frac\pi4\int_{\Gamma_+}|r||\operatorname{Tr}_+w|^2\), and
\(\frac\pi2\int_{\mathcal R}|a_{\mathcal R}|
|\operatorname{Tr}_{\mathcal R}w|^2\). The limiting measure is tested
on the closed shell and is never restricted to the open shell after
taking the limit.

**C. Sharp minimum over the whole resonance space.**
For every fixed \(w\in H^1(\Omega;\mathbb C)\) and every
\(\varepsilon>0\), the minimum of
\(\mathscr E_\varepsilon(w+z)\) over \(z\in\mathcal E\) is attained
at a unique \(z_\varepsilon(w)\). As \(\varepsilon\downarrow0\),
\[
\|z_\varepsilon(w)\|_{H^1}=O(\varepsilon^{-1/2}),\qquad
\varepsilon Q(w+z_\varepsilon(w))=O(\sqrt\varepsilon),
\]
and
\[
\boxed{
\begin{split}
\lim_{\varepsilon\downarrow0}\varepsilon
       \min_{z\in\mathcal E}\mathscr E_\varepsilon(w+z)
=\frac\pi4\bigg[&
 \int_{\Gamma_-}|q||\operatorname{Tr}_-w|^2\,dS+
 \int_{\Gamma_+}|r||\operatorname{Tr}_+w|^2\,dS\\
 &+\min_{z\in\mathcal E}
   \int_{\mathcal R}2|a_{\mathcal R}|
       |\operatorname{Tr}_{\mathcal R}(w+z)|^2\,d\mathcal H^2
\bigg].
\end{split}}                                                   \tag{C}
\]
There is no equation or source-orthogonality hypothesis on \(w\).
The space
\[
\mathcal K=\ker(\operatorname{Tr}_{\mathcal R}:\mathcal E
                                      \longrightarrow L^2(\sigma_{\mathcal R}))
\]
is retained in full, including when \(\mathcal K=\mathcal E\).
No \(O(1)\) bound on its minimizing coefficients is assumed or asserted;
the proof permits unbounded growth within the stated
\(O(\varepsilon^{-1/2})\) bound. No physical example with divergent
coefficients is claimed.
For any fixed Hilbert complement \(\mathcal H\) of \(\mathcal K\) in
\(\mathcal E\), the \(\mathcal H\)-components of \(z_\varepsilon(w)\)
are bounded. Every cluster point is a minimizer of the limiting nodal
trace distance.

For a real-valued basis \(e_1,\ldots,e_m\) whose complex span is all of
\(\mathcal E\), define the **full** nodal Gram matrix and column
\[
G_{ij}=\int_{\mathcal R} e_i e_j\,d\sigma_{\mathcal R},\qquad
b_i(w)=\int_{\mathcal R}(\operatorname{Tr}_{\mathcal R}w)e_i\,
             d\sigma_{\mathcal R},\qquad
c_{\mathcal R}(w)=\int_{\mathcal R}
             |\operatorname{Tr}_{\mathcal R}w|^2\,d\sigma_{\mathcal R}.
\]
Then \(b(w)\in\operatorname{Ran}G\) and the nodal minimum in (C) is
\[
D_{\mathcal R}(w)=c_{\mathcal R}(w)-b(w)^*G^\dagger b(w)\ge0,
\]
where \(G^\dagger\) inverts \(G\) on its range and is zero on its kernel.
All limiting trace minimizers have coefficient vector
\(-G^\dagger b(w)+\ker G\). If \(\sigma_{\mathcal R}=0\), then
\(G=b=c_{\mathcal R}=D_{\mathcal R}=0\) and
\(\mathcal K=\mathcal E\). No invertibility of this nodal Gram matrix
is assumed. Empty-space notation, if used, gives the same formulas.

**D. Same-source consumer and its precise limit.**
Put
\[
B_a=\int_{\Gamma_+}|r||t_a|^2\,dS,\qquad
D_a=D_{\mathcal R}(v_a).
\]
For the unique original response,
\[
\min_{z\in\mathcal E}\mathscr E_\varepsilon(v_a+z)
       =o(\varepsilon^{-1})
\quad\Longleftrightarrow\quad
t_a=0\text{ on the entire }\Gamma_+
\ \text{and}\ 
\operatorname{Tr}_{\mathcal R}v_a
       \in\operatorname{Tr}_{\mathcal R}\mathcal E.       \tag{D1}
\]
The outer condition alone is equivalent to \(B_a=0\), to \(v_a=0\)
in \(G_+\), and to \(\mathcal A_a\equiv0\).
It is also equivalent to the following exact source-dependent
weighted-control continuity property. For all real
\(H\in C^\infty(\overline\Omega)\) vanishing near \(\Gamma_-\), set
\[
\begin{split}
N_\rho(H)^2&=\int_\Omega a|H|^2+\int_\Omega\rho|\nabla H|^2,\\
\mathcal J_a&=v_a\nabla\overline U-\overline U\nabla v_a,\\
\mathcal L_a(H)&=\int_\Omega Hf_a\overline U
                    +\int_\Omega\nabla H\cdot\mathcal J_a .
\end{split}
\]
Then
\[
\mathcal L_a(H)=\int_{\Gamma_+}(\operatorname{Tr}_+H)\overline r\,t_a\,dS,
\qquad
|\mathcal L_a(H)|\le C_aN_\rho(H)\ \hbox{for all such }H
\quad\Longleftrightarrow\quad t_a=0.                    \tag{D2}
\]
Thus (D2) pays only the outer condition in (D1); the nodal image
condition remains explicit. If \(\mathcal R\) is empty it is automatic.

Finally the original plane has the exact complete inner return
\[
\langle q_{v_a},p|_{\Gamma_-}\rangle
                         =\delta_a^2-\mathcal A_a(d).   \tag{D3}
\]
In the nonradiating case this equals the strictly positive real number
\(\delta_a^2\). No opposite real-return estimate is proved, and no
condition in (D1) or (D2) is asserted to hold for the canonical response.
A shell shift by \(z\in\mathcal E\) is only a variational comparison:
its zero extension adds \(q_z\delta_{\Gamma_-}-r_z\delta_{\Gamma_+}\)
as a global source and is not substituted for \(v_a\).

All constants refer to this fixed original field, geometry, and \(k\).
There is no uniformity over all CB pairs, analytic-wall assumption,
simple-divisor assumption, global argument of \(U\), or omission of
critical strata. This is a source/domain/resonance theorem candidate,
not an exclusion of a matching pair. General N, X, CB, and SC remain
independently OPEN.
