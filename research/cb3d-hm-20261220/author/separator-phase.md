# A more tightly tuned phase, even when the aperture is much smaller than the housing neck

HM author continuation of separator-area.md. This result adds an eigenvalue condition at **little-oh of the area window**, with no lower bound on the size or inradius of the opening relative to the enclosing ball. It uses two additional facts. One radial test compares the actual absolute flux amplitude at the small sphere to the true positive chamber loading. A moment of the real phases then singles out a projection that cannot have an aperture value of order the square root of its area.

## 1. The statement

Use the second setting of separator-area.md, i.e. the true unit plane in the shrinking mirror housing of gate-spectrum.md §§1–2. In particular $MC\subset D_-$, the aperture $I$ is in the plane disk of radius $\epsilon$, and the mixed description and regularity there apply. Write $s=|I|^{1/2}\le\sqrt\pi\epsilon$. The parameter $s/\epsilon$ may go to zero faster than any power. On a putative matching sequence one can choose a real projection of the physical field so that, after division by its $L^2(C)$ norm,
$$
                  T=\sup_I |w|=o(s).
                                                                  \tag{W1}
$$
This is a phase of the **same complex physical column**. For all $C\subseteq O\subseteq H$ open and the same $V=w\mathbf1_C$ the stronger low-energy estimate holds:
$$
             \|\mathbf1_{[0,2]}(L_O)(L_O-1)V\|_2=o(s^3).           \tag{W2}
$$
Thus at least one level is at distance $o(|I|^{3/2})$ from one on $C$ and in each mirror parity of $H$. This is in addition to the two-dimensional statement (AW1) there, not a count of three dimensions. In particular the second independent dimension is not claimed at the scale in (W2). Both conclusions can be imposed on the $J$-even subspace under that symmetry.

We work with arbitrary sequences of normalized phases first. Denote the signed negative-side restriction of $w$ by $W$ and its positive-chamber restriction by $v$. Write
$$
 B_\epsilon^{\rm reg}
        =\sup_{1/4\le |X|\le1/2,\ x<0}|W(X)|,\qquad
 L_\epsilon=\int_{S^2}|w_{\rm ev}(2\epsilon\omega)|\,d\omega ,
$$
where $w_{\rm ev}$ is the actual negative-side even continuation outside $B_\epsilon$. The proof in gate-spectrum.md §2 gives, uniformly for normalized phases,
$$
          B_\epsilon^{\rm reg}=o(\epsilon^P L_\epsilon)
                                     \quad\text{for every fixed }P.
                                                                  \tag{W3}
$$
Indeed its real spherical expansion compares the full small-sphere integral to a fixed-radius bound. The same proof gives the entire displayed annulus: the low spherical coefficients are bounded before normalization by the bounded true far field and the regular atom terms, and the whole high $y_l$ tail after any fixed $l>P+1$ costs $O(\epsilon^{l+1})(1+L_\epsilon)$ before normalization, uniformly for radii in $[1/4,1/2]$ by the fixed-interval Hankel estimate. The unnormalized $L_\epsilon$ dominates every power. Division of the resulting relative estimate by the chamber norm gives (W3). Also
$$
        \|v\|_2=1,\quad\|v\|_\infty\le C,\quad
        0<T\le C s,\quad |W|\le\tfrac54 T
                    \ \text{on }D_-\cap B_{1/4}                 \tag{W4}
$$
for late members by separator-area.md §§2–3, using the same radial comparison there out to the fixed smaller ball.

## 2. An absolute bound on the spherical signal by the chamber feeding it

We first prove
$$
        L_\epsilon\le C s^2/\epsilon,\qquad
        B_\epsilon^{\rm reg}=o(\epsilon^P s^2)
                                   \quad\text{for every fixed } P .
                                                                  \tag{W5}
$$
This is needed to handle arbitrarily small $s$ without exchanging two small parameters in (W3).

Take $r_0=1/2$, $r_*=2\epsilon$ and set $j_0(r)=\sin r/r$. In the negative-side ball use the nonnegative radial test
$$
 p_-(r)=
 \begin{cases}
      c_* j_0(r),&0\le r\le r_*,\\
      \sin(r_0-r)/r,& r_*<r\le r_0 ,
 \end{cases}
 \qquad c_*=\sin(r_0-r_*)/\sin r_* .
