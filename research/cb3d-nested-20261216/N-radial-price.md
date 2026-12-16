# N468. A sharp strip coefficient on radial accesses of short physical length

Use N466 in the same one-sheet finite expanding case. For a radial direction $\xi$ in the uniformizing chart set
\[
        X(u)=\xi\exp(-e^{-u}),\qquad x(u)=\psi(X(u)),\quad
                |\Im u|<\pi/2,\qquad s=\Re u.
\]
Write $T\to\infty$, allowing a new $\xi$ for each $T$. Suppose for every fixed $0<\delta<1$
\[
             T^2\int_{\delta T}^T |x'(s)|\,ds\longrightarrow0.     \tag{1}
\]
Controls on fixed hyperbolic disks about this ray follow from distortion. Let $\beta$ be the global limsup of the maximal log short price divided by the depth $s$, with the full fixed exterior anchor circle of N353 and both signs. This is finite by NLS45-09. Then
\[
          \limsup_T\, \frac{\max_j|q_j(x(T))|}{T^2}
                                  \le\frac{\beta}{\pi |h|}.       \tag{2}
\]
Only the original coefficient-one plane is used. More locally one can use any $\beta\ge0$ such that the earlier short log up to the terminal level $s$ is bounded by $\beta s+o(T)$ along each ray to the test point, uniformly over bounded hyperbolic shifts of points with $\delta T\le s\le T$ for every fixed $\delta>0$. The access may follow the original ray up to $s$ and then a bounded hyperbolic segment to the shifted position. In this version take both determinations on the chosen fixed exterior anchor as in N454. All short estimates below are uniform for the bounded shifts at hand.

## 1. A real-part estimate local to the chosen accesses

At every such shifted point one has
\[
                    \max_j|\Re(h q_j)|\le\beta s+o(T).          \tag{3}
\]
Indeed suppose the excess is at least $\eta T$ for some fixed $\eta>0$ and choose the growing sign at the endpoint. The fixed remote anchors may be taken on the small chart circle of N353 and of sufficiently large physical radius. Replacing this set by the bounded low-leg base of N454 is unnecessary, since its proof works for the indicated larger anchors with fixed changes of constants and detours. Starting the low path in the small physical disk after the last crossing, the preceding upper bound and N454 imply that on this access the log of $|G|+1$ for $1\le |v|\le rT^2$ is bounded by
\[
                         \beta s+C\sqrt r\,T+o(T).
\]
Here the full access length is $O(1+\sqrt T)$ by N353, and on any compact high adjustment path one may use the same Riemann formula. The first part of the low access outside the small disk has bounded depth because the omitted continuum is strictly inside. Choose $r>0$ small enough that $C\sqrt r<\eta/4$. Thus the offending root has $|v|>rT^2$, since the weighted growing plane there must be paid. A bounded root cannot violate (3).

Follow this root back until $|v|=rT^2$. At every point of that portion it is the unique such large root by NLS45-09 and hence a holomorphic determination. The level must be reached before depth decreases to $c_r T$ by the uniform quadratic bound of NHQ46-01 for small enough $c_r>0$. The upper radius on the portion is $RT^2$ for a fixed $R$. In each fixed hyperbolic disk the symmetric sum $Q=\sum q_j$ oscillates by $O(T)$ by NHQ46-01, and the remaining $d-1$ roots are $O(\sqrt T)$. Thus one large root persists on a fixed small disk about every point of this portion, has oscillation $O(T)$ there, and has hyperbolic derivative $O(T)$ by Cauchy. The total high length is $O(T^2)$. By (1) and distortion the low length is $o(T^{-2})$, also on the terminal segment of bounded hyperbolic length. For example distort the unit intervals contained in $[c_r T/2,T]$ to cover its end disks, using comparisons of $|x'|$ to their averages on those intervals.

On this last portion take the point of maximal plane modulus for the chosen sign. Truncate there. Its $M$ in N466 has log at least $\beta s+\eta T-O(1)$. To access the initial high argument use fixed turns and the radius to $rT^2$, so the preceding estimate makes the whole access and anchor negligible. N454 up to the enlarged disk of radius $O(T^2)$ costs $O(T)$ in log. This contradicts N466 with $n=T$ and proves (3).

## 2. Recovering the quadratic constant

Fix any sequence of central real depths $s\in[\delta T,T]$. The holomorphic functions
\[
    w\longmapsto \frac{h}{s}
       \left(Q(x(s+w))-i\Im Q(x(s))\right)
\]
on compact subsets of $|\Im w|<\pi/2$ have real part bounded by $\beta+o(1)$ there, by (3) and the $d-1$ smaller terms. They are locally normal since the imaginary part at zero is fixed. In a limit the derivative at zero has modulus at most $2\beta/\pi$. For positive $\beta$ this is Schwarz–Pick between the two strips (the target density has minimum $\pi/(2\beta)$). A constant real part forces a constant function. Hence $|h(d/ds)Q(x(s))|\le(2\beta/\pi+o(1))s$ uniformly on the real interval. Integrate and bound the starting value by $O((1+\delta T)^2)$ with the universal NHQ46-01 constant for the actual pair. Letting $\delta$ decrease gives (2).

In particular a sublinear short log along these accesses excludes any quadratic high escape there. Neither (1) nor a sublinear short price is presently proved on arbitrary sequences of large positions. The estimates are implications within a conditional continuation case.
