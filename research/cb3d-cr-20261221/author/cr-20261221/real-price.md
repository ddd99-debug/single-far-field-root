# Charging only the height of the real signed wall

## RP1. A real test for the wide positive arm

Retain OP1, assuming now the positive arm has an opening of the type used in V, locally about the point. For some $\epsilon,c,d>0$ assume
$$
 0<|z|<d,\quad |\arg z|<\pi/2+\epsilon,\quad
 |\Re y|<d,\quad |\Im y|<c\sqrt{|z|},\qquad |H(z,y)|\le C|z|^2
                                                                 \tag{RP.1}
$$
with joint holomorphy there. No fixed angular strip is imposed. The **costs** below do not take values from this complex region. Let
$$
 L_N=\max\left(2,\ \max_{1\le m\le N}
 \left[\sup_{0<|x|+|y|<d,\ x,y\ {\rm real}}
 \frac{|H(x,y)-T_{m-1}H(x,y)|}
 {(|x|+|y|)^m m!\log^m(e+m)}\right]^{1/m}\right).                \tag{RP.2}
$$
This only uses the actual real signed graph at the indicated seam point. Use a fixed sufficiently small $d$.

**Theorem RP.** In OP it suffices to have
$$
                      \sum_{j\ge1}\frac1{j L_{2^j}}=\infty        \tag{RP.3}
$$
instead of (OP.3). In particular a uniform real bound with growth $C^{m+1}m!\log^m(e+m)$ in this height remainder normalization at the single point suffices. On a nonmatching member with the actual smooth all-order pressure agreement, $L_N/\log\log(e^e+N)\to\infty$. In FC, require (RP.1) about the center, or uniformly at all centers in the full-rim case. In addition to the original finite pressure and regularity hypotheses, retain the analytic positive bounds of FC around the whole circle. All estimates and conclusions of FC then hold with
$$
                      S_J^{\rm real}=\sum_{j=2}^J\frac1{j L_{2^j}}
$$
in place of $S_J$. In the full-rim case take the supremum of $L_N$ over the centers. Only the fixed positive arm needs the sector. On the buried side the estimates require no analytic extension or shape variation of a complex graph.

These assertions do not concern the subsequent critical sampling construction in which the positive sector bound itself was lost. For the actual wide positive profile of V with its nonrotational higher jets the complex domain in (RP.1) allows the angular strip to shrink. The single geometry conclusion needs no uniformity of the constants across different members.

## RP2. Getting derivatives from the height at one point

For clarity use the slightly more precise constants
$$
  A_N^\circ=\max\left(2,\ \max_{h,\ 1\le m\le N}
       \left[\sup_{\mathcal X}
        \frac{|h(z,y)-T_{m-1}h(z,y)|}{(|z|+|y|)^m m!}
       \right]^{1/m}\right),                                    \tag{RP.4}
$$
for the six functions of OP, reducing the chart radius by a fixed factor. For (RP.4) it suffices to take the complex arguments of OP.2 with real $y$. The proofs of OP and FC hold with $A_N^\circ$ in place of $B_N\log(e+N)$ and series terms $1/A^\circ_{2^j}$. Indeed the only use of $B_N$ before summing the boundary arcs was to give bounds $(A_N)^m m!$ through $m=N$ in the coefficient argument. Monotonicity of $A_N^\circ$ still gives disjoint arcs. The counting estimate in FC5 uses just a common upper bound on the individual terms.

We prove, for one dyadic integer $K$ fixed in terms of the sector margins, the following estimate at **each order** $m$ of (RP.4):
$$
 \sup_{\mathcal X}\frac{|h-T_{m-1}h|}{(|z|+|y|)^m m!}
       \le \left[C\log(e+m)L_{K m}\right]^m
                        (C m \log(e+m)L_{K m})^2 .               \tag{RP.5}
$$
Constants also use the low real $C^4$ bound of the signed wall. The extra square will be accounted for explicitly.

Set $n=K m$, $B=C_0 n \log(e+n)L_n$ with $C_0$ a large fixed number, and $P=T_{n-1}H$. Each homogeneous part of degree $i<n$ has complex monomial coefficient sum at most $B^i$, by (RP.2), scaling down on real rays and polarization, increasing $C_0$ if necessary. Let $R=|z|+|y|$ be small, initially with $BR<1/100$. On the **real** disk $|x|+|y'|\le 8R$ we have
$$
  |H-P|\le (8BR)^n,\qquad |\nabla^4(H-P)|\le C B^4 .
$$
The last bound uses the real prior and the geometric sum for the polynomial. Taylor interpolation on segments yields for $i\le2$ on the disk of radius $4R$
$$
                    |\nabla^i(H-P)|\le C B^i(8BR)^{n/2}.          \tag{RP.6}
$$
For example use forward differences exact on polynomials through degree three, with step $B^{-1}(8BR)^{n/4}$ times a small fixed constant, fitting in the larger disk for $n\ge8$. The value error costs the inverse $i$th power of this step times $(8BR)^n$, the fourth derivative remainder costs $C B^4$ times its $(4-i)$th power. Polarization gives the mixed estimates as well. This proof uses no spatial derivative bound through order $n$.