$$
Set it to zero beyond $r_0$. Here $c_*\le C/\epsilon$. It solves Helmholtz off the join in the ball. Its inward-minus-outward radial derivative at $r_*$ equals
$$
            \frac{\sin r_0}{r_*\sin r_*}\ge c/r_*^2 ,
$$
while its radial derivative at $r_0$ is $-1/r_0$. The normal derivative on the plane is zero.

For the upper test choose $0\le\zeta\le1$ smooth in the plane, equal to one near $\bar I$ and supported in a planar open set of area at most $2|I|$ inside $B_{2\epsilon}$. This follows by outer regularity and zero area of the smooth rims. Take the positive-side Yukawa extension
$$
                  p_+=c_*\mathcal P\big(\zeta j_0(|u|)\big).
$$
It matches $p_-$ on the aperture, has integral at most $C s^2/\epsilon$ on the entire positive half-space by (AW2), and its outward normal derivative from that half-space is nonnegative on $I$. For the last point compare with the radial Yukawa supersolution equal to $c_* j_0(r)$ up to $r=1$ and $c_* j_0(1)e^{1-r}$ afterwards. The derivative jumps down at one, giving a nonnegative shell source. In the inner ball its Yukawa operator gives twice the value, and outside it gives $2/r$ times the value. It dominates the planar trace and hence the solution in the half-space. On $I$ the values agree and the supersolution has zero plane derivative, proving the sign. This extension uses the true area at the aperture and does not require the cutoff to have uniform derivatives.

Use the subsolution $|w|$ on the mixed domain with tests $(p_-,p_+)$, which need not vanish on Dirichlet walls. As for (AW5), convex smoothing of the absolute value with derivative zero at zero makes the corresponding weak tests legitimate and gives
$$
                    E_{D_-}(|W|,p_-)+E_C(|v|,p_+)\le0 ,
$$
with $E$ the Helmholtz energy form of separator-area.md. Transferring derivatives onto the tests gives
$$
 \begin{split}
      E_{D_-}(|W|,p_-)&\ge c L_\epsilon-C B_\epsilon^{\rm reg},\\
      E_C(|v|,p_+)&=-2\int_C |v|p_+
                    +\int_I |v|\partial_\nu p_+\ge -C s^2/\epsilon .
 \end{split}
$$
Indeed the entire negative hemisphere at radius $r_*$ lies in the fluid, and its contribution is half that of the even continuation with the radial factor computed above. The true zero faces give no other term, and the lower plane derivative is zero. The bound on the upper integral uses (W4). Combining with (W3) proves (W5).

## 3. One phase has a smaller aperture trace

Take $R=\sqrt\epsilon$. Choose a real phase so that its signed restriction $v$ satisfies
$$
                         \int_{C\cap B_R} x v(X)\,dX=0.          \tag{W6}
$$
This is one linear functional on the two-dimensional real space before normalization. A unit phase realizing it always exists, and its chamber norm is positive by true continuation of the incident column. Divide by that norm. All preceding bounds apply.

Suppose there is a subsequence with $T\ge c s$. Reverse sign if necessary. Choose $Y\in I$ with $w(Y)\ge 0.99T$ and put $q=v_+$ in the open positive half-space, extended by zero outside $C$. Denote its nonnegative plane trace by $h$. For $r=L s$ with $L$ a large fixed constant, (AW5) and the negative-side bound (W4) show
$$
                 \int_{B_r(Y)\cap\{x>0\}} q\ge c_1 T r^3 .
                                                                  \tag{W7}
$$
In fact the contribution from $x<0$ is at most $(5/8)e^r T$, and in the four-dimensional upper integral the lifted time interval has length at most $2r$. The chamber is genuine up to $I$.

On the positive half-space put
$$
             Q=(q-\mathcal P h+B x^2)_+ ,
