# NPY33-1. Sharp loss of the entire positive high-power wall cone

Use the exact shell and fields of N231. This is an obstruction for a proposed family of tests, not a determination of the unrestricted complex-coefficient cost. Write $G=G_A$, $H=-\Delta_{G,\mathrm{Dir}}$, $S_t=e^{-tH}$, $R_m=(H+m^2)^{-1}$ and $\Gamma$ for the trace at the complete inner surface of $G$ given by $\partial B$. Use ordinary three-dimensional measure, with no meridional flattening. Extend sources by zero through $A$, and write
\[
 {\cal N}(v)=\|e^{-ikr}v\|_{\dot H^{-1}(\mathbb R^3)},\quad
 r=|x|\ \text{at the chosen center},\qquad
 p=e^{ikd\cdot x}.
\]
Use the conjugate-linear first slot. Let $H_A$ be harmonic on $G$, zero on $\partial A$, tending to one at infinity. Put
\[
 g_A=\partial_{\nu_A}H_A,\qquad
 C_p=-k^{-2}\int_{\partial A}p\,g_A\,dS .
\]
The normal points into the fluid. The escape function $H_A$ is strictly positive on $\partial B$ by connectedness and strict separation. These statements follow from the exterior Dirichlet problem and the maximum principle, and $1-H_A=O(1/r)$ by exterior comparison with a ball.

Fix $m>0$ and let $K_{n,\mathrm{pos}}$ be the supremum of
$|\langle v,p\rangle|^2/{\cal N}(v)^2$ over nonzero finite sums
\[
                     v=\sum_{j\ge n}R_m^j\Gamma^*h_j,\qquad h_j\ge0
\]
with smooth boundary densities. The index is the **lower** cutoff in this note. Then
\[
 \boxed{\displaystyle
       \lim_{n\to\infty}(2\pi n/m^2)^{3/2}K_{n,\mathrm{pos}}
                   = k^2 |C_p|^2.}                                  \tag{1}
\]
The same limit holds if all the complex values of all the densities are in one sector of aperture at most $\pi/2$ with vertex zero. The common sector may vary with the sum. In particular if the equilibrium Fourier coefficient vanishes the limit in (1) is zero. No lower bound on that coefficient is assumed.

There is also a uniform boundedness obstruction without taking high powers. If the aperture is bounded by any fixed $\alpha<\pi$, the ratio on such a cone is bounded even for finite sums with different arbitrary positive masses and arbitrary positive integer orders. For the large-order asymptotic upper bound at fixed $m$, one can use an additional factor $\sec^2(\alpha/2)$ for this larger aperture. None of these estimates applies to general signed or complex cancellations.

## 1. A real heat-kernel estimate with the outgoing Newton phase

Let $K(t,x,y)$ be the Dirichlet heat kernel on $G$ and
$D_t(x)=(4\pi t)^{-3/2}\exp(-|x|^2/(4t))$. Throughout this proof $y\in\partial B$, or more generally $y$ varies in a fixed bounded portion of $G$, uniformly up to the boundary where appropriate. Set
\[
                 Uv=(-\Delta_{\mathbb R^3})^{-1/2}(e^{-ikr}v).
\]
Thus $\|U v\|_2={\cal N}(v)$. As $t\to\infty$ we have
\[
 \begin{split}
 \|K(t,\cdot,y)-H_A(y)D_t\|_2&=O(t^{-5/4}),\\
 \|U K(t,\cdot,y)-k^{-1}e^{-ikr}H_A(y)D_t\|_2&=O(t^{-1}),\\
 S_t p(y)&=(4\pi t)^{-3/2}H_A(y) C_p+O(t^{-2}).                    \tag{2}
 \end{split}
\]

For the first two estimates use the positive boundary flux of the killed heat kernel. With $d\beta_y(s,z)=\partial_{\nu_A,z}K(s,z,y)\,dS_z\,ds$ on $(0,\infty)\times\partial A$,
\[
 K(t,x,y)=D_t(x-y)-\int_{s<t}D_{t-s}(x-z)\,d\beta_y(s,z).            \tag{3}
\]
This follows by applying the heat equation to the zero extension and using the free kernel. Equivalently use Green's formula between positive times and let the lower endpoint tend to zero with the pole in $G$. Positivity follows from the parabolic maximum principle. Integrating in $x$ gives $\beta_y(s<t)=1-S_t1(y)$. Its total mass is $1-H_A(y)$, since $S_tH_A=H_A$ by bounded uniqueness, and $S_t(1-H_A)=O(t^{-1/2})$ by the free heat upper bound and $1-H_A\le C/(1+r)$. For $s\ge1$ the time density of this measure is at most $C s^{-3/2}$ uniformly: the semigroup property and domination by the free kernel give
$K(s,z,y)\le C s^{-3/2} S_{1/2}1(z)$. Both sides vanish at the wall, and the latter fixed-time bounded heat solution has bounded normal derivative there by smooth local boundary regularity. These facts require neither analyticity of the wall nor a nontrapping hypothesis.

