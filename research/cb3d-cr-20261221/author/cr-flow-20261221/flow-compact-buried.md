# Radial compactness at a nondegenerate angular patch of a buried wall

## BK1. Scope of the obstruction

Use the one-room mirror setting of PJ1, the true pressure test (PJ.1), its prescribed signed five-jet and its fixed positive strip of angular analyticity of the buried wall. We do **not** impose an analytic meridian arc, a special sign of a departure, a flat contact, or any order of contact beyond the prescribed jet at the rim. The following conclusion is a restriction on the possible radial regularity of matching walls.

**Theorem BK.** Fix $b$ and the collar coordinates and incidence of PJ. Consider all true physical matches in this setting for which (PJ.1) holds at some angular point. Their buried collars have the following countable covering property. There is a countable list of closed rectangles of positive size in $(u,\theta)$ on the open buried side $u<0$, each equipped with a compact subset of its ordinary $C^\infty$ space, such that every such match has its buried graph in a listed compact set on the corresponding rectangle. In fact one can require this on arbitrarily small meridian scales tending to the rim, using rectangles of fixed relative meridian size. Each conclusion holds on an angular subinterval on which the test is nondegenerate. No growth of a high meridian derivative is prescribed as an input to the bounds defining the compact sets.

In particular fix any smooth buried collar with the indicated angular strip, and allow arbitrary smooth **angle independent** radial additions flat at the rim on a fixed closed meridian interval. In the Fréchet space of these additions the ones admitting **any** matching completion satisfying (PJ.1) form a meagre subset. This remains true locally in every open subset of that space, for instance a low-norm geometric neighborhood. The choices away from the collar, of the exposed face and of all chamber parameters need not be fixed or parametrized. The same assertion applies in any such fiber of a collar with the required angular reflection symmetry. The result concerns actual physical equality, allowing arbitrary exposed arms under the model, and excludes no possibility solely by the size of an approximate mismatch.

The main analytic point is that a high meridian derivative of the unknown wall is almost in a real direction transverse to the possible jump of the two phase derivatives at the other root of PJ. The other real direction is a derivative of the actual normal pressure. We bound it by a localized real Rellich identity with leading constant independent of the number of differentiations. We first establish the available local data with their quantifiers.

## BK2. Analytic supporting graphs at every point

Write $s=-u/r$ and use $v=a/r$ with $a$ the transverse coordinate of PJ1. The scaled graph and scaled real fields are
$$
         h(s,\theta)=H(-rs,\theta)/r,\qquad
         W_i(s,v,\theta)=r^{-2} W_i^{\rm phys},\quad i=1,2 ,
$$
where $W_i^{\rm phys}$ are the weighted, possibly constant-phase-rotated, components of PJ2. Assume a match throughout the proof of the estimates. On a fixed real rectangle near $s=1$ and a subinterval where the two quantities in (PJ.1) stay away from zero, define
$$
             p_i(s,\theta)=(\partial_v W_i)(s,h(s,\theta),\theta).
$$
Thus $p_1$ is bounded away from zero for all sufficiently small $r$ by (PJ.4). In fixed small real boxes $0\le v-h(s,\theta)\le d_0$ the functions and their fixed low derivatives are bounded uniformly as $r\downarrow0$. The bounds here follow from the smooth true fields and their zero value and gradient at the rim. Also $h$ through two scaled derivatives is $O(r^2)$ on a fixed smaller angular strip. Indeed the assumed strip control of the signed wall and the vanishing coefficients of its powers below the third give the same Taylor estimate there. For fixed $r$, in the real flattened variables $(s,v-h,\theta)$ the principal first derivatives of $W_i$ have angular holomorphy on a positive strip, with bounded values there, by PJ2. These latter bounds can depend on $r$.

At every $s=l$ in the rectangle take the analytic support
$$
           p_l(s,\theta)=h(l,\theta)+h_s(l,\theta)(s-l)
                                        +K r^2(s-l)^2 .            \tag{BK.1}
$$
Choose $K$ greater than twice the fixed strip bound on $|h_{ss}|/r^2$ plus one. The difference $p_l-h$ factors as $r^2(s-l)^2$ times a smooth multiplier bounded on the angular strip and real positive with a common lower bound. This follows by Taylor integration at real $s$, so no meridian complexification of $h$ occurs. The support has the required analytic size through $|s|<10$ and agrees to first order at $l$ for every angle. One can rescale by $l$ to put this point at 1 as in PJ, since $l$ ranges over a compact positive subinterval near 1 and (BK.1) is polynomial in $s$.

