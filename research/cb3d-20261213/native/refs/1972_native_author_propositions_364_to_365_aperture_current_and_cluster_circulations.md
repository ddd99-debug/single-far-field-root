# Proposition 364. A matrix of exact current fluxes through the same attained value fibers

## statement

Take any bounded component \(W\) of the nonzero set of the actual total \(U\) in an own exterior. Every distinct original match has such a component on a side into which the other solid protrudes. Put \(J_g=\Im(\bar g\nabla g)\). Let \(h\) be a nonvanishing Helmholtz solution near \(\bar W\) with smooth real phase, \(V=U/h\), \(\alpha=|h|^2\). Assume \(V\) has rank two somewhere, as holds for \(h=p\). Identify complex values with real two-vectors and write \(\mathcal J\) for positive rotation through \(\pi/2\).

Use the functions on the complex plane
\[
 \begin{split}
 G_{ij}&=V_*[\alpha\,\nabla V_i\cdot\nabla V_j\,dx],\\
 -\mathcal J\nabla A&=V_*[(J_h\cdot\nabla V_i)_i\,dx],\\
 \mathcal J D^2\Phi\mathcal J^t&=G+2A I ,
 \end{split}
\]
with integrals over \(W\) and compact support normalization, as proposed in reference 1966. For plane tests the quadratic flux coefficients and surfaces below also occur in reference 1969, Sections 1–2. We include the calculation for the indicated general tests and use the small-value estimate to study spectral variations. For every nonzero regular value \(z\), define \(\eta_z=\Im(\nabla V/(V-z))\) away from the fiber. Then for **all** \(\lambda\in\mathbb C\),
\[
 \boxed{\displaystyle
  \frac1{2\pi}\int_W J_{U-\lambda h}\cdot\eta_z\,dx
  =\Phi(z)-(z-\lambda)\cdot\nabla\Phi(z)+|z-\lambda|^2 A(z).}           \tag{364.1}
\]
The integral is the oriented flux through the inverse image of almost every ray starting at \(z\), with normal in the direction of increasing argument and the ray avoiding the value zero. It includes every component of that surface. In the physical case \(h=p,\lambda=1\) this uses the actual scattered current. There is no additional incident experiment.

The diagonal in (364.1) is continuous through all values, with
\[
 \begin{split}
  2\pi\Phi(z)&=\int_W\alpha
        \left(\tfrac12|\nabla V|^2-|\nabla|V-z||^2\right)dx,\\
  2\pi\Phi(0)&=\int_W |J_U|^2/|U|^2\,dx=:E>0 .
 \end{split}                                                          \tag{364.2}
\]
Let \(L(z)=\int_{V=z}\alpha\,ds\) at regular values and denote the left side of (364.1) by \(H(z,\lambda)\). Then
\[
   \lim_{r\downarrow0}\frac1{\pi r^2}\int_{|z|<r}
       \left(|H(z,0)-E/(2\pi)|+|z|^2 L(z)\right)d^2z=0 .              \tag{364.3}
\]
In particular almost the whole area of each sufficiently small value disk, in the sense of relative area tending to one, satisfies \(2H(z,0)>|z|^2L(z)\).

## proof

Here are the component details to include nonsmooth and hidden boundaries. Under equality the fields agree on the unbounded common exterior \(O\), and the frontier of \(O\) relative to either own fluid has zero total by continuity from \(O\). A point of the protruding open material in the other own fluid with nonzero total exists by unique continuation. Its nonzero component cannot meet \(O\) and is bounded. In any such \(W\), \(U\) and \(V\) have compact Lipschitz zero extensions by bounded gradients up to the own wall and the vanishing trace on the entire frontier. For a segment leaving \(W\) use the first and last boundary hits. These functions belong to \(H^1_0(W)\), by cutting their moduli down by a small positive constant and truncating at zero. The same argument applies to smooth functions of \(V\) vanishing at zero. Hence
\[
           \int_W J_U\cdot\nabla\psi=0
\]
for smooth real \(\psi\) near the closure, by testing with \(U\psi\). A constant phase on \(W\) would extend a vanishing real quadrature to the entire connected own exterior, impossible by the unit incident end. Thus \(E>0\).

