---
fact_id: ddd197d425ff2446
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2n
predecessors: [a47c11bc04d476f2, ccec61f8b1a236b2, 2abf707933a28273]
glossary_introduces: {}
external_refs: []
---

## statement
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

## proof
# Proof of the original-source and full-resonance trace-cost theorem

Stage 20261014T075449Z; N round04. **AUTHOR_UNVERIFIED.**
This is one proof with internal steps. None of those steps is cited as
a separately accepted fact. The complete definitions are in STATEMENT.md.

## 0. Exact accepted entrance

The mathematical predecessors used are the following, at these scopes.

* **a47c11bc04d476f2**, assertion 5 and proof §§9.1–9.3: the actual
  smooth matching field has compactly supported Lipschitz
  \(\widetilde\rho\), with
  \[
  L\widetilde\rho=a\,dx+\sigma,\quad
  \sigma=2|a_{\mathcal R}|\mathcal H^2|_{\mathcal R}
          +|q|dS|_{\Gamma_-}+|r|dS|_{\Gamma_+}\ge0.       \tag{0.1}
  \]
  The volume density is integrable, the entire measure is finite, and
  its stated singular pieces are complete. In particular the remaining
  interior zero set has zero volume and carries no extra singular
  measure, and neither wall-critical set carries an extra measure.
  Its proof §0.3 supplies the complete real Dirichlet eigenbasis and
  its energy-norm completeness; no eigenvalue is removed.
* **ccec61f8b1a236b2**, statement and proof §§0.1–0.2, 0.5, 1, 2, 3,
  and 5 at the interfaces used here: the matching field is smooth on
  the closed shell, is the original \(U_-\) throughout \(G_-\), and
  equals \(U_+\) throughout \(G_+\). The complete own-fluid outgoing
  Dirichlet problem is uniquely solvable at every fixed real \(k>0\),
  with bounded \(H^{1/2}\)-to-local-\(H^1\) solution map and weak normal
  map. Its outgoing Green function is symmetric in its two variables.
  Homogeneous solutions are real analytic in open fluid, and smooth
  zero-wall eigenfunctions are smooth up to each complete wall. Zero
  Cauchy data on an open smooth wall patch allow zero extension and
  continuation. The actual \(q\) and \(r\) have no constant complex
  phase on any nonempty open patch where nonzero; their nonzero sets
  are dense on their walls. These conclusions require no analytic wall.
* **2abf707933a28273**, analytic addendum A–B, supplies the same
  exterior continuity, trace/lift, and local regularity framework at
  the explicit smooth-domain hypotheses above. Its operator named
  \(\Lambda\) in the main statement is a single-layer operator and is
  not the \(\Lambda_+^{\rm out}\) used here. Its finite-codimension
  inequalities are not used in this proof.

The full hypotheses of these inputs match the original nested pair in
STATEMENT.md. The proof does not import a regular-divisor hypothesis
from e1a550f65eb9c368, a source-variation estimate, or an analytic-wall
hypothesis from another fact. Standard analytic source locations and
their precise specializations are recorded in DEPENDENCIES.md and
SOURCE_READINGS.md. No new external theorem is used as an unverified
black box.

The shell is connected. For \(x\in\Omega\), choose a path in the connected
open \(G_-\) from \(x\) to a point outside \(\overline{D_+}\). Before
its first exit from \(D_+\) it lies in \(\Omega\). Near that exit it
meets the inward collar of \(\Gamma_+\). A sufficiently small entire
inward collar avoids \(D_-\) by strict nesting and is connected because
\(\Gamma_+\) is connected. Thus every shell point is connected to this
one collar. The field \(U\) is not identically zero on any open fluid
set: analyticity and the connected own exterior would otherwise give
\(U=0\) at infinity, whereas \(U=p+O(|x|^{-1})\).

The elementary identity
\[
|\nabla U|^2=|\nabla\rho|^2+\rho a
             =|\nabla\rho|^2+\mu                         \tag{0.2}
\]
holds off \(Z\), hence almost everywhere. It follows by applying
\(|U|^2|z|^2=|\operatorname{Re}(\overline Uz)|^2+
|\operatorname{Im}(\overline Uz)|^2\) to each derivative.
In particular \(\mu\) is a bounded nonnegative function.

## 1. The unique original weighted residual and its positive gap

Let \(m_a=\vartheta_*(a\,dx)\), a finite measure on the circle. Pullback
\(\varphi\mapsto\varphi\circ\vartheta\) is an isometry from \(L^2(m_a)\)
onto \(T_a\), so \(T_a\) is closed. Its orthogonal projection \(P_a\)
exists by the Hilbert projection argument. The projection commutes with
conjugation. It is also an \(L^\infty\) contraction. For a real bounded
\(g\), orthogonality against the indicator of a measurable phase set
shows \(P_ag\le\|g\|_\infty\): otherwise testing on the set where that
inequality fails contradicts the equality of the integrals of \(g\)
and \(P_ag\) on that set. The lower bound is identical. Applying this
to \(\operatorname{Re}(e^{-i\alpha}g)\) for a countable dense set of
angles \(\alpha\) gives \(|P_ag|\le\|g\|_\infty\) for complex \(g\).
Representatives can be chosen bounded also on exceptional phase sets.

We need a local consequence of the actual conormal phase. There is
a nonzero inner-wall patch on which a real local argument of \(q\)
has a nonzero tangential derivative at some point. Indeed a nonzero
patch exists by dense nonvanishing; if every derivative of its local
argument were zero on a connected smaller patch, that argument would
be constant there, contrary to ccec61f8b1a236b2.

In inward shell normal coordinates \((y_1,y_2,n)\) at such a point,
\[
U(y,n)=nA(y,n),\qquad
A(y,n)=\int_0^1\partial_nU(y,sn)\,ds,\qquad A(y,0)=q(y).
\]
After shrinking, \(A\ne0\), and its argument \(\theta\) is smooth up to
\(n=0\). The nonzero tangential derivative allows the coordinates
\((\theta,y_2,n)\) on a product box \(I\times J\times[0,n_0)\).
Here \(a=\rho|\nabla\theta|^2>0\) when \(n>0\).

Suppose a smooth shell field \(g\) equals a measurable function of
\(\vartheta\) in \(H_a\). On this box the equality holds Lebesgue
almost everywhere. Choose a smooth unit-integral averaging weight
on a smaller rectangle in \((y_2,n)\), with \(n\) bounded away from
zero. Fubini identifies the phase function for almost every
\(\theta\in I\) with the average of the smooth function
\(g(\theta,y_2,n)\). This supplies a smooth representative on \(I\).
The equality with \(g\) then holds everywhere in the interior box by
continuity, and up to \(n=0\) by its smooth extension.

