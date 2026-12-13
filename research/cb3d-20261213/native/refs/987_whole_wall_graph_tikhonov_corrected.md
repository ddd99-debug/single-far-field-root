# Regularized compact sources and the exact continuous two-wall minimum

## Statement

Fix \(k>0,\ d\in S^2,\ \lambda\in\mathbb R\). Write \(p=e^{ikd\cdot x}\), \(\Phi^+(x)=e^{ik|x|}/(4\pi|x|)\), \(Hh(x)=\int e^{ik\omega\cdot x}h(\omega)\,d\omega\), and use the far-field convention \(s(r\omega)=e^{ikr}F(\omega)/(4\pi r)+O(r^{-2})\). Let \(C\Subset D\) be bounded smooth sound-soft bodies with connected walls and exteriors and strictly positive nesting distance. Their walls are \(\Gamma,\Sigma\). Choose any nonempty bounded open source region \(O\) with \(\bar O\subset C\). The sources may be complex \(q\in L^2(O)\), extended by zero. The associated fields and total are
\[
 F_q(\omega)=\int_O e^{-ik\omega\cdot y}q(y)\,dy,\qquad
 s_q=\Phi^+*q,\qquad V_q=p+\lambda HF_q+s_q.                      \tag{1}
\]
Use real or complex \(L^2\) spaces on the two walls with smooth positive measures. In the grid statements use the pushforwards of normalized periodic parameter measures, or the following explicitly restricted one-variable rule for zonal fields. For all axisymmetric statements the physical wall measures are rotation invariant and smooth positive multiples of true surface area. For an unweighted periodic meridian grid require each surface to be an embedded torus of revolution obtained by revolving an embedded regular periodic meridian lying strictly away from the axis. Use the rotation-invariant lift of normalized meridian parameter measure, with normalized Haar measure in azimuth. Its density relative to area is the reciprocal of a constant times the cylindrical radius times the meridian speed, hence smooth, positive and bounded on each such wall. Require uniform upper and lower bounds for these factors in a compact chart family. Parts 1–2 with invariant smooth area multiples do allow surfaces meeting the axis; the one-variable unweighted grid assertion is only for the indicated tori.

1. Let \(U_C\) be the genuine self-consistent physical total of \(C\), \(b=U_C|_\Sigma\). There is a compact operator \(B:L^2(\Gamma)\to L^2(\Sigma)\) defined entirely by the true exterior problem of \(C\), such that the closure of all two-wall traces in (1) is exactly
   \[
            \{(g,b+Bg):g\in L^2(\Gamma;\mathbb C)\}.               \tag{2}
   \]
   Consequently the infimum of \(\|V_q|_\Gamma\|^2+\|V_q|_\Sigma\|^2\) equals
   \[
                  m=\langle (I+BB^*)^{-1}b,b\rangle .              \tag{3}
   \]
   Its vanishing is necessary and sufficient for an exact physical match at the prescribed gain and plane. At \(\lambda=0\) this is the original experiment. The infimum, the minimizing trace, and the optimal dual wall data do not depend on the size of the open source region inside \(C\).
2. If the source is required to have the form \(Aq_{\mathbb R}\), \(A\ne0\) fixed, \(q_{\mathbb R}\in L^2(O;\mathbb R)\), the admissible inner traces have closure \(p|_\Gamma+\mathcal N_A^\perp\) in the real Hilbert space of complex boundary data, with
   \[
   \mathcal N_A=
   \left\{\rho\in L^2(\Gamma;\mathbb C):
   \Re\left[A\int_\Gamma \overline{\rho(x)}\,\Phi_\lambda(x-y)\,dm_\Gamma(x)\right]
                     =0\ \text{for every }y\in C\right\},
   \quad
   \Phi_\lambda(x)=\Phi^+(x)+4\pi\lambda j_0(k|x|).                \tag{4}
   \]
   This is the kernel of a compact, explicitly specified real operator. Restriction of the quadratic objective in (2) to this closed affine space gives its exact minimum by a positive definite equation. The minimum vanishes exactly when the two true self-consistent columns agree and their shared pattern \(F\) satisfies
   \[
             (F/A)(-\omega)=\overline{(F/A)(\omega)}.                \tag{5}
   \]