For \(h=p\) the rank test follows at infinity. In the variables \(t=r(1-d\cdot\omega),\omega\) away from \(d\), one has
\[
              V=1+e^{ikt}(f(\omega)/t+O(t^{-2})),\qquad
              f=(1-d\cdot\omega)F(\omega)/(4\pi).
\]
The remainder in parentheses differentiates in \(1/t,\omega\) by the compact outgoing representation. Since \(f\) vanishes at \(d\) and is not identically zero, some angular derivative has \(\Re(\bar f\,\partial f)\ne0\). The leading two derivative vectors after multiplication by \(te^{-ikt}\) are \(ik f,\partial f\), independent over the reals. Analyticity propagates nonidentity of the minors to every open component inside the connected own exterior.

We give the potential argument to make the use of reference 1966 independent of its review status. Rank two holds almost everywhere by real analyticity, so the stated pushforwards have \(L^1\) densities by coarea. They are smooth near each nonzero regular value by compactness of the preimage away from the frontier and submersion coordinates. The pushforward defining \(-\mathcal J\nabla A\) is divergence free by testing against \(\nabla f\) and using \(f(V)-f(0)\in H^1_0(W)\). The ratio equation is
\[
              \operatorname{div}(\alpha\nabla V)=-2i J_h\cdot\nabla V .
\]
Test each component with \(f(V)-f(0)\), using \(\int_W J_h\cdot\nabla V=0\). This gives \(\operatorname{div}G=-2\nabla A\) with row divergence. Rotation of the symmetric divergence-free matrix therefore gives the Hessian stated above. More explicitly, mollify the compact densities on the plane and take primitives of the curl-free rotated vector and then of the two curl-free rows, normalized to vanish off a large disk. Symmetry gives the second primitive for the matrix. The primitives converge with their gradients in \(L^1\) by the fixed support and one-dimensional integration, and the final primitives converge uniformly since \(\|f\|_\infty\le\|\partial_1\partial_2 f\|_1\) for smooth compact plane functions. This gives a compact \(A\in W^{1,1}\) and continuous \(\Phi\in W^{2,1}\), both smooth near nonzero regular values.

Write \(w\) for the independent value-plane variable. The pushed current of \(U-\lambda h\), with entries \(V_*[J_{U-\lambda h}\cdot\nabla V_i\,dx]\), is
\[
       -|w-\lambda|^2\mathcal J\nabla A+G\mathcal J(w-\lambda)
       =-\mathcal J\nabla\big[\Phi-(w-\lambda)\cdot\nabla\Phi+
                                                   |w-\lambda|^2A\big].
\]
Indeed the physical current is \(|V-\lambda|^2J_h+\alpha\sum_i(\mathcal J(V-\lambda))_i\nabla V_i\). Pairing the pushed current with \(\mathcal J(w-z)/|w-z|^2\) gives (364.1), since \(\operatorname{div}((w-z)/|w-z|^2)=2\pi\delta_z\). This follows by the circular flux calculation and integration by parts, legitimate by smoothness near \(z\) and compact support. Integrability of the original pairing also follows from submersion coordinates and local integrability of the inverse transverse distance. The flux is independent of the angle almost everywhere. Indeed the integrals weighted by any smooth mean-zero angular function vanish by integrating its periodic primitive against the divergence-free current in value space. Exclude a small disk at \(z\) first, where the cutoff error tends to zero by smoothness. Scalar coarea for the argument, in angular charts away from the fiber, then gives the asserted flux interpretation. Almost all angles are regular for the argument by Sard's theorem.

Set \(\lambda=z\) in the integral. The part with \(\alpha\) is
\(\int\alpha(|\nabla V|^2-|\nabla |V-z||^2)\).
The other part is \(\int J_h\cdot\Im(\bar V\nabla V)=-\tfrac12\int\alpha|\nabla V|^2\) by the ratio equation tested with \(\bar V\), the constant \(z\) term again integrating to zero. All integrals are over \(W\). The resulting expression is continuous in \(z\) by dominated convergence since every value fiber has spatial measure zero. At zero the diagonal integrand before expansion is \(J_U\cdot(\Im(\nabla U/U)-\nabla\arg h)\), giving \(E\) by the smooth phase and the current test. The expansion there uses the same bounded terms. This proves (364.2).

