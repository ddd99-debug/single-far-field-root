# Multiplication and integration after characteristic propagation

## X1. The analytic algebra

This chapter supplies a local tool for continuing the physical field in the first characteristic coordinate when two simple common zero graphs are available. It concerns the equation
$$
      \partial_\zeta\partial_\eta U+
             \frac{\varepsilon}{(1-\varepsilon\zeta\eta)^2}
                                    \partial_y^2 U=0,           \tag{X1}
$$
where $\varepsilon$ can be complex. The scalar potential will be incorporated separately. The fractional-linear changes giving exactly (X1) for the principal operator are made in the application. No angular truncation is used.

For fixed positive $l,d$ and $0<A\le1$, use the Banach space $\mathcal B$ of power series in $\zeta,y$ with absolute coefficient norm and weights
$$
 \begin{split}
 W_{kn}&=l^k d^n B_{kn}(1+k+n)^4 S_k(A n^2)^2,\qquad
 B_{kn}=\max_{0\le t\le1/2}t^k(1-t)^n,\\
 S_k(x^2)&=\sum_{j\ge0}\frac{k! x^{2j}}{j!(k+j)!}.
 \end{split}                                                     \tag{X2}
$$
Use the convention $0^0=1$. Since $2^{-k-n}\le B_{kn}\le1$ and $1\le S_k(A n^2)\le e^{2\sqrt A n}$, the space embeds into holomorphic germs and contains all functions analytic on sufficiently larger disks. The weight $B_{kn}$ is submultiplicative by its definition. If $J$ denotes $\int_0^\zeta$, then
$$
                  \|J\|\le C l,\qquad
                  \|J\partial_y\|\le C l/d .                    \tag{X3}
$$
Indeed $S_{k+1}\le S_k$ at the same nonnegative argument, and
$B_{k+1,n-1}/B_{kn}\le C(k+1)/n$ for $n\ge1$. For $n\le2(k+1)$ the ratio is at most one by $t/(1-t)\le1$. For larger $n$ use the maximizing $t=(k+1)/(k+n)$ of the numerator.

For data $f(\zeta,y)$ denote by $T_\eta f$ the solution of (X1) with $U(\zeta,0)=f(\zeta)$ and $U(0,\eta)=f(0)$. We will use both $T_\eta$ and its formal inverse at fixed $\eta$, which are triangular with unit diagonal in $\zeta$. In particular $T_\eta$ commutes with $\partial_y$. The following is the multiplication statement. All constants may depend on $d,A$ when not specified otherwise.

**Theorem X.** For fixed $A,d$, there are constants $C_*,C$ independent of $l$ such that
$$
 f*_\eta g=T_\eta^{-1}\big((T_\eta f)(T_\eta g)\big)
   =\sum_{q\ge0}(\varepsilon\eta)^q P_q(f,g),\qquad P_0(f,g)=fg,
 \qquad
 \|P_q(f,g)\|_{\mathcal B}
       \le C(C_* l)^q\|f\|_{\mathcal B}\|g\|_{\mathcal B}.      \tag{X4}
$$
In particular, on every fixed bounded $\eta$ disk and for sufficiently small $|\varepsilon|l$ this defines an associative, commutative, unital, holomorphically varying multiplication on the **same** Banach space. Also $T_\eta^{-1} J T_\eta$ acts boundedly there, with norm $O(l)$, analytically in the same parameters after a possible further reduction. The analytic claims refer to the resulting operations, without asserting boundedness of $T_\eta$ or its inverse separately on this same space.

We prove (X4) first. The point is to control the cancellation of the highest angular derivatives in a product transported back from a **common** value of the second characteristic. Using unrelated second characteristics on the two factors would not give the formula below.

## X2. Exact coefficient formulas

For an angular exponential $e^{i\lambda y}$, with $\lambda$ complex, put
$$
 Q_j(\lambda)=\prod_{a=0}^{j-1}(\lambda^2-(a+1/2)^2+1/4),
 \qquad Q_0=1 .
$$
Thus $Q_j=\prod_{a<j}(\lambda^2-a(a+1))$. Define
$$
 F_{k,\lambda}(v)=
 \sum_{j\ge0}\frac{Q_j(\lambda)}{j!(k+1)_j}
                  \left(\frac v{1-v}\right)^j,                 \tag{X5}
