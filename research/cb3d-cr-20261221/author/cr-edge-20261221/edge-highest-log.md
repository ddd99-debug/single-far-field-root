# The actual highest logarithms and their compression across all grades

## HL1. The part of the physical derivative treated here

Use F1, K1–K3 with (E7), the physical scaling by $b$, and contact through sufficiently many grades that the two regular fields in the calculation have ordinary matching jets. For any fixed finite order these are the actual conditions available in U. In particular one may use an all-order member. We compute a part of the **actual singular face products** for the pressure responses. The computations below are on the original wall, without fitting the incoming or normal data.

Write $n\ge2$ for an even free degree, and let $K_n$ be the singular test of K3 beginning in $r^{-n}\psi(\theta)\sin(n\phi)$ in the quadrant $p+iq=r e^{i\phi}$. In this chapter put $\sigma=+1$ in the exterior and $\sigma=-1$ in the chamber. Write
$$
   \beta_l=\frac{b^2l(l-2)(l+6)}{120(l+1)(l+3)},\qquad
                 \epsilon_n=-(-1)^{n/2}.
$$
Use the following scalar kernels on a positive arm parameter $s$:
$$
 \begin{split}
     A^\sigma_{n,0}&=1,\qquad
     A^\sigma_{n,j+1}
             =\frac{4\sigma\beta_{-n+4j}}{\pi(j+1)}
                                           A^\sigma_{n,j},\\
     G_n^\sigma(s)&=\sum_{\substack{j\ge0\\ n-4j\ge2}}
            \frac{n-4j}{n} A^\sigma_{n,j}
                    s^{-n+4j}(\log s)^j .                       \tag{HL.1}
 \end{split}
$$
The recurrence is only used up to the indicated last index. In the branch $n=2\bmod4$ with $n\ge6$ the potential term at $n-4j=2$ has zero coefficient, because $\beta_{-6}=0$. Here and below this branch means $n=6,10,14,\ldots$.

**Proposition HL.** For the physical regular leading coefficient $c$ in K1, the part of the signed face integral in K3 containing exactly the powers in (HL.1), with the displayed logarithm at each such power, is
$$
 \begin{array}{ll}
 E:&2 n \displaystyle\int c\psi\,
       [-(1+\epsilon_n)h(s,\theta)]G_n^+(s)\,ds\,d\theta,\\[3pt]
 Q:&2 n \displaystyle\int c\psi\,
       [-h(-s,\theta)+\epsilon_n h(s,\theta)]G_n^-(s)\,ds\,d\theta ,
 \end{array}                                                       \tag{HL.2}
$$
where $h$ denotes the signed graph velocity in the **physical scaled graph variable**, not the baseline height. The interpretation is the local expansion of the face products before the constant finite part and the inner cutoff corrections. For the velocities with high vanishing jets below the displayed integrals are ordinary integrals. The scalar rows in (HL.2), including both sides and all even orders through any fixed $M$, admit simultaneous interpolation at at most exponential cost on the scaled signed unit interval, in the sense made precise in HL5. This contrasts with the superexponential cost in SM4 of prescribing these and all other high log moments independently.

Only the indicated logarithms are included in (HL.2). All lower powers of the log at the same degree, products at intermediate degrees, cylinder and bulk terms must be reinstated for the full derivative. In particular (HL.2) is longitudinal in the two real pressure coordinates. It is not by itself a two-phase inverse.

## HL2. Derivation of the actual coefficients

Start at degree $l<0$ even, with $l\le-6$, and use the convention $r^l C\sin(l\phi)$ during the calculation. Through relative order four the only needed coefficients are
$$
     k=\sigma/4,\qquad h_5=\sigma b^2/120,\qquad
      L_0=b^2+Y,\quad L_2=3Y,\quad
                       Y=\partial_\theta^2+1/4 .
