# N161. Four distinct opposite germs cannot stop on two shared independent singular traces

This calculation is for the actual weighted meridian equation. It is a local terminal theorem, not an assertion that all terminals have the required form. It deals with the simplest surplus above NCY-18-3, including arithmetic mixtures of both inputs. The essential feature here is the **whole sequence of Riemann kernel derivatives** at one initial coordinate. A single coefficient or the rank of the first system alone does not suffice.

## 1. Hypotheses

In $a=\rho+iz,t=-\rho+iz$, put $V(a,t)=(k^2+(a-t)^{-2})/4$, $k>0$. Take one common fixed $T$ away from the first disk. Work on four separated opposite charts $t=b_i$ away from the diagonal, on which the pair $Y_i$ satisfies $Y_{i,at}=V Y_i$. Use four fixed nonzero two-columns $l_i$, no two proportional. They need not be real. The simultaneous root germs over $a$ have
\[
 Y_i(a,b_i)=0,\qquad Y_i(a,t)=F l_i+M_i(a,t),\qquad
 M_i(x,t)=H_i(x,t)+\int_{a_0}^a K(x,t;s)\,F(s)l_i\,ds .              \tag{1}
\]
Here $F$ is the two-by-two matrix whose columns are the two common vector inputs. $K(x,t;s)=-\partial_s R(x,t;s,T)$ with the regular Riemann kernel as in N129 (2), and each $H_i$ is regular across the stopping polydisk. The weighted entire term of the real problem can be included in $H_i$. It is important that these are regular input legs, with all other terms regular on these charts. Integrals mean continued primitives. Shrink each chart if necessary. Use the hypotheses of NRS-3 about a common Brownian path in $a$ on the fiber product, limits in the interior of these neighborhoods and finite clocks of all five coordinates on the terminal portion, with the same countable restart convention. In particular the remainders are specified by actual germ charts, not fitted to a random terminal path. Suppose
\[
   P_i=Y_{i,t}(a,b_i),\quad Q_i=Y_{i,tt}(a,b_i),\qquad
                        \det(P_i,Q_i)\not\equiv0.                     \tag{2}
\]
In the use on a physical branch this follows from nonconstant projections, the mixed equation and Cauchy uniqueness. In fact $dP_i=Q_i\,db_i$ and a constant projective direction on a noncharacteristic common zero arc makes a constant nontrivial combination of the two fields vanish with both Cauchy data. Its continuation back to the actual exterior is impossible by the opposite unit planes with decaying scattered terms. The two entries of an arbitrary freely chosen local pair need not satisfy (2).

**Claim.** With these hypotheses the two inputs and all four root germs extend regularly over the limiting value of $a$, almost surely on the described events. Thus this type of loss cannot be charged to a genuinely nonextendible input. Nothing in the assertion equates two different marked returns from an arbitrary history.

## 2. Admissible identities and directions

Use the memory variables $M_i$ on smaller fixed evaluation polydisks as in NRS-3, with the first evaluation argument $x$ independent of $a$. The root equations and differentials give
\[
 \begin{split}
 dM_i(x,t)&=K(x,t;a)F l_i\,da,\\
 0&=dF\,l_i+C_i\,da+P_i\,db_i,\qquad
 C_i=M_{i,x}(a,b_i)+J_i F l_i,\\
 J_i&=K(a,b_i;a)=J(b_i),\qquad
 J(t)=\tfrac14[k^2(t-T)+(a-t)^{-1}-(a-T)^{-1}].
 \end{split}                                                        \tag{3}
\]
For a trial direction with $da=0$, denoted $L$, $LC_i=J_i (LF)l_i$. Indeed the $b_i$ coefficient is the mixed derivative of $Y_i$ at the root. Along every direction in (3), $dP_i=Q_i\,db_i$, $dQ_i=V(a,b_i)P_i\,da+Y_{i,ttt}(a,b_i)\,db_i$.

