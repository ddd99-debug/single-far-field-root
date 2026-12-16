# NML53-2. Every fixed integral direction is nonresonant before the switch

Use NML53-1, with its common $M$ high labels and measurable earlier choices. Fix any finite family of vectors
\[
          p=(p_1,\ldots,p_M)\in\mathbb Z^M\setminus\{0\},\qquad
                                  \sum_i p_i=0.
\]
Use the frozen positions and continued branches from that note. Put
\[
 H_p=\sum_i p_i\left(\kappa(V_i+2a_i)+\log V_i-i\pi m_i\right),
            \qquad V_i=A_i-a_i.
\]
At $T$ we have $\operatorname{dist}(H_p,2\pi i\mathbb Z)\le e^{-cn}$ for all these vectors, decreasing $c$ by an absolute factor. At the earlier stop $S$ we can require
\[
                 \operatorname{dist}(H_p,2\pi i\mathbb Z)
                                   \ge e^{-o(n)}                    \tag{1}
\]
for every one, without losing a fixed positive part of the normalized mass. In fact for any one fixed exponent $\tau>0$ the exceptional cost for a distance $\le e^{-\tau n}$ tends to zero. No general integer independence of the physical low positions is needed. The distinction of their individual shifts gives the determinant estimate below.

## 1. Continuation along the weak band

On $[S_0,S]$ take all logarithms in the same half-plane containing the weak highs. The integers from (2) of NML53-1 stay fixed there. They are measurable at $S_0$, using nearest elements on that grid, with failure declared outside the buffered conditions. With
\[
             \lambda=-1/\kappa,\qquad W=V_1+\lambda\log V_1,
\]
we have
\[
           V_i+\lambda\log V_i = W+l_i + O(e^{-cn}),\qquad
           l_i=2a_1-2a_i +\lambda i\pi b_i                         \tag{2}
\]
where $b_i\equiv m_i-m_1\bmod 2$, $b_1=0$. In particular $l_1=0$, all shifts are known at $S_0$, and $|l_i|\le C_M n$. The low positions are selected to have diameter less than a quarter of the displacement lattice spacing, so $|l_i-l_j|\ge e^{-o(n)}$ on the tested histories for $i\ne j$, whether $b_i=b_j$ or not.

Let $z=V_1/n$. These values lie in a fixed compact rectangle strictly within the weak open half-plane. Enlarge it by a fixed margin in that half-plane. The real parts of $l_i$ are bounded. On this enlarged rectangle set
\[
       W=nz+\lambda\log(nz),\qquad
       U_i+\lambda\log U_i=W+l_i
\]
with the same half-plane logarithm for $U_i$. There is a single analytic choice with $U_i=W+l_i+O_M(\log n)$ and $|U_i|$ between positive multiples of $n$. Indeed solve by contraction on a disk of radius $C_M\log n$ about $W+l_i$ with derivative $O_M(1/n)$ and starting error $O_M(\log n)$. Local choices agree by uniqueness, and (2) implies $V_i=U_i(z)+O(e^{-cn})$ along the weak band. Here and below the exponential constant can be decreased by a fixed factor to absorb fixed multiplicative errors.

Multiplying the two sign equations, or adding their logarithms, gives on the first band
\[
                 H_p \equiv \Phi(z)+O_p(e^{-cn})\pmod{2\pi i},
             \qquad \Phi(z)=2\sum_i p_i\log U_i(z).                \tag{3}
\]
The sum-zero condition makes $\Phi$ bounded by a constant depending only on the fixed choices on the entire enlargement. Only finitely many lattice values enter the sublevel estimates below.

## 2. A determinant bound at every point

