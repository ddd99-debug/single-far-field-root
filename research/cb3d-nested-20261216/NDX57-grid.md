# NDX57-03. Actual high profiles on a low path of vanishing diameter, with the full radial correction

This representation is for the actual one-sheet finite expanding solution. Its error is a vanishing fraction of an explicit absolute spectral sum, which can be much larger than the functions themselves. It does not suppose that the radiation has a finite modal representation.

Let $x=x(s)$ be a low radial leg and its bounded hyperbolic adjustments, as in NDX57-02, with physical diameter $D_n=o(1)$ and lengths bounded by a polynomial in $n$. Choose $x_*$ on the leg. The physical paths used below from $x_*$ to these low positions stay in this low set and have the indicated length bound. By N444 and distortion this is available for the real leg and fixed small angular disks about its points. Fix the sign $h$ of the real $k/2$ in N466 and a determination of $G$ on this product. Use $\sigma=\pm1$ and
\[
           v=n^2\eta,\qquad \eta=i\sigma\tau,\qquad
       0<r\le\Re\tau\le R,\qquad |\Im\tau|\le C_0/n.               \tag{1}
\]
It suffices that the low set is in the usual small physical disk. Assume the earlier short price along the accesses to every point in it is at most $\beta n+o(n)$ with $\beta\ge0$, including both determinations. Suppose in addition there is a price excess
\[
           |G(x_e,v_e)|\ge e^{(\beta+\varepsilon)n}                 \tag{2}
\]
somewhere on the same product in (1), $\varepsilon>0$ fixed. N454 applies on the needed extensions of the high sector. For example at a genuine zero (2) is a corresponding excess for the prescribed plane. Fixed small enlargements of (1) will be used below, and can be included from the start.

For a sufficiently small **fixed** $\gamma>0$ there is a grid $p_{j,n}$ of $O(n)$ points in a fixed bounded real interval, constants $C_{j,n}$, and
\[
          b_j=\sigma(p_{j,n}-i\gamma),\quad
          a_j=h^2/b_j,\quad
          E(x)=\sum_j |C_{j,n}|\,e^{n\Re(a_j(x-x_*))}
\]
such that, uniformly on the product (1),
\[
 \begin{split}
   E(x)&\ge e^{(\beta+\varepsilon/2)n},\\
   G(x,v)&=\sum_j C_{j,n}e^{n a_j(x-x_*)+ b_j v/n}
                  + O(n^{-3}E(x)e^{\gamma n\Re\tau}).             \tag{3}
 \end{split}
\]
The individual terms before dropping the radial corrections solve the actual mixed equation with exponentially small residuals. The grid width and constants are fixed independent of $n$, without any lower bound on its frequency spacing. The coefficients can be taken with
\[
   \sum |C_{j,n}|\le C\sqrt n\,
           \sup_{u\in I} e^{-\gamma n u}|G(x_*,i\sigma n^2 u)|        \tag{4}
\]
on a fixed bounded interval $I\Subset(0,\infty)$ containing $[r,R]$. The same hypotheses and conclusion are valid with a different high interval and a larger fixed $C_0$. The argument uses finite Fourier synthesis on an interval as a device for deriving (3), and never replaces the actual zero equation by a truncated zero equation.

## 1. The trace on one low fiber

First select $0<r_0<r/4$ so small that by N454 one has log upper bound $(\beta+\varepsilon/16)n$ on the product of the low set and $v_a=i\sigma r_0 n^2$. Here the extra log in N454 is $C\sqrt{r_0}n+o(n)$, using also the polynomial length bound for the earlier radial access. Take $I$ an enlargement of $[r_0,R]$ strictly inside the positive axis, and choose $\gamma$ so small that $\gamma\max I<\varepsilon/8$. On some fixed complex neighborhood of $I$ the function
\[
            f_n(u)=e^{-\gamma n u}G(x_*,i\sigma n^2 u)
\]
is holomorphic and bounded by $\exp(C n)$. This is N454 on the real-centered sector, with the actual high determination; the low access from a fixed compact position has polynomial length by N444. We may shrink the neighborhood to make it simply connected and avoid all short positions.

