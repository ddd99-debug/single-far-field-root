# Paid steps on a union of shrinking seam windows, including the transverse phase

## HA1. The physical test

Keep the fixed one-room envelope and the actual local Robin experiment $C=i\,\mathrm{Id}$ of HS1. Use the same $\tau=\|t\|_2=\sqrt\Phi$, $P=\partial_\nu\Re v|_I$, $Y=\Im v/\tau$ and $Q_0=\partial_\nu Y|_I$. This result treats small-scale escapes of the normalized traces, including traces having no nonzero weak limit after a single radial dilation. Its geometric test is local at the rim and independent of the long-arc test of HS1.

Use the circular right-angle model in physical units, with
$$
     u=(\rho-b-x)/\sqrt2,\qquad a=(\rho-b+x)/\sqrt2,\qquad
                           \rho e^{i\theta}=z+iy_{\rm phys}.
$$
The positive face $\Sigma$ has $a=H(u,\theta)$, $u>0$, and the other wall $u=B(a,\theta)$ uses $B=H$ for positive arguments and a varying buried arm for negative arguments. Assume $H=O(u^3)$. On the buried face use $y=-a>0$. Near the seam use coordinates $X,Z,\theta$ in the room given by
$$
             u=X+B(-Z,\theta),\qquad a=-Z+H(X,\theta).
$$
Here $Z$ is a nonnegative coordinate in the room, distinct from the exterior field, denoted $U_O$ below. The two faces have $Z=0$ and $X=0$. The physical transverse metric there is Euclidean at the seam. Use the angular arclength coordinate $\vartheta=b\theta$ for scaling. These charts and their graph changes have the indicated finite smooth bounds in a sufficiently high fixed-order neighborhood as in HS1.

Let $G(\theta)$ be the nonzero leading pair of the prescribed exterior pressure, $g(u,\theta)=uG(\theta)+O(u^2)$. Require that $G$ never vanishes and that every critical point of its local argument is nondegenerate. This includes the case without critical points. The condition is invariant under a nonsingular real change of pair coordinates and multiplication by a positive scalar, since the induced map of directions is locally invertible. The margins for the leading data close to $(1,\cos\theta)$ in U supply this test as well. We use the actual leading exterior coefficient, not the conormal of an auxiliary free wave.

Fix a positive function $r_-(\tau)$ tending to zero with
$$
                   \log(1/r_-(\tau))=o(|\log\tau|)
$$
and a function $r_+(\tau)\ge r_-(\tau)$ tending to zero. On all dyadic scales $r$ between them use equally spaced angular centers $\vartheta_j$ with spacing between $r/2$ and $r$. In the window $D=(1,2)\times(-2,2)$ form
$$
    T_{rj}(x,s)=\frac r\tau\,
               t(rx,(\vartheta_j+rs)/b),\qquad
     \mathcal W^2=\sum_{r,j}\|T_{rj}\|_{(H^1_0(D))^*}^2 .           \tag{HA.1}
$$
Both complex components and their full real and imaginary parts are used. There is no selection of a phase direction or of one angular profile. The sum is bounded by a fixed constant by the actual area density and bounded overlap in the angular coverings.

**Window step.** For any fixed $\delta>0$, at all sufficiently small positive states in the indicated finite neighborhood with $\mathcal W\ge\delta$, one can take a real smooth reference graph increment $\xi$ supported on the buried side with
$$
             \Phi_{\rm new}\le (1-\tau^{o(1)})\Phi,\qquad
                  \|\xi\|_{C^k}\le \tau^{1/2-o(1)}
                       \quad\text{for every fixed }k.             \tag{HA.2}
$$
Here the lower bound on the fraction gained means that for every fixed $\epsilon>0$ it is at least $\tau^\epsilon$ when $\tau$ is small enough. The upper bounds have the same uniform small-exponent convention. All shape motions use the same fixed reference and recompute the real system. The costs to halve are summable while this test persists, as detailed in HA7. The test can be combined with (HL.2) at other steps of the very same experiment. In particular (HA.1) admits an entirely transverse leading pair.