3. Suppose the two walls have bounded periodic analytic charts, with period exactly \(2\pi\) in every angular variable (the strip width \(\sigma\) is measured in these normalized coordinates), admitting a common fixed product strip of width \(\sigma>0\) on which the squared distances to \(\bar O\) have real part bounded below by a positive constant. On the uniform \(N\) by \(N\) parameter grid (one \(N\)-point grid in the zonal case) let \(J_N(q)\) be the sum of the two empirical mean-square traces plus \(\eta_N\|q\|_{L^2(O)}^2\). If
   \[
        \eta_N>0,\quad \eta_N\longrightarrow0,\quad
                          e^{-\sigma N/2}/\sqrt{\eta_N}\longrightarrow0 ,
                                                                    \tag{6}
   \]
   its exact minimum tends to (3), or to the restricted real-source minimum in part 2. The unique minimizer always has norm \(O(\eta_N^{-1/2})\). Taking \(\eta_N=1/N\) gives \(O(\sqrt N)\) physical-source norm. Thus on every fixed pair regularization can enforce polynomial source cost while converging to the correct continuous optimum.
4. Over a compact family of such nested chart pairs converging in \(C^{2,\alpha}\), with common \(O\), fixed positive separation, uniform chart and strip bounds, and uniformly nonvanishing real surface Jacobians, the joint minima over complex sources and shapes converge to the minimum of (3) over the family. For the fixed-phase real sources, convergence of joint minima to zero is equivalent to the family containing a true match satisfying (5). The positive-level shape claim in the first sentence uses complex sources. In the zonal version both obstacles, the incident direction, all traces and all sources are axisymmetric, and the open source region is rotation invariant. Use zonal real/complex Hilbert spaces throughout. In (4) the dual variable is zonal and its measure is rotation invariant, so its layer potential is zonal and projection onto the source sector leaves it unchanged. The one-variable grid conclusions use the regular toroidal meridians specified above.

## Proof

**The exact propagation.** For an obstacle \(X\) let \(T_X\) be its far-field operator, \(P_Xg\) the far field of the outgoing exterior Dirichlet solution \(E_Xg\) with boundary value \(g\), and \(U_X[h]\) the ordinary physical total for Herglotz incidence \(Hh\). Put \(c=k/(8\pi^2)\) and \(R_X=(I-\lambda T_X)^{-1}\). Unitarity of \(S_X=I+icT_X\) gives this inverse for every real \(\lambda\) with
\[
  \|R_X\|\le\big(\sqrt{1+(\lambda/c)^2}-|\lambda|/c\big)^{-1}.
\]
Indeed \(I-\lambda T_X=(1-i\lambda/c)I+(i\lambda/c)S_X\), to which the Neumann series applies after factoring the first coefficient. In particular \(F_X=R_X T_X\delta_d\) is the true physical pattern in response to \(p+\lambda H F_X\).

For a source in (1) let \(g=V_q|_\Gamma\). Subtract the true total \(U_C\). The difference has boundary data \(g\), incoming Herglotz field \(\lambda H(F_q-F_C)\) and an outgoing part of pattern \(F_q-F_C\). Ordinary exterior Dirichlet uniqueness gives
\[
 F_q-F_C=R_C P_Cg,\qquad
 V_q-U_C=E_Cg+\lambda U_C[R_C P_Cg]\quad\text{outside }C.         \tag{7}
\]
Taking the trace on \(\Sigma\) defines \(B\). The map \(P_C\) is bounded from \(L^2(\Gamma)\) to smooth angular functions. Green's identity represents its values by integration of \(g\) against the smooth physical conormal for incidence from \(-\omega\), with the smooth area weight absorbed if \(dm_\Gamma\) is used. At positive distance the kernel for \((E_Cg)|_\Sigma\) is the source normal derivative of the outgoing Dirichlet Green function of \(C\), again smooth. The Herglotz solution map to \(\Sigma\) is bounded. These facts prove compactness of \(B\) and justify (7) on smooth traces, which suffice to take the indicated closures.