There is a trigonometric polynomial $\sum C_{j,n}e^{i n p_{j,n}u}$ of degree $O(n)$, fixed period $L>2|I|$, frequencies $n p_{j,n}=2\pi j/L$, with (4) and exponentially small **absolute** error on the required complex strip over $[r_0,R]$ (widen $I$ and use an interior interval still containing $[r_0,R]$). Here is a direct construction. Multiply $f_n$ by a real cutoff supported in $I$, equal to 1 on a fixed neighborhood of $[r_0,R]$. Construct it by convolving an interval indicator with $2n+2$ normalized boxes of radius $c/n$ for sufficiently small fixed $c$. Its derivatives through order $n$ have suprema at most $(C n)^j$ at order $j$, by differentiating distinct boxes. Cauchy bounds for $f_n$ on $I$ through that order and the product rule give $e^{C n}(C n)^n$ at order $n$. Extend periodically and keep $|j|\le K n$ for sufficiently large fixed $K$. The omitted sum on the real interval is at most $e^{-2n}$ by $n$ integrations by parts and summation of $(C n/|j|)^n e^{C n}$. Orthogonality and Cauchy–Schwarz give (4). The error between the analytic $f_n$ and the retained polynomial has log upper bound $C_K n$ in a fixed complex neighborhood of $[r_0,R]$. On each fixed small upper or lower half-disk about a real point of this interval, the diameter error is $e^{-2n}$. The harmonic measure of the curved part at vertical distance $O(1/n)$ above the center is $O(1/n)$ by the half-disk Poisson formula, or reflection of that bounded harmonic measure across the middle diameter and the interior gradient bound. The two-constants principle gives error at most $e^{-n}$ on the strip in (1) extended down to $r_0$. This proves the assertion.

## 2. The radial correction at all these frequencies

Abbreviate $b=b_j$, $a=a_j$. They are uniformly bounded and bounded away from zero. On a fixed low-coordinate neighborhood about $x_*$ and $\eta$ in a fixed complex neighborhood of $i\sigma[r_0,R]$, use the ansatz
\[
        e^{n a(x-x_*)+n b\eta}\,(1+JY),\qquad
                 JY(x,\eta)=\int_{x_*}^x Y(u,\eta)\,du.
\]
This is a local **comparison** function, so the integral is through the analytic low neighborhood, even if it includes missing points of the actual domain. It vanishes at the initial point in the sense $JY(x_*,\eta)=0$. The true equation is solved when
\[
 \begin{split}
 Y&=Q+\mathcal T Y,\qquad Q=\frac{n}{4b(x-n^2\eta)^2},\\
 \mathcal T Y&=Q JY-\frac{a}{b}J\partial_\eta Y
                                  -\frac{1}{bn}\partial_\eta Y .
 \end{split}                                                        \tag{5}
\]
Indeed applying $\partial_x\partial_v-h^2-1/(4(x-v)^2)$ to the ansatz gives its exponential times $(b/n)(Y-Q-\mathcal T Y)$ because $ab=h^2$. In particular $Q=O(n^{-3})$. The $n^{-1}$ on the differentiated **nonintegrated** term is important.