Apply this to \(g=e\in\mathcal E\cap T_a\). Its zero wall trace makes
that smooth phase representative zero throughout \(I\), hence \(e=0\)
on an open interior box. Analytic continuation in the connected shell
gives \(e=0\) everywhere. Thus
\[
\mathcal E\cap T_a=\{0\}.                               \tag{1.1}
\]
The map \((I-P_a)|_{\mathcal E}\) is injective and has finite-dimensional,
closed image. Projection of \((I-P_a)p\) onto that image gives an
existing and unique \(e_a\). Since \(p-e_a\) is bounded on the closed
shell, the contraction just proved gives bounded \(\phi_a,\psi_a\).
The normal equations, first against \(T_a\) and then against
\((I-P_a)\mathcal E\), give
\[
F_a(e)=0\quad(e\in\mathcal E),\qquad
P_a\psi_a=0,\qquad F_a(p)=F_a(p-e_a-\phi_a)=\delta_a^2.   \tag{1.2}
\]
If \(e_j\) is a real-valued basis of the real eigenspace, its complex
span is the whole \(\mathcal E\). Put \(u_j=(I-P_a)e_j\). The matrix
\(C_{ij}=\int a u_i u_j\) is positive definite by (1.1), and
\[
e_a=\sum_j(C^{-1}\beta)_j e_j,\qquad
\beta_i=\int a[(I-P_a)p]u_i.                            \tag{1.3}
\]
This fixes every original minimizing coefficient. This matrix \(C\)
is distinct from the possibly singular nodal Gram matrix later.

We next prove the strict gap, using the original plane. If
\(\delta_a=0\), then \(g=p-e_a\) is a phase function in \(H_a\). The
same box argument gives \(g=h(\theta)\) smoothly there. Its wall
trace is \(p\), so \(|h(\theta)|=1\) throughout \(I\), hence
\(|g|=1\) on an open interior box. The real analytic function
\(|g|^2-1\) vanishes throughout the connected shell. On a small ball
choose a real argument \(\eta\) of \(g\). From
\(L(e^{i\eta})=0\) we obtain
\[
\Delta\eta=0,\qquad |\nabla\eta|^2=k^2,\qquad
0=\Delta|\nabla\eta|^2=2|\operatorname{Hess}\eta|^2.
\]
Therefore on that ball \(g=c e^{i\xi\cdot x}\), with real \(\xi\),
\(|\xi|=k\), and \(|c|=1\). Analytic continuation extends this fixed
plane to the shell. Its complete outer trace equals \(p\).
If \(\xi-kd\ne0\), the continuous function
\((\xi-kd)\cdot x\) on the connected wall would lie in one discrete
coset of \(2\pi\mathbb Z\), hence be constant. The entire wall would
lie in an affine plane. A compact embedded surface without boundary
cannot do that: its local surface charts would be open subsets of
that plane, so its nonempty compact image would be both open and
closed in the plane. Thus \(\xi=kd\), \(c=1\), and \(e_a=0\).