All the state entries have limits almost surely on the stated events. Choose two independent columns in (3) to determine $dF$ from $da,db_i$. The coefficients in this linear system for $F,M_i$ are bounded on the chosen compact subcharts as operators in fixed Bergman spaces, simply by interior evaluation. The stopped martingale isometry on intervals of small total coordinate clock and localization give the assertion as in NRS-3. For a scalar holomorphic expression in the state and its fixed evaluation derivatives, with a nonzero germ along the path, a finite zero limit is excluded almost surely by point polarity in the holomorphic clock. Denominators are cleared in order. One can first work with a countable field of constants containing the problem data, rational chart choices and all the fixed matrix coefficients needed here. Operations include differentiation of holomorphic expressions, taking finite determinants, testing ranks and division by nonzero germs. There are only countably many expressions used. Tests for algebraic dependence over the full complex constants on a one-dimensional flow can be made by minors of derivatives of monomials, so no exceptional random constant needs to be used in the polarity test.

If these equations and differentials of identities on the germ determine all derivatives over $da$, the resulting holomorphic ordinary differential equation gives the conclusion. At each nonzero pivot use the preceding limit test. Begin at a point sufficiently late that the uniform analytic existence disk from the limiting compact chart includes the remainder of the projected path. Uniqueness there continues every variable. We may consequently reason over the field of meromorphic expressions along an ordinary portion of the germ, assuming some undetermined vertical direction remains. More explicitly, adjoin the linear differentials of all identities in the above countable calculus. The span is finite in the variables $da,db_i,dF$ after the prescribed substitution for $dM_i$. It has a finite row basis. The actual velocities satisfy these equations, so $da=1$ is possible and every chosen rational direction from this kernel differentiates every identity to zero. The resulting vector fields are defined by the same formulas on an open set of the ambient state charts. Their brackets also annihilate identities. This does **not** say that a bracket satisfies the first equation of (3).

## 3. Collinear directions

If a vertical variation $L$ has $LF=0$, all $Lb_i=0$. For a nonzero rank-one $LF$ at least three of the $P_i$ are collinear as germs, since $LF$ has just one kernel line. We exclude three such collinear indices when some vertical direction moves them. Label them $1,2,3$. The equality of the three projective directions and (2) imply
\[
             db_i=h_i\,db_1,\qquad h_1=1,\quad h_i\ne0
\]
on all the admissible directions, using the ratio of the projective speeds of $P_1,P_i$. They all move or none do. In the latter case (3) on a vertical direction kills $LF$ on a basis, so there is no nonzero vertical direction. Choose $L$ with $Lb_1=1$ and $D$ with $Da=1$, $Db_1=0$. Then $DP_i=0$ and $DQ_i=V(a,b_i)P_i$ for the three indices. Thus $Dh_i=0$. If $\sum_{i=1}^3 c_i l_i=0$ is the nonzero dependence, all $c_i$ are nonzero. Applying $D$ to the roots gives $\sum c_i C_i=0$, so applying $L$ gives
\[
                          \sum c_i J_i h_i P_i=0 .
\]
All repeated derivatives by $D$ give the derivatives of this rational identity in $a$ with $b_i,h_i,P_i$ held fixed. A rational function whose Taylor coefficients all vanish is zero. Its simple pole at each of the three distinct values $b_i$ has nonzero residue, impossible.

We are left with a vertical direction $L$ with invertible $A=LF$ and all $Lb_i\ne0$. Then the four $P_i$ represent four distinct lines, those of $A l_i$. The vertical solution space of (3) is one dimensional. Indeed $A^{-1} L'F$ must preserve all four lines $l_i$ for any other vertical solution $L'$, so is scalar. Fix an admissible $D$ with $Da=1$ and normalize $L$ by $Lb_1=1$. Their coefficients can be chosen by minors. Every identity used below can therefore be differentiated by both directions. This case will be impossible too.

## 4. An orbit at fixed memory and its transported variations

At a generic state of the actual germ, integrate $L$ for a small complex time $r$ with $r=0$ at that state. This is an ordinary local flow of the ambient holomorphic vector field. Each $M_i$ and $a$ is constant on it. Write $t_i(r)=b_i(r)$ and $F(r)$ for the values there. All identities from the actual germ continue along this flow by Taylor expansion since all $L$ derivatives vanish on the original germ. Along the orbit the roots read
\[
               F(r)l_i+M_i(a,t_i(r))=0,\qquad
               A(r)l_i=-P_i(r)t_i'(r),\qquad A=LF.                    \tag{4}
\]
Write $\mathcal W$ for the linear span of $F(r)-F(0)$, equally the span of $L^jF$ at the start for $j\ge1$. Projection $W\mapsto Wl_i$ maps $\mathcal W$ onto the full two-space by (2),(4), using the first two derivatives. Write $d=\dim\mathcal W$.