In $L^2$ the Gaussian norm is $O(t^{-3/4})$, the translation derivative costs $O(t^{-5/4})$, and a time derivative costs $O(t^{-7/4})$. For the early part $s<t/2$ in (3), replace $D_{t-s}(x-z)$ by $D_t(x)$ using bounded $z$ and $\int_{s<t/2}s\,d\beta_y=O(\sqrt t)$. The omitted mass costs $O(t^{-5/4})$. For the late part use $Ct^{-3/2}\int_0^{t/2}\tau^{-3/4}\,d\tau$. This proves the first line.

For the second line the following free estimate is uniform for bounded $z$ and $t\ge1$:
\[
     \|U D_t(\cdot-z)-k^{-1}e^{-ikr}D_t(\cdot-z)\|_2
                              \le C t^{-1}.                          \tag{4}
\]
Indeed let $w=e^{-ikr}D_t(\cdot-z)$. On Fourier frequencies $|\xi|\ge k/2$, $||\xi|^{-1}-k^{-1}|$ is bounded by $C_k||\xi|^2-k^2|$. The norm $\|(-\Delta-k^2)w\|_2=O(t^{-5/4})$ follows by differentiating, using $|\nabla r|=1$, $\Delta r=2/r$, and the $L^2$ Hardy inequality or Gaussian scaling for the $D_t/r$ term. At $|\xi|<k/2$ take the radial integral in the Fourier transform, with phase $-(k+\xi\cdot\theta)r$. Two integrations by parts give $|\widehat w(\xi)|\le Ct^{-1}$ there: the zeroth and first boundary traces of $r^2D_t(r\theta-z)$ vanish at zero and the integral of the absolute second derivative is $O(t^{-1})$ uniformly in direction. The multiplier $|\xi|^{-1}$ is locally square integrable in three dimensions. This proves (4).

For $0<t\le1$, $\|U D_t(\cdot-z)\|_2\le Ct^{-1/4}$ by the positive free Newton kernel, discarding the modulations only for this bound and scaling the Gaussian. Apply (4) termwise in (3). In the early part the errors cost $O(t^{-1})$, and the late part costs at most
$Ct^{-3/2}(1+\int_1^{t/2}\tau^{-1}d\tau)$ using the small-time bound and the ordinary Gaussian norm. The first line of (2) now yields the second.

For the last line, first use the semigroup pairing at time $t/2$ and the first line to get
\[
           K(t,x,y)=(4\pi t)^{-3/2}H_A(x)H_A(y)+O(t^{-2})
\]
for bounded $x,y\in G$. Take $\chi$ smooth, zero near $A$ and one outside a fixed ball, and set $F=(H-k^2)(\chi p)$ using the differential expression. This source is compactly supported. Duhamel's formula on bounded inputs gives
\[
 S_t p=e^{-k^2t}\chi p+S_t((1-\chi)p)
                 -\int_0^t e^{-k^2s}S_{t-s}F\,ds .
\]
The late part $s>t/2$ is exponentially small and the preceding compact estimate on the early part gives the coefficient
$\int_G H_A((1-\chi)p-F/k^2)$. To compute it, write $F= -(-\Delta-k^2)((1-\chi)p)$ and use Green's formula with $H_A$. The outward fluid normal on $\partial A$ is $-\nu_A$, giving exactly $C_p$. This proves (2).

## 2. Passing to powers and controlling sums on many scales

