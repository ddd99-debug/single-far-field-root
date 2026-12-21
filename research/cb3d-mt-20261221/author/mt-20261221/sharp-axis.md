# Solving on the actual line where the plane derivative changes sign

In this chapter all lengths are scaled, with small wave number $\delta>0$. We write $X=(a,u,s)$, $Y=(u,s)$ and
$$
  T_2=au,\qquad T_3=-a^3-u^3+3au^2+3a^2u,\qquad
  T_3^o=-a^3+3au^2 .
$$
For the half-space $a>0$ use the **real** Poisson integral
$$
    \mathscr P_\delta g(a,Y)=
      \int_{\mathbb R^2}
      \frac{a(\cos(\delta R)+\delta R\sin(\delta R))}{2\pi R^3}
                     g(y)\,dy,\qquad R^2=a^2+|Y-y|^2.               \tag{E20}
$$
It solves Helmholtz and has boundary value $g$. The assertions follow by differentiating the real free fundamental solution and by the approximate identity at $\delta=0$, the extra kernel bounded on fixed sets by $C\delta^2 a/R$. For smooth compact data this is smooth to the wall. For instance on bounded sets the supremum is bounded by $C\|g\|_\infty$ for a fixed support box; lift the trace and use local equation estimates on smaller boxes. This also bounds each prescribed finite derivative norm by a fixed larger norm of the data. Its normal derivative at a point where $g$ vanishes to order at least three is
$$
  \int K_\delta(Y-y)g(y)\,dy,\qquad
  K_\delta(v,z)=\frac{\cos(\delta\sqrt{v^2+z^2})
           +\delta\sqrt{v^2+z^2}\sin(\delta\sqrt{v^2+z^2})}
                    {2\pi(v^2+z^2)^{3/2}},                       \tag{E21}
$$
by dominated convergence for the difference quotient. No hypersingular integral at a general nonzero trace will be used without subtraction.

## 1. Input and scope

Fix an even smooth cutoff $\psi$ with $0\le\psi\le1$, equal to one for $|u|\le1$ and zero for $|u|\ge2$. We will choose a fixed large $L$ below. Take a smooth cutoff $\chi(s)$ between zero and one, equal to one on $|s|\le L$ and zero for $|s|\ge2L$. Fix also $0\le\theta(u,s)\le1$ supported in $|u|,|s|<1/2$ and identically one for $|u|,|s|<1/4$. Other cutoffs below can all be taken even, using fixed smooth profiles with rescaled arguments for the large intervals.

Take a smooth real Helmholtz solution $B$ on a box containing $0\le a\le 2,\ |u|\le 5,\ |s|\le4L$, zero on the planar bottom. Assume
$$
       \|B-T_2-\delta T_3^o\|_{C^{m+3}}\le C_0\delta^2,\qquad m=20 .       \tag{E22}
$$
Here and below constants may depend on $L,C_0$. In applications we have the same bounds at every fixed order. Take another smooth real solution $V$ on this closed half-box with
$$
  \partial_a^i\partial_u^j V(0,0,s)=0\quad (i+j\le2).
$$
Assume $\|V\|_\infty\le A$ on the half-box and that the trace $v_0=V(0,\cdot)$ has $C^{m+4}$ bound $C_1 A$ on the part of the box separated from the smaller central region $\{|u|,|s|<1/8\}$. No high derivative bound near $P$ in terms of $A$ is assumed.

There exist smooth $w,b$ supported respectively on $|s|<4L$ and $|s|<L$, $w=0$ for $|s|\le3$, with
$$
             \|w\|_{H^m}+\|b\|_{H^{m-3}}\le C(\delta^2+A),           \tag{E23}
$$
whenever $\delta,A$ are sufficiently small. Put $v=u-w(s)$ and
$$
 \begin{split}
        g(u,s)&=\psi(v)\big(-\delta\chi(s)v^3+v^4 b(s)\big)
                              +\theta(u,s)v_0(u,s),\\
        F&=B+\mathscr P_\delta g .
 \end{split}                                                       \tag{E24}
$$
The equations to be solved are
$$
                    F_a(0,w(s),s)=0\qquad (|s|\le 2L).             \tag{E25}
$$
These are equations for the pressure on the **reference plane**. On that plane $F=g$, which need not be zero. Smooth dependence in the fixed-order data used below in particular gives continuity of the selected solutions in (E23). If the data converge in every smooth norm on the indicated compact sets, the selected solutions converge in every fixed smooth norm as well.

## 2. The inverse to first order

The translation-invariant operator for the fourth power term at $\delta=0,w=0$ is convolution on the $s$ line by
$$
             K(z)=\int v^4\psi(v) K_0(v,z)\,dv .
$$
This integrable function has symbol $p(\xi)$ satisfying
$$
      c\langle\xi\rangle^{-3}\le p(\xi)\le C\langle\xi\rangle^{-3},
             \qquad |p'(\xi)|\le C\langle\xi\rangle^{-4}.           \tag{E26}
