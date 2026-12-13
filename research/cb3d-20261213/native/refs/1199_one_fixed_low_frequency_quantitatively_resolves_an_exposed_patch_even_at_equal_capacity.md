# Low-frequency resolution of a private boundary patch by fixed ordinary receivers, including equal capacities

## Statement

Use the three-dimensional sound-soft setting, \(e^{ikr}/(4\pi r)\) far amplitude and the physical unit plane \(e^{ikd\cdot x}\). In a common ball of radius \(R\), assume the two original bodies have the following one local witness after translating and scaling that ball to \(B_1\) and possibly exchanging \(C,D\). Fix \(0<\tau\le r\le1/8\). For some \(y\in\partial D\) and unit \(n\), \(B(y-rn,r)\subset D\), \(B(y+rn,r)\subset G_C\cap G_D\), and \(B(y,r)\subset G_C\). The center \(y+rn\) can reach the sphere of radius 2 by a path in \(\bar B_3\) remaining at least \(\tau\) from both materials. Each material, entire smooth wall and own exterior is connected. Any topology elsewhere and bounded joint-fluid components are allowed.

For every positive-area observation aperture \(P\subset S^2\) there exist an integer \(L\ge0\), a set of \((L+1)^2\) fixed receivers \(\Theta\subset P\), and \(c,\epsilon>0\), depending only on \(r,\tau,P\), such that
\[
 \max_{\theta\in\Theta}|F_C(\theta;d,k)-F_D(\theta;d,k)|
                      \ \ge\ c R(kR)^L,\qquad 0<kR\le\epsilon       \tag{1}
\]
for every pair in the class and every prescribed \(d\). This is a lower bound at the original single real frequency itself. It permits equal Newtonian capacities and equal low-order capacitary multipoles.

In the normalized coordinates let \(v_A^0\) be the exterior equilibrium *total*, zero on \(\partial A\) and tending to one at infinity. Use complex orthonormal harmonics on \(S^2\). Let \(u_{\ell m}^0\) denote the degree and order coefficient of \(v_C^0(3\omega)-v_D^0(3\omega)\), and \(f_{\ell m}(x,d)\) that of the corresponding dimensionless far amplitude difference at dimensionless frequency \(x=kR\) for these recentered shapes. For each fixed \(\ell,m\) one has
\[
 \lim_{x\downarrow0} x^{-\ell} f_{\ell m}(x,d)
     =4\pi(-i)^{\ell+1}\frac{i\,3^{\ell+1}}{(2\ell-1)!!}\,u_{\ell m}^0 .
                                                                         \tag{2}
\]
Here \((-1)!!=1\). The coefficient convergence is uniform over the indicated shapes and directions. The first nonvanishing static multipole for a fixed pair thus gives a one-frequency lower bound of that degree on a full angular measurement for all sufficiently small \(kR\). The number \(L\) in (1) bounds the first nonzero static degree throughout the class.

## Proof

