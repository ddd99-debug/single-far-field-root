# NRV-2. A mod-two test of entrance intervals for histories including their Cauchy periods

Let $K$ be the signed inner disk in the axis-meeting case, $E$ its exterior. Use the first inward full cosine-profile surface $X$, the actual weighted physical pair and the compact sign cycles of N129, N131, N133 and NCY-18-1,2,4. In this note the common product chart is on the cross $a\in K^\circ,\ c\in E$. It suffices that a finite list of histories being compared can all be continued along the same projected path to this cross, with their full germs and marked classes. No path of this kind is postulated in general.

Choose $m\ge2$ off-axis nonanalytic points $p_1,\ldots,p_m$ of the true signed wall in cyclic order. Let $J_j$ be the wall interval from $p_j$ to $p_{j+1}$, with cyclic indexing. Each inward lift in the first inward surface is assigned an entrance interval by a path to a genuine entrance, unique as an interval by NCY-18-4. Choose any finite list of $s$ actual returned histories whose **odd** $a$ lifts come from pairwise different such intervals. They may have arbitrary further even lifts and integral sign periods. Denote their full weighted two-variable pairs by $\mathcal Y_i$, with scalar entries $\mathcal Y_{i,\pm}$. Then
\[
             \dim_{\mathbb C}\operatorname{span}
                       \{\mathcal Y_{i,+},\mathcal Y_{i,-}:1\le i\le s\}
                       \ \ge\ s+1 .                                  \tag{1}
\]
This is independence in the field sense needed by NRV-1. It does not assert independent values at one chosen parameter. In particular a family of histories with identical projected opposite germ can be counted with multiplicity in NRV-1 up to the number of different entrance intervals detected in that family.

## Integer calculation

Use one square-root sign on the chart and absorb possible individual reversals into the cosine term or by multiplying a full field by $-1$. Thus
\[
 \mathcal Y_i=\sqrt{a-c}\,H(a,c)+Z_i(a,c),\qquad
 Z_i=\sum_j l_{ij}Y(x_{ij},c)+2P_{\gamma_i}(a,c).
\]
The integers and compact signed contours are chosen **once per history**, not once per nonanalytic point. Use a single enlarged disk and exterior base $T$, shrinking the collar as needed for the finite family. Group identical lifts with consistent signs. Normalize all the inward profiles at this base as in NCY-18-4 using a true exterior $P$ before $p_1$ and past the finitely many chosen entrances in $J_m$. Write $h(i,j)$ for the interval of $x_{ij}$. The common singular-input coefficient at terminal $p_r$ of $Z_i$ is then
\[
        n_{ri}=\sum_j D_{r,h(i,j)}l_{ij}+2 w_{ri},\qquad
        D_{rh}=\begin{cases}-1&r\le h,\\ +1&r>h.\end{cases}            \tag{2}
\]
Indeed NCY-18-2 replaces $\gamma_i$ by an integral cycle homologous with sign coefficients, avoiding the $a$ fiber, inside the collar slit at $p_r$. Its usual winding number in the trivialization determined by $P$ is $w_{ri}$. The ordinary coefficients of each inward profile are related to its fixed normalization by $D_{rh}$ exactly as in NCY-18-4. A common reversal of the row sign can always be absorbed in the common input.

The added Cauchy term in (2) need not be independent of $r$. However,
\[
                         w_{ri}\equiv w_{r'i}\pmod2                    \tag{3}
\]
for every $r,r'$. In fact after reducing modulo two the sign local system on the original surface minus the $a$ fiber is constant. Each slit replacement represents there the mod-two class of the original $\gamma_i$. Push that class to the punctured plane by the coordinate projection and evaluate the mod-two winding about $a$. This gives (3) with no restriction on the genus, crossings, or individual determinations of the contour. The slit and comparison chains are taken at the same original base before approaching each terminal.

In the matrix $(n_{ri})$ replace rows by the first row and the $m-1$ successive differences $(n_{r+1,i}-n_{ri})/2$ for $1\le r<m$. This is an invertible operation over the rationals and yields an integer matrix. By (2), (3) and parity of the lift coefficients its reduction modulo two has first row all ones. Its remaining entries are the indicators that the unique odd lift of history $i$ came from the interval $J_r$. The odd intervals being different, the columns are independent over the field of two elements, including when the last interval has been used. Hence $(n_{ri})$ has rank $s$ over the complex numbers.

## Passage to full scalar germs

At each $p_r$ the common two-entry input $F_{P,r}$ is genuinely nonextendible by the physical nonanalyticity test of NCY-18-2 and NRS-6. Choose a single constant row $\theta\in(\mathbb C^2)^*$ such that $\theta F_{P,r}$ is nonextendible for every $r$. This is possible since the rows making any one input regular form a proper linear subspace, and there are only finitely many. If $\sum_i\alpha_i\theta\mathcal Y_i=0$, apply NCY-18-2 (3) on the common approaches to each $p_r$, with $a$ fixed on the interior chart. The weighted entire term is regular. If $\sum_i n_{ri}\alpha_i\ne0$, the identity would give a second-kind scalar Volterra equation with regular kernel and remainder extending $\theta F_{P,r}$ through $p_r$, impossible. Thus all $\alpha_i=0$ by the matrix rank.

For the additional dimension, continue once around the exterior in $c$ with $a$ interior. Every $Z_i$ is unchanged by NCY-18-2, whereas $\sqrt{a-c}\,H$ changes sign. The two scalar entries of $H$ are independent as entire functions in the prescribed pure experiment. For example, in the physical far zone the entire half-sum has the two opposite planes $e^{\pm ikz}$ plus terms $O(|x|^{-1})$ on the real axis, from the compact-layer sine kernel. Testing an identically vanishing relation at $z=2\pi n/k$ and $z=(2\pi n+\pi/2)/k$ forces both coefficients to vanish. Hence for a row $\theta'$ independent of $\theta$ the scalar $\theta'\mathcal Y_1$ cannot lie in the span of the $\theta\mathcal Y_i$. Otherwise the circuit difference would make $\theta'H$ a constant multiple of $\theta H$. This proves (1).

More generally, on such a cross, with or without nonanalytic points and with no distinctness assumption, the same exterior circuit gives the exact formula
\[
 \dim\operatorname{span}\{\mathcal Y_{i,\pm}\}
    =2+\dim\operatorname{span}\{(Z_i-Z_1)_\pm\}.
\]
Indeed every difference is invariant under the circuit, and no nonzero combination of the two entries of the first history is invariant. In particular two unequal full histories already contribute two units to (2) of NRV-1. For a mixed test one must check the two half-sum entries independently. This argument makes no assertion of different far fields for a mixed pair, nor does it exclude a repeated history in one and the same interval.

## Unrepaired cases

Cross paths, off-axis nonanalytic points separating all odd lifts, and independence of histories within one interval have not been proved. Even when marks enter through distinct intervals, a group can still contain repetitions from one interval. An effective sum can also be regular through the dying endpoint, or the opposite variable can fail the one-sided hypothesis of NRV-1. The count is confined to the indicated histories and gives no price inequality for a collection of topological classes with one and the same full solution germ.