We would consequently have \(p=h(\theta)\) on the phase box.
Differentiating \(p\) shows \(\nabla\theta\) is parallel to \(d\)
there: \(h'(\theta)\ne0\), since \(\nabla p=ikpd\ne0\).
The analytic vector \(J\times d\) is zero on that box and therefore
throughout \(G_-\).

Choose \(R\) so large that the whole obstacle lies in \(B_R\) and
\(|U/p-1|<1/2\) whenever \(|x|>R\). For each real \(t\), the points
\(x=td+y\), \(y\perp d,\ |y|>R\), lie in the open fluid. The principal
argument of \(U/p\) is well defined there. Its transverse derivatives
are zero because \(J\times d=0\). The exterior of a disk in the
two-dimensional plane \(d^\perp\) is connected; its argument is
constant in \(y\), and tends to zero as \(|y|\to\infty\).
Thus \(U/p\) is real on this open region. Its imaginary part is real
analytic, so \(H=U/p\) is real throughout the connected \(G_-\).
The demodulated equation
\[
\Delta H+2ik\,d\cdot\nabla H=0
\]
then gives \(\Delta H=0\) and \(d\cdot\nabla H=0\).
From every point in a sufficiently high forward half-space, the
forward ray stays in fluid. On that ray \(H\) is constant and tends
to one by the outgoing asymptotic. Hence \(H=1\) on that half-space
and, by continuation, throughout \(G_-\). This contradicts the zero
trace of \(U\) on the nonempty inner wall, since \(p\) never vanishes.
We have proved
\[
\delta_a^2>0.                                          \tag{1.4}
\]
No phase function was differentiated before the local averaging
argument made it smooth, and no global argument of \(U\) was chosen.

## 2. Full positive-measure traces and the literal source

Write \(M_0=\|\widetilde\rho\|_\infty\) and
\(M_1=\|\nabla\widetilde\rho\|_\infty\). For
\(h\in C_c^\infty(\mathbb R^3;\mathbb C)\), (0.1) gives
\[
\begin{split}
\int |h|^2d\nu
&=-2\operatorname{Re}\int\overline h\,
                 \nabla\widetilde\rho\cdot\nabla h
                   +k^2\int\widetilde\rho|h|^2\\
&\le2M_1\|h\|_2\|\nabla h\|_2+k^2M_0\|h\|_2^2
 \le C\|h\|_{H^1(\mathbb R^3)}^2.                       \tag{2.1}
\end{split}
\]
Positivity gives the same bound for both submeasures \(a\,dx\) and
\(\sigma\). Completion from smooth functions defines their continuous
\(H^1\) traces into the corresponding weighted \(L^2\) spaces.
The \(a\,dx\) trace is the ordinary Lebesgue representative: from
smooth approximants choose an almost-everywhere Lebesgue-convergent
subsequence and a weighted-\(L^2\) almost-everywhere-convergent
subsequence. Absolute continuity of \(a\,dx\) identifies the limits.
On every compact regular sheet patch, and on each smooth physical
wall, the ordinary local surface trace estimate gives the same
limit. Weights are bounded on each such compact patch; the accepted
classification leaves no additional singular piece to interpret.

A bounded \(H^1\) extension from the smooth shell is obtained by
reflection in finitely many wall charts, a partition of unity, and a
compact cutoff. It is only a Sobolev extension, with no PDE assertion
in material. The resulting measure traces are extension independent.
Indeed if \(h=0\) almost everywhere in \(\Omega\), then
\(\nabla h=0\) there almost everywhere. Identity (2.1), including its
equality, extends by density to \(H^1\), and its right side is zero
because \(\widetilde\rho,\nabla\widetilde\rho\) are supported in the
closed shell and the integrals are volume integrals. Thus
\(\operatorname{Tr}_\nu h=0\). Apply this to the difference of two
extensions. This proves the full shell bound and trace independence
claimed in A.

Since \(\psi_a\) is bounded and \(a\in L^1\), \(f_a=a\psi_a\in L^1\).
For all \(w\in H^1(\Omega)\),
\[
\int_\Omega |a\psi_a\overline w|
 \le\|\psi_a\|_{L^2(a\,dx)}\|w\|_{L^2(a\,dx)}
 \le C\delta_a\|w\|_{H^1(\Omega)}.                      \tag{2.2}
\]
The same ambient inequality on compactly supported tests proves that
the zero-extended density is in \(H^{-1}(\mathbb R^3)\), with compact
support in \(\overline\Omega\). This is one literal functional on
all \(H^1\), not just an unspecified extension from \(H^1_0\), and it
has no surface delta.

For completeness recover the full ball bound, also present in the
accepted amplitude proof. Choose a smooth \(0\le\chi\le1\), equal to
one on \(B_1\) and supported in \(B_2\). Testing (0.1) with
\(\chi((\,\cdot-x)/s)\), using positivity and then the absolute
gradient bound, gives uniformly in \(x\) and \(0<s\le1\),
\[
\nu(B_s(x))\le
 M_1s^2\|\nabla\chi\|_{L^1}
   +k^2M_0s^3\|\chi\|_{L^1}\le C_0s^2.                 \tag{2.3}
\]
Thus \(|f_a|\,dx\le\|\psi_a\|_\infty\nu\) yields the same
\(C_as^2\) estimate for the variation of the actual source.
It has no atoms. Layer integration, first excluding a ball of
radius \(\eta>0\) and then letting \(\eta\downarrow0\), gives
\[
\int_{|x-y|<s}\frac{|f_a(y)|}{|x-y|}\,dy
 \le \frac{|f_a|(B_s(x))}{s}
       +\int_0^s\frac{|f_a|(B_u(x))}{u^2}\,du
 \le2C_as.                                             \tag{2.4}
\]
This bound holds at all centers, including every critical point on
either wall. It does not assert that \(a\) or \(f_a\) is bounded.

## 3. The actual outgoing response and its complete-wall modulus

First construct \(W=\Phi_k*f_a\) in local \(H^1\). On any fixed bounded
target region cut off \(\Phi_k\) by a smooth compact function equal to
one on a ball containing all differences between that region and
\(\operatorname{supp}f_a\). The truncated kernel \(K\) is integrable,
and \(LK=-\delta_0+g\), where \(g\) is smooth, compactly supported and
away from the origin. Its Fourier transform is bounded at finite
frequency since \(K\in L^1\). At large frequency
\[
(k^2-|\xi|^2)\widehat K=-1+\widehat g
\]
gives \(|\widehat K|\le C(1+|\xi|^2)^{-1}\).
Hence multiplication by \(\widehat K\) maps \(H^{-1}\) to \(H^1\),
by the defining weighted Fourier norms. This proves the local
\(H^1\) assertion without dividing by the real-frequency denominator
near \(|\xi|=k\). The compact \(L^1\) source also gives the outgoing
asymptotic directly from the kernel.

The trace of \(W\) on the complete inner wall belongs to \(H^{1/2}\).
The accepted outgoing solution operator therefore constructs
\[
v_a=W-K_-(\operatorname{Tr}_-W),\quad Lv_a=-f_a,\quad
\operatorname{Tr}_-v_a=0.                              \tag{3.1}
\]
The difference of two such responses would be an outgoing homogeneous
zero-Dirichlet field in connected \(G_-\), hence zero. This proves
existence and uniqueness with the actual outgoing boundary condition.

The integral defining \(W(x)\) is absolutely finite at every point,
and uniformly bounded, by (2.4) for its near part and finite total
source mass for its far part. Let \(h=|x-x'|\le1/8\). On the union
of the \(3h\)-balls about \(x,x'\), both singular integrals are \(O(h)\)
by (2.4), enlarging the relevant radius to \(4h\) when necessary.
On the complement, the segment joining \(x,x'\) stays at a distance
comparable to \(|x-y|\) from \(y\), and the mean-value estimate gives
\[
|\Phi_k(x-y)-\Phi_k(x'-y)|
 \le C h\big(|x-y|^{-2}+k|x-y|^{-1}\big).               \tag{3.2}
\]
For \(3h\le|x-y|\le1\), each dyadic annulus contributes \(O(h)\)
to the inverse-square part by (2.3); there are
\(O(1+|\log h|)\) annuli. The inverse-distance part contributes
\(O(h)\) after summing its geometric series. For distances at least
one, the derivative of the kernel is bounded and the finite source
mass contributes \(O(h)\). Thus
\[
|W(x)-W(x')|\le C h(1+|\log h|).                       \tag{3.3}
\]
The constants can be fixed for the source. This is a potential
difference estimate, not an estimate of its gradient.

The correction \(K_-(\operatorname{Tr}_-W)\) is a homogeneous
\(H^1_{\rm loc}\) Helmholtz field throughout the open \(G_-\).
Accepted interior regularity makes it smooth on every slightly
enlarged compact subset of \(G_-\). Its local Lipschitz bound combines
with (3.3) to give the asserted modulus for \(v_a\).
Strict nesting puts the compact complete \(\Gamma_+\), with a full
neighborhood on both sides, inside \(G_-\). Hence the estimate includes
the entire outer wall. It gives no regularity through the inner
material, and no global \(C^1\) estimate at nodes.

Here is a literal Green representation with the entire source retained.
Write \(\mathcal G_-(x,y)=\Phi_k(x-y)-H_-(x,y)\). For \(x\) in a compact
\(K\Subset G_-\), symmetry gives \(H_-(x,y)=H_-(y,x)\).
As a function of \(y\), the latter is the homogeneous outgoing
solution with the smooth inner-wall data \(\Phi_k(y-x)\).
Because \(x\) stays a positive distance from \(\Gamma_-\), accepted
boundary and interior estimates bound \(H_-(x,y)\) and the needed
\(x\)-derivatives uniformly for \(y\in\overline\Omega\).
In particular \(\int H_-(x,y)f_a(y)\,dy\) is absolutely convergent.

To identify it with the correction in (3.1), first cut \(f_a\) off
within distance \(1/j\) of \(\Gamma_-\). Denote the resulting density
by \(f_j=a\psi_a\eta_j\), with \(0\le\eta_j\le1\) and
\(\eta_j\to1\) in \(\Omega\). Then \(f_j\to f_a\) in \(L^1\)
and in ambient \(H^{-1}\): inequality (2.2) applied to
\(\psi_a(1-\eta_j)\) bounds the latter norm by its \(L^2(a\,dx)\)
norm, which tends to zero. For \(f_j\), separation from the wall
justifies exchanging its integral with the bounded outgoing
Dirichlet operator, so its correction equals \(\int H_-f_j\).
These integrals converge uniformly on \(K\) by the preceding kernel
bound and \(L^1\) convergence. The operator construction converges
in local \(H^1\) by the \(H^{-1}\)-to-\(H^1\) estimate and the accepted
exterior map. The limits agree. Together with (2.4) this proves the
literal absolutely convergent formula \(\int \mathcal G_-f_a\).
It is not an \(H^{-1}\) pairing against a pole kernel presumed to be
in \(H^1\).

## 4. Full Green law, resonant compatibility, and signed complement

For zero-trace \(w\), the weak equation is \(Q(v_a,w)=F_a(w)\).
Because \(F_a\) is defined on all \(H^1(\Omega)\), the continuous
functional \(Q(v_a,w)-F_a(w)\) descends to the complete two-wall
trace space. A bounded lift defines \(q_{v_a},r_{v_a}\in H^{-1/2}\)
and gives exactly (A), with the inner minus sign from
\(n_\Omega=-\nu_-\). This also proves independence of the lift.
The global source in \(G_-\) is only the volume density \(f_a\);
there is no delta on \(\Gamma_+\). Testing across that wall shows
that the shell conormal equals the exterior conormal. Therefore
\(r_{v_a}=\Lambda_+^{\rm out}t_a\).

For \(z\in\mathcal E\), (1.2) gives \(Q(v_a,z)=F_a(z)=0\).
Alternatively integrate by parts on the smooth \(z\), using \(Lz=0\):
\[
Q(v_a,z)=\int_{\Gamma_+}t_a\overline{r_z}\,dS
          -\int_{\Gamma_-}\operatorname{Tr}_-v_a\,
                                      \overline{q_z}\,dS
        =\int_{\Gamma_+}t_a\overline{r_z}\,dS.           \tag{4.1}
\]
Thus all the conormal compatibility conditions are retained. Testing
(A) with \(v_a\) and taking real parts gives the complete energy
identity in A. In particular its outer Hermitian work has not been
set to zero.

For an explicit full spectral description, choose the complete real
\(L^2\) orthonormal Dirichlet basis \((e_j,\lambda_j)\) from
a47c11bc04d476f2, and put \(f_j=F_a(e_j)\). The reduced solution is
\[
w_0=\sum_{\lambda_j\ne k^2}
             \frac{f_j}{\lambda_j-k^2}e_j\in H^1_0(\Omega).
                                                               \tag{4.2}
\]
Its convergence follows from
\(\sum_j|f_j|^2/\lambda_j<\infty\), which is the dual energy expansion.
The ratios \(\lambda_j^2/(\lambda_j-k^2)^2\) are bounded off the
finite eigenspace at \(k^2\). There is no positive-sign assertion for
the denominators: **every eigenvalue below \(k^2\) remains**.
The omitted resonant coefficients in this particular inverse are
retained separately below; their source coefficients vanish by (1.2).

For an arbitrary bounded \(H^1\) lift \(\ell\) of \((0,t_a)\), the
functional \(H_\ell(w)=Q(\ell,w)\) on \(H^1_0\) annihilates
\(\mathcal E\) by (4.1). Let \(R_D\) be the full reduced inverse
defined by (4.2) for any such compatible functional, and let
\(\Pi_{\mathcal E}\) be the \(L^2\) projection onto the whole
\(\mathcal E\). Then
\[
h_{t_a}=\ell-R_DH_\ell-\Pi_{\mathcal E}\ell
\]
is homogeneous, has traces \((0,t_a)\), and is \(L^2\)-orthogonal to
\(\mathcal E\). The definition is independent of the lift: for a
zero-trace difference \(\eta\),
\(R_D[Q(\eta,\cdot)]=\eta-\Pi_{\mathcal E}\eta\), by the complete
spectral expansion. Consequently
\[
v_a|_\Omega=w_0+h_{t_a}+e_v,\quad e_v\in\mathcal E,\qquad
r_{w_0}+r_{h_{t_a}}+r_{e_v}=\Lambda_+^{\rm out}t_a,
\quad q_{v_a}=q_{w_0}+q_{h_{t_a}}+q_{e_v}.              \tag{4.3}
\]
The source functional used for \(w_0\)'s conormals is the same \(F_a\).
The outgoing response determines \(t_a\) and \(e_v\) through the full
coupling, rather than selecting a zero resonant representative.
This is only bookkeeping for the already unique response, and is
not an inversion of a resonant real-frequency shell problem.

## 5. The scalar primitive fixes the complete regulator measure

For \(t\ge0\), let
\[
H_\varepsilon(t)=\tfrac12 t\arctan(t/\varepsilon).
\]
Direct differentiation gives
\[
H_\varepsilon'(t)=\tfrac12\left[
  \arctan(t/\varepsilon)+
       \frac{t/\varepsilon}{1+(t/\varepsilon)^2}\right],\qquad
H_\varepsilon''(t)=\frac{\varepsilon^3}{(t^2+\varepsilon^2)^2}.
                                                               \tag{5.1}
\]
In particular \(H_\varepsilon'(0)=0\),
\(0\le H_\varepsilon'\le\pi/4\), and
\(|H_\varepsilon(t)-\pi t/4|\le\varepsilon/2\).
The last bound uses \(t\arctan(\varepsilon/t)\le\varepsilon\) for
\(t>0\).

There is a direct actual-field chain calculation, avoiding a general
chain rule for measure Laplacians. Near zero \(H_\varepsilon(t)\)
is a smooth function of \(t^2\), with expansion
\(t^2/(2\varepsilon)-t^4/(6\varepsilon^3)+\cdots\).
Thus \(H_\varepsilon(|U|)\) is smooth on the closed shell, including
all nodal points. Its value and first normal derivative are both
zero on each wall. Its zero extension therefore has no wall delta
in its Laplacian for positive \(\varepsilon\). Off \(Z\), (0.1)
and the ordinary chain rule give
\[
\Delta H_\varepsilon(\widetilde\rho)
 =H_\varepsilon'(\rho)(a-k^2\rho)1_\Omega dx
                                  +m_\varepsilon.     \tag{5.2}
\]
The right side is integrable: \(a\in L^1\),
\(H_\varepsilon'\) is bounded, and \(m_\varepsilon\) has a bounded
density for fixed \(\varepsilon>0\).
Since \(Z\) has zero volume and the left side has already been
identified as an ordinary piecewise-smooth volume Laplacian with no
wall measure, (5.2) holds on all of \(\mathbb R^3\).
This also accounts for every critical stratum.

The first term on the right of (5.2) converges in \(L^1\) to
\((\pi/4)(a-k^2\rho)1_\Omega dx\).
The left side converges distributionally to
\((\pi/4)\Delta\widetilde\rho\), by the uniform bound in (5.1).
Consequently
\[
m_\varepsilon\rightharpoonup(\pi/4)\sigma.              \tag{5.3}
\]
Initially this is convergence against smooth compact tests.
All \(m_\varepsilon\) are nonnegative and supported in the same
compact \(\overline\Omega\). Testing against a compact cutoff equal
to one on a neighborhood of this entire set proves convergence and
boundedness of their total masses. Uniform approximation of
continuous tests by smooth tests therefore proves (5.3) against
every continuous compact test, along the full limit.

Differentiate \(\rho_\varepsilon=(|U|^2+\varepsilon^2)^{1/2}\)
inside the shell using
\(\Delta|U|^2=2|\nabla U|^2-2k^2|U|^2\).
Together with (0.2) this gives
\[
V_\varepsilon
 =\frac{\mu}{\rho^2+\varepsilon^2}
  +\frac{\varepsilon^2|\nabla\rho|^2}{(\rho^2+\varepsilon^2)^2}
  +\frac{k^2\varepsilon^2}{\rho^2+\varepsilon^2}\ge0
\quad\hbox{a.e.}                                      \tag{5.4}
\]
The other two terms of \(\varepsilon V_\varepsilon dx\) vanish in
\(L^1\), since
\[
0\le\frac{\varepsilon\rho a}{\rho^2+\varepsilon^2}
          \le a/2,\qquad
0\le\frac{k^2\varepsilon^3}{\rho^2+\varepsilon^2}
          \le k^2\varepsilon,
\]
and the first tends to zero almost everywhere.
This proves both limits (B1).

The measures in (5.3) live initially in the open shell as volume
measures but converge on \(\mathbb R^3\), with support in its closure.
No restriction to the open shell is performed after the limit.
For a local coefficient check, on a noncritical wall
\(\rho=b(y)n+O(n^2)\), \(n\ge0\), \(b=|q|\) or \(|r|\).
Normal scaling gives
\[
\int_0^\infty\frac{\varepsilon^3 b^2}
 {(b^2n^2+\varepsilon^2)^2}\,dn
 =b\int_0^\infty(1+u^2)^{-2}\,du=\pi b/4.
\]
At an interior regular sheet, the same integral has two sides and
equals \(\pi|a_{\mathcal R}|/2\).
The elementary integral is evaluated by \(u=\tan s\), giving
\(\int_0^{\pi/2}\cos^2s\,ds=\pi/4\).
These signs and factors agree with (5.3) and the coefficient two in
the accepted amplitude measure. No local scaling is being used in
place of the full measure argument at critical points.

## 6. Uniform form control, every fixed \(H^1\) trace, and both boundary terms

Testing (5.2) by \(|h|^2\), for a smooth compact ambient \(h\), gives
the exact equality
\[
\begin{split}
\int|h|^2dm_\varepsilon
={}&-2\operatorname{Re}\int\overline h
       H_\varepsilon'(\rho)\nabla\rho\cdot\nabla h\\
 &-\int_\Omega H_\varepsilon'(\rho)a|h|^2
       +k^2\int_\Omega H_\varepsilon'(\rho)\rho|h|^2.
\end{split}                                                   \tag{6.1}
\]
Only when taking an upper bound do we discard the nonpositive middle
term. Therefore, uniformly in \(\varepsilon>0\),
\[
\int|h|^2dm_\varepsilon
 \le\frac\pi2 M_1\|h\|_2\|\nabla h\|_2
       +\frac\pi4 k^2M_0\|h\|_2^2
 \le C_1\|h\|_{H^1}^2.                                 \tag{6.2}
\]
By completion this holds for all \(H^1(\mathbb R^3)\). For fixed
\(\varepsilon\) its trace is the Lebesgue representative, since
\(m_\varepsilon\) is an absolutely continuous bounded density.
Using the same bounded shell extension as in §2 gives the claimed
uniform form estimate on \(\Omega\). The other terms of
\(\varepsilon\mathscr P_\varepsilon\) are bounded by
\(\frac12\int a|w|^2+k^2\varepsilon\|w\|_2^2\), so the full
potential form has the asserted uniform bound for \(\varepsilon\le1\).

Here is the needed passage from smooth tests to a fixed rough function.
Take a compact ambient extension \(h\) of \(w\in H^1(\Omega)\)
and smooth compact \(h_j\to h\) in \(H^1\). Cauchy--Schwarz and
(6.2) imply
\[
\left|\int(|h|^2-|h_j|^2)dm_\varepsilon\right|
 \le C_1\|h-h_j\|_{H^1}
                   (\|h\|_{H^1}+\|h_j\|_{H^1}),        \tag{6.3}
\]
uniformly in \(\varepsilon\). The analogous estimate for
\((\pi/4)\sigma\) follows from (2.1).
For each fixed \(j\), (5.3) applies to \(|h_j|^2\).
Pass first \(\varepsilon\downarrow0\) and then \(j\to\infty\)
in (6.3). This proves
\[
\int_\Omega|w|^2dm_\varepsilon
   \longrightarrow\frac\pi4\|\operatorname{Tr}_\sigma w\|^2.
                                                               \tag{6.4}
\]
Extension independence was proved in §2. Complex polarization gives
the fixed two-function version. It also gives a version with any
fixed smooth cutoff \(\chi\), by applying that version to \(\chi w\)
and \(w\); no smooth square root of \(\chi\) is required.

For the remaining potential terms, the integrable majorant
\(a|w|^2/2\) is justified by §2, so dominated convergence gives
\[
\varepsilon\mathscr P_\varepsilon(w)
          \longrightarrow\frac\pi4\|\operatorname{Tr}_\sigma w\|^2.
                                                               \tag{6.5}
\]
This is an all-\(H^1\) conclusion, not just continuous-test weak
convergence.

For the exact form identity start with smooth \(w\) on the closed
shell and expand the square:
\[
\begin{split}
\mathscr E_\varepsilon(w)
&=\int_\Omega|\nabla w|^2
 -\int_\Omega\nabla|w|^2\cdot\nabla\log\rho_\varepsilon
 +\int_\Omega |w|^2|\nabla\log\rho_\varepsilon|^2\\
&=\int_\Omega|\nabla w|^2
 +\int_\Omega\frac{\Delta\rho_\varepsilon}{\rho_\varepsilon}|w|^2
 -\int_{\partial\Omega}|w|^2
                      \frac{\partial_n\rho_\varepsilon}{\rho_\varepsilon}.
\end{split}                                                   \tag{6.6}
\]
The boundary sign is minus. Both complete boundary terms are zero:
\(\partial_n\rho_\varepsilon
=\operatorname{Re}(\overline U\,\partial_nU)/\rho_\varepsilon=0\)
on either original wall. This uses \(U=0\), not a wall condition
on \(w\). Hence
\[
\mathscr E_\varepsilon(w)-\mathscr P_\varepsilon(w)=Q(w).
                                                               \tag{6.7}
\]
For each fixed \(\varepsilon>0\), multiplication and division by
\(\rho_\varepsilon\) preserve \(H^1\), and the other coefficients
are bounded. Density therefore extends (6.7) to every \(H^1\)
function. Equations (6.4)–(6.7) prove (B2), including both complete
wall terms, and give
\(\varepsilon\mathscr E_\varepsilon(w)\le C\|w\|_{H^1}^2\)
for \(0<\varepsilon\le1\), after increasing \(C\).

## 7. The entire eigenspace is uniformly controlled at positive regulator

For \(z\in\mathcal E\), \(Q(z)=0\). Thus (5.4), (6.7) imply,
for \(0<\varepsilon\le1\),
\[
\mathscr E_\varepsilon(z)=\mathscr P_\varepsilon(z)
 \ge\int_\Omega\frac{\mu|z|^2}{\rho^2+1}.               \tag{7.1}
\]
The right-hand form is positive definite on the **whole**
\(\mathcal E\). To see this, \(J\) cannot vanish identically on an
open ball where \(U\ne0\). Otherwise a local argument of \(U\)
would be constant, so a nontrivial real phase projection of \(U\)
would vanish there. By analyticity in connected \(G_-\) it would
vanish everywhere; along \(x=Rd\) it instead equals
\(\sin(kR-\alpha)+O(R^{-1})\) for some fixed \(\alpha\), a contradiction.
For nonzero \(z\), there is an interior ball where \(z\ne0\), and
a smaller ball where also \(U\ne0\). On that ball \(\mu\) is smooth
and is positive somewhere by the preceding argument, hence on a
nonempty open subset. The integral in (7.1) is strictly positive.
Compactness of the unit sphere in finite-dimensional \(\mathcal E\)
now gives a fixed \(c>0\) such that
\[
\mathscr E_\varepsilon(z)\ge c\|z\|_{H^1(\Omega)}^2
       \quad(z\in\mathcal E,\ 0<\varepsilon\le1).        \tag{7.2}
\]
For any other fixed positive \(\varepsilon\), the same argument with
denominator \(\rho^2+\varepsilon^2\) gives positive definiteness
with its own constant. This is not coercivity of the indefinite
Helmholtz form on all of \(H^1_0\).

It follows that the affine quadratic function
\(z\mapsto\mathscr E_\varepsilon(w+z)\) on finite-dimensional
\(\mathcal E\) is strictly convex and coercive. It has a unique
minimizer \(z_\varepsilon=z_\varepsilon(w)\) for every positive
\(\varepsilon\). Concretely, its full Hermitian coefficient matrix
\(\mathscr E_\varepsilon(e_j,e_i)\) is positive definite, so its
normal equations have one solution, with every basis coefficient
present. Here the sesquilinear energy is obtained by replacing the
squared modulus in its definition by the corresponding product.

The competitor \(z=0\) and §6 give
\(\varepsilon\mathscr E_\varepsilon(w+z_\varepsilon)=O(1)\).
The triangle inequality in the weighted gradient space gives
\[
\mathscr E_\varepsilon(z_\varepsilon)
 \le2\mathscr E_\varepsilon(w+z_\varepsilon)
       +2\mathscr E_\varepsilon(w).
\]
Combining with (7.2) yields
\[
\|z_\varepsilon\|_{H^1}=O(\varepsilon^{-1/2}).           \tag{7.3}
\]
Every fixed \(C^j(\overline\Omega)\) norm on this finite-dimensional
smooth eigenspace obeys the same estimate.

This suffices for arbitrary \(w\); source orthogonality is unnecessary.
Indeed \(Q(z_\varepsilon)=0\), while
\[
\begin{split}
Q(w+z_\varepsilon)&=Q(w)+2\operatorname{Re}Q(w,z_\varepsilon),\\
|\varepsilon Q(w+z_\varepsilon)|
&\le\varepsilon|Q(w)|+
 2(1+k^2)\varepsilon\|w\|_{H^1}\|z_\varepsilon\|_{H^1}
 =O(\sqrt\varepsilon).                                \tag{7.4}
\end{split}
\]
Thus \(\varepsilon\mathscr P_\varepsilon(w+z_\varepsilon)=O(1)\)
and the scaled difference of the two positive forms tends to zero.
For the actual response the stronger identity
\(Q(v_a+z)=Q(v_a)\) follows from (1.2), but (7.4) is all the
optimization proof needs. This independently verifies the MAIN14
extension rather than assuming its conclusion.

## 8. Invisible resonances, finite-patch control, and the genuine minimum limit

Let \(\mathcal K=\ker(\operatorname{Tr}_{\mathcal R}|_{\mathcal E})\)
and choose a fixed Hilbert complement \(\mathcal H\), so
\(\mathcal E=\mathcal H\oplus\mathcal K\).
All eigenfunctions have zero physical-wall traces, so \(\mathcal K\)
is also the kernel of the full \(\sigma\)-trace on \(\mathcal E\).
An element \(\kappa\in\mathcal K\) vanishes pointwise on every compact
regular nodal patch: its trace is smooth, \(|a_{\mathcal R}|>0\)
there, and any nonzero continuous trace would have positive weighted
surface integral. It also vanishes on both walls.

Near a compact regular interior patch use signed normal distance \(n\);
near a compact noncritical physical-wall patch use one-sided distance.
The actual field factors as \(U=nA(y,n)\) with \(A\ne0\) on a smaller
fixed collar. Its smooth metric and Jacobian are bounded, and
\[
c|n|\le\rho\le C|n|,\qquad |\nabla\rho|\le C,\qquad
|\kappa(y,n)|\le C_{\mathcal E}\|\kappa\|_{H^1}|n|.
\]
For any bounded nonnegative cutoff \(\chi\) supported in this collar,
\[
\begin{split}
\int\chi|\kappa|^2dm_\varepsilon
&\le C\|\kappa\|_{H^1}^2\varepsilon^3
           \int_{-\delta}^{\delta}
                     \frac{n^2}{(n^2+\varepsilon^2)^2}\,dn\\
&\le C'\varepsilon^2\|\kappa\|_{H^1}^2.                \tag{8.1}
\end{split}
\]
For a wall the integral is only over \(n\ge0\); the same bound holds.
The substitution \(n=\varepsilon u\) gives the factor
\(\varepsilon^{-1}\) in the unscaled integral, and
\(\int_\mathbb R u^2/(1+u^2)^2\,du<\infty\).
This is a fixed-patch estimate; no uniform radius at a critical point
is claimed.

Write \(z_\varepsilon=h_\varepsilon+\kappa_\varepsilon\) in the
fixed decomposition. Its projections are bounded linear maps, so
(7.3) bounds both components by \(O(\varepsilon^{-1/2})\).
Consequently (8.1) gives
\[
\int\chi|\kappa_\varepsilon|^2dm_\varepsilon=O(\varepsilon)
        \longrightarrow0                              \tag{8.2}
\]
on every such fixed regular patch. This retains, rather than deletes,
possibly unbounded invisible coefficients.

There are finitely many compact regular interior patches detecting
the whole quotient \(\mathcal E/\mathcal K\). To prove this, intersect
the kernels of their local positive trace forms. The intersection over
all regular patches is exactly \(\mathcal K\). If a finite intersection
is larger, choose a vector in it outside \(\mathcal K\); its nonzero
nodal trace is detected on some further compact regular patch, which
strictly decreases the dimension of the intersection. After at most
\(\dim\mathcal E-\dim\mathcal K\) decreases the intersection is
\(\mathcal K\). Smooth nonnegative tubular cutoffs on those patches
can be scaled so their sum \(\chi\) is at most one. Their limiting
Gram form is positive definite on \(\mathcal H\).
If \(\mathcal H=\{0\}\), this step is empty.

By (6.4) and polarization the matrices
\(\int\chi h_i\overline{h_j}\,dm_\varepsilon\), for a fixed basis
of \(\mathcal H\), converge to that positive definite matrix.
For small \(\varepsilon\) they uniformly control the coefficient
norm on \(\mathcal H\). Also \(dm_\varepsilon\le
\varepsilon V_\varepsilon dx\), so (7.4) gives
\[
\int\chi|w+z_\varepsilon|^2dm_\varepsilon
       \le\varepsilon\mathscr P_\varepsilon(w+z_\varepsilon)=O(1).
\]
The fixed \(w\) term is bounded by (6.2), and the
\(\kappa_\varepsilon\) term tends to zero by (8.2).
The local weighted \(L^2\) triangle inequality therefore bounds
\(h_\varepsilon\) in \(\mathcal H\).
Only these trace-visible coefficients have been proved bounded.

Take any sequence \(\varepsilon_j\downarrow0\) realizing a desired
liminf of the scaled minimum. The competitor bound makes that liminf
finite. After passing to a subsequence,
\(h_{\varepsilon_j}\to h\in\mathcal H\) in every fixed
finite-dimensional smooth norm. For **any** further finite
collection of regular sheet and noncritical wall patches with
nonnegative smooth weights summing to \(\chi_0\le1\), (6.4),
(8.2), and Cauchy--Schwarz give
\[
\int\chi_0|w+h_{\varepsilon_j}+\kappa_{\varepsilon_j}|^2
                    dm_{\varepsilon_j}
 \longrightarrow
 \frac\pi4\int\chi_0|\operatorname{Tr}_\sigma(w+h)|^2d\sigma.
                                                               \tag{8.3}
\]
The mixed invisible terms vanish by (8.2).
The \(h_{\varepsilon_j}-h\) error tends to zero in the weighted norm
by the uniform \(H^1\) form estimate.
The limit for \(w+h\) is the fixed-\(H^1\) result already proved,
not a pointwise assertion about a rough \(w\).

Every term of the scaled potential is nonnegative, and (7.4)
tends to zero. Thus the right side of (8.3) is a lower bound for
the chosen minimizing liminf. The measure
\[
|\operatorname{Tr}_\sigma(w+h)|^2\,d\sigma
\]
is finite and is carried by the regular interior sheets and the
noncritical parts of the two walls. This follows from (0.1);
wall-critical points have density zero. Given any positive error,
inner regularity chooses a compact subset of this regular locus
carrying all but that error. Finitely many regular collars cover it.
A smooth partition with total at most one and total equal to one
near that compact set provides weights as in (8.3).
Letting the error tend to zero gives
\[
\liminf_{\varepsilon\downarrow0}
   \varepsilon\min_{\mathcal E}\mathscr E_\varepsilon(w+z)
 \ge\frac\pi4\|\operatorname{Tr}_\sigma(w+h)\|^2
 \ge\frac\pi4\min_{\mathcal E}
                     \|\operatorname{Tr}_\sigma(w+z)\|^2.       \tag{8.4}
\]
Only finite regular patch families are used at each step.
Possible energy concentrated near other strata is nonnegative and
cannot decrease this bound.

Conversely, \(\operatorname{Tr}_\sigma\mathcal E\) is a
finite-dimensional closed subspace of \(L^2(\sigma)\).
Choose one **fixed** \(z_0\in\mathcal E\) attaining the distance
from \(-\operatorname{Tr}_\sigma w\) to that subspace. The
fixed-vector theorem gives
\[
\limsup_{\varepsilon\downarrow0}
   \varepsilon\min_{\mathcal E}\mathscr E_\varepsilon(w+z)
 \le\lim_{\varepsilon\downarrow0}
             \varepsilon\mathscr E_\varepsilon(w+z_0)
 =\frac\pi4\min_{\mathcal E}
                    \|\operatorname{Tr}_\sigma(w+z)\|^2.        \tag{8.5}
\]
Equations (8.4)–(8.5) prove the full limit.
They also show every cluster point \(h\) above is a limiting trace
minimizer. Indeed the two inequalities in (8.4) must both be
equalities. On \(\mathcal H\) that minimizer is unique, since its
trace is injective there; consequently the visible component
actually converges to that representative.
No boundedness assertion is made for \(\kappa_\varepsilon\).

All \(z\in\mathcal E\) have zero traces on both walls.
Splitting their full \(\sigma\)-trace cost into its three measures
gives exactly (C). This argument is a proof about actual minimizers,
not an exchange of a fixed-\(z\) limit with a minimum.

## 9. The entire Gram pseudoinverse and all degeneracies

With the basis and \(G,b,c_{\mathcal R}\) in the statement, coefficients
\(\alpha\in\mathbb C^m\) give
\[
\left\|\operatorname{Tr}_{\mathcal R}
       \left(w+\sum_j\alpha_je_j\right)\right\|^2
 =c_{\mathcal R}+2\operatorname{Re}(\alpha^*b)+\alpha^*G\alpha.
                                                               \tag{9.1}
\]
If \(\gamma\in\ker G\), then
\(\|\operatorname{Tr}_{\mathcal R}\sum_j\gamma_je_j\|^2
=\gamma^*G\gamma=0\), and hence \(\gamma^*b=0\).
Thus \(b\in(\ker G)^\perp=\operatorname{Ran}G\).
Diagonalize the finite real symmetric matrix \(G\), invert its positive
eigenvalues only, and leave every zero eigenvalue zero. Completing
the square in (9.1) gives
\[
c_{\mathcal R}-b^*G^\dagger b+
    (\alpha+G^\dagger b)^*G(\alpha+G^\dagger b).         \tag{9.2}
\]
This proves the displayed distance and the complete family of limiting
trace minimizers. The value is basis independent and nonnegative.

If \(G=0\), then \(b=0\), \(\mathcal K=\mathcal E\), and the nodal
minimum is \(c_{\mathcal R}\); in particular when
\(\sigma_{\mathcal R}=0\), this value is zero.
The empty-locus case, trace-invisible modes, repeated eigenspaces,
a zero source-trace column \(b\), and a zero distance are all included.
A singular limiting Gram matrix does not imply nonuniqueness of the
positive-regulator minimizer: its full energy matrix is positive
definite by §7. Empty-space algebra is interpreted with zero sums
and matrices, though the actual nonzero matching shell field itself
belongs to \(\mathcal E\).

## 10. The exact same-source small-o criterion and logarithmic controls

Apply (C) to \(w=v_a\). Its inner trace is zero, so
\[
\lim_{\varepsilon\downarrow0}
  \varepsilon\min_{\mathcal E}\mathscr E_\varepsilon(v_a+z)
                =\frac\pi4(B_a+D_a).                  \tag{10.1}
\]
Both terms are nonnegative. The finite-dimensional trace image is
closed, so \(D_a=0\) if and only if
\(\operatorname{Tr}_{\mathcal R}v_a\) is in that image; the sign of
the cancelling mode is immaterial because the image is a vector
space.

The actual \(t_a\) is continuous on the entire outer wall by §3.
If \(B_a=0\), it vanishes on every noncritical patch: otherwise
\(|r||t_a|^2\) is positive on a set of positive surface area.
The nonzero set of \(r\) is dense by ccec61f8b1a236b2, so continuity
gives \(t_a=0\) everywhere on \(\Gamma_+\).
Conversely zero trace plainly gives \(B_a=0\).
The actual response is homogeneous and outgoing in connected \(G_+\);
exterior Dirichlet uniqueness and zero-far-field uniqueness therefore
give
\[
B_a=0\ \Longleftrightarrow\ t_a=0\
 \Longleftrightarrow\ v_a|_{G_+}=0\
 \Longleftrightarrow\ \mathcal A_a\equiv0.               \tag{10.2}
\]
This argument does not require a separate assertion that
\(\{r=0\}\) has area zero. Equations (10.1)–(10.2) prove (D1).
They do not remove its nodal image condition when \(\mathcal R\ne\varnothing\).

We now reconstruct the source-dependent comparison with the earlier
logarithmic control criterion. The vector
\(\mathcal J_a=v_a\nabla\overline U-\overline U\nabla v_a\)
is in \(L^2(\Omega)\). For real smooth \(H\) vanishing near
\(\Gamma_-\), the weak equation for \(v_a\), tested against
\(H U\in H^1_0(\Omega)\), and integration by parts on the smooth
\(\overline U\) give
\[
\int_\Omega Hf_a\overline U+
 \int_\Omega\nabla H\cdot
                (v_a\nabla\overline U-\overline U\nabla v_a)
 =\int_{\Gamma_+}H t_a\overline r\,dS.                 \tag{10.3}
\]
This derivation is valid at the full \(H^1\) source scope: \(F_a(HU)\)
is its literal integral from §2, the current is \(L^2\), and only
the ordinary trace of \(v_a\) is used. All inner terms vanish for
this test because \(H\) is zero near the inner wall. No strong normal
derivative of the rough \(v_a\) is used in (10.3).

Choose a complete inward outer collar \(0\le n<\delta\) disjoint
from the inner wall; fix any real \(h\in C^\infty(\Gamma_+)\).
Let \(\Phi\) be smooth on \(\mathbb R\), zero on \((-\infty,0]\),
one on \([1,\infty)\), with values in \([0,1]\). For
\(0<\eta<\delta/8\), put
\[
L_\eta=\log(\delta/\eta),\qquad
\zeta_\eta(n)=\Phi\!\left(\frac{\log(\delta/n)}{L_\eta}\right),
\qquad H_\eta(y,n)=h(y)\zeta_\eta(n),
\]
with \(\zeta_\eta=1\) at and near \(n=0\), and zero for \(n\ge\delta\).
Extend \(H_\eta\) by zero outside the collar. It is smooth, has
the fixed complete outer trace \(h\), and vanishes near \(\Gamma_-\).
Since \(U=0\) on the whole outer wall and \(\nabla U\) is bounded,
\(\rho\le Cn\) throughout this entire collar, including every zero
of \(r\). Also
\[
|\zeta_\eta'|\le C/(nL_\eta),\qquad
|\zeta_\eta|\le
  \min\{1,C\log(\delta/n)/L_\eta\}.
\]
The full collar metric and Jacobian are uniformly bounded.
Normal and tangential gradient integration gives
\[
\int_\Omega\rho|\nabla H_\eta|^2
 \le C\|h\|_{L^2}^2/L_\eta+
 C\|h\|_{H^1}^2(\eta^2+\delta^2/L_\eta^2)\longrightarrow0.
                                                               \tag{10.4}
\]
Indeed the normal integral is bounded by
\(L_\eta^{-2}\int_\eta^\delta n^{-1}dn=L_\eta^{-1}\),
and the tangential integral uses
\(\int_0^\delta n\log(\delta/n)^2dn=\delta^2/4\).
No lower bound on \(|r|\), division by \(r\), or omission of a
critical wall set occurs. Since \(H_\eta\to0\) at every interior
point and \(|H_\eta|\le\|h\|_\infty\), dominated convergence with
\(a\in L^1\) gives
\[
\int_\Omega a|H_\eta|^2\longrightarrow0.               \tag{10.5}
\]
Thus \(N_\rho(H_\eta)\to0\), whereas (10.3) has the same boundary
value \(\int h\overline r t_a\) for every \(\eta\).

If the continuity bound in (D2) holds, insertion of these tests for
every real smooth \(h\) forces \(\overline r t_a=0\) as a complex
wall distribution: real tests annihilate both its real and imaginary
parts. Continuity and dense nonvanishing then give \(t_a=0\).
Conversely \(t_a=0\) makes the functional in (10.3) identically zero,
so its continuity bound holds with constant zero.
This proves (D2) in full source scope.

The direct source term separately obeys the proved bound
\[
\left|\int Hf_a\overline U\right|
 \le\left(\int a\rho^2|\psi_a|^2\right)^{1/2}
                         \left(\int a|H|^2\right)^{1/2}.
\]
Consequently the unpaid part of any proposed continuity argument is
the explicitly retained current term, not the existence of the
literal source integral. The small control norms in (10.4)–(10.5)
do not make the full current/source functional small without that
extra continuity premise. This is the exact limitation of the
earlier collar attempt, not its repetition as an asserted estimate.

## 11. The original positive inner-plane return and the unpaid consumer

Extend \(v_a\) by zero into \(D_-\). Its zero inner trace makes this
a locally \(H^1\) function on \(\mathbb R^3\). The weak Green law
with the material normal gives the complete distributional source
\[
L\widetilde v_a=-f_a+q_{v_a}\delta_{\Gamma_-}.           \tag{11.1}
\]
Since \(L\Phi_k=-\delta_0\), the outgoing representation is
\[
\widetilde v_a=\Phi_k*f_a-\mathcal S_-q_{v_a},
\]
where the layer uses its complete weak conormal. Both terms have
the indicated source and outgoing asymptotic. Their difference from
\(\widetilde v_a\) is an entire distributional homogeneous outgoing
solution, hence smooth and zero by the accepted outgoing
zero-flux/continuation argument. At the original observation direction
\(d\), the FF4 expansion of the two kernels yields
\[
\mathcal A_a(d)
 =\int_\Omega f_a e^{-ikd\cdot x}\,dx
       -\langle q_{v_a},p|_{\Gamma_-}\rangle
 =\delta_a^2-\langle q_{v_a},p|_{\Gamma_-}\rangle.        \tag{11.2}
\]
The conormal pairing is sesquilinear, so the plane is conjugated
inside its integral. No factor \(4\pi\) remains in FF4.
This proves (D3). If nonradiation were established, the full return
would be the positive real number \(\delta_a^2\); an opposite real
bound would still need a separate source argument.

Finally, for \(z\in\mathcal E\) its zero shell extension satisfies
\[
L(1_\Omega z)=q_z\delta_{\Gamma_-}-r_z\delta_{\Gamma_+}.
                                                               \tag{11.3}
\]
Both signs follow from minus the shell-outward derivative.
Thus the variational shifts in (C) cannot be silently substituted
for the unique global response to \(f_a\).
For that actual response \(Q(v_a+z)=Q(v_a)\), but its exact
finite value still contains
\(\operatorname{Re}F_a(v_a)+
 \operatorname{Re}\langle\Lambda_+^{\rm out}t_a,t_a\rangle\).
The two positive regulated forms have the same leading trace cost.
Their cancellation in (6.7) gives no independent upper bound or
opposite sign.

The proof establishes the source, complete measure/domain limit,
and full-\(\mathcal E\) optimization interface as one candidate.
It asserts neither that the optimized cost vanishes nor that it
is positive for this source. A zero leading cost also does not
assert bounded unregularized quotient energy; slower divergences
are outside this leading-order conclusion. No source was replaced
by \(f_\mu\), no lower spectral mode or invisible resonance was
deleted, and no PDE was continued through material. General
N/X/CB/SC remain independently OPEN.

## intuition
One complete source/domain/full-resonance theorem. The positive amplitude measure controls the literal source on all H1; the scalar regulator and finite-patch estimates allow minimization over the entire resonance space, even without an O(1) bound on invisible coefficients. Both physical walls, all critical strata and the actual outgoing response remain. The resulting small-o criterion requires outer nonradiation AND the independent nodal-image condition; no physical implication or opposite inner-return estimate is supplied. Historical round04 preparation headers are retained as provenance; round06 TASK authorizes this one whole native submission.
