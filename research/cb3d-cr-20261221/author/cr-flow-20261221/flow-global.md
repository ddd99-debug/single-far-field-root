# Releasing the untouched patch by a global real analytic exposed displacement

This calculation is an alternative to compactly supported paired updates. The new velocity moves the entire exposed open face wherever its analytic scalar is nonzero, with a smooth flat join at the seam. It removes the assumption of a preserved exposed patch used in the analytic lock. We recompute the actual moving quantities by the argument of B1–B6 and give a remaining obstruction to maintaining the nominal rate. This construction does not claim a matched limit.

## W1. The global rule

Use the model geometry and compact smooth family hypotheses of the paired-step proof, with \(\Sigma\) the open interface in \(x<0\), \(\Gamma\) in \(x=0\). Write
\[
   d(X)=-x>0\quad(X\in\Sigma),\qquad
   U=(\Re U_A,\Im U_A),\quad\chi=U|_\Sigma,\quad q_A=\partial_\nu U|_\Sigma .
\]
As in B1, \(\nu\) points from the room into the common exterior and \(q_A\) is the true internal derivative on the test face. For the physical one-room problem the current Robin objective is \(\Phi=\tau^2>0\), using the actual \(Z,g\) and a fixed impedance prescription of B5. Consider any sequence with \(\tau\to0\). Take
\[
  0<l\le R,\qquad R\to0,\qquad l=\tau^{o(1)},\qquad
  \kappa=R^{1/8},\qquad
  b(X)=\exp\big[-(l/d(X))^2-(d(X)/R)^2\big].
\]
Define
\[
 H_0(X)=-b(X)\frac{\chi(X)\cdot q_A(X)}
                         {|q_A(X)|^2+\kappa^2d(X)^2},\qquad
 m(X)=b(X)\frac{|q_A(X)|^2}{|q_A(X)|^2+\kappa^2d(X)^2}.                 \tag{W1}
\]
Here \(0\le m\le1\). Write \(P_A\) for pointwise projection onto the real span of \(q_A\), zero where \(q_A=0\). In particular \(mP_A\chi\) is smooth, with no division by zero.

For \(0\le\lambda\le1\) move \(A\) in its current outward material normal by \(\lambda H_0(X)\) at \(MX\) on the **entire** open exposed face. On the buried face use the same speed at the matching geodesic coordinates near the seam, multiplied by a fixed smooth cutoff equal to one in a smaller collar, zero off a larger collar, exactly as a function on the true smooth wall. Reflect the changes to obtain the other material. The positive-arm scalar is not cut off away from the seam. The word positive here identifies the side \(x>0\) of the first material and does not prescribe a velocity sign.

For all sufficiently late starting states these motions are legal up to and including \(\lambda=1\). With the actual moving pressure, area and impedance, using the unitary pullback convention of B2,
\[
 \begin{split}
  \|H_0\|_{C^j}&\le \tau^{1-o(1)}
                                      \quad\text{for each fixed }j,\\
  \chi_\lambda^\#&=(\mathrm{Id}-\lambda mP_A)\chi+e_\lambda,\\
  \|e_\lambda\|_2&\le K\tau\big(R^{1/8}\sqrt{1+|\log R|}+\tau^{1/4}\big),\\
  t_\lambda^\#&=t-2\lambda mP_A\chi+o_{L^2}(\tau),\\
  \Phi_\lambda&=\Phi-
       4\int_\Sigma (2\lambda m-\lambda^2 m^2)|P_A\chi|^2\,dS+o(\Phi).
 \end{split}                                                            \tag{W2}
\]
The bounds are uniform for \(0\le\lambda\le1\). If the initial open exposed face is real analytic, and \(H_0\) is not identically zero, for every \(\lambda>0\) the new exposed face is again real analytic as an open face and has no common open patch with the previous one. This is different from requiring a rule that changes the analytic germ at the seam. Here every Taylor derivative of the geometric displacement at the seam is zero.

## W2. Smoothness and true geometry

Near the seam \(d\) is uniformly comparable to the exposed intrinsic distance \(s\), by the right-angle crossing and mirror orientation. In fact the derivative of \(d\) along \(s\) at the seam is \(1/\sqrt2\). Off any fixed collar \(d\) is bounded away from zero by compactness. The denominator of (W1) is positive throughout the open face. Upon differentiating \(H_0\) a fixed number of times, the factors apart from the physical trace and its derivatives cost at most fixed powers of \(\kappa^{-1},R^{-1},l^{-1},d^{-1}\) times \(K_j\exp[-(l/d)^2]\), by the denominator bound and uniform smooth geometry. The negative powers of \(d\) are absorbed at cost fixed powers of \(l^{-1}\), also with any fixed additional number of inverse distance factors. This proves flatness for each chosen state and proves the first bound in (W2) by the smooth physical interpolation of B2 and \(l^{-1},R^{-1}=\tau^{-o(1)}\). The zero extensions across the seam, and the analogous cut-off buried speed, are smooth. Flatness is what permits noncompact support relative to the open faces in this update.