## HA2. A weighted estimate for the actual normalized imaginary solution

We prove in a fixed small collar, with $R=(X^2+Z^2)^{1/2}$,
$$
       \int_{R<R_0}
               \frac{|\nabla Y|^2+|Y|^2/R^2}{R}\,dX\,dZ\,d\vartheta
                  +\int_{\Sigma,\,X<R_0}\frac{|\gamma Y|^2}{X^2}
                                                     \le C .       \tag{HA.3}
$$
All norms of gradients here are in the fixed chart, uniformly equivalent to the physical ones. By (HS.4), $Y$ has bounded energy, zero trace on $I$ and $L^2$ conormal $-\Re t/\tau$ on $\Sigma$ with norm at most one. In the chart the principal divergence-form matrix equals identity plus $O(R)$ and the mass density is bounded. Use a radial cutoff $\chi=1$ near zero supported in a small collar, and test the real equation by $\chi^2 Y/(R+\epsilon)$ with $\epsilon>0$.

Write $p=(R+\epsilon)^{-1}$. For the flat transverse cross term, integration by parts gives
$$
    \int \chi^2 Y\nabla Y\cdot\nabla p
       =-\tfrac12\int\chi^2 |Y|^2\Delta p+O(1),
        \qquad \Delta p=\frac{R-\epsilon}{R(R+\epsilon)^3}
                                        \le p/R^2 .                \tag{HA.4}
$$
We sum over components. There is no conormal of the weight on the straight rays. For fixed $\epsilon$ the calculation follows by smoothing the radial argument at zero or deleting a sequence of inner circles. Indeed the unweighted angular inequality below makes $\int|Y|^2/R^2$ finite and the weight gradient bounded for fixed $\epsilon$. The cutoff derivatives cost only the ordinary energy. In each transverse quadrant the angular Poincaré inequality of the interval of length $\pi/2$ with one Dirichlet end gives
$$
             \int \chi^2 p |Y|^2/R^2
                      \le\int\chi^2 p|\nabla_{X,Z} Y|^2 ,
$$
since its lowest mixed eigenvalue is one. This controls the potentially negative term of (HA.4) by one half of the gradient term. The metric errors are absorbed on taking the collar small, since $|\nabla p|\le p/R$, and the mass term has an additional factor $O(R^2)$ in the angular estimate. On the Neumann side $Z=0$ the trace bound in the angular interval from its zero end gives
$$
          \int \chi^2 p^2|\gamma Y|^2\,dX\,d\vartheta
                 \le C\int \chi^2 p|\nabla_{X,Z}Y|^2
$$
by $p^2\le p/R$ and polar integration. Thus the boundary load costs at most a constant times the square root of this energy and is absorbed. Monotone passage in $\epsilon$ proves (HA.3). The right angle and the zero data on just one of the two sides were both used.

## HA3. A window forces a nonnegligible buried pressure

Under (HA.1) with $\mathcal W\ge\delta$ there is a dyadic $r$ in the indicated range such that
$$
                 |Q_0(y,\theta)|\ge c_\delta
                    \quad\text{somewhere with }r<y<2r .           \tag{HA.5}
$$
We give a compactness proof that allows the trace to be distributed over many windows and many scales.

Use the fixed scaled box
$$
             \mathcal B=(0,4)^2\times(-4,4)
                    \quad\text{in } (x,z,s).