**The attainable traces.** The contribution of \(q\) to \(V_q|_\Gamma\) is the single kernel \(\Phi_\lambda(x-y)\). If \(\rho\) annihilates all complex source traces, then
\[
        w(y)=\int_\Gamma\bar\rho(x)\Phi_\lambda(x-y)\,dm_\Gamma(x)
\]
is zero on \(O\). Real spatial analyticity and connectedness make it zero inside \(C\). The modified single layer is continuous in the trace sense across \(\Gamma\). In the exterior it is an outgoing layer of far field \(h\), plus \(\lambda Hh\); the boundary data of their sum are zero. Hence \(h=T_C(\lambda h)\), and invertibility of \(I-\lambda T_C\) gives \(h=0\). Rellich gives zero exterior field. The jump of the normal derivative is the original layer density up to a nonzero smooth measure factor and sign, so \(\rho=0\). The complex source traces are dense in \(L^2(\Gamma)\). Smooth compactly supported sources give the same closure by testing on them in \(O\). This proves (2).

The residual pair of smallest norm in (2) is
\[
                (-B^*w,w),\qquad w=(I+BB^*)^{-1}b .
\]
Indeed its inner coordinate \(g_*=-B^*w\) gives \(b+Bg_*=w\), and it is orthogonal to every homogeneous graph vector \((g,Bg)\). Squaring gives (3), in particular \(m\ge\|b\|^2/(1+\|B\|^2)\). Equality \(m=0\) is exactly \(U_C|_\Sigma=0\). Then \(U_C\) has zero outer boundary data for the prescribed incidence \(p+\lambda HF_C\), with outgoing part of pattern \(F_C\). Exterior uniqueness identifies it with \(U_D\) outside \(D\). Conversely a true shared pattern gives equality of exterior fields by Rellich and hence \(b=0\).

For real sources the real dual pairing takes the real part of \(\int\bar\rho V_q\). The same testing gives precisely (4), since the real part of \(A w\) is a real analytic Helmholtz solution in \(C\). The kernel in (4) can equivalently be taken for the bounded map to \(L^2(C)\); its integral operator is Hilbert–Schmidt because the three-dimensional volume integral of \(|x-y|^{-2}\) is uniformly locally bounded for \(x\) on the compact wall. The real-source range closure is its perpendicular complement after the shift. If \(\mathcal H=\mathcal N_A^\perp,\ g_0=p|_\Gamma\), the minimizing inner trace is \(g_0+u\) where
\[
 P_{\mathcal H}(I+B^*B)|_{\mathcal H}\,u
       =-P_{\mathcal H}\big((I+B^*B)g_0+B^*b\big).
\]
All spaces here are real Hilbert spaces. The displayed compressed operator has lower bound \(I\), so it has a bounded inverse on \(\mathcal H\).

If the restricted minimum vanishes, a sequence of admissible residual pairs tends to zero. Formula (7) gives \(F_q\to F_C\) in \(L^2\); every \(F_q/A\) is reversible, and this condition is closed. Also \(b=0\), so this is a true shared physical pattern. To prove the converse let a genuine match have (5), write \(s\) for the actual scattered wave divided by \(A\), and \(h=F/A\). Then \(\Im s=(c/2)Hh\) in the exterior of \(C\). One direct justification represents the actual scattered wave by a compact layer distribution on \(\Gamma\); the real part of its density after division by \(A\) has the same outgoing far field \(h\) by (5). Its outgoing solution consequently agrees by Rellich, and the imaginary part of a real-source layer is \((c/2)Hh\). Extend \(\Re s\) smoothly across the smooth wall to the interior, matching all exterior jets, and form the global field \(\widetilde s\) by adding the unchanged entire imaginary part. Such a smooth extension is given by the usual extension of smooth functions on a closed half-space in local charts and a partition of unity. The real source \(-(\Delta+k^2)\widetilde s\) is smooth, supported in \(\bar C\), and flat on \(\Gamma\). Its unique outgoing field is \(\widetilde s\). Its inner trace contribution is therefore \(-g_0\) after including the fixed factor \(A\) and the feedback term. It belongs to \(\mathcal H\): cutoff approximations by real functions supported strictly inside \(C\) converge in every fixed smooth norm, and their trace contributions are orthogonal to all of (4), which vanishes throughout \(C\). Equivalently (4) gives the same closure from \(O\) and from the whole interior. Hence \(g=0\) belongs to the closed admissible graph; since \(b=0\), its two-wall residual is zero. This proves part 2 without a continuation assumption on arbitrary \(L^2\) boundary data.

