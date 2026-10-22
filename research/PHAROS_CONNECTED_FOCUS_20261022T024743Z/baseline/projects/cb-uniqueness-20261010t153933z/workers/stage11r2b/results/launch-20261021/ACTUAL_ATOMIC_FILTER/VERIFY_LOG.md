started_at_utc: 2026-10-21T13:59:09.512178+00:00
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
session id: 01a15ec2-3e62-7541-a54f-bd0ad674c9d5
--------
user
Run_id: 20261021T135909Z_1c1fef2a9591. Statement: # Actual atomic angular-source regularization on a complete nested pair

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
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T135909Z_1c1fef2a9591/verification.json.
codex
I’ll use the three required verification skills in order, check the cited fact and published theorem, and write the verdict to the specified JSON file.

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
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat ../fact_graph/facts/2abf707933a28273.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
/bin/bash -lc "sed -n '1,240p' ../fact_graph/facts/2abf707933a28273.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
exec
/bin/bash -lc "sed -n '241,500p' ../fact_graph/facts/2abf707933a28273.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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

codex
The predecessor’s unconditional assertions support the operator definitions and spectral cutoff; its matching-column hypothesis is not used here. I’m checking the published combined-field theorem and the normalization needed for the incoming conormal identity.

web search: 
exec
/bin/bash -lc "sed -n '501,800p' ../fact_graph/facts/2abf707933a28273.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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

web search: Chandler-Wilde Graham Langdon Spence 2012 Theorem 2.27 Corollary 2.28 bounded Lipschitz obstacle connected exterior real k positive nonzero real eta A half I D minus i eta S invertible H1/2 exterior Dirichlet combined potential
web search: 
web search: 'Theorem 2.27.'
exec
/bin/bash -lc "sed -n '800,945p' ../fact_graph/facts/2abf707933a28273.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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

web search: 
web search: 
codex
The cited theorem matches the stated combined-field operator and allows interior Dirichlet resonances. The conormal and reproduction identities also have consistent signs and \(4\pi\) normalization. Next I’m checking the harmonic tails and all three regularization bounds.

