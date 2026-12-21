# The cost of the signed moment table across grades

## SM1. Which interpolation issue is decided here

At a fixed grade the analytic response construction ST–SN uses constants depending on the grade. Consider instead the step of N2 which introduces the new high-order labels. If one tries to implement its **whole separate table** (K.4) at a common signed analytic radius, the powers of the logarithm have a cost which is not seen in a fixed-grade proof. We give a sharp criterion for at most exponential cost for the full interpolation problem and construct an alternative class of analytic pulses when the criterion holds. It is important to distinguish that problem from interpolation of only the finite linear combinations actually used by the physical derivative.

Work first in one dimension. Put $m\ge8$ and let $p_i\ge1$ be integers for $0\le i\le m$. Write
$$
     \Lambda_m=\max_{0\le i\le m}
       \left[p_i\log(em)+\sum_{j\ne i}p_j\log\frac{em}{|j-i|}\right].
                                                                  \tag{SM.1}
$$
Here $e$ inside the logarithm is the base of natural logarithms. For real smooth $H$ on the signed line write
$$
       \mathcal M_\pm(z)=\int_0^\infty t^{-z}H(\pm t)\,dt .         \tag{SM.2}
$$
In the first result $H$ has zero jets through $m+3$. The interpolation data are arbitrary real numbers
$$
        \mathcal M_\pm^{(\ell)}(i)/\ell!=b^\pm_{i,\ell},
         \qquad 0\le\ell<p_i,\qquad |b^\pm_{i,\ell}|\le1 .         \tag{SM.3}
$$
The normalization is convenient because derivatives give $(-\log t)^\ell$. In particular prescribing zero unnormalized log moments means exactly zero here.

**Theorem SM.** The condition $\Lambda_m=O(m)$ is necessary and sufficient for the following assertion as $m$ increases. Every list (SM.3) can be realized by one signed $H$, holomorphic on a common disk $|t|<r_0$, with the indicated zero jets and with
$$
 \sup_{|t|<r_0}|H(t)|+
        \int_{|t|>r_0/2}\big(1+|t|^{4m}\big)|H(t)|\,dt
                                      \le C^m .                  \tag{SM.4}
$$
Here $0<r_0<1$ and $C$ are independent of the list and grade. In the construction $H$ can be entire and real on the real axis. Every fixed real derivative of order $a$ has bound $C_a m^{C_a} C^m$ with a base $C$ independent of $a$. One can instead require support in $[-1,1]$ and analyticity on a common smaller disk only.

The lower bound includes a single active row surrounded by the other prescribed zeros. In particular if a common number $p=p(m)$ of indices $\ell$ at each moment tends to infinity, the corresponding high pulse with bounded analytic cost has high label size at most $\exp(C_0m-c_0mp)$ times its cost norm, with the precise version in SM4. Conversely **bounded** log multiplicity is compatible with a common radius and summable costs for high-only labels of at most exponential growth, as in SM5.

## SM2. Necessity by removing the poles

Let $B$ be the left side of (SM.4), with no presupposed bound. For either sign the function
$$
                         F(z)=\sin(\pi z)\mathcal M_\pm(z)
$$
is holomorphic on each disk $|z-i|\le em$ centered at an index $i=0,\ldots,m$, where $i$ throughout SM denotes an integer index. On the union of these disks it satisfies
$$
                         |F(z)|\le C_1^m B .                      \tag{SM.5}
$$
In fact put $r=r_0/2$. At $0<t<r$ use the Taylor series $\sum a_j t^j$ with $|a_j|\le B r_0^{-j}$. The continued integrals are $a_j r^{j+1-z}/(j+1-z)$. After multiplication by $\sin(\pi z)$ each pole is removable, with the ratio bounded by $C e^{\pi |\Im z|}$ also near the integer. The resulting geometric series is bounded as claimed. The outer part is absolutely convergent with that bound by (SM.4), since $\Re z\ge-em>-4m$. This proof works with arbitrary jets, and the residue of $\mathcal M_\pm$ at a positive integer $j+1$ is $-a_j$ with its own sign incorporated in $a_j$.

