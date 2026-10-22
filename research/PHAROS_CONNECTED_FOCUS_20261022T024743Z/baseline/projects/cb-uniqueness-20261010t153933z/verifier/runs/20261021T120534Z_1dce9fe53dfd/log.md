started_at_utc: 2026-10-21T12:05:34.448711+00:00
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
session id: 01a15e5a-4477-7011-8095-bc5fdace1351
--------
user
Run_id: 20261021T120534Z_1dce9fe53dfd. Statement: # R019 entire auxiliary pairs have full order-zero atomic image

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
. Proof:
# Proof of the affine entire-source interface

## 1. The specific historical existence input and its scope

The only non-elementary existence input in this argument is R019,
Module I K §§1--4, equation K10 and “Exact affine-incidence physical
pairs from the nonlinear coefficient map.” The full version is the
C095 minimal correction of the C093 frozen proof, SHA256
cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff.
It is a preserved unpublished mathematical manuscript, not an arXiv
paper; its authorship is not supplied beyond the historical author
role. Its complete statement in the scope used here is written in
STATEMENT.md before the theorem. The complete Module I, including
all C/N/R/J/K carrying proofs and original interval certificates, is
reproduced verbatim as the appendix to the submitted proof. The source
is thus an explicit mathematical dependency, not a verifier verdict
or an unverified global-memory assertion standing in for a proof.

The pertinent details of the invocation are as follows. In normalized
coordinates \(k=1,d=e_z\), K starts with the two fixed base spheres and
the exact affine field \((1-t)q_0(u,\chi)+t e^{ix_z}\). Its initial
complete outer residual is \(t e^{-i\chi}f\), where \(f\) is the full
plane mismatch, rather than a finite angular truncation. For every
fixed \((u,\chi)\) on the compact cylinder it applies the complete
actual projected inverse and conformal correction from R/J. The
entire incident field in that iteration remains in the affine space

\[
 (1-t)q_0(u,\chi)+tp+c_1Q_1(u,\chi)+c_2Q_2(u,\chi),
\]

where each \(Q_j\) is a finite regular spherical mode and each \(c_j\)
is real. The actual outgoing exterior solution is solved at every
stage. The estimates K6/J7--J9 give convergence on a positive limiting
annulus, convergence of all real spatial derivatives, and zero trace
on both complete walls. They do not merely specify a formal boundary
jet. The exact limiting coefficient map obeys

\[
 c(t,u,\chi)=t C(u)(\cos\chi,\sin\chi)^T+O(t^2)
\]

uniformly on the whole cylinder. The full infinite inverse and its
certified tail in C give opposite nonzero determinant signs at its
two boundary circles. The winding argument in K §4 therefore gives
an interior zero of both exact coefficients for every sufficiently
small nonzero real \(t\). Its output is K10, not an approximation to
K10. No continuous selection of these zeros is needed here.

For this call the corrected J estimate is

\[
 \|\partial_z^r[(\Lambda_{X_z}-\Lambda_b)f_z]\|_{H^{-1/2}}
 \le C_r\epsilon\sum_{j=0}^r\|\partial_z^j f_z\|_{H^{1/2}},
\]

and consequently the same-width map is

\[
 A_\tau^{r+1/4}\longrightarrow A_\tau^{r-3/4},
\]

only for the actual calls \(r=0,4\) under the twelve-derivative geometry
control. Here the square of the historical \(A_\tau^s\) norm is
\(\sum_{\ell\ge0}e^{2\tau\ell}(\ell+1)^{2s}|f_{\ell0}|^2\).
The angular parameter is the actual outer terminal width; the inner
normal bounds follow by the full radial Green transfer. The proof
uses the corrected \(H-3\delta\) domain for the twelve derivatives of
the map increment and a compact interval with the base modulus in
its interior. No stronger undifferentiated-input estimate is used.
These statements identify the exact revised source and the scope of
its use, rather than purporting to repair that proof again.

The limiting surfaces are small analytic deformations of the two
spheres by the common map, with modulus strictly between zero and one.
The real revolution is a diffeomorphism of the shell, including its
axes. Each wall bounds the stated bounded domain diffeomorphic to a
ball. Thus its material, complete boundary and own exterior are
connected, and the wall gap is positive. These particular pairs
belong to the original CB geometry class without any modification of
the class. The result supplies the actual entire-incidence pair
before any of Modules II--V about local inputs and remote tori. No
remote common material is included in the invocation or removed from
an already constructed scattered field.

To return to the preassigned \(k,d\), let \(O\in O(3)\) satisfy
\(Oe_z=d\), write \(y=kO^T x\), and map each normalized domain to
\(k^{-1}O D\). Then

\[
 (\Delta_x+k^2)v(kO^Tx)=k^2[(\Delta_y+1)v](kO^Tx),
 \qquad e^{iy_z}=e^{ikd\cdot x}.
\]

No incident coefficient changes. The normals are transformed by \(O\),
normal derivatives acquire a factor \(k\), and surface area acquires
\(k^{-2}\). The physical outgoing fundamental kernel at transformed
points is \(k\) times the normalized kernel. Thus the complete layer
integral is unchanged under the simultaneous transformations. If
\(s_0(R\theta)=e^{iR}F_0(\theta)/(4\pi R)+O(R^{-2})\), the transformed
field has FF4 far field

\[
 F_t(\theta)=k^{-1}F_0(O^T\theta).
\]

This fixes the physical frequency, axis and all normalization constants
before the remaining argument. Fix one allowed nonzero \(t\), one zero
\((u_t,\chi_t)\), and its single resulting pair for the rest of the proof.
Every \(K,E,K_0,K_d\) below refers to this pair.

## 2. Exact angular density and uniqueness of the profile

For \(\ell=0,3\), \(R=|x|\), and \(x\ne0\), direct integration gives

\[
 \int_{\mathbb S^2}e^{ik\omega\cdot x}P_\ell(d\cdot\omega)\,d\omega
   =4\pi i^\ell j_\ell(kR)P_\ell(d\cdot x/R).                \tag{P1}
\]

Here \(P_0=1\). To check the normalization, choose the polar axis
\(x/R\), put \(s=\omega\cdot x/R\), and put \(\mu=d\cdot x/R\).
For \(\ell=0,3\) the azimuthal mean of \(P_\ell(d\cdot\omega)\) is
\(P_\ell(\mu)P_\ell(s)\). For degree three this follows by expanding
\(d\cdot\omega=\mu s+\sqrt{1-\mu^2}\sqrt{1-s^2}\cos\varphi\)
and using the averages \(\cos\varphi=\cos^3\varphi=0\) and
\(\cos^2\varphi=1/2\). The remaining one-dimensional integral is
\(\int_{-1}^1e^{izs}P_\ell(s)\,ds=2i^\ell j_\ell(z)\).
For degree zero it is \(2\sin z/z\). For degree three integrate
Rodrigues' formula three times by parts; all boundary terms vanish.
Expanding the remaining exponential gives the regular spherical
Bessel series with leading coefficient \(2i^3z^3/105\) and successive
coefficient ratio \(-z^2/[2(n+1)(2\ell+2n+3)]\), agreeing with the
radial series in the appended source. This proves (P1), including
the value at the origin by continuation.

In particular \(j_0(kR)\) has density \(1/(4\pi)\), and
\(j_3(kR)P_3(\mu)\) has density

\[
 \frac{P_3(d\cdot\omega)}{4\pi i^3}
       =\frac{i}{4\pi}P_3(d\cdot\omega).
\]

Multiplication by the two coefficients in the source \(q_0\) gives
exactly the \(h_t\) in (S1). Thus \(H_k\alpha_t=f_t\), with plane
coefficient exactly \(t\) and no suppressed factor of \(k,4\pi\), or
\(i\). The density \(h_t\) is a smooth polynomial on the sphere.
Every finite regular control, if retained in the earlier augmented
family, has the equally exact density
\(c_\ell P_\ell(d\cdot\omega)/(4\pi i^\ell)\); K10 has eliminated
those controls, so no such term is needed here.

An angular distribution has finite order on the compact sphere, so
its exponential integral defines an entire function of \(x\in\mathbb C^3\)
by locally uniform differentiation and solves Helmholtz. Its derivatives
have at most polynomial growth on real \(x\). For the particular
profiles here the densities are smooth and the atoms have order zero,
so the fields and each fixed real derivative are in fact bounded.
They are therefore tempered. The identity theorem for Helmholtz
solutions proves uniqueness of any entire extension from the nonempty
open set \(D_+\).

The angular profile itself is unique as well. For a distribution
\(\beta\) on \(\mathbb S^2\), define its compactly supported pushforward
\(T_\beta\) to \(\mathbb R^3\) by
\(\langle T_\beta,\psi\rangle=\langle\beta,\psi(k\,\cdot)\rangle\).
Its inverse Fourier transform is a fixed nonzero normalization factor
times \(H_k\beta\). Fourier inversion on Schwartz test functions shows
that \(H_k\beta=0\) implies \(T_\beta=0\). Each smooth sphere test
extends to a smooth compactly supported test in a tubular neighborhood
of the sphere of radius \(k\), so this pushforward is injective and
\(\beta=0\). This also makes \(E_{\rm ent}\) and \(K\) complex vector
spaces with the stated linear correspondence.

## 3. From the actual common field to the complete shell eigenspace

The historical outgoing field \(s_t\) is defined on the complete own
exterior of the inner obstacle, and the outer wall lies strictly
inside that open fluid. Hence \(U_t=f_t+s_t\) is smooth in a
neighborhood of the entire outer wall and smooth up to the inner
wall. It solves \((\Delta+k^2)U_t=0\) throughout the shell and has
zero trace on both complete walls. Its restriction \(e_t\) belongs
to \(H^1_0(\Omega_t)\): in a boundary collar \(e_t=O(\rho)\), where
\(\rho\) is distance to the wall, and its gradient is bounded. A
cutoff that removes a collar of width \(\eta\), with gradient bounded
by \(C/\eta\), gives a squared \(H^1\) norm of the difference of \(O(\eta)\).
Smoothing the cutoff field in the interior gives compactly supported
smooth approximants. The shell is the complete bounded region between
the two walls, not an excised nodal component. Thus \(e_t\in E\).

The conormals \(q_{e_t},r_{e_t}\) are the actual normal derivatives of
this same field. At the outer wall the derivatives from its two sides
agree because \(U_t\) solves Helmholtz in its neighborhood. Restricting
the same field to \(G_+\) therefore gives precisely the actual total
field and its exterior normal there. No separate boundary source has
been prescribed.

For reference the complete shell Green identity has the signs

\[
 e=S_+r_e-S_-q_e\text{ in }\Omega,\qquad
 0=S_+r_e-S_-q_e\text{ off }\overline\Omega.                  \tag{P2}
\]

To see the signs, use \(L=\Delta+k^2\) and \(L\Phi_k=-\delta\) in
Green's second identity with \(e=0\) on the complete shell boundary.
The outer shell normal is \(\nu_+\), whereas the inner shell normal
is \(-\nu_-\). Excising a ball about an interior evaluation point
gives its value with those signs; there is no pole for an exterior
point. This is an identity for every \(e\in E\), retaining the full
eigenspace rather than its selected two members.

## 4. Actual source reproduction, with both sides of each wall

We prove the layer statement once for either of the two actual
obstacles. Write \(D,\Gamma,\nu,U=f+s\) for the chosen obstacle,
its material-outward normal, and the actual field. The incident
function \(f=f_t\) is entire and \(s=s_t\) is outgoing in the entire
own exterior. Define a piecewise function on \(\mathbb R^3\) by

\[
 W(x)=f(x)\quad(x\in D),\qquad
 W(x)=-s(x)\quad(x\notin\overline D).
\]

It is continuous across \(\Gamma\), since \(U=0\) there. The jump
of its exterior-minus-interior normal derivative is
\(-\partial_\nu s-\partial_\nu f=-\partial_\nu U\).
Integration by parts against a compactly supported smooth test,
summing the interior and exterior, therefore gives

\[
 LW=-(\partial_\nu U)\,\delta_\Gamma.                       \tag{P3}
\]

The outgoing single layer \(S(\partial_\nu U)\) obeys exactly the
same distributional equation because \(L\Phi_k=-\delta_0\).
Their difference \(Z\) is a globally distributional homogeneous
Helmholtz field, hence smooth by local elliptic regularity, and is
outgoing outside a containing ball. There is no nonzero such field.
Indeed Green's identity in a large ball shows
\(\operatorname{Im}\int_{\partial B_R}\overline Z\partial_rZ=0\).
The outgoing spherical harmonic expansion yields the limit
\(k(16\pi^2)^{-1}\int_{\mathbb S^2}|F_Z|^2\,d\theta\).
It must vanish. Each outgoing radial harmonic has a nonzero far-field
coefficient, so all coefficients vanish and \(Z=0\) outside that
ball; analytic continuation gives \(Z=0\) everywhere. This is the
same smooth exterior uniqueness argument supplied in the historical
module, now applied to a globally homogeneous difference.

We obtain \(S(\partial_\nu U)=f\) in the whole material \(D\) and
\(S(\partial_\nu U)=-s\) in its whole exterior. Applying this to
each wall proves (S4). In particular it is the *interior* branch of
the outer layer that reproduces \(f_t\). The exterior branch is
\(-s_t\); substituting it for that interior germ would be incorrect.
Since \(f_t=H_k\alpha_t\) is entire tempered, (S4) proves

\[
 e_t\in E_{\rm ent},\qquad \alpha_{e_t}=\alpha_t.             \tag{P4}
\]

For compact \(y\) and \(x=R\theta\), expansion of the outgoing kernel
gives

\[
 \frac{e^{ik|R\theta-y|}}{4\pi|R\theta-y|}
 =\frac{e^{ikR}}{4\pi R}e^{-ik\theta\cdot y}+O(R^{-2}),
\]

uniformly in \(\theta,y\) and with all fixed angular derivatives.
Thus \(-S_+r_{e_t}\) has precisely the far field \(F_t\) in (S1).
The inner representation of the same outgoing field gives the other
integral in (S1). All these surface integrals use the complete
densities and the complete walls. Smoothness of \(F_t\) follows by
differentiating under the integral on the compact wall; no finite
angular approximation is used.

## 5. Time reversal on the same fixed geometry

Define \(S^{\rm in}_\Gamma\) by replacing the kernel's \(e^{ik|x-y|}\)
with \(e^{-ik|x-y|}\), and set

\[
 \mathcal R_\Gamma\rho(\omega)
    =\int_\Gamma e^{-ik\omega\cdot y}\rho(y)\,dS_y.
\]

Direct integration over the sphere gives
\(\int_{\mathbb S^2}e^{ik\omega\cdot z}\,d\omega
 =4\pi\sin(k|z|)/(k|z|)\). Consequently

\[
 (S_\Gamma-S^{\rm in}_\Gamma)\rho
       =i c_k H_k(\mathcal R_\Gamma\rho),
 \qquad c_k=\frac{k}{8\pi^2}.                                \tag{P5}
\]

The difference kernel is regular also at \(x=y\); its value there
is the limit of the same formula. It defines an entire Helmholtz
field on all of \(\mathbb R^3\).

The real coefficients of Helmholtz and zero Dirichlet data imply
\(\overline{e_t}\in E\), with its exact conormals
\(q_{\overline{e_t}}=\overline{q_{e_t}}\) and
\(r_{\overline{e_t}}=\overline{r_{e_t}}\). Conjugating (S4) in the
outer material gives
\(S^{\rm in}_+\overline{r_{e_t}}=\overline{f_t}\) in \(D_+\).
By (P5) the outgoing layer of this conjugated source is

\[
 \begin{split}
 S_+\overline{r_{e_t}}
 &=\overline{f_t}+i c_k H_k(\mathcal R_{\Gamma_+}\overline{r_{e_t}})\\
 &=H_k(\mathcal C\alpha_t-i c_k\mathcal C F_t)
                      \qquad\text{in }D_+.                  \tag{P6}
 \end{split}
\]

The second equality uses both exact signs
\(F_t=-\mathcal R_{\Gamma_+}r_{e_t}\) and
\(\mathcal C F_t=-\mathcal R_{\Gamma_+}\overline{r_{e_t}}\).
The smoothness of \(F_t\) proves that the right side is the entire
tempered field with profile \(\alpha_t^\sharp\) in (S1). This proves
\(\overline{e_t}\in E_{\rm ent}\) and (S2).

There is also an exact exterior interpretation, which prevents any
confusion between the incoming and outgoing scattered fields. In
the whole inner exterior, (S4) and (P5) give

\[
 \begin{split}
 \overline{U_t}
 &=\overline{f_t}-S^{\rm in}_-\overline{q_{e_t}}\\
 &=H_k(\mathcal C\alpha_t-i c_k\mathcal C F_t)
                         -S_-\overline{q_{e_t}}.             \tag{P7}
 \end{split}
\]

Here the smooth correction again uses the complete inner-source
formula for \(F_t\). The scattered term in the last line is genuinely
outgoing. Its FF4 far field is \(\mathcal C F_t\). The total field
still vanishes on both complete walls and restricts to
\(\overline{e_t}\) in the same shell. The corresponding outer
outgoing representation uses \(-S_+\overline{r_{e_t}}\).
These statements use no altered geometry. Applying the construction
twice returns \(e_t\) and its original profile; the apparent two
smooth corrections cancel because \(\mathcal C\) is antilinear.

## 6. The atomic image and its critical Gram consequence

The decomposition into two atoms and a smooth density is unique.
For example, if \(a_0\delta_d+b_0\delta_{-d}+h=0\), choose smooth
tests equal to one at \(d\), supported in successively smaller caps
about \(d\), with sup norm at most one and disjoint from \(-d\).
Their integrals against \(h\) tend to zero, so \(a_0=0\). Tests near
\(-d\) give \(b_0=0\), and then \(h=0\). Here \(d\ne-d\) on
the unit sphere. Thus \(A_d\) is a well-defined linear map.

Equations (P4) and (P6) give two members of the full \(K_d\) with
images \((t,0)\) and \((0,\overline t)\). Since \(t\ne0\), their
span is all \(\mathbb C^2\). This proves (S3), including its
upper bound, because the codomain itself has dimension two. The
argument has selected two actual shell eigenfunctions; it has not
restricted the complete eigenspace to them or assumed that no other
resonant modes occur.

We include the normalization calculation for the Gram consequence.
Rotational invariance and the dimension \(2\ell+1\) of degree-
\(\ell\) harmonics give
\(\sum_m|Y_{\ell m}(d)|^2=(2\ell+1)/(4\pi)\): the sum is
constant on the sphere, and integrating it gives \(2\ell+1\).
Homogeneity gives \(Y_{\ell m}(-d)=(-1)^\ell Y_{\ell m}(d)\).
With \(w_\ell=(1+\ell(\ell+1))^{-1}\), the two atom pairings are

\[
 A_L=\sum_{\ell=0}^L w_\ell\frac{2\ell+1}{4\pi}
       =\frac{\log L}{2\pi}+O(1),\qquad
 B_L=\sum_{\ell=0}^L(-1)^\ell w_\ell\frac{2\ell+1}{4\pi}
       =O(1).                                               \tag{P8}
\]

For the first formula, the summand for positive \(\ell\) differs
from \(1/(2\pi\ell)\) by \(O(\ell^{-2})\). For the second, these
positive summands decrease to zero after finitely many indices, so
their alternating partial sums are bounded.

If \(h\) is smooth, repeated integration by parts with the spherical
Laplacian gives, for every positive integer \(N\),

\[
 \left(\sum_m|h_{\ell m}|^2\right)^{1/2}
       \le C_N(1+\ell)^{-2N}.
\]

One obtains this by pairing \((-\Delta_{\mathbb S^2})^Nh\)
with \(Y_{\ell m}\), using its eigenvalue
\([\ell(\ell+1)]^N\) and Bessel's inequality; the zero degree is
absorbed in the constant. Cauchy--Schwarz in each degree and the
preceding diagonal sum show that all weighted atom/smooth and
smooth/smooth pairings converge absolutely. Thus for two fixed
profiles \(a_i\delta_d+b_i\delta_{-d}+h_i\),

\[
 G_L(i,j)=(a_i\overline{a_j}+b_i\overline{b_j})
                       \frac{\log L}{2\pi}+O(1).            \tag{P9}
\]

For the two profiles here \(a_1=t,b_1=0,a_2=0,b_2=\overline t\),
so the leading matrix is \(|t|^2(\log L)/(2\pi)\) times the
identity. Its determinant is (S5). All \(O(1)\) and (O(\log L)
bounds are for these two fixed profiles on the selected fixed pair;
no uniformity as (t\to0), no (H^{-1}) membership of a delta,
and no geometric upper bound have been assumed.

## 7. The exact remaining pure-plane boundary

Since (K) is a complex vector space and (\alpha_t\in K),

\[
 \alpha_t/t=\delta_d+h_t/t\in K.
\]

If \(\delta_d\in K\), subtracting it proves \(h_t/t\in K\),
and the latter is smooth, hence in \(K_0\). Conversely if
\(h_t/t\in K_0\), subtract it from \(\alpha_t/t\) to obtain
\(\delta_d\in K\). This proves exactly (S6).

The historical \(q_0\) solves an auxiliary same-data problem on the
undeformed two-ball base. Its angular density is not thereby in
the \(K_0\) of the selected deformed pair. None of the layer,
conjugation, or rank calculations proves such membership. Scaling
\(U_t\) by \(1/t\) leaves the displayed smooth incident remainder;
it does not remove it. The zero of the old two-control map was
obtained only at small \(t\), not at \(t=1\). These facts retain the
original unit-plane problem and explain why the refuted assertions
are the universal rank and Gram candidates, not the desired CB/SC
uniqueness conclusion.

The main theorem is now proved using exactly the historical existence
input stated at the start, whose entire carrying proof follows. No
new physical pair search, no remote-source truncation, and no
mathematical computation were used in this interface proof.

---

# Appendix: exact R019 Module I carrying proof

The following is the unchanged contiguous text at lines 31--1592 of
the minimal corrected R019. Its SHA256 as an extracted UTF-8 LF file
is d3dcaba51de5db6e3599f923000a0f320dc543f0dcee315ba9de796848b155c5.
Its historical scoped warnings retain their original chronology;
later modules within this same appendix close the local auxiliary
obligations explicitly identified by earlier modules. The only
existence theorem used by the new proof is K10 and its scoped
theorem. Modules II--V of R019 are outside this appendix and are
not invoked. No old review verdict is appended as mathematical
evidence or substituted for these source proofs.
# Module I: COMPLETE immutable historical C,N,R,J,K carrying proof

# Complete carrying proofs C and N

The prior scope-limit sentences below record what those earlier arguments alone establish. They are not nonexistence premises; R and J below address the subsequent real and nonlinear steps.

# Complete carrying proof for the actual-family application

# Complete carrying construction (not a verdict premise)

# Complete plane-insertion range at a nonconstant-phase physical two-ball base

This is a standalone first-order physical bridge, NOT a nonlinear counterpair for the original fixed-plane problem.

Normalize k=1 and d=e_z. Write j_l,y_l for spherical Bessel functions, H_l=j_l+i y_l, and P_l for Legendre polynomials with P_l(1)=1. Set
T=(-15+sqrt(160*pi^2-375))/4, a=-pi+sqrt(pi^2+T), b=a+2*pi,
phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a).
For real u, v=1/10, zeta=u+i v and real chi define
U0=e^(i chi)(phi_0+zeta phi_3 P_3),
q0=e^(i chi)(-i H_0(a)j_0-i zeta H_3(a)j_3 P_3),
s0=e^(i chi)(i j_0(a)H_0+i zeta j_3(a)H_3 P_3).
The radial functions in these field expressions are evaluated at r=|x| and the polynomials at mu=x_z/r. Then q0 is globally entire Helmholtz incidence; s0 is outgoing, nonzero and smooth outside the smaller ball; U0=q0+s0 vanishes on both whole spheres r=a,b. Both balls are admissible and share this nonzero scattered field for this auxiliary incidence. The two complex normal derivatives of U0 are nowhere zero on their real spheres.

Let p(x)=exp(i x_z), with coefficient EXACTLY one. The plane-insertion range problem asks for real C-infinity normal velocities h_a,h_b on the two spheres and a Helmholtz field W=p-q0+S on r>a, smooth to r=a, with S outgoing, such that on the WHOLE spheres
W(a)=-h_a partial_r U0(a), W(b)=-h_b partial_r U0(b).

(i) For u=0 this range problem has no solution for any overall phase chi, even if arbitrary nonaxisymmetric smooth real velocities are allowed.
(ii) There exist u_* strictly between .08 and .09 and chi_* for which it has a solution with axisymmetric real smooth velocities. In fact both velocities are entire functions of the complex variable mu, real on [-1,1]. The solution uses the full untruncated plane and a genuine outgoing S. Its existence follows from an all-mode inverse, a uniformly invertible finite core plus rigorously bounded infinite tail, and an exact sign-changing compatibility determinant.
(iii) For u=0 and for every u in [.08,.09], the full axisymmetric range equation stated in the proof has exactly one bounded-coefficient candidate for each of the two incident-phase forcing columns after rows 0,1,2 are omitted. Row 0 is exactly redundant. Compatibility of the remaining rows is exactly a real 2 by 2 matrix condition. No finite section is equated with the infinite system.

Rotating and scaling these conclusions yields the same assertion for any of the original fixed k>0,d: radii a/k,b/k, coordinate mu=d dot x/|x|, plane exp(ik d dot x), normal velocities scaled by 1/k. No change in its coefficient is made.

Limit: the incidence q0 is auxiliary. A tangent solution is neither a nonzero-parameter two-wall continuation nor the coefficient-one-plane endpoint. No full-class uniqueness or original counterpair is asserted.


# Proof and complete reproducible certificate

## Hypotheses, dependencies and conventions

All fields are scalar complex solutions of (Delta+1)U=0 in three Euclidean dimensions. Outgoing means the Sommerfeld condition with phase e^(ir). For axisymmetric functions use the UNnormalized expansion sum c_l P_l(mu); multiplication by P_3 is the real matrix M. All statements below are about actual full series. Only after deriving an infinite inverse do we use a finitely supported numerical vector as an approximant with a certified infinite residual. No historical result or verifier verdict is used as a premise. The historical l=0,3 base motivated the test but is reconstructed below in full.

The elementary identities for spherical Bessel functions used here follow from j_0=sin r/r, y_0=-cos r/r, j_1=sin r/r^2-cos r/r, y_1=-cos r/r^2-sin r/r and z_(l+1)=(2l+1)z_l/r-z_(l-1). Their Wronskian j_l y_l'-j_l' y_l=1/r^2 follows from the radial ODE and these small-r formulas. This agrees with NIST DLMF section 10.50, https://dlmf.nist.gov/10.50 (paper_id DLMF, formula_id 10.50.1; no arXiv id). We prove the required estimates below, rather than import an unstated function-space theorem. The shape trace identity is also directly derived below. Potthast 1994, Inverse Problems 10,431-447, DOI 10.1088/0266-5611/10/2/016, theorem 7, was read in its C2 boundary/boundary-integral context: for a fixed Helmholtz incidence the derivative of the scattered field solves the outgoing exterior Dirichlet problem with trace minus the normal velocity times the total normal derivative. Its proof differentiates the combined potential and uses its trace jumps. We do not use that result as a higher-order or nonlinear inverse theorem. Our sphere construction proves the needed first-order trace problem independently.

## 1. Exact physical base

Put q=a/b. Then 0.7<a<0.71, 6.9<b<7, .100<q<.101. The l=0 common zero is immediate from b-a=2*pi. For l=3,
r^4 j_3(r)=(15-6r^2)sin r+(r^3-15r)cos r,
r^4 y_3(r)=-(15-6r^2)cos r+(r^3-15r)sin r.
Since sine and cosine at a and b coincide, the required determinant vanishes exactly when
(b-a)[15(a^2+b^2)-75ab-225-6a^2b^2]=0.
Using ab=T and a^2+b^2=2T+4*pi^2 gives -3(b-a)(2T^2+15T+75-20*pi^2)=0, which is the defining quadratic for T. Thus phi_0 and phi_3 vanish at a,b.

Write E_l=H_l(b)/H_l(a). The Hankel denominator never vanishes for real positive a, by the Wronskian. Precisely
E_0=q, E_3=q^4(15-6b^2)/(15-6a^2), Im E_0=Im E_3=0.
The latter expression is negative. At a, phi_l'=-1/a^2=:gamma. At b for these two indices, phi_l'=-1/(b^2 E_l). Put alpha=-1/(ab), beta=-1/(b^2 E_3). Hence
partial_r U0(a)=e^(i chi)gamma(1+zeta P_3),
partial_r U0(b)=e^(i chi)(alpha+zeta beta P_3).
Here gamma<-2, -.21<alpha<-.20, 8<beta<9. If either complex factor vanishes at real mu, its imaginary part first gives P_3(mu)=0, whereas its real constant term is nonzero. Thus there are no critical normal zeros on either real wall.

The identity phi_l=-i H_l(a)j_l+i j_l(a)H_l proves the stated decomposition. Regular solid Helmholtz modes j_l(r)P_l(mu) extend to entire functions of x; the finite sum q0 is therefore globally entire. The finite outgoing sum s0 is smooth for r>0, obeys radiation and is nonzero since j_0(a)=sin(a)/a>0. Balls of these radii are bounded open smooth obstacles with connected exteriors. The same U0 and s0 restricted to their respective exteriors solve both auxiliary scattering problems, including their whole boundaries.

## 2. Exact full real-wall range equation

If a differentiable real wall r=R+t h_R(mu)+o(t) is a zero wall of U0+tW+o(t), differentiation gives W(R)=-h_R partial_r U0(R). We solve these necessary trace equations as an exact linear PDE problem; their solvability alone is not a nonlinear assertion.

The outgoing continuation of a trace g=sum g_l P_l at r=a is sum g_l H_l(r)/H_l(a) P_l. Consequently its trace at b is E g, with diagonal multiplier E_l. Let
f_l=(2l+1)i^l[j_l(b)-E_l j_l(a)].
This is the exact mismatch of p=exp(i r mu), whose Legendre expansion is the full sum (2l+1)i^l j_l(r)P_l. It follows either by integrating the exponential against P_l using Rodrigues' formula, or by expanding its Taylor series and the regular radial ODE; the leading r^l coefficient fixes the normalization. It is not a Herglotz-density substitute. Because phi_0,phi_3 vanish at both radii, q0(b)=E q0(a). Thus q0 contributes ZERO mismatch.

Set Z=1+zeta P_3, B=alpha+zeta beta P_3, h=h_a, and work with e^(-i chi)W. The full outer trace is
F=e^(-i chi)f-gamma E(Zh).
A real h_b exists exactly when Im(conjugate(B)F)=0 on the real sphere; then h_b=-F/B. Expanding every term gives A(u)h=r(u,f_chi), where
A=alpha e_i+v(alpha e_r M-beta M e_r)
  +u(alpha e_i M+beta M e_i)+(u^2+v^2)beta M e_i M,
r(u,g)=[alpha Im g+u beta M Im g-v beta M Re g]/gamma,
and e_r=Re E, e_i=Im E are real diagonal operators. The coefficient of M e_i M includes ALL intermediate modes. For each fixed row, A has |row-column|<=6.

For g=f and g=-i f solve two real columns. Since e^(-i chi)f=cos(chi)f+sin(chi)(-i f), their linear combination is the correct phase-dependent forcing.