For some fixed small $\kappa>0$ use $Y=\sum_{m=0}^{N-1}\mathcal T^m Q$, $N=\lfloor\kappa n\rfloor$. On a fixed sufficiently small low disk the following estimates hold uniformly on a slightly smaller high neighborhood:
\[
              |Y|\le C n^{-3},\qquad |\mathcal T^N Q|\le e^{-c n}.
                                                                    \tag{6}
\]
To see this, estimate an individual iterate of length $m$ by shrinking the fixed high neighborhood in $m$ equal increments, giving a derivative price $C m$ at each step. In a term with $l$ occurrences of $J$ the nested straight low integrals cost $|x-x_*|^l/l!$ including the intermediate analytic factors. This follows by induction for the radial majorant, since Cauchy is at fixed low argument. The remaining $m-l$ terms each have price $C m/n$. Thus the bound after summing the choices is
\[
    C n^{-3} C_1^m
        \sum_{l=0}^m\binom{m}{l}
              \frac{(m|x-x_*|)^l}{l!}(m/n)^{m-l}
       \le C n^{-3}
            [C_2(|x-x_*|+m/n)]^m.
\]
Here $m^l/l!\le e^m$ and nonderivative $QJ$ terms are harmless. Taking the low disk and $\kappa$ sufficiently small proves (6). For large $n$ the entire low path lies inside by $D_n=o(1)$. Denote by $W$ the resulting sum of the corrected terms with coefficients $C_{j,n}$. Its initial trace at $x_*$ is the Fourier approximation already obtained. On the low path and (1) extended to $r_0$ its residual is bounded by
\[
          e^{-c n} E(x_*)\exp(\gamma n\Re\tau+o(n)),                \tag{7}
\]
since $E(x)/E(x_*)$ lies between $e^{-C nD_n}$ and $e^{C nD_n}$ whenever $E(x_*)>0$. The upper bound itself also holds if all coefficients vanish.

## 3. Actual transfer and the normalization of the error

At each test point take the low path from $x_*$ to $x$ and a straight high path from $v_a$ to $v$, so $\Re\tau$ is nondecreasing. On the full product the true Riemann kernel of NAP36-2, together with its derivatives on the initial legs, has bound
\[
                \operatorname{poly}(n)\exp(C n\sqrt{D_n})
                                     =e^{o(n)}.                    \tag{8}
\]
The high-variable scale is $n^2$ and the low diameter is $D_n$; the cross ratio in that formula is $O(D_n/n^2)$ because the entire high path stays at modulus at least $r_0 n^2$. Thus the regular series gives (8), including polynomial factors from differentiation. This is an ordinary rectangle, without extending unknown triangular past values by zero. Non-simple low paths cause no ambiguity, by integrating on parameter intervals and using the regular kernel. For the residual formula apply (3) of NAP36-2 to the difference with the additional area integral of the kernel times the residual. It follows by the same divergence identity with the field equation's right side retained.

The initial trace of $G-W$ on $x=x_*$ costs at most $e^{-n+\gamma n\Re\tau}$ by §1. On $v=v_a$ its cost is bounded by
\[
          e^{(\beta+\varepsilon/16)n}
                        + E(x_*)e^{\gamma n r_0+o(n)}.
\]
Using (7), (8) and the polynomial lengths gives for $\Re\tau\ge r$
\[
 |G-W|\le e^{(\beta+\varepsilon/8)n}
       + e^{-c' n}E(x_*) e^{\gamma n\Re\tau}
       + e^{-n+o(n)}e^{\gamma n\Re\tau},                            \tag{9}
\]
decreasing $c'>0$ to use $\gamma(r-r_0)>0$. At $(x_e,v_e)$ we have $|W|\le C E(x_*)e^{\gamma n\Re\tau_e+o(n)}$ by (6). Hence (2), (9) force $E(x_*)\ge e^{(\beta+3\varepsilon/4)n}$ for large $n$. This proves the claimed uniform lower bound for $E(x)$ and shows the right side of (9) is exponentially small relative to $E(x)e^{\gamma n\Re\tau}$. Dropping $JY$ in the corrected terms costs only $O(n^{-3})$ on the same relative scale by (6). This proves (3).

The actual short premise, prescribed pure high-variable estimates of N454 and true excess are essential here. An R998 type additional entire input of linear high type cannot be put in the $e^{Cn}$ bound for $f_n$ on the macroscopic high neighborhood. The argument does not assert that small error relative to the absolute sum in (3) gives small error relative to a cancelling pressure.
