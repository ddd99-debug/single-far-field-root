# Actual pressure continuation for an angularly varying real analytic wall

HM author proof for mirror-global-analytic-body.md, with application in mirror-global-analytic-law.md. We use the **actual** Dirichlet solution and an integral equation with angularly varying lower limits. The loss from all angular derivatives is paid for by ordering two families of integration variables. In particular the argument for a belt of parallel offsets would not suffice unless modified for these moving limits.

## 1. Real data and two different analyticity properties

Let $U$ be the true field for (G1) at $K=kb$ with incident $e^{iK z}$. We continue its two **real** components separately throughout. Pair notation and the periodic variable $\phi$ of the central section are often suppressed. Put $w=\sqrt h\,U$ in the coordinates of (G2), with $h=1+n\kappa(\phi)$. Here $n$ is planar signed normal distance. The three-dimensional Laplacian has longitudinal part $\partial_z^2$, planar normal part $h^{-1}\partial_n h\partial_n$ and angular part $h^{-1}\partial_\phi h^{-1}\partial_\phi$. Consequently
$$
 (\partial_n^2+\partial_z^2+\mathcal P(n))w=0,\qquad
 \mathcal P(n)=K^2+\frac{\kappa^2}{4h^2}
       +h^{-1/2}\partial_\phi\big(h^{-1}\partial_\phi(h^{-1/2}\,\cdot\,)\big).
                                                                    \tag{G5}
$$
Denote the actual initial functions in the real own fluid and up to the wall at $z=0$ by
$$
          u_0(n,\phi)=w(n,0,\phi),\qquad
          g_0(n,\phi)=\tfrac12(w_n+i w_z)(n,0,\phi).
$$

For each fixed $T>0$ the physical solution is real analytic through the central curve. Here and below analyticity through a wall refers to a local continuation as a solution. We give details also to distinguish this fixed-parameter fact from the uniform strip we need. For fixed $T$ flatten locally in coordinates $r=n-F_T(z,\phi),z,\phi$. A small translation of the two tangential variables times a smooth cutoff supported in this chart preserves the physical boundary. Pull back the truncated weak exterior problem by this diffeomorphism. The sphere enclosing the body and its boundary operator remain fixed. The pulled-back form on $H^1$ with zero trace at the obstacle is analytic in translation parameters in operator norm. In the chart it uses the analytic metric at the translated point and the Jacobian and inverse of the map, with cutoff and its derivatives evaluated at the original point. Complexifying parameters uses these formulas, with no conjugation of the parameters.

The inverse at zero exists. Indeed on a large sphere of radius $R$ the exact outgoing operator has angular multipliers $K h_l^{(1)\prime}(KR)/h_l^{(1)}(KR)=-(l+1)/R+O(1)$ at fixed $KR$. The form is a compact perturbation of the coercive one with positive mass and positive boundary multiplier $(l+1)/R$, by compact interior embedding and compact trace into $L^2$. The kernel is zero by radiation uniqueness. The data for the total field on the enclosing sphere come from its incident plane and stay fixed. Thus the perturbed inverse is analytic by the Neumann series. This proves analytic dependence in $H^1$ for the translated solution. On a smaller chart where the cutoff is one this gives
$$
        \|\partial_{z,\phi}^{\alpha}U\|_{H^1}
                       \le C L^{|\alpha|}|\alpha|!
$$
in flattened coordinates. The equation solves for $\partial_r^2 U$ using terms with at most one normal differentiation. By the product rule, analytic coefficient bounds and at most two further tangential differentiations this gives the same type of bound in $L^2$ for the tangential derivatives of $\partial_r^2 U$, enlarging $C,L$. Trace and tangential Sobolev embedding give analytic Cauchy data. The analytic Cauchy theorem at the noncharacteristic surface $r=0$ gives a solution through it. Agreement with the physical solution follows by zero Cauchy uniqueness, for example by zero extension of the difference and interior analytic uniqueness. Compactness gives a positive radius for the initial germs at each $T$, with no uniform lower bound assumed.

There is in addition a uniform angular strip. In the flattened tube take the translation
$$
        (r,z,\phi)\longmapsto (r,z,\phi+\lambda\zeta(r,z))
$$
where the cutoff is one in a fixed rectangle next to the full central curve and is supported in the uniform tube. In the original variables this shifts $n$ by the **difference** of the new and old $F_T$. It preserves the wall. Its metric and Jacobian in the weak problem have a uniform disk of analytic dependence on $\lambda$ by (G2), including the $z$ derivative bounds there for real $z$. All coordinate changes are bounded in first derivatives and inverses uniformly. The unperturbed inverses are uniformly bounded by the ambient changes of variables to the legal limiting body in §2 of the body file, with convergence in operator norm after that pullback. The same perturbation proof gives a common disk in $\lambda$ with values in $H^1$. The first coordinate derivatives composed with the angular shift are analytic in $L^2$ on a common disk as well, by the inverse Jacobian formula. These assertions hold also for $w$ and its first derivatives before flattening, expressed in the translated chart.

