# NOP54-3. A common holomorphic weight for the actual ordinary pressures, including their unbounded physical end

Use N442, N444, NLG49-1, NNT42, N287 in the true finite expanding case. Use the real disk coordinate $X$ of N287, $x=\psi(X)$, and the physical second coordinate $q$. The two total entries have coefficient-one opposite planes and the two actual cosine determinations. Use $Z(X,q)$ for each with the meridian weight $\sqrt{x-q}$, so on every separated ordinary tube it satisfies
\[
               \partial_X\partial_q Z=V(x,q)\psi'(X)Z,             \tag{1}
\]
with the bounded-on-separated-sets mixed multiplier of N287. All estimates concern both entries and all determinations. Fix any finite compact family of ordinary second-coordinate disks in $D$, including a fixed buffer in $D$ for each. Enlarge the tests also by the entire exterior $|q|\ge1$ with a fixed buffer. Work on a sufficiently small input collar where low physical positions are separated from this family. The collar thickness may depend on the fixed compact family.

There is a zero-free bounded outer function $H(X)$ with $H(\bar X)=\overline{H(X)}$, $|H|\le1$ and $-\log|H^*|\in L^p$ for all finite $p>0$, with the following consequences. Let
\[
          R(X)=1+\max_{j\le d}|\psi(Y_j(X))|
\]
for the active family. For every fixed integer $k\ge0$, $\epsilon>0$, and $A\ge1$ we have on the indicated tests and $|q|\le A R(X)$
\[
             |H(X)|^\epsilon (1+R)^k
                    \max_{0\le l\le k}|\partial_q^l Z(X,q)|
                                  \le C_{\epsilon,A,k}.            \tag{2}
\]
This is a common weight before any high label is selected. It also bounds the pure plane and its derivatives separately with the same conventions. An absolute numerical power in the construction of $H$ suffices for arbitrary **fixed** $k$. By including a countable exhaustion with rapidly decaying coefficients in the harmonic majorant, one $H$ works for all compact ordinary families, with constants and collars allowed to change. Upper bounds for real powers of $H$ use its canonical holomorphic logarithm.

For each compact ordinary family the transverse pressure has a finite weighted Dirichlet integral in the **first** coordinate:
\[
 \int_{\rm collar} |H(X)|^{2\epsilon}
            \sup_{q\text{ in family}}|\partial_X\partial_q^l Z(X,q)|^2
                                      dA_X<\infty,\qquad l\ge1.     \tag{3}
\]
The same holds for the supremum over the exterior tests $1\le |q|\le A R(X)$, with a factor $(1+R)^k$ in the integrand if desired. There is no assertion about the free derivative $\partial_X Z$.

## 1. A harmonic majorant for a whole exterior family

Use first an ordinary input Brownian motion, from the disk pole to its own circle. In the outer disk collar the physical map $\psi$ is bounded, with its simple pole only at zero. Use launches from a fixed intermediate outer circle until the input returns to a chosen inner circle or dies. Restart at each subsequent arrival at the intermediate circle. As in NHI50-1 the number of launches has a geometric tail, since at the intermediate circle the outer arrival before the inner return has a fixed positive probability. All starts have compact physical locations and the collar is chosen small enough that the physical input is separated from the prescribed buffered family. If a connector from a short anchor to that family is needed, use a fixed finite set of paths in $D$ with compact tubes there and shrink the collar to ensure separation from all of them. All these separations hold because the image of a sufficiently thin collar avoids every compact subset of $D$. They also hold uniformly along connectors to large $q$ chosen first in a fixed small exterior buffer then radially outwards.

The physical clock $s=[\Re\psi(X)]$ during an individual launch has an exponential tail with uniform constants. Indeed $\psi(X)$ is a time-changed planar Brownian motion remaining in a bounded disk, so its duration is bounded by the ordinary exit time in that clock. Across all launches the total clock has all positive finite moments by conditioning at starts, the geometric tail and the uniform moment estimates (or by summing the $L^p$ norms of the individual clocks with their launch indicators). The full supremum $F$ of the two short logarithms over the disk trajectory has all these moments by N444.

