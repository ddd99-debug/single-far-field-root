# One smooth mixed solution at the full circular edge

Author proof. This concerns a Neumann problem on the visible mirror coupled to the **actual** open hidden cap. See helix-start.md, mirror-helix-local.md and mirror-helix-transfer.md for the three finite ingredients. We do not impose $J$ symmetry. The body is finite, with a single bounded common fluid component, and may have the additional visible crossings of the attachment construction. In particular the body and its $M$-image need not be a half-turn pair.

**Claim.** For the exact incident unit plane there is one such smooth geometry for which the mixed solution has the full smooth jets of the two-wall analytic solution (Y1) with parameter $i$, times a positive constant, on the entire distinguished exposed circle. The two real germs are independent. The actual wall has the parabolic jets there. The geometry can be chosen so that even the reflected local face fails the exact complex zero test in every collar. Thus all these jets together do not suffice to continue a zero across the edge of a smooth wall.

## 1. Fixed scales and derivative counts

Use $i$ as an integer subscript below, writing $\mathrm i$ for the imaginary unit when needed. Write $J$ also for the current upper **integer index** only in this proof. Fix the finite number $P_0$ of derivatives needed in (Y3), including the angular derivatives of its hypotheses and a margin for $C^2$ control. This number can be specified **before** choosing the size $K$ of the initial finite interpolation. Indeed for the ten-row estimate the strip calculations need only the first ten coefficients and a weight strictly between $\nu_9$ and $\nu_{10}$, and one finite integration-by-parts count from those ten dual tests. The count does not depend on the interpolating illumination. Take
$$
        \nu_K>200,\qquad \lfloor\nu_K/2\rfloor>P_0+50.
$$
Now select the isolated reference including its illumination through $K$. Fix the constants, profiles and tolerance of (Y3) for this reference before the final cloud and finite correction. The order of choices here distinguishes a derivative count from the numerical size of a bound. Use helix-start.md through this $K$ on one finite apparatus. Work strictly inside the allowed neighborhood, with a positive width of complex angular shifts still available. Keep the apparatus, reference, positive gain and all attachments fixed from now on. The only updates are real vertical heights on the central inner Dirichlet collar. The $P_0$ budget for the sum is chosen to retain (Y3) subject to its stated small-coefficient condition and to preserve every geometric strict inequality.

Use as outputs $y_i$ the triangular expressions (HT2) on $a_j$ (without the derivative dot), with the same Green signs for heights. Take the two real components after demodulating by $e^{-\mathrm i\ell}$. If the height parametrization gives the opposite overall sign, negate the synthesis. The output change uses exactly the fixed local model since all heights are flat at the edge. Both directions of this change cost finite polynomials in angular frequency for each fixed finite list. The angular shift of the two real components is obtained using two holomorphic maps as in helix-start.md. All norms on a strip below mean the supremum of the indicated norms on real variables at shifts $\tau=\mathrm i v$, $|v|\le\sigma$, inside the disk of (F17). In the chart the shift is a translation, and the unshifted graph and perturbations are real. The outgoing and conjugate calculations are shifted separately. On finite blocks of relative characters this means conjugation by the diagonal translation matrix acting on **both** components and on the real height. One must not conjugate the value of a holomorphic function at the same complex shift.

For $J=K+1,K+2,\ldots$, start with $y_i=0$ for $i<J$. We will add the equation $y_J=0$ while spending any prescribed positive budget in shifted $C^{d_J}$,
$$
                   d_J=\lfloor \nu_J/2\rfloor .
$$
Give each stage a positive strip loss with total less than half the starting width. At a fixed stage perform substeps $l\ge0$. Lose $\delta_l=\delta/(l+2)^2$ in width after each substep, where $\delta>0$ is within the stage allocation. Write
$$
        R_l=R_0^{B^l},\qquad s_l=R_l^{-1},\qquad
        L_l=\lceil(\log R_l)^3\rceil .                            \tag{Y4}
$$
Both $B>1$ and $R_0$ may depend on the stage. In one substep abbreviate $s=s_l,L=L_l$ and use the scaled output
$$
     D_i y_i,\qquad D_i=s^{10}\ (i<10),\qquad
                 D_i=s^{\nu_i}\ (10\le i\le J),                  \tag{Y5}
