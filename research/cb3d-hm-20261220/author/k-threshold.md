# The threshold between a true aperture load and a singular continuation

HM author contribution. This theorem needs neither a special analytic cap nor a continuation hypothesis at either rim. It applies to the fixed two-circle smooth graph geometries of k-reentry.md with transverse crossings, at the same unit plane. It distinguishes a failure **before reaching the aperture**, a failure of the allowed budget there, and the subsequent positive chamber question. Notation is as in ports.md, k-reentry.md and k-price.md. In particular the true mixed nullspace is allowed.

## 1. Result

Let $\rho(X)=\operatorname{dist}(X,\bar I)$ and let $A_n$ be the minimum disk norm for exact agreement on spherical degrees through $n$ in (K1). Put
$$
 R(m)=\min_{\|\alpha\|\le m}\|T\alpha-\beta\|,\qquad
 P(t)=\left(\sum_{s_j\ge e^{-t}}
                \frac{|\langle\beta,v_j\rangle|^2}{s_j^2}\right)^{1/2}
$$
where $Tu_j=s_jv_j$ is the full chamber singular system. All the statements apply in the $J$-even spaces under that symmetry as well.

A **continuation off the disk** means a single Helmholtz solution $U$ on $G_K\setminus\bar I$ with $U=Z$ throughout $E$. It must be locally $H^1$ up to $\partial K$ away from $\bar I$, with zero trace on $\partial K\setminus\bar I$, including finite local energy through the outer edge. There is no bound whatsoever at the slit, even at its interior. Such a continuation is unique and mirror-even by connectedness. It is of **polynomial growth** at the disk if for some $C,p_0$ and a fixed ball $B$ containing a neighborhood of $\bar O$,
$$
            \|U\|_{H^1(B\cap G_K\cap\{\rho>t\})}
                       \le C t^{-p_0}\qquad(0<t<t_0).
$$

The following four conditions are equivalent.

* A continuation off the disk exists.
* $\log(2+A_n)=o(n)$.
* $R(m)=O_s((2+m)^{-s})$ for every $s>0$.
* $\beta\in\operatorname{ran}(TT^*)^{\gamma/2}$ for every $0<\gamma<1$.

The following stronger conditions are also equivalent to each other.

* There is a continuation off the disk of polynomial growth.
* $A_n=O((2+n)^p)$ for some $p$.
* $R(m)\le C\exp(-c m^\sigma)$ for some $\sigma>0$.
* $P(t)=O((2+t)^p)$ for some $p$.

When continuation off the disk exists, there are constants such that for large integers $n$,
$$
             P(cn)\le C(1+A_n),\qquad
             A_n\le C(1+P(Cn)).                                   \tag{T1}
$$
In particular the upper and lower polynomial exponents of $2+A_n$ and $2+P(n)$ agree, even when different from each other. Also $B_n$ of k-price.md can replace $A_n$ in these tests by (P1).

The bounded case $A_n=O(1)$ is **exactly** $\beta\in\operatorname{ran}T$ by (K3) and (P1). That endpoint is stronger than any of the approximation conditions: the implications above do not assert that a polynomially growing continuation has an $L^2$ jump. Even a bounded disk cost leaves the physical return equation. These tests all concern one fixed body.

## 2. Uniform local estimates

We record the estimates with the aperture radius denoted by $a$ and the outer crossing radius by $b>a$. All constants are for this one body. The annular solid $K$ is between $x=\pm |f(u)|$ for $a<r=|u|<b$, with smooth graphs and nonvanishing opening slopes. Near $r=a$,
$$
                 \rho^2=x^2+(r-a)_+^2 .
$$

We use the interior three-ball propagation of (K7) and its smooth Dirichlet half-ball version in rim-price.md §1, based on the frequency calculation of rim-moments.md §5. In the latter, one lifts by $e^s$ in one extra variable, flattens the wall by normal coordinates, and extends oddly. The divergence coefficients are uniformly elliptic and Lipschitz. At the wall there are no mixed normal and tangent terms, so reflection gives exactly the weak equation. The three-ball inequality applied in the flattened chart propagates from a fixed interior subball to the half-ball including the face. Scaled families here have bounded chart distortion, bounded derivatives through order three and uniform positive chart radii in scaled coordinates. Thus all exponents for fixed ratios can be taken uniform. This argument never reflects across an edge. Gradients on smaller neighborhoods follow by the energy estimate with a cutoff and zero trace, with a loss $O(t^{-1})$ at scale $t$.

Here are the chains used on $\{t\le\rho\le 2t\}$ for small $t$.