Here are permissible variations of the memory. At the initial state use
$\operatorname{ad}_L^j D$ for $j\ge1$, with brackets $[L,D]=LD-DL$. They fix $a$ and vary the memory by
\[
                       K(x,t;a)(L^jF)l_i .
\]
For any $W\in\mathcal W$ take a linear combination to obtain $K(x,t;a)W l_i$. Bracket this initial field $n-1$ times with $D$ on the left. The resulting vector fixes $a$, and its memory variation at the starting state, evaluated at $x=a$, is
\[
       B_n(t)l_i,\qquad
       B_n(t)= k_n(t)W+\sum_{h=1}^{n-1} k_h(t)W_{nh},\qquad
       k_n(t)=\partial_s^{n-1}K(a,t;s)|_{s=a}.                         \tag{5}
\]
Indeed $D$ differentiates the last argument of $K$ before evaluation at $x=a$ and may also differentiate a coefficient. The reverse term of the bracket differentiates $K(x,t;a)F$ at fixed $a$ and so contributes only $K$ times a common matrix. No unknown derivative of a free profile is being taken here. All matrices in (5) are fixed at the starting state.

Push this one tangent vector forward by the flow of $L$ to every $r$. Denote the variations there by $\delta$. They still fix $a$ and give **the same** $B_n(t)l_i$ for $\delta M_i(a,t)$ throughout the orbit since the flow preserves the memory as a function of its evaluation variables. In particular
\[
            (\delta F)l_i+P_i\,\delta t_i+B_n(t_i)l_i=0.              \tag{6}
\]
For the tangency assertion, the derivative of any root identity at the transported vector equals the initial bracket vector applied to the identity composed with the flow. Its Taylor coefficients are that bracket applied to all $L$ derivatives of the identity, hence zero. The same reasoning works for any further identities described below. Linear combinations at a single initial point need no assertion of identity for uncountably many coefficient choices.

We will use the exact end behavior of the scalar coefficients in (5). Each $k_n$ is a Laurent polynomial in $t-a$ with orders at most $n$ at $a,\infty$, with leading terms
\[
          k_n(t) \sim -(-1)^n\frac{(1/2)_n^2}{n!}(a-t)^{-n}
               \quad(t\to a),\qquad
          k_n(t) \sim -\frac{(-k^2/4)^n}{n!}t^n
               \quad(t\to\infty),                                   \tag{7}
\]
where $(1/2)_n$ is the rising product. In fact $k_n=-\partial_s^n R$ at $s=a$. In (2) of N129, $\zeta=-(s-a)(T-t)/((a-t)(s-T))$. A term with $j$ primitives and the Taylor index $p$ of $h$ has a factor $\zeta^{p+j}((a-t)(s-T))^j$ with $p+j\le n$. Only $p=n,j=0$ gives the pole of order $n$ at $a$, and only $j=n,p=0$ gives the order $n$ at infinity. This verifies (7), including the different factorial rates at the two poles.

## 5. A relation over each opposite function field

Take nonzero constants $\gamma_i$ with $\sum_{i=1}^4\gamma_i l_i l_i^t=0$. They exist and are all nonzero by independence of any three symmetric squares (a quadratic on the projective line has at most two roots unless zero). Taking determinants against $A(r)l_i$ in (6) gives
\[
               \sum_i \gamma_i \det(A(r)l_i,B_n(t_i(r))l_i)=0 .         \tag{8}
\]
The $\delta F$ term drops by the symmetric-square relation. If $d=4$, use $n=1$ and arbitrary $W$. Since $A$ is invertible this gives $\sum\gamma_i J(t_i)l_i l_i^t=0$. It implies equality of all $J(t_i)$, impossible for four different points under a rational function of degree two. Thus $2\le d\le3$.

In fact **each $t_i$ is algebraically dependent over the constants with at least one of the other $t_j$** on the orbit. Here algebraic dependence means a nonzero polynomial relation between the two functions. We give the argument because a one-dimensional analytic orbit need not be an algebraic curve.

