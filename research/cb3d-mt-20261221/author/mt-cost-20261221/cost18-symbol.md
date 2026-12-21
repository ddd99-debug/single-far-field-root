# Finite pressure rows in the presence of the whole real return

Use the circular construction with the choice $\alpha_{\rm wall}=0,\ d=1/(4b^2),\ E=0,\ \mu=d/30$ of (PC1)–(PC2). Here $d$ in (PC2) is the cubic graph parameter. The letters $\alpha,\beta$ below are slopes of individual phase functions. This chapter gives the finite high-frequency matrix on **genuine mirror-even auxiliary solutions**. The weighted estimates transferring a sufficiently long local expansion to the actual return are a separate step. All pressure derivatives to be fixed are finite in transverse order, on the entire circle. This calculation does not identify a physical second phase to infinite order.

## 1. Pressure ratio and the angle

Let $T$ be the new analytic comparison with $T(0,t)/\sqrt b=t^2/2+(d-\nu_0/24)t^4$, $\nu_0=1+1/(4b^2)$ and zero $x$ derivative. Its graph is $a=d u^3+O(u^4)$ because $\Re(t+ix)^4=-u^4$ on $a=0$. Use the formal lift of the second phase with conjugated leading term $\sqrt b\,p(\theta)au$,
$$
               p(\theta)=\epsilon\cos\theta,\qquad\epsilon\ne0.   \tag{OS1}
$$
The absence of an obstruction at degree six and the later scalar inverses are the constant lower-coefficient case of (PC2). For each fixed $N$ the formal pressure jet through order $N$ uses only finitely many wall coefficients. Indeed to fix the homogeneous terms through $N+1$ one uses the trace equations through $N+5$, since a free harmonic coefficient at degree $j$ is fixed at $j+4$. Keep the actual real return and variations fixed to a sufficiently higher order by including more even low tests in (RG3). The reference is rotational so all these second-phase pressure targets have the single factor $p(\theta)$. They are attainable as local comparison data by analytic zero-trace Cauchy solutions with pressure equal to a polynomial with these jets. The Cauchy solution then has the required field jets by the equation.

The ratio on the wall, using unit normal pressures or corresponding transverse derivatives of the two conjugated fields, is
$$
         r(u,\theta)=p(\theta)-\frac{p''(\theta)}{12b^2}u^2+O(u^3).
                                                                    \tag{OS2}
$$
For amplitude $P$ the terms of degree two and four divided by $\sqrt b$ are
$$
       P au,\qquad
       -d P\Re(u+ia)^4-\frac{(a^2+u^2)au}{12}
                         (\nu_0 P+b^{-2}P'').
$$
Degree three vanishes by the unchanged tangent and vanishing quadratic graph term. Differentiate in $a$, substitute $a=d u^3+O(u^4)$ and divide by the case $P=1$. The factors from the normal and $\rho^{-1/2}$ cancel by zero trace. The physical real pressure itself begins $u-u^2/(2\sqrt2 b)$. Thus prescribing just $u\cos\theta$ and one last power generally fails at low order. Use the actual formal pressure coefficients instead. One may increase $N$ to at least three for smaller objectives.

Reflection in $y$ cannot force oddness of a fixed real projection since it preserves the nonzero incident sinusoid. For a body invariant under $z\mapsto2z_0-z$, oddness of a real projection would require $\Re(\eta e^{iz_0})=0$ by the far asymptotic. The even part of the total has incident $e^{iz_0}\cos(z-z_0)$, outgoing correction and zero wall trace. Its correction times $\eta$ would be purely imaginary, hence zero by outgoing flux and Rellich. The entire wall cannot lie in the nodal planes of that cosine. If an oblique angular reflection produces two independent plane directions, keep the two phases at arbitrary prescribed values on a line going to infinity to rule out cancellation as well. The symbol below uses no division by $p$ or by its real derivative.

## 2. Actual separated controls

Use the isothermal meridian coordinates (AR4)–(AR5) for the new reference. In $\rho+i x=g(U-iA)$ let $g$ be analytic continuation of the arclength parametrization in the metric of length divided by $\rho$ on the reference curve. Take $g(0)=b,\ g'(0)=b(1+i)/\sqrt2$. The conjugated equation for $Y=\sqrt\rho\,\mathcal U$ is
$$
     (\partial_A^2+\partial_U^2+v(A,U)\partial_\theta^2+w(A,U))Y=0,
       \qquad v=|g'|^2/\rho^2,\qquad w=|g'|^2(1+1/(4\rho^2)).
