started_at_utc: 2026-10-21T14:21:20.503502+00:00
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
session id: 01a15ed6-8e15-7601-a135-559154d25697
--------
user
Run_id: 20261021T142120Z_1c9c33944301. Statement: # Complete relative eigenchannel source frame

## Fixed objects

Fix a real number \(k_0>0\) and one legal strictly nested CB pair
\(\overline{D_-}\Subset D_+\) in \(\mathbb R^3\). Each material is a
nonempty bounded path-connected open set; its complete boundary
\(\Gamma_\pm\) is connected, compact, smooth, embedded, and one-sided;
and its complete own exterior \(G_\pm=\mathbb R^3\setminus\overline{D_\pm}\)
is connected. No convexity, analyticity, absence of handles, or interior
nonresonance is assumed. Define the complete shell and its entire
complex eigenspace by
\[
 \Omega=D_+\setminus\overline{D_-},\qquad
 E=\{e\in H^1_0(\Omega;\mathbb C):(\Delta+k_0^2)e=0\},\qquad
 m=\dim_{\mathbb C}E>0.
\]
Let \(\nu_\pm\) point out of their respective materials. For \(e\in E\)
write \(q_e=\partial_{\nu_-}e|_{\Gamma_-}\) and
\(r_e=\partial_{\nu_+}e|_{\Gamma_+}\), using weak normal traces from
the shell. Its outward normal on the inner wall is \(-\nu_-\).

Use ordinary sphere area. For \(\kappa>0\) and
\(g\in L^2(\mathbb S^2)\), put
\[
 H_\kappa g(x)=\int_{\mathbb S^2}e^{i\kappa\theta\cdot x}g(\theta)\,d\theta.
\]
Let \(U_\pm(\kappa;g)=H_\kappa g+s_\pm(\kappa;g)\) be the unique
actual sound-soft total responses on the complete own exteriors:
\((\Delta+\kappa^2)U_\pm=0\), \(U_\pm|_{\Gamma_\pm}=0\), and
\(s_\pm\) is outgoing. The FF4 far-field operators \(F_\pm(\kappa)\)
are defined by
\[
 s_\pm(\kappa;g)(R\theta)
   =\frac{e^{i\kappa R}}{4\pi R}(F_\pm(\kappa)g)(\theta)+O(R^{-2}).
\]
Set
\[
 c_\kappa=\frac{\kappa}{8\pi^2},\quad
 S_\pm(\kappa)=I+ic_\kappa F_\pm(\kappa),\quad
 R(\kappa)=S_+(\kappa)^*S_-(\kappa).
\]
The star is the ordinary angular \(L^2\) adjoint. These scattering
operators are unitary, with the convention fixed in fact
2abf707933a28273.

## Theorem

For every fixed basis \((e_1,\ldots,e_m)\) of the entire space \(E\),
there exist \(\epsilon\in(0,k_0)\) and a finite constant \(M>0\)
such that the following holds for every
\(\kappa\in(k_0-\epsilon,k_0)\).

There are \(m\) angular \(L^2\)-orthonormal eigenvectors
\(v_{\kappa,1},\ldots,v_{\kappa,m}\) of the actual operator
\(R(\kappa)\), eigenvalues \(\lambda_{\kappa,l}\ne1\), and an
invertible complex matrix \(C_\kappa\in\mathrm{GL}_m(\mathbb C)\)
such that, with
\[
 g_{\kappa,j}=\sum_{l=1}^m C_\kappa(l,j)v_{\kappa,l},
 \qquad j=1,\ldots,m,
\]
one has
\[
 \max_{1\le l\le m}|\lambda_{\kappa,l}-1|
       \le M(k_0-\kappa),                                      \tag{P1}
\]
and
\[
 \max_{1\le j\le m}
 \|U_-(\kappa;g_{\kappa,j})-e_j\|_{H^1(\Omega)}
       \le M\sqrt{k_0-\kappa}.                                \tag{P2}
\]
Every finite-frequency inner trace is exactly zero. On both complete
walls the following are limits in the indicated natural spaces:
\[
 \begin{aligned}
 U_-(\kappa;g_{\kappa,j})|_{\Gamma_-}&=0,\\
 U_-(\kappa;g_{\kappa,j})|_{\Gamma_+}&\longrightarrow0
                         &&\text{in }H^{1/2}(\Gamma_+),\\
 \partial_{\nu_-}U_-(\kappa;g_{\kappa,j})&\longrightarrow q_{e_j}
                         &&\text{in }H^{-1/2}(\Gamma_-),\\
 \partial_{\nu_+}U_-(\kappa;g_{\kappa,j})&\longrightarrow r_{e_j}
                         &&\text{in }H^{-1/2}(\Gamma_+).
 \end{aligned}                                                 \tag{P3}
\]
Their errors also obey a constant times \(\sqrt{k_0-\kappa}\).
The actual outer-obstacle total conormal satisfies
\[
 \partial_{\nu_+}U_+(\kappa;g_{\kappa,j})
       \longrightarrow r_{e_j}\quad\text{in }H^{-1/2}(\Gamma_+).
                                                               \tag{P4}
\]
The two outer conormals in (P3) and (P4) are not identified at finite
\(\kappa\).

Consequently, for every sequence \(\kappa_n\uparrow k_0\) in this
interval the choices above give a selected family of \(m\) actual
eigenchannels whose eigenvalues differ from \(1\) at each frequency. For any fixed
\(e=\sum_{j=1}^m b_j e_j\in E\), the same channels and the densities
\(\sum_j b_jg_{\kappa_n,j}\) approximate that particular \(e\) in
\(H^1(\Omega)\), with the same complete trace/conormal convergence.
No continuity of the choice of eigenvectors in \(\kappa\) is asserted
or needed.

The proof uses the lower frequency side and retains all shell modes
and all complement terms. It does not assert that the full spectral
projection near \(1\) has rank \(m\). The matrices \(C_\kappa\) and
angular norms may be unbounded. No fixed negative Sobolev bound or
prescribed distributional angular limit follows from this theorem.
No equality of measured data at nearby frequencies is assumed. This
is a spectral approximation theorem, with no conclusion of uniqueness
from one coefficient-one plane wave.
. Proof:
# Proof of the complete relative source-frame theorem

## 1. Analytic inputs, spaces, and parameter dependence

Use the fixed geometry, fields, and FF4 convention of the statement.
The accepted mathematical predecessor is fact 2abf707933a28273, at its
arbitrary-real-frequency complete-pair scope. We use its unitarity of
\(S_\pm\), the positive imaginary-frequency single-layer Riesz map,
and the complete exterior potential, trace, jump, and uniqueness
inputs specified in its proof and analytic addendum. Its middle
operators \(B,B_c\) are not identified with the new operator below.
In particular we do not rename \(T^*g\) as an outgoing conormal.

Here is the additional primary-source specialization used to control
the frequency parameter. In Chandler-Wilde, Graham, Langdon and Spence,
*Numerical-asymptotic boundary integral methods in high-frequency
acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037 (CWGLS12), equations (2.70)–(2.72),
Theorem 2.27 with \(s=0\), and Corollary 2.28(i) state:
on the complete boundary of a bounded Lipschitz obstacle with connected
exterior, for each real \(\kappa>0\) and constant \(\eta\) with
\(\operatorname{Re}\eta\ne0\),
\[
 \mathcal A_{\kappa,\eta}
 =\tfrac12 I+K_\kappa-i\eta\Lambda_\kappa:
 H^{1/2}(\Gamma)\longrightarrow H^{1/2}(\Gamma)
                                                               \tag{1}
\]
is invertible. If \(f\in H^{1/2}(\Gamma)\), its unique outgoing
exterior Dirichlet solution is
\((\mathcal D_\kappa-i\eta\mathcal S_\kappa)
 \mathcal A_{\kappa,\eta}^{-1}f\). Here \(\Lambda_\kappa\) is the
boundary single layer, \(K_\kappa\) is the boundary double layer,
and \(\mathcal S_\kappa,\mathcal D_\kappa\) are the volume potentials
with fundamental solution
\(\Phi_\kappa(x)=e^{i\kappa|x|}/(4\pi|x|)\), satisfying
\((\Delta+\kappa^2)\Phi_\kappa=-\delta_0\).
CWGLS12 Theorem 2.15 supplies their local \(H^1\) mappings; the
weak normal trace estimate is recorded in its Appendix A.3,
pp.279–281, (A.24), the trace right inverse, and (A.27)–(A.29).
The accepted fact's analytic addendum expands the same estimate;
its reference to Appendix A.4 is a section-number typo. These are exterior assertions;
neither obstacle's interior Dirichlet spectrum is excluded.
The inspected primary author copy is
https://people.bath.ac.uk/eas25/acta_numerica_final.pdf.

