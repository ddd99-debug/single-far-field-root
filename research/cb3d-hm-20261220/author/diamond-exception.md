# Closing the exceptional levels in the finite angular representation

HM author theorem. This continues diamond.md, removing its residual condition at a centrifugal resonance. The bounded tangent test comes from the different-degree angular investigation in the HM coverage notes. The projection here, which uses the actual zero set of the first angular coefficient, avoids any hypothesis on a gauged scalar potential.

**Result.** In diamond.md the rank bound for solutions of common reflection parity holds **for all $k>0$ and all radii**, with arbitrary finite $b$ in (D1). No sign condition or symmetry of the individual radial profiles is required. In particular every $J$-symmetric physical first pressure test in that class fails. Without common parity the same follows if every real member of the leading span has a zero on the circle.

## 1. Which angular modes can see an exceptional pair

Assume two independent solutions. By the reductions of diamond.md we can take
$$
 m=m_1<l=m_2,\qquad A_1=A_2=A,\qquad PA=0 .
$$
Thus $A$ is a nontrivial real sinusoid of integer order $j_0>0$ with $2j_0$ simple zeros. All the estimates through (D7) hold along the following alternative sequence. In diamond-weight.md take $n=4j+1/2$. The large-moment and upper estimates apply without any change besides rounding, on a subsequence. The lower estimate on $Z_H$ persists by the multiplier bound $2|\sin(\pi(n+i\tau)/2)|$ as in diamond-angles.md. We will not need the original estimate on $Y_H$.

Put $X=AZ$, $B=AY$ in (D7). For each fixed finite set of angular modes one has
$$
        -P\mathcal I_m\mathcal I_l X
               =\kappa r B+E,\qquad
        \kappa=\frac{2 k^2 c}{(m+1)(l+1)}>0,\qquad
        \|E/r\|_n=o(N) .
 \tag{E1}
$$
Indeed $\mathcal I_m-\mathcal I_l=(l-m)\mathcal I_m\mathcal I_l$ by integration, and $C_*=-k^2 c(l-m)A^2/((m+1)(l+1))$. Dividing by $A$ loses one fixed angular derivative on the error but is legitimate. The exact expression in (D7) shows the error vanishes at each zero of $A$. Its $e/r$ estimate holds with one angular derivative because the strip bounds with exponential Fourier tail in (D6) absorb every fixed angular power and the real negative-side factors and remainders are smooth with their differentiated Taylor bounds. Thus the quotient is bounded in sup by a constant times the two sup norms before division. This gives (E1).

For a sufficiently large fixed integer $J$ the projection $\Pi$ onto $j_0\le |j'|\le J$ is injective on $A$ times the leading span in (D1). Indeed vanishing of all coefficients of order at least $j_0$ would make the product a trigonometric polynomial of degree strictly less than $j_0$ vanishing at $2j_0$ distinct points. Multiplication by a power of the circle variable proves this polynomial zero. The leading span is finite dimensional, so a sufficiently large finite list achieves injectivity. Consequently
$$
                    \|\Pi X\|_n\ge c_1 N .
 \tag{E2}
$$
Here $X=A D^0 Z_H+O(r)(|H(ir)|+|H(-ir)|)$ in angular norm. We take the finite set in (E1) to be precisely this list. From now on letters $X,B,E$ denote these projections. The operator $-P$ on them is nonnegative, including the zero eigenvalues at $j_0$. Keeping these zero eigenvalues is important.

## 2. Two weights for one identity

Use $L^2_\nu=L^2((0,\infty),r^{-2\nu}dr/r)$ and $\partial=r\partial_r$. Set $\nu=n+1/2$. Cut off $X,B$ by the same smooth function of $r/R$, one up to $1/2$ and zero from $3/4$ on.
The norm in (E2) is preserved up to $o(N)$. Define $E$ by (E1) on the whole positive axis using the cutoffs on $X,B$ alone. The weight $n$ bound on $E/r$ persists. On $r\ge R/2$ all inputs and their $\mathcal I$ integrals in (E1) are bounded unconditionally and cost $O((2/R)^{n+1})=o(N)$ there after division by $r$. On the other part the integrals use only smaller radii. All terms in (E1) also belong to $L^2_\nu$.

On the $n$ line put $F(z)=1-\cot(\pi z/4)$, and denote Mellin transforms by hats with line marked by subscript. We have
$$
       \|\widehat B_n-F(n+i\tau)\widehat X_n\|_{L^2(d\tau)}=o(N).
 \tag{E3}
$$
Indeed apply §3 of diamond-weight.md to the full holomorphic scalar $-h=\sum D_j(t,\phi)H_j(t)$, multiplied by $A$ and projected, on the three rays. The homogeneous triple has multipliers $2\sin(\pi z/2)$ and $2\sin(\pi z/2)-2-2\cos(\pi z/2)$ for $X,B$, respectively. Their ratio equals $F$. The omitted endpoint errors have norm $O(R^{-n})$, $F$ is bounded on this line, and the cutoff changes the norms by $o(N)$.

Take the bounded multiplier
$$
                         M(z)=\tan(z-\nu).
$$
It is holomorphic and uniformly bounded on the strip $n\le\Re z\le\nu$. For the cutoff $X$ the test $M(\partial)X$ is the same function in both weights, with the multiplier on their respective lines. Indeed the inverse Mellin integral may be shifted within this strip, since the transform of $X$ is rapidly decreasing in imaginary part there by smooth cutoff and flatness for each fixed $n$. In particular $\|M(\partial)X\|_{L^2_n}=O(N)$.

Pair (E1) with this test in weight $\nu$ and take real parts. By Plancherel the left side is nonpositive. In fact $M(\nu+i\tau)=i\tanh\tau$ and
$$
        \Re\frac{-i\tanh\tau}{(\nu+i\tau+m)(\nu+i\tau+l)}
       =\frac{-(2\nu+m+l)\tau\tanh\tau}
                    {|(\nu+i\tau+m)(\nu+i\tau+l)|^2}\le0.
$$
The right side becomes the real pairing of $\kappa B+E/r$ with the same test in weight $n$. By (E3) it is at least $c_2\kappa\|X\|_n^2-o(N^2)$. To check this sign put $x=\pi\tau/2$. Then $\Re(F\bar M)$ on the $n$ line equals
$$
 \frac{\sin 1\,(\sqrt2-\cosh x)+\sinh x\sinh(2\tau)}
      {(\cosh x-1/\sqrt2)(\cosh(2\tau)+\cos 1)} .
$$
The numerator is bounded below by
$$
 \sin 1\,(\sqrt2-1)+(\cosh x-1)(\cosh x+1-\sin 1)>0
$$
and the ratio tends to one at both ends. The strict lower bound and (E2) contradict the nonpositive left side. This proves the result including the formerly undecided exceptional profiles.
