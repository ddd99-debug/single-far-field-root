# NFA28. Every-level gap, whole count, and angular price on the exterior disk

Work on the single axial puncture alternative with the fixed short physical test $1\le |T|\le2$ of N187, with both actual continued signs and radial marks, $K_n,\Phi_n,d,\ell=\ell_n,D=1+\log(1/\ell)$ as in N209. As in N183, $\ell\to0$ and $D=o(\log n)$. Use the reduced marked joint curve of N207, with all multiplicities in the projection. We need N201 and the product and count bounds NPA27-product. Nothing imposes a finite index on the whole projection.

For every fixed $B>0$ and $0<\epsilon<1$ there is $c>0$ such that at **all sufficiently large levels** $n$
\[
  \mu_n\{B\le |y|\le n^{1-\epsilon}\}=O_{B,\epsilon}(n^{-c}),\qquad
  \int \big(\#\{|y|\ge B\}-1\big)_+\,d\omega_n=O_B(n^{-c'}).          \tag{1}
\]
Here $c'>0$ need not be the same as $c$. One can take the count in the second assertion with its projection multiplicities. The measure $\mu_n$ is the angular expectation of the whole counting measure of labels over the contact coordinate $b=\Phi_n(e^{i\theta})$ of law $\omega_n$. In particular $\alpha_n=\mu_n\{|y|>1\}\le1+O(n^{-c'})$, without selecting a block.

## 1. Terminal arc length on almost all radial paths

For small fixed $\eta>0$ and $0<h<1/8$, apart from angular measure $O_\eta(h^{c_\eta})$, the following estimates hold simultaneously for $0<u\le h$:
\[
   |\Phi_n'((1-u)e^{i\theta})|\le C_\eta\ell u^{-\eta},\qquad
   \int_{1-u}^1|\Phi_n'(r e^{i\theta})|\,dr
                         \le C_\eta \ell u^{1-\eta}.                 \tag{2}
\]
The same estimate applies to the bent approaches in N183 with the same final angle, by fixed-radius distortion in the hyperbolic metric of the annulus near the outer circle, or the local argument below. No rectifiability at every boundary point is asserted.

