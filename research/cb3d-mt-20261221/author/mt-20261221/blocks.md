# A power remainder on a single physical all-orders solution

Here the goal is to pay infinite *blocks of jets* without readjusting a success threshold at each degree. Unlike the sparse point blocks, the jet blocks below contain **every** order beyond a fixed initial order, with a preassigned geometric ratio of radii. The price is a fixed large exponent $p_*$ in the wall remainder. Throughout this note the incident wave is still $e^{iz}$, and only the fixed real projection $\eta=1$ is used for the parity condition.

## An order-compatible coordinate system

In the formal parabolic coordinates of induction.md, take the orthonormally normalized variables $w=\sqrt{2b}\,\xi$, $v=\sqrt{2b}\,\zeta$ and $\sigma=b\phi$. The scalar real field $F=\sqrt{ST}\Re U_A$ formally solves
$$
 (\mathcal L_w+\mathcal L_v)F=0,\qquad
 \mathcal L_w=\partial_w^2+B(w)\partial_\sigma^2+C(w),              \tag{B1}
$$
where $B(w)=b/[2(\sqrt b+w/\sqrt{2b})^2]$, $C(w)=[(\sqrt b+w/\sqrt{2b})^2+1/(4(\sqrt b+w/\sqrt{2b})^2)]/(2b)$. The analogous operator in $v$ commutes with this one. Put $f=\partial_v F(w,0,\sigma)$. It is the actual real pressure in the corresponding Taylor coordinates times a fixed analytic nonzero metric factor. For $j=2a+\epsilon$, $\epsilon=0,1$, define rows
$$
 b_{jl}=\frac{\partial_w^\epsilon\partial_\sigma^l\mathcal L_w^a f(0,0)}{j!\,l!} .
$$
The forbidden rows are precisely
$$
           b_{jl}=0\quad\text{when } j\not\equiv1\pmod4.            \tag{B2}
$$
Indeed $F(w,0,\sigma)=0$ formally. All generalized two-variable jets
$\partial_w^\epsilon\partial_v^\delta\mathcal L_w^a\mathcal L_v^c F(0,0,\sigma)$
with $\delta=0$ vanish by moving the powers of $\mathcal L_v$ onto the $w$ powers with sign $(-1)^c$. Those with $\delta=1$ are $(-1)^c\partial_w^\epsilon\mathcal L_w^{a+c} f(0,\sigma)$. Symmetry requires the latter to vanish for $\epsilon=0$ or for $\epsilon=1$ with $a+c$ odd, and these conditions suffice. The coordinates determine the ordinary jet at each finite truncation: the leading pure transverse derivatives have coefficient one and all other terms have fewer transverse derivatives without increasing total order. This proves the assertion also through each finite degree, field degree one greater than pressure degree. No constraint is put on allowed rows beyond the initial degree and the conditions needed to retain the leading pressure.

Here is a quantitative property of this triangular change which does not follow from mere finite invertibility. Up to total degree $L$ give pressure coefficients in the physical tangent coordinates the weights $R^{|\beta|}$, and $b_{jl}$ the weights $R^{j+l}$. In both directions the Euclidean operator norm is at most $e^{C L}$ for every $0<R\le R_0$ and $L\ge1$, with a fixed constant. First perform the degree rescaling. Analytic coordinate substitutions fixing zero and analytic nonvanishing multipliers in either direction are uniformly bounded on fixed smaller complex disks after rescaling: extend an input coefficient array by the polynomial with those coefficients and use Cauchy estimates, paying at most an exponential. It remains to consider $\mathcal L=\partial_w^2+B(Rw)\partial_\sigma^2+R^2 C(Rw)$ on scaled variables. For the forward direction use the polynomial extension again and spend equal radius losses $c/(L+1)$ successively, $2a+\epsilon+l$ derivatives in total. The cost is at most $(C_0(L+1))^{j+l}/(j!l!)\le e^{C_1 L}$ after normalization. The coefficients are uniformly bounded on the starting polydisk.

For the inverse let $y_{aij}=(\partial_w^i\partial_\sigma^j\mathcal L^a f)(0,0)$ in the rescaled variables, at total index $m=2a+i+j\le L$. Indices $i=0,1$ are exactly supplied by the inputs after multiplying by $(2a+i)!j!$. For $i\ge2$ write
$$
 y_{aij}=y_{a+1,i-2,j}-
 \sum_{t=0}^{i-2}\binom{i-2}{t}\big(
 B_R^{(t)}(0)y_{a,i-2-t,j+2}+C_R^{(t)}(0)y_{a,i-2-t,j}\big).