$$
Use the Gamma integral for $(v^2+z^2)^{-3/2}$ and the Fourier transform of a Gaussian to obtain, up to a positive factor,
$$
        \int_0^\infty e^{-\xi^2/(4t)}
              \int_{\mathbb R} v^4\psi(v)e^{-tv^2}\,dv\,dt .
$$
The inner integral is comparable to $(1+t)^{-5/2}$. Integration on $t\ge1+\xi^2$ proves the lower bound; substitution on the remaining part gives the upper bound. Differentiation for $|\xi|\ge1$ gives the extra decay. At bounded frequencies use $zK(z)\in L^1$.

Use a circle of period $16L$ with representatives $-8L\le s<8L$ and unnormalized Lebesgue measure. Let $S$ denote convolution by the periodization of $K$, so its multipliers are $p(\xi)$ on the frequency lattice. It is uniformly bounded invertible from $H^{m-3}$ to $H^m$ by (E26). Use the ordinary derivative norms or their equivalent Fourier norms. Choose $\gamma(s)$ equal to one for $|s|\le3$, zero for $|s|\ge4$. Choose $\chi_1$ equal to one for $|s|\le L/2$, supported on $|s|<L$. Let $\tau$ equal one on $|s|\le 3L$, supported on $|s|<4L$. Set for a single unknown $y\in H^m$,
$$
                  w=\tau(1-\gamma)y,\qquad
                  b=\chi_1 S^{-1}(\gamma y).                       \tag{E27}
$$
Let $\zeta$ equal one on $|s|\le 2L$ and be supported in $|s|<3L$. Solve on the circle
$$
         \mathscr E(y)=y+\zeta(s)\{ F_a(0,w(s),s)-y\}=0.           \tag{E28}
$$
The physical fields in (E28) are evaluated only on that support; the physical integrals still use the line and the compactly supported representatives.

At $\delta=0,A=0,B=au,y=0$, the derivative is the identity plus an error of operator norm $O(1/L)$ on $H^m$. Indeed $w+S S^{-1}(\gamma y)=y$ where $\zeta\ne0$. Put $\omega=2\pi/(16L)$. For $B_1=S^{-1}(\gamma y)$,
$$
 \|(e^{i\omega s}-1)B_1\|_{H^{m-3}}\le C L^{-1}\|y\|_{H^m}.
$$
To verify this, commute the factor past $S^{-1}$. The difference of the reciprocal symbols at neighboring frequencies is bounded by $C\omega\langle\xi\rangle^2$ by (E26). On the support of $\gamma$ the factor and all its required derivatives are $O(\omega)$. Since the factor is bounded away from zero at $|s|\ge L/2$, the loss on multiplying $B_1$ by $\chi_1$ is $O(1/L)$ in operator norm. Finally the periodic images of $K$ omitted for the integral against $b$ on $|s|\le3L$ cost $O(L^{-2})$ there in $H^m$. Indeed their kernels and all fixed derivatives are bounded by $C_j L^{-3}$ in sum on these separated intervals by (E21), with an $O(L)$ factor between the two $L^2$ norms. The cutoffs are uniformly bounded multipliers on these integer Sobolev spaces. Fix $L$ so the total linear error is less than $1/8$.

## 3. The moving-axis estimate without derivative loss

We give the nonlinear mapping details because a bound on arbitrary gradients of an extension of the datum on the plane would lose derivatives here. Let $p_0=3$ or $4$, and let $f$ denote the corresponding coefficient $-\delta\chi$ or $b$ on the circle. The contribution to (E21) on the support of $\zeta$ can be written
$$
 \int\int \sigma(z)\,v^{p_0}\psi(v)
        K_\delta\big(v-w(s)+w(s-z),z\big) f(s-z)\,dv\,dz,         \tag{E29}
$$
with $\sigma$ supported inside $|z|<8L$ and equal to one on $|z|\le5L$. This expression on the circle uses the physical integral on $|s|\le3L$, since the supports of $f$ there give no images. Indeed the smallest distance to a nontrivial image is at least $11L$. It is analytic for $w$ in a small ball of $H^m$ as a function with values in the bounded operators $H^{m-p_0+1}\to H^m$. This assertion uses analytic dependence on $w$ in (E29), not on $s$.

To prove it, expand in $w(s)-w(s-z)$. The order $j$ kernel is
$$
           K_j(v,z)=\sigma(z)v^{p_0}\psi(v)
                     (-1)^j\partial_v^j K_\delta(v,z)/j!.
$$
For any fixed $l\ge0$ and $d=(v^2+z^2)^{1/2}>0$ in the supporting box,
$$
             |\partial_z^l K_j(v,z)|
                \le C_l^{\,j+1} d^{p_0-3-j-l}.
$$
Indeed on a sufficiently small fixed relative complex polydisk the squared distance is separated from zero and the real kernel formula is holomorphic with bound $C d^{-3}$. Cauchy and the fixed cutoffs give the estimates, also with an extra factor $O(\delta^2)$ for the change from $K_0$ in the meaning of (E21). For small Lipschitz norm of $w$ the Taylor expansion converges under the integral since the $j$ differences compensate $d^{-j}$. We show convergence in operator norm as well.