$$
For each $r,j$ set $Y_{rj}(x,z,s)=Y(rx,rz,\vartheta_j+rs)$ with the third input in arclength. Use the fixed subregion $\mathcal B'=\mathcal B\cap\{(x^2+z^2)^{1/2}>1/4\}$. Write $M_{rj}^2$ for the sum of the squared $H^1(\mathcal B')$ norm of $Y_{rj}$ and the squared $L^2$ norm of the scaled trace $T_{rj}$ on the larger bottom face $(1/4,4)\times(-4,4)$. These regions are connected, contain $D$ on the bottom and have an open side patch $x=0$, $1<z<2$. In these regions
$$
                         \sum_{r,j} M_{rj}^2\le C .               \tag{HA.6}
$$
In fact the squared gradient norm on a scaled box costs $r^{-1}$ times the physical local energy, the squared value norm costs $r^{-3}$ times the physical local mass, and the transverse radius is comparable to $r$. These are exactly the weights in (HA.3). Both radial and angular overlap are bounded for the boxes and the larger bottom faces. The trace contributions use $\|t\|_2=\tau$.

Put $d_{rj}=\|T_{rj}\|_{(H^1_0(D))^*}$. By (HA.6) the sum of $d_{rj}^2$ over $d_{rj}\le c M_{rj}$ is at most $C c^2$. The sum over $M_{rj}<r$ is at most $C\sum_r r$ because there are $O(1/r)$ angular centers. This tends to zero. Thus some window has $M_{rj}\ge r$ and $d_{rj}\ge c_\delta M_{rj}$.

