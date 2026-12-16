# N183. Both moving ends at a first height, including the low branches

This is a restriction on the axial one-puncture alternative of R2243, N119. It does not assume an order of growth or a degree of either projection. Use $a=z+i\rho,\ b=z-i\rho$, the two true entries $U_\sigma$ (the total and its analytically continued real-space conjugate), on the actual radial double cover $(ab)^{1/2}$. Write
\[
 Z_\sigma(x,y)=\sqrt{x-y}\,U_\sigma(x,y),\qquad
 (Z_\sigma)_{xy}=\left(-k^2/4+1/[4(x-y)^2]\right)Z_\sigma.            \tag{1}
\]
The entries are symmetric before weighting, by the three-dimensional expansion. Square roots are transported along each rectangle of integration. In particular there is no choice of a global phase of either entry. Let $D$ be any closed reduced union of joint curves with the height bound of R2243. Use a fixed regular starting point on its normalization, for example a regular point of a true signed meridian. The Brownian law on that surface is conformally invariant up to time change. Every probability assertion below from that start applies to **one and the same motion** of the two coordinates.

For $n\to\infty$ put $R=n^{1/100}$ and
\[
 J(x)=\max_{\sigma,\ 1\le |T|\le R,\ \text{both radial marks}}
                   |Z_\sigma(x,T)|.
\]
Take $K=K_n$ to be the filled compactum containing zero cut out by $J\ge e^n$ in $|x|\le1/4$, including zero. That is, retain as exterior the component containing infinity. Write $\ell=\max_K|x|$, $g=g_K$ for the exterior Green function with pole at infinity, zero on $K$. Stop the motion at the first contact of **either** coordinate with $K$. Name the contacting coordinate $b$, interchanging $a,b$ if necessary. At this stop, with probability tending to one,
\[
                    g(a)\le C n^{-1/10000}.                           \tag{2}
\]
More precisely, apart from an event of probability $O(n^{-c})$ for some $c>0$, one of the following holds:
* $|a|> R/2$.
* $|a-b|<\ell n^{-1/2000}$.
* Both endpoints have $g\le C n^{-1/2}$, both have $J/e^n=1+O(n^{-c})$, and for **each** of the two signs
\[
 \left|Z_\sigma(a,1)^2+Z_\sigma(b,1)^2\right|
                                 \le C e^{2n} n^{-c}.                 \tag{3}
\]
Either radial determination can be used separately in each square. At least one sign has modulus $(1+O(n^{-c}))e^n$ at both endpoints before squaring.

The probability of the first alternative is $O((1+\log(1/\ell))/\log n)=o(1)$. Keeping this larger error separate is important. The result concerns small endpoints which were outside the reach of the comparison on a long annulus of test heights in N142.

## The compacta and the exterior parameter

All entries under the maximum give subharmonic log moduli locally, including across $x=T$ by the factor $|x-T|^{1/2}$. The maximum is continuous off zero, with the branch convention in (1). For fixed positive lower bound on $|x|$ and $|x|\le 2R$, the logarithmic upper bound on $J$ is $O(R+\log R+1)$ with constants depending on that lower bound. Indeed the two reciprocal coordinates in the expansion of R2243 are bounded, $|Z_m(k\sqrt{xT})|\le e^{2k\sqrt{|xT|}}$ there in its radial notation and the two incident plane exponents have size $O(R)$. This also proves that the nonfilled superlevels with zero adjoined are connected by the maximum principle as in N139. We have
\[
             \ell\to0,\qquad \log(1/\ell)=o(\log n).
\]
For the second assertion use any fixed $\epsilon>0$ at $r=n^\epsilon$. At the circle maximum of the null series the test $T=1$ alone gives $\log J(1/X)\ge L(r)-o(L(r))$ by the fixed-test-height argument of N142 §1. Explicitly, discard degrees below $L(r)/(4\log r)$ at cost $\exp(L(r)/4+o(L(r)))$ up to a fixed coefficient bound. On larger degrees the two disk multipliers in N119 are $1+o(1)$ in norm since $|1/X|\to0$ and $|k\sqrt{1/X}|\to0$. This use of the multipliers needs no bound on $M(r)$ at this particular radius. The unit plane at this test costs $O(1)$ and $L(r)$ grows faster than every fixed power by N119 and NEG-01. Thus $\ell\ge n^{-\epsilon}$. The exterior boundary away from zero has $J=e^n$ by continuity.