Work at \(R=1\) with common center zero. On \(B_3\) put \(X_A=\{w\in H^1(B_3):w=0\ {\rm q.e.}\text{ on }\bar A\}\). The outer-sphere outgoing Dirichlet-to-Neumann operator \(T_x\) maps the outgoing trace to its derivative in the radially outward direction. At zero its spherical harmonic multipliers are \(-(\ell+1)/3\). Therefore
\[
 a_0(w,w)=\|\nabla w\|_2^2-\langle T_0\gamma w,\gamma\bar w\rangle
\]
is a Hermitian coercive norm squared on \(H^1(B_3)\), uniformly so on every \(X_A\), by the trace bound and the Poincaré inequality with outer trace (constants are controlled by that trace). Pairings written against conjugates are bilinear distribution pairings. Near \(x=0\), \(T_x-T_0\) is bounded holomorphic on \(L^2(\partial B_3)\), with norm \(O(|x|)\). One direct verification uses the spherical Hankel recurrence at argument \(w=3x\). Its order-zero multiplier difference in scaled units is \(iw\). Write \(b_\ell=w h^{(1)}_{\ell-1}(w)/h^{(1)}_\ell(w)\) for \(\ell\ge1\). The identity \(w(h^{(1)}_\ell)'/h^{(1)}_\ell=-(\ell+1)+b_\ell\) holds, \(b_1=w^2/(1-iw)\), and \(b_{\ell+1}=w^2/(2\ell+1-b_\ell)\). Consequently \(|b_\ell|\le2|w|^2\) for \(0<|w|\le1/4\), uniformly in \(\ell\), with removable limits at zero. The estimates also give operator holomorphy, for example by applying Cauchy bounds on a slightly larger disk. The factor \(1/3\) converts scaled multipliers to \(T_x\).

The plane load on the outer sphere is \(\partial_\nu p_x-T_x\gamma p_x\), with \(p_x=e^{ixd\cdot u}\). It differs from its \(x=0\) value by \(O(|x|)\) in \(L^2(\partial B_3)\), uniformly in \(d\), since \(T_0:H^1\to L^2\). In the weak equation relative to \(a_0\) the bulk and outer boundary perturbations are \(x^2(w,\phi)_{B_3}+\langle (T_x-T_0)\gamma w,\gamma\bar\phi\rangle\). Thus a Neumann series with one threshold for all \(X_A\) yields
\[
 \|U_A(x,d)-v_A^0\|_{H^1(B_3)}\le C |x|,\qquad
 \|v_A^0\|_{H^1(B_3)}\le C.                                         \tag{3}
\]
The totals use zero extension through their own material. The exterior harmonic solution giving (3) at zero is \(v_A^0=1-\)equilibrium potential. This step also bounds its outer trace and the physical trace at all small positive \(x\) uniformly in every admitted geometry.

We next show that some finite collection of low-degree coefficients of the difference of static traces on \(\partial B_3\) has norm bounded below uniformly. Otherwise one can choose a sequence with all coefficients of degrees at most \(j\) having combined norm \(<1/j\). The traces are uniformly bounded by (3); their differences then converge weakly to zero on that sphere, by completeness of the harmonics. In the exterior \(|u|>3\) the harmonic difference decays at infinity and hence its values tend locally uniformly to zero. For example, expand Dirichlet traces in spherical harmonics with radial multipliers \((3/|u|)^{\ell+1}\); the tails are uniformly small on compact subsets and the finitely many first coefficients tend to zero.

Choose convergent subsequences of the witness points and normals and Hausdorff-convergent compact path images with connected limit \(K\). It contains the limiting exterior tangent ball center and a point on \(|u|=2\). Put \(O=\{|u|>1\}\cup\{{\rm dist}(u,K)<\tau/3\}\cup B(y_*+rn_*,r)\). This is connected, every compact subset is eventually in both fluids, and the same holds for the \(C\) fluid on \(O\cup B(y_*,r)\). The proof uses the uniform clearance of the paths and convergence of the balls, with a finite open subcover on each compact subset. The harmonic totals satisfy \(0\le v_A^0\le1\). Interior estimates give locally uniform harmonic limits on the indicated sets. By the preceding exterior result the limits agree on \(O\) by unique continuation. Outside \(B_1\) the \(C\) limit is at least \(1-1/|u|>0\) by inclusion monotonicity of the equilibrium potential. Its nonnegative harmonic continuation across \(B(y_*,r)\) is positive at \(y_*\) by the strong maximum principle. Within the exterior tangent ball the \(D\) limit is at most \(1-r/|u-(y_*-rn_*)|\), by comparison with the interior tangent ball, and this upper bound tends to zero as \(u\to y_*\) from that side. This contradicts the equality on \(O\). There are therefore \(L<\infty,\gamma>0\) for which \(\|P_{\le L}(v_C^0-v_D^0)(3\,\cdot)\|_2\ge\gamma\) for the whole class. This argument uses the static *trace*, which retains multipoles above the monopole when the two capacities agree.

Let \(s_{\ell m}(x)\) be the coefficients of \((U_C-U_D)(3\omega;x,d)\). The incident fields cancel, so this is also the scattering trace difference. Equation (3) yields a combined \(O(x)\) error from the entire static trace in \(L^2(S^2)\) and an \(O(1)\) bound on the trace norm. Projection to degrees through \(L\) retains norm \(\ge\gamma/2\) at all sufficiently small \(x>0\). The exact radial outgoing solution for each degree gives
\[
        f_{\ell m}(x,d)=\frac{4\pi(-i)^{\ell+1}}{x h_\ell^{(1)}(3x)}
                                          s_{\ell m}(x).
\]
Indeed the trace coefficient is multiplied by \(h_\ell^{(1)}(x|u|)/h_\ell^{(1)}(3x)\) outside, and \(h_\ell^{(1)}(t)\sim(-i)^{\ell+1}e^{it}/t\) at infinity for fixed degree. The fixed-degree small-argument leading term \(h_\ell^{(1)}(w)\sim-i(2\ell-1)!!/w^{\ell+1}\) proves (2) with uniform convergence by (3). The finitely many multipliers for \(0\le\ell\le L\) have modulus at least \(c_L x^L\) for \(0<x\le\epsilon\le1\). Consequently \(\|P_{\le L}(F_C-F_D)\|_2\ge c_L\gamma x^L\).

For the uniform higher-degree tail take real \(0<w=3x\le1/4\). The Neumann functions have \(Y_0=-y_0(w)=\cos(w)/w>0,\ Y_1=-y_1(w)=(\cos w+w\sin w)/w^2\), so \(Y_1/Y_0\ge1/w\). If \(Y_\ell/Y_{\ell-1}\ge1/w\), their recurrence gives \(Y_{\ell+1}/Y_\ell\ge(2\ell+1)/w-w\ge1/w\). Thus \(|h_\ell^{(1)}(w)|\ge \cos(w)w^{-\ell-1}\), and the far multipliers are bounded by \(C(3x)^\ell\). The addition theorem and Cauchy–Schwarz using (3) bound the uniform angular norm of the tail by \(C[\sum_{\ell>L}(2\ell+1)(3x)^{2\ell}]^{1/2}\le C_L x^{L+1}\).

Finally take \((L+1)^2\) linearly independent point evaluations on the space of spherical polynomials of degree \(\le L\), with all points in \(P\). They exist because a nonzero real analytic spherical polynomial cannot vanish on a positive-area set, so the evaluations on \(P\) span the full complex dual. Finite-dimensional norm equivalence bounds the maximum selected value of the low-degree part from below by a positive constant times its \(L^2\) norm. Subtracting the uniform \(O_L(x^{L+1})\) tail and reducing \(\epsilon\) proves (1). Translating both shapes multiplies each real angular discrepancy by a scalar of unit modulus; rescaling restores the factor \(R\).
