# Can the measured full column of one unit plane wave distinguish the original three-dimensional Dirichlet obstacles?

## A crossed retroreflector and its loss of a second free phase

This is an auxiliary entry for the half-turn problem at $k=1$. We first obtain two real, smooth periodic graphs, interchanged by translation, with **exactly one** incoming plane and exactly one reflected plane, travelling back toward the source. The graphs can have genuine dependence on both horizontal variables. The pair avoids the directed current of [the first grating](channel.md) but its field has constant phase modulo sign. We then try to supply a second phase with arbitrarily many finite Rayleigh orders. An algebraic restriction forces the directed current back whenever two phases survive. The final section gives the resulting obstruction for the actual compact outgoing problem. A translation of a periodic graph is not a half-turn of a compact material.

### 1. A real returning pair in the incidence plane

Choose $0<\delta\ll1$ and put
\[
     \beta^2=\frac{1+\delta^2}{4+\delta^2},\quad
     \alpha=\sqrt{1-\beta^2},\quad X=\beta x,\quad Z=\alpha z .
\]
Use $\beta>0$. Consider the real Helmholtz solution in $(x,y,z)$
\[
 W=\cos(Z-X)-e^{-\delta Z}\cos(2X)
           +\sum_{j=1}^7 c_j e^{-\kappa_{4j}Z}\cos(4jX),
       \qquad \kappa_n=\sqrt{n^2\beta^2-1}/\alpha .                 \tag{171}
\]
In particular $2W$ has incident $e^{i(X-Z)}$ of coefficient one, one upward wave $e^{-i(X-Z)}$ and otherwise only upward-decaying modes. Since $\delta=\kappa_2$, the entire formula solves the equation. Its pressure and incident direction use these same physical coordinates.

At $\delta=0,c=0$ the zero lines are $Z=-X+2\pi k$ and $Z=3X+2\pi k$. In units $\pi/2$ for both coordinates take the following seven crossings:
\[
 \begin{array}{c|rrr}
  X/(\pi/2)&\multicolumn{3}{c}{Z/(\pi/2)}\\ \hline
   0&0\\
   1&-1&3\\
   2&2&-2\\
   3&1&-3
 \end{array}
\]
Each is a nondegenerate saddle with $W_{ZZ}\ne0$. Follow the critical points by the implicit function theorem. Prescribe the critical values **zero** except at $(1,3),(3,-3)$, where they shall be $-\delta$. The derivative with respect to $c_j$ at a node of height $Z_i$ is $e^{-\kappa_{4j}(0) Z_i}$ since $\cos(4jX_i)=1$. This matrix is invertible: a nonzero real linear combination of $s$ exponentials of distinct real rates has at most $s-1$ distinct real zeros by division by the first exponential, Rolle's theorem and induction. All seven heights are distinct. Hence unique small real $c_j(\delta)=O(\delta)$ pay these critical values exactly. No truncation error is used.

The upper path of zeros at the limit has successive heights $0,3,2,1,0$ in the same units at horizontal indices $0,1,2,3,4$. The lower path has heights $0,-1,-2,-3,0$. Each follows a straight line at the nodes where the critical value was kept zero. At $(1,3)$ the upper path must turn, following the lesser of two approaching heights, and at $(3,-3)$ the lower must turn, following the greater. These choices persist as follows. At each continued saddle use the unique local critical height $Z=h(X)$ satisfying $W_Z=0$ and write
\[
          W=A(X)+(Z-h(X))^2 B(X,Z)
\]
with a nonvanishing analytic $B$ and a nondegenerate critical point of $A$. At the five retained nodes $A$ has a double zero with sign opposite to $B$ off it. Taking a signed square root gives analytic transverse graphs. At both turns $B>0$ and $A$ has a strict maximum $-\delta$, giving separated simple branches with the required ordering. On the intervening compact lines the vertical derivatives are bounded away from zero with the node neighborhoods removed. The ordinary implicit functions therefore join precisely the prescribed branches for all small $\delta>0$. At the three interior retained nodes the other intersecting zero is an **additional** branch and is not selected as one of the two at that point.

Thus between the first saddle and its translate by $2\pi$ the strict ordering persists. At the end the two ordered heights merge transversely. Continuing the signed labels exchanges them after $2\pi$ in $X$ and restores them after $4\pi$. This verifies the root choices globally on this unbounded model. Dropping the three interior crossings from the construction would interfere with the change in the vertical order forced by oblique retroreflection.

### 2. Removing the straight extrusion