We spell out an estimate uniform for a deterministic radius $R\ge2$. At any one fixed buffered test center $q$ with $|q|\le 2R$, take an arclength path from a short anchor $q_0$ to that center and append a small fixed disk there. Length is $O(R)$ with uniform separation from the physical input. Use either determination at the start. On the path and appended disk let $P=\partial_q Z$ with its analytic continuation along the chosen path and use the Hilbert norm consisting of arclength $L^2$ on the path and area Bergman norm on the disk. At each fixed launch this follows analytic elements of the same physical field:
\[
   dP=B(X)\big( Z(X,q_0)+\mathcal I P\big)\,d\psi(X) .             \tag{4}
\]
Here $B(X)$ is multiplication by the mixed coefficient on the fixed testing set, of uniformly bounded operator norm, and $\mathcal I$ takes the primitive from the chosen anchor. Its norm is $O(1+R)$ by Cauchy–Schwarz along the path and the bounded disk primitive from the center (integrate orthogonal monomials). The norm of the constant vector is $O(1+R)$. Formula (4) follows by integrating (1) at the fixed test coordinate. It is valid along all turns of the input; unweighted cosine and square-root determinations produce just the finite included list. Analyticity makes the Itô correction zero. One may localize to compact interior charts first. The compact input starts have
\[
                     \log(2+\|P_{\rm start}\|)\le C(1+R)^2.
\]
Indeed their fixed-anchor values are bounded, and the N287 compact-source estimates for the cosine and sine together with the plane and Cauchy give even ordinary exponential growth in $R$. This use involves a compact low input set, not a terminal point of the continuum.

For clarity about the random forcing in (4), use
\[
 K=\bigl(1+\sup_{\rm input\ history\ so\ far}
                         \max |Z(X,q_0)|^2\bigr)^{1/2}
\]
where only the short evaluations in the launched annulus are used, and take the maximum also over the fixed list of entries and turns. This is a continuous increasing adapted bound on the launch after initialization by the current value. Its log is bounded by $C+F$. Apply the real Hilbert Itô formula to $\tfrac12\log(K^2+\|P\|^2)$. The increasing term from $K$ is at most $d\log K$. The drift from the two real input coordinates is bounded above by $C(1+R)^2 ds$, and the real martingale bracket by the same multiple of $ds$, directly from (4). One can also take finite orthogonal projections and localize at bounded norm before passing to the limit. Thus for each $p\ge2$,
\[
       \left\|\sup_{\rm launches}\log(2+\|P\|)\right\|_{L^p}
                                             \le C_p(1+R)^2       \tag{5}
\]
for that center. To see the bound over restarts without a conditioning assumption on $F$, the martingale terms are estimated on each launch with their bracket caps and the conditional clock moments, summing the $L^p$ norms including the indicators of launch. For instance the tail bound from a deterministic bracket $u$ is $2e^{-v^2/(2u)}$ for supremum $v$ of the absolute real martingale. Combining it with the uniform exponential tail of the clock gives all the indicated bounds. The increasing forcing cost is bounded by the same whole-path $C+F$ on every launch.

An exterior family of radius $R$ uses at most $C R^2$ such disks of fixed radii, with a fixed smaller disk used for evaluation. Cauchy and the primitive bound control $Z$ itself on those disks. Taking the $L^p$ norm of the maximum via the $p$th powers costs at most an extra $C_p R^{2/p}$. Therefore by summing over dyadic $R$ the nonnegative function
\[
  f_0(X)=\sup_{q\ \text{in buffered tests}}
                 \frac{\log(2+\max |Z(X,q)|)}{(1+|q|)^4}
\]
has whole-path supremum in every finite $L^p$, on the outer collar. For the moment argument one can use finite test lists first, then monotone exhaustion. These estimates use the true derivative equation; no angular derivative of a boundary parameter was taken.

## 2. Constructing one analytic weight

At first hits of concentric circles in this collar from the pole the angular distribution is normalized length. Hence the values of $f_0$ on these circles have uniformly bounded $L^p(d\ell)$ norms for each $p$. Pass on radii tending to one to a weak $L^2$ limit $g\ge0$, which belongs to all finite $L^p$ by the same uniform bounds and weak compactness. Every individual normalized log test, maximized over its finite determinations, is subharmonic on the collar. Compare it on the smaller annulus to the Poisson extension of $f_0$ on the varying outer circle plus a fixed constant bounding the inner data. This can first be done for the maximum over any finite set of tests, using continuous data from that finite set and domination by $f_0$ in the Poisson integral. The inner constant is uniform since the fixed circle is compact and the exterior growth bound at those starts was uniform. Passing to the weak limit and taking the supremum gives
\[
                         f_0(X)\le C+P_X g.                         \tag{6}
\]
Take $g$ real-symmetric by enlarging it with its reflected copy.