$$
where $(x)_j=x(x+1)\cdots(x+j-1)$. Then
$$
 T_\eta(\zeta^k e^{i\lambda y})
   =\zeta^k e^{i\lambda y} F_{k,\lambda}(\varepsilon\zeta\eta).
$$
Indeed the equation for $F$ is
$v F''+(k+1)F'-\lambda^2 F/(1-v)^2=0$.
With $t=v/(1-v)$ the derivative terms after division by $(1+t)^2$ are $t(1+t)F_{tt}+(k+1+2t)F_t$, giving (X5).

We need the inverse coefficients, which use a **different** numerator in (X5). Write $p^{\underline h}=p(p-1)\cdots(p-h+1)$ and set
$$
 Q_0^*=1,\qquad Q_h^*(\lambda)=\lambda^2 Q_{h-1}(\lambda)\quad (h\ge1),
 \qquad
 G_{p,\lambda}(v)=
 \sum_{h=0}^p \frac{(-1)^h Q_h^*(\lambda)}{h!\,p^{\underline h}}
                   \left(\frac v{1-v}\right)^h .
$$
Then, for $0\le k\le p$,
$$
          [v^{p-k}] F_{k,\lambda}G_{p,\lambda}
                         =\mathbf 1_{\{k=p\}}.                 \tag{X6}
$$
Indeed $\partial_\eta T_\eta=-\varepsilon J (1-\varepsilon\zeta\eta)^{-2}
\partial_y^2 T_\eta$, with the displayed multiplication inside $J$. Thus if $G_j$ is the inverse coefficient from degree $p-j$ to $p$ with $(\varepsilon\eta)^j$ removed, differentiation of the inverse gives $G_0=1$ and
$$
          jG_j=-\lambda^2\sum_{a=0}^{j-1}
                       \frac{j-a}{p-a}G_a .
$$
For a fixed $j$ this recurrence is rational in $p$. For nonintegral $p$, the series $(1-v\partial_v/p)F_{-p,\lambda}$ has precisely that recurrence by the differential equation in (X5). Expanding $v\partial_v=t(1+t)\partial_t$ with $t=v/(1-v)$, its coefficient at $t^h$ has numerator
$(-1)^h(Q_h+h(h-1)Q_{h-1})=(-1)^h Q_h^*$ over $h!\,p^{\underline h}$ for $h\ge1$. Through degree $p$ the resulting expressions and the recurrence are regular at each positive integer $p$, proving (X6) also there. Degree zero is immediate.

For inputs $\zeta^{k_i} e^{i\lambda_i y}$, $i=1,2$, put $K=k_1+k_2$, $\lambda=\lambda_1+\lambda_2$. Their $P_q$ in (X4) is
$$
     \zeta^{K+q} e^{i\lambda y} C_q,\qquad
 C_q=[v^q] F_{k_1,\lambda_1} F_{k_2,\lambda_2} G_{K+q,\lambda}.
                                                                    \tag{X7}
$$
This follows by triangular inversion. In particular $C_q$ is a polynomial of total degree at most $2q$ in the two frequencies.

Define formal series
$$
 \mathcal P_\lambda(s)=\sum_{j\ge0}Q_j(\lambda)s^j/j!,\qquad
 \mathcal P_\lambda^*(s)=\sum_{h\ge0}Q_h^*(\lambda)s^h/h!.
$$
They will be used only to finite order. For $q\ge1$ the formula needed below is
$$
 \begin{split}
 A^q C_q
   &= k_1!k_2!\sum_{j=1}^q {q-1\choose j-1}\frac{A^{q-j}}{(K+j)!}
      [u^{k_1}s^j] (1+u)^K
       \mathcal P_{\lambda_1}\big(A(1+1/u)s\big)
       \mathcal P_{\lambda_2}\big(A(1+u)s\big)\\
   &\hspace{33mm}{}\cdot
       \left(\prod_{a=1}^{q-j}
           \left(1-\frac{s\partial_s}{K+j+a}\right)\right)
                                   \mathcal P_\lambda^*(-A s).
 \end{split}                                                       \tag{X8}
