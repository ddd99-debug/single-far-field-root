# A real folded observation of the actual outgoing solution

MT author theorem. This note proves the nonlinear bound; **sp3-symbol.md** computes the principal term and **sp3-inverse.md** gives the local inverse including its finite-dimensional defect. We use a fixed positive frequency, the prescribed unit plane \(p(X)=\exp(ikd\cdot X)\), one true sound-soft obstacle, and the whole outgoing Dirichlet solution at every shape. No freely assigned field on a meridian is used.

## 1. Observation surface and choice of controls

Let \(D_0\) be an original legal smooth body, \(G_0=\mathbb R^3\setminus\overline D_0\), and write \(U_0\) for its true exterior total. Let \(s\in\mathbb T_l=\mathbb R/l\mathbb Z\) parametrize a smooth closed generating curve. In the standard case, use cylindrical coordinates \((\rho,\phi,t)\) around a line in the mirror plane with \(x=\rho\cos\phi\), and put
\[
 X(s,\phi)=(\rho(s),\phi,t(s)),\qquad
 \rho(s)\ge c>0,\quad |\rho'(s)|^2+|t'(s)|^2=1 .
\]
Assume a smooth embedded observation torus in \(\overline G_0\), with finitely many full disjoint contact circles in the sense of parameter curves \(\phi=\phi_i\), and a positive clearance off any small neighborhoods of those curves. We only need the following local assumptions, which allow smooth changes of the observation torus in real space such as composing the coordinates with a smooth inversion away from its pole.

Near branch \(i\) write \(z=\phi-\phi_i\), \(X_i(s,z)=X(s,\phi_i+z)\), and choose a smooth unit normal \(n_i(s,z)\) pointing to the fluid at contact. Use disjoint tubular coordinate patches
\[
                \mathcal X_i(s,z,y)=X_i(s,z)+y n_i(s,z)
\]
throughout which the **actual** wall is the graph \(y=-z^2 A_i(s,z)\), \(A_i\) smooth, \(A_i\ge c>0\), fluid above. Tubes may be taken smaller as needed. The only part of the observation surface meeting such a tube is its own chart at \(y=0\). More generally separate observation patches integrated in the same \(s\) variable suffice if their physical contact neighborhoods are disjoint and all other observations have positive clearance. The metric \(g_i\) of \(X_i(s,z)\) is positive definite, and the normal coordinate \(y\) measures physical length.

Consider
\[
       F(a)(s)=\int w(s,\phi) U_a(X(s,\phi))\,d\phi,                \tag{F1}
\]
with fixed smooth weight, in particular \(w=\cos\phi\). In each contact patch put \(D_s=-i\partial_s\) and prescribe the wall
\[
      y=-z^2\{A_i(s,z)+\chi_i(z)(e^{-z^4D_s^2}a_i)(s)\}.           \tag{F2}
\]
Here \(\chi_i=1\) near zero and is smooth with compact support in a smaller \(z\) interval. Each \(a_i\) is **real**. This is a specific smooth extension of the varied quadratic coefficient at the tip, using smoothing length \(z^2\). Large changes or a variation constant along the entire angular section are not asserted to obey the estimates below. The rest of the wall is unchanged. At \(z=0\) the same observation point and tangent plane remain fixed. If \(\|a\|_\infty\) is small the gap remains positive for \(z\ne0\), by contraction of the heat kernel in sup norm. With smaller controls in the norm below the entire shape varies by a compactly supported diffeomorphism. Hence all original topological conditions persist. For smooth controls the walls are smooth.

