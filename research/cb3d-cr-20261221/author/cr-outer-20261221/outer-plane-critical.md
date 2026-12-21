# The critical weight from the buried characteristic ray

## IT1. Endpoint improvement

Use the strong version of IW with $\alpha_+>\pi/2$ and allow $\alpha_-=0$. In particular the full collar has an angular strip but the buried meridian can be merely smooth. We prove a critical estimate with these hypotheses, requiring no additional geometry. Our observation is still the actual single projection (PI.2).

**Theorem IT.** For $t$ sufficiently small and some fixed $D>0$, $d(t,\theta)$ and its angular derivatives of every fixed order continue holomorphically with at most polynomial growth in $1/|t|$ to
$$
                     |\arg t|<3\pi/4-D|t| .                       \tag{IT.1}
$$
The zero-sum test in IW1 thus applies with $\lambda=2/3$, including observations on separate meridians from a set of angles with an accumulation point. With all real rows (PI.3) at one angle, it suffices for full complex equality of the far fields that
$$
              \sum_{j\ge1} \frac{2^{j/3}}
                             {(A_{2^j}^{\rm r})^{2/3}}=\infty ,    \tag{IT.2}
$$
where $A_N^{\rm r}$ uses just the real arguments of (PI.4) about that one point. One may instead use only the real signed **height**, setting
$$
 \mathcal L_N=
     \max\left\{2,\max_{1\le m\le N}\left(
           \sup_{\rm real}
       \frac{|H(u,y)-T_{m-1}H(u,y)|}
            {(m!\log^m(e+m))^{3/2}(|u|+|y|)^m}\right)^{1/m}\right\}.
$$
Then it suffices that
$$
                   \sum_{j\ge1}\frac1{j\mathcal L_{2^j}^{2/3}}
                                                  =\infty .       \tag{IT.3}
$$
For example a fixed exponential times $(m!\log^m(e+m))^{3/2}$ is enough for the real remainder constant at that point. These are single-material implications. Neither an even Taylor comparison field nor the analyticity assumptions alone give (PI.3) or the cost.

The new ingredient is a two-variable integration surface on the true wall. In the meridian alone the complexified kernel encounters singularities from points at nearby real angles, even before reaching the angle $3\pi/4$. We keep the negative meridian real and deform the angular integration through the critical region. Control to within $O(|t|)$ of the limiting angle gives (IT.2) via a boundary integral, which does not follow by inserting the endpoint in (IW.2).

## IT2. Bounds on the physical integration wall

Fix $\xi>0$ small enough that
$$
                  \pi/2+3\xi<\min(\alpha_+,\pi).
$$
At the positive wall, $V$ and its Cartesian first derivatives restricted to the graph have analytic continuation to $|\arg s|<\pi/2+2\xi$ at small radii with a fixed angular strip about the real angle. Their bounds are polynomial in $1/|s|$ by (IW.3).

