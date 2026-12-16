# N187. Integrable cost of all intermediate labels at a single-coordinate hit

Work in N183 with $J$ on the fixed test annulus $1\le |T|\le2$, both signs of the actual total, weight as there and both radial determinations. Write $K_n,\ell_n,\Phi_n$ as there, $D_n=1+\log(1/\ell_n)$, and $\omega_n$ for harmonic measure from infinity. For fixed $0<d_0<d_1<\infty$, let $N(b)$ count the reduced joint curve points with $d_0\le |a|\le d_1$ on both marks with projection multiplicities. Then
\[
 \int N\,d\omega_n \le
   \frac{C D_n}{n}\int_{|x|<d_*}
        {\bf1}_{J(x)\le e^n} e^{-n}J(x)\,dA(x),
 \qquad
 \int_{n_0}^\infty \frac n{D_n}
                  \left(\int N\,d\omega_n\right)\,dn<\infty .          \tag{1}
\]
Here $d_*>0$ can be arbitrarily small by increasing $n_0$. The first estimate also holds with a disk of radius $C_0\ell_n$ on adding $O(e^{-cn/D_n})$, so $\int N\,d\omega_n=o(1/n)$.

Use the fixed anchor version of NDS-03 and the angular area idea of N-MA. Put $Z(t,b)=\sqrt{t-b}\,U_\sigma(t,b)$ and $H=Z_t$ for one sign. Take a bounded open rectangle in $\log t$ containing an interior compact rectangle covering both annuli with more than $4\pi$ of angular range. On bounded analytic functions on the open rectangle, $d_*$ much smaller than its inner radius, $T_0=1$ on a fixed lift, one has
\[
 \partial_b H= L(b)H+V(t-b)Z(T_0,b),\qquad
 L(b)f(t)=V(t-b)\int_{T_0}^t f(\xi)\,d\xi ,
 \quad V(s)=-k^2/4+1/(4s^2).
\]
The operators are uniformly bounded and analytic on $|b|<d_*$ by bounded internal path lengths. Solve $P'=LP$ from $P(0)=I$ by iterated integrals. Both $P$ and $P^{-1}$ are uniformly bounded there, the latter by the reversed equation. Thus on any lifted path
\[
                       d(P^{-1}H)=P^{-1} V(\cdot-b)Z(T_0,b)\,db .    \tag{2}
\]

Write $\Phi=\Phi_n$, $\ell=\ell_n$, $D=D_n$. Follow $x(r)=\Phi(r e^{i\theta})$ starting at $r_0=C_*\ell$ with $C_*$ large enough that $|x|\le d_*/2$ thereafter. The start stays in a compact punctured annulus by the expansion at zero. Along this path $J\le e^n$. At almost every angle the terminal point $b$ is nonzero with $J(b)=e^n$. The final radial length is finite almost surely by area Cauchy–Schwarz on $r\ge1/2$. Put
\[
 m(\theta)=\int_{r_0}^1 e^{-n}J(x(r)) |\Phi'(r e^{i\theta})|\,dr .
\]
By (2) the enlarged-band $H$ at $b$ has norm at most $C(1+e^n m)$. Radial monodromy permutes determinations. Integration in $t$ bounds $Z$ on the entire rectangle by $C e^n(1+m)$. For one sign and one point of the interior test annulus its modulus is $e^n$. For that sign, if $m$ is less than a sufficiently small fixed constant, the oscillation bound excludes every zero on the comparison annulus. Otherwise Jensen's bound gives
\[
                     N(b)\le C(1+\log(1+m))\le C' m^2 .              \tag{3}
\]
Indeed map the larger rectangle to the disk and move the maximizing point to zero by an automorphism. The images of comparison points stay in a common smaller disk by compactness. A projection multiplicity of the reduced joint divisor costs at least that many zeros of the chosen sign by perturbation and the argument principle. There is no vertical component by the physical height bound and coordinate exchange.

Harmonic interpolation as in N183 gives $e^{-n} J(x(r))\le \exp(-c n(1-r)/D)$ for $r_0\le r<1$. Denote this weighted value of $J$ by $f$. Cauchy–Schwarz yields
\[
 m^2\le\left(\int_{r_0}^1 f\,\frac{dr}{r}\right)
            \int_{r_0}^1 f |\Phi'|^2 r\,dr .
\]
The first factor is $O(D/n+D e^{-c'n/D})=O(D/n)$ since $D=o(\log n)$. The second integrates angularly into the fixed disk weighted area. This proves (1) by (3). The interval below $1/2$ contributes $O(e^{-c'n/D})$ to $m$ by (4) of N183, and the rest maps inside $|x|\le C_0\ell$. For each $x$ the integral in $n$ of $\mathbf1_{J(x)\le e^n}e^{-n}J(x)$ is at most 1. Tonelli proves the second assertion. Measurability follows from the first-hit laws or kernel convergence on nested domains except at the countably many jumps of conformal radius.

Small angular weight does not imply that a whole contour avoids exceptional points or that an integer count on the complementary arcs is independent of the arc. The calculation itself uses no strict distinction between real walls. The physical puncture and growth premises are not a disposition of a general mixed pair.