$$
Indeed in the chamber the graphs are $q=h_A(-p)$ and $p=-h_A(q)$ in the scaled notation. Both the cubic and fifth coefficients change sign. The potential in the two quadrants uses $R_c=1+(\sigma p+q)/\sqrt2$. Its degree-two part is $L_2(p^2+q^2+2\sigma pq)/2$. The angular differential operator in this calculation acts on the **full** test function $C$. There is no correction of relative degree one. At degree $l+2$ a choice is
$$
 r^{l+2}\left[-\frac{L_0 C}{4(l+1)}\sin(l\phi)
                              -l k C\cos((l+2)\phi)\right].       \tag{HL.3}
$$
The first term solves against the constant potential and the second cancels the cubic height contributions at both endpoints. This proves compatibility at that degree for any $C$. An added sine harmonic has zero obstruction two degrees later by this same calculation. The degree $l+3$ does not enter degree $l+4$ since there is no relative first-order change.

At $l+4$ take the particular inverses against $-L_0$ times (HL.3) and minus the quadratic potential times the leading term. The cosine traces at zero from the latter source are
$$
            \sigma L_2 C\left[
                   \frac1{16(l+3)}-\frac1{48(l+1)}\right].
$$
This follows by expanding $\sin(2\phi)\sin(l\phi)$ and using the two Laplace denominators $4(l+3)$ and $12(l+1)$. The isotropic part has zero endpoint trace. The cubic height contribution to (HL.3) is $-l k L_0 C/(4(l+1))$, and its cosine part gives $l k L_0 C/(4(l+3))$ from the particular inverse against $-L_0$. The leading sine contributes $l h_5 C$ on the curved wall. The sum of these terms at the first endpoint is therefore
$$
  T=l h_5 C-\frac{l k}{2(l+1)(l+3)}L_0 C
             +\frac{\sigma l}{24(l+1)(l+3)}L_2 C
      =\sigma\beta_l C .                                         \tag{HL.4}
$$
At the other endpoint the sum is $-(-1)^{l/2}T$ by the endpoint parity of the displayed harmonics. These identities also apply when the starting term carries the highest power $(\log r)^j$ at its degree and one computes the coefficient of that same power in these steps. Differentiation of its radial logarithms only lowers the power.

For detail on the resonance let $v=l+4$ and add
$$
          r^v\left[D\sin(v\phi)(\log r)^{j+1}
                                  +g(\phi)(\log r)^j+\cdots\right]
$$
to correct the defect. At log power $j$ the correction equation and endpoints are
$$
 \begin{split}
      g''+v^2g+2v(j+1)D\sin(v\phi)&=0,\\
             g(0)=-T,\qquad g(\pi/2)&=(-1)^{l/2}T .
 \end{split}
$$
Testing with $\sin(v\phi)$ gives $-2v T+2v(j+1)D\pi/4=0$, hence $D=4T/[\pi(j+1)]$. Here $v$ is negative and the same formula holds with the two sine indices reversed to positive values in both the input and output. This proves the factor in (HL.1).

We justify the iteration, including possible earlier homogeneous choices. The degree at relative index $4j$ has log degree at most $j$, with its top coefficient a pure Dirichlet sine of that degree. For the next index $4j+1$ there is no new resonance and no term at log degree $j$ since no term of relative order one acts on that top coefficient. At $4j+2$ a possible increase is absent by (HL.3). The log-degree-$j$ correction there is (HL.3) plus a possible homogeneous sine, even when this sine comes from inversion at a lower log power. At $4j+3$ the degree in the log is still at most $j$. At $4j+4$ one may gain one power and the top coefficient comes only from the terms just computed: lower previous log powers can give at most $j$, and the possible additional sine at $4j+2$ has zero obstruction at the next step. This proves the induction through the negative degrees. It uses that a nonzero integral-degree resonance in the Dirichlet interval raises log degree by at most one, and all changes of the operator and the straight boundary start at relative order two or later in the homogeneous recurrence.

With the positive sine convention restored the test conormal on the first ray has factor $(n-4j) A^\sigma_{n,j}$ at the selected log and degree, and on the second ray has the additional sign $\epsilon_n$. Corrections from evaluating the products on the curved rays instead of the straight ones cannot contribute the selected log powers at those degrees, by the induction and the ordinary expansion of the regular pressure. The latter starts with $2s c$ on either ray. The metric factors have leading value one. Inserting the actual increasing-coordinate velocities (K.6) gives (HL.2). The logarithmic entries thus really occur at arbitrarily high multiplicity in the uncompressed table: up to the last indicated exception, every factor in (HL.1) is nonzero.

