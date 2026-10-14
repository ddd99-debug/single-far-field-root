started_at_utc: 2026-10-14T12:26:51.971390+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a13a61-3b36-72b3-8c7e-06525223386e
--------
user
Run_id: 20261014T122651Z_6173f6040c80. Statement: # Original-source regularity and the exact full-resonance trace cost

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
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T122651Z_6173f6040c80/verification.json.
codex
I’ll use the required verification skills in order, check the proof and cited facts with text-only reasoning, and write the verdict JSON to the specified path.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'rg --files -g AGENTS.md -g SKILL.md -g GUIDANCE.md -g a47c11bc04d476f2.md -g ccec61f8b1a236b2.md -g 2abf707933a28273.md -g glossary.json -g DEPENDENCIES.md -g SOURCE_READINGS.md -g PROOF.md -g STATEMENT.md . ../fact_graph ../expert_guidance' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md
../fact_graph/facts/ccec61f8b1a236b2.md
../fact_graph/facts/2abf707933a28273.md
../fact_graph/facts/a47c11bc04d476f2.md

exec
/bin/bash -lc 'cat ../fact_graph/facts/2abf707933a28273.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 2abf707933a28273
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "AG2020-published", "authors": ["Annalena Albicker", "Roland Griesmaier"], "title": "Monotonicity in inverse obstacle scattering on unbounded domains", "year": 2020, "doi": "10.1088/1361-6420/ab98a3", "cited_for": "Lemma 2.1; (2.4)-(2.5) and scattering unitarity; Theorem 3.2(a,b,d,e); (3.5); separated-boundary transfer mechanism in Theorem 5.3(a). No Theorem 3.2(c) or Theorem 5.5 nonresonance substitution.", "grounding": "Task-specified exact published primary text; compared with task-specified March 2020 preprint. DOI web access failed; local original available.", "inspected_locations": "Published pp.3-7, 8, 12-15; source audit file records exact meanings and applicability.", "journal": "Inverse Problems 36, 085014", "local_pdf": "literature/papers/Albicker_Griesmaier_2020_published.pdf", "version": "Published version, 20 August 2020"}, {"key": "XXZ2017v1", "authors": ["Xiaoxu Xu", "Bo Zhang", "Haiwen Zhang"], "title": "Uniqueness in inverse scattering problems with phaseless far-field data at a fixed frequency", "arxiv": "1709.07878v1", "year": 2017, "cited_for": "Normalization and retained-kernel comparison: Lemmas 3.1,3.3(a),3.4(1,2),3.5, Theorem 3.7, Lemma 3.8(a), Theorem 3.9; reciprocity formula immediately before (4.8) for the supplementary opposite-row identity.", "grounding": "search_arxiv_theorems complete-statement query returned this paper; exact numbering checked in original. Current arXiv abstract page lists only v1.", "inspected_locations": "Section 3 printed pp.6-13 and reciprocity on p.14.", "local_pdf": "literature/papers/1709.07878v1.pdf"}, {"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorems 2.10, 2.15(s=0), 2.21 and 2.31 for exterior existence, bounded DtN and local H1 continuity; Lemmas 2.5–2.8 and proof of 2.4 for outgoing uniqueness and interior continuation; Appendix A.4 pp.279–281 trace/right inverse/duality/normal trace; compact embedding in proof of 2.27 p.126.", "grounding": "Complete-statement search_arxiv_theorems query for exterior DtN returned unrelated statements; exact published author source found through shared source audit and read directly. No arXiv identifier asserted.", "inspected_locations": "Printed pp.104–106,109–110,116–117,126–129,279–281 of the archived original, and displayed proofs/referrals; no claim to have read cited McLean/Costabel/Colton–Kress proofs.", "journal": "Acta Numerica 21, 89–305", "local_pdf": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf", "url": "https://people.bath.ac.uk/eas25/acta_numerica_final.pdf"}, {"key": "Hunter-PDE-Ch4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4: Elliptic PDEs", "cited_for": "Theorems 4.30–4.31, printed pp.114–116: zero-Dirichlet boundary H^(m+2) regularity with H^m forcing and retained L2 term; only the ancillary higher-boundary-norm assertion in proof §9. Interior and point estimates are derived in the addendum.", "grounding": "Primary mathematical theorem search for trace/regularity returned nonmatching papers; followed existing primary-source audit and read exact author original. No arXiv identifier or publication year is invented.", "inspected_locations": "Original author-hosted Chapter 4, Theorems 4.27–4.28 and proof pp.112–114, lower-order boundary proof and Theorem4.31 p.116, read through PDF reader. No local full-PDF archive or independently read deeper textbook proof is claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf"}]
---

## statement
Fix k>0 and d in the unit sphere S², before choosing the obstacles, and put
p(x)=exp(ik d·x). Let D₋ and D₊ be an original legal strictly nested CB pair:
each is a nonempty bounded open subset of R³ with smooth complete embedded
one-sided boundary Γ₋ or Γ₊; material, complete boundary, and own exterior
are connected; and closure(D₋) is compactly contained in D₊. No assumption is
made on a real-frequency interior eigenvalue or its multiplicity. Choose a
ball B_R centered at the origin with closure(D₊) compactly contained in B_R.
Translation of the center is unnecessary.

All angular integrals use ordinary surface area. All Hilbert inner products
are linear in their first slot. For each sign j, put
X_j=H^{-1/2}(Γ_j), Y_j=H^{1/2}(Γ_j), with sesquilinear dual pairing
⟨q,f⟩_j, linear in q, extending ∫Γ_j q conjugate(f).

Let Λ_j:X_j→Y_j be the real-frequency boundary single-layer operator with
kernel Φ_k(x-y)=exp(ik|x-y|)/(4π|x-y|). Its dual adjoint Λ_j^†:X_j→Y_j is
characterized by

    ⟨q,Λ_j r⟩_j = conjugate(⟨r,Λ_j^† q⟩_j).

Let Λ_{j,i} be the analogous operator with kernel exp(-|x-y|)/(4π|x-y|).
Let G_j:Y_j→L²(S²) send an exterior Dirichlet datum f to the FF4 far field
of its unique radiating solution w, namely

    w(rθ)=exp(ikr) (G_j f)(θ)/(4πr)+O(r^{-2}).

Define G_j^†:L²(S²)→X_j by

    ⟨G_j^† g,f⟩_j=(g,G_j f)_{L²(S²)}.

For θ∈S² let s_j(·;θ) be the radiating exterior Helmholtz solution
with boundary value −exp(ik x·θ) on Γ_j, and let F_j(·;θ,k) be its
FF4 far field. The far-field operator is
F_j g(ξ)=∫S² F_j(ξ;θ,k)g(θ)dθ. Define
H_j g=(∫S² exp(ik x·θ)g(θ)dθ)|Γ_j.

For f in Y₋, let w_f be its radiating exterior Dirichlet solution outside D₋,
and set P f=w_f|Γ₊. Thus P:Y₋→Y₊. Its dual adjoint P^†:X₊→X₋ is defined by
⟨P^†q,f⟩₋=⟨q,Pf⟩₊. The positive gap between the two original walls is used
in this definition and in its compactness; neither wall is replaced.

Set J=Λ_{+,i}, and give X=X₊ the Hilbert inner product

    (q,r)_J=⟨q,Jr⟩₊.

The positivity and coercivity of J make this an equivalent Hilbert norm;
J:X→Y₊ is an isomorphism. This imaginary-frequency map is the only layer
operator inverted below. Write * for ordinary Hilbert adjoints in this
normalized space and angular L², and define

    T=G₊J : X→L²(S²),                A₊=J^{-1}Λ₊^† : X→X,
    B=J^{-1}(Λ₊^†-PΛ₋^†P^†) : X→X,
    Δ=F₋-F₊,                         α=k/(8π²),
    S_j=I+iα F_j,                     C=S₊*Δ,
    B_c=B+iα A₊*T*T B,
    Q_b=(B+B*)/2,                     Q_c=(B_c+B_c*)/2.

Here S_j is the scattering operator, not a single-layer operator. Every
occurrence of T*, A₊*, B*, and B_c* uses the specified J inner product.

Fix any c with 0<c<1. For a=b,c, let E_a be the sum of all eigenspaces of
the bounded self-adjoint operator Q_a with eigenvalue strictly below c,
and let V_a=T E_a⊂L²(S²). The proof shows these spaces are finite dimensional.
Choose a J-orthonormal eigenbasis e_{a,1},...,e_{a,m_a} for E_a, with
eigenvalues λ_{a,l}<c, and put v_{a,l}=T e_{a,l}. The v_{a,l} need not be
orthonormal in angular L². In particular E_a includes the entire kernel
of Q_a, as well as its negative and sufficiently small positive eigenspaces.

Put A=Re C. Let V_ang be the angular span of all negative-eigenvalue
eigenvectors of the compact self-adjoint operator A. This is a different
construction from V_b and V_c.

Finally, define H_R:L²(S²)→H¹(B_R) and H_{R,0}:L²(S²)→L²(B_R) by
H_R g(x)=H_{R,0}g(x)=∫S² exp(ikx·θ)g(θ)dθ, with the indicated different
target norms. Here (h,z)_{H¹(B_R)}=∫_{B_R}(h conjugate(z)+∇h·∇conjugate(z))dx,
so the H¹ norm dominates the L² norm with constant one. The symbol δ_d means evaluation at d in the distributional
extension of smooth-kernel operators; it is never treated as an L² vector.
Write q_d=T*δ_d for the extension constructed in the proof, independently
of whether the two columns agree. Assertion 2 identifies it as W*p.

## Proposition

For every pair and every c specified above, the following assertions hold.

1. The actual operator differences factor as

       Δ=T B T*,              C=T B_c T*,

   and Q_b=I+K_b, Q_c=I+K_c with compact self-adjoint K_b,K_c on X.
   T is compact and injective. For A_b=Re Δ and A_c=Re C,

       (A_a g,g) ≥ c||T*g||_J²
          - Σ_{l=1}^{m_a}(c-λ_{a,l}) |(g,v_{a,l})|².                 (1)

   Thus the estimate is coercive on V_a^⊥. No real-frequency layer
   inverse or removal of a real-frequency kernel is used.

2. There is an explicitly constructed bounded operator W:X→L²(B_R),
   supported in an annulus outside closure(D₊), such that

       T=H_{R,0}* W,            T*=W* H_{R,0}.                       (2)

   Consequently V_b,V_c, and V_ang are contained in range(H_R*) and
   consist of smooth angular functions. For any finite-dimensional
   V⊂L²(S²), the exact closure criterion is

       p ∈ closure_{H¹(B_R)} H_R(V^⊥)
       ⇔ v(d)=0 for every v∈V∩range(H_R*).                           (3)

   Point evaluation in (3) refers to the smooth representative supplied
   by range(H_R*). For any of the three actual spaces above, the
   intersection in (3) is the whole space. If this condition holds,
   approximating densities can be chosen with integral exactly one.
   No bound or unit normalization of their L² norms is asserted.

3. Suppose the prescribed columns agree: Δδ_d=0. Put

       q_d=T*δ_d=W*p ∈ X.

   Then

       Λ₊^†q_d=p|Γ₊,       q_d≠0,
       Bq_d=0,             B_cq_d=B_c*q_d=Q_cq_d=0.                 (4)

   In particular q_d belongs to E_c. The angular function v_d=Tq_d
   belongs to V_c and satisfies

       v_d(d)=||q_d||_J²>0.                                        (5)

   It is a concrete obstruction to source-preserving approximation:

       inf_{g∈V_c^⊥} ||p-H_Rg||_{H¹(B_R)}
           ≥ ||q_d||_J² / ||Wq_d||_{L²(B_R)} > 0.                   (6)

   For the bare comparison, e_b=projection_{E_b}q_d is nonzero and
   v_b=T e_b has v_b(d)=||e_b||_J²>0; the analogous lower bound holds
   with e_b in place of q_d and numerator ||e_b||_J². Thus switching
   back to the bare strict-coercivity estimate does not restore the
   prescribed source.

   This failure is not an artifact of an overlarge choice T E_a: for
   any finite-dimensional V supporting a lower bound
   (A_a g,g)≥c₀||T*g||_J² on V^⊥ with c₀>0, the matching hypothesis
   implies p∉closure_{H¹}H_R(V^⊥).

4. Under the same matching hypothesis, every member of V_ang vanishes
   at d. There are therefore mass-one densities g_n∈V_ang^⊥ with
   H_Rg_n→p in H¹(B_R). They satisfy

       T*g_n→q_d≠0,          (A g_n,g_n)→0.                         (7)

   On V_ang^⊥ the form of A is nonnegative. It cannot satisfy a positive
   lower bound c₀||T*g||_J² there for any c₀>0 in the matching case.
   In particular V_c is not contained in V_ang under that hypothesis:
   (5) separates the two spaces. All kernels are still present.

5. Source restrictions supplied by (1) can be stated without a closure
   shorthand. In particular, if v_{b,l}(d)=0 for all l, then

       Re(F₋(d;d,k)-F₊(d;d,k)) ≥ c||q_d||_J²>0.                    (8)

   Hence such a pair is distinguished by the prescribed wave. The
   corresponding condition for V_c also excludes equal columns.
   These are explicitly scoped spectral-evaluation conditions on the
   actual pair. No assertion is made that general CB geometry forces
   either condition.

The proposition limits this specific finite-codimension transfer: strict
coercivity blocks the hypothetical matching source, while the weaker
nonnegative angular estimate admits it with a surviving zero mode. It
neither realizes a matching pair nor rules out a different source-sensitive
estimate. The general uniqueness target remains unresolved.

## proof
### 1. Precise exterior-scattering inputs and their applicability

The following inputs are the sound-soft specialization of Annalena Albicker
and Roland Griesmaier, *Monotonicity in inverse obstacle scattering on
unbounded domains*, Inverse Problems 36 (2020), 085014, DOI
10.1088/1361-6420/ab98a3, published version (not the March preprint).
They apply to bounded Lipschitz obstacles with connected complete exterior
in dimensions two and three. Our complete smooth obstacles satisfy these
hypotheses. No internal Dirichlet nonresonance is imposed in the parts used.

* Lemma 2.1, pp.3–4, and the exterior solution framework: each f∈H^{1/2}(Γ)
  has a unique radiating exterior Helmholtz solution. Bounded dependence
  in H¹ on bounded exterior subdomains follows from the exterior
  representation and bounded DtN map detailed below; it is not presented here as a separate verbatim clause
  of Lemma 2.1. Interior elliptic regularity gives higher norms away from
  the wall. The paper uses this solution framework and regularity in the
  proof of Theorem 5.3(a), p.13, for separated-boundary compactness.
* Equation (2.4), p.4, uses 1/(4π) in dimension three, exactly FF4.
  Equation (2.5) and the paragraph following it state unitarity of
  I+2ik|C₃|²F=I+ikF/(8π²), with no interior nonresonance restriction.
* Theorem 3.2(a),(b),(d),(e), p.5, gives
  F_j=-G_jΛ_j^†G_j^†; compactness and injectivity of G_j with dense range;
  self-adjoint positivity and coercivity of Λ_{j,i}; and compactness of
  Λ_j-Λ_{j,i}:X_j→Y_j. Theorem 3.2(c), the part concerning a real layer
  inverse, is not used.
* Equation (3.5), pp.6–7, gives H_j=Λ_j^†G_j^†. To check the constant
  directly, the far field of the single-layer potential is
  ∫Γ_j exp(-ikθ·y)q(y)dS_y in FF4. Thus H_j^†=G_jΛ_j by exterior
  uniqueness, and taking dual adjoints gives the stated identity.

The same operators occur in Xiaoxu Xu, Bo Zhang, and Haiwen Zhang,
*Uniqueness in inverse scattering problems with phaseless far-field data
at a fixed frequency*, arXiv:1709.07878v1, §§3.1–3.2. Their Lemma 3.3(a),
Lemma 3.4(1),(2), and Lemma 3.5 preserve the interior kernels. Their far
field has coefficient 1/r, so F_here=4πF_there and G_here=4πG_there;
their -4πGΛ^†G^† factorization becomes exactly the factorization above.
Their scattering coefficient ik/(2π) becomes ik/(8π²). Their Theorem 3.7,
Lemma 3.8, and Theorem 3.9 control the spectral tail, not a prescribed
angular point evaluation. They are contextual checks, not additional
black-box steps in this proof.

For clarity about the standard norm identifications: choose any original
Hilbert Riesz map J₀:X₊→Y₊ satisfying ⟨q,J₀r⟩=(q,r)_{X₊}. Then
J₀^{-1}J is bounded positive self-adjoint and bounded below. Its range is
closed; the orthogonal complement of its range is its zero kernel, so
the range is also dense. It is onto. This proves the asserted isomorphism
property of J and equivalence of the J norm, without making a claim about
Λ₊ or Λ₋ at the real wave number.

For later use of exterior continuity, Chandler-Wilde, Graham, Langdon,
and Spence, Acta Numerica 21 (2012), Theorems 2.15, 2.21 and 2.31
supply the bounded exterior DtN map N_ext:H^{1/2}→H^{-1/2}, the
representation w_f=D_k f−S_k N_ext f by volume layer potentials,
and boundedness of these potentials into local H¹. Hence
||w_f||_{H¹(K)}≤C_K||f||_{H^{1/2}} for every fixed bounded exterior
truncation K. The complete definitions, source locations, and applicability
checks, including the absence of an interior eigenvalue restriction, are
in Source Addendum A below. Differentiated kernels away from the wall
or the interior estimates in Addendum B give every fixed higher norm
on separated annuli. This supplies exterior continuity without an
unspecified radiation-condition graph.

### 2. The two-obstacle factorization is a direct identity

Because Γ₊ is a positive distance outside closure(D₋), local regularity
makes P bounded into H^s(Γ₊) for every fixed s. The embedding into
H^{1/2}(Γ₊) is compact. The solution outside D₋ and the solution outside
D₊ with datum Pf coincide outside D₊ by exterior uniqueness. Therefore

    G₋=G₊P,                 G₋^†=P^†G₊^†.

Substitution into the two exact factorizations gives

    Δ=G₊(Λ₊^†-PΛ₋^†P^†)G₊^†.                                   (9)

In particular this is not subtraction of two one-sided inequalities.
From the adjoint definitions,

    (G₊^†g,q)_J=⟨G₊^†g,Jq⟩=(g,G₊Jq)=(g,Tq),

so T*=G₊^† exactly. Equation (9) is Δ=TBT*. The operator
A₊=I+J^{-1}(Λ₊^†-J) is identity plus compact. The term
J^{-1}PΛ₋^†P^† is compact, and hence B=I+compact and Q_b=I+K_b.
T is compact and injective because J is an isomorphism and G₊ has those
properties. None of these arguments divides by Λ₊, Λ₋, or a shell operator.

### 3. Unitarity repairs the adjoint column, with an explicit correction

Both S₊ and S₋ are unitary. As a useful check on normalization, a smooth
Herglotz wave has outgoing and incoming radial coefficients
2πg(θ)/(ik) and -2πg(-θ)/(ik), respectively. Its outgoing coefficient
after scattering is (2π/(ik))(I+ikF/(8π²))g. Conservation of flux gives
the stated unitary normalization.

Since F₊=-T A₊T*,

    C=(I-iαF₊*)Δ
      =(I+iαT A₊*T*)TBT*=T(B+iαA₊*T*T B)T*=TB_cT*.               (10)

T*T is compact, so B_c=I+compact and Q_c=I+K_c. In particular the
exceptional middle operators of the bare and corrected comparisons have
been defined separately; their spectral spaces are not identified.

Set U=S₊*S₋, which is unitary. Then

    C=(U-I)/(iα),
    C*=S₋*Δ=Δ*S₊,                  C=Δ*S₋.                         (11)

Thus C is normal and has the usual optical identity C-C*=iαC*C.
All far-field kernels are smooth in both angular arguments. Identity plus
such an operator acts continuously on angular distributions. Identities
(9)–(11) extend to δ_d by distributional continuity (or by smooth cap
approximations). If Δδ_d=0, (11) gives Cδ_d=C*δ_d=0 without any claim
about another measured incidence.

More explicitly, with f=F₋δ_d=F₊δ_d, the lawful adjoint relation is

    Δ*(δ_d+iαf)=0,
    Δ*δ_d=-iαΔ*f,                (Re Δ)δ_d=-(iα/2)Δ*f.             (12)

The bare adjoint column Δ*δ_d=0 does not follow from this calculation.
Neither equality of other columns nor equality of Green kernels was used.

For completeness, actual sound-soft reciprocity adds a different adjoint
column. The identity F_j(θ;η,k)=F_j(-η;-θ,k) is stated and applied in
Xu–Zhang–Zhang, arXiv:1709.07878v1, p.14, immediately before (4.8).
It is unchanged by the common FF4 rescaling. Under Δδ_d=0 it gives

    (Δ*δ_{-d})(θ)=conjugate(Δ(-d;θ))
                 =conjugate(Δ(-θ;d))=0.                           (12a)

This is an adjoint row consequence, not Δδ_{-d}=0. It is not needed for
the proposition. In particular it does not replace either of the distinct
middle operators Q_b,Q_c by the other.

### 4. An actual finite-dimensional exception, with the correct projection

We record the small spectral argument used here. If Q=I+K with K compact
self-adjoint on a Hilbert space and 0<c<1, the eigenspaces of Q below c
have finite total dimension. Otherwise choose infinitely many orthonormal
eigenvectors; their K eigenvalues have absolute value greater than 1-c,
contradicting compactness. On the orthogonal complement of their span,
(Qx,x)≥c||x||². To see that no negative direction below c is omitted,
compress K to that complement. If its Rayleigh infimum is below c-1<0,
a minimizing unit sequence has a weak limit x and K converges strongly
along the sequence. The infimum is (Kx,x); its negativity forces ||x||=1,
since normalization of a shorter x would give a smaller quotient. Varying
x gives an eigenvector below c-1, a contradiction. This also covers a
negative eigenvalue of infinite multiplicity, which compactness excludes.

Apply this argument to Q_b and Q_c. Splitting q=T*g orthogonally into
E_a and E_a^⊥ yields

    (Q_aq,q)_J
      ≥ c||q||_J²-Σ_l(c-λ_{a,l})|(q,e_{a,l})_J|².

But (q,e_{a,l})_J=(g,T e_{a,l})=(g,v_{a,l}), which proves (1).
In particular g⊥T E_a means exactly T*g⊥E_a in the J inner product.
The correct angular exception is the image T E_a. Taking arbitrary
preimages of middle eigenvectors under G₊^† would not prove this implication.

### 5. A bounded volume-source representation of T

Choose radii r₀<r₁<R with closure(D₊)⊂B_{r₀}. Let η be a smooth radial
cutoff equal to zero on B_{r₀} and one outside B_{r₁}. For e∈X, let w_e
be the radiating exterior solution with datum Je on Γ₊. The function
ηw_e extends by zero to all of R³. Define

    W e=-(Δ_x+k²)(ηw_e)
        =-2∇η·∇w_e-(Δ_xη)w_e.                                    (13)

It is supported in r₀<|x|<r₁. Exterior continuous dependence and local
regularity show ||We||_{L²}≤C||e||_J; W is linear and bounded.
Since (Δ_x+k²)Φ_k=-δ, both ηw_e and Φ_k*(We) solve the same global
inhomogeneous equation and are outgoing. Their difference is an entire
outgoing homogeneous solution and is zero by the exterior uniqueness
and continuation underlying the cited scattering framework. Thus

    T e(θ)=G₊Je(θ)=∫_{B_R} exp(-ikθ·x)We(x)dx.

This is (2). It also proves smoothness of T e and boundedness of every
fixed angular derivative. If I:H¹(B_R)→L²(B_R) is the bounded embedding,
H_{R,0}=I H_R and T=H_R* I* W. Thus range(T)⊂range(H_R*), with the
Sobolev/Riesz identification I* explicitly accounted for. I* is determined
by (h,I*f)_{H¹}=(Ih,f)_{L²} for all h∈H¹; equivalently it is the weak
Neumann solution operator for 1-Δ_x on B_R.

The same cutoff construction for G₊ alone shows that G₊^†δ_d is defined
as an element of X, and (2) identifies this element as W*p. Passing to
the limit in H₊=Λ₊^†G₊^† gives

    Λ₊^†q_d=p|Γ₊.

Since the smooth function p has modulus one, this trace is not zero and
q_d≠0. No injectivity of Λ₊^† has been asserted or needed.

### 6. The exact source-approximation criterion and the mass normalization

For z∈H¹(B_R), the angular function H_R*z has the smooth representative

    (H_R*z)(θ)=(z,exp(ikx·θ))_{H¹(B_R)}.

Differentiating this expression in θ is legitimate because the domain is
bounded and all derivatives of the plane are bounded there. In particular

    (p,z)_{H¹}=conjugate((H_R*z)(d)).                               (14)

The orthogonal complement of closure H_R(V^⊥) consists exactly of the
z for which H_R*z∈V: this follows by writing
(H_Rg,z)=(g,H_R*z) for every g∈V^⊥. Orthogonal projection onto a closed
Hilbert subspace then proves (3) from (14). This criterion retains the
entire dual nullspace; if H_R*z=0, (14) already gives (p,z)=0.

For an arbitrary finite V satisfying (3), take any sequence h_n∈V^⊥
whose Herglotz fields converge to p in H¹. The difference of those fields
and p solves Helmholtz on B_R. The interior point estimate at the center
therefore gives ∫h_n=H_Rh_n(0)→p(0)=1. Dividing h_n by its nonzero
mass for sufficiently large n preserves V^⊥ and the H¹ limit and gives
mass exactly one. This also proves the mass assertion for a finite V
whose members themselves need not have smooth representatives.

For the constructive sufficiency used in this candidate, assume V is
finite dimensional, smooth, and each v∈V vanishes at d. Let ρ_ε be
smooth, nonnegative densities of mass one supported in shrinking spherical
caps about d. Then H_Rρ_ε→p uniformly with each fixed spatial derivative,
and hence in H¹(B_R). For an angular orthonormal basis u₁,...,u_m of V,

    (ρ_ε,u_l)→conjugate(u_l(d))=0.

It follows that h_ε=(I-projection_V)ρ_ε still has H_Rh_ε→p, and its
mass m_ε=∫h_ε tends to one. For all sufficiently small ε put
g_ε=h_ε/m_ε. These densities belong to V^⊥, have mass exactly one,
and give H_Rg_ε→p. The normalization is by mass, never by L² norm.
The cap L² norms diverge; subtraction of terms tending to zero and
division by m_ε→1 do not change that fact.

Conversely, for e∈X with v=Te∈V, (2) implies

    (H_Rg,We)_{L²}=(g,v)=0              for g∈V^⊥,
    (p,We)_{L²}=(q_d,e)_J=conjugate(v(d)).                          (15)

Thus a nonzero v(d) is an obstruction to every possible sequence in
V^⊥, not merely to the naive projection of one chosen cap sequence.

### 7. Matching forces the strict-coercivity obstruction

Suppose Δδ_d=0. Equation (9), or cap limits and (2), gives T Bq_d=0;
injectivity of T implies Bq_d=0. Equations (10)–(11) similarly give
B_cq_d=B_c*q_d=0, so Q_cq_d=0. Since c>0, q_d∈E_c. Taking e=q_d in
(15) proves (5). For g∈V_c^⊥, the Cauchy–Schwarz inequality gives

    ||p-H_Rg||_{H¹} ||Wq_d||_{L²}
       ≥ |(p-H_Rg,Wq_d)_{L²}|=||q_d||_J².

The denominator is positive: Wq_d=0 would give Tq_d=0 by (2), then
q_d=0. This proves (6).

For the bare comparison, (Q_bq_d,q_d)_J=Re(Bq_d,q_d)_J=0. If
projection_{E_b}q_d were zero, the coercive estimate on E_b^⊥ would
give 0≥c||q_d||_J², impossible. Thus e_b≠0 and
(q_d,e_b)_J=||e_b||_J². Equations (15) and Cauchy–Schwarz prove the
claimed bare obstruction and lower bound.

The finite correction terms can also be seen without a closure argument.
At the prescribed point the limit of (1) is

    Re C(d,d) ≥ c||q_d||_J²
                     -Σ_l(c-λ_{c,l})|v_{c,l}(d)|².                (16)

Under matching, q_d is entirely in the zero eigenspace of Q_c. For every
eigenbasis above, v_{c,l}(d)=0 when λ_{c,l}≠0, and

    Σ_{λ_{c,l}=0}|v_{c,l}(d)|²=||q_d||_J².

Thus the retained zero-mode correction in (16) cancels the coercive term
exactly. It cannot be dropped as a harmless finite-dimensional error.

For the assertion about any other strict-coercivity exception V, suppose
H_Rg_n→p with g_n∈V^⊥. Equation (2) gives T*g_n→q_d≠0. For a=b the
limiting quadratic form is Re(Bq_d,q_d)_J=0; for a=c it is
(Q_cq_d,q_d)_J=0. The presumed lower bound would give
0≥c₀||q_d||_J², a contradiction. This comparison does not require
identifying V with T E_a or assuming that its members are smooth.

### 8. The nonnegative angular space permits approximation but keeps the kernel

By (1), A is positive on V_c^⊥. Its negative eigenspace is therefore
finite dimensional: more than dim(V_c) mutually orthogonal negative
eigenvectors would have a nonzero linear combination in V_c^⊥, where
their strictly negative form contradicts (1). Compact self-adjointness
and the negative-Rayleigh-quotient minimization argument of Section 4
show that A is nonnegative on V_ang^⊥.

If Aψ=λψ with λ<0, then

    ψ=λ^{-1}T Q_cT*ψ ∈ range(T).

This proves V_ang⊂range(T), including its smoothness and the range
condition in (3). Under matching Aδ_d=0 by (11), and self-adjointness
gives λ conjugate(ψ(d))=(δ_d,Aψ)=(Aδ_d,ψ)=0. Hence ψ(d)=0.
Section 6 supplies mass-one g_n∈V_ang^⊥ with H_Rg_n→p.

Equation (2) gives T*g_n→W*p=q_d in X. The exact middle factorization
gives, even though ||g_n||_{L²} is unbounded,

    (A g_n,g_n)=(Q_cT*g_n,T*g_n)_J→(Q_cq_d,q_d)_J=0.

This proves (7) and rules out a positive coercive lower bound on
V_ang^⊥ in the matching case. Since every function in V_ang vanishes
at d but Tq_d does not, V_c is not contained in V_ang. No assertion
that either angular space is the full shell eigenspace has been made.

### 9. Continuity of the quantities actually used; scoped source consequence

If H_Rg_n→p in H¹(B_R), the incident trace on either original wall
converges in H^{1/2}. Since the difference of incident fields solves the
homogeneous Helmholtz equation on B_R, interior estimates improve this
to convergence in every fixed higher norm on a neighborhood of the walls.
The corresponding exterior scattered fields converge in local H¹ by
the exterior solution estimate; their far fields converge because
F_jg_n=-G_j H_jg_n. Normal traces converge in H^{-1/2} by the weak
Green formula for Helmholtz solutions, and in higher norms when the
higher incident trace regularity is used. P and all bounded layer maps
in (9) are continuous in their stated spaces.

Most importantly, T*g_n converges by the bounded map W* in (2).
Consequently both diagonal quadratic forms in (1) converge via their
middle factorizations. Convergence of Δg_n alone would not justify a
diagonal pairing with unbounded g_n, so it has not been used that way.

Apply (1) for the bare comparison to smooth caps about d and use the
middle factorization to pass to the limit. The left side tends to
Re Δ(d,d). If all v_{b,l}(d) vanish, the finite correction terms vanish,
giving (8). The corrected version uses C(d,d) in the same calculation.
These conclusions require the stated evaluations of the actual spaces;
finite dimensionality alone does not establish those evaluations.

This completes the proof of the proposition.

## Coverage and the remaining N arrow

The operators above use both complete original obstacles and only the
known zero column as data. They keep all real-frequency kernels. The
conditional obstruction is specific to these physical boundary and
scattering maps; it is not an abstract Hilbert-space example offered as
a realization of a shell. In particular (5), (6), and the exact
zero-mode payment in (16) are additional mathematical content beyond
rewriting a source as a member of a finite-dimensional range.

The remaining uniqueness issue is still to exclude Bq_d=0 for the actual
fixed unit source by further geometric or source information. In the
matching case this is exactly the original zero-column condition because
T is injective. The present construction supplies no new reason that a
general nonsymmetric CB pair cannot have that condition. Requiring the
strict-coercivity exception to vanish at d would exclude it, but that is
a new hypothesis, and the matching hypothesis instead produces the
explicit nonvanishing vector (5). Removing only negative angular modes
does not remove q_d. The probe therefore identifies a concrete limitation
of the proposed transfer and leaves general N/CB/SC open.


## Inspected scattering-source register and scope audit

## Load-bearing source register

**AG2020-published.** Annalena Albicker and Roland Griesmaier,
*Monotonicity in inverse obstacle scattering on unbounded domains*,
Inverse Problems 36 (2020), 085014 (27 pages),
DOI 10.1088/1361-6420/ab98a3.

The original inspected files are
../../literature/papers/Albicker_Griesmaier_2020_published.pdf and the
already extracted sibling .txt. Read directly the 17:08Z author round: setup §2;
Lemma 2.1 and its proof; (2.4)–(2.5) and the scattering-operator paragraph;
Theorem 3.2(a–e) and its proof reference; (3.5); Theorem 4.1 and its full
proof with Lemmas 4.2–4.3; Lemma 5.2; Theorem 5.3 and its full proof;
Theorem 5.5, Remark 5.6, and the opening proof showing the extra spectral
hypotheses. The paper header records received 11 March, revised 17 May,
accepted 2 June, and published 20 August 2020.

The complete relevant imports and applicability checks are:

1. Lemma 2.1, printed pp.3–4: on the exterior of the indicated bounded
   Lipschitz obstacle with connected complement, H^{1/2} Dirichlet data
   (and H^{-1/2} Neumann data for the paper's other component) have a
   unique radiating weak Helmholtz solution. Only the pure Dirichlet case
   is used. Our full smooth obstacles satisfy these hypotheses. Bounded
   dependence and separated-boundary regularity are derived/used as
   explained in candidate proof §§1–2, not misquoted as verbatim extra
   clauses in Lemma 2.1.
2. Equation (2.4) and the paragraph after (2.5), p.4: in dimension three
   the coefficient is 1/(4π), and I+2ik|1/(4π)|²F is unitary. Hence the
   exact coefficient in this project's angular L² normalization is
   α=k/(8π²). All angular measures here are ordinary surface measure.
   Neither unitarity nor exterior solvability imposes interior
   Dirichlet nonresonance.
3. Theorem 3.2(a),(b),(d),(e), p.5: F=-GΛ^†G^†; G is compact, injective,
   and has dense range; Λ_i is self-adjoint and coercive as a map
   H^{-1/2}→H^{1/2}; Λ-Λ_i is compact in those spaces. Candidate §1
   expands the operators and all adjoints. The proof in the original
   paper points to its reference [31], Lemmas 1.13–1.14 and Theorem 1.15.
   That reference is recorded as the paper's proof source, not falsely
   reported as a book independently read the 17:08Z author round. The real-frequency
   inverse in 3.2(c) is deliberately not an import.
4. Equation (3.5), pp.6–7: H^†=GΛ, equivalently H=Λ^†G^†, with the
   sesquilinear Sobolev duality used by the paper. The candidate also
   derives this identity directly from the single-layer far field and
   exterior uniqueness. It is not inverted at the real wave number.
5. Theorem 5.3(a) proof, p.13: the separated-boundary trace of an exterior
   solution is compact and intertwines the two boundary-to-far-field
   maps. The candidate uses this mechanism for the actual strict nesting
   and derives the nested difference directly. It does not subtract
   same-direction inequalities for two obstacles.

The source's Theorem 4.1 concerns localized sequences avoiding an arbitrary
finite angular space; it does not prescribe their Herglotz limit as p.
Theorem 5.3 concerns the form Re F+H_B*H_B for an interior test domain,
not the bare two-obstacle difference. Both were inspected for their
mechanism, and neither is silently substituted for the candidate's
two-obstacle calculation. Theorem 5.5 has explicit internal nonresonance
assumptions even in its pure Dirichlet specialization; it is not used.

The p.13 preimage description of the finite angular exception does not
by itself prove the needed orthogonality implication. Candidate §4 fixes
the issue with the actual image V=T E and the exact equality
(T*g,e)_J=(g,Te), after using J=Λ_{+,i} as the trace-space Riesz map.
This is an audit of that proof interface, not a claim that the published
shape characterization is false.

**AG2020-preprint (comparison only).** The inspected local files are
../../literature/papers/Albicker_Griesmaier_2020_CRC2020-6.pdf and .txt.
The cover says March 2020 and the mathematical title page says
11 March 2020. Theorem 3.2 and the complete relevant Theorem 5.3(a)
argument were compared the 17:08Z author round. The finite-preimage wording is also
present there. No preprint statement replaces the published version.

**XXZ2017v1.** Xiaoxu Xu, Bo Zhang, and Haiwen Zhang,
*Uniqueness in inverse scattering problems with phaseless far-field data
at a fixed frequency*, arXiv:1709.07878v1 (22 September 2017).
Original files: ../../literature/papers/1709.07878v1.pdf and .txt.
Read directly the 17:08Z author round: §3 including Lemma 3.1, Remark 3.2, Lemmas
3.3–3.5 and proofs, Theorem 3.7 and full proof, Lemma 3.8, Theorem 3.9
and proof; also the reciprocity formula on p.14 immediately before (4.8).

Its sound-soft setting is a bounded C² obstacle with connected complete
exterior, covered by the original smooth pair. The data-to-pattern G maps
H^{1/2} boundary data to the coefficient of exp(ikr)/r. Lemma 3.3(a)
states F_old=-4πG_old Λ^†G_old^†; Lemma 3.4(1),(2) states imaginary-layer
coercivity and compact real-minus-imaginary difference; Lemma 3.5 keeps a
finite far-field kernel. Since F=4πF_old and G=4πG_old,

    4π(-4πG_oldΛ^†G_old^†)=-GΛ^†G^†.

The old scattering coefficient ik/(2π) likewise becomes ik/(8π²).
Theorem 3.7 assumes a compact normal operator with a coercive-plus-compact
middle factor and finite kernel of the exterior adjoint; it obtains only
a finite number of bad-sign eigenvalues. Lemma 3.8 and Theorem 3.9 give
the sound-soft real-part and normalized spectral-tail consequences.
None of those results controls evaluation at the fixed d, so they are
comparison/context, not black boxes for source separation.

The exact reciprocity statement used only in candidate (12a) is
F(θ;η,k)=F(-η;-θ,k) for all θ,η∈S². Multiplying both sides by 4π leaves
it unchanged. This gives Δ*δ_{-d}=0 from the one zero incidence column;
it does not give an additional zero incident column.

The arXiv theorem search was run with the complete sound-soft
factorization/coercivity statement. It returned 1709.07878 with a
theorem labelled 'Theorem 9' by the search index, about the complete
eigensystem, plus irrelevant results. That index label is not substituted
for the paper's own numbering. The exact factorization, definitions, and
proofs were taken from the inspected local text. A fresh primary-page
read at https://arxiv.org/abs/1709.07878 showed only v1 in the submission
history. The DOI web-open for AG2020 returned an access error; the local
published text was available and used. The access error says nothing
about correctness or the existence of later literature. The helper's
earlier no-corrigendum search remains advice, not a new exhaustive audit
by this author.

## Standard analytic steps and what is actually derived

The candidate states the trace spaces and the adjoint conventions before
using them. Its imaginary-layer Riesz isomorphism is justified by a
bounded-below positive operator with closed dense range. The required
finite spectral cutoff is proved with compactness and a negative
Rayleigh-quotient minimization; no unnamed full spectral theorem is
needed as an extra carrying import. The general dual closure criterion
uses the equality between the annihilator of a range and the kernel of
the adjoint, which is derived from the defining inner product, followed
by projection onto a closed Hilbert subspace. The constructive direction
for the actual smooth finite spaces is proved separately with cap
densities and an exact mass-one correction.

The cutoff identity T=H_{R,0}*W is derived in candidate §5, with
W e=-(Δ_x+k²)(ηw_e). Its sign uses (Δ_x+k²)Φ_k=-δ. The outgoing
homogeneous uniqueness step is the same standard Green/Rellich step
explicitly used in AG2020 Lemma 4.2, p.8: an entire outgoing homogeneous
solution is zero. This is distinct from interior Dirichlet uniqueness,
which can fail at the retained real-frequency resonances.

The H¹→boundary and normal-trace continuity in candidate §9 uses the
usual Sobolev trace H¹→H^{1/2} on a smooth hypersurface, and the weak
normal trace estimate H¹ plus Δu∈L²→H^{-1/2}. For a Helmholtz solution,
Δu=-k²u; the normal estimate follows directly by testing Green's formula
against a bounded H¹ lift of each H^{1/2} trace. Local smoothness of
incident-field limits near an interior wall follows from interior
elliptic estimates. These hypotheses hold on collars of the full
original walls because B_R contains closure(D₊) with a positive gap.

## Narrow logical test of the bare adjoint inference

This is a two-dimensional matrix test of an algebraic lemma, not an
obstacle, a shell, or a counterexample to the uniqueness target.
For any α>0 let

    S₊ = [[0,1],[1,0]],       S₋ = [[0,-1],[1,0]],
    F_j=(S_j-I)/(iα),         Δ=F₋-F₊.

Both S_j are unitary, and therefore each F_j is normal with the required
unitary-scattering circle normalization. Explicitly,

    Δ = [[0,2i/α],[0,0]],
    Δ e₁=0,                  Δ*e₁=(0,-2i/α)≠0,
    C=S₊*Δ=diag(0,2i/α),    C e₁=C*e₁=0.

If the two directions are exchanged by R=S₊, the reciprocal algebra
S_j^T=R S_j R also holds. The allowed opposite-row identity is
Δ*e₂=0. Thus unitarity (even with this reciprocal matrix symmetry) does
not imply the bare same-direction adjoint column vanishes. This test is
used solely to reject that inference. The candidate's finite-codimension
limitation is independently derived from the actual physical maps.



# Analytic and functional-analytic source addendum

This addendum forms part of the submitted proof. Its notation agrees with
the statement, except that the auxiliary volume domains and layer potentials
introduced here are explicitly local to this addendum. No internal project
fact is used. References to other audit reports are source-discovery records,
not mathematical dependencies.

## A. Exact additional primary source and exterior continuity

Source CWGLS2012: Simon N. Chandler-Wilde, Ivan G. Graham, Stephen Langdon,
and Euan A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037. The inspected original is the full published
author/repository PDF archived as
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf, with its
existing text extraction. The author-hosted original is
https://people.bath.ac.uk/eas25/acta_numerica_final.pdf.
The archived copy includes a repository cover: printed page p is its
one-based PDF page p−87.

Here are the precise imported specializations, with their definitions and
locations. In this paragraph only, let O be a bounded Lipschitz open set
with connected exterior, Γ=∂O, and let n point out of O. Let
S_k q(x)=∫Γ Φ_k(x−y)q(y)dS_y and
D_k f(x)=∫Γ ∂_{n(y)}Φ_k(x−y)f(y)dS_y be the volume single- and
double-layer potentials. They are distinct from the scattering operators
S_j in the proposition. Their kernel is Φ_k=e^{ik|x−y|}/(4π|x−y|).

1. Theorem 2.10, printed p.106, together with the exterior problem (2.12)
   on p.105: for every k>0 and f∈H^{1/2}(Γ), there is a unique radiating
   Helmholtz solution w_f∈H¹ locally up to the full exterior boundary,
   smooth in the open exterior, with trace f. Its normal trace is defined
   by the weak Green formula described below. The existence proof refers
   forward to Corollary 2.28; that corollary and the proof of Theorem 2.27
   were inspected on pp.126–127. They use a combined-potential argument,
   with no exclusion of interior Dirichlet eigenvalues.
2. Theorem 2.31, printed p.129, gives a bounded exterior Dirichlet-to-Neumann
   map N_ext:H^{1/2}(Γ)→H^{-1/2}(Γ), N_ext f=∂_n w_f. Its definition and
   derivation are on pp.128–129, equations (2.84)–(2.85). The proof uses
   combined-potential invertibility from Theorem 2.27, not invertibility
   of the real single-layer boundary operator. The boundedness assertion
   holds for every real k>0.
3. Theorem 2.21 and equation (2.48), printed p.117, give
   w_f=D_k f−S_k N_ext f in the exterior. The surrounding proof derives
   it from Green representation on a truncated exterior and the radiation
   condition. Theorem 2.15, printed p.110, at s=0 states the bounded maps
   χS_k:H^{-1/2}(Γ)→H¹(R³) and
   χD_k:H^{1/2}(Γ)→H¹(O) and H¹(R³\closure(O)), for a smooth compact
   cutoff χ equal to one near closure(O). Consequently for every bounded
   truncation K of the exterior, with its boundary collar included,

       ||w_f||_{H¹(K)} ≤ C_K ||f||_{H^{1/2}(Γ)}.

   This last inequality is a consequence of the displayed representation
   and the two bounded potential maps, not a quotation of an unstated
   clause of AG2020 Lemma 2.1. It supplies all exterior continuous dependence
   used in proof §§1,2,5,9 and avoids needing to assert closure of a
   radiation-condition graph without specifying its topology.
4. On sets a positive distance from Γ the differentiated potential kernels
   are smooth, with uniformly bounded Sobolev norms as functions of y.
   Differentiation of the duality integrals therefore gives bounded maps
   f↦w_f into every fixed C^m norm on such sets. In particular P is
   bounded into H^s(Γ₊) for every fixed s. Compactness into H^{1/2}(Γ₊)
   follows from the Sobolev compact embedding explicitly recalled in CWGLS Theorem 2.27's proof, p.126,
   for H^t(Γ)→H^r(Γ), −1≤r<t≤1; taking t=1,r=1/2 is sufficient.
5. Lemmas 2.5–2.8, printed pp.105–106, state the radiating far-field
   expansion and Rellich's zero-flux/zero-far-field uniqueness on the
   connected exterior. An entire radiating homogeneous Helmholtz solution
   is zero: its interior Green identity on a ball makes the imaginary
   outgoing flux zero, Lemma 2.8 makes it zero outside the ball, and
   interior continuation makes it zero everywhere. Interior analyticity
   and continuation are explicitly used in the proof of Theorem 2.4,
   p.104. Only the connected-domain conclusion is used here. The far-field
   normalization in CWGLS is e^{ikr}/r; thus its far field equals our
   FF4 far field divided by 4π. Vanishing is invariant under that factor.

Every geometry used here is a full original smooth bounded obstacle with
connected exterior. The exterior estimates do not require a nontrapping,
star-shaped, simply connected, or nonresonant interior. They are estimates
at the fixed k, with constants allowed to depend on that k and the domain.
The source refers to McLean, Costabel, and Colton–Kress for some foundational
potential and trace theorems. Their uninspected book/paper proofs are not
claimed as directly read; the exact published statements actually used
above were read in CWGLS itself.

## B. Trace, duality, weak normal traces, and local regularity

CWGLS Appendix A.4, printed p.279, equation (A.24) and the paragraphs
following it: on a Lipschitz boundary Γ, H^{-s}(Γ) realizes the continuous
sesquilinear dual of H^s(Γ), |s|≤1, via the extension of
∫Γ q conjugate(f). The map γ:H¹(O)→H^{1/2}(Γ) is bounded and has a
bounded linear right inverse L:H^{1/2}(Γ)→H¹(O). These are exactly the
spaces and the linear-first pairing used in the statement. Norms from
different local charts are equivalent; equality of such auxiliary norms
is never used. The H¹(B_R) norm for the numerical lower bound (6) is
the specified usual norm, so ||h||_{L²}≤||h||_{H¹} has constant one.

CWGLS Appendix A.4, printed pp.280–281, (A.27)–(A.29): if u∈H¹(O)
and Δu∈L²(O), the weak normal trace is in H^{-1/2}(Γ) and is defined by

    ⟨∂_n u,φ⟩ = ∫_O [∇u·∇conjugate(Lφ)+(Δu)conjugate(Lφ)] dx.

The value is independent of L because two lifts differ by an H¹_0
function, which may be approximated by compactly supported smooth tests.
Cauchy–Schwarz gives

    ||∂_n u||_{H^{-1/2}} ≤ C (||u||_{H¹}+||Δu||_{L²}).

For Δu=−k²u this proves the normal-trace continuity in §9. The same
trace and lift statements apply to bounded collars of either side of
each smooth original wall. No cross-wall H² extension is inferred.

For interior regularity the needed constant-coefficient conclusion can
be derived directly. If z∈H¹(O) and (Δ+k²)z=0, choose χ∈C_c^∞(O).
As an identity on R³ after extension by zero,

    (1−Δ)(χz)=(1+k²)χz−2∇χ·∇z−(Δχ)z.

The right side is in L² and has norm at most C||z||_{H¹(O)}. The Fourier
multiplier (1+|ξ|²)^{-1} shows χz∈H². Repeating on successively smaller
cutoff supports proves ||z||_{H^m(K)}≤C_{m,K,O}||z||_{H¹(O)} for every
integer m and compactly contained smooth subdomain K. The elementary
Fourier Cauchy–Schwarz estimate

    ||∂^β h||_∞ ≤ C ||h||_{H^s(R³)},    s>|β|+3/2,

follows since ∫ |ξ|^{2|β|}(1+|ξ|²)^{-s}dξ<∞. Thus each fixed derivative
and, in particular, the value z(0) are continuously controlled on inner
subdomains. This proves the mass normalization step of §6 and incident
field convergence of §9 without assuming H¹ embeds into pointwise
continuous functions for arbitrary fields.

For the ancillary assertion about higher boundary norms in §9, the
consulted author source is John K. Hunter, *Notes on Partial Differential
Equations*, Chapter 4, §4.12, Theorems 4.30–4.31, printed pp.114–116,
https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf. The required
specialization is: on a bounded C^{m+2} domain, a zero-Dirichlet weak
solution of −Δz=f∈H^m is in H^{m+2}, with norm bounded by
C(||f||_{H^m}+||z||_{L²}). All m are nonnegative integers. Localize an
exterior difference on a bounded smooth truncation, subtract its smooth
incident lift near the obstacle and a smooth lift near the artificial
sphere, and apply this estimate successively to f=k²z plus the smooth
lift/cutoff terms. Interior estimates control the artificial-sphere data.
No inverse of −Δ−k² is invoked. The source's lower-order estimate and
proof and its higher-order statement were inspected online; its deeper
textbook proof reference was not independently read. No local full-PDF
archive of this Hunter chapter is claimed. The quantitative conclusion
needed for (1)–(8) already follows from the preceding explicit interior
and weak-trace arguments.

## C. Hilbert-space foundations actually used

Here the basic Hilbert tools can be derived within the proof instead of
being unexamined spectral or duality imports. A closed subspace M of a
Hilbert space has an orthogonal projection: for a point x, a sequence
whose distances to x tend to the infimum is Cauchy by the parallelogram
identity. Its limit m∈M minimizes the distance. Varying by real and
imaginary multiples of each vector of M gives x−m⊥M. This proves the
projection and the equality (M^⊥)^⊥=M used in §6.

The same argument proves Riesz representation. For a nonzero bounded
linear functional ℓ, its kernel M is closed. If a∉M, the nonzero vector
u=a−projection_M a spans M^⊥, because
x−ℓ(x)u/ℓ(u) belongs to M. Hence
ℓ(x)=(x,conjugate(ℓ(u))u/||u||²), with inner products linear first.
The zero functional has representing vector zero. This proves existence
and uniqueness of all Hilbert adjoints used here; in combination with
the preceding Sobolev dual identification it supplies the map J₀ used
in proof §1. It also gives ||L*||=||L|| for bounded Hilbert operators.

A compact operator between Hilbert spaces is a norm limit of finite-rank
operators: cover the image of its unit ball by finitely many ε-balls,
project onto the span of their centers, and obtain approximation error
at most ε. Taking adjoints preserves that estimate, so adjoints of
compact operators are compact. This justifies, in particular, compactness
of Λ₊^†−J after the Sobolev Riesz identifications, and of every compact
adjoint occurring in the middle operators. Products with bounded maps
are compact by direct images of convergent subsequences.

The weakly convergent subsequence used in §4 requires only the following
elementary Hilbert argument. The closed span of a given bounded sequence
is separable and has a countable orthonormal basis, obtained from a
countable dense set by Gram–Schmidt. Diagonal extraction makes every
coordinate converge. Bessel's inequality bounds the squared sum of
the limits, defining a Hilbert vector, and approximation by finite basis
sums proves weak convergence. A compact operator sends that subsequence
to a strongly convergent subsequence with limit equal to its value at
the weak limit. This gives the minimizing-sequence step written in §4.
Stationarity of the minimum under real and imaginary variations gives
the eigenvector equation. Compactness rules out infinitely many mutually
orthogonal eigenvectors whose eigenvalues have magnitude bounded below.
Thus the finite cutoff and nonnegative complement arguments in §§4,8
need no separate full spectral theorem. Diagonalization of the finite
dimensional self-adjoint restriction gives the displayed finite bases.

## D. Smooth distributions and scope of the imports

The incident map θ↦e^{ikx·θ}|Γ is smooth into H^{1/2}(Γ) with every
fixed angular derivative. The exterior estimates above and the cutoff
construction show smoothness in both variables of the far-field kernels.
The formula T=H_{R,0}*W makes evaluation of Te a bounded functional of
e, uniformly together with every fixed angular derivative. Its adjoint
extension at δ_d is therefore exactly W*p. Every distributional identity
used in §3 can alternatively be obtained by the mass-one smooth cap
sequence and these bounded maps; no delta is an L² vector and no bound
on the caps' L² norm is required.

The AG2020 source register and the XXZ2017v1 normalization/reciprocity
check accompany this addendum in the submitted proof. The latter's
reciprocity identity is supplementary only. Its single-wave uniqueness
claim for other data models is not imported. The arXiv theorem search
was repeated using complete sound-soft factorization/coercivity and
exterior-DtN statements: the former returned 1709.07878 with an index
number different from the printed numbering; the latter returned unrelated
theorems. Exact theorem numbers used here come from the inspected texts.
The arXiv primary page still lists only v1 for 1709.07878. An AG2020 DOI
open failed; its archived published original remains the mathematical
source. A targeted corrigendum search returned a correction to the distinct
2018 Griesmaier–Harrach *medium* paper, not a correction identified for
the AG2020 obstacle result. This is a targeted check, not an exhaustive
claim about the literature.

No import supplies source separation at the prescribed d. In particular,
no trace theorem, spectral tail result, or auxiliary mathematical Herglotz
test changes the single measured column or discards a real-frequency zero
mode. The proposition remains conditional on a hypothetical matching pair
where it says so, and contains no realization or general uniqueness claim.

## intuition
The actual middle comparison has identity-plus-compact real part. Under a hypothetical matching unit plane the scattering-corrected middle operator retains a nonzero zero mode. Every genuinely coercive finite angular exclusion blocks that plane, whereas the angular negative eigenspace allows mass-one approximation but leaves the zero mode.

exec
/bin/bash -lc 'cat ../fact_graph/facts/ccec61f8b1a236b2.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: ccec61f8b1a236b2
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Precisely specialized in proof Section 0: exterior/Sommerfeld definitions (2.9), (2.12), pp.104–105; far-field, flux and Rellich Lemmas 2.5–2.8, pp.105–106; exterior Dirichlet existence/uniqueness Theorem 2.10, p.106; layer bounds Theorem 2.15, p.110; representation Theorem 2.21/(2.48), p.117; compact surface embeddings and combined-potential invertibility Theorem 2.27/Corollary 2.28, pp.126–127; bounded exterior normal map Theorem 2.31, p.129; Lipschitz-open-set conventions pp.273–275; trace/lift, duality, zero-trace kernel and weak Green formula Appendix A.4/(A.24), (A.27)–(A.29), pp.279–281. The p.280 printed H^2=W_2^1 typo is explicitly disclosed; the needed weak-normal map on H^1 with L2 Laplacian is directly proved. No separately uninspected McLean passage is claimed. FF4 conversion is computed in the proof.", "journal": "Acta Numerica 21, 89–305", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Precisely specialized in proof Section 0: harmonic analyticity Theorem 2.10 and connected continuation Corollary 2.11, pp.24–25; compact embeddings Theorem 3.45/proof pp.73–74 and Theorem 3.49(1) p.76, with smooth-domain extension discussion p.75; real symmetric uniformly elliptic divergence-form setup (4.34)–(4.37), pp.110–111, difference-quotient proof Theorem 4.27 pp.112–114, boundary flattening and zero-Dirichlet regularity Theorems 4.30–4.31 pp.114–116; Fourier/Parseval Theorem 5.71 p.171 and Fourier Sobolev definition including negative orders, Definition 5.74/discussion pp.172–173. Real and imaginary parts, localized zero traces, smooth pullback coefficients and the Helmholtz mass term are checked explicitly. Original online passages were opened; a full local PDF archive is not claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Author revision 18 June 2014"}, {"key": "Kirsch1993", "authors": ["Andreas Kirsch"], "title": "The domain derivative and two applications in inverse scattering theory", "year": 1993, "doi": "10.1088/0266-5611/9/1/005", "cited_for": "Bounded connected C2 obstacle, fixed incident plane and k, real C2 vector perturbation: Theorem 2.1 and (2.4)–(2.5), p.83, with full proof pp.83–87, give the uniform far-field derivative as the outgoing field with trace -(a dot nu)partial_nu U. Exact spherical outgoing normal map (2.7) and compact zero-frequency comparison, p.84. The original setup p.82 and remarks p.88 were inspected; Lemma 2.2's finite-zero wording and complex dense-range assertions are not imported. Proof Section 1 additionally reconstructs the fixed-domain derivative and inverse.", "journal": "Inverse Problems 9, 81–96", "url": "https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf"}]
---