**The grid functional.** The complex plane and the two compact-source kernels in (1), restricted to the complex wall charts, give
\[
        \sup_{\rm strip}|V_q\circ Y^X|\le C(1+\|q\|_{L^2(O)}).
\]
Indeed the principal square root is uniformly separated from zero there for every real source point and the regular kernel is entire in the squared distance. For each periodic chart trace \(r\), the Fourier coefficient at \(m\in\mathbb Z^p\), \(p=1,2\), is therefore bounded by \(C(1+\|q\|)e^{-\sigma\sum |m_\ell|}\). Represent the congruence classes modulo \(N\) by integers of least absolute value, with a fixed tie convention. All omitted Fourier coefficients together have \(\ell^1\) norm at most \(C'(1+\|q\|)e^{-\sigma N/2}\). The discrete Fourier coefficients are the sums over congruence classes. Using the triangle inequality on their \(\ell^2\) norm and on the omitted coefficients, ordinary and discrete Parseval give, for either wall,
\[
 \left|\|V_q\|_{L^2(dm_X)}
      -(N^{-p}\sum_{\rm grid}|V_q|^2)^{1/2}\right|
          \le C''(1+\|q\|)e^{-\sigma N/2}.                       \tag{8}
\]
This derivation of (8) uses only the specified \(N\) grid, the positive clearance and the common strip.

At fixed shapes \(J_N\) is a strictly convex coercive quadratic on the source Hilbert space, over the real field in the fixed-phase case; its bounded finite sampling operators therefore give a unique minimizer. Comparison with \(q=0\) bounds \(\eta_N\|q_N\|^2\) uniformly. Conditions (6) and (8) imply that the difference between its grid residual norm and its full two-wall residual norm tends to zero. The latter is bounded below by the square root of its appropriate continuum infimum. This gives the lower limit. For the upper limit take any fixed source \(q\), use (8) and \(\eta_N\to0\), and take the infimum over such \(q\). This proves part 3. For instance \(e^{-aN}\) with \(0<a<\sigma\) and \(1/N\) both meet (6).

**Varying the two shapes.** In a compact convergent chart family the constants in (8) are uniform. The true \(b,B\), pulled back by the charts, vary continuously in the boundary \(L^2\) spaces, with \(B\) continuous in operator norm. To justify the compact propagation assertion, the Green conormal kernel with pole at the remote wall equals the conormal of the free fundamental solution plus that of its exterior Dirichlet correction at \(\Gamma\). The free poles and their derivatives stay uniformly separated from \(\Gamma\). The corrected solutions depend continuously in \(H^2\) up to the boundary under \(C^{2,\alpha}\) coordinate changes, by pulling back the problem inside a fixed housing ball with exact exterior radiation map and using norm-continuous elliptic inverses and boundary regularity. This gives convergence of the kernels in \(L^2\) on the two-wall product by continuity on the compact pole family. The same argument for the plane kernel gives convergence of \(P_C,T_C\) and the ordinary Herglotz evaluation on \(\Sigma\); the uniform resolvent bound then applies to (7). The smooth measure factors for the normalized parameter measures converge and have uniform upper and lower bounds. It follows from (3) that the complex continuous minimum varies continuously. Taking a convergent shape subsequence of nearly minimizing grids, using (8) and the preceding complex lower bound, gives the joint lower limit. Applying the fixed-pair upper limit at a minimizer of (3) gives the upper limit. Joint discrete minimizers exist as well under these chart assumptions: after eliminating the source by its positive Tikhonov normal equation, the remaining finite-grid minimum is continuous on the compact shape set.

For real sources a joint sequence of costs tending to zero still has both full residuals tending to zero by (8). The bounds in (7) are uniform for both walls, so the real-source patterns tend to the shape limit's true column for each obstacle. This gives their equality and the closed condition (5). Conversely a genuine reversible match in the compact family has zero restricted continuous minimum by part 2 and its fixed-pair regularized minima tend to zero. In the axisymmetric sector the same arguments apply with the projected dual kernels and rotation-invariant \(O\): the dual wall potentials are already axisymmetric, so testing against zonal sources still detects their vanishing on all of \(O\). Extensions across a rotationally invariant wall can be averaged over the rotations.

This gives a source regularization that controls norm growth and converges at fixed positive geometric separation. Obtaining a zero in (3) for a new pair would require a true second complete zero wall for \(U_C\). The spectral formula does not assert such a zero.
