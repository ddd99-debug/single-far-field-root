started_at_utc: 2026-10-21T12:40:53.540884+00:00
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
session id: 01a15e7a-964d-7b93-8d72-254d79fae6f5
--------
user
Run_id: 20261021T124053Z_9c7544827cf1. Statement: # Conditional affine-source interface on a fixed complete nested pair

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
. Proof:
# Proof of the conditional affine-source interface

Every geometric and field hypothesis is the one in the statement,
including (H). We do not invoke an existence theorem for a two-wall
pair. The one external analytic input is recorded first with its
precise hypotheses; the layer jump, outgoing uniqueness, conjugation
factor, and Gram estimate are established below.

## 1. Regularity input, full shell, and angular uniqueness

The external input is John K. Hunter, *Notes on Partial Differential
Equations*, Chapter 4, Section 4.12, Theorems 4.30 and 4.31, printed
pp.115--116, author-hosted 2014 chapter,
https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf.
Use only the following specialization. For each nonnegative integer
\(m\), if \(O\subset\mathbb R^3\) is bounded with \(C^{m+2}\)
boundary, \(z\in H^1_0(O)\), and \(-\Delta z=b\in H^m(O)\)
weakly, then
\[
 z\in H^{m+2}(O),\qquad
 \|z\|_{H^{m+2}(O)}\le C\bigl(\|b\|_{H^m(O)}+\|z\|_{L^2(O)}\bigr).
 \tag{10}
\]
Here \(C\) depends on \(m,O\), not on \(z,b\). The source uses
divergence-form uniformly elliptic coefficients \(a^{ij}\); our
specialization is \(a^{ij}=\delta_{ij}\). Its weak formulation is
\(\int_O\nabla z\cdot\nabla\varphi=\int_O b\varphi\) for
\(\varphi\in H^1_0(O)\). Applying the real result to real and
imaginary parts gives the complex result. The \(L^2\) term in (10)
is retained: this is a regularity estimate, not an invertibility or
nonresonance assertion. The source's boundary flattening and
tangential-difference proof of Theorem 4.30 and the higher-order
statement 4.31 were read directly.

The shell \(\Omega\) is bounded with smooth boundary equal to the
disjoint union of the two whole original walls. Thus (10), starting
with \(b=k^2v\in L^2\) for \(v\in E\), iterates to every Sobolev
order. Sobolev embedding gives \(v\in C^\infty(\overline\Omega)\).
This justifies the two smooth conormals for the full \(E\).
No eigenspace has been projected out. The embedding used here can
be seen by extending a Sobolev function from each smooth boundary
chart and applying the Fourier Cauchy--Schwarz estimate
\(\|\partial^\gamma z\|_\infty\le C\|z\|_{H^a}\) for
\(a>|\gamma|+3/2\). Each finite order has such an extension by
reflection in a flattened boundary with finitely many reflection
coefficients matching that many derivatives.

A distribution on the compact sphere has finite order. Consequently
its pairing with \(e^{ik\omega\cdot x}\) extends holomorphically to
\(x\in\mathbb C^3\), by locally uniform differentiation. For real
\(x\), each fixed derivative has at most polynomial growth: an
order-\(N\) distribution is bounded by finitely many test-function
derivatives, which are bounded by \(C(1+|x|)^N\). Also
\((\Delta+k^2)H_k\beta=0\). These fields are tempered. For the
particular \(\alpha=t\delta_d+h\), all fixed real derivatives are
bounded since \(h\) is integrable and the sphere is compact.

To prove uniqueness of the profile, push a distribution \(\beta\)
forward to the radius-\(k\) sphere in \(\mathbb R^3\):
\[
 \langle T_\beta,\psi\rangle
       =\langle\beta,\omega\mapsto\psi(k\omega)\rangle.
\]
For the Fourier convention
\(\widehat\psi(\xi)=\int e^{-ix\cdot\xi}\psi(x)\,dx\), the
inverse Fourier transform of \(T_\beta\) is
\((2\pi)^{-3}H_k\beta\). Fourier inversion on Schwartz tests
therefore gives \(T_\beta=0\) if \(H_k\beta=0\).
Every smooth sphere test extends to a compactly supported smooth
test near the radius-\(k\) sphere, using a radial cutoff, so
\(T_\beta=0\) implies \(\beta=0\). If two such entire fields
agree on \(D_+\), their real analytic difference vanishes everywhere:
its Taylor series vanishes at each point of that nonempty open set,
and continuation through overlapping balls along paths in
\(\mathbb R^3\) gives the assertion. Thus \(\alpha_v\) is unique.
Linearity of the conormals, layers, and \(H_k\), together with this
uniqueness, proves that \(E_{\rm ent}\) and \(K\) are complex vector
spaces and that \(v\mapsto\alpha_v\) is complex linear.

## 2. Fundamental solution and complete single-layer jumps