## HL3. A polynomial transform for the selected logarithms

Put $n=4r+q$ with $q=4$ or $6$, $r\ge0$, and take $0<\delta<\delta_0$ as a fixed radial scaling. Set
$$
     X=t^{-4},\qquad L=\log\delta-\tfrac14\log X,\qquad
                   D=-\sigma\frac{2b^2}{15\pi}\delta^4 .
$$
The branches are real at $t=1$. We continue in $\log X$ when indicated. Define $d_0=1$ for each of the two lists, and
$$
 \frac{d_r}{d_{r-1}}=
 \begin{cases}
   \dfrac{(r+3/2)(r+2)}{(r+5/4)(r+3/4)}, &q=6,\\[5pt]
   \dfrac{(r+1)(r+3/2)(r-1/2)}{r(r+3/4)(r+1/4)}, &q=4 .
 \end{cases}                                                      \tag{HL.5}
$$
For independent variables $X,H$ let
$$
 P_r(X,H)=\sum_{j=0}^r\binom rj\frac{d_r}{d_j} X^j H^{r-j}.
$$
Directly multiplying the successive factors in (HL.1) gives
$$
 g_n^\sigma(t):=\delta^n G_n^\sigma(\delta t)
         = X^{q/4}
             \left[\frac{4X\partial_X+q}{4r+q}P_r(X,H)
                                            \right]_{H=D L}.    \tag{HL.6}
$$
The derivative holds $H$ fixed. For $n=2$ one simply has $g_2^\sigma(t)=X^{1/2}$.

Here is a useful bound retaining the whole chain. For $\eta$ in a sufficiently small complex disk, uniformly for $r\ge0$,
$$
      \frac{P_r(X,H)}{(X+H)^r}
           =(1+\eta)^{q/4}
                        +O\!\left(\frac{|\eta|}{1+r}\right),
                    \qquad \eta=H/X.                            \tag{HL.7}
$$
All powers near one use the branch equal to one there. We give a proof by elementary integrals. A beta variable with parameters $A,B>0$ has probability density proportional to $x^{A-1}(1-x)^{B-1}$ on $0<x<1$. By integration by parts its consecutive moment ratio at index $j$ is $(j-1+A)/(j-1+A+B)$. For $q=6$ take $V$ the product of independent variables with parameters $(9/4,1/4)$ and $(7/4,5/4)$. Then $\mathbb E V^j=1/d_j$. For $q=4$ take a product with parameters $(1,1/2),(5/4,3/4),(7/4,3/4)$. Its moments are $1/[(2j+1)d_j]$. Thus
$$
  P_r=
  \begin{cases}
      d_r\,\mathbb E[(VX+H)^r], &q=6,\\
      d_r\,\mathbb E[(VX+H)^r+2r VX(VX+H)^{r-1}],&q=4,
  \end{cases}                                                     \tag{HL.8}
$$
where the second term is taken zero at $r=0$.

For each product the variable $1-V$ has density $C y^{\alpha-1}(1+O(y))$ at zero with $C>0$ and $\alpha=3/2,2$ respectively. Indeed $-\log V$ is a sum of independent positive variables whose densities at zero are constants times $x^{B-1}(1+O(x))$, by the change $x=-\log v$. Convolution on the finite simplex gives the exponent $\sum B-1$ with relative error $O(x)$, and the final change to $1-V$ preserves it. For $a=(1+\eta)^{-1}$ near one this gives uniformly
$$
       \mathbb E (1-a(1-V))^r
                  = C\Gamma(\alpha)(ar)^{-\alpha}(1+O(1/r)).
