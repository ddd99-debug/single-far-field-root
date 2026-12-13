---
fact_id: daf802c55518691c
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [2abf707933a28273]
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012-published", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "For any bounded Lipschitz obstacle with connected exterior, every real k>0 and fixed nonzero real coupling give an invertible combined-field boundary operator 1/2 I + K_k - i sigma Lambda_k on H^{1/2}. Its inverse density in the corresponding outgoing volume combined potential solves the exterior Dirichlet problem without an interior Dirichlet nonresonance assumption. Local uniform k bounds are independently proved in the submitted proof.", "grounding": "Native search_arxiv_theorems complete-statement query returned unrelated results; authoritative published author/repository source used. No arXiv identifier asserted.", "inspected_version": "Published Acta Numerica 21 (2012), pp.124-127; exact archived published text and theorem proof read.", "paper_id": "CWGLS2012-published", "theorem_id": "Theorem 2.27 and Corollary 2.28(i); definitions (2.70)-(2.72)", "url": "https://people.bath.ac.uk/eas25/acta_numerica_final.pdf"}]
---

## statement
# Actual atomic angular-source regularization on a complete nested pair

Fix a real number \(k_0>0\) and a direction \(d\in\mathbb S^2\).
Let \(D_-,D_+\subset\mathbb R^3\) be nonempty bounded open sets with
path-connected materials, connected complete compact \(C^\infty\) embedded
one-sided boundaries \(\Gamma_-,\Gamma_+\), connected own exteriors
\(G_\pm=\mathbb R^3\setminus\overline{D_\pm}\), and
\(\overline{D_-}\Subset D_+\). All operators below use these same complete
obstacles. No interior or shell eigenfrequency, kernel, or multiplicity
is excluded. Material-outward normals are denoted by \(\nu_\pm\).

Angular measure is ordinary area \(d\omega\), of mass \(4\pi\).
Hilbert inner products are linear in their first argument. Write
\(X_\pm=H^{-1/2}(\Gamma_\pm)\), \(Y_\pm=H^{1/2}(\Gamma_\pm)\), and
\(\langle q,z\rangle_\pm=\int_{\Gamma_\pm}q\overline z\,dS\), extended
by Sobolev duality. The symbol \(\dagger\) denotes the corresponding
dual adjoint. For real \(k>0\), let
\[
 \Phi_k^{\rm out}(x)=\frac{e^{ik|x|}}{4\pi|x|},\qquad
 \Phi_k^{\rm in}(x)=\frac{e^{-ik|x|}}{4\pi|x|},
\]
and let \(\Lambda_{\pm,k}:X_\pm\to Y_\pm\) be the boundary single layer
with kernel \(\Phi_k^{\rm out}\). Its dual adjoint has kernel
\(\Phi_k^{\rm in}\). Let \(G_{\pm,k}:Y_\pm\to L^2(\mathbb S^2)\) send
an exterior Dirichlet datum to the far field of its unique outgoing
solution, with normalization
\[
 w(\rho\theta)=\frac{e^{ik\rho}}{4\pi\rho}
                     (G_{\pm,k}z)(\theta)+O(\rho^{-2}).
\]
Let \(\mathcal P_k:Y_-\to Y_+\) be the trace on \(\Gamma_+\) of the
outgoing solution on \(G_-\) with the prescribed datum on \(\Gamma_-\).

Set \(X=X_+\). Let \(J:X\to Y_+\) have kernel
\(e^{-|x-y|}/(4\pi|x-y|)\), and use the Hilbert norm
\((q,r)_J=\langle q,Jr\rangle_+\). This positive Yukawa map is an
isomorphism. The symbol \(*\) denotes Hilbert adjoints for this norm
and angular \(L^2\). Define the actual normalized operators
\[
\begin{split}
 T_k&=G_{+,k}J,& A_{+,k}&=J^{-1}\Lambda_{+,k}^\dagger,\\
 B_k&=J^{-1}(\Lambda_{+,k}^\dagger-
       \mathcal P_k\Lambda_{-,k}^\dagger\mathcal P_k^\dagger),&
 c_k&=\frac{k}{8\pi^2},\\
 B_{c,k}&=B_k+i c_k A_{+,k}^*T_k^*T_kB_k,&
 Q_k&=\tfrac12(B_{c,k}+B_{c,k}^*).
\end{split}                                                     \tag{1}
\]
These are the operators of fact \(2abf707933a28273\); in particular
\(Q_k=I_X+\) a compact self-adjoint operator. Fix \(0<\eta<1\).
Let \(P\) be the \(J\)-orthogonal projection onto the sum of all
eigenspaces of \(Q_{k_0}\) with eigenvalue less than \(\eta\), and put
\[
 W=P(\eta I_X-Q_{k_0})P,\qquad D_k=Q_k+W,\qquad
 M_k=T_kD_kT_k^* .                                               \tag{2}
\]
Thus \(P\) retains every negative, zero, and sufficiently small
positive mode of \(Q_{k_0}\); it is fixed as \(k\) varies.

