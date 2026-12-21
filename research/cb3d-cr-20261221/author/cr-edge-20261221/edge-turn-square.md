# The repeated-turn estimate at radius proportional to the inverse square root

## FM1. A narrower coefficient bound

Use the two-quadrant construction in FR1–FR3, adding the uniform cubic condition $|H(u,y)|\le C|u|^3$ on the scaled signed boxes. The fixed physical first jets of (E7) are allowed. The two characteristic values, the conormal on the observed side and the lifted scaled trace of FR6 have their bounds on the larger covering domain
$$
                  \Re\lambda>A+\tfrac12\log(1+|\Im\lambda|).
                                                               \tag{FM.1}
$$
In particular the coefficient bound (FR.10), now at every accessible order $j<N$, improves to
$$
           |a_j|\le C^N\left(\frac{N}{N-j}\right)^{N/2}.
                                                               \tag{FM.2}
$$
This is at most $C^N N^{N/2}$ uniformly through the last accessible ordinary coefficient. The constants in FR4–FR6 still do not involve the unknown remainder bound of (FR.9). All actual angular derivatives in the Helmholtz equation are retained. We prove (FM.1) by a composition estimate for the operators in A §3. The repeated derivatives cannot be estimated by multiplying a fixed operator bound once per turn at this radius.

## FM2. A contour estimate with two denominators

Use one of the convex sectors $S$ of A §3 and let $z,w\in S$, $M=\max(|z|,|w|)$, $D(z,w)=|w|+|z-w|$. For any $h\ge0$ join $w$ to $z$ in the $s$ plane by the two segments through
$$
                q=\left(1-\frac{|z-w|}{8M}\right)\frac{z+w}{2}.
$$
The path lies in $S$, including the radial bound. Write $d=|z-w|$. Its length is at most $5d/4$. Moreover
$$
 \int_w^z |s|^h |ds|\le \frac{10M^{h+1}}{h+1},\qquad
 \int_w^z (|w|+|s-w|)^l |ds|\le
                     \frac{C D(z,w)^{l+1}}{l+1}\quad(l\ge0).
                                                               \tag{FM.3}
$$
The first estimate follows from $|q|\le M-d/8$ and convex interpolation of the modulus between each endpoint and $q$. For the second, along the first segment the distance to $w$ increases at unit speed. On the other it increases at speed bounded below by a fixed positive constant. Indeed the dot product of $q-w$ and $z-q$ is at least $(1/4-1/64)d^2$, and both lengths are at most $5d/8$. The cosine with the segment direction can only increase as the point moves along the second segment. The case $d=0$ needs no estimate. All integrals below use the straight radial segment from zero to $w$ in the variable $t$.

Take the operator $\mathcal K$ of (A9) for one of the two turns in FR3. Its first integral uses the indicated broken path in $s$ if desired. This does not change its value, by holomorphy. The outer parameter $w$ is independent of the integration variable $t$, which is essential. For a positive integer $J$, start with a holomorphic input bounded by $B M^m$, $0\le m\le 2J$. Use sector and angular-disk losses $\delta_1/J$ in each application of $\mathcal K$, with the radial bound multiplied by $1-\delta_1/J$ each time, as in (A10). For $0\le k\le J$, $m+2k\le 2J$, we claim
$$
 |\mathcal K^k F(z,w)|
 \le \frac{B (C J^2)^k}{(m+1)_k}
      M^{m+k}
     \sum_{a+b=k}\binom{k}{a}
                    \frac{|w|^a D(z,w)^b}{a!\, b!},
 \qquad (m+1)_k=\prod_{i=1}^k(m+i).
                                                               \tag{FM.4}
$$
The angular variable belongs to the successively narrowed disk. Constants can depend on the fixed choice of $\delta_1$. For the induction the Cauchy circles centered at $s,t$ need only vary $t$ by $c\delta_1|t|/J$ and the angular variable by $c\delta_1/J$. The old weight at $(s,t)$ increases by at most a fixed factor because $M$, $|t|$ and $D(s,t)$ each increase by factors at most $1+C/J$ and their total degree is at most $2J$. The operator $\mathcal P$ of (A9) therefore costs $C J^2$ including derivatives of the graph, as in (A10).

For the integrals use $D(s,t)\le|w|+|s-w|$ on the radial $t$ segment, and
$$
         M(s,t)^{m+k}\le |s|^{m+k}+|t|^{m+k}.