$$
With input bounded by one, $|y_{aij}|\le m! D^i$ by induction on $i$ for a sufficiently large fixed $D$. Indeed $|B_R^{(t)}|+|C_R^{(t)}|\le C_2^{t+1}t!$ at zero and $\binom{i-2}t t!(m-t)!\le m!$, so after division the bound is at most $D^{-2}(1+\sum_{t\ge0} C_2^{t+1}D^{-t})$. Set $a=0$ and divide by $i!j!$, giving the exponential inverse. This avoids a product of one exponential loss for each earlier order.

## Statement of the power version

Keep the model, fixed observation phase, parabolic formal jet, pressure normalization (R1), complete double level, nonzero reflected reading and legal geometry of receiver.md. The following design is separate from the construction by individual orders. For any given finite prefix one can have, on a **single** such body, all real parity rows (9), zeros at the prefix minus endpoints, and a more regular sequence of passing pairs:

* There are an integer $L_0\ge1$, a finite integer $p_*$ sufficiently large, a constant $R_*>0$ and $h=2^{p_*}$. At steps $i=1,2,\ldots$ take $L_i=2^iL_0$ and $r_i=R_* h^{-(i+1)}$. Choose one angle $\lambda_{m_i}$ per step, $m_i=\operatorname{ord}_2 i$. One can impose **both** exact real endpoints at $L_i/2$ consecutive indices in the arithmetic progression $2^{m_i}(2a-1)$ near $(\ell_*r_i)^{-3}/2$. The exact rule is below. Thus there are at least $cH^{1/(3p_*)}$ successful pairs up to $H$ for all sufficiently large $H$ on the same finite body. For each fixed prescribed direction one has the same lower bound with a direction-dependent positive constant. The displayed subcollection still has summable weight.
* At $P$ both actual walls in their tangent coordinates satisfy, with one constant on one fixed disk,
$$
       |H(Y)-T_{j-1}H(Y)|\le C^{j+1}(j!)^{p_*}|Y|^j,\quad j\ge1.    \tag{B3}
$$
Here $H$ denotes a height, distinct from the count variable. This is a **large** exponent, far from the $1/2$ with logarithmic allowance in (10). The construction gives a uniform estimate of the same type for the intermediate sequence.

The proof uses a continuous nonlinear inverse for all real pressure coefficients and one cluster of divided differences, edge-exact.md with probes.md. We supply the actual right sides at every step. In particular a local openness radius without a comparison with that right side would not suffice.

## Starting with the finite rows

Choose a sufficiently high but fixed smooth order $s_0$ controlling the physical inverse and estimates in edge-exact.md, including the uniform $C^2$ bound on both parts of the totals. Enlarge it for the fixed-order graph and exposure estimates below if necessary. The power loss $J$ in (E4) and the fixed differentiability orders can be fixed independently of the number of coefficients and of all particular geometry sizes. Indeed the powers there arise only from finitely many differentiations of scaled cutoffs, fixed-order elliptic estimates in dimension three, and rescaling one normal derivative. Constants in front may depend on all the finite design choices. Increase $J$ and $s_0$ once to cover the estimates for extra annular additions below. Take $L_0$ a multiple of four greater than $100(J+s_0+1)$.

Use the joint finite construction of receiver.md, including the full real jet through $L_0$. Take $q_R=\Re q$ with the prescribed leading $u$, zero value, and (B2) through that order, using the invertible change just proved to choose one such jet. There is no prescription of one harmonic mode at all orders. In fact the allowed entries $b_{jl}$ of this initial higher jet can be chosen arbitrarily for $2\le j+l\le L_0$. In addition take auxiliary targets consisting of the three entries of the symmetric spectral defect, the three imaginary pressure entries of (R1) minus their target, and the finite prefix minus readings. Each target can be varied independently on a small closed ball around zero with a continuous, smooth finite-dimensional solution family while the initial real pressure jet stays fixed. This is exactly the finite submersion in receiver.md, using extra complex jet entries there if convenient. Track the spectral matrix by one fixed projection chart after the final finite tube and plate choices. Its zero always sets the whole rank-two cluster. The eigenvalues off this contour have a positive gap.