The exact coefficients M_(l+3,l), M_(l+1,l), M_(l-1,l), M_(l-3,l) are, respectively,
5(l+1)(l+2)(l+3)/(2(2l+1)(2l+3)(2l+5));
3l(l+1)(l+2)/(2(2l-1)(2l+1)(2l+5)) for l>=1;
3(l-1)l(l+1)/(2(2l-3)(2l+1)(2l+3)) for l>=2;
5l(l-1)(l-2)/(2(2l-3)(2l-1)(2l+1)) for l>=3.
Terms outside these ranges are omitted. These follow by applying mu P_l=((l+1)P_(l+1)+l P_(l-1))/(2l+1) three times to P_3=(5mu^3-3mu)/2. They are nonnegative, at most one, and sum to one in each column. Moreover M_(n+3,n)>=5/16, directly on multiplying denominators in its displayed formula.

Row zero of A is EXACTLY zero. In its one-M terms the only possible column is 3, and alpha E_0=beta E_3=-1/b^2, with Im E_0=Im E_3=0. The two-M term has sole intermediate index 3, also zero imaginary part. In the forcing f_0=f_3=0 exactly. Thus row zero is redundant for every u and phase; it must not be inverted through roundoff.

## 3. Radial estimates for every l>=32

This section provides the infinite part of the certificate. The script below encloses a,b and the four seed quantities using directed rational/Decimal arithmetic; its output gives, for each x=a,b,
.97 < x y_32(x)/(63 y_31(x)) <1,
1<(-y_32(x))x^33/63!!<2.
Put v_l(x)=-y_l(x) and R_l(x)=x v_l(x)/((2l-1)v_(l-1)(x)). The recurrence is
R_(l+1)=1-x^2/[(2l+1)(2l-1)R_l].
Since x<7, induction gives .97<=R_l<=1 for every l>=32; it also proves v_l>0. The normalized v_l/( (2l-1)!! x^(-l-1)) is multiplied by R_l at each step. The sum of its possible losses beyond l=32 is bounded by
sum_(m=33)^infinity 49/[.97(2m-1)(2m-3)] =49/(2*.97*63)<1/2.
Using product(1-d_m)>=1-sum d_m for 0<=d_m<=1 yields
(1/2)(2l-1)!! x^(-l-1) <= v_l(x) <=2(2l-1)!! x^(-l-1).

The absolutely convergent regular series is
j_l(x)=x^l/(2l+1)!! sum_(n>=0) (-x^2)^n/[2^n n! product_(s=1)^n(2l+2s+1)].
Its absolute sum is <=exp(49/[2(2l+3)])<2 for l>=32. Thus
|j_l(x)|<=2 x^l/(2l+1)!!,
|j_l(x)/v_l(x)|<=4*7^(2l+1)/[(2l+1)!!(2l-1)!!]=:t_l.
At 32, t_32<4.169e-35 by exact rational computation. The subsequent ratio is 49/[(2l+3)(2l+1)]<1. Write H_l=j_l-i v_l. Direct division then gives
Re E_l=(v_l(b)/v_l(a))(1+s_a s_b)/(1+s_a^2)>0,
|Im E_l|/Re E_l=|s_a-s_b|/|1+s_a s_b|<rho:=10^(-18),
where s_x=j_l(x)/v_l(x), |s_x|<=t_l. It also gives, with enormous slack,
.096 <= Re E_(l+1)/Re E_l <= .105=:q_+,
Re E_l>=.2 q^(l+1), |E_l|<=6 q^(l+1).
Indeed the first ratio is q R_(l+1)(b)/R_(l+1)(a) times the quotient of the factors (1+s_a s_b)/(1+s_a^2); the latter differs from one by <10^(-60). The other estimates follow from the factors [1/2,2] in v_l and |s_x|<=t_l. These derivations justify all radial tail bounds, independent of the finite cutoff.

## 4. Shifted rows and bounded infinite inverse

Write row r=n+3, n>=0. For n<32 divide by the fixed nonzero D_n=A_(n+3,n)(0). For n>=32 divide by D_n=A_(n+3,n)(u). Call the normalized matrix Bcal(u), and normalized two-column forcing g. The script certifies all the finite D_n exclude zero. For n>=32, the coefficient with column n has no two-M term, since two multiplications have even parity. For |u|<=.1,
|D_n| >= v beta Re E_n M_(n+3,n) (1-1.001rho)>0.
Here the leading real term v(alpha Re E_(n+3)-beta Re E_n) has one sign because alpha<0<beta, and the u-imaginary perturbation is bounded by rho(|u|/v)(1+(|alpha|/beta)q_+^3) times its beta contribution.

The diagonal of Bcal is one in these tail rows. A one-M row has columns n,n+2,n+4,n+6. Bounding the other three using M<=1, M_(n+3,n)>=5/16 and |alpha|/beta<21/800=:ar gives
Q_re=(16/5)(3 ar q_+^3+q_+^2+q_+^4+q_+^6).
The u-imaginary one-M contribution is at most rho Q_re. The alpha e_i term contributes at most .84rho q_+^3. In the two-M term, every intermediate index is one of n,n+2,n+4,n+6, and there are at most 16 products. Since (u^2+v^2)/v<=.2, its absolute row sum is at most 10.24rho after the same normalization. Therefore the sum of ALL off-diagonal tail entries is bounded by
Q_tail=[Q_re(1+rho)+10.24rho+.84rho q_+^3]/(1-1.001rho)<.035965<.04.
This includes the backward entries with columns n-3,n-1, not just a one-sided triangular tail.

In the first 32 rows, retain all columns through 40. Let H be their first 32 columns and R a finite decimal matrix approximating the inverse of H at a parameter midpoint. Regard every entry of R as an EXACT rational number. The script forms interval enclosures of every entry of I-R H and of the core-to-tail block, and sums absolute upper bounds with directed upward addition. With Pcal=diag(R,I), it proves
||I-Pcal Bcal(u)||_(linfinity->linfinity)<=.288140, ||Pcal||<=5.623
uniformly throughout u in [.08,.09]. At u=0 its bounds are .035965 and 1.591. Separate endpoint preconditioners give still sharper bounds listed in the output.

For clarity, this proves an actual infinite inverse. The core submatrix of I-Pcal Bcal has norm<1, so R H is invertible and hence R is invertible; Pcal is an automorphism of linfinity. K=I-Pcal Bcal has norm<1 by the finite core and the analytic infinite tail together. Thus
Bcal^(-1)=(I-K)^(-1)Pcal=sum_(j>=0)K^j Pcal,
||Bcal^(-1)||<=||Pcal||/(1-||K||).
The entries vary continuously in u in this operator norm, as follows directly from their polynomial u dependence and the uniform nonzero tail denominators with geometric ratios bounded above. Therefore the inverse and the two normalized-forcing solutions vary continuously on [.08,.09].

The forcing lies in linfinity. For l>=32 the plane formula and section 3 give
|f_l|<=16 b^l/(2l-1)!!.
This majorant decreases with l>=32. Each row of M has at most four entries, all <=1. The bounds |alpha|<.21, beta<9, |gamma|>2, |u|+v<=.2 and
|D_n|>.049 q^(n+1)
imply for either forcing column, n>=32,
|g_n|<=20000*70^n/(2n-1)!!.
To see the constant explicitly, the numerator divided by |gamma| is at most (.21+4*.2*9)*16/2=59.28 times b^n/(2n-1)!!, and 59.28/(.049q)<12100<20000; b/q=b^2/a<70. The resulting sequence decreases for n>=35. Thus the construction uses all plane moments and a bounded infinite forcing.

## 5. Rigorous compatibility signs, not finite-section inference

Let h^(0)(u),h^(1)(u) be the exact bounded solutions of rows >=3 for forcing f,-i f. Define the real matrix
C_(r,j)(u)=(A h^(j)-r^(j))_r, r=1,2, j=0,1.
Since row 0 is exactly redundant and all other rows have already been solved, full compatibility is exactly C(u)(cos chi,sin chi)^T=0.

The certificate computes approximants supported in 0<=n<=N=200. These are exact decimal vectors after computation; their method of construction need not be exact. It bounds their TRUE residual in rows n<=N+3 by directed interval arithmetic, retaining all matrix entries. For n>N+3 no vector entry remains in the row because its least column is n-3. The infinite residual there is just the forcing and is bounded by
20000*70^(N+4)/(2(N+4)-1)!!.
The inverse bound in section 4 therefore bounds the global linfinity error of each approximant by less than 3e-63 at the three tested parameters. Multiplying this error by the full absolute row sums of A for rows 1 and 2 encloses the exact compatibility entries. Interval determinant arithmetic gives the following coarse rational consequences of the complete output below:

u=0: det C in (111320,111322);
u=.08: det C in (53365,53367);
u=.09: det C in (-41184,-41181).

It follows that u=0 has no compatible phase. For general nonaxisymmetric hypothetical smooth real velocities, average the entire first-order trace problem over rotations around e_z. The base, incidence, spheres and their complex normal derivatives are invariant. The average remains real, smooth, outgoing and solves the same problem, contradicting the axisymmetric obstruction. This proves statement (i) with its claimed unrestricted velocity scope.

Continuity and the opposite endpoint signs give u_* in (.08,.09) with det C(u_*)=0. Choose any nonzero real kernel vector and normalize it to (cos chi_*,sin chi_*). Its associated bounded sequence h is a full exact solution, including rows 0,1,2. This defines u_* and chi_* by an infinite system and an intermediate-value argument, not by a finite numerical root.

## 6. Smoothness, complete traces and genuine outgoing reconstruction

We must show that bounded coefficient solutions are actual smooth velocities. For a tail row n the only columns below n are n-3,n-1, and only the two-M term contributes to them. Replacing rho by
rho_n=16*7^(2n+1)/[(2n+1)!!(2n-1)!!]
in the preceding estimates shows their absolute row sum is at most 20rho_n, since every intermediate index is >=n. Put H_n=sup_(m>=n)|h_m| and G_n=20000*70^n/(2n-1)!!. For n>=35, the full normalized equation gives
H_n<=G_n+20rho_n||h||_infinity+.04 H_n.
Both majorants decrease, and rho_n/G_n is bounded and tends to zero by its explicit double-factorial ratio. Therefore |h_n|<=C 70^n/(2n-1)!!<=C70^n/n! for some finite C. This proves uniform convergence of all differentiated Legendre series on every compact complex mu set. One elementary bound follows from the Legendre recurrence: for |mu|<=R the polynomials are bounded by (2R+2)^l; Cauchy estimates then handle derivatives. Thus h_a is an entire function of mu and is real on [-1,1].

The same estimates on E_l and the finite multiplication M show that F=e^(-i chi)f-gamma E(Zh) is entire in mu. To justify h_b without division at an unproved complex zero, write G^#(z)=conjugate(G(conjugate(z))) for coefficient conjugation. On the real interval, compatibility says B^# F=B F^#. Both sides are entire; the identity theorem extends this equality to all complex z. The polynomials B=alpha+beta zeta P_3 and B^#=alpha+beta conjugate(zeta)P_3 have NO common zeros: subtraction would give P_3=0 because Im zeta=v!=0, contradicting alpha!=0. Hence at every root of B the entire identity forces F to vanish to at least the same multiplicity. Thus F/B is entire, and h_b=-F/B is real on the real interval. This accounts for all apparent complex phase denominators; no pole was divided away silently.

Finally set g_a=-partial_r U0(a)h_a-[p(a)-q0(a)] and define
S(r,mu)=sum_(l>=0)(g_a)_l H_l(r)/H_l(a) P_l(mu), r>=a.
The coefficients of g_a decay faster than every inverse power. Here is a direct global radiation and regularity check, avoiding a hidden continuation assumption. For every l,
H_l(r)=(-i)^(l+1)e^(ir)/r Q_l(1/r),
Q_l(1/r)=sum_(m=0)^l (l+m)!/[m!(l-m)!] i^m/(2r)^m.
The denominator bound from section 3 is 1/|H_l(a)|<=2a^(l+1)/(2l-1)!! at large l. Put m=l-j. The ratio of the absolute coefficient of r^(-m) in Q_l to (2l-1)!! is
2^j l!(2l-j)!/[(l-j)!j!(2l)!] <=2^j/j!,
because each of the j factors in l!/(l-j)! is no larger than the corresponding factor in (2l)!/(2l-j)!. Consequently
|H_l(a)|^(-1) sum_m |[r^(-m)]Q_l| a^(-m) <=2a exp(2a).
After increasing a constant to cover the finitely many initial l, this bounds the radial polynomial uniformly for EVERY r>=a. Each fixed number of radial differentiations adds at most a constant times a power of l (r>=a>0); each fixed number of spherical derivatives does the same. Hence the full outgoing series and all such derivatives converge normally on compact subsets including r=a and solve the Helmholtz equation termwise. For radiation, r(partial_r-i)S is the sum of its polynomial terms differentiated together with 1/r. Each fixed l term tends to zero as r tends to infinity; for all r>=a its absolute value is bounded by C(l+1)|(g_a)_l|. Since |P_l(mu)|<=1 on the real sphere, dominated convergence gives the Sommerfeld condition uniformly in angle. This is a genuine outgoing solution on the full exterior, with no exterior singularity or arbitrary source inserted.

By construction W=p-q0+S has the exact inner trace. Its propagated outer trace is exactly e^(i chi)F, hence is -partial_r U0(b)h_b on the WHOLE outer sphere. This completes (ii) and (iii). For general k,d rotate and scale x to y=k O^T x with Oe_z=d; the Helmholtz and outgoing equations transform as asserted, normals are scaled by k, and the incident plane becomes exactly exp(ik d dot x), still of coefficient one.

## 7. Reproducibility and precise limit

The self-contained standard-library script below was executed with the already installed Python interpreter, exit 0; its full output follows. Decimal interval operations are directed outward at 100 digits. Pi is enclosed by Machin's identity and exact rational alternating arctangent tails. Sine/cosine use 201 Taylor terms and the rigorous remainder 8^402/402!. The j_l series is summed to n=200 with a geometric remainder using the upper next-term ratio 64/[402(2l+403)]<1. The y_l recurrence is exact interval propagation. Exact identities replace E_0,E_3 and f_0,f_3. Finite Gaussian eliminations produce approximants and preconditioners only; all their conclusions are subsequently proved by interval residual/norm checks. The analytic infinite-tail estimates above are essential carrying parts of the proof. To replay, run the appended code as cert.py in a writable isolated directory; it writes CERT.json and prints the identical mathematical certificate (formatting timestamps are not used).

No theorem of nonlinear continuation is being assumed. The FIRST UNPROVED PHYSICAL IMPLICATION after this result is extension of the compatible direction at u_*,chi_* to a nonzero-parameter pair with globally entire common incidence and real whole zero walls. Reaching the original coefficient-one plane remains downstream and cannot be inferred from this tangent direction. The u=0 obstruction is local to its stated base and phases; it does not exclude the repaired base, old canonical families or general physical counterpairs.

## Appendix A: complete directed certificate source

```python
from decimal import Decimal as D, Context, ROUND_FLOOR, ROUND_CEILING, getcontext
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import json,time
getcontext().prec=100
DN=Context(prec=100,rounding=ROUND_FLOOR);UP=Context(prec=100,rounding=ROUND_CEILING)
class I:
    def __init__(self,a,b=None):
        if isinstance(a,I):self.lo,self.hi=a.lo,a.hi;return
        if isinstance(a,F):self.lo=DN.divide(D(a.numerator),D(a.denominator));self.hi=UP.divide(D(a.numerator),D(a.denominator));return
        self.lo=D(a);self.hi=D(a if b is None else b)
    def __add__(x,y):
        y=I(y);return I(DN.add(x.lo,y.lo),UP.add(x.hi,y.hi))
    __radd__=__add__
    def __neg__(x):return I(DN.minus(x.hi),UP.minus(x.lo))
    def __sub__(x,y):return x+-I(y)
    def __rsub__(x,y):return I(y)+-x
    def __mul__(x,y):
        y=I(y);v=[(a,b) for a in [x.lo,x.hi] for b in [y.lo,y.hi]]
        return I(min(DN.multiply(a,b) for a,b in v),max(UP.multiply(a,b) for a,b in v))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=I(y);assert not y.lo<=0<=y.hi
        return x*I(DN.divide(D(1),y.hi),UP.divide(D(1),y.lo))
    def __rtruediv__(x,y):return I(y)/x
    def __pow__(x,n):
        if n<0:return I(1)/(x**(-n))
        r=I(1)
        while n:
            if n&1:r=r*x
            n//=2
            if n:x=x*x
        return r
    def sqrt(x):
        assert x.lo>=0
        return I(x.lo.sqrt().next_minus(),x.hi.sqrt().next_plus())
    def mag(x):return max(x.lo.copy_abs(),x.hi.copy_abs())
    def mid(x):return (x.lo+x.hi)/2
    def out(x):return [str(x.lo),str(x.hi)]
def atan_bounds(q,N=200):
    z=F(1,q);s=sum(((-1)**j*z**(2*j+1)/F(2*j+1) for j in range(N)),F(0));t=z**(2*N+1)/F(2*N+1)
    return s,s+t
l5,h5=atan_bounds(5);l239,h239=atan_bounds(239)
# Use exact rational endpoints, each converted outwards.
PI=I(I(16*l5-4*h239).lo,I(16*h5-4*l239).hi)
T=(-15+(160*PI*PI-375).sqrt())/4
a=-PI+(PI*PI+T).sqrt();b=a+2*PI;q=a/b
assert I('.100').lo<q.lo and q.hi<I('.101').hi
assert D('.7')<a.lo<a.hi<D('.71') and D('6.9')<b.lo<b.hi<D(7)
def trig(x):
    sn=st=x;co=ct=I(1)
    for j in range(1,201):
        st=st*(-x*x)/((2*j)*(2*j+1));ct=ct*(-x*x)/((2*j-1)*(2*j))
        sn=sn+st;co=co+ct
    e=I(F(8**402,factorial(402)))
    return sn+I(-e.hi,e.hi),co+I(-e.hi,e.hi)
def jy(x,N):
    sx,cx=trig(x);ys=[-cx/x,-cx/(x*x)-sx/x]
    for l in range(1,N):ys.append((2*l+1)*ys[-1]/x-ys[-2])
    js=[];pref=I(1)
    for l in range(N+1):
        if l:pref=pref*x/(2*l+1)
        term=sm=I(1)
        for n in range(1,201):
            term=term*(-x*x)/(2*n*(2*l+2*n+1));sm=sm+term
        rat=I(64)/(402*(2*l+403));rem=I(term.mag())*rat/(1-rat)
        js.append(pref*(sm+I(-rem.hi,rem.hi)))
    return js,ys
L=32;N=200;lim=N+18
ja,ya=jy(a,lim);jb,yb=jy(b,lim)
er=[];ei=[]
for l in range(lim+1):
    den=ja[l]*ja[l]+ya[l]*ya[l]
    er.append((jb[l]*ja[l]+yb[l]*ya[l])/den);ei.append((yb[l]*ja[l]-jb[l]*ya[l])/den)
er[0]=q;er[3]=q**4*(15-6*b*b)/(15-6*a*a);ei[0]=ei[3]=I(0)
alpha=-1/(a*b);beta=-1/(b*b*er[3]);gamma=-1/(a*a);v=I('.1')
assert D('-.21')<alpha.lo<alpha.hi<D('-.20') and D(8)<beta.lo<beta.hi<D(9) and D('-2.1')<gamma.lo<gamma.hi<D(-2)
def df(n):
    r=1
    for j in range(n,0,-2):r*=j
    return r
radial_checks=[]
for x,j,y in [(a,ja,ya),(b,jb,yb)]:
    rat=x*y[L]/((2*L-1)*y[L-1]);norm=(-y[L])*x**(L+1)/df(2*L-1)
    assert I('.97').lo<rat.lo and rat.hi<1
    assert 1<norm.lo<norm.hi<2
    radial_checks.append({'ratio32':rat.out(),'normalized_y32':norm.out()})
small=I(F(4*7**65,df(65)*df(63)))
assert small.hi<D('1e-20')
rho=I('1e-18');qp=I('.105');ar=I(F(21,800))
Qre=I(F(16,5))*(3*ar*qp**3+qp**2+qp**4+qp**6)
Qtail=(Qre*(1+rho)+I('10.24')*rho+I('.84')*rho*qp**3)/(1-I('1.001')*rho)
assert Qtail.hi<D('.04')
def mc(l):
    r={l+3:F(5*(l+1)*(l+2)*(l+3),2*(2*l+1)*(2*l+3)*(2*l+5))}
    if l>=1:r[l+1]=F(3*l*(l+1)*(l+2),2*(2*l-1)*(2*l+1)*(2*l+5))
    if l>=2:r[l-1]=F(3*(l-1)*l*(l+1),2*(2*l-3)*(2*l+1)*(2*l+3))
    if l>=3:r[l-3]=F(5*l*(l-1)*(l-2),2*(2*l-3)*(2*l-1)*(2*l+1))
    assert sum(r.values())==1 and all(x>=0 for x in r.values())
    return {j:I(x) for j,x in r.items()}
M=[mc(l) for l in range(lim+1)]
def mm(r,c):return M[c].get(r,I(0)) if 0<=c<=lim else I(0)
fr=[];fi=[]
for l in range(lim+1):
    xx=(2*l+1)*(jb[l]-er[l]*ja[l]);yy=-(2*l+1)*ei[l]*ja[l]
    if l in (0,3):xx=yy=I(0)
    fr.append([xx,-yy,-xx,yy][l%4]);fi.append([yy,xx,-yy,-xx][l%4])
def A(r,c,u):
    if r==0:return I(0)
    z=alpha*ei[r] if r==c else I(0)
    z=z+v*(alpha*er[r]-beta*er[c])*mm(r,c)+u*(alpha*ei[r]+beta*ei[c])*mm(r,c)
    z=z+(u*u+v*v)*beta*sum((mm(r,j)*ei[j]*mm(j,c) for j in M[c]),I(0))
    return z
def rhs(r,u,ph=0):
    if r==0:return I(0)
    rr,ii=(fr,fi) if ph==0 else (fi,[-x for x in fr])
    return (alpha*ii[r]+u*beta*sum((mm(r,c)*ii[c] for c in range(max(0,r-3),r+4)),I(0))-v*beta*sum((mm(r,c)*rr[c] for c in range(max(0,r-3),r+4)),I(0)))/gamma
D0=[A(n+3,n,I(0)) for n in range(L)]
assert all(not d.lo<=0<=d.hi for d in D0)
def row(n,u):
    r=n+3;den=D0[n] if n<L else A(r,n,u)
    return {c:A(r,c,u)/den for c in range(max(0,n-3),n+10)},[rhs(r,u,ph)/den for ph in [0,1]]
def invert(mat):
    m=len(mat);a=[r[:]+[D(i==j) for j in range(m)] for i,r in enumerate(mat)]
    for j in range(m):
        z=max(range(j,m),key=lambda i:abs(a[i][j]));assert a[z][j]!=0
        a[z],a[j]=a[j],a[z];pv=a[j][j]
        for c in range(2*m):a[j][c]/=pv
        for i in range(m):
            if i==j:continue
            f=a[i][j]
            if f:
                for c in range(2*m):a[i][c]-=f*a[j][c]
    return [r[m:] for r in a]
def precondition(ul,uh):
    ui=I(ul,uh);um=I((D(ul)+D(uh))/2)
    hm=[row(n,um)[0] for n in range(L)]
    R=invert([[hm[n].get(c,I(0)).mid() for c in range(L)] for n in range(L)])
    hh=[row(n,ui)[0] for n in range(L)]
    mx=D(0);pmax=D(1)
    for i in range(L):
        sm=D(0);ps=D(0)
        for vv in R[i]:ps=UP.add(ps,vv.copy_abs())
        pmax=max(pmax,ps)
        for c in range(L+9):
            val=sum((I(R[i][j])*hh[j].get(c,I(0)) for j in range(L)),I(0))
            if c==i:val=val-1
            sm=UP.add(sm,val.mag())
        mx=max(mx,sm)
    return max(mx,Qtail.hi),pmax
cells=[]
def cover(lo,hi,depth=0):
    qq,pp=precondition(lo,hi)
    if qq<D('.8'):
        cells.append({'u':[str(lo),str(hi)],'q':str(qq),'Pnorm':str(pp)});return
    assert depth<12
    mid=(lo+hi)/2;cover(lo,mid,depth+1);cover(mid,hi,depth+1)
cover(D('.08'),D('.09'))
q0,p0=precondition(D(0),D(0));assert q0<1
def solve_point(u):
    rr=[row(n,I(u)) for n in range(N+1)]
    mat=[[r.get(c,I(0)).mid() for c in range(N+1)]+[g[0].mid(),g[1].mid()] for r,g in rr]
    for j in range(N+1):
        z=max(range(j,N+1),key=lambda i:abs(mat[i][j]));assert mat[z][j]!=0
        mat[j],mat[z]=mat[z],mat[j];pv=mat[j][j]
        for i in range(j+1,N+1):
            f=mat[i][j]/pv
            if f:
                for c in range(j,N+3):mat[i][c]-=f*mat[j][c]
    hs=[]
    for ph in [0,1]:
        h=[D(0)]*(N+1)
        for j in range(N,-1,-1):h[j]=(mat[j][N+1+ph]-sum(mat[j][c]*h[c] for c in range(j+1,N+1)))/mat[j][j]
        hs.append(h)
    qq,pp=precondition(D(u),D(u));assert qq<1
    errors=[];compat=[]
    tail=I(F(20000*70**(N+4),df(2*(N+4)-1)))
    for ph,h in enumerate(hs):
        residual=tail.hi
        for n in range(N+4):
            r,g=row(n,I(u));z=sum((val*I(h[c]) for c,val in r.items() if c<=N),I(0))-g[ph]
            residual=max(residual,z.mag())
        err=(I(pp)*I(residual)/(1-I(qq))).hi
        errors.append(str(err));col=[]
        for r in [1,2]:
            z=sum((A(r,c,I(u))*I(h[c]) for c in range(r+7)),I(0))-rhs(r,I(u),ph)
            rowsum=sum((I(A(r,c,I(u)).mag()) for c in range(r+7)),I(0))
            ee=(rowsum*I(err)).hi;col.append(z+I(-ee,ee))
        compat.append(col)
    det=compat[0][0]*compat[1][1]-compat[1][0]*compat[0][1]
    return {'u':str(u),'inverse_q':str(qq),'inverse_Pnorm':str(pp),'global_solution_errors':errors,'compatibility_matrix':[[compat[0][j].out(),compat[1][j].out()] for j in [0,1]],'determinant':det.out()}
answers=[solve_point(x) for x in ['0','.08','.09']]
assert D(answers[0]['determinant'][0])>0
assert D(answers[1]['determinant'][0])>0 and D(answers[2]['determinant'][1])<0
out={'scope':'Directed Decimal finite certificate WITH separately proved full infinite-tail bounds; not an original counterpair or nonlinear path','precision':100,'L':L,'N':N,'pi':PI.out(),'a':a.out(),'b':b.out(),'q':q.out(),'alpha':alpha.out(),'beta':beta.out(),'gamma':gamma.out(),'radial_tail_seeds':radial_checks,'j_over_y_uniform_seed_bound':small.out(),'analytic_tail_row_bound':Qtail.out(),'all_parameter_cells':cells,'endpoint_certificates':answers,'claims_checked':['original epsilon=.1 mixing has no compatible overall phase','some real mixing u in (.08,.09) has a nonzero real compatibility vector','full row>=3 inverse on bounded coefficient sequences throughout the repair interval'],'does_not_claim':['nonlinear path','pure-plane endpoint','original full uniqueness','exact original counterpair']}
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
p.joinpath('CERT.json').write_bytes((json.dumps(out,indent=2)+'\n').encode('utf-8'))
print(json.dumps(out),flush=True)

```

## Appendix B: complete actual output