For a distribution \(\beta\in\mathcal D'(\mathbb S^2)\), distributional
pairings being linear in the test function, set
\[
 H_k\beta(x)=\langle\beta(\omega),e^{ik\omega\cdot x}\rangle .
\]
The notation \(\delta_v\) means evaluation at \(v\); smooth functions
are identified with densities relative to \(d\omega\).
For an area-orthonormal spherical-harmonic basis
\(\{Y_{\ell m}:-\ell\le m\le\ell,\ \ell\ge0\}\), write
\[
 \beta_{\ell m}=\langle\beta,\overline{Y_{\ell m}}\rangle,\qquad
 \|\beta\|_{H^t(\mathbb S^2)}^2
 =\sum_{\ell,m}(1+\ell(\ell+1))^t|\beta_{\ell m}|^2
                                                               \tag{3}
\]
when the sum is finite. This defines the Sobolev convention for every
real \(t\).

There is a compact interval \(I\Subset(0,\infty)\) containing \(k_0\)
in its interior, and a finite constant \(C_D\), such that
\[
 \frac{\eta}{2}I_X\le D_k\le C_D I_X\quad(k\in I).                \tag{4}
\]
For this interval the following statements hold together.

1. The Hilbert adjoint \(T_k^*\) extends to every angular distribution
as a map into \(X\), characterized by
\[
 (T_k^*\beta,e)_J=\langle\beta,\overline{T_ke}\rangle
 \quad(e\in X).
\]
Let \(w_{\beta,k}^{\rm in}\) be the unique incoming exterior solution
on \(G_+\) with boundary value \(-H_k\beta\); incoming means
\((\partial_\rho+ik)w_{\beta,k}^{\rm in}=o(\rho^{-1})\) uniformly at
infinity. Its complete total conormal is exactly
\[
 q_{\beta,k}:=\partial_{\nu_+}
           (H_k\beta+w_{\beta,k}^{\rm in})|_{\Gamma_+}
          =T_k^*\beta .                                        \tag{5}
\]
With \(\mathscr S_k^{\rm in}q(x)=
 \int_{\Gamma_+}\Phi_k^{\rm in}(x-y)q(y)\,dS_y\), interpreted by
duality, the full reproduction identities are
\[
 \mathscr S_k^{\rm in}T_k^*\beta=H_k\beta\ \hbox{on }D_+,\qquad
 \mathscr S_k^{\rm in}T_k^*\beta=-w_{\beta,k}^{\rm in}\
                                      \hbox{on }G_+.           \tag{6}
\]
They do not use an inverse of a real-frequency single layer.

2. Choose \(x_*\in D_+\), \(r>0\) with
\(\overline{B_r(x_*)}\Subset D_+\), and \(R>0\) with
\(\overline{D_+}\Subset B_R(x_*)\). There are constants \(C_1,C_2\),
independent of \(k\in I\) and of \(\beta\), such that
\[
 \|H_k\beta\|_{L^2(B_r(x_*))}
       \le C_1\|T_k^*\beta\|_J
       \le C_2\|H_k\beta\|_{L^2(B_R(x_*))}.                     \tag{7}
\]
The two different balls are retained. Translation of the analysis
center does not change the original direction or the incident field.

3. Fix any \(a,b\in\mathbb C\) and \(h\in C^\infty(\mathbb S^2)\),
and put \(\alpha=a\delta_d+b\delta_{-d}+h\). For \(\varepsilon>0\),
define the genuine infinite-dimensional regularization
\[
 f_{\varepsilon,k}=(M_k+\varepsilon I_{L^2})^{-1}
                            T_kD_kT_k^*\alpha .                 \tag{8}
\]
This is a well-defined \(L^2(\mathbb S^2)\) vector, and for
\(0<\varepsilon<e^{-e}\) set
\[
 L_\varepsilon=\frac{\log(1/\varepsilon)}
                         {\log\log(1/\varepsilon)}.
\]
There are \(C<\infty\) and \(\varepsilon_0>0\) independent of
\(k\in I\) and \(\varepsilon\), and for every real \(s>1\) a constant
\(C_s<\infty\), such that for \(0<\varepsilon<\varepsilon_0\)
\[
\begin{split}
 \|f_{\varepsilon,k}\|_{L^2}&\le C L_\varepsilon,\\
 \|T_k^*(f_{\varepsilon,k}-\alpha)\|_J
                          &\le C\sqrt\varepsilon L_\varepsilon,\\
 \|f_{\varepsilon,k}-\alpha\|_{H^{-s}(\mathbb S^2)}
                          &\le C_s L_\varepsilon^{\,1-s}.
\end{split}                                                     \tag{9}
\]
Constants may depend on the fixed pair, \(k_0,\eta,\alpha\), and,
for \(C_s\), on \(s\); they need not be uniform as these data vary.
The proof uses all spherical harmonics, with their full tails. It
allows cancellation between the atoms and retains the entire smooth
remainder. It asserts upper bounds only.

No compatibility of \(\alpha\) with a shell kernel is required.
The vector in (8) is not asserted to be a relative-scattering
eigenvector or a combination of finitely many prescribed eigenchannels.
This result supplies the regularized baseline only. It supplies no
rate for the discrepancy between an actual eigenchannel source and
this baseline, no pure-plane exclusion, and no CB uniqueness theorem.

## proof
# Proof

The sole fact-graph predecessor used is \(2abf707933a28273\), including
its analytic addendum. We use its fixed-frequency definitions, positivity
and isomorphism of \(J\), equivalence of \(\|\cdot\|_J\) with
\(H^{-1/2}(\Gamma_+)\), exact normalized factorization, and
\(Q_k=I_X+\) compact self-adjoint. Its exterior Green representation,
local layer-potential bounds, weak normal traces, and entire outgoing
uniqueness are used at their stated scope. The new incoming identity
and uniform estimates are proved below; they are not inferred from
the predecessor's boundary trace identity at a resonant frequency.

## 1. Actual exterior solutions vary continuously in frequency

We first justify every uniformity in \(k\) needed in the proof. The
additional published input is the following specialization of
Chandler-Wilde, Graham, Langdon and Spence, *Numerical-asymptotic
boundary integral methods in high-frequency acoustic scattering*,
Acta Numerica 21 (2012), 89--305, DOI
10.1017/S0962492912000037, paper identifier CWGLS2012-published:
Theorem 2.27 and Corollary 2.28(i), printed pp.126--127, with definitions
(2.70)--(2.72) on pp.124--125. For a bounded Lipschitz obstacle with
connected exterior, real \(k>0\), and fixed real \(\sigma\ne0\), the map
\[
 \mathcal A_k=\tfrac12 I+\mathcal K_k-i\sigma\Lambda_k:
                 H^{1/2}(\Gamma)\longrightarrow H^{1/2}(\Gamma)
                                                               \tag{10}
\]
is an isomorphism. Here \(\mathcal K_k\) is the boundary double-layer
operator, the exterior trace of the volume double layer is
\(\tfrac12 I+\mathcal K_k\), and \(\Lambda_k\) is the boundary
single layer. For datum \(z\in H^{1/2}(\Gamma)\), the exterior solution is
\[
 w_{k,z}=\mathscr D_k^{\rm out}\mathcal A_k^{-1}z
                  -i\sigma\mathscr S_k^{\rm out}\mathcal A_k^{-1}z,
 \qquad
 \mathscr D_k^{\rm out}\phi(x)
       =\int_\Gamma\partial_{\nu(y)}\Phi_k^{\rm out}(x-y)\phi(y)\,dS_y.
                                                               \tag{11}
\]
The source's normal points into the exterior, as ours does. Our two
complete smooth obstacles meet its hypotheses. The proof of Theorem
2.27 uses a Fredholm operator and the homogeneous interior *impedance*
problem, followed by exterior Dirichlet uniqueness; it imposes no
interior Dirichlet nonresonance. Its quasi-adjoint is not confused here
with the sesquilinear adjoint. We use (10), with \(\sigma=1\), on both
original walls. Only this combined operator and the Yukawa map are
inverted. The source's far-field coefficient is converted below to
the FF4 normalization directly from the kernels.

Here is an explicit norm-continuity argument, so pointwise
invertibility is not substituted for a uniform estimate. On either
fixed smooth compact surface, write \(\rho=|x-y|\). For \(k\) in a
fixed compact positive interval,
\[
 \partial_k\Phi_k^{\rm out}(x-y)=\frac{i}{4\pi}e^{ik\rho}.
                                                               \tag{12}
\]
This kernel and its first derivatives in \(x\) or \(y\) are bounded;
its mixed first derivatives in \(x,y\) have absolute value at most
\(C(1+\rho^{-1})\). Tangential derivatives obey the same bounds.
The kernel \(\partial_{\nu(y)}\partial_k\Phi_k^{\rm out}\) and its
first tangential derivatives in \(x\) also have these integrable
bounds. Smooth normals and finitely many surface charts change
only the constants. In each chart surface area in an annulus of
radius \(\rho\) is \(O(\rho\,d\rho)\); thus these kernels satisfy
uniform Schur bounds in both variables.

Consequently \(\Lambda_k-\Lambda_{k_0}\) and
\(\mathcal K_k-\mathcal K_{k_0}\) map \(L^2(\Gamma)\) to \(H^1(\Gamma)\)
with norm at most \(C|k-k_0|\). For the stronger single-layer statement,
represent an \(H^{-1}(\Gamma)\) distribution as a sum of an \(L^2\)
function and surface divergences of \(L^2\) tangential fields, with
the sum of their norms bounded by its \(H^{-1}\) norm. This
representation follows from the Riesz representation of the dual of
\(H^1\), followed by its weak integration-by-parts definition.
Move those divergences to the kernel in (12). The mixed derivative
Schur bound then shows
\[
 \|\Lambda_k-\Lambda_{k_0}\|_{H^{-1}\to H^1}
                      \le C|k-k_0|.                            \tag{13}
\]
Integration by parts across the chart diagonal is valid by first
removing a disk of radius \(\delta\): its boundary term tends to zero,
since its length is \(O(\delta)\) and the first kernel derivatives
are bounded. Chart partition derivatives are lower-order terms
already covered by the same bounds. Embedding the source and target
spaces gives continuity \(X_\pm\to Y_\pm\). Complex conjugation gives
the corresponding continuity of \(\Lambda_{\pm,k}^\dagger\).
The \(L^2\to H^1\) estimate gives continuity of (10) on \(H^{1/2}\).

For each wall choose a neighborhood of \(k_0\) so small that
\(\|\mathcal A_{k_0}^{-1}(\mathcal A_k-\mathcal A_{k_0})\|<1/2\).
The geometric series for \(I+\mathcal A_{k_0}^{-1}
(\mathcal A_k-\mathcal A_{k_0})\) proves uniform boundedness and
norm continuity of \(\mathcal A_k^{-1}\). Intersect the two
neighborhoods. Formula (11) now gives uniform bounds and continuous
dependence on separated compact sets, with any fixed number of
spatial derivatives, because those potential kernels are smooth.
In particular this holds on an exterior cutoff annulus and, for the
inner obstacle, on the entire outer wall.

Local \(H^1\) bounds up to a wall also hold uniformly if needed.
At \(k_0\) these are the layer bounds in the analytic addendum of
fact \(2abf707933a28273\). The \(k\)-derivative of a volume single-
layer kernel and its first spatial derivatives are bounded. For the
volume double layer they are bounded by \(C(1+|x-y|^{-1})\).
The latter kernel is square integrable on \(K\times\Gamma\) for
every fixed bounded volume \(K\), since
\(\int_{|z|<b}|z|^{-2}\,dz<\infty\). The integral operators for
these differences are therefore bounded \(L^2(\Gamma)\to H^1(K)\).
Combine this with the bound on the density in (11). Weak normal
traces are bounded by the local \(H^1\) norm and
\(\|\Delta w\|_2=k^2\|w\|_2\), as in that predecessor's addendum.
Complex conjugation gives the same conclusions for incoming
solutions.

The FF4 far-field kernel of (11) is
\[
 \int_\Gamma\left[
       \partial_{\nu(y)}e^{-ik\theta\cdot y}
                  -i\sigma e^{-ik\theta\cdot y}\right]\phi(y)\,dS_y.
                                                               \tag{14}
\]
It is obtained by expanding the two volume kernels, each of which
contains \(1/(4\pi)\). The kernel in (14) is smooth with bounded
derivatives in \(\theta,y,k\) on the indicated compact sets.
It follows that \(G_{\pm,k}:Y_\pm\to L^2\) are norm continuous.
Formula (11) on the separated outer wall proves norm continuity of
\(\mathcal P_k:Y_-\to Y_+\). Together with (13), taking dual or
Hilbert adjoints and multiplying bounded operators in (1) proves
norm continuity of \(Q_k\) on the *fixed* \(J\)-Hilbert space \(X\).

The predecessor's compact self-adjoint cutoff argument makes \(P\)
finite rank. On \(PX\), \(Q_{k_0}+W=\eta I_X\); on its orthogonal
complement \(Q_{k_0}\ge\eta I_X\). These subspaces reduce
\(Q_{k_0}\), so
\[
 D_{k_0}\ge\eta I_X,\qquad
 D_k=D_{k_0}+(Q_k-Q_{k_0}).
\]
Choose a closed interval \(I\Subset(0,\infty)\), with \(k_0\) in its
interior, in the neighborhood above and satisfying
\(\sup_{k\in I}\|Q_k-Q_{k_0}\|\le\eta/2\). This proves the lower
bound in (4); norm continuity on this compact interval proves its
upper bound. An eigenvalue at the cutoff \(\eta\) may remain in
\((I_X-P)X\). No spectral gap at that cutoff and no moving
projection is needed.

## 2. The adjoint is the incoming total conormal

Work first at any fixed \(k\in I\) and with smooth angular \(\beta\).
Put \(u=H_k\beta\). On \(\Gamma_+\), write \(N_k^{\rm out}\) and
\(N_k^{\rm in}\) for the exterior Dirichlet-to-Neumann maps, with
normal pointing out of the material. Incoming solvability follows
by conjugating the outgoing solution with conjugate datum.

For smooth boundary data \(z,v\), take the outgoing solution with
datum \(z\), and the incoming solution with datum \(v\). Apply
Green's second identity to the first solution and the complex
conjugate of the second in a truncated exterior. Both of the
functions in that *bilinear* Green identity are outgoing. Their
outer Wronskian integral tends to zero: their leading radial
derivatives are \((ik-\rho^{-1})\) times their values and cancel,
and the remaining integrand is \(O(\rho^{-3})\) on the sphere.
The full inner-boundary term therefore gives, after conjugation,
\[
 \int_{\Gamma_+}v\,\overline{N_k^{\rm out}z}\,dS
       =\int_{\Gamma_+}(N_k^{\rm in}v)\,\overline z\,dS.          \tag{15}
\]
The exterior Green representation of fact \(2abf707933a28273\)
gives the FF4 far field for arbitrary datum \(z\) as
\[
 G_{+,k}z(\theta)
    =\int_{\Gamma_+}\left[
       \partial_{\nu(y)}e^{-ik\theta\cdot y}z(y)
        -e^{-ik\theta\cdot y}N_k^{\rm out}z(y)\right]\,dS_y .
                                                               \tag{16}
\]
Fubini's theorem in (16), then (15) with \(v=u|_{\Gamma_+}\),
shows
\[
 (\beta,G_{+,k}z)_{L^2}
 =\langle \partial_{\nu_+}u-N_k^{\rm in}(u|_{\Gamma_+}),z\rangle_+.
                                                               \tag{17}
\]
Smooth boundary data are dense in \(Y_+\); the exterior and weak
normal-trace bounds extend this equality to \(z\in Y_+\).
Since \(w_{\beta,k}^{\rm in}\) has datum \(-u|_{\Gamma_+}\), the
first slot on the right is exactly its total conormal \(q_{\beta,k}\).
Finally
\[
 (T_k^*\beta,e)_J
  =(\beta,G_{+,k}Je)_{L^2}
  =\langle q_{\beta,k},Je\rangle_+
  =(q_{\beta,k},e)_J
\]
for every \(e\in X\). This proves (5) for smooth \(\beta\).
It also proves \(T_k^*=G_{+,k}^\dagger\) with the given \(J\);
there is no additional factor \(4\pi\) or conjugation of the
angular direction.

To prove the stronger interior identity, define a piecewise field
\[
 z(x)=
 \begin{cases}
       u(x),&x\in D_+,\\
       -w_{\beta,k}^{\rm in}(x),&x\in G_+.
 \end{cases}
\]
The traces coincide on the *whole* boundary, so \(z\in H^1_{\rm loc}\).
Its derivative jump, exterior minus interior in direction \(\nu_+\),
is \(-q_{\beta,k}\). Integration by parts on the two sides gives
\[
 (\Delta+k^2)z=-q_{\beta,k}\delta_{\Gamma_+}
\]
as a distribution on \(\mathbb R^3\). The incoming single layer has
the same right-hand side, since
\((\Delta+k^2)\Phi_k^{\rm in}=-\delta_0\). Thus
\(z-\mathscr S_k^{\rm in}q_{\beta,k}\) is an entire homogeneous
Helmholtz solution and is incoming outside a ball. Its complex
conjugate is entire and outgoing, hence zero by the global uniqueness
in the predecessor. This proves both identities in (6).
This argument never infers interior equality from equality of
Dirichlet traces, so an interior eigenfunction cannot be an omitted
term.

## 3. Cutoff source, distribution extension, and the two balls

Use the center and radii in statement part 2. Choose \(r_0<r_1<R\)
with \(\overline{D_+}\subset B_{r_0}(x_*)\), and a smooth cutoff
\(\chi\), zero on \(B_{r_0}(x_*)\) and one outside
\(B_{r_1}(x_*)\). For \(e\in X\) let \(w_{e,k}\) be the outgoing
solution with datum \(Je\). Extend \(\chi w_{e,k}\) by zero in
the inner ball, and define
\[
 W_{{\rm cut},k}e
    =-(\Delta+k^2)(\chi w_{e,k})
    =-2\nabla\chi\cdot\nabla w_{e,k}-(\Delta\chi)w_{e,k}.
                                                               \tag{18}
\]
The derivatives of \(\chi\) are supported in a separated exterior
annulus. Section 1 proves
\[
 \sup_{k\in I}\|W_{{\rm cut},k}\|_{X\to L^2(B_R(x_*))}<\infty.
                                                               \tag{19}
\]
The source in (18) is the complete cutoff source, including both
terms. Because \((\Delta+k^2)\Phi_k^{\rm out}=-\delta_0\),
the outgoing fields \(\chi w_{e,k}\) and
\(\Phi_k^{\rm out}*(W_{{\rm cut},k}e)\) have the same equation.
Their difference is an entire outgoing homogeneous solution and
vanishes. Their FF4 far fields yield exactly
\[
 T_ke(\theta)
   =\int_{B_R(x_*)}e^{-ik\theta\cdot x}W_{{\rm cut},k}e(x)\,dx .
                                                               \tag{20}
\]
If \(H_{R,k}\) denotes \(H_k:L^2(\mathbb S^2)\to L^2(B_R(x_*))\),
then
\[
 T_k=H_{R,k}^*W_{{\rm cut},k},\qquad
 T_k^*\beta=W_{{\rm cut},k}^*(H_k\beta|_{B_R(x_*)}).             \tag{21}
\]
The first identity implies that \(T_k\) maps \(X\) continuously
to every fixed angular \(C^m\) space. For any distribution \(\beta\),
the second expression is a well-defined \(X\) vector; its pairing
with \(e\) is precisely
\(\langle\beta,\overline{T_ke}\rangle\), by differentiation and
distributional evaluation under the bounded-volume integral.
It therefore defines the asserted extension and the upper half of (7).

For completeness, the smooth-density identities of Section 2
extend to every distribution, not just to atoms. On a compact
sphere every distribution has finite order. Its spherical-harmonic
coefficients have polynomial growth, and its partial sums converge
in \(H^{-t}\) for some sufficiently large \(t\). For each bounded
spatial set and each derivative order, the test functions
\(\partial_x^\gamma e^{ik\omega\cdot x}\) have bounded \(H^t\)
norm there. Hence the associated Herglotz partial sums converge
in every fixed spatial \(C^m\) norm. Their boundary traces and
normal derivatives converge; the incoming solution and its weak
normal trace converge by the exterior bounds. Equation (21)
also converges in \(X\). Passing to the limit in (5)--(6) proves
them for the distribution. Polynomial coefficient growth can
equivalently be checked by applying the finite-order defining
estimate to \(Y_{\ell m}\); the harmonic addition formula and its
derivatives give polynomial bounds for any fixed derivative of
these basis functions.

The closed ball \(\overline{B_r(x_*)}\) is separated from \(\Gamma_+\).
The kernels \(\Phi_k^{\rm in}(x-\cdot)\), for \(x\) in that ball
and \(k\in I\), have bounded \(H^{1/2}(\Gamma_+)\) norms. By
duality, equivalence of the \(J\) norm, and (6),
\[
 \|H_k\beta\|_{L^2(B_r(x_*))}
     =\|\mathscr S_k^{\rm in}T_k^*\beta\|_{L^2(B_r(x_*))}
     \le C\|T_k^*\beta\|_J.
                                                               \tag{22}
\]
Combining (19), (21), and (22) proves (7). The different radii
will remain different in the ensuing estimates.

## 4. Spherical harmonics, translation, and the exact radial weights

Let \(\Pi_N\) denote angular projection onto degrees \(0,\ldots,N\).
The area normalization gives the addition identity
\[
 \sum_{m=-\ell}^{\ell}Y_{\ell m}(\omega)
                    \overline{Y_{\ell m}(v)}
       =\frac{2\ell+1}{4\pi}P_\ell(\omega\cdot v),\qquad
 \sum_m|Y_{\ell m}(v)|^2=\frac{2\ell+1}{4\pi}.                  \tag{23}
\]
Here \(P_\ell\) is the Legendre polynomial with \(P_\ell(1)=1\).
The normalization in (23) follows without a measure convention
change: the reproducing kernel for the \((2\ell+1)\)-dimensional
harmonic space is rotation invariant; its diagonal is constant
and its integral is \(2\ell+1\). The zonal polynomial satisfies
the Legendre equation, which gives the displayed \(P_\ell\).

For \(t\ge0\), define
\[
 j_\ell(t)=\frac{t^\ell}{(2\ell+1)!!}
   \sum_{p=0}^\infty
       \frac{(-1)^p t^{2p}}
          {2^p p!\prod_{j=1}^p(2\ell+2j+1)} ,
                                                               \tag{24}
\]
where an empty product is one and
\((2\ell+1)!!=1\cdot3\cdots(2\ell+1)\). Rodrigues' formula
\(P_\ell(v)=(2^\ell\ell!)^{-1}
 (d/dv)^\ell(v^2-1)^\ell\), followed by \(\ell\) integrations by
parts, gives
\[
 \int_{-1}^1 e^{itv}P_\ell(v)\,dv=2i^\ell j_\ell(t).            \tag{25}
\]
Expanding the exponential after integration by parts gives the
even moments
\[
 I_{p,\ell}:=\int_{-1}^1 v^{2p}(1-v^2)^\ell\,dv
       =\frac{2^{\ell+1}\ell!(2p-1)!!}{(2p+2\ell+1)!!},
\]
where \((-1)!!=1\). Indeed \(I_{p,0}=2/(2p+1)\), and integration
of the derivative of \(v^{2p+1}(1-v^2)^\ell\) gives
\(I_{p,\ell}=2\ell I_{p+1,\ell-1}/(2p+1)\) for \(\ell\ge1\).
Iteration proves the displayed formula.
The endpoint terms vanish because \((v^2-1)^\ell\) has zeros of
order \(\ell\). The factorial simplification gives exactly (24).
Using (23) and orthogonality, or equivalently projecting the
zonal function in (25), now gives
\[
 H_k\beta(\rho\theta)
       =4\pi\sum_{\ell,m}i^\ell j_\ell(k\rho)
                                      \beta_{\ell m}Y_{\ell m}(\theta).
                                                               \tag{26}
\]
For a distribution the series converges with all derivatives on
compact spatial sets, by (24) and polynomial coefficient growth.
The harmonic spaces are complete: restrictions of polynomials are
dense in continuous functions on the sphere, and their homogeneous
harmonic decomposition is a finite sum of these spaces.

For any fixed \(a>0\), Parseval and (26) give
\[
 \|H_k\beta\|_{L^2(B_a(0))}^2
   =\sum_{\ell,m}\lambda_\ell(a,k)|\beta_{\ell m}|^2,\qquad
 \lambda_\ell(a,k)=16\pi^2\int_0^a j_\ell(k\rho)^2\rho^2\,d\rho.
                                                               \tag{27}
\]
There is no \(1/(4\pi)\) in the angular measure. The \(16\pi^2\)
is the square of the \(4\pi\) in (26); the same fundamental
solution convention yielded (16) and (20).

We record uniform positive bounds on every weight in (27).
Put \(K=a\max_{k\in I}k\). For \(0\le t\le K\), the sum in
(24) differs from one by at most
\[
 \exp\!\left(\frac{K^2}{2(2\ell+3)}\right)-1 .
                                                               \tag{28}
\]
For all sufficiently large \(\ell\) this is at most \(1/2\).
Since \(j_\ell(t)\) is real, integration gives
\[
 \frac{4\pi^2 k^{2\ell}a^{2\ell+3}}
       {(2\ell+3)((2\ell+1)!!)^2}
 \le\lambda_\ell(a,k)\le
 \frac{36\pi^2 k^{2\ell}a^{2\ell+3}}
       {(2\ell+3)((2\ell+1)!!)^2}.                              \tag{29}
\]
The estimate is also valid at \(t=0\) in the underlying pointwise
inequalities. Comparing the sum
\(\sum_{j=0}^{\ell}\log(2j+1)\) with the integral of \(\log t\)
shows
\(\log((2\ell+1)!!)=\ell\log(\ell+1)+O(\ell+1)\).
Since \(k\) stays bounded above and away from zero, (29) gives a
constant \(A_a>0\) such that
\[
 e^{-2\ell\log(\ell+1)-A_a(\ell+1)}
   \le\lambda_\ell(a,k)\le
 e^{-2\ell\log(\ell+1)+A_a(\ell+1)}
 \quad(\ell\ge0,\ k\in I).                                    \tag{30}
\]
To include the finitely many remaining degrees, note that each
integral in (27) is strictly positive: (24) has nonzero leading
coefficient at zero, so its square cannot vanish throughout
\((0,a)\). It is continuous in \(k\) on the compact positive
interval. Its positive minimum and finite maximum can therefore
be absorbed by increasing \(A_a\). Pointwise Bessel zeros are
never replaced by a positive pointwise lower bound at these low
degrees. We will use (30) separately for \(a=r\) and \(a=R\).

To handle the actual center, let
\[
 m_k(\omega)=e^{ik\omega\cdot x_*},\qquad \widetilde\beta=m_k\beta.
\]
Then
\[
 H_k\beta(x_*+x)=H_k\widetilde\beta(x).                          \tag{31}
\]
Multiplication by \(m_k\) and its inverse is unitary in \(L^2\)
and bounded on every \(H^t\), uniformly for \(k\in I\). Here is
a proof for all real \(t\) in the exact norm (3). Multiplication
by a linear coordinate maps harmonic degree \(\ell\) into
degrees \(\ell-1,\ell+1\). For a harmonic homogeneous polynomial
\(p_\ell\) this follows from
\[
 x_i p_\ell=
 \left(x_i p_\ell-\frac{|x|^2}{2\ell+1}\partial_i p_\ell\right)
       +\frac{|x|^2}{2\ell+1}\partial_i p_\ell ,
\]
whose first term is harmonic of degree \(\ell+1\) and whose
second restricts to a harmonic of degree \(\ell-1\); for
\(\ell=0\) the derivative is zero. Adjacent weights
\(1+\ell(\ell+1)\) have ratios between \(1/3\) and \(3\).
Using at most two input degrees for each output degree,
Cauchy--Schwarz and orthogonality show that multiplication by
\(\omega\cdot x_*\) has \(H^t\)-operator norm at most
\(2^{1/2}3^{|t|/2}|x_*|\). Its operator exponential
\(\sum_{j\ge0}(ik)^j(\omega\cdot x_*)^j/j!\) converges in norm
on \(H^t\) and equals multiplication by \(m_k\) on smooth
functions. By density, and then by the harmonic definition for
distributions, this gives the claimed bounded multiplier and its
inverse. In particular their norms are at most
\(\exp(\max_I k\,2^{1/2}3^{|t|/2}|x_*|)\).
This step is only a representation change, not a change of the
physical incident plane or its direction.

## 5. Comparison sources with the complete upper-ball tail

For the target \(\alpha\) in the statement set
\(\widetilde\alpha_k=m_k\alpha\). Its atomic coefficients are
\(a e^{ikd\cdot x_*}\) and \(b e^{-ikd\cdot x_*}\), and its
smooth remainder is \(m_kh\). By (23), the triangle inequality
squared, and the uniform \(L^2\) norm of \(m_kh\), there is a
constant \(C_\alpha\) with
\[
 E_{\ell,k}:=\sum_m|(\widetilde\alpha_k)_{\ell m}|^2
                    \le C_\alpha(\ell+1)\quad(\ell\ge0,\ k\in I).
                                                               \tag{32}
\]
This is an upper bound; if atoms cancel on one parity of degrees
it remains valid. No lower bound on \(E_{\ell,k}\) is used.
It implies, for every \(s>1\) and integer \(n\ge1\),
\[
\begin{split}
 \|\Pi_N\widetilde\alpha_k\|_2&\le C(N+1),\\
 \|(I-\Pi_n)\widetilde\alpha_k\|_{H^{-s}}
                                  &\le C_s(n+1)^{1-s}.
\end{split}                                                     \tag{33}
\]
For the second inequality, square and bound the series by
\(C_\alpha\sum_{\ell>n}(\ell+1)
(1+\ell(\ell+1))^{-s}\le C_s(n+1)^{2-2s}\).

Define an admissible smooth comparison density
\[
 g_{N,k}=m_k^{-1}\Pi_N\widetilde\alpha_k.
\]
Its \(L^2\) norm is at most \(C(N+1)\), but it need not be a
finite harmonic sum in the original centered coordinates.
Equation (31), the upper ball in (7), (27), (30), and (32) give
\[
\begin{split}
 \|T_k^*(g_{N,k}-\alpha)\|_J^2
 &\le C\|H_k(g_{N,k}-\alpha)\|_{L^2(B_R(x_*))}^2\\
 &\le C\sum_{\ell>N}(\ell+1)
                  e^{-2\ell\log(\ell+1)+A_R(\ell+1)}\\
 &\le C e^{-2N\log(N+1)+B(N+1)} .                              \tag{34}
\end{split}
\]
Here \(B\) is fixed and the estimate holds for all sufficiently
large \(N\). For an explicit tail justification, let \(b_\ell\)
be the summand on the preceding line. For large \(\ell\),
\[
 b_{\ell+1}/b_\ell
    \le 2e^{A_R}(\ell+1)^{-2}\le\tfrac12,
\]
because
\((\ell+1)\log(\ell+2)-\ell\log(\ell+1)\ge\log(\ell+1)\).
The full sum is at most twice its first term. Its polynomial
factor is absorbed into \(B(N+1)\). This retains all degrees
above \(N\), with no angular sampling or tail deletion.

## 6. The global minimizer and the first two rates

Since (4) holds, \(M_k\) is bounded, self-adjoint and nonnegative.
The operator \(M_k+\varepsilon I\) has lower bound \(\varepsilon I\).
It is injective with closed range, and the orthogonal complement
of its range is its zero kernel. Hence it is onto and its inverse
has norm at most \(\varepsilon^{-1}\). The right side in (8)
belongs to \(L^2\) by the distribution extension in (21).
Thus \(f=f_{\varepsilon,k}\) exists.

For \(g\in L^2(\mathbb S^2)\), put
\[
 \mathcal J_{\varepsilon,k}(g)
   =(D_kT_k^*(g-\alpha),T_k^*(g-\alpha))_J
                       +\varepsilon\|g\|_2^2.                 \tag{35}
\]
Both terms are well-defined; \(\alpha\) itself is not assigned
an \(L^2\) norm. The normal equation of (35) is
\[
 (M_k+\varepsilon I)f=T_kD_kT_k^*\alpha.
\]
More explicitly, expand (35) at \(f\). The cross term is
twice the real part of the pairing of
\((M_k+\varepsilon I)f-T_kD_kT_k^*\alpha\) with \(g-f\), so
it vanishes. This gives the exact identity
\[
 \mathcal J_{\varepsilon,k}(g)=\mathcal J_{\varepsilon,k}(f)
  +(D_kT_k^*(g-f),T_k^*(g-f))_J+\varepsilon\|g-f\|_2^2.
                                                               \tag{36}
\]
In particular this is the unique global minimizer on the complete
angular \(L^2\) space.

Put \(\tau=\log(1/\varepsilon)\), and take
\(N=\lceil\tau/\log\tau\rceil\). As \(\tau\to\infty\),
\[
 \frac{N\log(N+1)}{\tau}\longrightarrow1,\qquad
 \frac{N+1}{\tau}\longrightarrow0 .                            \tag{37}
\]
It follows that, for sufficiently large \(\tau\) independent of
\(k\), the rightmost exponential in (34) is at most
\(e^{-\tau}=\varepsilon\). Using \(g_{N,k}\) in (36), (4),
(33) and (34) therefore gives
\[
 \frac{\eta}{2}\|T_k^*(f-\alpha)\|_J^2
          +\varepsilon\|f\|_2^2
       \le C\varepsilon(N+1)^2.                               \tag{38}
\]
Since \(N+1\le C L_\varepsilon\) for all sufficiently small
\(\varepsilon\), this proves the first two bounds in (9).
No lower source-energy estimate has been assumed.

## 7. Recovering the angular distribution in every \(H^{-s}\), \(s>1\)

Let \(\widetilde e=m_k(f-\alpha)\), and \(n=\lfloor N/4\rfloor\).
By the lower ball in (7), (31), (27), and (38),
\[
 \sum_{\ell,m}\lambda_\ell(r,k)|\widetilde e_{\ell m}|^2
   =\|H_k(f-\alpha)\|_{L^2(B_r(x_*))}^2
   \le C\varepsilon(N+1)^2.                                   \tag{39}
\]
For \(0\le\ell\le n\), (30) implies
\(\lambda_\ell(r,k)\ge
\exp[-2n\log(n+1)-A_r(n+1)]\), after taking \(A_r>0\).
Thus
\[
 \|\Pi_n\widetilde e\|_2
 \le C(N+1)\exp\!\left[-\frac{\tau}{2}
                  +n\log(n+1)+\frac{A_r}{2}(n+1)\right].
                                                               \tag{40}
\]
Here
\[
 \frac{2n\log(n+1)+A_r(n+1)}{\tau}\longrightarrow\tfrac12 .
 \]
For all sufficiently large \(\tau\) this quotient is at most
\(3/4\). Equation (40) is then bounded by
\(C(N+1)e^{-\tau/8}\). For every fixed \(s>1\),
\((N+1)^s e^{-\tau/8}\) is bounded for the remaining range of
\(\tau\), so
\[
 \|\Pi_n\widetilde e\|_{H^{-s}}
       \le\|\Pi_n\widetilde e\|_2\le C_s(N+1)^{1-s}.             \tag{41}
\]
The initial lower bound on \(\tau\) can be fixed independently
of \(s\), with only this constant changing.

For the complete high-degree part of the regularized density,
unitarity of multiplication by \(m_k\) in \(L^2\) and (38) give
\[
 \|(I-\Pi_n)(m_k f)\|_{H^{-s}}
   \le [1+(n+1)(n+2)]^{-s/2}\|f\|_2
   \le C_s(N+1)^{1-s}.                                        \tag{42}
\]
For the target's high-degree part use the second estimate in
(33). The triangle inequality combines (41), (42), and that
target tail into
\(\|\widetilde e\|_{H^{-s}}\le C_s(N+1)^{1-s}\).
Apply the uniform \(H^{-s}\) bound for \(m_k^{-1}\) proved in
Section 4, and use \(N+1\asymp L_\varepsilon\). This proves the
last bound in (9).

The condition \(s>1\) was used precisely in the summability of
the atomic tail in (33). For example, a single \(\delta_d\) has
degree energy \((2\ell+1)/(4\pi)\), whose \(H^{-1}\) norm diverges.
No estimate at \(s\le1\) for general allowed targets follows
from this proof.

## 8. Scope of the result

All operators in (35)--(42) act on the full spaces. Only the
comparison source and the low-frequency *estimate* use finite
projections; neither \(M_k\) nor \(f_{\varepsilon,k}\) has been
replaced by a matrix or by selected scattering channels.
The actual correction \(W\) was added to the full \(Q_k\);
its range was not discarded. Both original walls, all real
interior and shell resonances, and the full smooth term \(h\)
remain present.

The proof of the lower bound is the incoming total-source identity,
and the proof of the upper bound is the actual outgoing cutoff
volume-source identity. It does not identify outgoing and incoming
conormals. It also does not replace the two different Bessel
weight sequences in (30) by one finite-order Sobolev inverse.

Equation (8) regularizes the prescribed source on the actual pair,
independently of whether that source is compatible with a shell
kernel. To pass from it to an actual relative-scattering
eigenvector one would still need to control the corresponding
source discrepancy and its resolvent amplification. No such
estimate, finite-channel selection, endpoint assertion, or
pure-plane compatibility conclusion is used or proved here.

## intuition
The complete incoming total conormal reproduces the Herglotz wave inside the actual obstacle. Combined-field continuity and an actual outgoing cutoff volume source give uniform comparisons with different interior/exterior balls. Their full spherical-harmonic Bessel weights permit a global variational comparison at degree log(1/epsilon)/loglog(1/epsilon), then a lower cutoff at one quarter of that degree recovers the atomic distribution in every H^-s with s>1.