$$
with $B$ a sufficiently large absolute constant. The function $Q$ is subharmonic there, has zero plane trace, and $0\le Q\le C x+B x^2$. Indeed $\Delta q\ge-q$ on the open half-space by the true zero-wall truncation, $\Delta\mathcal P h=\mathcal P h$ and both terms are bounded by (W4),(AW2). The upper bound uses (AW4). By (AW2) the removed integral in (W7) costs at most $T r s^2$. Take $L$ large enough to absorb it. Thus $\int_{B_r^+(Y)} Q\ge c_2 r^4$, where $B_r^+(Y)=B_r(Y)\cap\{x>0\}$ and $c_2$ can depend on $c,L$. The upper bound for $Q$ permits deleting the portion $0<x<c_3r$ for sufficiently small fixed $c_3>0$, proving
$$
                \int_{B_r^+(Y)} x Q\ge c_4 r^5 .                \tag{W8}
$$

For a nonnegative subharmonic function $Q$ with zero trace and the stated bound near the plane, the moment
$$
    m(\rho)=\rho^{-1}\int_{\omega_x>0}\omega_x
                                       Q(Y+\rho\omega)\,d\omega
$$
is nondecreasing. To check this distributionally put $f=\rho m$. Testing the inequality with the first Dirichlet hemisphere harmonic times a nonnegative radial test gives
$f''+2f'/\rho-2f/\rho^2\ge0$ by angular integration by parts, hence $(\rho^4 m')'\ge0$. The tests up to the plane are justified by zero-trace $H^1$ approximation. The moment is locally absolutely continuous away from zero, and bounded near zero since $Q\le Cx+B x^2$. If $\rho^4m'$ were negative somewhere in its nondecreasing representative, integration towards zero would violate boundedness. This proves the monotonicity. Integrating in $\rho$ shows that $\rho^{-5}\int_{B_\rho^+(Y)} x Q$ is nondecreasing too.

Since $r=L s\ll R$ and $|Y|\le\epsilon$, (W8) thus gives the same lower bound with radius $R/2$ in place of $r$. As $q\ge Q-B x^2$, the loss in the weighted integral there is $O(R^6)$. The translated half-ball is inside $B_R(0)$. Consequently
$$
                    \int_{C\cap B_R} x v_+\ge c_5 R^5 .
$$
The identical bound holds for $v_-$ by (W6).

This is impossible. Rescale the two nonnegative signs on the positive half by $v_\pm(RX)/R$ with zero extension there. They are bounded by $C x+C s/R$ on compact subsets by (AW4), including up to the plane. On the negative side the corresponding rescaled true signs are bounded by $C s/R$ on each fixed ball by (W4). The mixed Caccioppoli identity with compact radial cutoffs applied to each sign therefore gives uniform local energy in the two closed halves separately. As in throat-reflect.md §1 this uses the actual transmission and the Dirichlet zero extensions on each open half-space. After extraction the two positive-side limits are nonnegative subharmonic functions there with disjoint nonzero sets almost everywhere. They are bounded by $C x$, have zero plane trace and are both nonzero by the two weighted lower bounds and strong local $L^2$ convergence.