```json
{
  "scope": "Directed Decimal finite certificate WITH separately proved full infinite-tail bounds; not an original counterpair or nonlinear path",
  "precision": 100,
  "L": 32,
  "N": 200,
  "pi": [
    "3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117067",
    "3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117068"
  ],
  "a": [
    "0.704804705259230243824485754893494000836418927726539229208717568279504083773110362490012194850192280",
    "0.704804705259230243824485754893494000836418927726539229208717568279504083773110362490012194850192287"
  ],
  "b": [
    "6.987990012438816720749772521452499769230757726476750871158606752895136896345528359746081845534426414",
    "6.987990012438816720749772521452499769230757726476750871158606752895136896345528359746081845534426423"
  ],
  "q": [
    "0.1008594322551489414615376045067620592042434319475207964140900899249305032255113667761393937781120018",
    "0.1008594322551489414615376045067620592042434319475207964140900899249305032255113667761393937781120031"
  ],
  "alpha": [
    "-0.2030387493488887090247013086986239688179432566060359804845920198662733890015687485851625536241582381",
    "-0.2030387493488887090247013086986239688179432566060359804845920198662733890015687485851625536241582357"
  ],
  "beta": [
    "8.556250789232792631937238344593620326239631899695918110981146283368618920417996312008427894582292314",
    "8.556250789232792631937238344593620326239631899695918110981146283368618920417996312008427894582292893"
  ],
  "gamma": [
    "-2.013086379816731965571879367675858605702834063314654403756172574933094783112172070726576120821033387",
    "-2.013086379816731965571879367675858605702834063314654403756172574933094783112172070726576120821033346"
  ],
  "radial_tail_seeds": [
    {
      "ratio32": [
        "0.9998707212449363778198173953922785675757211757938101247347995023509397552853792026055859972696399577",
        "0.9998707212449363778198173953922785675757211757938101247347995023509397552853792026055859972696408594"
      ],
      "normalized_y32": [
        "1.003950495283112624585883324338585052828847927259446058040505275293817912001265829571036559092535717",
        "1.003950495283112624585883324338585052828847927259446058040505275293817912001265829571036559092536507"
      ]
    },
    {
      "ratio32": [
        "0.9871158262102279856866178411534663191263153171953457036839820619669111315249900593131857182111486249",
        "0.9871158262102279856866178411534663191263153171953457036839820619669111315249900593131857182179690515"
      ],
      "normalized_y32": [
        "1.477072566534221601515419992990368442617012966205428696535574377955426248909972172859118570786594132",
        "1.477072566534221601515419992990368442617012966205428696535574377955426248909972172859118570791761964"
      ]
    }
  ],
  "j_over_y_uniform_seed_bound": [
    "4.168201039760292306366924040551600505283619360506018940440024643788670797184290300884438827320110562E-35",
    "4.168201039760292306366924040551600505283619360506018940440024643788670797184290300884438827320110563E-35"
  ],
  "analytic_tail_row_bound": [
    "0.03596497180605001031293831358390606032325125189748996638357450314938745634995807765253684380630803573",
    "0.03596497180605001031293831358390606032325125189748996638357450314938745634995807765253684380630803577"
  ],
  "all_parameter_cells": [
    {
      "u": [
        "0.08",
        "0.09"
      ],
      "q": "0.2881397071742038577750707123334892247116331732908686781633150896900384453736705587196238800294917572",
      "Pnorm": "5.622419962421829136457941107352951803864142028495663944838001684296034827242608186888035954103834035"
    }
  ],
  "endpoint_certificates": [
    {
      "u": "0",
      "inverse_q": "0.03596497180605001031293831358390606032325125189748996638357450314938745634995807765253684380630803577",
      "inverse_Pnorm": "1.590629539022940470490006009023026097895933010257295938400458788006999245211255643956667403419788609",
      "global_solution_errors": [
        "6.158587717796771434068376863876734591180598834635218143296318128643092771727313507227985217944977672E-64",
        "6.158587717796771434068376863876734591180598834635218143296318128643092771727313507227985217944977672E-64"
      ],
      "compatibility_matrix": [
        [
          [
            "224.1498656520613005011798870853453605223152113179250062487846101554912379820910936480148427170461966",
            "224.1498656520613005011798870853453605223152113179250062487846101555036377917741106008492434162048383"
          ],
          [
            "63.72906375616972607651908655424292485190547242653325925460363623911027155170745558631496203022496237",
            "63.72906375616972607651908655424292485190547242653325925460363623912267136139047253914936272937419270"
          ]
        ],
        [
          [
            "-952.7929324055140163734413179773415049614787138424568567943242395360088847535287893860179738447320223",
            "-952.7929324055140163734413179773415049614787138424568567943242395359867785164148254441258163929568033"
          ],
          [
            "225.7428472922699881107194048987711179811471975534041951091474460549839376555229957099710852817913232",
            "225.7428472922699881107194048987711179811471975534041951091474460550060438926369596518632427335582419"
          ]
        ]
      ],
      "determinant": [
        "111320.8304281750229643731555691184771191575148777314199810465040467368403706193609466524657415102483",
        "111320.8304281750229643731555691184771191575148777314199810465040467578179098658519054941555185826476"
      ]
    },
    {
      "u": ".08",
      "inverse_q": "0.03596497180605001031293831358390606032325125189748996638357450314938745634995807765253684380630803577",
      "inverse_Pnorm": "4.571314965046889298450421243957448594413482792108510375043919434804336693488214702975292940828228944",
      "global_solution_errors": [
        "1.769918356678545396010221613622750401965458081247359466674693910742000568773386562577888409011191896E-63",
        "1.769918356678545396010221613622750401965458081247359466674693910742000568773386562577888409011191896E-63"
      ],
      "compatibility_matrix": [
        [
          [
            "240.3564153153079715930124780075796553566755019951906829578327903841902004514587194444007852759647242",
            "240.3564153153079715930124780075796553566755019951906829578327903842247274943748372569235354493890144"
          ],
          [
            "262.3371373481670294119868007427536673702856165091475597149535964415057679652906244403282975557053163",
            "262.3371373481670294119868007427536673702856165091475597149535964415402950082067422528510477291270878"
          ]
        ],
        [
          [
            "-871.9835759964665575888594111727591391247286163227697403678050496203789190467686231120424179794701805",
            "-871.9835759964665575888594111727591391247286163227697403678050496202712852062419842238085101648781661"
          ],
          [
            "-729.6980089733110527237555687605326952682514078662740920109877858931845482547173242085848113581394018",
            "-729.6980089733110527237555687605326952682514078662740920109877858930769144141906853203509035435476571"
          ]
        ]
      ],
      "determinant": [
        "53366.0774419884157874458011229187902875846758069886109056614255877264626947395792698285711706296777",
        "53366.0774419884157874458011229187902875846758069886109056614255878358708612429363958901963325962370"
      ]
    },
    {
      "u": ".09",
      "inverse_q": "0.03596497180605001031293831358390606032325125189748996638357450314938745634995807765253684380630803577",
      "inverse_Pnorm": "7.280886747353186516169610379696510538416632609924687269422862952828663247157636328964330231423309480",
      "global_solution_errors": [
        "2.819008360957637511415153833031474278199414460819852390167142982876370538670792685803513708375163824E-63",
        "2.819008360957637511415153833031474278199414460819852390167142982876370538670792685803513708375163824E-63"
      ],
      "compatibility_matrix": [
        [
          [
            "202.2023706919754027288900288302084998153451111157748787233876534915078204531972332120026439066957757",
            "202.2023706919754027288900288302084998153451111157748787233876534915645654846741471287952342640993072"
          ],
          [
            "317.5480269883941351282002085582324996039527899914588150575444044058568768213358101457901361443716836",
            "317.5480269883941351282002085582324996039527899914588150575444044059136218528127240625827265017890210"
          ]
        ],
        [
          [
            "-406.5821477158488272500985065877471006457659161155985704033526296199523665171055423182553508451872153",
            "-406.5821477158488272500985065877471006457659161155985704033526296197722068454175586471185155896881976"
          ],
          [
            "-842.1869665783575646382166312188093294847839072761600131740501694357080554244752378387831332861912680",
            "-842.1869665783575646382166312188093294847839072761600131740501694355278957527872541676462980306817950"
          ]
        ]
      ],
      "determinant": [
        "-41182.8423921557413905004854395165176762165355455985157626892427494419727505026883655293265014678603",
        "-41182.8423921557413905004854395165176762165355455985157626892427492774732467988713854638358854078896"
      ]
    }
  ],
  "claims_checked": [
    "original epsilon=.1 mixing has no compatible overall phase",
    "some real mixing u in (.08,.09) has a nonzero real compatibility vector",
    "full row>=3 inverse on bounded coefficient sequences throughout the repair interval"
  ],
  "does_not_claim": [
    "nonlinear path",
    "pure-plane endpoint",
    "original full uniqueness",
    "exact original counterpair"
  ]
}

```




# New proof of the actual-source bridge

The complete carrying physical base and inverse, with their full certificate, precede this proof. They are proof text, not verdict premises. No historical assertion concerning nonlinear continuation is imported. Throughout this proof a dot between complex vectors is bilinear; absolute vector norms are Hermitian. In particular |sqrt(z dot z)| is NOT identified with the Hermitian norm of z.

## 1. A small complex radial exterior problem

For a complex C2 function r on the real unit sphere close to the positive constant a, put X(theta)=r(theta)theta and
N(theta)=r(theta)^2 theta-r(theta) grad_S r(theta), J(theta)=sqrt(N dot N).
Use the square root near a^2. N dOmega is the oriented normal area element, and J dOmega the area element, at real positive r. Set G(x,y)=exp(i R)/(4pi R), R=sqrt((x-y) dot (x-y)), on the branch near a|theta-omega| when x=X(theta),y=X(omega). Define the pulled-back combined operator
T_r=1/2 I+K_r-i V_r,
K_r phi(theta)=integral N(omega) dot grad_y G(X(theta),X(omega)) phi(omega)dOmega,
V_r phi(theta)=integral G(X(theta),X(omega)) J(omega)phi(omega)dOmega.

Here are direct operator estimates and branch checks. The C1 distance from X to a theta is small, so
|(X(theta)-X(omega)) dot (X(theta)-X(omega))-a^2|theta-omega|^2| <= C delta |theta-omega|^2.
Take delta small enough that the ratio to a^2|theta-omega|^2 lies in |z-1|<1/2. The branch R is then globally fixed by its convergent square-root series; |R| is bounded above and below by positive constants times |theta-omega|. This remains true for complex deformations, without conjugating their coefficients. The identity N(omega) dot dX_omega(v)=0 for tangent v, followed by the C2 Taylor remainder in a sphere chart, gives
|N(omega) dot (X(theta)-X(omega))| <= C |theta-omega|^2.
The difference from the sphere expression satisfies the same estimate with factor delta. For non-near pairs compactness gives the identical bound after increasing C. Since grad_y G is a scalar multiple of (x-y) exp(iR)(1-iR)/R^3, both kernel differences from their sphere kernels are bounded by C delta/|theta-omega|. The kernels themselves have bound C/|theta-omega|. Also J and N are holomorphic functions of r and its first derivatives, uniformly near a.

Schur's estimate, proved by Cauchy-Schwarz with kernel weights and then Fubini, bounds the L2 operator norm by the square root of the two absolute integral suprema. The integral of |theta-omega|^-1 on S2 is uniformly finite. Therefore
||T_r-T_a||_(L2->L2)<=C delta.                                     (1)
For holomorphic C2-valued r, the operators are holomorphic in operator norm: remove |theta-omega|<h, where Schur gives a uniform O(h) error, use ordinary holomorphy for the nonsingular cutoff kernels, and let h decrease to zero. This also proves compactness of K_a and V_a by approximating by continuous kernels. No assumption of analytic boundary densities has entered.