Fix \(\eta=1\). On each compact positive-frequency interval near
\(k_0\), the layer operators in (1) are continuously
differentiable in the displayed operator norms. Indeed,
\[
 \partial_\kappa^a\Phi_\kappa(x-y)
  =\frac{i^a|x-y|^{a-1}e^{i\kappa|x-y|}}{4\pi},\qquad a=1,2.
                                                               \tag{2}
\]
Here is an operator-norm justification, including the remainders. Fix
a closed frequency interval \(I\Subset(0,\infty)\) containing \(k_0\)
in its interior, and a bounded spatial truncation containing both
walls and the shell. Let \(\chi\in C_c^\infty(\mathbb R^3)\) be radial,
equal to one on a ball containing every difference \(x-y\) with
\(x\) in that truncation and \(y\) on either wall. For \(a=1,2\), put
\(B_{\kappa,a}(x)=\chi(x)\partial_\kappa^a\Phi_\kappa(x)\).
The distribution \((1-\Delta)^2 B_{\kappa,a}\) is a finite measure
with total variation bounded uniformly for \(\kappa\in I\).
To check this assertion near zero, set \(r=|x|\) and expand (2) as
\(c_0+c_1r+c_2r^2+r^3b_{\kappa,a}(r)\), with \(b_{\kappa,a}\) and
its first four radial derivatives uniformly bounded on a fixed
small interval. The identities
\(\Delta r=2/r\) and \(\Delta^2r=-8\pi\delta_0\) follow by integration
over a punctured ball and its shrinking sphere. The fourth-order
Laplacian of \(r^3b_{\kappa,a}(r)\) is \(O(r^{-1})\), which is locally
integrable in three dimensions; its shrinking-sphere boundary terms
vanish. Constants and \(r^2\) have no singular fourth Laplacian.
Derivatives of \(\chi\) are supported away from zero and are
uniformly integrable. The lower-order terms of \((1-\Delta)^2\)
are integrable too. This proves the measure bound.

Taking Fourier transforms therefore gives
\[
 |\widehat{B_{\kappa,a}}(\xi)|
       \le C(1+|\xi|^2)^{-2}.
\]
Consequently convolution with \(B_{\kappa,a}\) is uniformly bounded
\(H^s(\mathbb R^3)\to H^{s+4}(\mathbb R^3)\), for every real \(s\),
by multiplying the defining Fourier weights. No pseudodifferential
parameter theorem is required.

In the following paragraph, \(\Gamma\) is either original wall and
\(\nu\) is its outward material normal. For a wall density
\(q\in H^{-1/2}(\Gamma)\), the distribution
\(q\delta_\Gamma\) belongs to \(H^{-1}(\mathbb R^3)\), with bounded
norm, by duality with the trace map \(H^1\to H^{1/2}(\Gamma)\).
For \(f\in H^{1/2}(\Gamma)\), the distribution
\(-\operatorname{div}(f\nu\delta_\Gamma)\) belongs to
\(H^{-2}(\mathbb R^3)\). Indeed, its pairing against a test function
\(\psi\) is bounded by
\(C\|f\|_{L^2(\Gamma)}\|\nabla\psi|_\Gamma\|_{L^2(\Gamma)}
 \le C\|f\|_{H^{1/2}(\Gamma)}\|\psi\|_{H^2(\mathbb R^3)}\).
Convolution with these two distributions gives the single and double
layers, respectively, where \(\chi=1\). Thus the first two frequency
derivatives of the single layer are uniformly bounded into local
\(H^3\), and those of the double layer into local \(H^2\).
In particular they are bounded in the required local \(H^1\) norms.
Taking the bounded \(H^1\to H^{1/2}\) traces gives the required
boundary norms. The double-layer half-identity jump is independent
of \(\kappa\), so its derivative and its Taylor remainder are zero.

For each such potential or boundary operator \(\mathcal T_\kappa\)
and \(\kappa,\kappa+h\in I\), the kernel identity
\[
 \Phi_{\kappa+h}-\Phi_\kappa-h\partial_\kappa\Phi_\kappa
   =h^2\int_0^1(1-s)\partial_\kappa^2\Phi_{\kappa+sh}\,ds
\]
holds as a distribution. The uniform bounds just proved show
\[
 \|\mathcal T_{\kappa+h}-\mathcal T_\kappa
                   -h\mathcal T'_\kappa\|\le C h^2,\qquad
 \|\mathcal T'_{\kappa+h}-\mathcal T'_\kappa\|\le C|h|.            \tag{2a}
\]
The norms here are \(H^{-1/2}(\Gamma)\to H^1\) for a single
potential, \(H^{1/2}(\Gamma)\to H^1\) on each side for a double
potential, and their \(H^{1/2}\) trace norms. The undifferentiated
bounded maps at one frequency are CWGLS12 Theorem 2.15 and the
boundary traces in (1); (2a) supplies their parameter dependence.
For the layer far fields the FF4 kernels are
\(e^{-i\kappa\theta\cdot y}\) and
\(-i\kappa(\theta\cdot\nu(y))e^{-i\kappa\theta\cdot y}\).
They are smooth on the compact wall times sphere, with uniformly
bounded frequency derivatives of every fixed order. Differentiating
the duality integrals gives (2a) into \(L^2(\mathbb S^2)\) as well.

At \(k_0\),
the identity
\[
 \mathcal A_{\kappa,1}^{-1}
 =[I+\mathcal A_{k_0,1}^{-1}
       (\mathcal A_{\kappa,1}-\mathcal A_{k_0,1})]^{-1}
       \mathcal A_{k_0,1}^{-1}                                  \tag{3}
\]
and its norm-convergent Neumann series give a locally uniform bound
for the inverse after shrinking \(I\). The inverse identity yields
\[
 (\mathcal A_{\kappa,1}^{-1})'
   =-\mathcal A_{\kappa,1}^{-1}\mathcal A'_{\kappa,1}
                         \mathcal A_{\kappa,1}^{-1}.
\]
Using (2a) in the same identity gives a remainder \(O(h^2)\) in this
inverse's operator norm. Products of these bounded maps preserve that
remainder by expanding the product and collecting the terms linear
in \(h\). It follows that the actual exterior Dirichlet response
maps, including their local \(H^1\) restrictions and far fields,
are \(C^1\) with locally bounded derivative and \(O(h^2)\) remainder.
Their normal traces have the same dependence: on an exterior collar
the equation is \(\Delta w=-\kappa^2 w\), so the weak trace estimate
controls them in the \(H^1\)-plus-\(L^2\)-Laplacian norm.
This does not invert a real-frequency single layer. The gap between
the two walls makes every cross-wall potential map smoothing.

Put
\[
 X=H^{-1/2}(\Gamma_+),\qquad Y=H^{1/2}(\Gamma_+),\qquad
 J=\Lambda_{+,i}:X\longrightarrow Y.
\]
For \(f\in Y\), \(a\in X\), use the trace-first sesquilinear pairing
\([f,a]=\int_{\Gamma_+}f\overline a\), extended by duality.
It is linear in \(f\). Give \(X\) the inner product
\[
 (a,b)_X=[Ja,b].                                                \tag{4}
\]
The positive self-adjoint isomorphism \(J\) and norm equivalence are
those of fact 2abf707933a28273. Its density-first convention satisfies
\([Ja,b]=\langle a,Jb\rangle\), so (4) is the same Hilbert structure.
All Hilbert inner products below are linear in the first slot.
Adjoints on \(X\) use (4).

## 2. The actual background layer includes the whole inner response

Let \(\mathcal S_{+,\kappa}a\) be the free outgoing single-layer
potential with density \(a\in X\) on the original outer wall. Let
\(w^-_\kappa(f)\) denote the actual outgoing exterior Dirichlet
solution outside the original inner obstacle with datum \(f\) on
\(\Gamma_-\). Define on \(G_-\)
\[
 \mathcal L_\kappa a
   =\mathcal S_{+,\kappa}a
     -w^-_\kappa\bigl((\mathcal S_{+,\kappa}a)|_{\Gamma_-}\bigr).
                                                               \tag{5}
\]
This is precisely the single layer made with the outgoing Dirichlet
Green function of the complete inner exterior. Formula (5), rather
than an assumed Green-kernel formula, is our definition.
Its properties follow from the two actual terms:

