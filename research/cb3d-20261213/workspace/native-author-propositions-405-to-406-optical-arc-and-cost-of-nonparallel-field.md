# Proposition 405. The exact cost of a nonparallel limiting boundary response

## statement

Let \(A\) be any original body. Use real smooth normal graphs \(h_i\to0\) in \(C^\infty\), with no restriction on support, and scales \(\tau_i\downarrow0\). Suppose
\[
        W_i=(U_{A_i}-U_A)/\tau_i\ \longrightarrow\ w_g
                      \quad\text{in }C^\infty_{\rm loc}(G_A)
\]
for smooth complex Dirichlet data \(g\), in the notation of Proposition 404. Write \(x=y+t\nu(y)\) in a fixed smooth tubular collar of \(\Sigma=\partial A\), \(a_i(y)=\max(h_i(y),0)\). On a wall patch \(O\) suppose for some fixed finite \(M\ge0\) and constants \(C,t_0>0\),
\[
       |W_i(y+t\nu(y))|\le C(t-a_i(y))^{-M},
              \quad y\in O,\quad a_i(y)<t<t_0 .                   \tag{405.1}
\]
Then \(\Im(\bar q g)=0\) pointwise on that patch. On a patch left unchanged for all large \(i\) satisfying (405.1) one has \(g=0\) there.

Conversely if \(\Im(\bar q g)=0\) on the complete wall, such a sequence exists with \(M=0\) on the complete collar, including convergence of the entire scaled angular pattern in \(C^\infty\). Thus the larger family in Proposition 404 necessarily loses **every** fixed polynomial bound in every collar patch of nonparallel response, even with freely moving whole walls.

## proof

Write \(V_i=\tau_i W_i\). In a slightly smaller full collar all derivatives of the unscaled individual solutions on their respective closed exterior sides have uniform bounds of every fixed order. This follows by the fixed collar pullback and smooth elliptic estimates as in (404.4), since the shapes converge in \(C^\infty\). On the common side, for each \(\epsilon>0\) we have
\[
     |V_i|+|\partial_t V_i|\le C_\epsilon\tau_i^{1-\epsilon}
                        \qquad (a_i\le t\le t_0/2).                \tag{405.2}
\]
Indeed use one-sided polynomial interpolation on each normal ray with equally spaced sample points \(t+j\tau_i^\gamma,\ j=1,\ldots,L\), choosing \(0<\gamma<\epsilon/(M+1)\). By (405.1) the interpolant and its first derivative at \(t\) cost at most \(C_L\tau_i^{1-\gamma(M+1)}\). The error is at most \(C_L\tau_i^{\gamma(L-1)}\) by Taylor's theorem and the uniform high derivative bound. Take \(L\) large. No smoothness of the maximum function \(a_i\) is required.

On any compact smaller patch with \(|q|\) bounded below, (405.2) implies
\[
              |h_i|=O(\tau_i^{1-\epsilon}),\qquad
      V_i(y+a_i\nu)=-h_i q+O(\tau_i^{2-2\epsilon}).
\]
For positive displacement use the trace of \(-U_A\) at \(t=h_i\). For negative displacement the derivative of \(U_{A_i}\) at \(t=0\) is \(q+O(\tau_i^{1-\epsilon})\) by (405.2), and its value at \(t=h_i\) is zero. Taylor expansion first gives the size bound and then the stated error in either case. Choose \(\epsilon=1/4,\ T_i=\tau_i^{2/3}\). Then \(a_i=o(T_i)\) uniformly there, and (405.2) gives
\[
                  W_i(y+T_i\nu)=-\tau_i^{-1}h_i q+o(1)             \tag{405.3}
\]
uniformly on that patch. For an unchanged patch one obtains \(W_i(y+T_i\nu)=o(1)\) directly, without a pressure condition.

We show the left side of (405.3) converges distributionally to \(g\) there. For any smooth test \(\varphi\) compactly supported in the smaller patch, construct a function \(\Psi_i\) above \(t=T_i\) with zero trace, normal coordinate derivative \(\varphi\) there, and with
\((\Delta+k^2)\Psi_i=O((t-T_i)^{L_0})\)
uniformly, \(L_0>M+1\). Use a polynomial in \(t-T_i\) with smooth coefficients obtained recursively by setting successive equation derivatives to zero, and a fixed cutoff to stay inside the patch and collar. The coefficient of the second normal derivative is one. These tests converge smoothly in the shifted coordinates to the same construction at zero. Green's formula pairs the trace of \(W_i\) against \(\varphi\) on the parallel surface with the negative volume pairing of \(W_i\) against \((\Delta+k^2)\Psi_i\). The test can include the inverse surface Jacobian to give the original wall measure. Since \(a_i\le T_i\), the integrand is dominated by \(C(t-T_i)^{L_0-M}\), and away from the limiting wall it converges by the assumed interior convergence. Applying the same Green formula at zero proves the distributional assertion. Reality of the displacement proves \(\Im(\bar q g)=0\) there, hence everywhere in \(O\) by continuity. The unchanged-patch assertion follows as well.