For $j$ functions $w_i$ use frequencies $\xi_i$ and let $\eta$ be the frequency of $f$. Omitting harmless fixed period factors the multiplier is
$$
 \int\int K_j(v,z)e^{-i\eta z}\prod_{i=1}^j(1-e^{-i\xi_i z})\,dv\,dz .
$$
If $\sum_i|\xi_i|\le|\eta|/2$, use
$1-e^{-i\xi z}=i\xi z\int_0^1 e^{-it\xi z}dt$. The remaining phase has frequency of magnitude at least $|\eta|/2$. On each dyadic annulus $d\asymp h$ the $L^1$ bound for $K_j z^j$ with a smooth annular cutoff is $C^{j+1}h^{p_0-1}$. Each of up to five $z$ derivatives gives an extra $h^{-1}$ with polynomial factors in $j$ absorbed into $C^{j+1}$. Integration by parts up to five times and dyadic summation bound the multiplier by
$$
               C^{j+1}\langle\eta\rangle^{1-p_0}
                                      \prod_i|\xi_i| .
$$
This also handles $j=0$. Weight the output by $\langle\eta+\sum\xi_i\rangle^m$ and use the Fourier $\ell^2$ norm with $m-p_0+1$ derivatives on $f$, and $\ell^1$ with one derivative on each $w_i$. Convolution and Cauchy–Schwarz give the assertion on this frequency region.

Otherwise $j\ge1$ and some $|\xi_i|$ is maximal among these $j$ frequencies, at least $|\eta|/(2j)$. Use the bound two for this one difference and $|\xi_k z|$ for the others. The integrable majorant on each annulus now costs $C^{j+1}h^{p_0-2}$. After summation the output weight is at most $(1+3j)^m\langle\xi_i\rangle^m$ times a fixed constant. Put the full $\ell^2$ weight on this $w_i$ and the remaining factors, including $f$, in $\ell^1$. Summing over the possible maxima still costs only $C_m^{j+1}$. These estimates of absolute convolutions prove norm convergence and the same operator estimates with an $O(\delta^2)$ loss for the kernel change. In particular one has a continuous derivative and the small perturbation of the derivative needed for (E28).

## 4. The remaining terms and smoothness

The term from $B$ in (E28) is
$$
         w+3\delta w^2+O(\delta^2)
$$
in $H^m$ on the cutoff interval, with the same bound for the derivative of the error, by (E22), the chain rule and the algebra property of $H^m$. The cubic term in (E29) is zero at $w=0$ by oddness, even for nonzero $\delta$.

The contribution of $\theta v_0$ on the axis is smooth with $H^m$ size at most $C A$, and its dependence on $y$ costs at most $C A$ in first derivative. Near $|s|<1/8$ use $w=0$ and subtract $V$ from $\mathscr P_\delta(\theta v_0)$. The difference has zero plane trace there and in a fixed larger box, so it extends oddly as a homogeneous solution. Its supremum is bounded by $C A$, and interior estimates bound every required derivative on a smaller box. The subtracted $V_a(0,0,s)$ is zero. For clarity, throughout the fixed transition away from the center one can use the odd extension on $|s|<3/16$ and the fixed-order bound on $v_0$ on the part $|s|>1/8$, with local boundary estimates on separated boxes. For example a $C^{m+4}$ bound on the trace controls $m+1$ derivatives there by lifting in $H^{m+4}$ and using integer Sobolev embedding; on a fixed overlapping middle interval within $|s|<1/4$ the odd extension and the zero axis derivative suffice. Whenever $w$ can be nonzero, $|s|>3$ and the actual integral is separated from the support of $\theta v_0$. Thus its composition with $w$ is a bounded smooth map in the small Sobolev ball. These arguments also give corresponding bounds with a fixed finite number of extra derivatives whenever needed and available.

Consequently on a small fixed ball the derivative of (E28) differs from identity by less than $1/2$, after reducing the parameters. Its value at zero has size at most $C(\delta^2+A)$. The iteration $y\mapsto y-\mathscr E(y)$ on the ball of twice this bound supplies a solution and (E23), with continuous dependence. We record why this solution is smooth for smooth inputs, even if the smallness was only imposed at one Sobolev order. Translate all the fixed coefficient functions of $s$, cutoffs and data by a common small amount on the circle. In particular when the high term is regarded as the given smooth plane function $\partial_a\mathscr P_\delta(\theta v_0)(0,u,s)$ evaluated at $u=w(s)$, translate that entire given function in $s$. Extend the coefficients smoothly off the relevant cutoff intervals before doing this. Formula (E29), $S$ and $S^{-1}$ commute with translations in the corresponding variables. The translated equation depends smoothly on the translation parameter in the same Banach spaces, by the estimates just proved and ordinary composition with the given smooth coefficients. Its derivative in the unknown is invertible at the solution. By the implicit function theorem and local uniqueness the translated solution is the translate of $y$, and is smooth in the translation parameter in $H^m$. Thus $y$ has every distributional derivative in $H^m$. The same argument with converging smooth data and implicit differentiation proves the last continuity assertion in §1. This completes the axis solve.