On a strictly smaller but still wider-than-half-plane complex sector and a smaller real angular interval, every derivative of $H$ through order two is bounded by a fixed constant. Indeed Cauchy gives the bound $C|z|^{2-i-j/2}$ on $\partial_z^i\partial_y^jH$ for $i+j\le2$. For any complex point of $\mathcal X$ use the annular sector
$$
             |z|/2<|\zeta|<2|z|,\qquad
                  |\arg\zeta|<\pi/2+\epsilon/2
$$
at the **same real** $y$. There the derivative errors are bounded by $C B^2$ for $BR<1/100$, and on the positive diameter they have the stronger bound (RP.6). The two-constants theorem therefore gives an upper bound
$$
                       C B^2(8BR)^{\alpha n/2}
$$
at the chosen point, with $\alpha>0$ depending only on $\epsilon$. For instance use log polar coordinates. On the upper rectangle of width $2\log 2$ and height $\pi/2+\epsilon/2$ the harmonic measure of its base has a fixed positive lower bound on the center vertical interval through height $\pi/2$, by the product of the first sine in the horizontal variable with the corresponding hyperbolic sine vanishing at the top and normalized to one at the base. The lower rectangle gives the other sign. This works without a lower bound on $|z|/R$.

Choose $K$ dyadic with $\alpha K/2\ge1$ and $K\ge8$. The difference between the corresponding derivative of $P$ and $T_{m-1}h$ has degrees $\ge m$ and costs at most $C B^2(C BR)^m$ by the coefficient bound. For $BR\ge1/100$ use just the fixed bound on $h$ and sum the finite coefficient bounds on $T_{m-1}h$ to obtain the same form with an increased constant. This also covers real negative inputs, using (RP.6) for the small values. Division by $m!$ and $m^m/m!\le e^m$ give (RP.5).

## RP3. No loss of the terminal series

Write $L_i'=L_{2^i}$, $K=2^q$. Grouping (RP.5) for $2^{k-1}<m\le 2^k$, including $m=1$ separately, yields
$$
        A_{2^j}^\circ
        \le C\max_{1\le i\le j+q} i L_i'\,(L_i')^{C_1/2^i}.     \tag{RP.7}
$$
Here $q,C_1$ are fixed, since $(m\log(e+m))^{2/m}$ is bounded. At index $n=j+q$ call the index exceptional if for some $i\le n$
$$
              i (L_i')^{C_1/2^i}>2n .
$$
For a fixed $i$ causing an exception one has $L_i'>2^{2^i/C_1}$. Its possible contribution to the **sum over exceptional indices** of $1/(nL_n')$ is at most
$$
              \frac{1}{i L_i'}+
                   \frac{C_1\log L_i'}{2^i L_i'} .
$$
This follows by summing the harmonic series up to $i (L_i')^{C_1/2^i}$ and using monotonicity. The sum of these bounds over such $i$ is uniformly finite, including for varying finite experiments. For all other $n$ we have $A_{2^{n-q}}^\circ\le 2C n L_n'$. Thus for $J\ge q+2$
$$
             \sum_{j=2}^{J-q}\frac1{A_{2^j}^\circ}
                 \ge c\sum_{n=2}^J\frac1{nL_n'}-C'.               \tag{RP.8}
$$
In particular the proof needs bounds only through the available prefix, and the omission of the last $q$ **pressure** levels costs no problem. All arguments apply to the uniform supremum over centers as well. This proves the two replacements by OP and FC. The growth statement follows from monotonicity on the tail from $\lceil\sqrt j\rceil$ through $j$ as in OP5.

For clarity, with a fixed smooth graph starting in degree three the larger sector (RP.1) already supplies FC's cubic bound on a smaller tangent disk with angular width $c'\Re z$. For real $y$ the positive real Taylor expansion through an arbitrarily high **fixed** order is uniform. Subtract that polynomial at the same $y$ and use the same annular rectangle estimate, with the original $O(|z|^2)$ bound in the sector. Choosing the order sufficiently high gives $O(|z|^3)$ at real $y$ throughout the smaller sector. This real-angular estimate holds on an interval about each center. In a complex angular disk of radius comparable to $\sqrt{|z|}$ use the two-constants estimate on a half-disk with that real diameter. At distance $O(|z|)$ from its center the harmonic measure of the semicircle is $O(\sqrt{|z|})$, as follows by odd reflection across the diameter of the harmonic measure and the interior gradient estimate. Thus the exponent lost is at most $C\sqrt{|z|}$ and $|z|^{-C\sqrt{|z|}}$ is bounded. This last observation uses fixed positive geometry only.

The wide positive hypothesis is substantial. The proof does not transfer a real-annulus smallness estimate to an imaginary direction on the boundary of the domain. In particular it gives no automatic payment for the analytic profiles used to obtain divergent density in a narrower region.