$$
projected to $|m|\le L$ with the ordinary square sum norm. All the angular norms and all equations refer to **functions** around the circle at the end of the stage. Projection is temporary.

## 2. The uniformity that is needed

At a current graph inside the small shifted $C^{P_0}$ ball the following additional dependence suffices for all finite-order linear estimates below, including after shifts:
$$
                     C_J(1+\|f\|_{C^{p_J}})^{b_J}                 \tag{Y6}
$$
for finite $p_J,b_J$ enlarged finitely often. Here $f$ denotes the current local departures from the model in the fixed chart, with norms on the current strip. Powers of the character index are displayed separately or included in fixed polynomials in $1+L+|\log s|$. The estimate includes unprojected $y_i$ through $J$ with any fixed number of angular derivatives.

Here is a verification of polynomial dependence. Use a fixed pullback chart with a cutoff in the angular variable of the sector to leave the Neumann side unchanged, translating vertically by the graph height near the Dirichlet side. Derivatives of the cutoff cost fixed powers of $t^{-1}$, compensated to any fixed order by Taylor's inequality for the flat height, increasing $p_J$. The coefficients are products of these quantities, fixed smooth coefficients and inverse determinants bounded by the small ball. Their derivatives of finite order have (Y6). The weak inverse and the normalized primal energy are uniformly bounded by the local inverse series (F16). Finitely many angular differentiations by local real rotations solve with that same inverse and differentiated coefficients times previous derivatives. The single-face annular second derivative and gradient trace estimates of (HT1) require only bounded rescaled first coefficient derivatives and the uniform small elliptic perturbation. Higher estimates use differentiated equations on finitely many nested balls of fixed relative radii with coefficient derivatives multiplying already estimated lower derivatives. One differentiates tangentially with zero boundary data and recovers the second normal derivative from the equation. The fixed strip inverses of focus-jets.md §3 involve only the selected weights, angular interval and fixed orders. Each shift in weight uses a finite sum of products with coefficient derivatives, plus the flat error bounded by Taylor's inequality and the preceding annular estimates. This proves (Y6) for the extracted coefficients and pressure remainders at any specified finite weight.

For the signed tests the explicit singular sums (HL3) are cut off in the fixed chart. The residual has (Y6) times a polynomial in $1+|n|$ by the same flat estimates, and its correction uses the uniform weak inverse. In particular on the chart at $t\ge u$, $0<u\ll1$, the $H^1$ norm of the signed test of index $i$ is bounded by
$$
     C_J(1+\|f\|_{C^{p_J}})^{b_J}(1+|n|+|\log u|)^{b_J}u^{-\nu_i}.
                                                                    \tag{Y7}
$$
This follows by direct integration of the finite singular sum and the energy bound on the correction. A cutoff at $u$ with first derivative $O(1/u)$ has the same bound by angular Poincaré or the explicit powers. Large higher derivatives never enter a new smallness criterion for inverting an operator on the full domain.

At the beginning of a substep arrange that factors of type (Y6) together with logarithmic polynomials, including products in each linear estimate, cost at most $s^{-1/4}$ there. For $l=0$ this follows from taking $R_0$ large. For $l>0$ we will have polynomial bounds in $R_{l-1}$ and take $B$ large. Also arrange for $l>0$ that all unscaled $y_i$ through $J$, in the finitely many required shifted angular norms, are bounded by
$$
                    \exp(-\delta_{l-1} L_{l-1}/3).                \tag{Y8}
$$
This absorbs every fixed power of $s^{-1}$ used at the stage. For $l=0$ all rows below $J$ are exactly zero, but the last one is only bounded. We verify this induction in §5.

## 3. A right inverse on the moving band

At the current graph apply the exact low inverse of (Y3) to rows $0,\ldots,9$. Its hypotheses hold by (Y8) or initial vanishing and the polynomial character transforms. For a unit scaled low target, the height costs $s^{-10}$ times a polynomial in $1+L$ in each fixed smooth norm. Its support has $t\ge c/(1+L)$. Each unscaled higher output costs the same times (Y6) and a finite polynomial in $1+L$. Indeed apply the differentiated weak equation with a vertical extension supported at comparable or larger distances and then (Y7), or integrate the two pressures there. In scaled higher outputs the cost is at most $s^{14-10-1/4}$ since $\nu_{10}=14$.