For \(z\ne0\), radial differentiation gives
\((\Delta+k^2)\Phi_k(z)=0\). Near zero,
\(\Phi_k(z)=1/(4\pi|z|)+O(1)\) and its outward radial derivative
is \(-1/(4\pi|z|^2)+O(1)\). Integrating against a smooth test over
the complement of a small ball, then letting the ball shrink,
gives
\[
 (\Delta+k^2)\Phi_k=-\delta_0.                                \tag{11}
\]
Indeed the flux through a sphere with its usual outward normal
tends to \(-1\); the zero-order term has vanishing integral over
that shrinking ball. Hence, for a smooth density \(\rho\) on a
complete smooth wall \(\Gamma\), its single layer obeys
\[
 (\Delta+k^2)S_\Gamma\rho=-\rho\,\delta_\Gamma.                \tag{12}
\]
Here \(\delta_\Gamma\) is area measure as a distribution. The
interchange of integrations in (12) is justified by local
integrability of \(1/|x-y|\).

We also spell out the trace signs. Let \(\nu\) point out of the
bounded material and let \(+\) and \(-\) denote the exterior and
interior limits. A single layer is continuous across \(\Gamma\):
in a smooth surface chart its near-diagonal integral is bounded
uniformly by \(C\varepsilon\) over a disk of radius
\(\varepsilon\), whereas the complementary integral is continuous.
With
\[
 K'_\Gamma\rho(x_0)=\int_\Gamma
       \partial_{\nu(x_0)}\Phi_k(x_0-y)\rho(y)\,dS_y,
\]
the normal limits are
\[
 \partial_\nu^+ S_\Gamma\rho=K'_\Gamma\rho-\tfrac12\rho,
 \qquad
 \partial_\nu^- S_\Gamma\rho=K'_\Gamma\rho+\tfrac12\rho.
 \tag{13}
\]
The integral defining \(K'\) is locally integrable for a smooth
wall and smooth density. To verify (13), take \(x_0=0\),
\(\nu(x_0)=e_3\), write the surface as
\(y=(z,\eta(z))\), with \(\eta(0)=D\eta(0)=0\), and approach
along \(x=\varepsilon e_3\). The derivative of the singular part
of the kernel is
\[
 -\frac{\varepsilon-\eta(z)}
        {4\pi(|z|^2+(\varepsilon-\eta(z))^2)^{3/2}}.
\]
Subtract the tangent-plane term with density \(\rho(0)\). Its
integral over \(|z|<a\) equals
\[
 -\frac{\rho(0)}2
    \left(\operatorname{sgn}\varepsilon
                   -\frac{\varepsilon}{\sqrt{a^2+\varepsilon^2}}\right).
\]
The subtracted remainder has the same limit from both sides.
For detail, \(|\eta(z)|\le C|z|^2\), the density difference is
\(O(|z|)\), and the surface-area factor differs from one by
\(O(|z|^2)\). The derivative in the numerator variable of
\(a/(|z|^2+a^2)^{3/2}\) has magnitude at most \(C|z|^{-3}\);
the function itself is at most \(C|z|^{-2}\). These bounds make
the subtracted terms at most \(C/|z|\), independently of
\(\varepsilon\), which is integrable in two dimensions. The
Helmholtz kernel minus \(1/(4\pi|x-y|)\) has bounded first
derivatives near the diagonal. Dominated convergence gives the
common remainder limit \(K'_\Gamma\rho(0)\) and proves (13).
In particular exterior-minus-interior derivative is \(-\rho\).

The same kernel also gives the outgoing condition by expansion at
infinity, with all integration points on a compact wall. We will
use its more precise expansion in Section 5.

## 3. A globally homogeneous outgoing field is zero

Here is a direct uniqueness argument that does not invert any
interior boundary problem. Suppose \(Z\in L^2_{\rm loc}(\mathbb R^3)\)
solves \((\Delta+k^2)Z=0\) distributionally and is smooth and
outgoing outside a ball. First it is smooth everywhere. For a
compactly supported smooth cutoff \(\chi\),
\[
 (1-\Delta)(\chi Z)=(1+k^2)\chi Z
                -2\nabla\chi\cdot\nabla Z-(\Delta\chi)Z.
 \tag{14}
\]
Initially the right side is in \(H^{-1}\). The Fourier multiplier
\((1+|\xi|^2)^{-1}\) puts \(\chi Z\) in \(H^1\).
On a smaller cutoff it is then in \(H^2\), and successive nested
cutoffs give every order. The Fourier embedding estimate in
Section 1 gives smoothness.

For a spherical harmonic \(Y_{\ell m}\) let
\[
 a_{\ell m}(R)=\int_{\mathbb S^2}Z(R\theta)
                                    \overline{Y_{\ell m}(\theta)}\,d\theta.
\]
The polar form of the Laplacian and integration by parts imply
\[
 a_{\ell m}''+\frac2R a_{\ell m}'
       +\left(k^2-\frac{\ell(\ell+1)}{R^2}\right)a_{\ell m}=0.
 \tag{15}
\]
The two radial solutions are the spherical Bessel functions
\(j_\ell(kR),y_\ell(kR)\). This can be checked starting with
\(j_0(z)=\sin z/z\), \(y_0(z)=-\cos z/z\) and applying
\(b_{\ell+1}=\ell b_\ell/z-b_\ell'\). Their behaviors at zero
are a nonzero multiple of \(z^\ell\) and a nonzero multiple of
\(z^{-\ell-1}\), respectively, so their Wronskian is nonzero
and boundedness at the origin excludes \(y_\ell\). Thus
\(a_{\ell m}(R)=A_{\ell m}j_\ell(kR)\).
The same recurrence, for each fixed \(\ell\), gives
\[
 j_\ell(z)=\frac{\sin(z-\ell\pi/2)}z+O(z^{-2}),\qquad
 k j_\ell'(kR)-ikj_\ell(kR)
       =\frac{e^{-i(kR-\ell\pi/2)}}R+O(R^{-2}).               \tag{16}
\]
Uniform outgoing radiation for \(Z\) implies
\(a_{\ell m}'-ik a_{\ell m}=o(R^{-1})\). Multiplying by
\(R e^{i(kR-\ell\pi/2)}\) in (16) gives \(A_{\ell m}=0\).
Completeness of the spherical harmonics now gives \(Z(R\theta)=0\)
for every \(R>0\), and continuity gives zero at the origin.

For clarity, the harmonic facts used here and below concern the
restrictions of homogeneous harmonic polynomials of degree \(\ell\)
in three variables. The polar Laplacian gives eigenvalue
\(\ell(\ell+1)\); different degrees are orthogonal by integration
by parts. Decomposition of each homogeneous polynomial into a
harmonic polynomial plus \(|x|^2\) times lower degrees gives
dimension \(\binom{\ell+2}{2}-\binom{\ell}{2}=2\ell+1\).
For a direct induction, decompose \(\Delta P\), whose degree is
two lower, into terms \(|x|^{2j}Q\) with \(Q\) harmonic. Each
such term has a preimage proportional to \(|x|^{2j+2}Q\), since
\(\Delta(|x|^{2j}Q)=2j(2\deg Q+2j+1)|x|^{2j-2}Q\) for
harmonic \(Q\), with nonzero coefficient for \(j\ge1\).
Subtracting these preimages leaves a harmonic polynomial.
The same nonzero coefficients and the induction's independence
show that a harmonic polynomial divisible by \(|x|^2\) is zero,
so the decomposition is direct. Restrictions of
polynomials are dense in continuous functions on the sphere,
for instance by extending continuously to a cube and applying
the multivariable Bernstein polynomial approximations. The
homogeneous decomposition therefore gives completeness in
\(L^2(\mathbb S^2)\), as used in (15).

## 4. Full shell membership and both actual source identities

The field \(U=f+s\) is smooth on the whole shell and up to both
walls. Strict nesting puts the outer wall in the open domain of
the same \(s\). It satisfies Helmholtz and has zero trace on both
whole walls. In a boundary collar, \(|U|\le C\rho\) and
\(|\nabla U|\le C\), where \(\rho\) is distance to the boundary.
Multiply by a cutoff equal to zero for \(\rho\le\varepsilon\)
and one for \(\rho\ge2\varepsilon\), with gradient at most
\(C/\varepsilon\). The squared \(H^1\) norm of the difference
from \(U|_\Omega\) is \(O(\varepsilon)\), since the collar
volume is \(O(\varepsilon)\). Smoothing inside \(\Omega\)
produces compactly supported smooth approximants. Thus
\(e=U|_\Omega\in H^1_0(\Omega)\), and \(e\in E\).
Its \(q_e,r_e\) are exactly the normal derivatives of this
single actual total field. In particular its derivatives on
the two sides of the outer wall coincide.

For any \(v\in E\), apply Green's second identity to \(v\) and
\(\Phi_k(x-\cdot)\) over the shell. If \(x\in\Omega\), remove
a ball about \(x\); (11) accounts for its limiting contribution.
Since \(v\) is zero on the boundary, the result is
\[
 v(x)=\int_{\partial\Omega}\Phi_k(x-y)\partial_{n_\Omega}v(y)\,dS_y.
\]
If \(x\notin\overline\Omega\) the same integral is zero, since
there is no pole. The shell outward normal is \(\nu_+\) on
\(\Gamma_+\) and \(-\nu_-\) on \(\Gamma_-\). This proves
(2) for the entire \(E\), with its complete sources.

Now let \(D,\Gamma,\nu\) denote either \(D_-\) or \(D_+\)
and its material boundary and normal, and set
\(\rho=\partial_\nu U\) on that wall. Define
\[
 W=f\text{ in }D,\qquad W=-s\text{ in }\mathbb R^3\setminus\overline D.
\]
This is continuous across \(\Gamma\) because \(f+s=0\) there.
For a compactly supported smooth test \(\psi\), integration by
parts on the two sides gives
\[
 \langle(\Delta+k^2)W,\psi\rangle
  =\int_\Gamma\psi(\partial_\nu W^+-\partial_\nu W^-)\,dS
  =-\int_\Gamma\psi\,\partial_\nu U\,dS.                    \tag{17}
\]
The terms involving \(\partial_\nu\psi\) cancel because the
two traces agree; the exterior domain has boundary normal
\(-\nu\). Thus (17) is exactly the same equation as (12) for
\(S_\Gamma\rho\). Their difference is locally bounded, hence
locally \(L^2\), and globally homogeneous. Outside a large ball
it is outgoing, because both \(-s\) and \(S_\Gamma\rho\) are
outgoing. Section 3 makes the difference zero. Consequently
\[
 S_\Gamma\partial_\nu U=f\text{ in }D,\qquad
 S_\Gamma\partial_\nu U=-s\text{ in its whole exterior}.      \tag{18}
\]
For the inner wall \(\rho=q_e\), and for the outer wall
\(\rho=r_e\). Formula (18) proves all four identities in (1).
In particular the interior branch \(S_+r_e=f=H_k\alpha\) on
\(D_+\) proves \(e\in E_{\rm ent}\) and \(\alpha_e=\alpha\).
The exterior branch is \(-s\); the two branches are never
interchanged. Neither (12), (17), nor the global uniqueness
argument assumes interior Dirichlet uniqueness.

## 5. Exact FF4 normalization and same-geometry time reversal

For \(y\) on a fixed compact wall,
\[
 \Phi_k(R\theta-y)=\frac{e^{ikR}}{4\pi R}e^{-ik\theta\cdot y}
                                      +O(R^{-2}),             \tag{19}
\]
uniformly in \(\theta,y\); this follows from
\(|R\theta-y|=R-\theta\cdot y+O(R^{-1})\).
The differentiated expansion also verifies the outgoing condition
for the single layer. Applying (19) to the two exterior identities
in (1) proves (3). These two integrals agree because both represent
the same \(s\) outside \(D_+\). Differentiation under either
compact surface integral gives \(F\in C^\infty(\mathbb S^2)\).

Let \(S_\Gamma^{\rm in}\) have kernel
\(e^{-ik|x-y|}/(4\pi|x-y|)\), and define
\[
 \mathcal R_\Gamma\rho(\omega)
       =\int_\Gamma e^{-ik\omega\cdot y}\rho(y)\,dS_y.
\]
Polar integration on the sphere gives
\[
 \int_{\mathbb S^2}e^{ik\omega\cdot z}\,d\omega
           =4\pi\frac{\sin(k|z|)}{k|z|}.
\]
The difference of the outgoing and incoming kernels is
\(i\sin(k|z|)/(2\pi|z|)\). Comparing the two formulas yields
\[
 (S_\Gamma-S_\Gamma^{\rm in})\rho
       =i\frac{k}{8\pi^2}H_k(\mathcal R_\Gamma\rho).          \tag{20}
\]
The formula includes \(z=0\) by its regular limit; both sides
extend as an entire Helmholtz field. This explicitly determines
the FF4 factor and sign.

For real \(x\), the definition of \(\mathcal C\) gives
\(H_k\mathcal C\beta=\overline{H_k\beta}\). Also
\(\mathcal C\delta_d=\delta_{-d}\) and
\(\mathcal C\mathcal R_\Gamma\rho
                          =\mathcal R_\Gamma\overline\rho\).
Since Helmholtz and the zero boundary conditions have real
coefficients, \(\overline e\in E\),
\(q_{\overline e}=\overline{q_e}\), and
\(r_{\overline e}=\overline{r_e}\).
Conjugate the outer interior identity in (1) and use (20):
\[
 \begin{split}
 S_+\overline{r_e}
  &=\overline f+i c_k H_k(\mathcal R_{\Gamma_+}\overline{r_e})\\
  &=H_k(\mathcal C\alpha-i c_k\mathcal C F)
    =H_k\alpha^\sharp \quad\text{on }D_+ .                  \tag{21}
 \end{split}
\]
The sign uses \(F=-\mathcal R_{\Gamma_+}r_e\). Formula (21)
proves (5). Performing the same substitution with the inner
interior identity in (1) gives
\(S_-\overline{q_e}=H_k\alpha^\sharp\) on \(D_-\), since
\(F=-\mathcal R_{\Gamma_-}q_e\) as well.

On the whole \(G_-\), the original identity \(s=-S_-q_e\)
gives
\[
 \begin{split}
 \overline U
  &=\overline f-S_-^{\rm in}\overline{q_e}\\
  &=\overline f+i c_k H_k(\mathcal R_{\Gamma_-}\overline{q_e})
                               -S_-\overline{q_e}\\
  &=H_k\alpha^\sharp-S_-\overline{q_e}.                     \tag{22}
 \end{split}
\]
On \(G_+\) the identical calculation uses \(r_e\) and the outer
layer. Thus the two outgoing representations in (6) agree on
\(G_+\); their FF4 field is
\(-\mathcal R_{\Gamma_-}\overline{q_e}=\mathcal C F\).
The total field is exactly \(\overline U\), so it has both
complete zero walls on the unchanged geometry. The smooth term
\(-i c_k\mathcal C F\) remains present. Nothing asserts that
\(\overline s\), an incoming field in general, is outgoing.
No reality or smallness of \(t\) was used: conjugation sends its
coefficient exactly to \(\overline t\).

## 6. Atomic surjectivity and the critical Gram determinant

The atomic decomposition is unique. If
\(a\delta_d+b\delta_{-d}+w=0\), with \(w\) smooth, choose
smooth tests of sup norm at most one, equal to one at \(d\),
supported in successively smaller caps about \(d\), disjoint
from \(-d\). Their \(w\)-integrals tend to zero, forcing
\(a=0\). Tests near \(-d\) give \(b=0\), then \(w=0\).
Thus \(A_d\) is well-defined and linear. Equations (1) and
(21) put \(\alpha,\alpha^\sharp\) in this same \(K_d\),
with columns \((t,0)\), \((0,\overline t)\). Since \(t\ne0\),
these span \(\mathbb C^2\), proving (7).

We give the full harmonic normalization. The degree-\(\ell\)
space has dimension \(2\ell+1\) as described in Section 3.
Rotations preserve it and its area inner product. Therefore
\(\sum_m|Y_{\ell m}(d)|^2\) is constant in \(d\): a rotated
orthonormal basis is obtained by a unitary change of basis.
Integrating that constant over the sphere gives
\[
 \sum_m|Y_{\ell m}(d)|^2=\frac{2\ell+1}{4\pi},\qquad
 Y_{\ell m}(-d)=(-1)^\ell Y_{\ell m}(d).                      \tag{23}
\]
The second identity is homogeneity. With
\(w_\ell=[1+\ell(\ell+1)]^{-1}\), the equal-atom and
opposite-atom pairings are respectively
\[
 A_L=\sum_{\ell=0}^L\frac{2\ell+1}{4\pi(\ell^2+\ell+1)},
 \qquad
 B_L=\sum_{\ell=0}^L(-1)^\ell
                       \frac{2\ell+1}{4\pi(\ell^2+\ell+1)}.
\]
For \(\ell\ge1\),
\[
 \frac{2\ell+1}{4\pi(\ell^2+\ell+1)}-\frac1{2\pi\ell}
             =-\frac{\ell+2}{4\pi\ell(\ell^2+\ell+1)}.
\]
This is summable. Integral comparison for \(\sum_{\ell=1}^L1/\ell\)
gives
\[
 A_L=\frac{\log L}{2\pi}+O(1),\qquad B_L=O(1).              \tag{24}
\]
For the second bound the positive terms decrease to zero:
the difference before division by \(4\pi\) between the
\(\ell\)-term and \((\ell+1)\)-term has numerator
\(2\ell(\ell+2)\ge0\) over the positive product of their
denominators. Alternating partial sums are consequently bounded.

For any smooth \(w\), integration by parts with
\(-\Delta_{\mathbb S^2}\), followed by Bessel's inequality,
gives for every integer \(N\ge1\) and \(\ell\ge1\)
\[
 \left(\sum_m|w_{\ell m}|^2\right)^{1/2}
 \le[\ell(\ell+1)]^{-N}\|(-\Delta_{\mathbb S^2})^Nw\|_{L^2}.
 \tag{25}
\]
The zero degree is bounded separately. By Cauchy--Schwarz in
each degree, (23) and (25) bound the absolute value of an
atom/smooth pairing's degree contribution by
\(C_N(1+\ell)^{-2}(1+\ell)^{1/2}(1+\ell)^{-2N}\).
The series converges. The smooth/smooth pairings also converge
absolutely by (25). Therefore, for any two fixed profiles
\(a_i\delta_d+b_i\delta_{-d}+w_i\),
\[
 G_L(i,j)=(a_i\overline{a_j}+b_i\overline{b_j})
                   \frac{\log L}{2\pi}+O(1).                \tag{26}
\]
Opposite atoms contribute the bounded \(B_L\); no such term
was omitted. Here \((a_1,b_1)=(t,0)\) and
\((a_2,b_2)=(0,\overline t)\). Thus
\[
 G_L=\frac{|t|^2\log L}{2\pi}I_2+M_L,
 \qquad \sup_{L\ge2}|(M_L)_{ij}|<\infty.
\]
Taking its two-by-two determinant proves (8), with the stated
dependence of the error constant. This does not place a delta
in \(H^{-1}(\mathbb S^2)\); the logarithmic divergence is kept.

## 7. Exact pure-plane membership and scope

Linearity gives \(\alpha/t=\delta_d+h/t\in K\). If
\(\delta_d\in K\), subtraction puts \(h/t\) in \(K\), and
its smoothness puts it in \(K_0\). If \(h/t\in K_0\),
subtraction from \(\alpha/t\) puts \(\delta_d\) in \(K\).
This proves (9) for complex \(t\ne0\).

All arguments used one fixed pair and one supplied actual \(s\)
on its full inner exterior. No geometric existence, family in
\(t\), cancellation of \(h/t\), or compatibility transported
from a different pair was proved. The conclusion is precisely
the conditional implication stated, with all wall sources and
all resonant eigenspaces retained.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T124053Z_9c7544827cf1/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, verify the Hunter citation, and write the verdict JSON to the specified path.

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
/bin/bash -lc 'pwd
rg --files -g AGENTS.md -g SKILL.md -g GUIDANCE.md -g glossary.json . .. /home/ddd/src/Pharos/agents/skills/verify' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md
../expert_guidance/GUIDANCE.md
../delivery/inputs/materials/pharos_reference/AGENTS.md
../materials/history-preservation-20261021/archive/AGENTS.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md
../delivery/inputs/AGENTS.md
../delivery/inputs/expert_guidance/GUIDANCE.md
../delivery/inputs/materials/research_archive/AGENTS.md
../materials/pharos_reference/AGENTS.md
../materials/research_archive/AGENTS.md
../materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/C/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/R/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/generation/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/P/AGENTS.md
../stages/20261011T061631Z/baseline/live-before/AGENTS.md
../stages/20261011T061631Z/baseline/live-before/expert_guidance/GUIDANCE.md
../stages/20261010T193451Z/expert_guidance/GUIDANCE.md
../stages/20261010T193451Z/inputs/baseline/AGENTS.md
../stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/AGENTS.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/AGENTS.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/math/route-plans/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/checkpoint/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/allocate-workers/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/human-interaction/SKILL.md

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
/bin/bash -lc "rg -n 'CB|FF4|one-sided|one sided|complete|material' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md
cat /home/ddd/src/Pharos/agents/contracts/verifier.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
10. **2026-10-21 12:02 UTC新授权已替代先前两名研究角色/四个模型角色及“不扩并行”条款。** 本项目研究角色目标且同时最多6名，建议3证明工人＋3原生pharos sub助手，main按独立数学缺口调整组合；连main及最多1个在途verifier，总模型角色同时最多8名。立即实际扩容，不等待下次心跳。保留在途有价值工作/验证；每个新增任务说明准确历史来源、已解决部分、实际新缺口和兄弟边界，单个完整assign/start，禁止整批恢复旧任务、过期deadline或旧roundcap。已有研究角色计入6名。数字来自用户明确接受的ops实施预算，不冒充原话中的数字。完整依据：materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

指定历史仓库与本项目已固定材料。2026-10-21补充明确指定materials/history-preservation-20261021/README.zh-CN.md、USER_CONTEXT.md，以及其C093—C095完整原件/审查链；本包by-id/R014、R016—R020为准确入口，R019为完整最小修订证明，counterexample-evidence/为原送审与审查绑定。原论文/定理必须按原生prior-work读取和引用；以上是历史稿件，不冒称新发表或新验证。

## 2026-10-21 历史机制接续补充（当前有效）

用户全文逐字保存在INSTRUCTIONS.md的11:18 UTC条目；本节是main执行摘要。用户特别强调Rethlas成果的重要性、高可信度，以及有限分离障碍反例来自历史启发。49项原输入和12份额外原证据的路径/字节保全是来源核对，不是本次重证。

- 优先恢复C093—C095在三维的准确原范围及正面机制：一般局部解析输入的完整双壁逆；有限共同远环面在同一原单位平面波下实现局部照射；联合紧尾/度数闭合原响应自洽根。分别记录对当前N/X的实际使用、启发或具体未满足接口，不能只以“不直接证明CB”结束。
- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

## 扩容执行门禁核对（2026-10-21 12:15 UTC）

新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。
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

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: John K. Hunter Notes on Partial Differential Equations Theorems 4.30 4.31 bounded C^{m+2} boundary u H^1_0 f H^m H^{m+2} regularity
web search: 
web search: 'Theorem 4.30'
codex
The arXiv search found no match for the Hunter reference. The author-hosted chapter contains Theorems 4.30 and 4.31 with the stated regularity estimate, and their hypotheses fit the shell. I’ll now check the layer signs and the global outgoing uniqueness argument.

web search: 
web search: 
codex
The layer jump signs and global outgoing uniqueness argument check out. The latter applies without excluding interior resonances, so the argument preserves the full eigenspace. I’ll next check that the same field supplies both wall identities, then verify the conjugation factor and Gram asymptotic.

codex
The conjugation identity gives the stated factor \(k/(8\pi^2)\) and preserves the smooth correction. The antipodal cross term stays bounded, giving the claimed Gram determinant coefficient. I found no substantive errors or gaps; I’ll apply the final report checks and write the JSON.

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

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T124053Z_9c7544827cf1/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T124053Z_9c7544827cf1/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T124053Z_9c7544827cf1/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ccc67a195442e49fd731f3c894bde49f54f30a69
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T124053Z_9c7544827cf1/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified all seven proof sections sequentially. The arXiv theorem search returned no matching Hunter reference; the fallback check of the author-hosted [Chapter 4, Theorems 4.30 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf), printed pages 115–116, confirms the cited regularity estimate and its hypotheses. Its Laplacian specialization and bootstrap apply to the full complex Dirichlet eigenspace. The distributional Fourier argument establishes uniqueness of angular profiles. The fundamental-solution sign, single-layer normal jumps, global outgoing uniqueness argument, shell Green identity, and patched-field construction are consistent and prove all four layer identities without assuming interior nonresonance. The FF4 expansion and outgoing-minus-incoming kernel identity give exactly the stated factor k/(8*pi^2), sign, smooth correction, and conjugated far field. The new outgoing field is defined on the whole inner exterior and agrees with the outer representation on the outer exterior. Atomic uniqueness and complex linearity establish same-pair surjectivity. The harmonic normalization gives diagonal growth |t|^2*log(L)/(2*pi), bounded antipodal cross terms, and bounded smooth contributions, yielding the claimed determinant coefficient and error. The pure-plane membership equivalence follows by subtraction in K. The statement defines the mathematical objects needed for these conclusions; its connectedness restrictions are stronger than the conditional argument requires. No hard-prohibition violations, critical errors, or gaps were found. Acceptance is solely of the implication under (H); the proof supplies no existence instance or resolution of the original pure-plane CB problem.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T124053Z_9c7544827cf1/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T124053Z_9c7544827cf1/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ccc67a195442e49fd731f3c894bde49f54f30a69
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T124053Z_9c7544827cf1/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified all seven proof sections sequentially. The arXiv theorem search returned no matching Hunter reference; the fallback check of the author-hosted [Chapter 4, Theorems 4.30 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf), printed pages 115–116, confirms the cited regularity estimate and its hypotheses. Its Laplacian specialization and bootstrap apply to the full complex Dirichlet eigenspace. The distributional Fourier argument establishes uniqueness of angular profiles. The fundamental-solution sign, single-layer normal jumps, global outgoing uniqueness argument, shell Green identity, and patched-field construction are consistent and prove all four layer identities without assuming interior nonresonance. The FF4 expansion and outgoing-minus-incoming kernel identity give exactly the stated factor k/(8*pi^2), sign, smooth correction, and conjugated far field. The new outgoing field is defined on the whole inner exterior and agrees with the outer representation on the outer exterior. Atomic uniqueness and complex linearity establish same-pair surjectivity. The harmonic normalization gives diagonal growth |t|^2*log(L)/(2*pi), bounded antipodal cross terms, and bounded smooth contributions, yielding the claimed determinant coefficient and error. The pure-plane membership equivalence follows by subtraction in K. The statement defines the mathematical objects needed for these conclusions; its connectedness restrictions are stronger than the conditional argument requires. No hard-prohibition violations, critical errors, or gaps were found. Acceptance is solely of the implication under (H); the proof supplies no existence instance or resolution of the original pure-plane CB problem.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T124053Z_9c7544827cf1/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified all seven proof sections sequentially. The arXiv theorem search returned no matching Hunter reference; the fallback check of the author-hosted [Chapter 4, Theorems 4.30 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf), printed pages 115–116, confirms the cited regularity estimate and its hypotheses. Its Laplacian specialization and bootstrap apply to the full complex Dirichlet eigenspace. The distributional Fourier argument establishes uniqueness of angular profiles. The fundamental-solution sign, single-layer normal jumps, global outgoing uniqueness argument, shell Green identity, and patched-field construction are consistent and prove all four layer identities without assuming interior nonresonance. The FF4 expansion and outgoing-minus-incoming kernel identity give exactly the stated factor k/(8*pi^2), sign, smooth correction, and conjugated far field. The new outgoing field is defined on the whole inner exterior and agrees with the outer representation on the outer exterior. Atomic uniqueness and complex linearity establish same-pair surjectivity. The harmonic normalization gives diagonal growth |t|^2*log(L)/(2*pi), bounded antipodal cross terms, and bounded smooth contributions, yielding the claimed determinant coefficient and error. The pure-plane membership equivalence follows by subtraction in K. The statement defines the mathematical objects needed for these conclusions; its connectedness restrictions are stronger than the conditional argument requires. No hard-prohibition violations, critical errors, or gaps were found. Acceptance is solely of the implication under (H); the proof supplies no existence instance or resolution of the original pure-plane CB problem.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T124053Z_9c7544827cf1/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T124053Z_9c7544827cf1/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ccc67a195442e49fd731f3c894bde49f54f30a69
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T124053Z_9c7544827cf1/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified all seven proof sections sequentially. The arXiv theorem search returned no matching Hunter reference; the fallback check of the author-hosted [Chapter 4, Theorems 4.30 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf), printed pages 115–116, confirms the cited regularity estimate and its hypotheses. Its Laplacian specialization and bootstrap apply to the full complex Dirichlet eigenspace. The distributional Fourier argument establishes uniqueness of angular profiles. The fundamental-solution sign, single-layer normal jumps, global outgoing uniqueness argument, shell Green identity, and patched-field construction are consistent and prove all four layer identities without assuming interior nonresonance. The FF4 expansion and outgoing-minus-incoming kernel identity give exactly the stated factor k/(8*pi^2), sign, smooth correction, and conjugated far field. The new outgoing field is defined on the whole inner exterior and agrees with the outer representation on the outer exterior. Atomic uniqueness and complex linearity establish same-pair surjectivity. The harmonic normalization gives diagonal growth |t|^2*log(L)/(2*pi), bounded antipodal cross terms, and bounded smooth contributions, yielding the claimed determinant coefficient and error. The pure-plane membership equivalence follows by subtraction in K. The statement defines the mathematical objects needed for these conclusions; its connectedness restrictions are stronger than the conditional argument requires. No hard-prohibition violations, critical errors, or gaps were found. Acceptance is solely of the implication under (H); the proof supplies no existence instance or resolution of the original pure-plane CB problem.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified all seven proof sections sequentially. The arXiv theorem search returned no matching Hunter reference; the fallback check of the author-hosted [Chapter 4, Theorems 4.30 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf), printed pages 115–116, confirms the cited regularity estimate and its hypotheses. Its Laplacian specialization and bootstrap apply to the full complex Dirichlet eigenspace. The distributional Fourier argument establishes uniqueness of angular profiles. The fundamental-solution sign, single-layer normal jumps, global outgoing uniqueness argument, shell Green identity, and patched-field construction are consistent and prove all four layer identities without assuming interior nonresonance. The FF4 expansion and outgoing-minus-incoming kernel identity give exactly the stated factor k/(8*pi^2), sign, smooth correction, and conjugated far field. The new outgoing field is defined on the whole inner exterior and agrees with the outer representation on the outer exterior. Atomic uniqueness and complex linearity establish same-pair surjectivity. The harmonic normalization gives diagonal growth |t|^2*log(L)/(2*pi), bounded antipodal cross terms, and bounded smooth contributions, yielding the claimed determinant coefficient and error. The pure-plane membership equivalence follows by subtraction in K. The statement defines the mathematical objects needed for these conclusions; its connectedness restrictions are stronger than the conditional argument requires. No hard-prohibition violations, critical errors, or gaps were found. Acceptance is solely of the implication under (H); the proof supplies no existence instance or resolution of the original pure-plane CB problem.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T124053Z_9c7544827cf1/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T124053Z_9c7544827cf1/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ccc67a195442e49fd731f3c894bde49f54f30a69
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T124053Z_9c7544827cf1/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified all seven proof sections sequentially. The arXiv theorem search returned no matching Hunter reference; the fallback check of the author-hosted [Chapter 4, Theorems 4.30 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf), printed pages 115–116, confirms the cited regularity estimate and its hypotheses. Its Laplacian specialization and bootstrap apply to the full complex Dirichlet eigenspace. The distributional Fourier argument establishes uniqueness of angular profiles. The fundamental-solution sign, single-layer normal jumps, global outgoing uniqueness argument, shell Green identity, and patched-field construction are consistent and prove all four layer identities without assuming interior nonresonance. The FF4 expansion and outgoing-minus-incoming kernel identity give exactly the stated factor k/(8*pi^2), sign, smooth correction, and conjugated far field. The new outgoing field is defined on the whole inner exterior and agrees with the outer representation on the outer exterior. Atomic uniqueness and complex linearity establish same-pair surjectivity. The harmonic normalization gives diagonal growth |t|^2*log(L)/(2*pi), bounded antipodal cross terms, and bounded smooth contributions, yielding the claimed determinant coefficient and error. The pure-plane membership equivalence follows by subtraction in K. The statement defines the mathematical objects needed for these conclusions; its connectedness restrictions are stronger than the conditional argument requires. No hard-prohibition violations, critical errors, or gaps were found. Acceptance is solely of the implication under (H); the proof supplies no existence instance or resolution of the original pure-plane CB problem.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
65,961
{
  "verification_report": {
    "summary": "Verified all seven proof sections sequentially. The arXiv theorem search returned no matching Hunter reference; the fallback check of the author-hosted [Chapter 4, Theorems 4.30 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf), printed pages 115–116, confirms the cited regularity estimate and its hypotheses. Its Laplacian specialization and bootstrap apply to the full complex Dirichlet eigenspace. The distributional Fourier argument establishes uniqueness of angular profiles. The fundamental-solution sign, single-layer normal jumps, global outgoing uniqueness argument, shell Green identity, and patched-field construction are consistent and prove all four layer identities without assuming interior nonresonance. The FF4 expansion and outgoing-minus-incoming kernel identity give exactly the stated factor k/(8*pi^2), sign, smooth correction, and conjugated far field. The new outgoing field is defined on the whole inner exterior and agrees with the outer representation on the outer exterior. Atomic uniqueness and complex linearity establish same-pair surjectivity. The harmonic normalization gives diagonal growth |t|^2*log(L)/(2*pi), bounded antipodal cross terms, and bounded smooth contributions, yielding the claimed determinant coefficient and error. The pure-plane membership equivalence follows by subtraction in K. The statement defines the mathematical objects needed for these conclusions; its connectedness restrictions are stronger than the conditional argument requires. No hard-prohibition violations, critical errors, or gaps were found. Acceptance is solely of the implication under (H); the proof supplies no existence instance or resolution of the original pure-plane CB problem.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