Finally the coarea integral of \(L\) is finite by bounded gradients. For the other term in (364.3) one can use the formula for \(H\) directly. At a spatial point in \(W\) the average of \(|V-z|^{-1}\) over \(|z|<r\) is bounded by \(C/|V|\), by splitting at \(|V|=2r\) and integrating the inverse radius in a disk in the near case. Thus the averaged absolute difference of the current integrands at \(z\) and at zero is dominated by \(C|J_U||\nabla V|/|V|\), bounded on \(W\). It tends pointwise to zero. Dominated convergence and \(\int_{|z|<r}|z|^2 L\le r^2\int_{|z|<r}L\) prove (364.3).

# Proposition 365. First variations of the complete Dirichlet cluster under circulation around physical fibers

## statement

Let \(W,V,z\) be as in Proposition 364 with \(z\) nonzero regular. Set \(C=\{V=z\}\subset W\), and use the closed one-form \(\eta=\eta_z\) off \(C\). With the ordinary Euclidean identification of one-forms and vectors consider the quadratic form
\[
            Q_t(u)=\int_{W\setminus C}|\nabla u-i t\eta u|^2\,dx
\]
on the completion of complex \(C_c^\infty(W\setminus C)\) in the norm \((Q_t+\|\cdot\|_2^2)^{1/2}\). This is an auxiliary Aharonov–Bohm problem with circulation \(2\pi t\) around each oriented curve. The original physical problem has no magnetic field. No boundary regularity of \(W\) is needed.

Suppose \(k^2\) is the ordinary Dirichlet eigenvalue with indices \(N+1,\ldots,N+m\), starting at index one. Denote its whole complex eigenspace by \(\mathcal E\). For either sign \(\sigma=\pm1\), let \(\gamma_1^\sigma\le\cdots\le\gamma_m^\sigma\) be the eigenvalues in the \(L^2\) metric on \(\mathcal E\) of
\[
         Q'_\sigma(u)=2\pi\int_C |u|^2 ds
                              -2\sigma\int_W\eta\cdot J_u\,dx .        \tag{365.1}
\]
Then the ordered eigenvalues of \(Q_t\) satisfy
\[
      \lambda_{N+j}(\sigma\epsilon)
           =k^2+\epsilon\gamma_j^\sigma+o(\epsilon)
           \quad(\epsilon\downarrow0,\ 1\le j\le m).                 \tag{365.2}
\]
In particular for a relative area tending to one of the small nonzero values \(z\) of Proposition 364 (taken in disks about zero), for either sign there are both a strictly negative and a strictly positive slope. Along a set of density one at zero,
\[
  \limsup_{z\to0}\gamma_1^\sigma\le -2E/\|U\|_2^2,\qquad
  \liminf_{z\to0}\gamma_m^\sigma\ge  2E/\|U\|_2^2 .                   \tag{365.3}
\]
Here norms and forms use \(W\). The assertion makes no exchange of the two small limits.

## proof

**Local gauge and compactness.** Each nonempty component of \(C\) is a smooth compact circle in the interior. There are finitely many, by the regular-value coordinates and compactness. Choose disjoint normal tubes of radius \(r_0\) and oriented smooth orthonormal normal frames. For example take the first vector along \(\nabla V_1\) and the second along the perpendicular part of \(\nabla V_2\). Let \(s\) be arclength, \(r,\theta\) polar normal coordinates. There
\[
                  \eta=d\theta+d\beta
\]
with \(\beta\) bounded smooth on the polar cylinder down to \(r=0\) and periodic in both angular and arclength variables. In fact \((V-z)/r\) extends smoothly there with nonzero limit the positive triangular linear map of \((\cos\theta,\sin\theta)\) given by the two gradients in the frame (positive diagonal). The argument minus \(\theta\) has a real smooth lift, by deforming the triangular matrices to identity and using straight interpolation of the small radial remainder. The tube may be shrunk. Subtract \(d(\chi\beta)\) with radial cutoff one in a smaller tube and zero near the edge. Write \(B\) for the resulting form on \(W\setminus C\), equal to \(d\theta\) in the smaller tubes, bounded off them, including near the frontier since \(V\to0\) there. Multiplication by \(e^{it\chi\beta}\) identifies the form with potential \(B\) with the one in the statement. On any ordinary eigenfunction
\(\int \eta\cdot J_u=\int B\cdot J_u\) by divergence freedom and the vanishing area of the small tube boundaries. The difference of the integrals is absolutely convergent since eigenfunctions are smooth in the tubes by interior regularity. The same formulas cover \(C=\varnothing\) with the tube terms omitted.