For a unit scaled high target use (HL7)–(HL10) to impose the desired **negative** moments at every high index and zero negative moments at all ten low indices. Carries in (HL6) are included. Applying (HL10) to each index separately gives
$$
                         \|H\|_{\rm prof}\le C_J s^{-8}.           \tag{Y9}
$$
This synthesis is diagonal in relative order. Its two real components and their holomorphic extensions have the same bounds at every shift.

For the omitted terms use (HT3)–(HT5). Specifically the model times the singular series beyond its negative part costs $s^2$ times logarithmic polynomials on unit profiles because of the height and width. The test energy correction costs the same by (HT1) and the primal pressure of size $O(s)$ on the scaled annulus, allowing (Y6). The first possible discrepancy in the primal at $l=0$ has exponent $\nu_J$. In particular its pressure divided by $t$ is $O(s^{12})$ in the rescaled trace norm, with (Y6), and the only possible negative term for $i<10$ from exponent 14 vanishes by (HL11). For $l>0$ the additional discrepancies below 14 are bounded by (Y8) times finite negative powers of $s$ by the strip recursion. Thus (HT4)–(HT5) on the block still hold with (Y6), using also the finite polynomial bounds for the inverse row transform. No assertion that a small nonzero low discrepancy is flat has been used.

By (Y9) the scaled low leakage is at most $s^{10+2-8-1/4}$. At high index $i$ the scaled error is bounded before absorption of constants by
$$
          s^{\nu_i+2-8}(1+s^{12-\nu_i})
$$
times (Y6) and a logarithmic polynomial. Its block norm is at most $s^{6-1/4}$. These estimates allow the harmless constants of the finite real row changes. Thus the combined synthesis followed by the exact derivative differs from identity by less than $1/2$ at every shift. Precompose by its Neumann inverse. The resulting right inverse $\mathcal B$ lands in heights supported at $t\ge s$, and satisfies for every fixed $p$
$$
           \|\mathcal B z\|_{C^p}\le C_{p,J}s^{-12-p}\|z\|_2.    \tag{Y10}
$$
Indeed high profiles cost at most $C_{p,J}(1+L)^{p+1}s^{1-p}$ per unit profile, and the fixed low columns have polynomial costs. The small power margin absorbs the finite polynomials for each $p$. At all shifts the inverse just constructed is the conjugate by translation of the same real right inverse. For the low columns use the square matrix of (Y3), for the high columns the diagonal synthesis with the same chosen radial bases, and for the final correction the inverse of the resulting square product. This avoids an arbitrary choice of a right inverse at each shift.

## 4. Exact solution of the finite equations

Use the current graph as the base. For the height $\mathcal B z$ extend the displacement vertically to the interior in the local pullback, identically zero for $t<c s$ with $c>0$ fixed. For example use the angular cutoff of §2 and a radial cutoff in the larger chart. The height depends on the wall parameter, extended by projection there, so on the support of the angular cutoff the extension uses only distances comparable to $t$. Thus the change in the local weak form has norm at most $C s^{-14}\|z\|_2$ by (Y10), allowing one further $s^{-1}$ in the extension. This estimate is valid on a complex ball $\|z\|_2\le s^{16}$ by the convergent determinant expansion. It is valid also at each shifted base in its own translated coordinates. By (F16) the pulled-back change of the field is holomorphic there, with the right side for the **old** operator equal to the form difference applied to the new bounded field. The gain and incident plane are fixed. The load norm is bounded uniformly and its support stays off $t<c s$.

For each projected $y_i$ the change is exactly the pairing of this load with the old signed test, up to fixed Green normalization. This is (HT2) for a forced field unchanged in its equation near the edge. It follows by cutting out a tube, using the bilinear Green identity and then the same triangular finite part on the tube as for a shape derivative. The two outgoing solutions have zero mutual limiting bilinear flux. A cutoff on the test equal to one on a neighborhood of the load support suffices, so the identity extends to the weak loads by continuity. It holds also in the complexified chart by continuation. By (Y7), after the weights (Y5) the worst power loss is $\nu_9-10=8/3$. Including the number of retained rows and the allowed polynomial factors, the projected scaled change has norm at most $s^{-5}$. Importantly this estimate uses the high derivatives only of the **old** graph. See also rooms-oblique-scale.md for the weak-load estimate.