$$
For the $s$ power use the first estimate of (FM.3), bound $D(s,t)^b\le D(z,w)^b$, and integrate $|t|^a$ for the factor $|w|^{a+1}/(a+1)$. For the $t$ power bound $|t|^a\le |w|^a$, integrate the high power of $|t|$ for $M^{m+k+1}/(m+k+1)$ and use the second estimate in (FM.3) for the factor $C D(z,w)^{b+1}/(b+1)$. These are the two terms of Pascal's rule at order $k+1$. This proves (FM.4), including the use of the same $D$ on both paths.

In particular on setting $z=0$ the output at $w$ has bound
$$
              B\frac{(C J^2)^k}{k!\,(m+1)_k}|w|^{m+2k},
                                                               \tag{FM.5}
$$
using $D(0,w)=2|w|$ and $\sum_a\binom{k}{a}^2\le4^k$. This limit can be taken in the inner sector by dominated convergence inductively, with the initial functions tending to their specified values on the appropriate characteristic axis as in A §3. The denominator depending on the incoming vanishing order $m$ is the gain in compositions.
## FM3. Expansion of a product of turns

Consider $P$ successive clockwise or counterclockwise turns, computing either of the terminal characteristic data by FR3 with the alternating choices of maps there. In each turn the term of order $k=0$ is a negative substitution by the inverse graph. For $k\ge1$ the term is the evaluation at $(0,w)$ of $\mathcal K^k(f(z)-f(w))$, followed by the same substitution of $w$. This expression is linear in the preceding characteristic value. An initial bound $B|z|^m$ for that value gives the input bound $2B M^m$ of (FM.4). The factor two is used at a positive $k$ only.

For the product sum fix $k_1,\ldots,k_P\ge0$ and total $J=\sum_i k_i$. Each term is computed separately. Use initial radius $r_*=r_1/\sqrt P$. At each graph substitution the angle and relative radius losses are $C r_*^2$ by the cubic graph condition. No angular-variable differentiation is used in that substitution. On the weight $|w|^{m+2k_i}$ its loss is a factor at most $(1+C r_*^2)^{2J}$. Use a further total loss $\delta_1$ in argument, relative radius and angular width divided equally over the $J$ integrations in this term when $J>0$. This is allowable since $P r_*^2=r_1^2$ and $\delta_1,r_1$ can be fixed sufficiently small. The terminal sector still has half-width above $\pi/4$, a fixed angular disk and at least half the initial radius. The product of all graph-weight factors is at most $e^{CJ}$.
At step $i$ the incoming power is $m_i=2\sum_{h<i} k_h$, so $\prod_i (m_i+1)_{k_i}\ge J!$. Applying (FM.5) to each positive step and summing over the multi-indices of a given $J\ge1$ now gives the bound
$$
       C_0\frac{(C J^2 r_*^2)^J}{J!}
                  \sum_{k_1+\cdots+k_P=J}\frac1{\prod_i k_i!}
          = C_0\frac{(C J^2 r_*^2 P)^J}{(J!)^2}
          \le C_0(C' r_*^2 P)^J .
                                                               \tag{FM.6}
$$
The zero index contributes only a substitution with the original bound $C_0$. Thus the series converges normally on the terminal sectors with a bound independent of $P$ on reducing $r_1$.
To identify this analytic sum with the true continuation, for each fixed $P$ first use the much smaller original radius in FR3. There the product of the $P$ convergent series is the actual continuation by the argument in that chapter, with fixed losses per step. The terms in (FM.6) have the same values on the smaller overlap, by uniqueness of the finite analytic operations and path independence. The absolutely convergent sum therefore agrees there. The identity theorem gives consistency with the preceding sectors on every shared overlap, by starting at that smaller radius. There is no assertion of convergence of a single full-turn operator on arbitrary angular inputs at the larger radius while spending only $1/P$ of the angular disk.

This proves (FM.1) by choosing $P$ proportional to $1+|\Im\lambda|$ as in FR3. The reconstruction and conormal evaluation use a fixed last loss there. Replace $3/2$ by $1/2$ in the half-plane substitution of FR4 and in the jump estimate of FR6 to obtain (FM.2). This control of growth of *regular* coefficients with finite ordinary expansions does not estimate a full singular response or close the real cost of the nonlinear corrections.