Write $x=\Phi(z)$ for the conformal map from the disk onto the exterior in the sphere with $\Phi(0)=\infty$ and principal term $d/z$, $d>0$. Here $g(\Phi(z))=-\log |z|$. The compactum is a full continuum and $c_0\ell\le d\le \ell$ by the usual capacity bounds (also by the one-quarter theorem after inversion about 0 and monotonicity). The normalized univalent function $d/\Phi$ and the Koebe estimates give, for $|z|=r$,
\[
 |\Phi(z)|\le C\ell/r,\quad
 |\Phi'(z)|\le C\ell/[r^2(1-r)],\qquad
 {\rm dist}(\Phi(z),K)\ge c\ell(1-r)^6 \quad(r\ge1/2).               \tag{4}
\]
For the last inequality use $|(d/\Phi)'|\gtrsim1-r$, $|d/\Phi|\lesssim(1-r)^{-2}$ and the quarter theorem in a disk of radius $(1-r)/2$. For small $r$ one has uniformly $\Phi(z)=d/z+O(\ell)$, $\Phi'(z)=-d/z^2+O(\ell)$. In particular the last lower bound continues to $r<1/2$ by the same local argument with radius $r/2$ and the small-radius expansion. If $\Phi(z)$ approaches the compactum, (4) also gives $g\le C({\rm dist}(x,K)/\ell)^{1/6}$ there.

Put $h=n^{-1/2}$, $H=n^{-1/160}$. Throughout $|x|\le R$, for $x=\Phi(z)$ with $|z|\le1-h$,
\[
                        J(x)\le e^{n-n^{2/5}}.                      \tag{5}
\]
On $|z|=d/4$ the log bound is $O(R)$ as above. Between that circle and $|z|=1$ the log bound interpolates harmonically between $O(R)$ and $n$, without any boundary extension assumption, since the bound $n$ holds throughout the part in question. For smaller radii with $|x|\le R$ the initial elementary bound applies. This proves (5).

## Radial arcs for both endpoints

The lift exists up to first contact almost surely. Away from countably many critical values use the coordinate clocks. A motion avoiding $K$ cannot continue for an infinite planar clock in either coordinate, by recurrence and positive capacity. With both clocks finite the limits are finite and nonzero by polarity. Compact normalization then gives the continuation unless a coordinate hits $K$. These arguments can also be applied first to compact stops. The inverse conformal coordinates of both projections are disk Brownian motions up to time change, each started at $O(\ell)$ and stopped no later than its exit. We need no independence. A contacting coordinate has limiting circle angle, with the physical endpoint given by the corresponding radial limit almost surely. For instance apply the bounded analytic martingale representation to $z\Phi(z)$, bounded by (4), using its radial boundary values. The same fact follows along subsequences from ordinary boundary convergence in the disk.

Here are simultaneous estimates for **all visited** conformal points near the boundary, including a noncontacting point chosen at a dependent time. In a dyadic layer $1-r\asymp u$, partition angles into intervals of length comparable to $u$. Enlarge each cell by a fixed factor in angle and by adjacent dyadic layers on both sides. Call it bad if a further fixed enlargement has image area exceeding $\ell^2 u^{1/2}$. The area in the annulus $|z|\ge1/4$ is $O(\ell^2)$ by (4) and univalence. Thus at most $C u^{-1/2}$ cells are bad in that layer. The probability to visit any prescribed cell before disk exit is $O(u)$ by harmonic measure of its enlarged arc, which is bounded below by a fixed positive constant from every point of that cell. Consequently, except for probability $O(H^{1/2})$, neither coordinate visits a bad cell in the layers $u\le 4H$. For a point in one of these layers and **coarser** layers up to $4H$, also exclude bad cells whose angles lie within $10u$ of the point's angle when the point has depth at most $2u$. The same probability estimate applies: a disk path reaching such a region has probability bounded below of exiting through the corresponding enlarged arc. This version includes the eventual angle at a boundary hit.

Consequently along any approach
\[
 z(r)=r\exp(i(\theta\pm\kappa(r_*-r))),\quad 0<r\le r_*,
 \qquad 0<\kappa<1/10,
\]
ending at a visited point $r_*e^{i\theta}$, the image length for $1-r\le v$ is at most $C\ell v^{1/4}$ for $v=h,H$, if such a piece exists. Indeed on each contributing layer the interior area mean for $|\Phi'|^2$ gives $|\Phi'|\le C\ell u^{-3/4}$. Sum the geometric series. The limiting point for $r_*=1$ agrees with the radial limit by the same estimate on angular segments.

Use these curves for the two endpoints, bending them apart along their shorter angular separation, with the same fixed $\kappa$ and opposite signs. At least one terminal radius is 1. If angles coincide choose either ordering. At any two radial parameters $r,s$ the arcs have distance in the parameter disk at least
\[
             c\big(|r-s|+\min(r,s)(1-\min(r,s))\big).
\]
Indeed the bent angular difference is at least a constant times the sum of the two remaining radial distances until the respective endpoints. The possible overshoot of $\pi$ is harmless. The remaining distance to the radius-one endpoint and $|r-s|$ control $1-\min(r,s)$. This ensures disjointness before the endpoints, including when the angles are identical.

## The actual rectangular equation