Write $r$ for the scaled initial residual in the projected equations. The finite map thus has the form
$$
                 r+z+N(z),\quad N(0)=DN(0)=0,\quad
           \sup_{\|z\|_2\le s^{16}/2}\|D^2 N(z)\|\le s^{-40}.    \tag{Y11}
$$
The last inequality follows by Cauchy's formula on complex lines and polarization. At $l=0$ one has $\|r\|\le s^{\nu_J-1}$ and at $l>0$ one can use twice (Y8) by taking the prescribed finitely many angular norms sufficiently high. In either case $z\mapsto-r-N(z)$ is contractive on the ball of radius $2\|r\|$ for the choices below. Starting from zero the unshifted iteration gives a real solution. The iterates at every shift are exactly its translations by the finite character laws, which hold by analytic continuation for the pair of companion maps. One may first use the laws as identities of power series at zero, and continue along line segments where both translated arguments remain in their respective balls. Thus (Y10) costs at most $2 C_{p,J}s^{-12-p}\sup_\tau\|r\|_2$ in the entire current strip. No exponential translation factor has been put on a block inverse.

## 5. Summability and conservation of the equations

We make the simultaneous choices explicit. In (Y6) before a solve fix the largest input order and exponents for the finite list of linear estimates at $J$, including (Y7). For (Y8) require also enough derivatives for the finite lower expansion and (Y3). A bound just on the unprojected $L^2$ norms of the outputs **after** the solve will suffice for (Y8) after the strip loss. Enlarge the input order in (Y6) and its powers to allow that bound too. With $\|z\|\le1$, (Y10) implies for each of these input orders $p$ a crude increment $\le C_{p,J} R_l^{12+p}$. Summing this crude estimate up to and including substep $l$ gives a fixed polynomial bound in $R_l$ for the updated graph on the current strip. Consequently the updated unprojected outputs have a fixed polynomial bound there by (Y6), without a prior bound on their higher derivatives. The same estimates through $l-1$ give a fixed polynomial in $R_{l-1}$ for the next pre-solve constants. These polynomial degrees do not depend on $B\ge2$ or $R_0\ge2$.