web search: 
web search: 'normal vector'
codex
The full harmonic tails support the three claimed rates, including a common \(\varepsilon_0\) for all fixed \(s>1\). I found no errors, gaps, or prohibited assumptions in the eight sections. I’m using the report-synthesis skill to prepare the final JSON.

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
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T135909Z_1c1fef2a9591/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T135909Z_1c1fef2a9591/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T135909Z_1c1fef2a9591/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f17b6606d5a2111a3539c9abd88a97db631870a0
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T135909Z_1c1fef2a9591/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement is self-contained, and all eight proof sections were checked in textual order. The unconditional inputs from fact 2abf707933a28273, including its analytic addendum, match the geometry, spaces, adjoints, and normalization used here. Its conditional matching-column conclusions are not imported, and no inherited unproven narrowing is used. The new external citation was queried first through search_arxiv_theorems, which returned no matching statement, and then verified in the [published CWGLS author copy](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf): Theorem 2.27 at s=0, Corollary 2.28(i), and definitions (2.70)-(2.72) support the stated combined-field inverse and representation without an interior Dirichlet nonresonance assumption.\n\nSection 1 establishes operator-norm continuity and uniform exterior bounds, so the fixed finite-rank correction gives the claimed coercivity on a compact frequency interval. Section 2 correctly derives the incoming DtN adjoint relation, the total-conormal identity, and both reproduction identities with the stated signs and far-field normalization; the global distributional argument retains interior resonant modes. Section 3 supplies the distribution extension and uniform two-ball estimates using the complete cutoff source and separated single-layer kernels.\n\nSection 4 correctly derives the spherical-harmonic normalization, radial weights, uniform large-degree estimates, positive low-degree bounds, and translation multiplier estimates. Section 5 controls the complete upper-ball tail and allows atomic cancellation while retaining the smooth remainder. Section 6 proves that the genuine infinite-dimensional resolvent is the unique global minimizer and obtains the L2 and conormal-error rates. Section 7 combines the lower-ball weights with both complete angular tails to obtain the H^{-s} rate for every s>1; the small-epsilon threshold can be chosen independently of s. Section 8 accurately limits the conclusion to the regularized baseline. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T135909Z_1c1fef2a9591/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T135909Z_1c1fef2a9591/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f17b6606d5a2111a3539c9abd88a97db631870a0
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T135909Z_1c1fef2a9591/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement is self-contained, and all eight proof sections were checked in textual order. The unconditional inputs from fact 2abf707933a28273, including its analytic addendum, match the geometry, spaces, adjoints, and normalization used here. Its conditional matching-column conclusions are not imported, and no inherited unproven narrowing is used. The new external citation was queried first through search_arxiv_theorems, which returned no matching statement, and then verified in the [published CWGLS author copy](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf): Theorem 2.27 at s=0, Corollary 2.28(i), and definitions (2.70)-(2.72) support the stated combined-field inverse and representation without an interior Dirichlet nonresonance assumption.\n\nSection 1 establishes operator-norm continuity and uniform exterior bounds, so the fixed finite-rank correction gives the claimed coercivity on a compact frequency interval. Section 2 correctly derives the incoming DtN adjoint relation, the total-conormal identity, and both reproduction identities with the stated signs and far-field normalization; the global distributional argument retains interior resonant modes. Section 3 supplies the distribution extension and uniform two-ball estimates using the complete cutoff source and separated single-layer kernels.\n\nSection 4 correctly derives the spherical-harmonic normalization, radial weights, uniform large-degree estimates, positive low-degree bounds, and translation multiplier estimates. Section 5 controls the complete upper-ball tail and allows atomic cancellation while retaining the smooth remainder. Section 6 proves that the genuine infinite-dimensional resolvent is the unique global minimizer and obtains the L2 and conormal-error rates. Section 7 combines the lower-ball weights with both complete angular tails to obtain the H^{-s} rate for every s>1; the small-epsilon threshold can be chosen independently of s. Section 8 accurately limits the conclusion to the regularized baseline. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T135909Z_1c1fef2a9591/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The statement is self-contained, and all eight proof sections were checked in textual order. The unconditional inputs from fact 2abf707933a28273, including its analytic addendum, match the geometry, spaces, adjoints, and normalization used here. Its conditional matching-column conclusions are not imported, and no inherited unproven narrowing is used. The new external citation was queried first through search_arxiv_theorems, which returned no matching statement, and then verified in the [published CWGLS author copy](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf): Theorem 2.27 at s=0, Corollary 2.28(i), and definitions (2.70)-(2.72) support the stated combined-field inverse and representation without an interior Dirichlet nonresonance assumption.\n\nSection 1 establishes operator-norm continuity and uniform exterior bounds, so the fixed finite-rank correction gives the claimed coercivity on a compact frequency interval. Section 2 correctly derives the incoming DtN adjoint relation, the total-conormal identity, and both reproduction identities with the stated signs and far-field normalization; the global distributional argument retains interior resonant modes. Section 3 supplies the distribution extension and uniform two-ball estimates using the complete cutoff source and separated single-layer kernels.\n\nSection 4 correctly derives the spherical-harmonic normalization, radial weights, uniform large-degree estimates, positive low-degree bounds, and translation multiplier estimates. Section 5 controls the complete upper-ball tail and allows atomic cancellation while retaining the smooth remainder. Section 6 proves that the genuine infinite-dimensional resolvent is the unique global minimizer and obtains the L2 and conormal-error rates. Section 7 combines the lower-ball weights with both complete angular tails to obtain the H^{-s} rate for every s>1; the small-epsilon threshold can be chosen independently of s. Section 8 accurately limits the conclusion to the regularized baseline. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T135909Z_1c1fef2a9591/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T135909Z_1c1fef2a9591/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f17b6606d5a2111a3539c9abd88a97db631870a0
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T135909Z_1c1fef2a9591/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement is self-contained, and all eight proof sections were checked in textual order. The unconditional inputs from fact 2abf707933a28273, including its analytic addendum, match the geometry, spaces, adjoints, and normalization used here. Its conditional matching-column conclusions are not imported, and no inherited unproven narrowing is used. The new external citation was queried first through search_arxiv_theorems, which returned no matching statement, and then verified in the [published CWGLS author copy](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf): Theorem 2.27 at s=0, Corollary 2.28(i), and definitions (2.70)-(2.72) support the stated combined-field inverse and representation without an interior Dirichlet nonresonance assumption.\n\nSection 1 establishes operator-norm continuity and uniform exterior bounds, so the fixed finite-rank correction gives the claimed coercivity on a compact frequency interval. Section 2 correctly derives the incoming DtN adjoint relation, the total-conormal identity, and both reproduction identities with the stated signs and far-field normalization; the global distributional argument retains interior resonant modes. Section 3 supplies the distribution extension and uniform two-ball estimates using the complete cutoff source and separated single-layer kernels.\n\nSection 4 correctly derives the spherical-harmonic normalization, radial weights, uniform large-degree estimates, positive low-degree bounds, and translation multiplier estimates. Section 5 controls the complete upper-ball tail and allows atomic cancellation while retaining the smooth remainder. Section 6 proves that the genuine infinite-dimensional resolvent is the unique global minimizer and obtains the L2 and conormal-error rates. Section 7 combines the lower-ball weights with both complete angular tails to obtain the H^{-s} rate for every s>1; the small-epsilon threshold can be chosen independently of s. Section 8 accurately limits the conclusion to the regularized baseline. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The statement is self-contained, and all eight proof sections were checked in textual order. The unconditional inputs from fact 2abf707933a28273, including its analytic addendum, match the geometry, spaces, adjoints, and normalization used here. Its conditional matching-column conclusions are not imported, and no inherited unproven narrowing is used. The new external citation was queried first through search_arxiv_theorems, which returned no matching statement, and then verified in the [published CWGLS author copy](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf): Theorem 2.27 at s=0, Corollary 2.28(i), and definitions (2.70)-(2.72) support the stated combined-field inverse and representation without an interior Dirichlet nonresonance assumption.\n\nSection 1 establishes operator-norm continuity and uniform exterior bounds, so the fixed finite-rank correction gives the claimed coercivity on a compact frequency interval. Section 2 correctly derives the incoming DtN adjoint relation, the total-conormal identity, and both reproduction identities with the stated signs and far-field normalization; the global distributional argument retains interior resonant modes. Section 3 supplies the distribution extension and uniform two-ball estimates using the complete cutoff source and separated single-layer kernels.\n\nSection 4 correctly derives the spherical-harmonic normalization, radial weights, uniform large-degree estimates, positive low-degree bounds, and translation multiplier estimates. Section 5 controls the complete upper-ball tail and allows atomic cancellation while retaining the smooth remainder. Section 6 proves that the genuine infinite-dimensional resolvent is the unique global minimizer and obtains the L2 and conormal-error rates. Section 7 combines the lower-ball weights with both complete angular tails to obtain the H^{-s} rate for every s>1; the small-epsilon threshold can be chosen independently of s. Section 8 accurately limits the conclusion to the regularized baseline. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T135909Z_1c1fef2a9591/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T135909Z_1c1fef2a9591/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f17b6606d5a2111a3539c9abd88a97db631870a0
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T135909Z_1c1fef2a9591/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The statement is self-contained, and all eight proof sections were checked in textual order. The unconditional inputs from fact 2abf707933a28273, including its analytic addendum, match the geometry, spaces, adjoints, and normalization used here. Its conditional matching-column conclusions are not imported, and no inherited unproven narrowing is used. The new external citation was queried first through search_arxiv_theorems, which returned no matching statement, and then verified in the [published CWGLS author copy](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf): Theorem 2.27 at s=0, Corollary 2.28(i), and definitions (2.70)-(2.72) support the stated combined-field inverse and representation without an interior Dirichlet nonresonance assumption.\n\nSection 1 establishes operator-norm continuity and uniform exterior bounds, so the fixed finite-rank correction gives the claimed coercivity on a compact frequency interval. Section 2 correctly derives the incoming DtN adjoint relation, the total-conormal identity, and both reproduction identities with the stated signs and far-field normalization; the global distributional argument retains interior resonant modes. Section 3 supplies the distribution extension and uniform two-ball estimates using the complete cutoff source and separated single-layer kernels.\n\nSection 4 correctly derives the spherical-harmonic normalization, radial weights, uniform large-degree estimates, positive low-degree bounds, and translation multiplier estimates. Section 5 controls the complete upper-ball tail and allows atomic cancellation while retaining the smooth remainder. Section 6 proves that the genuine infinite-dimensional resolvent is the unique global minimizer and obtains the L2 and conormal-error rates. Section 7 combines the lower-ball weights with both complete angular tails to obtain the H^{-s} rate for every s>1; the small-epsilon threshold can be chosen independently of s. Section 8 accurately limits the conclusion to the regularized baseline. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
101,468
{
  "verification_report": {
    "summary": "The statement is self-contained, and all eight proof sections were checked in textual order. The unconditional inputs from fact 2abf707933a28273, including its analytic addendum, match the geometry, spaces, adjoints, and normalization used here. Its conditional matching-column conclusions are not imported, and no inherited unproven narrowing is used. The new external citation was queried first through search_arxiv_theorems, which returned no matching statement, and then verified in the [published CWGLS author copy](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf): Theorem 2.27 at s=0, Corollary 2.28(i), and definitions (2.70)-(2.72) support the stated combined-field inverse and representation without an interior Dirichlet nonresonance assumption.\n\nSection 1 establishes operator-norm continuity and uniform exterior bounds, so the fixed finite-rank correction gives the claimed coercivity on a compact frequency interval. Section 2 correctly derives the incoming DtN adjoint relation, the total-conormal identity, and both reproduction identities with the stated signs and far-field normalization; the global distributional argument retains interior resonant modes. Section 3 supplies the distribution extension and uniform two-ball estimates using the complete cutoff source and separated single-layer kernels.\n\nSection 4 correctly derives the spherical-harmonic normalization, radial weights, uniform large-degree estimates, positive low-degree bounds, and translation multiplier estimates. Section 5 controls the complete upper-ball tail and allows atomic cancellation while retaining the smooth remainder. Section 6 proves that the genuine infinite-dimensional resolvent is the unique global minimizer and obtains the L2 and conormal-error rates. Section 7 combines the lower-ball weights with both complete angular tails to obtain the H^{-s} rate for every s>1; the small-epsilon threshold can be chosen independently of s. Section 8 accurately limits the conclusion to the regularized baseline. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