Apply PJ2–PJ4 to this support. For clarity, only the construction of the physical upper branch, the other common root, and the ratio difference are used. Those arguments need the fluid-side containment and angular control just verified, with the diagonal contact at one point. They use no overlap segment of the walls, as is also used in TM2. In the coordinates before rescaling by $l$ they give the following data.

1. The common analytic change $(s,v,\theta)\mapsto(\alpha,\beta,\lambda)$ sends $(s,p_l(s,\theta),\theta)$ to $(s,s,\theta)$. At the diagonal point write $A=\partial_v\alpha$, $B=\partial_v\beta$. We have $A=i+O(r^2)$, $B=-i+O(r^2)=\bar A$ for real points. Gauge the fields as in PJ3, denoting them by $U_i$. The gauge is one on that diagonal, the same for both fields, and the equation is
$$
       (U_i)_{\alpha\beta}
              =\mathcal B (U_i)_\beta+\mathcal C U_i.              \tag{BK.2}
$$
Here $\mathcal B,\mathcal C$ act in $\lambda$ with orders at most one and two, respectively. The analytic coefficients, coordinate jets and gauge jets have bounded fixed derivatives of every order by their common analytic size on the products in PJ3. This is a statement at a **fixed anchor**, with $p_l$ held fixed. There is no differentiation of the choice of anchor in this statement.
2. On $\alpha=l$ one has $U_i,(U_i)_\beta$ along a bounded path in $\beta$ from $l$ to the other root $o$, with a fixed disk about that root, and with uniform angular bounds on a smaller complex disk. The path can be taken through the product of PJ4 with endpoint limits. For the angular estimates one may take a common path to the disk and evaluate on that smaller disk. The functions have the smooth boundary limits of PJ4 in the real variables. The remote root of $U_1$ as a function of $\alpha$ is simple with $(U_1)_\beta$ bounded away from zero there, and is a root of $U_2$ identically on the fluid side. Thus this last identity can be differentiated to the diagonal anchor in $\alpha$ with the other argument at the remote root.
3. Set
$$
         m_o=\frac{(U_2)_\beta(l,o,\theta)}
                         {(U_1)_\beta(l,o,\theta)},\qquad
                 m_b=\frac{p_2}{p_1}.
$$
The latter is the diagonal ratio by the common wall. By (PJ.7),
$$
           m_b-m_o=r^2 c(l,\theta)+o(r^2)
$$
with $c$ real and bounded away from zero, uniformly on the real rectangle. Indeed in (PJ.7) the leading $z$ is $-rl e^{i\pi/4}$, and the coefficient of $i z^2$ there is real and nonzero. The estimates of PJ2–PJ4 are uniform for (BK.1) as the centers vary in a smaller rectangle. Thus
$$
       |\Im(Bp_1(m_b-m_o))|\ge c_* r^2,\qquad
       \frac{|\Im m_o|}{|\Im(Bp_1(m_b-m_o))|}\le\kappa_r,
                                  \qquad \kappa_r\longrightarrow0. \tag{BK.3}
$$
Here real $p_1$ is used. We will only need a fixed sufficiently small ratio in the last bound.

Uniformity in the subsequent proof is for fixed $r$ and a family with common bounds for the preceding data. The leading constants of the real estimate in BK6 will depend only on $b$ and the **low real bounds** specified there, not on the higher analytic constants. This permits taking $r$ sufficiently small in (BK.3) before considering any high-order estimates.


## BK3. A leading real relation at each order

Fix $n\ge 8$. Denote meridian derivatives of $h,p_i$ by $h_j,p_{i,j}$ with index $j$ counting $\partial_s$ only. We will use the following precise convention for a lower term at a real anchor. It is bounded by a finite sum of products of angular derivatives, of orders bounded in terms of $n$, of
$$
                  h_j\ (0\le j\le n-1),\qquad
                  p_{i,j}\ (0\le j\le n-2),                      \tag{BK.4}
$$
with at most one factor from either of the two top levels $h_{n-1},p_{i,n-2}$ combined in each product. Coefficients are bounded by constants for the BK2 data, allowed to depend on $n,r$. The empty product is permitted. We claim the pointwise relation
$$
        |h_n|\le \kappa_r\,|p_{1,n-1}|+\text{a lower term}.       \tag{BK.5}
$$

Use the analytic coordinates at $l$, and write
$$
 D_{i,j}=(\partial_\alpha^j U_i)(l,l,\lambda),\qquad
 E_{i,j}=(\partial_\beta^j U_i)(l,l,\lambda).