Take $B$ large enough that these pre-solve polynomial factors, even in the finite products required, are absorbed by $R_l^{1/8}$. The remaining logarithmic factors fit within the allowance $R_l^{1/4}$ on increasing $R_0$. Since each projected equation holds exactly, in the next strip the tail of each output and its angular derivatives through the selected order $q$ are bounded by
$$
        C_J R_l^{b'_J}(1+\delta_l^{-1})^{q+2}
                                e^{-\delta_l L_l/2}.
$$
Indeed apply the two end shifts to bound each positive and negative Fourier coefficient separately and sum the resulting series. This proves (Y8) at the next substep by increasing $R_0$. To see all the comparisons simultaneously, note
$$
 \frac{\delta_l L_l}{\log R_{l+1}}\ \ge\
     \frac{\delta B^{2l}(\log R_0)^2}{B(l+2)^2}.
$$
In particular (Y8) beats $R_l^{-D}$ for any **specified** finite $D$ required at that step, uniformly in $l\ge1$ with large $R_0$, and for every fixed $D$ eventually as $l\to\infty$.

For $p\le d_J$ the first increment is bounded by $C_{p,J}s_0^{\nu_J-13-p}$. The sum of later increments is bounded by
$$
       C_{p,J}\sum_{l\ge1}R_l^{12+p}
                      \exp(-\delta_{l-1}L_{l-1}/3).
$$
Both can be made arbitrarily small in this finite list, closing all low-ball hypotheses by induction. The series also converges for every fixed $p$ beyond this list. Thus at stage end the graph is smooth and flat relative to its model at the rim with all fixed translated norms finite on the retained strip. All equations through $J$ hold there by (Y8) and continuity of finite coefficient extraction. For that continuity one can use the local inverse identity in (F16), the differentiated equations, and the finite sequence of fixed weighted inverses in §2. Flat errors tend to zero with their required weights by Taylor's inequality on differences.

Repeat with a summable sequence of stage budgets, for example a sufficiently small constant times $2^{-J}$. Require also $s_0<2^{-J}$ at stage $J$. Since $d_J\to\infty$ the double construction converges in every fixed $C^p$ on a positive strip. No uniform estimate of an inverse as $J\to\infty$ is being assumed. Each coefficient vanishes permanently at all sufficiently late **stage ends**, and hence at the limit by the same continuity. In focus-jets.md §3 use weights as large as desired, with the angular and physical derivative counts increased first. After subtracting (Y1) there is no term at any finite order. The remainder is therefore flat with all derivatives up to the closed sector, including its faces, in the sense of one-sided smooth jets. For instance on a dyadic annulus the physical derivatives of any preassigned order $p$ cost at most $C_p t^{-p}$ after rescaling and finitely many additional derivatives for Sobolev embedding. A weight greater than $p$ plus the desired order of decay plus a fixed embedding margin suffices. The coordinate change is flat relative to the model. This proves the asserted smooth jets in physical coordinates as well.

## 6. What is and is not realized

The low supports are fixed once for all, with only finitely many distinct angular characters on any compact interval of positive $t$. The newly added high annuli are locally finite there by (Y4) and the stage bound on $s_0$. Consequently the controlled part has finite angular spectrum locally away from $t=0$, including its first derivatives. The passive perturbation of guide-iteration.md §5 still prevents a local infinitesimal rigid motion in the protected strip. Elsewhere use the preserved geometry of mirror-tree.md. The central mixed domain has kept the real positive cap, the aperture and the overlap. All changes are small on a fixed smooth embedded material with open margins, including the order-one margin relative to distance at the rim. No tube is taken to zero in the iteration. Thus material, own exterior and whole boundary keep their connectivity and the one hidden chamber persists. The full prescribed unit plane is used on the end, with the positive gain undone. The germs have independent real phases, already at a fixed meridian through orders two and six. The normalization to arbitrary physical $k,d$ uses the same positive dilation and orthogonal map as in focus-edge.md.

There remains an unused choice on the original central lower graph with $\varrho>1$ just outside the circle, strictly in $x>0$. It does not change the mixed problem. Take two smooth options there differing by a nonzero flat increment on a fixed meridian at every sufficiently small positive $\varrho-1$. Both have the same model jets. At points of the reflected model face $x=-(\varrho^2-1)/2$, the $x$ derivative of the real projection after removing the meridian character has size bounded below by $c(\varrho-1)$ with constant sign near the rim. Indeed the degree-two harmonic term is a nonzero real multiple of $(\varrho-1)^2-x^2$, and the gradient has an error of order two. The bound persists between the two reflected graphs. Thus at each such radius the projected solution cannot vanish on both. At least one option has a sequence of nonzeros tending to the circle. If desired make the nonrotation Baire choices of mirror-tree.md on this exterior strip while maintaining these inequalities. At each member of that sequence the requirement of a nonzero is open dense locally in graph space by the derivative bound, in the class of small smooth perturbations flat at the circle. Intersect countably many such requirements. The unused exterior choices are separated from all other crossings.

Were the pure far fields equal, the true own solution restricted to this mixed domain would be its unique solution by the hemisphere flux and continuation argument of focus-edge.md. By evenness on the unbounded common fluid it would vanish on the reflected exterior graph, contradicting those nonzeros. This chosen member therefore fails also (8) identically on an open patch in the sense that **no** open patch in that component has identically zero projected derivative. The construction does not impose (10) for an affine correction. It does not make the mixed field the full own solution. In particular the still needed equality
$$
                  U_{\rm mix}(-f_{\rm ext}(u),u)=0
                     \qquad(1<|u|<1+\epsilon)                   \tag{Y12}
$$
is a genuine function equation, even though its two sides have identical jets at the circle. A local zero would still require the rest of the exposed matching and all extra crossings. There is no uniqueness assertion for other choices of the two graphs.