## statement
# Real boundary controls at an original nested matching pair

This is an intermediate real boundary-control proposition. It does not
assert exclusion of a fixed matching pair or general CB uniqueness.

Fix k>0 and d in S^2 before choosing the obstacles, and set
p(x)=exp(ik d dot x), with coefficient one. Let D_- and D_+ be nonempty
bounded open subsets of R^3 with complete one-sided embedded C-infinity
boundaries Gamma_- and Gamma_+. Each material, its entire boundary, and
its own exterior G_±=R^3 minus closure(D_±) are connected. Assume
closure(D_-) is compactly contained in D_+; these are the original CB
obstacles. Let U_±=p+s_± solve (Delta+k^2)U_±=0 in G_± and U_±=0 on
Gamma_±, with s_± outgoing. Suppose their complete complex far fields
agree at every theta in S^2 in the convention
s(R theta)=exp(ikR) F(theta)/(4 pi R)+O(R^-2).
Let U=U_-[p]. Thus U=0 on both complete walls and U=U_+[p] outside D_+.
Put Omega=D_+ minus closure(D_-), L=Delta+k^2, and

    q=partial_(nu_-)U on Gamma_-,    r=partial_(nu_+)U on Gamma_+,

where both normals point from the respective material into its own fluid.
Let G(z,x) be the outgoing Dirichlet Green function for G_-, normalized
by L_z G(z,x)=-delta_x, and set

    P(x,y)=partial_(nu_y)G(x,y),  x in Gamma_+, y in Gamma_-.

For every h in C-infinity(Gamma_-;R), let v_h be the unique outgoing
solution with Lv_h=0 in G_- and complete trace v_h=-h q on Gamma_-.
Define the real linear maps

    A h=Im(conjugate(r) v_h|Gamma_+),
    B(h,g)=v_h|Gamma_+ + g r,  g in C-infinity(Gamma_+;R).

All integrals below use the induced surface area measure. C-infinity
spaces have their usual Frechet topology. A complex L2 space used as a
target of a real operator has the real inner product
Re integral a conjugate(b); a product of real L2 spaces has the sum
inner product. A real distribution on a compact wall is a continuous
real linear functional on its real smooth functions. Complex
distributions and their conjugates are defined by complexification.

## Proposition

1. **Exact adjoints and ranges.** The trace is

       v_h(x)=-integral_(Gamma_-) h(y) q(y) P(x,y) dS_y.       (1)

   Consequently A has a smooth real kernel and extends compactly from
   real L2(Gamma_-) to real L2(Gamma_+). The integral in (1), evaluated
   away from Gamma_-, extends the cross-wall trace to real L2 h.
   Multiplication g->g r is bounded on L2, so B extends boundedly as

       B:L2(Gamma_-;R) x L2(Gamma_+;R) -> L2(Gamma_+;C),

   with its target regarded as real. Compactness of B is not asserted.
   For real f in L2(Gamma_+), put

       W_f(z)=integral_(Gamma_+) G(z,x) f(x) conjugate(r(x)) dS_x.

   Its real L2 adjoint is

       A* f=-Im(q partial_(nu_-)W_f).                         (2)

   For complex lambda in L2(Gamma_+), put
   Z_lambda(z)=integral G(z,x) conjugate(lambda(x)) dS_x.
   Then the real Hilbert adjoint on the just specified product domain is

       B*lambda=(-Re(q partial_(nu_-)Z_lambda),
                         Re(r conjugate(lambda))).          (3)

   The L2 closures of the ranges are exactly the orthogonal complements
   of these kernels; the smooth ranges have the same L2 closures as
   the extended L2 ranges. For C-infinity range closure the same
   formulas hold with distributional transposes and all real/complex
   distributions on Gamma_+ as the dual variables. In this assertion
   W_f and Z_lambda near Gamma_- are distributional pairings with the
   smooth, separated Green kernel; Re and Im of distributions and
   multiplication by smooth q,r are taken distributionally. No trace
   on Gamma_+ or finite-energy potential is claimed for an arbitrary
   distributional multiplier. On the open set r!=0, the second
   equation in (3) locally means lambda=i r f with f real. If lambda=i r f
   holds globally with real f in the stated scalar domain, then
   B*(i r f)=(A*f,0). A local quotient need not extend in that domain;
   in particular a quotient of an L2 lambda need not be in L2 near a
   zero of r. No critical-zero distribution is deleted, and no local
   parametrization is substituted for the full adjoint (3). These
   closure statements do not assert exact solvability.

2. **The full smooth matching domain.** B(h,g)=0 is equivalent to equality
   of the complete first shape derivatives of the two far fields, with
   the original k,d and coefficient-one p fixed. It does not assert an
   equal-data path. Precisely, for real compactly supported smooth
   ambient vector fields V_- and V_+ whose normal components on the
   respective walls are h and g, let D_j(t)=(Id+t V_j)(D_j) for small
   real t. Each full complex FF4 far field is differentiable at t=0
   uniformly in observation direction, its derivative depends only on
   that normal component, and the stated equality concerns these two
   derivatives at zero. The set r!=0 is dense in Gamma_+.
   A given real smooth h admits a real smooth g with B(h,g)=0 if and only
   if A h=0 and the real function

       g=-Re(conjugate(r)v_h)/|r|^2 on {r!=0}                (4)

   has a smooth extension to the whole Gamma_+. That extension is unique
   and the equality B(h,g)=0 holds also at every zero of r. In particular
   v_h=0 is necessary at these zeros; it alone does not certify (4).
   The graph ker B in the product C-infinity spaces is closed. No
   closedness of its projection to h, or of the smooth module
   r C-infinity(Gamma_+;R), is asserted.

   Under the additional explicit hypothesis that every zero of r is
   transverse as a map Gamma_+->C=R^2, A h=0 is sufficient for smooth
   matching. In that case the matching domain is exactly ker A. No
   transversality of the actual r is assumed in the general assertion.

3. **A forced physical annihilator and the retained translations.** One has

       W_1=conjugate(U) in Omega,       W_1=0 outside closure(D_+),
       A*1=0,                          B*(i r)=0,
       integral_(Gamma_+) conjugate(r) v_h
                      =-integral_(Gamma_-) h |q|^2 in R.      (5)

   Thus range(A) is contained in the mean-zero real functions. Every
   pair in ker B obeys

       integral_(Gamma_+) g |r|^2=integral_(Gamma_-) h |q|^2.  (6)

   For each constant real b in R^3, the pair
   (h,g)=(b dot nu_-,b dot nu_+) belongs to ker B, including at zeros of r.
   Its field is v_h=ik(d dot b)U-b dot grad U. This is the derivative of
   common translations, whose common far field changes by the factor
   exp(ik t(d-theta) dot b). Equality, rather than the common datum, is
   preserved. In particular

       integral_(Gamma_+) nu_+ |r|^2
                      =integral_(Gamma_-) nu_- |q|^2.         (7)

   Axial rotations are retained as well. For every real skew-symmetric
   3 by 3 matrix K with Kd=0, put R_t=exp(tK). The normal velocities
   h=(Kx) dot nu_- and g=(Kx) dot nu_+ belong to ker B and have
   field v_h=-(Kx) dot grad U. The common far field of the rotated
   pair R_t D_-,R_t D_+ is F(R_t^{-1}theta). This preserves equality
   of the two data. These rotations and translations are not asserted
   to exhaust ker B, nor to give independent nonzero normal velocities
   when a geometry has a stabilizer.

4. **An actual source-sensitive rank statement.** For any nonempty open
   patch Sigma of the complete Gamma_-, the real map

       h in C_c-infinity(Sigma;R) -> F_(v_h)(-d)
                          =-integral_Sigma h q^2             (8)

   is onto C. Here F_(v_h) is the FF4 far field of the mathematical
   shape derivative v_h, not an added measurement. There are two fixed
   real smooth controls h_1,h_2 supported in Sigma such that

       J(x)=Im(v_(h_1)(x) conjugate(v_(h_2)(x)))

   is a nonzero real analytic function on G_-. Therefore point evaluation
   h->v_h(x) has real rank two on an open dense subset of G_-, and its
   exceptional set is contained in the proper real analytic zero set of J.
   At every point of G_- this evaluation has rank at least one.
   This does NOT show that Gamma_+ meets the rank-two subset. For the FULL
   control space C-infinity(Gamma_-;R), at a regular outer point r(x)!=0,
   rank one means precisely range={real multiples
   of r(x)}, since common translations supply a nonzero such value.
   At r(x)=0, A h(x)=0 for all h, although some real h has v_h(x)!=0.

   More precisely, the patch/backscatter, generic-fluid and
   rank-at-least-one statements also hold with D_- replaced by any
   nonempty bounded open D in R^3 with complete one-sided embedded
   C-infinity boundary Gamma and connected exterior
   G=R^3 minus closure(D). Fix the same arbitrary k>0,d in S^2 and
   coefficient-one p; let U=p+s be its complete sound-soft outgoing
   response, q=partial_nu U, and v_h the outgoing field with trace
   -h q, where nu points out of D. For every nonempty open
   Sigma subset Gamma, real controls in C_c-infinity(Sigma) satisfy
   (8) and the two ensuing fluid-rank conclusions on G. This assertion
   requires no nested pair, no matching far fields, and no connectedness
   of the material or of its boundary beyond the stated connected
   exterior. It asserts none of the cross-wall conclusions without
   their pair hypotheses.

5. **The exact radiation pairing left by the adjoint.** Put
   w_f=W_f|Gamma_+ and let mathcal F_f be the FF4 far field of W_f. For
   all real f in L2(Gamma_+),

       (k/(16 pi^2)) ||mathcal F_f||_(L2(S^2))^2
                    =Im integral_(Gamma_+) f r w_f,          (9)
       mathcal F_f(-d)=0.                                   (10)

   Also integral r w_f=integral conjugate(r) w_f=0, both over Gamma_+.
   Thus the weighted pairing in (9), unlike these unweighted pairings,
   is the first unresolved physical quantity for an adjoint annihilator.
   Adding a real constant to f changes neither A*f nor mathcal F_f,
   w_f, or the pairing in (9).

   W_f has zero inner trace and satisfies
   L W_f=-f conjugate(r) delta_(Gamma_+) in G_-; its outer normal jump
   (exterior derivative minus shell derivative) is -f conjugate(r).
   Formula (10) uses only the specified incident plane and its outgoing
   Green reciprocity. It is a single angular zero, not zero far field.

   Here is the full finite-dimensional part of this obstruction. Let
   E_R={e in H_0^1(Omega;R): Le=0}, m=dim_R E_R, and E_C its complexification.
   For e in E_C put q_e=partial_(nu_-)e and r_e=partial_(nu_+)e. Define

       K_0={f in ker A*: mathcal F_f=0},
       Z_r={f in L2(Gamma_+;R): f conjugate(r)=0 a.e.},
       E_U={e in E_C: r_e=f conjugate(r) for some real L2 f,
                                   Im(q q_e)=0 on Gamma_-}.

   Then f -> W_f|Omega induces a real linear isomorphism

       K_0/Z_r  -> E_U,               dim_R E_U <= m-1.       (11)

   The entire eigenspace E_C is retained. With smooth f, division at
   zeros of r must be smooth in the condition r_e=f conjugate(r), and
   Z_r contains no nonzero smooth function. The mode f=1 corresponds
   to e=conjugate(U)|Omega. Thus the nonradiating annihilators are
   explicitly classified, whereas possible radiating annihilators are
   measured by the nonnegative expression in (9).

   The corresponding FULL operator statement requires no division by r.
   For complex lambda in L2, write z_lambda=Z_lambda|Gamma_+ and
   mathcal Z_lambda for its FF4 far field. Then

       k||mathcal Z_lambda||^2/(16pi^2)
                    =Im integral_(Gamma_+) lambda z_lambda,
       mathcal Z_lambda(-d)=0.                               (18)

   Put

       E_B={e in E_C: Re(q q_e)=0 on Gamma_-,
                            Re(r r_e)=0 on Gamma_+}.

   The nonradiating part of ker B* is real-linearly isomorphic to E_B
   by lambda->Z_lambda|Omega, with inverse lambda=conjugate(r_e).
   In particular its real dimension is at most m-1, with no zero-density
   quotient and no restriction at the zeros of r. Its mode lambda=i r
   corresponds to e=-i conjugate(U). This is an L2 statement; the
   distributional range criterion in part 1 remains in full force.

   The strict deficit in both bounds uses the actual plane: r cannot
   have constant complex phase on an open nonzero outer-wall patch.
   In the explicitly conditional case m=2, the nonradiating kernel of
   B* is exactly R(i r), and K_0/Z_r is exactly the constant mode. No
   multiplicity-two hypothesis is imposed in the general proposition.

6. **The first possible collar defect.** Let Z be any smooth Helmholtz
   field in an exterior collar of Gamma_-, zero on that wall, and put
   s=partial_(nu_-)Z. In Fermi coordinates z=y+t nu_-(y), suppose
   Im(c q s)=0 on a wall patch for a fixed nonzero c in C. Then

       Im(c U(y+t nu_-) Z(y+t nu_-))
           =(t^4/3) Im(c grad_Gamma q dot grad_Gamma s)+O(t^5). (12)

   The coefficient is the first possible nonzero defect, not a claim
   that it never vanishes. In particular for Z=W_f and A*f=0, on each
   open patch q!=0 one can write s=mu conjugate(q) with mu real smooth,
   and the coefficient is

       (1/3) j_q dot grad_Gamma mu,
       j_q=Im(conjugate(q) grad_Gamma q).                     (13)

   If such a real smooth mu exists over the whole closed inner wall,
   its integrated coefficient is

       -(1/3) integral_(Gamma_-) mu div_Gamma j_q.            (14)

   No such global division by q is assumed in (2) or (11).

## Exact scope and the next question

The proposition retains the actual fixed plane, outgoing inverse, both
original complete walls, every shell mode, all critical zeros, and the
full real control domain. It gives a forced cokernel mode and genuine
rank two at backscatter and at generic fluid points. It does not prove
rank two on the complete outer wall or density of range(A) in mean-zero
functions. A hypothetical isolated matching pair remains compatible
with every asserted conclusion.

The precise next source-sensitive question for the FULL L2 adjoint is
whether B*lambda=0 forces the radiation pairing in (18) to vanish.
Its scalar restriction lambda=i r f is whether A*f=0 forces (9) to
vanish. A positive answer to the full question would give codimension
at most m-1 for the closure of range(B); the scalar answer gives the
finite-dimensional statement modulo Z_r in (11). Neither would be a
fixed-pair exclusion. The present proof establishes neither implication
nor an alternative fixed-pair consumer. No same-data path is inferred
from finite fibers or derivatives.

## proof
# Proof of the real boundary-control proposition

This proof accompanies the submitted real boundary-control statement.
Its standard analytic inputs, exact sources, and hypothesis checks are
given in Section 0, followed by the complete control argument.

The argument is on the original complete domains. It does not prescribe
new physical sources or differentiate an unprovided incident column.
In particular every occurrence of the physical total field U uses the
one fixed coefficient-one incident plane p.

## 0. Analytic inputs, sources, and limited proofs

This proof uses standard analysis. It is not claimed to be independent of
all external theorems. The carrying sources below were opened at the
stated passages, with their definitions, before this submission. The
mathematical statements actually used and their specialization are given
here. Project fact 2abf707933a28273 was read for overlap and for its source
register; none of its operator conclusions is a premise of this proof.
There are consequently no fact-graph predecessors. Historical C054 and
the Kress/IKS discussions are provenance/comparison only.

The two original walls are compact, disjoint, smooth, and positively
separated. Every bounded truncation used below is a smooth open set with
finitely many boundary components. The exterior is connected. All
constants may depend on the fixed geometry and fixed positive k; no
uniform geometric, spectral, or frequency bound is asserted.

### 0.1 Trace, lifting, weak Green formula, and compactness

Source CWGLS2012 is S. N. Chandler-Wilde, I. G. Graham, S. Langdon, and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89--305,
DOI 10.1017/S0962492912000037. The actual carrying original is the
published author/repository PDF at
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf
(also archived in the project). Its definition of a Lipschitz open set
is Appendix A.2, pp.273--274; unlike its word "domain", that phrase does
not require connectedness. The normal points from the bounded material
into its complement.

The used trace statement is in Appendix A.4, p.279, following (A.24):
on a Lipschitz open set O, the map gamma:H^1(O)->H^{1/2}(boundary O)
is bounded and has a bounded linear right inverse. The kernel of gamma
is H_0^1(O), the closure of compactly supported smooth functions, as
stated on p.280 before (A.27). Equation (A.24), p.279, identifies
H^{-1/2} with the continuous anti-dual of H^{1/2} using the extension
of integral a conjugate(b). Thus for a smooth interior surface Sigma
and sigma in L2(Sigma),

    |integral_Sigma sigma conjugate(gamma z)|
          <= C ||sigma||_L2 ||z||_H1.

The trace on such an interior surface is obtained on either side in a
smooth bounded collar. The two traces agree for a single H^1 function.
Consequently every surface forcing used here is an H^1 dual functional.
We do not make that assertion for arbitrary distributions.

CWGLS2012 (A.27)--(A.29), pp.280--281, gives the used weak normal trace:
if z in H^1(O) and Delta z in L2(O), then partial_n z in H^{-1/2}
is determined by

    <partial_n z,phi> = integral_O
              [grad z dot grad conjugate(L phi)+(Delta z)conjugate(L phi)],

where L is a bounded trace lift. It obeys the bound
C(||z||_H1+||Delta z||_L2), and replacing L phi by any H^1 function with
trace phi gives the same value. These statements apply to the shell,
each truncated exterior, and separate collars. No regularity through a
surface source is inferred. The source's own references to McLean are
not claimed as separately inspected book passages. The introductory
line on p.280 literally prints the inconsistent equality H^2(D)=W_2^1(D);
this was checked in the rendered original, not silently corrected OCR.
Our space is explicitly {z in H^1(O): Delta z in L2(O)}. The displayed
normal-trace formula proves the claimed mapping on that space directly:
two lifts differ by an H_0^1 function, on which the weak equation and
density give zero difference; Cauchy--Schwarz and the bounded lift give
the stated norm estimate. Nothing relies on the misprinted exponent.