Use the field of meromorphic germs in $r$ at an ordinary point. Suppose for example that $t_1$ is algebraically independent of each of $t_2,t_3,t_4$. For each $j=2,3,4$ there is a field derivation $\partial_j$ over the complex constants with $\partial_j t_j=0,\ \partial_j t_1=1$. One may extend the two independent elements to a transcendence basis and then extend the derivation by implicit differentiation over the separable algebraic extension. No continuity of these field derivations is used.

For each $i$ the summand in (8) belongs to a finite-dimensional space over $\mathbb C(t_i)$ spanned by the two entries of $A l_i$, independent of $n$ and $W$. Successively eliminate the last three summands by compositions of monic differential operators in $\partial_j$. After each step the remaining spaces are still finite-dimensional over the respective rational subfields: applying a derivation to a scalar rational function of $t_i$ gives a rational derivative times the fixed germ $\partial_j t_i$. At the $j$ step, take an operator killing all the finitely many coefficient germs of the $j$ space. It kills all rational multiples since $\partial_j t_j=0$. For example kill the first nonzero germ $g$ by $\partial_j-(\partial_jg)/g$, then kill the transformed next germ, and so on. The full composition has some finite order $m$ and is independent of the choice of (5).

Take a basis $g_\alpha$ for the first space over $\mathbb C(t_1)$. Applied to $\sum g_\alpha r_\alpha(t_1)$ the composition has highest derivative $\sum g_\alpha r_\alpha^{(m)}(t_1)$, with all lower coefficients in a fixed finite-dimensional space over $\mathbb C(t_1)$. Complete the basis within that larger space and read the coordinates on $g_\alpha$. The result for a killed element is a square homogeneous linear system of ordinary differential equations in $t_1$ with rational coefficients and identity leading matrix. The rational solutions form a space of finite dimension over the constants by initial data at an ordinary point (or are zero for order zero). Thus every first summand in (8) belongs to one finite-dimensional space over the constants.

This is impossible. To justify even possible cancellation by the other component of $A l_1$, express that summand in the chosen basis, writing its dependence on the two components of $B_n(t_1)l_1$ as a fixed matrix of rational functions of $t_1$. Choose a nonzero row and its largest Laurent growth order at $t_1=a$ (an integer, possibly negative). The vector of leading coefficients of the row is nonzero. Choose $W$ so that $Wl_1$ is not annihilated by that row at leading order, using surjectivity in §4. By (5) and (7) the corresponding rational coordinate has pole order exactly $n$ plus this fixed integer for every sufficiently large $n$. A finite-dimensional space of rational functions cannot have these unbounded pole orders. This proves the asserted dependence.

## 6. Variation of a pair of algebraically related coordinates

We spell out a genericity point before differentiating algebraic identities. At ordinary initial states on the original one-dimensional germ one can select generic ranks of all finite matrices obtained from monomials in $t_i,t_j$ and their repeated $L$ derivatives at $r=0$, for every degree and all pairs. The same applies to the derivatives of $F$ and all required pivots. Indeed each nonidentically zero determinant has at most a discrete zero set on a local disk, and the union here is countable. The construction in §5 applies at such a generic state. Choose a dependent pair, say $i,j$, there. Its dependence of some bounded degree then holds along the vertical flow at *all nearby initial states on the original germ*. Coefficients can be chosen as ratios of finite minors, by solving the finite-rank linear system of Taylor coefficients and holding free coordinates constant. This remains valid for all higher rows by vanishing of the relevant enlarged minors as germ identities. We may use a relation with nonzero derivative in the second variable along the moving orbit. For instance use the least total degree at the generic state. Its irreducible polynomial is unique up to scale since $t_i,t_j$ are nonconstant and lie on an irreducible algebraic plane curve. In characteristic zero the derivative is nonzero in its function field.