Use this gauge throughout. Relative to \(ds,dr,r\,d\theta\) the metric and volume factor differ from identity and one by \(O(r)\) on the tubes, by differentiation of the normal coordinate map. For \(0<|t|<1/2\), the circle Fourier inequality
\[
       \int |(\partial_\theta-it)u|^2\,d\theta
                       \ge t^2\int |u|^2\,d\theta
\]
shows that \(t^2\|B u\|_2^2\le C(Q_t(u)+\|u\|_2^2)\). The ordinary \(H^1_0(W)\) norm is thus controlled uniformly by the form norm. The completion embeds injectively in \(L^2\), since convergence to zero there and convergence of covariant derivatives imply zero derivative limit off \(C\) by distributional testing. The form has compact embedding by boundedness of \(W\) and ordinary Dirichlet compactness, so its ordered eigenvalues are given by the min-max principle. At zero the form domain is all \(H^1_0(W)\): cut smooth compact tests off inside \(r=\delta^2\), interpolating linearly in \(\log r\) up to \(r=\delta\). The added squared gradient cost is \(O(1/|\log\delta|)\), after which ordinary smoothing suffices.

The functional
\[
                    b(u)=\int B\cdot J_u
\]
on tests extends as a continuous Hermitian quadratic form on \(H^1_0(W)\) even without the magnetic norm. In the tubes its leading integral is
\(\int \Im(\bar u\partial_\theta u)\,ds\,dr\,d\theta/r\).
Subtract the circular mean of the undifferentiated factor, since the other factor integrates to zero. The circle Poincaré inequality bounds the result by the angular Dirichlet integral. The metric and volume errors are bounded by \(C\int |u||\nabla u|\,dx\) since the \(O(r)\) gain cancels the size of \(d\theta\). Polarization gives continuity. On the magnetic domain for nonzero \(t\) this agrees with the actual integral by the preceding estimate. In particular in this gauge
\[
          Q_t(u)=\|\nabla u\|_2^2-2t b(u)+t^2\|Bu\|_2^2 .             \tag{365.4}
\]

**Trial subspaces.** Fix a tube radius \(R\) in the region \(B=d\theta\). For \(t=\sigma\epsilon\) put \(w_\epsilon=(r/R)^\epsilon\) inside the tubes of radius \(R\), one elsewhere. Multiplying any ordinary eigenfunction \(u\) by \(w_\epsilon\) gives a trial in the magnetic domain. To see this first cut off in a tube of radius \(\delta\) with transition to \(2\delta\), costing \(O_\epsilon(\delta^{2\epsilon})\) there by interior smoothness. Approximate in \(H^1_0\) with the tube excluded, where \(B\) is bounded. As \(\epsilon\to0\), \(w_\epsilon u\to u\) in \(H^1_0\), with \(O(\epsilon)\) error in \(L^2\), by radial integration. In the gradient cross term with \(u\) use its weak eigenvalue equation. On \(\mathcal E\) we obtain
\[
  Q_{\sigma\epsilon}(w_\epsilon u)-k^2\|w_\epsilon u\|_2^2
       =\epsilon Q'_\sigma(u)+o(\epsilon).
\]
Indeed the new ordinary squared gradient of \((w_\epsilon-1)u\) comes to first order only from \(u\nabla w_\epsilon\), with squared integral
\[
  2\pi\epsilon^2\int_C |u|^2\,ds
          \int_0^R(r/R)^{2\epsilon}\frac{dr}{r}
            +O(\epsilon^2)=\pi\epsilon\int_C|u|^2ds+O(\epsilon^2).
\]
The squared magnetic term has this same leading value. The linear term uses continuity of \(b\). These estimates are uniform on the unit sphere of any fixed finite eigenfunction space. On adjoining the ordinary lower eigenspaces in the same trial family the cross terms of the shifted form are \(O(\epsilon)\) by the same expansion and the \(L^2\) error, and the lower block stays strictly negative. Apply min-max with this block and the first \(j\) directions from (365.1). The negative gap absorbs the \(O(\epsilon)\) cross terms at squared cost \(O(\epsilon^2)\), with the \(L^2\) Gram matrix \(I+O(\epsilon)\). This proves the upper bound in (365.2). The rough lower bound \(k^2-O(\epsilon)\) for indices in this cluster follows from (365.4), continuity of \(b\), and ordinary min-max.