For (SM.3) take all entries zero except the highest derivative at a chosen positive-side index $i$, namely $b^+_{i,p_i-1}=1$. In the plus function $F$ the coefficient of $(z-i)^{p_i}$ has absolute value $\pi$. The function has zeros of orders at least $p_j+1$ at the other indices. Divide on the disk $|z-i|<em$ by the $p_i$ factors $(z-i)/(em)$ and by the disk Blaschke factors of those other zeros. Their moduli are one at the boundary, and a factor for $j$ has modulus $|j-i|/(em)$ at the center. The maximum principle gives
$$
         \pi(em)^{p_i}\prod_{j\ne i}
              \left(\frac{em}{|j-i|}\right)^{p_j+1}
                             \le C_1^m B .
$$
This proves the necessity including the dependence on the multiplicity at the target. Only one of the two real sides was needed.

## SM3. Sufficiency for an entire signed profile

Assume $\Lambda_m\le C_2m$. In particular $N=\sum_i p_i=O(m)$ and $p_i\log(em)\le C_2m$. Decompose the two signed inputs into an even and an odd polynomial after a common factor $t^{m+4}$. Explicitly, use the signed forms
$$
             H_\alpha(t)=t^{m+4+\alpha}
                        \sum_{j=0}^{D-1}c_j t^{2j},
                   \qquad \alpha=0,1,\qquad D=N+m .              \tag{SM.6}
$$
The two projections of the desired positive and negative arrays for the positive restrictions of $H_\alpha$ are $(b^+ +(-1)^{m+4+\alpha}b^-)/2$. First compute the moments on $0<t<1$ only. For either projection put
$$
     x_i=m+5+\alpha-i,\qquad
     R(x)=\sum_{j=0}^{D-1}\frac{c_j}{x+2j},\qquad
                      D_0(x)=\prod_{j=0}^{D-1}(x+2j).
$$
The moment at $i$ is $R(x_i)$, with $\ell$ derivatives in (SM.3) costing the sign $(-1)^\ell$. We require $R=P/D_0$ with $\deg P<N$. Let $g_i(x)$ be the data polynomial of the first $p_i$ Taylor coefficients of $R$ at $x_i$, including the indicated signs. Define
$$
   B_i(x)=\prod_{j\ne i}
                      \left(\frac{x-x_j}{x_i-x_j}\right)^{p_j},
 \qquad
   P(x)=\sum_i B_i(x)\,
          \operatorname{Tay}_{x_i}^{p_i-1}
                              \left(\frac{D_0g_i}{B_i}\right)(x).
                                                                  \tag{SM.7}
$$
This is ordinary polynomial interpolation with repeated nodes. It has the prescribed degree and all the required congruences. The residues are $c_j=P(-2j)/D_0'(-2j)$.

We check the size since a generic bound for an inverse matrix would not suffice. On $|x-x_i|\le1/3$, $|B_i|^{-1}\le (3/2)^N$, $|D_0|\le(Cm)^D$ and the data polynomial is bounded by two. At $-2j$ the absolute value of $B_i$ is bounded by $C^N e^{\Lambda_m}$ from (SM.1) since each numerator is at most $Cm$. The evaluation of each Taylor polynomial from the disk costs at most $C^{p_i}(em)^{p_i}$ times its disk bound by Cauchy's estimate. This is at most exponential in $m$ times that bound. Finally
$$
                 |D_0'(-2j)|=2^{D-1}j!(D-1-j)!
                         \ge (D-1)!
$$
by the binomial bound. As $D\asymp m$, this cancels the $m^D$ cost up to an exponential. Hence $|c_j|\le C_3^m$.