Fix such a small $\delta>0$. Let $\gamma>1$ and add
\[
           \epsilon \cos(\gamma y) T(X,Z)
\]
to $W$. Here $T$ is a finite real combination of real and imaginary parts of
\[
            \exp\{i n X - \sqrt{n^2\beta^2+\gamma^2-1}\, Z/\alpha\},
                     \qquad n=1,2,\ldots .
\]
These additions are evanescent and solve the correct three-dimensional equation. We require $T,T_X,T_Z$ to vanish at the five continued zero saddles. At the first one we can also prescribe arbitrary $T_{XX},T_{XZ}$, with $T_{ZZ}$ fixed by $\beta^2 T_{XX}+\alpha^2 T_{ZZ}=(\gamma^2-1)T$. To see the full real rank, a real linear functional annihilating both real and imaginary parts of every available exponential would give a complex identity at every positive $n$. Start with the smallest height among the five nodes, which remain at distinct heights. After dividing by the exponential there, all other terms are exponentially small times a polynomial in $n$. At this node the possible coefficient is
\[
       a+i b n-c q_n-d n^2-i e n q_n,\qquad
             q_n=\sqrt{n^2\beta^2+\gamma^2-1}/\alpha ,
\]
with real coefficients. Its quadratic, linear and constant orders successively force all five to vanish. Continue to the next height. Finite-dimensionality now gives a finite spanning list, from which one can select the first full-rank family by increasing $n$.

At the first seam choose the allowed Hessian nonproportional to that of $W$. At small fixed nonzero $\epsilon$, the zero saddles stay in place for every $y$ and their Hessians remain indefinite, with the signs needed for the signed analytic choices. Use the preceding critical-height argument with the extra periodic parameter. All other compact simple parts persist, including the two turns once $\delta$ is fixed. Both graphs depend on the other horizontal variable, since the two orthogonal directions at the seam in physical $(x,z)$ coordinates change with $\cos(\gamma y)$. Their common zero field is still a constant times a real field.

This removes an apparent solution to the missing phase problem. A genuine lateral modulation of the graphs and a reflected direction distinct from specular do not suffice to give a second real phase. In particular the positive decay constants above do not represent a second incidence.

### 3. The finite Rayleigh constraint