$$
The differential operator acts on the last factor alone. To verify it, first expand (X7) in $t=v/(1-v)$, using $[v^q] t^j={q-1\choose j-1}$ for $1\le j\le q$. If the three powers of $t$ are $a_1,a_2,h$ summing to $j$, the Laurent coefficient in $u$ is
$$
    [u^{k_1}](1+u)^K(1+1/u)^{a_1}(1+u)^{a_2}
       =\frac{(K+j-h)!}{(k_1+a_1)!(k_2+a_2)!}.
$$
The product of differential factors gives $(K+j)^{\underline h}/(K+q)^{\underline h}$, yielding exactly the three denominators of (X7). The coefficient in $s^j$ contributes $A^j$. The outside factor $A^{q-j}$ supplies the remaining degree of $A^q$.

## X3. A bound for the formal factors

Put $\delta=s\partial_s$ and $H=\delta\log\mathcal P_\lambda$. The recurrence for $Q_j$ gives
$$
   H=s\lambda^2-s(H^2+H+\delta H),\qquad
   \mathcal P_\lambda^*=\mathcal P_\lambda(1+sH).
$$
We use analytic representatives of these series **through degree $q$**. For $|s|(|\lambda|+q)\le c$ with $c$ an absolute small constant there are such representatives of the form
$$
 \exp\{\lambda\psi_q(\lambda s)+R_{\lambda,q}(s)\},
 \qquad
 \exp\{\lambda\psi_q(\lambda s)+R^*_{\lambda,q}(s)\},            \tag{X9}
$$
where $\psi_q$ is odd, with its first two derivatives uniformly bounded on this disk of arguments, and both remainders are bounded by an absolute constant.

Here are details justifying (X9) without a convergence claim for the full formal series. The coefficient $H_j$ obeys $H_1=\lambda^2$ and for $j\ge2$
$$
 H_j=-j H_{j-1}-\sum_{a+b=j-1,\ a,b\ge1} H_a H_b .
$$
Its possible top degree $j+1$ term comes from the quadratic recursion alone. It is $h_j\lambda^{j+1}$ where the generating series of $h_j$ solves $h(t)=t-t h(t)^2$, hence is odd and analytic near zero. For the other terms one has
$$
 |H_j-h_j\lambda^{j+1}|\le C^j (|\lambda|+j)^j .
$$
For instance, expand by the recurrence in ordered trees with unary and binary nodes and leaves. A node consumes one unit of $j$ and the tree has exactly $j$ nodes. A tree with $a$ unary nodes contributes at most $j^a|\lambda|^{j+1-a}$ since each leaf contributes $\lambda^2$. For $a\ge1$ this is bounded by $j(|\lambda|+j)^j$. There are at most $3^j$ such trees by the preorder list of arities. Integrate the truncation of $H$ using $\delta^{-1}$ on positive powers. The leading polynomial is as in (X9) with $\psi_q=\sum_{j\le q}h_j t^j/j$, and the remainder is bounded by a geometric sum. For the second representative multiply the first by $1+s\sum_{j=1}^q H_j s^j$. Its logarithm contributes a bounded analytic remainder for sufficiently small $c$ since $|s\sum H_j s^j|\le C(|s\lambda|^2+|s|)$. This proves (X9).

The key cancellation is the following. Take complex frequencies with $|\lambda_i|=n_i$ nonnegative integers. Set
$$
 \begin{gathered}
 x_i=\sqrt A\,n_i,\quad x=x_1+x_2,\qquad
 p_i^0=\frac{k_i+\sqrt{k_i^2+4x_i^2}}{2},\quad
 p_i=p_i^0+q,\qquad P=p_1+p_2,\quad r=p_1/p_2,\\
 D=(x_1/\sqrt r-x_2\sqrt r)^2 .
 \end{gathered}                                                    \tag{X10}
$$
Assume $q\ge1$. Use $u=r e^{i\varphi}$ with $|\varphi|\le\pi$ and choose
$$
                    |s|=\tau=c_0(K+q)/P^2 ,
$$
with $c_0>0$ sufficiently small. All three representatives in (X8) are valid with a fixed multiplicative margin in $s$. Indeed $x_i\le p_i$, $q\le p_i$, $A\le1$ and $K+q\le P$. If the differential product is omitted temporarily, the product of the three representatives is bounded by
$$
 C\exp\left(C\tau \frac{|z_1-z_2 u|^2}{r}\right),
                   \qquad z_i=\sqrt A\,\lambda_i .              \tag{X11}