1. Where $r\le a-C_0t$ for a sufficiently large fixed $C_0$, the shell is the pair $t\le|x|\le2t$. One may start with a ball of radius $c_0t$ about the disk point below it and go a fixed number of steps of size comparable to $t$ inside $\{\rho<C_1t\}$. Alternatively start with a ball at $x=-4t$ or $4t$ on the same side and avoid the disk completely.
2. Where $|r-a|\le (C_0+2)t$, use local coordinates $\xi=x/t$, $v=(r-a)/t$, and arclength along the circle divided by $t$. In these coordinates the inner wall graphs for $v\ge0$ are $\xi=\pm v\,b_t(v,\cdot)$ with $0<c\le b_t\le C$ and all needed chart bounds uniform, by division of the smooth graph by $r-a$. For $v<0$ there is no wall. For propagation avoiding the slit from the negative side, the interior region near the shell is below the graph $\xi=-v_+ b_t$, and the positive side is its reflection. On the shell the distance to the edge is at least one in the scaled coordinates. Any target sufficiently close to a face has $v\ge c'>0$ and is treated in a uniformly smooth half-ball. Interior starting points for those half-balls, and all remaining targets, have a fixed clearance. Descend first to a fixed negative level below both graphs throughout the bounded chart, then move to a point with $v=-2$, or use the reflected construction. These paths have fixed clearance from the wall and slit by the uniform slope bounds. For fields defined through the slit one can also start on a subdisk of radius $c_0t$ at $v=-2$ and move to that negative level. The paths fit in a fixed enlargement $\rho<C_1t$. A bounded number of balls per chart therefore suffices.
3. The number of required charts and balls for the full shell is at most $C t^{-C}$. Fixed inverse powers of $t$ below absorb this number, rescaling of norms and one gradient loss. For propagation avoiding the slit from a remote interior region, the required starting points at depth comparable to $t$ can be reached down vertical lines with $r\le a$ using at most $C(1+\log(1/t))$ balls. Indeed for $r\le a$ and $0<|x|<c_1$ the distance to $\bar K\cup\bar I$ is at least $c_2|x|$. A point at planar distance much less than $|x|$ in the material would have $|f(u')|\le C|u-u'|$ by the slope bound, contradicting proximity in $x$. Use geometrically decreasing levels from the two compact disks at $x=\pm c_1$, which themselves are a positive distance from both closed sets. The constants in the starting depth may be enlarged in item 2.

We deduce two estimates.

**From an exterior shell inwards.** Suppose $v$ is Helmholtz on $G_K\setminus\bar I$, zero Dirichlet on $K$ off the slit, with a bound $M\ge1$ on the $H^1$ norms on both sides in a fixed housing that contains the propagation region. Suppose $\|v\|_{L^2(\mathscr S)}\le M\delta$ on an outer shell with $0<\delta\le1$. For a fixed enclosing ball $B$ inside that housing one has
$$
       \|v\|_{H^1(B\cap G_K\cap\{\rho>t\})}
             \le C t^{-C} M\delta^{c t^p},\qquad p>0 .                \tag{T2}
$$
Indeed a fixed compact region away from both rims and the slit takes finitely many interior and smooth half-ball steps. For the outer rim first propagate to an annular collar at fixed small distances from the full rim, including its smooth sides. Cut off to the full inner tube there with transition only in this collar, using the zero trace on $K$. For any such cutoff $\chi$, the energy identity is
$$
       \|\nabla(\chi v)\|_2^2
          =\|\chi v\|_2^2+\|v\nabla\chi\|_2^2 .
$$
The cutoff product is extended by zero into $K$. Since the tube lies in $|x|\le s$ with $s$ fixed sufficiently small, the one-dimensional Poincaré estimate in $x$ absorbs the mass term. This propagates the bound through the entire outer edge. Near the disk, the preceding chains avoiding the slit give (T2) on each dyadic shell by multiplication of the fixed positive exponents, at worst $c t^p$. Products of fixed factors over $O(1+\log(1/t))$ steps cost at most a power of $1/t$. Summing the shell estimates proves (T2). All chains can be kept inside one fixed housing by connectedness and the explicit final approaches.

**From the disk to a thin neighborhood.** Suppose $v$ is mirror-even, Helmholtz throughout $G_K$ with zero trace at $K$, bounded by $M\ge1$ in $H^1$ on a fixed housing, and $\|v|_I\|_2\le1$. Then for small $t$,
$$
      \|v\|_{H^1(G_K\cap\{\rho<t\})}
            \le C t^{-C} M^{C t^\gamma},\qquad \gamma>0 .             \tag{T3}
$$
Put $m(t)=1+\|v\|_{H^1(G_K\cap\{\rho<t\})}$. Use items 1–2 with subdisks in the aperture and with $m(C_1t)$ as the local ambient bound. In each starting ball the scaled trace costs at most $Ct^{-1}$ and the scaled volume norm at most $Ct^{-3/2}m(C_1t)$. The even Cauchy step of (P4) and the finite chains give
$$
    \|v\|_{L^2(G_K\cap\{t<\rho<2t\})}
            \le C t^{-C} m(C_1t)^{1-\theta}
$$
with $\theta>0$ fixed. Here the scaled Helmholtz mass is $t^2\le1$ and the normal recurrence only replaces $1$ by $t^2$, so the constants are uniform. Use the larger of the two bounds if their ratio is not small. Take a cutoff equal to one on $\rho<t$, supported in $\rho<2t$, with derivative $O(1/t)$. The preceding energy identity and the slab $|x|<2t$ give
$$
                 m(t)\le C t^{-C}m(C_1t)^{1-\theta}.
$$
Iterating its logarithm up to the fixed scale proves (T3). Indeed the weighted sum of $1+\log(1/(C_1^j t))$ is at most $C(1+\log(1/t))$, and the final exponent is at most $C t^\gamma$ for $\gamma=-\log(1-\theta)/\log C_1$. This step controls the whole aperture neighborhood including its edge, with no pointwise analyticity assumption at that edge.

## 3. Field continuation and the spherical costs

Suppose first that $\log(2+A_n)=o(n)$. Let $h_n$ be the projected minimizer in k-price.md and $W_n=W_{h_n}$. On any fixed outer shell beyond a larger sphere,
$$
          \|W_n-Z\|_{L^2(\mathscr S)}\le C(2+A_n)e^{-c n}
$$
by the outgoing Hankel estimate of k-price.md §3. For $v=W_{n+1}-W_n$ we can use (T2) with $M=C(2+A_{n+1})$ and $\delta=e^{-cn}$ after adjustment of constants. Thus the series of differences converges geometrically in $H^1$ in every fixed truncated region $\rho>t$ up to $K$. The limit is the required $U$, agreeing with $Z$ first on the outer shell and then throughout $E$. In the polynomial case $A_n\le C(2+n)^p$, the norm of the sum including $W_0$ there is bounded by
$$
          C t^{-C}\sum_{n\ge0}(2+n)^p e^{-c t^{p_1} n}
                     \le C' t^{-C'}
