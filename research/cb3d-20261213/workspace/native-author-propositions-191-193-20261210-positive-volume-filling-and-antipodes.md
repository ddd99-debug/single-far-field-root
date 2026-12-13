# Proposition 191. Length and decay of a positive volume filling at an actual crossing or strict inclusion

## statement

Let \(A,B\) be a distinct calibrated match, \(E\) its unbounded joint fluid and \(W=G_A\setminus\overline E\) nonempty. Put a bounded real density \(0<c_0\le \rho\le C_0\) throughout \(W\). In the true exterior of \(A\), let \(U_t\) have incident \(p\), real potential \(t\rho\mathbf1_W\) and FF4 \(F_t\), for \(t\ge0\). Let \(u=\sqrt\rho\,U_A|_W\), \(K=\sqrt\rho R_A^+(k^2)\sqrt\rho\) on \(L^2(W)\), using restriction and zero extension, and \(c=k/(8\pi^2)\). The angular curve returns to \(F_A\) at \(t=\infty\). Its length \(L\) in \(L^2(S^2)\) is finite, and
\[
 -c\,\Im\int_0^\infty\langle F_t,\dot F_t\rangle\,dt
 =\int_0^\infty\|\sqrt\rho\,U_t\|_{L^2(W)}^2\,dt
 \ \ge\ \frac{\|u\|^2}{\|K\|}>0,
 \qquad L^2\ge\frac{2\pi}{c}\frac{\|u\|^2}{\|K\|}.
\]
Here the angular inner product is conjugate-linear in its first slot. At large \(t\), \(\|U_t\|_{L^2(W)}=O(t^{-3/4})\) and \(\|\dot F_t\|_{C^j}=O_j(t^{-5/4})\). For constant unit density a finite exact return requires \(k^2-t\) to be an eigenvalue of real multiplicity at least two on every connected component of \(W\).

## proof

The hard endpoint and its identification, including all hidden joint fluid in the fill, are the native 42-family common-hull result. Reference 107 proves the nested work and isoperimetric identities. We give the estimates needed for the finite column length and the explicit lower bound. On a fixed enclosing ball use the outgoing spherical Dirichlet-to-Neumann operator and the zero own-wall trace space \(X\), with squared norm
\[
             \|\psi\|_{X_t}^2=\|\psi\|_{H^1}^2+t\int_W\rho|\psi|^2 .
\]
The outgoing variational form has a uniformly bounded inverse \(X_t^*\to X_t\) for all sufficiently large \(t\). Otherwise take unit vectors with residual tending to zero. Extend by zero across \(A\), pass to a weak \(H^1\) and strong \(L^2\) limit, and test on the zero-extended functions in \(E\). The limit vanishes in the entire filled set, and in \(E\) it solves the homogeneous outgoing Dirichlet equation. The exposed boundary is Lipschitz by the true transverse crossing charts of reference 27, or smooth in the strict nested case. Exterior uniqueness gives zero. The real part of the form then forces the \(X_t\) norm to tend to zero, since the real part of the outgoing sphere form is bounded above by a constant times the squared boundary \(L^2\) norm and the boundary traces converge strongly in \(L^2\). This contradicts normalization. The same argument with fixed plane forcing gives convergence to the exterior hard solution in free annuli. For the matched incidence its limit on \(E\) is the true common physical field.

Let \(U_E^0\) extend that common total by zero into the fill. In the equation for \(U_t-U_E^0\), the forcing is a surface distribution on \(\Gamma_B\cap G_A\cap\partial E\) with bounded density given by the genuine pressure of \(B\). Tests vanish on \(\Gamma_A\) and the exposed rims have surface measure zero. For every \(\psi\in X\) the zero extension gives a function on all of \(B\), with \(\|\psi\|_{L^2(B)}\le\|\psi\|_{L^2(W)}\). The multiplicative trace inequality on the smooth material \(B\) gives
\[
 \|\psi\|_{L^2(\Gamma_B)}^2
 \le C\|\psi\|_{L^2(B)}\|\psi\|_{H^1(B)}
 \le C' t^{-1/2}\|\psi\|_{X_t}^2.
\]
It follows by integrating the normal derivative of a cutoff times \(|\psi|^2\) on a collar and extending by density. The forcing has \(X_t^*\) norm \(O(t^{-1/4})\), hence \(\|U_t\|_{L^2(W)}=O(t^{-3/4})\). For the adjoint total at direction \(-\theta\), and for all fixed angular derivatives of its incidence, the sphere forcing has bounded \(X_t^*\) norm. Its \(L^2(W)\) norm is \(O(t^{-1/2})\). Bilinear Green's formula differentiating the repulsive potential gives
\[
       \dot F_t(\theta)=-\int_W\rho\,U_t^d U_t^{-\theta},
\]
which yields the stated integrable angular speed.