$$
First compute the leading terms at this diagonal by the wall and the normal derivative of the physical field. For each $j\ge2$ the result has the form
$$
 \begin{split}
       D_{i,j}+E_{i,j}&=-p_i h_j+\text{lower orders},\\
       A D_{i,j}+ B E_{i,j}&=p_{i,j-1}+\text{lower orders}.        \tag{BK.6}
 \end{split}
$$
The equations follow by differentiating
$W_i(s,h(s,\theta),\theta)=0$ exactly $j$ times and
$\partial_v W_i(s,h(s,\theta),\theta)=p_i(s,\theta)$ exactly $j-1$ times at $s=l$. Here $W_i$ is the inverse gauge times $U_i$ in the indicated coordinates. The first tangent derivative of the coordinate triple is $(1,1,0)$ because of the contact in (BK.1). The term containing $h_j$ in the first identity is the ordinary physical derivative $p_i h_j$. In the second identity the slot on the field contributes $A\partial_\alpha+B\partial_\beta+(\partial_v\lambda)\partial_\lambda$. Its last term has at most $j-1$ meridian derivatives. All mixed $\alpha,\beta$ derivatives are reduced by (BK.2) to fewer meridian derivatives and some angular derivatives, by repeatedly applying (BK.2) with the other derivatives. The same description holds for derivatives of gauge or chart factors. At order one $D_{i,1}+E_{i,1}=0$ and $A D_{i,1}+B E_{i,1}=p_i$ since the value and its angular derivative vanish on the diagonal at $l$. Thus (BK.6) determines the two pure derivatives recursively. These identities are identities on an angular interval and may also be differentiated in that variable. All equations at the closed boundary use limits from the actual upper branch. The analytic coordinate derivatives there agree with differentiation of the smooth physical jets by PJ3–PJ4.

Here and below the lower orders at $j=n$ have exactly the bound in (BK.4). To check the counting, assign weight $k-1$ to $h_k$ for $k\ge1$, zero to $h_0$, and weight $k$ to $p_{i,k}$. Angular differentiation preserves weights. The initial pure derivatives of order one have weight zero. In a composition with the wall, each tangent slot of order $k$ costs at most $k-1$ in addition to the slot itself, since it involves derivatives of $h$ through $k$ with total differentiation count at most $k$. A derivative of the field with $m$ meridian derivatives costs at most $\max(m-1,0)$ after the recursion. Terms with zero meridian derivatives of $U_i$ and arbitrary angular derivatives at the diagonal vanish. Products from analytic coefficient derivatives have weight at most their differentiation count. It follows by induction in (BK.6) that total weight is at most $j-1$. More explicitly, for the first identity a nonzero field term with $l_0$ slots leaves at most $j-l_0$ extra derivatives on the slots or factors, in addition to field weight at most $l_0-1$. For the second identity the initial normal derivative gives one free slot. Any terms from a derivative of the gauge instead of that slot involve a smaller total field order. Only the displayed highest orders can contain $h_j,p_{i,j-1}$, since mixed reductions strictly lower meridian order. The coefficient functions of the support depend at most on $h_0,h_1$ and their angular derivatives. At $j=n$ two factors of weight $n-2$ are impossible. Solving (BK.6) now gives
$$
           D_{i,n}=
              \frac{p_{i,n-1}+B p_i h_n}{A-B}
                                      +\text{a lower term}.       \tag{BK.7}
$$

To pass to the other root note that the order $j$ derivative of $U_i$ in $\alpha$ along the path at $\alpha=l$ is $D_{i,j}$ plus the integral from $l$ to $\beta$ of the derivative of order $j-1$ in $\alpha$ of the right side of (BK.2). This identity follows by taking the smooth limit along paths as in PJ4. By induction, the integral at order $j$ is linear in $D_{i,m}$ and finitely many of their angular derivatives for $1\le m<j$, with an additional bounded term. Indeed the terms with no $\alpha$ derivatives are bounded by the path and angular data in BK2. Every other term in the integrand has a smaller number of $\alpha$ derivatives, either of $U_i$ or of $(U_i)_\beta$. The latter derivatives use (BK.2) directly. The paths have bounded lengths, with a common angular disk up to the endpoint, so the bounds hold for the fixed angular derivatives by Cauchy estimates or the differentiated integrals. All needed derivatives in $\beta$ near $o$ can be taken by Cauchy on the smaller root disk. In particular the term with no $\beta$ derivative at order $j=n$ is $D_{i,n}$ plus a lower term.

