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
