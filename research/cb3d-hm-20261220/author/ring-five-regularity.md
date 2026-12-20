# Removal of the meromorphic-bending assumption for five circles

HM author proof supplement to ring-five.md. The same geometry, five carriers, $J$ symmetry and genuine prescribed incident plane are retained throughout. We use §§1–2, the wave-polynomial computation in §4 and the growth argument in §5 of that file. Here we prove analyticity of both second rows on the entire angular plane **without** assuming meromorphic continuation of $\beta$.

**Claim.** No legal physical completion with five concentric supports and $J$-even angular densities exists under the crossing assumptions of rings.md §1. The densities may be arbitrary finite-order distributions.

The proof below has two local tasks. A large logarithmic derivative at a regular point of a single row would generate a square-root branch after a short continuation. The other field and the wave equation forbid that branch. At simultaneous zeros of the two rows we analyze the scaled two-component equations, including the possible resonances. All analytic continuation here is along finite complex angular paths. There is no continuation of a wall on a fixed global chart.

## 1. Local integral equations and the pole test

Work at a prospective finite right boundary of the common angular strip of $u_1,u_2$ as in ring-five.md §2. The equations (B6) there follow from the original real identities (B1) and (B4). On the strip the coefficient $L$ is meromorphic because it is determined by $v/u$ for either nonzero analytic pressure row. Both ratios agree as meromorphic functions by the original real graph identity. We make **no** assumption on $L$ beyond the strip.

Translate and reverse the angular variable so the tested point is $t=0$ and the known side is $\Re t>0$. The two equations, with constants and kernels changed to account for this convention, are
$$
 u_i'=\lambda u_i+B_i,\qquad
 u_i''=(3\lambda^2+\alpha\lambda+\delta)u_i+C_i,\qquad i=1,2.
                                                                    \tag{F1}
$$
Primes refer to the new variable. Here $\lambda$ is common, $\alpha,\delta$ are constants and
$$
 B_i=B_i^0+b*u_i,\qquad C_i=C_i^0+c*u_i,\qquad
 (b*u_i)(t)=\int_{t_*}^t b(t-\xi)u_i(\xi)\,d\xi .
$$
Kernels $b,c$ and the functions with superscript zero are holomorphic on fixed small disks as in (B5). Initially the lower limit $t_*$ is a nearby interior point. On changing to a new lower limit the accumulated earlier integral is included in the holomorphic forcing. The equations hold for every constant complex linear combination with the corresponding linear combinations of the forcings. Every nontrivial combination has a nonzero row by real independence and real values on the physical circle. Formula (B3) with (B5) is available for the full analytic radial germs, uniformly on smaller radial disks. This applies also to continuations along short paths by continuing the integrals along the same paths. A shifted argument in (B3) is interpreted locally as the nearby germ along that path. All Taylor coefficients of the common slope-one graph identities continue as meromorphic identities by the recursion of ring-five.md §4, using only division by a nonidentically zero second row.