We now allow the waves and the graphs themselves to change. In physical real coordinates $(x',z)\in\mathbb R^2\times\mathbb R$, consider a finite exponential sum
\[
 U=e^{i(p\cdot x'-\alpha z)}
       +\sum_j A_j e^{i(q_j\cdot x'+a_j z)}
       +\sum_l B_l e^{i b_l\cdot x'-v_l z}.                         \tag{172}
\]
Here $p,q_j,b_l$ are real horizontal vectors, $\alpha>0$, $a_j\ge0$, $v_l>0$, with
\[
       |p|^2+\alpha^2=|q_j|^2+a_j^2=|b_l|^2-v_l^2=1.
\]
Combine equal waves and remove zero coefficients. Require at least one evanescent term, a nonplanar open smooth zero patch, and the power constraint
\[
                         \sum_j a_j |A_j|^2\le\alpha .              \tag{173}
\]
This last assumption holds with equality on a periodic sound-soft graph with the usual common horizontal Floquet character. Integrate $\operatorname{div}\Im(\bar U\nabla U)=0$ on a cell above the graph up to height $H$. Opposite lateral fluxes cancel, the graph contributes zero, and horizontal orthogonality separates distinct orders. When the reflected order has the incoming horizontal frequency, the interference terms have zero imaginary flux because the vertical numbers are opposite. Send $H$ to infinity. More generally the same argument uses growing squares and division by area on any bounded-height full graph, since the lateral terms at fixed $H$ are at most of perimeter order.

**Claim.** There is exactly one strictly upward wave. It has $a_j=\alpha$, horizontal vector $q$, and coefficient $A$ of modulus one. For some real $\theta$,
\[
      U=e^{i\theta+i g\cdot x'} W_*,\qquad g=(p+q)/2,\qquad
      W_* \text{ real},\qquad g\cdot\nabla_{x'} W_*=0.               \tag{174}
\]
Thus for the complete graphs, either the two phases are dependent or both graphs are invariant under the same nonzero horizontal translation flow. The proof does not require an a priori bound on the number of finite orders.

#### 3.1. A common divisor

Use the additive group generated by the exponent vectors $(b,u,v)$, with exponential $\exp(i b\cdot x'+iuz-vz)$, and by all their involutes $(-b,-u,v)$. This is a finite-rank free abelian group. In its complex group algebra, a Laurent polynomial ring, write $P$ for (172) and $P^*$ for its involute with conjugated coefficients. The evaluation on the real patch kills both. The needed algebraic step is related to [Proposition 80](../baseline/P-all.md) for finite *real* plane spectra and the use of complex exponents in [R132](../baseline/R132.md). We include the details.

Take a small analytic part with nonzero second fundamental form. Indeed some point has nonzero second fundamental form, and a nontrivial real component of $U$ cannot have zero normal derivative throughout that open part of the zero set by Cauchy uniqueness. At a noncritical point its level surface is analytic. Take a transverse real plane cutting out a curved analytic arc there, with its normal parallel to no nonzero real frequency vector of the group and, more precisely, with no nonzero complex linear exponent form constant on that plane. This is possible by the open choice of planes giving nonzero normal curvature of the section and the countable set of forbidden normal directions. The arc spans the cutting plane affinely. On its one-variable complex analytic parametrization, the $m$ linear exponents for a free basis, after subtracting constant terms, are therefore rationally independent.

Use the one-variable power-series theorem of [J. Ax, On Schanuel's conjectures, 1971](https://annals.math.princeton.edu/1971/93-2/p03), (SF). For $m$ such germs and their exponentials the transcendence degree over $\mathbb C$ is at least $m+1$. The linear forms have joint transcendence degree at most two because of the plane. Hence the exponentials have transcendence degree at least $m-1$. The kernel of evaluation on the arc in the Laurent ring is a prime ideal of height at most one. It contains the nonzero $P$, so is generated by one irreducible Laurent polynomial $H$ by unique factorization. The kernel is invariant under the involution, since the arc is real on its real parameter interval. Thus $H$ and $H^*$ are associates. A unit is a scalar monomial.

If we are using the graph version of the claim, choose the curved arc so that its horizontal projection is not contained in an affine line annihilating a horizontal nonzero exponent of the group. For example use a nonvertical cut and the above choice of normals. In fact the nonvertical cut works for any curved smooth patch by the same open condition, and a curved arc projects to a curved arc under that cut. We need one additional precaution for a purely horizontal factor. A polynomial depending only on horizontal exponents could vanish on this curved projected arc. For a graph it cannot vanish on the full open patch, since the horizontal projection is open and distinct horizontal exponential functions are independent there. The same statement holds for any nonplanar patch having a point with nonzero vertical normal component and nonzero second fundamental form. To justify using the full patch, its kernel is a nonzero prime ideal contained in the arc kernel, hence is identical by height one. Here the patch is chosen connected and analytic. We handle below the possible remaining case of a vertical cylinder.

In the graph case, the Newton polygon of $H$ projected to $(u,v)$ is not a singleton. Otherwise after division by a monomial it would be a purely horizontal polynomial. If a nonplanar patch is everywhere vertical on its curved open part, it contains a short vertical segment over each point of a horizontal arc. Restrict (172) to one such segment. The only wave with exponent $-i\alpha z$ has nonzero coefficient, contradicting linear independence of one-variable exponentials. This proves the required nonsingleton assertion in all cases.

#### 3.2. The two slanted edges

Take convex hulls of all $(u,v)$ in the supports, forgetting the horizontal entries. Under multiplication these hulls add by Minkowski addition. Indeed the terms maximizing any fixed linear functional multiply without cancelling identically in the Laurent domain. The projected polygon of $P$ is a triangle with vertices
\[
                   (-\alpha,0),\qquad (a,0),\qquad (0,V),
\]
where $V=\max_l v_l$ and $a$ is the largest nonnegative vertical wavenumber present among propagating waves. There must be a strictly upward term for a full periodic graph by flux. For the more general patch assertion, if no positive term is present, a grazing term gives $a=0$ and the triangle is still nondegenerate. Without any reflected or grazing terms the projection is the oblique segment from $(-\alpha,0)$ to $(0,V)$. A nontrivial summand of this segment would be parallel to it and could not be symmetric, up to translation, about $u=0$. This rules out the segment case.

Every nonsingleton Minkowski summand of a triangle is a positive homothetic copy of it up to translation. An edge of a summand requires an edge with the same exterior normal in the sum. A segment would require two opposite normals. A two-dimensional polygon with normals among these three has precisely those normals, and the side lengths are fixed up to scale by closure. Apply this to $H$. Its invariance up to a unit under $(u,v)\mapsto(-u,v)$ forces $a=\alpha$. In particular both slanted edges of $H$ have positive $v$ width, and the maximizing forms of $H$ on these edges divide the corresponding forms of both $P$ and $P^*$.

Write $M_p=e^{i p\cdot x'}$ symbolically, $\mathcal R=\sum_{a_j=\alpha} A_j e^{i q_j\cdot x'}$ and $\mathcal E=\sum_{v_l=V} B_l e^{i b_l\cdot x'}$. Use a superscript $*$ for horizontal conjugation also. Pure horizontal and vertical monomials in the formulas can be separated in the larger Laurent domain generated by all the respective coordinate projections. The maximizing forms on the **left** slant are
\[
         M_p e^{-i\alpha z}+\mathcal E e^{-Vz},\qquad
         \mathcal R^* e^{-i\alpha z}+\mathcal E^* e^{-Vz}.
\]
Eliminating the first term gives
\[
                    \mathcal R^*\mathcal E=M_p\mathcal E^* .
\]
Otherwise the edge divisor of positive $v$ width would divide a nonzero polynomial of $v$ width zero. The **right** slant likewise gives
\[
                    M_p^*\mathcal E=\mathcal R\mathcal E^* .
\]
It follows that $\mathcal R^*\mathcal R=1$. Thus $\mathcal R=A e^{i q\cdot x'}$ with $|A|=1$. By (173) every other strictly upward term is absent. Subtract $\mathcal R^* M_p^{-1}P$ from $P^*$. Both nonzero real vertical frequencies disappear and all remaining terms have $u=0$. Since $H$ divides the difference and has positive $u$ width, the difference must vanish identically. This argument keeps every grazing term.

Consequently $\bar U=\bar A e^{-i(p+q)\cdot x'}U$. Take $e^{2i\theta}=A$ to get the real factorization (174). Substitution in the Helmholtz equation and taking imaginary parts gives $g\cdot\nabla_{x'}W_*=0$. If $g\ne0$ the complete graph must be invariant under translation along $g$: at any point transverse to this flow its translates sweep out an open set of zeros. For either graph in §2 the meridian slope at the retained seam stays nonzero, while its derivative in $y$ there is zero. Any such translation would therefore have to be along $y$, contrary to the changing meridian slope. In particular that graph cannot have another finite Rayleigh solution of this kind with two independent phases. For the current the exact expression is
\[
                     \Im(\bar U\nabla U)=W_*^2(g,0).
\]
A bounded nonempty Dirichlet room in which this formula holds with $g\ne0$ is impossible: test the divergence-free current by the linear function $g\cdot x'$ and use its zero normal flux. No global phase choice through vortices of general solutions is implicit here.

### 4. Returning the test to the compact outgoing field

On any fixed real open ball $D$ compactly contained in the own exterior of **any one** legal obstacle, the actual total for the given incident plane has strictly positive $L^2(D)$ distance from the entire class of fields (172) satisfying (173) and having some nonplanar zero patch, even if coordinates, the number of terms and nonzero coefficients vary. We allow the incoming direction in these comparisons to vary. This enlargement makes the separation stronger. Constant complex rescalings may be allowed as well.

Indeed a convergent approximating sequence has a subsequence of one of the following two types. In the first the fields are constant rotations of real fields. Passing to a limit of the unit rotation gives a real phase on $D$. Analytic continuation in the connected own exterior is incompatible with an incident unit plane plus a decaying scattered field. In the second case a real unit vector $v_j$ and $0<\tau_j\le1$ satisfy $\partial_{v_j} U_j=i\tau_j U_j$, by (174). Passing to a convergent subsequence of these parameters gives $\partial_v U=i\tau U$ distributionally on $D$, then classically throughout the own exterior. At infinity the plane forces $v\cdot d=\tau$ and the scattered part has
\[
                      (v\cdot\omega-\tau)F(\omega)=0.
\]
This follows by differentiating the outgoing expansion, justified by the enclosing sphere representation. By continuity the entire far pattern is zero. Rellich uniqueness then gives the nonvanishing plane on the complete Dirichlet wall, impossible.

This also rules out $L^2$ convergence on a common own-fluid ball for a sequence of legal materials converging smoothly to a fixed legal material, by the continuity of the exterior Dirichlet problem. One can see the continuity by transporting to the limit exterior by smooth diffeomorphisms equal to identity outside a wall collar, truncating on a fixed sphere with the outgoing Dirichlet-to-Neumann operator, and using the bounded inverse at the limit. The operators vary in norm from $H^1$ with zero inner trace to its dual by convergence of the first derivatives, and the fixed plane can be imposed as a source at the sphere. This argument has no uniformity for moving passages of vanishing clearance or unbounded size.

The test is concerned with a proposed **limit of exact folded gratings**. It says nothing of a sequence with a nonzero trace residual at every stage and no exact finite factor. In particular, an infinite evanescent spectrum need have no top slanted edge and genuine spherical radiation is not a finite Rayleigh expansion. These are the reasons why (171) and (174) do not decide (T).