$$
To prove this, put $t=A(\lambda_1+\lambda_2)s$. The arguments of $\psi_q$ in the first two terms differ from $t$ by $A s(\lambda_1-\lambda_2u)/u$ and $-A s(\lambda_1-\lambda_2u)$. The constant terms of the expansion at $t$ cancel the third leading term by oddness. The sum of the linear terms is
$A s\psi_q'(t)(\lambda_1-\lambda_2u)^2/u$. The quadratic error is bounded by
$$
 C A^2\tau^2(n_1/r^2+n_2)|\lambda_1-\lambda_2u|^2
                \le C\tau^2 P |z_1-z_2u|^2/r.
$$
This proves (X11).

The omitted product in (X8) costs at most an extra factor
$$
                         C^q\left(\frac{P}{K+q}\right)^{q-j}.
                                                                    \tag{X12}
$$
In fact the last representative $B(s)$ in (X9), evaluated with the indicated argument $-A s$, is nonzero. For $1\le a\le q$, apply Cauchy's inequality to $B(se^\xi)/B(s)$ on $|\xi|=c a/(q+\tau P^2)$. The leading exponent changes by at most $C\tau P^2 |\xi|$, while the two remainder values are bounded. This proves
$$
          |\delta^a B(s)/B(s)|\le [C(q+\tau P^2)]^a .
$$
Expansion of the product and the lower bound
$\prod_{a=1}^{q-j}(K+j+a)\ge ((K+q)/e)^{q-j}$ give (X12). The latter bound follows by averaging the logarithms over the last $q-j$ terms of a factorial.

## X4. Coefficient norms and the two factors $S_k$

If both $n_i>0$, write $\Delta\in[-\pi,\pi]$ for the argument difference of the frequencies. When one vanishes take $\Delta=0$. On the above circles
$$
 \frac{|z_1-z_2u|^2}{r}
 \le D+C x_1x_2(\varphi^2+\Delta^2),\qquad
 |1+u|^K\le(1+r)^K\exp\left(-c K p_1p_2\varphi^2/P^2\right).
$$
Choose $c_0$ in $\tau$ small enough that the $K$ part of the $\varphi^2$ term in (X11) is absorbed. The $q$ part costs at most $C^q$. Apply Cauchy's formula in (X8), using (X11)–(X12) and $A^{q-j}\le 1$. Since $(K+q)!/(K+j)!\le(K+q)^{q-j}$ and $\tau^{-1}=P^2/(c_0(K+q))\ge P$,
$$
 \begin{split}
 |A^q C_q|
 &\le C^q \frac{k_1! k_2!}{(K+q)!}
       \frac{P^K}{p_1^{k_1}p_2^{k_2}}
       \left(\frac{P^2}{K+q}\right)^q
 \exp\left(\frac{D}{2P}+C c_0\frac{x_1x_2}{P}\Delta^2\right).
 \end{split}                                                       \tag{X13}
$$
The constant $C$ multiplying $c_0$ in the exponent can be taken independent of small $c_0$.

We pass to inputs $\zeta^{k_i}y^{n_i}$ by taking coefficients in $e^{i\lambda_i y}$ on the same two circles $|\lambda_i|=n_i$, multiplying by $n_i! i^{-n_i}$. For $n_i=0$ use evaluation at zero. Put $N=n_1+n_2$. Only output powers $y^m$ with $N-2q\le m\le N$ can occur. For each $m$ the additional absolute factor is
$$
 \frac{n_1!n_2!}{n_1^{n_1}n_2^{n_2}}\frac{|\lambda_1+\lambda_2|^m}{m!}
 \le C\sqrt{1+\min(n_1,n_2)}
    \left(\frac{|\lambda_1+\lambda_2|}{N}\right)^m .            \tag{X14}
$$
Here and below the last factor is one when $N=0$. Indeed $N^m/m!\le N^N/N!$ and the factorial bounds give (X14). For $m\ge N/2>0$ the last factor is bounded by $\exp(-c n_1n_2\Delta^2/N)$ and hence absorbs the last exponential involving $\Delta$ in (X13) after reduction of $c_0$, since $x_1x_2/P\le n_1n_2/N$. Otherwise $N\le4q$ and that exponential costs at most $C^q$.