Finally differentiate the two identities $U_i(\alpha,o(\alpha,\lambda),\lambda)=0$ in $\alpha$ through order $n$ at the closed endpoint. At order $n$ the two leading terms are $D_{i,n}$ and $(U_i)_\beta(l,o,\lambda)\partial_\alpha^n o$. All others have the bound in (BK.4) after successively eliminating derivatives of $o$ of smaller order with the first identity. In detail a derivative of $o$ of order $k$ costs at most $k-1$ in the same weight by the implicit differentiation and the lower bound on the simple derivative. A term with $j$ explicit $\alpha$ derivatives and a product of $m$ root derivatives of total order $n-j$ has weight at most $\max(j-1,0)+n-j-m$. Thus two top factors of (BK.4) cannot occur. Subtracting $m_o$ times the first identity from the second gives $D_{2,n}-m_o D_{1,n}$ bounded by a lower term. Multiply (BK.7) in this combination by $A-B$ and take imaginary parts. Both $p_{i,n-1}$ are real. The coefficients of $p_{1,n-1}$ and $h_n$ are $-\Im m_o$ and $\Im(Bp_1(m_b-m_o))$. This proves (BK.5) by (BK.3).


## BK4. Interior norms and the induction convention

Use $z=v-h(s,\theta)\ge0$ in the real wall box. Write $w_i(s,z,\theta)=W_i(s,z+h(s,\theta),\theta)$ and
$$
   D_s=\partial_s-h_s\partial_z,\quad D_v=\partial_z,\quad
   D_\theta=r(\partial_\theta-h_\theta\partial_z),\qquad
   A_i=(D_s w_i,D_v w_i,D_\theta w_i).
$$
Here $A_i$ denotes the vector of physical first derivatives, unrelated to the scalar chart factor $A$ in BK2. Use the same letters for components $s,v,\theta$ of vectors. Set $\rho=b+r(z+h-s)/\sqrt2$, $M=\operatorname{diag}(1,1,\rho^{-2})$, $V=r^2(1+1/(4\rho^2))$. The real system is
$$
      D\cdot(M A_i)=-V w_i,\qquad
         D_j(A_i)_k=D_k(A_i)_j .                                 \tag{BK.8}
$$
This follows from the physical weighted equation of PJ3, since $D_\theta\rho=0$. The three vector fields commute and have zero divergence relative to the flat volume in the box. For a rectangle $K$ in $(s,\theta)$ denote by $K^+$ its box with $0<z<d_0$, taking $d_0$ fixed small, with the initial bounds on a slightly larger box. Define
$$
 \begin{split}
   H_n(K)&=\|h_n\|_{L^2(K)},\\
   P_n(K)&=\sum_{i=1}^2\|p_{i,n-1}\|_{L^2(K)},\\
   B_i&=\partial_s^{n-1} A_i,\qquad
   B_n(K)=\sum_{i=1}^2\|B_i\|_{L^2(K^+)},\\
   M_n(K)&=H_n(K)+P_n(K)+B_n(K).
 \end{split}                                                       \tag{BK.9}
$$
The matrix $M$ in (BK.8) has no index $n$. Assume uniform bounds on these norms up to grade 7, and fixed bounds for the angular-strip values of $h,p_i,w_i,A_i$ on the starting box. These are finite initial data. We claim uniform bounds at every $n$ on smaller rectangles. Inductively assume all preceding grades bounded on every compactly contained rectangle. Work now inside one such rectangle with these preceding bounds.