* It vanishes on every point of the inner wall, is continuous across
  the complete outer wall in the trace sense, and is outgoing outside
  a ball containing \(D_+\).
* It solves \((\Delta+\kappa^2)u=0\) on both sides of \(\Gamma_+\)
  within \(G_-\). In the direction \(\nu_+\), its normal jump is
  \(\partial_{\nu_+}^{\rm ext}u-
    \partial_{\nu_+}^{\rm shell}u=-a\).
* It is bounded \(X\to H^1\) on bounded portions of \(G_-\), including
  both shell collars, with \(C^1\) frequency dependence. Its FF4 far
  field is a compact operator \(Z_\kappa:X\to L^2(\mathbb S^2)\)
  with \(C^1\) dependence. Compactness follows from its smooth angular
  kernel, or from factorization through a higher angular Sobolev space.

Set
\[
 \mathcal V_\kappa a=(\mathcal L_\kappa a)|_{\Gamma_+},\qquad
 V_\kappa=J^{-1}\mathcal V_\kappa:X\longrightarrow X,
 \quad A_\kappa=\frac{V_\kappa+V_\kappa^*}{2},\quad
 W_\kappa=\frac{V_\kappa-V_\kappa^*}{2i}.                       \tag{6}
\]
For precision about the three norms used in the proof, composition
of (5), the trace map, and the far-field maps in Section 1 gives,
on a smaller closed interval about \(k_0\),
\[
 \sup_\kappa\bigl(\|\mathcal T_\kappa\|
                  +\|\partial_\kappa\mathcal T_\kappa\|\bigr)<\infty,
 \qquad
 \|\mathcal T_{\kappa+h}-\mathcal T_\kappa
           -h\partial_\kappa\mathcal T_\kappa\|\le C h^2,         \tag{6a}
\]
separately for
\(\mathcal T_\kappa=\mathcal L_\kappa|_\Omega:
X\to H^1(\Omega)\), \(V_\kappa:X\to X\), and
\(Z_\kappa:X\to L^2(\mathbb S^2)\).
For example, let \(\gamma_-\) denote the inner Dirichlet trace
and differentiate both factors in
\(w^-_\kappa\,\gamma_-\mathcal S_{+,\kappa}\) in (5);
its remainder is the sum of the two factor remainders and a product
of two \(O(h)\) increments. All are \(O(h^2)\) in the displayed
operator norms. The same statement holds on each fixed bounded
portion of \(G_-\), with the single layer continuous across
\(\Gamma_+\). These are norm estimates on whole density spaces.

The principal boundary part of \(\mathcal V_\kappa\) is
\(\Lambda_{+,\kappa}\). Its remaining term in (5) is smoothing on
\(\Gamma_+\), since both wall-to-wall steps cross a positive gap.
Also \(\Lambda_{+,\kappa}-J:X\to Y\) is compact, as established in
fact 2abf707933a28273 by cancellation of the principal singularity.
Consequently
\[
 V_\kappa=I+\text{compact},\qquad
 A_\kappa=I+\text{compact self-adjoint},                         \tag{7}
\]
and all these families are \(C^1\) in norm.

Apply Green's identity to \(u=\mathcal L_\kappa a\) in the complete
shell and in \(G_+\) truncated by a large sphere. The inner boundary
term is zero because \(u=0\) there. The outer interface terms combine
using the full jump \(-a\). The imaginary part of the volume integrals
is zero, giving
\[
 \operatorname{Im}[\mathcal V_\kappa a,a]
 =\lim_{R\to\infty}\operatorname{Im}
      \int_{|x|=R}\partial_Ru\,\overline u\,dS
 =\frac{\kappa}{16\pi^2}\|Z_\kappa a\|_{L^2}^2.
\]
This extends from smooth densities to \(X\) by the potential bounds.
Polarization gives the operator identity
\[
 W_\kappa=\gamma_\kappa Z_\kappa^*Z_\kappa\ge0,
 \qquad \gamma_\kappa=\frac{\kappa}{16\pi^2}=\frac{c_\kappa}{2}.
                                                               \tag{8}
\]
The inner correction in (5), and all its cross terms, are present in
this energy calculation and in \(Z_\kappa\).

For any \(\kappa>0\), let
\[
 E_\kappa=\{e\in H^1_0(\Omega):(\Delta+\kappa^2)e=0\},\qquad
 N_\kappa=\{\partial_{\nu_+}e:e\in E_\kappa\}\subset X.
\]
We claim
\[
 \ker V_\kappa=\ker V_\kappa^*=\ker W_\kappa
            =\ker Z_\kappa=N_\kappa,                           \tag{9}
\]
and \(\mathcal L_\kappa:N_\kappa\to E_\kappa\) is inverse to the
outer normal-trace map.

First, if \(Z_\kappa a=0\), exterior Rellich uniqueness on the complete
connected \(G_+\) makes \(\mathcal L_\kappa a=0\) there. Its shell
restriction is therefore an element \(e\in E_\kappa\). The jump in
(5) gives \(a=\partial_{\nu_+}e\). Conversely, extend any
\(e\in E_\kappa\) by zero from the shell into \(G_+\). On \(G_-\)
the extension has distributional equation
\((\Delta+\kappa^2)e=-\partial_{\nu_+}e\,\delta_{\Gamma_+}\), zero
inner Dirichlet value, and outgoing behavior. Subtracting
\(\mathcal L_\kappa(\partial_{\nu_+}e)\) removes that source and
the normal jump. The difference is a homogeneous outgoing solution
on the whole \(G_-\) with zero inner boundary, hence is zero by
exterior uniqueness. This also shows that a zero outer conormal
forces \(e=0\); it does not require a topological simplification of
the shell. These arguments prove the inverse assertion and the
identities involving \(Z_\kappa\). Identity (8) identifies \(\ker W\).
If \(V_\kappa a=0\), outgoing Dirichlet uniqueness outside \(D_+\)
gives the same conclusion. Finally, if \(V_\kappa^*a=0\), its
quadratic form has imaginary part \(-(W_\kappa a,a)_X\), so
\(W_\kappa a=0\), then \(V_\kappa a=0\). The reverse inclusion
follows from \(V=A+iW\) and the already established kernels.
This proves (9).

Write \(N=N_{k_0}\). Then \(\dim N=m\). The shell Dirichlet
frequencies are locally isolated. To recall why no geometric spectral
assumption is hidden here, the form
\(\int_\Omega(\nabla u\cdot\nabla\overline v+u\overline v)\)
on \(H^1_0(\Omega)\) gives a bounded self-adjoint positive resolvent
\((-\Delta_D+1)^{-1}:L^2(\Omega)\to H^1_0(\Omega)\).
The inclusion into \(L^2(\Omega)\) is compact: extend functions by
zero to a fixed containing ball, bound their Fourier tail outside
\(|\xi|\le R\) by \(R^{-2}\|\nabla u\|_2^2\), and approximate by
the low-frequency restriction operator, whose kernel between the
two bounded sets is square integrable and hence compact.
The resolvent is consequently compact on \(L^2\), so its nonzero
eigenvalues are isolated with finite multiplicity. Its eigenvalue
\((1+k_0^2)^{-1}\) corresponds exactly to \(E\). Choose a punctured
interval about \(k_0\) containing no other shell Dirichlet frequency.
On this punctured interval \(W_\kappa\) is positive definite as a quadratic form
(not bounded below), and \(V_\kappa\) is invertible: it is Fredholm
of index zero by (7) and has zero kernel by (9). No condition on the
interior spectra of \(D_-\) or \(D_+\) was imposed.

## 3. Exact FF4 correspondence with the specified relative operator

Define the actual distorted trace and its Hilbert version by
\[
 h_\kappa g=U_-(\kappa;g)|_{\Gamma_+},\qquad
 \mathscr H_\kappa=J^{-1}h_\kappa:L^2(\mathbb S^2)\to X.
                                                               \tag{10}
\]
This symbol includes the inner obstacle's complete response; it is
not the free Herglotz map. Also define the actual outer-obstacle
total conormal
\[
 Q_\kappa g=\partial_{\nu_+}U_+(\kappa;g)|_{\Gamma_+}\in X.
                                                               \tag{11}
\]
Both maps are bounded, and have the required local frequency
dependence by Section 1.