$$
by (T2). This gives polynomial growth with no predetermined exponent.

Conversely suppose $U$ exists. For $q\in Y_n$ normalize $\|\mathcal H^*q\|=1$. By (P4) and its direct-problem proof, $v=U_K[p_q]$ satisfies the hypotheses of (T3) with $M\le C e^{Cn}$ because $\|v|_I\|_2=1/2$. Write $U'=U-Z_K$, outgoing outside the housing. Let $\chi_t$ be zero at $\rho<t$, one at $\rho>2t$ and Lipschitz with derivative at most $C/t$. Green's formula with these cutoffs gives
$$
 \langle D,q\rangle
      =\int_{G_K} (U'\nabla v-v\nabla U')\cdot\nabla\chi_t .
$$
Indeed the outer flux of this vector field without the cutoff is $\langle D,q\rangle$ by the bilinear plane flux calculation of (K4). Its divergence vanishes off the disk and both traces vanish at $K$, justifying the identity by the two weak equations with the same cutoff. There is no term at the slit. Therefore
$$
      |\langle D,q\rangle|\le
        C t^{-C}\big(1+\|U\|_{H^1(B\cap G_K\cap\{\rho>t\})}\big)
                                                e^{C t^\gamma n}.
$$
For fixed $t$ the prefactor is finite. Taking the supremum and then letting $t$ tend to zero gives $\log(2+A_n)=o(n)$. Under polynomial growth take $t=n^{-1/\gamma}$ for large $n$ and obtain a polynomial bound. The test uses only the exact $D$ paired with the true $K$ total and never assigns an arbitrary singular source to a physical chamber.

## 4. The pressure scale on that same body

For **any** input $\alpha$ with $\|\alpha\|\le m$ one has
$$
                A_n\le m+C e^{Cn}\|\beta-T\alpha\| .                 \tag{T4}
$$
Indeed use (K2) and pair against $q\in Y_n$. The contribution of $L\alpha$ is at most $m\|\mathcal H^*q\|$. The residual costs $\|\beta-T\alpha\|\|\mathcal J^*q\|$, where (P4) bounds $\|\mathcal J^*q\|$ by $C e^{Cn}\|\mathcal H^*q\|$. Using the unweighted spherical norm here would lose a factorial. Superalgebraic decay of $R$ gives $\log(2+A_n)=o(n)$ by taking $m=e^{\epsilon n}$ for each $\epsilon>0$ and a sufficiently high power in that decay. A bound $C\exp(-c m^\sigma)$ gives polynomial $A_n$ by taking $m=(C_1 n)^{1/\sigma}$ for a large fixed $C_1$.