Here is a proof with uniform constants. On $1/2\le|z|<1$, the map $\Phi_n$ is holomorphic univalent, the pole at zero being excluded. On the disk about $z$ of radius $(1-|z|)/2$ the usual univalent coefficient bound gives
\[
       |\Phi_n''(z)/\Phi_n'(z)|\le C/(1-|z|).
\]
For instance normalize on that disk and use $|a_2|\le 2$ for a normalized univalent function, which follows from the area theorem applied to the odd square-root transform. The upper derivative bound $|\Phi_n'|\le C\ell$ on $|z|=1/2$ follows from N183 (4). Write $m(r)$ for the angular mean of $|\Phi_n'/\ell|^p$, $0<p\le1$. Since $\log|\Phi_n'|$ is harmonic there, the radial mean satisfies
\[
     (r m')'\le C p^2 r(1-r)^{-2}m,\quad
           m(1/2)\le C,\quad |m'(1/2)|\le C p .
\]
For $a=C_1 p^2$ with $C_1$ sufficiently large, $M(r)=C_p(1-r)^{-a}$ satisfies the reverse differential inequality and strictly dominates the initial value and derivative for sufficiently large $C_p$. Integrating the difference equation up to a possible first crossing proves $m(r)\le M(r)$. For a fixed $\eta$, take $p$ sufficiently small that $a<p\eta/2$. At depth $u_j=2^{-j}h$, Markov's inequality bounds the angles with $|\Phi_n'|>\ell u_j^{-\eta}$ by $C_p u_j^{p\eta/2}$. Sum over $j\ge0$. Between depths $u_j$ and $u_j/2$ the preceding bound for the logarithmic derivative compares all values by a constant factor along radial lines and also within angular distance $C u_j$ for fixed $C$. This proves (2).

## 2. Use of the true profile on the terminal arc

Put $S=n^{1-\epsilon}$, $h=n^{-1+\epsilon/4}$ and $\eta=\epsilon/4$. The terminal physical length $l$ in (2) then satisfies
\[
     S l \le C_\epsilon \ell n^{1-\epsilon-(1-\epsilon/4)^2}=o(1).     \tag{3}
\]
We give the early estimate including its nonlocal cost. On $r\le1-h$ after a fixed compact initial annulus, the test satisfies $J(\Phi_n(r e^{i\theta}))\le e^{n-c n h/D}$ by the logarithmic interpolation of N183 with the fixed annulus. Choose the initial cutoff $r_0=C_B\ell$ so that $|b|$ stays much smaller than $\min(B,1)$ on the rest of the path; $b(r_0)$ is in a fixed compact punctured annulus by distortion near the pole. Consider the weighted scattered term
\[
          G(t,b)=\sqrt{t-b}\,s_\sigma(t,b),\qquad H=G_t ,
\]
for either true sign on a finite log strip in $t$ containing both radial turns and with inner radius $b_0<\min(B,1)/4$, outer radius $4S$, and $|b|<b_0/2$. Then
\[
          \partial_b H=V(t,b)\left[G(1,b)+\int_1^t H(v,b)\,dv\right],
             \qquad V(t,b)=-k^2/4+1/[4(t-b)^2].                      \tag{4}
\]
The anchor at $1$ is bounded by the test plus a bounded term for the subtracted plane. For any two endpoints in the small $b$ disk the homogeneous transport operator has norm $\le \exp(C_B\sqrt{S|b-b'|})$ on the sup space of holomorphic functions on this strip as in NMA26-price. Indeed iterate along a straight parameter segment in that disk; the inner $t$ integrals are nested on initial subarcs of a length $O(S)$ path from $1$, giving one factorial in addition to the time factorial. The coefficients are holomorphic on the whole disk so the homogeneous propagator depends only on its endpoints. The inhomogeneous term in (4) uses the actual path and actual marks. The initial cost of the scattered derivative is $\exp(O_B(1+\sqrt S))$ by R2243. The plane term added back to pass to the weighted total $Z$ costs at most $\exp(O_B(S))$.

For $h$ as chosen, the loss $n h/D$ alone may be much smaller than $\sqrt S$. Therefore one must use the local length estimate at **all** depths out to a larger cutoff and the propagator with the distance of the two endpoints retained. Apply (2) with $h_1=n^{-1/4}$ instead of $h$, still at power-small exceptional measure. For $r\le1-h_1$ the gap $c n h_1/D$ dominates $\sqrt S$ and $\log n$; the initial path length is $O_B(1+\ell\log n)$ by N183 (4). For $1-h_1\le r\le1-h$, writing $u=1-r$, the distance from $b(r)$ to the final point is at most $C_\epsilon\ell u^{1-\eta}$. Uniformly in these depths,
\[
 \frac{\sqrt{S\ell u^{1-\eta}}}{n u/D}
   \le C_\epsilon D\,n^{-1/2-\epsilon/2}
                     h^{-(1+\eta)/2}=o(1).
\]
Thus the early contribution to $S e^{-n}\|H\|$ at the final point is $o(1)$. This uses only the scattered initial data and forcing, adding the plane back at the end. In the final depths $u<h$ the propagator is bounded by $\exp(C_B\sqrt{S l})=1+o(1)$ and the forcing amplitude is at most $e^n+O(1)$. Consequently by (3)
\[
               S e^{-n}\|(Z_\sigma)_t(\cdot,b)\|=o(1)
\]
over the strip at the terminal point, for both signs. The limit at the endpoint exists for the good arcs with nonzero radial value. At least one sign has modulus $e^n$ at an actual test point on one determination. Integrating its derivative over paths of length $O_B(S)$ reaches every comparison point of modulus between $B$ and $S$ on either determination. None can be a zero of that sign.

## 3. Restoring all projections on the exceptional angles

NPA27-product (6),(7) give for the entire count above $B$ an $L^p(d\omega_n)$ norm $O_{p,B}(1+\log n)$ for every fixed finite $p\ge1$. This includes the largest height via its unit count, even if its logarithm is large. Cauchy–Schwarz with the exceptional measure just obtained proves the first assertion of (1). On the radial paths with $A_n=\int_{1/2}^1 |\Phi_n'|^2 dr\le e^n$ one has $\lambda_*(b)\le C n$ by the same estimates, with $\mathbb E A_n\le C\ell^2$. Taking $\epsilon=1/4$, two labels beyond $n^{3/4}$ would violate NPA27-product (1) for large $n$. The other angles cost exponentially little by the count bound. This proves the second assertion of (1).

The upper angular price of NMA26-price (1) and the first assertion of (1) here now give
\[
             f_n(1)=(1+o(1))\alpha_n\log n
\]
at all large levels: first keep $\epsilon>0$ fixed for the lower bound, using $f_n(1)/D\to\infty$ to absorb power errors, then send it to zero. This is a contact law statement only. It does not assert a single high label at every angle, or a directional strip law for every level. 