For compactness, the exact used theorem is John K. Hunter, *Notes on
Partial Differential Equations*, author's revision 18 June 2014,
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf,
Theorem 3.45 and proof, pp.73--74, and Theorem 3.49(1), p.76.
Specialized to n=3,p=q=2, these give compact H_0^1(O)->L2(O) for
bounded open O, and compact H^1(O)->L2(O) when O is bounded with C^1
boundary. Section 3.11, p.75, explains the finite-chart extension.
These hypotheses hold for the shell and the enclosing truncation.
The theorem is used componentwise for complex functions. The compact
surface embeddings H^t(Sigma)->H^s(Sigma), -1<=s<t<=1, are explicitly
stated and used in CWGLS2012, proof of Theorem 2.27, p.126.

For clarity, the smooth-domain trace construction can also be seen
directly in a flat chart. Put a=(1+|xi|^2)^{1/2}. For a compactly supported
smooth function on t>=0, integration of the derivative of its squared
tangential Fourier transform gives

    a |u_hat(xi,0)|^2 <= integral_0^infinity
                           (|partial_t u_hat|^2+a^2|u_hat|^2)dt.

Integration in xi proves the trace estimate. Conversely
u_hat(xi,t)=exp(-at)g_hat(xi) has that H^1 energy exactly
integral a|g_hat|^2 dxi. Multiplying by cutoffs and summing in smooth
boundary charts gives the bounded lift. The chart definitions of the
fractional norms and duality are precisely those in CWGLS2012 (A.23)--(A.24).
Smooth prescribed data have a smooth lift by constant normal extension
times a collar cutoff. These lifts do not require solving Helmholtz.

### 0.2 Boundary regularity and distributional continuation

Hunter's original Chapter 4 was opened at equations (4.34)--(4.37),
pp.110--111, the difference-quotient proof of Theorem 4.27, pp.112--114,
and Theorems 4.30--4.31 with their preceding change-of-variables argument
and proof, pp.114--116. The precise used boundary assertion is this:
for a bounded C^{j+2} open set O, a real symmetric uniformly positive
matrix a with C^{j+1} coefficients, F in H^j(O), and
z in H_0^1(O) satisfying -div(a grad z)=F weakly, one has

    z in H^{j+2}(O),
    ||z||_{H^{j+2}} <= C (||F||_{H^j}+||z||_L2),  j=0,1,2,... .

The source's j=0 proof estimates tangential difference quotients first;
uniform positivity of the normal coefficient then recovers the second
normal derivative from the equation. Its higher-order statement follows
by iteration. We apply the real theorem separately to real and imaginary
parts. For a fixed Helmholtz field the leading matrix is the identity,
and F=k^2 z; bootstrapping gives every finite order. For the pulled-back
equation the leading matrix is real, smooth and uniformly positive for
small real t. The mass term k^2 n_t z is put on the right-hand side.

Here is the actual localization, so this theorem is never applied to a
nonzero artificial boundary trace. Near a physical wall subtract its
smooth collar lift and multiply by a cutoff that is one near that wall
and vanishes near an enclosing sphere lying in the fluid. The resulting
function has zero trace on every boundary of the bounded truncation.
The cutoff commutators are supported away from the physical wall, where
interior regularity supplies all required orders. Apply the theorem at
j=0 and then at successive j. For shell eigenfunctions no lift is needed:
their full Dirichlet trace is zero. Resonance affects solvability, not
these a priori regularity estimates; no eigenfield is projected out.

The distributional regularity used for zero extension can be proved in
the needed constant-coefficient case. A compactly supported distribution
has finite order, so testing it on exponentials shows that its Fourier
transform grows at most polynomially. It therefore belongs to H^{-N}
for some integer N. The Fourier transform is an L2 isomorphism with the Parseval identity
of Hunter Theorem 5.71, p.171 (normalization constants can be absorbed
in the Sobolev norm). The Fourier definition, including negative
orders, is Hunter, Section 5.C, Definition 5.74 and discussion,
pp.172--173.
If (Delta+k^2)z=0 distributionally, then for a compact interior cutoff chi,

    (1-Delta)(chi z)=(1+k^2)chi z
                         -2 grad chi dot grad z-(Delta chi)z.

When z is locally H^s on a slightly larger set, the right side is
H^{s-1}; multiplication in Fourier space by (1+|xi|^2)^{-1} puts chi z
in H^{s+1}. Repeating on nested cutoffs starts at s=-N and proves every
finite Sobolev order. For s>|alpha|+n/2, the integrability of
|xi|^{2|alpha|}(1+|xi|^2)^{-s} and Fourier Cauchy--Schwarz bound
the sup norm of partial^alpha z. Thus z is smooth. The same argument
starting at H^1 gives bounded higher interior norms on smaller sets.

For analyticity the exact imported statement is Hunter Theorem 2.10,
pp.24--25: a C^2 harmonic function on an open subset of R^n is real
analytic. Its factorial derivative estimate and Taylor-remainder proof
were read, together with Corollary 2.11 and its connectedness proof,
p.25. Apply this to exp(kt)z(x) on a product with an interval in R^4;
its four-dimensional Laplacian is zero. Real and imaginary parts are
treated separately. An analytic function vanishing on an open set is
zero on its connected domain, by the open-and-closed set of points with
zero full jet. Hence a zero value and zero normal trace on a smooth
wall patch imply local zero extension and then continuation: Green's
weak formula above shows that the zero extension has no interface
source. This argument requires no analytic wall.

### 0.3 Hilbert inversion and range closure: proofs of the limited inputs

The following arguments supply the functional-analytic steps instead of
leaving "Fredholm alternative" or "orthogonal closure" as unexpanded
premises. They apply to real or complex Hilbert spaces.

A closed subspace M has an orthogonal projection: the parallelogram law
shows that any sequence in M minimizing distance to a given x is Cauchy;
its limit m lies in M. Varying m by real, and in the complex case
imaginary, multiples of elements of M proves x-m perpendicular to M.
This proves (M^perp)^perp=M. It also proves Riesz representation.
For a nonzero continuous linear functional ell, take u perpendicular to
ker ell with ell(u)!=0. Every x minus ell(x)u/ell(u) lies in ker ell,
so ell(x)=(x,conjugate(ell(u))u/||u||^2) with a linear-first complex
inner product. The anti-linear version follows by conjugation. Thus
the bounded Hilbert adjoints and the isomorphism associated with a
positive form that defines an equivalent Hilbert norm both exist.

Let K be compact on a Hilbert space. Cover the image of its unit ball
by finitely many epsilon-balls and project onto the span of their
centers. This gives a finite-rank F with ||K-F||<1. Consequently

    I+K = (I+K-F)[I+(I+K-F)^{-1}F].

The first factor has a bounded inverse by its norm-convergent Neumann
series. Write J=(I+K-F)^{-1}F and E=range J, a finite-dimensional
subspace invariant under I+J. If I+J is injective, its restriction to
E is invertible. For each y solve (I+J)e=J y in E and put x=y-e;
then (I+J)x=y. This formula gives a bounded inverse. Thus an injective
compact perturbation of an isomorphism between the Hilbert space and
its anti-dual is an isomorphism, after the positive-form identification.
This is exactly the Fredholm implication used below. The printed
standard statement is also visible in CWGLS2012, Appendix introduction,
p.269, but the limited result here has been proved.

For any bounded real Hilbert operator T, y perpendicular to range T
is equivalent to T*y=0 by the defining adjoint equality. The projection
argument then gives closure(range T)=(ker T*)^perp, with closure in the
specified Hilbert norm. In particular this applies to complex L2
regarded as a real Hilbert space, not its complex-linear adjoint.

### 0.4 Smooth range closure: the precise separation argument

Let X be a real locally convex space and M a closed linear subspace.
If x is not in M, choose a continuous seminorm p (the maximum of a
finite number of defining seminorms, with positive weights) for which
delta=inf_{m in M}p(x-m)>0. Such a p exists because an open neighborhood
of x is disjoint from M. On X/M the quotient seminorm
p_bar([z])=inf_{m in M}p(z-m) has p_bar([x])=delta. The functional
ell(t[x])=t delta on the one-dimensional span is dominated by p_bar.

For completeness, the dominated real-linear extension step is as
follows. If ell<=p on a subspace Y and z is not in Y, choose a real c
between

    sup_{y in Y}(ell(y)-p(y-z))
          and inf_{y in Y}(p(y+z)-ell(y)).

