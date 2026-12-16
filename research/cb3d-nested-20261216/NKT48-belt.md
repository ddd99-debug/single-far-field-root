# NKT48-7. An inverse-seventh-power rigidity for a true smooth belt under arbitrary local rigid motions

Let $d=e_z$, $k>0$, and let $a(\theta)=A(t)$, $t=d\cdot\theta$, be a nonzero analytic zonal far amplitude. Let $h(\theta)=H(t)$ be any nonzero smooth density supported in a closed latitude belt strictly inside $-1<t<1$. These hypotheses apply in particular to the true mixed pair of R998 after normalizing the direction and scale. Fix $v\in\mathbb C^3\setminus\{0\}$ and
\[
                         p_v(\theta)=ik(d-\theta)\cdot v .
\]
For a finite complex measure $\mu$ on motions $g=(R,b)$, write
\[
       T_\mu f(\theta)=\int e^{-ik\theta\cdot b}f(R^{-1}\theta)\,d\mu(g)
\]
also on angular distributions by duality. This is the actual linear action on both the incident angular measure and scattered amplitude when translating and rotating the entire experiment, including the wave. Suppose $\|R-I\|+|b|\le C_0\epsilon$ throughout the support. The geometric small-motion convention of NKT48-6 implies this bound for a suitable body-dependent $C_0$: evaluate at four affinely independent boundary points and subtract their values to recover $R-I$ and then $b$.

If the two full angular requirements
\[
          T_\mu(\delta_d+h)=0,\qquad T_\mu a=p_v a                 \tag{1}
\]
hold, then for all sufficiently small $\epsilon$
\[
                         \|\mu\|_{\rm TV}\ge c\,\epsilon^{-7}.       \tag{2}
\]
The constant may depend on the fixed data and $C_0$. More generally a sequence with left sides tending to the target distributions in (1) and $\|\mu\|_{\rm TV}=o(\epsilon^{-7})$ is impossible. For this approximate version the incoming and outgoing errors must tend to zero as distributions on the sphere. No such approximation is presented as a physical counterpair.

In contrast, for the corresponding **pure** incident measure $\delta_d$, exact fulfillment of both requirements is possible for every small radius using translations only and $\|\mu\|_{\rm TV}=O(\epsilon^{-1})$. Indeed take minus the directional derivative along $v$ of a radial smooth probability density supported in the translation ball, divided by its Fourier value at radius $k$, and add $ik(v\cdot d)\delta_0$. The density is a rescaled fixed bump; its Fourier value tends to one. Its multiplier on the sphere is precisely $p_v$, so it annihilates the atom. The $\epsilon^{-1}$ order is necessary even with rotations by the first-order Taylor bound on the fixed smooth amplitude, since $T_\mu\delta_d=0$ forces $\int1\,d\mu=O(\epsilon\|\mu\|_{\rm TV})$ by testing the constant function. This comparison does not use any variation of the actual laboratory incidence to assert equality of displaced walls.

## 1. The motion jets are global differential operators

For small $\epsilon$ the atom and belt after displacement are supported in disjoint fixed compact neighborhoods. Thus the first equality of (1) separates into $T_\mu\delta_d=0$ and $T_\mu h=0$, and the same separate convergence holds in the approximate version by fixed cutoffs. Use smooth local coordinates of the rotation near the identity together with $b$. Taylor expansion through degree $N$ at the identity gives an operator $T$ in the fixed finite-dimensional space of linear combinations of angular differential operators consisting of products of at most $N$ infinitesimal rotations and multiplications by coordinate functions. Indeed exponential coordinates for the rotations give powers of the rotation vector fields, and the translation multiplier gives the coordinate factors. The coefficients include integration against $\mu$. On $h$ and $a$ the uniform error is bounded by $C_N\epsilon^{N+1}\|\mu\|_{\rm TV}$. On $\delta_d$ the same estimate holds against each fixed smooth test with a constant depending on its derivatives.

If a sequence as in the assertion existed, taking $N=6$ would give a **single** operator $T$ in that finite-dimensional space such that
\[
                 T\delta_d=0,\qquad Th=0,\qquad Ta=p_v a .          \tag{3}
\]
The reason is closedness of the linear image $T\mapsto(T\delta_d,Th,Ta)$ in the product of distribution spaces, since the image is finite-dimensional. The potentially unbounded individual Taylor coefficients need not converge. The uniform positive lower bound (2) follows by contradiction along any sequence with $\epsilon^7\|\mu\|_{\rm TV}\to0$.