The sesquilinear Green identity on the same real problem gives
\[
       -\dot F_t(d)+ic\langle F_t,\dot F_t\rangle
               =\int_W\rho|U_t|^2.
\]
Integrate the real part and use the common forward value at both endpoints. The volume equation is \(u=(I+tK)\sqrt\rho U_t\), so the work exceeds \(\|u\|^2\int_0^\infty(1+t\|K\|)^{-2}dt\). The field is nonzero on an open part of \(W\) by continuation to its traveling plane. Constant-speed parametrization of the rectifiable loop, subtraction of its mean, the periodic Wirtinger inequality and Cauchy–Schwarz give the length bound. At a finite return the total vanishes on both the own and accessible boundary of each component of \(W\). Real-level truncations compactly in the component give its quadratures in \(H^1_0\). A real linear relation there would continue through the bounded real potential to an impossible relation of the incident quadratures at infinity. This gives the multiplicity assertion. Native records 72-HW1–2.

# Proposition 192. A single positive filling with infinitely many independent Taylor coefficients

## statement

With \(W\) as in Proposition 191, a residual set of bounded real weights with strictly positive essential infimum has the property that every finite list \(\dot F_0,\ldots,F^{(n)}_0\) is complex linearly independent. Thus the full measurement along one returning positive filling can have infinite complex affine dimension on every initial interval.

## proof

In any small ball compactly inside \(W\) choose \(n\) distinct points \(x_j\) with \(U_A^d(x_j)\ne0\). By point-source reciprocity, \(K_j(\theta)=U_A^d(x_j)U_A(x_j;-\theta)\) are independent as angular functions. Indeed a linear dependence would give zero far field for a linear combination of true Dirichlet Green functions with independent point poles. Rellich continuation up to each pole forces its coefficient to vanish. Choose \(n\) angular evaluations witnessing independence.

Give balls of common radius \(\epsilon\) about these points distinct positive strengths \(s_j\), initially zero elsewhere. The volume Born series at zero strength gives its coefficient of degree \(m\) by integrating
\((-1)^m U_A(x;-\theta)\rho(R_A^+\rho)^{m-1}U_A^d\).
Scale each ball to the unit ball. The Green kernel inside one ball has singular part \(1/(4\pi|x-y|)\) and bounded remainder. Between distinct balls it is bounded. The coefficient at the chosen evaluations is consequently
\[
 (-1)^m \epsilon^{2m+1} C_m\sum_j s_j^m K_j
       +O(\epsilon^{2m+2}),\qquad 1\le m\le n ,
\]
where \(C_m>0\) is the integral of a chain of \(m-1\) Newton kernels on \(m\) unit balls, finite by the uniform one-ball row integral. Every nonsingular link costs a further power of \(\epsilon\), as does a first error of the smooth end fields. The Vandermonde matrix and the chosen evaluations give a nonzero determinant at a small finite radius. Adding a sufficiently small positive constant throughout \(W\) preserves it. The determinant is a continuous polynomial of the bounded real weight. Restriction to a segment from any positive weight to this witness proves open density for each \(n\). Baire's theorem gives the assertion. Concentric spheres with radii \(\pi/k,2\pi/k\) and the entire regular incident \(j_0(k|x|)\) give an exact auxiliary example of equal endpoints with infinite Taylor rank. The original plane is a separate requirement. Native record 72-HW3.

# Proposition 193. Concentration at both antipodal directions for one approaching repulsive contrast

## statement

Under the hypotheses of Proposition 191, form the relative unitary \(V_t=S_{A,t\rho}^*S_E\). At every sufficiently small positive \(t\) it has two orthonormal smooth eigenchannels \(v_1,v_2\) with nonidentity eigenvalues \(\lambda_j\). Put \(\eta_j=|\lambda_j-1|\) and \(N_t=\log(1/t)/\log\log(1/t)\). For appropriate choices at each \(t\),
\[
 b\,t/N_t^2\le\eta_j=o(t),\qquad
 \sqrt{\eta_1\eta_2}\,
 |v_1(d)v_2(-d)-v_1(-d)v_2(d)|\ge a\,t
\]
for constants \(a,b>0\). The frequency is the original fixed real \(k\). In a crossing this holds on each proper side even with hidden fluid.