The inverse at the sphere is explicit. The addition formula for the outgoing fundamental solution is
G(x,a omega)=i sum_(l,m) j_l(a)H_l(|x|)Y_lm(x/|x|) conjugate(Y_lm(omega)), |x|>a.
It follows by projecting the fundamental solution onto orthonormal harmonics, solving the two radial ODEs, and matching the radial derivative jump -delta using j_l H_l'-j_l' H_l=i/r^2. Differentiation in source radius gives the double-layer coefficients. Thus T_a acts on degree l by
tau_l=i a^2 H_l(a)[j_l'(a)-i j_l(a)].                              (2)
For a>0, H_l(a) is nonzero by the same Wronskian. The real functions j_l,j_l' cannot both vanish at a, by uniqueness of their radial ODE with zero Cauchy data. Hence tau_l!=0. The convergent j_l power series and the finite Hankel polynomial, both displayed in the carrying proof, give for fixed a
j_l(a)=a^l/D_l(1+O(1/l)), H_l(a)=-i(2l-1)!!a^(-l-1)(1+O(1/l)),
j_l'(a)=l a^(l-1)/D_l(1+O(1/l)).
The derivative estimate follows either by differentiating the absolutely convergent j_l series or its recurrence. Consequently tau_l tends to 1/2. Equations (2) and orthogonality prove bounded invertibility of T_a on L2, with no resonance exception. Taking delta smaller in (1), the actual Neumann series around T_a gives T_r^-1, holomorphic and uniformly bounded.

For real smooth r, the potential (D-i S)phi with phi=-T_r^-1(q composed with X) is the outgoing Dirichlet scattered field. To fix the trace convention, the local planar singular part of grad_y(1/(4pi|x-y|)) integrated from the exterior gives +phi/2; the complementary integral is K. This follows by integrating epsilon/(4pi(|v|^2+epsilon^2)^(3/2)) over a tangent disk and taking epsilon to zero; the error from a C2 graph is weakly singular as above. The single layer is continuous. These identities hold first for smooth densities and then in L2 trace by density and the bounded operators. Thus the exterior trace is T_r phi=-q. The potential is outgoing, because its sources occupy a bounded real surface. Exterior uniqueness follows by Green's identity and the outgoing spherical expansion: the imaginary flux at infinity is the sum of the squared outgoing coefficients, so homogeneous zero boundary trace forces all coefficients zero and then unique continuation gives zero throughout the connected exterior. It follows that this potential is exactly the physical field, with its usual smooth regularity up to a smooth boundary. This reasoning also identifies the continuation in complex parameters uniquely from real parameters; it does not postulate a physical obstacle at complex parameters.

## 2. Complex rotations of the ACTUAL source

Let R_z be the rotation about the y-axis through complex angle z. For real theta, (R_z theta)_3 lies in closure(E_eta) when |Im z|<=eta: its real and imaginary components are linear combinations of two orthogonal real components of theta, with factors cosh(Im z),sinh(Im z). Since eta<L, Cauchy estimates on E_L show that
r_z(theta)=rho((R_z theta)_3)
is holomorphic as a C2(S2)-valued function in a slightly larger strip, and ||r_z-a||_C2<=C_(eta,L)||rho-a||_E_L there. It is 2pi-periodic in Re z. The smallness in section 1 is therefore uniform on |Im z|<=eta. The incident field for the rotated problem is q_z(x)=q(R_z x). Its trace is bounded by M as defined in the statement (shrink epsilon so |r_z|<A). Thus the actual continued combined density satisfies ||phi_z||_L2<=C M for every such z. This density was obtained by inversion of the exterior equation, not prescribed independently.

The degree-l outgoing coefficient vector of the continued potential is
c_lm(z)=i integral phi_z(omega){N_z dot grad_y[j_l(|y|) conjugate(Y_lm(y/|y|))]-i J_z j_l(|y|)conjugate(Y_lm(y/|y|))}dOmega, y=r_z(omega)omega.       (3)
Conjugation here conjugates the FIXED harmonic coefficients, not the complex point y. The radial branch at the source is r_z, close to a. Formula (3) follows by differentiating the addition formula; it also defines the holomorphic moments directly at complex z. The regular solid Helmholtz functions in braces are entire, so no source pole is introduced.

Uniformly on |r_z|<A with |r_z|>a/2, the j_l series bounds its value by C A^l/D_l and its first derivative by C(l+1)A^l/D_l (the constant absorbs a^-1). On the real sphere the addition theorem and its differentiated version give
sum_m |Y_lm|^2=(2l+1)/(4pi),
sum_m |grad_S Y_lm|^2=l(l+1)(2l+1)/(4pi).
The latter follows by rotational invariance of the sum and integration of -Delta_S Y_lm=l(l+1)Y_lm. Inserting these bounds in (3), using the bounded N_z,J_z and Cauchy-Schwarz, gives, with deliberately loose polynomial power,
||c_l(z)||_2<=C M (l+1)^3 A^l/D_l.                               (4)

For real z, covariance of the physical exterior equation and its uniqueness give s_z(x)=s_0(R_z x). Each finite degree vector therefore transforms by the harmonic rotation matrix of degree l. Both sides of that finite-vector equality are holomorphic in z, by (3); the identity theorem extends it to the entire connected strip. Since the original field is axisymmetric, its sole coefficient in degree l is c_l=c_l0(0). At z=i eta,
||c_l(i eta)||_2=|c_l| sqrt(P_l(cosh(2eta))).                      (5)
For clarity, this normalization is exact. Orthogonality and the addition theorem give
integral P_l(v dot theta)P_l(w dot theta)dOmega=4pi P_l(v dot w)/(2l+1)
for real unit v,w. Both sides are polynomials and extend to complex unit vectors. Taking v=R_(i eta)^T e_z and w=conjugate(v), and using v dot w=cosh(2eta), proves (5) with the stated normalized Y_l0.

The elementary Laplace integral
P_l(cosh(2eta))=pi^-1 integral_0^pi [cosh(2eta)+sinh(2eta)cos t]^l dt
follows from the Legendre generating function by integrating a geometric series. On 0<=t<=(l+1)^-1/2 the bracket is at least exp(2eta)(1-c_eta/(l+1)), with 0<c_eta<1/2. Bernoulli's inequality then makes its lth power at least exp(2l eta)/2. Hence
P_l(cosh(2eta))>=exp(2l eta)/(2pi sqrt(l+1)).                     (6)
Combining (4)--(6) yields assertion 1 with power 4. There is no unsigned substitution for a selected high-degree source: the estimate follows from the exact vector covariance of the actual source.

Put sigma=A exp(-eta). On every compact real radial interval r>=r_min>sigma the finite Hankel polynomial gives |H_l(r)|<=C (2l-1)!!r^(-l-1), uniformly in l. This follows also from its reversed finite sum with coefficients bounded by C^j/j!, as in the carrying proof. Any fixed spatial derivative adds only a polynomial in l and constants depending on r_min and the compact interval. Therefore the full outgoing series, with all Cartesian derivatives, converges normally on compact subsets of |x|>sigma; use local spherical charts, or homogeneous harmonic polynomials, to include the poles. It solves the original THREE-dimensional Helmholtz equation there, and agrees with the actual physical field for sufficiently large real r by (3) at z=0. Its original outgoing behavior and far field are thus unchanged. This is stronger than an off-axis meridian continuation and uses no removability assumption at the axis.

## 3. From the annular map to a regular radial graph, with variable Q

Write the meridian circle parameter as w=Q z and define on an inversion-symmetric compact annulus in z
A_Phi(z)=Phi(Qz)/(bQz),
R(z)=bQ sqrt(A_Phi(z)A_Phi(1/z)),
Zeta(z)=z sqrt(A_Phi(z)/A_Phi(1/z)).                             (7)
All square roots are the branches close to 1. Then Phi(Qz)=R(z)Zeta(z), Phi(Q/z)=R(z)/Zeta(z), and the complex axial coordinate divided by radius is J(Zeta), J(w)=(w+w^-1)/2. At Phi=bw, R=bQ and Zeta=z. If 0<L1<L0 and Qe^(-L0)>r0, Qe^(L0)<r1, uniform smallness of Phi-bw on the given annulus makes Zeta and its derivative uniformly close to the identity on closure{e^-L0<=|z|<=e^L0}. Its inverse z=z(Zeta) exists on the smaller annulus e^-L1<|Zeta|<e^L1 and is holomorphic and close to the identity. Here is a precise elementary justification: on a fixed small disk centered at any point of the smaller annulus, the equation z=Zeta-[Zeta(z)-z] is a contraction, with a uniform margin and derivative <1/2; the resulting local inverses agree by injectivity. Injectivity on the compact annulus follows from a uniform bound on the difference quotient of the perturbation, obtained from local derivative bounds and compactness for separated pairs.

The identities Zeta(1/z)=1/Zeta(z) and R(1/z)=R(z) imply that R(z(Zeta)) is invariant under Zeta->1/Zeta. It consequently descends to a holomorphic radial function rho(mu) on E_L1. At Zeta=1 or -1 there is no branch singularity: write Zeta=exp(s) or -exp(s), so the invariant holomorphic function is even in s; J(Zeta)=+/-cosh(s), and s^2 is holomorphic in mu-1 or mu+1 locally. This also proves Cartesian smoothness at the two poles. On the real circle this is exactly the radial graph of the revolved meridian curve. Its radius is positive and close to bQ, so it bounds an analytic ball with connected exterior. The angular change is a diffeomorphism by the same near-identity estimates. Norms of rho-bQ on a smaller ellipse tend uniformly to zero with ||Phi-bw||. All assertions are uniform for Q near qbar after choosing strict margins first.

For rc in (r0,qbar), the reflection-radius inequality permits a choice
log(qbar/rc)<eta<L1<L0<log(qbar/r0), with qbar exp(L0)<r1.
These inequalities persist for Q near qbar after reducing margins. Choose A>bqbar so close that A exp(-eta)<b rc. Apply section 2 with base radius bqbar and take the perturbations smaller to ensure that every physical point in the revolution of rc<=|w|<=Q has |x|>=b rc-||Phi-bw||>A exp(-eta). This proves assertion 2, including a neighborhood of the closed target annulus. It does NOT assert a bound at the limiting r0 for one fixed norm threshold. The inequality r1>Q^2/r0 is kept with margins; Q is not silently replaced by qbar.

For the axisymmetric incidences used below, the M-bound may also be replaced by a bound in terms of ACTUAL exterior Cauchy data, without renormalizing the field. Fix an exterior sphere of radius Rext larger than all these obstacles and the finite-dimensional incidence space E spanned by q0, p and the selected finite regular controls. If
U_lm(Rext)=a_lm j_l(Rext)+c_lm H_l(Rext),
then the Wronskian gives exactly
a_lm=(Rext^2/i)[U_lm(Rext)H_l'(Rext)-partial_r U_lm(Rext)H_l(Rext)]. (8)
Choose finitely many coefficient functionals which distinguish E; these exist by finite dimensionality and uniqueness of its full regular series. The resulting finite matrix has a bounded left inverse on E. Equation (8) therefore bounds every coefficient of q in a fixed basis of E, hence M on its fixed complex ball, by the L2 norms of both actual traces U and partial_r U on Rext. Constants depend on E,Rext and the chosen margins, not on a fabricated source or an original normalization factor. The fixed coefficient-one plane has not been weakened.

## 4. Application to the full prescribed first field

Take any exact compatible u,chi of the carrying construction. Its real entire functions h_a,h_b have Laurent expansions
h_a(J(z))=sum A_n z^n, h_b(J(z))=sum B_n z^n,
A_-n=A_n real, B_-n=B_n real.
They converge normally on C minus {0}. Define qbar=a/b and
ell=(A0-qbar B0)/b, v0=B0,
v_n=2(B_n-qbar^(n-1)A_n)/(1-qbar^(2n)),
v_-n=2(qbar^(n-1)A_n-qbar^(2n)B_n)/(1-qbar^(2n)), n>=1,
V(w)=w sum_(n in Z) v_n w^n.                                   (9)
Normal convergence of V on every compact annulus follows directly from the Laurent convergence of the two entire angular functions, since their coefficients decrease faster than every geometric sequence. Equation (9) gives
v_n+v_-n=2B_n,
qbar^(n+1)v_n+qbar^(1-n)v_-n=2A_n.
Thus the real normal velocities of Phi_t(e^(i theta)) and Phi_t(Q_t e^(i theta)), Phi_t=bw+tV, Q_t=qbar+t ell, are exactly h_b and h_a. The inner mean includes b ell. Tangential velocities only reparametrize the curve. For every fixed compact annulus, Phi_t is univalent and has nonzero derivative for sufficiently small |t|, by the difference-quotient estimate in section 3. Real t gives real-conjugation symmetry and positive Im Phi(s+iy)/y, by continuity from b and the analytic extension of this quotient at y=0. These facts yield the two genuine smooth real trial walls; no zero trace is inferred from their construction.

In this application EVERY control is explicitly axisymmetric: a finite combination of j_l(r)P_l(mu). Thus q_t and the actual U_t are invariant under real rotations around e_z by exterior uniqueness, and F_t is a function of mu alone. The unrestricted-control assertion in req1 was false and is not retained. Fix any H>0. Because V is holomorphic on C minus0, choose annuli as large as needed to make the inner radial graph holomorphic on an ellipse of width L_a>eta and the outer radial graph holomorphic on an ellipse wider than H. Choose eta and A>a with sigma=A exp(-eta)<b exp(-H) with strict slack. Sections 1--3 apply uniformly on a sufficiently small complex t disk as well: the densities are holomorphic in both t and the rotation variable, and covariance extends first in rotation and then in t by the identity theorem. This is a parameter continuation of the actual real physical fields.

The outgoing multipole series at r=rho_b,t(mu) converges normally for mu in a neighborhood of closure(E_H), because |rho_b,t(mu)|>sigma exp(H) after shrinking the t disk. Indeed |P_l(mu)|<=exp(Hl) on closure(E_H), from the positive Laurent formula for P_l(J(z)) or the Laplace integral, and the previous radial estimates give a convergent geometric majorant with all fixed derivatives. The radial branch is the one close to b. The allowed incidence q_t is a finite sum of axisymmetric regular solid modes and the complete plane; evaluating it at this radial graph is holomorphic, including mu=+/-1. Consequently the SAME actual mismatch F_t is holomorphic in t and mu on this fixed domain.

At t=0 the actual inner field is U0. Differentiate its exact inner zero trace. The Eulerian derivative satisfies Helmholtz, has incident derivative p-q0 and outgoing remainder, and has trace -gamma_a h_a. The outgoing Dirichlet uniqueness just proved identifies it with the COMPLETE W in the carrying construction, not its first few modes. Differentiating the outer trace gives F'_0=W(b)+gamma_b h_b=0 on the whole sphere. Also F_0=0. Holomorphy and Cauchy's formula in t therefore give ||F_t||_E_H<=C_H|t|^2 on a smaller disk. The base outgoing field is nonzero; its nonzero l=0 coefficient stays nonzero by continuity for small t. This establishes assertion 3 for the actual whole exterior problem, with the first field and all plane moments preserved.

## 5. The actual residual is in the projected base inverse domain

On the real interval define G_t=Im(B^# exp(-i chi)F_t)/gamma, where # denotes conjugation of fixed coefficients; its complex extension is the difference of a holomorphic function and its # divided by 2i gamma. It has an O(t^2) norm on each fixed smaller ellipse for real t. A holomorphic function on E_H has Legendre coefficients bounded by C_(H,H') exp(-H'n) for every H'<H. To see this without a coefficient-asymptotic assumption, truncate its symmetric Laurent/Chebyshev series at degree n-1; Cauchy's estimate on an intermediate ellipse gives an exponentially small uniform polynomial approximation on [-1,1]. Pair with P_n and use its orthogonality to lower-degree polynomials and |P_n|<=1. The resulting factor 2n+1 is absorbed by the strict width margin.

Let d=log(b/a). In the shifted rows r=n+3 of the exact A, normalization divides by a quantity bounded below by c(a/b)^(n+1) for n>=32, and by fixed nonzero constants in the head. Hence the normalized forcing of G_t is O(t^2 exp(-(H'-d)n)). The bounded inverse already proved in the carrying construction supplies its unique bounded solution after omitting rows 0,1,2, with norm O(t^2). This solution has the claimed exponential weight as well. Fix 0<omega<H'-d and keep its finite actual head. In the tail conjugate by w_n=exp(-omega n). The one-M off-diagonal entries have only positive shifts 2,4,6, whose weights are <=1; their unweighted sum is <.04. All backward and opposite-parity entries have the superfactorial bound C rho_n from the carrying proof, so their weighted sum tends to zero, including the factors exp(3omega) on the most backward shift. For sufficiently large N the tail norm is <1/2. Its finite-head forcing and the actual normalized forcing lie in this weighted space. The weighted Neumann solution is bounded, so uniqueness of the unweighted tail with the fixed head identifies it with the actual solution. The head is O(t^2), which also gives the O(t^2) weighted bound. This proves assertion 4 only for the specified projected base equations. It does not invert the derivative at a deformed wall.

## 6. Exact finite entire controls for the two compatibility coordinates

First determine ALL radial resonances. For phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a), a zero at b is equivalent to j_l(b)-E_l j_l(a)=0. Degrees 0 and 3 vanish by the exact base algebra. Degrees 1,2,4,5,6 are nonzero by the complete outward certificate appended below. For l>=7, if phi_l vanished at a,b, multiply
-(r^2 phi_l')'+l(l+1)phi_l=r^2 phi_l
by phi_l and integrate. The boundary term is zero, whereas the left minus right is at least integral r^2(phi_l')^2+[l(l+1)-b^2]phi_l^2>0 for a nonzero solution, since b^2<49<56<=l(l+1). Contradiction. The radial Cauchy derivative at a is nonzero, so phi_l is not identically zero. This proves exact resonance set {0,3}.

Every complex polynomial F with Legendre coefficients F_0=F_3=0 is therefore an actual mismatch of a finite regular incidence: choose its regular coefficient in degree l to be exp(i chi)F_l/[j_l(b)-E_l j_l(a)]. The resulting q is entire and its phase-normalized mismatch is F. The scalar forcing is
L F=Im(B^# F)/gamma, B=alpha+beta(u+iv)P3, alpha!=0, v!=0.        (10)

For any finitely supported real scalar forcing g, solve rows >=3 by the full bounded shifted inverse and let C(g) in R2 be the residual in rows 1,2, namely (A h-g)_(1,2). This is a linear map. Suppose the vectors C(L F), with F ranging over the preceding finite polynomials, did not span R2. Choose a nonzero real vector c annihilating all of them, and set Lambda(g)=c dot C(g). For finite scalar sequences g this is a well-defined linear functional. Write lambda_n=Lambda(P_n) and d_n=2/(2n+1), and use the formal coefficient sequence psi_n=lambda_n/d_n. No convergence of a series for psi is assumed or needed; multiplication by P3 has finitely many terms in each coefficient. Self-adjointness of polynomial multiplication with the Legendre weights follows from integrating P3 P_l P_n.

Apply Lambda(L F)=0 first to real F=P_l, then F=iP_l, for every l not in {0,3}. Equation (10) implies that BOTH formal sequences M psi and alpha psi+u beta M psi are supported in {0,3}; the nonzero constants v,beta,gamma may be divided out. Thus psi itself is supported in {0,3}. Since M_(6,3)>0, the condition that M psi have no degree6 coefficient forces psi_3=0. Hence psi, and therefore lambda, is supported only in degree0. But for g=P_1 or P_2 the shifted forcing is identically zero, its unique bounded solution is zero, and C(g)=-e_1 or -e_2. Thus lambda_1=-c_1 and lambda_2=-c_2, contradicting c!=0. The span is R2.

It follows, by ordinary finite-dimensional linear algebra, that two members of this finite-polynomial incidence space give independent compatibility vectors. They may be fixed at the exact selected u,chi. This supplies two finite regular entire controls with an invertible REAL two-coordinate matrix. It is not a claim that the particular earlier numerical degrees 2,4 form such a pair. No finite cutoff or approximate determinant is used in this surjectivity argument. Their multiplication by t^2(1-t) preserves q'_0=p-q0 and q_1=p exactly. The finite-dimensional actual Cauchy-data estimate (8) applies to their span as well.

The preceding finite-dimensional surjectivity argument can be made explicit. For j=1,2 put F_j=(gamma zeta/(alpha v))P_j and define Q_j as in the statement. Their denominators are nonzero by the radial proof above. Their actual phase-normalized mismatches are F_j, and
   B^# zeta=alpha zeta+beta |zeta|^2 P3
implies Im(B^# F_j)/gamma=P_j exactly. The second term is wholly real, so no higher degree survives. The shifted forcing in every row >=3 is zero, hence its unique bounded solution is zero. Therefore C(L F_1)=-e_1 and C(L F_2)=-e_2. These explicit axisymmetric controls work for every exact compatible u,chi in the stated interval with their given constants; no numerical determinant or unspecified cutoff chooses them. Their t^2(1-t) factors preserve the complete first field and the plane endpoint. This proves the strengthened part4.

## 7. Nonlinear flux removes a remaining constant only after the other equations

Let the actual real shell lie between its entire smooth inner and outer walls, with U=0 on the whole inner boundary. Green's identity with U and conjugate(U) gives
integral_(Gamma_b) Im(conjugate(U) partial_nu U)dS=0.             (11)
There are no missing surface sources: the inner term is zero because its value trace is zero; its normal derivative need not vanish. The orientation on Gamma_b is the outward shell normal. This identity uses the actual field in this connected shell, not equality of fields in an unproved buried component.

The base gamma0=e^(i chi)B(mu) never vanishes for real mu, as proved in the carrying construction. If Re(conjugate(gamma0)U)=0, then U=i gamma0 f with a real smooth f. If all nonconstant modes of f vanish, f is a real constant c. Substitution in (11), using the actual positive Jacobian J_b dOmega, gives
0=-c integral Re(conjugate(gamma0)partial_nu U)J_b dOmega.
At the base the integral is b^2 integral |gamma0|^2 dOmega>0. It remains positive under the stated small C1 changes of the real geometry and uniform change of the actual normal derivative. Hence c=0 and the whole outer trace vanishes. This is assertion 5. It does not assert either of its projected trace hypotheses and supplies no inverse for them.

## 7a. Actual complex normal zeros and bounded elimination

Fix a finite ellipse E_H. In the source argument of section4 choose stricter radial and angular margins than H. Its normally convergent outgoing series can then be differentiated on the actual inner and outer radial graphs, with uniform holomorphic dependence on t and mu on a neighborhood of closure(E_H). For a radial graph r=rho(mu), the oriented normal is proportional to theta-grad_S rho/rho, with normalization sqrt(1+(1-mu^2)(rho'(mu)/rho)^2) on the branch near1. This is holomorphic in mu, including +/-1, when rho is sufficiently close to its constant base in a slightly larger ellipse. Contracting with the gradient of the axisymmetric field gives its actual normal derivative; no division by sin theta is needed. Thus the phase-normalized outer derivative c_t tends to B uniformly on E_H as t tends0, and its # tends to B^#. At the inner wall the corresponding limit is gamma(1+zeta P3).

At the outer base,
   zeta B^#-conjugate(zeta)B=alpha(zeta-conjugate(zeta))=:D0!=0.
Consequently D_t=zeta c_t^#-conjugate(zeta)c_t has modulus at least |D0|/2 throughout the ellipse for all sufficiently small real t. The parameter neighborhood depends on H, as before. In particular the two normal factors have no common complex zero there, without requiring that either factor separately be zero-free. Define h by the formula in the statement. Its numerator times c_t is D_t f, using c_t f^#=c_t^# f. Hence c_t h=-f everywhere. On the real interval numerator and denominator are purely imaginary, so h is real. Its holomorphic norm is bounded by 4|zeta| ||f||/|D0|. Uniqueness follows on the open set c_t!=0 and then by the identity theorem. This argument explicitly cancels every individual complex zero. At the inner wall replace D0 by gamma(zeta-conjugate(zeta)); the same proof applies.

The complete compatibility identity is indispensable. A condition involving only one real projection of f does not imply it, and is not assumed to do so. This proves part6 while leaving the deformed propagation inverse unresolved.

## 8. Primary grounding, original scaling, and first open implication

The operator method is independently proved above in the needed C2-small spherical setting. Its primary technique antecedent is Dolz--Henriquez, 'Parametric Shape Holomorphy of Boundary Integral Operators with Applications', arXiv:2305.19853, Theorem3.2 (weakly singular kernel holomorphy), Theorems4.3/4.5, Corollaries4.8/4.9 and Lemma4.10. Their full relevant proofs were read from the downloaded paper. Their parameter space is an affine l^p-summable family of bi-Lipschitz Lipschitz-boundary maps, with piecewise C1,1 regularity for the double layer; (b,p,epsilon)-holomorphy means uniform bounded extensions on specified admissible parameter polyellipses, not entire angular dependence of a field. The proof cuts off the singular kernel, uses L1/Linfinity estimates and interpolation, and passes in operator norm before taking inverses. Our nonlinear rotation parameter is handled directly by (1), rather than silently identifying it with their affine parameter model. We do not import their conclusion as an all-radius or coupled real-wall inverse. No external reflection theorem is a premise. The carrying construction supplies its own elementary radial proofs and complete certificate, with its exact cited conventions.

For the originally fixed k,d choose a real orthogonal O with Oe_z=d and y=k O^T x. Transform every constructed normalized trial obstacle by x=Oy/k and every field by composition with y. Helmholtz becomes Delta_x+k^2, outgoing remains outgoing, radii and normal displacements scale by 1/k. The incident endpoint is exp(i y_z)=exp(ik d dot x) with coefficient exactly one. Normalized same-field identities and bounds transform by these explicit factors; no claim of a two-obstacle equality is made where the normalized mismatch is nonzero.

The fixed-margin source/axis estimate is now proved for the actual trial family, and its actual residual has a projected analytic base correction. Two finite entire controls cover the two finite compatibility coordinates, and the constant flux equation is redundant if the other actual nonlinear trace equations are solved. The FIRST UNPROVED PHYSICAL ARROW remains a nonzero-parameter solution of those coupled real-wall/outgoing equations with the full first field and globally entire incidence. A right inverse at the DEFORMED walls, including the complex phase-zero constraints and loss of angular width, has not been proved. The exact plane endpoint is downstream. Original Goal UNRESOLVED.

## 9. Reproducibility

The new all-mode estimates and compatibility argument are analytic. check.py deterministically extracts only the radial interval definitions from the complete carrying code, evaluates the five possible extra resonances using directed 100-digit Decimal intervals, and writes CERT.json. All other degrees are handled by the energy inequality in section6. The complete executed source and output are appended. They are not a nonlinear numerical certificate. No package, service setting, model, formalization or frozen source is changed.


## Complete new certificate program

```python
from pathlib import Path
import json, hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
old=p.parent/'phase_018'/'P.md'
s=old.read_bytes().decode('utf-8').replace('\r\n','\n')
code=s.split('```python\n',1)[1].split('\n```',1)[0]
prefix=code.split('L=32;N=200;lim=N+18',1)[0]
ns={}
exec(compile(prefix,'carrying_radial_definitions','exec'),ns)
I=ns['I'];a=ns['a'];b=ns['b'];jy=ns['jy'];D=ns['D']
ja,ya=jy(a,6);jb,yb=jy(b,6)
vals={}
for l in [1,2,4,5,6]:
    z=jb[l]*ya[l]-yb[l]*ja[l]
    assert not z.lo<=0<=z.hi
    vals[str(l)]=z.out()
assert b.hi*b.hi<D(56)
out={'scope':'Exact outward interval certificate for all possible extra resonant radial degrees; l>=7 excluded analytically by l(l+1)>b^2. No finite nonlinear residual inference.', 'source_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),'prefix_sha256':hashlib.sha256(prefix.encode()).hexdigest(),'phi_l_b':vals,'b_squared_upper':str(ns['UP'].multiply(b.hi,b.hi))}
(p/'CERT.json').write_bytes((json.dumps(out,indent=2)+'\n').encode())
(p/'rad.py').write_bytes(prefix.encode())
print(json.dumps(out))

```

## Complete extracted radial definitions used by that program

```python
from decimal import Decimal as D, Context, ROUND_FLOOR, ROUND_CEILING, getcontext
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import json,time
getcontext().prec=100
DN=Context(prec=100,rounding=ROUND_FLOOR);UP=Context(prec=100,rounding=ROUND_CEILING)
class I:
    def __init__(self,a,b=None):
        if isinstance(a,I):self.lo,self.hi=a.lo,a.hi;return
        if isinstance(a,F):self.lo=DN.divide(D(a.numerator),D(a.denominator));self.hi=UP.divide(D(a.numerator),D(a.denominator));return
        self.lo=D(a);self.hi=D(a if b is None else b)
    def __add__(x,y):
        y=I(y);return I(DN.add(x.lo,y.lo),UP.add(x.hi,y.hi))
    __radd__=__add__
    def __neg__(x):return I(DN.minus(x.hi),UP.minus(x.lo))
    def __sub__(x,y):return x+-I(y)
    def __rsub__(x,y):return I(y)+-x
    def __mul__(x,y):
        y=I(y);v=[(a,b) for a in [x.lo,x.hi] for b in [y.lo,y.hi]]
        return I(min(DN.multiply(a,b) for a,b in v),max(UP.multiply(a,b) for a,b in v))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=I(y);assert not y.lo<=0<=y.hi
        return x*I(DN.divide(D(1),y.hi),UP.divide(D(1),y.lo))
    def __rtruediv__(x,y):return I(y)/x
    def __pow__(x,n):
        if n<0:return I(1)/(x**(-n))
        r=I(1)
        while n:
            if n&1:r=r*x
            n//=2
            if n:x=x*x
        return r
    def sqrt(x):
        assert x.lo>=0
        return I(x.lo.sqrt().next_minus(),x.hi.sqrt().next_plus())
    def mag(x):return max(x.lo.copy_abs(),x.hi.copy_abs())
    def mid(x):return (x.lo+x.hi)/2
    def out(x):return [str(x.lo),str(x.hi)]
def atan_bounds(q,N=200):
    z=F(1,q);s=sum(((-1)**j*z**(2*j+1)/F(2*j+1) for j in range(N)),F(0));t=z**(2*N+1)/F(2*N+1)
    return s,s+t
l5,h5=atan_bounds(5);l239,h239=atan_bounds(239)
# Use exact rational endpoints, each converted outwards.
PI=I(I(16*l5-4*h239).lo,I(16*h5-4*l239).hi)
T=(-15+(160*PI*PI-375).sqrt())/4
a=-PI+(PI*PI+T).sqrt();b=a+2*PI;q=a/b
assert I('.100').lo<q.lo and q.hi<I('.101').hi
assert D('.7')<a.lo<a.hi<D('.71') and D('6.9')<b.lo<b.hi<D(7)
def trig(x):
    sn=st=x;co=ct=I(1)
    for j in range(1,201):
        st=st*(-x*x)/((2*j)*(2*j+1));ct=ct*(-x*x)/((2*j-1)*(2*j))
        sn=sn+st;co=co+ct
    e=I(F(8**402,factorial(402)))
    return sn+I(-e.hi,e.hi),co+I(-e.hi,e.hi)
def jy(x,N):
    sx,cx=trig(x);ys=[-cx/x,-cx/(x*x)-sx/x]
    for l in range(1,N):ys.append((2*l+1)*ys[-1]/x-ys[-2])
    js=[];pref=I(1)
    for l in range(N+1):
        if l:pref=pref*x/(2*l+1)
        term=sm=I(1)
        for n in range(1,201):
            term=term*(-x*x)/(2*n*(2*l+2*n+1));sm=sm+term
        rat=I(64)/(402*(2*l+403));rem=I(term.mag())*rat/(1-rat)
        js.append(pref*(sm+I(-rem.hi,rem.hi)))
    return js,ys

```

## Complete new certificate output

```json
{
  "scope": "Exact outward interval certificate for all possible extra resonant radial degrees; l>=7 excluded analytically by l(l+1)>b^2. No finite nonlinear residual inference.",
  "source_sha256": "fc3853acb38de8ff9e0292ba74b57658ac8f90fc260fa8ac1426fbc94d26090c",
  "prefix_sha256": "fe61c0d535216a212951c785c21d103d49afa614dc0edb1179338ce1aa0b40f3",
  "phi_l_b": {
    "1": [
      "0.2590226413097196897492792669598285235197514211119054513357839813392046496258043431946163128281313499",
      "0.2590226413097196897492792669598285235197514211119054513357839813392046496258043431946163128281330389"
    ],
    "2": [
      "1.250392622230300609786541204398809330980667961279315086795066431567280155016156012136000596953928666",
      "1.250392622230300609786541204398809330980667961279315086795066431567280155016156012136000596953932628"
    ],
    "4": [
      "-83.72400302711558606316235710182108614403541023513544893790479853830771246754169188513043476465372070",
      "-83.72400302711558606316235710182108614403541023513544893790479853830771246754169188513043476465362462"
    ],
    "5": [
      "-1365.978289888543000493672292867172134134064874369522067602174746437546181768578545594535496094945038",
      "-1365.978289888543000493672292867172134134064874369522067602174746437546181768578545594535496094944234"
    ],
    "6": [
      "-16920.62458338909965470752095531556417653942382715700767175458637803362014889996955416673855173049148",
      "-16920.62458338909965470752095531556417653942382715700767175458637803362014889996955416673855173048417"
    ]
  },
  "b_squared_upper": "48.83200441394465386758856717677383207741566983461716135969253860500715515424076049754735235338114221"
}

```

# Main scoped theorem

# Actual interior source continuation and projected coupled residual

## Statement and scope
Use k=1,d=e_z; the scaling back to the originally fixed k,d is included in the proof. E_L denotes the open Bernstein ellipse with foci -1,1 and semiaxes cosh L,sinh L. H_l=j_l+i y_l and D_l=(2l+1)!!. Spherical harmonics are orthonormal on S2, with Y_l0=sqrt((2l+1)/(4pi))P_l.

1. Fix a>0, 0<eta<L and A>a. There are epsilon,C>0 such that, if rho is holomorphic on a neighborhood of closure(E_L), real on [-1,1], and ||rho-a||_E_L<epsilon, the ACTUAL outgoing scattered field s for the obstacle {r<rho(mu)} and an axisymmetric incident Helmholtz solution q entire on C3 satisfies
   |c_l| <= C M (l+1)^4 (A exp(-eta))^l/D_l, l>=0,
   s(r,theta)=sum_l c_l H_l(r)Y_l0(theta).
Here M=sup{|q(z)|:z in C3, |z|<=2A exp(eta)}, using the Hermitian Euclidean norm only in this definition. Consequently this same scattered field extends to a regular three-dimensional Helmholtz field on |x|>A exp(-eta), including the axis, with all C^m bounds on compact subsets controlled by M. Its exterior radiation and far field are unchanged. This is an actual-source estimate, not an assertion about arbitrary prescribed densities.

2. Fix 0<r0<qbar<1<r1 with r1>qbar^2/r0, b>0, and rc in (r0,qbar). For positive real Q sufficiently close to qbar and a real-conjugation-symmetric holomorphic meridian map Phi sufficiently close to bw on a neighborhood of the closed annulus r0<=|w|<=r1, its revolved inner curve Phi(Q exp(i theta)) is an admissible analytic obstacle. For its ACTUAL outgoing Dirichlet field with the preceding incidence, the total field extends across the whole inner wall to the revolution of rc<=|w|<=Q and a neighborhood thereof, with a uniform bound as in 1. In particular the two axis portions are regular. The smallness threshold depends on rc and the annular margins. No conclusion at the limiting radius r0 and no common nonzero parameter for all radii is asserted. This proves a fixed-margin version of phase018 NEXT_TEST by a different method, without a regular-coefficient planar reflection theorem.

3. Take the complete exact compatible l=0,3 physical base, u in (.08,.09), chi, h_a,h_b and W=p-q0+S in the carrying construction included in the proof. Set a,b there and qbar=a/b. Define the annular meridian family Phi_t=bw+tV(w), Q_t=qbar+t ell by the complete Laurent formulas in the proof; BOTH first wall velocities are exactly h_a,h_b. For any fixed finite set of AXISYMMETRIC entire regular modes Q_j (each a finite linear combination of j_l(r)P_l(mu)), let
   q_t=(1-t)q0+t exp(i x_z)+t^2(1-t) sum_j d_j Q_j,
with fixed real d_j. Thus q_t, its actual U_t and its full residual remain axisymmetric. Let U_t=q_t+s_t be the actual outgoing solution at its inner wall. Its full Eulerian first derivative is exactly the prescribed W. For sufficiently small real t the scattered part is nonzero. Write rho_b,t(mu) for the radial graph of the outer curve and F_t(mu)=U_t(rho_b,t(mu)theta). For EVERY FIXED H>0 there is a parameter disk, possibly depending on H and the fixed controls, on which the SAME F_t is holomorphic in mu on E_H and in t, and ||F_t||_E_H<=C_H |t|^2. These quantifiers do not assert entireness in mu at any one nonzero t. The one-wall source and both trial geometries are actual; F_t is not asserted to vanish.

4. On this actual residual, the frozen base operator A and shifted infinite inverse from the carrying construction are applicable to every row >=3: for H>log(b/a) and 0<omega<H-log(b/a), the candidate solving those rows has coefficients O(|t|^2 exp(-omega n)). The full real scalar forcing is Im(conjugate(B) exp(-i chi)F_t)/gamma on the real interval, analytically extended by coefficient conjugation. All backward terms are retained. Rows 0,1,2 are not silently solved.

There are TWO EXPLICIT axisymmetric finite regular entire Helmholtz incidences controlling the two remaining compatibility functionals (rows 1,2 after eliminating all rows >=3). With zeta=u+i v, v=1/10, they are, for j=1,2,
   Q_j(r,mu)=exp(i chi) gamma zeta/[alpha v (j_j(b)-E_j j_j(a))] j_j(r)P_j(mu).
Their complete phase-normalized mismatches are (gamma zeta/(alpha v))P_j and their scalar forcings are exactly P_j. Their high-row inverse candidates are zero and their compatibility vectors are exactly -e_1,-e_2 under the convention C(g)=(A h-g)_(1,2). This is not certification of the previously numerically tested degree-2/4 choices. The only radial resonant degrees are exactly 0 and 3; the proof includes an outward finite certificate for degrees 1,2,4,5,6 and an all-degree exclusion for l>=7. The controls may be inserted as t^2(1-t)Q_j, preserving the full first field and the exact coefficient-one plane at t=1.

5. The missing constant equation has the following exact nonlinear physical redundancy. On real nested walls close to this base, let U solve Helmholtz in the actual shell, with zero trace on the whole inner wall. Let gamma0=e^(i chi)B on the reference outer sphere, pulled back by the outer parametrization. If Re(conjugate(gamma0)U)=0 and U/(i gamma0) has no nonconstant spherical modes on the outer wall, then U vanishes on the whole outer wall, provided the walls and outer normal derivative are sufficiently close to their base values. This follows from the signed shell flux with actual normals and surface measure. It does not assert that these projected equations can be solved.

6. In the same actual trial family, fix any finite ellipse width and work for sufficiently small real t. Let c=e^(-i chi)partial_nu U_t on the outer trial wall, pulled back by its radial parametrization, and let c^# denote coefficient conjugation. The holomorphic function
   D=zeta c^#-conjugate(zeta)c
is bounded away from zero there, because at the base it equals alpha(zeta-conjugate(zeta))!=0. For any holomorphic f in that ellipse with full compatibility c^# f=c f^#, the unique real-on-the-real-interval holomorphic solution of f+c h=0 is
   h=-(zeta f^#-conjugate(zeta)f)/D.
It has a uniform bound by the norm of f, including at the separate complex zeros of c or c^#. The analogous assertion holds at the inner wall after dividing its phase and retaining the constant gamma. No equation imposing that full compatibility is asserted solved. The physical axis and the normal's analytic continuation use the actual source bounds, not a guessed common Taylor series.

These conclusions close the fixed-margin actual interior-source/axis estimate and place the actual trial residual in the projected BASE inverse domain. They do not construct an inverse at deformed walls, solve the coupled nonlinear equations, or reach the plane endpoint. The original full uniqueness/counterpair Goal remains UNRESOLVED. The entire original obstacle class and coefficient-one plane are unchanged.


# Proof of the exact nonzero-parameter finite correction

Fix the exact compatible base u,chi and the actual conformal trial walls Phi_t,Q_t. Work on ONE fixed ellipse E_H with H>log(b/a) and strict margins, choosing a common small parameter disk as in the source theorem. For each t let R_t(q) denote the actual outgoing inner-obstacle total field with entire incidence q, restricted to the outer trial wall and expressed in its radial mu coordinate. The forward problem is linear in q; its source estimates prove that this trace map is holomorphic in t with values holomorphic in E_H for each member of the finite-dimensional space span{q0,p,Q1,Q2}. These are axisymmetric incidences throughout.

Let F_t^0=R_t((1-t)q0+t p), and F_t^j=R_t(Q_j), j=1,2. Write
G_t^j=Im(B^# exp(-i chi)F_t^j)/gamma
on the real interval, and use coefficient conjugation for the holomorphic extension in mu. These are real analytic in real t; their holomorphic t extensions use conjugation of the coefficients of their Taylor expansions, equivalently conjugate(F_(conjugate(t))(conjugate(mu))). They do not apply the nonholomorphic operation t->conjugate(t) to an arbitrary fixed holomorphic function and call it holomorphic. By the full first-field identity, G_t^0=O(t^2) in the fixed ellipse.

For a real analytic scalar forcing G on that ellipse, define C(G)=(A h-G)_(1,2), where h is the unique bounded candidate from all rows>=3. The source and base-inverse estimates show C is a continuous real-linear map from this ellipse space to R2. It extends complex-linearly to its complexification. No varying-wall inverse is used in defining C.

The explicit controls give C(G_0^1)=-e1 and C(G_0^2)=-e2. Therefore the real analytic matrix
M(t)=(1-t)[C(G_t^1),C(G_t^2)]
satisfies M(0)=-I and is invertible for all sufficiently small real t, with a holomorphic inverse on a common smaller complex disk. The vector
b(t)=C(G_t^0)/t^2
has a removable singularity at0 and is analytic there. Define the REAL analytic functions d(t)=-M(t)^(-1)b(t). Now set
q_t=(1-t)q0+t p+t^2(1-t)[d_1(t)Q1+d_2(t)Q2].                  (F)
Its ACTUAL mismatch is F_t=F_t^0+t^2(1-t)sum_j d_j(t)F_t^j by linearity of the actual forward problem. Hence its full scalar forcing satisfies
C(G_t)=C(G_t^0)+t^2 M(t)d(t)=0
IDENTICALLY for every sufficiently small real t. Both compatibility coordinates vanish exactly at nonzero parameters. Its projected high-mode candidate h_t remains O(t^2) in every fixed smaller admissible exponential coefficient weight. In particular the complete base equation is
A h_t=G_t-(G_t)_0 P0,
where (G_t)_0 is the ACTUAL remaining constant coefficient. It has not been assumed zero. The true outer trace F_t has not been assumed zero either, and h_t is a correction candidate, not an already implemented pair of zero walls.

The incident field (F) is globally entire in x for every parameter where it is defined, has q'_0=p-q0, and thus the actual inner solution has the exact full W. Its outgoing part remains nonzero near0. To retain an endpoint-preserving incidence on the full interval without assuming a global analytic continuation of d, choose a fixed smooth real cutoff equal1 on a smaller local interval and supported within the domain of d. Extend cutoff*d by zero and use it in (F) on [0,1]. This preserves the local exact compatibility correction and gives q_1=p with coefficient exactly one. It asserts no walls outside the local parameter neighborhood and no analytic continuation of d to1.

This is a concrete finite part of a Lyapunov-Schmidt correction for the actual physical residual, supported by the new actual-source domain. It does not supply the infinite deformed-wall inverse, impose the second whole zero wall, or finish the original Goal. The remaining physical arrow is unchanged.


# Main scoped theorem

# Exact finite compatibility correction of the actual nonlinear residual

## Statement
Normalize k=1,d=e_z and take any of the exact compatible u in (.08,.09),chi at the l0/l3 auxiliary base, with its complete prescribed W=p-q0+S and both real entire wall velocities, as defined and proved in the complete carrying text below. Let Phi_t=bw+tV(w), Q_t=a/b+t ell be its actual conformal trial family with variable modulus and both complete first wall velocities. Let A be the exact base real Legendre operator, and for an analytic scalar forcing G define h(G) as the unique bounded candidate from all shifted rows>=3, and C(G)=(A h(G)-G)_(1,2). This is a continuous real-linear map on any fixed ellipse space of width H>log(b/a). Write B=alpha+beta zeta P3, zeta=u+i v, v=1/10, gamma=-1/a^2, alpha=-1/(ab), E_l=H_l(b)/H_l(a).

Use the two EXPLICIT AXISYMMETRIC entire regular controls
Q_j(r,mu)=exp(i chi) gamma zeta/[alpha v (j_j(b)-E_j j_j(a))] j_j(r)P_j(mu), j=1,2.
Fix ONE ellipse width H>log(b/a). The following parameter neighborhood and functions are allowed to depend on H and strict margins. There exist epsilon>0 and real analytic real-valued functions d_1(t),d_2(t) on (-epsilon,epsilon), with holomorphic extensions to a common complex disk, such that the following assertion holds at EVERY sufficiently small real parameter, including nonzero parameters. Let
q_t=(1-t)q0+t exp(i x_z)+t^2(1-t)[d_1(t)Q_1+d_2(t)Q_2],
let U_t=q_t+s_t be the ACTUAL outgoing sound-soft solution at the inner trial obstacle, and let F_t be its ACTUAL full trace on the outer trial wall, expressed in the radial angular coordinate mu. Put G_t=Im(B^# exp(-i chi)F_t)/gamma on the real interval, extending in mu by coefficient conjugation. Then
C(G_t)=0 EXACTLY.
On each ONE fixed admissible ellipse selected in constructing these functions, F_t=O(t^2) and the full high-row candidate h_t=h(G_t) has coefficients O(t^2 exp(-omega n)) for every strict positive omega below the available width minus log(b/a). Its COMPLETE base equation is
A h_t=G_t-(G_t)_0 P0.
The constant (G_t)_0 is not assumed zero. Neither h_t nor this identity is asserted to be a correction already implemented on the trial walls.

The incident field is globally entire in x at every such parameter, its first derivative is p-q0, the actual total-field derivative is the FULL prescribed W, and its outgoing part remains nonzero for small real parameters. There is also a smooth entire-incidence extension of this locally corrected incidence to 0<=t<=1 which agrees with it near0 and equals the exact coefficient-one plane at t=1: multiply d by a fixed smooth cutoff supported inside its local domain before extending it by zero. No walls outside the local neighborhood, no global analytic continuation of d to1, and no equal far field for a distinct second obstacle are asserted.

This is an exact finite compatibility correction of an ACTUAL nonlinear residual, not merely a Taylor-jet construction. The deformed high-mode real-wall inverse, the second whole zero wall and the eventual physical plane endpoint remain unproved. The original full fixed-k,d uniqueness/counterpair Goal remains UNRESOLVED; rotation and scaling back to that fixed target, including coefficient one, are given in the complete carrying proof. A local/scoped correct verdict is not the final original nonauthor audit.


# Exact angular-weight outgoing propagation: complete new argument

This proof is independent of the numerical choice of the auxiliary base. Every field called outgoing below solves the actual exterior Helmholtz problem. A complex boundary embedding is used only to prove operator estimates by analytic continuation, never as a physical obstacle. Complex vector products and transposes in coefficient formulas are bilinear, not Hermitian; norms and sesquilinear test forms use the usual Hermitian convention.

## 1. Spaces, radial formulas and elementary functional facts

Let Y_lm be orthonormal spherical harmonics on S2. For an axisymmetric f=sum f_l Y_l0 put
||f||_(tau,p)^2=sum_(l>=0) exp(2tau l)(l+1)^(2p)|f_l|^2,
and denote this Hilbert space by A_tau^p. N Y_lm=l Y_lm. Spherical H^s is equivalently the norm with weights (l+1)^(2s). All coefficients in this proof use orthonormal harmonics, even when a formula is written using P_l. We use p=1/4 and positive angular widths.

Write H_l=j_l+i y_l. The entire j_l series is
j_l(z)=z^l/(2l+1)!! sum_(m>=0) (-z^2/2)^m/[m! product_(h=1)^m(2l+2h+1)].
The meromorphic y_l series on z!=0 is
y_l(z)=-(2l-1)!! z^(-l-1) sum_(m>=0) (-z^2/2)^m/[m! product_(h=1)^m(-2l+2h-1)].
For l=0 use (-1)!!=1. These formulas follow by inserting the leading powers in z^2 f''+2zf'+[z^2-l(l+1)]f=0 and its coefficient recursion; normalization at l=0 gives sin(z)/z and -cos(z)/z, and the recurrence f_(l+1)=(2l+1)f_l/z-f_(l-1) fixes the same solutions. They converge normally on compact sets away from0. The Wronskian is j_l y_l'-j_l' y_l=z^-2, by the ODE and the leading terms at0. In particular H_l(x)!=0 for positive real x.

Uniformly for z in a fixed positive compact interval, as l->infinity,
j_l(z)=z^l/(2l+1)!! [1+O(l^-1)],
y_l(z)=-(2l-1)!! z^(-l-1)[1+O(l^-1)],
H_l'(z)/H_l(z)=-(l+1)/z+O(l^-1).                         (1)
Here are bounds on the complete tails, rather than an appeal to a finite truncation. Successive absolute ratios in the j series are at most C/(l+1). In the y series, for l>=1 and every integer m>=1, m|2l-2m+1|>=l, so every successive absolute ratio is at most Z^2/(2l), where Z bounds |z|. For sufficiently large l the sum after its first term is bounded by r/(1-r), r=Z^2/(2l). Differentiation of the normalized sums gives an error bounded by 2sum m r^m=2r/(1-r)^2. The j/y ratio and its first derivative are smaller than every inverse power of l, by their factorial leading factors on a compact positive interval. These observations prove (1), including the logarithmic derivative. Finitely many lower l are controlled by continuity and the nonzero Wronskian; no low degree is excluded.

The exact finite formula
H_l(z)=(-i)^(l+1) exp(iz)/z sum_(m=0)^l i^m(l+m)!/[m!(l-m)!(2z)^m]
follows from the same recurrence. It proves the outgoing condition. It also justifies the usual spherical exterior solution with smooth boundary data and, by density, with H^(1/2) data. For clarity about infinite modes, reverse this finite polynomial about m=l. At fixed z0>0 its h-th reversed coefficient ratio in absolute value is at most z0^h/h!, since product_(j=0)^(h-1)(l-j)/(2l-j)<=2^-h. The absolute sum is at most exp(z0)(2l-1)!! z0^-l. Consequently, outside any larger sphere R1>R, the solution with boundary coefficient f_lm at R has normally convergent harmonic series, all fixed derivatives, and far-field series. The bound for r(partial_r-ik) at r>=R1 has an additional factor C(l+1)/r times a geometric ratio (R/R1)^l. It therefore tends uniformly to zero as r->infinity after summation. This retains the full outgoing condition, not only radial continuation on a bounded shell.

We will use two elementary Sobolev facts on a fixed spherical annulus b<|x|<R. The trace H^1->H^(1/2) is bounded and has a bounded right inverse. One direct proof decomposes in Y_lm and uses the one-dimensional trace inequality on an interval of length min(delta,1/(l+1)); multiplying by l+1 bounds the trace by the radial derivative and angular H^1 energy. For the right inverse use a cutoff times exp(-(l+1)(r-b)/b)f_lm in a collar at b. Integrating its radial and angular energies gives C(l+1)|f_lm|^2. A similar construction works at R. Compactness of H^1 into L2 on this annulus follows by making the high angular tail uniformly small using l(l+1), and applying the elementary one-dimensional H^1 compactness theorem to each of the finitely many remaining radial coefficients. The latter follows, for example, from their uniform 1/2-Holder control and finite-dimensional piecewise-linear approximations. Thus no special boundary regularity theorem is being imported for a moving complex domain.

## 2. Actual variational outgoing DtN near a sphere

An embedding X:S2->C3 is measured near b theta in C^2. Choose a fixed smooth radial cutoff chi equal1 near b and0 near a larger radius R. On the reference annulus define
Psi_X(r theta)=r theta+chi(r)[X(theta)-b theta].
For small C^1 perturbations its derivative B_X is close to I. Set d_X=det B_X and A_X=d_X B_X^-1 B_X^-T. These are holomorphic coefficient maps, close to1 and I; inverse and determinant are given by their convergent small-matrix series. For real embeddings sufficiently close to the sphere, Psi_X is a genuine diffeomorphism onto the physical annulus between X(S2) and the unchanged sphere R. This follows from a uniform Lipschitz perturbation bound, local invertibility, and the identity near the outer boundary. Extend by the identity outside R.

The exact outgoing DtN on the sphere R is diagonal:
T_R Y_lm=t_l Y_lm, t_l=k H_l'(kR)/H_l(kR).
By (1), t_l=-(l+1)/R+O((l+1)^-1), so it is bounded H^(1/2)->H^(-1/2). Moreover
Im t_l=1/[kR^2 |H_l(kR)|^2]>0.                              (2)

On V={v in H^1(b<|x|<R):v|_(r=b)=0} set
a_X(u,v)=integral [A_X grad u dot grad(conjugate v)-k^2 d_X u conjugate v] dx
             -integral_(r=R) (T_R u)conjugate v dS.          (3)
This bounded sesquilinear form depends holomorphically on X as an operator V->V*. It is uniformly close in that operator norm to a_b. The base operator is invertible for EVERY fixed positive k,b,R. To prove this without a shell spectral restriction, compare (3) with the positive form
a_+(u,v)=integral [grad u dot grad(conjugate v)+u conjugate v]dx
             +integral_(r=R) ((N+1)u/R)conjugate v dS.
Its Riesz operator is an isomorphism. The difference is compact: the volume term uses the compact H^1->L2 embedding; the boundary difference has diagonal t_l+(l+1)/R=O((l+1)^-1) between H^(1/2) and H^(-1/2), and is a norm limit of finite angular-rank maps. Thus a_b is an isomorphism times identity plus compact.

Its kernel is zero. For a homogeneous solution, use v=u and imaginary parts of (3). Equation (2) forces every outer boundary coefficient to vanish. The weak natural boundary condition also sets its radial derivative to zero. Each radial harmonic coefficient solves its smooth second-order ODE and has both Cauchy data zero at R, so is identically zero. For completeness, identity plus compact is invertible when injective: approximate the compact part by a finite-rank F so that the remaining operator has norm<1; factor out that invertible remainder. Identity plus the resulting finite-rank operator is invertible precisely when it is injective, by linear algebra on its finite-dimensional range. This also gives a bounded inverse. Therefore a_b^-1 exists, and a_X^-1 is given by a norm-convergent Neumann series for all sufficiently small complex embeddings.

For prescribed inner Dirichlet datum f in H^(1/2), take the fixed right inverse Ef of the trace and solve u=Ef+w with w in V, a_X(w,v)=-a_X(Ef,v). The norm of u in H^1 is at most C||f||_(H^(1/2)); differences from the base solution and holomorphic dependence follow from the same operator inverse. Define the conormal density on the reference sphere by
<Lambda_X f,g>=-a_X(u,Eg),                                  (4)
where Eg may be chosen zero near R. The MINUS sign is necessary: the annulus's inner outward normal is the opposite of the obstacle's exterior normal. The expression is independent of the extension Eg because u solves the equation against all zero-inner-trace tests. For real X,
Lambda_X f= j_X T_X f,
where j_X dOmega is the physical surface measure and T_X is the ACTUAL exterior outward-normal DtN. Indeed integration by parts gives that identity, and the exact condition T_R at R glues u to its outgoing spherical exterior solution with matching Cauchy data. There is no interface source at R. Conversely every actual outgoing solution gives (3). Uniqueness follows from the same variational inverse near the base. In particular this is not a freely chosen boundary operator.

Equations (3)--(4) prove, in the FIXED reference trace spaces,
||Lambda_X-Lambda_b||_(H^(1/2)->H^(-1/2))<=C||X-b theta||_(C^2),   (5)
with holomorphic dependence and a uniform bound. The extra C^2 in (5) is harmless; C^1 coefficient control already suffices. Multiplication by a C^2 function is bounded on H^(1/2) and H^(-1/2): prove H^1 and L2 bounds by the product rule and interpolate, then use duality. This will also handle gauge factors.

## 3. Complex rotations give the SAME angular weight

Suppose X is axisymmetric, SO(2)-equivariant, and extends holomorphically to the complex sphere points reached by a rotation R_z about the y axis for |Im z|<=tau, with a slightly larger fixed neighborhood and with uniform small C^2 rotated embeddings
X_z(theta)=R_-z X(R_z theta),
||X_z-b theta||_(C^2)<=C epsilon.                            (6)
No real obstacle is assigned to nonreal z. For a zonal polynomial f set f_z(theta)=f(R_z theta). The variational construction makes Lambda_(X_z)f_z holomorphic in z in H^(-1/2). For real z, covariance of the ACTUAL outgoing problem gives
Lambda_(X_z) f_z = (Lambda_X f) composed with R_z.
The finite degree-l harmonic projection on each side is holomorphic, so this identity extends to complex z degree by degree. This does not assume beforehand that Lambda_X f is angularly analytic.

For a zonal degree-l coefficient the exact rotation norm is
||Y_l0 composed with R_(i tau)||_(L2)^2=P_l(cosh(2tau)).
To prove the normalization, integrate the product of two degree-l zonal harmonics and use the addition formula. The resulting polynomial identity extends from real unit vectors to complex unit vectors v,w; take w=conjugate v and v dot conjugate v=cosh(2tau). Different harmonic degrees remain orthogonal in the reference L2 and Sobolev norms.

For tau>0 there are c_tau,C_tau>0 such that
c_tau exp(2tau l)/(l+1)^(1/2) <= P_l(cosh(2tau))
                                  <= C_tau exp(2tau l)/(l+1)^(1/2). (7)
Indeed the Legendre generating function gives the Laplace integral pi^-1 integral_0^pi[cosh(2tau)+sinh(2tau)cos t]^l dt. For the lower bound restrict to t<=(l+1)^-1/2. For the upper bound, divide the bracket by exp(2tau) to obtain 1-c(1-cos t), 0<c<1/2, use 1-c(1-cos t)<=exp(-2c t^2/pi^2), and integrate the Gaussian. Handle l=0 by increasing constants.

Apply (5) to X_z at z=i tau, subtracting the spherical operator. Parseval and (7) give the exact-weight estimate
||Lambda_X-Lambda_b||_(A_tau^(1/4)->A_tau^(-3/4))<=C epsilon. (8)
The quarter powers come from the (l+1)^(-1/2) in (7); they are not dropped. Initially this is proved for polynomials, and density gives the stated bounded operator. The same proof gives boundedness, analyticity in a holomorphic small-embedding parameter, and exact-weight estimates for analytic multiplication factors: rotate the multiplier as well and use the fixed Sobolev multiplication bound above. In particular a small multiplier remains small without reducing tau on its DATUM. Extra margins are imposed on the geometry, not subtracted from the datum's weight.

## 4. The actual common meridian map and regular gauge

Fix sigma>0 and a compact interval I contained in (0,1) for Q. Put L=log(1/Q), s0=log Q. Choose one fixed annulus r_-<|w|<r_+ with
r_- < min_(Q in I) Q exp(-sigma),
r_+ > max_(Q in I) Q^-1 exp(sigma),                          (9)
and strict margins. Let Phi be holomorphic on a neighborhood of its closed annulus, real-conjugation symmetric, and uniformly epsilon-close to bw. Constants below depend on this fixed annulus, k,b,sigma,I. Take epsilon small enough for univalence and positive regular revolution on the needed compact annulus. These also follow from closeness: near pairs use derivative estimates, separated pairs use compactness and the difference quotient. No global conformal exterior is assumed.

For r=exp s, w_+=r exp(i theta), w_-=r exp(-i theta), mu=cos theta, define
M(s,mu)=[Phi(w_+)-Phi(w_-)]/(w_+-w_-),
J(s,mu)=Phi'(w_+)Phi'(w_-),
Z=[Phi(w_+)+Phi(w_-)]/2.
At the diagonal, M has its derivative value. These are holomorphic in mu through +/-1 because they are symmetric in w_+,w_-. Uniform control on the fixed compact sets follows by local Taylor expansion near the diagonal and compact separation elsewhere; no straight chord across the excluded origin is used. M is close to b and J to b^2. The physical embedding is
X_r(theta)=(r M theta_1,r M theta_2,Z),                       (10)
with physical radius from the axis Y=r sin(theta)M. It bounds a real analytic ball and gives nested whole walls for r=Q,1, since the real annular map and its revolution are a small diffeomorphism of the standard annulus, including its regular axis points.

Let w(s)=sigma+s-s0. For s0<=s<=0, the arguments defining (10) on the angular ellipse of width w(s) satisfy
min |w_+|,|w_-| >= r exp(-w(s))=Q exp(-sigma),
max |w_+|,|w_-| <= r exp(w(s))<=Q^-1 exp(sigma).
Thus (9) supplies a UNIFORM extra angular margin delta>0 at every s, including both endpoints. Cauchy bounds apply to all fixed derivatives there. At r=1, the rotated embeddings in (6) with tau=sigma+L satisfy its hypotheses. The factors M,M_s have the same analytic control.

For an ACTUAL axisymmetric Helmholtz field u, direct differentiation of v=sqrt(Y)u gives v_ZZ+v_YY+[k^2+1/(4Y^2)]v=0. Pull back conformally and then set z=sqrt(M)u and y=exp(s/2)z. The result is
y_ss-(N+1/2)^2 y+[k^2 exp(2s)J+K]y=0,
K=[J/M^2-1]/[4(1-mu^2)].                                  (11)
At either pole J=M^2, so K is holomorphic there. To verify its exact pole limit, center w_+,w_- at m=r mu and put h=i r sqrt(1-mu^2). Then M=Phi'(m)+h^2 Phi'''(m)/6+O(h^4) and J=Phi'(m)^2+h^2[Phi'(m)Phi'''(m)-Phi''(m)^2]+O(h^4). Hence K at mu=+/-1 equals -r^2 S(Phi)(+/-r)/6, where S(Phi)=Phi'''/Phi'-(3/2)(Phi''/Phi')^2. This proves removal at BOTH axes with controlled bounds. The final gauge sqrt(M), unlike intermediate sqrt(Y), is regular and nonzero there and preserves the regular spherical angular domain. The angular operator before the exp(s/2) gauge is (1-mu^2)partial_mu^2-2mu partial_mu. It has not been replaced by a flat angular operator.

Relative to the sphere the interior perturbation is the actual scalar multiplication
V_Phi(s,mu)=k^2 exp(2s)(J-b^2)+K.                            (12)
It is O(epsilon) on the uniform larger ellipses of widths w(s)+delta. Consequently it is a small multiplication operator on A_(w(s))^p uniformly in s, for p=1/4. Here is an explicit all-mode justification. The Legendre coefficients v_j of a holomorphic bounded function on a wider ellipse obey |v_j|<=C epsilon (j+1) exp(-(w(s)+delta/2)j), by truncating its Laurent/Chebyshev series and pairing with P_j. Multiplication by P_j in the orthonormal harmonic basis has bandwidth |l-m|<=j and entries of absolute value at most1, because its L2 operator norm is at most ||P_j||_infinity<=1. After exponential and polynomial conjugation, each entry is at most exp(w(s)j)(j+1)^|p|. Schur's row and column estimates therefore bound its norm by (2j+1)(j+1)^|p|exp(w(s)j). Summation gives the asserted O(epsilon) bound. No mode is cut off.

At the outer wall r=1 its reference area Jacobian is j_X=M sqrt(J): the meridian speed is sqrt(J) and Y/sin(theta)=M. The outward physical normal derivative is J^-1/2 partial_s. The TRUE outgoing boundary condition for y is therefore
y_s=B_Phi y,
B_Phi=1/2+M_s/(2M)+M^-1/2 Lambda_(X_1) M^-1/2.             (13)
This follows either by differentiating u=exp(-s/2)M^-1/2 y and using (4), or by substituting T_X=Lambda_X/[M sqrt(J)]. It retains every normal and gauge factor. Its base is
B_0 Y_l0=[1/2+kb H_l'(kb)/H_l(kb)]Y_l0.
Equation (8) and the same-weight multiplier bounds imply
||B_Phi-B_0||_(A_(sigma+L)^p->A_(sigma+L)^(p-1))<=C epsilon. (14)
The outgoing low-mode boundary condition is not replaced by -(N+1/2).

## 5. Exact spherical outgoing Green bounds

Let a=bQ and define phi_l(R)=j_l(kR)y_l(ka)-y_l(kR)j_l(ka),
A_l(s)=exp(s/2)phi_l(b exp s), C_l(s)=exp(s/2)H_l(kb exp s).
The Wronskian W(f,g)=fg'-f'g satisfies
W_R(phi_l,H_l(kR))=H_l(ka)/(kR^2),
W_s(A_l,C_l)=H_l(ka)/(kb)!=0.
Thus for L0=partial_s^2-(N+1/2)^2+k^2b^2 exp(2s), the exact inner-zero, outer-outgoing inverse kernel is
G_l(s,s')=kb A_l(min(s,s'))C_l(max(s,s'))/H_l(ka).           (15)
Its derivative jump is +1. It imposes A_l(s0)=0 and partial_s-B_0 at0; no shell Dirichlet resonance occurs, even in low degrees. The lift for a nonzero outer boundary load R_l in y_s-B_0y=R is
Z_l(s)=-G_l(s,0).                                         (16)
Indeed its outer Robin trace is +1 by the same Wronskian. The base Poisson factor for inner y(s0)=g is
D_l(s)=C_l(s)/C_l(s0).

Using (1) uniformly on R in [a,b], and estimating the TWO products of phi separately rather than dividing by their cancelling difference, gives
|G_l(s,s')|<=C/(l+1) exp(-(l+1/2)|s-s'|),
|D_l(s)|<=C exp(-(l+1/2)(s-s0)).                            (17)
The second product of phi contributes exp(-(l+1/2)(s+s'-2s0)), which is no larger than the first bound. The constants can be enlarged for the finitely many lower degrees, since their denominators H_l(ka) do not vanish and the real compact square is fixed. This gives full uniform bounds for all l and Q in I. Differentiating (15) in s costs at most C(l+1); further derivatives follow from the ODE away from its diagonal. These facts follow from the same differentiated series bounds in section1.

Let X be the Banach space with norm
||y||_X=sup_(s0<=s<=0)||y(s)||_(w(s),p),
requiring that exp(w(s)N)y(s) be continuous in the fixed polynomially weighted l2 space. The exact identity
w(s)-w(s')=s-s'
and (17) give
||G F||_X<=C||F||_X,
||Z R||_X<=C||R||_(sigma+L,p-1),
||D g||_X<=C||g||_(sigma,p).                               (18)
For the first estimate use Minkowski's integral inequality and
exp((w(s)-w(s'))l)exp(-l|s-s'|)<=1.
For the boundary lift use w(s)-w(0)=s and the factor (l+1)^-1 in (17). The base Poisson factor gives the last estimate. The continuity assertions follow by density of finite harmonic sums and these uniform estimates; dominated convergence handles the integral. Thus (18) retains the exact weight gain L. It does not assert a two-derivative elliptic gain at this critical increasing weight.

## 6. Constructing the ACTUAL deformed propagation

Solve, on this fixed space X,
y=Dg-G[V_Phi y]+Z[(B_Phi-B_0)y(0)].                        (19)
Sections4--5 show that the norm of the last two linear terms is at most C epsilon. Choose epsilon with C epsilon<1/2. The Neumann series therefore yields a unique solution in X, with
||y-Dg||_X<=C epsilon||g||_(sigma,p).                       (20)
This is a convergent all-mode correction including the true outgoing boundary perturbation, not a bounded-shell replacement.

We check physical identification, not just an abstract integral equation. Since sigma>0, all elements of X have uniformly smooth angular restrictions on the REAL sphere, with every angular derivative controlled by a fixed smaller positive exponential weight. The source V_Phi y and the outer load in (19) are correspondingly smooth there. The differentiated kernel bounds and its jump show that (19) is a classical solution of (11) in the real annulus, smooth in angle, C2 in s and then smooth by differentiating the equation; it has y(s0)=g and boundary condition (13). Equivalently these assertions follow first for finite angular approximations and then in real C^m by the exponential bounds. Inverting the regular gauge gives a true three-dimensional axisymmetric solution, including both poles. At the outer wall attach the ACTUAL outgoing exterior solution whose trace is M_1^-1/2 y(0). Formula (13) matches its normal derivative exactly. Green's identity therefore produces no surface source at the attachment. The glued field is an outgoing exterior Helmholtz solution for the inner obstacle, with datum Q^-1/2 M_Q^-1/2 g. Its uniqueness follows from the real variational exterior construction of section2 applied at the inner embedding (or its identical construction at radius a). Hence it is precisely the physical outgoing Dirichlet propagation E_Phi,Q of that datum. No equality in a buried component, exterior pole, or globally conformal map is assumed.

Define
K_Phi,Q=Q^-N M_1^(1/2) E_Phi,Q Q^-1/2 M_Q^-1/2.           (21)
Multiplication and composition order are as written. Equations (19)--(20) prove that K maps A_sigma^p boundedly to itself and
||K_Phi,Q-K_0,Q||<=C epsilon.
Its spherical diagonal is
K_0,Q Y_l0=Q^(-l-1/2) H_l(kb)/H_l(kbQ) Y_l0.              (22)
Every diagonal value is nonzero, and by (1) they tend to Q^(1/2) uniformly on I. The finitely many lower values have a positive minimum in modulus on compact I. Thus K_0,Q has a bounded inverse. Taking epsilon smaller once more, K_Phi,Q is boundedly invertible on A_sigma^p. In particular (21) maps onto the ENTIRE stated output space; this is not merely an upper bound on the chosen field. At fixed real Q the construction also depends holomorphically on a complexified small Phi in its fixed geometry norm: all variational inverses, gauge factors, multipliers and the final Neumann inverse are norm-holomorphic on the common bounded spaces. Uniformity for real Q in I is asserted; no unproved complex-Q change of exponentially weighted spaces is needed.

## 7. Domain test on the ACTUAL residual and its physical limit

Let q be any axisymmetric Helmholtz incidence entire on C3. Its complete traces q_a=q composed with X_Q and q_b=q composed with X_1 belong to A_sigma^p and A_(sigma+L)^p, respectively. In fact the strict geometric margins give a slightly larger ellipse for each trace. To see the axis condition without dividing by a square root, expand the entire rotation-invariant function in powers of the axial coordinate and of x_1^2+x_2^2; each invariant homogeneous Taylor polynomial has this form. On the embedded complex sphere these become Z and r^2(1-mu^2)M^2. Uniform convergence on compact sets proves holomorphy through mu=+/-1. The same fact follows by complexifying its SO(2) invariance. No angular density replaces q.

For the ACTUAL total field U=q+s with inner zero boundary,
F=U|_(outer)=q_b-E_Phi,Q q_a.                             (23)
Consequently M_1^(1/2)F belongs to A_(sigma+L)^p by (21). The complete actual residual is thus in the domain of the actual normalized outgoing inverse. The explicit outgoing correction with outer trace -F has inner trace
f=-Q^-1/2 M_Q^-1/2 K_Phi,Q^-1[Q^-N M_1^(1/2)F].            (24)
It is smooth on the whole real inner wall because sigma>0, and its outgoing extension is the actual solution just constructed. It has no source in the exterior of that inner obstacle. Adding it to U preserves q and cancels the WHOLE outer trace exactly, but generally changes the inner trace to f. Formula (24) is not a real normal displacement and is not a two-obstacle counterpair. The compatibility f=-gamma_a h_a with real h_a, together with the other shape terms, remains a separate equation. Thus this is a new actual complex outgoing range bridge, not a concealed solution of the nonlinear real-wall problem.

## 8. Relation to the actual prescribed-first-field family and original target

The proof above does not select or change a first field. It applies to any fixed holomorphic V on C minus0 in Phi_t=bw+tV and Q_t=qbar+t ell, for sufficiently small real t depending on the ONE annulus (9) and sigma. The complete phase019 carrying proof appended to this submission provides exactly that property for its actual Laurent V, both entire first wall velocities, its exact compatible u,chi and full W. It also supplies the actual corrected entire q_t. Applying (21)--(24) therefore uses the same trial walls, same incidence and same W; the finite compatibility cancellation is not rolled back or silently replaced. No unchanged certificate is being rerun as a new result: it is a carrying dependency of this actual-family application, while the new operator statement and proof are (3)--(24).

All normalizations above retain an arbitrary fixed k>0. For a different prescribed axis d use a real orthogonal rotation sending e_z to d. This preserves the Euclidean equation, outgoing condition, boundary traces and incident amplitude. The appended carrying proof gives the precise scaling of its dimensionless auxiliary base to the already fixed k. Nothing here supplies the pure-plane endpoint or narrows the original uniqueness class.

The exact original physical arrow remains a nonzero-parameter coupled real-wall/outgoing whole-boundary solution with the prescribed complete W and globally entire common incidence. This proof closes an actual deformed complex propagation estimate and the actual-residual domain test; it does not supply the conjugate real-wall inverse or a convergent nonlinear geometry correction.

## 9. Primary grounding and reproducibility

The direct variational proof was informed by Simon Chandler-Wilde, Zurich Summer School notes, sections1.5--1.7, especially Theorem1.14: the bounded-domain Helmholtz problem with the exact exterior spherical DtN is equivalent to the outgoing exterior problem, by matching Cauchy traces and the outgoing expansion. Its complete proof and Fredholm argument were inspected from the downloaded primary notes. Equations (1)--(5) supply the needed statement and proof here, including small complex embeddings and the sign of the inner conormal, so no uninspected general theorem about complex obstacles is imported. Riesz representation, elementary trace estimates and the compact-operator inverse argument are given in their used scope above.

Escapil-Inchauspe--Jerez-Hanckes, arXiv:2011.10344, Theorems3--4 and the carrying Cauchy-data derivative argument, were inspected as ordinary Sobolev shape-calculus background. They do not assert our exact exponential angular weight and are not used as a premise for (8). The periodic infinite-depth harmonic result arXiv:2201.04675 was already scope-checked in phase019 LIT2; it is not substituted for (13). The elementary harmonic rotation and radial formulas are proved above. No floating-point or finite-section computation is evidence for (19)--(24).

The exact new statement and this complete proof, together with the actual-family carrying proof, are materialized as UTF-8 bytes. No new runtime, package, model, service or formalization is required. Fresh independent verification must assess this entire statement and proof; no historical verdict is a premise.


# Main new scoped theorem

# Actual exact-width outgoing propagation between common conformal walls

## Statement
Fix k>0, b>0, sigma>0 and a compact interval I contained in (0,1). Choose a fixed annulus r_-<|w|<r_+ with r_-<min_(Q in I) Q exp(-sigma) and r_+>max_(Q in I) Q^-1 exp(sigma), with strict margins. Let Phi be a real-conjugation-symmetric holomorphic univalent meridian map on a neighborhood of the closed annulus, with ||Phi-bw||_infinity<epsilon. For sufficiently small epsilon the revolutions of Phi(Q exp(i theta)) and Phi(exp(i theta)) are two nested admissible analytic walls. No global conformal map of the exterior is assumed.

For r=Q,1 define w_+=r exp(i theta),w_-=r exp(-i theta),mu=cos(theta),
M_r(mu)=[Phi(w_+)-Phi(w_-)]/(w_+-w_-),
with the derivative value at the diagonal and square roots near sqrt(b). Let E_Phi,Q be the ACTUAL outgoing Helmholtz Dirichlet propagation from the whole inner wall to the whole outer wall, pulled back by these conformal circle parameters. Let N Y_l0=l Y_l0 for orthonormal zonal harmonics, and let A_tau^p have norm squared sum_l exp(2tau l)(l+1)^(2p)|f_l|^2. Set p=1/4 and L=log(1/Q).

There are constants epsilon0,C>0, depending only on the fixed data and margins, such that for 0<epsilon<epsilon0 and every Q in I:

1. The ACTUAL exterior conormal DtN on the outer wall, in reference measure, satisfies the same-weight bound A_(sigma+L)^(1/4)->A_(sigma+L)^(-3/4). Its difference from the spherical conormal operator has norm at most C epsilon. The correctly conjugated outgoing boundary operator for y=exp(s/2)sqrt(M)u, s=log r, is
B_Phi=1/2+M_s/(2M)+M_1^(-1/2) Lambda_(X_1) M_1^(-1/2).
Its difference from B_0 Y_l0=[1/2+kb H_l'(kb)/H_l(kb)]Y_l0 obeys the same order-one weighted estimate. Both physical axes, the actual surface Jacobian and the low Helmholtz modes are retained.

2. The full normalized propagation
K_Phi,Q=Q^(-N) M_1^(1/2) E_Phi,Q Q^(-1/2) M_Q^(-1/2)
is a bounded invertible operator A_sigma^(1/4)->A_sigma^(1/4), with
||K_Phi,Q-K_0,Q||<=C epsilon,
K_0,Q Y_l0=Q^(-l-1/2) H_l(kb)/H_l(kbQ) Y_l0.
All factors are composed in the written order. Thus the correctly gauged ACTUAL outgoing propagation has exactly L of angular width gain, with a bounded inverse on that output space. This is a statement about all modes, not a finite matrix or a strict-width estimate. At fixed real Q the operators also depend holomorphically on a small complexified holomorphic-map parameter on the stated fixed domains.

3. For every axisymmetric entire Helmholtz incidence q on C3, the ACTUAL total field U=q+s with zero whole inner trace has outer residual F=q_b-E_Phi,Q q_a in the stated output space. There is a unique outgoing correction with outer trace -F whose inner datum is
f=-Q^(-1/2) M_Q^(-1/2) K_Phi,Q^(-1)[Q^(-N) M_1^(1/2) F]
in A_sigma^(1/4). This is a genuine smooth outgoing exterior field with no exterior source. Adding it preserves the entire incidence and zeros the whole outer trace, but changes the inner trace to f in general. It is not an admissible two-obstacle same-data pair or an implemented real normal displacement.

4. These operator and actual-residual conclusions apply to the phase019 actual Phi_t=bw+tV and Q_t=qbar+t ell family, including its exact finite incidence correction, at sufficiently small real t depending on ONE chosen annulus and sigma. The complete carrying proof below supplies the entire Laurent V, both prescribed first wall velocities, the exact compatible u,chi and full W. None is modified or replaced by a jet or truncation. No common nonzero parameter for all annuli or angular widths is asserted.

The coupled real-wall inverse and nonlinear two-whole-zero-wall solution remain unproved. The exact coefficient-one plane physical endpoint is downstream. This local operator theorem is not full-class uniqueness, an original counterpair or final nonauthor audit. The original fixed k,d, coefficient-one plane and complete admissible obstacle class remain the target, UNRESOLVED.


# Complete deformed real-wall argument R

# Actual deformed real projection and a physical Newton correction

This is a new downstream proof, not covered by req1. Its carrying inputs are the complete base construction/certificate in C, and the complete exact-width actual outgoing propagation proof N. No verdict is a premise. All conclusions below are local near the specified auxiliary incidence; none is an original plane counterpair.

## 1. Precise setting and the projection without individual normal division

Use the normalized k=1 base in C, fix one of its exact compatible u in (.08,.09),chi, and put zeta=u+i v, v=1/10, qbar=a/b. The fixed real constants are gamma=-1/a^2, alpha=-1/(ab), beta=-1/(b^2 E_3). At the base the phase-normalized normals are c_a0=gamma(1+zeta P3), c_b0=B=alpha+beta zeta P3. The complete W and its two first velocities are those of C.

Fix sigma>0 and p=1/4. Take a fixed strict meridian annulus as in N, with enough extra margin to increase sigma by some fixed delta>0. For real-conjugation-symmetric Phi close to bw there, and real Q close to qbar, take the two actual conformal walls. Let qinc lie close to q0 in the fixed finite-dimensional entire axisymmetric space span{q0,p,Q1,Q2}, with Q1,Q2 the exact regular controls in C. Let U=qinc+s be the ACTUAL outgoing inner-obstacle total field with whole inner zero trace. Write

F=e^(-i chi) U|_b,
c_a=e^(-i chi) partial_nu U|_a,
c_b=e^(-i chi) partial_nu U|_b,
F_j=e^(-i chi)[Q_j|_b-E Q_j|_a], j=1,2.                 (R1)

All traces use the respective conformal circle angular parameters and actual outward normals. E is the actual outgoing propagation of N. Put T=sigma+log(1/Q). All coefficient conjugations f# are analytic reflection f#(mu)=conjugate(f(conjugate(mu))), not conjugation of a complex argument inside a holomorphic identity.

For a complex function define the real-linear coefficient maps
R f=(zeta f#-conjugate(zeta) f)/(zeta-conjugate(zeta)),
S f=(f-f#)/(zeta-conjugate(zeta)).                         (R2)
They take real values on the real interval, are bounded on every stated analytic coefficient space, and f=R f+zeta S f. In ordinary real and imaginary parts, R f=Re f-(u/v)Im f, S f=Im f/v. Set b_R=R c_b, b_S=S c_b. At the base b_R=alpha, b_S=beta P3. Thus on a fixed larger ellipse b_R stays uniformly away from zero for sufficiently small perturbations. Define
J_b f=S f-(b_S/b_R)R f=Im(c_b# f)/(v b_R)                 (R3)
on the real interval, with its analytic extension given by (R2).

Here is an actual-field justification of the analytic normal estimates used in this argument. Apply N on the same strict annulus with sigma increased by a fixed smaller part of delta. Its true outgoing solution for the inner datum -qinc|_a gives the actual scattered field throughout the conformal shell and at both walls. Differentiating D,G,Z in N costs at most one angular order: the estimates in (17) there give y_s in A_(w(s))^(p-1), bounded by the inner datum in A_(sigma)^p and the corresponding source and boundary load norms. The derivative of G loses its (l+1)^-1, and the derivative of Z maps the boundary-load space A_T^(p-1) to the same polynomial order; the exact exponential factors still cancel. Thus with the increased width, y and y_s are analytic through both axes with a fixed spare width. The physical normal derivative is (r sqrt(J))^-1 partial_s U; all its factors are regular at the poles. The gauge, incidence traces and outgoing inverse are continuous in the small geometry and finite incidence parameters, by their explicit estimates and inverses. At a round inner radius bQ the q0 field is a finite l=0,3 field, continuously tending to U0 as Q tends qbar. Comparing with that field gives c_a->c_a0 and c_b->B on the fixed smaller ellipses, with every fixed derivative. This proves, for these ACTUAL fields, the small multiplier bounds needed below on A_sigma^p and A_T^p. No chosen source is substituted for their normals. In particular b_R has no complex zero on the required ellipse, even though c_b itself may have complex zeros.

## 2. Completing the carrying shifted inverse in the exact Hilbert spaces

C uses unnormalized Legendre coefficients h_n. Since Y_n0=sqrt((2n+1)/(4pi))P_n, the norm A_sigma^p is equivalent to
sum_n e^(2sigma n)(n+1)^(2s)|h_n|^2, s=p-1/2=-1/4.       (R4)
Keep this half-power conversion; it is not an l-infinity norm.

Let A be the exact base scalar matrix in C and let D_n be its actual normalized-row denominators there at the selected u. Bcal h has row (A h)_(n+3)/D_n. C proves that Bcal is invertible on l-infinity by its full finite-core certificate and analytic tail. We now prove its bounded invertibility on (R4), without asserting that an l-infinity estimate automatically is an l2 estimate.

The matrix has columns n-3 through n+9 in its n-th shifted row. Its diagonal is1 for n>=32. The one-M off-diagonal terms have only forward shifts2,4,6, and total row sum<.04. The backward terms have total sum<=20 rho_n with rho_n decreasing superfactorially, exactly as in C; all other terms are forward. Conjugate by weights w_n=e^(sigma n)(n+1)^s. For each of the finitely many shifts, the polynomial ratio tends to1. Forward exponential factors are at most1; backward factors are at most e^(3sigma). Therefore for all sufficiently large N the absolute row sum of the conjugated off-diagonal block on n,j>=N is <.1. Each column has at most12 off-diagonal entries, each <.1, so its column sum is <1.2. Schur's inequality bounds the l2 norm by sqrt(.12)<1/2. It follows directly from Cauchy-Schwarz with row weights and summation. The tail has a bounded Neumann inverse on (R4).

For a forcing g in (R4), positive sigma implies ||g||_infinity<=C_sigma||g||_(R4). First take the unique bounded solution h=Bcal^-1 g supplied by C. Its finite head is bounded by C||g||_(R4). Solve the tail equation with that fixed head using the just-proved weighted inverse. Its forcing is the weighted g tail plus a finitely supported head contribution because the original matrix is banded. The weighted solution is bounded. The unweighted tail has norm<.04 off diagonal, so uniqueness with that same head identifies it with h. This proves h belongs to (R4) and gives its bounded norm there. Conversely bounded injectivity from C proves injectivity on (R4). This establishes the Hilbert isomorphism, with ALL rows and backward terms retained. No old numeric certificate is replayed for its own sake; its finite core and the full carrying proof are supplied as the independent verifier's evidence boundary.

The denominators satisfy c qbar^(n+1)<=|D_n|<=C qbar^(n+1) for all sufficiently large n, and are nonzero in the finite head. The lower bound is explicit in C; the upper bound follows from its finite band formula and |E_l|<=C qbar^(l+1). Thus taking rows >=3 is an isomorphism between the corresponding normalized forcing and A_(sigma+log(1/qbar))^p. After adjoining the two exact controls, the map
(h,d1,d2) -> P_(>=1)[A h-d1 P1-d2 P2]                    (R5)
is a bounded isomorphism from real A_sigma^p x R2 onto the real nonconstant part of A_(sigma+log(1/qbar))^p. Indeed solve the normalized high rows for h, then set d_j=(A h-g)_j for j=1,2. Row0 is omitted, exactly as written.

## 3. Variable modulus and the ACTUAL deformed real operator

One cannot compare the multipliers Q^n with qbar^n in an unnormalized fixed norm when Q!=qbar. Define
D_n(Q)=(Q/qbar)^(n+1) D_n.                               (R6)
Use these denominators on rows n+3 and unchanged finite row coordinates1,2. This identifies each real target P_(>=1)A_T^p with a fixed Hilbert space (R4) plus R2; its norm and inverse norm are uniform for Q near qbar.

Set
A_t h=(v alpha/gamma) J_b E(c_a h),
G_j=(v alpha/gamma) J_b F_j.                             (R7)
The subscript t labels a nearby physical configuration, not necessarily only the trial curve. At the base A_t=A and G_j=P_j, by the exact algebra in C. The actual augmented operator is
L_t(h,d)=P_(>=1)[A_t h-sum_j d_j G_j].                    (R8)

After the identifications (R4),(R6), L_t is a small bounded-operator perturbation of (R5). Here are the full exponential-weight reasons. N gives
E=M_1^-1/2 Q^N K_Phi,Q Q^1/2 M_Q^1/2,
with K_Phi,Q close in A_sigma^p operator norm to the spherical K_0,Q. All input multipliers are controlled at width sigma. All output multipliers, including those in J_b and the regular gauges, are controlled at width T. Conjugating an output multiplier by Q^-N transports precisely the norm A_T^p to A_sigma^p and does not cost another angular width. Coefficient conjugation commutes with the real diagonal Q^N. Thus these compositions preserve the asserted small norm. The remaining comparison in Q at the sphere is also in operator norm: for m_l(Q)=Q^-l H_l(b)/H_l(bQ),
partial_Q log m_l(Q)=-l/Q-b H_l'(bQ)/H_l(bQ)=1/Q+O(1/l)
uniformly on the real positive compact interval, by N's full radial bounds. The finitely many low degrees are continuous with no Hankel zero. Hence m_l and its Q derivative are uniformly bounded, so m(Q) is norm-Lipschitz. The factors of Q introduced by a finite shift in (R6) are bounded and continuous. For output base multipliers P3 their degree bandwidth is finite. For their small deformed remainders the preceding conjugated-multiplier estimate applies directly; no band truncation is made. The finite incidence responses F_j are close in the same output norm by the exact propagation and the entire incidence traces. This verifies every part of the small perturbation claim, including varying Q.

Neumann perturbation of the full isomorphism (R5) now proves that (R8) is a bounded isomorphism for the ACTUAL nearby configurations. This is the deformed real projection, not merely the frozen base inverse. Individual complex zeros of c_a,c_b are not divided out: c_a only multiplies h, and the denominator b_R is the nonzero fixed-phase combination in (R2). Every h and d obtained from real data is real, because (R8) is a real-linear isomorphism of real spaces.

## 4. Complete projected shape derivative and its physical reconstruction

For the actual residual F of (R1) form g=(v alpha/gamma)J_b F. Solve
L_t(h_a,d)=P_(>=1)g,
h_b=-R[F+sum_j d_j F_j-E(c_a h_a)]/b_R.                  (R9)
The resulting h_a belongs to real A_sigma^p, h_b to real A_T^p, and d in R2, all with norm at most C||F||_(A_T^p). Let
V=F+sum_j d_j F_j-E(c_a h_a)+c_b h_b.                    (R10)
Then R V=0 exactly and P_(>=1)S V=0 exactly, so
V=zeta c                                                     (R11)
for a single real scalar c. These equations retain all boundary modes. In particular they do not assume the degree0 compatibility equation away from the base.

To identify the derivative, perturb the actual walls by real normal graphs epsilon h_a and epsilon h_b, and the incidence by epsilon sum_j d_j Q_j. The Eulerian derivative w of the actual outgoing inner-obstacle total field has incident derivative sum_j d_j Q_j and inner trace -partial_nu U h_a. Consequently its phase-normalized outer trace is sum_j d_j F_j-E(c_a h_a). Adding the actual outer normal evaluation term gives exactly (R10) minus F.

For completeness this shape identity follows directly from the variational construction, with no assumed wall solution: extend h_a nu_a by a smooth compactly supported vector field near the inner boundary, zero near the outer wall and infinity, and pull back the equation. The coefficient inverse of N section2 is differentiable by its norm-convergent resolvent series. Subtracting grad U dot the deformation from the material derivative gives the Eulerian derivative, which satisfies the unchanged Helmholtz equation on every fixed interior subset. Differentiating the exact inner zero trace gives w=-partial_nu U h_a there. Outside the compact deformation its scattered part is outgoing. Exterior uniqueness identifies it with the outgoing Dirichlet response just stated. On the outer wall differentiation of U(X_b+epsilon h_b nu_b) gives w+h_b partial_nu U; no tangential term is omitted because these are actual NORMAL graphs at this configuration. Their relation to a future conformal parametrization is not assumed.

This constructs the full outgoing derivative, the two real normal velocities and two actual entire incidence controls at the DEFORMED walls, with only the explicitly retained scalar (R11). It does not identify the linearized trace with a nonlinear zero trace.

## 5. One genuine nonlinear update and exact flux control of its remainder

Use (R9) with epsilon=1 to form the actual new walls X_a+h_a nu_a and X_b+h_b nu_b, and incidence qinc+sum_j d_j Q_j. For small residual their real C^m norms are small by positive sigma. They are nested real smooth axisymmetric spheres as embedded surfaces; each bounds an admissible obstacle with connected exterior. Their common incident field is globally entire. Solve the actual outgoing problem for the new inner obstacle and denote its total field by U_new. Pull its outer trace back by the NEW normal-graph parametrization but retain the original parameter mu. It has the form
e^(-i chi) U_new|_(b,new)=zeta c+R2,
||R2||_(C^m(S2))<=C_m ||F||_(A_T^p)^2                   (R12)
for every fixed m, provided the fixed-neighborhood smallness assumptions hold. No analytic norm at a new conformal wall is claimed in this estimate.

Here is a quantitative justification of the genuine nonlinear remainder. On a reference annulus for the inner obstacle, a normal-graph perturbation H changes the pullback coefficients by a convergent matrix power series, with linear bound C||H||_(C^1) and second remainder C||H||_(C^1)^2. Its variational inverse has the same first and second bounds by the resolvent identity, uniformly near the fixed actual configuration. The incident trace has the ordinary Taylor bounds; its mixed variation with the finite incidence coefficient d is bounded by C||H||_(C^1)|d|. These give a quadratic remainder in H1 on the fixed reference exterior annulus. Choose the inner deformation map to be the identity on a fixed neighborhood of the outer wall; this is possible because the two walls have a positive fixed separation. In that neighborhood all Eulerian remainders solve the constant-coefficient Helmholtz equation. Their H1 bounds control every C^m norm on a smaller neighborhood: multiply by nested smooth cutoffs, use the Fourier estimate ||v||_(H^(s+2))<=C(||Delta v||_(H^s)+||v||_(L2)), absorb cutoff first derivatives on a larger neighborhood by the interpolation inequality, and iterate. Sobolev embedding follows directly by Cauchy-Schwarz in the Fourier integral for s>m+3/2. Taylor expansion of the outer normal-graph evaluation therefore has a quadratic C^m remainder bounded by C_m times (||h_a||_(C^(m+2))+||h_b||_(C^(m+2))+|d|)^2. The positive exponential input widths bound each of these real C^(m+2) norms by C_(m,sigma)||F||_(A_T^p). This proves (R12) for each fixed m. The smallness needed for physical embeddings only uses a fixed finite C^2 norm, not all C^m norms simultaneously.

The actual field U_new vanishes on the WHOLE new inner wall. Green's identity on the actual connected shell therefore gives, with its actual outer surface element,
0=integral Im(conjugate(U_new)partial_nu U_new)dS.
Let c_b,new=e^(-i chi)partial_nu U_new. Substitute (R12):
0=c integral Im(conjugate(zeta)c_b,new)dS
     +integral Im(conjugate(R2)c_b,new)dS.                (R13)
At the base the first integral is -4pi b^2 v alpha!=0, since Im(conjugate(zeta)B)=-v alpha pointwise. It remains bounded away from zero for small real configurations and corrections. The actual normal derivatives and area remain uniformly bounded. Thus |c|<=C||R2||_(C^0), and (R12) improves to
||U_new|_(b,new)||_(C^m)<=C_m||F||_(A_T^p)^2.             (R14)
The normal-derivative sources were retained throughout; only the zero value on the inner wall removes its flux term. This is a physical nonlinear improvement, not a declaration that the new outer wall is zero.

For the phase019 trial family, F=O(t^2) in the chosen fixed output space, by its complete source proof. Hence (R9) is O(t^2), the actual new residual is O(t^4) in every fixed real C^m norm, both prescribed first wall velocities and the complete Eulerian first field W are unchanged, and the entire incidence still has derivative p-q0. The outgoing part remains nonzero by continuity of its original nonzero l0 coefficient on a fixed exterior sphere. A zero wall at the plane endpoint is not obtained. Multiplying local incidence corrections by an endpoint-preserving factor is algebraic and is not a physical endpoint theorem.

## 6. Exact boundary of this argument

The inverse (R8) uses a common conformal wall parameter and the two distinct angular widths sigma and T=sigma+log(1/Q). The physical update in section5 uses independent normal graphs. We have not proved a uniform quantitative reparametrization of every successive updated pair into the required common holomorphic annulus together with the analytic normal/source estimates and nonlinear remainders on a shrinking scale. The C^m estimate (R14) alone does not put the next ACTUAL residual in the next analytic inverse domain. A one-step all-mode Newton correction therefore does not prove convergence, a nonzero-parameter pair or the original fixed-plane target. This is the precise next iteration test, not an assertion that the actual updated residual fails it.

This proof differs from antecedent finite-order repairs: (R8) is an actual deformed-wall, all-mode real projected inverse with explicit domain and full outgoing reconstruction; (R12)--(R14) implement it on a fixed NONZERO-parameter actual residual. The O(t^4) order alone is not counted as new. All general geometric restrictions in this statement describe a local auxiliary construction and do not replace the original uniqueness class.


# Complete uniform-scale nonlinear argument J

# Closing the local auxiliary two-wall continuation by an analytic iteration

This complete candidate extends the preceding exact-width proof N and actual projected inverse proof R. R section6 records the limit of its one-step argument; the purpose here is to prove the missing iteration estimates rather than assume them. The original prescribed-plane endpoint is NOT claimed. The whole supplied proofs C,N,R are carrying text, not verdict premises.

## 1. A uniform geometry neighborhood at the terminal angular weight

Write A_H={exp(-H)<|w|<exp(H)} and
||Phi-bw||_(m,H)=max_(0<=j<=m) sup_(closure A_H)|(w partial_w)^j(Phi-bw)|.
Fix m=12. Let H range in a compact positive interval and Q in a fixed small real interval I about qbar, subject to sigma=H-log(1/Q)>=sigma_*>0. All constants below are uniform in these compact intervals. Maps are initially holomorphic on a neighborhood of closure A_H and real-conjugation symmetric. Smallness in this norm makes the needed actual meridian revolution a diffeomorphism, including the axes; this follows from the same difference-quotient argument as N, on the real compact shell, whose distance from the annulus boundary is bounded below by sigma_*.

We first strengthen N's estimates so that their constants depend on this finite derivative norm and not on an unrecorded positive analytic margin. For r=exp s on the shell and w(s)=sigma+s-log Q, the two map arguments on the angular ellipse of width w(s) lie in closure A_H. A complex-rotated embedding and its first two real spherical derivatives use at most three derivatives of Phi. The divided differences near w_+=w_- are controlled by Taylor expansion on fixed disks at +/-r; these disks remain inside A_H uniformly because sigma_*>0. Off the diagonal the denominator is separated, and the formulas in N apply directly. Thus the small C2 embedding bound required for the variational exterior inverse is uniform from ||Phi-bw||_(12,H), even at the terminal weight. The regular potential K and its angular derivatives use at most three more map derivatives than their scalar derivative order. No Cauchy division by a shrinking domain margin is needed for these finite derivatives.

Here is a proof of the higher-weight Sobolev version needed to control the ACTUAL normal multipliers. For an integer r>=0 differentiate the covariance identity in N r times in the complex rotation parameter z. Differentiation of the variational inverse is legitimate in operator norm and is bounded by the first r derivatives of the embedding in C2, since derivatives of an inverse are finite products of that inverse and derivatives of its coefficients. For a polynomial f,
partial_z^r[Lambda_(X_z) f_z]
 =sum_(j=0)^r binom(r,j)(partial_z^(r-j)Lambda_(X_z))partial_z^j f_z.    (J1)
Set A(z)=Lambda_(X_z)-Lambda_b and f_z=f composed with R_z. The bounded Sobolev operator derivatives are partial_z^q A(z), not the whole differentiated product on undifferentiated data. For 0<=q<=r, differentiating the same variational inverse and its coefficients gives
||partial_z^q A(z)||_[H^(1/2)->H^(-1/2)] <= C_r epsilon.
Every positive derivative of the covariantly rotated spherical embedding vanishes; each positive derivative of its perturbation is O(epsilon) in the required C2 norm. The inverse-derivative formulas are finite products of uniformly bounded inverses and coefficient derivatives, with at least one O(epsilon) factor. These bounds use the existing finite map derivatives and the fixed pole disks specified below; no shrinking angular margin is used. Covariance and coefficientwise holomorphic continuation give g_z=A(z)f_z for g=(Lambda_X-Lambda_b)f. The COMPLETE Leibniz estimate is
||partial_z^r g_z||_H^(-1/2)
 <= sum_(j=0)^r binom(r,j) ||partial_z^(r-j) A(z)||_[H^(1/2)->H^(-1/2)] ||partial_z^j f_z||_H^(1/2)
 <= C_r epsilon sum_(j=0)^r ||partial_z^j f_z||_H^(1/2).
Also ||g_z||_H^(-1/2)<=C epsilon ||f_z||_H^(1/2). The input derivatives in this formula are essential. In particular, this is not an H^(1/2)->H^(-1/2) bound for the whole r-th differentiated product when r>0. Only r=0 and r=4 are used below; no arbitrary-r conclusion from the fixed twelve-derivative neighborhood is asserted.

For a zonal degree l, let L_y denote the rotation generator, with integer eigenvalues m in [-l,l]. The exact squared norm of its rotated r-th derivative is
sum_m m^(2r)|a_lm|^2 exp(-2tau m)=2^(-2r) partial_tau^(2r)P_l(cosh(2tau)).
Together with the zeroth derivative this is comparable, uniformly for tau in a positive compact interval, to (l+1)^(2r)exp(2tau l)/(l+1)^(1/2). The upper bound follows from |m|<=l and N's exact rotation norm. For the lower bound use the Laplace integral of P_l: differentiating its positive factor A(t,tau)=cosh(2tau)+sinh(2tau)cos t an even number of times gives nonnegative terms, because A''=4A and an even total derivative order has an even number of A' factors. Retain the term l(l-1)...(l-2r+1) A^(l-2r)(A')^(2r), and restrict 0<=t<=c/sqrt(l+1). There A'/A is bounded below by a positive constant and the same Gaussian lower estimate as N applies. This proves the bound for l>=2r; the finite lower degrees are covered by the zeroth derivative. Consequently (J1) gives
Lambda_X-Lambda_b: A_tau^(p+r) -> A_tau^(p+r-1), norm O(epsilon), p=1/4. (J2)
For clarity, at z=i tau put M_(l,j)=sum_m m^(2j)|a_lm|^2 exp(-2tau m). The preceding moment comparison gives M_(l,j)<=C_j exp(2tau l)(l+1)^(2j-1/2), and M_(l,0)+M_(l,r)>=c_r exp(2tau l)(l+1)^(2r-1/2). Hence
sum_(j=0)^r ||partial_z^j f_z||_H^(1/2) <= C_r ||f||_A_tau^(r+1/4),
||g_z||_H^(-1/2)^2+||partial_z^r g_z||_H^(-1/2)^2 >= c_r ||g||_A_tau^(r-3/4)^2.
These two inequalities and the complete Leibniz estimate prove J2 on polynomials, and density gives the same physical operator on A_tau^(r+1/4). The smaller-width limit and Fatou argument below supply the endpoint width. This spells out the already displayed rotation-moment argument with the higher input domain retained.
This is an exact-weight estimate, not a loss of r units of angular width. Analytic multiplication satisfies the analogous same-space estimate: differentiate the rotated product r times, use the C2 multiplier bound in H^(1/2), and use the same rotation norm. A scalar coefficient with r+2 controlled rotated derivatives suffices.

Apply this for r=0 and r=4. The gauge and V in N have all required derivatives controlled by the twelve map derivatives (the largest required map order is at most9). N's exact Green proof therefore works uniformly both in p and in p+4. Differentiating its radial kernel gives y_s in A_(w(s))^(p+3). At the inner endpoint the physical normal is (Q sqrt(J_Q))^-1 partial_s U, and at the outer endpoint it is J_1^-1/2 partial_s U. All factors are regular. The entire incidence traces in the finite space span{q0,p,Q1,Q2} have uniformly bounded A_(w(s))^(p+4) norms, and are close to the finite base trace when the geometry and incidence parameters are close. This follows directly by differentiating their complex-rotated compositions, on a fixed compact subset of C3. Thus c_a and c_b of R are close to their base values in A_sigma^(p+3) and A_H^(p+3), respectively.

The rotation norm identifies A_tau^(p+3) with the H^(7/2) norm of the rotated zonal function. On S2, H^(7/2) embeds in C2: in a finite smooth chart cover this follows by the Fourier Cauchy-Schwarz inequality, since 7/2>2+2/2. Hence the actual normal multipliers and their first two rotated derivatives are uniformly small perturbations of their base multipliers. In particular R c_b stays uniformly away from zero on the full complex ellipse: the set of values of (R_(i tau)theta)_z for real theta in S2 is the filled ellipse. All arguments in R sections1--4, including the Hilbert completion of the base inverse, the varying-Q normalization and the two finite controls, therefore have UNIFORM constants in this twelve-derivative neighborhood, without a disappearing margin. The base tail estimates are uniform for sigma in the chosen compact interval; choose the tail start once using its largest sigma and smallest positive sigma. No full fixed datum is multiplied by a divergent margin constant at successive iterations.

The estimates just proved at the boundary of a closed ellipse may equivalently be obtained first at smaller widths and then by increasing the widths to the endpoint. The finite derivative bounds above keep the constants uniform; coefficientwise convergence and Fatou's inequality give the endpoint norms. This avoids assuming a boundary analytic continuation beyond A_H with a uniform extra width.

## 2. Putting the real normal correction in the common conformal chart

Let h_a,h_b,d be the ACTUAL projected correction of R9, with e=||F||_(A_H^p). We construct a holomorphic map increment Xi and a REAL modulus increment dQ that have exactly these two normal velocities, allowing harmless tangential reparametrization.

On the real circles put g_b=h_b/sqrt(J_1), g_a=h_a/(Q sqrt(J_Q)). Write their even real Fourier expansions g_b(e^(i theta))=sum_(n in Z)B_n e^(in theta), g_a=sum A_n e^(in theta), with A_-n=A_n and B_-n=B_n real. Define dQ=Q(A_0-B_0), f_0=B_0, and, for n>=1,
f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n)).                   (J3)
Let f(w)=sum f_n w^n, and Xi(w)=w Phi'(w) f(w).
Every denominator is bounded away from zero uniformly in n>=1 and Q in I. These are complete convergent Laurent series, not cutoffs. On the outer circle Re f=g_b; on the inner circle Re f=g_a-dQ/Q. The normal component of Xi is r sqrt(J_r) Re f. Varying the inner circle radius adds dQ sqrt(J_Q). Hence Phi+eta Xi, Q+eta dQ has exactly h_a,h_b as its normal velocities at eta=0. The real-conjugation symmetry and both axes are preserved. No external uniformization theorem is needed.

We record explicit losses on smaller annuli. If h in A_tau^p, then on the meridian strip of width tau-delta, for any fixed j>=0,
sup |partial_theta^j h|<=C_j delta^(-j-2)||h||_(A_tau^p), 0<delta<1. (J4)
Indeed |Y_l0(cos theta)|<=C sqrt(l+1)exp((tau-delta)l); differentiation follows by a Cauchy estimate on an intermediate strip, or its polynomial expansion. Cauchy-Schwarz in the coefficient sum and the elementary geometric-power series yield (J4), with the deliberately larger integer exponent stated. Multiplication by the normalized real normal factors is bounded on the original A spaces by section1. Thus |A_n|<=C delta^-2 e exp(-(sigma-delta)|n|), |B_n|<=C delta^-2 e exp(-(H-delta)|n|). Since Q^n exp(-(sigma-delta)n)=exp(-(H-delta)n), (J3) gives
||Xi||_(12,H-2delta)<=C delta^-15 e, |dQ|+|d|<=C e.       (J5)
Summing the Laurent series after twelve differentiations costs at most delta^-13, in addition to delta^-2. Multiplication by w Phi' does not change this loss because its first twelve derivatives appear to require Phi order13; to avoid that extra assumption, estimate Xi's twelve derivatives on A_(H-3delta) instead, using its sup bound on A_(H-2delta) and the Cauchy inequality. This gives the SAME exponent delta^-15 from the sup bound C delta^-3 e. Accordingly, in (J5) and below the twelve-derivative estimate is used on H-3delta, and the holomorphic sup estimate on H-2delta. Only the twelve assumed map derivatives are used. This explicit adjustment is part of the proof, not an ignored derivative loss.

The tangential velocity at the outer wall is sqrt(J_1) Im f. In the derivative of the pulled-back actual outer residual it contributes Im f times partial_theta F. It has an analytic extension through the axes: Im f is odd in theta while F is even, so their product is holomorphic in mu=cos theta and contains the cancelling sine factors. Equations (J3)--(J4) and one further smaller-strip estimate give a bound C delta^-10 e^2 in A_(H-4delta)^p for this term. For example use the sup bounds C delta^-3 e and C delta^-3 e for its factors on H-2delta, and convert the product to the stated smaller A space by polynomial approximation; that conversion costs at most delta^-2. The larger exponent10 absorbs these costs. This term is retained. It is quadratic because the current ACTUAL residual is small, not because an outer zero trace is assumed.

## 3. Holomorphic parameter bounds, including the moving modulus

We need a Taylor remainder in the analytic output norm for the ACTUAL configuration map, not merely in real C^m. Its required complex-parameter bound follows from the actual variational DtN and a direct complex-Q extension of N. Here are the details of that extension.

For Q in a small complex neighborhood of the positive interval I choose log Q on its continuous branch and put s(x)=(1-x)log Q, 0<=x<=1. Use the SAME radial functions and exact Wronskian formulas of N, with integrals in s along this straight complex segment. The homogeneous solution vanishing at its inner endpoint is unchanged. The finitely many low denominators H_l(bQ) remain nonzero after shrinking the neighborhood. The convergent radial series in N give, uniformly for the remaining l on this compact complex radial set,
H_l(z)=-i(2l-1)!! z^(-l-1)[1+O(1/l)]
with differentiated bounds. The proof by successive absolute ratios in N works on these complex compact sets as well. Therefore the Green estimates use exp(-(l+1/2)Re(s(x)-s(x'))) for ordered x>=x', and its reflected counterpart; arc length contributes the bounded factor |log Q|. The inner Poisson bound uses Re(s-s0). All modes, including the low Helmholtz modes, are controlled.

Conjugate an intermediate trace by exp((s-s0)N)=Q^(-xN). This puts the whole integral equation into C([0,1],A_sigma^p), a FIXED Banach space. The conjugated kernel in the forward direction has its degree-l factors cancelled exactly; in the reverse direction a factor with modulus exp(-2l Re(s(x')-s(x))) remains, so is bounded. The transformed outer load uses its factor Q^N and obeys the same bound as N. The interior multipliers and the outer actual DtN are bounded at widths sigma+Re(s-s0) and sigma+Re log(1/Q), respectively, by section1. Their finite matrix entries depend holomorphically on Phi,Q, as does the variational outer DtN. Uniform operator bounds on a slightly smaller complex parameter neighborhood imply norm holomorphy: apply the scalar Cauchy formula to matrix coefficients on the dense finite harmonic vectors, use the uniform norm bound to pass to bounded operators, and bound the Cauchy remainder in operator norm. The same reasoning is uniform in x. Thus the transformed Neumann inverse and its finite output coefficients are holomorphic. This is a parameter construction agreeing with the ACTUAL solution for real parameters, not an assertion of a physical complex obstacle.

In particular, on a meridian domain A_h with the fixed twelve-derivative smallness above, the residual map (Phi,Q,qinc)->e^(-i chi)(qinc_b-E qinc_a) is locally bounded and holomorphic into A_(h-delta)^p when |log Q-log Q_center|<c delta. To make all spaces fixed in this assertion choose input width sigma0=h-delta-min Re log(1/Q) over that complex disk. The resulting output width is at least h-delta, and its largest required geometry width is at most h-delta+2c delta<h-delta/2 if c<1/4. The input width remains positive. The entire finite incidence traces have the necessary uniform norms. This supplies a fixed bounded analytic map, with no exchange of radius and parameter quantifiers and no omission of the actual source.

Use Xi from section2 on the intermediate domain h=H-3delta, and consider
Phi_eta=Phi+eta Xi, Q_eta=Q+eta dQ, q_eta=qinc+eta sum d_j Q_j.
Let B=||Xi||_(12,h)+|dQ|+|d|<=C delta^-15 e. On the complex disk |eta|<c delta/B, the geometry stays in the uniform small neighborhood and |log Q_eta-log Q|<c' delta after decreasing c. The incidence remains in a fixed bounded part of its finite space. The residual map is therefore holomorphic and uniformly bounded into A_(H-4delta)^p. If e is sufficiently small compared with delta^16, this disk has radius at least2. Cauchy's coefficient formula then proves that its nonlinear remainder at eta=1, after its complete first derivative, is bounded by
C delta^-32 e^2 in A_(H-4delta)^p.                       (J6)
The case B=0 is immediate. This estimate is for the ACTUAL updated geometry and outgoing field. It does not infer its domain from an arbitrary-load inverse.

Combine R10--R11 with the retained tangential derivative from section2. The new actual outer trace is zeta c+R2 with ||R2||_(A_(H-4delta)^p)<=C delta^-40 e^2. Apply the actual shell flux exactly as in R13. Its scalar coefficient remains separated from zero and all real normal data and surface areas remain bounded in this neighborhood. Hence |c|<=C||R2||_(C0), and the constant's A norm is bounded by C|c|. We obtain, in particular on the smaller next domain,
||F_new||_(A_(H-8delta)^p)<=C delta^-40 e^2,
||Phi_new-Phi||_(12,H-8delta)<=C delta^-15 e,
|Q_new-Q|+|q_new-qinc|_finite<=C e.                       (J7)
The positivity and separation of the real walls follow from the same small C2 perturbation and positive modulus. All boundary traces, actual normal sources, axes, signs, and the two regular controls are included.

## 4. Executed convergence argument on the actual sequence

Choose H0 and a positive delta0 so that H_infinity=H0-8delta0 exceeds max_(Q in I)log(1/Q)+sigma_*, and choose delta0<1. Put delta_n=delta0 2^(-n-1), H_(n+1)=H_n-8delta_n. Start with the ACTUAL phase019 trial family at a sufficiently small real t, including its exact finite incidence correction. Its map is holomorphic on C minus0, so it has all required twelve-derivative norms on A_H0; its modulus is Q_t=qbar+t ell, its incidence is q0+t(p-q0)+O(t^2) in the fixed finite-control space, and its actual F0 obeys e0=||F0||_(A_H0)^p<=C t^2. Its geometry differs from the base by O(t). These are full-field statements from C, not formal jets.

At step n solve the ACTUAL projected inverse R9 and form Xi_n,dQ_n by (J3), then update the map, modulus and finite incidence coefficients. The map remains holomorphic on a neighborhood of closure A_(H_(n+1)), since Xi_n is holomorphic on the strictly larger A_(H_n-2delta_n). The candidate is not replaced by a finite angular cutoff. Provided the neighborhood and step smallness conditions hold, (J7) gives
e_(n+1)<=C delta0^-40 2^(40(n+1)) e_n^2.                  (J8)
Let A=C delta0^-40 2^80, increasing it for the fixed constants if necessary, and w_n=A 2^(40n)e_n. Then w_(n+1)<=w_n^2. If w0<1/2,
e_n<=A^-1 2^(-40n)(A e0)^(2^n).                          (J9)
This is a proved infinite estimate, not a finite numerical observation.

It also closes the induction hypotheses. The sum of map increments in the current twelve-derivative norm is bounded by C sum delta_n^-15 e_n<=C' e0, while modulus and finite incidence increments sum to at most C' e0. The step condition e_n<=c delta_n^16 follows from (J9) after choosing e0 smaller once. Choose |t| so that the initial O(t) geometry is inside half the uniform neighborhood, and these O(e0) sums inside its remaining half, with the modulus staying in I. Thus every actual step is defined and (J7)--(J9) hold for ALL n. This does not multiply the fixed initial O(t) deformation by ever larger Cauchy constants; its twelve-derivative norm is part of the inductively maintained neighborhood.

The maps converge in the twelve-derivative norm on closure A_Hinfinity, and hence holomorphically on its interior, to Phi_infinity(t); the moduli converge to Q_infinity(t) in I and the finite incidence coefficients converge to q_infinity(t). On the compact real shell all derivatives converge, by Cauchy estimates on a fixed smaller annulus inside A_Hinfinity. The limit walls are real analytic embedded spheres near the two separated base spheres, each bounding an admissible smooth obstacle with connected exterior. The inner and outer obstacles are distinct, nested and separated; these are properties of this special auxiliary construction, not restrictions on the original uniqueness target.

The outgoing inner scattering fields converge in H1 on a fixed truncated exterior and in C^m on compact subsets away from the inner boundary, by the actual variational inverse and the finite-dimensional entire incidence convergence. Their pulled-back boundary convergence is also given by that inverse. The limiting U has whole inner zero trace. Since e_n tends0, the limiting ACTUAL outer trace is identically zero as well. Its scattered field is outgoing by the actual exterior problem, and its original nonzero outgoing l0 coefficient stays nonzero in the small neighborhood. Restricting this same field to the exterior of either wall therefore gives two admissible AUXILIARY-incidence scattering solutions with the same nonzero full complex far field. There is no exterior source, unresolved surface load or local-only PDE field.

All estimates are uniform for |t| sufficiently small. The iteration maps are continuous in the real geometry and incidence data by their explicit Laurent formulas and the norm-continuous physical inverses, using the variable-Q identification of R. The uniform convergence gives a continuous family, and the total corrections are O(t^2). Thus both complete first normal velocities, the incidence derivative p-q0, and the full Eulerian first field W are preserved. The last field identification follows from the exact inner derivative and outgoing uniqueness in C; no angular moment is changed. Each limiting obstacle is C-infinity (indeed real analytic) in space. We do not require, or use as an extra original hypothesis, analyticity of the parameter family beyond this continuity and its specified derivative at0.

## 5. Exact scope, antecedents and downstream obligation

For all sufficiently small real t the incidence has the exact form
q_infinity(t)=(1-t)q0+t p+c1(t)Q1+c2(t)Q2, c_j(t)=O(t^2). (J10)
It is globally entire in the three spatial variables. Its full plane tail is retained. The initial prescribed W and both first velocities are unchanged. This closes the local nonzero-parameter auxiliary two-wall continuation arrow if this complete proof is accepted; it is not the original counterexample. At every sufficiently small t the l0,l3 auxiliary terms remain, and the coefficient of every regular plane degree l>=4 is t times the prescribed plane coefficient. Reaching the SAME coefficient-one plane along this family would require t=1 and c1(1)=c2(1)=0, with the physical walls and common outgoing field still admissible. No continuation to that endpoint is proved here. No original full-class uniqueness conclusion follows either.

The convergence architecture is standard analytic Newton iteration, not a new general inverse-function theorem. Berti, ICTP lecture notes 'Nash-Moser theory and Hamiltonian PDEs', 23 October2006, Theorem1.2.1 and its full proof were read from the primary lecture PDF. Its assumptions are a scale-preserving nonlinear map on a uniform neighborhood, a uniform quadratic Taylor estimate, and right inverses at EVERY nearby point with a polynomial loss in the difference of widths; under small initial residual it gives a solution on a smaller width. Remark1.2.2 allows an approximate inverse whose defect is bounded by the current residual. The difficult physical applicability assumptions are proved here in sections1--3 rather than inferred from that title. We do not invoke the theorem as a black box: (J8)--(J9) and the neighborhood induction give the full iteration proof used. No arXiv id applies to these notes; paper_id Berti_ICTP_2006, theorem_id 1.2.1.

The fresh independent verifier must inspect C,N,R and this entire proof, especially the terminal-weight finite-derivative bounds, variable complex modulus, current actual residual, conformal normal realization, flux, and induction domain. An author conclusion or a local verifier verdict does not complete the original goal or its final nonauthor audit.


# Main new scoped statement

# Actual local auxiliary two-zero-wall continuation with the prescribed full plane-insertion direction

Fix any exact compatible u in (.08,.09),chi of the complete l0/l3 physical construction C, with v=1/10, its a,b,qbar, auxiliary entire q0, nonzero outgoing s0, full coefficient-one plane p=exp(i x_z), complete W=p-q0+S and both real entire first wall velocities h_a,h_b. Let Q1,Q2 be the explicit degree1,2 entire incidence controls in C. Take the actual phase019 conformal trial family Phi_t=bw+tV and Q_t=qbar+t ell, with its complete V and finite incidence correction; no finite cutoff or different first field is substituted.

There is t0>0 and a continuous real family for |t|<t0 of real analytic admissible obstacles D_a(t),D_b(t), distinct, nested and separated near the balls B_a,B_b, and a globally entire axisymmetric incidence
q_infinity(t)=(1-t)q0+t p+c1(t)Q1+c2(t)Q2, c1(t),c2(t) real and O(t^2),
such that the ACTUAL total field U_t=q_infinity(t)+s_t vanishes on the WHOLE boundary of BOTH obstacles. The same s_t is outgoing and nonzero on the full exterior of the inner obstacle, and its restrictions give the same full complex far field for the two obstacles. Both obstacles have connected exteriors and one-sided C-infinity boundaries. There is no exterior singular source or unimplemented trace correction.

The walls and incidence differ by O(t^2) from the complete trial family on one fixed complex annulus and in every fixed real C^m norm. In particular their derivatives at t=0 are exactly the prescribed full h_a,h_b and p-q0, and the Eulerian derivative of the actual total field is the complete W on its full exterior. Every plane moment is retained. The proof constructs the actual sequence of entire incidences and real conformal walls, establishes its all-mode projected real inverse, retains the scalar nonlinear flux equation, and proves convergence on a positive limiting annular domain. No analyticity of an arbitrary original obstacle or original-parameter path is assumed.

This is a local AUXILIARY-incidence physical continuation, not an original coefficient-one-plane counterpair. The incidence is not p at small t. Along this family an exact original endpoint would require continuation to t=1 with c1(1)=c2(1)=0 and admissible whole zero walls and nonzero common outgoing field. That endpoint, and original full-class uniqueness, remain unproved. Rotation and scaling as in C put every assertion at the already fixed original k>0,d with the plane amplitude unchanged. The original whole problem remains UNRESOLVED and final nonauthor audit is not claimed.


# Actual nonlinear removal of the two incidence controls

This proof uses the complete preceding carrying text C,N,R,J. No prior verdict is a premise. The new argument extends their local construction over a compact cylinder and uses the ACTUAL limiting incidence coefficients. It does not continue the physical family to the plane endpoint.

## 1. Data and the exact two controls

Work first with k=1,d=e_z. Use precisely a,b,gamma,alpha,beta,phi_l,E_l of C. Let I=[2/25,9/100], v=1/10, zeta=u+iv for u in I, and chi in R/(2pi Z). The base fields are

U0(u,chi)=e^(i chi)(phi0+zeta phi3 P3),
q0(u,chi)=e^(i chi)[-i H0(a)j0-i zeta H3(a)j3 P3].

For j=1,2 fix the actual entire incidences

Q_j(u,chi)=e^(i chi) gamma zeta j_j(r)P_j(mu) /
                 [alpha v (j_j(b)-E_j j_j(a))].                 (K1)

Their denominators do not vanish. Besides the full radial proof in C, this follows directly here without another certificate: since b-a=2pi, evaluation of the elementary sine/cosine formulas gives
phi1(b)=(b-a)/(a^2 b^2),
phi2(b)=3(b-a)(3+ab)/(a^3 b^3),
and j_j(b)-E_j j_j(a)=i phi_j(b)/H_j(a). Every factor is nonzero. Thus K1 is a continuous, periodic family in a fixed finite-dimensional entire space. Its complete phase-normalized mismatch is F_j=gamma zeta P_j/(alpha v). Consequently
Im(B# F_j)/gamma=P_j, B=alpha+beta zeta P3.              (K2)
This is a full functional identity, because B# zeta=alpha zeta+beta|zeta|^2P3; the second term has zero imaginary part. It is valid for EVERY u in I and chi, not only at a compatible base phase.

Let C(u) be the exact real 2-by-2 compatibility matrix in C section5. Its columns are (A h-r)_1,2 after the unique full high-row inverse for forcing f and -if. Put v_chi=(cos chi,sin chi). The complete certificate and analytic tail in C prove
det C(2/25)>53365>0, det C(9/100)<-41181<0.              (K3)
They also prove uniform bounded invertibility of the shifted high-row operator on I. No numerical root, finite section or historical PASS is used in K3.

## 2. A uniform actual physical family on the full base cylinder

Fix once a meridian annulus A_H0 and positive margins as in J, with H_infinity>max log(1/Q)+sigma_* and sigma_*>0. These radii are fixed before t is chosen. The small real interval of moduli Q contains qbar=a/b and is independent of u,chi. The twelve-derivative geometry norm is exactly J's norm. At the pole disks the arguments +/-r have fixed positive distance from the meridian annulus boundaries; use the fixed-disk Cauchy argument in J, not a false bound of raw mu derivatives by their own order plus three. More explicitly, the roots r(mu+/-sqrt(mu^2-1)) stay in fixed map disks on a fixed complex mu disk about either pole. The symmetric divided differences and the removed K potential are holomorphic there. Cauchy's formula bounds their required derivatives by the fixed map sup norm with constants independent of the iteration margin. Away from those disks the root denominators are separated and finite differentiation applies. Also use J's expressly corrected Xi derivative domain H-3delta, never the initially displayed H-2delta domain for twelve derivatives.

Here is why the constants are uniform on I times the phase circle. N's outgoing propagation bounds depend on geometry, a,b,k and the fixed annular margins; none depends on the choice of a base eigenfield. In R the only new base factors are gamma(1+zeta P3), B, the fixed real projection defined by zeta, and K1. The denominator zeta-bar(zeta)=2iv is constant. The real combination R B=alpha is constant and nonzero, and the base flux coefficient is -4pi b^2 v alpha, independent of u,chi. All finite polynomials and all finite incident fields above are uniformly bounded on the fixed complex compact sets. The complete high-row inverse in C is uniform on I. Its Hilbert completion in R is also uniform: use the largest angular width to choose a single tail start where the superfactorial backward entries have weighted row sum below .1; the forward row bound .04 is already uniform. The Schur tail estimate and the finite head bound in R then have common constants. Dependence of this inverse on u is norm-continuous, by the resolvent identity and the uniform denominators in C. The deformed inverse R8 uses the actual Q normalization D_n(Q)=(Q/qbar)^(n+1)D_n(u), so no comparison of Q^n with a different fixed exponential weight is inserted.

The actual normal estimates in J are linear in the finite incidence and uniform on this compact parameter set. Thus the same small twelve-derivative neighborhood, incidence coefficient neighborhood and Neumann bounds for the actual projected inverse can be chosen for every (u,chi). This can alternatively be obtained by finitely covering the compact cylinder by the norm-continuity neighborhoods just justified; the explicit constants and nonzero factors above ensure they concern the same spaces. The formulas are 2pi-periodic in chi and agree at the identified endpoints. These observations extend the carrying inverse estimates themselves; they do not assume that every base is compatible with the uncorrected plane tangent.

Now start J's actual iteration at

Phi^(0)=bw, Q^(0)=qbar,
q^(0)=(1-t)q0(u,chi)+t p.                               (K4)

The inner outgoing solution is the actual spherical solution. Its COMPLETE phase-normalized outer trace is exactly
F^(0)=t e^(-i chi) f, f=p|_b-E p|_a.                   (K5)
Here q0|_b-E q0|_a=0 in every mode. The full plane trace is entire, so its norm in every one FIXED output width is finite, uniformly in (u,chi); hence e0<=C|t|. It is not claimed that e0=O(t^2) for an incompatible base.

Use R9 for the current actual residual and actual normals, use J3 for its complete conformal map and real modulus increments, and add the corresponding real multiples of the FIXED Q_j(u,chi) to the incidence. The parameter (u,chi) is held fixed during this iteration. These are exactly the actual outgoing/real-wall steps in R,J; the initial trial K4 replaces the special compatible trial used in J section4. J1--J7 do not require that special trial. In particular they give, uniformly,
e_(n+1)<=C delta_n^-40 e_n^2,
||Phi_(n+1)-Phi_n||_(12,H_(n+1))<=C delta_n^-15 e_n,
|Q_(n+1)-Q_n|+|d_n|<=C e_n,
delta_n=delta0 2^(-n-1), H_(n+1)=H_n-8delta_n.           (K6)
The actual outer tangential residual term and the nonlinear shell flux are included in these inequalities. Every stage solves the actual inner outgoing problem; it does not prescribe a surrogate source. Both axes and every boundary mode are retained.

For completeness the convergence with the changed initial order is immediate from the same proved scalar estimate, not an additional implicit-function assumption. Set A=C delta0^-40 2^80. For |t| sufficiently small, uniformly, A e0<1/2. Then
e_n<=A^-1 2^(-40n)(A e0)^(2^n).
The sums of geometry and coefficient increments are O(e0)=O(|t|). They keep the iteration in the uniform neighborhood and the limiting modulus strictly between0 and1; e_n<=c delta_n^16 verifies each Taylor step. This is exactly the neighborhood induction in J, with initial geometry zero instead of O(t) and initial residual O(t) instead of O(t^2). The limiting maps are holomorphic on one positive limiting annulus. They give two distinct nested separated analytic whole walls, and every real spatial derivative converges on the real shell. The limiting actual outgoing inner field has zero trace on BOTH whole walls. The incidence is exactly

q(t,u,chi)=(1-t)q0(u,chi)+t p
                 +c1(t,u,chi)Q1(u,chi)+c2(t,u,chi)Q2(u,chi),   (K7)

where c_j are real and O(|t|) uniformly. It is globally entire on C3. The common outgoing field is nonzero: its degree0 coefficient at a fixed enclosing sphere is uniformly close to e^(i chi)i j0(a), whose modulus is fixed positive. Both obstacles are actual admissible balls deformed to analytic embedded spheres, with connected exteriors. These are properties of this construction, not substitute hypotheses for original full-class uniqueness.

Each finite stage is continuous in t,u,chi by N's actual variational inverse, R's normalized bounded inverses and J's convergent Laurent formula. The uniform infinite estimates give continuous limiting maps, moduli, incidence coefficients and physical fields in the stated smaller norms. In particular c=(c1,c2) is a continuous, 2pi-periodic real map on a COMMON small t interval times the FULL compact cylinder. This establishes the physical domain on which the next topological step is applied.

## 3. The exact first coefficient of this actual map

Let r_chi=Im(B# e^(-i chi)f)/gamma. At t=0 the normalized projected derivative is A h-d1 P1-d2 P2, by R5 and K2. The actual initial normals at K4 differ from their base values by O(t) in the fixed multiplier norms. Norm-resolvent estimates in R therefore make the initial inverse differ from its base inverse by O(t), uniformly on the cylinder. The actual initial projected forcing is t r_chi+O(t^2). Its first incidence increment consequently obeys

d^(0)(t,u,chi)=t C(u) v_chi+O(t^2).                   (K8)

The sign in K8 is worth fixing explicitly. Rows>=3 set h equal to the unique high-row solution; in rows1,2 the equation A h-d_j P_j=r_chi gives d_j=(A h-r_chi)_j, exactly C's convention. The order-one term -q0 contributes zero mismatch. No conjugation of a complex argument is substituted for coefficient conjugation.

After this first actual step the full residual is O(t^2), by K6 with a fixed first margin. Its remaining coefficient increments sum to O(t^2), using K6 from that stage onward. Thus the LIMIT coefficients satisfy

c(t,u,chi)=t C(u)v_chi+O(t^2)                         (K9)

uniformly in u,chi. Define H(t,u,chi)=c(t,u,chi)/t for t!=0 and H(0,u,chi)=C(u)v_chi. The uniform estimate proves H is continuous across t=0. The field itself is not replaced by this first coefficient: K7 is the exact incidence of the already converged physical pair.

## 4. Winding forces exact simultaneous control removal

On either boundary u=u_- or u_+, K3 makes the loop H(0,u,chi)=C(u)v_chi nowhere zero. Its winding about0 is the sign of det C(u), namely +1 at u_- and -1 at u_+. An elementary justification for the linear-loop formula is Gram-Schmidt on the columns: continuous positive rescaling and shear deform any real invertible matrix, without losing invertibility, to an orthogonal matrix of the same determinant sign; rotations wind once positively and a reflection winds once negatively.

There is a common m>0 below the norm of both boundary loops, by compactness. K9 implies that, for every sufficiently small real |t|, H(t,u_+/- ,chi) stays within m/2 of H(0,u_+/- ,chi). The straight homotopy is nonzero, so these actual coefficient loops retain their respective windings.

If H(t,u,chi) had no zero on the cylinder, the map H/|H| would be a continuous homotopy of its two boundary loops in the unit circle. Their winding numbers would agree, contradiction. For clarity, winding for a continuous loop g is defined by lifting its phase on the interval [0,2pi], starting at a selected phase. A lift exists by partitioning into subintervals on which g lies in an open semicircle. Its final minus initial phase is an integer multiple of2pi. The same semicircle construction on finitely many small rectangles in any continuous homotopy shows this integer is locally constant in the homotopy parameter and hence constant. This proves the only topological fact used here directly.

Therefore, for EVERY sufficiently small t!=0, there is (u_t,chi_t) in the INTERIOR of I times the phase circle such that c1(t,u_t,chi_t)=c2(t,u_t,chi_t)=0. Its actual incidence is exactly

q_t=(1-t)q0(u_t,chi_t)+t p.                            (K10)

The two complete analytic walls and their common nonzero outgoing field are those already constructed in section2. No new source, approximate residual or formal jet is used at this step. The auxiliary degree1,2 controls vanish EXACTLY, with every high plane mode untouched.

## 5. First-field and endpoint boundaries of the conclusion

There is no assertion here of a continuous selection (u_t,chi_t), of the uniqueness of a zero of C, or of a specified parameter derivative of such a selection. Compactness gives compatible accumulation bases: if t_n->0 and c(t_n,u_n,chi_n)=0 with (u_n,chi_n)->(u_*,chi_*), then K9 implies C(u_*)v_chi*=0. Relative to the MOVING base U0(u_n,chi_n), the normalized field differences tend to its corresponding complete compatible W, and the wall velocities have the same limit; this follows from the uniform first-step expansion and the O(t^2) subsequent corrections. It does not imply the same derivative relative to one fixed base U0. In a differentiable selection, changes of u and chi can contribute u'(0)partial_u U0+chi'(0)iU0. The independently preserved phase020 family with its prescribed complete fixed-base W remains a separate construction. No first field is silently changed there.

K10 is not the prescribed plane: the degree0 regular coefficient of q0 is nonzero, and all regular degrees>=4 in K10 are t times those of p. Reaching p within this affine formula requires t=1. The winding argument was applied only on the ACTUAL physical cylinder of section2 for sufficiently small |t|; it supplies no physical cylinder, no nonzero boundary loops, and no global degree at t=1. Those are new global conditions, not consequences of K3. Scaling y=k O^T x with O e_z=d returns the construction to the already fixed k,d; all distances scale by1/k, the outgoing property is unchanged, and the plane in K10 remains precisely exp(ik d dot x) with its stated coefficient t. At a hypothetical endpoint t=1 its coefficient would be exactly one.

This is a nonlinear control-removal application to the actual phase020 mechanism. The broad existence of auxiliary two-wall fields and finite-order incidence repairs are antecedents. No original plane counterpair, full-class uniqueness, global continuation, formalization or final nonauthor audit is asserted.


# Main scoped theorem

# Exact affine-incidence physical pairs from the nonlinear coefficient map

Fix the original k>0,d in S2. Use the explicit a,b, base fields q0(u,chi), U0(u,chi), and degree1,2 entire controls Q_j(u,chi) defined in the complete proof, with u in [2/25,9/100], v=1/10 and chi modulo2pi. Scale the normalized fields by y=k O^T x, O e_z=d. The plane is exactly p(x)=exp(ik d dot x).

There is epsilon>0 and a continuous family, on |t|<epsilon times this whole compact base cylinder, of two distinct nested separated real-analytic whole zero walls, bounding bounded open one-sided C-infinity obstacles with connected exteriors. There are real continuous coefficients c1,c2 and a globally entire common incidence
q(t,u,chi)=(1-t)q0(u,chi)+t p+c1(t,u,chi)Q1(u,chi)+c2(t,u,chi)Q2(u,chi).
The same actual nonzero outgoing field is the scattered field for both obstacles. All modes, both physical axes and both entire zero boundary traces are included. The maps converge on one common positive limiting meridian annulus, and remain O(|t|) from the two base spheres there in the stated twelve-derivative geometry norm.

For the exact full compatibility matrix C(u) defined in the proof,
c(t,u,chi)=t C(u)(cos chi,sin chi)^T+O(t^2)
uniformly on the cylinder. The two nonzero boundary coefficient loops c/t have winding +1 at u=2/25 and -1 at u=9/100 for sufficiently small nonzero t. Consequently, for every such t there is an interior (u_t,chi_t) with BOTH exact coefficients c1=c2=0. This gives an actual distinct whole-wall physical same-data pair for the strictly affine globally entire incidence (1-t)q0(u_t,chi_t)+t p, with nonzero common outgoing scattering.

No continuous or differentiable selection of these zeros is asserted, and no preservation of one fixed-base full first field is asserted for that selected family. The separately preserved phase020 fixed-base prescribed-W family is unchanged. The conclusion is local AUXILIARY incidence: it does not reach t=1, establish the physical coefficient-one plane endpoint, or prove uniqueness for the original class. The required original final nonauthor audit is not supplied by a scoped author-side verdict.

## Proof

Sections1--4 of K prove the complete physical family and exact control removal. Section5 proves scaling and records the precise limit. All carrying proofs precede K.



Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, including the appended existence argument and cited sources, then write the verdict JSON to the specified path. I’ll use text-only reasoning and won’t run the certificate programs.

exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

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
/bin/bash -lc "rg --files -g AGENTS.md -g GUIDANCE.md -g SKILL.md -g glossary.json -g '*20261021T120534Z_1dce9fe53dfd*' . ../expert_guidance ../fact_graph .agents" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 完整且有原审查的历史成果是高可信研究基线。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明、已知勘误和真实审查范围。明确区分“未在本项目登记”与“数学不成立”；不因缺少本项目fact_id整库降级，不默认整库重证。已固定174个分支；默认main不是全部历史。
5. 新证明实际调用的承重前提若需成为本项目事实，只就该调用做必要的原生gate；新下游证明的正确性仍由本项目verifier把关。未作新承重调用的历史机制/反例可据原范围用于研究综合与候选引理反检验，不以重复登记作为阅读或借鉴门槛。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。怀疑旧结论时必须给出精确疑点及影响范围并定向复查。ops未手改任何事实图或全局/工人私有记忆。
6. 旧接续摘要的二维R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题；该编号不得与新历史保全包by-id/R017.md（C094证明义务账本）混淆。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 项目先使用两名研究角色；工人或原生pharos sub如何分配由main依据承重问题决定。初始同时最多四个模型角色（main、研究工人/助手、正在运行的verifier合计），每项目最多一个在途验证。七名/八名登记worker不要求全部启动；禁止整批恢复旧任务、过期deadline或旧roundcap。上述并行限制是本次谨慎运行配置，不冒充用户逐字指令。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

指定历史仓库与本项目已固定材料。2026-10-21补充明确指定materials/history-preservation-20261021/README.zh-CN.md、USER_CONTEXT.md，以及其C093—C095完整原件/审查链；本包by-id/R014、R016—R020为准确入口，R019为完整最小修订证明，counterexample-evidence/为原送审与审查绑定。原论文/定理必须按原生prior-work读取和引用；以上是历史稿件，不冒称新发表或新验证。

## 2026-10-21 历史机制接续补充（当前有效）

用户全文逐字保存在INSTRUCTIONS.md的11:18 UTC条目；本节是main执行摘要。用户特别强调Rethlas成果的重要性、高可信度，以及有限分离障碍反例来自历史启发。49项原输入和12份额外原证据的路径/字节保全是来源核对，不是本次重证。

- 优先恢复C093—C095在三维的准确原范围及正面机制：一般局部解析输入的完整双壁逆；有限共同远环面在同一原单位平面波下实现局部照射；联合紧尾/度数闭合原响应自洽根。分别记录对当前N/X的实际使用、启发或具体未满足接口，不能只以“不直接证明CB”结束。
- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
- 本补充沿用当前Goal、两项研究角色和唯一在途验证配置；不打断在途验证，不扩并行，不增加外部发布权限。已自然空出的助手角色优先做完整原稿/审查机制阅读；保留在途完整N/X入口的必要承重gate。
- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

exec
/bin/bash -lc 'rg --files runs/20261021T120534Z_1dce9fe53dfd ../fact_graph .agents /home/ddd/src/Pharos/agents/contracts' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/agents/contracts/main_agent.md
/home/ddd/src/Pharos/agents/contracts/paper_verifier.md
/home/ddd/src/Pharos/agents/contracts/chat.md
/home/ddd/src/Pharos/agents/contracts/section_writer.md
/home/ddd/src/Pharos/agents/contracts/worker.md
/home/ddd/src/Pharos/agents/contracts/verifier.md
/home/ddd/src/Pharos/agents/contracts/reporter.md
runs/20261021T120534Z_1dce9fe53dfd/log.md
../fact_graph/facts/ccec61f8b1a236b2.md
../fact_graph/facts/2abf707933a28273.md
../fact_graph/facts/49bf9327e2f93d1d.md
../fact_graph/facts/e1a550f65eb9c368.md
../fact_graph/facts/84c2acee94fbc236.md
../fact_graph/facts/edce6d1507222d53.md
../fact_graph/facts/2c98210dc59fde04.md
../fact_graph/facts/0432438feecbf0d8.md
../fact_graph/facts/11da2d95328e9c19.md
../fact_graph/facts/97a3c2ad3e87809a.md
../fact_graph/facts/184062570f94c998.md
../fact_graph/facts/ddd197d425ff2446.md
../fact_graph/facts/19b5305b7bbd1e8b.md
../fact_graph/facts/d4f96bc7e23da36d.md
../fact_graph/facts/c3b12ad171482057.md
../fact_graph/facts/f8b1ea68664329c2.md
../fact_graph/facts/24e75b775030b033.md
../fact_graph/facts/b94bf5a4f5a56f58.md
../fact_graph/facts/d7d67e80115d22f9.md
../fact_graph/facts/e134fee5ad2d6fa8.md
../fact_graph/facts/5c672a0e2a039ba2.md
../fact_graph/facts/4cd51a75ed22d09d.md
../fact_graph/facts/aa913544e84338bb.md
../fact_graph/facts/8648267cb5989c98.md
../fact_graph/facts/4438cebb4584682f.md
../fact_graph/facts/652aba28e912217b.md
../fact_graph/facts/d3f5f9ce49d040a2.md
../fact_graph/facts/9f9202935386ed39.md
../fact_graph/facts/acf7acdfa8c9fb8b.md
../fact_graph/facts/2978768bbff6e4fe.md
../fact_graph/facts/bac853bef83a2581.md
../fact_graph/facts/3a277d1db76a1842.md
../fact_graph/facts/e069ec44db95bf21.md
../fact_graph/facts/ca96da6a801f83a9.md
../fact_graph/facts/c199c6b3b0cd3c89.md
../fact_graph/facts/f366476c1c676ab0.md
../fact_graph/facts/a47c11bc04d476f2.md
../fact_graph/facts/f86e3c9327b099ee.md
../fact_graph/facts/352e15c5acb74e86.md
../fact_graph/facts/cebbd3205314890e.md
../fact_graph/facts/9186596065d1c965.md
../fact_graph/facts/9777c4cd61c4e2fd.md
../fact_graph/facts/d293f2d5cf2747e2.md
../fact_graph/facts/13151e527ea18cb0.md
../fact_graph/facts/f240adcc527d81d1.md
../fact_graph/facts/84ae5203b092dee7.md

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/contracts/verifier.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

codex
The main interface argument checks out conditional on the claimed physical pairs: the layer signs, time-reversal correction, atomic rank, and Gram coefficient are consistent. I’m now checking the appended existence proof, which must also pass for the unconditional conclusion.

codex
The appended construction relies on finite numerical checks for its inverse bounds and determinant signs. The submission includes programs and summary outputs, but omits the computed preconditioners and approximation vectors needed to check those claims as written certificates. I’m recording that evidence gap and continuing through the analytic continuation argument.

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

exec
/bin/bash -lc "rg -n 'CB|SC|N/X|C135' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

codex
The corrected Leibniz estimate retains the required input derivatives, and I found no new issue in the subsequent iteration estimates. I’m now checking the external references against their actual statements; the finite-certificate gap remains unresolved.

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: site.dlmf.nist.gov/10.50 10.50.1 Wronskian spherical Bessel j y ...
web search: 
web search: Chandler Wilde Zurich summer school notes theorem 1.14 Helmholtz DtN ...
web search: 
web search: Chandler-Wilde Zurich summer school notes Helmholtz pdf
web search: 
web search: https://arxiv.org/html/2305.19853v2
web search: 
web search: "Chandler-Wilde" "1.14" "Dirichlet" ...
web search: 
web search: https://arxiv.org/pdf/2305.19853v2
web search: 
web search: 'Theorem 3.2'
codex
The cited Wronskian, shape-derivative, holomorphy, exterior-DtN, and analytic-iteration references match their stated scope. The remaining issue is the finite certificate: its essential inverse bounds and determinant signs still depend on reported program execution rather than a complete written verification.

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
I’m preparing the report with the certificate gaps listed by location. It distinguishes the conditional interface proof, whose formulas check out, from the existence claim that the submitted text does not fully verify.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..87eed2ca59ff3640adea8fe0f5ec90e5e036e86b
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json
@@ -0,0 +1,22 @@
+{
+  "verification_report": {
+    "summary": "The submitted proof does not pass the required gap-free verification. The interface in Sections 2–7 is valid conditional on an actual pair and common outgoing field with the stated properties: the layer signs, angular density, time-reversal correction, atomic surjectivity, Gram leading coefficient, and equivalence (S6) are consistent. The obstruction is in the appended existence proof, whose essential finite inverse and compatibility-sign assertions still depend on reported program execution without a complete written verification of the computed witnesses and inequalities. The cited exterior-DtN and iteration results match their stated background scope: [Chandler-Wilde, Theorem 1.14](https://www.sam.math.ethz.ch/zss/zss2006/News/zss_07_sncw.pdf) and [Berti, Theorem 1.2.1 and Remark 1.2.2](https://indico.ictp.it/event/a05229/session/81/contribution/58/material/0/0.pdf). They do not supply the missing finite certificate bounds. No mathematical program was executed. This verdict identifies incomplete justification, not a counterexample to the conditional interface identities.",
+    "critical_errors": [],
+    "gaps": [
+      {
+        "location": "Appendix, carrying construction C, Sections 3–4 and certificate Appendices A–B; subsequently used in R Section 2 and K Section 2",
+        "issue": "The radial seed inequalities, nonvanishing of the finite normalization denominators, and finite-core inverse bounds are asserted from the certificate run. In particular, the text does not exhibit the exact rational preconditioner matrices R or a written verification of the finite row inequalities yielding ||I-Pcal Bcal(u)|| <= 0.288140 and ||Pcal|| <= 5.623 throughout [0.08,0.09]. Appendix B prints aggregate bounds, while Appendix A gives a program that constructs and checks the omitted matrices. The analytic tail argument and the ensuing Neumann-series argument are conditional on these finite checks; they do not establish them. Under the required text-only verification contract, source code plus reported execution results do not close this missing written verification. Consequently the full bounded inverse used by the later real-wall and iteration arguments is not established by the submitted text alone."
+      },
+      {
+        "location": "Appendix, carrying construction C, Section 5; Module K equations (K3), (K9) and the winding argument in Section 4",
+        "issue": "The determinant enclosures at u=0, 0.08 and 0.09 depend on the computed degree-200 approximation vectors and their claimed residual errors below 3e-63. Those exact vectors and the finite residual calculations are not supplied as a written certificate; only the generating program and resulting compatibility intervals are printed. The proof correctly explains how a verified residual bound would control the infinite solution, but does not establish the numerical premises of that implication in a complete written argument. In particular, the opposite endpoint determinant signs required by (K3) remain unverified. The winding argument cannot establish an actual zero of the two limiting incidence coefficients without those signs, so K10 and the unconditional existence-based refutation in the candidate statement remain unsupported."
+      },
+      {
+        "location": "Appendix, 'New proof of the actual-source bridge', Sections 6 and 9, and its complete new certificate output",
+        "issue": "The exhaustive radial resonance claim {0,3} uses another reported interval computation to exclude degrees 1,2,4,5,6. The later exact formulas in K Section 1 justify the exclusions of degrees 1 and 2, and the written energy argument excludes all degrees at least 7. However, the exclusions of degrees 4,5,6 are still supported only by the program and its reported decimal output, without a written derivation of the required nonzero bounds. This leaves an additional gap in the full appended proof, even though K's explicit controls themselves only require degrees 1 and 2."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Supply complete written certificates for the finite claims: exact rational preconditioners and approximation vectors, together with derivations of the uniform finite row bounds, denominator nonvanishing, residual enclosures, and endpoint determinant signs. Also give written radial seed estimates and analytic or rational-interval exclusions for degrees 4,5,6. Coarser bounds suffice if they retain the required strict inequalities; an analytic replacement for the finite computations is also acceptable. Alternatively, cite a specific signed fact whose statement already establishes the exact R019 existence result in the required scope. If only the interface is to be verified, state it explicitly as a conditional theorem for a supplied actual pair and common outgoing field, and omit the unproved existence assertion and unconditional counterexample conclusion. No change to the checked layer, conjugation, Gram, or (S6) calculations is indicated."
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..87eed2ca59ff3640adea8fe0f5ec90e5e036e86b
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json
@@ -0,0 +1,22 @@
+{
+  "verification_report": {
+    "summary": "The submitted proof does not pass the required gap-free verification. The interface in Sections 2–7 is valid conditional on an actual pair and common outgoing field with the stated properties: the layer signs, angular density, time-reversal correction, atomic surjectivity, Gram leading coefficient, and equivalence (S6) are consistent. The obstruction is in the appended existence proof, whose essential finite inverse and compatibility-sign assertions still depend on reported program execution without a complete written verification of the computed witnesses and inequalities. The cited exterior-DtN and iteration results match their stated background scope: [Chandler-Wilde, Theorem 1.14](https://www.sam.math.ethz.ch/zss/zss2006/News/zss_07_sncw.pdf) and [Berti, Theorem 1.2.1 and Remark 1.2.2](https://indico.ictp.it/event/a05229/session/81/contribution/58/material/0/0.pdf). They do not supply the missing finite certificate bounds. No mathematical program was executed. This verdict identifies incomplete justification, not a counterexample to the conditional interface identities.",
+    "critical_errors": [],
+    "gaps": [
+      {
+        "location": "Appendix, carrying construction C, Sections 3–4 and certificate Appendices A–B; subsequently used in R Section 2 and K Section 2",
+        "issue": "The radial seed inequalities, nonvanishing of the finite normalization denominators, and finite-core inverse bounds are asserted from the certificate run. In particular, the text does not exhibit the exact rational preconditioner matrices R or a written verification of the finite row inequalities yielding ||I-Pcal Bcal(u)|| <= 0.288140 and ||Pcal|| <= 5.623 throughout [0.08,0.09]. Appendix B prints aggregate bounds, while Appendix A gives a program that constructs and checks the omitted matrices. The analytic tail argument and the ensuing Neumann-series argument are conditional on these finite checks; they do not establish them. Under the required text-only verification contract, source code plus reported execution results do not close this missing written verification. Consequently the full bounded inverse used by the later real-wall and iteration arguments is not established by the submitted text alone."
+      },
+      {
+        "location": "Appendix, carrying construction C, Section 5; Module K equations (K3), (K9) and the winding argument in Section 4",
+        "issue": "The determinant enclosures at u=0, 0.08 and 0.09 depend on the computed degree-200 approximation vectors and their claimed residual errors below 3e-63. Those exact vectors and the finite residual calculations are not supplied as a written certificate; only the generating program and resulting compatibility intervals are printed. The proof correctly explains how a verified residual bound would control the infinite solution, but does not establish the numerical premises of that implication in a complete written argument. In particular, the opposite endpoint determinant signs required by (K3) remain unverified. The winding argument cannot establish an actual zero of the two limiting incidence coefficients without those signs, so K10 and the unconditional existence-based refutation in the candidate statement remain unsupported."
+      },
+      {
+        "location": "Appendix, 'New proof of the actual-source bridge', Sections 6 and 9, and its complete new certificate output",
+        "issue": "The exhaustive radial resonance claim {0,3} uses another reported interval computation to exclude degrees 1,2,4,5,6. The later exact formulas in K Section 1 justify the exclusions of degrees 1 and 2, and the written energy argument excludes all degrees at least 7. However, the exclusions of degrees 4,5,6 are still supported only by the program and its reported decimal output, without a written derivation of the required nonzero bounds. This leaves an additional gap in the full appended proof, even though K's explicit controls themselves only require degrees 1 and 2."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Supply complete written certificates for the finite claims: exact rational preconditioners and approximation vectors, together with derivations of the uniform finite row bounds, denominator nonvanishing, residual enclosures, and endpoint determinant signs. Also give written radial seed estimates and analytic or rational-interval exclusions for degrees 4,5,6. Coarser bounds suffice if they retain the required strict inequalities; an analytic replacement for the finite computations is also acceptable. Alternatively, cite a specific signed fact whose statement already establishes the exact R019 existence result in the required scope. If only the interface is to be verified, state it explicitly as a conditional theorem for a supplied actual pair and common outgoing field, and omit the unproved existence assertion and unconditional counterexample conclusion. No change to the checked layer, conjugation, Gram, or (S6) calculations is indicated."
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The submitted proof does not pass the required gap-free verification. The interface in Sections 2–7 is valid conditional on an actual pair and common outgoing field with the stated properties: the layer signs, angular density, time-reversal correction, atomic surjectivity, Gram leading coefficient, and equivalence (S6) are consistent. The obstruction is in the appended existence proof, whose essential finite inverse and compatibility-sign assertions still depend on reported program execution without a complete written verification of the computed witnesses and inequalities. The cited exterior-DtN and iteration results match their stated background scope: [Chandler-Wilde, Theorem 1.14](https://www.sam.math.ethz.ch/zss/zss2006/News/zss_07_sncw.pdf) and [Berti, Theorem 1.2.1 and Remark 1.2.2](https://indico.ictp.it/event/a05229/session/81/contribution/58/material/0/0.pdf). They do not supply the missing finite certificate bounds. No mathematical program was executed. This verdict identifies incomplete justification, not a counterexample to the conditional interface identities.",
    "critical_errors": [],
    "gaps": [
      {
        "location": "Appendix, carrying construction C, Sections 3–4 and certificate Appendices A–B; subsequently used in R Section 2 and K Section 2",
        "issue": "The radial seed inequalities, nonvanishing of the finite normalization denominators, and finite-core inverse bounds are asserted from the certificate run. In particular, the text does not exhibit the exact rational preconditioner matrices R or a written verification of the finite row inequalities yielding ||I-Pcal Bcal(u)|| <= 0.288140 and ||Pcal|| <= 5.623 throughout [0.08,0.09]. Appendix B prints aggregate bounds, while Appendix A gives a program that constructs and checks the omitted matrices. The analytic tail argument and the ensuing Neumann-series argument are conditional on these finite checks; they do not establish them. Under the required text-only verification contract, source code plus reported execution results do not close this missing written verification. Consequently the full bounded inverse used by the later real-wall and iteration arguments is not established by the submitted text alone."
      },
      {
        "location": "Appendix, carrying construction C, Section 5; Module K equations (K3), (K9) and the winding argument in Section 4",
        "issue": "The determinant enclosures at u=0, 0.08 and 0.09 depend on the computed degree-200 approximation vectors and their claimed residual errors below 3e-63. Those exact vectors and the finite residual calculations are not supplied as a written certificate; only the generating program and resulting compatibility intervals are printed. The proof correctly explains how a verified residual bound would control the infinite solution, but does not establish the numerical premises of that implication in a complete written argument. In particular, the opposite endpoint determinant signs required by (K3) remain unverified. The winding argument cannot establish an actual zero of the two limiting incidence coefficients without those signs, so K10 and the unconditional existence-based refutation in the candidate statement remain unsupported."
      },
      {
        "location": "Appendix, 'New proof of the actual-source bridge', Sections 6 and 9, and its complete new certificate output",
        "issue": "The exhaustive radial resonance claim {0,3} uses another reported interval computation to exclude degrees 1,2,4,5,6. The later exact formulas in K Section 1 justify the exclusions of degrees 1 and 2, and the written energy argument excludes all degrees at least 7. However, the exclusions of degrees 4,5,6 are still supported only by the program and its reported decimal output, without a written derivation of the required nonzero bounds. This leaves an additional gap in the full appended proof, even though K's explicit controls themselves only require degrees 1 and 2."
      }
    ]
  },
  "verdict": "wrong",
  "repair_hints": "Supply complete written certificates for the finite claims: exact rational preconditioners and approximation vectors, together with derivations of the uniform finite row bounds, denominator nonvanishing, residual enclosures, and endpoint determinant signs. Also give written radial seed estimates and analytic or rational-interval exclusions for degrees 4,5,6. Coarser bounds suffice if they retain the required strict inequalities; an analytic replacement for the finite computations is also acceptable. Alternatively, cite a specific signed fact whose statement already establishes the exact R019 existence result in the required scope. If only the interface is to be verified, state it explicitly as a conditional theorem for a supplied actual pair and common outgoing field, and omit the unproved existence assertion and unconditional counterexample conclusion. No change to the checked layer, conjugation, Gram, or (S6) calculations is indicated."
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..87eed2ca59ff3640adea8fe0f5ec90e5e036e86b
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json
@@ -0,0 +1,22 @@
+{
+  "verification_report": {
+    "summary": "The submitted proof does not pass the required gap-free verification. The interface in Sections 2–7 is valid conditional on an actual pair and common outgoing field with the stated properties: the layer signs, angular density, time-reversal correction, atomic surjectivity, Gram leading coefficient, and equivalence (S6) are consistent. The obstruction is in the appended existence proof, whose essential finite inverse and compatibility-sign assertions still depend on reported program execution without a complete written verification of the computed witnesses and inequalities. The cited exterior-DtN and iteration results match their stated background scope: [Chandler-Wilde, Theorem 1.14](https://www.sam.math.ethz.ch/zss/zss2006/News/zss_07_sncw.pdf) and [Berti, Theorem 1.2.1 and Remark 1.2.2](https://indico.ictp.it/event/a05229/session/81/contribution/58/material/0/0.pdf). They do not supply the missing finite certificate bounds. No mathematical program was executed. This verdict identifies incomplete justification, not a counterexample to the conditional interface identities.",
+    "critical_errors": [],
+    "gaps": [
+      {
+        "location": "Appendix, carrying construction C, Sections 3–4 and certificate Appendices A–B; subsequently used in R Section 2 and K Section 2",
+        "issue": "The radial seed inequalities, nonvanishing of the finite normalization denominators, and finite-core inverse bounds are asserted from the certificate run. In particular, the text does not exhibit the exact rational preconditioner matrices R or a written verification of the finite row inequalities yielding ||I-Pcal Bcal(u)|| <= 0.288140 and ||Pcal|| <= 5.623 throughout [0.08,0.09]. Appendix B prints aggregate bounds, while Appendix A gives a program that constructs and checks the omitted matrices. The analytic tail argument and the ensuing Neumann-series argument are conditional on these finite checks; they do not establish them. Under the required text-only verification contract, source code plus reported execution results do not close this missing written verification. Consequently the full bounded inverse used by the later real-wall and iteration arguments is not established by the submitted text alone."
+      },
+      {
+        "location": "Appendix, carrying construction C, Section 5; Module K equations (K3), (K9) and the winding argument in Section 4",
+        "issue": "The determinant enclosures at u=0, 0.08 and 0.09 depend on the computed degree-200 approximation vectors and their claimed residual errors below 3e-63. Those exact vectors and the finite residual calculations are not supplied as a written certificate; only the generating program and resulting compatibility intervals are printed. The proof correctly explains how a verified residual bound would control the infinite solution, but does not establish the numerical premises of that implication in a complete written argument. In particular, the opposite endpoint determinant signs required by (K3) remain unverified. The winding argument cannot establish an actual zero of the two limiting incidence coefficients without those signs, so K10 and the unconditional existence-based refutation in the candidate statement remain unsupported."
+      },
+      {
+        "location": "Appendix, 'New proof of the actual-source bridge', Sections 6 and 9, and its complete new certificate output",
+        "issue": "The exhaustive radial resonance claim {0,3} uses another reported interval computation to exclude degrees 1,2,4,5,6. The later exact formulas in K Section 1 justify the exclusions of degrees 1 and 2, and the written energy argument excludes all degrees at least 7. However, the exclusions of degrees 4,5,6 are still supported only by the program and its reported decimal output, without a written derivation of the required nonzero bounds. This leaves an additional gap in the full appended proof, even though K's explicit controls themselves only require degrees 1 and 2."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Supply complete written certificates for the finite claims: exact rational preconditioners and approximation vectors, together with derivations of the uniform finite row bounds, denominator nonvanishing, residual enclosures, and endpoint determinant signs. Also give written radial seed estimates and analytic or rational-interval exclusions for degrees 4,5,6. Coarser bounds suffice if they retain the required strict inequalities; an analytic replacement for the finite computations is also acceptable. Alternatively, cite a specific signed fact whose statement already establishes the exact R019 existence result in the required scope. If only the interface is to be verified, state it explicitly as a conditional theorem for a supplied actual pair and common outgoing field, and omit the unproved existence assertion and unconditional counterexample conclusion. No change to the checked layer, conjugation, Gram, or (S6) calculations is indicated."
+}

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..5673e84f5f334a43d85120cfa41a924ae6298cde
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json
@@ -0,0 +1,22 @@
+{
+  "verification_report": {
+    "summary": "The submitted proof does not pass the required gap-free verification. The interface in Sections 2–7 is valid conditional on an actual pair and common outgoing field with the stated properties: the layer signs, angular density, time-reversal correction, atomic surjectivity, Gram leading coefficient, and equivalence (S6) are consistent. The obstruction is in the appended existence proof, whose essential finite inverse and compatibility-sign assertions still depend on reported program execution without a complete written verification of the computed witnesses and inequalities. The cited exterior-DtN and iteration results match their stated background scope: [Chandler-Wilde, Theorem 1.14](https://www.sam.math.ethz.ch/zss/zss2006/News/zss_07_sncw.pdf) and [Berti, Theorem 1.2.1 and Remark 1.2.2](https://indico.ictp.it/event/a05229/session/81/contribution/58/material/0/0.pdf). They do not supply the missing finite certificate bounds. No mathematical program was executed. This verdict identifies incomplete justification, not a counterexample to the conditional interface identities.",
+    "critical_errors": [],
+    "gaps": [
+      {
+        "location": "Appendix, carrying construction C, Sections 3–4 and certificate Appendices A–B; subsequently used in R Section 2 and K Section 2",
+        "issue": "The radial seed inequalities, nonvanishing of the finite normalization denominators, and finite-core inverse bounds are asserted from the certificate run. In particular, the text does not exhibit the exact rational preconditioner matrices R or a written verification of the finite row inequalities yielding ||I-Pcal Bcal(u)|| <= 0.288140 and ||Pcal|| <= 5.623 throughout [0.08,0.09]. Appendix B prints aggregate bounds, while Appendix A gives a program that constructs and checks the omitted matrices. The analytic tail argument and the ensuing Neumann-series argument are conditional on these finite checks; they do not establish them. Under the required text-only verification contract, source code plus reported execution results do not close this missing written verification. Consequently the full bounded inverse used by the later real-wall and iteration arguments is not established by the submitted text alone."
+      },
+      {
+        "location": "Appendix, carrying construction C, Section 5; Module K equations (K3), (K9) and the winding argument in Section 4",
+        "issue": "The determinant enclosures at u=0, 0.08 and 0.09 depend on the computed degree-200 approximation vectors and their claimed global solution errors below 3e-63. Those exact vectors and the finite residual calculations are not supplied as a written certificate; only the generating program and resulting compatibility intervals are printed. The proof correctly explains how a verified residual bound would control the infinite solution, but does not establish the numerical premises of that implication in a complete written argument. In particular, the opposite endpoint determinant signs required by (K3) remain unverified. The winding argument cannot establish an actual zero of the two limiting incidence coefficients without those signs, so K10 and the unconditional existence-based refutation in the candidate statement remain unsupported."
+      },
+      {
+        "location": "Appendix, 'New proof of the actual-source bridge', Sections 6 and 9, and its complete new certificate output",
+        "issue": "The exhaustive radial resonance claim {0,3} uses another reported interval computation to exclude degrees 1,2,4,5,6. The later exact formulas in K Section 1 justify the exclusions of degrees 1 and 2, and the written energy argument excludes all degrees at least 7. However, the exclusions of degrees 4,5,6 are still supported only by the program and its reported decimal output, without a written derivation of the required nonzero bounds. This leaves an additional gap in the full appended proof, even though K's explicit controls themselves only require degrees 1 and 2."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Supply complete written certificates for the finite claims: exact rational preconditioners and approximation vectors, together with derivations of the uniform finite row bounds, denominator nonvanishing, residual enclosures, and endpoint determinant signs. Also give written radial seed estimates and analytic or rational-interval exclusions for degrees 4,5,6. Coarser bounds suffice if they retain the required strict inequalities; an analytic replacement for the finite computations is also acceptable. Alternatively, cite a specific signed fact whose statement already establishes the exact R019 existence result in the required scope. If only the interface is to be verified, state it explicitly as a conditional theorem for a supplied actual pair and common outgoing field, and omit the unproved existence assertion and unconditional counterexample conclusion. No change to the checked layer, conjugation, Gram, or (S6) calculations is indicated."
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..5673e84f5f334a43d85120cfa41a924ae6298cde
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json
@@ -0,0 +1,22 @@
+{
+  "verification_report": {
+    "summary": "The submitted proof does not pass the required gap-free verification. The interface in Sections 2–7 is valid conditional on an actual pair and common outgoing field with the stated properties: the layer signs, angular density, time-reversal correction, atomic surjectivity, Gram leading coefficient, and equivalence (S6) are consistent. The obstruction is in the appended existence proof, whose essential finite inverse and compatibility-sign assertions still depend on reported program execution without a complete written verification of the computed witnesses and inequalities. The cited exterior-DtN and iteration results match their stated background scope: [Chandler-Wilde, Theorem 1.14](https://www.sam.math.ethz.ch/zss/zss2006/News/zss_07_sncw.pdf) and [Berti, Theorem 1.2.1 and Remark 1.2.2](https://indico.ictp.it/event/a05229/session/81/contribution/58/material/0/0.pdf). They do not supply the missing finite certificate bounds. No mathematical program was executed. This verdict identifies incomplete justification, not a counterexample to the conditional interface identities.",
+    "critical_errors": [],
+    "gaps": [
+      {
+        "location": "Appendix, carrying construction C, Sections 3–4 and certificate Appendices A–B; subsequently used in R Section 2 and K Section 2",
+        "issue": "The radial seed inequalities, nonvanishing of the finite normalization denominators, and finite-core inverse bounds are asserted from the certificate run. In particular, the text does not exhibit the exact rational preconditioner matrices R or a written verification of the finite row inequalities yielding ||I-Pcal Bcal(u)|| <= 0.288140 and ||Pcal|| <= 5.623 throughout [0.08,0.09]. Appendix B prints aggregate bounds, while Appendix A gives a program that constructs and checks the omitted matrices. The analytic tail argument and the ensuing Neumann-series argument are conditional on these finite checks; they do not establish them. Under the required text-only verification contract, source code plus reported execution results do not close this missing written verification. Consequently the full bounded inverse used by the later real-wall and iteration arguments is not established by the submitted text alone."
+      },
+      {
+        "location": "Appendix, carrying construction C, Section 5; Module K equations (K3), (K9) and the winding argument in Section 4",
+        "issue": "The determinant enclosures at u=0, 0.08 and 0.09 depend on the computed degree-200 approximation vectors and their claimed global solution errors below 3e-63. Those exact vectors and the finite residual calculations are not supplied as a written certificate; only the generating program and resulting compatibility intervals are printed. The proof correctly explains how a verified residual bound would control the infinite solution, but does not establish the numerical premises of that implication in a complete written argument. In particular, the opposite endpoint determinant signs required by (K3) remain unverified. The winding argument cannot establish an actual zero of the two limiting incidence coefficients without those signs, so K10 and the unconditional existence-based refutation in the candidate statement remain unsupported."
+      },
+      {
+        "location": "Appendix, 'New proof of the actual-source bridge', Sections 6 and 9, and its complete new certificate output",
+        "issue": "The exhaustive radial resonance claim {0,3} uses another reported interval computation to exclude degrees 1,2,4,5,6. The later exact formulas in K Section 1 justify the exclusions of degrees 1 and 2, and the written energy argument excludes all degrees at least 7. However, the exclusions of degrees 4,5,6 are still supported only by the program and its reported decimal output, without a written derivation of the required nonzero bounds. This leaves an additional gap in the full appended proof, even though K's explicit controls themselves only require degrees 1 and 2."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Supply complete written certificates for the finite claims: exact rational preconditioners and approximation vectors, together with derivations of the uniform finite row bounds, denominator nonvanishing, residual enclosures, and endpoint determinant signs. Also give written radial seed estimates and analytic or rational-interval exclusions for degrees 4,5,6. Coarser bounds suffice if they retain the required strict inequalities; an analytic replacement for the finite computations is also acceptable. Alternatively, cite a specific signed fact whose statement already establishes the exact R019 existence result in the required scope. If only the interface is to be verified, state it explicitly as a conditional theorem for a supplied actual pair and common outgoing field, and omit the unproved existence assertion and unconditional counterexample conclusion. No change to the checked layer, conjugation, Gram, or (S6) calculations is indicated."
+}

codex
{
  "verification_report": {
    "summary": "The submitted proof does not pass the required gap-free verification. The interface in Sections 2–7 is valid conditional on an actual pair and common outgoing field with the stated properties: the layer signs, angular density, time-reversal correction, atomic surjectivity, Gram leading coefficient, and equivalence (S6) are consistent. The obstruction is in the appended existence proof, whose essential finite inverse and compatibility-sign assertions still depend on reported program execution without a complete written verification of the computed witnesses and inequalities. The cited exterior-DtN and iteration results match their stated background scope: [Chandler-Wilde, Theorem 1.14](https://www.sam.math.ethz.ch/zss/zss2006/News/zss_07_sncw.pdf) and [Berti, Theorem 1.2.1 and Remark 1.2.2](https://indico.ictp.it/event/a05229/session/81/contribution/58/material/0/0.pdf). They do not supply the missing finite certificate bounds. No mathematical program was executed. This verdict identifies incomplete justification, not a counterexample to the conditional interface identities.",
    "critical_errors": [],
    "gaps": [
      {
        "location": "Appendix, carrying construction C, Sections 3–4 and certificate Appendices A–B; subsequently used in R Section 2 and K Section 2",
        "issue": "The radial seed inequalities, nonvanishing of the finite normalization denominators, and finite-core inverse bounds are asserted from the certificate run. In particular, the text does not exhibit the exact rational preconditioner matrices R or a written verification of the finite row inequalities yielding ||I-Pcal Bcal(u)|| <= 0.288140 and ||Pcal|| <= 5.623 throughout [0.08,0.09]. Appendix B prints aggregate bounds, while Appendix A gives a program that constructs and checks the omitted matrices. The analytic tail argument and the ensuing Neumann-series argument are conditional on these finite checks; they do not establish them. Under the required text-only verification contract, source code plus reported execution results do not close this missing written verification. Consequently the full bounded inverse used by the later real-wall and iteration arguments is not established by the submitted text alone."
      },
      {
        "location": "Appendix, carrying construction C, Section 5; Module K equations (K3), (K9) and the winding argument in Section 4",
        "issue": "The determinant enclosures at u=0, 0.08 and 0.09 depend on the computed degree-200 approximation vectors and their claimed global solution errors below 3e-63. Those exact vectors and the finite residual calculations are not supplied as a written certificate; only the generating program and resulting compatibility intervals are printed. The proof correctly explains how a verified residual bound would control the infinite solution, but does not establish the numerical premises of that implication in a complete written argument. In particular, the opposite endpoint determinant signs required by (K3) remain unverified. The winding argument cannot establish an actual zero of the two limiting incidence coefficients without those signs, so K10 and the unconditional existence-based refutation in the candidate statement remain unsupported."
      },
      {
        "location": "Appendix, 'New proof of the actual-source bridge', Sections 6 and 9, and its complete new certificate output",
        "issue": "The exhaustive radial resonance claim {0,3} uses another reported interval computation to exclude degrees 1,2,4,5,6. The later exact formulas in K Section 1 justify the exclusions of degrees 1 and 2, and the written energy argument excludes all degrees at least 7. However, the exclusions of degrees 4,5,6 are still supported only by the program and its reported decimal output, without a written derivation of the required nonzero bounds. This leaves an additional gap in the full appended proof, even though K's explicit controls themselves only require degrees 1 and 2."
      }
    ]
  },
  "verdict": "wrong",
  "repair_hints": "Supply complete written certificates for the finite claims: exact rational preconditioners and approximation vectors, together with derivations of the uniform finite row bounds, denominator nonvanishing, residual enclosures, and endpoint determinant signs. Also give written radial seed estimates and analytic or rational-interval exclusions for degrees 4,5,6. Coarser bounds suffice if they retain the required strict inequalities; an analytic replacement for the finite computations is also acceptable. Alternatively, cite a specific signed fact whose statement already establishes the exact R019 existence result in the required scope. If only the interface is to be verified, state it explicitly as a conditional theorem for a supplied actual pair and common outgoing field, and omit the unproved existence assertion and unconditional counterexample conclusion. No change to the checked layer, conjugation, Gram, or (S6) calculations is indicated."
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..5673e84f5f334a43d85120cfa41a924ae6298cde
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T120534Z_1dce9fe53dfd/verification.json
@@ -0,0 +1,22 @@
+{
+  "verification_report": {
+    "summary": "The submitted proof does not pass the required gap-free verification. The interface in Sections 2–7 is valid conditional on an actual pair and common outgoing field with the stated properties: the layer signs, angular density, time-reversal correction, atomic surjectivity, Gram leading coefficient, and equivalence (S6) are consistent. The obstruction is in the appended existence proof, whose essential finite inverse and compatibility-sign assertions still depend on reported program execution without a complete written verification of the computed witnesses and inequalities. The cited exterior-DtN and iteration results match their stated background scope: [Chandler-Wilde, Theorem 1.14](https://www.sam.math.ethz.ch/zss/zss2006/News/zss_07_sncw.pdf) and [Berti, Theorem 1.2.1 and Remark 1.2.2](https://indico.ictp.it/event/a05229/session/81/contribution/58/material/0/0.pdf). They do not supply the missing finite certificate bounds. No mathematical program was executed. This verdict identifies incomplete justification, not a counterexample to the conditional interface identities.",
+    "critical_errors": [],
+    "gaps": [
+      {
+        "location": "Appendix, carrying construction C, Sections 3–4 and certificate Appendices A–B; subsequently used in R Section 2 and K Section 2",
+        "issue": "The radial seed inequalities, nonvanishing of the finite normalization denominators, and finite-core inverse bounds are asserted from the certificate run. In particular, the text does not exhibit the exact rational preconditioner matrices R or a written verification of the finite row inequalities yielding ||I-Pcal Bcal(u)|| <= 0.288140 and ||Pcal|| <= 5.623 throughout [0.08,0.09]. Appendix B prints aggregate bounds, while Appendix A gives a program that constructs and checks the omitted matrices. The analytic tail argument and the ensuing Neumann-series argument are conditional on these finite checks; they do not establish them. Under the required text-only verification contract, source code plus reported execution results do not close this missing written verification. Consequently the full bounded inverse used by the later real-wall and iteration arguments is not established by the submitted text alone."
+      },
+      {
+        "location": "Appendix, carrying construction C, Section 5; Module K equations (K3), (K9) and the winding argument in Section 4",
+        "issue": "The determinant enclosures at u=0, 0.08 and 0.09 depend on the computed degree-200 approximation vectors and their claimed global solution errors below 3e-63. Those exact vectors and the finite residual calculations are not supplied as a written certificate; only the generating program and resulting compatibility intervals are printed. The proof correctly explains how a verified residual bound would control the infinite solution, but does not establish the numerical premises of that implication in a complete written argument. In particular, the opposite endpoint determinant signs required by (K3) remain unverified. The winding argument cannot establish an actual zero of the two limiting incidence coefficients without those signs, so K10 and the unconditional existence-based refutation in the candidate statement remain unsupported."
+      },
+      {
+        "location": "Appendix, 'New proof of the actual-source bridge', Sections 6 and 9, and its complete new certificate output",
+        "issue": "The exhaustive radial resonance claim {0,3} uses another reported interval computation to exclude degrees 1,2,4,5,6. The later exact formulas in K Section 1 justify the exclusions of degrees 1 and 2, and the written energy argument excludes all degrees at least 7. However, the exclusions of degrees 4,5,6 are still supported only by the program and its reported decimal output, without a written derivation of the required nonzero bounds. This leaves an additional gap in the full appended proof, even though K's explicit controls themselves only require degrees 1 and 2."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Supply complete written certificates for the finite claims: exact rational preconditioners and approximation vectors, together with derivations of the uniform finite row bounds, denominator nonvanishing, residual enclosures, and endpoint determinant signs. Also give written radial seed estimates and analytic or rational-interval exclusions for degrees 4,5,6. Coarser bounds suffice if they retain the required strict inequalities; an analytic replacement for the finite computations is also acceptable. Alternatively, cite a specific signed fact whose statement already establishes the exact R019 existence result in the required scope. If only the interface is to be verified, state it explicitly as a conditional theorem for a supplied actual pair and common outgoing field, and omit the unproved existence assertion and unconditional counterexample conclusion. No change to the checked layer, conjugation, Gram, or (S6) calculations is indicated."
+}

tokens used
211,598
{
  "verification_report": {
    "summary": "The submitted proof does not pass the required gap-free verification. The interface in Sections 2–7 is valid conditional on an actual pair and common outgoing field with the stated properties: the layer signs, angular density, time-reversal correction, atomic surjectivity, Gram leading coefficient, and equivalence (S6) are consistent. The obstruction is in the appended existence proof, whose essential finite inverse and compatibility-sign assertions still depend on reported program execution without a complete written verification of the computed witnesses and inequalities. The cited exterior-DtN and iteration results match their stated background scope: [Chandler-Wilde, Theorem 1.14](https://www.sam.math.ethz.ch/zss/zss2006/News/zss_07_sncw.pdf) and [Berti, Theorem 1.2.1 and Remark 1.2.2](https://indico.ictp.it/event/a05229/session/81/contribution/58/material/0/0.pdf). They do not supply the missing finite certificate bounds. No mathematical program was executed. This verdict identifies incomplete justification, not a counterexample to the conditional interface identities.",
    "critical_errors": [],
    "gaps": [
      {
        "location": "Appendix, carrying construction C, Sections 3–4 and certificate Appendices A–B; subsequently used in R Section 2 and K Section 2",
        "issue": "The radial seed inequalities, nonvanishing of the finite normalization denominators, and finite-core inverse bounds are asserted from the certificate run. In particular, the text does not exhibit the exact rational preconditioner matrices R or a written verification of the finite row inequalities yielding ||I-Pcal Bcal(u)|| <= 0.288140 and ||Pcal|| <= 5.623 throughout [0.08,0.09]. Appendix B prints aggregate bounds, while Appendix A gives a program that constructs and checks the omitted matrices. The analytic tail argument and the ensuing Neumann-series argument are conditional on these finite checks; they do not establish them. Under the required text-only verification contract, source code plus reported execution results do not close this missing written verification. Consequently the full bounded inverse used by the later real-wall and iteration arguments is not established by the submitted text alone."
      },
      {
        "location": "Appendix, carrying construction C, Section 5; Module K equations (K3), (K9) and the winding argument in Section 4",
        "issue": "The determinant enclosures at u=0, 0.08 and 0.09 depend on the computed degree-200 approximation vectors and their claimed global solution errors below 3e-63. Those exact vectors and the finite residual calculations are not supplied as a written certificate; only the generating program and resulting compatibility intervals are printed. The proof correctly explains how a verified residual bound would control the infinite solution, but does not establish the numerical premises of that implication in a complete written argument. In particular, the opposite endpoint determinant signs required by (K3) remain unverified. The winding argument cannot establish an actual zero of the two limiting incidence coefficients without those signs, so K10 and the unconditional existence-based refutation in the candidate statement remain unsupported."
      },
      {
        "location": "Appendix, 'New proof of the actual-source bridge', Sections 6 and 9, and its complete new certificate output",
        "issue": "The exhaustive radial resonance claim {0,3} uses another reported interval computation to exclude degrees 1,2,4,5,6. The later exact formulas in K Section 1 justify the exclusions of degrees 1 and 2, and the written energy argument excludes all degrees at least 7. However, the exclusions of degrees 4,5,6 are still supported only by the program and its reported decimal output, without a written derivation of the required nonzero bounds. This leaves an additional gap in the full appended proof, even though K's explicit controls themselves only require degrees 1 and 2."
      }
    ]
  },
  "verdict": "wrong",
  "repair_hints": "Supply complete written certificates for the finite claims: exact rational preconditioners and approximation vectors, together with derivations of the uniform finite row bounds, denominator nonvanishing, residual enclosures, and endpoint determinant signs. Also give written radial seed estimates and analytic or rational-interval exclusions for degrees 4,5,6. Coarser bounds suffice if they retain the required strict inequalities; an analytic replacement for the finite computations is also acceptable. Alternatively, cite a specific signed fact whose statement already establishes the exact R019 existence result in the required scope. If only the interface is to be verified, state it explicitly as a conditional theorem for a supplied actual pair and common outgoing field, and omit the unproved existence assertion and unconditional counterexample conclusion. No change to the checked layer, conjugation, Gram, or (S6) calculations is indicated."
}