At every **real** meridian argument on the two arms, including zero, these traces also have a common angular strip with bounded values. For precision, take the chart (PI.9) on the full real annular collar. As in IW3 apply the angular translation in this chart, with a smooth cutoff near the far boundaries depending only on the real $(X,Y)$, identically one in a smaller collar. The $Y$ gradient absorbs mass on zero-boundary tests. The inverse is uniform for a small complex translation by the fixed angular strip and real-argument graph derivative bounds. Thus in the smaller collar the Fourier coefficients of the pulled-back field have $L^2$ norm at most $C e^{-c |l|}$ by the identity for real shifts. Since the real field is smooth up to the wall, the coefficients have uniformly bounded real Sobolev norms through every **fixed** order. Interpolation at a larger fixed order and embedding on the rectangle give $C e^{-c' |l|}$ through first derivatives on a smaller rectangle, with $c'>0$. Angular derivatives cost only powers of frequency. This proves the claim by Fourier summation and the chart rule for physical derivatives. This also supplies the same angular bounds for the wall parameter derivatives themselves, using the hypothesis of IW1. Use the arclength variable $y=b(\theta-\theta_0)$ for these continuations.

For the cost assertion take $R$ from (PI.8) with $A_* = A_N^{\rm r}$, and $W=V-S_N$. Only the **real** part of the comparison of PI2 is used. On real $|s|+|y|<c_1 R$ the values and first derivatives of $W$ on the wall are bounded by $C R^{-C}e^{-cN}$. We need the following extensions of that smallness.

1. At each real $s$, $|s|<c_2 R$, the same observations are bounded by $C R^{-C}e^{-c'N}$ for complex $|y|\le c_2 R$, reducing $c_2$.
2. At positive-branch arguments $|\arg s|\le\pi/2+\xi,\ 0<|s|<c_2 R$, the corresponding bound is $C |s|^{-C}e^{-c'N}$ for complex $|y|\le c_2 R$.

For item 1 apply the two-constants theorem to each holomorphic trace on the two half-disks in $y$ with real diameters about zero of size $c_1 R/2$. The larger-disk bounds are polynomial since the angular strip bounds hold and $S_N$ is analytic with the bounds of PI2 on this whole chart image. Here $H(s,y)=O(s^2)$ at real meridian values and complex angles by the real-argument strip assumptions including the first two derivatives. For item 2 first use the annular log rectangle of RP2 in $s$ at each fixed real $y$ in that diameter, using the just stated real smallness. Its two sides in argument can be as far as $\pi/2+3\xi/2$. The bound for $V$ there is from (IW.3), and the positive graph has the uniform $O(s^2)$ estimate for complex $y$, so the same polynomial bound holds for $S_N$ in the chart and the needed derivatives. Harmonic measure of the real base at the target is bounded below by a fixed constant from the fixed margin, as in RP2. Then use the half-disks in $y$ as in item 1. These arguments justify both bounds with possibly reduced positive exponents. The constants do not require bounds on the negative arm at any nonreal radius.

## IT3. Turning both integration variables

Use Green's representation and differentiated kernels as in PI4, with observation at the central angle $y_0=0$. The real surface box width is denoted by $R_b$ there. We may choose $R_b$ a fixed small multiple of $R$ in the cost comparison to meet all the bounds in IT2. For $V$ alone we take a small fixed $R_b$ and the center anywhere on the circle. Keep $T=|t|<c_3 R_b$ with $c_3$ small. All other faces are handled as in PI4. On $Y=0$ use (PI.14) and the polynomial
$$
                  Q_t(s)=2t^2-2st+s^2
                         =(s-(1+i)t)(s-(1-i)t).
$$
We describe the deformation for $t=T e^{i\tau}$, $0\le\tau<3\pi/4-D T$. On the lower region use conjugate paths. First keep negative $s$ real. On positive $s$ leave the interval through $T/8$ real, turn there to angle
$$
                     \beta=\min(\tau,\pi/2+\xi),
$$
follow the ray to $16T$, and return on the circular arc to the ordinary real segment. This is a path inside the meridian domains of IT2.

Throughout this path $Q_t(s)\ne0$. For $|s|\le16T$ on the **positive** part it has modulus at least $c_\xi T^2$. Indeed on the two arcs or the short first segment this follows from the radii of the zeros. On the ray the argument difference $\tau-\beta$ is in $[0,\pi/4-\xi]$ when capped, and zero otherwise. The two factors thus stay at distance at least $c_\xi T$ from zero. On negative $s$ with $|s|\le16T$ we have instead
$$
                      |Q_t(s)|\ge c D T^3.                        \tag{IT.4}
$$
The first zero has angular distance at least $D T$ from the negative ray and the second stays a fixed angular distance away. This gives (IT.4) by taking $D T$ small. For real $|s|\ge16T$ the polynomial is close to $s^2$, with relative error at most $2/16+2/16^2$.

Take a continuous determination of $\arg Q_t(s)$ along the meridian path by varying $\tau$ from zero, with value zero initially. This choice is possible on the whole parametrizing rectangle because there are no zeros. At each real end region $|s|\ge16T$ it stays small by the last estimate. For $|s|\le16T$ put
$$
                           \gamma(s)=\tfrac12\arg Q_t(s).
$$
At the real end regions continue this rule with a real cutoff from one to zero between $16T$ and $32T$ multiplying the half-argument. The lift matters because the argument can cross the principal cut. All these paths may be taken piecewise smooth, using the radial and circular parameterizations just given. Now, for each $s$, replace the small central angular interval $-K T\le y\le K T$ by
* the arc from $-K T$ to $-K T e^{i\gamma(s)}$ of rotation $\gamma(s)$,
* the segment $y=e^{i\gamma(s)}v$ for real $-K T\le v\le K T$,
* the arc of reverse rotation from $K T e^{i\gamma(s)}$ to $K T$.

Take $K$ a large fixed number, for instance $K=1000$, and reduce $c_3$ so this uses just the available angular disks. All other $y$ segments remain real. On $|s|\le16T$ and the central rotated segment,
$$
                    |Q_t(s)+y^2|=|Q_t(s)|+v^2 .
$$
The difference from the full squared distance in (PI.14) is at most $C_K(T^3+T v^2)$, by the real-argument or positive-sector quadratic height bound at complex angles, and the Taylor formula for cosine. By choosing $D$ large **first**, (IT.4) and the positive bound therefore give
$$
                     |D_{\rm full}|\ge c(|Q_t(s)|+v^2).           \tag{IT.5}
$$
On the angular arcs the term of modulus $K^2 T^2$ dominates $|Q_t(s)|\le(2+32+256)T^2$, and the same small relative error estimate applies for small $T$. On the remaining real angular segments the corresponding dominance uses $2b^2(1-\cos(y/b))\asymp y^2$ and a small fixed chart, and the factor $K$ can be chosen accordingly. On $|s|\ge16T$ with real $s$ use the real part of $Q_t(s)$ and of $y^2$ instead, since any rotations of $y$ there are small. The errors are $O((T+|s|+|y|^2)(|s|^2+|y|^2))$, so these portions are also separated. This proves absence of zeros throughout and polynomial inverse bounds in $1/T$.

The square root in the fundamental solution is continued from the original real integration, and need not be on the principal sheet at every point. The lift is well-defined on the parameter box including $\tau$, the meridian path parameter and the angular path parameter, by the nonvanishing just proved. It agrees on all common interfaces of the pieces by continuity. The exponential and the differentiated kernels have at most polynomial costs, since changing the lifted sheet does not change the absolute value of the square root. The total lengths used for integration are bounded uniformly. For the angular arcs one may for example follow the argument of each linear factor in $Q_t$ separately. On each straight segment its variation is bounded by $\pi$. On each of the two circular arcs the absolute variation is bounded by the arc length divided by the distance to the relevant zero, uniformly bounded by the fixed ratios of the radii. The initial value at the first real end is small. Thus $\gamma$ is bounded. In integrating the surface form $ds\wedge dy$ no derivative of the angular contour with respect to $s$ occurs in the density.

We detail why these integrals give a holomorphic continuation when the negative meridian is merely smooth. Near any target $t$ freeze its two integration paths. The integral is then holomorphic in the observation parameter on a small disk by the preceding bounds and the local square roots. To change the paths to those of a nearby observation, one may interpolate through their nearby parameterized paths, keeping the observation parameter fixed. On a given compact path this is a small homotopy avoiding the zeros, as is seen by freezing all contours for times in a small neighborhood. The lift to the square root agrees throughout by continuity. On the negative meridian and on an initial positive part through a small fixed number below both $T/8$ values only the angular path has to change, for which ordinary one-variable Cauchy suffices. For the rest of the positive part the integrand is a holomorphic two-form in $(s,y)$ on the lifted region. Indeed the complex graph, values, Cartesian gradient and cross-product density there are holomorphic, and observation derivatives fall only on the kernel. The form is closed. Apply Stokes' formula on the parameter cylinder of the interpolation, with subdivisions at the pieces of the contours. At the angular endpoints $y$ is fixed, and at the meridian endpoints $s$ is fixed, so boundary strips have zero pullback of $ds\wedge dy$. Piecewise smooth subdivisions give no extra contributions, and all changes take place away from $s=0$ for this application. This proves local agreement with the integral on the new contours. Since the germ starts at real observations, the integral is the required continuation. One can apply this argument above and below the real line, agreeing by the common real germ.

We have proved (IT.1) and the polynomial bounds by using $V$. With $W$ use the estimates of IT2 over the integration surface, recalling that any meridian argument turned off the positive real line has magnitude at least $T/8$. As in PI4, this gives
$$
         |\partial_y^l d(t,0)|\le C_l |t|^{-M_l} e^{-c_l N},
            \quad t\text{ in (IT.1)},\qquad |t|<c_4 R .          \tag{IT.6}
$$
The polynomial losses in $R^{-1}$ are absorbed in those in $|t|^{-1}$. All estimates used one true field and its real projection.

## IT4. The critical series

Put $t=w^{3/2}$ with the positive-real branch on the right half-plane. A sufficiently small tangent disk $|w-h|<h$ maps into (IT.1). Indeed there
$$
       3\pi/4-|\arg t|
          =\tfrac32(\pi/2-|\arg w|)
          \ \ge\ \tfrac32\,\Re w/|w|
          \ \ge\ \tfrac{3}{4h}|w| ,
$$
which dominates $D|w|^{3/2}$ for small $h$, also on its boundary away from zero. The zero count with $\lambda=2/3$ follows from (PD.6) after multiplication by a power of $w$. If (IT.2) holds, the boundary argument of PI5 now uses disjoint arcs in the upper half of that disk satisfying, for $N=2^j$,
$$
         \left(\frac{c_5}{2N A_N^{\rm r}}\right)^{2/3}
          < |w| <
         \left(\frac{c_5}{N A_N^{\rm r}}\right)^{2/3}.
$$
Their lengths are at least $c(N A_N^{\rm r})^{-2/3}$. By (IT.6) each contributes at least $c_l N^{1/3}(A_N^{\rm r})^{-2/3}$ to the integral of the negative logarithm after normalization, contradicting finiteness unless that derivative is identically zero. All conclusions then use PI5.

We finally pass from (IT.3) to (IT.2). For $m\ge1$, let $n=K m$, with $K$ a sufficiently large fixed power of two. The real argument of (RP.5) now gives for each $h$ used in (PI.4)
$$
 \left(\sup_{\rm real}
  \frac{|h-T_{m-1}h|}{m!(|u|+|y|)^m}\right)^{1/m}
   \le C\sqrt m\,\log^{3/2}(e+m)\mathcal L_n
       \left(C m^{3/2}\log^{3/2}(e+m)\mathcal L_n\right)^{2/m}.    \tag{IT.7}
$$
Indeed take $B=C_0 n^{3/2}\log^{3/2}(e+n)\mathcal L_n$ in RP2. The degree-$i$ terms of $T_{n-1}H$ have norm at most $B^i$ and the value error on the real disk of radius $8r$ is at most $(8Br)^n$. On $Br<1/100$ the fourth-derivative bound $C B^4$ and finite differences give $C B^2(8Br)^{n/2}$ through order two. The omitted terms after differentiating the polynomial and cutting to degree $m-1$ cost $C B^2(CBr)^m$. The latter bound alone applies at $Br\ge1/100$ by the real low norms and the finite coefficient bounds, increasing $C$. Divide by $m!$ and use $m^m/m!\le e^m$ to get (IT.7).

For $N=2^j$ discard the indices where $\mathcal L_N>j^3$, which contribute a summable amount to (IT.3). On the remaining indices, for $j\le m\le N/K$ the last factor of (IT.7) is uniformly bounded. For $m<j$ its loss and the whole right side are bounded by a fixed polynomial of $j$. Thus
$$
                     A_{N/K}^{\rm r}
                  \le C\sqrt N\, j^{3/2}\mathcal L_N
$$
for all these large indices. Their divergent sum in (IT.3) proves (IT.2) after the fixed dyadic shift. This finishes the endpoint result.