There is a convenient way to have both exact local analytic caps at intermediate steps and an analytic exposed face at the limit. Use the analytic exposed approximation of receiver.md with factor $\exp(-1/\sqrt{|v|})$ across the seam; $v$ here is the original spherical parameter. Use the actual common parabolic graph $H_0(Y)$ in tangent coordinates near $P$. The difference $E(Y)$ from it for the approximated family is flat at $P$, and for every fixed smooth order $j$ has bounds
$$
             |D^j E(Y)|\le C_j\exp(-c_j |Y|^{-1/2}).
$$
This follows directly in the original parametrization by differentiation, since the absolute seam parameter is $O(|Y|)$, and the graph projection and its local inverse have bounded derivatives of every fixed order. The polynomial and graph data depend smoothly on the finite controls. The bounds hold also for first parameter derivatives. Use a fixed smooth radial cutoff $\chi$ zero for arguments below $40$, one above $80$, and initially replace this perturbation by $\chi(|Y|/r_0) E(Y)$, $r_0=R_*h^{-1}$. This is a small perturbation of the finite calibration in every fixed order with one parameter derivative for large $h$. Recalibrate the initial rows **after** this operation. By the finite inverse theorem on a smaller common closed target ball, the initial families may be taken continuous in the auxiliary targets, with all fixed finite smooth bounds uniform as $h\to\infty$. Their $E$ refers to their own full uncut approximation. The initial zeroth cap of radius $20r_0$ is now exact.

Use a fixed small $R_*$ and fixed control box. Take uniform constants for an $s_0$-neighborhood of these initial shapes. Choose the neighborhood to retain the embeddings, topology, transverse order, the housing, clearance margins for all the rays, a common spectral chart, a fixed positive lower bound on volume difference, and a test value on the exposed reflected plate greater than $1/2$. Use the regularity and perturbation arguments of sector.md and receiver.md. If using the factor with power $1/2$ above, also keep the nonzero normal projection of its polynomial at $P$. All later annular controls have support in a fixed scaled disk $\mathcal A\Subset\{1<|Y|<2,\ u<-1/2\}$ on the buried side. Only their physical dilations change. The initial finite geometry, the dimensional constants and $L_0$ precede the choice of $h$. No lower bound on a physical near resonance inverse is used without fixing these finite parameters first.

## Passing from order $L$ to $2L$

Suppose $L=L_{i-1}$ and $S=r_{i-1}$. The old shape has the exact analytic cap on $B_S(P)$, is in the uniform neighborhood, and satisfies the real pressure conditions through degree $L$. The next radius is $r=S/h$ and $L_i=2L$. Take $h>40$, so the local right inverse at $r$ does have the required old exact cap on $B_{20r}(P)$. Take the first $L$ indices of the indicated progression at or above $(\ell_*r)^{-3}/2$. Their $2L$ scaled endpoint lengths
$$
                  (D+(2j+v)^{1/3})^{-1}/r,\qquad v=0,1,
$$
lie in the interval of probes.md when $h$ is sufficiently large, uniformly in $i$: the relative displacement of the indices is $O(2^{m_i}L r^3)$ and the denominator shift costs $O(Dr)$. Use increasing index and endpoint order for the divided differences. The blocks are disjoint and beyond the fixed prefix by enlargement of $h$.

Write $C$ for constants in exponents which may be enlarged finitely often but are independent of $h$ and $i$. The old real pressure coefficients and their (B1) coordinates through degree $2L$ at scale $S$ are bounded by $e^{C L}$. Indeed the real solution divided by $S^2$ is uniformly bounded in the scaled cap by its zero value and gradient, with bounded second derivatives. Apply the analytic estimates of edge-exact.md at $\rho=S/40$, so $B_{20\rho}(P)\subset B_S(P)$. They give a fixed positive complex radius in variables scaled by $\rho$, thus a fixed positive (smaller) radius in variables scaled by $S$. Restoring $S$ weights through degree $2L$ from $\rho$ weights costs at most $40^{2L}$ apart from fixed factors, absorbed into $e^{CL}$ also for the Cauchy estimates of the readings below. Use Cauchy and then the change of coordinates. The (B2) defect at scale $r$ through degree $2L$ is therefore at most $e^{CL} h^{-L}$, since these exact rows of degree $d$ scale by $(r/S)^d$ and vanish up to $L$. Select prescribed pressure changes with these forbidden rows corrected and **zero change** in all allowed coordinates of degrees through $2L$ at this step. Their scaled physical norm is at most $e^{C L}h^{-L}$ by the inverse bound. In particular the low real pressure jet is retained. The allowed rows above $L$ keep the actual values reached before this step; they are not assigned a fixed formal series.

