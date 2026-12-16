# NSP49-05. Analytic countertests to two proposed implications from critical limits

Neither model is a scattering field. They treat univalent scalar profiles, positive angular height, exact analytic composition and critical windows. In particular they do not impose the one physical Riemann chart for all projections, the two-entry Goursat equations or the actual common continuation law. Model II uses a specified real tip, not a positive exit measure. These distinctions are required when applying the countertests.

## I. A nondegenerate whole-plane comparison permits an infinitely many-to-one inner map with a critical center

Let $\mathbb H$ be the upper half-plane and put
\[
  B(z)=\left(\frac{e^{iz}-e^{-1}}{1-e^{-1}e^{iz}}\right)^2,\quad
  W(z)=i\,\frac{1+B(z)}{1-B(z)},\qquad H(v)=\epsilon\,\frac{v-i}{v+i}.
\]
Then $W(i)=i$, $W'(i)=0$, and $W$ is inner, with infinitely many preimages of a generic value by real periodicity. $B'$ is uniformly bounded on $\mathbb H$. Choose $\epsilon>0$ such that $\epsilon\sup|B'|<1/2$. Both $P_1(z)=z-i$ and $P_2(z)=z-i+\epsilon B(z)$ are univalent, normalized with derivative one at $i$, by the straight-segment bound. We have $H(W)=P_2-P_1$. Divide $H$ and the two coefficients by two for the normalization in NSP49-01.

The comparison (4) of NSP49-01 holds for every fixed radius. Indeed $1-|B(z)|^2\le C \min(1,\Im z)$ by its formula. Oscillation of the Cayley function on a hyperbolic disk about $W(z)$ is bounded by $C_R(1-|B(z)|^2)$, whereas $\Im z\,|P_1'|=\Im z$. Thus the whole-base condition does not imply a uniform finite degree. The bounded-profile counting statement of NSP49-02 remains consistent, since preimages receding in the periodic horizontal coordinate leave every bounded physical class.

## II. An analytic scalar graph can exhibit infinitely many separated folds at a contact with divergent angular dilation

On a small half disk about zero construct a Pick function $W$, two univalent earlier test profiles $P_1,P_2$ and a holomorphic output primitive $H$ with
\[
 H(W(z))=P_2(z)-P_1(z),\qquad \Im W(z)\ge 2\Im z .
\]
Both earlier profiles and the output have finite limiting values at zero. The angular height ratio at zero grows to infinity subpolynomially on the imaginary ray. Infinitely many relative rescalings have actual ordinary critical points and non-affine inner limits. At those times the primitive scaled by the earlier univalent sizes degenerates to zero, with a subpower, not exponentially-in-log-height, loss.

Choose a nonnegative even $C^\infty$ function $b$ supported on $[-1,1]$ with integral one. For $0<\delta<1/4$ put
\[
 B_\delta(w)=\int_{\mathbb R}\frac{\delta^{-1}b((t-1)/\delta)
                            +\delta^{-1}b((t+1)/\delta)}{t-w}\,dt .
\]
This is Pick, odd where extended at zero, and purely imaginary on the imaginary axis. It satisfies
\[
  \begin{array}{ll}
 |B_\delta(w)|\le C\delta^{-1},\quad |B'_\delta(w)|\le C\delta^{-2}
                                      & (w\in\mathbb H),\\
 B_\delta(w)=c_\delta w+O(|w|^3),\quad c_\delta\to2
                                      & (|w|\le1/2),\\
 |B_\delta(w)|\le C/|w|,\quad |B_\delta'(w)|\le C/|w|^2
                                      & (|w|\ge2).
 \end{array}
\]
For the uniform bounds scale to the fixed Cauchy integrals of $b$ and $b'$ (integration by parts for the derivative). Their boundedness follows by subtracting the value at the nearest real argument on a symmetric interval of fixed size and bounding the Lipschitz remainder and the constant integral. The other estimates use the supports.

