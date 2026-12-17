# C. Testing the pressure order against the real operator

Research calculations, not independently reviewed. Throughout, the physical phase is changed by a single common scalar at the two walls. All test identities are for the whole wall, including surface weight. They use the conclusions of A and B under a hypothetical match.

## Pointwise and integral tests

Write $q=h+ig$ after rotation. Then $Ch=g,\ Cg=-h$, and
\[
 hLg-gLh=-hKh-gKg .
\]
On the shorter wall $h>0$ and $m=g/h$ is smooth and strictly monotone with nonzero derivative away from the poles. Thus
\[
 [C,m]h=-(1+m^2)h,\qquad
 [X,m](bh)-a m'h=-Kh-mK(mh).
\]
In particular $h(s)g(t)-g(s)h(t)$ has the strict sign of $m'$ whenever $s<t$ along the material tangent. On the other wall the undivided formula still holds. No relation identifies the short wall with the negative sign of W.

Multiplying the undivided formula by b, integrating and using symmetry of X removes both X terms. We obtain
\[
 \int abW=k\int b|q|^2+\int \{bh R(bh)+bg R(bg)\}.
\]
The last two terms together are the outgoing power of the solution with trace $bq$, since R is symmetric and the imaginary flux for complex data is the sum of the two real quadratic forms. The solution is $(\partial_z-ik)U$ up to the same scalar phase. The power therefore equals $k^3\int(1-\mu)^2|f|^2$ in the notation of P2. This is exactly P2's axial flux. Subtraction across the walls adds no incident information since f agrees and the pressure momentum $\int b|q|^2$ agrees by the shell Green pairing of u with $\partial_z\bar u$.

For a smooth real weight j, the uncancelled X contribution has an antisymmetrized two-point factor
\[
 \tfrac12\{j(s)b(t)-j(t)b(s)\}
  \{h(s)g(t)-g(s)h(t)\}.
\]
This multiplies the real symmetric Schwartz kernel of X. One can read this as distributional pairing on the two full surfaces using axial scalar factors, or first use smooth finite-rank symmetric regularizations converging on smooth tests. For $j=b\psi$ the first brace reduces to $b(s)b(t)(\psi(s)-\psi(t))$. Even if the second brace is ordered, neither the first factor with the normals nor the real kernel has a supplied global orientation. This identifies the missing sign in an attempted nonconstant-weight argument and makes no claim that no useful choice of j exists.

## Positive form and invariant additions

With $Q=h\otimes h+g\otimes g$ using the real surface inner product,
\[
 C Q+Q C^*=0
\]
on smooth tests by the two pressure equations. Thus replacing $P$ by $P+cQ$ for arbitrary $c>0$ preserves strict positivity, smoothness of the kernel and the skew identity. This works with the same coefficient on both walls and in joint form for the columns $(h_A,h_B)$ and $(g_A,g_B)$ on the direct sum. Adding these terms need not preserve the independently defined physical relation $KP=R$. The skew identity alone cannot fix the weight of the physical column.

There is an elementary abstract test of the latter shortcut. On two abstract wall spaces with coordinate $x\in[-1,1]$ and uniform measure choose the pairs $(1,\sqrt3 x)$ and $(1,-\sqrt3 x)$. Give each two-dimensional span the indicated quarter-turn C and set C to zero on its orthogonal complement. Choose P diagonal on the Legendre basis with the same positive coefficient at orders zero and one, and coefficients $e^{-j^2}$ at higher orders. Its smoothness follows from polynomial derivative bounds of fixed order on the interval and the fast decay. Then P is strictly positive and $CP+PC^*=0$. Both realizations have the same J on their shared abstract two-dimensional input, full zero residual, and opposite ordering with positive real parts. These are abstract operators, not real exterior maps. They do not satisfy the whole family of geometric hypotheses. The test concerns only an argument based on those algebraic properties.

## Physical check on single-wall exclusions

For a ball of radius R let $x=kR$ and $t=\cos\theta$ in polar coordinates about d. For $x>0$ small the actual pressure has the uniform expansion
\[
 R e^{ix}q(t)=1+3ix t+O_{C^1[-1,1]}(x^2).
\]
Indeed the $\ell$-th Legendre coefficient of $Rq$ is
$-i(2\ell+1)i^\ell/(x h_\ell^{(1)}(x))$ by the incoming plane expansion, the zero Dirichlet trace and the spherical Bessel Wronskian. Use $h_0=-ie^{ix}/x$, $h_1=-(x+i)e^{ix}/x^2$. For $\ell\ge2$ the largest inverse power in the finite outgoing expansion
\[
 h_\ell^{(1)}(x)=(-i)^{\ell+1}\frac{e^{ix}}x
 \sum_{j=0}^{\ell}\frac{i^j(\ell+j)!}{j!(\ell-j)!(2x)^j}
\]
dominates uniformly: the magnitude ratio of the term $j-1$ to j is $2xj/((\ell+j)(\ell-j+1))\le x$. Thus the absolute reciprocal of $x h_\ell^{(1)}$ is at most $2x^\ell/(2\ell-1)!!$ for sufficiently small x. The derivative bound $\|P_\ell'\|_\infty\le\ell^2$ from Markov's inequality suffices to sum the tail. In particular a common rotation gives positive real part on this full wall, aperture below $\pi$ and $W>0$ on its open generating arc since $dt/ds=a/R>0$. This test invalidates an exclusion of all short apertures in pure scattering. It does not settle a possible exclusion of the reverse sign.