For the same pair the map $F\mapsto(F l_i,F l_j)$ is an isomorphism. Since $d\le3$, we have fixed covectors $p,q$ on the two entry spaces, both nonzero, such that on the orbit
\[
                      pF(r)l_i+qF(r)l_j=c.                            \tag{9}
\]
Indeed take any nonzero linear functional vanishing on $\mathcal W$ and use the surjectivity of both projections. Again these coefficients are available as ratios of minors at the initial state, with $c$ computed there. All $L$ derivatives of both the polynomial relation and (9), using coefficients frozen at the initial point, vanish identically on the original germ. Equivalently, for the actual ambient flow $\varphi_r$ the function of the initial state given by each relation evaluated at $\varphi_r$ with the initial coefficients has all Taylor coefficients identically zero on that germ.

Apply any initial bracket vector of (5) to this last statement. Its action on the initial coefficients gives just a finite list of constants depending on the bracket, and the other terms use the transported vector of (6). In detail, if $D_0(t_i,t_j)=0$ denotes the chosen polynomial, then
\[
 (D_0)_1\delta t_i+(D_0)_2\delta t_j=-(\delta D_0)(t_i,t_j),\qquad
 p(\delta F)l_i+q(\delta F)l_j=\delta c-(\delta p)F l_i-(\delta q)F l_j.
\]
The term on the right of the first identity is a polynomial of the same bounded degree. We can subtract from the transported variation a multiple of the flow velocity at each $r$ so that $\delta t_i=0$; this does not change the memory, either right side or (6). Then $\delta t_j$ lies in a fixed finite-dimensional space of germs over the constants, since $(D_0)_2$ does not vanish identically. By (6) it follows that
\[
                  p B_n(t_i) l_i+q B_n(t_j) l_j                       \tag{10}
\]
lies in a fixed finite-dimensional space of meromorphic germs over the constants for all $n$. The contribution $q P_j\delta t_j$ only multiplies that fixed space by one fixed germ. This argument uses actual identities and their differentiated Taylor coefficients. No movement of the true domain or of its wall pressure is supposed.

## 7. The incompatible pole scales

Choose $W$ with $pW l_i=1$; then $qW l_j=-1$ by (9). Put $u=t_i,\ v=t_j$. The functions (10) are rational functions of $u,v$ of the form
\[
        k_n(u)-k_n(v)+\sum_{h<n}\{c_{nh}k_h(u)+d_{nh}k_h(v)\}.         \tag{11}
\]
They span a finite-dimensional space in $\mathbb C(u,v)$, since this subfield injects into the meromorphic germ field. On the compact normalization of the irreducible projective curve of $u,v$ their pole orders are uniformly bounded at every point, by taking a finite basis. Use ordinary local power coordinates on that normalization.

At any point mapping under one function to $a$ or $\infty$, the other must also map there or to the other one of these two values, with the very same positive local degree $m$. Otherwise in (11) the single order $nm_{\max}$ dominates all others for large $n$. The two values cannot be interchanged. If interchanged, cancellation for every large $n$ would require the ratio of the absolute leading coefficients at the two ends in (7) to be the $n$th power of a fixed positive constant from the local coordinate units. Its $n$th root instead tends to infinity or zero by the rising product. If both are poles, their leading Laurent coefficients are equal because the ratio of their $n$th powers is one for all sufficiently large consecutive integers. In fact $u-v$ has no pole there. If it had pole order $h$ with $0<h<m$, the term $u^n-v^n$ has pole order $(n-1)m+h$ with nonzero leading coefficient. All lower terms in (11) have pole orders at most $(n-1)m$. This again contradicts bounded pole order.

Thus $u-v$ is holomorphic on a compact connected Riemann surface, hence constant. A point with $u=a$ exists because $u$ is nonconstant. There $v=a$ as well, so the constant is zero. This contradicts distinct opposite germs. It excludes the last unsolved case of (3) and proves the claim.

## Scope and tests

NCY-18-3 has only three equations and two independent inputs. There is no relation of four symmetric squares there, and the example is not contradicted. This proof never counts a discarded even leg as a regular term. Nor does it assume that a finite regular remainder persists through an arbitrary moving singularity. In particular two simultaneous singular opposite paths, groups using more than two independent inputs, and inactive histories at the rim are not solved by the four-germ result. It gives no direct comparison in the isolated-puncture case. The local argument with (2) would cover certain mixed fields too. The specific plane is used to certify the true physical nonproportionality and elsewhere in the control of the exterior returns, not to force the existence of this terminal diagram. No assertion of full uniqueness or of a counterexample follows.