The first quantity is no larger than the second: for any y1,y2 use
ell(y1+y2)<=p(y1+y2)<=p(y1-z)+p(y2+z). The bounds obtained at y=0
also show the displayed interval has finite endpoints. Setting
ell(y+t z)=ell(y)+t c gives an extension dominated by p for positive
and negative t, by rescaling these same inequalities. A maximal
extension obtained by the union of a chain (Zorn's lemma) has the whole
space as domain, since this step extends any proper subspace. Applying
it to p_bar and pulling back gives a functional L on X with L(M)=0,
L(x)=delta, and |L(z)|<=p(z). It is continuous. This proves the exact
locally convex separation needed below.

For a compact smooth wall, a distribution is, by definition, a
continuous linear functional on its smooth functions with their usual
seminorms. Every real continuous functional on complex smooth functions
has the form Re<conjugate(lambda),w>: if w=u+iv, set
T(u)=L(u), S(u)=L(iu), and lambda=T+iS. This also proves uniqueness.
Taking X to be the real or complex smooth target regarded as real,
the preceding separation argument proves the distributional transpose
criterion. No closed range, finite energy for a distribution, or
divisibility by a vanishing coefficient follows from it.

### 0.5 Outgoing foundation and the exact shape-derivative convention

For the exterior problem, CWGLS2012 defines the complete exterior and
Sommerfeld condition in (2.9), p.104, and (2.12), p.105. Theorem 2.10,
p.106, gives existence and uniqueness for each f in H^{1/2}(Gamma)
and every real k>0 on a bounded Lipschitz obstacle with connected
exterior. The proof uses Corollary 2.28 and Theorem 2.27, pp.126--127,
with a combined-potential parameter of nonzero real part; no real
interior Dirichlet inverse or nonresonance hypothesis is used.
Theorem 2.31, p.129, gives the bounded exterior normal map
H^{1/2}->H^{-1/2}. Theorem 2.21, (2.48), p.117, gives
w=D_k f-S_k partial_n w. Theorem 2.15 at s=0, p.110, bounds compactly
cutoff single layers H^{-1/2}->H^1(R^3) and double layers
H^{1/2}->H^1 on each side. Here
S_k sigma(x)=integral exp(ik|x-y|)sigma(y)/(4pi|x-y|),
and D_k uses its material-normal y derivative. These maps prove
bounded dependence into H^1 of each fixed exterior truncation, including
its wall collar. Differentiation on separated sets, and Section 0.2
at the wall for smooth data, give the higher norms used below.

The fixed-domain inverse in Section 1 is also proved directly. Its exact
spherical outgoing normal map and the zero-frequency comparison occur
in Kirsch1993, equation (2.7) and the following paragraph, p.84.
Source Kirsch1993 is Andreas Kirsch, *The domain derivative and two
applications in inverse scattering theory*, Inverse Problems 9 (1993),
81--96, DOI 10.1088/0266-5611/9/1/005; the opened publisher scan is
https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf.
It gives the entries k h_ell'(kR)/h_ell(kR), and boundedness
H^{1/2}(S_R)->H^{-1/2}(S_R) with compact difference from
-(ell+1)/R. Thus the spherical expansion is on all angular modes.
Section 1 additionally checks the relevant fixed-argument asymptotic
and sign of its imaginary part.

CWGLS2012 Lemmas 2.5--2.6, p.105, give a smooth far field and its
limiting flux, with uniform
asymptotic w=e^{ikr}F_CW/r+O(r^{-2}) in three dimensions. Our convention
is F=4pi F_CW. Lemmas 2.7--2.8, p.106, give zero far-field/zero-flux
uniqueness on the connected exterior. All far-field limits below use
this conversion. For smooth traces on a separated sphere, (2.48)
also differentiates in angle, giving a bounded map from its H^{1/2}
trace to every fixed angular smooth norm, since the normal trace is
bounded in H^{-1/2}. These estimates justify differentiating the
complete far field after an H^1 shape differentiation.

Kirsch1993 Theorem 2.1 and (2.5), p.83, states, for a bounded connected
C^2 obstacle in dimension two or three, fixed incident plane and k,
and a real C^2 vector perturbation a, that the derivative of the far
field is the far field of the outgoing homogeneous solution with
trace -(a dot nu)partial_nu U. The defining derivative (2.4) is uniform
in observation direction. Its proof, pp.83--87, and Remark (a), p.88,
were read, including the pullback and material/Eulerian distinction;
the displayed trace in the p.83 scan was visually checked. Our two
original connected smooth obstacles and real smooth normal speeds
satisfy exactly these hypotheses. Section 1 retains the fixed-domain
derivation too; it also works for the single-obstacle statement when
the material has more than one component, since it uses only the
connected exterior and smooth compact walls. No topology or interior
nonresonance from a different range theorem is imported. The FF4
normalization simply multiplies this derivative by 4pi.

Finally, the integral Green potentials with L2 density have the claimed
finite-energy meaning without a hidden singular-kernel assumption.
For sigma in L2(Gamma_+), take the free single layer S_{Gamma_+}sigma.
Theorem 2.15 makes it H^1 locally across Gamma_+, because
L2 embeds continuously in H^{-1/2}. Its trace near Gamma_- is smooth,
by the positive gap. Add the outgoing correction with the negative of
that inner trace. The resulting field has zero inner trace, source
-sigma delta_{Gamma_+}, and is H^1 on bounded truncations; uniqueness
identifies it with integral G(z,x)sigma(x)dS_x. It has one common
H^{1/2} trace across Gamma_+, and its normal jump, exterior minus
shell, is -sigma in H^{-1/2}, as follows by applying the weak Green
formula on both sides. The L2-to-H^1 bound, trace bound, and separated
sphere far-field bound justify all L2 limits and products in Section 6.
They make no finite-energy assertion for the distributional multipliers
used only in Section 2.


## 1. Outgoing foundation and the limited shape derivative

We record the needed fixed-domain argument, with the analytic inputs
proved or precisely sourced in Section 0. It also reconstructs the
limited real shape derivative carried by Kirsch1993 Theorem 2.1.
No resonant interior Dirichlet operator is inverted. The historical
C054 fixed outgoing construction and fact 2abf707933a28273 were inspected
as provenance and overlap checks; their conclusions are not premises.

Choose R with closure(D_+) compactly inside B_R, and first consider any
one fixed obstacle D among the originals. Set X=B_R minus closure(D)
and V={w in H^1(X): w=0 on the complete inner wall}. The exact outgoing
Dirichlet-to-Neumann operator on S_R is diagonal on all spherical
harmonics of degree ell, orthonormal for surface measure on S_R, with entry

    T_ell=k h_ell'(kR)/h_ell(kR).

Here h_ell is the outgoing spherical Hankel function. Its real/imaginary
Wronskian gives

    Im T_ell=1/(k R^2 |h_ell(kR)|^2)>0.

There is no exceptional real k in its denominator. The fixed-argument
formula

    h_ell(z)=-i(2ell-1)!! z^(-ell-1) exp(iz) B_ell(z),
    B_ell(z)=sum_(j=0)^ell (-iz)^j/j!
                   product_(a=0)^(j-1) 2(ell-a)/(2ell-a)

shows T_ell=-(ell+1)/R+O(1/(ell+1)). For completeness, at fixed |z|<=M
each product is in [0,1]; its difference from 1 is bounded by
j(j-1)/(2ell) for j<=ell. The omitted tail of exp(-iz) has the same
O_M(1/ell) bound after bounding it by the sum of j^2 M^j/(ell j!).
Thus B_ell=exp(-iz)+O_M(1/ell), and Cauchy's formula on a slightly
larger disk gives the derivative estimate. Finitely many small ell
are bounded separately. Consequently T maps H^(1/2) to H^(-1/2), and
its difference from the diagonal map -(ell+1)/R is compact between
these spaces.

The form

    a(w,z)=integral_X(grad w dot grad conjugate(z)-k^2 w conjugate(z))
                  -<T gamma w,gamma z>

is a compact perturbation of the positive form
integral_X |grad w|^2+sum_(ell,m)(ell+1)|gamma w_(ell,m)|^2/R.
This positive form controls the H^1 norm: otherwise an H^1-normalized
sequence with gradient and outer trace tending to zero would have,
by compactness into L2, a limit constant on each component and with
zero outer trace. The truncated exterior X is connected. Indeed a path
in the connected full exterior can have each excursion outside B_R
replaced by a path in an obstacle-free spherical collar. The constant
limit is therefore zero, contradicting normalization. Compactness into
L2 follows in smooth boundary charts by a bounded extension and Fourier
tail truncation on a containing cube, or by Hunter Theorem 3.49(1) as
specialized in Section 0.1. The trace bound there supplies the upper
bound for the form.

The kernel of a is zero. A homogeneous solution is extended by its exact
outgoing spherical expansion. Its imaginary Green identity is
Im<T gamma w,gamma w>=0. The positive entries above force every outer
trace coefficient to be zero. The outgoing expansion is then zero
outside the sphere, and analytic continuation gives zero in the full
connected exterior. Interior analyticity can be reduced to that of
harmonic functions: exp(kt)w(x) is harmonic in (x,t) in four dimensions.
The finite-rank proof of the compact-perturbation implication in
Section 0.3 now makes a invertible as a map from V to its anti-dual.
This argument uses no inverse for a real interior Dirichlet operator.

Smooth boundary data are handled by a smooth collar lift; H^(1/2) data
by the bounded lift obtained in flattened charts from the Fourier
extension exp(-t sqrt(1+|xi|^2)). A compact volume or surface source is
a continuous functional on V in the cases used here. In particular a
density in L2(Gamma_+) defines a bounded H^1 dual functional by the trace
bound, so the same inverse gives a unique outgoing H^1 solution across
that surface. Smooth data give smooth solutions up to each separate
wall, using tangential difference quotients in flattened charts and the
equation to recover the second normal derivative, followed by iteration.
The same estimates give all fixed higher norms away from the source.

Here is the shape derivative actually required. Extend a real smooth h
to a smooth compactly supported vector field V_0 with V_0=h nu on the
wall, and with V_0=0 near S_R. For small real t, T_t=Id+t V_0 is a
diffeomorphism. Its pullback of the total field on T_t(D) has zero inner
trace and the same exterior forcing on S_R. The pulled-back coefficients
are

    A_t=det(DT_t)(DT_t)^(-1)(DT_t)^(-T),   n_t=det(DT_t).

They depend differentiably in t in the bounded form norm. The same
outgoing operator T occurs on S_R. Explicitly the pulled-back total
field solves a_t(u_t,z)=integral_(S_R)(partial_R p-Tp)conjugate(z);
this forcing is independent of t because V_0 vanishes near S_R. The inverse exists for small t by a
Neumann series about the fixed inverse, and differentiating that inverse
gives a derivative in H^1(X). The boundary estimates in Section 0.2 apply with bounds uniform for
small t: the pulled-back coefficients are uniformly positive and
bounded in each fixed smooth norm. In the equation for the difference
quotient, coefficient differences divided by t converge in every fixed
smooth norm. Starting with its H^1 convergence, the localized
Dirichlet estimates, successively at each derivative order, give
convergence in every fixed local smooth norm for the pulled-back
difference quotient. Outside the support of V_0 the equation has fixed
coefficients. In particular the bounded far-field map in Section 0.5
sends the differentiated outer trace to the uniform derivative of the
entire complex far field.
If dot u is the material derivative, the Eulerian derivative is

    v=dot u-V_0 dot grad U.

On compact fluid sets it satisfies Lv=0, by differentiating the fixed
physical equation. Outside the support of V_0 it is outgoing because
the incident p is fixed and the exact outer radiation condition was
differentiated. Its boundary trace is -h q: dot u has zero trace and
the tangential gradient of U on its zero wall is zero. Outgoing
uniqueness therefore identifies it with v_h in the statement. This
establishes the derivative for each needed real smooth direction; it
does not assume or construct a same-data deformation.

The hypothetical far-field equality has its usual precise consequence:
U_--U_+ is outgoing with zero complete far field on the connected G_+.
The spherical expansion and continuation just used make it zero there.
Since Gamma_+ is a positive distance inside G_-, its zero trace and
normal derivative are therefore those of the same smooth U on both
sides of Gamma_+. This proves the initial identification of r with
the actual outer-obstacle derivative, rather than an unrelated trace.

## 2. Green representation and the two adjoints

Define G(z,x)=Phi_k(z-x)+H(z,x), where Phi_k=exp(ik|z-x|)/(4pi|z-x|)
and H is the outgoing homogeneous correction with trace -Phi_k on the
complete inner boundary. The fixed inverse above proves its smoothness
up to a wall away from its pole. Applying Green's identity with two
small spheres about distinct poles and a large outer sphere gives
G(z,x)=G(x,z). At infinity the leading outgoing products cancel; the
remaining surface integral tends to zero. At each small sphere the
coefficient of the fundamental singularity fixes the sign.

For a smooth exterior Dirichlet solution v, the same identity between
G(x,.) and v gives

    v(x)=integral_(Gamma_-) v(y) partial_(nu_y)G(x,y) dS_y.

The normal of the fluid domain at its inner boundary is -nu_-, which
explains the positive sign with the material normal in this expression.
Taking v=-h q on that boundary proves (1). The two walls have a positive
gap, so P and every derivative needed here are smooth on their compact
product. All exchange of integrals and differentiation between those
walls is consequently justified, including distributional pairings.

The map h->v_h|Gamma_+ is injective on the full smooth real control
space: zero outer trace gives v_h=0 in G_+ by outgoing uniqueness,
then in G_- by continuation, hence hq=0 on Gamma_-. The nonzero set
of q is dense as proved in Section 3, so h=0. Its rank is infinite.
This does not imply infinite rank, or even nonzero rank, after taking
the phase projection that defines A.

For real h,f, substitution gives

    integral f A h
       =-integral_(Gamma_-) h(y)
          Im(q(y) integral_(Gamma_+) f(x) conjugate(r(x)) P(x,y) dS_x)dS_y.

Green symmetry identifies the inner integral with partial_(nu_-)W_f.
This is (2). A smooth kernel maps L2 boundedly into every fixed Sobolev
order; the compact surface embedding in Section 0.1 proves compactness
of A. More explicitly, Cauchy--Schwarz applied to each x derivative
of q(y)P(x,y) bounds the corresponding smooth target seminorm by
C times ||h||_L2. Thus S h=v_h|Gamma_+ extends to L2 controls and
||B(h,g)||_L2 <= ||S|| ||h||_L2+||r||_infinity ||g||_L2.
The target of B is complex L2 regarded as real. This bounded extension
uses the integral for v_h away from Gamma_-; it makes no H^1 trace
assertion at Gamma_- for an arbitrary L2 control h. Smooth controls
are dense in each source L2 space, so the original smooth ranges and
the extended ranges have identical L2 closures.

Likewise, for the real pairing of B(h,g) with lambda,

    Re integral B(h,g) conjugate(lambda)
      =-integral_(Gamma_-) h Re(q partial_(nu_-)Z_lambda)
          +integral_(Gamma_+) g Re(r conjugate(lambda)),

which proves (3). In particular the complex conjugation belongs on the
density in Z_lambda; replacing G by an unrecorded incoming inverse would
change this displayed convention.

An element is orthogonal to a Hilbert-space range exactly when its
adjoint is zero. Taking orthogonal complements a second time gives the
closure of that range. For the smooth spaces, a real continuous linear
functional on complex-valued smooth functions is uniquely represented
as Re<conjugate(lambda),w> with a complex distribution lambda. Applying
the same calculation gives the distributional transpose. The explicit locally convex separation proof in Section 0.4 gives
the smooth closure characterization. This says nothing about membership in a
nonclosed exact range.

On any patch r!=0, Re(r conjugate(lambda))=0 is equivalent locally to
lambda=i r f with f real, for functions or distributions. If this
representation holds globally with f in the stated scalar domain,
substitution gives Z_lambda=-i W_f and
-Re(-i q partial_nu W_f)=-Im(q partial_nu W_f). Thus B*(i r f)=(A*f,0).
This is not a reduction of the general B* kernel by local division:
f obtained from an L2 lambda may fail to be L2 near a zero of r, and
distributional pieces at such zeros remain in the full adjoint (3).
For example, a point distribution at r=0 automatically annihilates
multiplication by r in (3), but its first component still imposes the
point-control phase condition. In contrast A h at that point vanishes
for every h. The full operator has therefore kept a constraint that the
scalar projection alone loses.

## 3. Critical zeros and exact smooth matching

Neither q nor r vanishes identically on a nonempty open wall patch.
To justify the Cauchy statement used here and below, a Helmholtz field
with zero value and zero material-normal derivative on a smooth patch
extends by zero through that patch as a distributional homogeneous
solution. The interface terms in Green's identity vanish. The distributional regularity and harmonic-lift analyticity proved
and sourced in Section 0.2 make the extension analytic, and it is zero on an open side. Unique continuation therefore
makes the original field zero throughout its connected fluid domain.
Applied to U, this contradicts U=p+O(1/|x|) at infinity. At the outer
wall U is already an analytic fluid field on both sides, so the same
argument applies there. Thus the nonzero sets of q and r are open dense.

At a point r!=0, the equation A h=0 says conjugate(r)v_h is real. The
equation v_h+g r=0 then has exactly the real solution (4). If that
solution extends smoothly, the equality extends by continuity from the
dense nonzero set to every critical zero. Conversely any smooth global
matching pair necessarily gives that extension. This proves all parts
of the criterion, including uniqueness.

The complete first-order far-field interpretation is also exact. Let
v_g^+ be the actual outer-obstacle shape derivative, whose trace is
-g r on Gamma_+. If B(h,g)=0, then v_h and v_g^+ have the same trace
there, are both outgoing and homogeneous in G_+, and are equal by
exterior uniqueness. Their full far fields agree. Conversely equality
of these complete derivative far fields implies equality of the
fields on G_+ by Rellich and continuation, and hence B(h,g)=0 on the
whole outer wall. All paths used to define each separate derivative
are small ambient diffeomorphisms; there is no assertion that their
far fields agree at any nonzero parameter.

The distinction between vanishing and divisibility is not technical
wordplay: for smooth scalar functions of one coordinate, r(t)=t^2 and
v(t)=t satisfy Im(conjugate(r)v)=0 and v=0 wherever r=0, while -v/r=-1/t
does not extend smoothly. This is solely a test of the division
inference, not a proposed Helmholtz trace or physical counterpair.

Continuity of B between the smooth Frechet spaces makes ker B a closed
graph in the product. A projection of a closed graph need not be closed;
we do not infer that it is. The full real domain includes every h,
regardless of the zeros of q, and only the displayed matching criterion
restricts which h admits an outer velocity.

There is a useful precise special case at critical zeros. If r has real
rank two at a zero, (x,y)=(Re r,Im r) are smooth coordinates on the wall.
Write v_h=a+ib. The phase constraint is xb-ya=0. Setting x=0 shows
a(0,y)=0, including at y=0 by continuity. The integral form of the
one-variable Hadamard lemma gives a=x A with real smooth
A(x,y)=integral_0^1 partial_x a(tx,y)dt. The constraint then gives
b=y A first for x!=0 and then everywhere by continuity. Hence
v_h=(x+iy)A=r A, proving smooth real division. If every zero is
transverse these local quotients and the quotient on r!=0 agree on
overlaps and yield the global g=-A. This proves the explicitly
conditional refinement; it does not bypass any degenerate zero.

## 4. Complete-wall Green identities and common translations

Let V equal conjugate(U) on Omega and zero outside closure(D_+), as a
function on G_-. Since U has zero outer trace, this extension is H^1
locally and its only interior source in G_- is

    L V=-conjugate(r) delta_(Gamma_+).

Its complete inner Dirichlet trace is zero, and it is outgoing because
it vanishes near infinity. The Green potential W_1 has exactly the same
source and boundary trace, so uniqueness gives W_1=V. Its inner normal
derivative is conjugate(q). This proves A*1=0, including at all zeros.

Equation (3) with lambda=i r also gives B*(i r)=0. This is a nonzero
annihilator because r cannot vanish identically.

Independently, Green's identity between v_h and conjugate(U) on the
whole shell, with shell normals nu_+ and -nu_-, gives

    0=integral_(Gamma_+) v_h conjugate(r)
                    -integral_(Gamma_-) v_h conjugate(q).

Using the complete inner trace gives (5). Inserting v_h=-g r on the
complete outer wall gives (6). No sign was assigned to h or g and no
resonant eigenfield was projected away.

There is an optical-theorem calibration of this forced mode. Write F
for the common physical far field and F_v for that of any smooth outgoing
v with outer trace f_0. Green's identity on the complete outer exterior,
first with the plane conjugate(p) and then with the incoming field
conjugate(s_+), gives

    integral_(Gamma_+) f_0 conjugate(r)
        =F_v(d)-i k/(8pi^2) integral_(S^2) F_v conjugate(F).  (17)

To check the constant, the outgoing/incoming spherical Wronskian is
-2ik times the product of their leading coefficients, each normalized
by 4pi. The plane term is F_v(d), by the exterior Green representation
v=D f_0-S partial_nu v. For a shape derivative the left side is real,
so (17) is precisely the first variation of
Im F(d)=k||F||^2/(16pi^2). Thus the physical annihilator is an expected
source/flux constraint, not a newly obtained positivity contradiction.

For a common translation by t b, the physical total field is exactly

    U_t(x)=exp(ik t d dot b) U(x-tb).

Its incident part remains p. Differentiation yields
ik(d dot b)U-b dot grad U. Because U vanishes on each complete wall,
its gradient there is the corresponding normal derivative times the
normal. This proves the asserted traces on both walls, including zero
values at critical outer points. Its outgoing far field obtains the
factor exp(ik t(d-theta) dot b), from the radial asymptotic of x-tb.
Equation (7) follows by putting these velocities into (6) for every b.
These exact directions cannot be discarded by a putative injectivity
argument for B. They do not keep the common far field fixed.

For the axial rotations stated in part 3, R_t is orthogonal and fixes d.
The exact total field for the rotated obstacle is U_t(x)=U(R_t^{-1}x):
the Laplacian is rotation invariant, its complete boundary value is zero,
the incident part is exp(ik d dot R_t^{-1}x)=p(x), and its scattered
part is outgoing. Outgoing uniqueness identifies it with the physical
response. Differentiating at zero gives v=-(Kx) dot grad U and boundary
value -((Kx) dot nu_j)partial_nu_j U on each original wall. The two
traces therefore form a pair in ker B, including all critical points.
The large-radius expression has |R_t^{-1}x|=|x|, so its far field is
exactly F(R_t^{-1}theta). A compactly supported ambient extension equal
to Kx near both obstacles has the same normal velocities and derivative.
Rotations about an axis parallel to d through a point a have velocity
K(x-a), the sum of this axial velocity and the already retained constant
translation -Ka. No claim that this group orbit is the entire kernel,
or that its velocities are independent at a symmetric geometry, is made.

## 5. Boundary rank from the actual unit-plane source

First, q cannot have a constant complex phase on any nonempty open
patch where it is nonzero. If exp(-i beta)q is real there, then
Im(exp(-i beta)U) has zero value and zero normal derivative there.
The Cauchy argument in Section 3 makes that real Helmholtz field zero
on G_-. But along x=R d,

    Im(exp(-i beta)U(Rd))=sin(kR-beta)+O(1/R),

which is nonzero along arbitrarily large suitable R. This uses the
coefficient-one plane, not a freely adjustable incident field.

The same Cauchy and far-source argument applies to r on the outer
zero wall: it too has no constant complex phase on any nonempty
open patch where it is nonzero.

It follows that q(y)^2, y in any nonempty open Sigma, spans C over R.
Indeed, if a nonzero c made Im(c q^2)=0 throughout Sigma, choose a
connected smaller patch where q!=0. The phase q/|q| would belong to a
finite set of four values determined by c, and hence be constant on
that patch by continuity. This contradicts the preceding paragraph.
Thus two points have real-linearly-independent q^2 values. Smooth real
nonnegative bump functions of integral one in sufficiently small
neighborhoods of the two points have integrals against q^2 still
real-linearly independent. Fix such h_1,h_2, supported inside Sigma.

Only one Green asymptotic is required. For y in any fixed bounded part
of G_-, including smooth boundary derivatives,

    G(y,-R d)=exp(ikR)/(4pi R) [U(y)+O(1/R)].                 (15)

To derive it, expand the free pole Phi_k(y+Rd): its leading plane is
exp(ik d dot y). Its boundary correction, under the fixed bounded
outgoing inverse, has leading term s_-[p]. The boundary remainder is
O(1/R) in each fixed smooth norm after removal of exp(ikR)/(4pi R).
The inverse and boundary estimates preserve that bound. Green symmetry
then also gives (15) with the distant variable first. Differentiating
at y in Gamma_- supplies q(y) as the leading coefficient of P(-Rd,y).
Substitution into (1) proves (8), with no extra 4pi in FF4.

The two chosen controls have independent far-field coefficients at -d.
Therefore, as R tends to infinity,

    Im(v_(h_1)(-Rd) conjugate(v_(h_2)(-Rd)))
       =Im(F_(v_(h_1))(-d) conjugate(F_(v_(h_2))(-d)))
                                     /(16pi^2 R^2)+O(R^-3).

The leading constant is nonzero. Each v_h is analytic in G_-, and so
J is a nonzero real analytic function there. Its nonzero set is open
and dense, proving the rank-two assertion. This proof propagates in
the target fluid variable after fixing two real controls; it does not
assert rank two on every prescribed surface in that fluid.

There is also no rank-zero target point. Otherwise q(y)P(x,y)=0 for
all y in Sigma by testing against real smooth h. Since q!=0 on a
nonempty smaller patch, both the zero trace of G(x,.) and its normal
derivative vanish there. The Cauchy argument makes G(x,.) zero in
G_- minus {x}. This punctured domain is connected: paths avoiding one
point are obtained by a small-ball detour in three dimensions. Zero
throughout contradicts the nonzero fundamental singularity at x.
This proves rank at least one, even for controls in Sigma.

For the full control space, at a regular outer point translations
supply v_b(x)=-r(x)(b dot nu_+(x)), so its real span includes R r(x).
Consequently rank one there is exactly the phase-locking line stated.
At r=0, rank at least one still provides a control with v_h(x)!=0;
this prevents a matching g at that point, although the scalar A has
no pointwise information there. Neither diagnostic excludes the fixed
pair itself: it concerns a changed obstacle.

## 6. Radiation, unweighted cancellations, and the full shell sector

By Section 0.5, W_f is H^1 on bounded truncations, has one common
H^{1/2} trace across Gamma_+, is zero on Gamma_-, and solves
L W_f=-sigma delta_(Gamma_+) for sigma=f conjugate(r). Its normal
jump, exterior minus shell with nu_+, is -sigma in H^{-1/2}.
Apply the weak energy identity on G_- truncated by S_R, with W_f
as the test function and the surface source retained. The inner
trace is zero, so its imaginary part is

    Im integral_(S_R) conjugate(W_f) partial_R W_f
                    =-Im integral_(Gamma_+) sigma conjugate(w_f)
                    = Im integral_(Gamma_+) f r w_f.

The outgoing expansion makes the limit of the left side
k ||mathcal F_f||^2/(16pi^2). This proves (9). Smooth approximation of
L2 f proves the same formula there: the outgoing variational inverse
gives H^1 convergence on the truncation, the trace bound gives L2
convergence on Gamma_+, and the far-field expansion on a separated
sphere is a bounded map. Products on the right therefore converge.

Applying (15) with source x in Gamma_+ gives

    mathcal F_f(-d)=integral_(Gamma_+) f(x) conjugate(r(x)) U(x) dS_x=0.

This proves (10). It does not give any angular derivatives or other
columns. In particular a smooth angular function with one zero need
not vanish identically.

Within the shell, W_f is homogeneous and has zero inner trace. Green's
identity against U and, separately, conjugate(U), both zero on both
walls, gives

    integral_(Gamma_+) r w_f=0,
    integral_(Gamma_+) conjugate(r) w_f=0.                    (16)

All inner terms are zero because both factors there have zero value.
These are complete-wall identities, not local approximations. They
do not cancel the factor f in (9). Since W_1 is the compact shell
field, its outer trace and far field vanish and A*1=0. Thus replacing
f by f+c, with c real, leaves A*f, w_f and mathcal F_f unchanged;
(16) also verifies directly that the pairing in (9) is unchanged.

Now suppose f is in K_0. Zero far field and outgoing uniqueness give
W_f=0 on the whole connected G_+. Its trace on Gamma_+ is zero, while
its trace on Gamma_- already is zero. Hence e=W_f|Omega belongs to
E_C. Homogeneous smooth-boundary Dirichlet regularity makes e smooth
up to each complete wall, including at a resonant k. The normal jump
with zero exterior field says

    r_e=f conjugate(r).

The inner adjoint equation is Im(q q_e)=0. Thus e lies in E_U.
If e=0 then W_f=0 everywhere, and the jump gives f conjugate(r)=0;
this is exactly Z_r. Conversely every f in Z_r has W_f=0 and is
in K_0.

Conversely let e in E_U with the stated real L2 f. Extend e by zero
from the shell into G_+. It is H^1, has zero inner trace, and has
source -r_e delta_(Gamma_+)=-f conjugate(r) delta_(Gamma_+). The
unique outgoing solution is W_f. It is zero outside D_+, so its
far field is zero; its inner phase condition says A*f=0. This proves
the isomorphism (11), including surjectivity and the exact critical-zero
kernel Z_r. The density f is not divided by r at any zero.

The eigenspace E_R is finite dimensional. If it contained infinitely
many orthonormal L2 eigenfunctions, their H^1 norms would be bounded
because their Dirichlet energies are k^2; compactness H_0^1->L2 on
the bounded smooth shell would contradict orthonormality. Let m be
its dimension. The real subspace E_U of E_C has no nonzero vector
whose multiple by i is also in E_U. Indeed if r_e=f conjugate(r)
and i r_e=g conjugate(r) for real f,g, then r_e=0 on the open dense
set r!=0, hence everywhere by smoothness. The zero extension of e
through the outer wall now has zero Cauchy interface data and is a
homogeneous solution in G_-, zero near infinity, hence zero. Thus
E_U intersect i E_U={0}. It follows that 2 dim_R E_U<=2m, proving
the preliminary dimension bound. A smooth f in Z_r vanishes on the dense set
r!=0 and is therefore zero. For smooth f the remaining divisibility
condition is exactly smooth multiplication, with no replacement by
a measurable or formal quotient.

This classification has not assumed that every annihilator radiates
zero. The unproved implication is precisely that (2) would force the
right side of (9) to vanish. Neither (10) nor (16) supplies it.

The same argument gives an undivided statement for the FULL B* domain.
For arbitrary complex lambda in L2, Z_lambda has density
sigma=conjugate(lambda). The preceding energy calculation gives

    k||mathcal Z_lambda||^2/(16pi^2)=Im integral lambda z_lambda,

and (15) gives mathcal Z_lambda(-d)=0 because U=0 on Gamma_+.
Suppose B*lambda=0 and this radiation norm is zero. Exterior uniqueness
makes Z_lambda zero outside D_+, and e=Z_lambda|Omega lies in E_C.
The jump gives r_e=conjugate(lambda). The two adjoint equations become
Re(q q_e)=0 and Re(r r_e)=0. Conversely an e in E_B with these two
conditions, extended by zero outward, is Z_lambda for
lambda=conjugate(r_e) and belongs to the nonradiating kernel of B*.
The map is injective because a zero e gives zero whole Z_lambda and
then zero source density. It is surjective by this construction.

If both e and i e belong to E_B, the two real outer conditions imply
r r_e=0. Since r!=0 on an open dense set and r_e is smooth, r_e=0
on the entire outer wall. Its zero Cauchy extension again gives e=0.
Thus E_B has zero intersection with i E_B and real dimension at most m.
Every nonradiating L2 multiplier lambda is consequently smooth, being
conjugate(r_e). This conclusion did not divide lambda by r, so it also
keeps multipliers for which the putative f=lambda/(i r) is not L2.
General distributional multipliers in the smooth transpose are not
being assigned an unproved finite-energy interpretation.

The actual unit-plane source makes both dimension bounds strict.
We give the finite-dimensional argument without a multiplicity
restriction. Let V stand for E_U or E_B and suppose dim_R V=m.
Its zero intersection with iV implies that a real basis e_1,...,e_m
of V is a complex basis of the FULL E_C: separating real and imaginary
coefficients in a complex linear relation proves independence. Since
the shell equation and boundary conditions are real, there is a fixed
complex matrix C with

    conjugate(e_j)=sum_l C_(lj) e_l.

On an open patch r!=0, write r_(e_j)=a conjugate(r) f_j, where each
f_j is real smooth. Here a=1 for E_U and a=i for E_B. For E_U the
initial L2 quotient agrees on this patch with the smooth quotient of
the two normal derivatives, so this assertion loses no domain.
Let f be the column vector of the f_j. Taking outer normal derivatives
of the fixed conjugation matrix identity gives

    C^T f=(conjugate(a)/a)(r/conjugate(r)) f.                 (19)

This vector f is nonzero at every point of the patch. In E_U, the
field conjugate(U) belongs to V and has outer derivative conjugate(r),
so its real basis combination has f equal to the constant 1. In E_B,
-i conjugate(U) belongs to V and its coefficient is the constant -1
when a=i. Thus not all f_j can vanish where r!=0.

It follows from (19) that (conjugate(a)/a)(r/conjugate(r)) belongs to
the finite spectrum of the single fixed matrix C^T at every point of
the patch. Continuity makes it constant on any connected smaller
patch. Hence r has constant phase there: after choosing a continuous
local phase, a constant value of exp(2i phase) leaves only a discrete
choice for that phase. This contradicts the actual-plane argument
at the start of Section 5. Therefore dim_R E_U and dim_R E_B are
both at most m-1, as stated. If m=2, their respective nonzero physical
modes fill these spaces, proving the conditional one-dimensional
corollaries. This uses conjugation of the real COMPLETE shell
eigenspace, not any unproved conjugation closure of its incident image.

If one could prove the vanishing of this energy for every full B*
annihilator, the Hilbert range-closure theorem from Section 2 would
give codimension at most m-1 for closure range(B). The scalar A*
question is its restriction lambda=i r f. Neither implication is
proved by the unweighted identities or the single backward zero.

## 7. Collar reconstruction and its complete-wall limit

Let t be the material-normal distance into G_- and write the Laplacian
in Fermi coordinates as partial_t^2+b(y,t)partial_t+Delta_(Gamma_t).
Set b_0=b(y,0), b_1=partial_t b(y,0). For any smooth homogeneous
Dirichlet field Z with normal derivative s, the equation at t=0 and
its first t derivative give

    Z=t s-(b_0/2)t^2 s
       +(t^3/6)[(b_0^2-b_1-k^2)s-Delta_Gamma s]+O(t^4).

The identical formula holds for U with s replaced by q. There is no
term from partial_t Delta_(Gamma_t) applied to the zero trace: all
of its tangential derivatives are zero. Multiplying the two formulas,

    U Z=t^2 q s-b_0 t^3 q s
      +t^4[(7b_0^2/12-b_1/3-k^2/3)q s
                        -(q Delta s+s Delta q)/6]+O(t^5).

If Im(c q s)=0 on the patch, the t^2 and t^3 imaginary coefficients
vanish. Applying Delta_Gamma to that same real identity gives

    Im(c(q Delta s+s Delta q))
                  =-2 Im(c grad q dot grad s),

which proves (12). All expansions are finite Taylor formulas for
actual smooth fields, uniform on compact subpatches. No analytic wall
or convergent infinite jet series is used.

For A*f=0 and q!=0, s=partial_nu W_f satisfies q s real, so
mu=s/conjugate(q) is real smooth there. Then

    Im(grad q dot grad(mu conjugate(q)))
       =Im(conjugate(q) grad q) dot grad mu=j_q dot grad mu,

because mu grad q dot grad conjugate(q) is real. This proves (13).
If this real mu extends smoothly across the complete closed wall,
surface integration by parts proves (14). Multiplication by the
parallel-surface Jacobian does not change this leading imaginary
coefficient, since the lower imaginary coefficients already vanish.

The source does not supply div_Gamma j_q=0. In fact direct use of the
same expansion for U gives the normal phase current

    Im(conjugate(U)partial_t U)
           =-(t^3/3) div_Gamma j_q+O(t^4).

Its divergence cancels the leading tangential phase current
t^2 j_q in the ordinary conservation law div Im(conjugate(U)grad U)=0.
Thus that conservation law retains, rather than deletes, the weighted
divergence in (14). If division by q fails at a critical zero, even
the global rewrite (14) is unavailable; the undivided (12) remains valid.

A minimal exact local test makes the loss in the proposed C054 transfer
explicit. In flat coordinates (y_1,y_2,t), choose a,b>0 with a+b<k and
put kappa_0^2=k^2-a^2, kappa_1^2=k^2-(b-a)^2,
kappa_2^2=k^2-(a+b)^2. The local fields

    U_0=exp(i a y_1) sin(kappa_0 t)/kappa_0,
    Z_0=( exp(i(b-a)y_1) sin(kappa_1 t)/kappa_1
                 +exp(-i(b+a)y_1) sin(kappa_2 t)/kappa_2 )/2

solve Helmholtz and vanish on t=0. Their normal derivatives satisfy
q_0 s_0=cos(b y_1), which is real. Nevertheless

    Im(U_0 Z_0)=-(ab/3)t^4 sin(b y_1)+O(t^6),

which is nonzero on appropriate collar points. This is only a local
logical countertest to boundary-phase-locking implying collar-phase-
locking. These fields are not claimed to be the original outgoing
plane response, a complete closed-wall example, or a physical pair.
No global counterexample-construction direction is opened.

## 8. What transfers and what is still missing

For historical comparison only, the source-control mechanism of C054
concerns the product U(z)G(x,z) with z in an open fluid source set: a real analytic identity there continues to infinity and
the unit-plane outgoing phase contradicts a fixed real line. Boundary
control instead samples q(y)partial_(nu_y)G(x,y) with y constrained to
the wall. Equation (12) shows exactly why the leading normal trace
does not carry that fluid identity. The genuine conclusion proved in
Section 5 uses a different argument: the backwards outgoing expansion
produces q^2, whose phase is controlled by the original incident plane.

The full cross-wall map A imposes yet another question. Its physical
constant annihilator is present even before any rank calculation, and
its full matching domain contains the smooth divisibility and critical
zeros of Section 3. An open dense rank-two subset of the fluid does
not force a specified complete two-dimensional zero wall to meet that
subset; a proper analytic zero set can contain a hypersurface. We have
not proved that the exceptional set does, or does not, contain the
actual Gamma_+ in a hypothetical pair.

For a radiating adjoint candidate, the first unsolved complete physical
pairing is the weighted expression in (9). The available complete-wall
Green identities give (16), with no factor f, and the actual plane
gives the single radiation zero (10). The collar equation gives a
signed transport term, not a nonnegative quantity forcing (9) to zero.
These are precise failed transfers, not a proof that a different
source argument cannot control that pairing.

Even a proof that A has only the expected finite cokernel, or that
real controls break equality at every outer point, would still be
infinitesimal control information. It would not eliminate an isolated
equal-data original pair. No same-data path is supplied by finite
fibers, the shape derivative, or the common translations. General
N, X, CB and SC uniqueness remain open.

## intuition
A single fixed physical incident plane forces a constant adjoint mode and full patch backscatter rank, while the complete real adjoint retains smooth divisibility, all shell resonances, and a still-unresolved weighted radiation pairing. This is an intermediate boundary-control result, not a uniqueness theorem.

exec
/bin/bash -lc 'cat ../fact_graph/facts/a47c11bc04d476f2.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
ch hypothesis is proved for E here, so that lemma
is NOT applied. The positive-part and amplitude classifications are
proved in this manuscript, using the measure representation in 0.2.

The source audit for the inherited abstract angular fact4438 is
stages/20261011T164627Z/delivery/dependencies/inherited_standard_sources/
4438cebb4584682f_EXTERNAL_SOURCE_AUDIT.md, with its index and review.
It is provenance for an already accepted predecessor, not new acceptance,
a fresh reconstruction, or a realization result. This manuscript does
not claim to be free of standard analytic inputs. Elementary
dominated convergence, Fubini, integration by parts, smooth implicit
coordinates and finite smooth boundary charts are used with their
bounds stated at the points of application.

--- BEGIN COMPLETE N23 SOURCE BODY ---


# The whole-shell positive part and its actual-source remainder

Worker max, round23, stage20261011T164627Z. Execution backend: PHAROS.
AUTHOR DERIVATION — UNVERIFIED. No fact_submit is authorized in this round.
This is one integrated proof probe and method audit. It is not a fact and
does not establish N, X, CB or SC uniqueness.

## 1. Original pair, notation, and the precise scope

Fix k>0 and d in S^2 before choosing an original strictly nested CB pair
D_- compactly contained in D_+. Each D is nonempty and bounded, with its
complete smooth embedded one-sided boundary; each material is path
connected, and each complete boundary and own exterior is connected.
The only incident field is p(x)=exp(ik d.x), with coefficient one.
Let U_±=p+s_± be the outgoing sound-soft total fields and suppose their
complete complex FF4 far fields agree:

    s_±(R theta)=exp(ikR) F_far(theta)/(4pi R)+O(R^-2).

Accepted fact ccec61f8b1a236b2 supplies the actual common field U=U_-,
smooth on the closed shell Omega=D_+ minus closure(D_-), with

    (Delta+k^2)U=0,  U=0 on Gamma_- and Gamma_+,
    q=partial_nu- U,  r=partial_nu+ U.

The normals nu_± point out of the respective materials. The shell
outward normal n is -nu_- on Gamma_- and nu_+ on Gamma_+.
All walls, all components and the entire complex field remain.

Put Phi_k(z)=exp(ik|z|)/(4pi|z|) and retain the actual full layers

    L_-(x)=integral_Gamma- Phi_k(x-y) q(y) dS_y,
    L_+(x)=integral_Gamma+ Phi_k(x-y) r(y) dS_y.

Green's identity with (Delta+k^2)Phi_k=-delta gives U=p-L_- in G_-.
The outgoing scattered-field term on a remote sphere cancels its
outgoing kernel counterpart, and the plane term equals p. With the
observation point inside D_+, the same identity for the outer obstacle
has no delta point and gives L_+=p there. Thus U=L_+-L_- on Omega.
These are also the source signs in accepted d3f5f9ce49d040a2; its cap
estimates are not used in this proof.

Define, only from those fixed physical fields,

    Psi=L_-/p=a+i b,  f=a-1=-Re(U/p),  b=-Im(U/p),
    E={x in Omega:f(x)>0},  T=f_+ on Omega,  T=0 off Omega,
    h=1_E partial_d b,  D=partial_d=d.grad.

Here a,b,f are real; f=b=0 on BOTH walls. The full actual field is not
replaced by f. Both f and b are retained throughout. The function T is
a mathematical test and is not a physical scattering field or source.
Direct demodulation gives

    Delta f=2k D b,       Delta b=-2k D f.                 (1.1)

Accepted e1a550f65eb9c368 gives a nonzero phase period on every nonzero
component of U. Multiplication by p^-1 changes the phase one-form by
the exact form -k d.dx. Hence a loop of nonzero U/p has nonzero winding
and must cross the negative real ray. At such a point f>0. Therefore
T is nonzero. This uses the independent component-period clause of
e1a, not any of its additional local divisor assumptions. This old
ray-crossing consumer is not claimed as new.

The principal author conclusions below are the complete positive
measure formula (2.7), the full source and Fourier factorization
(3.1)–(3.5), and the exact original-q remainders and sign audit in
Sections 4–7. They leave an actual physical sign unproved.

## 2. A global positive measure, with every wall and critical stratum

No regular-value, finite-perimeter, analytic-wall, or nodal-stratum
hypothesis is imposed on E. The following proof only uses the actual
smoothness of f up to the two physical walls and its zero traces.

Choose H in C-infinity(R), nondecreasing, H=0 on (-infinity,0], H=1
on [1,infinity), and 0<=H<=1. Let

    beta_epsilon(t)=integral_0^t H(s/epsilon) ds.

This is smooth, convex and identically zero for t<=0. It has
beta_epsilon(0)=beta_epsilon'(0)=0. On the closed shell set
T_epsilon=beta_epsilon(f), and extend it by zero. Its value and first
normal derivative agree with zero across BOTH physical walls.
Consequently, as a distribution on R^3,

    Delta T_epsilon
      =1_Omega H(f/epsilon) Delta f + mu_epsilon,
    dmu_epsilon=1_Omega epsilon^-1 H'(f/epsilon)|grad f|^2 dx.
                                                               (2.1)

There is no boundary term at positive epsilon; the boundary terms
will appear in the limit of the nonnegative volume measure mu_epsilon.
Taking a test equal to one on a fixed neighborhood of closure(Omega)
shows

    0<=mu_epsilon(R^3)
      =-integral_Omega H(f/epsilon)Delta f
      <=integral_Omega |Delta f|.                          (2.2)

The zero extension of f is Lipschitz: in a boundary chart its zero
trace and bounded derivative give a linear bound by wall distance,
and its weak first derivative has no jump. The same is true of T.
Since H(f/epsilon)grad f converges a.e. and boundedly to 1_E grad f,
T_epsilon tends to T in H^1(R^3) and uniformly. Also
H(f/epsilon)Delta f tends in L^1 to 1_E Delta f. Thus (2.1) converges
distributionally to a uniquely determined nonnegative finite measure
mu, along the FULL epsilon limit, and

    Delta T=2k h dx+mu,
    mu(R^3)=-2k integral_E D b.                            (2.3)

All mu_epsilon are supported in the same compact set; (2.2) therefore
also gives weak convergence against continuous functions on that set.
The measure is supported in {f=0} in closure(Omega), including both
walls. At an interior point with f<0 or f>0 the asserted support follows
by using a test in a small neighborhood in (2.1).

Here is a proof that no part of mu is concealed on a critical level
stratum. Smoothly extend f to a neighborhood of the closed shell and
put g=grad f there. Let chi be smooth, 0<=chi<=1, equal to one for
arguments <=1 and zero for arguments >=4, and set

    chi_delta=chi(|g|^2/delta^2).

For a fixed nonnegative smooth compactly supported phi, (2.3) gives

    integral phi chi_delta dmu
     =-integral_E g.grad(phi chi_delta)
      -integral_E phi chi_delta Delta f.                   (2.4)

The term containing grad phi tends to zero because |g|<=2delta
on its support. The term containing grad chi_delta is bounded by

    C_phi integral_{E intersect {delta<=|g|<=2delta}} |D^2 f|,

which tends to zero by bounded convergence: the indicated sets converge
pointwise to the empty set. Finally D^2 f=0 almost everywhere on
{grad f=0}. To see this without a level-set regularity theorem, apply
the following one-dimensional fact to each component of grad f on
coordinate lines, then use Fubini: the derivative of a C^1 function
vanishes at every accumulation point of its zero set; the remaining
isolated zeros form a countable set on each line. Thus every derivative
of every gradient component vanishes almost everywhere on its zero
set. This proves the asserted Hessian statement and makes the last
term in (2.4) tend to zero. Dominated convergence with the finite
measure mu now proves

    mu({x in closure(Omega):f(x)=0, grad f(x)=0})=0.         (2.5)

This proof includes critical points on both physical walls. It does
not require their critical sets to be small in surface measure.

On the interior regular level

    Z_reg={x in Omega:f(x)=0, grad f(x)!=0},

the implicit-function theorem and ordinary integration by parts on
its two local sides give dmu=|grad f|dH^2. On a physical wall f=0
and grad f is normal. If its inward derivative c=-partial_n f is
positive, f>0 immediately inside and the zero extension contributes
c dS; if c<0 it contributes zero. The c=0 part has zero mu mass by
(2.5). Since partial_n f=-Re(partial_n U/p), the inward derivatives
are

    -partial_n f=-Re(q/p) on Gamma_-,
    -partial_n f= Re(r/p) on Gamma_+.                      (2.6)

The full formula is therefore

    dmu=|grad f| dH^2|Z_reg
        +(-Re(q/p))_+ dS|Gamma_-
        +( Re(r/p))_+ dS|Gamma_+.                         (2.7)

The weighted interior surface integral is globally finite by (2.2);
no unweighted perimeter bound was smuggled into its derivation. There
is no extra mass on a critical, multiple, singular, or wall-critical
part of {f=0}. The support of the regular contribution can have critical
points in its closure; that is compatible with its zero mass there.

For completeness even the outer density in (2.7) has the same complete
inner-q representation. Differentiating U=p-L_- at the separated outer
wall gives

    Re(r(x)/p(x))
      =-Re[p(x)^-1 integral_Gamma- q(y)partial_nu+(x)Phi_k(x-y)dS_y].

The demodulated derivative of the incident plane is ik d.nu_+ and has
zero real part; it has not been omitted from the complex r. Similarly
the interior vector grad f is

    Re[p(x)^-1 integral_Gamma- q(y)
                         (grad_x Phi_k(x-y)-ik d Phi_k(x-y))dS_y].

These formulas, together with the full actual condition Re(Psi)=1
on the level and Psi=1 on both walls, specify the entire measure from
the same q. No outer source is varied independently.

No assertion mu(R^3)>0 follows merely from T!=0 in this argument.
In particular one must not turn the zero-mass balance (2.3) into a
contradiction without supplying an additional implication. The strict
old identity is instead

    integral_E T D b=-(1/(2k)) integral |grad T|^2<0,        (2.8)

obtained by testing (1.1) with T. Equation (2.8) is exactly the old N17
identity and is included only to distinguish its T-weighted load from
the unweighted mass load in (2.3).

## 3. The compact Helmholtz source and characteristic factorization

Products of the smooth plane with distributions give

    (Delta+k^2)(pT)=p[mu+2k h dx+2ik D T dx].               (3.1)

The derivative DT is the ordinary bounded weak derivative
1_E Df. It has no physical-wall delta because T has zero trace.
This formula retains the full positive measure, the real volume load,
and the imaginary current. Equivalently, its complex volume part is

    2k 1_E(Db+iDf)=2ik 1_E D conjugate(Psi).               (3.2)

The test field pT is compact and has zero far field. In fact, more
than a sphere identity is available. With Fourier convention
hat v(xi)=integral exp(-i xi.x)v(x)dx, extended to measures and
compact distributions, let eta=xi-kd. Taking the Fourier transform
in (2.3) and (3.1) gives, for every real xi,

    hat mu(eta)+2k hat h(eta)=-|eta|^2 hat T(eta),
    hat mu(eta)+2k hat h(eta)-2k(d.eta)hat T(eta)
       =(k^2-|xi|^2)hat T(eta).                           (3.3)

Thus for every theta in S^2, eta=k(theta-d),

    hat mu(eta)+2k hat h(eta)+|eta|^2 hat T(eta)=0.          (3.4)

The characteristic vanishing is an EXACT FACTORIZATION of the same
positive-part distribution; it is not a second independent equation
that cancels the actual drift. The same computation holds for complex
frequencies, replacing squares by the bilinear sum of squares, because
all sources are compact. All angular derivatives of (3.4) differentiate
the existing identity (3.3).

At theta=d it reduces to (2.3). The first unweighted moments and the
second moments of the scalar identity are, with i,j in {1,2,3},

    integral x_i dmu+2k integral_E x_i D b=0,
    integral x_i x_j dmu+2k integral_E x_i x_j D b
          =2 delta_ij integral T.                        (3.5)

They contain explicit actual-source moments, not just moments of a
positive measure. Higher tests retain the same load. A nonconstant
positive real exponential cannot remove this issue on the shifted
characteristic variety: eta=i v, v real, would require
-|v|^2+2ik d.v=0, which forces v=0. This observation does not exclude
other complex-frequency methods; it identifies the sole unsigned
exponential test here.

There is also an exact compact current retaining the signed level
term if one wants to rewrite the drift as a divergence. Extend b
smoothly near the closed shell and define

    J_E=1_E(grad f-2k b d),
    div J_E=mu-2k b D1_E.                                (3.6)

The product b D1_E in (3.6) is a DISTRIBUTION, defined for every smooth
test phi by

    <b D1_E,phi>=-integral_E [phi Db+b Dphi].               (3.7)

Its full original-source kernel is therefore

    <b D1_E,phi>
      =-Im integral_Gamma- q(y) integral_E p(x)^-1
           [phi(x)(D_x Phi_k-ik Phi_k)+(Dphi)(x)Phi_k]dx dS_y

for REAL phi. The singularities again are integrable. This avoids
assuming finite perimeter or replacing the current by regular level
pieces. On an interior regular level its density, when localized to
that patch, is b Df/|grad f|. At degenerate levels no such quotient
is used. The positive measure mu charges no critical point by (2.5),
but that fact alone does NOT discard a contribution of b D1_E there.

To verify (3.6) with all physical extensions, replace 1_E by
1_Omega H(f/epsilon). Its boundary value is zero, so the extended
current has no boundary jump at positive epsilon. Its divergence is

    dmu_epsilon/dx-2k b epsilon^-1 H'(f/epsilon) Df.

The currents converge in L^1 to J_E, and their second term converges
distributionally to 2k b D1_E, by differentiating the convergent
bounded functions 1_Omega H(f/epsilon). The full limiting wall
measure in (2.7) is retained in mu. Thus (3.6) is a complete current
identity, not a regular-level flux formula with degenerate pieces
discarded. No assertion that b D1_E is a finite measure is needed.

## 4. Complete original-q kernels and a positive Green test

For x strictly in Omega put

    Z_q(x)=p(x)^-1 integral_Gamma- q(y)
                     [D_x Phi_k(x-y)-ik Phi_k(x-y)] dS_y.

This is exactly D Psi(x), so Db=Im Z_q and Df=Re Z_q.
For any smooth REAL weight w on closure(Omega) define

    K_{E,w}(y)=integral_E w(x)p(x)^-1
                     [D_x Phi_k(x-y)-ik Phi_k(x-y)] dx.

Then the full actual-source identity is

    integral w dmu
       =integral T Delta w
        -2k Im integral_Gamma- q(y)K_{E,w}(y)dS_y.          (4.1)

All boundary source points are retained and E itself depends on the
same actual q. In particular this is a nonlinear restriction on the
physical source, not a positive quadratic form on freely chosen q.

The needed Fubini statement holds even when E approaches Gamma_-.
Writing rho=|x-y|, the differentiated kernel obeys

    |D_x Phi_k-ik Phi_k|<= (2k/rho+1/rho^2)/(4pi).          (4.2)

Both singularities are locally integrable in THREE volume dimensions.
Let ell_0=max{|x-y|:x in closure(Omega),y in Gamma_-},
and Q1=integral_Gamma- |q|. Integration of (4.2) in a ball centered
at each y gives the explicit physical bound

    integral_Omega |Z_q(x)|dx <= Q1(k ell_0^2+ell_0),
    mu(R^3)<=2k Q1(k ell_0^2+ell_0),
    |integral_E w Db|<=||w||_infinity Q1(k ell_0^2+ell_0).  (4.3)

These are absolute upper bounds. They furnish no opposite sign.
No uniform separated-kernel bound at the actual inner wall is used.

For a real Fourier frequency eta define the complex kernel

    K_eta(y)=integral_E exp(-i eta.x)p(x)^-1
                     [D_x Phi_k(x-y)-ik Phi_k(x-y)]dx,
    Z_eta=integral_Gamma- q(y)K_eta(y)dS_y.

Taking an imaginary part AFTER a complex Fourier weight would be
incorrect. The correct two-source formulas are

    hat h(eta)=[Z_eta-conjugate(Z_{-eta})]/(2i),
    i(d.eta)hat T(eta)=[Z_eta+conjugate(Z_{-eta})]/2.        (4.4)

Consequently the complete original-source sphere equation is

    hat mu(k(theta-d))
       +2ik conjugate(Z_{-k(theta-d)})=0.                 (4.5)

It contains both q and its conjugate through (4.4), exactly as dictated
by the real positive part. At eta=0, Re Z_0=integral DT=0 and
mu(R^3)=-2k Im Z_0. Nothing has proved Im Z_0 nonnegative.

A stronger weighted test uses the positive Newtonian kernel
Gamma_0(z)=1/(4pi|z|). From (2.3), on the WHOLE space,

    T(x)=-integral Gamma_0(x-z)dmu(z)
         -2k integral_E Gamma_0(x-z) Db(z)dz.              (4.6)

Here is a pointwise justification, including x on the measure support.
For a cutoff of a ball of radius r, the distributional formula bounds
mu(B_r) by C Lip(T) r^2+C||h||_infinity r^3. Dyadic shells then show
that the Newtonian potential of mu is finite and continuous, with its
contribution from a radius-r ball bounded by C r. The volume potential
has the same property. The right side of (4.6) and T have the same
Laplacian and decay at infinity; their difference is an entire harmonic
function tending to zero, hence is zero by its mean-value identity.

Thus the ACTUAL q-dependent Newtonian-weighted load satisfies

    integral_E Gamma_0(x-z)Db(z)dz
      =-[T(x)+integral Gamma_0(x-z)dmu(z)]/(2k).            (4.7)

It is strictly negative wherever T(x)>0. For x outside the shell it
still balances the complete positive measure potential. Its original
source kernel is (4.1) with w(z)=Gamma_0(x-z), interpreted by the
integrable kernel integral. If x is strictly in the fluid, its distance
from Gamma_- separates the two possible singular centers, so absolute
Fubini follows from (4.2). For other x the identity (4.6) itself is
valid; no extra singular-source Fubini statement is needed.

This serious positive-Green test produces an exact negative source
load, not a contradiction. To consume it one would need an independent
physical lower bound on the SAME q-dependent integral in (4.7).

## 5. Direct estimate through the positive Dirichlet Laplace inverse

This attempt uses both equations (1.1), rather than only repeating
the T-weighted identity (2.8). Let A=-Delta with Dirichlet boundary
conditions on the FULL Omega. Its inverse G_D:H^-1(Omega)->H_0^1(Omega)
is defined by

    integral grad(G_D ell).grad v=<ell,v>  (v in H_0^1).

The gradient norm is a Hilbert norm on H_0^1 of the bounded shell;
the Riesz representation theorem gives the inverse and uniqueness.
This is an inverse at zero of the Laplacian, not an inverse of
Delta+k^2. In particular no Helmholtz resonance is removed.

For real v in L^2(Omega), Dv denotes the functional
<Dv,phi>=-integral v Dphi. Set

    Bv=-D G_D Dv.

The variational definition gives, for real v,w in L^2,

    <Bv,w>_L2=integral grad(G_D Dv).grad(G_D Dw),
    0<=<Bv,v><=||v||_L2^2,   B1=0.                       (5.1)

Indeed testing the equation for G_D Dv with itself bounds its gradient
norm by ||v||_L2. Polarization proves self-adjointness and the positive
contraction bound. D1 is zero as a functional on H_0^1, giving B1=0.

The ACTUAL b and f satisfy exactly

    b=2k G_D Df,      Af=4k^2 Bf,
    h=-2k 1_E Bf.                                        (5.2)

Consequently the two different quantities in (2.3) and (2.8) are

    mu(R^3)=4k^2 <Bf,1_E>,
    ||grad T||_L2^2=4k^2 <Bf,T>.                          (5.3)

If S=(-f)_+, then f=T-S and the second pairing in (5.3) is

    <BT,T>-<BS,T>.                                       (5.4)

Positivity in (5.1) controls the first term but not the second. The
mass pairing in (5.3) is another mixed pairing; it is not <Bf,f>.
For any real constant c, the direct quantitative estimates are

    0<=mu(R^3)<=4k^2 |E|^(1/2)||f-c||_L2,
    ||grad T||_L2^2<=4k^2||f-c||_L2 ||T||_L2,
    ||grad f||_L2^2=4k^2<Bf,f><=4k^2||f||_L2^2.           (5.5)

The lower bound on the mass comes from (2.7), not from a sign theorem
for arbitrary mixed B pairings. Poincare's inequality applied to the
last line can only force f=0 under lambda_1(-Delta_Omega)>4k^2.
The existing nonzero U already has Rayleigh quotient k^2 and implies
lambda_1<=k^2. Thus this small-size coercivity condition cannot hold
for a hypothetical pair and adds no general exclusion.

The full spectral and original-source representations make the
remaining mixed term explicit. Let e_j be a complete real L^2
orthonormal Dirichlet Laplace eigenbasis on Omega, with eigenvalues
lambda_j>0, all multiplicities retained. Then

    <Bf,1_E>=sum_j lambda_j^-1
                 (integral_Omega f D e_j)(integral_E D e_j).       (5.6)

The series converges by Cauchy--Schwarz in the variational energy.
Each first factor is the exact physical moment

    integral f D e_j
      =Re integral_Gamma- q(y)
            [integral_Omega p(x)^-1 Phi_k(x-y)D e_j(x)dx]dS_y.     (5.7)

The constant -1 in f disappears because e_j has zero trace and
integral_Omega D e_j=0. All eigenfunctions, including any lambda_j=k^2,
remain in (5.6). No coefficient is prescribed independently of q.
Equivalently,

    mu(R^3)=4k^2 Re integral_Gamma- q(y)J_E(y)dS_y,
    J_E(y)=integral_Omega (B1_E)(x)p(x)^-1 Phi_k(x-y)dx.    (5.8)

For fixed y on Gamma_-, Phi_k(.-y) belongs to L^2(Omega), uniformly
in y, by its 1/|x-y| singularity in three dimensions. B is bounded on
L^2, so the source interchanges in (5.7)–(5.8) follow by the L^2
bound and q in L^1 of its smooth compact wall. This representation
retains the full original source and the full shell inverse.

There is a precise operator-level obstruction to a missing sign
inference. A positive self-adjoint B is not a positivity-preserving
operator. In this case it cannot be: if 0<=v<=C then positivity
preservation and B1=0 would imply 0<=Bv<=C B1=0. Truncation and the
L^2 bound would force B=0, whereas (5.1) is strictly positive for a
smooth compactly supported mathematical test v with Dv not identically
zero. Such tests are not physical densities or scattering fields.

Even a Markov-type disjoint-support sign is unavailable. In a fixed
interior ball of the ORIGINAL shell the Dirichlet Green kernel has
the local form G_D(x,y)=Gamma_0(x-y)-H(x,y), with H smooth on a
smaller ball times itself. Here H is the harmonic correction to the
Newtonian singularity, with smooth boundary data because this ball
is separated from the original walls. Away from x=y, B has kernel

    D_x D_y G_D(x,y)
      = [|x-y|^2-3(d.(x-y))^2]/[4pi|x-y|^5]
        -D_x D_y H(x,y).                                 (5.9)

The first term is positive for small transverse separation and
negative for small axial separation; the smooth correction is bounded.
Choose two nonnegative smooth test bumps in sufficiently small disjoint
balls centered at such separated points inside the same fixed interior
ball. Their cross pairing has the corresponding strict sign. The
positive transverse case violates the disjoint-support nonpositivity
that would be needed for a Dirichlet-form positive-part argument.

This is a minimal check of a proposed OPERATOR inference on the existing
shell. It neither varies an obstacle nor replaces f,q by those tests.
It therefore refutes only automatic sign transfer from (5.1), not any
additional statement restricted to the actual physical q. Equations
(5.3), (5.6) and (5.8) locate exactly that surviving restriction.

## 6. Full outgoing kernel decomposition and its cross-radiation term

The original outgoing condition can be inserted without discarding
either physical wall. Define the complete physical far-source column

    Q(theta)=integral_Gamma- exp(-ik theta.y)q(y)dS_y
            =-F_far(theta).

Let K_E=K_{E,1}. Viewed as a function of its observation variable y
outside the bounded set closure(E), it is an outgoing mathematical
probe with FF4 far field

    A_E(theta)=-ik(1+d.theta)
                  integral_E exp(-ik(theta+d).x)dx.        (6.1)

This follows by differentiating the outgoing kernel expansion in
(4.2)'s source variable. The coefficient p^-1 and its -ik derivative
both remain. In distribution notation, its source is

    rho_E=-p^-1 D1_E,
    K_E(y)=<rho_E(x),Phi_k(y-x)>.                         (6.2)

The derivative D1_E is interpreted as a compact distribution; no
finite-perimeter assumption is inserted into (6.2). To verify the
formula, differentiate the product p^-1 times the test kernel:
-<D1_E,p^-1 Phi>=integral_E D(p^-1 Phi). This is just the definition
of K_E. This probe is NOT the original physical source q and is NOT
another observed incident wave.

Its radiation does not vanish merely because A_E(-d)=0. Indeed E has
positive volume since T!=0. For theta close to -d, the integral in
(6.1) tends to |E|>0; the prefactor is nonzero for theta!=-d.
Thus A_E is not identically zero, and

    ||A_E||_L2(S^2)<=4k sqrt(pi/3)|E|.                    (6.3)

The exact decomposition of the mass load distinguishes radiation
positivity from a mixed term. Write

    C_k(z)=cos(k|z|)/(4pi|z|),
    H_k(z)=sin(k|z|)/(4pi|z|)
          =k/(16pi^2) integral_S2 exp(ik theta.z)dS_theta,
    K_E^C(y)=integral_E p(x)^-1[D_x C_k(x-y)-ik C_k(x-y)]dx,
    K_E^H(y)=integral_E p(x)^-1[D_x H_k(x-y)-ik H_k(x-y)]dx.

Then K_E=K_E^C+i K_E^H, and both K_E^C and K_E^H are generally
complex because p^-1 and -ik are retained. Absolute Fubini in the
smooth H_k kernel gives

    integral_Gamma- q K_E^H
       =k/(16pi^2) integral_S2 Q(theta)A_E(-theta)dS_theta.

Hence the full q-dependent residual is exactly

    I_E:=integral_E Db
       =Im integral_Gamma- q K_E^C
        +k/(16pi^2) Re integral_S2 Q(theta)A_E(-theta)dS_theta,
    mu(R^3)=-2k I_E.                                    (6.4)

There is no square on the right side of (6.4). The first term is the
complete cosine-kernel source term; its imaginary part cannot be
discarded because q and the demodulation are complex. The second is
a mixed radiation pairing. Its legitimate estimate is only

    |radiation term|<=k/(16pi^2)||Q||_L2 ||A_E||_L2,        (6.5)

with (6.3) available. The cosine term has the absolute upper bound
of (4.3). These estimates retain all phases and do not supply a sign.

For comparison, the genuine nonnegative outgoing flux is

    M=k/(16pi^2) integral_S2 |Q(theta)|^2 dS_theta.

For the actual scattered field s=-p Psi its conserved current is
J_s=k d|Psi|^2+Im(conjugate(Psi)grad Psi). On either complete wall,
Psi=1, so J_s.nu_±=k d.nu_±+partial_nu± b. The integral of d.nu_±
on each closed wall is zero. Applying the outgoing flux identity
separately in the two actual exteriors gives

    integral_Gamma- partial_nu- b=M,
    integral_Gamma+ partial_nu+ b=M.                       (6.6)

In the shell their signs subtract, since its inner normal is -nu_-.
Also b=0 on both walls gives

    integral_Omega Db=0.                                 (6.7)

Thus the unrestricted source kernel has zero actual moment, whereas
the E-restricted kernel in (6.4) retains its full volume and phase
dependence. Neither (6.6) nor (6.7) is a sign for that kernel. The
fixed unit plane and original outgoing condition have been used in
Q, in both layers, in the kernel p^-1, and in (6.6); they have not
been replaced by an arbitrary source or an added incident column.

## 7. Why spatial positivity does not yet give angular conditional positivity

Accepted fact 4438cebb4584682f concerns a complex-linear Hermitian
functional on the sphere-polynomial algebra, with L(1)=0 and
L(conjugate(R)R)>=0 whenever R(d)=0. Its representation follows
from THOSE hypotheses. It does not construct such a functional from
an arbitrary positive measure in physical space.

The positivity actually proved here is

    integral |v(x)|^2 dmu(x)>=0.

For finite collections of real frequencies eta_j it also implies
positive definiteness of the matrix hat mu(eta_i-eta_j), because
its quadratic form is an integral of a squared exponential sum.
The single shifted-sphere values in (3.4) instead involve
eta=k(theta-d). Pairwise differences k(theta_i-theta_j) do not in
general lie on that shifted sphere. The automatic Fourier identity
conjugate(hat mu(eta))=hat mu(-eta) does not close on this shifted
sphere: theta would have to be replaced by 2d-theta, which belongs
to S^2 only when theta=d. Thus it does not provide the Hermitian
sphere-functional hypothesis. The forward value is mu(R^3), not zero.

There is an exact way to test the strongest plausible positivity
transfer. Let v(x) be any finite superposition of mathematical plane
tests exp(ik theta.x), with arbitrary complex coefficients. It solves
(Delta+k^2)v=0 but is not an additional measured incident. In (4.1)
take the REAL nonnegative weight w=|v|^2. Then

    integral |v|^2 dmu
      =2 integral T(|grad v|^2-k^2|v|^2)
       -2k Im integral_Gamma- q K_{E,|v|^2}.               (7.1)

The first term is not pointwise nonnegative, and the second is the
actual q-dependent weighted load, with E still fixed by q. Imposing
a coefficient cancellation on v at one angular point does not delete
this latter term. Equation (7.1), rather than positivity of mu alone,
is what any proposed shell-realization or conditional-positive
transfer must control.

This is also why accepted 2abf707933a28273 cannot pay the missing
estimate by projection. Under original column matching its actual
nonzero source q_d survives in the kernel of the relative form.
Its strict coercive finite-codimension projection removes the
prescribed plane; its nonnegative angular projection retains that
zero mode. This accepted limitation is not overridden by introducing
the distinct positive test measure (2.7).

No use of 4438 or 2ab as a source-realization theorem is made here.
The complete identities (4.1), (4.5) and (7.1) explicitly retain
the missing source contribution instead.

Even if an angular realization were supplied by additional work,
conditional positivity would not itself force a measure to vanish.
Fact 4438cebb4584682f explicitly allows the bounded functional
L(P)=integral[P(theta)-P(d)]dnu(theta) for any finite positive angular
measure nu. Its signed representative has the negative forward atom
-nu(S^2)delta_d. Creating a zero-constant normalization by subtracting
forward mass is therefore not a contradiction or a missing source
cancellation. The physical realization and its remaining q term would
still have to be proved.

There is a further concrete failure of the direct shell-realization
substitution: pT is not a nonzero shell Helmholtz eigenfield. If
(Delta+k^2)(pT)=0 in Omega, division by p would give
Delta T+2ik DT=0 there. T is real, so Delta T=0 and DT=0 separately.
Testing the first equation with T in H_0^1(Omega) gives T=0, contrary
to the original-pair period. Hence the positive-part construction
necessarily has an interior load; its compact nonradiation cannot
be identified with membership in the homogeneous shell eigenspace.
This does not rule out a different realization argument, but it
specifies what the most direct one would have to repair.

## 8. Scope, direct-attempt outcome, and the first unpaid condition

The full-shell positive-part distribution proposed in TASK is correct
as an author derivation, with the wall signs and critical-level
classification in (2.7). The compact source has the exact factorization
(3.3), and its characteristic identity retains the actual q term in
(4.5). No regular level or subset of either physical wall has been
substituted for the full shell. The regular nodal set R of fact
184062570f94c998
may be empty; it is not used anywhere here.

Two substantial direct sign attempts were carried through. The
positive Green test gives the strictly negative actual-source load
(4.7) wherever T>0. Elimination through the positive Dirichlet inverse
gives the full mixed B pairings (5.3), their explicit q kernels,
and bounds (5.5); its kernel has both disjoint-support signs. The
complete outgoing insertion gives (6.4), retaining an unsignable
cosine term and a cross-radiation term rather than a radiation norm.

The first remaining actual-source scalar in the measure-mass test is

    Im integral_Gamma- q K_E
      =integral_E Db=-mu(R^3)/(2k).                       (8.1)

For a directly consumable T-sensitive version, the first remaining
quantity is the Newtonian-weighted original-source integral in (4.7).
An independent nonnegative lower bound for that SAME integral at a
point with T>0 would contradict (4.7). No such bound is proved.
Alternatively, an actual-source sign making h>=0 a.e. on E would,
together with (2.3), make compact T subharmonic and hence zero. No
such sign is proved either. Merely finding mu(R^3)=0 would require
an additional argument: it does not by itself erase the signed
volume load in (2.3).

No sign-improving whole-component reformulation was obtained. The
operator test takes place in a fixed interior ball; selecting a
component does not itself supply an additional physical sign. A
favorable component estimate remains unproved. No formulas above
are asserted for a rough component, and no clipped cap is substitut
 succeeded in 0ms:
# CURRENT independent ten-hour activation20261014T075449Z

Explicit human authorization supersedes only old timing/activation. Unique T0=2026-10-14T07:54:49.309805UTC, ALLSTOP17:54:49.309805UTC; same main/currentGoal, no reset. Old20261013T170103Z sealed. LIVE_STAGE and stages/20261014T075449Z/control/MAIN_INSTRUCTIONS.md plus complete fixed TASK/MATH_TARGETS govern.37 accepted unchanged. Current complete route/coverage record is this new stage delivery; three new authors stage11r2a/b/n only. Six actual actors INCLUDINGrootops, checker OR verifier sixth, one submit. GeneralN/X/CB/SCOPEN. No paid fallback, model/account switch, outer automation or nextstage. New stage conservative5% quota reserve applies. N seat first6h;30min controls and2h comparisons adjust methods, not early-stop gates.

---
Older dated entries below are historical.

# CURRENT Stage11 sole twelve-hour authorization —2026-10-13

LIVE_STAGE.json and stages/20261013T170103Z/control/STAGE11_MAIN_INSTRUCTIONS.md plus sole TASK/MATH_TARGETS commitbbbeeaa447a7e291404a203bec96ceb1c7b72dd1 govern. T0=2026-10-13T17:01:03.796838Z; ALLSTOP=2026-10-14T05:01:03.796838Z, all preparation/review counts. Same real current Goal/thread/counters; do not create/reset/complete/block it. Six actual actors INCLUDINGreservedrootops1; main+three native authors normally5, sixthcheckerORverifier, one submission. No built-in helpers, account/model/API/credits/reset changes, old queue or outer automation.

Continuously pursue GENERALCB via A full surviving-origin coupling, B actual uncovered X geometry, N original whole two-wall source. N keeps a seat first6h. Local theorem/no bridge/natural author finish is not whole-stage stop. Thirty-minute controls and two-hour formula comparisons adjust methods; they are not early-freeze gates. Native accepted facts retain exact scopes, C044 is historical until properly gated if used, and main personally derives. Ops owns publication/watchdog. Full current route decisions and source limits: stages/20261013T170103Z/delivery/ROUTES.md. All older CURRENT/deadline/quota-only/stop labels below are historical only.

---
Preserved dated expert guidance follows.

# CURRENT Stage08 override and control — 2026-10-13 05:09UTC

The human canceled the30-minute cutoff: “取消30分钟截止，持续到当前订阅额度耗尽”. Same Stage08T0; NO wallclock/replacement deadline. Stop at current desktop subscription exhaustion/nativehardlimit/userstop only; no paidcredit/API/reset/accountswitch/automatic nextstage. Target16 useful Pharos actors independent of transientops, up to24 INCLUDING verifier/waitingauthors, one fact_submit. Current native helpers ONLY pharos sub, main owns meaningful refill after real terminal/math checks at most5min apart. Outer automation PAUSED; ops owns publication and nonmodel quota watch. Old clocks/caps/early-freeze rules below are historical.

30 actual accepted facts; latest2c98210dc59fde04 fully main-bound. Max2/35 terminal released, max37 andmax2/36 whole distinct preparation ZERO calls. N/X/CB/SC OPEN. Current native Goal UUID differs due documented ops incident; same objective/thread/T0, but counters reset, never counted as whole-stage usage. Current full checkpoint2610130507 and ROUTES govern mathematical position. No new project/main/Goal.

---
Dated guidance history follows.

# CURRENT Stage08 direct human quota continuation

# HUMAN OVERRIDE: original30minute deadline CANCELLED
At2026-10-13T03:24 UTC human explicitly answered: 取消30分钟截止，持续到当前订阅额度耗尽.
This applies to the SAME Stage08 activation20261013T030350Z. OriginalT0 unchanged; NO newstage/main/Goal. The former03:33:50 hardstop,03:33:10reserve and27min no-newlong rule ARE CANCELLED. Continue substantive research untilcurrentaccountsubscriptionexhausted ornativehardlimit/userstop. No inventedreplacementdeadline. Preserve24actorcap inclrootops/allbackground and1fact_submitslot.
No15percentreservation. No credits/API paidfallback orusage-resetconsumption. User will manuallyswitchaccountlater; currentstage stopatcurrentaccountquotaexhaustion, captureactualstate. Keep checkpoints and incrementalGitHub. Original12/22minute coordination remainsuseful, but not stopgates. No maturetheoremnotstopcriterion. Main continues original generalN/X/fullsource attack and coordinates existingroles; no duplicateassignments.
Quota monitor remainsnonmodel and willnativepauseGoal/stopownedmodelsuponexhaustion. Everyrunningrole should readthisoverride and updateitsown STATUS then continue its concreteproof. OldTASKtimingis superseded ONLY by this direct latesthuman instruction; allmath/physical/protection/roles/acceptance rules unchanged.


---
Historical guidance below; old deadlines are not live.

Current Stage07 19:17: edce6d1507222d53 independently bound by main; B29 natural190900 releases sole review. A30 unchanged; existing max B30 now tests the complete noncommuting angular/source relation, zero calls/helpers. CONTENT_DECISION_80 saved with full formulas and continuation. No A1/A2 or uniqueness claim. Original deadlines unchanged.

# Stage07 19:08 method adjustment

CONTENT_DECISION_80.md records the complete source identity, absence of an independent full-L lower bound, actual attempted methods and continued A30/B29. 80 minutes is not an early-stop gate. Existing A30 and sole B29 review only; no duplicate assignment/helper. Hard stop21:48:25.925401UTC unchanged. See stages/20261012T174825Z/control/CONTENT_DECISION_80.md.

Current Stage07 18:45UTC: A is existing max2 controlled29 (same-task recovery after A28 transport failure); B28 naturally returned183431, existing max controlled29 now owns ONE whole source-rigidity/mismatch review. sub18 naturally completed and actual process absence confirmed; no helper may overlap verifier. Full current decision in stage control/MAX_B29_WHOLE_SOURCE_REVIEW.md.

Stage07 ops18:27 clarification: sub18 presently occupies the fourth slot; no verifier overlap. B6–7 may receive ONE whole precise-scope review only after actual slot/queue and natural-report checks. A/B hard-source work continues; no stop/reset. See stage control/ACK_OPS_HEARTBEAT_1827.md.

# CURRENT STAGE07 — explicit hard-task authorization

Sole formal TASK207a346027c9b679d3743cd91b9750dba25597e8, full localstage20261012T174825Z task packet and USER_START_INSTRUCTION read. Same original main/thread/Goal. T0 already2026-10-12T17:48:25.925401UTC, ALLmodelstop21:48:25.925401UTC.80min19:08:25 adjusts METHOD and DOES NOT authorize freezing merely for no mature input/unproved difficulty. Continue hardproof/change concrete implementation until legitimate stop. Mature20:48:25, no newlong21:33:25,reserve21:45:25. No nextstage. Oldstage06stop rules below are historical only.

A primary=max2_28 full finiteL source incompatibility via joint complete boundary elimination; B=max_28 complete remaining-wall torque and ACTUAL outgoing derivative-source pairing. Both started18:00:54 after actual naturalreports/queue read, roundcap28, ZEROsubmissions, nohelpers. Main personally derives geometric/compactrelative/source comparisons.4actors includingwaitingauthors/verifier;1inflight. Existing accepted24 factbytes unchanged;8648 fresh nativeS/P/predmatch. No newfact or hypothesis from taskA1/A2. Full source/hiddenfluid/resonances and exactlocalcosine hypotheses stay.

A0 C+L=-Fwd, extensioninvariance andL1=L2 are baseline interfaces, not opposite sign estimates. A must derive independentA1/A2oractualweakercontradiction; changingcutoff/pickingj gives nooptimization. B must retainKp onfullwalls andscatteredangularmomentum evenaxially, thenfeedactualderivedrelationtoAifneeded. Do not merely renameR orinventoryuncontrolledterms; do not confuse unproved withrefuted. No repeatacceptedresult,N25,oldshortarc,physicalcounterpair/root/donor/radiussearch. Same models/currentdesktopaccount,protectedpathsuntouched. Ops ownsGitHub incremental exactsource/readback and independentwatchdog.

---
## Historical guidance preserved below

# Current explicitly authorized STAGE06 — 20261012T143736Z

Human activation 2026-10-12T14:37:36.342476+00:00, same original Goal/main/project. Sole formal task a185812acbea1b6b78afeeb3f51c8155bf0c1eb6 and saved USER_START_INSTRUCTION govern; old conflicting tasks/steering are history. T_stop 2026-10-12T18:37:36.342476+00:00 immutable, all prep/reading counted. X actual two ORIGINAL walls=>usable physical constraint=>full prescribed-source contradiction primary; N bounded main check unless newinput.4actorsincludingverifier,1inflight, no slotfilling/default submissions.80min formula decision15:57:36; matureby17:37:36; no newlong18:22:36; reserve18:34:36; ALLstop18:37:36UTC.23 baseline facts, preciseX25 quantities preserved. No new Goal/main/project/models/account or nextstage. Read stages/20261012T143736Z/control/MAIN_START_ACK.md.

Current15:19UTC: heartbeat1514 fully read/ACKed; same X26 continues, no new allocation. At natural return assess whole local cap-to-wall candidate and finite deformation/full-wall source defect. No new fact or source-transfer claim.

Current15:34UTC: X26 naturally completed152934; main fully read/bound whole bodies and actual queue. Existing max2_27 now has ONE whole local cap/pressure/rotation review, no helper or other call. General source transfer/uniqueness remain unpaid. Precise frozen review and actual receipt are required; no new accepted fact yet.


Current80min decision15:57:51UTC: fact8648267cb5989c98 accepted and independently whole-byte bound. C>=P+E/2 and |T_K|<=MsP are new scoped local restrictions; complete W_K,rest/source and finite-deformation load remain unpaid. No unused executable input identified after the whole author/consumer probe. Finish existing max2_27 natural accounting and early CHECKPOINT/native pause/scoped shutdown; no new call/actor or old S expansion. N/X/CB/SC OPEN,24facts total,23 baseline bytes unchanged. Original18:37:36.342476UTC ceiling and no nextstage preserved.

---
Historical guidance below; stage05 and earlier stop/timing instructions apply only to their closed stages.

# Current explicitly authorized STAGE05 — 20261012T061036Z

LIVE_STAGE.json and stages/20261012T061036Z/control/STAGE05_MAIN_INSTRUCTIONS.md are authoritative for this newly authorized stage. Original0f63 NEXT_TASK plus PRIORITY066d5e ADDENDUM, both preserved. Same project/main/Goal/models/desktop account. Exactly one T0/absolute max4h cutoff. Exact actual-kernel relationship+physical consumer primary; Q/D optional;80min content decision,180min mature freeze,240min ALLMODELSTOP. Old S is not an automatic fallback; early freeze allowed without new executable input.22 accepted unchanged; N25/postreview load unverified; no count/quota goal. Role-based carrying-source reads and hash identity for unchanged prior same-session reads. No new stage after cutoff. Preserve all physical/protection constraints.

## Stage05 initial actual control06:45UTC
Main completed full binding/new-review/fixed-wrapper reads; independent native22 S/P/pred/live graph identity PASS. max26 andmax2_24 started06:31:52 with ZERO submission authority. X actual-kernel entrance/coupling is primary; N bounded phase-to-exterior transfer probe retains q/r and all critical sets. MAIN01 actual PDE spectral hull and conditional analytic recovery is UNVERIFIED. Native sub16 author-exposed advice only until06:56; main+two authors+helper fills4 slots, no verifier overlap. C006 rooted2nu-1/2nu+1 correction is old scope, not new bridge; N25 remains unverified. Checkpoint2610120645 preserves full portfolio. Nextbeat06:50:44.866909, contentdecision07:40:44.866909, maturefreeze09:20:44.866909; hardstop10:20:44.866909.

## Stage05 content decision, actual07:42UTC
Main recorded control/CONTENT_DECISION_80.md: one complete actual-kernel/single-field short-arc obstruction is under ONE native max2 round25 review; author/helper exposure and primary boundary source are explicit. Sub16/sub17 and both original probes naturally ended. No new accepted stage05 fact yet. Continue the allocated targeted check, then early freeze unless a genuinely new executable input appears; no new exploration or automatic old S/N25 task. General N/X/CB/SC OPEN,22 baseline unchanged. Same original Goal/T0 and10:20:44.866909UTC maximum stop; no next stage.

## Current final mathematical decision — 08:04UTC

X25 is ACCEPTED as24e75b775030b033. Main fresh fact_get(with_proof=true), canonical content ID, exact S/P/predecessors/structured external_refs, real graph and complete329963-byte verifier log all match. Native storage removes exactly one terminal LF from each S/P. The22 baseline graph bytes remain unchanged; total23 accepted, exactly ONE new stage05 fact. Native run20261012T074534Z_0b95e15eca30 is terminal correct with empty errors/gaps and successful graph write. No second call.

The new fact proves actual analytic own-wall entrance and that every nonzero actual field in the exact cosine/strict-slope kernel fails the ALL-finite-sum short-arc lower bound on its own meridian trace span. It does not prove K zero/nonzero, canonical convergence/divergence, general geometry reduction or uniqueness. The specific proposed nonzero-K/common-hull/short-arc sufficient route is now **dead in this exact model**, by the accepted contradictory lower-bound conclusion. Changing the sign ratio, retaining all later origins or passing from coefficient limits to actual finite sums does not repair it: those are already included. General X and relations retaining additional correlated physical state remain OPEN; they are not abandoned by this method result.

N26's actual phase-transfer probe remains parked pending a new original-source/geometry restriction on critical defects and relative cycles; general N remains OPEN. Max27's complete fixed-degree inward-head argument is archived UNVERIFIED, weaker/overlapping and not submitted. N25, MAIN06 and earlier conditional cyclic/common-patch consumers retain their unverified scope; no new executable positive physical input is identified.

Apply the explicit80min decision: freeze research after this sole targeted check and complete checkpoint/native pause/scoped shutdown early. No further author/helper/reviewer allocation or automatic next stage. The immutable maximum stop10:20:44.866909UTC is unchanged; early closure is authorized, not a new clock. Ops publication and actual automation/stop readbacks proceed independently. This mathematical freeze is not itself a claim that main or services have already stopped.

Progress grade: X modest but real progress in actual consumer understanding, supported by24e75; no closing general bridge. N lack of progress on its decisive opposite constraint, with a useful precise local transfer audit. Project modest but real method clarification; general N/X/CB/SC all OPEN. A future new authorization would need a concrete actual-kernel/source separator or correlated-state estimate, not a repetition of S/phase identities.


---
Historical guidance below; old deadlines/STOPPED stage records apply to their old stage only.

# Current human-authorized STAGE04 — 20261011T164627Z

## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses
22 accepted facts,15 entry+7 stage04. Latest d293f2d5cf2747e2 whole formal source/state theorem accepted and independently main-bound20:40; no canonical analytic norm or general uniqueness. N25 whole component candidate remains UNVERIFIED. Both natural reports203523/204035 fully read; both workers max_rounds, no new allocation/call. Final four-hour macro officially published checkpoints/cb-uniqueness-20261010t153933z_2610112041.md, exact stage copy CHECKPOINT_FINAL_MACRO.md. N/X/CB/SC OPEN. Same native automation alreadyPAUSED. No new long round, no nextstage. Existing reserve20:47:15.982444/hardstop20:50:15.982444 controls actual Goal pause/scoped shutdown regardless of upload/theorem/readiness. Main cannot certify its own process absence before ops real readback.


The human explicitly authorized this NEW four-hour stage on the SAME original
main/thread/Goal/project. LIVE_STAGE.json and stage control/STAGE04_MAIN_INSTRUCTIONS.md
are authoritative. T0=2026-10-11T16:50:15.982444+00:00;
reserve20:47:15.982444UTC; absolute stop20:50:15.982444UTC;
no new long round after20:35:15.982444UTC. Stage03 is CLOSED; its deadline and
stop instructions below are historical, not current controls. No clock/budget reset.
Task commit5f44b92d484bd55c9767bfe890c8a58299c46727 is fully locally available.
Main read TASK, REVIEW, NEXT_STAGE_PLAN, HISTORY_AND_COVERAGE, all SOURCE_INDEX,
both complete specialist reviews, mandatory prior-final status/interface/handoff,
and historical FOUNDATIONS/COVERAGE. Proof reading is individually ledgered.
X is prioritized: genuine joint angle/transverse analytic normalization, both signs,
full source/PDE/J/nonresonant and later kernels, full signed column bound.
N first60–90minutes must target fixed ORIGINAL PAIR=>P and a new physical estimate=>notP;
H0/derivative rigidity is not global uniqueness. R may be empty. Reuse C006 periods/Haar.
One newly authorized whole N16 retry only after old interrupted run/free queue check.
Fifteen existing accepted facts were freshly fetched with proof by main and exact
S/P/predecessors match stage baseline. No resubmission of those facts.
Current18:50UTC: total18 accepted facts. N16 accepted184062570f94c998;
X18 accepted11da2d95328e9c19; WHOLE X19 acceptedd4f96bc7e23da36d.
All three have independent main native S/P/predecessor/full-log binding.
Xd4 establishes the full right reduction/source covariance, cubic RIGHT-row
method obstruction in its exact subfamily and complete scalar log identity;
no full signed-column estimate or general geometry follows. Existing max2_20
continues the full angular-dependent branch/log question with NO second call.
N21 naturally returned183952; main read full v2/audit/source ledger/report.
The complete cap/rim method result is AUTHOR-UNVERIFIED and quantifies loss of
source-gap decay after the actual compact restriction. Existing max22 now has
ONE whole native review, cap22, no fragment/retry or added MAIN10 consequence.
X20 terminal/released and completed native helper sub15 leave one verifier
slot; no helper overlaps it. Sub15 advice GM35f1f8616d4473c9 is not a fresh review.
MAIN06 sufficient axis-log estimate, MAIN09 general-a TWO branch equations,
MAIN10 generic-rim consequence and MAIN08 conormal-rank consumer remain advice.
Ops1821 relay read and ACKed, including later N21 recommendation. Its angular
PDE/rank check did not expand the frozen X20 review or duplicate N21.
No author receipt of a late file is inferred without evidence.
Ops1851 relay fully read19:01UTC, with X20 new section9 supplied-cone-axis
majorant. Its signed Hessian and conditional a=0 fixed-loss parameter derivative
bound are exposed UNVERIFIED advice for existing X20 only; no duplicate task
or review. Actual canonical-axis containment and inverse stay unpaid. N22
single frozen call began18:55:01UTC and remains pending at this reading.
Ops1851 triangular supplement fully read19:04 with X20 section9e. Main must
check delayed row indexing, including s=3, within current continuation.
Fixed-degree t=1/q compactification is not uniform control in degree; no
new task/review or enlargement of N22. The paired general-a supplied-data
map bound in9e is likewise not canonical-axis containment or an inverse.
Four model actors/one call maximum; preserve models/current desktop account.
Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
mathematical report links fixed published bodies/receipt first. No next stage.

## Current19:18UTC control update (supersedes earlier live statuses above)
N22 is accepted d3f5f9ce49d040a2 at complete cap/rim METHOD scope; main independently bound native S/P/pred/graph/full203452-byte log. Total19 accepted facts. The19:07 graph-copy false was a filename-selection error, transparently corrected in a separate record while the published original remains. No resubmission. Existing max23 now tests the whole-shell positive-part/actual-source sign with ZERO calls. Existing max2_21 has ONE whole new angular/supplied-axis/paired-boundary result review, after main read full190527 report and complete841-line manuscript. Actual PRE_X21 snapshot shows no pending verifier/helper. No d4 repeat or fragment. Canonical-axis containment/all-degree signed column estimate remain unproved. After terminal review, the same controlled round may test its precise lower-degree load; no second call. Main11 coefficientwise compactification and Main12 full-source cancellation remain advice. All original stage04 deadlines and cap persist.

Operator1921 phase-average relay read at19:32UTC: conditional full-two-wall forward/L1 projection and amplitude identity, with nonnegative interior nodal measure retained. Advice within N23 only, no new assignment/helper/call; X21 sole whole review unchanged. No source/sign contradiction is asserted. Main must check exact phase/wall signs and retain physical U,p,q,r.

Current19:37UTC: X21 ACCEPTED3a277d1db76a1842, independent main binding ALL PASS at complete supplied-axis/paired-boundary scope; total20facts. Sole review terminal and author released turn; existing X21 continues the already allocated actual canonical all-degree load, no second call. N23 and root/main phase-average/amplitude advice remain unverified. MAIN13 is a direct fixed-field amplitude regularization plus accepted1840 INTERIOR geometry only, not its wall-limit extension or a source-sign contradiction.

---
# Historical stage03 guidance (preserved verbatim below)

# Current authorized foundations continuation — 20261011T061631Z

The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.

Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.

General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.

Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.

Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.

Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.

Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.

Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.

Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.

## Actual interruption state
The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC
Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.

## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
Main finished full TASK/MATH_REVIEW/N_AUDIT/X_AUDIT and operator two-block note reading. Latest natural reports max102718 and max2_102814 were fully read before reassignment; both released/no active call. Native assign/start launched existing max round10 and max2 round13 at10:43UTC with absolute round caps10/13 and hard timeout5400. Current native status confirms both working. No helper or fact_submit turn; fourth actor slot reserved. N9777 and Xc3b already accepted, no duplicate calls. Main get_goal confirms original thread Goal active after auth reload. The previous turn made progress by completing packet reading and issuing both actual assignments.
N10: actual complete-source primitive-factor remainders, both transpose conditions, separate global consumer. X13: directly check off-compatibility recurrence, two residual blocks with ALLlowerstate, expand first noncanceling old-state term and actual reconstruction. Existing analytic/cyclic candidates stay frozen whole/unverified. Operator note is exposed advice, not independent reconstruction.
Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.

## Stage04 live19:43 allocation
Main FULLY read N23 natural193444/body/audit/ledger and MAIN13, checked native onlymain+X21 actors/no pendingcall. Existingmax24 started19:43:27 cap24/timeout3798 with ONE whole positive-part/source plus independently checked amplitude consumer review; no fragment/duplicate accepted fact. X21 remains same postterminal all-degree continuation, no secondcall/helper. Sources and precise standard theorem locations must be audited. All stage04 deadlines unchanged.

Stage04 ops1951 advice read19:55:31: formal arcsinh left-row cancellation keeps Psi(R)y source, conditional on unverified symbol count. Main16 compares accepted d4 right-normal-form invariance; no analytic or canonical improvement inferred. Existing X22 signed source task only, no duplicate assignment/call/helper. N24 sole review unchanged.

Stage04 final-window user relay20:15UTC: N24 a47 accepted and independently main-bound; no repeat. Ops1951 section5 now fully read, author X22 independently scrutinizes same-state invariance and full source in existing task. Assess whole candidate only after natural report and actual queue/scope; no new long round after20:35:15.982444, reserve20:47:15.982444, stop20:50:15.982444. Ops pauses existing external automation in final heartbeat. Native pause/scopedshutdown does not wait for theorem, acceptance, upload or FINAL_READY. Same Goal/main/models/account; no duplicate task.

20:23 final-window relay: ops natively paused ONLY future ticks of the SAME pharos automation and remains in current control turn through stop/archive. Current research continues N25/X23; no duplicate allocation. Save final whole checkpoint/source inventory before20:47reserve; no newlong after20:35, no nextstage. Publication never delays stop.


Stage07 current19:37 weighted-normal clarification: OPS_MATH_1927 fully read and independently scrutinized in MAIN01 Section12. Strict LOCAL source-pressure gain is an exposed unverified executable input for existing A30/B30; not full L/Fwd. No new assignment/helper/review. Preserve original deadline.

Stage07 19:49 control: weighted-normal advice checked; main13 polynomial negative local forcing retains full compensation. A30 natural194255 read; originalA controlled31 full resonant transfer, zero calls. B30 remote transport failure without report recovered SAME task controlled31, zero calls. See CONTROL_BEAT_1948. Original clocks unchanged.


Stage07 current20:46UTC (supersedes only older live status):26 accepted facts; cebbd3205314890e complete conditional resonant/conormal transfer independently bound and full finalS/P read. Whole B33 actualcall20:44:26 pending, soleturn; A33 global geometric/current continuation zero calls. MAIN17 full radial weightedsource finitepartReF(d) AUTHOR/UNVERIFIED. Mature control and official checkpoint2610122046 saved. Original21:33 no-newlong/21:45reserve/21:48ALLSTOP; no nextstage.

Stage07 current21:03UTC: B33 accepted4cd51a75ed22d09d,27facts, full main/native/source/log bindingPASS; natural205247 read, sole call released. A33 complete global geometric source body/source ledger read, still unverified and finishing natural report. MAIN18 cylindrical stream-function comparison unverified, finite source cost not A2. Original clocks unchanged.

Stage07 actual21:18 control complete:27facts unchanged; A33 natural210459 final body frozen. Existing max34 sole targeted whole nonauthor/native check (call only if complete by21:20); no helper/automatic max2 round34. Main18--20a fixed-interaction comparison keeps exact finite source cost and full relative-source cancellation. General N/X/CB/SC OPEN. Final macro/checkpoint before21:45; immutable ALLSTOP21:48:25.925401; no nextstage.

Stage07 final mathematical state 2026-10-12T21:28:15.968578+00:00:28 accepted, new whole geometric-source f8b1ea68664329c2 fully main-bound;27prior bytes unchanged. B34 terminal slot released, no further call/round. Main18--20a fixed-interaction source cancellation UNVERIFIED. General N/X/CB/SC OPEN. Final whole checkpoint and original21:45reserve/21:48ALLSTOP, no nextstage.

Stage08 AUTHORIZED 2026-10-13T03:12:20.440789+00:00: sole2864f821 TASK in stages/20261013T030350Z/materials/task_packet replaces oldstage timing/caps. OriginalGoal active; T0 03:03:50.871359UTC, ALLSTOP03:33:50.871359, no reset/nextstage. Main deployed12native A--F distinctauthorhelpers+2targetedcheckers03:11:15, plusmain/rootops=16target,cap24. No helper submits/children. Main mathematical synthesis;12minconcentrate,22review,27checkpoint.28acceptedbaseline unchanged, generalN/X/CB/SC OPEN.

exec
/bin/bash -lc 'rg --files -g AGENTS.md -g glossary.json -g verification.json . ../fact_graph' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
./runs/20261010T161410Z_80f3d2e30e4b/verification.json
./runs/20261013T041356Z_551179f75956/verification.json
./runs/20261010T170135Z_33a020c37140/verification.json
./runs/20261010T172623Z_a86f8bd5cf92/verification.json
./runs/20261011T122254Z_d45dab5227c1/verification.json
./runs/20261011T173235Z_09fc267702e2/verification.json
./runs/20261013T034013Z_52d6adda64e2/verification.json
./runs/20261011T182449Z_20ac981c6ff9/verification.json
./runs/20261011T185501Z_33110f51af90/verification.json
./runs/20261011T101025Z_958fb82ef56f/verification.json
./runs/20261013T075239Z_a149ab78b49e/verification.json
./runs/20261011T082453Z_3999bdfa11b5/verification.json
./runs/20261011T203024Z_0c69f64259e9/verification.json
./runs/20261012T211745Z_ddc2955e96a6/verification.json
./runs/20261013T183144Z_8ee5124632b0/verification.json
./runs/20261014T113245Z_25d75c713b51/verification.json
./runs/20261013T133921Z_caf68b6de4c5/verification.json
./runs/20261014T031725Z_9f069a44654c/verification.json
./runs/20261012T204426Z_ceb5c09de675/verification.json
./runs/20261011T195815Z_cd4800cc5ca0/verification.json
./runs/20261014T041133Z_5eabc81861a9/verification.json
./runs/20261010T170901Z_0aa686154c6e/verification.json
./runs/20261012T154757Z_18df7faedb1d/verification.json
./runs/20261011T091700Z_a931dff247be/verification.json
./runs/20261012T185729Z_5cd392a9313a/verification.json
./runs/20261011T131703Z_6aa4b4de12be/verification.json
./runs/20261011T120358Z_b204d68b648e/verification.json
./runs/20261014T095612Z_34400cd4fb43/verification.json
./runs/20261012T202407Z_31badbf586d5/verification.json
./runs/20261011T133644Z_fd42d244b739/verification.json
./runs/20261013T194546Z_affb89d5b195/verification.json
./runs/20261011T093823Z_c6df8b411ddb/verification.json
./runs/20261012T074534Z_0b95e15eca30/verification.json
./runs/20261011T165927Z_110af7f800d2/verification.json
./runs/20261010T162059Z_3da47c62b032/verification.json
./runs/20261013T185117Z_b1b7a9857067/verification.json
./runs/20261010T175122Z_a42f7ed13658/verification.json
./runs/20261011T192645Z_542195ea0aac/verification.json
./runs/20261011T074112Z_a4b7fb37b4be/verification.json
./runs/20261013T043602Z_bbfe5dfc580a/verification.json

exec
/bin/bash -lc "rg -n '"'^#|''^##|''^###|fact_id|predecessor|external|Do not cite|do not cite|withdrawn|Liu'"' ../fact_graph/facts/a47c11bc04d476f2.md ../fact_graph/facts/ccec61f8b1a236b2.md ../fact_graph/facts/2abf707933a28273.md ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md:1:# CURRENT independent ten-hour activation20261014T075449Z
../expert_guidance/GUIDANCE.md:8:# CURRENT Stage11 sole twelve-hour authorization —2026-10-13
../expert_guidance/GUIDANCE.md:17:# CURRENT Stage08 override and control — 2026-10-13 05:09UTC
../expert_guidance/GUIDANCE.md:26:# CURRENT Stage08 direct human quota continuation
../expert_guidance/GUIDANCE.md:28:# HUMAN OVERRIDE: original30minute deadline CANCELLED
../expert_guidance/GUIDANCE.md:40:# Stage07 19:08 method adjustment
../expert_guidance/GUIDANCE.md:48:# CURRENT STAGE07 — explicit hard-task authorization
../expert_guidance/GUIDANCE.md:57:## Historical guidance preserved below
../expert_guidance/GUIDANCE.md:59:# Current explicitly authorized STAGE06 — 20261012T143736Z
../expert_guidance/GUIDANCE.md:73:# Current explicitly authorized STAGE05 — 20261012T061036Z
../expert_guidance/GUIDANCE.md:77:## Stage05 initial actual control06:45UTC
../expert_guidance/GUIDANCE.md:80:## Stage05 content decision, actual07:42UTC
../expert_guidance/GUIDANCE.md:83:## Current final mathematical decision — 08:04UTC
../expert_guidance/GUIDANCE.md:85:X25 is ACCEPTED as24e75b775030b033. Main fresh fact_get(with_proof=true), canonical content ID, exact S/P/predecessors/structured external_refs, real graph and complete329963-byte verifier log all match. Native storage removes exactly one terminal LF from each S/P. The22 baseline graph bytes remain unchanged; total23 accepted, exactly ONE new stage05 fact. Native run20261012T074534Z_0b95e15eca30 is terminal correct with empty errors/gaps and successful graph write. No second call.
../expert_guidance/GUIDANCE.md:99:# Current human-authorized STAGE04 — 20261011T164627Z
../expert_guidance/GUIDANCE.md:101:## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses
../expert_guidance/GUIDANCE.md:121:S/P/predecessors match stage baseline. No resubmission of those facts.
../expert_guidance/GUIDANCE.md:124:All three have independent main native S/P/predecessor/full-log binding.
../expert_guidance/GUIDANCE.md:155:## Current19:18UTC control update (supersedes earlier live statuses above)
../expert_guidance/GUIDANCE.md:163:# Historical stage03 guidance (preserved verbatim below)
../expert_guidance/GUIDANCE.md:165:# Current authorized foundations continuation — 20261011T061631Z
../expert_guidance/GUIDANCE.md:171:General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.
../expert_guidance/GUIDANCE.md:179:Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.
../expert_guidance/GUIDANCE.md:185:## Actual interruption state
../expert_guidance/GUIDANCE.md:188:## Account choice resolved — same-stage recovery
../expert_guidance/GUIDANCE.md:191:## Source correction received in resumed main, 2026-10-11
../expert_guidance/GUIDANCE.md:194:## Response-commutator caution, 2026-10-11T06:53Z
../expert_guidance/GUIDANCE.md:197:## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
../expert_guidance/GUIDANCE.md:201:## Operator status steering07:32UTC
../expert_guidance/GUIDANCE.md:204:## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
../expert_guidance/GUIDANCE.md:209:## Stage04 live19:43 allocation
../expert_guidance/GUIDANCE.md:214:Stage04 final-window user relay20:15UTC: N24 a47 accepted and independently main-bound; no repeat. Ops1951 section5 now fully read, author X22 independently scrutinizes same-state invariance and full source in existing task. Assess whole candidate only after natural report and actual queue/scope; no new long round after20:35:15.982444, reserve20:47:15.982444, stop20:50:15.982444. Ops pauses existing external automation in final heartbeat. Native pause/scopedshutdown does not wait for theorem, acceptance, upload or FINAL_READY. Same Goal/main/models/account; no duplicate task.
../fact_graph/facts/2abf707933a28273.md:2:fact_id: 2abf707933a28273
../fact_graph/facts/2abf707933a28273.md:5:predecessors: []
../fact_graph/facts/2abf707933a28273.md:7:external_refs: [{"key": "AG2020-published", "authors": ["Annalena Albicker", "Roland Griesmaier"], "title": "Monotonicity in inverse obstacle scattering on unbounded domains", "year": 2020, "doi": "10.1088/1361-6420/ab98a3", "cited_for": "Lemma 2.1; (2.4)-(2.5) and scattering unitarity; Theorem 3.2(a,b,d,e); (3.5); separated-boundary transfer mechanism in Theorem 5.3(a). No Theorem 3.2(c) or Theorem 5.5 nonresonance substitution.", "grounding": "Task-specified exact published primary text; compared with task-specified March 2020 preprint. DOI web access failed; local original available.", "inspected_locations": "Published pp.3-7, 8, 12-15; source audit file records exact meanings and applicability.", "journal": "Inverse Problems 36, 085014", "local_pdf": "literature/papers/Albicker_Griesmaier_2020_published.pdf", "version": "Published version, 20 August 2020"}, {"key": "XXZ2017v1", "authors": ["Xiaoxu Xu", "Bo Zhang", "Haiwen Zhang"], "title": "Uniqueness in inverse scattering problems with phaseless far-field data at a fixed frequency", "arxiv": "1709.07878v1", "year": 2017, "cited_for": "Normalization and retained-kernel comparison: Lemmas 3.1,3.3(a),3.4(1,2),3.5, Theorem 3.7, Lemma 3.8(a), Theorem 3.9; reciprocity formula immediately before (4.8) for the supplementary opposite-row identity.", "grounding": "search_arxiv_theorems complete-statement query returned this paper; exact numbering checked in original. Current arXiv abstract page lists only v1.", "inspected_locations": "Section 3 printed pp.6-13 and reciprocity on p.14.", "local_pdf": "literature/papers/1709.07878v1.pdf"}, {"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorems 2.10, 2.15(s=0), 2.21 and 2.31 for exterior existence, bounded DtN and local H1 continuity; Lemmas 2.5–2.8 and proof of 2.4 for outgoing uniqueness and interior continuation; Appendix A.4 pp.279–281 trace/right inverse/duality/normal trace; compact embedding in proof of 2.27 p.126.", "grounding": "Complete-statement search_arxiv_theorems query for exterior DtN returned unrelated statements; exact published author source found through shared source audit and read directly. No arXiv identifier asserted.", "inspected_locations": "Printed pp.104–106,109–110,116–117,126–129,279–281 of the archived original, and displayed proofs/referrals; no claim to have read cited McLean/Costabel/Colton–Kress proofs.", "journal": "Acta Numerica 21, 89–305", "local_pdf": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf", "url": "https://people.bath.ac.uk/eas25/acta_numerica_final.pdf"}, {"key": "Hunter-PDE-Ch4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4: Elliptic PDEs", "cited_for": "Theorems 4.30–4.31, printed pp.114–116: zero-Dirichlet boundary H^(m+2) regularity with H^m forcing and retained L2 term; only the ancillary higher-boundary-norm assertion in proof §9. Interior and point estimates are derived in the addendum.", "grounding": "Primary mathematical theorem search for trace/regularity returned nonmatching papers; followed existing primary-source audit and read exact author original. No arXiv identifier or publication year is invented.", "inspected_locations": "Original author-hosted Chapter 4, Theorems 4.27–4.28 and proof pp.112–114, lower-order boundary proof and Theorem4.31 p.116, read through PDF reader. No local full-PDF archive or independently read deeper textbook proof is claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf"}]
../fact_graph/facts/2abf707933a28273.md:10:## statement
../fact_graph/facts/2abf707933a28273.md:91:## Proposition
../fact_graph/facts/2abf707933a28273.md:184:## proof
../fact_graph/facts/2abf707933a28273.md:185:### 1. Precise exterior-scattering inputs and their applicability
../fact_graph/facts/2abf707933a28273.md:247:### 2. The two-obstacle factorization is a direct identity
../fact_graph/facts/2abf707933a28273.md:271:### 3. Unitarity repairs the adjoint column, with an explicit correction
../fact_graph/facts/2abf707933a28273.md:320:### 4. An actual finite-dimensional exception, with the correct projection
../fact_graph/facts/2abf707933a28273.md:346:### 5. A bounded volume-source representation of T
../fact_graph/facts/2abf707933a28273.md:381:### 6. The exact source-approximation criterion and the mass normalization
../fact_graph/facts/2abf707933a28273.md:429:### 7. Matching forces the strict-coercivity obstruction
../fact_graph/facts/2abf707933a28273.md:469:### 8. The nonnegative angular space permits approximation but keeps the kernel
../fact_graph/facts/2abf707933a28273.md:497:### 9. Continuity of the quantities actually used; scoped source consequence
../fact_graph/facts/2abf707933a28273.md:524:## Coverage and the remaining N arrow
../fact_graph/facts/2abf707933a28273.md:546:## Inspected scattering-source register and scope audit
../fact_graph/facts/2abf707933a28273.md:548:## Load-bearing source register
../fact_graph/facts/2abf707933a28273.md:664:## Standard analytic steps and what is actually derived
../fact_graph/facts/2abf707933a28273.md:694:## Narrow logical test of the bare adjoint inference
../fact_graph/facts/2abf707933a28273.md:719:# Analytic and functional-analytic source addendum
../fact_graph/facts/2abf707933a28273.md:727:## A. Exact additional primary source and exterior continuity
../fact_graph/facts/2abf707933a28273.md:805:## B. Trace, duality, weak normal traces, and local regularity
../fact_graph/facts/2abf707933a28273.md:870:## C. Hilbert-space foundations actually used
../fact_graph/facts/2abf707933a28273.md:915:## D. Smooth distributions and scope of the imports
../fact_graph/facts/2abf707933a28273.md:948:## intuition
../fact_graph/facts/a47c11bc04d476f2.md:2:fact_id: a47c11bc04d476f2
../fact_graph/facts/a47c11bc04d476f2.md:5:predecessors: [ccec61f8b1a236b2, e1a550f65eb9c368, 184062570f94c998, 4438cebb4584682f, 2abf707933a28273]
../fact_graph/facts/a47c11bc04d476f2.md:7:external_refs: [{"key": "HunterPDE2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Revision 18 June 2014; Corollary 4.10 and Theorem 4.11, p.99 (gradient Hilbert norm and variational inverse); Theorem 4.23, p.106, and Theorem 4.25, pp.108–109 (complete Dirichlet Laplace eigenbasis). Precise specialization and hypotheses in proof Section 0.3. Original browser text read with proofs; local PDF download failed. Related native arXiv search 0801.4893 Theorem 3.1 is not used.", "url": "https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf"}, {"key": "TaoRiesz2009", "authors": ["Terence Tao"], "title": "245B, Notes 12: Continuous functions on locally compact Hausdorff spaces", "year": 2009, "cited_for": "Theorem 24, compact specialization, Definition 8 and full Section 2 proof: a positive linear functional on continuous functions on a compact metric space is a unique finite positive Radon measure. Applied with the explicit uniform-mass and smooth-to-continuous extension check in proof Section 0.2. Native arXiv theorem search performed; returned model-theoretic proofs not imported.", "url": "https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/"}, {"key": "CPQ1505Comparison", "authors": ["Luis A. Caffarelli", "Stefania Patrizi", "Veronica Quitalo"], "title": "On a long range segregation model", "arxiv": "1505.05433v3", "year": 2017, "cited_for": "Lemma 8.5, printed pp.35–36, COMPARED BUT NOT APPLIED: its finite-perimeter hypothesis for the positivity set is not established here. Exact statement, surrounding definitions and complete proof reread; the present positive-part classification is proved directly.", "role": "consulted_not_applied"}]
../fact_graph/facts/a47c11bc04d476f2.md:10:## statement
../fact_graph/facts/a47c11bc04d476f2.md:11:# Full-shell positive-part and amplitude measures with the actual source remainder
../fact_graph/facts/a47c11bc04d476f2.md:263:## proof
../fact_graph/facts/a47c11bc04d476f2.md:264:# Proof and dependency packet
../fact_graph/facts/a47c11bc04d476f2.md:272:unverified main/operator note is a predecessor.
../fact_graph/facts/a47c11bc04d476f2.md:274:## 0. Established premises and standard analytic inputs
../fact_graph/facts/a47c11bc04d476f2.md:276:### 0.1 Exactly the accepted premises used
../fact_graph/facts/a47c11bc04d476f2.md:299:### 0.2 Positive distributions and continuous-test limits
../fact_graph/facts/a47c11bc04d476f2.md:326:### 0.3 Variational inverse and complete eigenbasis: exact hypotheses
../fact_graph/facts/a47c11bc04d476f2.md:328:The external spectral statement used is the following specialization:
../fact_graph/facts/a47c11bc04d476f2.md:377:### 0.4 The local Green correction is constructed, not assumed
../fact_graph/facts/a47c11bc04d476f2.md:423:### 0.5 Literature boundary and reading limits
../fact_graph/facts/a47c11bc04d476f2.md:436:It is provenance for an already accepted predecessor, not new acceptance,
../fact_graph/facts/a47c11bc04d476f2.md:446:# The whole-shell positive part and its actual-source remainder
../fact_graph/facts/a47c11bc04d476f2.md:453:## 1. Original pair, notation, and the precise scope
../fact_graph/facts/a47c11bc04d476f2.md:514:## 2. A global positive measure, with every wall and critical stratum
../fact_graph/facts/a47c11bc04d476f2.md:654:## 3. The compact Helmholtz source and characteristic factorization
../fact_graph/facts/a47c11bc04d476f2.md:741:## 4. Complete original-q kernels and a positive Green test
../fact_graph/facts/a47c11bc04d476f2.md:834:## 5. Direct estimate through the positive Dirichlet Laplace inverse
../fact_graph/facts/a47c11bc04d476f2.md:953:## 6. Full outgoing kernel decomposition and its cross-radiation term
../fact_graph/facts/a47c11bc04d476f2.md:1047:## 7. Why spatial positivity does not yet give angular conditional positivity
../fact_graph/facts/a47c11bc04d476f2.md:1120:## 8. Scope, direct-attempt outcome, and the first unpaid condition
../fact_graph/facts/a47c11bc04d476f2.md:1173:## 9. Checked full amplitude consumer and its phase-average realization
../fact_graph/facts/a47c11bc04d476f2.md:1180:### 9.1 Direct positive regularization on the complete closed shell
../fact_graph/facts/a47c11bc04d476f2.md:1224:### 9.2 Exceptional interior sets and all regular interior sheets
../fact_graph/facts/a47c11bc04d476f2.md:1267:### 9.3 Both physical walls and a direct proof at wall-critical points
../fact_graph/facts/a47c11bc04d476f2.md:1308:### 9.4 Phase projections use the fixed physical field only
../fact_graph/facts/a47c11bc04d476f2.md:1348:### 9.5 The phase-average measure, with its singular part identified
../fact_graph/facts/a47c11bc04d476f2.md:1395:### 9.6 Full balance, period-induced strictness, and source scope
../fact_graph/facts/a47c11bc04d476f2.md:1434:## intuition
../fact_graph/facts/ccec61f8b1a236b2.md:2:fact_id: ccec61f8b1a236b2
../fact_graph/facts/ccec61f8b1a236b2.md:5:predecessors: []
../fact_graph/facts/ccec61f8b1a236b2.md:7:external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Precisely specialized in proof Section 0: exterior/Sommerfeld definitions (2.9), (2.12), pp.104–105; far-field, flux and Rellich Lemmas 2.5–2.8, pp.105–106; exterior Dirichlet existence/uniqueness Theorem 2.10, p.106; layer bounds Theorem 2.15, p.110; representation Theorem 2.21/(2.48), p.117; compact surface embeddings and combined-potential invertibility Theorem 2.27/Corollary 2.28, pp.126–127; bounded exterior normal map Theorem 2.31, p.129; Lipschitz-open-set conventions pp.273–275; trace/lift, duality, zero-trace kernel and weak Green formula Appendix A.4/(A.24), (A.27)–(A.29), pp.279–281. The p.280 printed H^2=W_2^1 typo is explicitly disclosed; the needed weak-normal map on H^1 with L2 Laplacian is directly proved. No separately uninspected McLean passage is claimed. FF4 conversion is computed in the proof.", "journal": "Acta Numerica 21, 89–305", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Precisely specialized in proof Section 0: harmonic analyticity Theorem 2.10 and connected continuation Corollary 2.11, pp.24–25; compact embeddings Theorem 3.45/proof pp.73–74 and Theorem 3.49(1) p.76, with smooth-domain extension discussion p.75; real symmetric uniformly elliptic divergence-form setup (4.34)–(4.37), pp.110–111, difference-quotient proof Theorem 4.27 pp.112–114, boundary flattening and zero-Dirichlet regularity Theorems 4.30–4.31 pp.114–116; Fourier/Parseval Theorem 5.71 p.171 and Fourier Sobolev definition including negative orders, Definition 5.74/discussion pp.172–173. Real and imaginary parts, localized zero traces, smooth pullback coefficients and the Helmholtz mass term are checked explicitly. Original online passages were opened; a full local PDF archive is not claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Author revision 18 June 2014"}, {"key": "Kirsch1993", "authors": ["Andreas Kirsch"], "title": "The domain derivative and two applications in inverse scattering theory", "year": 1993, "doi": "10.1088/0266-5611/9/1/005", "cited_for": "Bounded connected C2 obstacle, fixed incident plane and k, real C2 vector perturbation: Theorem 2.1 and (2.4)–(2.5), p.83, with full proof pp.83–87, give the uniform far-field derivative as the outgoing field with trace -(a dot nu)partial_nu U. Exact spherical outgoing normal map (2.7) and compact zero-frequency comparison, p.84. The original setup p.82 and remarks p.88 were inspected; Lemma 2.2's finite-zero wording and complex dense-range assertions are not imported. Proof Section 1 additionally reconstructs the fixed-domain derivative and inverse.", "journal": "Inverse Problems 9, 81–96", "url": "https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf"}]
../fact_graph/facts/ccec61f8b1a236b2.md:10:## statement
../fact_graph/facts/ccec61f8b1a236b2.md:11:# Real boundary controls at an original nested matching pair
../fact_graph/facts/ccec61f8b1a236b2.md:52:## Proposition
../fact_graph/facts/ccec61f8b1a236b2.md:283:## Exact scope and the next question
../fact_graph/facts/ccec61f8b1a236b2.md:303:## proof
../fact_graph/facts/ccec61f8b1a236b2.md:304:# Proof of the real boundary-control proposition
../fact_graph/facts/ccec61f8b1a236b2.md:315:## 0. Analytic inputs, sources, and limited proofs
../fact_graph/facts/ccec61f8b1a236b2.md:318:all external theorems. The carrying sources below were opened at the
../fact_graph/facts/ccec61f8b1a236b2.md:323:There are consequently no fact-graph predecessors. Historical C054 and
../fact_graph/facts/ccec61f8b1a236b2.md:332:### 0.1 Trace, lifting, weak Green formula, and compactness
../fact_graph/facts/ccec61f8b1a236b2.md:411:### 0.2 Boundary regularity and distributional continuation
../fact_graph/facts/ccec61f8b1a236b2.md:479:### 0.3 Hilbert inversion and range closure: proofs of the limited inputs
../fact_graph/facts/ccec61f8b1a236b2.md:520:### 0.4 Smooth range closure: the precise separation argument
../fact_graph/facts/ccec61f8b1a236b2.md:558:### 0.5 Outgoing foundation and the exact shape-derivative convention
../fact_graph/facts/ccec61f8b1a236b2.md:635:## 1. Outgoing foundation and the limited shape derivative
../fact_graph/facts/ccec61f8b1a236b2.md:761:## 2. Green representation and the two adjoints
../fact_graph/facts/ccec61f8b1a236b2.md:843:## 3. Critical zeros and exact smooth matching
../fact_graph/facts/ccec61f8b1a236b2.md:898:## 4. Complete-wall Green identities and common translations
../fact_graph/facts/ccec61f8b1a236b2.md:971:## 5. Boundary rank from the actual unit-plane source
../fact_graph/facts/ccec61f8b1a236b2.md:1042:## 6. Radiation, unweighted cancellations, and the full shell sector
../fact_graph/facts/ccec61f8b1a236b2.md:1197:## 7. Collar reconstruction and its complete-wall limit
../fact_graph/facts/ccec61f8b1a236b2.md:1270:## 8. What transfers and what is still missing
../fact_graph/facts/ccec61f8b1a236b2.md:1305:## intuition

exec
/bin/bash -lc "sed -n '1,225p' ../fact_graph/facts/a47c11bc04d476f2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: a47c11bc04d476f2
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [ccec61f8b1a236b2, e1a550f65eb9c368, 184062570f94c998, 4438cebb4584682f, 2abf707933a28273]
glossary_introduces: {}
external_refs: [{"key": "HunterPDE2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Revision 18 June 2014; Corollary 4.10 and Theorem 4.11, p.99 (gradient Hilbert norm and variational inverse); Theorem 4.23, p.106, and Theorem 4.25, pp.108–109 (complete Dirichlet Laplace eigenbasis). Precise specialization and hypotheses in proof Section 0.3. Original browser text read with proofs; local PDF download failed. Related native arXiv search 0801.4893 Theorem 3.1 is not used.", "url": "https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf"}, {"key": "TaoRiesz2009", "authors": ["Terence Tao"], "title": "245B, Notes 12: Continuous functions on locally compact Hausdorff spaces", "year": 2009, "cited_for": "Theorem 24, compact specialization, Definition 8 and full Section 2 proof: a positive linear functional on continuous functions on a compact metric space is a unique finite positive Radon measure. Applied with the explicit uniform-mass and smooth-to-continuous extension check in proof Section 0.2. Native arXiv theorem search performed; returned model-theoretic proofs not imported.", "url": "https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/"}, {"key": "CPQ1505Comparison", "authors": ["Luis A. Caffarelli", "Stefania Patrizi", "Veronica Quitalo"], "title": "On a long range segregation model", "arxiv": "1505.05433v3", "year": 2017, "cited_for": "Lemma 8.5, printed pp.35–36, COMPARED BUT NOT APPLIED: its finite-perimeter hypothesis for the positivity set is not established here. Exact statement, surrounding definitions and complete proof reread; the present positive-part classification is proved directly.", "role": "consulted_not_applied"}]
---

## statement
# Full-shell positive-part and amplitude measures with the actual source remainder

Fix k>0 and d in the unit sphere S^2 before choosing two nonempty bounded
open subsets D_-,D_+ of R^3 with closure(D_-) compactly contained in D_+.
Each complete boundary Gamma_± is smooth, embedded and one-sided; each
material is path connected, and each complete boundary and own exterior
G_±=R^3 minus closure(D_±) is connected. Use the single incident field
p(x)=exp(ik d.x) with coefficient one. Let U_±=p+s_± solve
(Delta+k^2)U_±=0 in G_±, vanish on Gamma_±, and have outgoing s_±.
Suppose their full complex far fields agree, in the convention
s_±(R theta)=exp(ikR)F_far(theta)/(4pi R)+O(R^-2).

Set Omega=D_+ minus closure(D_-), U=U_-, and
q=partial_nu- U, r=partial_nu+ U on the respective complete walls.
The normals nu_± point out of their materials; the shell-outward normal
is n=-nu_- at Gamma_- and n=nu_+ at Gamma_+. Fact ccec61f8b1a236b2
supplies the actual common smooth field on closure(Omega), with U=0
on both walls. Set Phi_k(z)=exp(ik|z|)/(4pi|z|) and
L_-(x)=integral_Gamma- Phi_k(x-y)q(y)dS_y,
L_+(x)=integral_Gamma+ Phi_k(x-y)r(y)dS_y.
All surface integrals use Euclidean area. No source is freely prescribed.
Put
  W=U/p, Psi=L_-/p=a+i b, f=a-1=-Re W, b=-Im W,
  D=d.grad, E={x in Omega:f(x)>0}, T=f_+ on Omega and zero elsewhere,
  h=1_E Db,
where t_+=max(t,0), and h here is a scalar load, not a shape control.
Distributions and measures below are on R^3 unless explicitly restricted.

For each real phi define tests of this same field,
  f_phi=-Re(exp(-i phi)W), b_phi=-Im(exp(-i phi)W),
  E_phi={f_phi>0} in Omega, T_phi=(f_phi)_+ extended by zero.
Let H be any smooth nondecreasing function on R, zero on (-infinity,0],
one on [1,infinity), and beta_epsilon(t)=integral_0^t H(s/epsilon)ds
for epsilon>0. Define the positive volume measures
  mu_(epsilon,phi)=1_Omega epsilon^-1 H'(f_phi/epsilon)
                                      |grad f_phi|^2 dx.
The notation H^2 denotes two-dimensional Hausdorff measure; a bar on
a scalar or function denotes complex conjugation.

The following is one necessary-condition and source-audit theorem.

1. Full positive-part measures. U=p-L_- in G_- and L_+=p in D_+.
One has Delta f_phi=2k Db_phi and Delta b_phi=-2k Df_phi.
The measures mu_(epsilon,phi) converge, for the full epsilon limit,
weakly against every continuous compactly supported test, to a finite
positive measure mu_phi. With
Z_(phi,reg)={x in Omega:f_phi(x)=0, grad f_phi(x)!=0}, its COMPLETE formula is
  mu_phi=|grad f_phi| H^2 restricted to Z_(phi,reg)
       +(-Re(exp(-i phi)q/p))_+ dS restricted to Gamma_-
       +( Re(exp(-i phi)r/p))_+ dS restricted to Gamma_+.
It has no mass at any critical point of the zero level, including
critical points on either physical wall. No finite-perimeter assumption
on E_phi is made. Globally,
  Delta T_phi=2k 1_Ephi Db_phi dx+mu_phi,
  mu_phi(R^3)=-2k integral_Ephi Db_phi.
The independent period conclusion of fact e1a550f65eb9c368 implies
T_phi!=0 for every phi. This alone is not asserted to imply
mu_phi(R^3)>0. Write mu=mu_0. The distinct, strict energy identity is
  integral_E T Db=-(1/(2k)) integral_Omega |grad T|^2<0.

2. Complete distributional source, current and Fourier kernel.
  (Delta+k^2)(pT)=p[mu+2k h dx+2ik DT dx],
  div[1_E(grad f-2k b d)]=mu-2k b D1_E.
The last term is a distribution, defined by
  <b D1_E,v>=-integral_E(v Db+b Dv)
for a smooth compactly supported test v. No degenerate-level remainder
of this signed distribution is deleted or asserted to be a finite measure.
For real v its exact source pairing is
  <b D1_E,v>=-Im integral_Gamma- q(y) integral_E p(x)^-1
       [v(x)(D_x Phi_k(x-y)-ik Phi_k(x-y))+Dv(x)Phi_k(x-y)]dx dS_y.
DT=1_E Df is the bounded weak derivative of the zero extension.

Use hat v(eta)=integral exp(-i eta.x)v(x)dx, extended to compact
measures and distributions. For eta=xi-kd and every real xi,
  hat mu(eta)+2k hat h(eta)=-|eta|^2 hat T(eta),
  hat mu(eta)+2k hat h(eta)-2k(d.eta)hat T(eta)
                  =(k^2-|xi|^2)hat T(eta).
The same identity holds for complex xi with bilinear squares. On the
characteristic sphere xi=k theta it is an exact factorization, retaining
the load. In particular
  integral x_i dmu+2k integral_E x_i Db=0,
  integral x_i x_j dmu+2k integral_E x_i x_j Db
                                =2 delta_ij integral T
for 1<=i,j<=3.

For a smooth real weight v near closure(Omega), define
  K_(E,v)(y)=integral_E v(x)p(x)^-1
                          [D_x Phi_k(x-y)-ik Phi_k(x-y)]dx.
Then
  integral v dmu=integral T Delta v
                         -2k Im integral_Gamma- q K_(E,v).
For real eta let K_eta be the same kernel with v(x)=exp(-i eta.x)
and Z_eta=integral_Gamma- q K_eta. The correct complex-weight formulas are
  hat h(eta)=[Z_eta-conjugate(Z_-eta)]/(2i),
  i(d.eta)hat T(eta)=[Z_eta+conjugate(Z_-eta)]/2,
  hat mu(k(theta-d))+2ik conjugate(Z_-k(theta-d))=0.
Thus the conjugate-q contribution is retained.

Let Q1=integral_Gamma- |q| and
ell_0=max{|x-y|:x in closure(Omega),y in Gamma_-}.
For Z_q=D Psi the complete absolute bounds include
  integral_Omega |Z_q|<=Q1(k ell_0^2+ell_0),
  0<=mu(R^3)<=2k Q1(k ell_0^2+ell_0).
They follow from the locally volume-integrable kernel bound
|D_x Phi_k-ik Phi_k|<=(2k/|x-y|+|x-y|^-2)/(4pi).
The full positive Newtonian kernel Gamma_0(z)=1/(4pi|z|) gives, at EVERY x,
  T(x)=-(Gamma_0*mu)(x)-2k integral_E Gamma_0(x-z)Db(z)dz.
These potentials are finite and continuous. Hence the same actual-q
weighted load equals
  integral_E Gamma_0(x-z)Db(z)dz
                  =-[T(x)+(Gamma_0*mu)(x)]/(2k),
and is strictly negative wherever T(x)>0. No independent opposite
physical bound is claimed.

3. Complete positive Dirichlet inverse and its mixed source pairing.
Let A=-Delta with zero Dirichlet conditions on the full Omega and
G_D=A^-1:H^-1(Omega;R)->H_0^1(Omega;R) be its variational inverse:
integral grad(G_D ell).grad v=<ell,v>. Here H_0^1 is the Sobolev
closure of real smooth compactly supported functions, and H^-1 its dual.
For v in real L^2(Omega), define Dv by <Dv,chi>=-integral v Dchi,
and Bv=-D G_D Dv. With the real L^2 pairing <.,.>,
  <Bv,w>=integral grad(G_D Dv).grad(G_D Dw),
  0<=B<=I, B1=0,
  b=2k G_D Df, Af=4k^2 Bf, h=-2k 1_E Bf,
  mu(R^3)=4k^2<Bf,1_E>,
  ||grad T||_2^2=4k^2<Bf,T>.
If S=(-f)_+, then <Bf,T>=<BT,T>-<BS,T>.
For every real constant c,
  0<=mu(R^3)<=4k^2 |E|^(1/2)||f-c||_2,
  ||grad T||_2^2<=4k^2||f-c||_2||T||_2,
  ||grad f||_2^2=4k^2<Bf,f><=4k^2||f||_2^2.
The existing nonzero U implies the first Dirichlet eigenvalue lambda_1<=k^2;
a condition lambda_1>4k^2 cannot apply to such a pair.

For a COMPLETE real L^2 orthonormal Dirichlet Laplace eigenbasis e_j
with eigenvalues lambda_j>0, all multiplicities retained,
  <Bf,1_E>=sum_j lambda_j^-1
                     (integral_Omega f D e_j)(integral_E D e_j),
  integral f D e_j=Re integral_Gamma- q(y)
                 integral_Omega p(x)^-1 Phi_k(x-y)D e_j(x)dx dS_y.
The series converges by the energy Cauchy--Schwarz inequality. Equivalently,
  mu(R^3)=4k^2 Re integral_Gamma- q(y)J_E^src(y)dS_y,
  J_E^src(y)=integral_Omega (B1_E)(x)p(x)^-1 Phi_k(x-y)dx.
No mode with lambda_j=k^2 is removed.

B is not positivity preserving. Moreover, in any fixed interior ball
of this same shell, its off-diagonal kernel is
  D_xD_y G_D(x,y)
   =[|x-y|^2-3(d.(x-y))^2]/[4pi|x-y|^5]-D_xD_y H_D(x,y),
where H_D is smooth on a smaller ball times itself. Nonnegative smooth
test bumps in disjoint sufficiently small balls give cross pairings
of either strict sign. This tests only an operator inference in the
original shell; these bumps are not asserted to be physical f or q.

4. The full outgoing residual and the angular-method boundary.
Set
  Q(theta)=integral_Gamma- exp(-ik theta.y)q(y)dS_y=-F_far(theta),
  A_E(theta)=-ik(1+d.theta) integral_E exp(-ik(theta+d).x)dx,
  C_k(z)=cos(k|z|)/(4pi|z|), H_k(z)=sin(k|z|)/(4pi|z|),
  K_E^C(y)=integral_E p(x)^-1[D_x C_k(x-y)-ik C_k(x-y)]dx,
  K_E^H(y)=integral_E p(x)^-1[D_x H_k(x-y)-ik H_k(x-y)]dx.
K_(E,1)=K_E^C+i K_E^H has the mathematical compact distributional
source -p^-1 D1_E and outgoing far field A_E. One has A_E(-d)=0
but A_E is not identically zero and ||A_E||_2<=4k sqrt(pi/3)|E|.
The exact actual-source residual is
  integral_E Db=Im integral_Gamma- q K_E^C
        +k/(16pi^2) Re integral_S2 Q(theta)A_E(-theta)dS_theta,
  mu(R^3)=-2k integral_E Db.
The radiation term is bounded in absolute value by
k||Q||_2||A_E||_2/(16pi^2); it is a bilinear cross pairing, not a norm.
Both original wall fluxes obey
  integral_Gamma- partial_nu- b
   =integral_Gamma+ partial_nu+ b
   =k||Q||_2^2/(16pi^2),
while integral_Omega Db=0. No wall is discarded.

For every finite superposition v(x)=sum_l c_l exp(ik theta_l.x),
theta_l in S^2 and c_l complex, regarded only as a mathematical test,
  integral |v|^2 dmu
   =2 integral T(|grad v|^2-k^2|v|^2)
                      -2k Im integral_Gamma- q K_(E,|v|^2).
Spatial positivity of mu does not supply the separate hypothesis of
fact 4438cebb4584682f: a complex-linear Hermitian functional L on
sphere polynomials with L(1)=0 and L(conjugate(P)P)>=0 when P(d)=0.
That fact is used only for this hypothesis comparison and its permitted
bounded example L(P)=integral[P(theta)-P(d)]d sigma(theta), where
sigma is a finite positive angular measure; the signed representative
sigma-sigma(S^2)delta_d need not vanish. Fact 2abf707933a28273 retains
its actual-source projection limitation: strict coercivity removes
the prescribed plane, whereas its nonnegative angular projection
retains a nonzero null source. Neither fact is used as a source
realization theorem. In particular the nonzero test pT is NOT a
homogeneous Helmholtz field in Omega; its real envelope would otherwise
be harmonic with zero trace, forcing T=0.

5. Direct full amplitude measure, phase average, and strict necessity.
Put rho=|U|, J=Im(conjugate(U)grad U), Z={U=0} in Omega.
Let R be the set of points of Z near which Z is an embedded real
analytic hypersurface and grad U!=0. On an oriented local sheet let
a_R=partial_nR U, with nR either unit normal. R can be EMPTY.
Use only the INTERIOR geometry conclusion of fact184062570f94c998:
Z minus R is locally H^2-null, and Z has locally finite H^2 measure.
No source-ball estimate at a wall is imported from it.

Extend rho and rho_epsilon=sqrt(|U|^2+epsilon^2)-epsilon by zero.
The positive volume measures
  lambda_epsilon
   =1_Omega [|J|^2+epsilon^2|grad U|^2]
                          /( |U|^2+epsilon^2 )^(3/2) dx
converge for the full limit to the finite positive measure
  nu=Delta rho+k^2 rho dx.
Its COMPLETE classification and mass are
  nu=1_(Omega minus Z) |J|^2/rho^3 dx
       +2|a_R| H^2 restricted to R
       +|q|dS restricted to Gamma_-+|r|dS restricted to Gamma_+,

codex
The first cited fact matches the amplitude-measure hypothesis, including both walls and the exceptional zero sets. I’m now checking the other cited interfaces and the residual construction before moving to the regulator and resonance arguments.
exec
/bin/bash -lc "sed -n '225,263p' ../fact_graph/facts/a47c11bc04d476f2.md
sed -n '326,376p' ../fact_graph/facts/a47c11bc04d476f2.md
sed -n '1173,1307p' ../fact_graph/facts/a47c11bc04d476f2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
       +|q|dS restricted to Gamma_-+|r|dS restricted to Gamma_+,
  nu(R^3)=k^2 integral_Omega rho.
There is no additional measure on Z minus R or either wall-critical
set. In particular the interior-sheet coefficient is TWO. No global
argument of U, parameter differentiation or rough-component extension
is asserted.

The original full far fields give
  integral_Gamma- q/p=integral_Gamma+ r/p.
Thus for every phi,
  mu_phi(Gamma_- union Gamma_+)
   =( ||Re(exp(-i phi)q/p)||_1
                         +||Re(exp(-i phi)r/p)||_1 )/2.
The finite measure average bar_mu=(2pi)^-1 integral_0^(2pi)mu_phi dphi
is well defined by continuous test pairings. With
j_0=Im(conjugate(W)grad W), and quotients assigned zero on Z,
  Delta rho=2k 1_Omega Im(conjugate(W)DW)/rho dx+pi bar_mu,
  pi bar_mu=1_(Omega minus Z) |j_0|^2/rho^3 dx
       +2|a_R|H^2 restricted to R
       +|q|dS restricted to Gamma_-+|r|dS restricted to Gamma_+.
All displayed nonnegative integrals are finite. In local arguments
theta=arg U, the complete balance is
  k^2 integral_Omega |U|
   =integral_(Omega minus Z) |U||grad theta|^2
       +2 integral_R |partial_nR U|dH^2
       +||q||_L1(Gamma-)+||r||_L1(Gamma+).
The nonzero phase-period clause of fact e1a550f65eb9c368 makes its first
integral strictly positive. Hence the SAME actual pair necessarily obeys
  ||q||_1+||r||_1+2 integral_R |partial_nR U|dH^2
                                      < k^2 integral_Omega |U|.

This is a full-source necessary-condition and method-limit theorem.
It supplies no outgoing reverse inequality, original-pair contradiction,
equal-data deformation, general CB or SC uniqueness, or novelty claim.
All formulas retain the fixed unit plane, both original walls, every
resonant mode, and every nodal contribution. A hypothetical general pair
has not been constructed or excluded.

## proof
### 0.3 Variational inverse and complete eigenbasis: exact hypotheses

The external spectral statement used is the following specialization:
on a bounded smooth open subset of R^3 the Dirichlet Laplacian has positive
eigenvalues tending to infinity, repeated with multiplicity, and a complete
real L^2 orthonormal eigenbasis in H_0^1. Source: John K. Hunter, *Notes on
Partial Differential Equations*, revision 18 June 2014, Section 4.10,
Theorem 4.25, printed pages 108–109, and its proof; the compactness and
self-adjointness argument is Theorem 4.23 on printed page 106.
The same source's Theorem 4.11 and Corollary 4.10, printed page 99, state
existence and uniqueness for -Delta u=ell in H_0^1 for ell in H^-1 on an
open set bounded in one direction, with the gradient Hilbert norm.
Original source: https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf .
The full surrounding statements and proofs just identified were inspected
in the browser. Direct PDF download failed with TLS SSL_ERROR_SYSCALL;
a local full-PDF archive is not claimed. Native arXiv search returned a
related theorem in 0801.4893; it is not imported or cited as the proof read.

Here Omega is bounded with smooth complete boundary (two separated compact
walls), the coefficients are the identity matrix, and the zeroth-order
coefficient is zero. Thus symmetry, real coefficients and uniform ellipticity
hold. No spectral parameter k^2 is inverted, and no connectedness assumption
for simplicity of the first eigenvalue is needed. Positivity follows from
the zero Dirichlet energy; no first-eigenvalue simplicity is used.

For further precision the variational step can be checked directly.
Embed Omega in a slab of width L. Extend a compactly supported smooth u by
zero and integrate its derivative along the slab coordinate. Cauchy--Schwarz
and then Fubini give ||u||_2<=L||grad u||_2. Passing to the H_0^1 completion
proves norm equivalence and completeness of the gradient inner product.
The Hilbert representation principle says that every continuous real
functional ell has a unique vector z with (z,v)=ell(v). Its elementary
proof is as follows. For ell!=0 minimize the norm on the closed affine
set ell(v)=1. A minimizing sequence is Cauchy by the parallelogram identity;
its limit z_0 minimizes the norm. Differentiation of ||z_0+t w||^2 for
w in ker ell gives z_0 perpendicular to ker ell. Decomposing any v as
ell(v)z_0 plus a kernel vector gives z=z_0/||z_0||^2. The zero functional
has z=0. This proves both existence and uniqueness of G_D as used below,
and the same testing argument gives its boundedness.

The imported L^2 eigenbasis is also complete for the energy norm after
normalization e_j/sqrt(lambda_j): if u is energy-orthogonal to all e_j,
the weak eigen-equation gives lambda_j integral u e_j=0 for every j,
so L^2 completeness gives u=0. Thus this normalized family is an
orthonormal basis in H_0^1. The energy expansion of G_D Dv has coefficient
- integral v D e_j/sqrt(lambda_j). This proves exactly the full series
(5.6), its convergence and the retention of all eigenspaces.
The bottom Rayleigh inequality used in (5.5) follows from this same
basis: integral|grad u|^2>=lambda_1 integral|u|^2. Apply it separately
to Re U and Im U and use their Helmholtz energy equalities.

## 9. Checked full amplitude consumer and its phase-average realization

This section rederives the exposed operator1921 and MAIN13 advice.
Those notes are not premises. The result concerns the fixed smooth U
and physical q,r only. It contains no variation in a shape, source or
field parameter.

### 9.1 Direct positive regularization on the complete closed shell

Write S_U=|U|^2, rho=|U|, J=Im(conjugate(U)grad U).
For epsilon>0 put rho_epsilon=sqrt(S_U+epsilon^2)-epsilon on Omega
and zero elsewhere. Both its value and its first derivatives are zero
on each wall: U=0 there and grad S_U=2Re(conjugate(U)grad U)=0.
The smooth interior formula therefore extends distributionally without
a wall delta at positive epsilon.

Since Delta S_U=2|grad U|^2-2k^2 S_U, differentiation gives
  Delta rho_epsilon
   =1_Omega (|grad U|^2/sqrt(S_U+epsilon^2)
       -|Re(conjugate(U)grad U)|^2/(S_U+epsilon^2)^(3/2)
       -k^2 S_U/sqrt(S_U+epsilon^2)).
For each coordinate derivative z of U, the identity
|U|^2|z|^2-|Re(conjugate(U)z)|^2=|Im(conjugate(U)z)|^2
holds by multiplying the two complex numbers in real coordinates.
Summing coordinates gives
  Delta rho_epsilon=lambda_epsilon
                         -k^2 1_Omega S_U/sqrt(S_U+epsilon^2) dx,
  lambda_epsilon=1_Omega
    (|J|^2+epsilon^2|grad U|^2)/(S_U+epsilon^2)^(3/2) dx>=0. (9.1)
A smooth compact test equal to one near closure(Omega) yields
  lambda_epsilon(R^3)
       =k^2 integral_Omega S_U/sqrt(S_U+epsilon^2)
       <=k^2 integral_Omega rho.                           (9.2)

The zero extension rho is Lipschitz. In each smooth physical-wall
chart, |U| is bounded by a constant times the inward distance, and its
weak gradient in the shell is bounded by |grad U|; the zero trace
causes no first-derivative surface distribution. A finite chart cover,
together with interior smoothness, proves the assertion globally.
Also |rho_epsilon-rho|<=epsilon in the shell. Its gradient is
Re(conjugate(U)grad U)/sqrt(S_U+epsilon^2), bounded by |grad U|.
Off Z it tends to the gradient of rho. The accepted INTERIOR geometry
in fact184062570f94c998 gives zero volume of Z. Dominated convergence
therefore proves convergence of the zero extensions in H^1 and uniformly.
The negative term in (9.1) converges in L^1 to -k^2 rho.
Section 0.2 now applies, using (9.2), and proves the FULL-limit measure
  nu=Delta rho+k^2 rho dx>=0,
  nu(R^3)=k^2 integral_Omega rho.                          (9.3)
Boundary mass may appear in this limit although none occurred at
positive epsilon. The argument never cuts away a wall.

### 9.2 Exceptional interior sets and all regular interior sheets

On Omega minus Z, differentiation of rho gives
  Delta rho+k^2 rho=|J|^2/rho^3.                           (9.4)
This density is nonnegative and integrable on the entire open nonzero
set, since it is the restriction of the finite measure nu. Local
arguments theta of U give |J|^2/rho^3=rho|grad theta|^2.
No choice of theta on an entire component is required.

To control the leftover sets choose a nonnegative smooth cutoff eta_r
equal to one on B_r(x), supported in B_(2r)(x), with
|grad eta_r|<=C/r. The distribution formula (9.3) and positivity give
  nu(B_r(x))
    <=C ||grad rho||_(L-infinity(B_2r(x))) r^2
          +C k^2 ||rho||_(L-infinity(B_2r(x))) r^3.         (9.5)
The derivatives here belong to the zero extension. A uniform bound
C_0 r^2 holds for 0<r<=1. If a set has H^2 measure zero, covers by balls
with arbitrarily small sum of squared radii show that nu gives it zero
mass, by countable subadditivity and (9.5).

Set Z_bad=Z minus R. Fact184062570f94c998 gives H^2(Z_bad)=0 on every
compact interior exhaustion. Thus nu(Z_bad)=0. This is the only geometric
input imported from that fact. In particular its compact source-ball
bounds are not passed to the walls.

On an oriented sufficiently small R patch use smooth signed normal
distance t and surface coordinates s. U(s,0)=0 and
a_R(s)=partial_t U(s,0)!=0. The integral identity
  U(s,t)=t A(s,t), A(s,t)=integral_0^1 partial_t U(s,u t)du
gives a smooth nonvanishing A after shrinking the patch. Hence
rho=|t||A(s,t)|. Its derivatives on the two sides have normal limits
+|a_R| and -|a_R|. In a test integration by parts on t>delta and
t<-delta, the function-value terms cancel in the limit because rho=0
at t=0, and the normal-derivative terms add to 2|a_R| times the surface
test integral. The smooth collar Jacobian tends to the surface
Jacobian at t=0; no additional delta comes from its derivatives.
The remaining volume terms are exactly (9.4). This proves
  nu restricted to R=2|a_R| H^2 restricted to R.          (9.6)
The sign of the chosen normal changes a_R to -a_R and not its modulus.
A countable patch cover makes (9.6) global. Its weighted total area
is finite by (9.3). No bound on total unweighted area near a wall is
used, and R is allowed to be empty.

### 9.3 Both physical walls and a direct proof at wall-critical points

On a physical-wall patch with nonzero conormal, take inward shell
distance t>=0. The same integral identity gives U=t A(s,t) with
A(s,0) the inward derivative. Now rho=t|A| for t>=0 and zero for t<0.
The normal derivative has a ONE-sided jump |A(s,0)|. Integration
by parts as in 9.2 gives density |q| on Gamma_- and |r| on Gamma_+.
This uses absolute values, so the opposite shell normal at Gamma_-
has been respected rather than dropped.

It remains to exclude measure on the wall-critical set
  K_crit={x in Gamma_- union Gamma_+:grad U(x)=0}.
The tangential derivatives vanish on either wall, so this is precisely
the zero-conormal part of the two walls. K_crit is compact. Fix delta>0.
Uniform continuity of grad U on closure(Omega) gives a neighborhood
of K_crit in the closed shell with |grad U|<=delta. In sufficiently
small balls meeting K_crit the zero extension of rho consequently has
weak gradient bounded by delta. Such a ball is convex, and the
Lipschitz representative obeys rho(x)<=delta|x-x_0| if x_0 is a
critical wall point in the ball and the ball is slightly enlarged
within that neighborhood.

The two compact smooth walls have finitely many Lipschitz graph charts.
Partition their bounded coordinate regions into squares of side h;
there are at most C h^-2 squares. Keep only squares that meet K_crit
and center a ball of radius C_1 h at a critical point in each retained
square. These balls cover K_crit; their twice-enlarged balls remain in
the preceding small-gradient neighborhood when h is small enough.
For each ball, (9.5) and rho(x_0)=0 give
  nu(B_(C_1 h)(x_0))<=C_2 delta h^2+C_3 k^2 delta h^4.
Summing at most C h^-2 terms gives nu(K_crit)<=C_4 delta.
The constants depend only on the fixed wall charts, not delta.
Let delta tend to zero. This proves nu(K_crit)=0 directly.

There is no source-response parameter in this proof and no appeal to
a physical-wall exhaustion of fact1840. Together with 9.2 and the zero
measure outside closure(Omega), it yields the complete decomposition
  nu=1_(Omega minus Z)|J|^2/rho^3 dx
       +2|a_R|H^2 restricted to R
       +|q|dS restricted to Gamma_-+|r|dS restricted to Gamma_+. (9.7)


exec
/bin/bash -lc "sed -n '10,302p' ../fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
# Real boundary controls at an original nested matching pair

This is an intermediate real boundary-control proposition. It does not
assert exclusion of a fixed matching pair or general CB uniqueness.

Fix k>0 and d in S^2 before choosing the obstacles, and set
p(x)=exp(ik d dot x), with coefficient one. Let D_- and D_+ be nonempty
bounded open subsets of R^3 with complete one-sided embedded C-infinity
boundaries Gamma_- and Gamma_+. Each material, its entire boundary, and
its own exterior G_±=R^3 minus closure(D_±) are connected. Assume
closure(D_-) is compactly contained in D_+; these are the original CB
obstacles. Let U_±=p+s_± solve (Delta+k^2)U_±=0 in G_± and U_±=0 on
Gamma_±, with s_± outgoing. Suppose their complete complex far fields
agree at every theta in S^2 in the convention
s(R theta)=exp(ikR) F(theta)/(4 pi R)+O(R^-2).
Let U=U_-[p]. Thus U=0 on both complete walls and U=U_+[p] outside D_+.
Put Omega=D_+ minus closure(D_-), L=Delta+k^2, and

    q=partial_(nu_-)U on Gamma_-,    r=partial_(nu_+)U on Gamma_+,

where both normals point from the respective material into its own fluid.
Let G(z,x) be the outgoing Dirichlet Green function for G_-, normalized
by L_z G(z,x)=-delta_x, and set

    P(x,y)=partial_(nu_y)G(x,y),  x in Gamma_+, y in Gamma_-.

For every h in C-infinity(Gamma_-;R), let v_h be the unique outgoing
solution with Lv_h=0 in G_- and complete trace v_h=-h q on Gamma_-.
Define the real linear maps

    A h=Im(conjugate(r) v_h|Gamma_+),
    B(h,g)=v_h|Gamma_+ + g r,  g in C-infinity(Gamma_+;R).

All integrals below use the induced surface area measure. C-infinity
spaces have their usual Frechet topology. A complex L2 space used as a
target of a real operator has the real inner product
Re integral a conjugate(b); a product of real L2 spaces has the sum
inner product. A real distribution on a compact wall is a continuous
real linear functional on its real smooth functions. Complex
distributions and their conjugates are defined by complexification.

## Proposition

1. **Exact adjoints and ranges.** The trace is

       v_h(x)=-integral_(Gamma_-) h(y) q(y) P(x,y) dS_y.       (1)

   Consequently A has a smooth real kernel and extends compactly from
   real L2(Gamma_-) to real L2(Gamma_+). The integral in (1), evaluated
   away from Gamma_-, extends the cross-wall trace to real L2 h.
   Multiplication g->g r is bounded on L2, so B extends boundedly as

       B:L2(Gamma_-;R) x L2(Gamma_+;R) -> L2(Gamma_+;C),

   with its target regarded as real. Compactness of B is not asserted.
   For real f in L2(Gamma_+), put

       W_f(z)=integral_(Gamma_+) G(z,x) f(x) conjugate(r(x)) dS_x.

   Its real L2 adjoint is

       A* f=-Im(q partial_(nu_-)W_f).                         (2)

   For complex lambda in L2(Gamma_+), put
   Z_lambda(z)=integral G(z,x) conjugate(lambda(x)) dS_x.
   Then the real Hilbert adjoint on the just specified product domain is

       B*lambda=(-Re(q partial_(nu_-)Z_lambda),
                         Re(r conjugate(lambda))).          (3)

   The L2 closures of the ranges are exactly the orthogonal complements
   of these kernels; the smooth ranges have the same L2 closures as
   the extended L2 ranges. For C-infinity range closure the same
   formulas hold with distributional transposes and all real/complex
   distributions on Gamma_+ as the dual variables. In this assertion
   W_f and Z_lambda near Gamma_- are distributional pairings with the
   smooth, separated Green kernel; Re and Im of distributions and
   multiplication by smooth q,r are taken distributionally. No trace
   on Gamma_+ or finite-energy potential is claimed for an arbitrary
   distributional multiplier. On the open set r!=0, the second
   equation in (3) locally means lambda=i r f with f real. If lambda=i r f
   holds globally with real f in the stated scalar domain, then
   B*(i r f)=(A*f,0). A local quotient need not extend in that domain;
   in particular a quotient of an L2 lambda need not be in L2 near a
   zero of r. No critical-zero distribution is deleted, and no local
   parametrization is substituted for the full adjoint (3). These
   closure statements do not assert exact solvability.

2. **The full smooth matching domain.** B(h,g)=0 is equivalent to equality
   of the complete first shape derivatives of the two far fields, with
   the original k,d and coefficient-one p fixed. It does not assert an
   equal-data path. Precisely, for real compactly supported smooth
   ambient vector fields V_- and V_+ whose normal components on the
   respective walls are h and g, let D_j(t)=(Id+t V_j)(D_j) for small
   real t. Each full complex FF4 far field is differentiable at t=0
   uniformly in observation direction, its derivative depends only on
   that normal component, and the stated equality concerns these two
   derivatives at zero. The set r!=0 is dense in Gamma_+.
   A given real smooth h admits a real smooth g with B(h,g)=0 if and only
   if A h=0 and the real function

       g=-Re(conjugate(r)v_h)/|r|^2 on {r!=0}                (4)

   has a smooth extension to the whole Gamma_+. That extension is unique
   and the equality B(h,g)=0 holds also at every zero of r. In particular
   v_h=0 is necessary at these zeros; it alone does not certify (4).
   The graph ker B in the product C-infinity spaces is closed. No
   closedness of its projection to h, or of the smooth module
   r C-infinity(Gamma_+;R), is asserted.

   Under the additional explicit hypothesis that every zero of r is
   transverse as a map Gamma_+->C=R^2, A h=0 is sufficient for smooth
   matching. In that case the matching domain is exactly ker A. No
   transversality of the actual r is assumed in the general assertion.

3. **A forced physical annihilator and the retained translations.** One has

       W_1=conjugate(U) in Omega,       W_1=0 outside closure(D_+),
       A*1=0,                          B*(i r)=0,
       integral_(Gamma_+) conjugate(r) v_h
                      =-integral_(Gamma_-) h |q|^2 in R.      (5)

   Thus range(A) is contained in the mean-zero real functions. Every
   pair in ker B obeys

       integral_(Gamma_+) g |r|^2=integral_(Gamma_-) h |q|^2.  (6)

   For each constant real b in R^3, the pair
   (h,g)=(b dot nu_-,b dot nu_+) belongs to ker B, including at zeros of r.
   Its field is v_h=ik(d dot b)U-b dot grad U. This is the derivative of
   common translations, whose common far field changes by the factor
   exp(ik t(d-theta) dot b). Equality, rather than the common datum, is
   preserved. In particular

       integral_(Gamma_+) nu_+ |r|^2
                      =integral_(Gamma_-) nu_- |q|^2.         (7)

   Axial rotations are retained as well. For every real skew-symmetric
   3 by 3 matrix K with Kd=0, put R_t=exp(tK). The normal velocities
   h=(Kx) dot nu_- and g=(Kx) dot nu_+ belong to ker B and have
   field v_h=-(Kx) dot grad U. The common far field of the rotated
   pair R_t D_-,R_t D_+ is F(R_t^{-1}theta). This preserves equality
   of the two data. These rotations and translations are not asserted
   to exhaust ker B, nor to give independent nonzero normal velocities
   when a geometry has a stabilizer.

4. **An actual source-sensitive rank statement.** For any nonempty open
   patch Sigma of the complete Gamma_-, the real map

       h in C_c-infinity(Sigma;R) -> F_(v_h)(-d)
                          =-integral_Sigma h q^2             (8)

   is onto C. Here F_(v_h) is the FF4 far field of the mathematical
   shape derivative v_h, not an added measurement. There are two fixed
   real smooth controls h_1,h_2 supported in Sigma such that

       J(x)=Im(v_(h_1)(x) conjugate(v_(h_2)(x)))

   is a nonzero real analytic function on G_-. Therefore point evaluation
   h->v_h(x) has real rank two on an open dense subset of G_-, and its
   exceptional set is contained in the proper real analytic zero set of J.
   At every point of G_- this evaluation has rank at least one.
   This does NOT show that Gamma_+ meets the rank-two subset. For the FULL
   control space C-infinity(Gamma_-;R), at a regular outer point r(x)!=0,
   rank one means precisely range={real multiples
   of r(x)}, since common translations supply a nonzero such value.
   At r(x)=0, A h(x)=0 for all h, although some real h has v_h(x)!=0.

   More precisely, the patch/backscatter, generic-fluid and
   rank-at-least-one statements also hold with D_- replaced by any
   nonempty bounded open D in R^3 with complete one-sided embedded
   C-infinity boundary Gamma and connected exterior
   G=R^3 minus closure(D). Fix the same arbitrary k>0,d in S^2 and
   coefficient-one p; let U=p+s be its complete sound-soft outgoing
   response, q=partial_nu U, and v_h the outgoing field with trace
   -h q, where nu points out of D. For every nonempty open
   Sigma subset Gamma, real controls in C_c-infinity(Sigma) satisfy
   (8) and the two ensuing fluid-rank conclusions on G. This assertion
   requires no nested pair, no matching far fields, and no connectedness
   of the material or of its boundary beyond the stated connected
   exterior. It asserts none of the cross-wall conclusions without
   their pair hypotheses.

5. **The exact radiation pairing left by the adjoint.** Put
   w_f=W_f|Gamma_+ and let mathcal F_f be the FF4 far field of W_f. For
   all real f in L2(Gamma_+),

       (k/(16 pi^2)) ||mathcal F_f||_(L2(S^2))^2
                    =Im integral_(Gamma_+) f r w_f,          (9)
       mathcal F_f(-d)=0.                                   (10)

   Also integral r w_f=integral conjugate(r) w_f=0, both over Gamma_+.
   Thus the weighted pairing in (9), unlike these unweighted pairings,
   is the first unresolved physical quantity for an adjoint annihilator.
   Adding a real constant to f changes neither A*f nor mathcal F_f,
   w_f, or the pairing in (9).

   W_f has zero inner trace and satisfies
   L W_f=-f conjugate(r) delta_(Gamma_+) in G_-; its outer normal jump
   (exterior derivative minus shell derivative) is -f conjugate(r).
   Formula (10) uses only the specified incident plane and its outgoing
   Green reciprocity. It is a single angular zero, not zero far field.

   Here is the full finite-dimensional part of this obstruction. Let
   E_R={e in H_0^1(Omega;R): Le=0}, m=dim_R E_R, and E_C its complexification.
   For e in E_C put q_e=partial_(nu_-)e and r_e=partial_(nu_+)e. Define

       K_0={f in ker A*: mathcal F_f=0},
       Z_r={f in L2(Gamma_+;R): f conjugate(r)=0 a.e.},
       E_U={e in E_C: r_e=f conjugate(r) for some real L2 f,
                                   Im(q q_e)=0 on Gamma_-}.

   Then f -> W_f|Omega induces a real linear isomorphism

       K_0/Z_r  -> E_U,               dim_R E_U <= m-1.       (11)

   The entire eigenspace E_C is retained. With smooth f, division at
   zeros of r must be smooth in the condition r_e=f conjugate(r), and
   Z_r contains no nonzero smooth function. The mode f=1 corresponds
   to e=conjugate(U)|Omega. Thus the nonradiating annihilators are
   explicitly classified, whereas possible radiating annihilators are
   measured by the nonnegative expression in (9).

   The corresponding FULL operator statement requires no division by r.
   For complex lambda in L2, write z_lambda=Z_lambda|Gamma_+ and
   mathcal Z_lambda for its FF4 far field. Then

       k||mathcal Z_lambda||^2/(16pi^2)
                    =Im integral_(Gamma_+) lambda z_lambda,
       mathcal Z_lambda(-d)=0.                               (18)

   Put

       E_B={e in E_C: Re(q q_e)=0 on Gamma_-,
                            Re(r r_e)=0 on Gamma_+}.

   The nonradiating part of ker B* is real-linearly isomorphic to E_B
   by lambda->Z_lambda|Omega, with inverse lambda=conjugate(r_e).
   In particular its real dimension is at most m-1, with no zero-density
   quotient and no restriction at the zeros of r. Its mode lambda=i r
   corresponds to e=-i conjugate(U). This is an L2 statement; the
   distributional range criterion in part 1 remains in full force.

   The strict deficit in both bounds uses the actual plane: r cannot
   have constant complex phase on an open nonzero outer-wall patch.
   In the explicitly conditional case m=2, the nonradiating kernel of
   B* is exactly R(i r), and K_0/Z_r is exactly the constant mode. No
   multiplicity-two hypothesis is imposed in the general proposition.

6. **The first possible collar defect.** Let Z be any smooth Helmholtz
   field in an exterior collar of Gamma_-, zero on that wall, and put
   s=partial_(nu_-)Z. In Fermi coordinates z=y+t nu_-(y), suppose
   Im(c q s)=0 on a wall patch for a fixed nonzero c in C. Then

       Im(c U(y+t nu_-) Z(y+t nu_-))
           =(t^4/3) Im(c grad_Gamma q dot grad_Gamma s)+O(t^5). (12)

   The coefficient is the first possible nonzero defect, not a claim
   that it never vanishes. In particular for Z=W_f and A*f=0, on each
   open patch q!=0 one can write s=mu conjugate(q) with mu real smooth,
   and the coefficient is

       (1/3) j_q dot grad_Gamma mu,
       j_q=Im(conjugate(q) grad_Gamma q).                     (13)

   If such a real smooth mu exists over the whole closed inner wall,
   its integrated coefficient is

       -(1/3) integral_(Gamma_-) mu div_Gamma j_q.            (14)

   No such global division by q is assumed in (2) or (11).

## Exact scope and the next question

The proposition retains the actual fixed plane, outgoing inverse, both
original complete walls, every shell mode, all critical zeros, and the
full real control domain. It gives a forced cokernel mode and genuine
rank two at backscatter and at generic fluid points. It does not prove
rank two on the complete outer wall or density of range(A) in mean-zero
functions. A hypothetical isolated matching pair remains compatible
with every asserted conclusion.

The precise next source-sensitive question for the FULL L2 adjoint is
whether B*lambda=0 forces the radiation pairing in (18) to vanish.
Its scalar restriction lambda=i r f is whether A*f=0 forces (9) to
vanish. A positive answer to the full question would give codimension
at most m-1 for the closure of range(B); the scalar answer gives the
finite-dimensional statement modulo Z_r in (11). Neither would be a
fixed-pair exclusion. The present proof establishes neither implication
nor an alternative fixed-pair consumer. No same-data path is inferred
from finite fibers or derivatives.


exec
/bin/bash -lc "sed -n '10,183p' ../fact_graph/facts/2abf707933a28273.md
sed -n '727,869p' ../fact_graph/facts/2abf707933a28273.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
Fix k>0 and d in the unit sphere S², before choosing the obstacles, and put
p(x)=exp(ik d·x). Let D₋ and D₊ be an original legal strictly nested CB pair:
each is a nonempty bounded open subset of R³ with smooth complete embedded
one-sided boundary Γ₋ or Γ₊; material, complete boundary, and own exterior
are connected; and closure(D₋) is compactly contained in D₊. No assumption is
made on a real-frequency interior eigenvalue or its multiplicity. Choose a
ball B_R centered at the origin with closure(D₊) compactly contained in B_R.
Translation of the center is unnecessary.

All angular integrals use ordinary surface area. All Hilbert inner products
are linear in their first slot. For each sign j, put
X_j=H^{-1/2}(Γ_j), Y_j=H^{1/2}(Γ_j), with sesquilinear dual pairing
⟨q,f⟩_j, linear in q, extending ∫Γ_j q conjugate(f).

Let Λ_j:X_j→Y_j be the real-frequency boundary single-layer operator with
kernel Φ_k(x-y)=exp(ik|x-y|)/(4π|x-y|). Its dual adjoint Λ_j^†:X_j→Y_j is
characterized by

    ⟨q,Λ_j r⟩_j = conjugate(⟨r,Λ_j^† q⟩_j).

Let Λ_{j,i} be the analogous operator with kernel exp(-|x-y|)/(4π|x-y|).
Let G_j:Y_j→L²(S²) send an exterior Dirichlet datum f to the FF4 far field
of its unique radiating solution w, namely

    w(rθ)=exp(ikr) (G_j f)(θ)/(4πr)+O(r^{-2}).

Define G_j^†:L²(S²)→X_j by

    ⟨G_j^† g,f⟩_j=(g,G_j f)_{L²(S²)}.

For θ∈S² let s_j(·;θ) be the radiating exterior Helmholtz solution
with boundary value −exp(ik x·θ) on Γ_j, and let F_j(·;θ,k) be its
FF4 far field. The far-field operator is
F_j g(ξ)=∫S² F_j(ξ;θ,k)g(θ)dθ. Define
H_j g=(∫S² exp(ik x·θ)g(θ)dθ)|Γ_j.

For f in Y₋, let w_f be its radiating exterior Dirichlet solution outside D₋,
and set P f=w_f|Γ₊. Thus P:Y₋→Y₊. Its dual adjoint P^†:X₊→X₋ is defined by
⟨P^†q,f⟩₋=⟨q,Pf⟩₊. The positive gap between the two original walls is used
in this definition and in its compactness; neither wall is replaced.

Set J=Λ_{+,i}, and give X=X₊ the Hilbert inner product

    (q,r)_J=⟨q,Jr⟩₊.

The positivity and coercivity of J make this an equivalent Hilbert norm;
J:X→Y₊ is an isomorphism. This imaginary-frequency map is the only layer
operator inverted below. Write * for ordinary Hilbert adjoints in this
normalized space and angular L², and define

    T=G₊J : X→L²(S²),                A₊=J^{-1}Λ₊^† : X→X,
    B=J^{-1}(Λ₊^†-PΛ₋^†P^†) : X→X,
    Δ=F₋-F₊,                         α=k/(8π²),
    S_j=I+iα F_j,                     C=S₊*Δ,
    B_c=B+iα A₊*T*T B,
    Q_b=(B+B*)/2,                     Q_c=(B_c+B_c*)/2.

Here S_j is the scattering operator, not a single-layer operator. Every
occurrence of T*, A₊*, B*, and B_c* uses the specified J inner product.

Fix any c with 0<c<1. For a=b,c, let E_a be the sum of all eigenspaces of
the bounded self-adjoint operator Q_a with eigenvalue strictly below c,
and let V_a=T E_a⊂L²(S²). The proof shows these spaces are finite dimensional.
Choose a J-orthonormal eigenbasis e_{a,1},...,e_{a,m_a} for E_a, with
eigenvalues λ_{a,l}<c, and put v_{a,l}=T e_{a,l}. The v_{a,l} need not be
orthonormal in angular L². In particular E_a includes the entire kernel
of Q_a, as well as its negative and sufficiently small positive eigenspaces.

Put A=Re C. Let V_ang be the angular span of all negative-eigenvalue
eigenvectors of the compact self-adjoint operator A. This is a different
construction from V_b and V_c.

Finally, define H_R:L²(S²)→H¹(B_R) and H_{R,0}:L²(S²)→L²(B_R) by
H_R g(x)=H_{R,0}g(x)=∫S² exp(ikx·θ)g(θ)dθ, with the indicated different
target norms. Here (h,z)_{H¹(B_R)}=∫_{B_R}(h conjugate(z)+∇h·∇conjugate(z))dx,
so the H¹ norm dominates the L² norm with constant one. The symbol δ_d means evaluation at d in the distributional
extension of smooth-kernel operators; it is never treated as an L² vector.
Write q_d=T*δ_d for the extension constructed in the proof, independently
of whether the two columns agree. Assertion 2 identifies it as W*p.

## Proposition

For every pair and every c specified above, the following assertions hold.

1. The actual operator differences factor as

       Δ=T B T*,              C=T B_c T*,

   and Q_b=I+K_b, Q_c=I+K_c with compact self-adjoint K_b,K_c on X.
   T is compact and injective. For A_b=Re Δ and A_c=Re C,

       (A_a g,g) ≥ c||T*g||_J²
          - Σ_{l=1}^{m_a}(c-λ_{a,l}) |(g,v_{a,l})|².                 (1)

   Thus the estimate is coercive on V_a^⊥. No real-frequency layer
   inverse or removal of a real-frequency kernel is used.

2. There is an explicitly constructed bounded operator W:X→L²(B_R),
   supported in an annulus outside closure(D₊), such that

       T=H_{R,0}* W,            T*=W* H_{R,0}.                       (2)

   Consequently V_b,V_c, and V_ang are contained in range(H_R*) and
   consist of smooth angular functions. For any finite-dimensional
   V⊂L²(S²), the exact closure criterion is

       p ∈ closure_{H¹(B_R)} H_R(V^⊥)
       ⇔ v(d)=0 for every v∈V∩range(H_R*).                           (3)

   Point evaluation in (3) refers to the smooth representative supplied
   by range(H_R*). For any of the three actual spaces above, the
   intersection in (3) is the whole space. If this condition holds,
   approximating densities can be chosen with integral exactly one.
   No bound or unit normalization of their L² norms is asserted.

3. Suppose the prescribed columns agree: Δδ_d=0. Put

       q_d=T*δ_d=W*p ∈ X.

   Then

       Λ₊^†q_d=p|Γ₊,       q_d≠0,
       Bq_d=0,             B_cq_d=B_c*q_d=Q_cq_d=0.                 (4)

   In particular q_d belongs to E_c. The angular function v_d=Tq_d
   belongs to V_c and satisfies

       v_d(d)=||q_d||_J²>0.                                        (5)

   It is a concrete obstruction to source-preserving approximation:

       inf_{g∈V_c^⊥} ||p-H_Rg||_{H¹(B_R)}
           ≥ ||q_d||_J² / ||Wq_d||_{L²(B_R)} > 0.                   (6)

   For the bare comparison, e_b=projection_{E_b}q_d is nonzero and
   v_b=T e_b has v_b(d)=||e_b||_J²>0; the analogous lower bound holds
   with e_b in place of q_d and numerator ||e_b||_J². Thus switching
   back to the bare strict-coercivity estimate does not restore the
   prescribed source.

   This failure is not an artifact of an overlarge choice T E_a: for
   any finite-dimensional V supporting a lower bound
   (A_a g,g)≥c₀||T*g||_J² on V^⊥ with c₀>0, the matching hypothesis
   implies p∉closure_{H¹}H_R(V^⊥).

4. Under the same matching hypothesis, every member of V_ang vanishes
   at d. There are therefore mass-one densities g_n∈V_ang^⊥ with
   H_Rg_n→p in H¹(B_R). They satisfy

       T*g_n→q_d≠0,          (A g_n,g_n)→0.                         (7)

   On V_ang^⊥ the form of A is nonnegative. It cannot satisfy a positive
   lower bound c₀||T*g||_J² there for any c₀>0 in the matching case.
   In particular V_c is not contained in V_ang under that hypothesis:
   (5) separates the two spaces. All kernels are still present.

5. Source restrictions supplied by (1) can be stated without a closure
   shorthand. In particular, if v_{b,l}(d)=0 for all l, then

       Re(F₋(d;d,k)-F₊(d;d,k)) ≥ c||q_d||_J²>0.                    (8)

   Hence such a pair is distinguished by the prescribed wave. The
   corresponding condition for V_c also excludes equal columns.
   These are explicitly scoped spectral-evaluation conditions on the
   actual pair. No assertion is made that general CB geometry forces
   either condition.

The proposition limits this specific finite-codimension transfer: strict
coercivity blocks the hypothetical matching source, while the weaker
nonnegative angular estimate admits it with a surviving zero mode. It
neither realizes a matching pair nor rules out a different source-sensitive
estimate. The general uniqueness target remains unresolved.

## A. Exact additional primary source and exterior continuity

Source CWGLS2012: Simon N. Chandler-Wilde, Ivan G. Graham, Stephen Langdon,
and Euan A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037. The inspected original is the full published
author/repository PDF archived as
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf, with its
existing text extraction. The author-hosted original is
https://people.bath.ac.uk/eas25/acta_numerica_final.pdf.
The archived copy includes a repository cover: printed page p is its
one-based PDF page p−87.

Here are the precise imported specializations, with their definitions and
locations. In this paragraph only, let O be a bounded Lipschitz open set
with connected exterior, Γ=∂O, and let n point out of O. Let
S_k q(x)=∫Γ Φ_k(x−y)q(y)dS_y and
D_k f(x)=∫Γ ∂_{n(y)}Φ_k(x−y)f(y)dS_y be the volume single- and
double-layer potentials. They are distinct from the scattering operators
S_j in the proposition. Their kernel is Φ_k=e^{ik|x−y|}/(4π|x−y|).

1. Theorem 2.10, printed p.106, together with the exterior problem (2.12)
   on p.105: for every k>0 and f∈H^{1/2}(Γ), there is a unique radiating
   Helmholtz solution w_f∈H¹ locally up to the full exterior boundary,
   smooth in the open exterior, with trace f. Its normal trace is defined
   by the weak Green formula described below. The existence proof refers
   forward to Corollary 2.28; that corollary and the proof of Theorem 2.27
   were inspected on pp.126–127. They use a combined-potential argument,
   with no exclusion of interior Dirichlet eigenvalues.
2. Theorem 2.31, printed p.129, gives a bounded exterior Dirichlet-to-Neumann
   map N_ext:H^{1/2}(Γ)→H^{-1/2}(Γ), N_ext f=∂_n w_f. Its definition and
   derivation are on pp.128–129, equations (2.84)–(2.85). The proof uses
   combined-potential invertibility from Theorem 2.27, not invertibility
   of the real single-layer boundary operator. The boundedness assertion
   holds for every real k>0.
3. Theorem 2.21 and equation (2.48), printed p.117, give
   w_f=D_k f−S_k N_ext f in the exterior. The surrounding proof derives
   it from Green representation on a truncated exterior and the radiation
   condition. Theorem 2.15, printed p.110, at s=0 states the bounded maps
   χS_k:H^{-1/2}(Γ)→H¹(R³) and
   χD_k:H^{1/2}(Γ)→H¹(O) and H¹(R³\closure(O)), for a smooth compact
   cutoff χ equal to one near closure(O). Consequently for every bounded
   truncation K of the exterior, with its boundary collar included,

       ||w_f||_{H¹(K)} ≤ C_K ||f||_{H^{1/2}(Γ)}.

   This last inequality is a consequence of the displayed representation
   and the two bounded potential maps, not a quotation of an unstated
   clause of AG2020 Lemma 2.1. It supplies all exterior continuous dependence
   used in proof §§1,2,5,9 and avoids needing to assert closure of a
   radiation-condition graph without specifying its topology.
4. On sets a positive distance from Γ the differentiated potential kernels
   are smooth, with uniformly bounded Sobolev norms as functions of y.
   Differentiation of the duality integrals therefore gives bounded maps
   f↦w_f into every fixed C^m norm on such sets. In particular P is
   bounded into H^s(Γ₊) for every fixed s. Compactness into H^{1/2}(Γ₊)
   follows from the Sobolev compact embedding explicitly recalled in CWGLS Theorem 2.27's proof, p.126,
   for H^t(Γ)→H^r(Γ), −1≤r<t≤1; taking t=1,r=1/2 is sufficient.
5. Lemmas 2.5–2.8, printed pp.105–106, state the radiating far-field
   expansion and Rellich's zero-flux/zero-far-field uniqueness on the
   connected exterior. An entire radiating homogeneous Helmholtz solution
   is zero: its interior Green identity on a ball makes the imaginary
   outgoing flux zero, Lemma 2.8 makes it zero outside the ball, and
   interior continuation makes it zero everywhere. Interior analyticity
   and continuation are explicitly used in the proof of Theorem 2.4,
   p.104. Only the connected-domain conclusion is used here. The far-field
   normalization in CWGLS is e^{ikr}/r; thus its far field equals our
   FF4 far field divided by 4π. Vanishing is invariant under that factor.

Every geometry used here is a full original smooth bounded obstacle with
connected exterior. The exterior estimates do not require a nontrapping,
star-shaped, simply connected, or nonresonant interior. They are estimates
at the fixed k, with constants allowed to depend on that k and the domain.
The source refers to McLean, Costabel, and Colton–Kress for some foundational
potential and trace theorems. Their uninspected book/paper proofs are not
claimed as directly read; the exact published statements actually used
above were read in CWGLS itself.

## B. Trace, duality, weak normal traces, and local regularity

CWGLS Appendix A.4, printed p.279, equation (A.24) and the paragraphs
following it: on a Lipschitz boundary Γ, H^{-s}(Γ) realizes the continuous
sesquilinear dual of H^s(Γ), |s|≤1, via the extension of
∫Γ q conjugate(f). The map γ:H¹(O)→H^{1/2}(Γ) is bounded and has a
bounded linear right inverse L:H^{1/2}(Γ)→H¹(O). These are exactly the
spaces and the linear-first pairing used in the statement. Norms from
different local charts are equivalent; equality of such auxiliary norms
is never used. The H¹(B_R) norm for the numerical lower bound (6) is
the specified usual norm, so ||h||_{L²}≤||h||_{H¹} has constant one.

CWGLS Appendix A.4, printed pp.280–281, (A.27)–(A.29): if u∈H¹(O)
and Δu∈L²(O), the weak normal trace is in H^{-1/2}(Γ) and is defined by

    ⟨∂_n u,φ⟩ = ∫_O [∇u·∇conjugate(Lφ)+(Δu)conjugate(Lφ)] dx.

The value is independent of L because two lifts differ by an H¹_0
function, which may be approximated by compactly supported smooth tests.
Cauchy–Schwarz gives

    ||∂_n u||_{H^{-1/2}} ≤ C (||u||_{H¹}+||Δu||_{L²}).

For Δu=−k²u this proves the normal-trace continuity in §9. The same
trace and lift statements apply to bounded collars of either side of
each smooth original wall. No cross-wall H² extension is inferred.

For interior regularity the needed constant-coefficient conclusion can
be derived directly. If z∈H¹(O) and (Δ+k²)z=0, choose χ∈C_c^∞(O).
As an identity on R³ after extension by zero,

    (1−Δ)(χz)=(1+k²)χz−2∇χ·∇z−(Δχ)z.

The right side is in L² and has norm at most C||z||_{H¹(O)}. The Fourier
multiplier (1+|ξ|²)^{-1} shows χz∈H². Repeating on successively smaller
cutoff supports proves ||z||_{H^m(K)}≤C_{m,K,O}||z||_{H¹(O)} for every
integer m and compactly contained smooth subdomain K. The elementary
Fourier Cauchy–Schwarz estimate

    ||∂^β h||_∞ ≤ C ||h||_{H^s(R³)},    s>|β|+3/2,

follows since ∫ |ξ|^{2|β|}(1+|ξ|²)^{-s}dξ<∞. Thus each fixed derivative
and, in particular, the value z(0) are continuously controlled on inner
subdomains. This proves the mass normalization step of §6 and incident
field convergence of §9 without assuming H¹ embeds into pointwise
continuous functions for arbitrary fields.

For the ancillary assertion about higher boundary norms in §9, the
consulted author source is John K. Hunter, *Notes on Partial Differential
Equations*, Chapter 4, §4.12, Theorems 4.30–4.31, printed pp.114–116,
https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf. The required
specialization is: on a bounded C^{m+2} domain, a zero-Dirichlet weak
solution of −Δz=f∈H^m is in H^{m+2}, with norm bounded by
C(||f||_{H^m}+||z||_{L²}). All m are nonnegative integers. Localize an
exterior difference on a bounded smooth truncation, subtract its smooth
incident lift near the obstacle and a smooth lift near the artificial
sphere, and apply this estimate successively to f=k²z plus the smooth
lift/cutoff terms. Interior estimates control the artificial-sphere data.
No inverse of −Δ−k² is invoked. The source's lower-order estimate and
proof and its higher-order statement were inspected online; its deeper
textbook proof reference was not independently read. No local full-PDF
archive of this Hunter chapter is claimed. The quantitative conclusion
needed for (1)–(8) already follows from the preceding explicit interior
and weak-trace arguments.


exec
/bin/bash -lc "sed -n '332,478p' ../fact_graph/facts/ccec61f8b1a236b2.md
sed -n '558,634p' ../fact_graph/facts/ccec61f8b1a236b2.md
sed -n '761,799p' ../fact_graph/facts/ccec61f8b1a236b2.md
sed -n '843,874p' ../fact_graph/facts/ccec61f8b1a236b2.md
sed -n '971,1012p' ../fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
### 0.1 Trace, lifting, weak Green formula, and compactness

Source CWGLS2012 is S. N. Chandler-Wilde, I. G. Graham, S. Langdon, and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89--305,
DOI 10.1017/S0962492912000037. The actual carrying original is the
published author/repository PDF at
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf
(also archived in the project). Its definition of a Lipschitz open set
is Appendix A.2, pp.273--274; unlike its word "domain", that phrase does
not require connectedness. The normal points from the bounded material
into its complement.

The used trace statement is in Appendix A.4, p.279, following (A.24):
on a Lipschitz open set O, the map gamma:H^1(O)->H^{1/2}(boundary O)
is bounded and has a bounded linear right inverse. The kernel of gamma
is H_0^1(O), the closure of compactly supported smooth functions, as
stated on p.280 before (A.27). Equation (A.24), p.279, identifies
H^{-1/2} with the continuous anti-dual of H^{1/2} using the extension
of integral a conjugate(b). Thus for a smooth interior surface Sigma
and sigma in L2(Sigma),

    |integral_Sigma sigma conjugate(gamma z)|
          <= C ||sigma||_L2 ||z||_H1.

The trace on such an interior surface is obtained on either side in a
smooth bounded collar. The two traces agree for a single H^1 function.
Consequently every surface forcing used here is an H^1 dual functional.
We do not make that assertion for arbitrary distributions.

CWGLS2012 (A.27)--(A.29), pp.280--281, gives the used weak normal trace:
if z in H^1(O) and Delta z in L2(O), then partial_n z in H^{-1/2}
is determined by

    <partial_n z,phi> = integral_O
              [grad z dot grad conjugate(L phi)+(Delta z)conjugate(L phi)],

where L is a bounded trace lift. It obeys the bound
C(||z||_H1+||Delta z||_L2), and replacing L phi by any H^1 function with
trace phi gives the same value. These statements apply to the shell,
each truncated exterior, and separate collars. No regularity through a
surface source is inferred. The source's own references to McLean are
not claimed as separately inspected book passages. The introductory
line on p.280 literally prints the inconsistent equality H^2(D)=W_2^1(D);
this was checked in the rendered original, not silently corrected OCR.
Our space is explicitly {z in H^1(O): Delta z in L2(O)}. The displayed
normal-trace formula proves the claimed mapping on that space directly:
two lifts differ by an H_0^1 function, on which the weak equation and
density give zero difference; Cauchy--Schwarz and the bounded lift give
the stated norm estimate. Nothing relies on the misprinted exponent.

For compactness, the exact used theorem is John K. Hunter, *Notes on
Partial Differential Equations*, author's revision 18 June 2014,
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf,
Theorem 3.45 and proof, pp.73--74, and Theorem 3.49(1), p.76.
Specialized to n=3,p=q=2, these give compact H_0^1(O)->L2(O) for
bounded open O, and compact H^1(O)->L2(O) when O is bounded with C^1
boundary. Section 3.11, p.75, explains the finite-chart extension.
These hypotheses hold for the shell and the enclosing truncation.
The theorem is used componentwise for complex functions. The compact
surface embeddings H^t(Sigma)->H^s(Sigma), -1<=s<t<=1, are explicitly
stated and used in CWGLS2012, proof of Theorem 2.27, p.126.

For clarity, the smooth-domain trace construction can also be seen
directly in a flat chart. Put a=(1+|xi|^2)^{1/2}. For a compactly supported
smooth function on t>=0, integration of the derivative of its squared
tangential Fourier transform gives

    a |u_hat(xi,0)|^2 <= integral_0^infinity
                           (|partial_t u_hat|^2+a^2|u_hat|^2)dt.

Integration in xi proves the trace estimate. Conversely
u_hat(xi,t)=exp(-at)g_hat(xi) has that H^1 energy exactly
integral a|g_hat|^2 dxi. Multiplying by cutoffs and summing in smooth
boundary charts gives the bounded lift. The chart definitions of the
fractional norms and duality are precisely those in CWGLS2012 (A.23)--(A.24).
Smooth prescribed data have a smooth lift by constant normal extension
times a collar cutoff. These lifts do not require solving Helmholtz.

### 0.2 Boundary regularity and distributional continuation

Hunter's original Chapter 4 was opened at equations (4.34)--(4.37),
pp.110--111, the difference-quotient proof of Theorem 4.27, pp.112--114,
and Theorems 4.30--4.31 with their preceding change-of-variables argument
and proof, pp.114--116. The precise used boundary assertion is this:
for a bounded C^{j+2} open set O, a real symmetric uniformly positive
matrix a with C^{j+1} coefficients, F in H^j(O), and
z in H_0^1(O) satisfying -div(a grad z)=F weakly, one has

    z in H^{j+2}(O),
    ||z||_{H^{j+2}} <= C (||F||_{H^j}+||z||_L2),  j=0,1,2,... .

The source's j=0 proof estimates tangential difference quotients first;
uniform positivity of the normal coefficient then recovers the second
normal derivative from the equation. Its higher-order statement follows
by iteration. We apply the real theorem separately to real and imaginary
parts. For a fixed Helmholtz field the leading matrix is the identity,
and F=k^2 z; bootstrapping gives every finite order. For the pulled-back
equation the leading matrix is real, smooth and uniformly positive for
small real t. The mass term k^2 n_t z is put on the right-hand side.

Here is the actual localization, so this theorem is never applied to a
nonzero artificial boundary trace. Near a physical wall subtract its
smooth collar lift and multiply by a cutoff that is one near that wall
and vanishes near an enclosing sphere lying in the fluid. The resulting
function has zero trace on every boundary of the bounded truncation.
The cutoff commutators are supported away from the physical wall, where
interior regularity supplies all required orders. Apply the theorem at
j=0 and then at successive j. For shell eigenfunctions no lift is needed:
their full Dirichlet trace is zero. Resonance affects solvability, not
these a priori regularity estimates; no eigenfield is projected out.

The distributional regularity used for zero extension can be proved in
the needed constant-coefficient case. A compactly supported distribution
has finite order, so testing it on exponentials shows that its Fourier
transform grows at most polynomially. It therefore belongs to H^{-N}
for some integer N. The Fourier transform is an L2 isomorphism with the Parseval identity
of Hunter Theorem 5.71, p.171 (normalization constants can be absorbed
in the Sobolev norm). The Fourier definition, including negative
orders, is Hunter, Section 5.C, Definition 5.74 and discussion,
pp.172--173.
If (Delta+k^2)z=0 distributionally, then for a compact interior cutoff chi,

    (1-Delta)(chi z)=(1+k^2)chi z
                         -2 grad chi dot grad z-(Delta chi)z.

When z is locally H^s on a slightly larger set, the right side is
H^{s-1}; multiplication in Fourier space by (1+|xi|^2)^{-1} puts chi z
in H^{s+1}. Repeating on nested cutoffs starts at s=-N and proves every
finite Sobolev order. For s>|alpha|+n/2, the integrability of
|xi|^{2|alpha|}(1+|xi|^2)^{-s} and Fourier Cauchy--Schwarz bound
the sup norm of partial^alpha z. Thus z is smooth. The same argument
starting at H^1 gives bounded higher interior norms on smaller sets.

For analyticity the exact imported statement is Hunter Theorem 2.10,
pp.24--25: a C^2 harmonic function on an open subset of R^n is real
analytic. Its factorial derivative estimate and Taylor-remainder proof
were read, together with Corollary 2.11 and its connectedness proof,
p.25. Apply this to exp(kt)z(x) on a product with an interval in R^4;
its four-dimensional Laplacian is zero. Real and imaginary parts are
treated separately. An analytic function vanishing on an open set is
zero on its connected domain, by the open-and-closed set of points with
zero full jet. Hence a zero value and zero normal trace on a smooth
wall patch imply local zero extension and then continuation: Green's
weak formula above shows that the zero extension has no interface
source. This argument requires no analytic wall.

### 0.5 Outgoing foundation and the exact shape-derivative convention

For the exterior problem, CWGLS2012 defines the complete exterior and
Sommerfeld condition in (2.9), p.104, and (2.12), p.105. Theorem 2.10,
p.106, gives existence and uniqueness for each f in H^{1/2}(Gamma)
and every real k>0 on a bounded Lipschitz obstacle with connected
exterior. The proof uses Corollary 2.28 and Theorem 2.27, pp.126--127,
with a combined-potential parameter of nonzero real part; no real
interior Dirichlet inverse or nonresonance hypothesis is used.
Theorem 2.31, p.129, gives the bounded exterior normal map
H^{1/2}->H^{-1/2}. Theorem 2.21, (2.48), p.117, gives
w=D_k f-S_k partial_n w. Theorem 2.15 at s=0, p.110, bounds compactly
cutoff single layers H^{-1/2}->H^1(R^3) and double layers
H^{1/2}->H^1 on each side. Here
S_k sigma(x)=integral exp(ik|x-y|)sigma(y)/(4pi|x-y|),
and D_k uses its material-normal y derivative. These maps prove
bounded dependence into H^1 of each fixed exterior truncation, including
its wall collar. Differentiation on separated sets, and Section 0.2
at the wall for smooth data, give the higher norms used below.

The fixed-domain inverse in Section 1 is also proved directly. Its exact
spherical outgoing normal map and the zero-frequency comparison occur
in Kirsch1993, equation (2.7) and the following paragraph, p.84.
Source Kirsch1993 is Andreas Kirsch, *The domain derivative and two
applications in inverse scattering theory*, Inverse Problems 9 (1993),
81--96, DOI 10.1088/0266-5611/9/1/005; the opened publisher scan is
https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf.
It gives the entries k h_ell'(kR)/h_ell(kR), and boundedness
H^{1/2}(S_R)->H^{-1/2}(S_R) with compact difference from
-(ell+1)/R. Thus the spherical expansion is on all angular modes.
Section 1 additionally checks the relevant fixed-argument asymptotic
and sign of its imaginary part.

CWGLS2012 Lemmas 2.5--2.6, p.105, give a smooth far field and its
limiting flux, with uniform
asymptotic w=e^{ikr}F_CW/r+O(r^{-2}) in three dimensions. Our convention
is F=4pi F_CW. Lemmas 2.7--2.8, p.106, give zero far-field/zero-flux
uniqueness on the connected exterior. All far-field limits below use
this conversion. For smooth traces on a separated sphere, (2.48)
also differentiates in angle, giving a bounded map from its H^{1/2}
trace to every fixed angular smooth norm, since the normal trace is
bounded in H^{-1/2}. These estimates justify differentiating the
complete far field after an H^1 shape differentiation.

Kirsch1993 Theorem 2.1 and (2.5), p.83, states, for a bounded connected
C^2 obstacle in dimension two or three, fixed incident plane and k,
and a real C^2 vector perturbation a, that the derivative of the far
field is the far field of the outgoing homogeneous solution with
trace -(a dot nu)partial_nu U. The defining derivative (2.4) is uniform
in observation direction. Its proof, pp.83--87, and Remark (a), p.88,
were read, including the pullback and material/Eulerian distinction;
the displayed trace in the p.83 scan was visually checked. Our two
original connected smooth obstacles and real smooth normal speeds
satisfy exactly these hypotheses. Section 1 retains the fixed-domain
derivation too; it also works for the single-obstacle statement when
the material has more than one component, since it uses only the
connected exterior and smooth compact walls. No topology or interior
nonresonance from a different range theorem is imported. The FF4
normalization simply multiplies this derivative by 4pi.

Finally, the integral Green potentials with L2 density have the claimed
finite-energy meaning without a hidden singular-kernel assumption.
For sigma in L2(Gamma_+), take the free single layer S_{Gamma_+}sigma.
Theorem 2.15 makes it H^1 locally across Gamma_+, because
L2 embeds continuously in H^{-1/2}. Its trace near Gamma_- is smooth,
by the positive gap. Add the outgoing correction with the negative of
that inner trace. The resulting field has zero inner trace, source
-sigma delta_{Gamma_+}, and is H^1 on bounded truncations; uniqueness
identifies it with integral G(z,x)sigma(x)dS_x. It has one common
H^{1/2} trace across Gamma_+, and its normal jump, exterior minus
shell, is -sigma in H^{-1/2}, as follows by applying the weak Green
formula on both sides. The L2-to-H^1 bound, trace bound, and separated
sphere far-field bound justify all L2 limits and products in Section 6.
They make no finite-energy assertion for the distributional multipliers
used only in Section 2.


## 2. Green representation and the two adjoints

Define G(z,x)=Phi_k(z-x)+H(z,x), where Phi_k=exp(ik|z-x|)/(4pi|z-x|)
and H is the outgoing homogeneous correction with trace -Phi_k on the
complete inner boundary. The fixed inverse above proves its smoothness
up to a wall away from its pole. Applying Green's identity with two
small spheres about distinct poles and a large outer sphere gives
G(z,x)=G(x,z). At infinity the leading outgoing products cancel; the
remaining surface integral tends to zero. At each small sphere the
coefficient of the fundamental singularity fixes the sign.

For a smooth exterior Dirichlet solution v, the same identity between
G(x,.) and v gives

    v(x)=integral_(Gamma_-) v(y) partial_(nu_y)G(x,y) dS_y.

The normal of the fluid domain at its inner boundary is -nu_-, which
explains the positive sign with the material normal in this expression.
Taking v=-h q on that boundary proves (1). The two walls have a positive
gap, so P and every derivative needed here are smooth on their compact
product. All exchange of integrals and differentiation between those
walls is consequently justified, including distributional pairings.

The map h->v_h|Gamma_+ is injective on the full smooth real control
space: zero outer trace gives v_h=0 in G_+ by outgoing uniqueness,
then in G_- by continuation, hence hq=0 on Gamma_-. The nonzero set
of q is dense as proved in Section 3, so h=0. Its rank is infinite.
This does not imply infinite rank, or even nonzero rank, after taking
the phase projection that defines A.

For real h,f, substitution gives

    integral f A h
       =-integral_(Gamma_-) h(y)
          Im(q(y) integral_(Gamma_+) f(x) conjugate(r(x)) P(x,y) dS_x)dS_y.

Green symmetry identifies the inner integral with partial_(nu_-)W_f.
This is (2). A smooth kernel maps L2 boundedly into every fixed Sobolev
order; the compact surface embedding in Section 0.1 proves compactness
## 3. Critical zeros and exact smooth matching

Neither q nor r vanishes identically on a nonempty open wall patch.
To justify the Cauchy statement used here and below, a Helmholtz field
with zero value and zero material-normal derivative on a smooth patch
extends by zero through that patch as a distributional homogeneous
solution. The interface terms in Green's identity vanish. The distributional regularity and harmonic-lift analyticity proved
and sourced in Section 0.2 make the extension analytic, and it is zero on an open side. Unique continuation therefore
makes the original field zero throughout its connected fluid domain.
Applied to U, this contradicts U=p+O(1/|x|) at infinity. At the outer
wall U is already an analytic fluid field on both sides, so the same
argument applies there. Thus the nonzero sets of q and r are open dense.

At a point r!=0, the equation A h=0 says conjugate(r)v_h is real. The
equation v_h+g r=0 then has exactly the real solution (4). If that
solution extends smoothly, the equality extends by continuity from the
dense nonzero set to every critical zero. Conversely any smooth global
matching pair necessarily gives that extension. This proves all parts
of the criterion, including uniqueness.

The complete first-order far-field interpretation is also exact. Let
v_g^+ be the actual outer-obstacle shape derivative, whose trace is
-g r on Gamma_+. If B(h,g)=0, then v_h and v_g^+ have the same trace
there, are both outgoing and homogeneous in G_+, and are equal by
exterior uniqueness. Their full far fields agree. Conversely equality
of these complete derivative far fields implies equality of the
fields on G_+ by Rellich and continuation, and hence B(h,g)=0 on the
whole outer wall. All paths used to define each separate derivative
are small ambient diffeomorphisms; there is no assertion that their
far fields agree at any nonzero parameter.

The distinction between vanishing and divisibility is not technical
## 5. Boundary rank from the actual unit-plane source

First, q cannot have a constant complex phase on any nonempty open
patch where it is nonzero. If exp(-i beta)q is real there, then
Im(exp(-i beta)U) has zero value and zero normal derivative there.
The Cauchy argument in Section 3 makes that real Helmholtz field zero
on G_-. But along x=R d,

    Im(exp(-i beta)U(Rd))=sin(kR-beta)+O(1/R),

which is nonzero along arbitrarily large suitable R. This uses the
coefficient-one plane, not a freely adjustable incident field.

The same Cauchy and far-source argument applies to r on the outer
zero wall: it too has no constant complex phase on any nonempty
open patch where it is nonzero.

It follows that q(y)^2, y in any nonempty open Sigma, spans C over R.
Indeed, if a nonzero c made Im(c q^2)=0 throughout Sigma, choose a
connected smaller patch where q!=0. The phase q/|q| would belong to a
finite set of four values determined by c, and hence be constant on
that patch by continuity. This contradicts the preceding paragraph.
Thus two points have real-linearly-independent q^2 values. Smooth real
nonnegative bump functions of integral one in sufficiently small
neighborhoods of the two points have integrals against q^2 still
real-linearly independent. Fix such h_1,h_2, supported inside Sigma.

Only one Green asymptotic is required. For y in any fixed bounded part
of G_-, including smooth boundary derivatives,

    G(y,-R d)=exp(ikR)/(4pi R) [U(y)+O(1/R)].                 (15)

To derive it, expand the free pole Phi_k(y+Rd): its leading plane is
exp(ik d dot y). Its boundary correction, under the fixed bounded
outgoing inverse, has leading term s_-[p]. The boundary remainder is
O(1/R) in each fixed smooth norm after removal of exp(ikR)/(4pi R).
The inverse and boundary estimates preserve that bound. Green symmetry
then also gives (15) with the distant variable first. Differentiating
at y in Gamma_- supplies q(y) as the leading coefficient of P(-Rd,y).
Substitution into (1) proves (8), with no extra 4pi in FF4.

The two chosen controls have independent far-field coefficients at -d.

codex
The residual construction and source estimates check out so far. The proof uses the actual incident plane to establish the positive gap, then obtains a literal source functional on all of \(H^1(\Omega)\). I’m now checking the Green-law signs and the regulator limits, especially at critical zeros.
codex
The regulator calculation gives the stated \(\pi/4\) factor on the closed shell. The uniform form bound also supports passage to every fixed \(H^1\) function. I’m now checking the minimization step, where coefficients in the kernel of the nodal trace may grow as \(\varepsilon\) tends to zero.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

codex
The argument for the minimum handles the possible growth of coefficients in the kernel of the nodal trace. Their contribution vanishes on each fixed regular patch, while finitely many patches control the complementary coefficients. The consumer identities and source signs also check out. I’m now applying the reference-checking skill to the cited analytical inputs.
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Chandler-Wilde Graham Langdon Spence 2012 bounded Lipschitz obstacle connected exterior k>0 every H^{1/2} Dirichlet datum unique radiating Helmholtz solution H^1 locally bounded exterior Dirichlet-to-Neumann H^{-1/2} Theorem 2.10 2.31 ...
web search: 
web search: https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf
web search: 
web search: 'Theorem 2.31.'
web search: 
web search: 
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

codex
The primary-source checks confirm the cited exterior solvability, trace, spectral, and regularity inputs under the stated smooth-domain hypotheses. I’ve completed the audit and am now using the report-synthesis skill to write the required JSON.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T122651Z_6173f6040c80/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T122651Z_6173f6040c80/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T122651Z_6173f6040c80/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..09da379f63833469ab738633562e76daa7f0a675
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T122651Z_6173f6040c80/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes A–D under the stated physical hypotheses and accepted amplitude-measure input. Verification proceeded in textual order through §§0–11. The statement is self-contained, and the cited scopes of a47c11bc04d476f2, ccec61f8b1a236b2, and 2abf707933a28273 match the present hypotheses. Their statements contain no inherited unproved residual narrowing. No P1, P3, P5, or P6 violation was found. Following arXiv theorem searches, the primary texts confirmed the relevant exterior, layer, and trace results in [CWGLS2012, Theorems 2.10, 2.15, 2.31 and Appendix A.4](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), and the spectral and boundary-regularity inputs in [Hunter, revision 18 June 2014, Theorems 4.25 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf). The material-normal convention and the distinction between an exterior DtN map and a single-layer operator are respected. In §1, the local phase-coordinate argument justifies both injectivity on the entire eigenspace and the smoothness needed in the strict-gap contradiction; the latter retains the original coefficient-one plane. In §§2–4, the positive-measure identity supplies extension-independent H1 traces, absolute convergence of the full source functional, and the source-ball estimates. The truncated-kernel argument, exterior correction, and source approximation justify local H1 regularity, the logarithmic modulus, and the literal Green integral. The weak Green signs, exterior conormal matching, and spectral reconstruction retain the full source functional and every resonant and lower spectral mode. In §§5–6, the scalar primitive proves convergence to (pi/4)sigma on the closed shell, including both walls. Uniform form bounds justify passage to every fixed H1 function, and the regulator's vanishing normal derivatives remove both boundary terms in the exact form identity. In §§7–9, coercivity on the whole eigenspace yields the O(epsilon^(-1/2)) coefficient bound. The local O(epsilon^2 times the squared coefficient norm) estimate makes the growing nodal-trace-kernel component negligible on fixed regular patches. Finite-patch control bounds the complementary component; exhaustion and a fixed minimizing competitor establish the matching lower and upper limits without interchanging a pointwise limit and a minimum. Singular Gram matrices and the empty regular locus are covered. In §§10–11, continuity on the complete outer wall and dense nonvanishing of r justify the outer equivalences. The logarithmic collars prove exactly the asserted weighted-control criterion, and the distributional source signs give the FF4 return identity D3. The nodal image condition remains explicit, and no nonradiation or uniqueness conclusion is improperly inferred. No critical errors or gaps were found. Verification used text-only reasoning and literature retrieval, without mathematical computation.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T122651Z_6173f6040c80/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T122651Z_6173f6040c80/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..09da379f63833469ab738633562e76daa7f0a675
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T122651Z_6173f6040c80/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes A–D under the stated physical hypotheses and accepted amplitude-measure input. Verification proceeded in textual order through §§0–11. The statement is self-contained, and the cited scopes of a47c11bc04d476f2, ccec61f8b1a236b2, and 2abf707933a28273 match the present hypotheses. Their statements contain no inherited unproved residual narrowing. No P1, P3, P5, or P6 violation was found. Following arXiv theorem searches, the primary texts confirmed the relevant exterior, layer, and trace results in [CWGLS2012, Theorems 2.10, 2.15, 2.31 and Appendix A.4](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), and the spectral and boundary-regularity inputs in [Hunter, revision 18 June 2014, Theorems 4.25 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf). The material-normal convention and the distinction between an exterior DtN map and a single-layer operator are respected. In §1, the local phase-coordinate argument justifies both injectivity on the entire eigenspace and the smoothness needed in the strict-gap contradiction; the latter retains the original coefficient-one plane. In §§2–4, the positive-measure identity supplies extension-independent H1 traces, absolute convergence of the full source functional, and the source-ball estimates. The truncated-kernel argument, exterior correction, and source approximation justify local H1 regularity, the logarithmic modulus, and the literal Green integral. The weak Green signs, exterior conormal matching, and spectral reconstruction retain the full source functional and every resonant and lower spectral mode. In §§5–6, the scalar primitive proves convergence to (pi/4)sigma on the closed shell, including both walls. Uniform form bounds justify passage to every fixed H1 function, and the regulator's vanishing normal derivatives remove both boundary terms in the exact form identity. In §§7–9, coercivity on the whole eigenspace yields the O(epsilon^(-1/2)) coefficient bound. The local O(epsilon^2 times the squared coefficient norm) estimate makes the growing nodal-trace-kernel component negligible on fixed regular patches. Finite-patch control bounds the complementary component; exhaustion and a fixed minimizing competitor establish the matching lower and upper limits without interchanging a pointwise limit and a minimum. Singular Gram matrices and the empty regular locus are covered. In §§10–11, continuity on the complete outer wall and dense nonvanishing of r justify the outer equivalences. The logarithmic collars prove exactly the asserted weighted-control criterion, and the distributional source signs give the FF4 return identity D3. The nodal image condition remains explicit, and no nonradiation or uniqueness conclusion is improperly inferred. No critical errors or gaps were found. Verification used text-only reasoning and literature retrieval, without mathematical computation.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T122651Z_6173f6040c80/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof establishes A–D under the stated physical hypotheses and accepted amplitude-measure input. Verification proceeded in textual order through §§0–11. The statement is self-contained, and the cited scopes of a47c11bc04d476f2, ccec61f8b1a236b2, and 2abf707933a28273 match the present hypotheses. Their statements contain no inherited unproved residual narrowing. No P1, P3, P5, or P6 violation was found. Following arXiv theorem searches, the primary texts confirmed the relevant exterior, layer, and trace results in [CWGLS2012, Theorems 2.10, 2.15, 2.31 and Appendix A.4](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), and the spectral and boundary-regularity inputs in [Hunter, revision 18 June 2014, Theorems 4.25 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf). The material-normal convention and the distinction between an exterior DtN map and a single-layer operator are respected. In §1, the local phase-coordinate argument justifies both injectivity on the entire eigenspace and the smoothness needed in the strict-gap contradiction; the latter retains the original coefficient-one plane. In §§2–4, the positive-measure identity supplies extension-independent H1 traces, absolute convergence of the full source functional, and the source-ball estimates. The truncated-kernel argument, exterior correction, and source approximation justify local H1 regularity, the logarithmic modulus, and the literal Green integral. The weak Green signs, exterior conormal matching, and spectral reconstruction retain the full source functional and every resonant and lower spectral mode. In §§5–6, the scalar primitive proves convergence to (pi/4)sigma on the closed shell, including both walls. Uniform form bounds justify passage to every fixed H1 function, and the regulator's vanishing normal derivatives remove both boundary terms in the exact form identity. In §§7–9, coercivity on the whole eigenspace yields the O(epsilon^(-1/2)) coefficient bound. The local O(epsilon^2 times the squared coefficient norm) estimate makes the growing nodal-trace-kernel component negligible on fixed regular patches. Finite-patch control bounds the complementary component; exhaustion and a fixed minimizing competitor establish the matching lower and upper limits without interchanging a pointwise limit and a minimum. Singular Gram matrices and the empty regular locus are covered. In §§10–11, continuity on the complete outer wall and dense nonvanishing of r justify the outer equivalences. The logarithmic collars prove exactly the asserted weighted-control criterion, and the distributional source signs give the FF4 return identity D3. The nodal image condition remains explicit, and no nonradiation or uniqueness conclusion is improperly inferred. No critical errors or gaps were found. Verification used text-only reasoning and literature retrieval, without mathematical computation.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T122651Z_6173f6040c80/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T122651Z_6173f6040c80/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..09da379f63833469ab738633562e76daa7f0a675
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T122651Z_6173f6040c80/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes A–D under the stated physical hypotheses and accepted amplitude-measure input. Verification proceeded in textual order through §§0–11. The statement is self-contained, and the cited scopes of a47c11bc04d476f2, ccec61f8b1a236b2, and 2abf707933a28273 match the present hypotheses. Their statements contain no inherited unproved residual narrowing. No P1, P3, P5, or P6 violation was found. Following arXiv theorem searches, the primary texts confirmed the relevant exterior, layer, and trace results in [CWGLS2012, Theorems 2.10, 2.15, 2.31 and Appendix A.4](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), and the spectral and boundary-regularity inputs in [Hunter, revision 18 June 2014, Theorems 4.25 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf). The material-normal convention and the distinction between an exterior DtN map and a single-layer operator are respected. In §1, the local phase-coordinate argument justifies both injectivity on the entire eigenspace and the smoothness needed in the strict-gap contradiction; the latter retains the original coefficient-one plane. In §§2–4, the positive-measure identity supplies extension-independent H1 traces, absolute convergence of the full source functional, and the source-ball estimates. The truncated-kernel argument, exterior correction, and source approximation justify local H1 regularity, the logarithmic modulus, and the literal Green integral. The weak Green signs, exterior conormal matching, and spectral reconstruction retain the full source functional and every resonant and lower spectral mode. In §§5–6, the scalar primitive proves convergence to (pi/4)sigma on the closed shell, including both walls. Uniform form bounds justify passage to every fixed H1 function, and the regulator's vanishing normal derivatives remove both boundary terms in the exact form identity. In §§7–9, coercivity on the whole eigenspace yields the O(epsilon^(-1/2)) coefficient bound. The local O(epsilon^2 times the squared coefficient norm) estimate makes the growing nodal-trace-kernel component negligible on fixed regular patches. Finite-patch control bounds the complementary component; exhaustion and a fixed minimizing competitor establish the matching lower and upper limits without interchanging a pointwise limit and a minimum. Singular Gram matrices and the empty regular locus are covered. In §§10–11, continuity on the complete outer wall and dense nonvanishing of r justify the outer equivalences. The logarithmic collars prove exactly the asserted weighted-control criterion, and the distributional source signs give the FF4 return identity D3. The nodal image condition remains explicit, and no nonradiation or uniqueness conclusion is improperly inferred. No critical errors or gaps were found. Verification used text-only reasoning and literature retrieval, without mathematical computation.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof establishes A–D under the stated physical hypotheses and accepted amplitude-measure input. Verification proceeded in textual order through §§0–11. The statement is self-contained, and the cited scopes of a47c11bc04d476f2, ccec61f8b1a236b2, and 2abf707933a28273 match the present hypotheses. Their statements contain no inherited unproved residual narrowing. No P1, P3, P5, or P6 violation was found. Following arXiv theorem searches, the primary texts confirmed the relevant exterior, layer, and trace results in [CWGLS2012, Theorems 2.10, 2.15, 2.31 and Appendix A.4](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), and the spectral and boundary-regularity inputs in [Hunter, revision 18 June 2014, Theorems 4.25 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf). The material-normal convention and the distinction between an exterior DtN map and a single-layer operator are respected. In §1, the local phase-coordinate argument justifies both injectivity on the entire eigenspace and the smoothness needed in the strict-gap contradiction; the latter retains the original coefficient-one plane. In §§2–4, the positive-measure identity supplies extension-independent H1 traces, absolute convergence of the full source functional, and the source-ball estimates. The truncated-kernel argument, exterior correction, and source approximation justify local H1 regularity, the logarithmic modulus, and the literal Green integral. The weak Green signs, exterior conormal matching, and spectral reconstruction retain the full source functional and every resonant and lower spectral mode. In §§5–6, the scalar primitive proves convergence to (pi/4)sigma on the closed shell, including both walls. Uniform form bounds justify passage to every fixed H1 function, and the regulator's vanishing normal derivatives remove both boundary terms in the exact form identity. In §§7–9, coercivity on the whole eigenspace yields the O(epsilon^(-1/2)) coefficient bound. The local O(epsilon^2 times the squared coefficient norm) estimate makes the growing nodal-trace-kernel component negligible on fixed regular patches. Finite-patch control bounds the complementary component; exhaustion and a fixed minimizing competitor establish the matching lower and upper limits without interchanging a pointwise limit and a minimum. Singular Gram matrices and the empty regular locus are covered. In §§10–11, continuity on the complete outer wall and dense nonvanishing of r justify the outer equivalences. The logarithmic collars prove exactly the asserted weighted-control criterion, and the distributional source signs give the FF4 return identity D3. The nodal image condition remains explicit, and no nonradiation or uniqueness conclusion is improperly inferred. No critical errors or gaps were found. Verification used text-only reasoning and literature retrieval, without mathematical computation.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T122651Z_6173f6040c80/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T122651Z_6173f6040c80/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..09da379f63833469ab738633562e76daa7f0a675
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T122651Z_6173f6040c80/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes A–D under the stated physical hypotheses and accepted amplitude-measure input. Verification proceeded in textual order through §§0–11. The statement is self-contained, and the cited scopes of a47c11bc04d476f2, ccec61f8b1a236b2, and 2abf707933a28273 match the present hypotheses. Their statements contain no inherited unproved residual narrowing. No P1, P3, P5, or P6 violation was found. Following arXiv theorem searches, the primary texts confirmed the relevant exterior, layer, and trace results in [CWGLS2012, Theorems 2.10, 2.15, 2.31 and Appendix A.4](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), and the spectral and boundary-regularity inputs in [Hunter, revision 18 June 2014, Theorems 4.25 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf). The material-normal convention and the distinction between an exterior DtN map and a single-layer operator are respected. In §1, the local phase-coordinate argument justifies both injectivity on the entire eigenspace and the smoothness needed in the strict-gap contradiction; the latter retains the original coefficient-one plane. In §§2–4, the positive-measure identity supplies extension-independent H1 traces, absolute convergence of the full source functional, and the source-ball estimates. The truncated-kernel argument, exterior correction, and source approximation justify local H1 regularity, the logarithmic modulus, and the literal Green integral. The weak Green signs, exterior conormal matching, and spectral reconstruction retain the full source functional and every resonant and lower spectral mode. In §§5–6, the scalar primitive proves convergence to (pi/4)sigma on the closed shell, including both walls. Uniform form bounds justify passage to every fixed H1 function, and the regulator's vanishing normal derivatives remove both boundary terms in the exact form identity. In §§7–9, coercivity on the whole eigenspace yields the O(epsilon^(-1/2)) coefficient bound. The local O(epsilon^2 times the squared coefficient norm) estimate makes the growing nodal-trace-kernel component negligible on fixed regular patches. Finite-patch control bounds the complementary component; exhaustion and a fixed minimizing competitor establish the matching lower and upper limits without interchanging a pointwise limit and a minimum. Singular Gram matrices and the empty regular locus are covered. In §§10–11, continuity on the complete outer wall and dense nonvanishing of r justify the outer equivalences. The logarithmic collars prove exactly the asserted weighted-control criterion, and the distributional source signs give the FF4 return identity D3. The nodal image condition remains explicit, and no nonradiation or uniqueness conclusion is improperly inferred. No critical errors or gaps were found. Verification used text-only reasoning and literature retrieval, without mathematical computation.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
142,251
{
  "verification_report": {
    "summary": "The proof establishes A–D under the stated physical hypotheses and accepted amplitude-measure input. Verification proceeded in textual order through §§0–11. The statement is self-contained, and the cited scopes of a47c11bc04d476f2, ccec61f8b1a236b2, and 2abf707933a28273 match the present hypotheses. Their statements contain no inherited unproved residual narrowing. No P1, P3, P5, or P6 violation was found. Following arXiv theorem searches, the primary texts confirmed the relevant exterior, layer, and trace results in [CWGLS2012, Theorems 2.10, 2.15, 2.31 and Appendix A.4](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), and the spectral and boundary-regularity inputs in [Hunter, revision 18 June 2014, Theorems 4.25 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf). The material-normal convention and the distinction between an exterior DtN map and a single-layer operator are respected. In §1, the local phase-coordinate argument justifies both injectivity on the entire eigenspace and the smoothness needed in the strict-gap contradiction; the latter retains the original coefficient-one plane. In §§2–4, the positive-measure identity supplies extension-independent H1 traces, absolute convergence of the full source functional, and the source-ball estimates. The truncated-kernel argument, exterior correction, and source approximation justify local H1 regularity, the logarithmic modulus, and the literal Green integral. The weak Green signs, exterior conormal matching, and spectral reconstruction retain the full source functional and every resonant and lower spectral mode. In §§5–6, the scalar primitive proves convergence to (pi/4)sigma on the closed shell, including both walls. Uniform form bounds justify passage to every fixed H1 function, and the regulator's vanishing normal derivatives remove both boundary terms in the exact form identity. In §§7–9, coercivity on the whole eigenspace yields the O(epsilon^(-1/2)) coefficient bound. The local O(epsilon^2 times the squared coefficient norm) estimate makes the growing nodal-trace-kernel component negligible on fixed regular patches. Finite-patch control bounds the complementary component; exhaustion and a fixed minimizing competitor establish the matching lower and upper limits without interchanging a pointwise limit and a minimum. Singular Gram matrices and the empty regular locus are covered. In §§10–11, continuity on the complete outer wall and dense nonvanishing of r justify the outer equivalences. The logarithmic collars prove exactly the asserted weighted-control criterion, and the distributional source signs give the FF4 return identity D3. The nodal image condition remains explicit, and no nonradiation or uniqueness conclusion is improperly inferred. No critical errors or gaps were found. Verification used text-only reasoning and literature retrieval, without mathematical computation.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
