# A two-rim high-order obstruction on a single real quadrature

HM author check. Use the exact normalization and geometry of rings.md §1. The $N$ distinct support radii are $a<c_1<\cdots<c_N<b$. Complex finite-order periodic distributions are allowed. No truncation is used. The basic kernel asymptotic is (S4) of that note. The obstruction here concerns high-order *real projected* rows, even when the remaining quadrature has unrestricted Fourier tails.

## 1. Number of vanishing rows

For $\lambda\in\mathbb C\setminus\{0\}$ write
$$
    V=\Re(\lambda U),\qquad F_R(s,\phi)=V(0,R+s,\phi),\qquad R=a,b.
$$
Let $l_R(V)$ be the least nonnegative $j$ for which $\partial_s^j F_R(0,\cdot)$ is not identically zero. These integers are finite. The plane traces are analytic about both circles, and identically zero all-order data at either circle would kill the trace on an open plane patch. The normal derivative vanishes there by evenness. Continuation off the support circles then gives $V\equiv0$, impossible since the prescribed incoming plane has a nondecaying projection and the layer decays. The complement of finitely many circles in $\mathbb R^3$ is connected.

**Obstruction.** If $l_b(V)\ge1$, then
$$
                            N\ \ge\ l_a(V)+l_b(V).                 \tag{E1}
$$
In particular this applies to every real quadrature on the proposed pair, where both integers are at least two by (S2). The qualifier at $b$ is important in the argument.

Put $p=l_a(V),\,q=l_b(V)$. To contradict (E1), pad with zero densities until $N=p+q-1$. Treat the $N$ source columns and the projected incident column as a square $(p+q)$-row problem, the first $p$ rows at $a$ and last $q$ at $b$, differentiated radially starting at order zero. Project into the angular mode $n\to+\infty$.

The unknown singular density on circle $j$ for this real projection is $\Re(\lambda\lambda_j)$ in the notation of (S1). Its kernel has numerator $\cos(k\sqrt D)$ for squared distance $D$. The remaining density $-\Im(\lambda\lambda_j)$ has the entire kernel $\sin(k\sqrt D)/\sqrt D$. Treat that known entire contribution as part of the incident column. For every fixed number of radial derivatives at both circles its positive Fourier coefficients are $O(C^{n+1}/(2n)!)$. In fact the sine quotient series starts at power $D^m$ with coefficient $(-1)^m k^{2m+1}/(2m+1)!$. The power has trigonometric degree $m$ and hence requires $m\ge n$, with $O(C^{m+1})$ bounds also on a fixed small complex radial neighborhood. The polynomial growth of the angular coefficients of a finite-order distribution is harmless. This proof uses the full complex outgoing kernel, including the smooth imaginary part. It is insufficient here just to note real-valuedness of the projection.

The plane column is $\Re(\lambda i^n) J_n(kr)$ in mode $n$. Choose one parity subsequence with the real prefactor nonzero, and let
$$
                  d_n=4^{-n}\binom{2n}{n},\qquad
                  P_n=\Re(\lambda i^n)(k/2)^n/n! .
$$
On this subsequence the column divided by $P_n$ has the form
$$
             r^n (1+O(1/n))
$$
on both radial neighborhoods, with the error uniform holomorphic after extraction of $r^n$. The Bessel series gives this for the pure plane. The smooth sine part obeys the same assertion by the stronger estimate above. In particular the leading coefficient is fixed by the traveling plane.

Divide each source column by $d_n$, the incident column by $P_n$. Before differentiation multiply all entries by $r^{-n}$ on the inner rows and by $r^n$ on the outer rows. These are invertible triangular row operations. The transformed source columns on the inner and outer groups have the respective factors $c_j^{-n}$ and $c_j^n$ times the derivative rows of
$$
    (c_j^2-r^2)^{-1/2}+O(1/n),\qquad (r^2-c_j^2)^{-1/2}+O(1/n)
$$
by (S4), whose proof applies to the cosine part separately. All derivative orders in these errors are fixed. The transformed incident rows are bounded at $a$, and at $b$ their entries of order $0\le i<q$ are
$$
               b^{2n}(2n/b)^i(1+O(1/n)).
