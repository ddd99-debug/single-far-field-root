# A fixed missing angular character costs radial sign changes

HM author result for the continuous sources of window.md. Unlike a test at high angular order, the theorem applies to **each fixed** absent order, even when the exact jet count is kept fixed. It gives a lower bound on the number of oscillations in one specific real projection of a radial source coefficient. The other projection is unrestricted. The $L^2$ far-field budget and the coefficient-one traveling plane are important here.

## 1. Statement

Fix $k>0$, $p=e^{ikz}$, and the axis and planar angular coordinates of rings.md. Let all sources lie in the fixed closed annulus
$$
                  \mathcal K=\{x=0,\ c_-\le r\le c_+\},
                 \qquad 0<c_-<c_+<\infty .
$$
Take a complex finite measure $\sigma$ there and use
$$
     U=p+\int_\mathcal K \frac{e^{ik|X-X'|}}{|X-X'|}\,d\sigma(X'),
         \qquad F(\omega)=4\pi\int_\mathcal K e^{-ik\omega\cdot X'}d\sigma(X') .
$$
Here $F$ is exactly the FF4 amplitude of the outgoing correction under this normalization. Fix $B<\infty$ and a centered ball $\mathcal B$ of positive radius less than $c_-$. Assume $\|F\|_{L^2(S^2)}\le B$.

Fix **any** integer $m\ge0$. Let $\mathcal P_m$ be orthogonal angular projection to the cosine of order $m$, using the constant at $m=0$. Define the real radial measure
$$
        df(c)=\Re\!\left[
                    i^{-m}\int_{\psi} \cos(m\psi)\,d\sigma(c,\psi)
                                   \right].                        \tag{R1}
$$
Thus the prescribed projected plane after the same phase rotation has a real nonzero Bessel profile. Suppose $f$ has at most $h$ sign changes. This means for some $l\le h$ and $l$ ordered distinct radii $y_1,\ldots,y_l$, the measure $\prod_j(c-y_j)df(c)$ has one sign. We include arbitrary atoms at the cuts.

Then for a constant $C$ depending only on the fixed data $k,\mathcal K,\mathcal B,B,m$ one has
$$
                   \|\mathcal P_m U\|_{L^2(\mathcal B)}
                         \ge \exp[-C(h+1)\log(h+2)] .               \tag{R2}
$$
No bound on the variation norm of either component of the density is assumed. No relation between any two support radii is required.

In window.md take a fixed $m$ in the absent angular character. Since the constructed hidden field and its chamber are $J$-even, its cosine component of this order is zero. The actual approximation in the ball therefore bounds the left side of (R2) by a fixed constant times its error $\epsilon$. The FF4 approximation to the fixed envelope gives $B$ independent of $\epsilon,\delta$. Consequently (R1) needs at least
$$
                 c\,\frac{\log(1/\epsilon)}
                            {\log\log(1/\epsilon)}
$$
radial sign changes for all sufficiently small $\epsilon$, for **each such fixed $m$**. This holds even if the approximation on the rest of the wall is dropped altogether. It does not use any uniform control of the exceptional window or the exact jet conditions. In particular a varying family of discrete carriers of bounded count cannot give arbitrary precision at a fixed missing order with that far-field bound. The conclusion is compatible with the continuum construction using increasing radial variation.

## 2. Which part of the real projection can be controlled

Let $\Pi_m$ act on measures by the same cosine projection as on functions. Explicitly replace the angular measure at each radius by $\cos(m\psi)\,d\psi/N_m$ times its integral against $\cos(m\psi)$, where $N_0=2\pi$ and $N_m=\pi$ for $m>0$. Evenness of the distance kernel in angular difference ensures that angular projection commutes with the layer. The same holds for the plane Fourier transform on $S^2$ by its even angular kernel. The real and imaginary parts of $i^{-m}\Pi_m\sigma$ therefore have radial measures $f,g$, respectively, with the stated common angular factor. Put
$$
                       W=\Re(i^{-m}\mathcal P_m U).
$$
It is a genuine real Helmholtz solution on $\mathbb R^3\setminus\mathcal K$. It has the decomposition
$$
              W=P+\mathcal C f-\mathcal S g ,                     \tag{R3}
$$
where $P=\Re(i^{-m}\mathcal P_m p)$, and $\mathcal C,\mathcal S$ denote the real cosine and sine kernels divided by distance, integrated against the respective radial measure with the common real angular factor.

For a real radial measure $v$ with this angular factor its plane Fourier transform is
$$
 \frac{2\pi}{N_m}(-i)^m \cos(m\phi_\omega)
       \int J_m(k c\sqrt{1-\omega_x^2})\,dv(c) .
$$
This follows from the angular exponential series. In particular the transforms of the two real measures have the same constant phase times a real function. Orthogonal projection and the far-field bound imply a bound $C B$ on the $L^2$ norm of each transform independently. In particular, with $\tau=1-\omega_x^2$,
$$
      \left\|\tau^{-m/2}\int J_m(k c\sqrt{\tau})\,df(c)
                    \right\|_{L^2(1/4,3/4)}\le C B.                \tag{R4}
$$
The sine term is entire, a Herglotz wave with $L^2(S^2)$ density of norm at most $C B$. Indeed
$$
                \frac{\sin(k|X-X'|)}{|X-X'|}
                     =\frac{k}{4\pi}\int_{S^2}
                                e^{ik\omega\cdot(X-X')}\,d\omega .
$$
Thus the unknown out-of-phase density cannot introduce a singular incoming angular mass in (R3). The real cosine layer must still be controlled near a fixed path to an exterior shell, and its total variation may be arbitrarily large.

## 3. A moment estimate from the fixed-order far-field bound

Use $z=c^2$ on the fixed positive interval $I=[c_-^2,c_+^2]$. Let $\nu$ be the image of $c^m f$ under that change of variable and let
$$
               M_j=\int_I z^j\,d\nu(z),\qquad
               M_*=\max_{0\le j\le H}|M_j|,
$$
where $H\ge h$ is an integer, chosen at least a fixed large constant below. On any fixed complex neighborhood of $I$ containing the closed $\eta$-tube with sufficiently small $\eta>0$, every holomorphic test $\varphi$ satisfies
$$
           \left|\int_I\varphi\,d\nu\right|
                  \le C_\eta^{H+1} M_*\sup_{I_\eta}|\varphi| .     \tag{R5}
$$
Indeed the monic polynomial $D$ of the $l\le h$ squared cut radii satisfies
$\int |D|\,d|\nu|=|\int D\,d\nu|\le C^{H+1}M_*$ by its coefficients on a bounded interval. Interpolate the test at those nodes with a polynomial of degree below $l$. In the Newton representation each divided difference of order $j$ is bounded by $\sup_{I_\eta}|\varphi|$ times $C_\eta^{j+1}$, by its contour integral on a smaller surrounding tube. The same bound at order $l$ controls the interpolation error divided by $D$. Expanding the Newton basis into powers has coefficient cost at most exponential in $l$. Integrating these estimates proves (R5), including the case $l=0$ with no interpolant. In particular
$$
                          |M_j|\le C^{H+j+1} M_*                   \tag{R6}
$$
for all $j\ge0$ by taking the monomials. These constants do not depend on distances between the sign-change points.

By the Bessel series the function in (R4) is
$$
       \sum_{j=0}^\infty
                 \frac{(-1)^j(k/2)^{m+2j}}{j!(m+j)!} M_j\tau^j .
$$
The tail after degree $2H$ on $[1/4,3/4]$ has supremum at most
$\exp(-4H\log H+C H)M_*$ by (R6) and the factorials, for large $H$. Among coefficients of degree at most $H$ at least one has modulus at least
$\exp(-2H\log H-C H)M_*$. The constants here allow the fixed $m,k$. On a fixed real interval the maximum absolute power coefficient of a polynomial of degree $2H$ is bounded by $C^{H+1}$ times its $L^2$ norm. To see this expand in Legendre polynomials after affine rescaling. Their norms are $\sqrt{2/(2j+1)}$ on $[-1,1]$, and their coefficient sums grow at most exponentially by the three-term recurrence. The affine rescaling preserves this type of bound. The tail is absorbed for all $H\ge H_0$ independent of $f$. Thus (R4) gives
$$
                       M_*\le B\exp(2H\log H+C H).
$$
Take $H=\max(h,H_0)$.

On every fixed compact $K$ disjoint from $\mathcal K$ the angular integral defining $\mathcal C f$ uses a test holomorphic in $z$ in a common small tube about $I$, with a common bound, after inserting the analytic factor $c^{-m}$ from $\nu$. Indeed on the real compact sets the squared distances are uniformly positive, and on a small complex tube their real parts stay positive. Angular integration and a fixed number of spatial derivatives preserve holomorphy there. By (R3)–(R5) we obtain
$$
                     \sup_K |W|\le
                          \exp[C_K(h+1)\log(h+2)] .                \tag{R7}
$$
In particular this upper bound holds on a fixed compact family of paths and balls away from the support. It depends on the far-field norm bound, even though no near-field bound on the other projection of the source was assumed.

## 4. A shell on which the real field has a uniform lower bound

Fix a spherical shell $\mathcal A=\{R<|X|<R+1\}$ with $R>c_+$. Then
$$
                         \|W\|_{L^2(\mathcal A)}\ge c_*>0           \tag{R8}
$$
uniformly over all sources with the indicated far-field budget, even without a sign-change restriction. We give the details because this bound uses the exact incident wave.

For a real spherical harmonic of degree $j$ the radial coefficient of the real layer $\mathcal C f$ outside the sources is a constant times the spherical Neumann function $y_j(kr)$. Indeed the outgoing free kernel integrated against the harmonic in the observation variable has radial factor
$$
        4\pi i k\, j_j(k|X'|)\,
                 h_j^{(1)}(kr)
$$
times the harmonic evaluated at $X'/|X'|$. This identity follows by solving the separated radial Helmholtz equation with the regular solution at zero and outgoing solution at infinity. The derivative jump across the source radius is $-4\pi/|X'|^2$ times that harmonic and the Wronskian $j_j(s)(h_j^{(1)})'(s)-j_j'(s)h_j^{(1)}(s)=i/s^2$ gives the displayed factor. Taking real parts and using $h_j^{(1)}=j_j+i y_j$ proves the assertion for a real measure. In contrast the entire part $P-\mathcal Sg$ has only the regular radial factor $j_j(kr)$ for that harmonic.

If a sequence violated (R8), extract a weakly convergent subsequence of the $L^2$ sphere densities of $\mathcal S g$. Their waves converge on the shell to the corresponding limit wave, for example by pointwise weak convergence and the uniform bound. For each fixed spherical harmonic the radial line spanned by $y_j$ is closed in the weighted shell $L^2$ norm and intersects the line spanned by $j_j$ only at zero by their Wronskian. Thus every regular coefficient of $P$ minus the limit wave must vanish. Completeness and interior continuation give equality of the two entire functions.

This equality is impossible. The prescribed $P$ is a nonzero constant multiple of the angular cosine average of planes from directions in the equator $\omega_x=0$, with a fixed phase $i^{-m}$. This follows by rotating $e^{ikz}$ and taking its cosine Fourier coefficient. After the phase rotation the function is real by the Bessel series, including when $m$ is odd. Therefore $P$ is the Herglotz transform of a nonzero measure singular to spherical area. The limit wave has a square-integrable density for that area. The two measures cannot give the same entire function, since derivatives at zero test all polynomials on the sphere and these are dense in continuous functions. This proves (R8).

## 5. Propagation and the opposite test with no far-field budget

The complement of the closed annulus $\mathcal K$ is connected. For example all points off its plane can connect to the axis inside their half-spaces, and the axis crosses its central hole. Apply interior propagation to the harmonic lift $e^{kt}W(X)$ in dimension four from a ball about $(0,0)$ over $\mathcal B$ to a finite cover of $\overline{\mathcal A}\times\{0\}$. All paths can be chosen in that complement with positive clearance. To make the estimate explicit, for a harmonic function the squared ball norm on concentric balls is a sum of nonnegative constants times $r^{2j+4}$ by expansion in homogeneous harmonic polynomials. It is log-convex in $\log r$. Thus on balls of radii $\rho,2\rho,4\rho$ the middle norm is at most the geometric mean of the other two. Choose fixed chains with steps at most $\rho$ for sufficiently small $\rho$ and with their enlarged balls disjoint from the lifted support. Compactness of the target shell allows finitely many such chains. The initial ball norm is at most a constant times $\|W\|_{L^2(\mathcal B)}$. The largest radii have bounds (R7) times a constant, since $t$ is bounded. Interior mean bounds at the ends give constants $0<\eta<1,C<\infty$ such that for initial norm below one,
$$
      \|W\|_{L^2(\mathcal A)}
                \le \exp[C(h+1)\log(h+2)]\,
                             \|W\|_{L^2(\mathcal B)}^\eta .
$$
Combine with (R8) and $\|W\|_{L^2(\mathcal B)}\le\|\mathcal P_m U\|_{L^2(\mathcal B)}$ to prove (R2).

There is also a qualitative alternative if one drops the far-field bound but requires a fixed bound on the sign changes of **both** radial quadratures. Then approximation of zero at the fixed angular order in the ball remains impossible. Here are the compactness details. With $H=h$ in (R5), a bounded common maximum of the moments through $h$ of both quadratures bounds their actions on $C^h(I)$ by a fixed constant as well. The same interpolation proof applies to real-variable tests, using the divided-difference bound by the $j$th derivative norm divided by $j!$. Thus they are compact sequentially in the weak dual topology after extraction, since $C^h(I)$ is separable. If the moments were unbounded, divide by their common maximum first. Then a tested moment of the limit would have modulus one along a further subsequence, while the normalized projected plane tends to zero.

For such a normalized subsequence the complex outgoing layer of the limiting radial distribution would vanish throughout the ball, by convergence against the smooth kernels and the assumed approximation. It would vanish off the support by connectedness and continuation. The limiting planar distribution must be zero. Indeed Fourier transform in the two planar variables, or the normal derivative jump of the single layer, gives the source from the two one-sided fields. For a direct justification, convolve the planar compact distribution with a tangential smooth compact mollifier. The convolved fields are still zero for $x\ne0$, and the usual approximate identity $a/(2\pi(a^2+|u|^2)^{3/2})$ in the normal derivative from $x=-a$ gives zero convolved density. Passing to the identity gives zero source, contrary to the retained moment. If the moments stay bounded the unnormalized limit instead gives a complex projected plane cancelled by an outgoing layer off the annulus. This is impossible since the projected incident plane has constant modulus along any line parallel to $x$ at which it is nonzero, while the compact-source layer tends to zero there. This proves the alternative. The explicit in-phase bound (R2) is stronger for the one-window experiment, where the far-field norm is bounded by construction.
