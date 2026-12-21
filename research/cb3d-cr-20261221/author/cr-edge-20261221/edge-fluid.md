# A test using angular Fourier coefficients only on real fluid circles

## W1. Statement without a complex sector hypothesis on the wall

Consider the one-room circular mirror geometry of E with (E7). There is no hidden common fluid. Assume a physical match, so the two actual fields agree on their overlap and determine one physical field on the union of the two own exteriors. Use $W=\sqrt{\rho/b}$ times this field. In the notation $z=t+ix=r e^{i\phi}$ the local union of the fluids has
$$
         -\alpha(r,\theta)<\phi<\alpha(r,\theta),\qquad
         \mu(r)=\min_{\theta\in S^1}\alpha(r,\theta).
$$
Both arms of this union are buried walls. The sector containing $\phi=0$ is used. Smooth inversion at the two arms and (E7) give
$$
        \alpha(r,\theta)=3\pi/4+h_3 r^2-h_4 r^3+O(r^4).
$$

**Theorem W.** Suppose there is a first angularly nonconstant coefficient of the Taylor series of $\alpha(r,\theta)$ in $r$, at any finite order $p$. Suppose also that $\omega=\Im(\bar c\,c')$ has a real zero, with $c$ the physical degree-two coefficient. If for some $a,C>0$, $N\ge0$ the actual field has
$$
 \left|\frac{1}{2\pi}\int_0^{2\pi}
          W(r,\phi,\theta)e^{-in\theta}\,d\theta\right|
       \le C r^{-N} e^{-a |n|}
   \qquad(0<r<r_0,\ |\phi|<\mu(r),\ n\in\mathbb Z),              \tag{W1}
$$
then the wall is jointly real analytic at the entire seam, and the field admits analytic continuation there.

Only complete **real** circles in the glued fluid enter (W1). In particular neither a positive-arm sector wider than (NC1) nor an analytic continuation through either buried wall is a hypothesis. There is no derivative bound in (W1). The fixed exponential rate and at most power loss in the radius are assumptions, and are not established here for arbitrary smooth matches. The proof combines the physical interval where the true fluid extends deeper than the last complete circle with propagation of angular analytic estimates, then applies the growing-margin argument of Z.

Equivalently, in this class a genuine failure of analyticity at the seam requires failure of (W1) for **every** $a,N$ if a match exists. The conditions on the first varying coefficient can be checked in the original graph since the map from the wall graph to the polar argument uses inversion of $r=|u|(1+(H/u)^2)^{1/2}$ and $\arctan(H/u)$. A first varying coefficient of $H$ in degree $j$ gives such a coefficient in degree $j-1$ with a nonzero multiplier. In particular the present theorem leaves open the case of angular variation flat to every order.

## W2. Uniform angular bounds and the initial characteristic sectors

Let $\mathcal S$ denote the real meridian set $0<r<r_0$, $|\phi|<\mu(r)$, identified with the corresponding complex $z$ domain. The minimum need not be smooth. It is Lipschitz with local slope $O(r)$ by the uniform bounds for the smooth $\alpha$. In particular there is a uniform interior cone of length comparable with $r$ from each point of $\mathcal S$ at small radii. One can use a fixed narrow cone towards smaller absolute angles near either limiting side and an ordinary ball away from the sides. This follows also by scaling the annulus to radius one, on which the angular derivative bound for the bounding graphs as functions of scaled radius is $O(r^2)$.

All real transverse derivatives of the field of any fixed order are bounded up to the sides by smoothness of the original physical fields up to their own walls. The two sets of jets at the seam agree since the fields coincide in the common fluid. Thus the real expansion in homogeneous polynomials to any fixed order, with remainders and their differentiated estimates, is uniform on $\mathcal S$ and on the angular circle. This can be seen by local smooth extensions of the two physical fields and Taylor's theorem. In particular there are no logarithms. We show that a fixed angular strip works also for these estimates.

Let $W_n(X)$ denote the coefficients in (W1), here with $X=(t,x)$ the real meridian point. A one-sided finite difference of step $c r e^{-a|n|/2}$ along each of two independent interior cone directions and a bound on two real derivatives show
$$
          |\nabla_X W_n(X)|\le C r^{-N-1} e^{-a|n|/2}.
$$
The interpolating intervals have radii comparable with $r$ and the direction pairs can have determinant bounded below uniformly.

Each degree $j$ Taylor coefficient of $W$ on the circle has Fourier coefficients bounded by $C_j e^{-a|n|/2}$. Indeed for any $m\ge j$ extract that degree along a fixed interior radial line by polynomial interpolation through order $m$ at a fixed finite list of radii comparable with $r$. The coefficient is bounded by
$$
              C_m\left(r^{-N-j} e^{-a|n|}+r^{m+1-j}\right).
$$
Use $r=c e^{-a|n|/(m+1+N)}$ and then $m$ sufficiently large compared with $N+j$. A finite set of such directions recovers the whole homogeneous polynomial by interpolation. Consequently any fixed remainder after subtracting through degree $m$ has its Fourier coefficients bounded both by $C_m r^{m+1}$ and by $C_m r^{-N}e^{-a|n|/2}$. An analogous bound for its gradient costs $r^{-1}$. Taking geometric means and using arbitrarily high $m$ gives full power asymptotics with these first derivatives on a **fixed** smaller angular strip.

Use (A4)–(A5) on the sector $\mathcal S$. It is simply connected, symmetric under conjugation and the path of the two angular arcs and a positive central radius remains available. The proof there applies literally with the just established harmonic bounds, giving holomorphic continuation to $z,w\in\mathcal S$ independently and a fixed angular strip. The power expansions persist. For instance, subtract a solution of (A6) with polynomial characteristic data of the finite Taylor expansion as in B3. The remainder and its first derivatives on the real slice have the above uniform estimates, and the path bound in (A5) at scale $r$ preserves their order for the function after multiplication by $\exp(C(1+|n|)r)$ and a polynomial in $|n|$, absorbed on a smaller fixed angular strip. The polynomial solution can be constructed on a disk with that strip by reducing the spatial radius, since its finitely many coefficients have the same available strip for every order. We obtain (M1) with its power bounds throughout this initial product. This step inferred angular analyticity from (W1) only on complete fluid circles.

## W3. Beyond the last complete circle

Write
$$
 \alpha(r,\theta)=P(r)+a_p(\theta)r^p+O(r^{p+1}),\qquad
 \mu(r)=P(r)+a_{\min}r^p+O(r^{p+1}),\quad
 a_{\min}=\min_\theta a_p(\theta).
$$
Here $P$ is the common polynomial of degree $<p$ including the constant angle. Since $a_p$ is nonconstant, on a fixed open real interval $I$ and for small $r$,
$$
                      \alpha(r,\theta)-\mu(r)>c r^p .
$$
For a small fixed $\lambda>0$ choose
$$
      z_c=r e^{i(\mu(r)-\lambda r^p)},\qquad w_c=\bar z_c .
$$
The same argument will apply at the lower end. For real $\theta\in I$ the physical points at this center are at distance at least $c_1 r^{p+1}$ from the boundary of the glued fluid. Indeed the angular gap in the real meridian plane gives that distance in the plane by the uniform slope bound. In three dimensions angular displacements of size $O(r^{p+1})$ remain in a slightly larger interval with the same strict inequality after first shortening $I$, and radial and meridian displacements of that size change the gap by at most a fixed small multiple of $r^p$ if the displacement constant is small. The local description of the fluid then gives the ball inclusion. One can also obtain the bound directly from the graph defining the wall with transverse derivative bounded below and full gradient bounded above.

It follows that the holomorphic function
$$
                    Y(z,\theta)=W(z,w_c,\theta)
$$
initially given by W2 continues for each real $\theta\in I$ to $|z-z_c|<b_1 r^{p+1}$ with a uniform bound, where $b_1>0$ is independent of small $\lambda,r$. To see this, lift the unweighted physical solution times an extra exponential to a harmonic function. The ball Poisson formula extends it to a complex ball of a fixed fraction of the real radius with a constant times the supremum bound, by expansion of the kernel or since its denominator stays away from zero after scaling. Restrict to the complex meridian with $w=w_c$ and multiply by the analytic radial weight. Agreement with W2 follows by uniqueness on the real meridian slice for each fixed $\theta$. No complex angular neighborhood of the deeper-fluid part has been assumed.

On a fixed angular strip, W2 already supplies $Y$ on $|z-z_c|<b_0\lambda r^{p+1}$ with a uniform bound for some $b_0>0$. This is a disk inside $\mathcal S$ by the slope estimate. We explain how the larger disk for the real angular interval improves the radius on the **whole** circle.

If a holomorphic periodic function is bounded by $B$ on a strip and by $b\le B$ on a fixed open real interval, then it is bounded by $B^{1-\delta} b^\delta$ on a fixed smaller strip, for some $\delta>0$ depending only on the strip and interval. Indeed the maximum principle for the logarithm on a half-disk over a subinterval gives this estimate on a smaller interior disk, by positive harmonic measure of the diameter there. For an explicit lower bound one may instead use a rectangle over a subinterval $(x_0,x_0+L)$ with height $H$, and the harmonic function
$$
 \sin(\pi(x-x_0)/L)\,
       \frac{\sinh(\pi(H-y)/L)}{\sinh(\pi H/L)} .
$$
It is at most one on the base and zero on the other sides, and is positive on an interior closed disk. Then use a finite chain of overlapping disks and the three-circle inequality to reach the smaller closed strip modulo periods. Only fixed sets are used in this argument.

Apply this estimate to every Taylor coefficient of $Y$ in $z-z_c$. The two Cauchy bounds are $C(b_0\lambda r^{p+1})^{-n}$ and $C(b_1r^{p+1})^{-n}$ at degree $n$, decreasing the two constants $b_0,b_1$ by fixed factors for interior estimates. Thus the radius on a smaller fixed angular strip is at least
$$
                     (b_0\lambda)^{1-\delta} b_1^\delta r^{p+1}.
$$
Take $\lambda$ so small that this exceeds $10\lambda r^{p+1}$. We obtain uniform boundedness on the disk of radius $8\lambda r^{p+1}$. The complete expansion of W2 holds on a smaller disk of radius $5\lambda r^{p+1}$. Indeed the difference from the degree-$M$ polynomial has order $O_M(r^{M+1/2})$ on the inner disk from W2 and is uniformly bounded for each $M$ on the larger disk. A three-circle inequality with the fixed ratios of the three radii gives arbitrary prescribed orders on the intermediate disk upon starting with sufficiently large $M$.

It is important here that the second characteristic was kept at $w_c$. We return to the characteristic axis by solving
$$
 \widetilde W(z,w)=Y(z)+W(z_c,w)-Y(z_c)
         -\int_{z_c}^z\int_{w_c}^w L(s,h)\widetilde W(s,h)\,dh\,ds .
                                                                    \tag{W2}
$$
Use the disk just obtained and $w\in\mathcal S$, $|w|<2r$, with paths of length $\le C r$. These paths exist by W2's initial geometry. As in (A6), iteration gives convergence on a fixed smaller angular strip because the lengths in the two variables are bounded by $C r^{p+1},C r$, and the two factorials control all angular derivatives in the iteration. The solution agrees in the original product by uniqueness. It admits a limit at $w=0$ by boundedness, the input limits and the integral formula. This limit is the extended $f(z)$. The same subtraction of a characteristic polynomial solution as in W2 gives full power asymptotics. Here no derivative of a high angular mode has been transferred through a distance of order $r$ using only a strip of order $r^{p+1}$.

These continuations for varying $r$ glue along the angular arcs out from the central sector. For example the endpoint at each radius is obtained by a path in the new disk from $z_c$. The same continuation agrees for nearby radii because the center path is continuous, the new disk overlaps for nearby radii with a common open part of the initial sector, and the endpoint arcs with a smaller fixed margin stay in both disks. We therefore have characteristic data on
$$
               |\arg z|<\mu(|z|)+c_2 |z|^p                     \tag{W3}
$$
for some fixed $c_2>0$, with a fixed angular strip and all power asymptotics on decreasing $c_2$. Use both sides and reconstruct the product by (M1) on paths of length comparable with the radii. This proves a genuine continuation beyond the last complete fluid circles. The use of the deeper physical angular interval was essential.

## W4. From the power margin to a fixed sector

We give details of the use of Z, because the power $p$ and angular variation at that same order must be accounted for. By Y2, $\omega$ is not identically zero. It is real analytic by W2 and has a real zero by hypothesis, so neither $\omega'$ nor the nontrivial degree-two coefficient is identically zero. Choose an angular patch about a real point $\theta_0$ where $\omega'\ne0$ and $c$ is nonzero, arbitrarily near a minimizer of $a_p$. Rotate the components by a fixed phase so that $c_1\ne0$ there. These two nonvanishing properties hold on a sufficiently small complex angular disk.

On this disk the first-phase formal zero graph in either direction is analytic in the angular variable coefficient by coefficient. Indeed after dividing by the quadratic scaling its leading meridian root is simple. The coefficients determined by the formal implicit equations agree on the real line with the Taylor coefficients of the smooth physical wall, which is a common zero wall. In particular all terms of the arm angle of order $<p$ on this disk are the constants in $P$, and $a_p$ has its analytic extension there. Choose $\theta_0$ so that $a_p(\theta_0)-a_{\min}$ is a sufficiently small fraction of $c_2$, and then the disk sufficiently small so the variation of $a_p$ there is arbitrarily small. This latter reduction can be made after the root locations at the central angle have been fixed.

Apply Z3–Z6 with the following changes.

1. The initial geometry is (W3), with $\varphi(r)$ there replaced by $\mu(r)$ and $a_0 r^3$ replaced by $a_0 r^p$ with a sufficiently small fixed fraction $a_0$ of $c_2$. The center has upper argument $\mu(r)+t$ and $D=t+a_0r^p$. At $t=0$ the actual common root at the real arm is inside this margin by the choice of $\theta_0$ and the real angular interval around it. The identities continue in $z$ locally and then in the angular disk by simplicity. The opposite root continues from the exposed arm. For the latter continuation the second characteristic has a fixed interior margin when the first approaches the upper negative arm.
2. At the center of the angle patch the comparison root for the second characteristic on the lower side has argument
$$
              -\mu(r)+t+O(\delta r^p+r^{p+1}+r^2 t)
$$
and modulus divided by $r$ equal to $1+O(\delta r^p+r^{p+1}+r^2t)$, with $\delta$ as small as required by choosing $\theta_0$ near the minimizing set. To see this at $t=0$, evaluate the root first at $z=r e^{i\alpha(r,\theta_0)}$, where the conjugate point is a root through the available orders. The displacement to $r e^{i\mu(r)}$ divided by $r$ is $O(\delta r^p+r^{p+1})$. For increasing $t$ the derivative of the root in $z$ is $i+O(r^2)$ as in Z3. The other root remains in a fixed interior angular region. Consequently the disks of (Z8) lie in the fixed physical $w$ domain of (W3) at scale $r$. The slope of $\mu$ is $O(r)$ locally, which suffices for the radial changes in this check.
3. The variation of the comparison roots in the **complex angular patch** at fixed $z_0$, in the scaled $\eta$ variable, is $O(\delta' r^p)+O_M(r^{p+1})$, with $\delta'$ as small as needed by decreasing the patch. Indeed the first varying coefficient of the normalized root maps has degree $p$ by inversion of the two formal arm parametrizations. Its variation tends to zero with the angular disk radius. This estimate also holds in the angular norm used in Z4 by taking the working radius a fixed small fraction of the holomorphy disk. The same argument applies to both signs since the two walls are reflections. In Z5, the error $O_M(r^4)$ in the small-disk multiplier estimate is therefore replaced by this bound. Divided by $D$ it is as small as needed. More explicitly, before choosing the final angular radius the leading ordinary divisor $(\eta-\eta_\pm)c_1(y)(\pm i)$ has an inverse estimate bounded using just the nonzero value of $c_1$ at the center and a fixed fraction of the angular neighborhood. Thus the permitted size of this perturbation divided by $D$ can be fixed before the variation is made small. The other perturbations are made small subsequently by the choice of $l/D$ and the spatial scale.
4. The rest of the estimates use $D$ itself. The step (Z13) and the constant in (Z21) have no other lower bound requirement on $D$ except (Z12). The number of steps in (Z20) is now at most $C_2+C_3 p\log(1/r)$ and the sum of $D_j^{1/4}$ has the same geometric bound. Consequently the cost remains a fixed power of $1/r$. Since $D_j^2\ge a_0^2 r^{2p}$, take $M$ sufficiently large compared with $2p$ plus that power. All powers are available on the same smaller initial products by W2–W3. This gives a fixed additional angle on a nonempty angular patch, uniformly at small radii, with full power asymptotics.

In particular $f_i$ on that patch are available for $|\arg z|<3\pi/4+c_3$ for some $c_3>0$. This patch need not contain a stationary point of the leading phase. To pass to the full angular circle use once more the coefficient argument of W3. This time apply it directly to $f_i$ at centers $z_c=r e^{i(3\pi/4-\lambda)}$. The original sector from W2 gives a disk of radius $b_0\lambda r$ on the whole angular strip, and the improved sector gives a disk of radius $b_1 r$ for an open real subinterval of the patch. The same estimate in $\theta$ for the $z$ Taylor coefficients gives extension beyond $3\pi/4$ by a fixed positive angle, with a fixed smaller strip, taking $\lambda$ sufficiently small. Use the lower centers as well. The three-circle interpolation and gluing in W3 retain all power asymptotics. Reconstruction by (M1) now gives (N1) for both characteristics with the necessary expansions.

Apply Y3–Y5, including N2–N6 and M, at any real zero of $\omega$. The common graph identities needed there follow from physical matching, as in Y1. This proves Theorem W. Its opening step uses only the physical two-phase identities and the assumed angular regularity (W1) on complete circles. It does not assign a value of the field in any hidden common fluid.

## W5. Scope of the improvement

The projection of the actual field on complete circles is not known here to satisfy (W1) near their limiting negative angles even when each individual circle is contained in the open real fluid and has an analytic field. The theorem requires a **uniform** exponential rate. It supplies a proof with no complex meridian domain assumed and still needs that angular regularity. It does not turn an analytic collar into a globally closing chamber. The angularly flat nonrotational case and monotone winding without stationary points are not decided by this result.
