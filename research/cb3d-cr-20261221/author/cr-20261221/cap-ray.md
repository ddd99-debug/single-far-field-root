# The entire exposed pressure can be kept away from zero off the circle

## PR1. Selection in U2 and FA2

Use the radius-twelve ends in U2, not the optional large-index modification. In the resulting FA2 experiment, before starting RA, we may require
$$
              |q(P)|\ge c\,d(P),\qquad
           d(P)=\min(1,\mathrm{dist}(P,\Gamma)),\quad P\in\bar\Sigma ,
                                                               \tag{PR.1}
$$
with some fixed $c>0$. The distance may equivalently be a smooth positive defining coordinate on the face, equal to arclength near the circle, continued to be positive away from it. The incident field is $e^{iz}$ throughout. The assertion concerns the genuine complex pressure, not the sign of a projection on the whole wall.

We first prove two properties of the isolated ball of radius $B=12$ centered on the $x$ axis. Its normal pressure never vanishes, and the real part of its total on either outward equatorial ray along the axis is strictly positive at all distances $r>B$ from its center, with strictly positive right derivative at the initial point. The integer verifications below are included in full at the end. The pressure subdivision adapts the radius-eight calculation in the FIX archive. The radius and the ray tests here have their own estimates.

## PR2. The sphere and the full infinite ray

Use polar cosine $\mu$ relative to the incident direction, the Legendre polynomials $P_n(1)=1$, and spherical Hankel functions $H_n=j_n+i y_n$ of the first kind. By spherical projection, the incident coefficients are $(2n+1)i^n j_n(r)$, and one subtracts $(2n+1)i^n j_n(B)H_n(r)/H_n(B)$ in each mode. This follows directly by projection of the incident exponential (or integrating the Rodrigues formula by parts), solving the radial ODE with outgoing condition and imposing the boundary value. Put $z_n(r)=r e^{-ir}H_n(r)$ and use $z_n=z_n(B)$ when the radius is omitted. The ODE with the normalization of the outgoing solution gives
$$
 z_n(r)=(-i)^{n+1}\sum_{m=0}^n i^m
   \frac{(n+m)!}{2^m m!(n-m)!r^m},\quad
 z_0=-i,\quad z_1=-1-i/B,\quad z_{n+1}=(2n+1)z_n/B-z_{n-1}.
$$
See SP2, where the constant phase is suppressed. The Wronskian $j_n H_n'-j_n'H_n=i/r^2$ follows at infinity and from the ODE. Differentiating the individual projections of the smooth solution gives its pressure
$$
             -i e^{-iB}\sum_{n\ge0} c_n P_n(\mu),\qquad
                  c_n=(2n+1)i^n/(Bz_n).
$$
At $N=48$ the exact inequalities in the code give $|z_N|>3|z_{N-1}|$ and $|c_N|<10^{-16}$. The recurrence preserves this growth and the ratio for the coefficients is less than $1/2$ thereafter. Since $|P_n|\le1$ by the addition theorem the omitted tail is below $10^{-16}$, also justifying identification from the projections. On $x=(1+\mu)/2$ the degree-$N$ Bernstein coefficients of $P_n(2x-1)$ are the numbers returned by elevation in the code. This follows from Rodrigues in the form
$\sum_p (-1)^{n-p}\binom np^2 x^p(1-x)^{n-p}$, multiplying by $(x+1-x)^{N-n}$. The midpoint averages in split are the two Bernstein lists on the half intervals by binomial expansion. All 24 leaves through depth seven have a real or imaginary component strictly beyond $1/256$ in one sign, by nonnegativity and partition of unity. This proves the first property.

For the second property the true total at $\mu=0$ equals
$$
  1+e^{ir}\sum_{n\ge0} b_n z_n(r)/r,\qquad
  b_n=-\tfrac12(2n+1)i^nP_n(0)\,(1+e^{-2iB}\bar z_n/z_n).
                                                               \tag{PR.2}
$$
The modulus of a scattered term for $r\ge B$ is bounded by
$ (B/r)(2n+1)|P_n(0)j_n(B)|$ by SP2. The same bound times $1+(n+1)/B$ works for the derivative by SP3, and times $1+n(n+1)/B^2+2(1+(n+1)/B)/B$ for the second derivative by the radial equation. The bounds for the tail, including both derivatives, sum to less than $10^{-20}$ by $|j_n(B)|\le B^n/(2n+1)!!$ (Rodrigues followed by absolute values), using the common larger factor $(2+(n+1)/B)^2$. For $n\ge49$ the ratio of successive majorants is
$$
       \frac{B}{2n+1}
       \left(1+\frac1{2B+n+1}\right)^2<1/2 .
$$
The finite absolute sum without derivative factors is bounded by $6B/r$ by Cauchy–Schwarz, since $\sum (2n+1)j_n(B)^2=1$ by Parseval and the truncated $\sum(2n+1)P_n(0)^2<36$ by the code. This settles $r\ge128$. For the finite sum the derivative and second derivative therefore have upper bounds $32$ and $116$ respectively.

Here are details of the rational sample evaluation, to avoid reliance on floating point or unstated cancellation. $D=10^{90}$, $L=8192$. The exponential divided into its two components is evaluated at $-2B$ and $1/L$ by the Taylor polynomial through 640 and scaled by $D$ with truncation. The normalized complex error is $<3/D$ by the Taylor integral bound in the code. A complex product in times incurs less than $2/D$ additional error after normalization. Thus for $j\le128 L$ binary powering gives error $<10^8/D$ in expi$(j)$ at $r=j/L$. Indeed the expanded binary tree has $j$ factors and at most $2j$ product roundings, and the error plus one is bounded by $(1+3/D)^{3j}$ for $j>0$.