Write $T_j=j/m^2$ and $L_j=m^{2j}R_m^j$. The kernel of $L_j$ is the average of $K(t,\cdot,y)$ under the gamma probability with shape $j$ and rate $m^2$. This is the heat integral of the powers, including boundary loads by duality. With $m$ fixed, (2) gives uniformly for large $j$
\[
 \begin{split}
 \|U L_j(\cdot,y)-k^{-1}e^{-ikr}H_A(y)D_{T_j}\|_2&\le C T_j^{-1},\\
 L_jp(y)&=H_A(y)C_p(4\pi T_j)^{-3/2}+O(T_j^{-2}).                  \tag{5}
 \end{split}
\]
For detail, a random time $\tau$ has mean $T_j$, standard deviation $T_j/\sqrt j$, and negative moments $m^{2a}\Gamma(j-a)/\Gamma(j)$ of any fixed order $a<j$. The event $\tau<T_j/2$ has exponentially small probability by its Laplace transform. Use Cauchy-Schwarz and fixed higher negative moments there, the small-time Gaussian bounds above by domination, and boundedness of $S_t p$. On the complement, use the time derivative of $D_t$ and of $t^{-3/2}$ together with the standard deviation. This proves (5).

Absorb the positive scalar $m^{-2j}$ into each $h_j$, writing $v=\sum L_j\Gamma^*h_j$. Put $a_j=\int_{\partial B} H_A h_j\,dS$. If the aperture is at most $\alpha<\pi$, then after rotating the common sector to the real axis,
\[
      \int H_A |h_j|\,dS\le \sec(\alpha/2)\Re a_j .
\]
This controls the $L^1$ norms since $\inf_{\Gamma_B}H_A>0$. Let $T=n/m^2$, $W=\sum a_j D_{T_j}$, and $A_l=\sum_{2^lT\le T_j<2^{l+1}T} |a_j|T_j^{-3/4}$. By the exact Gaussian Gram
\[
 \|W\|_2^2=(4\pi)^{-3/2}
                  \sum_{i,j}\overline{a_i}a_j(T_i+T_j)^{-3/2},
 \qquad \left(\sum_l A_l^2\right)^{1/2}\le C_\alpha\|W\|_2 .
\]
For the last assertion use $\Re W\ge\cos(\alpha/2)\sum |a_j|D_{T_j}$ and the same-block terms. Hence (5), the triangle inequality and dyadic Cauchy-Schwarz give
\[
 \begin{split}
  \|Uv-k^{-1}e^{-ikr}W\|_2&\le C_\alpha T^{-1/4}\|W\|_2,\\
  \langle v,p\rangle&= C_p(4\pi)^{-3/2}
                           \sum_j\overline{a_j}T_j^{-3/2}
                       +O_\alpha(T^{-5/4}\|W\|_2).
 \end{split}                                                       \tag{6}
\]
All constants are independent of the number of active scales. In particular the endpoint comparison in the denominator is uniform, even for very widely separated indices.

For aperture $\le\pi/2$, the pairwise real parts $\Re(\overline{a_i}a_j)$ are nonnegative. Using $T_i+T_j\le 2T_iT_j/T$ gives
\[
       \left|\sum_j a_j T_j^{-3/2}\right|^2
             \le (2/T)^{3/2}(4\pi)^{3/2}\|W\|_2^2 .
\]
For the wider aperture use the same estimate with $|a_j|$, and the earlier real-part comparison. In (6) this proves the upper limit in (1) with the claimed constants. A single order $j=n$ and any fixed nonzero nonnegative density saturate the Gaussian comparison exactly. Equations (5)–(6) then give (1), including when $C_p=0$.

## 3. A uniform bound with arbitrary positive masses

Choose a fixed smooth nonnegative compactly supported function $\psi$ in $G$ positive on a neighborhood of $\partial B$. For all $y\in\partial B$, $t\ge0$ one has
\[
      |S_t p(y)|\le C(1+t)^{-3/2}\le C' S_t\psi(y).
\]
For large $t$ this follows from (2) and the local heat estimate. On the remaining compact set it follows by heat positivity in the connected exterior and continuity at zero on the wall. Integrating against any collection of positive time kernels and wall densities in the specified common sector gives
\[
   |\langle v,p\rangle|\le C'\sec(\alpha/2)|\langle v,\psi\rangle|
          \le C'\sec(\alpha/2){\cal N}(v)\|\nabla(e^{-ikr}\psi)\|_2.
\]
The gamma weights include all positive masses and all positive powers, independently in each summand. The bound also holds directly on finite positive mixtures of heat times.

The mechanism is insensitive to high time-order positive averaging. It cannot separate the pure input using only this cone. For example a smooth mixed Herglotz addition admits the same calculation, replacing $p$ in $C_p$ by that full illumination; the common free heat eigenvalue and boundedness remain unchanged. In particular R998 is not ruled out by the cone calculation. N231's unboundedness alternatives, when applicable, require genuine cancellations or observations beyond this sector.