Use the same normal-fiber extension as in B2 near the seam, with width proportional to \(s\), and fixed small width on the rest of the wall. All taper derivative costs are covered by the additional inverse distance factors above. The extensions from the two physical walls are disjoint before reflection pairing, since the tube width can be chosen smaller than the distance to the other wall and to the mirror plane by a fixed factor. Adding the reflected vector field gives an ambient displacement \(V\) commuting with reflection in the sense \(V(MX)=M V(X)\). It has the same fixed-order size bounds, is smooth with zero jets at the edge and need not vanish on a whole neighborhood of it. The actual maps \(T_\lambda=\mathrm{Id}+\lambda V\) are diffeomorphisms for small \(\tau\) since \(\|DV\|_\infty=o(1)\). They preserve all the required connectivity and partition properties with uniform margin, and preserve the genuine smooth joining on the complete material wall. In particular \(T_\lambda X=X+\lambda H_0(X)\nu(X)\) on \(\Sigma\).

If the exposed open face is real analytic, so is \(\Sigma\). The true \(U_A\) is analytic in the open fluid which contains \(\Sigma\); hence \(\chi,q_A\) are analytic on this open face, including points of vanishing \(q_A\). Formula (W1) gives an analytic scalar there. The material-normal graph maps are analytic immersions and embeddings on the open exposed faces. For a nontrivial \(H_0\) there is no open zero patch of its scalar by connectedness and the analytic identity theorem. By uniqueness of the normal projection in the tube, a common open patch of old and new exposed faces would force such a zero patch. In particular no preserved-patch premise can be inferred merely from the exponential smallness of the distant motion.

## W3. Physical transfer

By (W1) and \(2\kappa d |q_A|\le |q_A|^2+\kappa^2 d^2\),
\[
 |H_0|\le b\,\frac{|\chi|}{2\kappa d}.
\]
In the region \(d>R^{1/2}\) the \(L^2\) norm of \(H_0\) is at most \(K\tau e^{-1/R}/(\kappa R^{1/2})\) by (G1), also for its cutoff copy under the buried collar map. The associated wall datum for the physical Eulerian derivative has the same bound up to a uniform constant and contributes at most that order to the internal test trace by (B5). Here the splitting at \(d=R^{1/2}\) occurs only in estimating the linear map, so a characteristic function in this split is permissible by its \(L^2\) continuity.

In \(d\le R^{1/2}\) the two speeds coincide in the collar coordinates and satisfy
\[
             \|sH_0\|_2\le K\kappa^{-1}\tau,\qquad
             \|H_0\|_2\le K(\kappa l)^{-1}\tau ,
\]
using \(d\asymp s\) and the uniform boundedness of \((l/d)e^{-(l/d)^2}\). The two Eulerian Dirichlet values are \(-H_0 b_\pm\) using the notation of B4 for the material derivatives \(b_\pm\), distinct from the weight \(b\) in (W1). Their odd part has norm at most \(K\kappa^{-1}\tau\). By B7 the contribution to the observed physical trace has norm at most
\[
          K\kappa^{-1}\tau R^{1/4}\sqrt{1+|\log R|}
                       =K\tau R^{1/8}\sqrt{1+|\log R|},
\]
since the strip in \(s\) has width at most \(K R^{1/2}\). Their even part is bounded in norm by
\[
            K\tau\left(\frac{\tau^{1/2}}{\kappa l}
                           +\frac{R^{1/2}}{\kappa}\right)
          \le K\tau(\tau^{1/4}+R^{3/8}),
\]
using \(b_++b_-=2b_\pm(0,\theta)+O(s^2)\), \(b_\pm(0,\theta)=\partial_s\chi(0,\theta)=O(\tau^{1/2})\) and the subpower assumption. The first bound of (B5) applies to this even part.

The full material derivative includes the evaluation term \(H_0q_A=-mP_A\chi\) on the actual test face. The physical Taylor remainder is bounded by \(K\|V\|_{C^1}^2\) as in B4, by pulling the exterior problem with its exact sphere condition to the unchanged chart, differentiating the coefficients and applying the bounded Dirichlet inverse. This uses smoothness of \(V\) and needs no support gap at \(\Gamma\). From that estimate the trace after motion has size \(O(\tau)\). Multiplying by \(|\operatorname{cof}(DT_\lambda)\nu|^{1/2}\) contributes \(O(\tau\|V\|_{C^1})\) to its change. Both remainder bounds are \(O(\tau^{2-o(1)})\). This proves the physical estimate of (W2), with the stated uniformity. Finally \(mP_A\chi/\tau\) is bounded in norm. Its part in \(d>R^{1/2}\) has norm \(O(e^{-1/R})\), so the full vector tends weakly to zero in any fixed smooth chart by absolute continuity on the complementary shrinking strip.

## W4. True Robin objective and sufficient capture

