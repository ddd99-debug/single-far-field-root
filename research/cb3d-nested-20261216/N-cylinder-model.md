# N412. A common analytic motion reaching arbitrarily many prescribed phase lattices

This is a countertest to the martingale-only strategy for N410. It does not come from two scatterers. It shows that even an arbitrary finite collection of initially distinct phase offsets modulo $2\pi i$ may all become exponentially accurate on the same lattice at a common stop with probability independent of the number of offsets. The real motions stay in a fixed linear strip. One may work on a single disk by uniformizing the surface. This is compatible with the logarithm entropy, not a way of predicting the ending logarithm.

For any $M$ choose distinct real $b_1,\ldots,b_M$ in $[1/10,1/3]$. More generally take complex offsets in a fixed compact set with distinct exponentials and avoid the critical values below. Write $c_j=\sinh(b_j/2)$. On the covering of the punctured plane
\[
                   \mathbb C\setminus(\{0\}\cup\{\pm i/c_j:1\le j\le M\})
\]
obtained by continuing the inverse branches, set
\[
                   \sinh(W_j/2)=c_j T,\qquad W_j(1)=b_j.            \tag{1}
\]
Take the universal covering if desired. The square root of $1+c_j^2 T^2$ and the logarithm of $c_j T+\sqrt{1+c_j^2T^2}$ give the continuation on it, since the latter sum cannot vanish. Start ordinary planar Brownian motion in $T$ at 1 and run it to $|T|=e^{-\gamma n}$ or $e^{d n}$, for fixed $d,\gamma>0$. Points are polar, and the finite stopped path almost surely avoids the deleted points, so the actual lift persists until this stop. Each $W_j$ and each difference is a conformal local martingale with the same filtration. The bounds
\[
                |\Re W_j|\le 2d n+O(1)
\]
follow everywhere by $|\sinh(x+iy)|^2=\sinh^2 x+\sin^2 y$. The inner circle is reached with probability $d/(d+\gamma)$ by the harmonic log. On it simultaneously
\[
       \operatorname{dist}(W_j,2\pi i\mathbb Z)
                         \le C e^{-\gamma n}.
\]
In particular all pair differences have the same exponential accuracy, with no choice of future labels. One can append $W_0=0$ as a reference, or subtract a fixed tag from all. For any fixed $M$, by the ordinary strip estimate on each marginal, all imaginary moduli can be kept below $K_M n$ up to the common stop with a loss arbitrarily small for large $K_M$. The resulting positive probability lower bound may be chosen independent of $M$. The initial offsets may also be $n$-dependent with logarithmic separation $-o(n)$ in the phase and bounded real parts, provided the indicated inverse derivatives are defined. General lattice translates for the individual variables are obtained by subtracting them before (1).

This example does not depend on analytic branching in the *input* projection: for each fixed $n,M$ lift to the universal disk of the punctured plane and use the common covering parameter as input, with the Brownian clock changed conformally. Equivalently uniformize over the punctured annulus enlarged a little on both sides. It does use very different projected clocks and changing logarithm determinations. Replacing the actual analytic lift by an assumption of synchronously driven Brownian motions with a common fixed complex velocity would lose these possibilities.

The model implements the difficult phase event with arbitrary multiplicity and fixed strip slack. It does **not** enforce the two physical zero identities even for one low edge, the pressure expansion and depth constraints, or the opposite signed comparison on a preceding macroscopic arc. Thus this countertest rules out a proof that relies only on the common analytic law, linear modulus allowances, initial nonlattice phases and the final phase accuracy.