$$
Expand the determinant by the inner group. Among terms with the plane assigned to the outer group the unique exponentially largest allocation uses the first $p$ supports inside and the remaining $q-1$ outside, because $c_j^{-2}$ decreases strictly. Its leading factor is
$$
        \left(\prod_{j\le p} c_j^{-n}\right)
        \left(\prod_{j>p} c_j^n\right)b^{2n}(2n/b)^{q-1}
$$
times a nonzero constant. Indeed use the last plane row and the two Vandermonde minors of orders $p,q-1$ from rings.md §3. Empty minors are one. Any allocation with the plane assigned to the inner group has strictly smaller exponential rate. If $p\ge1$, its maximum replaces the inner factor $c_p^{-n}$ by $c_p^n$ and loses $b^{2n}$, giving ratio $(c_p/b)^{2n}$. Polynomial factors do not offset this. Thus the column determinant is nonzero for all sufficiently large $n$ in this parity subsequence. The postulated projected zeros would make that column dependent. This proves (E1).

## 2. Effect of two real phases at a right-angle rim

Suppose $J$ symmetry holds. Take either rim of radius $R$ and use dimensionless variables $s=(r-R)/R$, $X=x/R$. If some projected trace has leading degree two, the squared slope is one on the open dense nonvanishing set of its second coefficient by (S3), hence everywhere by continuity. Replace $X$ by $-X$ if necessary, so the actual zero graph has the form
$$
 X=s+\beta(\phi)s^2+\gamma(\phi)s^3+\delta(\phi)s^4+
                           \epsilon(\phi)s^5+O(s^6).
$$
The field is even in $X$. For every real projection put
$$
  Y=\sqrt{1+s}\,V,\qquad P(s,\phi)=Y(0,s,\phi),\qquad
  T=\partial_\phi^2+1/4,\quad K=(kR)^2,\quad L=K+T .
$$
Then $Y_{XX}+DY=0$ with $D=\partial_s^2+K+(1+s)^{-2}T$. Write
$$
   P=u s^2/2+v s^3/6+w s^4/24+y s^5/120+z s^6/720+O(s^7)
$$
using local symbols for the coefficient functions. The first two compatibility equations are
$$
       v=-3\beta u,\qquad w+Lu=(15\beta^2-6\gamma)u.               \tag{E2}
$$
Consequently $\beta,\gamma$ are real analytic, even functions of $\phi$. In fact on the complement of the isolated zeros of any nontrivial $u$ they are analytic ratios of the indicated even data. Their real boundedness removes all singularities on the real circle, since an analytic denominator in one variable has finite order at each isolated zero.

Set $C=1-2\beta+\gamma$. The next resonant equation, at degree six, is
$$
                         C u''-3 C' u'+D_0 u=0                    \tag{E3}
$$
with the **same real** coefficient $D_0$ for both phases. This is the $m=2$ specialization of the edge equation in edge.md. Here is a direct derivation, so the role of the constant coefficient in (E3) is explicit even without evaluating it. Substitute the graph in
$$
   Y=P-X^2 DP/2+X^4D^2P/24-X^6 D^3P/720+O(s^7).
$$
The needed coefficients of $DP$ in factorial notation through degree four are
$$
 u,\ v,\ w+Lu,\ y+Lv-6Tu,\ z+Lw-8Tv+36Tu .
$$
The next function $D^2P$ has the corresponding coefficients
$$
 w+2Lu,\ y+2Lv-8Tu,\ z+2Lw-12Tv+42Tu+L^2u ,
$$
and $D^3P$ has constant term $z+3Lw-12Tv+42Tu+3L^2u$. Degrees three and four give (E2). The degree-six coefficient cancels both $y,z$. Up to real multiples of $u$ with coefficients independent of the quadrature, it reduces after (E2) to
$$
 \tfrac1{60} L[(15\beta^2-6\gamma)u]-\tfrac1{15}Tv+
 \tfrac1{15}Tu+\tfrac{\beta}{6}Lv-\tfrac{\beta}{3}Tu+
 \tfrac{4\gamma+6\beta^2}{24}Lu .
$$
The coefficients of $u'',u'$ are $C/15,-C'/5$, respectively. This proves (E3).