For the converse take the fixed smooth real speeds
\[
              f_j=-\frac{\Re(\bar q g)}{|q|^2+j^{-1}} .
\]
The linearized boundary data \(-q f_j\) are bounded in modulus by \(|g|\) and converge to \(g\) almost everywhere, since the pressure zero set has area zero by Proposition 401. The corresponding outgoing fields converge on interior compact sets, and their far fields converge smoothly, by the smooth receiver kernels. For each fixed \(j\) take \(h=\tau f_j\) with \(\tau>0\) sufficiently small. The normalized change converges on those same observation sets to the linearized field by (404.4). The normalized value on \(t=\max(h,0)\) differs from \(-q f_j\) by \(o_j(1)\) as \(\tau\downarrow0\), directly by smooth boundary dependence and Taylor expansion on each side.

Fix a small outer parallel surface \(t=t_0\). Along a diagonal sequence with decreasing scales the two boundary values of the normalized change on the common collar are therefore uniformly bounded. The common collar has a uniform maximum estimate for the Helmholtz equation. Indeed \(\cos(\lambda(t-t_0/2))\) is bounded below by a positive constant and has strictly negative \((\Delta+k^2)\)-image if \(\lambda>k\) is chosen first and \(t_0\) sufficiently small, since \(\Delta t\) is bounded. Divide each real quadrature by this positive function and apply the elementary maximum test at an interior extremum. The values extend continuously to the possibly nonsmooth lower graph. This proves the uniform bound with \(M=0\). Choose the scales to control successively all graph and observation seminorms, giving the required sequence.

# Proposition 406. A full optical arc with a genuine hard tangent at a point of total exclusion

## statement

Take the true centered ball of any radius \(a>0\) at the prescribed plane and its full pattern \(F\). Define
\[
         z(t)=e^{-2ika}\frac{e^{i\alpha t}-1}{i\alpha},
                         \qquad \alpha=\frac{k}{2\pi}.
\]
All patterns \(F+z(t)\) satisfy the exact optical identity. Wherever \(z(t)\ne0\), none is realized by **any** admissible hard obstacle. Nevertheless, for every radius outside a discrete exceptional set there is a sequence \(t_i\downarrow0\) along which the full patterns of smooth real graphs \(A_i\) converging to that ball in \(C^\infty\), with all changes confined to shrinking neighborhoods of one pole, satisfy
\[
 \begin{split}
 F_{A_i}&=F+z(t_i)+o(t_i) &&\text{in } C^\infty(S^2),\\
 U_{A_i}&=U_A+z(t_i)\frac{e^{ik|x|}}{4\pi |x|}+o(t_i)
                                      &&\text{in } C^\infty_{\rm loc}(G_A).
 \end{split}
\]
For **any** sequence of smooth graphs converging smoothly and giving the second expansion, with no support restriction, and every nonempty wall patch and \(M\ge0\), the supremum of \((t'-a_i(y))^M |U_{A_i}-U_A|/t_i\) in the common collar of that patch tends to infinity, with \(t'\) the normal coordinate and \(a_i\) as in Proposition 405.

## proof

The degree-zero projection of \(F\) is \(-(4\pi/k)e^{-ika}\sin(ka)\), by cancelling the radial mean \(\sin(kr)/(kr)\) of the prescribed plane on the sphere by an outgoing spherical wave. Thus
\[
       -z+\frac{ik}{8\pi^2}\int_{S^2} z\bar F=-e^{2ika}z.
\]
The exact optical identity after adding \(z\) reduces to
\(\Im(e^{2ika}z)= k|z|^2/(4\pi)\), satisfied by the displayed arc. Every change by a constant preserves the quadratic-factorial type and its value \((ka)^2/4\). Proposition 224 therefore forces any realizer to be exactly this same ball, precluding a nonzero change.

The value of the true pressure at the pole \(ad\) is real analytic in \(a>0\), by rescaling the domain to the unit sphere and varying \(ka\) in the fixed invertible exterior solution, or by its normally convergent separated spherical series locally at positive \(ka\). It is \(1/a+O(k)\) as \(ka\to0\). For example in the separated pressure series the \(\ell\)-th coefficient is \(-ik(2\ell+1)i^\ell/((ka)^2 h^{(1)}_\ell(ka))\) by the radial Wronskian, giving \(e^{-ika}/a\) at degree zero. For small real \(s=ka\), \(|h_\ell^{(1)}(s)|\ge (2\ell-1)!!\,s^{-\ell-1}\), by the outgoing finite Hankel polynomial for \(|s h_\ell^{(1)}|^2\) with all coefficients nonnegative. To see this, the equation for \(v=s h_\ell^{(1)}\) gives \((|v|^2)'''+4(1-\ell(\ell+1)/s^2)(|v|^2)'+4\ell(\ell+1)|v|^2/s^3=0\). Starting at the constant one, successive even inverse-power coefficients have ratio \((2j-1)(\ell(\ell+1)-j(j-1))/(2j)\) up to \(j=\ell\), the odd ones zero. The final coefficient is \(((2\ell-1)!!)^2\), proving the tail bound. The possible pole zeros are therefore discrete. At every other radius rotation invariance makes the phase critical there.

Apply Proposition 404 with \(g=e^{-2ika} e^{ika}/(4\pi a)\), the constant trace of the indicated monopole times \(z'(0)\). Its far field \(z'(0)\) satisfies (404.3) and hence \(g\) satisfies (404.1). This proves both expansions. The trace \(g\) is nonzero constant and cannot be parallel to \(q\) on any open patch by Cauchy uniqueness for the corresponding real quadrature. Thus a bounded subsequence of any one of the indicated weighted suprema would contradict Proposition 405.