Use $W$ as local variable, and put $r_i=1/(U_i+\lambda)$. Then
\[
       \partial_W\log U_i=r_i,\qquad
       \partial_W r_i=-r_i^2+\lambda r_i^3.
\]
It follows that $\partial_W^j\log U_i=P_j(r_i)$ with polynomials $P_j$ of leading low-degree term $(-1)^{j-1}(j-1)!\,r^j$ for $j\ge1$. The determinant with rows $j=1,\ldots,M$ and columns $i=1,\ldots,M$ is
\[
       \det P_j(r_i)=\prod_i r_i\prod_{i<l}(r_l-r_i)
                   \left(\prod_{j=1}^{M}(-1)^{j-1}(j-1)!
                          + O_M(\max_i|r_i|)\right).               \tag{4}
\]
Indeed each column supplies a factor $r_i$, the quotient is alternating, and division by the Vandermonde leaves that constant as its lowest degree term. There is no relative error involving inverse separations. By (2) and the inverse equations above,
\[
        |r_i-r_l|\ge c_M |l_i-l_l|/n^2 .
\]
Here the difference of $U_i+\lambda\log U_i$ and $U_l+\lambda\log U_l$ has absolute value at most $(1+C_M/n)|U_i-U_l|$ on the same enlarged half-plane. The determinant in (4) thus has absolute value at least $e^{-o(n)}$ throughout. Its entries are uniformly bounded. By inversion, for any one of our nonzero fixed $p$ at least one of the derivatives $\partial_W^j \Phi$, $1\le j\le M$, has size $\ge e^{-o(n)}$ there. In variable $z$ the corresponding triangular system has diagonal $(n+\lambda/z)^j$ and all conversion factors and their inverses grow at most polynomially. Hence
\[
                    \max_{1\le j\le M}|\Phi^{(j)}(z)|
                                           \ge e^{-o(n)}.          \tag{5}
\]
All lower bounds may be taken with deterministic subexponential rates by the slow selection for the physical separations. Equivalently with fixed separation $e^{-\delta_0 n}$, the losses in their logarithms are at most $C_M\delta_0 n+O_M(\log n)$.

## 3. Exceptional disks measurable before the band

Here is the sublevel detail. Fix $\sigma>0$ and take any of the finitely many $F=\Phi-2\pi i j$ needed in (3). In a fixed smaller enlargement of the original compact region it has $o(n)$ zeros counting multiplicities. Indeed cover this enlargement with a fixed number of disks with tenfold dilates still in the domain of the estimates. By (5) and Cauchy on each disk there is a point on the disk of size $\ge e^{-o(n)}$. Use Jensen about this point on radii three and six times the original radius and the fixed upper bound. This proves the count.

If $|F(z)|\le e^{-\sigma n}$ in the original compact region, a zero must lie within $e^{-\sigma n/(8M)}$ of $z$. Otherwise $\log(C'/|F|)$ is positive harmonic in that disk for a fixed upper bound $C'>1$. Harnack on its half-radius gives $|F|\le C'e^{-\sigma n/3}$. Cauchy there would bound all the derivatives through order $M$ at $z$ by $O_M(e^{-\sigma n/3+\sigma n/8})$, contradicting (5). Thus the small values are covered by $o(n)$ disks of radius $e^{-\sigma n/(8M)}$, depending only on the observed initial data. In this proof, finite lists of centers can be ordered measurably, for instance by isolating the zeros with rational rectangles and shrinking those rectangles. One can also use fixed square meshes of comparable side and all squares where the minimum modulus passes the test, of count $O(1)$ per such disk.

Between $S_0$ and $S$ the change of the real part of $z$ has magnitude $\ge c_M>0$ on the retained event. Discard from the list disks closer than $c_M/2$ to the initial $z$, which then cannot contain the final $z$. Conditional on the earlier start, $z$ is an ordinary time-changed planar Brownian motion, with earlier killing allowed. It stays in the indicated compact region on the event. The probability of hitting any particular remaining disk before a fixed larger circle surrounding the region is $O_{M,\sigma}(1/n)$ by harmonic log sampling. Thus the cost of the union is $o(1)$ conditionally, with deterministic separation tolerances. The normalized start cost is bounded by NML53-1. This proves (1) for fixed $\tau>0$ by using (3) with a smaller $\sigma<\min(c,\tau)$ and summing over the finite lists.

This rules out treating the weak-to-strong switch as a collection of repeated copies of a small **integral** phase basis whenever that basis would yield an exponentially accurate relation already in the weak band. It does not restrict the possible number of distinct branch targets to a fixed finite set.
