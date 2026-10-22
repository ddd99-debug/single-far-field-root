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