For a zonal function $F(t)$, $T$ acts by
$\sum_{j=0}^N C_j(\theta)F^{(j)}(t)$
with $C_j$ polynomials of degree at most $N$ on the sphere. Each infinitesimal rotation differentiates polynomial coefficients without increasing their degree; when it differentiates $F^{(j)}$ it introduces a linear factor. A coordinate multiplication costs one degree. This establishes the bound in every term. Choose from the azimuthal components of (3) a nonzero target, of order $r=0$ if the axial component of $v$ is nonzero and otherwise $r=1$ or $-1$. Denote $e_0=1$, $e_{\pm1}=\theta_1\pm i\theta_2$. Projection onto this component gives
\[
                e_r(\theta)\, LF(t),\qquad
        L=\sum_{j=0}^J b_j(t)\partial_t^j,\quad
        \deg b_j\le N-|r|,\quad b_J\not\equiv0.                    \tag{4}
\]
This follows by grouping powers of $\theta_1\pm i\theta_2$ in pairs into $1-t^2$. For the chosen component
\[
                LH=0,\qquad LA=p A,\qquad
 p(t)=\begin{cases}
       c_0(1-t),& r=0,\\
       c_0,& |r|=1 ,
       \end{cases}\qquad c_0\ne0.                                   \tag{5}
\]
Here $A$ is analytic through the real endpoints. For a real analytic zonal spherical function this follows by the analytic germ in local transverse coordinates and axial invariance, or for physical amplitudes by the entire wave kernel and zonality. An order-zero $L$ is impossible by $LH=0$ and nonzero $H$ on an open interval. Thus $J\ge1$.

## 2. The two endpoint constraints from a genuine smooth sphere

At the endpoints $\alpha<\beta$ of the support of $H$, the leading polynomial $b_J$ must have zeros of order at least two. Otherwise in a sufficiently short one-sided interior interval the vector of derivatives through order $J-1$ satisfies a first-order system with coefficients bounded by $C/|t-\alpha|$ or $C/|t-\beta|$. Such a nonzero vector cannot vanish to infinite order at the endpoint: integrating the norm estimate backwards from any nonzero nearby point gives a positive power-law lower bound. It is not identically zero on the interval by definition of a support endpoint, and smoothness and the outside zero force infinite-order vanishing. The same argument applies at every additional interior boundary between a zero interval and nonzero support.

To exploit the spherical geometry, test the projected operator against $\overline{e_r}\varphi(t)$ and integrate by parts in $t$. The area factor is the ordinary $dt\,d\varphi_{\rm azimuth}$ on the sphere. Let $W=(1-t^2)^{|r|}$. The transpose on these tests, averaged on the input latitudes, is, apart from a common normalization,
\[
                 L^\top(W\varphi)=\sum_j(-1)^j
                                (W b_j\varphi)^{(j)} .              \tag{6}
\]
There are **no endpoint distributions** in this integration by parts, since the original transpose is a smooth differential operator on the closed sphere. More explicitly, away from the poles the averaged transpose has the displayed expression by compactly supported tests. It extends smoothly to the endpoints by the sphere calculation, so comparison of both integrals on arbitrary smooth $F(t)$ kills every boundary term, independently at each endpoint. The same averaged transpose at $t=1$ is zero for every test by $T\delta_d=0$. These facts apply even if $J$ is much lower than the original order because higher terms cancel on zonal functions.

For $r=0$ the coefficient of $F^{(J-1)}$ on the boundary gives $b_J(\pm1)=0$. For $J\ge2$ the next gives $b_{J-1}(\pm1)=b_J'(\pm1)$. The coefficient of $\varphi^{(J-1)}$ in (6) at $1$ gives $J b_J'(1)=b_{J-1}(1)$. Thus $b_J'(1)=0$ for $J\ge2$. For $J=1$ we have $b_0(1)=b_1'(1)$ from (6). Let $A$ have order $s\ge0$ at $1$. The second equation in (5) at this first nonzero order yields $s b_1'(1)+b_0(1)=0$, since $p(1)=0$. Hence $b_1'(1)=0$ here too. Counting these three polar zeros and the four interior zeros with multiplicities contradicts $\deg b_J\le6$.

For $|r|=1$ and $J\ge2$, the coefficient of $F^{(J-2)}$ on the boundary is $W b_{J-1}\varphi-(W b_J\varphi)'$. Thus $b_J(\pm1)=0$, already impossible with the four interior zeros and degree at most five. For $J=1$, (6) at $1$ gives $b_1(1)=0$. This leaves only
\[
            b_1(t)=c_1(t-1)(t-\alpha)^2(t-\beta)^2,\qquad c_1\ne0 .
\]
On $(\alpha,\beta)$ the two functions $H,A$ are nonzero by ordinary uniqueness for their two first-order equations. The endpoint limits of $|H/A|$ are both zero by infinite flatness of $H$ and finite analytic orders of $A$. Yet
\[
                 (\log|H/A|)'=\Re(-c_0/b_1(t))
\]
has fixed sign or vanishes identically. This is impossible. We have ruled out (3), proving (2).

## 3. Larger coefficients and scope of the test

The same finite-dimensional limit shows that any polynomial upper budget $\|\mu\|_{\rm TV}=O(\epsilon^{-N})$ along a successful sequence would require a nonzero polynomial-coefficient operator (4) obeying (5), with degree bound $N-|r|$ after increasing $N$ to an integer if needed. For a belt with infinitely many distinct endpoints adjoining zero intervals this rules out every polynomial budget. For the general smooth correction of R998 we use only its stated nonzero smooth compact belt support, giving (2) without assuming any additional singularity structure. The argument does not furnish an upper estimate on the minimum cost of mixed motion at higher orders or rule out arbitrary growth of its coefficients.

The result is a separation of calibrated responses of real moved columns. It is not a proof against a pure match: for pure data the exact motions in the opening paragraph are available, and they need not satisfy any common Dirichlet condition on the *unmoved* pair.