The old $L_A$ has no Taylor terms below degree $L$ by (B2) and the equation. In the same local analytic cap it is bounded in a fixed complex scaled disk at scale $S$, so after changing to $r$ its values on a fixed complex disk containing the length interval are bounded by $e^{CL}h^{-L}$. The $2L$ divided differences satisfy the same type of bound by the Cauchy integral formula. The next block will be assigned a real **parameter vector** $y_i$ of desired divided differences satisfying
$$
                         |y_i|\le a_i=h^{-L/2}.                    \tag{B4}
$$
The freedom is needed because later changes affect these readings. We are not assuming a path on which the old readings stay fixed.

In the same step add the fixed exposure correction
$$
                  e_i(Y)=(\chi(|Y|/r)-\chi(|Y|/S))E(Y).
$$
No wall point with $|Y|<40r$ is affected by this term. In each needed fixed norm the error is at most $C_j r^{-j}\exp(-c_j S^{-1/2})$. Previous buried corrections have support outside the new control annulus, and the graph additions simply sum, even where an exposure correction meets another chart contribution. This procedure restores the desired analytic exposed face off $P$ in the limit. At stage $i$ the updated wall is still the exact paraboloid inside $B_{r_i}(P)$ because $h$ is large and the annular control at $r_i$ starts at radius $r_i$. This restores the inductive cap on exactly the stated radius, with no claim of a cap on $B_{20r_i}(P)$.

For precision about the perturbation of the inverse, apply the inverse in probes.md at the **old** wall, with no assumption that the exposure term by itself preserves the pressure zero. Express the unknown annular control as $Rz$, $R$ the linear right inverse in (E3) for the enlarged list through order $2L$. The output is the change in real physical pressure coefficients with weights $r^{|\beta|}$ and in the cluster of Newton rows. At zero exposure and $z=0$ its derivative in $z$ is the identity. With the added $e_i$ the center error and derivative error are bounded by
$$
                  r^{-J} e^{C L}\exp(-c S^{-1/2}).                 \tag{B5}
$$
Indeed first and mixed variations with this extra height have the same boundary data rule and fixed-order estimates as (E9). The extra height in physical fixed norms costs at most the stated powers and exponential, and all observation charts of scaled radius bounded sufficiently below one at $P$ and about the interior cluster remain unchanged. Those estimates give analytic continuation for the varied fields on the observation charts with the same scaled radii, followed by Cauchy and divided-difference estimates at cost $e^{CL}$. They also give the second derivative bound $r^{-J}e^{CL}$ on the small control ball, increasing $J$ by a fixed amount if needed. This uses no uniform analyticity on the support of the control or of the exposure perturbation.

For all steps simultaneously, take $h$ so large that
$$
 e^{C L} h^{-L}\le a_i/100,\qquad
 r^{-J}e^{CL} a_i\le 1/1000,\qquad
 r^{-J}e^{CL}\exp(-c S^{-1/2})\le a_i^2/100.
$$
These inequalities hold with any finitely many needed constants: $r^{-J}=R_*^{-J}h^{(i+1)J}$, $(i+1)J<L/20$, and $S^{-1/2}=R_*^{-1/2} h^{i/2}$ dominates $L\log h$ uniformly for $h$ large. Take the correction target to be the pressure changes specified above and the desired values (B4) minus the old Newton values. Its norm is at most $2a_i$. The map subtracting the output discrepancy from $z$ is a contraction on $|z|\le 5a_i$ by these bounds. Its continuous fixed point solves the exact new real jet and point equations, using at most
$$
                C_j e^{C L} a_i \le C_j h^{-0.45 L}              \tag{B6}
$$
in every fixed scaled $C^j$ norm of the added height. The common $C$ in the exponent is independent of $j$, by (E3). In physical $C^j$ norms multiply the right side by $r^{-j}$. For $j\le s_0$ the full physical increment including exposure is bounded by $h^{-0.4L}$ on enlarging $h$. This verifies the smallness assumptions on the neighborhood inductively. Every higher fixed norm has a summable tail since $L=2^{i-1}L_0$. This proves a common smooth budget with rates and continuous dependence at every step.

