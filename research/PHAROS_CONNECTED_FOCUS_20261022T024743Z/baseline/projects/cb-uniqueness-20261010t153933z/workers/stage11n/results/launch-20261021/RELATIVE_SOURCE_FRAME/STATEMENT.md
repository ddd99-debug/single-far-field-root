# Complete relative eigenchannel source frame

Execution backend: PHAROS. Author: stage11n. Date: 2026-10-21.
Status: AUTHOR_UNVERIFIED — complete candidate for P, READY_FOR_GATE.
This document is not a fact and has not been submitted to the verifier.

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

## Candidate theorem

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
interval the choices above answer the assigned P, with exactly \(m\)
actual nonunit eigenchannels at each frequency. For any fixed
\(e=\sum_{j=1}^m b_j e_j\in E\), the same channels and the densities
\(\sum_j b_jg_{\kappa_n,j}\) approximate that particular \(e\) in
\(H^1(\Omega)\), with the same complete trace/conormal convergence.
No continuity of the choice of eigenvectors in \(\kappa\) is asserted
or needed.

The proof selects the lower frequency side; this proves the original
existential statement without adding a hypothesis to it. It retains
all shell modes and all complement terms. The matrices \(C_\kappa\)
and angular norms are not assumed bounded. No fixed negative Sobolev
bound, prescribed distributional angular limit, or conclusion Q follows
from this theorem. The original single coefficient-one plane, when
present in the uniqueness problem, is not replaced by these mathematical
spectral tests. No equality of measured data at nearby frequencies is
assumed. This candidate does not exclude a pure-plane compatible pair
and does not prove N, X, CB, or SC uniqueness.