For completeness, there is no such pair on a whole half-space. For each limit the moment $m$ above centered at zero increases to a finite strictly positive limit at infinity, by its nonzero mass and the linear bound. Dilate them simultaneously by $Q(LX)/L$, $L\to\infty$. The resulting functions again have bounded local $H^1$ norm through the plane and strong $L^2$ compactness. One can use the subsolution energy test with cutoffs vanishing in $0<x<t$, then let $t\downarrow0$, since the factor $C x$ controls the squared-gradient cutoff error by $O(t)$ on fixed balls. The limiting two moments are constant and strictly positive. The angular inequality giving $(\rho^4m')'\ge0$ is now an equality. The distributional Laplacian of each subharmonic limit is nonnegative and pairs to zero with all tests $\omega_x$ times nonnegative radial cutoffs off the origin. Indeed these tests belong to the zero-trace energy space on the half-annuli as above. They dominate any fixed nonnegative compactly supported interior test after scaling. Hence both limits are harmonic and strictly positive on the open half-space, contradicting disjointness. This proves (W1).

## 4. The energy transfer at the smaller scale

Keep this phase, and put
$$
                 g=v-2(L_C+1)^{-1}v\quad\text{on } C .
$$
It is the homogeneous Yukawa extension of the actual trace into $C$, and (AW2),(AW9) give
$$
                         \|g\|_1\le T s^2=o(s^3).              \tag{W9}
$$
Take a fixed radial $\chi$ equal to one up to radius $1/4$, vanishing from $1/2$ onward. The pair $(\chi^2 W,g)$ has matching traces at $I$ and is admissible on the true mixed domain. As in (AW11), testing gives the exact identity
$$
   E_{D_-}(\chi W,\chi W)+B_C(g,g)
          =2\int_C v g +\int_{D_-}|\nabla\chi|^2 W^2,           \tag{W10}
$$
where $B_C$ is the positive $H^1$ form. The first form on the left is uniformly coercive on these cutoffs. Indeed zero extend $\chi W$ through actual walls on the negative open half, then reflect this **energy test** evenly across the plane to obtain an element of $H^1_0(B_{1/2})$. The first ball eigenvalue is $4\pi^2>1$. Thus (W5),(W9),(W10) imply
$$
             \|\chi W\|_{H^1(D_-)}+
                  \|g\|_{H^1(C)}=o(s^{3/2}).                  \tag{W11}
$$
The factor $s^2$ in (W5) is important for the squared commutator. A bound merely superpolynomial relative to $\epsilon$ would not suffice when $s$ can be arbitrarily small.

Let $\phi$ be any normalized real spectral vector at energies in $[0,2]$ on $O$, and set $f=(L_O+1)\phi$. Then $\|f\|_\infty\le C$, $\|\phi\|_\infty\le C$ and $\sup_{O\cap\Pi}|\phi|\le C s$, as in (AW8). Introduce the lifted trace on **both halves**
$$
          h=\phi-(L_{O\setminus\Pi}+1)^{-1}
                                       (f|_{O\setminus\Pi}).
$$
The second term belongs to $H^1_0(O\setminus\Pi)$ and is viewed as an element of $H^1_0(O)$. Thus $h\in H^1_0(O)$, it has the same plane trace as $\phi$, and it is homogeneous for the Yukawa operator in the two open halves of $O$. Its plane trace vanishes off $I$. The proof of (AW9) gives
$$
       \|h\|_{L^1(O)}\le C s^3,\qquad
       \|h\|_{H^1(O)}^2=B_O(h,\phi)=\int_O h f\le C s^3 .       \tag{W12}
$$
Here $B_O(h,\phi-h)=0$ since $\phi-h$ has zero plane trace and is the Dirichlet core on the split region.

Test the actual equation with $\phi|_C$ on the positive chamber and the reflection of $(\chi h)|_C$ on $MC$ extended by zero on the rest of $D_-$. This uses $MC\subset D_-$ and the same traces on $I$. The approximation argument of separator-area.md §5 applies, since $h\in H^1_0(O)$ and $\phi-h$ vanishes on the cut. To estimate the negative-side energy pairing take (W11) with a cutoff equal to one up to radius $3/8$ and vanishing from $1/2$, and take the test cutoff supported inside $3/8$, still one up to $1/4$. All changes of cutoff are in the annulus controlled by (W5). We get
$$
           E_C(v,\phi)=o(s^3),\qquad
           B_C(g,\phi)=B_C(g,h)=o(s^3)
$$
by (W11),(W12) and the Dirichlet property of $(\phi-h)|_C$. Finally
$$
          \int_C v (L_O-1)\phi
                = E_C(v,\phi)-B_C(g,\phi)+\int_C g f=o(s^3)
$$
by (W9). This proves (W2). The high spectral norm tends to zero by (AW7). The two parity combinations on $H$ satisfy the same estimates by isometry, with $J$ respected. Taking a common factor tending to zero sufficiently slowly in the width $o(s^3)$ proves the spectral assertions of §1.

## 5. Scope

The additional tuning in (W2) uses a single projection selected by the weighted chamber moment (W6). A nonvanishing aperture amplitude of order $s$ in a complementary phase has not been excluded. The proof needs the genuine uniform real-projection amplification (W3) at the tangent housing, not just growth of the complex modulus. It never assumes a polynomial lower bound on the transmitting area, or equality of the two physical branches inside $H$.