For each \(g\), define a field on \(G_-\) by \(U_-(\kappa;g)\)
in \(\Omega\), and \(U_-(\kappa;g)-U_+(\kappa;g)\) in \(G_+\).
It is continuous on \(\Gamma_+\), has exterior-minus-shell normal
jump \(-Q_\kappa g\), is zero on the inner wall, and is outgoing
at infinity because the two incident fields cancel there. The same
uniqueness argument used for (9) therefore proves the exact identities
\[
 \begin{split}
 U_-(\kappa;g)|_\Omega&=\mathcal L_\kappa Q_\kappa g|_\Omega,\\
 V_\kappa Q_\kappa&=\mathscr H_\kappa,\\
 F_-(\kappa)-F_+(\kappa)&=Z_\kappa Q_\kappa.
 \end{split}                                                   \tag{12}
\]
In particular, the density in this construction is the actual
conormal (11), not a freely assigned approximation to one.

We next derive the angular adjoint correction, including its constant.
For smooth \(g\), the free Herglotz expansion is
\[
 H_\kappa g(R\theta)=\frac{2\pi}{i\kappa R}
     \bigl(e^{i\kappa R}g(\theta)-e^{-i\kappa R}g(-\theta)\bigr)
       +O(R^{-2}).                                             \tag{13}
\]
One can obtain (13) directly: write the sphere integral as
\(\int_{-1}^1e^{i\kappa Rt}a_\theta(t)dt\), where \(a_\theta\)
is the azimuthal integral of \(g\) and
\(a_\theta(\pm1)=2\pi g(\pm\theta)\). Its smoothness at the poles
follows by averaging the Taylor expansion in tangent coordinates;
odd powers integrate to zero. Two integrations by parts give (13),
and one further integration gives the corresponding radial derivative
remainder. Uniformity in \(\theta\) follows from compactness of the
sphere and finitely many derivatives of \(g\).
Thus the outgoing coefficient of \(U_-(\kappa;g)\), when written
as \(e^{i\kappa R}/R\) times that coefficient, is
\(2\pi S_-(\kappa)g/(i\kappa)\).

Apply the sesquilinear second Green identity to
\(u=\mathcal L_\kappa a\) and \(U_-(\kappa;g)\) in truncated
\(G_-\), retaining the interface source \(-a\). The inner term
vanishes. The outer sphere term is
\[
 \lim_{R\to\infty}\int_{|x|=R}
   (\partial_Ru\,\overline{U_-}-u\,\partial_R\overline{U_-})dS
   =-(Z_\kappa a,S_-(\kappa)g)_{L^2}.                          \tag{14}
\]
Indeed the outgoing-outgoing pairing has coefficient
\(2i\kappa(1/(4\pi))\overline{2\pi/(i\kappa)}=-1\), and the
incoming term cancels. The source side is
\(-\int_{\Gamma_+}a\overline{h_\kappa g}\).
Conjugating their equality and using (4) gives
\[
 (\mathscr H_\kappa g,a)_X
    =(S_-(\kappa)g,Z_\kappa a)_{L^2}.
\]
Smooth angular densities and smooth boundary densities are dense in
their stated spaces, so boundedness extends the identity to all of them.
Unitarity now gives
\[
 Z_\kappa=S_-(\kappa)\mathscr H_\kappa^*,\qquad
 W_\kappa=\frac{c_\kappa}{2}
                  \mathscr H_\kappa\mathscr H_\kappa^*.
                                                               \tag{15}
\]
This derivation uses the actual outgoing inner response, and avoids
substituting an incoming conormal for (11).

For \(\kappa\ne k_0\) in the isolated interval, (12) yields
\(Q_\kappa=V_\kappa^{-1}\mathscr H_\kappa\). Define
\[
 \mathcal F_\kappa
   =S_-(\kappa)^*(F_+(\kappa)-F_-(\kappa))
   =-\mathscr H_\kappa^*V_\kappa^{-1}\mathscr H_\kappa.
                                                               \tag{16}
\]
Then, for exactly the relative operator in the question,
\[
 R(\kappa)^*=S_-(\kappa)^*S_+(\kappa)
                 =I+ic_\kappa\mathcal F_\kappa.                 \tag{17}
\]
The use of \(R^*\) is harmless only because (17) will be converted
back explicitly: a unitary eigenvalue for \(R^*\) is conjugated for
\(R\), on the same angular eigenvector.

## 4. Full-kernel crossing and a fixed radiation shift