Crucially, $R(x)=O(x^{-m-1})$ at infinity by the degree choice. Its expansion there gives $\sum_j c_j(2j)^k=0$ for $0\le k<m$. Thus the polynomial in (SM.6) vanishes to order at least $m$ at $1$ and at $-1$. On $|t-1|\le\epsilon$ it is bounded by $(C_4\epsilon)^m$, and likewise at $-1$. This follows by the Taylor series there and the exponential bound on the disk of radius one about that point. Constants here do not depend on small $\epsilon$.

Multiply the sum of (SM.6) by the even entire function $\exp(-t^{2Lm})$ with a fixed sufficiently large integer $L$. The induced linear operator on data differs from the identity by less than $1/2$ in maximum norm. Here are estimates uniform on its unit ball.

* On $0<t<1-\epsilon$ use $|1-\exp(-t^{2Lm})|\le (1-\epsilon)^{2Lm}$. After multiplication by $t^{-i}$ the polynomial has bound $C^m t^4$, and $\int_0^1 t^4|\log t|^\ell/\ell!\,dt\le1$. This contribution is small on taking $L$ large after $\epsilon$.
* On $|t-1|\le\epsilon$ use the order-$m$ zero. The factors $t^{-i}$ cost at most $(1-\epsilon)^{-m}$ and $|\log t|^\ell/\ell!$ is uniformly bounded. This part is arbitrarily small on taking $\epsilon$ small first.
* On $t>1+\epsilon$ the polynomial and weights have bound $C^m t^{C m}$ since $(\log t)^\ell/\ell!\le t$. Increasing $L$ makes the tail integral with $\exp(-t^{2Lm})$ arbitrarily small, also including the extra real norm weight $t^{4m}$. For instance keep one half of the exponential as an integrable bound and use $t^{2Lm}/2\gg m(1+\log t)$ for the other half, uniformly on this interval.

The negative side is handled by the same parity projection. Invert this data operator by its Neumann series, which costs at most two. The profiles are entire, have the prescribed jets zero, and satisfy (SM.4), for instance at $r_0=1/2$. For each fixed $a$, real derivatives through that order have bound $C_a m^{C_a} C^m$ with a common base $C$. On $|t|\le2$ use the polynomial coefficient and degree bounds and differentiate the exponential, keeping each fixed power of $|t|^{2Lm}$ together with a fraction of its exponential for $|t|\ge1$. On $|t|\ge2$ the remaining exponential also pays for the polynomial. For compactly supported profiles instead multiply (SM.6) by a fixed smooth even cutoff equal to one up to $1-\epsilon$ and zero outside $[-1,1]$. The endpoint estimate alone proves the same invertibility, and the derivative costs have the stated form. This proves Theorem SM.

## SM4. Consequence for the large separate log tables

For a high pulse as in N2, in a signed graph parameter with prescribed table (K.4), the jets below $m-1$ are zero. On each side all moments at indices $i\le m-6$ vanish through the specified $k_m$ log powers. Suppose the norm on the left of (SM.4) is $B$, using a fixed scaling if needed. Then all high labels at indices $m-5,\ldots,m$, including their constant finite parts, and all prescribed jet coefficients through $m+3$, have size at most
$$
                           C^m B \exp[-c m(k_m+1)].              \tag{SM.8}
$$
Here the constants use the common signed disk and the fixed scaling. The statement is for sufficiently large $m$. In fact (SM.5) holds also on the disk of radius $m$ about the index $m$ and $F$ has zeros of order at least $k_m+2$ at each integer $i$ between $m/2$ and $3m/4$. The jet restriction ensures the integrals are regular there. On a disk of radius ten about $m$, each corresponding Blaschke factor has modulus below $3/4$ for large $m$. Divide them out as in SM2 and use Cauchy's estimate on smaller disks. The residues and constant finite parts are bounded by fixed multiples of the pointwise bounds on $F,F'$ at the indicated indices, using the simple zeros of $\sin\pi z$. The equality of a constant finite part and the constant Laurent coefficient follows by integrating each Taylor monomial from a real cutoff to a fixed upper endpoint and taking its cutoff-independent term, as in ST3. This proves (SM.8). Scaling the parameter introduces a fixed exponential in $m$ and a fixed multiple of each residue in the transformation of finite parts, harmless here.