By NLG49-2 §2 and N444 we have
\[
              (1+R(X))^{16}
                      \le C\,P_X[1+1_M |b|^{-16}] .               \tag{7}
\]
Indeed $\psi$ has a simple pole at zero and is bounded off it. The density in (7) has all finite moments. In (6) take
\[
              v(\xi)=1+g(\xi)^4+1_M(\xi)|b(\xi)|^{-16}.
\]
Jensen, (6) and (7) give, for the indicated tests with $|q|\le A R(X)$,
\[
              \log(2+\max|Z(X,q)|)\le C_A (P_X v)^{1/2}.          \tag{8}
\]
The same bound holds for fixed higher transverse derivatives by a fixed Cauchy radius using the buffers and for powers of $R$ in the log. By the explicit incident wave and (7) it covers the plane as well. Set
\[
        H(X)=\exp\!\left(-\int_{\mathbb T}
                                  \frac{\xi+X}{\xi-X}v(\xi)\,d\ell\right).
\]
This is the symmetric holomorphic outer function of modulus $e^{-v}$ on the circle, and $|H(X)|=e^{-P_Xv}$. In particular its modulus is strictly positive a.e. at the circle. Inequality (8) proves (2) for each $\epsilon>0$. For countably many fixed compact tests include their $v_j$ with positive weights at most $2^{-j}/(1+\|v_j\|_{L^j})$ to obtain a single such $v$, adding a constant and the common pole density if needed. Only constants and the applicable collar thickness change. The harmonic majorant may always be increased by the reflected function. Estimate (3) follows by differentiating (1) only in the transverse variable, using (2), the fixed separation on the family and $\int_{\rm collar}|\psi'|^2dA<\infty$ by univalence and bounded image there.

## 3. Passage to the actual outputs

For example, let $\chi$ be a continuous cutoff on the closed disk supported in $|Y|\le r_0<1$. At $Y=0$ no actual finite branch is evaluated; limits can be handled by the common weight and the pole bound. Choose the compact test family to include all $q=\psi(Y)$ for $|Y|\le r_0$ that are not in the exterior. For any fixed finite products of the above transverse derivatives, multiplied by compatible determinations to give an unambiguous observable $J(X,Y)$, the active sum
\[
               \sum_{j=1}^d \chi(Y_j(X)) J(X,Y_j(X))
\]
has a true limit under radial approach after multiplication by $H(X)^\epsilon$, in every finite angular $L^p$. Its limit is the corresponding single ordinary value
\[
              1_M\, H^*(\xi)^\epsilon\chi(b(\xi))J^*(\xi,b(\xi)).
                                                                    \tag{9}
\]
Here one may include any fixed powers of the physical argument in the products. To justify the limits, the finite-list terminal laws are NLT43-5 and N281, and NLT43-4 gives the ordinary local graph and actual angular profile limits. Alternatively the bounded weighted families on compact separated disks have angular values by the bounded holomorphic angular limit theorem, first on a countable dense set of tests and then locally uniformly by normal convergence including their derivatives. Signs can be taken on a local input sector, agreeing with the actual ordinary graph; single-valued products avoid such choices. Formula (2) supplies the required domination and (7) excludes a zero ordinary output a.e. No contribution of a through or joint label is omitted without its cutoff $\chi$. This assertion concerns ordinary outputs in fixed interior compact disk ranges including the high physical end, not a uniform estimate at ordinary outputs moving right up to $|Y|=1$.

On compact subarcs or the whole physical ovals the symmetric pair weight $H(X)^\epsilon H(Y)^\epsilon$ is positive, since $Y=\bar X$ and $H$ is real-symmetric. It tends uniformly there to one as $\epsilon$ decreases to zero. That convergence alone does not justify sending $\epsilon$ to zero in (9), and (3) does not assert that the derivative of the product with $H$ itself has finite energy.