For nested rectangles $K\Subset K'$ write $d=\min(1,\operatorname{dist}(K,\partial K'))$. In each argument a fixed finite number of intermediate rectangles can be inserted with gaps comparable to $d$. Denote by $E_n$ an error bounded for **every** $0<\epsilon<1$ by
$$
              \epsilon M_n(K')+C_{n,\epsilon} d^{-N_n}.             \tag{BK.10}
$$
The exponent is finite, and the constant may depend on the preceding bounds, $r$ and all fixed data. In uses below the dependence on $\epsilon^{-1}$ can be taken to be a fixed power at this grade. Thus errors remain of this form after multiplying by any fixed power of $d^{-1}$, or dividing by a fixed small power of the gap in the auxiliary box. We use the notation for nonnegative bounds, with the smaller region on which they apply specified by the estimate. Additional powers of $d^{-1}$ in a bound independent of $M_n$ are automatically allowed. We give the elementary interpolation facts needed for this convention.

* For a scalar function $f$ on the rectangle with uniform angular bounds for fixed orders, put $m=n$ for $h$ and $m=n-1$ for $p_i$. Every $\partial_s^j\partial_\theta^k f$ for $j<m$ and fixed $k$ has $L^2$ norm of type $E_n$ on an intermediate rectangle. When $j\le m-2$ it is bounded in supremum by a fixed power of $d^{-1}$ using only the preceding grades. Indeed take a smooth cutoff with derivative costs powers of $d^{-1}$, one on the required region, and use the Fourier transform in $(s,\theta)$. For the $L^2$ estimate use
$$
     |\xi|^j|\zeta|^k
       \le \epsilon (1+|\xi|^m)+C_{m,j,k}\epsilon^{-C_{m,j,k}}
                                                (1+|\zeta|^N)
$$
for large $N$, by Young's inequality. Derivatives on the cutoff in the pure radial estimate use preceding grades. For the supremum use Cauchy–Schwarz in frequency with denominator $1+|\xi|^{2(m-1)}+|\zeta|^{2N}$. The quotient with numerator $|\xi|^{2j}|\zeta|^{2k}$ is integrable for $N$ sufficiently large since $j\le m-2$. Pure angular derivatives needed here are bounded by the original low-order strip datum. Thus the lower terms of (BK.4) have $L^2$ norms of type $E_n$. In particular (BK.5) gives
$$
                    H_n(K)\le\kappa_r P_n(K)+E_n .                \tag{BK.11}
$$

* For $A_i$ in the box the same Fourier $L^2$ estimates hold with $m=n-1$, using $L^2$ in the extra variable $z$. For $j\le n-3$ the above supremum proof gives a bound polynomial in $d^{-1}$ in $L^\infty_{s,\theta} L^2_z$, by the vector-valued version of Cauchy–Schwarz. We will not need a supremum in $z$ for these derivatives. For low derivatives used in leading coefficients we have the original actual real smooth bounds.

* In (BK.8) one can solve for $\partial_z A_i$ pointwise as a bounded analytic linear expression in $\partial_s A_i$, $r\partial_\theta A_i$, $A_i$, $w_i$, with coefficient functions of the coordinates, $h,h_s,h_\theta$. In fact the vertical covector of $D$ is $N=(-h_s,1,-r h_\theta)$. The homogeneous system on a vector $b'$ is $N\cdot M b'=0$ and $N_j b'_k=N_k b'_j$, hence $b'=0$ by positivity. The inverse on this range is given by a nonsingular minor or the full-column-rank normal equations. The same bounds also follow by solving the two curl equations having index $v$ and the divergence equation. Thus through $j=n-2$ the $z$ derivative after $j$ radial differentiations has the bound
$$
    \|\partial_z\partial_s^j A_i\|_{L^2(K^+)}
       \ \le\
       \begin{cases}
           E_n, & j\le n-3,\\
           C\|B_i\|_{L^2(K^+)}+E_n,& j=n-2 .
       \end{cases}                                                \tag{BK.12}
$$
Here the errors may use the larger rectangle. Indeed the only order $n-1$ pure radial derivative of $A_i$ is in the indicated linear term. Radial derivatives of coefficients use at most $h_{n-1}$ or its fixed angular derivatives. If a factor has this highest allowed order, all other factors are low and have the required supremum bounds. Remaining coefficients are bounded in supremum and the angular derivatives of $A_i$ cost $E_n$. Derivatives of $w_i$ use $\partial_s w_i=(A_i)_s+h_s(A_i)_v$, with vector components indicated by subscripts in this formula. This proves (BK.12). For $j\le n-4$ the same formula gives a bound polynomial in $d^{-1}$ in $L^\infty_{s,\theta}L^2_z$ using only previous grades.

These estimates also apply to products of a high wall derivative in $L^2_{s,\theta}$ and a controlled bulk derivative in $L^\infty_{s,\theta}L^2_z$. This is the only extra product convention used below.

## BK5. A small slab for the real fields

In the remaining estimates positive constants denoted by $C_0$ may increase by fixed factors. They depend only on upper and lower metric bounds from $b$, a fixed upper bound for $r\le1$, fixed low real bounds on $A_i,w_i$ and their first derivatives, and a small fixed real graph-slope bound. In particular they are independent of $n,d$, the higher analytic bounds, and the order of the induction. Constants $C_n$ can depend on the fixed and preceding data. Use rectangles with intermediate gaps as in BK4. Write $K_\delta=K\times(0,\delta)$ in box notation, ordered in $(s,\theta,z)$ here. For $0<2\delta<d_0$, $\delta\le d$, we claim
$$
          \sum_i\|B_i\|_{L^2(K_\delta)}
                       \le C_0\sqrt{\delta}\, H_n(K')+E_n .       \tag{BK.13}
$$
In these slab calculations errors are allowed a power of $\delta^{-1}$ as well, with the same convention for $\epsilon$. At the end $\delta$ will be a fixed small multiple of $d$ depending on $n$.

For this estimate let $\nabla_r=(\partial_s,\partial_z,r\partial_\theta)$, $D=L\nabla_r$ with the two off-diagonal entries $-h_s,-r h_\theta$ in the vertical column of $L$ and unit diagonal. The equation is
$$
      \nabla_r\cdot(\mathcal M\nabla_r w_i)=-Vw_i,\qquad
                       \mathcal M=L^{\rm t}M L .
$$
It is uniformly positive in these weighted derivatives. Apply $\partial_s^{n-1}$, and put $u_i=\partial_s^{n-1}w_i$. Then $u_i$ has zero trace at $z=0$. We have $\|u_i\|_2\le E_n$ on the larger intermediate box by the formula for $\partial_s w_i$ in BK4. The right hand side from differentiating $Vw_i$ has the same bound. The additional divergence source is up to sign
$$
          \sum_{j=1}^{n-1}\binom{n-1}{j}
              (\partial_s^j\mathcal M)
                      \nabla_r\partial_s^{n-1-j} w_i .
$$
On a slab of thickness $2\delta$ its norm is at most $C_0\sqrt{\delta}\,H_n(K')+E_n$. Indeed only $j=n-1$ differentiating $h_s$ fully can give $h_n$. Its coefficient is $\partial_{h_s}\mathcal M$ times the original first derivatives with binomial coefficient one. The factor $\sqrt{\delta}$ comes from integrating those bounded first derivatives in the slab. The $n-1$ radial derivatives of $h_\theta$ cost $E_n$ by the Fourier bound. All other terms have bounds of type $E_n$ by the estimates in BK4 and the identity $\nabla_r w_i=L^{-1} A_i$. More explicitly a coefficient containing $h_{n-1}$ can occur only for $j\ge n-2$, or in a derivative of $L^{-1}$ of similarly high order. Its remaining factor then uses at most fixed low derivatives. Coefficients of lower orders are bounded by the preceding estimates, and the order on derivatives of $A_i$ is at most $n-2$.

Use the localized energy test of this differentiated equation with $\chi^2 u_i$, where the cutoff is one on the smaller slab, supported in an intermediate rectangle and $z<2\delta$, with derivative cost $C(\delta^{-1}+d^{-1})$. The trace is zero so the boundary test is permitted. Positivity and the inequality $2|ab|\le\epsilon_0 a^2+\epsilon_0^{-1} b^2$ with fixed $\epsilon_0$ give
$$
           \|\chi\nabla_r u_i\|_2
               \le C_0 \sqrt{\delta}\, H_n(K')+E_n .
$$
The cutoff derivative only multiplies $u_i$ after the fixed absorptions. Differentiating $L\nabla_r w_i$ back to $B_i$ adds at most the same two types of bounds, with coefficient one on its fully differentiated $h_s$ term. This proves (BK.13).

On the part with $z\ge\delta$ we separately have a bound polynomial in $d^{-1},\delta^{-1}$ for the bulk norm of $B_i$ using only preceding grades. The physical points are interior a distance at least a constant times $\delta$ from the wall after the fixed $r$ scaling. At fixed $r$ interior estimates give each required physical derivative at a polynomial cost by the uniform real bounds on the slightly larger wall region. One can equivalently use ordinary balls in the unscaled three-dimensional fluid, shrinking the radius by the fixed factor for $r$ and the box margin. In differentiating these derivatives along $s$ in the flattened coordinates only $h$ through order $n-1$ is used. That top order occurs at most linearly with an $L^2$ bound by the preceding grade, and lower orders have the required supremum bounds. This proves
$$
                     B_n(K)\le C_0 H_n(K')+E_n.                  \tag{BK.14}
$$

## BK6. A pressure bound with a leading constant independent of order

On $K_\delta$ denote by $R_i$ the list of divergence and curl residuals for $B_i$ in (BK.8), namely $D\cdot(MB_i)$ and $D_j(B_i)_k-D_k(B_i)_j$. We need
$$
       \|R_i\|_{L^2(K_\delta)}
          \le C_n\|B_i\|_{L^2(K_\delta)}
                          + C_0\sqrt{\delta}\,H_n(K)+E_n .         \tag{BK.15}
$$
If necessary enlarge $K$ to an intermediate rectangle for all terms on the right. Here $C_n$ in front of the slab norm does **not** depend on the gap $d$ or $\delta$. To verify this, differentiate (BK.8) $n-1$ times using $D_\theta\rho=0$ to write the divergence as a sum of first derivatives with coefficients. The commutators have the form of derivatives of $h_s$, $r h_\theta$, $\rho^{-2}$ or their products paired with derivatives of $A_i$. The only occurrence of $h_n$ is the fully differentiated $h_s$ times $\partial_z A_i$, with coefficient of bounded size independent of the order. It gives the displayed slab contribution. The order $n-1$ radial derivative of $h_\theta$ costs $E_n$. In all other commutators at least one derivative is on a coefficient, so at most $n-2$ radial differentiations remain on a first derivative of $A_i$. For a $z$ derivative use (BK.12), with the same argument restricted to the slab. For $\partial_s A_i$ only the term with one coefficient differentiation can have the full order of $B_i$. Likewise only one coefficient derivative can leave $n-2$ radial differentiations on $\partial_z A_i$, the only case involving $B_i$ in (BK.12). Thus every term multiplying $B_i$ here costs at most $C_n$ independent of the gap, by the initial low bounds. The other angular derivatives of $A_i$ cost $E_n$. If a coefficient derivative involves $h_{n-1}$ or an angular derivative of that order, it multiplies only a low-order quantity with uniform or previously controlled bounds as in BK4. The differentiated term $Vw_i$ is already bounded in BK5. This proves (BK.15).

Take a smooth cutoff $\chi$ equal to one at the smaller real rectangle at $z=0$, supported in an intermediate rectangle and $z<\delta$ with derivative costs $C(\delta^{-1}+d^{-1})$. For the real vector $b'=B_i$ the elementary identity is
$$
 \begin{split}
 D\cdot\big(2 b'_v M b'-e_v (b'\cdot M b')\big)
    ={}&2 b'_v D\cdot(M b')
        +2 M b'\cdot(D b'_v-\partial_z b')\\
       &-b'\cdot(\partial_z M)b' .
 \end{split}
$$
Integrate with multiplier $\chi^2$. The boundary density at $z=0$ comes from the outward covector $(h_s,-1,r h_\theta)$ for the operators $D$ and the flat measure. It equals
$$
   -(b'_v)^2+(b'_s)^2+\rho^{-2}(b'_\theta)^2
      +2b'_v(h_s b'_s+r h_\theta\rho^{-2} b'_\theta).
$$
The two original tangential components on the wall are $-h_s p_i,-r h_\theta p_i$. Differentiating gives, on that same boundary,
$$
  b'_v=p_{i,n-1},\qquad
  b'_s=-h_s b'_v-p_i h_n+e_s,\qquad
  b'_\theta=-r h_\theta b'_v+e_\theta ,
$$
with $\|e_s\|_2+\|e_\theta\|_2\le E_n$ by BK4. In particular the angular variation term $-r p_i \partial_\theta h_{n-1}$ is included. For a fixed sufficiently small slope bound the negative of the boundary expression integrated with $\chi^2$ is at least
$$
           c_0\|\chi p_{i,n-1}\|_2^2
                    -C_0 H_n(K')^2 - C_0 E_n^2 ,
$$
with $c_0>0$ independent of $n$. One can also substitute the two tangential components and complete squares directly.

The absolute bulk contribution, including derivatives of $\chi$, is bounded by
$$
 C_0(1+\delta^{-1}+d^{-1})\|B_i\|_{L^2(\operatorname{supp}\chi)}^2
       + C_0 \|B_i\|_{L^2(\operatorname{supp}\chi)}
                     \|R_i\|_{L^2(\operatorname{supp}\chi)} .
$$
Apply (BK.15) and then (BK.13) on intermediate rectangles containing the support. Choose $\delta=c_n d$ small enough that $2\delta<d_0$ and $C_n\delta\le1$ with $C_n$ from (BK.15). Thus the leading bound on the squared pressure norm is $C_0 H_n(K')^2$, since the factors $O(\delta^{-1}+d^{-1}+C_n)$ multiply a squared leading bound of size $C_0\delta H_n(K')^2$. Terms containing errors are handled by the elementary square inequality, allowing the error the fixed extra powers of $\delta^{-1}$. Taking square roots and summing proves
$$
              P_n(K)+B_n(K)\le C_0 H_n(K')+E_n .                 \tag{BK.16}
$$
Here (BK.14) is used for the bulk. The leading constant in (BK.16) depends only on the designated low real bounds. The errors obey (BK.10) with a finite exponent depending on $n$. This separation is essential for using a single small physical radius through all orders.

## BK7. Closing the bounds and the countable cover

Write $L_n=P_n+B_n$. Take $r$ so small in the support construction that $\kappa_r\le1$ and $C_0\kappa_r\le 1/8$ for (BK.16), with the common low real bounds already fixed. On the intermediate rectangles (BK.11) gives $H_n\le\kappa_r L_n+E_n$. First substitute it on the right of (BK.16) on an intermediate rectangle. This bounds $L_n(K)$ by $(1/8)L_n(K')+E_n$. Now (BK.11) on $K$ itself bounds $H_n(K)$ by $L_n(K)+E_n$. After taking $\epsilon$ small in the errors, we obtain
$$
             M_n(K)\le \tfrac12 M_n(K')+C_n' d^{-N_n}.           \tag{BK.17}
$$
These inequalities require only the already bounded preceding grades on a slightly larger compactly contained rectangle. To remove the unknown larger norm at the same grade, take an increasing sequence of intermediate rectangles from $K$ toward a fixed larger compactly contained one, with successive gaps proportional to $\lambda^j$ for $0<\lambda<1$ satisfying $\lambda^{-N_n}<2$. Iteration of (BK.17) sums the errors geometrically. The unestimated tail vanishes on each individual smooth wall by its finite norm on the fixed larger rectangle. The resulting bound on the smaller rectangle is common to the entire family. This proves the induction. In particular the angular interpolation of BK4 with ever higher grades gives common $C^k$ bounds of $h$ for every fixed $k$ on any further closed rectangle in the patch.

To check the quantifiers in BK1, first select, for each putative match, a constant phase rotation, an angular interval and a smaller interior interval where (PJ.1) holds with strict margins. Rational rotations and rational endpoints in local coordinates suffice. Choose common real bounds by positive integers for the finitely many low quantities entering $C_0$ in BK5–BK6. For this match they hold on all sufficiently small scaled patches and can be chosen **before** requiring the smallness of (BK.3). Indeed the physical Taylor bounds give bounded first derivatives of the scaled gradients and the wall slope tends to zero. The constants here can use common upper and lower bounds on $\rho$ and a common upper bound on $r$. Choose the small ratio threshold for that class of low bounds. All sufficiently small dyadic $r$ meet the threshold, with a bound on the inverse of $|\Im(Bp_1(m_b-m_o))|$ allowed to depend on $r$. Now fix such a radius.

The remaining data used in the proof are covered by countably many choices of integer bounds and positive rational lower margins. More explicitly choose a starting rectangle, a slightly larger angular neighborhood and a uniform smaller box depth, the grade-through-seven bounds of BK4, and the fixed angular widths and suprema for the four starting quantities there. Take common upper bounds on the analytic sizes in (BK.1), the analytic coordinate and equation coefficients of (BK.2), admissible lengths of the paths in BK2, angular-disk and remote-root-disk radii from below, and the suprema on the paths and disks of $U_i,(U_i)_\beta$. Include the inverse simple-root bound and the inverse bound in (BK.3). The uniformity of these choices over the anchors for a given match follows from BK2 on a smaller patch. The higher angular and coordinate derivatives used in BK3 and BK4 then follow from Cauchy estimates on smaller disks. In particular no countable sequence of freely specified radial derivative bounds is hidden in these choices. Ordinary interior estimates in BK5 use only the real size on the stated enlarged box, with the fixed physical scale and fixed margins. Thus at fixed choices the family has common bounds on all smooth norms on a smaller closed rectangle. Return to $H$ at this fixed scale. By the compact embeddings on the rectangle and diagonal extraction the closure of the family of restrictions there is compact in $C^\infty$. Listing these sets, with nested rational choices for the rectangles, proves the first assertion of BK1.

For the last assertion, restrict the affine map from radial additions to buried graphs to a listed rectangle. The inverse image of a listed compact set is closed. It has empty interior even if real-angle analyticity with a fixed strip is imposed on the original collar. Indeed given any neighborhood in the radial space, only finitely many derivative orders need be controlled to stay inside a smaller such neighborhood. Add an interior radial bump on the listed open interval times $\sin(Nu)$ with amplitude $N^{-m-1}$ where $m$ dominates those orders. These additions preserve flatness at the rim and all angular conditions, converge to zero in the indicated orders, and have unbounded norms at order $m+2$ on the rectangle. Compactness precludes inclusion of the whole neighborhood. This proves the meagreness assertion by the countable cover, taking rectangles inside the fixed meridian interval.

The obstruction retains (PJ.1) on the actual two-phase field. It gives no conclusion for matches with that test degenerate everywhere, or for general buried walls with no angular strip. Even within the indicated class, compactness of the possible restrictions does not decide existence on an individual graph in the exceptional union.