We first show a useful forbidden configuration. Fix a small interior point $t_0$ with $u(t_0)u'(t_0)\ne0$ for one combination, and set $h=u(t_0)/u'(t_0)$. Let $B^*,C^*$ denote its earlier forcing terms with the integrals stopped at $t_0$. There is a small positive constant $\varepsilon$, depending only on the bounded local kernels, the two constants and the available chart, such that the following simultaneous inequalities are impossible:
$$
  |h|<\varepsilon,\qquad
  \sup_{|t-t_0|<4|h|}\left(
           \frac{|B^*(t)|}{|u'(t_0)|}
         + \frac{|h|\,|C^*(t)|}{|u'(t_0)|}\right)<\varepsilon .    \tag{F2}
$$
We work in charts with room for these short disks, decreasing $\varepsilon$ if needed. The earlier forcing is analytic on the disks even when they extend beyond the original strip.

To prove this, write $U(z)=u(t_0+hz)/u(t_0)$, so $U(0)=U'(0)=1$ in the new variable. Eliminating $\lambda$ gives
$$
 U''=3(U'-B)^2/U+\alpha h(U'-B)+\delta h^2 U+C .                     \tag{F3}
$$
Here $B,C$ include the normalized earlier terms in (F2) and the current integrals of $U$ with kernels $h^2 b(h\cdot)$ and $h^3 c(h\cdot)$ respectively. Set $q=1/U$, $V=U' q^3$. The inverse problem starting at $q=1,z=0,V=1$ reads, with derivatives now in $q$,
$$
 \begin{split}
    z'&=-q/V,\\
    V'&=6Bq^2-3 B^2q^5/V-\alpha h q+
               \alpha h B q^4/V-\delta h^2 q^3/V-C q^4/V .
 \end{split}                                                       \tag{F4}
$$
The integrals in $B,C$ use $U\,dz=-dq/V$. This is a regular analytic system up to $q=0$. For precision solve the integrated equations on a narrow convex complex neighborhood of $[0,1]$ around the unperturbed functions $z=(1-q^2)/2,V=1$. The integral for $V$ has sup norm and Lipschitz constants for its increment $O(\varepsilon)$ on fixed small balls with $|V-1|\le1/4$ and $|z|\le2$, by the Cauchy bounds on the earlier terms and kernels. In this construction $z$ can be substituted as the integral of $-q/V$ from one before solving for $V$, with a bounded Lipschitz constant. Taking $\varepsilon$ sufficiently small gives holomorphic solutions by contraction and $V$ stays nonzero. For $q>0$ the derivative $z'$ never vanishes, so this describes an actual local analytic continuation along a path, with the original germ by uniqueness. It reaches $z_\#=z(0)$ with
$$
       z-z_\#=-q^2/(2 V(0))+O(q^3),\qquad U=1/q .
$$

The common coefficient along the path is $h\lambda=V/q^2-q B$. For any second row $v$ write $g(q)=q v(t_0+hz(q))$. The first equation (F1) gives
$$
                 g'=q^2 B g/V - h q^2 B_v/V ,
$$
where $B_v$ uses an integral of $v\,dt=-h g\,dq/V$. This is a regular linear integral equation along the whole path. Thus all rows continue with at most a simple pole in $q$. Take a nonzero combination cancelling $g(0)$. For it change the integration endpoint in $B_v$ to zero. The earlier forcing is analytic in $t$ at $t_\#=t_0+h z_\#$, since the previous integral of $g/V$ is convergent. It cannot vanish identically as a germ, or the linear equation with $g(0)=0$ would have only its zero solution. If the forcing has order $n-1\ge0$ in $t-t_\#$, the displayed equation gives $g$ of order exactly $2n+1$ in $q$ by taking the first nonzero power. Consequently the cancelling second row has a first nonzero term proportional to $(t-t_\#)^n$ and the remaining powers are higher, with convergent half-integral expansions. The singular row begins with a nonzero multiple of $(t-t_\#)^{-1/2}$.

### Why the same wave-cone contradiction still works

The cancelling row need not yet be analytic through $t_\#$. Only its first nonzero **integer** degree is needed. In (B3), (B5), after division by $s^2$, the cancelling plane field is an analytic function of $s$ and the shifted argument, plus the direct analytic multiplier of that row, plus an integral of it from the singular point. To check the analytic forcing, stop the earlier integral at the singular point along the actual path. The integrable half powers cause no obstruction and the kernel is analytic in the final argument. The direct multiplier at $s=0$ is $1/2$ and the new short integral gains one order. The shifted argument has the form $t-t_\#\pm\log(1+s)$, before a possible overall sign. Thus the first homogeneous term of the plane data is an ordinary polynomial of some finite degree at most $n+2$. Indeed all fractional contributions have strictly higher degree than $n+2$ and the restriction after division by $s^2$ to $s=0$ has a nonzero coefficient at degree $n$. The leading polynomial is nonzero.

One can now scale as in ring-five.md §4 with the angular displacement taken in a complex sector meeting the continued branch. The common scale can be complex along a fixed ray, and the signs of the displacement and $s,X$ chosen so the singular plane term is $S^2(P+S)^{-1/2}$ up to a nonzero constant. These choices preserve the slope-one branch. The uniform normal Taylor convergence estimate there gives the limiting wave polynomial for the cancelling field from its leading polynomial plane data. For the singular field it gives (B11). The vanishing on the shared slope-one branch follows from the same meromorphic Taylor identities along the path, and the nonzero simple slope derivative after division by $S^2$. But a nonzero homogeneous wave polynomial cannot vanish on (B12), as shown in that section by its highest ordinary degree in $z,w$. This proves the impossibility of (F2). In particular this argument did not require single-valuedness of $\lambda$ near the proposed branch point.

## 2. Orders at the first angular boundary

Work on a fixed sufficiently short closed subsector $|\arg t|\le\theta<\pi/2$ of the known half-disk, and use larger such subsectors for interior derivative estimates. The same arguments work on any such subsector. First $u,u'$ for the two rows are bounded near zero. Indeed along radial paths from a fixed small radius, the earlier analytic forcing terms are bounded uniformly by
$$
                     C\left(1+\int_{\rm preceding\ arc}|u|\,|dt|\right)
$$
on a fixed smaller chart. Here the initial points along a fixed small circular arc cause only a bounded change of earlier forcing. By the exclusion of (F2) we obtain
$$
       |u'|\le C'\left(1+|u|+
                       \int_{\rm preceding\ arc}|u|\,|dt|\right).
$$
For if the right side with a sufficiently large constant were exceeded, $|h|$ and both ratios would be small on the required disk. Zeros of $u$ are covered by continuity from nearby nonzero points. Integration gives the bounds by the elementary Gronwall inequality along these paths. Hence each $u$ has a limit at zero, common to the subsectors by the derivative bound.

Change all lower limits to zero, absorbing the integrals up to zero in the holomorphic forcings. If some row has nonzero limit, solve (F1) for $\lambda=(u'-B)/u$ and substitute in the second equation. The scalar second-order equation has bounded right side, so $u'$ has a limit. Analytic local existence from these two limits now gives an extension. For clarity, the integrated equation and its first derivative form a contraction on a small disk with $u$ separated from zero, because the earlier forcing and convolution kernels are analytic. The given branch is that solution by the same contraction on the ray, followed by uniqueness. The other first equation then extends the other row. We therefore take both rows to have limit zero.

For any nonzero constant combination put
$$
             n=\min\{\operatorname{ord}_0 B^0+1,\
                           \operatorname{ord}_0 C^0+2\}.            \tag{F5}
$$
The order of the zero function is infinite. Then $n$ is finite and
$$
                       u(t)=O(|t|^n),\qquad u'=O(|t|^{n-1}).       \tag{F6}
$$
Here is a direct estimate. On a ray interval from zero of length $r$, let $M$ be the maximum of $|u|$. If $M$ is arbitrarily large compared with $r^n$, select a point $t_0$ on the interval with $|u'(t_0)|\ge M/(2r)$, $u(t_0)\ne0$. Such a point exists by integration and continuity. Then $|h|\le2r$. On the disk in (F2) the earlier terms, integrating from zero to $t_0$, are bounded respectively by
$$
              C(r^{n-1}+r M),\qquad C(r^{n-2}+r M)
$$
where a negative power in this upper bound is harmless. Thus (F2) holds for small $r$ and large $M/r^n$, a contradiction. If both analytic forcings vanish identically, omit both pure powers and the same argument excludes every $M>0$ for small $r$, contrary to nontriviality. This proves the value bound. The derivative bound follows by Cauchy estimates on a smaller subsector.

Choose a basis of two constant combinations so their orders $n_1,n_2$ are nondecreasing, and if equal, their two leading forcing pairs are independent. This is just elimination on the two leading coefficients in (F5). If the leading pairs are dependent, cancel one, which raises that order, and (F5) is finite for the new row. Either way no differentiation of the chosen combination coefficients is involved.

## 3. The scaled system and its constant limits

Use the notation $\dot f=t f'(t)$. Define
$$
 \begin{split}
 A_i&=t^{-n_i}u_i,\qquad y=t\lambda,\\
 D_i&=C_i^0-(B_i^0)' + (c-b')*u_i,\\
 p_i&=t^{1-n_i}B_i,\qquad q_i=t^{2-n_i}D_i,\\
 J(t,y)&=y+2y^2+\alpha t y+(\delta-b(0))t^2,\qquad
 M=\dot y-J(t,y).
 \end{split}
$$
Direct comparison of the derivative of the first equation of (F1) with the second gives
$$
       \dot A_i=(y-n_i)A_i+p_i,\qquad M A_i=q_i-y p_i .             \tag{F7}
$$
These are meromorphic identities on the known punctured sector. By (F6) the $A_i$ are bounded there. Each $p_i$ is an analytic function of $t$ plus $t^2$ times a bounded analytic integral of $A_i$ along the segment from zero to $t$. Explicitly the integral factor in $p_i$ is
$$
                 \int_0^1 b(t(1-v)) v^{n_i} A_i(tv)\,dv .
$$
The factor in $q_i$ instead has multiplier $t^3$ and kernel $c-b'$. Write $b_i,d_i$ for the limiting constants of $p_i,q_i$ respectively. Each pair $(b_i,d_i)$ is nonzero, by (F5) and the triangular leading change $C^0\mapsto C^0-(B^0)'$. If $n_1=n_2$ these pairs are independent.

We classify all limits of $A_i(r z)$ as $r\downarrow0$ in smaller open subsectors $z\ne0$. Boundedness gives locally uniform subsequential limits with all derivatives, by holomorphic compactness. The limiting functions are bounded for all positive $z$, and $p_i,q_i$ tend to $b_i,d_i$. If one limiting function is not identically zero, the first equation determines the limit of $y$ on any subdomain avoiding its zeros. The other limiting function cannot be identically zero, by both equations and the nonzero forcing pair. Thus locally we have (F7) with constants $b_i,d_i$ and $J=J_0(y)=y+2y^2$, taking $\dot f=z\partial_z f$ for these limits.

If the two constant pairs are dependent, $n_1\ne n_2$. Wherever $M\ne0$ the second equation would give proportional limiting rows with the same proportionality as the constant pairs. The first equation then contradicts the different $n_i$. Hence $M=0$, and $d_i-y b_i=0$ gives a constant $y=k_0$ equal to $0$ or $-1/2$. The first equation gives
$$
                         A_i=b_i/(n_i-k_0)                         \tag{F8}
$$
since the other solution term is proportional to $z^{k_0-n_i}$, unbounded near zero. Both $b_i$ are nonzero.

If the two pairs are independent, $M$ cannot vanish identically. On an open set where it is nonzero put $L=\dot M/M+y$. Differentiate the algebraic equation in (F7) and use the first one. For later use we display the identity for variable $p_i,q_i$:
$$
   p_i(2\dot y-J)+(q_i-y p_i)L
                     =\dot q_i-y\dot p_i+n_i(q_i-y p_i).          \tag{F9}
$$
In the limiting constant system the two rows have nonzero determinant $b_1d_2-b_2d_1$. Thus $\dot y=P(y)$, $L=L_0(y)$ with $P$ quadratic at most and $L_0$ linear at most. Put $Q=P-J_0$. The identity for $\dot M$ yields
$$
                   \Phi(y):=Q'(y)P(y)-(L_0(y)-y)Q(y)=0.           \tag{F10}
$$
This polynomial is nonzero. Indeed if $l$ is the coefficient of $y$ in $L_0$, the coefficient of $y^2$ in $2P-J_0$ is $l$ by (F9). Hence $P,Q$ have quadratic coefficients $(2+l)/2,(l-2)/2$. If the latter is nonzero, the cubic coefficient in $\Phi$ is three times it. If $l=2$, the quadratic coefficient in $\Phi$ is the linear coefficient in $Q$. If both vanish, a nonzero constant $Q$ gives a nonzero $\Phi$ since $l=2$. The case $Q\equiv0$ is impossible on the open set with $M\ne0$. Therefore $y$ is constant, with finitely many possibilities. Then $M=-J_0(y)\ne0$ is constant, so both $A_i$ are nonzero constants by (F7). Necessarily $n_1\ne n_2$, since for equal orders (F7) makes the two forcing pairs proportional.

Altogether the cluster set of $(A_1(t),A_2(t))$ along the positive radius is finite, allowing also the pair $(0,0)$. It is connected, being the intersection of nested compact connected closures of the tails of a continuous path. Thus it has only one point. All the rescaled limits are constant and the convergence is uniform on each smaller closed subsector, by applying local compactness with $r=|t|$ and comparing at $z=1$. The same holds for logarithmic derivatives of positive order, whose limits are zero. In particular, in the nonzero case $y$ tends to a fixed $k_0$ by the first equation and is regular in the punctured smaller sector for sufficiently small $|t|$.

We use repeatedly the following elementary feature of these integral equations. Any of the normalized memory terms just described is an analytic operation on bounded holomorphic functions on a disk, or on bounded functions on a positive radial interval, with uniform Lipschitz bounds on fixed small balls. Its first logarithmic derivative can be expressed using kernels, endpoint values and analytic factors without derivatives of $A_i$. For example if $I=\int_0^1 b(t(1-v))v^n A(tv)\,dv$, then
$$
          \dot I=b(0)A(t)-(n+1)I
                      +t\int_0^1 b'(t(1-v))v^n A(tv)\,dv.
$$
The second logarithmic derivative uses at most $\dot A_i$, supplied by (F7). The same formulas hold for higher fixed powers of $v$ in the weight. All operations are causal along the radius, so uniform estimates on $0<|s|\le |t|$ suffice. We may work with the real positive radius to identify an analytic extension. Once a holomorphic disk solution of the necessary equations agrees on that radius, the identity theorem gives the original germ on the interior overlap.

## 4. The case of two zero limits

Suppose $A_1,A_2\to0$. Use the second equation of (F1) multiplied by $u$ and eliminate $\lambda u=u'-B$ by the first. After scaling by $t^{2-2n}$ this gives, for each row,
$$
 \begin{split}
 A\,[\ddot A+(2n-1)\dot A+n(n-1)A]
     &=3(\dot A+nA-p)^2+\alpha t A(\dot A+nA-p)\\
     &\quad+\delta t^2 A^2+t^{2-n} C A .                           \tag{F11}
 \end{split}
$$
Therefore $b_i=0$ for both rows and $d_i\ne0$. The limits of $t^{2-n_i}C_i$ are $d_i$ in this case. The $n_i$ are distinct. Let $h_i$ be the vanishing order of the analytic part of $p_i$ at zero, initially allowing the value infinity. Then $h_i\ge1$.

We claim that $h_i$ is finite and
$$
           A_i=O(t^{2h_i}).
$$
To prove this, fix a smaller cone and suppress the index. If the claim fails, along some rays take $M_0=\max_{0\le s\le r}|A(s e^{i\theta})|$ arbitrarily large compared with $r^{2h}$ as $r\to0$. When the analytic part is absent use any $M_0>0$ and omit the corresponding powers. Start at a maximizing point. From a current point of modulus of the function $M_j$, if its complex logarithmic disk of radius $M_j^{1/4}$ contains a value larger than $2M_j$, move on a logarithmic segment to the first point of that doubled size. Continue until the disk has supremum at most $2M_j$. Here the disk uses a local logarithm of the variable $t$. We take an ordinary disk in that logarithm. The process terminates. Indeed all such shifts stay in a slightly larger cone and within a factor two of the initial radius for small $r$. To check this, the sum of the displacement bounds up to any step is at most a fixed constant times the last $M_j^{1/4}$ by doubling, and the uniform supremum on the larger cone at radii $\le2r$ tends to zero. Thus induction keeps every tested disk inside those bounds, precluding infinite doubling.

At the final point put $M=M_j$. Cauchy estimates give $|\dot A|\le C M^{3/4}$, $|\ddot A|\le C M^{1/2}$. The earlier integrals can be taken along the original radial segment up to its maximizing point and then the constructed log segments. Along this entire path $|A|\le M$ and the length is bounded by a constant times the final radius. Consequently $|p|\le C(r^h+r^2 M)=o(\sqrt M)$ and $t^{2-n}C\to d\ne0$. In (F11) all terms except the last are $o(M)$, impossible. This also rules out an identically absent analytic part. The claim follows.

Write the leading term of $p_i$ as $e_i t^{h_i}$, $e_i\ne0$. The memory contributes only $O(t^{2+2h_i})$. By (F11) and Cauchy estimates on smaller cones,
$$
       A_i/t^{2h_i}\ \longrightarrow\ -3 e_i^2/d_i,\qquad
       t^{h_i} y\ \longrightarrow\ d_i/(3e_i).
$$
The second relation uses the first equation in (F7). Since $y$ is common, $h_1=h_2=h$ and $d_i/e_i=\xi$ is common. Set
$$
 V_i=t^{-2h}A_i,\quad Y=t^h y,\quad
 K_i=n_i+\dot p_i/p_i,\quad T_i=q_i/p_i,\quad
 \widehat T_i=t^h T_i,\quad \Delta=T_2-T_1 .
$$
Then $Y\to Y_0=\xi/3\ne0$ and $\widehat T_i\to\xi$, $K_i\to n_i+h$. Also $t^{2h}M\to-2Y_0^2$ and $t^h L\to Y_0$ for $L=\dot M/M+y$. These derivative limits follow by Cauchy estimates in the logarithmic variable on smaller cones.

The equations for $A_i/p_i$ give
$$
        \dot T_i-\dot y=(L-K_i)(T_i-y)+M.                            \tag{F12}
$$
Subtract them and multiply by $t^h$. Since $t^h\dot\Delta\to0$, the result shows $\Delta\to2(n_2-n_1)\ne0$. The independent analytic parts of $\widehat T_i$ therefore have difference divisible by $t^h$. Indeed each $\widehat T_i$ equals the ratio of the analytic parts of $q_i$ and $p_i/t^h$ plus an integral error with an explicit factor $t^{2+h}$. Thus $\Delta$ can be written using an analytic part and a $t^2$ multiple of bounded integrals of $V_i$, with no singular division. We now show directly that this apparently irregular case is analytic.

For clarity define the following expressions using just $t,Y,V_i$ and their bounded memory integrals:
$$
 \begin{split}
 \widehat J&=t^{2h}J(t,t^{-h}Y),\\
 \widehat L&=(t^h\dot\Delta+K_2\widehat T_2-K_1\widehat T_1
                                      -(K_2-K_1)Y)/\Delta,\\
 2P&=\widehat J+t^h(\dot{\widehat T}_1-h\widehat T_1)
                      -(\widehat L-t^hK_1)(\widehat T_1-Y),\\
 Q&=P-\widehat J .
 \end{split}
$$
By (F12) and (F7) these equal $t^hL,t^{2h}\dot y,t^{2h}M$ for $\widehat L,P,Q$ respectively. The unknowns satisfy
$$
 \begin{split}
      Q V_i&=q_i-Y(p_i/t^h),\\
      t^h\dot Q-2h t^h Q&=(\widehat L-Y)Q .                         \tag{F13}
 \end{split}
$$
In the second equation evaluate the total derivative by inserting
$$
    t^h\dot Y=P+h t^h Y,\qquad
    t^h\dot V_i=(Y-(n_i+2h)t^h)V_i+p_i/t^h ,
$$
which follow from the same equations. Thus (F13) is a system of analytic algebraic and integral operations with **no derivatives of the unknown functions**. In detail the first derivatives of the memory terms in $p_i/t^h$ and $q_i$ still have the explicit factors $t^{2+h},t^{3+2h}$, respectively, with endpoint values of $V_i$ allowed, by the identity at the end of §3. Those in $\Delta$ retain $t^2$. On the additional differentiation in (F13) any $\dot V_i$ is multiplied by at least $t^h$ before substitution. All resulting nonlocal dependence in this equation or the coefficients $Q,\widehat L$ has a strictly positive power of $t$, with uniformly bounded Lipschitz constants for the remaining expressions on a small fixed ball about the limiting constants. The denominators $p_i/t^h$ and $\Delta$ are bounded away from zero there after decreasing the chart.

At $t=0$ the limiting expressions as functions of $Y$ are
$$
 \widehat L_0=(\xi-Y)/2,\qquad
 P_0=Y^2-(\xi-Y)^2/4,\qquad Q_0=P_0-2Y^2 .
$$
Accordingly the limiting second equation is
$$
            Q_0'(Y)P_0(Y)-(\widehat L_0(Y)-Y)Q_0(Y)=0 .
$$
At $Y_0=\xi/3$ its derivative is $-6Y_0^2\ne0$, since $P_0(Y_0)=0$, $P_0'(Y_0)=3Y_0$, $Q_0'(Y_0)=-Y_0$. Also $Q_0(Y_0)=-2Y_0^2\ne0$. Thus the full limiting Jacobian in $(Y,V_1,V_2)$ is invertible.

It follows that (F13) has a unique small solution near these constants on a short positive interval and that the solution is analytic through zero. For explicit justification subtract the inverse of this constant Jacobian times the equations from the vector of unknowns. In the supremum norm on a small ball the limiting map has arbitrarily small Lipschitz constant as the ball shrinks. The remaining terms have Lipschitz constant tending to zero with the radius of the domain, by the indicated powers of $t$ and the segment integral bounds. The map preserves the ball and contracts on it, both on a short real interval and on bounded holomorphic functions of a small disk. Restriction and uniqueness identify the given branch with the analytic solution. This proves the assertion for the case of both zero limits.

## 5. Nonzero limits with dependent forcing pairs

Return to the original normalization of (F7). When the limiting forcing pairs are dependent and the limiting rows are nonzero, (F8) holds. Then
$$
                   y=\frac{q_1 A_2-q_2 A_1}{p_1 A_2-p_2 A_1}
$$
by (F7). The limiting denominator is nonzero because $n_1\ne n_2$ and both $b_i$ are nonzero. As a function of possible nearby row values, the quotient at $t=0$ is the constant $k_0$. Hence $y-k_0$ is $O(t)$ as an analytic integral operation, also in its Lipschitz bound. Put $A_i^*=b_i/(n_i-k_0)$. Then
$$
 A_i(t)-A_i^*=\int_0^1 v^{n_i-k_0-1}
          \left[(y(tv)-k_0)A_i(tv)+p_i(tv)-b_i\right]\,dv .
$$
This follows by integrating the first equation of (F7) using the positive exponent $n_i-k_0$. The operator is again a contraction on a sufficiently small disk and on the radial interval, with the same limiting values, so both rows extend analytically.

## 6. Nonzero limits with independent forcing pairs

Here the determinant of the two rows in (F9) stays nonzero near zero, and $M\to-J_0(k_0)\ne0$. To avoid confusion with §4, use $P,Q,L_0,\Phi$ for the constant-coefficient polynomials of §3. Solving (F9) gives
$$
 \dot y=\mathcal P,\qquad M=\mathcal Q=\mathcal P-J,\qquad
 L=\mathcal L,\qquad A_i=(q_i-y p_i)/\mathcal Q .                   \tag{F14}
$$
The expressions $\mathcal P,\mathcal Q,\mathcal L$ depend analytically on $t,y$ and on $p_i,q_i,\dot p_i,\dot q_i$. Their limits at $t=0$ with the scalar argument left free are $P(y),Q(y),L_0(y)$. Their dependence on $A_i$ has Lipschitz constant $O(t^2)$ by the memory formula of §3. As $Q(k_0)\ne0$, the last expression of (F14) is a contraction for the rows given any $y$ sufficiently close to $k_0$. We may therefore use the rows as bounded analytic integral operations of the scalar $y$, both on the segment and on a disk. In particular differences of rows for two choices of $y$ have uniform bounds by a constant times the supremum of the difference of $y$ on the preceding segment, as one sees by absorption. Analyticity of these operations on small balls follows also by uniform iteration of the analytic contraction.

The identity
$$
                \dot{\mathcal Q}-(\mathcal L-y)\mathcal Q=0         \tag{F15}
$$
is now an algebraic and integral equation $\mathcal F=0$ after inserting $\dot y=\mathcal P$ and $\dot A_i=(y-n_i)A_i+p_i$ in the total derivative. Only the second derivatives of memory terms may use $\dot A_i$ and they have the prefactor $t^2$ or higher. Its limiting polynomial is (F10). The difference from $\Phi(y)$ is $O(t)$ in values and Lipschitz bounds. The same estimates apply to $\mathcal P-P(y)$. All these statements are uniform on shorter initial segments. If $k_0$ is a simple root of $\Phi$, the constant-Jacobian contraction of §4 applied to (F15) proves analyticity. We treat multiple roots below rather than assuming simplicity.

### 6.1. Possible characteristic exponents

Suppose $\Phi(k_0)=\Phi'(k_0)=0$. Let $\rho=P'(k_0)$. We claim that $\rho$ is real, and if it is positive it is either irrational or an integer.

For detail use the constant system and differentiate it at the equilibrium. The infinitesimal scalar variation with $\dot{\Delta y}=\rho\Delta y$ obeys the linearized equations (F7) with $p_i=b_i,q_i=d_i$. To check that no equation is lost here, take as above $A_i(y)=(d_i-y b_i)/Q(y)$. If $\dot y=P(y)$, then (F9) gives
$$
 \dot A_i-(y-n_i)A_i-b_i
             =-A_i\left(\frac{\dot Q}{Q}-(L_0-y)\right)
             =-A_i\Phi(y)/Q(y).
$$
Thus its linear residual vanishes at the multiple root. With $\Delta y$ of amplitude one, the two linearized equations read
$$
   (\rho+n_i-k_0)\Delta A_i=A_i^*,\qquad
   -J_0(k_0)\Delta A_i+(\rho-1-4k_0)A_i^*=-b_i .
$$
Each $A_i^*$ is nonzero. Use $b_i=(n_i-k_0)A_i^*$ to obtain
$$
     (n_i+\rho)^2-(1+6k_0)(n_i+\rho)+3k_0^2=0.                     \tag{F16}
$$
The orders are distinct. With $d=n_2-n_1>0$ the two roots therefore give
$$
 d^2=1+12k_0+24k_0^2,\qquad
 n_1+\rho=(-1\pm\sqrt{3+6d^2}-2d)/4 .
$$
In particular $\rho$ is real. For positive rational $\rho$ the positive square root is an integer $3v$, and $3v^2-2d^2=1$ with $d$ odd. Then $v\equiv1\bmod4$. Indeed the smallest solution is $(v,d)=(1,1)$ and for $d>1$ a smaller positive solution is $(5v-4d,5d-6v)$. Positivity follows from $v/d>\sqrt{2/3}>4/5$ and $v/d<5/6$ for $d\ge5$. The value $d=3$ gives no integer solution. Both coordinates decrease and the first stays unchanged modulo four. This proves the congruence. The positive sign in the root formula then gives $n_1+\rho$ an integer, as claimed.

### 6.2. The scalar singular equation

Write $z=y-k_0$. We have
$$
 \dot z=\rho z+\mathcal N,\qquad
 \mathcal N=O(t+|z|^2),\qquad
               \Phi(k_0+z)+O(t)=0 .                               \tag{F17}
$$
Here and below asymptotics can be taken along the real positive radius. The difference bounds for $\mathcal N$ on each initial segment are a constant times $t+\sup|z_1|+\sup|z_2|$ times the supremum of the difference, by (F14) and subtraction of the linear term. The last equation gives $z=O(t^{1/m})$ where $m\ge2$ is the multiplicity of the root in the nonzero polynomial $\Phi$.

We give the expansion and convergence argument for (F17) to make precise the treatment of positive, potentially resonant exponents. In all the following substitutions the integral operations in (F14)–(F15) preserve finite expansions in positive real powers of $t$ with polynomial coefficients in $\log t$. Indeed multiplication and analytic composition have that property by finite Taylor expansion about the limiting constants. Each segment integral is handled termwise using
$$
         (tv)^\gamma(\log(tv))^j
               =t^\gamma v^\gamma(\log t+\log v)^j
$$
and integrability with the fixed nonnegative powers of $v$. A remainder $O(t^a)$ with $a>0$ keeps this bound under the integral. The contraction defining the rows in (F14) needs only finitely many iterations at any given order because the error of each iteration gains a factor $O(t^2)$. The same assertions hold with a fixed positive power of $t$ times the errors in (F15). All coefficient operations without any $t$-gain there reduce exactly to $\Phi(k_0+z)$.

Starting from the bound on $z$, the scalar differential equation produces such expansions through every fixed order. Here are explicit induction details. Choose $0<\epsilon<1/m$ also less than $\rho$ when $\rho>0$. Suppose a finite expansion of $z$ has remainder $O(t^a)$ with $a\ge\epsilon$, initially the zero expansion and $a=\epsilon$. By the difference bounds the substitution in $\mathcal N$ has error $O(t^{a+\epsilon})$, after using the preceding finite expansion rules for the substituted expression. If a truncation reaches a logarithmic power exactly at the cutoff, retain that whole power with its logarithmic polynomial. To solve
$$
                  (\dot{\ }-\rho)z=\mathcal N ,
$$
integrate each monomial by the factor $t^{-\rho}$. This preserves its exponent and raises its log degree only at exponent $\rho$. A forcing remainder $O(t^b)$ with $b>\rho$ integrates to $O(t^b)$ plus a possible constant multiple of $t^\rho$, by integrating the remainder from zero. For $b<\rho$ use an integral toward a fixed positive endpoint and absorb $t^\rho$ into the remainder. For $b=\rho$ the bound is $O(t^b(1+|\log t|))$. The free term of exponent $\rho$ is absent for $\rho\le0$ by $z\to0$. Thus we can increase $a$ by at least $\epsilon/2$ at each stage, retaining all terms needed below the new cutoff. Coefficients at strictly lower orders agree by uniqueness of finite expansions. These instructions prove the assertion about all fixed orders and do not require prior convergence of a formal expansion.

If $\rho\le0$, all terms are ordinary positive integer powers. If $\rho>0$ is irrational, the only possible nonintegral terms are integer powers of $t$ times powers of $t^\rho$. No log is created, since at exponent $\rho$ the forcing has no term. Indeed apart from terms with a positive integer gain it begins in degree two in $z$, and before $\rho$ is reached only integer powers have occurred. The initial nonintegral term could only be a nonzero free term $c t^\rho$. This term is impossible by (F15). At order $t^{m\rho}$ the coefficient in (F15) would be $\Phi^{(m)}(k_0)c^m/m!$. Every other contribution involving a positive ordinary integer power is excluded there by irrationality, and every contribution to the pure $m$th power in $\Phi$ uses exactly $m$ first free terms. This is a contradiction. Consequently all the terms are ordinary integer powers also in this case.

If $\rho>0$ is an integer, the only possible first logarithmic term is $c t^\rho\log t$ from resonance. In higher orders the degree in $\log t$ at order $j$ is at most $\lfloor j/\rho\rfloor$, by multiplication and the integration rule above. A term of degree $m$ in $\log t$ at order $m\rho$ in (F15) can therefore only come from $m$ first logarithmic terms in $\Phi(k_0+z)$. Any ordinary positive power gain or factor without a log at positive order would lower that maximum degree. Its coefficient is again $\Phi^{(m)}(k_0)c^m/m!$. Thus $c=0$, and no logarithms occur. Together with (F16) this exhausts the possibilities.

Finally take an integer $N>\max(1,\rho)$ and the ordinary Taylor polynomial $Z$ through degree $N$ computed above. The actual remainder is $O(t^{N+1})$ and
$$
           \mathcal N(t,Z)-(\dot{\ }-\rho)Z=O(t^{N+1}).
$$
For the second assertion one may insert the finite expansion in the scalar equation and compare coefficients by the integrating-factor rule, which also accounts for a resonant free coefficient. The expression involving only $Z$ is analytic in a disk by (F14), so that bound holds there. Solve for the remainder $w=z-Z$ by the integral
$$
 w(t)=\int_0^1 v^{-\rho-1}
       \left[\mathcal N(tv,Z+w)
                 -((\dot{\ }-\rho)Z)(tv)\right]\,dv .
$$
In this formula $\mathcal N(tv,Z+w)$ evaluates the entire causal operation at $tv$. On both a disk and an interval use the norm $\sup|w(t)|/|t|^N$. The residual at zero remainder has norm tending to zero with the radius, and the Lipschitz bound on a fixed ball tends to zero since $Z(0)=0$ and $\int_0^1 v^{N-\rho-1}dv$ is finite. Thus the map contracts there. The actual branch satisfies this equation by its remainder bound. The disk solution agrees with it on the interval and supplies the analytic germ. Equation (F14) now extends both normalized rows and hence the two original rows. This concludes the last case.

## 7. Consequence and scope

Each point of any proposed finite angular boundary admits continuation of the two original second rows. The argument used the meromorphic ratios only on the known strip and its chosen short regular continuations. Compactness of a period enlarges the strip, so the two second rows are entire by the evenness in $\phi$. Apply ring-five.md §5, which uses the precise travelling-plane factorial forcing and no growth assumption on the bending. Its maximum estimate forces the angular factorial bounds of both real phases, and the five-row inverse gives those bounds on every source density. The compact-cut argument in rings.md §4 and R191 excludes the resulting distinct physical mirror pair. This proves the claim.

The scalar equation (F1) depended on having a single remaining row after the two zero rows on **both** circles. A sixth independent carrier already changes this input. The angular evenness was used to obtain the actual two-phase identity (B1) at the right-angle rim. These restrictions concern the present exclusion and give no criterion settling the full CB question.
