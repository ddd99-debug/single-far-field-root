# NLF55-1. Mixed moment bounds uniformly beyond the diagonal

Use the complete reduced finite expanding correspondence of NOP54-1, disk chart of N287, N444, and the ordinary mark $b$ on $M$. We need NOP54-2's polynomial reciprocity and NOP54-4's compact contour. The torus marginal has finite total mass and the first argument there is the ordinary angle $\xi$ with marginal bounded by $d\,d\ell$. In particular no assumption is made on the number of extra ties or on through continuation. Put
\[
       I_{j,n}=\int_M \xi^j b^{-n}\,d\ell,\qquad n\ge1 .
\]
All these fixed-order integrals are absolutely convergent by N444.

For each $j\ge1$ we have
\[
                 |I_{j,n}|\le C(1+n/j).                           \tag{1}
\]
More generally for every $A\in H^2(\mathbb D)$,
\[
       \left|\int_M A^*(\xi)b^{-n}\,d\ell\right|
                            \le C(1+n)\|A\|_{H^2}.                \tag{2}
\]
Here the coefficients are uniform over the whole analytic test class, with no restriction on the Fourier order of $A$. For the other orientation, for every $\delta>0$ there exists $C_\delta\ge1$ such that
\[
           |I_{-j,n}|\le C_\delta(1+n)e^{\delta n} C_\delta^j,
                         \qquad j\ge1 .                            \tag{3}
\]
One can also interchange $n,j$ in the exponential bound, with the corresponding polynomial prefactor. This is useful when one of the orders is very large relative to the other. It gives an exponential dependence on the smaller angular frequency in place of the moment cost in NOP54-8.

## Positive angular orders

For $j\ge n$ test the contour of NOP54-4 against $X^jY^{-n}+Y^jX^{-n}$. On the ties $|X|=|Y|<1$ so the modulus is at most two. On a joint angular pair the same holds, and the exchanged ordinary term $b^j\xi^{-n}$ has modulus at most one. For the transfer to the angular law we use the uniform finite moments of the reciprocal active outputs on input circles. These follow from NOP54-3 (7), since $|\psi(Y)|+1$ dominates $|Y|^{-1}$, and the right hand Poisson density in (7) has every finite moment. Thus $I_{j,n}=O(1)$ in this range. If $1\le j<n$, the last reciprocity in NOP54-2 (2) gives
\[
       j\int_M \xi^j D_n(b)\,d\ell
               = n\overline{\int_M \xi^n D_j(b)\,d\ell},
          \qquad D_a(b)=b^{-a}-\bar b^a .
\]
Both bounded terms $\bar b^n,\bar b^j$ cost at most one in their respective integrals. This proves (1). The zeroth order satisfies $|I_{0,n}|\le1+2n\int_M t(b)\,d\ell$ by the mean identity there.

To obtain (2), first take $A$ polynomial and split it as $A_<+X^n A_>$, where the first part has degree strictly below $n$. The first part costs $C(1+n)\|A\|_2$ by Cauchy–Schwarz and $\sum_{j\ge1}j^{-2}<\infty$. For the second use the same symmetric contour with $X^n A_>(X)Y^{-n}$ and its exchange. On compact ties $A_>$ is bounded by $C\|A_>\|_2$. On the joint angular term only $A_>(\xi)$ occurs when taking the first summand, but **the exchanged summand can use the second angular marginal**. To control this last marginal one can avoid it entirely as follows. The oriented contour calculation before exchange in NOP54-4 applies to $K=X^n A_>(X)Y^{-n}$ without requiring symmetry. Its right side is the integral against $d\log X/(2\pi i)$ on the ties with the induced orientation. The total variation of this form there is finite since the compact tie set is a finite collection of analytic arcs with only isolated crossings. On the left there is exactly the ordinary term being estimated and a joint angular term involving only $A_>(\xi)$, with the stated bounded first marginal. This gives $C\|A_>\|_2$. The oriented formula could equally have been used for the monomial above. Passage from polynomials uses norm density and $1_M b^{-n}\in L^2(d\ell)$ for each fixed $n$. There is no interchange of a norm limit with the possibly singular opposite angular marginal.

## Negative angular orders

Fix $\delta>0$ small enough that $r=e^{-\delta}$ is in the active collar. Define its holomorphic function
\[
              S_j(X)=\sum_{\text{active }i}Y_i(X)^{-j}.
\]
The multiset is unramified or ramified with the given analytic multiplicities. The symmetric sum is holomorphic across ramification and no output is zero. Its radial angle values converge in $L^1$ for each fixed $j$, by the uniform moments just noted and the finite terminal list of NLT43. The difference between $S_j^*(\xi)$ and $1_M b^{-j}$ is bounded by $d$ because every remaining output has unit modulus. Consequently, shifting one Fourier integral to $|X|=r$ gives
\[
 \left|\int_M \bar\xi^n D_j(b)\,d\ell\right|
     \le d+1+r^{-n}d\,
       \left(\max_{|X|=r,i}|Y_i(X)|^{-1}\right)^j .
\]
This maximum is finite by compactness. The second reciprocity in NOP54-2 (2) exchanges $j,n$ at the cost of $n/j$ and gives (3). The unswitched version of the displayed estimate gives the other orientation. For larger $\delta$ keep any smaller allowable one.

## Scope

The Hardy bound concerns the positive input modes. A uniform analogue for an equal-sized negative mode is impossible in the two-real-tie geometric case, since $I_{-n,n}$ then contains exponentially large contributions by NLG49-2. Thus both orientation and the relative orders matter. No step has identified two physical walls from the moment estimates alone.