Thus if $k_m$ grows without bound, such a separate table cannot implement even one high label of size bounded below by $c_1^{-m}$ along those grades with a merely exponential bound on $B$. This applies also to angularly varying data, by taking any fixed angular evaluation, and to a sum of terms implementing that whole high table independently of a common background. For compactly supported pulses on a fixed finite interval the weighted integral in (SM.4) itself costs at most a fixed exponential times the ordinary supremum norm. The conclusion does not require a particular radial basis.

## SM5. A signed analytic implementation with a compressed number of labels

For comparison let $k_m\le K_0$ be bounded. Prescribe in (K.4) zero moments at every index through $m-6$ including all the indicated log powers, arbitrary high labels at $m-5,\ldots,m$ up to size $C_0^m$, and arbitrary signed jets through $m+3$ starting at $m-1$ up to size $C_0^m$. Use constant finite parts as in K2. The following construction has **summable costs on one fixed real and complex scale** for these separate tables. The same proof is linear in the input arrays, so it works with a fixed angular Banach norm of the scalar amplitudes by the same absolute estimates, with an exponential enlargement of constants for the mode count of the finite table.

Choose $0<\delta<1$ small and use a pulse $h(s)=\delta^{m-6}H(s/\delta)$ in the signed variable. To impose a jet $v_q s^q$ first include in $H$ the function
$$
                  \delta^{q-m+6} v_q\,t^q\exp(-t^{2Lm}).
$$
It imposes just this jet through $m+3$. On $0<t<1$ subtract $t^q$ from the profile before integration. The factor $1-\exp(-t^{2Lm})$ gains at least $t^{2Lm}$ near zero. The remaining monomial has normalized integrals bounded by a fixed constant for the requested indices or, when $q=m-1$ and the index is $m$, constant finite part zero on $(0,1)$. The tail is bounded as in SM3. Consequently all these contributions to the scaled tables are bounded by $C^m$ per input jet amplitude. Under the return to $s$, the Mellin factor is $\delta^{m-5-z}$. Thus at indices $i\ge m-5$ the desired scaled moments pay at most a constant for the power of $\delta$ after division by $\delta^{m-5-i}$. The transformations of the finitely many log powers and the additional constant terms from a pole use only a fixed polynomial in $1+|\log\delta|$ by the Laurent expansion of this factor. At the lower indices the target remains zero. Subtract the known jet contributions and use SM3 for the rest. Its corrections vanish through order $m+3$.

We obtain a pulse with real derivative bounds through each fixed order $a$ and complex bound on $|s|\le\delta/2$ controlled by
$$
              C_a m^{C_a}\,(1+|\log\delta|)^C
                              \delta^{m-6-a}\,C_*^m,            \tag{SM.9}
$$
where $C_*$ is independent of $a,m,\delta$. The early finitely many indices can be treated separately. Choosing $\delta C_*<1$ gives the asserted summability, including each fixed real derivative. The same calculation with the fixed cutoff instead of the exponential is available when global analyticity outside the common edge disk is not wanted.

There are two limits to this conclusion. First, the entire profiles on the full real line control the table exactly, but a distant change of chart, truncation or extension on a finite physical wall must still be accounted for in the true response. Second, arbitrary reduction of the log moment constraints in K2 is **not justified** by this construction. Nor is divergence of their required number for a minimal physical inverse asserted. The true equations in K3 use linear combinations of moments, cylinder terms, individual field responses and a bulk remainder. The obstruction (SM.8) is to a separate interpolation prescription. To use (SM.9) for a physical construction one would need to invert the actual combined responses with an exponential bound and retain an analytic summable cost after retuning. This chapter isolates why simply letting the independent log tables grow, even with signed analytic pulses, does not give that argument.