Let \(P:X\to N\) be the orthogonal projection for (4), and put
\(P^\perp=I-P\). For \(a\in N\), write
\(e_a=\mathcal L_{k_0}a|_\Omega\). By (9), this is an isomorphism
\(N\to E\). Differentiating (5) with fixed density gives a field
\(u'_a=\partial_\kappa\mathcal L_\kappa a|_{k_0}\), zero on
\(\Gamma_-\), satisfying
\[
 (\Delta+k_0^2)u'_a=-2k_0e_a\quad\text{in }\Omega.
\]
For any \(b\in N\), second Green identity against \(e_b\), zero
on both walls, gives
\[
 -2k_0\int_\Omega e_a\overline{e_b}
   =-\int_{\Gamma_+}(\mathcal V'_{k_0}a)\overline b.
\]
The inner term is zero because \(u'_a=0\) there. Consequently
\[
 (V'_{k_0}a,b)_X=2k_0(e_a,e_b)_{L^2(\Omega)}.                  \tag{18}
\]
In particular the compression in (18) is self-adjoint positive
definite on all of \(N\). Also \(Z_{k_0}P=0\), so (8) and
the \(C^1\) dependence of \(Z\) give
\[
 \|W_\kappa^{1/2}P\|\le C|\kappa-k_0|.                        \tag{19}
\]
This is a radiation estimate on a fixed finite-dimensional kernel,
not an angular inverse estimate. The square of its left side is
\(\|P W_\kappa P\|\le\gamma_\kappa\|Z_\kappa P\|^2\).

There exists a finite real number \(t>0\) such that
\[
 K_0:=A_{k_0}+tW_{k_0}\quad\text{satisfies}\quad
 K_0P=0,\qquad (K_0b,b)_X\ge a_0\|b\|_X^2
                         \quad(b\in N^\perp)                  \tag{20}
\]
for some \(a_0>0\). Here is a proof accounting for every finite bad
direction. Write \(A_{k_0}=I+C_0\) with compact self-adjoint
\(C_0\). If no nonnegative integer \(t\) gave the lower bound
\(1/2\) on \(N^\perp\), there would be unit vectors
\(b_n\in N^\perp\) with
\((A_{k_0}b_n,b_n)+n(W_{k_0}b_n,b_n)<1/2\).
Boundedness below of \(A_{k_0}\) gives
\((W_{k_0}b_n,b_n)\to0\). A weakly convergent subsequence has limit
\(b\in N^\perp\), and \(W_{k_0}^{1/2}b=0\); (9) gives \(b=0\).
Compactness of \(C_0\) then implies
\((A_{k_0}b_n,b_n)=1+o(1)\), a contradiction. Increasing the
resulting integer if necessary gives \(t>0\), and (9) implies
\(K_0P=0\). This proves (20). No subspace has been removed.

Keep this one \(t\) fixed and write
\[
 K_\kappa=A_\kappa+tW_\kappa,
 \qquad \delta=\kappa-k_0.
\]
In the fixed decomposition \(X=N\oplus N^\perp\), write its full
block matrix as
\[
 K_\kappa=\begin{pmatrix}a_\kappa&b_\kappa^*\\
                              b_\kappa&d_\kappa\end{pmatrix}.
\]
All blocks, including \(b_\kappa\), are retained. Equations
(18)–(20) and \(C^1\) norm dependence imply
\[
 a_\kappa=\delta D+o(|\delta|),\quad
 b_\kappa=O(|\delta|),\quad d_\kappa\ge(a_0/2)I,\qquad
 (Da,b)_X=2k_0(e_a,e_b)_{L^2(\Omega)}.                          \tag{21}
\]
In (21), the compression of \(W'_{k_0}\) to \(N\) is zero by
(19), so the shift does not change \(D\). The operator \(D\) is
positive definite on this finite-dimensional space. Its full Schur
complement therefore satisfies
\[
 \Sigma_\kappa=a_\kappa-b_\kappa^*d_\kappa^{-1}b_\kappa
                   =\delta D+o(|\delta|).                     \tag{22}
\]
For all sufficiently small \(\delta<0\), \(\Sigma_\kappa\) is
negative definite, and \(\|\Sigma_\kappa^{-1}\|\le C/|\delta|\).
Block triangular congruence with
\(\operatorname{diag}(\Sigma_\kappa,d_\kappa)\) proves that
\(K_\kappa\) is invertible and has exactly \(m\) negative
directions. In particular, no extra resonance or negative complement
mode is being discarded.

## 5. Selection of m actual channels and a uniform phase endpoint

For these \(\kappa<k_0\), let
\[
 M_\kappa=W_\kappa^{1/2}K_\kappa^{-1}W_\kappa^{1/2}:X\to X.
                                                               \tag{23}
\]
It is compact and self-adjoint. Since \(\ker W_\kappa=0\),
\(W_\kappa^{1/2}\) is injective with dense range. Thus its
congruence in (23) preserves the finite negative index \(m\):
a negative subspace for \(M\) maps injectively to one for
\(K^{-1}\), and any basis of a finite negative subspace for
\(K^{-1}\) can be approximated by vectors in the dense range of
\(W^{1/2}\). The finite negative Gram matrix remains negative
under sufficiently close approximations. Hence \(M_\kappa\) has
exactly \(m\) negative eigenvalues, counted with multiplicity.
One may obtain this last assertion directly by successive minimization
of the Rayleigh quotient of a compact self-adjoint operator: a
strictly negative infimum is attained by weak compactness and compact
operator convergence; the minimizer is an eigenvector; restriction to
its orthogonal complement repeats the construction until the negative
index is exhausted. This also covers repeated eigenvalues.

We need the location of these eigenvalues, not just their number.
Let \(L_\kappa:N\to X\) be the graph map
\[
 L_\kappa a=a-d_\kappa^{-1}b_\kappa a.
\]
Exact block inversion gives
\[
 K_\kappa^{-1}
 =L_\kappa\Sigma_\kappa^{-1}L_\kappa^*
       +P^\perp d_\kappa^{-1}P^\perp.                          \tag{24}
\]
Here the last expression uses the natural inclusion and projection
of \(N^\perp\). Equations (19) and (21) give
\(\|W_\kappa^{1/2}L_\kappa\|\le C|\delta|\).
The first term of (24), after the congruence in (23), is nonpositive
with norm at most \(C|\delta|\). The other term is nonnegative.
Therefore each negative eigenvalue \(\mu_{\kappa,l}\) of
\(M_\kappa\) satisfies
\[
 -C|\delta|\le\mu_{\kappa,l}<0,
 \qquad \tau_{\kappa,l}:=\mu_{\kappa,l}^{-1}
                        \longrightarrow-\infty               \tag{25}
\]
uniformly over \(l=1,\ldots,m\).

Choose orthonormal eigenvectors \(y_{\kappa,l}\in X\) for these
negative eigenvalues, and set
\[
 a_{\kappa,l}
     =K_\kappa^{-1}W_\kappa^{1/2}y_{\kappa,l}.
\]
They are nonzero and satisfy
\[
 W_\kappa^{1/2}a_{\kappa,l}=\mu_{\kappa,l}y_{\kappa,l},\qquad
 K_\kappa a_{\kappa,l}
           =\tau_{\kappa,l}W_\kappa a_{\kappa,l}.              \tag{26}
\]
Since \(V_\kappa=K_\kappa+(i-t)W_\kappa\), put
\[
 \zeta_{\kappa,l}
    =-\frac{2}{c_\kappa(\tau_{\kappa,l}-t+i)},\qquad
 \widehat g_{\kappa,l}
    =-\zeta_{\kappa,l}^{-1}
                     \mathscr H_\kappa^*a_{\kappa,l}.          \tag{27}
\]
These angular vectors are nonzero: by (15), their vanishing would
give \(W_\kappa a_{\kappa,l}=0\). Using (15), (26), and (27)
without dropping any factor gives
\[
 Q_\kappa\widehat g_{\kappa,l}=a_{\kappa,l},\qquad
 \mathcal F_\kappa\widehat g_{\kappa,l}
                     =\zeta_{\kappa,l}\widehat g_{\kappa,l}.
                                                               \tag{28}
\]
For the first equality,
\(\mathscr H\mathscr H^*a=(2/c)Wa\) and
\(V^{-1}Wa=(\tau-t+i)^{-1}a\), so its scalar multiplier is
\(-\zeta^{-1}(2/c)/(\tau-t+i)=1\). The second equality is
\(-\mathscr H^*Q\widehat g=-\mathscr H^*a
 =\zeta\widehat g\).

Equations (17) and (28) show that these are actual relative
eigenvectors. Their eigenvalues for \(R\), rather than \(R^*\), are
\[
 \lambda_{\kappa,l}
 =\frac{\tau_{\kappa,l}-t+i}{\tau_{\kappa,l}-t-i}\ne1.
                                                               \tag{29}
\]
All \(\tau\) in (29) are real. Formula (25) gives the bound (P1).
Moreover (26) gives
\[
 (W_\kappa a_{\kappa,l},a_{\kappa,j})_X
     =\mu_{\kappa,l}\mu_{\kappa,j}\delta_{lj}.
\]
By (15), the vectors \(\mathscr H_\kappa^*a_{\kappa,l}\), hence
the vectors in (27), are mutually orthogonal in angular \(L^2\).
Their normalization produces \(m\) orthonormal actual eigenvectors
\(v_{\kappa,l}\), including in the case of multiple eigenvalues.
Equations (28) show that their actual conormal images span
\[
 Z^{\rm src}_\kappa
        :=\operatorname{span}\{a_{\kappa,1},\ldots,a_{\kappa,m}\}
        =Q_\kappa\operatorname{span}\{v_{\kappa,1},\ldots,v_{\kappa,m}\}.
                                                               \tag{30}
\]
This is an \(m\)-dimensional source subspace. We have not substituted
arbitrary approximate kernel vectors for angular eigenchannels.

## 6. The entire source space approaches the entire shell kernel

For any nonzero \(a=\sum_l z_l a_{\kappa,l}\), (26) gives
\[
 (K_\kappa a,a)_X=\sum_l\mu_{\kappa,l}|z_l|^2<0.               \tag{31}
\]
Combining (20), norm differentiability, and (31) gives the estimate
valid for every vector in the space (30):
\[
 a_0\|P^\perp a\|_X^2
  \le(K_0a,a)_X
  \le\|K_0-K_\kappa\|\|a\|_X^2
  \le C|\delta|\|a\|_X^2.                                    \tag{32}
\]
For sufficiently small \(|\delta|\), the projection
\(P:Z^{\rm src}_\kappa\to N\) is injective, because (32) with
\(Pa=0\) would force \(a=0\). Its domain and codomain both have
dimension \(m\), so it is onto. The inverse
\(T_\kappa=(P|_{Z^{\rm src}_\kappa})^{-1}:N\to Z^{\rm src}_\kappa\)
satisfies
\[
 PT_\kappa=I_N,\qquad
 \|T_\kappa a-a\|_X\le C\sqrt{|\delta|}\|a\|_X\quad(a\in N).
                                                               \tag{33}
\]
To see the uniform bound explicitly, (32) gives
\(\|Pa\|^2\ge(1-C|\delta|)\|a\|^2\) on the source space;
thus \(\|T_\kappa\|\le(1-C|\delta|)^{-1/2}\), and (32) applied
to \(T_\kappa a\) gives (33).

This is the full-rank step that a count or separate nonzero subsequential
limits would not supply. It controls all combinations simultaneously,
without requiring the normalized individual source limits to be
distinct or to have fixed labels.

Fix the arbitrary basis \((e_j)\) from the statement and put
\(a_j=r_{e_j}\in N\). By (9), \((a_j)\) is a basis of \(N\).
Let the matrix \(B_\kappa\in\mathbb C^{m\times m}\) be defined by
\[
 P Q_\kappa v_{\kappa,l}
       =\sum_{j=1}^m B_\kappa(j,l)a_j.                          \tag{34}
\]
The actual source map in (30) is an isomorphism on the selected
angular span, and \(P\) is an isomorphism on its image. Hence
\(B_\kappa\) is invertible. Define the matrix requested in P by
\[
 C_\kappa=B_\kappa^{-1},\qquad
 g_{\kappa,j}=\sum_l C_\kappa(l,j)v_{\kappa,l}.                 \tag{35}
\]
It follows exactly, not asymptotically, that
\[
 Q_\kappa g_{\kappa,j}=T_\kappa a_j.
                                                               \tag{36}
\]
There is no estimate on \(B_\kappa^{-1}\) in angular coordinates;
none is needed. By (12), (33), and the uniform boundedness and norm
continuity of the physical layer (5),
\[
 \begin{split}
 U_-(\kappa;g_{\kappa,j})|_\Omega
    &=\mathcal L_\kappa T_\kappa a_j|_\Omega,\\
 \|\mathcal L_\kappa T_\kappa a_j
           -\mathcal L_{k_0}a_j\|_{H^1(\Omega)}
    &\le C\|T_\kappa a_j-a_j\|_X
             +C|\delta|\|a_j\|_X\\
    &\le C\sqrt{|\delta|}\|a_j\|_X.
 \end{split}                                                   \tag{37}
\]
Equation (9) identifies \(\mathcal L_{k_0}a_j=e_j\), proving (P2).
Equation (36) proves (P4). This uses one common set of \(m\)
eigenchannels for the entire preassigned basis.

## 7. Both complete trace and conormal limits, and scope

Let \(w_{\kappa,j}=U_-(\kappa;g_{\kappa,j})-e_j\) on the full
shell. It obeys
\[
 \Delta w_{\kappa,j}
 =-\kappa^2 w_{\kappa,j}+(k_0^2-\kappa^2)e_j.
                                                               \tag{38}
\]
Thus (37) gives convergence of both \(w_{\kappa,j}\) in \(H^1\)
and \(\Delta w_{\kappa,j}\) in \(L^2\), with error bounded by
\(C\sqrt{|\delta|}\). The full trace theorem gives (P3)'s Dirichlet
assertions. For the normal traces, if \(f\in H^{1/2}(\partial\Omega)\)
and \(Lf\in H^1(\Omega)\) is a bounded trace lift, weak Green's
formula gives
\[
 \langle\partial_{\nu_\Omega}w,f\rangle
   =\int_\Omega(\nabla w\cdot\nabla\overline{Lf}
                       +\Delta w\,\overline{Lf})\,dx,
 \quad
 \|\partial_{\nu_\Omega}w\|_{H^{-1/2}}
       \le C(\|w\|_{H^1}+\|\Delta w\|_{L^2}).                 \tag{39}
\]
The value is independent of the lift by the weak equation. The trace
space on the disjoint smooth walls is the direct sum of the two
wall spaces. Restricting (39) to each component, and using
\(\nu_\Omega=-\nu_-\) on the inner wall, proves precisely the two
conormal limits in (P3). Every finite-frequency inner trace is zero
by the actual definition of \(U_-\), also by (5).

For any fixed \(e=\sum_j b_j e_j\), linearity applied to (35) and
(37) proves convergence to that particular \(e\) in the same full
shell and boundary spaces. This pays the quantifier “every element
of the full E,” rather than selecting one nonzero limit.

Only the shell Dirichlet isolation was used to choose the punctured
interval. The background layer and the two actual scattering problems
stay defined at resonances of either material interior. Their exterior
combined equations, all inner correction terms in (5), the entire
finite-dimensional kernel, and the full Schur complement (22) were
retained. The fixed radiation shift selects a genuine spectral part
of the original relative operator through (27)–(29); it does not
alter that operator or remove a bad space from the physical problem.

This proves the theorem. It establishes no bound for
\(\|g_{\kappa,j}\|_{H^{-s}(\mathbb S^2)}\) at any fixed finite
\(s\), and no prescribed angular distributional limit. It does
not identify the entire spectral projection of \(R(\kappa)\)
near \(1\) with the selected \(m\)-dimensional family. No
exclusion of a pair with equal data for one coefficient-one
plane wave is deduced.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T142120Z_1c9c33944301/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, verify its cited sources, and write the verdict to the specified JSON file.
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
/bin/bash -lc "rg --files -g AGENTS.md -g GUIDANCE.md -g '2abf707933a28273.md' -g glossary.json . .. /home/ddd/src/Pharos/agents/skills/verify" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md
../delivery/inputs/materials/pharos_reference/AGENTS.md
../delivery/inputs/AGENTS.md
../delivery/inputs/expert_guidance/GUIDANCE.md
../delivery/integrity/fact_snapshots/2abf707933a28273.md
../delivery/inputs/materials/research_archive/AGENTS.md
../materials/history-preservation-20261021/archive/AGENTS.md
../materials/pharos_reference/AGENTS.md
../fact_graph/facts/2abf707933a28273.md
../materials/research_archive/AGENTS.md
../stages/20261014T075449Z/authors/N/round06/source_evidence/2abf707933a28273.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/C/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/R/AGENTS.md
../stages/20261014T075449Z/independent/main_trace_01/source_snapshot/2abf707933a28273.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/generation/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/P/AGENTS.md
../stages/20261010T193451Z/expert_guidance/GUIDANCE.md
../stages/20261010T193451Z/inputs/baseline/AGENTS.md
../stages/20261011T061631Z/baseline/live-before/AGENTS.md
../stages/20261011T061631Z/baseline/live-before/expert_guidance/GUIDANCE.md
../stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/AGENTS.md
../stages/20261010T193451Z/inputs/baseline/integrity/fact_snapshots/2abf707933a28273.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/AGENTS.md
../stages/20261011T061631Z/materials/sources/c8e79d4e46d93c814fbce8b37550f164173d2707/research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/integrity/fact_snapshots/2abf707933a28273.md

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

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
exec
/bin/bash -lc "rg -n '"'^(##|###)|Appendix|2'"\\.27|2\\.28|2\\.15|2\\.21|2\\.31|A\\.24|A\\.27|A\\.29' ../fact_graph/facts/2abf707933a28273.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
7:external_refs: [{"key": "AG2020-published", "authors": ["Annalena Albicker", "Roland Griesmaier"], "title": "Monotonicity in inverse obstacle scattering on unbounded domains", "year": 2020, "doi": "10.1088/1361-6420/ab98a3", "cited_for": "Lemma 2.1; (2.4)-(2.5) and scattering unitarity; Theorem 3.2(a,b,d,e); (3.5); separated-boundary transfer mechanism in Theorem 5.3(a). No Theorem 3.2(c) or Theorem 5.5 nonresonance substitution.", "grounding": "Task-specified exact published primary text; compared with task-specified March 2020 preprint. DOI web access failed; local original available.", "inspected_locations": "Published pp.3-7, 8, 12-15; source audit file records exact meanings and applicability.", "journal": "Inverse Problems 36, 085014", "local_pdf": "literature/papers/Albicker_Griesmaier_2020_published.pdf", "version": "Published version, 20 August 2020"}, {"key": "XXZ2017v1", "authors": ["Xiaoxu Xu", "Bo Zhang", "Haiwen Zhang"], "title": "Uniqueness in inverse scattering problems with phaseless far-field data at a fixed frequency", "arxiv": "1709.07878v1", "year": 2017, "cited_for": "Normalization and retained-kernel comparison: Lemmas 3.1,3.3(a),3.4(1,2),3.5, Theorem 3.7, Lemma 3.8(a), Theorem 3.9; reciprocity formula immediately before (4.8) for the supplementary opposite-row identity.", "grounding": "search_arxiv_theorems complete-statement query returned this paper; exact numbering checked in original. Current arXiv abstract page lists only v1.", "inspected_locations": "Section 3 printed pp.6-13 and reciprocity on p.14.", "local_pdf": "literature/papers/1709.07878v1.pdf"}, {"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorems 2.10, 2.15(s=0), 2.21 and 2.31 for exterior existence, bounded DtN and local H1 continuity; Lemmas 2.5–2.8 and proof of 2.4 for outgoing uniqueness and interior continuation; Appendix A.4 pp.279–281 trace/right inverse/duality/normal trace; compact embedding in proof of 2.27 p.126.", "grounding": "Complete-statement search_arxiv_theorems query for exterior DtN returned unrelated statements; exact published author source found through shared source audit and read directly. No arXiv identifier asserted.", "inspected_locations": "Printed pp.104–106,109–110,116–117,126–129,279–281 of the archived original, and displayed proofs/referrals; no claim to have read cited McLean/Costabel/Colton–Kress proofs.", "journal": "Acta Numerica 21, 89–305", "local_pdf": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf", "url": "https://people.bath.ac.uk/eas25/acta_numerica_final.pdf"}, {"key": "Hunter-PDE-Ch4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4: Elliptic PDEs", "cited_for": "Theorems 4.30–4.31, printed pp.114–116: zero-Dirichlet boundary H^(m+2) regularity with H^m forcing and retained L2 term; only the ancillary higher-boundary-norm assertion in proof §9. Interior and point estimates are derived in the addendum.", "grounding": "Primary mathematical theorem search for trace/regularity returned nonmatching papers; followed existing primary-source audit and read exact author original. No arXiv identifier or publication year is invented.", "inspected_locations": "Original author-hosted Chapter 4, Theorems 4.27–4.28 and proof pp.112–114, lower-order boundary proof and Theorem4.31 p.116, read through PDF reader. No local full-PDF archive or independently read deeper textbook proof is claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf"}]
10:## statement
91:## Proposition
184:## proof
185:### 1. Precise exterior-scattering inputs and their applicability
235:and Spence, Acta Numerica 21 (2012), Theorems 2.15, 2.21 and 2.31
247:### 2. The two-obstacle factorization is a direct identity
271:### 3. Unitarity repairs the adjoint column, with an explicit correction
320:### 4. An actual finite-dimensional exception, with the correct projection
346:### 5. A bounded volume-source representation of T
381:### 6. The exact source-approximation criterion and the mass normalization
429:### 7. Matching forces the strict-coercivity obstruction
469:### 8. The nonnegative angular space permits approximation but keeps the kernel
497:### 9. Continuity of the quantities actually used; scoped source consequence
524:## Coverage and the remaining N arrow
546:## Inspected scattering-source register and scope audit
548:## Load-bearing source register
664:## Standard analytic steps and what is actually derived
694:## Narrow logical test of the bare adjoint inference
727:## A. Exact additional primary source and exterior continuity
753:   forward to Corollary 2.28; that corollary and the proof of Theorem 2.27
756:2. Theorem 2.31, printed p.129, gives a bounded exterior Dirichlet-to-Neumann
759:   combined-potential invertibility from Theorem 2.27, not invertibility
762:3. Theorem 2.21 and equation (2.48), printed p.117, give
765:   condition. Theorem 2.15, printed p.110, at s=0 states the bounded maps
783:   follows from the Sobolev compact embedding explicitly recalled in CWGLS Theorem 2.27's proof, p.126,
805:## B. Trace, duality, weak normal traces, and local regularity
807:CWGLS Appendix A.4, printed p.279, equation (A.24) and the paragraphs
817:CWGLS Appendix A.4, printed pp.280–281, (A.27)–(A.29): if u∈H¹(O)
870:## C. Hilbert-space foundations actually used
915:## D. Smooth distributions and scope of the imports
948:## intuition

web search: 
exec
/bin/bash -lc "sed -n '727,869p' ../fact_graph/facts/2abf707933a28273.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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


web search: Chandler-Wilde Graham Langdon Spence 2012 Theorem 2.27 Corollary 2.28 combined potential operator 1/2 I D S invertible H 1/2 Lipschitz exterior Dirichlet Re eta ...
codex
The cited predecessor covers the exterior-scattering inputs used here, without assuming interior nonresonance. I’m checking the additional frequency-dependence argument and the exact combined-field theorem in the primary paper.
web search: 
web search: 'Theorem 2.27.'
web search: 
web search: 
codex
The background-layer identities and FF4 constants check out, including the conversion from eigenvectors of \(R(\kappa)^*\) to those of \(R(\kappa)\). I’m now checking whether the selected channels span sources that approximate every shell eigenfunction with the claimed bounds.
web search: 
web search: 'A.3.'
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
The source-space argument checks out: projection onto the full shell kernel is invertible, giving the claimed \(H^1\) and boundary estimates for any prescribed basis. The primary-source citations also match. I found no errors, gaps, or prohibition violations and am writing a `correct` verdict.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T142120Z_1c9c33944301/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T142120Z_1c9c33944301/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T142120Z_1c9c33944301/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..88a4cf9f859947d29cab06494cf8151bd9833161
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T142120Z_1c9c33944301/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and Sections 1–7 in textual order using text-only reasoning. The statement supplies the necessary hypotheses and notation. Fact 2abf707933a28273 supports the imported exterior-scattering, imaginary-frequency Riesz-map, compactness, and uniqueness inputs; its statement introduces no prohibited conditional narrowing. After nonmatching arXiv theorem searches, the cited combined-field invertibility and representation, potential mappings, and weak trace results were confirmed in CWGLS12, Theorems 2.27 and 2.15, Corollary 2.28(i), and Appendix A.3. Their hypotheses fit the present geometry and require no interior nonresonance. The appendix correction is accurate. Source: [CWGLS12 published author copy](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf).\n\nSection 1's cutoff-kernel estimates justify operator-norm frequency differentiability and the stated Taylor remainders. Sections 2–3 correctly retain the complete inner response, establish the background-layer kernel and radiation identities, and derive the FF4 adjoint correspondence with the specified relative operator, including conjugation from R* to R. Section 4 proves a positive crossing on the entire shell kernel; the fixed radiation shift and full Schur complement control the complement and give exactly m negative directions below k0.\n\nSection 5 transfers these directions to exactly m negative eigenvalues of the compact auxiliary operator, bounds their magnitudes by O(k0-kappa), and constructs mutually orthogonal actual angular eigenchannels with eigenvalues different from 1. Section 6 proves that their full source space projects isomorphically onto the entire shell kernel with O(sqrt(k0-kappa)) error, yielding the invertible coefficient matrix and approximation of any prescribed basis. Section 7 correctly obtains both complete-wall trace and conormal limits from H1 convergence and Laplacian control; the actual outer-obstacle conormal converges through the exact source identity. The estimates, sequence quantifiers, and stated limitations all follow. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T142120Z_1c9c33944301/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T142120Z_1c9c33944301/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..88a4cf9f859947d29cab06494cf8151bd9833161
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T142120Z_1c9c33944301/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and Sections 1–7 in textual order using text-only reasoning. The statement supplies the necessary hypotheses and notation. Fact 2abf707933a28273 supports the imported exterior-scattering, imaginary-frequency Riesz-map, compactness, and uniqueness inputs; its statement introduces no prohibited conditional narrowing. After nonmatching arXiv theorem searches, the cited combined-field invertibility and representation, potential mappings, and weak trace results were confirmed in CWGLS12, Theorems 2.27 and 2.15, Corollary 2.28(i), and Appendix A.3. Their hypotheses fit the present geometry and require no interior nonresonance. The appendix correction is accurate. Source: [CWGLS12 published author copy](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf).\n\nSection 1's cutoff-kernel estimates justify operator-norm frequency differentiability and the stated Taylor remainders. Sections 2–3 correctly retain the complete inner response, establish the background-layer kernel and radiation identities, and derive the FF4 adjoint correspondence with the specified relative operator, including conjugation from R* to R. Section 4 proves a positive crossing on the entire shell kernel; the fixed radiation shift and full Schur complement control the complement and give exactly m negative directions below k0.\n\nSection 5 transfers these directions to exactly m negative eigenvalues of the compact auxiliary operator, bounds their magnitudes by O(k0-kappa), and constructs mutually orthogonal actual angular eigenchannels with eigenvalues different from 1. Section 6 proves that their full source space projects isomorphically onto the entire shell kernel with O(sqrt(k0-kappa)) error, yielding the invertible coefficient matrix and approximation of any prescribed basis. Section 7 correctly obtains both complete-wall trace and conormal limits from H1 convergence and Laplacian control; the actual outer-obstacle conormal converges through the exact source identity. The estimates, sequence quantifiers, and stated limitations all follow. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T142120Z_1c9c33944301/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the statement and Sections 1–7 in textual order using text-only reasoning. The statement supplies the necessary hypotheses and notation. Fact 2abf707933a28273 supports the imported exterior-scattering, imaginary-frequency Riesz-map, compactness, and uniqueness inputs; its statement introduces no prohibited conditional narrowing. After nonmatching arXiv theorem searches, the cited combined-field invertibility and representation, potential mappings, and weak trace results were confirmed in CWGLS12, Theorems 2.27 and 2.15, Corollary 2.28(i), and Appendix A.3. Their hypotheses fit the present geometry and require no interior nonresonance. The appendix correction is accurate. Source: [CWGLS12 published author copy](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf).\n\nSection 1's cutoff-kernel estimates justify operator-norm frequency differentiability and the stated Taylor remainders. Sections 2–3 correctly retain the complete inner response, establish the background-layer kernel and radiation identities, and derive the FF4 adjoint correspondence with the specified relative operator, including conjugation from R* to R. Section 4 proves a positive crossing on the entire shell kernel; the fixed radiation shift and full Schur complement control the complement and give exactly m negative directions below k0.\n\nSection 5 transfers these directions to exactly m negative eigenvalues of the compact auxiliary operator, bounds their magnitudes by O(k0-kappa), and constructs mutually orthogonal actual angular eigenchannels with eigenvalues different from 1. Section 6 proves that their full source space projects isomorphically onto the entire shell kernel with O(sqrt(k0-kappa)) error, yielding the invertible coefficient matrix and approximation of any prescribed basis. Section 7 correctly obtains both complete-wall trace and conormal limits from H1 convergence and Laplacian control; the actual outer-obstacle conormal converges through the exact source identity. The estimates, sequence quantifiers, and stated limitations all follow. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T142120Z_1c9c33944301/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T142120Z_1c9c33944301/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..88a4cf9f859947d29cab06494cf8151bd9833161
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T142120Z_1c9c33944301/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and Sections 1–7 in textual order using text-only reasoning. The statement supplies the necessary hypotheses and notation. Fact 2abf707933a28273 supports the imported exterior-scattering, imaginary-frequency Riesz-map, compactness, and uniqueness inputs; its statement introduces no prohibited conditional narrowing. After nonmatching arXiv theorem searches, the cited combined-field invertibility and representation, potential mappings, and weak trace results were confirmed in CWGLS12, Theorems 2.27 and 2.15, Corollary 2.28(i), and Appendix A.3. Their hypotheses fit the present geometry and require no interior nonresonance. The appendix correction is accurate. Source: [CWGLS12 published author copy](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf).\n\nSection 1's cutoff-kernel estimates justify operator-norm frequency differentiability and the stated Taylor remainders. Sections 2–3 correctly retain the complete inner response, establish the background-layer kernel and radiation identities, and derive the FF4 adjoint correspondence with the specified relative operator, including conjugation from R* to R. Section 4 proves a positive crossing on the entire shell kernel; the fixed radiation shift and full Schur complement control the complement and give exactly m negative directions below k0.\n\nSection 5 transfers these directions to exactly m negative eigenvalues of the compact auxiliary operator, bounds their magnitudes by O(k0-kappa), and constructs mutually orthogonal actual angular eigenchannels with eigenvalues different from 1. Section 6 proves that their full source space projects isomorphically onto the entire shell kernel with O(sqrt(k0-kappa)) error, yielding the invertible coefficient matrix and approximation of any prescribed basis. Section 7 correctly obtains both complete-wall trace and conormal limits from H1 convergence and Laplacian control; the actual outer-obstacle conormal converges through the exact source identity. The estimates, sequence quantifiers, and stated limitations all follow. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the statement and Sections 1–7 in textual order using text-only reasoning. The statement supplies the necessary hypotheses and notation. Fact 2abf707933a28273 supports the imported exterior-scattering, imaginary-frequency Riesz-map, compactness, and uniqueness inputs; its statement introduces no prohibited conditional narrowing. After nonmatching arXiv theorem searches, the cited combined-field invertibility and representation, potential mappings, and weak trace results were confirmed in CWGLS12, Theorems 2.27 and 2.15, Corollary 2.28(i), and Appendix A.3. Their hypotheses fit the present geometry and require no interior nonresonance. The appendix correction is accurate. Source: [CWGLS12 published author copy](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf).\n\nSection 1's cutoff-kernel estimates justify operator-norm frequency differentiability and the stated Taylor remainders. Sections 2–3 correctly retain the complete inner response, establish the background-layer kernel and radiation identities, and derive the FF4 adjoint correspondence with the specified relative operator, including conjugation from R* to R. Section 4 proves a positive crossing on the entire shell kernel; the fixed radiation shift and full Schur complement control the complement and give exactly m negative directions below k0.\n\nSection 5 transfers these directions to exactly m negative eigenvalues of the compact auxiliary operator, bounds their magnitudes by O(k0-kappa), and constructs mutually orthogonal actual angular eigenchannels with eigenvalues different from 1. Section 6 proves that their full source space projects isomorphically onto the entire shell kernel with O(sqrt(k0-kappa)) error, yielding the invertible coefficient matrix and approximation of any prescribed basis. Section 7 correctly obtains both complete-wall trace and conormal limits from H1 convergence and Laplacian control; the actual outer-obstacle conormal converges through the exact source identity. The estimates, sequence quantifiers, and stated limitations all follow. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T142120Z_1c9c33944301/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T142120Z_1c9c33944301/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..88a4cf9f859947d29cab06494cf8151bd9833161
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T142120Z_1c9c33944301/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and Sections 1–7 in textual order using text-only reasoning. The statement supplies the necessary hypotheses and notation. Fact 2abf707933a28273 supports the imported exterior-scattering, imaginary-frequency Riesz-map, compactness, and uniqueness inputs; its statement introduces no prohibited conditional narrowing. After nonmatching arXiv theorem searches, the cited combined-field invertibility and representation, potential mappings, and weak trace results were confirmed in CWGLS12, Theorems 2.27 and 2.15, Corollary 2.28(i), and Appendix A.3. Their hypotheses fit the present geometry and require no interior nonresonance. The appendix correction is accurate. Source: [CWGLS12 published author copy](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf).\n\nSection 1's cutoff-kernel estimates justify operator-norm frequency differentiability and the stated Taylor remainders. Sections 2–3 correctly retain the complete inner response, establish the background-layer kernel and radiation identities, and derive the FF4 adjoint correspondence with the specified relative operator, including conjugation from R* to R. Section 4 proves a positive crossing on the entire shell kernel; the fixed radiation shift and full Schur complement control the complement and give exactly m negative directions below k0.\n\nSection 5 transfers these directions to exactly m negative eigenvalues of the compact auxiliary operator, bounds their magnitudes by O(k0-kappa), and constructs mutually orthogonal actual angular eigenchannels with eigenvalues different from 1. Section 6 proves that their full source space projects isomorphically onto the entire shell kernel with O(sqrt(k0-kappa)) error, yielding the invertible coefficient matrix and approximation of any prescribed basis. Section 7 correctly obtains both complete-wall trace and conormal limits from H1 convergence and Laplacian control; the actual outer-obstacle conormal converges through the exact source identity. The estimates, sequence quantifiers, and stated limitations all follow. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
94,301
{
  "verification_report": {
    "summary": "Verified the statement and Sections 1–7 in textual order using text-only reasoning. The statement supplies the necessary hypotheses and notation. Fact 2abf707933a28273 supports the imported exterior-scattering, imaginary-frequency Riesz-map, compactness, and uniqueness inputs; its statement introduces no prohibited conditional narrowing. After nonmatching arXiv theorem searches, the cited combined-field invertibility and representation, potential mappings, and weak trace results were confirmed in CWGLS12, Theorems 2.27 and 2.15, Corollary 2.28(i), and Appendix A.3. Their hypotheses fit the present geometry and require no interior nonresonance. The appendix correction is accurate. Source: [CWGLS12 published author copy](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf).\n\nSection 1's cutoff-kernel estimates justify operator-norm frequency differentiability and the stated Taylor remainders. Sections 2–3 correctly retain the complete inner response, establish the background-layer kernel and radiation identities, and derive the FF4 adjoint correspondence with the specified relative operator, including conjugation from R* to R. Section 4 proves a positive crossing on the entire shell kernel; the fixed radiation shift and full Schur complement control the complement and give exactly m negative directions below k0.\n\nSection 5 transfers these directions to exactly m negative eigenvalues of the compact auxiliary operator, bounds their magnitudes by O(k0-kappa), and constructs mutually orthogonal actual angular eigenchannels with eigenvalues different from 1. Section 6 proves that their full source space projects isomorphically onto the entire shell kernel with O(sqrt(k0-kappa)) error, yielding the invertible coefficient matrix and approximation of any prescribed basis. Section 7 correctly obtains both complete-wall trace and conormal limits from H1 convergence and Laplacian control; the actual outer-obstacle conormal converges through the exact source identity. The estimates, sequence quantifiers, and stated limitations all follow. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