$$
In detail the modulus on $0\le y\le1$ is bounded by $|1-a y|^r\le e^{-c r y}$ for small fixed $|\eta|$. For small $y$ replace $(1-a y)^r$ by $e^{-r a y}$ with error $C r y^2 e^{-c' r y}$ by the log series. The tail outside that interval is exponentially small. The result follows by integration against the displayed density, using continuation of the elementary gamma integral for $\Re a>0$. The same estimate holds with $V$ inserted and exponent $r-1$ for large $r$. Normalize (HL.8) by its value at $\eta=0$, using $P_r(1,0)=1$. For $q=6$ the leading quotient is $(1+\eta)^{3/2}$. For $q=4$ the additional factor $2r/(1+\eta)$ in the dominant term gives $(1+\eta)^{2-1}$. Both errors are $O(1/r)$ on a complex disk and vanish at $\eta=0$. Cauchy estimates on a smaller disk prove (HL.7), with the first derivative of the error bounded by $C/(1+r)$. This also proves $d_r\asymp(1+r)^{3/2}$ for $q=6$ and $d_r\asymp1+r$ for $q=4$.

## HL4. Lower bound on a real interval with only exponential loss

Write $Y=X+D L$. Formula (HL.7), with the derivative at fixed $H$ taken before the substitution in (HL.6), gives
$$
        g_n^\sigma(t)=Y^{n/4}
              \left[\frac1{1+\eta}
                   +O\!\left(\frac{|\eta|}{1+r}\right)\right],
                     \qquad \eta=D L/X .                        \tag{HL.9}
$$
Indeed applying $(4X\partial_X+q)/(4r+q)$ to the principal term $(X+H)^r(1+H/X)^{q/4}$ multiplies it exactly by $1/(1+\eta)$. The error and its derivative have the stated bound. For $n=2$ the same result with error $O(|\eta|)$ follows directly.

Consider $Y=e^{iv}$ for $0\le v\le4\pi$ on the argument covering, not a single unmarked circle. There is a path $X(v)$ with $\log X=iv+O(|D|(1+|\log\delta|))$ giving these values of $Y$. Indeed solve
$$
         \log X=iv+\log(1-D L e^{-iv})
$$
by contraction on a small fixed disk about $iv$ in the log coordinate. The bound and the smallness are uniform along the two turns for all sufficiently small $\delta$. Then $|\eta|\le C|D|(1+|\log\delta|)$. Equations (HL.9) for a **single sign** are a common multiplier close to one times the orthogonal family $\{e^{inv/4}\}_{n=2,4,\ldots}$ plus errors with squared $L^2(0,4\pi)$ norms summing to $O(|D|^2(1+|\log\delta|)^2)$. This follows from $\sum_{r\ge0}(1+r)^{-2}<\infty$. By Cauchy–Schwarz and orthogonality we have for any finite coefficient list of this sign
$$
        \left\|\sum_{n\le M}a_n g_n^\sigma\right\|_{L^2(dv)}
                            \ge c\left(\sum|a_n|^2\right)^{1/2}.    \tag{HL.10}
$$
Here $t=X(v)^{-1/4}$ uses the continuous logarithms. All absolute constants in (HL.10) can be fixed before $M$.

For any fixed real interval $I$ about $1$ small enough,
$$
       \left\|\sum_{n\le M} a_n g_n^\sigma\right\|_{L^2(I,dt)}
                  \ge e^{-C_I M}\left(\sum |a_n|^2\right)^{1/2}.
                                                                  \tag{HL.11}
$$
We justify this transfer to avoid replacing a real observation by a complex one. Normalize the right-hand coefficient norm to one. On a fixed rectangle in $\log X$ containing the real interval and the above paths with room, the function is holomorphic and bounded by $e^{C M}$. This follows from (HL.5)–(HL.6), the binomial formula and $|D|(1+|\log\delta|)$ bounded. First the supremum on a smaller real subinterval is bounded by $C e^{CM}\|\,\cdot\,\|_{L^2(I)}^{2/3}$ when the real norm is below one. Indeed a value of modulus $B$ persists with at least half that size on a real length at least $c B e^{-C M}$ by the first derivative estimate. Then apply the maximum principle for the logarithm of the modulus on a small half disk over this subinterval. On an interior disk there is a positive lower bound for the harmonic measure of its straight side, independent of $M,\delta$. This can equally be seen by comparison with the positive harmonic function on a fixed smaller rectangle above the interval, zero on its two sides and top and with bottom data $\sin(\pi x)$ in its unit-width coordinate. The resulting upper bound on the interior disk is $C e^{C M}$ times a fixed positive power of the real norm. A finite chain of overlapping disks inside the larger rectangle in $\log X$ extends this estimate, possibly with a smaller positive power, by the three-circle inequality. Choose the chain with a common fixed margin to cover all the indicated paths. This proves (HL.11) from (HL.10). The constants are uniform for $0<\delta\le\delta_0$.

Use both signs now with their actual roles. Take rows $Q$ at all even $n\le M$ and $E$ only for $n=2\bmod4$. Remove the common pressure and factor $2n$ in (HL.2), and use the scaled $g_n^\sigma$. In the dual combination of these rows the kernels against the **positive and negative** velocities respectively are
$$
 \begin{split}
       B_+(t)&=-2\sum a_n^E g_n^+(t)
                           +\sum \epsilon_n a_n^Q g_n^-(t),\\
       B_-(t)&=-\sum a_n^Q g_n^-(t).
 \end{split}                                                      \tag{HL.12}
$$
Their joint $L^2(I)$ norm is at least $e^{-C_I' M}$ times the Euclidean norm of all coefficients. Indeed the negative-side combination first controls the chamber coefficients by (HL.11), the chamber term on the positive side then costs at most $C^M$ times that bound, and (HL.11) applied to the remaining sum controls the exterior coefficients. This is why no independence of the two signs on just one arm is needed.

## HL5. One signed entire pulse and a fixed-scale bound

Define the real scalar row map on a signed profile $P$ by
$$
 \begin{split}
       \mathcal T_n^E P
                  &=-2\int_0^\infty P(t)g_n^+(t)\,dt,
                                         && n=2\bmod4,\\
       \mathcal T_n^Q P
                  &=\int_0^\infty
                     [-P(-t)+\epsilon_n P(t)]g_n^-(t)\,dt,
                                         && n\text{ even}.
 \end{split}                                                      \tag{HL.13}
$$
For all the stated indices $2\le n\le M$, this map has a linear right inverse into real entire profiles with zero jets through $M+3$ and estimates
$$
 \sup_{|t|\le1/2}|P(t)|+
   \sup_{t\in\mathbb R} |\partial_t^a P(t)|
             \le C_a M^{C_a} C^M \|\text{input rows}\|_2          \tag{HL.14}
$$
for every fixed $a$, with a base $C$ independent of $a$ and $0<\delta\le\delta_0$. In particular the pole and log growth at the origin in the kernels causes no failure of this exponential interpolation estimate.

Use profiles $P(t)=W(t)Q(t)$ with $Q$ a polynomial and
$$
              W(t)=t^{2H M}e^{H M(1-t^2)}
$$
for a positive integer $H$ to be chosen. Take the polynomial coefficient norm to be Euclidean. We show that the transpose of the resulting map for a fixed degree bound $O(M)$ is bounded below by $e^{-CM}$. This suffices by the finite-dimensional singular value decomposition. Use a unit real row vector and the corresponding pair $B_\pm$ of (HL.12).

Let $J=\{t>0: |t^2-1|\le1/4\}$. On $|y-1|\le1/2$ the functions
$$
 \tfrac12(B_+(\sqrt y)+B_-(\sqrt y)),\qquad
            \frac{B_+(\sqrt y)-B_-(\sqrt y)}{2\sqrt y}
$$
are holomorphic with bounds $C^M$ by the finite formulas. Their Taylor polynomials through degree $L M$ in $y-1$, with $y=t^2$ and the second multiplied by $t$, give a real polynomial $Q(t)$ of degree at most $2LM+1$. Its errors relative to $B_\pm(t)$ at $\pm t$ on $J$ are bounded by $C^M 2^{-LM}$. Its coefficient norm is at most $e^{C L M}$. The integral for the transpose paired with this $Q$ over $J$ is therefore at least
$$
 \int_J W(t)\big(|B_+(t)|^2+|B_-(t)|^2\big)\,dt
                       - C^M 2^{-LM}.                           \tag{HL.15}
$$
All constants in this paragraph are independent of $L,H,M$.

On the rest of the positive half-line use
$$
   \Phi(t)=t^2-1-\log(t^2),\qquad W(t)=e^{-HM\Phi(t)}.
$$
There $\Phi$ has a positive lower bound and dominates a fixed positive multiple of $1+|\log t|+\log(1+t)$. The binomial formula (HL.6) gives $|B_\pm(t)|\le e^{C M(1+|\log t|+\log(1+t))}$ for $t>0$, with the same uniformity in $\delta$. To see this use $|D L|\le C(1+|\log t|)$ and $X=t^{-4}$. The polynomial coefficient bound gives the analogous estimate with $C L M$ in the exponent for $|Q(\pm t)|$. Set $H=A L$ with a sufficiently large fixed integer $A$. The absolute value of the integral outside $J$ is at most $C e^{-c H M}$, with $c>0$ fixed. Indeed absorb the preceding growth into half the exponent, use a quarter for the minimum of $\Phi$ and the rest for integrability.

Now choose a fixed interval $I$ about one inside $J$ so small that $\max_I\Phi$ is less than $\min(c/2,(\log 2)/(2A))$. By (HL.11)–(HL.12), the positive term of (HL.15) is at least
$$
                    \exp[-2 C_I' M-H M\max_I\Phi] .
$$
After $I$ is fixed choose $L$ sufficiently large. Both error terms are less than one half of this lower bound in total, and the coefficient cost of $Q$ remains at most exponential in $M$. This proves the asserted lower bound for the transpose. The analytic disk and real derivative bounds for $WQ$ follow by the coefficient bound on the right inverse, the degree bound and the explicit Gaussian. On $|t|\le2$ use the derivative estimates of the monomial and Gaussian with each differentiation costing a polynomial in $M$. On larger real $t$ a fixed fraction of the Gaussian exponent absorbs the polynomial growth at most at an exponential price in $M$ independent of the fixed derivative order. The remaining fraction controls the fixed additional powers of $t$. The vanishing jets follow on taking $H$ large. This proves (HL.14).

## HL6. Scale and the outstanding terms

Consider scalar targets in the **unscaled** integrals of (HL.2) with the common factors $2n c\psi$ removed. Suppose the targets through $M-6$ vanish and those above have norms at most $C_0^M$. Use $h(s)=\delta^{M-6}P(s/\delta)$. The rows then have factors $\delta^{M-5-n}$ times (HL.13), so the required normalized input at the high indices is bounded by $C_0^M$ per row. Use (HL.14), taking $\delta$ fixed so small that $\delta C C_0<1$ with strict room, enlarging the exponential base once if needed. The real derivative costs for any fixed $a$ are bounded by
$$
                       C_a M^{C_a}\delta^{M-6-a}(C C_0)^M ,
$$
and the bound with $a=0$ also holds on the common complex disk of radius $\delta/2$. These are summable as $M$ increases. For angularly dependent real targets with the same estimates in their fixed derivative or closed-strip norms the same linear right inverse is applied pointwise, since all the kernels in (HL.13) are independent of $\theta$. A fixed number of sums over at most $M$ entries costs at most polynomial factors.

For a finite collar interpretation of the integrals one can alternatively multiply the scaled profile by a fixed smooth cutoff equal to one throughout $\pm J$ and zero for $|t|\ge 2$. The proof of the transpose bound is unchanged, since it only decreases the bound on the exterior error. The result is still analytic on the inner disk if the cutoff is one near zero. This describes the local integral costs. An entire profile used on a full physical wall additionally requires the geometric chart and the rest of the true response to be estimated there.

This calculation gives a resolution of the independent-log cost from SM4 for the actual highest-log terms, not an estimate on all the remaining terms. In particular we have not replaced the whole true pressure derivative by (HL.2). A bound for the extra operator on this chosen right inverse small enough for a Neumann correction has not been proved. At high grades the additional powers of $s$ in lower terms do not by themselves imply such a bound: (HL.14) has an exponential cost before the common scaling. The missing two-phase and lower-order terms must be estimated in a way that is compatible with the same angular and physical scales.