For the real and imaginary projections write $u_1,u_2$ and $\mathcal W=u_1u_2'-u_1'u_2$. Equation (E3) implies $C\mathcal W'=3 C'\mathcal W$. If $C$ is not identically zero, on a nonempty interval $\mathcal W=c C^3$ and hence globally by analyticity. The left side is odd and the right side even by $J$ symmetry. Therefore $\mathcal W=0$ and the two functions are proportional over the reals, allowing one of them to vanish. A fixed nonzero real projection cancels the whole leading coefficient. The same cancellation is possible without $J$ whenever these functions are real dependent.

For that projection the next transverse order is at least six. Indeed the first nonzero degree $m$ of the plane data gives a transverse homogeneous harmonic polynomial $A(\phi)\Re((s+iX)^m)$ by the equation and evenness. This follows also by the even $X$ expansion, since its principal terms only differentiate $s$ twice each time. It must vanish at $X=s$ where $A\ne0$, so $m\equiv2\bmod4$. The same argument applies if the observed right-angle rim has no nonzero degree-two coefficient.

At the other rim all projections have order at least two. Consequently **$N\ge8$** whenever either rim is right-angle and its two second coefficients are real dependent. This includes every $J$-symmetric right-angle rim for which $C\not\equiv0$. A vanishing of $C$ at some angles causes no exception. The test uses both complete circles for the same projection. In particular $5,6,7$ support circles cannot evade the test at an ordinary right-angle rim just by leaving angular modes free. They would require a right-angle rim with $C\equiv0$ and two real independent second coefficients, or a different angle without second coefficients.

## 3. Extra rows when the first bending coefficients are constant

This test also works without $J$. Give a right-angle rim with constant $\beta$ weight three and one with both $\beta,\gamma$ constant weight four. Otherwise use weight two whenever (S2) holds. At either rim one may instead use a projected vanishing order from §1 provided the **same** real projection is used on both. Then $N$ must be at least the sum of the two weights.

Use (E2) as extra linear homogeneous rows after the first two. In a mode $n$ let $\sigma=1$ at $a$ and $\sigma=-1$ at $b$, and factor
$$
                P=(1+s)^{\sigma n}Z(s).
$$
Here $P$ denotes the original modal plane entry multiplied by $\sqrt{1+s}$. The first two rows are replaced by $Z(0),Z'(0)$, using invertible operations. The additional rows after subtracting multiples of those rows are
$$
 \begin{split}
     R_3&=Z'''+(3\sigma n+3\beta)Z'',\\
     R_4&=Z''''+4\sigma n Z'''+
            (5n^2-6\sigma n+K+1/4-15\beta^2+6\gamma)Z'' .
 \end{split}
$$
They use derivatives at zero. With both present, subtract from $R_4$ the multiple of $R_3$ exactly cancelling $Z''$. The coefficient of $Z'''$ becomes $(7/3)\sigma n+O(1)$. Divide $R_3$ by $3\sigma n$ and the modified $R_4$ by $(7/3)\sigma n$. After applying the constant factors of §1 to use powers of the true radii, the resulting source blocks have precisely the same leading Vandermonde ranks as in §1. The extra analytic multiplier $\sqrt{1+s}$ and constant derivative scalings from rescaling the radius preserve these ranks.

For the incident entry at $b$, after extracting its factorial and radius factors we have $Z^{(i)}(0)=(2n)^i(1+O(1/n))$ for each fixed $i$. The unscaled $R_3$ and modified $R_4$ on it have leading terms $-4n^3$ and $-(8/3)n^4$. After the row divisions these have nonzero leading orders $n^2$ and $n^3$ as required for the last-plane-row expansion. At $a$ the transformed incident entries remain bounded. Thus the same allocation argument as for (E1) proves this assertion too.

For example under $J$ if the two right-angle second-coefficient pairs are independent, (E3) forces $\gamma=2\beta-1$ on each rim. If $\beta$ is constant at either rim, both bending coefficients are constant there, forcing at least six supports. If they are constant at both rims at least eight are needed. These conclusions are lower bounds. They do not assert existence at the first allowed rank.

The point where the traveling plane enters is the incidence column in §1. A general entire incident mixture need not have the same extracted radial asymptotics or even have nonzero high angular coefficients. The standing real projection taken here remains that of the coefficient-one traveling experiment with its own actual outgoing correction. No arithmetic hypothesis on the amplitudes of the other projected density, and no independent auxiliary source in the fluid, is used.