Suppose (HA.5) fails along a sequence with the maximum of $|Q_0|$ on all the stated annuli tending to zero. Take a selected window at each step and divide $Y_{rj},T_{rj}$ by its $M_{rj}$. The normalized fields are bounded in $H^1(\mathcal B')$ and satisfy equations tending to that of the flat harmonic quadrant, with zero Dirichlet value on $x=0$. On $x=0$, $1<z<2$ the normalized conormal tends to zero, since it is the physical $Q_0$ times $r/M_{rj}$ and the geometric density factor is bounded. Hence the weak limit has zero Cauchy data on an open side patch by the weak Green identity. Interior uniqueness after zero extension gives zero throughout the connected region. On the bottom the rescaled Neumann data are minus the real part of $T_{rj}/M_{rj}$ up to the chart density converging to one. Thus that real part tends weakly to zero on $D$. The imaginary part is $r$ times the trace of $Y_{rj}/M_{rj}$ there and tends to zero in $L^2$. The bounded $L^2(D)$ sequence therefore tends to zero in the dual of $H^1_0(D)$ by compactness. This contradicts the selected window and proves (HA.5).

## HA4. Pressure direction up to the shrinking windows

We next prove the uniform estimate, with $r$ selected above, on $r/4\le y\le 2R_0$ for a fixed sufficiently small $R_0$,
$$
       \frac{\sqrt{\rho/b}\,P(y,\theta)}{y}
           =G-\frac{y^2}{12}\mathcal L_0 G+O(y^3),\qquad
                 \mathcal L_0=1+b^{-2}(1/4+\partial_\theta^2).
                                                                    \tag{HA.7}
$$
Here $\rho$ is evaluated on the current buried face. The remainder after up to three angular derivatives and zero or one $y$ derivative has the same estimate losing one power per $y$ derivative. This is an estimate at positive loss. In particular it does not assume arbitrary continuation of the exterior field across the physical wall.

Use the conjugated field $\widetilde U=\sqrt{\rho/b}\,U$ on each side and identify a physical complex field with its two real components. In the variables of HA1 the conjugated equation is
$$
   \big(\partial_u^2+\partial_a^2+1+
                 \rho^{-2}(1/4+\partial_\theta^2)\big)\widetilde U=0 .
$$
By Theorem E on the true exterior edge coefficients, applied through degree four with the two transverse variables interchanged, the polynomial part through this order for $\widetilde U_O$ is
$$
    uaG-\frac{ua(u^2+a^2)}{12}\mathcal L_0G
               -H_3 (u^4-6u^2a^2+a^4)G,\qquad H_3=[u^3]H.         \tag{HA.8}
$$
In fact the pressure fixes the first term. There is no cubic correction because $H=O(u^3)$. The quartic particular solution gives the required Laplacian, and the displayed harmonic correction gives both Dirichlet traces to that order. There is no further trace-free exchange-symmetric harmonic of degree three or four. At degree four the trace-free one is antisymmetric. The remainder is $O((|u|+|a|)^{9/2})$.

Unlike the exterior of the envelope, the physical single-wall exterior of $A$ is smooth up to the entire edge. The true $\widetilde U_A$ has uniform Taylor bounds through the required fixed finite orders there, by the fixed high-order chart bounds, continuity of the exterior inverse on the compact lower-order class and local Dirichlet regularity. Equivalently, the ordinary local Taylor estimates follow by smooth extension from the flattened single-wall chart using finitely many normal reflections with matching derivatives. Write its Taylor polynomial in $u,a$ through degree four at each $\theta$. Its coefficients differ from those of (HA.8) by $O(\tau^\alpha)$ in $C^3_\theta$ for some fixed $\alpha>0$.

To check the last claim, take a box $u,a\in(\epsilon,2\epsilon)$ in $E$, at each angle. On this box times the full angular circle (G2) of [flow-glue.md](flow-glue.md) gives $L^2$ error $O(\tau)$ between the conjugated fields. Both Jacobian and conjugation are bounded with bounded inverse. The constants in (G2) are uniform by the fixed compact chart bounds. In the compact-family argument there only finite bounds are needed here. Indeed the graph pullbacks and inverses use first derivatives, the crossed normal estimates and reflected right-angle regularity use bounded second derivatives and uniformly regular face charts, and one retains extra finite derivatives for the single-wall Taylor estimates above and compactness. The pullbacks near the seam can use the $X,Z,\theta$ chart above. Alternatively extend a buried graph change off $I$ in a tube of depth proportional to $y$, with cutoff there. Through any required finite order the derivatives are bounded by Taylor's theorem on the buried change, whose jets at the seam vanish and whose sufficiently high finite derivatives are uniformly bounded. This fixes the open face. Thus by scaling the transverse box to unit size and finite-dimensional equivalence on polynomials of degree at most four, the $L^2_\theta$ error in each coefficient is at most
$$
                      C\epsilon^{-4}(\tau/\epsilon+\epsilon^{9/2}).
$$
Take $\epsilon=\tau^{1/10}$ and interpolate with uniform sufficiently high angular bounds for the coefficients, then use one-dimensional Sobolev embedding. This proves the claim with some positive exponent.

On $I$ one has $u=B(-y,\theta)=O(y^3)$ and $a=-y$. Its outward normal from the room is $-(1+O(y^4))\partial_u+O(y^2)\partial_a+O(y^3)\partial_\theta$ in these coordinates. Conjugation commutes with taking the normal derivative up to its scalar factor since the trace on $I$ is zero. For the physical field $\widetilde U_A$ substitution of (HA.8) gives (HA.7) with an additional error of size $O(\tau^\alpha/r^C)$ for a finite $C$ including the needed derivatives. In particular the harmonic quartic correction has $u$ derivative $O(y^5)$ on this face. Finally the difference between $\Re v$ and the physical pair from $U_A$ is $O(\tau)$ in $L^2(Q)$ by (G2). The difference solves the homogeneous equation with zero Dirichlet data along $I$. Local boundary estimates in balls of radius comparable to $y$ away from $\Sigma$ therefore cost only a fixed polynomial in $1/r$ for all required pressure derivatives. Every $\tau^\alpha/r^C$ is smaller than any fixed power of $r$ for small enough $\tau$ by HA1. This proves (HA.7). By the same local estimates from bounded energy, all fixed finite derivatives needed below for $P,Q_0$ on this strip are bounded by a fixed power of $1/r$ after choosing the prior order sufficiently high.

## HA5. A transverse phase cannot concentrate at the edge without a negative Hessian direction

Write $\psi=\arg P$, $\psi_0=\arg G$ locally. By (HA.7), $p=|P|\asymp y$ and
$$
       \psi=\psi_0+k(\theta)y^2+O(y^3),\qquad
           k(\theta)=-\frac{\det(G,G'')}{12 b^2|G|^2}.            \tag{HA.9}
$$
Use the derivative bounds from (HA.7). In particular at each critical point of $\psi_0$,
$$
                          k=-\psi_0''/(12 b^2).
$$
The sign in this formula is important.

For sufficiently small fixed $R_0$ we have $|\nabla_I\psi|\ge c y$ on the strip. Moreover every point of $r\le y\le2r$ is joined to $y=R_0$ by a rectifiable level arc of $\psi$ of uniformly bounded length, remaining between its initial $y$ and $R_0$. To verify this, work outside small critical neighborhoods first. The angular derivative is bounded away from zero there and the level equation has $d\theta/dy=O(y)$. Use slightly larger regular neighborhoods for the continuation. Near any critical point $\theta_*$ of $\psi_0$, take windows with $\psi_{\theta\theta}$ of constant sign $\sigma$ bounded away from zero in absolute value. There are finitely many such points by nondegeneracy and compactness. On the enlarged window $\psi_y$ has sign $-\sigma$ and $|\psi_y|\asymp y$. At each $y$ the unique local angular critical point $\theta_c(y)$ is within $O(y^2)$ of $\theta_*$ and has derivative $O(y)$. In local lifts put
$$
  D_c(y)=\psi(y,\theta_c(y)),\qquad
  \psi(y,\theta)=D_c(y)+\sigma S(y,\theta)^2 ,
$$
where $S$ equals $\theta-\theta_c(y)$ times the positive square root of the integral Taylor coefficient of $\sigma\psi$. It has uniformly positive $\partial_\theta S$ on a small window and bounded $\partial_y S$. Starting at $(y_0,\theta_0)$ in a smaller window, keep the initial sign of $S$ or choose either sign if initially zero. Set
$$
           S(y)^2=S(y_0,\theta_0)^2+
                          \sigma(D_c(y_0)-D_c(y)).
$$
The right side is nondecreasing since $D_c'$ has sign $-\sigma$. Hence $S(y)$ has bounded total variation, and its change is at most $C R_0$. It is absolutely continuous, including the possible initial square-root endpoint. The inverse angular chart then gives the required level arc. Choosing $R_0$ small ensures it stays in the enlarged window. This also proves the gradient bound. These arguments use only local phase lifts.

On the enlarged strip $r/4\le y\le2R_0$ decompose the true pressure by
$$
       Q_0=A JP+D P,\qquad
           A=\frac{JP\cdot Q_0}{p^2},\qquad
           D=\frac{P\cdot Q_0}{p^2},                               \tag{HA.10}
$$
where $J$ rotates the pair by a positive right angle. Throughout HA5–HA7 $A$ denotes the transverse coefficient only. By HA4 we have $\|\nabla_I A\|_\infty\le C r^{-M_1}$ with fixed finite $M_1$ and $|A|\le C$ on $y=R_0$ by estimates at fixed distance. Fix an integer $K>M_1+6$. Let
$$
        l=\lceil1+|\log \tau|\rceil,\qquad
                       N=\left\lceil(l+1/r)^B\right\rceil ,
$$
for a sufficiently large fixed integer $B$. Thus $N=\tau^{-o(1)}$. We claim that either
$$
                 \sup_{r/4\le y\le 2R_0}|P\cdot Q_0|\ge N^{-20}   \tag{HA.11}
$$
or at some point with $r\le y\le R_0$ some unit tangent $w$ gives
$$
                             (w\psi)(wA)<-r^K .                   \tag{HA.12}
$$

Indeed if (HA.12) fails, use an orthonormal frame in the gradient and level directions. The symmetrized product of the two gradients plus $r^K$ times the identity is positive semidefinite. Its determinant gives, with $L$ a unit tangent to the level,
$$
       |LA|\le\frac{2\sqrt{r^K(|\nabla_I\psi||\nabla_I A|+r^K)}}
                          {|\nabla_I\psi|}=o(1).
$$
Integrate on the arcs just constructed. It follows that $|A|\le C'$ on the whole annulus $r\le y\le2r$. If (HA.11) also fails, then $|Q_0|\le C''r+C''N^{-20}/r$ throughout that annulus by (HA.10), contradicting (HA.5). This proves the claim. The connection of these levels to a fixed positive distance replaces a long-arc or spectral assumption on the buried phase.

## HA6. Realizing the negative direction at polynomial cost

We use (HS.5) and (HW.7)–(HW.8) of [flow-phase-descent.md](flow-phase-descent.md) and [flow-phase-wave.md](flow-phase-wave.md). We detail the scale changes since the support is now allowed to approach the edge. The finite integer $B$ in HA5 can be increased after all fixed powers of $1/r$ below have been set. In particular any finite list of factors $C r^{-M}$ with fixed exponents can be made $o(N^{1/10})$ by taking $B$ large enough. Keeping several such factors together is allowed by first summing their exponents. The support of each direction is at distance at least $c r$ from the edge and $\bar\Sigma$. For displacements with that property a reference extension has first derivative bounded by $C\|\xi_0\|_{C^1}$ independently of $r$, for scalar speed $\xi_0$. For example the usual extension into the normal tube may be tapered at depth $c' r$ on both sides. Its extra derivative costs $C\|\xi_0\|_\infty/r$, bounded by $C'\|\xi_0\|_{C^1}$ on our disks of diameter at most $c'r$. Use graph coordinates on the current wall with a uniform transverse angle of the reference fibers. Compactness of the fixed atlas gives the same estimates there. Thus the directional trace derivative bounds and remainders in HS3 apply uniformly.

If (HA.11) holds take a real unit-height signed bump in reference coordinates on a disk of radius $cN^{-21}$ centered at a witnessing point. The first derivatives of $P\cdot Q_0$ are bounded by a fixed power of $1/r$ on a slightly enlarged strip by local regularity. The normal projection has a fixed nonzero margin. Thus $-\Phi'\ge c_1\tau N^{-62}$. The absolute second derivative on the segment is at most $C N^{42}$ for a small motion by HS3. A displacement parameter $c_2\tau N^{-104}$ with sufficiently small fixed $c_2$ gives decrease at least $c_3\tau^2N^{-166}$ with $C^k$ cost at most $C_k\tau N^{21k}$. We use a fixed smooth bump profile scaled in the reference chart.

In the remaining case choose the point of (HA.12) and a real linear phase $\phi$ in local surface coordinates with physical gradient perpendicular to the witnessing tangent there and of unit size there. Write $e_2$ for the unit direction along $\phi$ levels, and $g_\phi=|\nabla_I\phi|$. There is a disk of radius $r^{K'}$ on which $g_\phi$ is bounded above and below and $(e_2\psi)(e_2 A)\le-r^K/2$. Here $K'>2$ is fixed and sufficiently large by the polynomial derivative bounds in HA4. Use a fixed smooth nonzero bump scaled to this disk for $\chi$. On the disk choose a bounded local lift of $\psi$. For
$$
 h_j^0=\chi\cos(N_j\phi)/p,\qquad
 N_j=N+j\lfloor\sqrt N\rfloor,\qquad 1\le j\le\lfloor N^{1/3}\rfloor ,
$$
the real quadratic form $\mathcal B(h)=\int_I h A JP\cdot L(hP)$ of HW4 satisfies
$$
    4\mathcal B(h_j^0)
      =N_j^{-1}\int_I\frac{\chi^2}{g_\phi}(e_2\psi)(e_2 A)
                         +O(r^{-M_2}N^{-2})
       \le -c r^{K+2K'}N^{-1}                                    \tag{HA.13}
$$
for some finite $M_2$ and sufficiently large $B$. Here $L$ again denotes the real symmetric part of the Robin-room Dirichlet-to-Neumann operator as in HW1.

We record why the constants in the expansion cost only fixed polynomial factors. The geometry and normal collars on the entire smooth physical wall have the given finite bounds. Use the local expansion of HW2 with inward cutoff at depth $c r^{K'}$ to avoid the opposite face. Its derivative costs are fixed powers of $1/r$ and its derivative support contributes an exponential $e^{-c' N r^{K'}}$, negligible through every required finite order for $B>K'+1$. The coefficients of the normal expansion are obtained by fixed finite additions, derivatives, products and divisions by the gradient length and nonsingular metric factors. They therefore have polynomial bounds by HA4 and the scaled cutoff bounds. The same applies to the parameter derivative in HW4, because the phases $\phi\pm(\psi+\eta A)/N_j$ stay uniformly regular in gradient length for $|\eta|\le1$ on taking $B$ large. The variational inverse is uniform. Local conormal estimates for the residual on the carrier disk use a homogeneous Dirichlet patch away from $\Sigma$, whose scaled estimates lose only fixed powers of $1/r$. Thus the estimates for the remainder in (HA.13) follow directly by taking the fixed extra expansion orders in HW2. The off-diagonal entries have bound $C r^{-M_3}N^{-6}$ for finite $M_3$ by HW4, integrating twenty times against the frequencies separated by at least $c\sqrt N$. No further derivative count depends on $B$. Taking $B$ large enough gives a negative bound $-c'N^{-2}$ for $\mathcal B$ on all combinations of the carriers with real coefficients of Euclidean norm one.

As in HS4 divide each scalar by the normal projection, pull it to the fixed reference and smooth there on scale $N^{-64}$. Denote a unit coefficient combination of these smoothed reference scalars by $\xi_0$ and its true normal speed by $h$. All supports remain inside the larger strip of (HA.11). The presmoothing $C^j$ bounds through $j=3$ on a single scalar are $C r^{-M_4}N^j$ for finite $M_4$. The error in $C^2$ for the combination is $O(N^{-60})$ by the first moment estimate and the coefficient sum bound $N^{1/6}$, taking $B$ large. The resulting bounds are
$$
       \|\xi_0\|_{C^2}+\|h\|_{C^2}\le C N^4,\qquad
              \|\xi_0\|_{C^k}\le C_k N^{64k+2}.                   \tag{HA.14}
$$
For the second estimate only the sup norm before smoothing is needed. The localized $C^2$ to $L^2$ operator bound of HW1 costs at most another polynomial factor in $1/r$ by the scaled trace lift and local estimates. Hence the smoothing error in the cross term is $o(N^{-3})$. The omitted term $D P$ in (HA.10) contributes at most $C r^{-M_5}N^{8-20}=o(N^{-3})$ by the failure of (HA.11), with $L$ left acting on $hP$. We obtain, on the entire coefficient sphere,
$$
           \int_I h Q_0\cdot L(hP)\le-c''N^{-2}.
$$
The geometric remainder in (HS.5) is at most $C\tau N^{-12}$.

## HA7. Suppression of the transfer and payment for all steps

To use the preceding negative bound we still have to pay for the positive term $2\|\gamma w_{hP}\|_2^2$ in (HS.5). The solution $w=w_{hP}$ has $H^1$ norm bounded by $C r^{-M_6}N^4$ for finite $M_6$ by a scaled lift and the bounded inverse. Use the linear conditions of HS5 on this exact solution with $m=\lceil10 l\rceil$, as follows. In a physical ball of radius $c r$ about the disk center, disjoint from $\bar\Sigma$, take a radial separating function zero on the innermost third and one on the outermost third and beyond. The carriers are supported inside the innermost third by $K'>2$. Use the bands $A_j$ and half indices of HS5 with this function. Their nested margins have length bounded below by a constant times $r/m$. The Caccioppoli constant from one band to its next inner half index is at most $C m/r$. The input on $I$ vanishes throughout those bands, so the extension by zero is in $H^1$ locally. Impose zero averages of that extension over the grid cubes of side $\eta r/m$ meeting each $A_j$ for $1\le j\le m$, on both complex components. These are $O_\eta(m^4)$ real homogeneous equations, since the whole region has diameter $O(r)$. They admit a real unit coefficient vector for $B>15$ and small enough $\tau$. Cube Poincaré then gives the contraction $C'\eta\le 1/2$ at each index after fixing $\eta$ sufficiently small. The additional central cutoff, with derivatives bounded by $C/r$ and $C/r^2$, gives a cut field unchanged near $\Sigma$, zero on $I$, with volume forcing of norm at most $C 2^{-m}r^{-M_6-2}N^4$ by one more central Caccioppoli estimate. The uniform inverse yields
$$
                             \|\gamma w\|_2\le \tau^2 ,
$$
since $N=\tau^{-o(1)}$. The same lift without cancellation bounds $\|\gamma w_{hQ_0}\|_2\le C N^5$ by choosing $B$ sufficiently large. All lower requirements on this one integer concern only finitely many powers in HA5–HA7.

By (HS.5) the selected direction satisfies $\Phi''\le -c\tau N^{-3}$ and $\|t'\|_2\le C\tau N^5$. Choose its sign to give $\Phi'\le0$. With step parameter $z=\sqrt\tau N^{-30}$ the trace expansion of HS6, using (HA.14), bounds the loss error after the quadratic part by
$$
              C(\tau z^3N^{15}+z^4N^{20})=o(\tau z^2 N^{-3}).
$$
Thus the actual loss decreases by at least $c'\tau^2N^{-63}$ and the scalar movement in $C^k$ costs at most $C_k\sqrt\tau N^{64k+2}$. Together with the first case of HA6 this proves (HA.2). In particular no sign conclusion was inferred from the cross term alone.

For an iteration, on $a/2<\tau\le a$ the supremum of $N$ over admissible scales and errors is $a^{-o(1)}$ as $a\downarrow0$, directly from the restriction on $r_-$. Hence the number of HA steps starting in that range is at most $a^{-o(1)}$ by telescoping the decreases, even if other genuine decreases intervene. The total HA motion in that range in any fixed $C^k$ norm is at most $a^{1/2-o(1)}$. These costs sum over dyadic ranges. If one alternates with the steps of [flow-log-descent.md](flow-log-descent.md) under its own geometric test, add the HA costs to (HL.14) at each stage of its finite-order bootstrap. The count for each type only uses monotonicity of the common $\Phi$ and its own gains. Thus for a sufficiently small starting loss with fixed low-order margins the chart remains valid and one has smooth convergence if the tests keep permitting steps. Every increment vanishes in a neighborhood of the seam. Convergence in all fixed orders retains the full matched jet there even though the supports need not stay away uniformly. The final legality and exact match in the event of continuation to zero follow from HS7 and (R1).

This does not verify entry under the smallness threshold for any particular finite anchor or persistence for any one room. For the combined theorem a remaining positive stop must satisfy both
$$
        \|t/\tau\|_{H^{-1}(\Sigma)^2}< B_*/|\log\tau|,
                  \qquad \mathcal W<\delta .
$$
High oscillation within all relevant windows, concentration closer to the edge than the lower scale, and concentration away from the tested windows are not ruled out by this argument. In particular (HA.1) cannot be replaced here by unit total trace norm. Status of the full construction remains OPEN.