Assume $|a|\le R/2$ and $|a-b|\ge\ell n^{-1/2000}$. Start the two arcs on first reaching $|\Phi|=R$, which occurs at radii comparable to $d/R$ by (4) and the expansion at zero. After that they stay in $|\Phi|\le R$, by the negative radial derivative of $|\Phi|$ on those small radii and (4) elsewhere. Denote the resulting image arcs by $x(r),y(s)$, from $x_0,y_0$ to $a,b$ respectively. They stay distinct, and the compact rectangle carries a determination of both square roots agreeing with any prescribed physical mark at the terminal point. A right endpoint on the boundary is understood by continuity, since no actual coordinate is zero. Set $G(r,s)=Z_\sigma(x(r),y(s))$ for either sign. Then
\[
 G(r,s)=G(r,s_0)+G(r_0,s)-G(r_0,s_0)+
 \int_{r_0}^r\int_{s_0}^s
           V(x(\alpha)-y(\beta))G(\alpha,\beta)\,dy\,dx,\qquad
 V(t)=-k^2/4+1/(4t^2).                                                \tag{6}
\]
The two anchor legs are bounded by $J$ because their fixed coordinates have modulus $R$ and the unweighted entries are symmetric. Up to an exchange of their radial marks this is true of the total fields, including the incident waves.

First truncate both approaches at $1-h$ or their actual endpoint, whichever comes first. The integral of $|V|\,|dx|\,|dy|$ there is $O((R+\log n)^2)$. Indeed the lengths are $O(R+\ell\log n)$ by (4). The separation in the parameter disk and the one-quarter theorem on a disk of radius a sufficiently small multiple of $r(1-r)$ about the first parameter give
\[
                 \frac{|dx|}{|x-y|}\le C\frac{dr}{r(1-r)}
\]
and the corresponding bound for the second. Apply (5) to each initial leg and iterate (6). The resulting bound is $3\exp(n-n^{2/5}+C(R+\log n)^2)$, since ordering the first variables alone supplies the factorial denominator.

On the rest of the rectangle,
\[
                   |x-y|\ge c\ell H^6 .
\]
If one parameter is at most $1-H$, use the parameter separation and (4), specifically the same local quarter disk and the lower distortion bound for $\Phi'$. If both are larger, the two terminal length estimates and the assumed separation of the endpoints apply, since $H^{1/4}=o(n^{-1/2000})$. Hence on the remaining region the total integral of the absolute coefficient in (6) is
\[
      O\!\left((1+\ell^{-2}H^{-12})\ell h^{1/4}(R+\ell\log n)\right)
                                        =O(n^{-1/40}).                \tag{7}
\]
Here $\log(1/\ell)=o(\log n)$ and $1/8-12/160-1/100>1/40$. The legs are bounded by $e^n$ everywhere. Taking a supremum in (6) and absorbing (7) gives $\sup |G|\le 4 e^n$ for large $n$. At the joint endpoint $G=0$, so the two anchored values add up to $O(n^{-1/40}e^n)$, with precisely the determinations transported along this rectangle.

For an endpoint $x$ whose parameter exceeds $1-h$, the value of $Z_\sigma(x,T)$ is constant to $O(n^{-1/40}e^n)$ across $1\le |T|\le R$ on the double cover, in a compatible weighting. To see it, use the last arc from depth $h$ to the point and any path of length $O(R)$ in the test annulus, allowing a full turn for a different radial mark. On this last arc $|x|=O(\ell)$, so the potential is bounded. All four terms of the mixed increment formula use the same determination. Two initial values satisfy (5) and the mixed integral is $O(R \ell h^{1/4} e^n)$ by the definition of $J$. The same control of **squares** holds even if the sign of the weighting is not specified. For an endpoint of greater depth than $h$, (5) suffices instead.

At the contacting coordinate $b$, $J(b)=e^n$. For the maximizing sign at $b$ the anchored value is therefore of modulus $(1+O(n^{-1/40}))e^n$. The terminal cancellation in (6) forces the corresponding assertion at $a$, hence $a$ has depth at most $h$. Squaring the comparison at either sign gives (3), since $Z_\sigma(x_0,b)^2=-Z_\sigma(b,x_0)^2$ on the exchanged mark. This proves the third alternative. In the second one apply (4) using $b\in K$. The estimates for the exceptional event, with any sufficiently small absolute $c$, cover all angular cells simultaneously. In particular no independence or conditionally uniform sampling of the other endpoint is required.

Finally for either original coordinate starting at a fixed nonzero point, the chance to hit $|x|=R/2$ before $K$ is at most
\[
                \frac{\log(1/\ell)+C}{\log(R/\ell)-C}.
\]
Use the nonnegative harmonic function $g$ stopped at these boundaries and the expansion of $\Phi$ near zero. A union bound gives the asserted large-coordinate error, hence (2). This is a vanishing **probability** estimate. For example the size of $g$ on the large exit can be of order $\log n$, so no vanishing expected value of $g$ or of its difference follows.

## Scope

The two true unit exponentials and the full physical spherical expansion enter the puncture and growth premises, the order estimate at the anchor and the continuing projections. The mixed rectangular calculation itself does not identify purity and should not be interpreted as ruling out a mixed pair. The statement proves neither a uniform pointwise estimate on all fibers nor a small terminal mass for the large-coordinate event under a logarithmic weight. It allows pairs collapsing at much smaller scales than $\ell$, and it allows agreement up to the indicated quarter turn in the separated case. It does not cover the many-sheet Green or two-focus alternatives.