$$
Here $v(0,U)=1$ and $c=v_A(0,0)=-\sqrt2$ since the curvature at the seam is zero. The ratio in these coordinates is $p+O(U^2)$. No global rotational symmetry of the actual material is assumed.

Put $h=1/n$ for angular number $n>0$. Use slopes $\alpha,\beta>0$ with $\alpha^2+\beta^2=1$ in a small open subarc of $\alpha>\beta$ as close to the diagonal as desired. Write $\zeta=(\alpha+\beta)/\sqrt2$, $\xi=(\alpha-\beta)/\sqrt2$. Take exact real solutions
$$
 \begin{split}
   J_n(x,t)&=2\cosh(\xi x/(hb)) Z_n(t),\qquad Z_n(0)=1,\\
   h^2 Z_n''&=\left((b+t)^{-2}-\xi^2/b^2
                  -h^2(1+1/(4(b+t)^2))\right) Z_n .             \tag{OS3}
 \end{split}
$$
Then $J_ne^{in\theta}$ is conjugated Helmholtz and exactly mirror even. On a fixed small tube there is a smooth expansion through every fixed order
$$
 Z_n(t)=e^{-\phi(t)/h}\left(a_0(t)+ha_1(t)+\cdots\right),
       \qquad \phi(t)=\int_0^t\sqrt{(b+s)^{-2}-\xi^2/b^2}\,ds ,