In the opposite direction assume $\log(2+A_n)=o(n)$, and use the $U,W_n$ already constructed in §3. There are $c,C>0$ with
$$
         R\big(C(1+A_n)\big)\le C e^{-c n}.                           \tag{T5}
$$
Fix a small neighborhood of the entire aperture at positive distance from $\bar\Sigma$. Choose a smooth cutoff $\chi$ supported there and identically one closer to $\bar I$. In $Q_-$ use
$$
              w_n^\#=\chi W_n+(1-\chi)U .
$$
It is $H^1$ with zero trace on $\Sigma$ and the buried wall. On $I$ its input is $\alpha_n=h_n-iW_n|_I$, bounded by $C(1+A_n)$ by (K1). The normal derivative formula follows from the even reflection weak test local to the aperture as in (K3), or first with compactly supported tests on the disk and then with tests in the mixed space by localization. The bulk residual is the commutator of the Laplacian and $\chi$ applied to $W_n-U$, bounded by $C e^{-cn}$ in $L^2$ by the fixed-region geometric convergence of §3. Across $\Sigma$ the field $U$ is a solution and equals $Z$ on its exterior side, hence the pressure of $w_n^\#$ there is precisely $\beta$. Subtract the true mixed solution with the same input and zero bulk load. The volume-load estimate on the full pressure of ports.md gives (T5). In particular no estimate of the derivative of an arbitrary interior difference right on the rim was presumed.

If $A_n=e^{o(n)}$ in the sense of §1, (T5) gives every inverse power by taking $n$ a sufficiently large constant times $\log(2+m)$ with constant depending on that power. If $A_n$ is polynomially bounded, (T5) instead gives $C\exp(-c m^\sigma)$ for some $\sigma>0$, allowing an increased positive polynomial exponent if necessary.

Finally, for any input with residual $\epsilon$,
$$
 P(t)\le\|\alpha\|+e^t\epsilon,\qquad
 b(t):=\left(\sum_{s_j<e^{-t}}|\langle\beta,v_j\rangle|^2\right)^{1/2}
                  \le e^{-t}\|\alpha\|+\epsilon .
$$
If $R$ is superalgebraically small, the second inequality with $m=e^{(1-\gamma)t}$ gives $b(t)\le C_\gamma e^{-\gamma t}$ for every $\gamma<1$ positive. Summing over unit bands in $t$ with a slightly larger $\gamma$ shows the weighted square summability for $\operatorname{ran}(TT^*)^{\gamma/2}$. Conversely each such membership yields $b(t)\le C_\gamma e^{-\gamma t}$ and $P(t)\le C_\gamma e^{(1-\gamma)t}$. The truncated singular inverse has norm $P(t)$ and error $b(t)$, giving all inverse powers as $\gamma\uparrow1$.

If $R(m)\le C\exp(-c m^\sigma)$, the first inequality with $m=(2t/c)^{1/\sigma}$ bounds $P(t)$ polynomially. A polynomial bound on $P(t)$ conversely gives $b(t)\le C e^{-t/2}$ for large $t$ by summing squared estimates $e^{-2(t+j)}P(t+j+1)^2$ on successive unit bands. Truncation now gives the claimed stretched exponential estimate. For (T1) combine (T5) with the first inequality at $t=cn/2$ for the lower side. For the other side apply (T4) to the truncated inverse with $t=C_1 n$, using $b(t)\le C e^{-t/2}$ from the already established fractional range statement.

## 5. Scope and countertests

In particular any failure of continuation off the disk, including a local contradiction at the exposed rim of the kind proved in rim-price.md or outer-radius.md, forces $A_n\ge e^{c n}$ and $B_n\ge e^{c' n}$ along an unbounded sequence. For that implication the glued fields used there are supplied directly by $U$ on the negative half, with the true $Z$ in $E$ and zero on the buried wall. The absence of an all-degree conclusion from mere failure of continuation is intentional. A fixed re-entry as in (K7) gives the stronger every-large-degree estimate.

To see why a mere continuation with singular growth does not in general identify an $L^2$ load, test the operator on the FF4 of the outgoing Dirichlet Green function of $K$ with a point pole at the disk center. This is an operator test with **different target**, not a second obstacle. Subtracting the free point fundamental solution leaves a regular homogeneous Dirichlet correction with smooth boundary data away from the pole, constructed by a cutoff lift and the same exterior solution operator. Reflection gives evenness. It has polynomial growth off the disk, so the Green flux estimate of §3 gives polynomial projected costs. Yet it cannot be the field of an $L^2$ disk load. Equality of far patterns would imply equality off the disk, and the $L^2$ load has $H^1$ solution locally through the disk whereas the point pole has divergent gradient energy there even off the disk. Thus estimating all finite rows by a polynomial does not, by operator theory alone, produce an admissible jump. The physical endpoint in (K3) and the independent chamber return remain essential.