On the rectangle where the shift is pure translation, each angular Fourier coefficient gets multiplied by the exponential of its angular frequency times $i\lambda$, first for real $\lambda$ and hence throughout the disk. Choosing either imaginary sign yields exponential decay in absolute frequency in $L^2$ of the rectangle, with exponent independent of $T$. The two real components inherit these estimates by using both signs. For each $T$, smoothness up to the physical wall gives fixed high Sobolev bounds on these coefficients independent of angular order. Interpolation with $L^2$ with exponent $1/2$ and Sobolev embedding give exponential bounds in $C^1$ on a smaller closed rectangle, still with common smaller exponent. This proves a uniform angular strip for $u_0,g_0$ on a real interval $0\le n\le n_*$ with $n_*>0$ independent of small $T$.


We require the following slightly stronger extension on a convex sector in the initial variable:
$$
         \mathcal D_T=\{s\in\mathbb C:0<\Re s<2T,\quad
                                    |\Im s|<c_0\Re s\}.            \tag{G6}
$$
For a fixed $c_0>0$ small enough, $u_0(s),g_0(s)$ are bounded holomorphic there together with a fixed complex angular strip, continuous at $s=0$. Only the domain sizes are uniform in the stated sense, the bounds may depend on $T$. To see this, at each real $n\in(0,2T]$ and real angle there is an interior ball of radius $c n$ at $(n,0,\phi)$ by the uniform smooth tube and the wall graph. The real Green formula on that ball extends both functions to a complex disk of radius $c' n$ in $n$ with $c'>0$ fixed. The bounds on slightly smaller disks can be taken independent of $n,\phi$ for fixed $T$. Use the first analytic germ near zero for this fixed $T$, and compactness or the ball estimates for the rest. Thus each angular Fourier coefficient is holomorphic with a common bound independent of frequency on these disks. On their real diameters the exponential bound holds by the preceding paragraph, using $2(1+c')T<n_*$. It propagates to a fixed smaller concentric disk with half the exponent by the maximum principle on the logarithm of the modulus in the two half-disks. Indeed the harmonic measure of the diameter is at least $1/2$ on such a smaller disk by scaling and continuity at its center. The disks glue by the real overlap and cover (G6) for small $c_0$. Summing the Fourier series gives joint holomorphy and a uniform angular strip after a fixed shrink. Continuity at zero follows by the fixed-$T$ continuation of each coefficient and the uniform Fourier tails.

## 2. Two integral equations, including the entire angular operator

Use $s=n-i z,\ t=n+i z$, so that $4w_{st}+\mathcal P((s+t)/2)w=0$. On $0\le t\le s\le T$ solve
$$
 H_+(s,t)=g_0(s)+\tfrac14\int_t^s
   \mathcal P((s+b)/2)
       \left(u_0(b)+\int_b^s H_+(a,b)\,da\right)db .             \tag{G7}
$$
Write $g(s)=H_+(s,0)$. With $t=-q$, $0\le q\le T$, solve
$$
 H(s,q,\phi)=g(s,\phi)+\tfrac14\int_0^q\mathcal P((s-b)/2)
          \left(\int_{m(b,\phi)}^s H(a,b,\phi)\,da\right)db .     \tag{G8}
$$
In (G8) and throughout, the angular operator acts on the **whole** expression in parentheses, including the angularly moving endpoint. The variables $s,b$ stay fixed during its action. All substitutions of an angularly varying $s$ take place afterwards. The oriented inner integral will also be used for $s$ on the other side of $m(b,\phi)$ and in the complex sector.

These equations describe $w_s$ near zero. For (G7) integrate the equation in $t$ from $s$, using $w(s,b)=u_0(b)+\int_b^s w_s(a,b)\,da$. For (G8) start at $t=0$ and use
$$
              w(s,-b,\phi)=\int_{m(b,\phi)}^s w_s(a,-b,\phi)\,da
$$
by the continued Dirichlet condition in the initial analytic germ. No such continuation of $U$ is assumed along the whole path. We next prove that the integral equations continue the actual trace
$$
                     \mathsf P(q,\phi)=H(m(q,\phi),q,\phi)          \tag{G9}
$$
analytically for $0<q<T$, and justify a terminal analytic comparison.

## 3. Convergence with moving angular endpoints

All angular widths below are positive fixed fractions of the common strip widths for the data in (G6), the metric coefficients for small complex normal argument, and (G3). For $N$ nested operators we use total strip loss $\Delta>0$ in equal steps $\Delta/N$ with $\Delta<1$. The Cauchy formulas for orders zero through two cost at most
$$
                  (C N^2/\Delta^2)^N                              \tag{G10}
$$
including the bounded analytic coefficients of the $N$ operators. In particular the estimate holds when the operators act on expressions with angularly varying lower limits, provided the **undifferentiated** expressions at each successive contour angle are estimated. Constants below can depend on fixed analytic widths and $K$. We need only finitely many fixed strip shrinks before the local arguments, and choose $T$ small enough for all the resulting geometric series. The sizes of the physical data themselves need not be small.

In (G7) use the source $g_0(s)+\tfrac14\int_t^s\mathcal P((s+b)/2)u_0(b)\,db$. Iterating the double integral $N$ times gives $2N$ ordered points on the interval, with volume $|s-t|^{2N}/(2N)!$. For $t=0$ the same holds on the straight segment in (G6) from zero to $s$, with $|s|\le C T$. Within each integral the nested variables are ordered on that segment. The angular operators have no moving endpoints here. Together with (G10) this proves convergence on a smaller strip for small $T$, giving $g$ holomorphic on (G6) in $s$ and in the angle, bounded and continuous at $s=0$. Holomorphy follows by parametrizing the ordered points by fractions of $s$, using boundedness at zero. The same estimates on any sufficiently short initial interval give uniqueness for solutions bounded on a strip by iteration of the zero-source equation.


Here is the volume argument for (G8). By (G3) the points $m(b,\phi)$, $0<b\le T$, lie in (G6) for all angles on the fixed smaller strip when $T$ is small. At $b=0$ take the continuous endpoint zero. Thus the inner integrals can be taken on straight segments in a convex set. Each finite iterate is holomorphic there in $s$ and on the angular strip, by holomorphic integration with moving limits or direct straight parametrization. For the estimates write each angular derivative **before** opening its inner integral as a Cauchy integral on a circle with radius $\Delta/N$ about the current angle. At order zero we may keep the angle fixed. On opening all $N$ integrals the successive angles obey
$$
       |\phi_i-\phi_{i-1}|\le\Delta/N,\qquad \phi_0=\phi.
$$
For fixed angular increments the outer variables satisfy $q\ge b_1\ge\cdots\ge b_N\ge0$, of volume at most $T^N/N!$. For each such list put $S_i=m(b_i,\phi_i)$ and $a_0=s$. Each inner $a_i$ runs on the segment between $a_{i-1}$ and $S_i$. Traversing a segment from the previous point towards its endpoint and using the triangle inequality at the next step gives
$$
 \begin{split}
       \sum_{i=1}^N |a_i-a_{i-1}|
        &\le |s-S_1|+\sum_{i=2}^N|S_i-S_{i-1}|\\
        &\le C T.
 \end{split}                                                       \tag{G11}
$$
Indeed $|a_i-a_{i-1}|+|a_i-S_i|=|a_{i-1}-S_i|$, and the endpoint variation is bounded by $C\sum|b_i-b_{i-1}|+C T^2\sum|\phi_i-\phi_{i-1}|$ for $i\ge2$ by (G3). Parametrize each successive segment by length from $a_{i-1}$, reversing orientation if needed for the bound. These lengths are nonnegative with sum at most $CT$. The absolute inner volume is at most $(CT)^N/N!$. This sequential parametrization needs no angular derivative of the real length and no injectivity of the paths in different stages. The dependence of each length bound only on earlier points suffices. The contour radii and the angular increments can be taken independent of the length variables. All estimates are uniform in those increments, so finite absolute integration gives the same bound for the iterated integral with Cauchy formulas.

Combining the two volumes with (G10) bounds the $N$th term by the norm of its source on a wider strip times
$$
           (C N^2/\Delta^2)^N\frac{(CT)^N T^N}{(N!)^2}
                       \le (C' T^2/\Delta^2)^N .
$$
This proves convergence on the smaller strip, uniformly for $s$ in (G6) and real $q\in[0,T]$. It gives $H$ continuous in $q$, holomorphic in $s,\phi$ and continuous at $s=0$. Differentiation in $\phi$ in the equation is justified on a slightly smaller strip by the same convergence. The same iteration on a difference gives uniqueness for a short enough interval relative to the angular width of the difference.

Near zero the physical analytic germ has its own positive angular width by §1. On short enough initial intervals agreement with (G7) follows from the uniqueness estimate there. Its trace at $t=0$ agrees for small complex $s$ in (G6) by analytic identity. For (G8) restrict to $0\le q\le r$ and (G6) cut off at $\Re s<2r$ for sufficiently small $r$ depending on the germ. The endpoints stay in that smaller sector and the same estimate with $r$ in place of $T$ gives agreement with the germ. Thus (G9) really continues the physical derivative. In this step only, a short interval can be chosen after the true germ is known.

## 4. Local analyticity and the terminal square

For any $0<q_0<T$ the functions $m(q,\phi)$ are analytic near $q=q_0$, jointly on some angular strip. Start (G8) from $H(s,q_0)$ and integrate from $q_0$ to a complex $q$ close to it. All $m(b,\phi)$ occurring can be kept in (G6) by reducing the $q$ disk and strip, using (G3) at $q_0$. The $b_i$ are ordered on a segment of length $|q-q_0|$. In (G11) the right side is now bounded by a local constant from bounded derivatives of $m$, since the angle changes have bounded total variation. Thus the same argument gives convergence holomorphic in $s,q,\phi$ for a sufficiently small disk in $q$, and equality on the real interval by uniqueness applied to the restarted equation. In particular (G9) is real analytic on the entire open interval and around the circle.

Similarly, $H(s,T)$ is holomorphic through $s=T$ since $T$ is an interior point of (G6). Start the equation backwards with this terminal value, replacing $m$ by the analytic model $m_0$:
$$
 \bar H(s,q)=H(s,T)-\tfrac14\int_q^T \mathcal P((s-b)/2)
                  \left(\int_{m_0(b,\phi)}^s\bar H(a,b)\,da\right)db,
 \qquad
               \mathsf P_0(q,\phi)=\bar H(m_0(q,\phi),q,\phi).       \tag{G12}
$$
The bar denotes a model, never conjugation. The same local proof about $T$ gives holomorphy through $q=T$. The angular strip is uniform around the circle for fixed $T$.

For the actual $m$ we will also use backward estimates on
$$
            T-x\le q\le T,\qquad |s-T|\le 2x,\qquad x>0
$$
for $x$ sufficiently small at fixed $T$. This disk lies in (G6), and (G3) keeps both $m,m_0$ inside. For either endpoint the right side of (G11) is now $O(x)$, since $m_\phi,(m_0)_\phi=O(x^2)$ there. The $b_i$ are ordered backwards on an interval of length $x$. The sum of terms beyond the source on the smaller strip is therefore bounded by $C x^2$ times the source norm on the wider strip. This estimate holds for the solution with any given bounded source holomorphic in $s,\phi$ there, by the same iteration and uniqueness. It only concerns real $q$, and does not require analyticity of $m$ through $q=T$.


## 5. No nonzero constant combination can disappear in the model

For every nonzero complex linear combination of the two component functions the corresponding scalar function in $\mathsf P_0$ is not identically zero as a function of $(q,\phi)$ near $T$. Otherwise work throughout with such a combination and put
$$
                         V(s,q,\phi)=\int_{m_0(q,\phi)}^s\bar H(a,q,\phi)\,da.
$$
Then $V_s=\bar H$ and $4 V_{sq}=\mathcal P((s-q)/2)V$ by (G12). The analytic graph $s=m_0(q,\phi)$ is noncharacteristic there, since on its defining covector the principal symbol is
$$
                 -4(m_0)_q-h^{-2}(m_0)_\phi^2=-4
                              \quad\text{at }q=T.
$$
Both $V$ and $V_s$ vanish on the graph by the supposed vanishing of $\mathsf P_0$, so its full Cauchy data vanish. Analytic Cauchy uniqueness gives $V=\bar H=0$ locally. By compactness around the circle this forces $H(s,T)=0$ in the given combination on a terminal neighborhood and a smaller strip. The backwards estimate in §4 for the **actual** endpoints gives $H=0$ on a sufficiently small terminal square. Therefore $\mathsf P=0$ near $T$ and hence on $0<q<T$ by real analyticity.

Agreement with the initial physical germ now implies zero pressure in this combination on an open patch of the real wall. Indeed the analytic imaginary longitudinal parameter starts at zero with $q=r-D(r,\phi)$ of derivative one. The identity there continues back to real $z$ in the germ for each angle. On the real graph
$$
                w_s=\tfrac12(1-i\,\partial_z F_T)w_n ,
$$
and $w_n$ equals the physical conormal pair times a common nonzero real factor because the tube $n$ direction is transverse to the graph and $w=\sqrt h\,U$ vanishes there. Thus the original physical combination has zero Cauchy data, hence vanishes throughout the connected own exterior. At infinity any such combination is
$$
                       a\cos(Kz)+b_1\sin(Kz)+O(|X|^{-1})
$$
for constant complex coefficients $a,b_1$. Two sequences on the positive longitudinal axis show that both coefficients are zero. This contradicts the chosen nonzero combination and proves the assertion. This is the step exploiting nondegeneracy of the two actual incident quadratures, with no choice of additional incoming data.