Use precisely the nonlinear prescription of B5 for the new exterior total \(Z_\lambda\), its pulled gradient, normal, two load rows, surface measure and operators. In particular the right-angle estimates for the true \(Z_\lambda\) and for the Robin test problems of B6 still apply since the configurations retain all compact smooth bounds and the actual angle. All the chart maps converge to their starting maps in every fixed \(C^j\) norm. There is no assertion that any current pressure has support separated from the edge. The approximation of a fixed transported test by ones supported inside the face in B6 uses the uniform trace estimates and does not require a separation of the deformation itself.

Explicitly the \(L^2\) convergence of the new load along a convergent geometry subsequence follows by the \(H^1\) continuity and uniform \(H^2\) estimate on the true exterior problems. It enters the new Robin right hand sides and, in the coded version, the new operator. Formula (G1) bounds the recomputed \(\sqrt{\Phi_\lambda}\) by \(K\tau\). The difference \((\chi_\lambda^\#-\chi)/\tau\) tends weakly to zero by W3. Applying the pairings with outgoing and incoming maps in B6 gives the same weak limit for \((t_\lambda^\#-t)/\tau\). The uniform compactness from (D3) applied to both normalized remainders \( (t-2\chi)/\tau\) and \( (t_\lambda^\#-2\chi_\lambda^\#)/\tau\) now makes their difference strongly null. The norm-continuous compact corrections to \(i\,\mathrm{Id}\) change the energy by \(o(\Phi)\) in this subtraction. In the leading squared norm the product of \(t-2\chi\) with \(mP_A\chi\) is also \(o(\Phi)\) by the weak limit. This gives the final two formulas of (W2) by expansion.

An actual halving is thus ensured on sufficiently late members if
\[
  \liminf\frac4{\Phi}\int_\Sigma(2m-m^2)|P_A\chi|^2\,dS>\frac12 .       \tag{W3}
\]
For instance it suffices that on sets where \(d/l\to\infty\), \(d/R\to0\) uniformly and \(|q_A|\ge c d\) for some \(c>0\), the same strict inequality holds with \(2m-m^2\) replaced by one and the integral restricted to these sets. On them \(m\to1\) uniformly, and the omitted integrand is nonnegative. This is a test on the actual current data. No existence of a sequence passing the test is assumed as a conclusion.

## W5. Tail obstruction without a preserved patch

Consider the actual updates of W1 with any \(0\le\lambda_n\le1\), with the stated compact chart and family bounds, \(l_n,R_n\) as in W1, and positive errors at every finite stage. Suppose
\[
   \tau_{n+1}\le\rho\tau_n,\quad 0<\rho<1,\qquad
   \sum_n R_n^{1/8}\sqrt{1+|\log R_n|}<\infty .                        \tag{W4}
\]
Then they cannot also satisfy the nominal-rate bounds (T2),
\[
   1-\lambda_n\ge c_0>0,\qquad
   \tau_k/\tau_n\le C\prod_{j=n}^{k-1}(1-\lambda_j)\qquad(k\ge n).
\]
This obstruction includes the case of fixed \(\lambda=1-1/\sqrt2\) and true halvings. It does not require analyticity.

Indeed the common unitary material chart of T2 is available by summability of every fixed \(C^j\) norm of the map increments under (W4). Here all maps fix the seam with the identity jet. The compositions converge in \(C^1\) with uniform Lipschitz bounds on their inverses by the derivative product argument of T2. Every map preserves the mirror plane as a set and commutes with reflection. At each fixed initial face point off the edge its current distance \(d_n\) from this plane therefore stays bounded below by a point-dependent positive constant. This also follows from the lower bound on the distance to the reflected point. At this fixed point the pulled multipliers satisfy \(\sum_n m_n<\infty\) by their Gaussian upper bound \(\exp[-(d_n/R_n)^2]\) and (W4).

In the common chart write \(f_n\) for the unitarily pulled physical trace. Its recurrence is (T5) with \(\xi_n=m_n\) and
\[
      \delta_n=R_n^{1/8}\sqrt{1+|\log R_n|}+\tau_n^{1/4}.
\]
In particular \(\|e_n\|\le K\delta_n\tau_n\), \(\sum_n\delta_n<\infty\), and \(f_n\to0\) almost everywhere by square summability. For \(M_n=\mathrm{Id}-\lambda_n m_n P_{A,n}\) the product of the inverse norms from any fixed index stays pointwise bounded, because
\[
  \|M_n^{-1}\|\le (1-\lambda_n m_n)^{-1}
                            \le 1+c_0^{-1}m_n
\]
at each point. Thus the terminal term vanishes when the recurrence is solved backwards there, even though no multiplier needs to vanish identically on a distant patch. In \(L^2\) the contribution of error \(e_k\) after the inverse factors \(M_n^{-1}\cdots M_k^{-1}\) has norm at most \(K c_0^{-1}\delta_k\tau_n\) by the nominal-rate bounds, exactly as in T3. Summing these norms gives \(\|f_n\|=o(\tau_n)\), contrary to (G1).

The obstruction concerns partial corrections with a specific rate relation. It neither covers the full correction \(\lambda=1\) nor determines whether larger gains can persist under other feedback rules. The release of a preserved open patch in W2 removes a rigidity argument of L2, while leaving the dynamical restriction above.
