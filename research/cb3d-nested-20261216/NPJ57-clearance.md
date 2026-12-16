# NPJ57-2. Exponential savings across the actual clearance, retaining linearly many logarithmic-scale spatial derivatives

Let $V$ be any outgoing Helmholtz solution on $G_A$ with smooth boundary trace $h$ and far amplitude $z=P_A h$. For $0<\lambda<1$ let $n>1$ be given by
\[
                     2n\log n=\log(1/\lambda).
\]
Constants throughout may depend on the fixed legal pair and $k$. There are $c,\gamma>0$ such that for large $n$ and every polynomial $P$ of degree at most $m\le \gamma n/\log n$ with coefficient sum at most $10^{m+1}$,
\[
 \boxed{\sqrt\lambda\,\|P(-i\partial_d/k)V\|_{L^2(\partial B)}
        \le e^{-c n}\big(\|z\|^2+\lambda\|h\|^2\big)^{1/2}.}         \tag{1}
\]
All operators are applied to actual outgoing solutions, with no assumption of inward continuation of arbitrary data from $B$. In particular the following holds uniformly on the **entire** shell space of NPJ57-1:
\[
\begin{split}
 G_B^\lambda(u)-G_A^\lambda(u)
   &= \|Z_B^\lambda-Z_A^\lambda\|^2
       +\lambda(\|H_B^\lambda\|^2+\|H_A^\lambda\|^2)+\mathcal R,\\
 |\mathcal R|&\le 2e^{-cn}\sqrt{G_B^\lambda(u)G_A^\lambda(u)},\\
 G_A^\lambda(u)&\le(1+e^{-cn})G_B^{\lambda e^{cn}}(u).            \tag{2}
\end{split}
\]
The first estimate follows by (1) with constant polynomial in the mixed term of NPJ57-1. For the last apply the same estimate to transport any inner test to $B$, using the identical pressure functional and identical far amplitude. The constants can be reduced. The remainder is relative and does not claim a positive difference on modes of bounded cost.

## Proof of (1)

Choose a fixed large sphere $R_1$ enclosing both bodies with margin. The bound for $V$ on any fixed compact subset of $G_A$ is $C\|h\|$, by the exterior solution kernel. On a still farther fixed annular band the outgoing expansion in spherical harmonics gives
\[
          \sup |V|\le C e^{-c_0 L}\|h\|
                   +C e^{L\log(L+1)+C L}\|z\|,\qquad L\ge1.       \tag{3}
\]
For degrees through $L$ use the far coefficient and the radial multiplier $k i^{\ell+1}h_\ell^{(1)}(kR)$ in the expansion. For higher degrees use the field on the first sphere and the geometric decay of the ratio of the two radial multipliers. The spherical harmonic addition formula supplies at most polynomial factors. For completeness, on every compact positive interval of arguments $t$ one has
$|h_\ell^{(1)}(t)|=(1+o(1))(2\ell-1)!!/t^{\ell+1}$ uniformly. Indeed in the finite exponential formula
\[
 h_\ell^{(1)}(t)=(-i)^{\ell+1}\frac{e^{it}}{t}
       \sum_{j=0}^{\ell}\frac{i^j(\ell+j)!}{2^j j!(\ell-j)!t^j},
\]
the ratios to the last term for $j=\ell-h'$ are
$(-it)^{h'}/h'!$ times $\prod_{r=0}^{h'-1}2(\ell-r)/(2\ell-r)$, summing uniformly to $e^{-it}+o(1)$. This proves all the radial bounds used in (3).

By connectedness of $G_A$ and compactness of the full wall of $B$ away from $A$, a finite collection of interior ball chains joins that band to a neighborhood of $\partial B$. On the enlarged balls the a priori bound $C\|h\|$ holds. Quantitative propagation of smallness along the chains gives, for constants $\theta\in(0,1)$ and $C$,
\[
 \sup_{\mathrm{neigh}(\partial B)}|V|
 \le C\|h\|^{1-\theta}
     \left(e^{-c_0L}\|h\|+ e^{L\log(L+1)+C L}\|z\|\right)^\theta .
\]
For this familiar three-ball step one may use $e^{kt'}V(X)$ harmonic in four real variables $(X,t')$. Its normalized ball $L^2$ means squared are sums of nonnegative constants times even powers of radius by homogeneous harmonic expansion. Logarithmic convexity followed by the interior supremum bound gives the one-step interpolation estimate and hence the finite-chain estimate. The exponents need not be uniform among geometries.

Normalize the right-hand norm of (1) to one. Then $\|h\|\le\lambda^{-1/2}$ and $\|z\|\le1$. With $L=\lfloor n/2\rfloor$, both terms in (3) after multiplication by $\sqrt\lambda$ are exponentially small in $n$. The chain estimate gives $\sqrt\lambda\sup_{\mathrm{neigh}(\partial B)}|V|\le e^{-c_1 n}$. On smaller balls the harmonic derivative estimates from the Poisson kernel cost at most $C^{j+1}j!$ at order $j$. Therefore the sum of the costs of the indicated derivatives in $P(-i\partial_d/k)$ is at most $\exp(m\log(m+1)+C'(m+1))$. Take a sufficiently small $\gamma>0$ and absorb it into the exponential saving. This proves (1).