$$
with $a_0(0)=1$ and the other $a_i(0)=0$. For existence use $s=\phi(t)$ and the substitution $D=(\phi')^{1/2} Z_n$ giving $D_{ss}=(h^{-2}+q_*(s))D$. Extend the smooth $q_*$ past the upper end with compact support. Before normalization the solution $D=e^{-s/h}a$ is given by
$$
      a(s)=1+\frac h2\int_s^\infty(1-e^{-2(v'-s)/h})
                                       q_*(v')a(v')\,dv' .
$$
This is a contraction in every fixed smooth order at small $h$, differentiating in the $v'-s$ representation. Iteration and Taylor expansion of the exponential convolution with integral remainder give the claimed expansion. The jets at zero of its coefficients are rational functions of $\xi,\zeta$ regular when $\zeta\ne0$. Indeed the transport recursion from (OS3) divides only by $2\phi'(0)$ when successively computing derivatives at zero.

Each branch in (OS3) has factor $e^{-S/h}$ with $S=\phi(t)\mp \xi x/b$. On the first branch put $\beta(U)=S_U(U,0),\ \alpha(U)=S_A(U,0)$. At zero these are $\beta,\alpha$, interchanged on the other branch. Since $S_A^2+S_U^2=v$,
$$
 \alpha(U)=\alpha+\frac{c}{2\sigma}U+O((|\alpha|+|U|)^2),\qquad
 \beta(U)=\sigma+O((|\alpha|+|U|)^2)                              \tag{OS4}
$$
near $\alpha=0,\ \beta=\sigma$ for $\sigma=1,-1$. Indeed differentiate the phase equation in $A$ and use $S_{UA}(U,0)=\alpha'(U)$. The $S_{AA}$ jet stays finite. These expansions at $\beta=-1$ refer only to rational continuation of finite symbol coefficients. The physical controls only use the original positive subarc.

Require a linear combination of the $J_n$ to have zero transverse jet through a chosen degree $D_*$. It suffices to kill $(h\partial_t)^l J_n(0,0)$ for $0\le l\le D_*$ by evenness and the equation. These rows are regular at both points in (OS4) and have leading columns $2(-\zeta/b)^l$. A fixed list of $D_*+1$ distinct $\zeta$ thus gives a uniformly invertible moment matrix. Exact zeros will be imposed below.

## 3. Shape derivative and its local expansion

Suppose the real root is used explicitly near the seam with an independent homogeneous input as in (EB9). Add $J$ to its real defining field inside that chart, including it in the real auxiliary data where the zero-trace analytic remainder is formed. At fixed homogeneous input an incremental $J$ gives the displacement in $A$
$$
       \dot H=-J/P_F,\qquad P_F=\partial_A Y_{\rm root}
                         \quad\text{on the graph}.
$$
Here $J$ is evaluated on the graph, and $P_F$ has a simple zero at $U=0$. The Eulerian variation of the imaginary field consequently has Dirichlet datum $rJ$ with $r=(\partial_A Y_G)/P_F$. With $D_*$ large the terms converting the Eulerian pressure derivative to a material derivative vanish through every order tested, since $\dot H$ vanishes through $D_*-1$. The controls act only on the real field and on this geometry locally. This calculation uses the genuine imaginary pressure of the trial solve. To use (OS2) **at all trial inputs**, the actual trial pressure must obey the assigned low constraints there, or one needs an equivalent elimination of the mismatch terms. A final-point identity alone does not suffice.

Use rows
$$
    \mathscr D^e(1-\mathscr D^2)^q(-h\partial_A)\dot Y_G
      \ \text{at }U=A=0,\qquad
    \mathscr D=-h\partial_U,\quad
    e=0,1,\quad 0\le q\le q_e=\lfloor(N-e)/2\rfloor .            \tag{OS5}
$$
They are invertible triangular combinations of the normalized pressure rows through $N$. Use of $\partial_A Y_G$ instead of physical normal pressure means multiplication by a nonvanishing known smooth factor in the pressure coordinates **before** forming (OS5). In a Fourier output at number $m$ its own $1/|m|$ can replace $h$ as described below.

First use the fixed Taylor coefficients of the reference wall and of the assigned pressure ratio to any required finite order. After this step we specify the accuracy needed of all remainders. For angular input $n$ and output $n+\ell$, write $r_\ell$ for the coefficient of ratio frequency $\ell$, with $r_\ell(U)=p_\ell+O(U^2)$. Treat each exponential branch separately. Write $j(U,h)$ for its boundary trace, with $j(0;h)=1$. Put $y=A/h$. Factoring out $j$, the operator for this mode after multiplication by $h^2$ is
$$
 \partial_y^2-(1-\mathscr D_j^2)-
                (v(hy,U)-1)-(2\ell h+\ell^2h^2)v(hy,U)
                        +h^2w(hy,U),\quad
  \mathscr D_j=j^{-1}\mathscr D j=\beta(U)-h\partial_U+O(h).
                                                                    \tag{OS6}
$$
The last $O(h)$ is a multiplication series with smooth coefficients. The boundary value after division is $r_\ell$. The decaying formal solution in $y$ is obtained recursively at each order in $h$ as $e^{-\alpha(U)y}$ times a polynomial in $y$. At order zero this has amplitude $r_\ell$. At every later order solve the inhomogeneous equation with zero boundary value by the inverse of $\partial_y^2-\alpha(U)^2$ in this class. Equivalently solve $P''-2\alpha(U)P'=Q$, $P(0)=0$, on polynomials. It is a finite triangular operation dividing only by powers of $\alpha(U)$. At $U=0$ all coefficients needed in (OS5) are rational in $\alpha,\beta$ for a finite ratio jet independent of slopes. On the other branch the divisors are powers of $\beta$, so there is no pole at either point of (OS4).

Subtract the local answer for the boundary coefficient $p_\ell$ with shift **zero**, keeping the output row convention fixed. This is exactly $p_\ell$ times the original branch, relabelled with the output angular frequency, in the local expansion. Indeed the original branch has that trace and its actual expansion in $A=hy$ has the same decaying polynomial form, so the order-by-order uniqueness applies. These terms make zero contribution on summation of the exact zero-jet control, also for the unexpanded reference branch. This subtraction leaves the effects of the shift and the nonconstant part of $r_\ell$.

## 4. Leading Laurent terms after the branch conjugation

Set the weights of $h,\alpha,U,y$ equal to $3,1,1,-1$, respectively. Negative powers of $\alpha(U)$ are allowed. A rigorous interpretation is to replace $\alpha,U,h,y$ by $\delta\alpha,\delta U,\delta^3h,y/\delta$, take $\beta$ on the branch at $\sigma$, and expand in $\delta$ coefficientwise at each order of $h$. This is performed with $\alpha\ne0$ and $U$ close to zero, so the leading coefficient of $\alpha(U)$ is
$$
             t_*=\alpha+\frac{c}{2\sigma}U\ne0.
$$
The rational Laurent calculations at $U=0$ follow by differentiation and setting $U=0$. We use $t_*$ solely as a formal coordinate in this computation.

By (OS4), $1-\mathscr D_j^2$ has weight at least two and its term of weight two is
$$
                  Z=t_*^2+ch\partial_{t_*}.
$$
In fact $1-\beta(U)^2=\alpha(U)^2$, and $2h\beta(U)\partial_U$ gives $ch\partial_{t_*}$. The remaining terms have strictly higher weight. The weight-two part of (OS6) is therefore
$$
             \mathscr L=\partial_y^2-Z-ch y .                    \tag{OS7}
$$
The only weight-three term of the difference between shifted and unshifted operators is $-2\ell h$. The inverse in the polynomial recursion loses precisely two units in the lower bound on weight. This follows directly by the rescaling above of $\partial_y^2-\alpha(U)^2$ and the polynomial solution, whose limit after scaling uses $t_*$ in place of $\alpha(U)$. In particular the unshifted solution starts at weight zero. After the subtraction of §3 the solution has weight at least one, since the nonconstant boundary term starts at two. Its weight-one term is the response to the single constant shift $2\ell h$ applied to the leading unshifted solution. These statements can also be proved inductively in the order of $h$. The leading inverse uses the weight-two operator at $h=0$, and in the equations for later orders the only other weight-two terms are the two terms linear in $h$ of (OS7). In the subtracted problem, the common operator corrections of weight at least three applied to a weight-one difference do not contribute at weight three. Each induction step is triangular in the order of $h$.

Let $\mathcal F_\lambda$ be the boundary operator $-\partial_y$ on the decaying formal solution of $(\mathscr L-\lambda)Y=0$. Its precise interpretation is proved in §5. A normal derivative in (OS5) adds one to weight. Each factor $1-\mathscr D_j^2$ adds at least two, and $\mathscr D_j$ has leading value $\sigma$. Thus the row difference has weight at least
$$
                             w_q=2q+2,
$$
and its complete term of this weight is
$$
  2\ell p_\ell\, h\,\sigma^e
      \left[ Z^q\partial_\lambda\mathcal F_\lambda|_{\lambda=0}
                         \,1\right]_{t_*=\alpha}.                 \tag{OS8}
$$
Replacing $h$ in the **output rows** by $1/(n+\ell)$ modifies $\mathscr D_j$ and $-h\partial_A$ by relative factors $1+O(h)$, so the new terms of $1-\mathscr D_j^2$ have weight at least three. Hence (OS8) is unchanged. In particular it is the angular derivative of the leading pressure ratio which selects these rows. The order-two radial correction in (OS2) contributes at least weight three before applying the $q$ row factors.

## 5. Exact algebra of the leading operator

Put $\delta_*=ch$. The Poisson solution for (OS7) with added $\lambda$ is a differential-operator series in $h$ applied to the boundary datum. Its coefficients are $e^{-\sqrt{t_*^2+\lambda}\,y}$ times polynomials in $y$ with coefficients finite-order differential operators in $t_*$, by the polynomial recursion. Take the square root equal to $t_*$ at $\lambda=0$. Translation in $y$ by $y_0$ replaces $\lambda$ by $\lambda+\delta_* y_0$ and the translated solution is again in the same formal class after expansion. Consequently the solution obeys $\partial_y Y=-\mathcal F_{\lambda+\delta_* y}Y$. Differentiate once and evaluate at zero for arbitrary boundary data to get
$$
     \delta_*\partial_\lambda\mathcal F_\lambda
                  =\mathcal F_\lambda^2-Z-\lambda .              \tag{OS9}
$$
This determines the full series uniquely from its leading coefficient $\sqrt{t_*^2+\lambda}$. Indeed the anticommutator with this nonzero multiplier is invertible on differential operators of each fixed finite order. In decreasing derivative order the diagonal is twice that multiplier. All calculations are local where $t_*\ne0$.

The same anticommutator recursion gives the unique square root $L_\lambda$ of $Z+\lambda$ with that leading term. Its derivative is $\tfrac12 L_\lambda^{-1}$ by differentiating the square equation and applying uniqueness. Thus scalar Laurent substitution in $L_\lambda$ gives
$$
 \mathcal F_\lambda=\mathcal A(Z+\lambda),\qquad
 \mathcal A(s^2)=s+\sum_{m\ge1} a_m\delta_*^m s^{1-3m},
 \qquad \delta_*\,\mathcal A'(\tau)=\mathcal A(\tau)^2-\tau .    \tag{OS10}
$$
This is the scalar Airy expansion of (AR9). The operators being differentiated in the substitution commute with $L_\lambda$. Hence (OS9) proves (OS10) without any choice of a spectral calculus. Also
$$
                      \mathcal A(Z)\,1=t_* ,                     \tag{OS11}
$$
because $e^{-t_* y}$ with boundary one solves (OS7) exactly. In particular treating the branch trace as a constant plane carrier without its variation in $U$ would give the wrong leading operator.

### The negative Laurent coefficients needed

At $\lambda=0$ the operator $L=L_\lambda|_{\lambda=0}$ has weight one, by the square equation and its uniqueness. For every integer $j$, including negative $j$,
$$
        L^j1=t_*^j+\sum_{m\ge1}h^m a_{jm}t_*^{j-3m}.
$$
Indeed the series coefficients are homogeneous by scaling $t_*,h$ with weights one and three, starting with multiplication by $t_*^j$. Thus specialization at $h=1$ is legitimate as a formal Laurent series at $t_*=\infty$. The map from scalar Laurent series bounded above in powers of $s$ to series in $t_*$,
$$
                   s^j\longmapsto (L^j1)|_{h=1},
$$
preserves the highest nonzero power and is injective by triangularity. Products of commuting scalar substitutions agree with the corresponding operator products, before applying the operators to $1$. We need no assertion that evaluation on $1$ is multiplicative.

For $Q\ge0$ the matrix
$$
  \left([t_*^{-r}]\,( Z^q\mathcal A'(Z)1)|_{h=1}
             \right)_{0\le q\le Q,\ 1\le r\le Q+1}                \tag{OS12}
$$
is invertible. Suppose a polynomial $B_1$ of degree at most $Q$ gives a linear dependence. Then $(B_1(Z)\mathcal A'(Z)1)|_{h=1}$ equals a polynomial in $t_*$ of degree at most $2Q-1$ plus $O(t_*^{-Q-2})$. Its polynomial part is exactly
$$
            (P_0(Z)1+P_1(Z)\mathcal A(Z)1)|_{h=1}
$$
for polynomials $P_0,P_1$ of degrees at most $Q-1$, interpreted as zero for $Q=0$. Indeed $Z^l1$ and $Z^l t_*$ are polynomials with distinct leading degrees $2l$ and $2l+1$, and (OS11) applies. The scalar triangularity therefore gives, at $h=1$ and $\tau=s^2$,
$$
          B_1(\tau)\mathcal A'(\tau)-P_1(\tau)\mathcal A(\tau)
                      -P_0(\tau)=O(s^{-Q-2}) .                    \tag{OS13}
$$
The Airy coefficient lemma (AR2) rules this out unless $B_1=0$.

Here are details of that last lemma in the needed form. Write $\mathcal A_\pm$ for the substitutions $\pm s$. The scalar recursion has $a_1=1/4$ and
$$
      2a_m=\frac{4-3m}{2}a_{m-1}-\sum_{i=1}^{m-1}a_i a_{m-i}.
$$
The alternating signs give $|a_m|\ge(3m-4)|a_{m-1}|/4$. Thus neither branch satisfies a nontrivial quadratic or linear equation over $\mathbb C(\tau)$, since a quadratic radical at infinity has a convergent Puiseux series. If $B_1\ne0$, use the scalar formal equations $cy'=-\mathcal A_\pm y$, $c^2 y''=\tau y$. Form the quadratic expression
$$
 \mathcal Q[y]= B_1(cy')^2+cP_1\,y(cy')-(\tau B_1+cP_0)y^2 .
$$
Its values divided by $y^2$ on each branch are $c$ times the left side of (OS13) for that branch, by (OS10). In particular they are nonzero and $O(s^{-Q-2})$. The polarized mixed value divided by $y_+y_-$ differs from their mean by $-B_1(\mathcal A_+-\mathcal A_-)^2/2$, so is nonzero and $O(s^{2Q+2})$. These statements use only formal differentiation of a symbol $y$ with the specified logarithmic derivative.

The coefficient rows of $\mathcal Q,c\partial_\tau\mathcal Q,(c\partial_\tau)^2\mathcal Q$ in $y^2,y(cy'),(cy')^2$ have polynomial determinant $\Delta$. Evaluating them in the two pure columns and one mixed column as above multiplies $\Delta$ by a nonzero constant times $(\mathcal A_+-\mathcal A_-)^3$. In each evaluated column each step down applies $c\partial_\tau-\mathcal A_i-\mathcal A_j$, at worst increasing the upper degree by one. The evaluated determinant is $O(s^{-2Q-4+2Q+2+3})=O(s)$, so $\Delta=O(s^{-2})$ and $\Delta=0$. But dividing the columns by their nonzero first entries and the next two rows respectively by $s,s^2$ gives a leading Vandermonde with parameters $-2,2,0$, because formal differentiation lowers the degree by at least two. This contradiction proves (OS12).

## 6. Finite slope interpolation and the exact powers of frequency

Fix $N\ge3$ and put
$$
                    d_N=\lfloor N/2\rfloor+1 .
$$
For each $e'=0,1$ and $1\le r\le q_{e'}+1$ use the functional on rational functions on the slope circle
$$
    \mathscr L_{e',r}(f)=
            \tfrac12\sum_{\sigma=\pm1}\sigma^{e'}
             [\alpha^{-r}]_{\beta=\sigma\sqrt{1-\alpha^2}} f .
                                                                    \tag{OS14}
$$
There are $N+1$ columns. Fix expansion depth $J_0\ge d_N+2$ or any greater depth required in the application. Work on the finite span of the rational coefficient functions through that depth of the row differences in §3, the moment rows through $D_*$ of §2, and any fixed finite extra terms of the same local expansion. One may include each coefficient of a polynomial in $\ell$ or a finite boundary jet separately. There is no need to select different slopes for different values of these constants. Each $\mathscr L_{e',r}$ on this span is a real linear combination of evaluations on the allowed open subarc. Indeed an element vanishing on that subarc is identically zero as a rational function by the rational parametrization of the circle, so the evaluations span the finite dual. Complex coefficients are handled by complexification. Add slopes as needed for the Vandermonde matrix of §2. For fixed $r,e'$ the resulting combination kills every moment coefficient through $J_0$, by regularity at (OS4). Correct the residual moments **exactly** with the Vandermonde inverse. The coefficients change by $O(h^{J_0+1})$ in the unscaled sum. All slopes are then fixed and there is a common positive margin below one for both physical slopes.

Use the following normalizations, with $D_*=M$ and $N=k$ if the conventions of (BR2)–(BR3) are used. Write $\mathscr J_{e',r,n}$ for the unscaled combination of the actual $J_n$ of (OS3) prescribed by (OS14), including the exact moment correction. Take
$$
 \begin{split}
   J_{n,(e',r)}&=h^{\,1+(d_N-r)/3}\,\mathscr J_{e',r,n},\\
   \text{output }(e,q)&=h^{-(2q+2+d_N)/3}\,
       \mathscr D^e(1-\mathscr D^2)^q(-\partial_A)\dot Y_G(0,0).
 \end{split}                                                       \tag{OS15}
$$
The output here uses the full $-\partial_A$ instead of $-h\partial_A$ because the column has the leading factor $h$. Its remaining row gain is at most $h^{-d_N}$, since $2q+2\le 2d_N$, and every remaining column factor $h^{(d_N-r)/3}$ is bounded. When the output uses its own frequency, the extra ratio of input and output scales for a fixed shift is $1+O(h)$. For a term $h^m\alpha^{-r}$ at a pole of the unscaled calculation the weight inequality is $3m-r\ge2q+2$. Thus the power left over after (OS15) is
$$
                         m-(r+2q+2)/3\ge0.
$$
Every equality term occurs by depth $d_N$, since $r\le d_N$. The worst combined loss is at most $h^{-d_N}$. Since the other branch is regular at (OS4), the surviving constant matrix from (OS8) in these rows and columns is
$$
                      2\ell p_\ell\,
                  \mathbf1_{e=e'}\,\mathcal M_{q,r},
       \qquad \mathcal M_{q,r}
           =[t_*^{-r}]\,(Z^q\mathcal A'(Z)1)|_{h=1}.             \tag{OS16}
$$
The two diagonal blocks of $\mathcal M$ have sizes $q_e+1$ and are invertible by (OS12). All higher weight contributions at a fixed finite depth have at least $h^{1/3}$ left over. The symbol has been computed at actual positive slopes using (OS14) only as finite linear algebra. No glancing or growing waves need be physical inputs. In particular replacing the exact branch conjugation by a constant exponential in $U$ at all orders would miss (OS11) and would not establish (OS16).

## 7. Angular Fredholm property and the accuracy required

For (OS1) the two sidebands in (OS16) have $\ell=1,-1$ and scalar coefficients $\epsilon,-\epsilon$. For negative high input numbers the formulas are conjugated. Take the same angular weight $e^{s_0|n|}\langle n\rangle^m$, $s_0>0$, on the input coefficients of (OS15) and on the resulting row coordinates **after** their indicated multipliers. Here $\langle n\rangle=(1+n^2)^{1/2}$. For the principal finite-band calculation one may use weighted $\ell^1$ or $\ell^2$. On the positive half-line of high frequencies conjugation by this weight gives, modulo a compact operator and the invertible finite blocks in (OS16), the operator
$$
    \epsilon(e^{s_0}S-e^{-s_0}S^*)
       =\epsilon e^{s_0}(I-e^{-2s_0}(S^*)^2)S ,                  \tag{OS17}
$$
where $S$ is the unilateral forward shift and $S^*$ the backward shift. The second factor in parentheses is invertible by geometric series. The polynomial weight ratios for the two shifts tend to one. The negative half-line is determined by reality. This proves Fredholmness of this principal block in real coordinates with finite defect. There is no lower bound on the real function $|p'(\theta)|$ here. Omitting the exponential weight would invalidate (OS17). The bound may depend on $s_0$ and $\epsilon$.

For clarity the deduction for an actual linearization uses the following conditions. Keep the graph and real field jets fixed sufficiently far beyond the needed local expansions, and impose the true assigned low imaginary pressure in the trial solve where the derivative is taken. Use the explicit root shape variation of §3. For the assigned polynomial part of the ratio, only finitely many Taylor terms are needed. In fact terms $U^N$ and higher in the ratio are harmless at the symbolic level since at any fixed positive physical slope the local expansion of their response in the normalized rows (OS5) starts at $h^N$. This follows by using $U=h v'$ in the local Poisson recursion, or by counting one $h$ for each tangential derivative before evaluation at zero. The $U^i$ coefficient, $2\le i<N$, is fixed by the assigned pressure through $N$, with the same two angular harmonics as $p$. These terms obey the strict weight inequality of §4. For a fixed axisymmetric reference the local terms needed through depth $J_0$ involve only jets to bounded order. For example the recursion at step $j$ uses at most $2j$ tangential derivatives of lower data cumulatively, and at most $j$ normal Taylor steps in the coefficients. The additional $N$ row derivatives are finite. One may first choose the depth, then fix all graph and real field jets through a larger finite order, increasing the moment depth $D_*$ accordingly.

The profiles in (OS15) satisfy the size conditions of (BR2). Indeed on a fixed small real box the positive slopes $\alpha,\beta$ can both be kept between $.64$ and $.78$. In physical coordinates at zero the two components of the phase gradient in $(a,u)$ are $(\alpha/b,\beta/b)$, or the interchanged pair. By continuity use lower bound $.6/b$ in $a$ and upper bound $.80/b$ in $u$. All exact finite-size profile coefficients are bounded before the prefactor $h^{1+(d_N-r)/3}$. Equation (OS3) and its expansion give the fixed-order derivative bounds, including the extra factor $h$ in the profiles. On a complex ball of radius $r_*$ about a real point the first-order system for $(Z_n,hZ_n')$ has coefficients bounded by $C/h$ before integration. This and the explicit exponential in $x$ give a further continuation factor at most $C\exp(Cr_*/h)$.

For the remaining terms in a variable trial geometry one must bound errors in the same exponentially weighted output space. An error compact after (OS15) suffices. In particular a norm-small tail estimate $o(h^{d_N})$ before the combined losses suffices for bounded frequency shifts. More generally a compact error estimate must include the transfer between different input and output frequencies and the exact powers there. Merely proving an $O(h^N)$ bound at each fixed input mode without the weighted summability needed by the chosen Banach spaces would not suffice. This applies in particular to the unknown higher terms of $r$ and to cutoff and global responses. If the weighted local expansion has this accuracy, the complete angular block is Fredholm by (OS16)–(OS17), with the remaining finite defect to be handled by local approximation. No claim of a nonlinear calibration follows from a finite symbolic matrix alone.

## 8. Local error at the fixed analytic comparison

This paragraph concerns the center of the derivative with the exact analytic comparisons of §1 and explains the passage to (OS16) by (BR10)–(BR13) there. Take $k=N$, $M=D_*$, $\tau=s_0$. Write $q_{\rm B}$ for the polynomial weight exponent of (BR3) to distinguish it from the row number $q$. The imaginary background in the nonparallel case is a true local solution $G_*$ at the reference with its assigned analytic pressure. It has exactly the harmonics $\ell=\pm1$. The real comparison is $T/\sqrt\rho$. The center uses the unshifted wall. In the second equation the Eulerian derivative with respect to shape is obtained by subtracting the material term $\dot h\,\partial_a G_*$ with the chosen pullback cutoff in the chart of (BR7). Indeed differentiate the change-of-variables identity against interior tests, using the local equation for $G_*$. Thus the derivative solves the homogeneous physical equation on a fixed chart. Its conjugated bottom value is $rJ$ in the inner band, multiplied by the graph cutoff to join to zero variation outside. At the seam the material term makes no contribution to the rows. Other influences through the coupled sphere give homogeneous fields with zero bottom data here, covered by the homogeneous gain of (BR13).

For each positive slope in the finite list and each $\ell=\pm1$, take the formal solution of (OS6) through $J_0=4N+20$ or a larger depth, with boundary value the analytic function $r_\ell(U)$ and with the original factor $j(U,h)$ restored **exactly**. Multiply by the tangential cutoff of (BR7) on the bottom, extended constantly in $A$ on the reference chart, and by a fixed normal cutoff one near $A=0$. The tangential cutoff uses the bottom $u$ as a function of $U$ and is supported in $|u|\le1.11b\tau$. Thus this finite Poisson approximation has exactly the prescribed boundary value. On both branches the normal slope stays above $.6$ and the absolute tangential slope below $.80$ on the small band by choice of slopes and strip. Coefficients of the polynomial expansion and their fixed derivatives are bounded there since the slopes are in a compact positive arc.

For a unit input in a single column in (BR3), restore the factor of (OS15). The residual under the **unscaled** conjugated equation is bounded in each required fixed scaled smooth norm by
$$
 C N_n^{-q_{\rm B}} h^{J_0+(d_N-r)/3}
     \exp\{-\tau n+.80 n |U|-.5n A\}.                            \tag{OS18}
$$
In regions of differentiated cutoff use instead an exponentially small bound after applying the weight of (BR10). To check (OS18), (OS6) has a remainder of order $h^{J_0+1}$ after removing the exponential factors and a fixed polynomial bound in $A/h$. Taylor remainders in $A$ of the smooth coefficients obey that bound with further fixed powers of $A/h$. This follows by direct substitution, expanding $h j_U/j$ to that depth by §2. The polynomial is absorbed by reducing the normal exponent. Multiplication by $h^{-2}$ for the operator and by the column factor gives (OS18). On a physical ball of radius comparable with $1/N_n$ a derivative costs at most $C N_n$ and the same estimate follows in the scaled Hölder norm using one further derivative.

In the small chart $d_*/b$ of (BR10) and $\sqrt{U^2+A^2}$ have ratio between $.995$ and $1.005$ by linearization at zero. The weight $e^{s|n+\ell|}$ pays the entire exponential in (OS18), with strict surplus proportional to $n(|U|+A)$ where $s>0$. For $s=0$ the fixed tangential support and $.80\cdot1.12<1$ again give absolute exponential gain. Derivative supports of the cutoffs are at fixed positive distance from the seam. Thus the near-seam residual is small in (BR10) even with its factor $D_n^{-K}\le C h^{-N-1}$, and other errors are exponentially small. The scaled estimates are unaffected by the smooth coordinate change and conjugation. These are scalar form sources.

Subtract the approximation, using the zero-bottom estimate (BR13) on the residual with the homogeneous remainder on the larger chart. The bounded-domain $H^1$ cost of the actual derivative is controlled by the ordinary separated-source inverse of the fixed mixed system, using the smooth unweighted data. In fact the unweighted inputs of both the real trace and the displacement, even with any fixed number of derivatives, decrease exponentially by (BR2)–(BR3). The homogeneous remainder contributes a compact operator after the row normalizations, since (BR13) gives a strictly larger angular margin at the seam. The local particular response to (OS18) has small high-frequency tail in the required norm. More explicitly (BR10) applied to that source costs at most $C h^{J_0-N}$ on a normalized column. The seam traces of its response are bounded with weights $e^{\tau |m|} N_m^{q_{\rm B}+N-j}$ for the $j$th pressure derivative by the estimate at the seam. This dominates the output norm in (OS15) since $d_N\le N$. The trace estimate here uses only the derivative norm at the seam and does not require a homogeneous jet for the residual. These estimates sum in the weighted $\ell^1$ norm by the triangle inequality. The approximating normal derivatives themselves have the expansions of §§3–6 with their exact factors at the seam, so (OS16) is the principal matrix for the true linearization at this center.

For noncentral trials the mapping estimates for the nonlinear equations on the chosen angular spaces are needed separately. In particular one should not assert that all trial fields with nonzero prescribed jets have the strong vanishing factor in (BR10). A proof that the noncentral remainder has the stronger norm suffices, together with continuous differentiability of the residual and the center derivative proved here.