For an integer \(m\ge2\), \(0<\alpha<1/2\), set
\[
 r=m+\alpha,\qquad b=r+3/2=m+1+(\alpha+1/2),\qquad
 \mathcal X=(h^r(\mathbb T_l;\mathbb R))^J,\qquad
 \mathcal Y=h^b(\mathbb T_l;\mathbb R^2).
\]
Here \(J\) is the number of branches and \(h^{n+\beta}\) is the closure of smooth functions in \(C^{n,\beta}\) for \(0<\beta<1\). Identify the complex output with its real and imaginary parts. The conclusion is that (F1) is real analytic in a ball about zero as a map
\[
                              F:\mathcal X\longrightarrow\mathcal Y . \tag{F3}
\]
In particular there are \(C,R>0\) such that for \(\|a\|,\|a'\|\le R/2\)
\[
 \|F(a')-F(a)-DF(a)[a'-a]\|_{\mathcal Y}\le C\|a'-a\|_{\mathcal X}^2,
 \quad
 \|DF(a')-DF(a)\|_{\mathcal X\to\mathcal Y}\le C\|a'-a\|_{\mathcal X}.       \tag{F4}
\]
There is no loss in either endpoint exponent in these two bounds. The nonsmooth Banach-space shapes are only an intermediate extension for inversion. The smoothness recovery in **sp3-inverse.md** is required for applications to the original class.

R1768, Proposition 273 concerns an angular average of *complex continuations* from a two-dimensional wall at ordinary contact. R1904, Proposition 331 varies the wall in a differentiated quotient integrated on those complex contours. The real observation (F1), its one-dimensional control and the smoothing in (F2) use neither of those analytic continuation inputs.

## 2. Fixing the observation exactly while gaining one derivative

Write \(A=A_i\) and \(a=a_i\) temporarily. Use a smooth cutoff \(\zeta_i(z,y)\) supported inside the tube, equal to \(\chi_i(z)\) on the affected part of the original wall; for instance multiply \(\chi_i(z)\) by a \(y\) cutoff equal to one around all those wall points. Define
\[
 \begin{split}
 \Psi_a:\quad (s,z,y)&\longmapsto(s,z,y+H(s,z,y)),\\
 H(s,z,y)&=\frac{y\zeta_i(z,y)}{A(s,z)}
       \left[e^{-\lambda(s,z,y)D_s^2}a\right](s),
 \qquad
 \lambda(s,z,y)=\frac{y^2+z^4}{1+A(s,z)^2}.                         \tag{F5}
 \end{split}
\]
Variable-time Fourier multipliers here mean evaluation at the indicated time *after* applying the constant-time multiplier. In particular on \(y=-z^2 A\) the time is exactly \(z^4\), giving (F2). Every \(y=0\) point is fixed. Elsewhere use the identity. The definition is understood for real data as a physical diffeomorphism via \(\mathcal X_i\). For complex data we use the transformed equation in the fixed real coordinate patches with its coefficients as explained in §3.

The estimate used below is
\[
 \|H\|_{C^{m+1,\alpha}}\le C\|a\|_{C^{m,\alpha}} .                  \tag{F6}
\]
There is also a local higher derivative bound. On any patch with \(|y|+z^2\asymp d_0\), \(0<d_0\le1\), one has
\[
          \|D^{m+1+j} H\|_\infty
                   \le C_j d_0^{\alpha-j}\|a\|_{C^{m,\alpha}},
                   \qquad j\ge1.                                   \tag{F7}
\]
Here \(D^k\) comprises all derivatives in the three real coordinates. All constants are uniform on the fixed neighborhood.

For a proof take a smooth even dyadic Fourier partition on the circle. On the band of physical frequencies \(|\xi|\asymp L=2^n\ge1\), the piece \(a_L\) has norm \(\|a_L\|_\infty\le C L^{-r}\|a\|_{C^r}\). This follows by writing the band cutoff on the \(m\)-th derivative of \(a\) with a factor \((i\xi)^{-m}\), subtracting its value at the evaluation point in the mean-zero kernel, and using its \(\alpha\)-moment. For these cutoffs the estimates follow by scaling a smooth compactly supported symbol on the line and periodizing its rapidly decreasing inverse transform.

Insert a slightly enlarged smooth frequency cutoff equal to one on that band. For each derivative of total order \(j\) on the multiplier in (F5), including differentiations of \(e^{is\xi}\), its operator from the band sup norm to the output sup norm at \((s,z,y)\) is bounded by
\[
                C_j L^{j-1}\exp[-c L^2(y^2+z^4)] .
\]
Indeed rescale frequency by \(L\), \(y\) by \(L^{-1}\) and \(z\) by \(L^{-1/2}\). The leading factor \(y\) provides \(L^{-1}\); each differentiation costs at most \(L\), and the rescaled polynomial factors are absorbed in the exponential. The same bound holds for up to two derivatives of the scaled frequency symbol, after removing \(e^{is\xi}\). This gives the kernel \(L^1\) estimate by two integrations by parts on the line and periodization, with output parameters frozen. The finitely many low frequencies obey ordinary smooth bounds. Consequently the \(m+1\) derivatives of the bands have sup norms \(O(L^{-\alpha})\), and their next derivatives \(O(L^{1-\alpha})\). Splitting differences at the reciprocal separation proves (F6); retaining the exponential in the higher bounds gives (F7). The proof also gives (F6)–(F7) for all derivatives in auxiliary smooth parameters of the cutoff and of the positive factors multiplying \(y^2,z^4\) in the heat time. For real data small in \(\mathcal X\), (F6) ensures a uniformly invertible near-identity diffeomorphism.

## 3. The pulled-back full exterior inverse

In Cartesian variables (F5) is \(X\mapsto X+H n_i(s,z)\) in each support. The dependence on \(a\) is linear there even if the underlying wall is merely smooth. Put
\[
     J_a=\det D\Psi_a,\qquad B_a=J_a(D\Psi_a)^{-1}(D\Psi_a)^{-t},
 \qquad L_a u=\operatorname{div}(B_a\nabla u)+k^2J_a u .
\]
These are rational functions of the first derivatives of the displacement near the identity. For complex values use ordinary transpose, without conjugation of the variable coefficients. Thus \(B_a-I,J_a-1\) are analytic into \(C^{m,\alpha}\) for sufficiently small complex parameters, and supported in a fixed bounded set. On real shapes \(V_a=U_a\circ\Psi_a\) has zero trace on the fixed wall and solves \(L_a V_a=0\). Its incident plane at infinity is exactly \(p\), because the map is the identity outside the support.

Let \(\mathcal R\) denote the outgoing inverse of \(\Delta+k^2\) with zero Dirichlet trace on the fixed exterior, on sources supported in this fixed bounded neighborhood. It maps \(C^{m-1,\alpha}\) sources boundedly into \(C^{m+1,\alpha}\) on a larger bounded neighborhood up to the physical wall. One justification is to use the exact spherical outgoing Dirichlet-to-Neumann boundary form on an enclosing ball. The coercivity after a mass shift, compactness and outgoing uniqueness argument is given in **sp-screen.md** §6, with the general \(k\) case by scaling. This gives the \(H^1\) bound on the larger ball. Boundary and interior Schauder estimates on smaller balls with smooth physical wall give the claimed bound, first using local \(H^2\) regularity and the embedding into continuous functions for the sup norm. No inverse at an interior eigenvalue or auxiliary incident field is involved.

Restrict to a bounded region large enough to contain the supports and observations with a collar. Extending the perturbation source by zero near the outer truncation, the equation is
\[
                           V_a=U_0-\mathcal R (L_a-L_0)V_a .
\]
By (F6), \(\mathcal R(L_a-L_0)\) has norm \(O(\|a\|_{\mathcal X})\) on \(C^{m+1,\alpha}\) of that fixed region. Inverting by a convergent series gives analyticity and a uniform bound for \(V_a\) there on a fixed small complex ball. On the real ball the pulled-back solutions are the actual full exterior solutions by exterior uniqueness.

## 4. Half a derivative from the angular integral

We need a bound uniform over the *complex* ball, including the two sides of every angular tip. At \(X_i(s,z)\) for \(0<|z|\ll1\) the distance to the fixed wall is comparable to \(d_0=z^2\), by the graph and smooth coordinates. On a ball of radius \(c d_0\) there one has \(|y|+z^2\asymp d_0\). We claim
\[
                |D^{m+2} V_a(X_i(s,z))|\le C d_0^{\alpha-1}.     \tag{F8}
\]
This estimate concerns the pulled-back field on the fixed domain. It is stronger than a bound obtained by differentiating the global sup estimate alone.

Use a multi-index \(|\beta|=m+1\) and put \(W=\partial^\beta V_a\) on this interior ball. All fields and coefficients are smooth there by (F7) and interior regularity. The differentiated equation has the form
\[
     \operatorname{div}(B_a\nabla W)=-\operatorname{div}G-H_0,\qquad
 G=\sum_{0<\gamma\le\beta}\binom{\beta}{\gamma}
       (\partial^\gamma B_a)\nabla\partial^{\beta-\gamma}V_a,\qquad
 H_0=k^2\partial^\beta(J_a V_a).
\]
Write \(\|\,\cdot\,\|_{\alpha,d_0}\) for the sup norm plus \(d_0^\alpha\) times the \(\alpha\)-Hölder seminorm on that ball. For each \(B_a,J_a\) the derivatives through order \(m\) are bounded in this norm, and the order \(m+1\) derivatives have norm \(O(d_0^{\alpha-1})\). The latter follows by (F7) for \(j=1,2\), the product rule and the scaled mean value estimate. As \(\|V_a\|_{C^{m+1,\alpha}}\) is bounded,
\[
                   \|G\|_{\alpha,d_0}+\|H_0\|_{\alpha,d_0}
                        \le C d_0^{\alpha-1}.
\]
Rescale the ball to fixed radius. The oscillation of \(W\) is \(O(d_0^\alpha)\) by the global bound. Subtract its center value and use the interior \(C^{1,\alpha}\) estimate for divergence form with right side \(-\operatorname{div}(d_0 G)-d_0^2H_0\) in the rescaled variables. The rescaled first derivatives of \(W\) are \(O(d_0^\alpha)\) on a smaller ball. This proves (F8). The estimate applies to the two real components with complex coefficients because the matrices are small \(C^\alpha\) perturbations of the identity. Equivalently apply interior estimates to the real system with uniformly strongly elliptic principal part, whose symmetric quadratic form is a small perturbation of two copies of the identity. The bounded lower order term has already been included in \(H_0\).

Since \(\Psi_a\) fixes the observation, use \(V_a\) in (F1). For \(|\Delta s|=t\ll1\), differentiate \(m+1\) times in \(s\) and split the difference of the integrals near each tip. In \(|z|\le\sqrt t\) the integrand difference is bounded by \(C t^\alpha\) from the fixed-domain estimate and the smooth charts. Outside this strip near the same contact it is at most \(Ct |z|^{2\alpha-2}\) by (F8). Away from all contacts the cost is \(O(t)\). Thus the difference is bounded by
\[
          C t^{\alpha+1/2}+C t\int_{\sqrt t}^{c_1}z^{2\alpha-2}\,dz
                        +O(t)\le C' t^{\alpha+1/2}.                 \tag{F9}
\]
Both the strict upper bound \(\alpha<1/2\) and the \(z^2\) smoothing length matter. In particular no borderline Lipschitz estimate at \(\alpha=1/2\) is being used.

## 5. Analyticity at the endpoint norm

For the analytic extension take one complex scalar output (F1) without splitting into real parts, and restrict later to real \(a\). The Neumann expansion of §3 gives complex analyticity into the weaker \(C^{m+1,\alpha}\) norm. Section 4 gives local boundedness in \(C^b\) on the same complex ball. Here is a direct way to pass to the stronger norm. At a base point inside a smaller ball apply the one-variable Cauchy formula along each complex line of unit direction. Estimate every derivative evaluation through order \(m+1\) and every normalized Hölder difference of those derivatives under the Cauchy integral using (F9). The homogeneous Taylor coefficients of order \(j\) therefore have \(C^b\) norm bounded by \(C R_0^{-j}\) in every unit direction, with \(R_0\) any fixed smaller line radius. Polarization makes them continuous multilinear maps with values in the stronger space. Their Taylor series converges there on a smaller ball and agrees with the weak-space map. This proves the stronger analyticity. At smooth controls the output is smooth by fixed-wall regularity. Taking limits of smooth controls now proves (F3) on the little Hölder spaces and the same argument gives the claimed bounds (F4). More explicitly, a uniform bound \(M\) on the strong output norm on a ball of radius \(R\) gives a second differential bound \(C M/R^2\) on the concentric half ball by Cauchy estimates and polarization, with an absolute constant \(C\). This supplies the quadratic remainder even when arbitrarily high frequencies of a small shape variation are present.