The two columns v give the complex coefficients of the truncated scattered polynomial in $1/r$ before multiplication by $e^{ir}$, with the $1/r$ included. The integer recursion for its factorial factors is exact by the displayed formula for $z_n(r)$ (the coefficients are binomial coefficients times odd double factorials). The error from replacing $e^{-2iB}$ is bounded in the weighted absolute coefficient sum at $B$ by $3(N+1)^2\,10^{40}/D$, using the tested absolute sum for each polynomial. Truncating coefficients toward zero adds at most $2(N+2)/D$. The derivative polynomial is $i$ times that polynomial plus its ordinary radial derivative, so the same bound times $1+(N+1)/B$ suffices. The stored scaled polynomial divided by $D$ has weighted absolute coefficient sum below $10^{42}$, hence for the derivative below $6\cdot10^{42}$. In evaluation the reverse iteration multiplies by $1/r\le1/12$, with normalized error below $2/D$ per step, and the final product uses the exponential just bounded. The real sample errors, even with the infinite tails, are below $10^{-12}$. The check positive compares each central value reduced by this much against the Lipschitz bound times the half-width. Its derivative bound for the gradient test is $6(1+\lfloor N(N+1)/B^2\rfloor+2)+2=116$. It covers $[12,12+1/4]$ with 64 intervals of strict positivity of the derivative, and $[12+1/4,128]$ with 2885 intervals of strict positivity of the real total. The value at $B$ is exactly zero by the boundary condition. This finishes the ray test.

## PR3. Passage through the thin parts

Take the two sphere centers at $\pm R$ as in U2. With the two balls alone the conclusions persist, on the facing axis segment for the real part and on both spherical walls for the pressure, once $R$ is large. Indeed on the half segment nearer one ball the second ball contributes $O(1/R)$, and the scattered field of the nearer ball changes by $O(1/R)$ including first derivatives, by the convergent interaction estimate of U2 and smooth boundary estimates. The real derivative sign near the facing pole is strict, and away from that endpoint the isolated axial lower bound is uniform by PR2 and the limit at infinity. The same argument in the fixed ball charts controls both entire sphere pressures.

Fix this $R$. Enclose the open axis segment in one thin cylinder of radius $\kappa$ about the axis from one center to the other, ending **inside** the balls. Choose $\kappa$ small enough that the first Dirichlet eigenvalue of the cross-sectional disk exceeds one. The two-ball field has positive real part on the lateral boundary outside the balls up to the two contact circles, with strict normal derivative on the adjacent facing pole caps. This follows near the poles by the derivative sign, and elsewhere by compactness. The contacts themselves have zero value.

Now take the U2 central part small, the tubes sufficiently thin and carry out the U2 smooth graph operations. All new central surfaces lie inside the cylinder, and the sphere portions near and outside the contact circles do not change. The total field remains arbitrarily close to the two-ball solution in $C^1$ near the artificial lateral boundary up to these sphere portions, and on all remaining outside ball patches. Here one takes $b$ small then the tube size sufficiently small. For clarity, convergence in these distant charts uses only the O4 vanishing-capacity argument. The added portions lie within shrinking neighborhoods of the point and axis segments. Logarithmic cutoffs about a segment have energy tending to zero, by integration of the inverse radius squared against cylindrical volume, dividing by the squared logarithm of the radii ratio, and capping by spherical cutoffs at the ends. A point has vanishing capacity by ordinary radial cutoffs. The truncated exterior forms with exact sphere term thus have a uniform inverse for zero inner trace by zero extension and compactness. A normalized null sequence would converge weakly to a homogeneous solution outside the two balls, using test functions avoiding these sets, dense by the cutoffs. The traces on the balls vanish in the limit, since on every patch away from the poles they vanish eventually. Uniqueness, compact volume convergence and the sphere sign in the form give strong convergence to zero, a contradiction. The same limit argument applied to the fixed total-wave sphere datum gives convergence to the two-ball field. Local estimates on the unchanged charts give the asserted smooth convergence. This also applies to the low and high controls of U2 inside the shrinking central part.

Consequently the total has positive real part on that artificial side in the fluid, including arbitrarily near each contact circle by the preserved derivative. Within the cylinder the negative part of the real total is a zero-trace test. Its zero extension and the transverse Poincaré inequality force it to vanish. The central fluid portion is connected to the artificial side in each component, since the entire exterior is connected and the end disks are in the balls. Interior positivity and the boundary point lemma now give strictly positive real conormal on all open wall patches there. These uses are also consequences of superharmonicity of the nonnegative real solution. Outside the cylinder the complex conormal is nonzero by the sphere estimate. No sign is asserted there. In particular no cross section *through* a shrinking tube was treated as known positive data.

For this smooth template the leading coefficient at the circle is nonzero at every angle by U2. The expansion gives (PR.1) near the circle and compactness gives the rest. Finally make the FA2 transfer after these choices, with sufficiently small tolerances. Near the rim the leading positive margin and a uniform higher-order remainder persist by the finite corner estimates, and away from it the $C^1$ bound on the total persists by continuity on the fixed smooth charts. This proves (PR.1) for the open-face analytic, nonrotational selection. No lower bound independent of the initial small central and tube sizes is required after the exterior has been frozen.