It remains to check the $S_k$ factors. For $a\ge0$ and an integer $h\ge0$ let $p=(h+\sqrt{h^2+4a^2})/2$. We have the estimates
$$
 \begin{split}
 S_h(a^2)&\le C\frac{h!\,\exp(R+a^2/R)}{R^h\sqrt{1+R}}
                                     && (R>0),\\
 S_h(a^2)&\ge c\frac{h!\,\exp(p+a^2/p)}{p^h\sqrt{1+p}}
                                     && (p>0).
 \end{split}                                                       \tag{X15}
$$
For the upper bound use $S_h=h![v^h]\exp(v+a^2/v)$ on the circle of radius $R$ and integrate $\exp(-(R+a^2/R)(1-\cos\varphi))$. For the lower bound, after removing the prefactor $h!\exp(p+a^2/p)p^{-h}$ the remaining sum is the probability that the difference of two independent Poisson variables of means $p$ and $p-h=a^2/p$ equals $h$. This is bounded below by $c/\sqrt{1+p}$. Indeed in the sum take indices for the second variable between $\lfloor p-h\rfloor$ and $\lfloor p-h\rfloor+\lfloor\sqrt{p-h}\rfloor$. Each probability for this variable is bounded below by $c/\sqrt{1+p-h}$ and each for the first at the corresponding index plus $h$ by $c/\sqrt{1+p}$, by the elementary Stirling bounds for indices within one plus a square root of the mean. For mean below one the chosen index is zero. The case $p=0$ has $S_0(0)=1$.

Apply the upper bound at $R=P$ and the lower bounds for the two inputs. Replacing $p_i^0$ by $p_i=p_i^0+q$ on the right of the lower bound costs at most $e^q$, since $a^2/R$ and $R^{-h}/\sqrt{1+R}$ decrease. This also works from $p_i^0=0$ by a limit. The exponent difference is
$$
       \frac{x^2}{P}-\frac{x_1^2}{p_1}-\frac{x_2^2}{p_2}
                              =-\frac{D}{P}.
$$
Consequently
$$
 \frac{ S_{K+q}(A m^2)}{ S_{k_1}(x_1^2) S_{k_2}(x_2^2)}
 \le C^{q+1}\sqrt{1+\min(p_1,p_2)}\,
    \frac{(K+q)!}{k_1!k_2!}
      \frac{p_1^{k_1}p_2^{k_2}}{P^{K+q}} e^{-D/P}.              \tag{X16}
$$
One copy of this bound in (X13) leaves the factor $(P/(K+q))^q$ apart from constants, the square root and the decaying exponential. For the second copy, use
$$
 {K\choose k_1}(p_1/P)^{k_1}(p_2/P)^{k_2}\le1,\qquad
             (K+q)!/K!\le (K+q)^q .
$$
It gives exactly the needed opposite estimate $((K+q)/P)^q$. The zeroth case $q=0$ of (X4) is immediate by the same estimate (X16) for ordinary multiplication, using the limit in any zero $p_i$.

Finally $B_{K+q,m}\le 2^{N-m} B_{k_1,n_1} B_{k_2,n_2}$ by its maximum formula. The ratio of the polynomial weights in (X2) is bounded above by
$$
 \left(\frac{2+q}{1+\min(k_1+n_1,k_2+n_2)}\right)^4 .
$$
This absorbs both square roots in (X16), the square root in (X14), and the at most polynomial dependence on $q$ is harmless. The factors from $l^k d^n$ are bounded by $l^q \max(1,d^{-2q})$. There are at most $2q+1$ choices of $m$. Combining the estimates proves (X4) first on monomials and then by absolute summation. Associativity and the unit follow from the triangular definition, first coefficientwise and then by continuity.

## X5. A radial primitive in the same algebra

Write $M_\zeta$ for $T_\eta^{-1}\zeta T_\eta$. This is the product in (X4) with $\zeta$ since $T_\eta\zeta=\zeta$, and has norm $O(l)$. On formal data set $D_\eta=T_\eta^{-1}\partial_\zeta T_\eta$. When $f(0,y)=0$, we claim
$$
  (1-\varepsilon^2\eta^2 M_\zeta^2)D_\eta f
      =(1-\varepsilon^2\eta^2\zeta^2)\partial_\zeta f
                           -\varepsilon^2\eta^2 J\partial_y^2 f .
                                                                    \tag{X17}