## proof

Write \(H_tg=\sqrt\rho U_{A,t}^g\) on \(W\). Reference 107 gives \(S_t^*\dot S_t=-icH_t^*H_t\). The hard-hull and phase-count proofs in native 42-family give finite \(M=c\int_0^\infty\operatorname{tr}(H_t^*H_t)dt\). Starting the increasing path at strength \(t\), the sum of the terminal nonidentity clockwise angles of \(V_t\) is bounded by \(M\). Thus at most \(M/\pi\) eigenvalues lie in the counterclockwise open half-circle, including multiplicities. The angular parts \(V_t-I\) are locally analytic in \(t\) and smoothing. Choose \(\gamma\ge0\) so the second scalar zero of
\[
              A_t=-\Im V_t+\gamma(V_t-I)^*(V_t-I)
\]
lies outside the spectrum at zero parameter and remains in a gap. The negative index is uniformly bounded and near the identity the nonzero eigenvalue magnitudes of \(A_t\) and \(V_t-I\) are comparable.

Let \(K_2=\ker(V_0-I)\cap L^2\). Injection on any true zero component gives finite dimension. Both \(\delta_d\) and the time-reversal incidence \(\delta_{-d}\) plus its regular correction belong to the distributional kernel. From each subtract its \(K_2\) projection for the positive form \(\langle H_0\cdot,H_0\cdot\rangle\), writing \(f_+,f_-\) for the residuals. This form is positive by continuation in the own fluid and uniqueness of the incident and outgoing splitting. Its Gram on these residuals is positive definite by the different atoms. On matched distributions the derivative of \(A_t\) at zero pairs as \(-c\langle H_0 f,H_0 g\rangle\), because \(\dot V_t=icH_t^*H_t V_t\). The correction quadratic in \(V_t-I\) has zero first derivative on matched arguments.

For a negative eigenvalue approaching zero write \(h_j>0\) for its magnitude, \(e_j\) for an orthonormal eigenvector and \(z_j\) for its two evaluations against \(f_\pm\), using a common conjugation convention. For some \(a_0>0\),
\[
                       \sum_j h_j z_j z_j^*\ \ge\ a_0t I_2.
\]
Indeed the matrix of \(A_t\) on the two residual distributions is negative definite to first order. After adding back its finite smooth negative part, the positive remainder is positive on distributions by smoothing those arguments. The negative eigenvalues separated from zero at \(t=0\) contribute \(O(t^2)\). Their gap contour projection sends each \(f_i\) to \(O(t)\) in \(L^2\) by the resolvent formula and \(A_t f_i=O(t)\) there. For the remaining eigenvectors any weak limit lies in \(K_2\). Orthogonality of the chosen residuals against \(K_2\) and the eigen-equation now give \((h_j/t)|z_j|=o(1)\), uniformly on this bounded finite list. Choose \(\epsilon(t)\downarrow0\) sufficiently slowly. Terms with \(h_j\ge\epsilon(t)t\) contribute \(o(t)\).

The angular estimate of native 41-radical gives \(\|e_j\|_\infty\le C N_{h_j}\). In the present hard-hull case represent outgoing far fields on a smooth sphere outside the entire housing. The uniform trace bound there, and reciprocity for adjoints, give degree-\(n\) spherical approximants with error \(C^{n+1}/n!\) on unit angular inputs. The normal derivative term in the sphere formula has the same bound after enlarging \(C\). Divide the approximation error by the nonidentity eigenvalue gap in \((V_t-I)e_j\), and use the spherical addition formula on the low harmonics, choosing \(n\) a large constant times \(N_{h_j}\). This proves the estimate. As \(f_\pm\) each consist of an atom and an \(L^2\) density, \(|z_j|\le C'N_{h_j}\). Taking \(b>0\) sufficiently small disposes of all \(h_j<b t/N_t^2\) with cost less than \(a_0t/4\). For the retained rows \(\sqrt{h_j/t}\,z_j\) the smaller singular value is bounded below. Replacing both evaluations by the atom alone changes the matrix norm by \(O(\sqrt{\epsilon(t)})\). Cauchy–Binet and the bounded number of rows produce the asserted pair and determinant. Neither smoothness of individual eigenvectors nor finite dimensionality of the regular kernel gives a uniform upper bound on this determinant as the gaps vanish. Native record 72-HW4.