**Lower bound with the entire tube cost.** Among the first \(N+j\) magnetic eigenvectors choose a unit vector \(u_\epsilon\) in their span perpendicular in ordinary \(L^2\) to the \(N\) lower ordinary modes and the first \(j-1\) directions of (365.1). Its form value is at most \(\lambda_{N+j}(\sigma\epsilon)\). Write \(e_\epsilon\) for its ordinary projection onto \(\mathcal E\). By the upper bound, (365.4) and the gap above \(k^2\),
\[
            u_\epsilon=e_\epsilon+\sqrt\epsilon\,v_\epsilon,
                    \qquad \|v_\epsilon\|_{H^1_0}\le C .
\]
Along a subsequence attaining the lower limit, take \(e_\epsilon\to e\) in the finite-dimensional space, \(v_\epsilon\rightharpoonup v\) weakly in \(H^1_0\) and strongly in \(L^2\). Thus \(\|e\|_2=1\), and \(v\) is perpendicular to the lower modes and the entire cluster. We claim
\[
 \liminf\big(\|\nabla v_\epsilon\|_2^2+\epsilon\|Bu_\epsilon\|_2^2\big)
             \ \ge\ \|\nabla v\|_2^2+2\pi\int_C |e|^2\,ds .           \tag{365.5}
\]
Outside fixed tubes of radius \(R\) use ordinary weak lower semicontinuity. Inside set
\(f=\sqrt\epsilon\,v_\epsilon+e_\epsilon(s,0)\).
Then \(\partial_r f=\sqrt\epsilon\,\partial_r v_\epsilon\) and \(u_\epsilon=f+O(r)\) with uniform constant by finite dimensionality. For fixed \(0<\kappa<1\), the integral on the tubes is bounded below by \(1-CR\) times
\[
 \frac1\epsilon\int\left(|\partial_r f|^2+
              (1-\kappa)\epsilon^2 |f|^2/r^2\right)r\,dr\,d\theta\,ds
                       -O_\kappa(\epsilon R^2).
\]
For almost all \(s,\theta\) the inner radial integral after division by \(\epsilon\) is at least \(\sqrt{1-\kappa}|f(R)|^2\). Complete the square with \(\partial_r f-\epsilon\sqrt{1-\kappa}\,f/r\), starting at a sequence of radii tending to zero with \(f\to0\), possible since \(\int |f|^2dr/r<\infty\) for each such slice. The trace at fixed \(R\) converges in \(L^2(ds\,d\theta)\) to \(e(s,0)\) by the uniform \(H^1\) bound for \(v_\epsilon\) on the surrounding annulus. Letting \(R\downarrow0\) and then \(\kappa\downarrow0\) proves (365.5).

The ordinary shifted form has no cross term with \(e_\epsilon\). Divide the shifted (365.4) by \(\epsilon\), use (365.5), strong convergence of \(u_\epsilon\) in \(H^1_0\), and \(\|\nabla v\|_2^2-k^2\|v\|_2^2\ge0\). The lower limit is at least \(Q'_\sigma(e)\ge\gamma_j^\sigma\), proving (365.2).

Finally \(|U|^2=|z|^2\alpha\) on \(C\), and
\[
               Q'_\sigma(U)=2\pi|z|^2L(z)-4\pi\sigma H(z,0).
\]
Conjugation reverses the second term while leaving the first unchanged. The claimed opposite slopes follow by Proposition 364 and the extreme Rayleigh quotients. To see the density-one formulation, the two errors in (364.3) have mean tending to zero on shrinking disks. On each dyadic annulus discard points where their sum exceeds the square root of its mean there, ignoring null exceptional sets and keeping the entire zero-error set. The discarded fractions tend to zero, and summing annular areas shows that their union has density zero. On the retained set the errors tend to zero. This proves (365.3).