Take $t_j=e^{-j^2}$, $M_j=32^j$, $\delta_j=1/j$ for $j\ge10$, and
\[
               W(z)=2z+\sum_j M_j t_j B_{\delta_j}(z/t_j).
\]
The series converges uniformly in the upper half-plane, excluding the explicit linear term, by the first bound. It has the claimed height inequality and tends to zero at the origin. For scales $t_{j+1}\le |z|\le t_j$,
\[
          |W(z)|\le C j^2 M_{j+1}|z|,\qquad
          |W'(z)|\le C j^2 M_{j+1}.                               \tag{5}
\]
Indeed use the small-argument bounds through $j-1$, the uniform derivative and zero value at zero for the next two indices, and the large-argument bounds for the tail starting at $j+2$; the last geometric tails are bounded by $C M_{j+2} t_{j+2}^2/|z|^2$ for the derivative, with one extra factor $|z|$ for the value. On $z=iy$ in the same range, the small-argument term at $j-1$ alone gives $\Im W(iy)/y\ge c M_{j-1}$ by positivity and the support integral. Thus the asserted dilation bounds hold. On a real neighborhood of zero the boundary is real outside the union of the intervals of relative widths $\delta_j$ centered at $\pm t_j$; this real set has density one at zero.

On compact subsets of $\mathbb H$,
\[
 \frac{W(t_j z)}{M_j t_j}\ \longrightarrow\
                    Q(z)=\frac{2z}{31}+\frac{2z}{1-z^2}.          \tag{6}
\]
In fact all previous terms give $(2/31)z$ by the small-argument estimate and the geometric sum. The current term tends to the two point integrals and the subsequent terms vanish by the last bounds. This convergence also holds for derivatives. $Q$ is an inner rational Pick map. Its derivative on the imaginary ray is real and equals $2/31+2(1-y^2)/(1+y^2)^2$ at $iy$. It changes sign between $y=1$ and $y=\sqrt3$ and again for larger $y$. Thus actual ordinary zeros of $W'$ occur in each sufficiently late corresponding scale by the intermediate value theorem, since its derivative there is also real. By moving the normalized center to the first such point on a subsequence and dividing by its output height, one obtains a critical self-map of the half-plane fixing $i$.

For a nonzero primitive set on a small upper half disk
\[
           H(v)=v\exp\{-C_0\sqrt{\log(i/v)}\},\qquad
           C_0>2\log 32 .
\]
Take branches with $\Re\log(i/v)>0$ and imaginary part in $(-\pi/2,\pi/2)$. Its derivative is the exponential times $1+C_0/(2\sqrt{\log(i/v)})$. It has positive real part on a sufficiently small half disk, so is even univalent there. By (5) near the tip,
\[
                 |(H\circ W)'(z)|\le C j^2 M_{j+1}e^{-C_0(j-C)}
                                             \longrightarrow0 .
\]
Indeed $\log(1/|W|)\ge j^2-O(j)$ there. Shrink the input half disk and take $P_1(z)=z$, $P_2(z)=z+H(W(z))$. The derivative perturbation has uniform modulus less than $1/2$ there, giving univalence by convexity and the exact stated identity.

At the scales (6), the physical input derivatives are both $1+o(1)$ and the normalized output primitive, divided by the input size $t_j$, tends uniformly to zero on every fixed relative output disk. At its center the logarithmic loss of the corresponding derivative relative to the input scale is $-(C_0-\log 32)j+O(1)$ since $\sqrt{\log(1/(M_j t_j))}=j-O(1)$. This is $o(\log(1/t_j))$ in magnitude. The earlier normalized univalent maps agree in the limit. The critical windows of (6) are separated by growing logarithmic distances.

The observation in this second model is along a **single specified ray**. In particular its relative logarithmic slope converges toward cancellation on that ray. This is inconsistent with using it as a positive-measure stochastic counterexample to NCC48-06. The two models together show why the bare finite angular multiplicity assertion at bounded profiles, the formal equality of the scalar tests and deterministic subpower bounds are insufficient to infer global univalence of all measured lifts.