$$
Indeed both vector fields
$$
      X=\partial_\zeta-\varepsilon\eta^2\partial_\eta,\qquad
      Y=\partial_\eta-\varepsilon\zeta^2\partial_\zeta
$$
preserve solutions of (X1). For example the change
$(\zeta,\eta)\mapsto(\zeta+a,\eta/(1+\varepsilon a\eta))$
preserves that equation by the chain rule and has generator $X$. For $U=T_\eta f$ with zero value at $\zeta=0$ one has
$$
       XU=T_\eta(\partial_\zeta f),\qquad
       YU=-\varepsilon T_\eta(J\partial_y^2 f+\zeta^2\partial_\zeta f).
$$
These identities follow by the two axis values. In particular $\partial_\zeta U(0,\eta)=\partial_\zeta f(0)$ since $\partial_y^2 U(0,\eta)=0$, and $\partial_\eta U(\zeta,0)=-\varepsilon J\partial_y^2 f$. Eliminate $\partial_\eta U$ and apply $T_\eta^{-1}$ to get (X17). Put $f=Jh$. By (X3), (X4) and ordinary multiplication the two operators
$$
 I-\varepsilon^2\eta^2 M_\zeta^2,\qquad
 I-\varepsilon^2\eta^2(\zeta^2+J^2\partial_y^2)
$$
are bounded and invertible for sufficiently small $|\varepsilon\eta|l$. Hence $D_\eta J$ has a bounded inverse. The unique zero-initial-value primitive after transformation is
$$
               \mathcal J_\eta=T_\eta^{-1}JT_\eta
                        =J(D_\eta J)^{-1}.                      \tag{X18}
$$
This follows first formally since the transformation preserves the value at $\zeta=0$. It proves the remaining assertions of Theorem X.

## X6. Passage between symbols and actual holomorphic germs

For later use we record the domains needed to apply the algebra. For fixed $d,A$ and any fixed bound $M$ on $|\eta|$, take $|\varepsilon|l$ sufficiently small. If $f$ belongs to $\mathcal B$, $T_\eta f$ is a genuine holomorphic function on
$$
              |\zeta|<l/4,\qquad |y|<d/4,\qquad |\eta|<M,
$$
with norm there bounded by $C\|f\|_{\mathcal B}$. Indeed $f$ is bounded on $|\zeta|<l/2,\ |y|<d/2$. The integral equation for (X1) is
$$
 T_\eta f=f-
   \varepsilon\int_0^\zeta\int_0^\eta
     (1-\varepsilon s h)^{-2}\partial_y^2 T_h f(s)\,dh\,ds .
$$
In the iterated expansion the $j$-th term has the factor
$(C|\varepsilon\zeta\eta|)^j/(j!)^2$ times the bound on $2j$ angular derivatives on a smaller disk, since the coefficients are independent of $y$. This converges with the stated margins and agrees coefficientwise with (X5).

Conversely, if a known input $H(\zeta,y)$ is holomorphic and bounded on $|\zeta|<L_0,\ |y|<D_0$ with $L_0>2l$, $D_0>2 e^{4\sqrt A}d$, then $T_\eta^{-1}H$ belongs to $\mathcal B$ with norm bounded by $C\sup |H|$ on the larger disks, for sufficiently small $|\varepsilon|$. In fact solve the same integral equation backward from $\eta$, replacing the inner integration limits by $\eta$ and the variable second coordinate, with data $H$ at $\eta$ and axis value $H(0,y)$ at $\zeta=0$. The iterated estimates give a bounded holomorphic function at zero on the disks of radii $L_0/2,D_0/2$. Cauchy estimates and the upper bounds following (X2) give the assertion. This operation is analytic in $\varepsilon,\eta$ by the same convergent series, also on holomorphically varying inputs. It can be used pointwise for known functions $H(\zeta,\eta,y)$ with $\eta$ a parameter. Neither assertion requires a solution already defined across any unknown zero graph. Formal identities such as (X4) and (X18) now hold on actual smaller products by equality of analytic series.