## The last simultaneous choice

It would be incorrect simply to pass all the old readings to the limit as zeros. The construction so far preserves exactly the real low jet coordinates. The additional readings and the finite auxiliary equations must be restored.

For each fixed $i$ the change in the length-$i$ cluster output vector at step $j>i$ is bounded by
$$
                      e^{C L_i}h^{-0.4 L_{j-1}}.                 \tag{B7}
$$
Here the length nodes and weights of step $i$ are always used. To verify it, the old finite physical inverse and smooth pullback estimates give a uniform $C^1$ bound on the change of the total of size $C h^{-0.4 L_{j-1}}$ in the common interior tubes of radius $c r_i$ about the measurements. More explicitly use a smooth chart diffeomorphism with displacement bounded in high fixed norms by that physical increment (a fixed-width normal cutoff suffices). The pulled-back difference solves a uniformly invertible equation with small coefficient differences. Local boundary estimates at fixed order bound the difference in $C^1$ uniformly, and undoing the pullback costs the same order by uniform $C^2$ bounds. The measurement tubes have fixed relative clearance by the cone and are unchanged as subsets of the common fluid. The interior analytic estimate for the derivative field in these tubes and the simplex formula give (B7), with no factor depending on the minimum gap. Equivalently one may allow a fixed power of $r_i^{-1}$ by using local $L^2$ estimates first and absorbing it by the initial choice of $L_0$. The sum of (B7) is less than $a_i/2$ for every $i$ by the geometric growth of $L_j$ and the choice of $h$. The initial auxiliary targets drift by less than half their fixed ball radius by the same physical estimates, continuity of the finite spectral chart, and the summability of the initial smooth norm increments. All estimates hold uniformly over the parameter balls.

For a last step $n$, run the construction on the product of the initial auxiliary ball and the closed balls (B4) through $n$. The final output on this product in each group of coordinates is its chosen parameter plus a continuous error vector of norm less than half that group's radius. Map the product to itself by the negatives of these errors. Brouwer's theorem gives a fixed point, at which the auxiliary targets and all the indicated output groups are exactly zero. In particular the Newton rows are zero and hence the actual readings vanish. Take a diagonal convergent subsequence of parameters as $n\to\infty$, completing unused coordinates by zero. The $i$-th construction depends continuously on the finite parameters through $i$. Uniform summable tails in every smooth norm give a single limiting material with all these equalities, including (R1) in both phases and the whole spectral condition. The bound on diameter, volume difference and nonzero exposed test, and all legality requirements apply to that same limit. No new remote elements were added during the induction.

For each pair-index bound $H$ use the last completed group. The location is comparable to $r_i^{-3}$, and successive locations have ratio bounded above by a constant depending on the fixed $h$. The number of pairs in group $i$ is $L_i/2$. This proves the stated count with exponent $1/(3p_*)$. For a fixed angle the gap of qualifying steps is $2^{m+1}$, still a fixed constant, giving the same exponent. On the other hand $\sum_i L_i r_i^3<\infty$. The number of imposed pairs, though polynomial in $H$, does not give the harmonic weight needed in sector.md.

## The wall estimate

For $|Y|$ comparable to $r_i$ the buried control (B6) is bounded by $C\exp(-c |Y|^{-1/p_*})$. This follows from $L_{i-1}=2^{i-1}L_0$ and $r_i=R_*2^{-p_*(i+1)}$. Its support annuli are disjoint. The exposure term even before the limit satisfies the same bound since $p_*>2$. All Taylor coefficients of these changes at $P$ vanish. The difference of the actual graph from the analytic paraboloid therefore has this bound on a fixed disk. For any $j\ge1$, optimizing $x^{p_* j}e^{-c x}$ for $x>0$ and using $j!\ge(j/e)^j$ gives (B3), after adding the convergent graph's Taylor remainder. Reflection preserves this estimate. For the deliberately visible independent physical obstruction of the present example, (10) fails. The construction has not reduced the exponent to the logarithmic endpoint.

In the comparison that closes the induction, the favorable factor is $h^{-L}$ while one must spend $e^{C L}$ to invert on a calibrated annulus and leave enough for later corrections. The proof takes $h=2^{p_*}$ large **once**, not separately at different stages. It gives no permission to set $h=\sqrt 2$ for the same proof. The quantitative gap does not imply a lower bound against a different geometric design or against all simultaneous solutions.
