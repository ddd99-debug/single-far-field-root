Run_id: 20261219T094703Z_07b3aab98100. Statement: 
Fix $k>0$, a real unit direction d and the sole incident field $p(x)=e^{ikd\cdot x}$ of coefficient exactly one. Use the three-dimensional Helmholtz Dirichlet total with Sommerfeld outgoing correction and equality tested on the full complex far fields. A legal body is a nonempty bounded connected open material with compact connected embedded one-sided smooth complete boundary and connected exterior. In units of $1/k$ use cylindrical coordinates about a line parallel to d, with height y measured from a chosen horizontal plane. Let R be as in Lemma 2 and fix $\delta>0$. There is $\sigma>0$ with the following property.

Take **any fixed** legal rotational body A meeting its axis in open material, lying below $y=0$, whose uppermost wall over $\rho\le R+6\delta$ is a smooth graph $y=g(\rho)$ in $[-\sigma,0]$ with material locally beneath it. The graph is smooth also in Cartesian coordinates at the axis. No uniform derivative bound on g, size bound on A, or assumption on its interior spectrum is needed. There exist legal coaxial B with $\bar A\subset B$ meeting the axis and with
\[
                \lambda_1^{\rm ax}<\lambda_2^{\rm ax}
                  =\lambda_3^{\rm ax}=k^2<\lambda_4^{\rm ax}
\]
on $B\setminus\bar A$, for which on the **actual** doublet, normalized as in Lemma 1 in the scaled coordinates, (E1) holds on a family of regular closed streamlines in a compact interior region. More precisely this holds for every sufficiently sharp chamber index and every sufficiently small positive gap in the construction below, using the three local side controls. The far fields are different. The comparison uses both columns and requires no choice of real far-field rank. It persists for sufficiently small smooth wall perturbations retaining the exact doublet at a fixed positive gap.. Proof:
# Lemma 1. A uniform comparison on small closed streamlines

## statement

Take $k=1$ in coordinates with propagation up the axis, and write $y=z+\text{constant}$. The incident field is still $p=e^{iz}$. In an interior neighborhood off the axis let $\Phi=(\phi_1,\phi_2)$ be real axisymmetric Helmholtz solutions with a simultaneous zero $O$ at which their meridian gradient matrix $D$ (columns $\nabla\phi_i$) is invertible. Put
\[
 j=\phi_1\nabla\phi_2-\phi_2\nabla\phi_1,\qquad
 \nabla S=\rho(j_y,-j_\rho),\qquad
 L_i(x)=-e^{-iz}\int\frac{e^{i|x-w|}}{4\pi|x-w|}\,d\mu_i(w).
\]
Here the real measures are rotationally invariant and supported away from the neighborhood. For the physical application take strictly nested legal coaxial sound-soft bodies A and B meeting the axis, as in the theorem below, and $\mu_i=\partial_{\nu_A}\phi_i\,dS$ on the complete inner wall, with the material normal pointing into the shell. On a level loop $\Gamma$ use the complex linear maps with columns
\[
 T_i=e^{-iz}\phi_i|_\Gamma,\qquad K_i=(L_i-L_i(O))|_\Gamma
\]
from Euclidean $\mathbb C^2$ to $L^2(\Gamma,w_0\,dl)$ with $w_0=1$ or $2\pi\rho$.

Use the real basis change $D^{-1}$ on both pairs of columns, so that now $D=I$. If the matrix $M$ with columns $\nabla L_i(O)$ in this basis has norm less than $0.97$, then for all sufficiently small $h>0$ there are regular closed streamlines about $O$ at $S-S(O)=\rho(O)h^2/2$, and on each of them
\[
                     \|K\| < 0.99\,s_{\min}(T).                    \tag{E1}
\]
The loops and estimate persist with a common range of h under sufficiently small local $C^3$ perturbations of the fields and $C^2$ perturbations of the layer columns within these hypotheses, recentering and renormalizing. If the fields span the complete real axial Dirichlet shell space at 1, (E1) excludes equality of the two full complex far fields for this plane.

## proof

In the meridian, $\partial_\rho(\rho j_\rho)+\partial_y(\rho j_y)=0$ by the three-dimensional equations. Thus S exists on a small disk. In normalized coordinates for the columns and with $\xi=x-O$ in the meridian, $j=(-\xi_y,\xi_\rho)+O(|\xi|^2)$, giving Hessian $\rho(O) I$ for S there. An initial real basis change multiplies the current by its determinant, leaving level geometry unchanged. Taylor expansion in polar coordinates at O gives a radial graph $|\xi|=h(1+O(h))$ with the same estimate in angular $C^1$, by positive radial derivative and implicit differentiation. The zero persists by the implicit function theorem and all bounds are uniform locally. With $e=(\cos\alpha,\sin\alpha)^t$, the two rows of values for T and K respectively are $h e^{-iz_O}e^t+O(h^2)$ and $h e^tM+O(h^2)$. Since $dl=h(1+O(h))d\alpha$, their Grams divided by $\pi h^3w_0(O)$ are $I+O(h)$ and $M^*M+O(h)$ in operator norm. This proves (E1) simultaneously for all complex coefficient vectors.

Indeed equality of far fields gives equality of totals outside B by Rellich uniqueness. By rotational invariance and uniqueness the inner total restricted to the shell is a linear combination $\Phi c$ with $c\ne0$, by continuation and the nondecaying unit incident wave. Extending this total by zero into A produces the distributional source $\partial_{\nu_A}U_A\,dS$ for $\Delta+1$ by Green's formula. After subtracting the plane, outgoing uniqueness in the whole space gives precisely the negative layer, since the fundamental solution used here has source $-\delta$. Dephasing and subtracting the value at O yields $Tc=Kc$. This contradicts (E1). An additional incident field would contribute its own dephased difference, so the argument does not exclude mixed incidences.

# Lemma 2. A loaded disk in the cylinder limit

## statement

Let $a<b$ be the first two positive zeros of $J_0$. Set
\[
 R=\sqrt{(4b^2-a^2)/3},\quad H=\pi R\sqrt{3/(b^2-a^2)},\quad
 x_*=Ra/b,\quad Y=H/2.
\]
In $Q=\{\rho<R,\ 0<y<H\}$ take the unnormalized fields
\[
 F_1=J_0(a\rho/R)\sin(2\pi y/H),\qquad
 F_2=J_0(b\rho/R)\sin(\pi y/H).
\]
Use only the **bottom disk** measures $\partial_yF_i\,dS$ at $y=0,\rho<R$. At $O=(x_*,Y)$, after the normalization of Lemma 1, $\|M\|<0.96$.

## proof

The gradients at O point along the coordinate axes with nonzero signed components $-(2\pi/H)J_0(a^2/b)$ in height and $-(b/R)J_1(a)$ in radius respectively. The normalized densities are orthogonal in three-dimensional surface measure by the radial Dirichlet equation. Before normalization they are $(2\pi/H)J_0(a\rho/R)$ and $(\pi/H)J_0(b\rho/R)$. Using $\int_0^c s J_0^2(s)\,ds=c^2(J_0^2(c)+J_1^2(c))/2$ by differentiation, the normalized column norms in some order are
\[
 \frac{\sqrt\pi R|J_1(a)|}{J_0(a^2/b)},\qquad
 \frac{\pi R}{Hb|J_1(a)|}\sqrt\pi R|J_1(b)| .
\]
Both are less than $7.8$, which therefore bounds the full complex coefficient-to-density operator.

For the derivative of the dephased kernel center horizontal polar coordinates $(v,\alpha)$ directly below the observation point, with angular origin along its outward radial direction. Write $d_0=\sqrt{Y^2+v^2}$. The sum of squares of the absolute values of the two derivatives is
\[
 \frac{1}{16\pi^2 d_0^2}
 \left[(1+d_0^{-2})\frac{v^2\cos^2\alpha}{d_0^2}
      +\frac{Y^2}{d_0^4}+(1-Y/d_0)^2\right].
\]
The last square uses the plane phase derivative. The integral over a centered disk of radius r is $g(h,Y)/(8\pi)$, where $h=\sqrt{1+r^2/Y^2}$ and
\[
 g(h,Y)=\tfrac32\log h+2(h^{-1}-1)
      +\tfrac{1+Y^{-2}}4(1-h^{-2})+\tfrac1{8Y^2}(1-h^{-4}).
\]
Indeed the angular average replaces $\cos^2$ by $1/2$, and $v\,dv=d_0\,dd_0$. Beyond radius $\sqrt{R^2-x_*^2}<5.65$ the actual disk is contained in the angular half with $\cos\alpha<0$, whose integral is half the full angular integral. The disk ends before $R+x_*<9$. As $Y>3.4$, the two radii 5.65 and 9 give h below 1.94 and 2.83. The function g increases in h by the integral and decreases in Y at fixed h. Thus the squared Hilbert-Schmidt norm of the map from disk densities to the two derivatives is below
\[
 \frac{g(1.94,3.4)+g(2.83,3.4)}{16\pi}
 <\frac{0.236+0.517}{16\pi}.
\]
Multiplication by $7.8^2$ gives a bound strictly below $0.96^2$ for $\|M\|^2$. No assumption that the pressure or its potential disappears on a horizontal patch enters this estimate.

Here are rational checks for the inequalities. One has
\[
 2.40482<a<2.40483,\quad 5.52007<b<5.52009,\quad
 .518<J_1(a)<.520,\quad -.342<J_1(b)<-.338,\quad J_0(a^2/b)>.740.
\]
For reproducibility, evaluate $\sum_{j=0}^{20}(-1)^j(s/2)^{2j+\ell}/(j!(j+\ell)!)$ for $\ell=0,1$ with error bounded by the absolute next term. At the four endpoints the signs for order zero are $+,-,-,+$. For interval inputs bound each signed monomial at the endpoints and sum lower and upper bounds separately. Positivity up to 1 follows from the alternating series, and on $s\ge1$ the equation for $\sqrt{s}J_0(s)$ has coefficient $1+1/(4s^2)\le5/4$, so consecutive zeros there are separated by at least $\pi/\sqrt{5/4}$ by interval Poincaré. These brackets therefore identify the required zeros. Substitution with $3.14159<\pi<3.14160$ gives $6.22<R<6.23$, $2.70<x_*<2.72$, $6.81<H<6.82$ and the displayed norm bounds. For each logarithm use $u=(h-1)/(h+1)$ and the upper bound $2\sum_{j=0}^{14}u^{2j+1}/(2j+1)+2u^{31}/(31(1-u^2))$.

# Lemma 3. Spectral tuning and local control of the separate wall measures

## statement

Use axial Dirichlet spectra throughout. The following facts apply to bounded rotationally invariant domains, including disjoint unions, in a common large ball.

1. Suppose every smooth compactly supported test of the limit domain is eventually admissible, and weak $H^1_0$ limits of zero extensions belong to the zero-extended limiting Dirichlet space. It suffices that the tests be dense after ignoring a point. Near an isolated doublet the symmetric compressed matrix of the Dirichlet inverse minus the target inverse eigenvalue converges in $C^1$ in any fixed finite set of smooth ambient axisymmetric deformations of the form identity plus a linear combination of fixed fields. Use the spectral-projection frames constructed in the proof from the chosen limiting frame at zero deformation. In particular a tuned doublet with invertible differential in three controls persists with nearby controls. On Q one can use three radial side controls supported in $H/4<y<3H/4$.

2. In a smooth domain let $\phi$ be a real Dirichlet mode at 1. For smooth nonnegative ambient cutoffs $\zeta$,
\[
 \int_{\partial\Omega}\zeta |\partial_n\phi|
 \le \int_\Omega\zeta|\phi|+\|\nabla\zeta\|_{L^2(\Omega)}
                                  \|\nabla\phi\|_{L^2(\Omega)} .       \tag{E2}
\]
In particular for bounded mode norms there is negligible total variation near a fixed circle, uniformly as its tubular radius decreases, even with moving walls. This holds for either wall separately in a shell.

## proof

For the first assertion extend the Dirichlet inverse of $-\Delta$ on axial $L^2$ by restriction of loads and zero extension of solutions. The energy estimate uses the enclosing ball's Poincaré inequality. For any weakly convergent bounded loads the solutions are precompact in $L^2$, and each weak energy limit solves the limit equation by the stated test and support properties. Tests can be averaged in angle. A point in three dimensions can be cut out of a smooth test at radius r with squared gradient cost $O(r)$. By uniqueness, compactness of the limit inverse and testing on nearly maximizing loads this gives operator norm convergence. At positive eigenvalues separated by contours the multiplicities therefore stabilize, including the count of inverse eigenvalues strictly above a contour enclosing the target.

For real small parameters pull back by the ambient maps with the square root Jacobian on functions for unitary identification, using fields supported inside the enclosing ball. The pulled energy differs from Dirichlet energy by $O(|\lambda|)$ in bounded form norm on the energy space uniformly in the domains. This follows by substitution, since the map, its inverse differential and determinant factors and the needed spatial derivatives are uniformly close to the identity data. Its bilinear version is holomorphic for complex parameters on a common small polydisk by the same coefficient formulas. A Neumann series thus gives bounded holomorphic inverse operators after pullback and zero extension. For each real parameter the compactness argument above still applies with the same transformed coefficients on every domain. Take a fixed small spectral circle isolating the doublet, valid uniformly by the resolvent bound and shrinking the parameter ball. Project two fixed orthonormal limiting modes and normalize by the inverse square root of their bilinear Gram near identity. In this frame compress the inverse minus the target scalar to a symmetric matrix. The entries converge pointwise on a real ball and have uniformly bounded derivatives through order two on smaller balls by Cauchy's estimates. This gives $C^1$ convergence there by compactness. At an invertible derivative the nearby zero follows by contraction, subtracting the new matrix in three coordinates multiplied by the inverse limiting differential. The derivative remains invertible. At scalar compression a smooth change of orthonormal frame acts on the differential only by congruence. Converging controls yield $L^2$ convergence of the physical frames by continuity of composition with convergent smooth diffeomorphisms having bounded Jacobians and inverses. At the exact target the energies equal the masses for target 1, so the zero extensions also converge strongly in $H^1$. Interior estimates give convergence of all derivatives on common interior compact sets whenever each such set eventually has a fixed interior neighborhood.

On Q separation gives exactly the pair of Lemma 2 at 1 with only the $(1,1)$ mode below it. In the normalized $L^2$ frame the inverse differential for velocity X has entries $\int_{\partial Q}(X\cdot n)\partial_n F_i\partial_n F_j$ with the F's also normalized. Indeed frame derivatives cancel, and differentiating the inverse gives minus the derivative of energy minus mass on the two modes. The latter form derivative under ordinary transport is the integral of the divergence of
\[
 X(\nabla F_i\cdot\nabla F_j-F_iF_j)
 -(X\cdot\nabla F_i)\nabla F_j-(X\cdot\nabla F_j)\nabla F_i .
\]
This follows by the product rule and the mode equations. Density factors from unitary transport contribute zero by the weak equations. The smooth modes and piecewise smooth cylinder justify the divergence formula. On the side the three pressure products are nonzero multiples in some order of $\sin^2(\pi y/H)$ times $1,\cos(\pi y/H),\cos^2(\pi y/H)$. Take the three velocities $(x_1,x_2,0)\cos^j(\pi y/H)$, $j=0,1,2$, times a common nonnegative smooth cutoff positive on an interval of the side, localized as stated and near $\rho=R$. The resulting weighted moment matrix is invertible by polynomial independence.

For (E2) test with $\zeta\,\phi/\sqrt{\phi^2+\epsilon^2}$. The term with the derivative of the scalar function is nonnegative and at most the displayed right side. Its limit inferior dominates the wall integral. In a smooth inward collar keep only the normal derivative squared, and at a wall point with nonzero derivative change from inward distance to $|\phi|$ on a short monotone interval. The kernel $\epsilon^2/(s^2+\epsilon^2)^{3/2}$ on $s\ge0$ concentrates unit mass at zero. The remaining factor tends there to $\zeta|\partial_n\phi|$, including the collar Jacobian. Fatou gives the bound with zero required on the other wall points. For a circle use cutoffs one up to distance $r^2$, zero from r, with gradient bounded by $C/(\operatorname{dist}\,|\log r|)$ between. Smooth versions have squared gradient cost $O(1/|\log r|)$ by the tubular volume element and $L^2$ norm tending to zero. The estimate does not require any uniform wall collar for this sequence.

# Lemma 4. Calibration at a tuned small hole

## statement

For the rounded cylinders and the spherical hole at $\rho=0,y=H/4$ from Lemma 2 of the frozen 04f0aa8b shell manuscript (parameters as in Lemma 2 above), (E1) holds for all sufficiently large fixed rounding indices and then all sufficiently small positive hole radii on the tuned branch. A common compact set away from the hole contains the loops, with a common nontrivial interval of regular h values. Both layer columns, including their values at the center of the loops, tend to zero there as the hole shrinks. This is a calibration of an already excluded example.

## proof

For clarity the untuned rounded domains are
\[
                (\rho/R)^{2n}+(2y/H-1)^{2n}<1.
\]
Use radial scaling by $1+\sum_{j=0}^2\lambda_j\cos^j(\pi y/H)$, cut off outside a neighborhood of the domains. Lemma 3 applies since these exhaust Q with Lipschitz limit, and the differential on Q is the same polynomial Gram with full side weight. The cap velocities are tangential. Fix a sufficiently large tuned n. Retuning the original parameters can be realized from this tuned body by the ratio of new to fixed radial factors, a map affine in the increments, cut off to be identity near the hole. The differential stays invertible by the same outer shapes. For holes shrinking to their interior center, the support property uses the smooth unperforated limit and the point cutoff gives dense tests. Hence Lemma 3 gives the required local retuning. The rounded domains and spherical holes are legal connected axial bodies with smooth connected walls and connected exteriors, strictly nested for small holes.

Frames rescaled by fixed constants converge first at the unperforated stage to $F_i$ and then at the perforated stage to their tuned unperforated counterparts, smoothly on compact sets away from the hole point. Such a compact neighborhood of $(x_*,Y)$ supports the persistent simple zero of Lemma 1. In (E2) take a cutoff at distance twice the hole radius about its center, equal to one at the hole, with squared gradient cost of order that radius. The inner conormals thus vanish in total variation. On the compact neighborhood the kernels with all fixed observation derivatives are uniformly bounded, proving the layer assertion. The normalized frames are bounded changes of these frames. Lemma 1 now gives (E1) and independence of the limiting trace columns, also on any fixed small closed interval of positive h within its range.

# Theorem. Strict closed-streamline comparison with a fixed inner body and a loaded, possibly corrugated, face

## statement

Fix $k>0$, a real unit direction d and the sole incident field $p(x)=e^{ikd\cdot x}$ of coefficient exactly one. Use the three-dimensional Helmholtz Dirichlet total with Sommerfeld outgoing correction and equality tested on the full complex far fields. A legal body is a nonempty bounded connected open material with compact connected embedded one-sided smooth complete boundary and connected exterior. In units of $1/k$ use cylindrical coordinates about a line parallel to d, with height y measured from a chosen horizontal plane. Let R be as in Lemma 2 and fix $\delta>0$. There is $\sigma>0$ with the following property.

Take **any fixed** legal rotational body A meeting its axis in open material, lying below $y=0$, whose uppermost wall over $\rho\le R+6\delta$ is a smooth graph $y=g(\rho)$ in $[-\sigma,0]$ with material locally beneath it. The graph is smooth also in Cartesian coordinates at the axis. No uniform derivative bound on g, size bound on A, or assumption on its interior spectrum is needed. There exist legal coaxial B with $\bar A\subset B$ meeting the axis and with
\[
                \lambda_1^{\rm ax}<\lambda_2^{\rm ax}
                  =\lambda_3^{\rm ax}=k^2<\lambda_4^{\rm ax}
\]
on $B\setminus\bar A$, for which on the **actual** doublet, normalized as in Lemma 1 in the scaled coordinates, (E1) holds on a family of regular closed streamlines in a compact interior region. More precisely this holds for every sufficiently sharp chamber index and every sufficiently small positive gap in the construction below, using the three local side controls. The far fields are different. The comparison uses both columns and requires no choice of real far-field rank. It persists for sufficiently small smooth wall perturbations retaining the exact doublet at a fixed positive gap.

## proof

After scaling to $k=1$ the possible shift of height multiplies the dephasing factor by a constant of modulus one. We retain the exact physical plane, with no incident renormalization. We generalize the flat construction of the frozen shell manuscript, Lemma 3. Here the unweighted conormal on the active part of the inner wall must be retained.

**Collar and actual walls.** Choose a smooth rotational transverse outward vector field on the wall equal to the upward unit vector on the graph through radius $R+5\delta$ and equal to the unit normal away from a slightly larger patch. This is possible by positive normal component and interpolation. For the fixed body the straight segments of this field for parameters from zero to $\eta$ form an embedded outer collar when $\eta>0$ is sufficiently small, by transversality and compactness. Choose $\eta<H/10$ so small that
\[
               \int_{\rm collar}|v|^2\le c_\eta
                      \int_{\rm collar}|\nabla v|^2,\qquad c_\eta<1/2
\]
for functions vanishing on the base. This follows by interval integration in the segment parameter and comparison of the positive Jacobians for this fixed field, giving $c_\eta=O_A(\eta^2)$. The collar top above the working disk is $g+\eta$. Other wall sheets over $\rho\le R+4\delta$ remain strictly below g for sufficiently small $\eta$, by compactness away from the larger graph patch and the uppermost-wall hypothesis.

Let $\chi$ be a smooth radial cutoff equal to one through $R+2\delta$, zero from $R+3\delta$, strictly between these values in between. Let $f_m=H$ through $R-\epsilon_m$, decrease smoothly and strictly to zero at R and stay zero thereafter, with $\epsilon_m\downarrow0$. Use a positive smooth bump flat at both endpoints integrated and normalized for the transition. For $0<t<\eta$ replace the outer collar top over $\rho<R+4\delta$ by
\[
             g(\rho)+f_m(\rho)+t\chi(\rho)+\eta(1-\chi(\rho)).
\]
It is smooth at the joins and axis. This wall stays above A there, is embedded and isotopic through the interpolated heights to the original outer wall. The collar and then the replacement give a legal outer body containing $\bar A$ strictly, with both connectedness conditions preserved by smooth isotopy. Apply also the small ambient controls in Lemma 3, which are supported strictly above A and its unmodified collar. These maps preserve all the stated geometric conditions.

At $t=0$ before the controls, the open difference has two separated parts, the upper domain
\[
 C(g,m)=\{\rho<R,\ g(\rho)<y<g(\rho)+f_m(\rho)\}
\]
and the remaining subcollar L. Their closures are disjoint by the contact annulus of width $2\delta$ and separation from the other sheets. L has no Dirichlet spectrum up to 1 by extension by zero within the collar. Each part has the zero-trace characterization for $H^1_0$ functions of a larger ball vanishing almost everywhere outside it. The only exceptional boundary points for the smooth local characterization lie on the circular seams at R or $R+2\delta$ on the graph. Truncate the function to be bounded and then cut away each seam by the logarithmic cutoffs of Lemma 3. The error tends to zero in $H^1$ by their gradient cost and absolute continuity of the energy integral. The remaining assertion follows by local smooth boundary charts and a partition of unity, then by removing the truncation. The same proof works on the separated union.

**Exact tuning.** First consider only the upper domain. Whenever $\|g\|_\infty\to0$ and $m\to\infty$, every compact subset of Q is eventually interior and weak energy limits of zero extensions vanish almost everywhere off $\bar Q$, hence belong to the Dirichlet space of Q by its Lipschitz boundary. All upper domains fit in a common ball. Lemma 3 therefore yields a tuned upper doublet of indices 2 and 3 with full differential, controls tending to zero and frames converging to the cylinder modes after fixed column scalings. These assertions apply for all sufficiently small graph heights and sufficiently large m by the sequential criterion, using the same local contraction ball about the cylinder parameters. The separated lower part is unchanged by the controls. For each such fixed A and m let $t\downarrow0$. The tuned zero-gap union is the spectral limit after retuning. Indeed before controls its compact interior tests are eventually admissible, and weak energy limits vanish almost everywhere outside the union since the additional contact set has volume zero. The preceding trace characterization and Lemma 3 apply, with a housing ball now allowed to depend on A. Thus nearby controls tune the positive-gap shells exactly, with frames converging in $H^1$ after extension to the upper modes extended by zero elsewhere. Here the parameter argument can be centered at the zero-gap tuning by composing the affine control maps with the inverse of the fixed tuned map. The inverse contour excludes index four and leaves only one lower axial eigenvalue at each stage. In particular the desired simple simultaneous zero persists near $(x_*,Y)$ by interior convergence, first in the upper domain and then for the positive gaps.

**Limit of the separate inner pressure.** For fixed A and m consider one scaled real frame column $\phi_t$. By (E2) with constant cutoff, its inner conormals have bounded total variation. Their only possible weak measure limit is the ordinary upward material normal derivative of the tuned upper mode on the graph $\rho<R$, times surface measure there, extended by zero on the rest of the wall. In fact on every compact subpatch of the open active graph the other wall is locally absent in the limit, and smooth fixed-wall Dirichlet estimates give convergence there. On compact subsets of the remaining wall away from the closed active graph use (E2) with a fixed cutoff disjoint from the closed tuned upper domain. Both the local mass and local energy tend to zero by strong $H^1$ convergence, even inside the contact annulus. Finally the seam at R carries no residual mass by the circle cutoffs in (E2). This proves the asserted finite measure limit, denoted by $\mu_{g,m}$ for the selected column. In particular no cancellation between the two walls is assumed.

Now take any sequence of these upper problems with $\|g\|_\infty\to0$ and $m\to\infty$. We claim
\[
         \mu_{g,m}\ \rightharpoonup\
                    \partial_y F_i\,dS\big|_{\{y=0,\ \rho<R\}}.    \tag{E3}
\]
The bounds on the lower bodies need not be uniform. For any fixed smooth nonnegative ambient cutoff $\zeta$, weak lower semicontinuity of weighted total variation and (E2) at positive gap, followed by the strong convergence at fixed A and m, give
\[
 \int\zeta\,d|\mu_{g,m}|
 \le \int \zeta|\phi_{g,m}|+
                      \|\nabla\zeta\|_2\|\nabla\phi_{g,m}\|_2
\]
where $\phi_{g,m}$ is the zero-extended tuned **upper** mode. This gives uniform total variation using a common cutoff around the graphs, and uniformly negligible variation near the fixed cylinder rim using its circle cutoffs. The graph supports collapse onto the closed bottom disk. For a smooth test b supported near a compact subset of the open bottom disk, with support sufficiently low and away from the side, no other boundary contributes for all large indices. Green's formula gives
\[
               \int b\,d\mu_{g,m}=\int\phi_{g,m}(\Delta+1)b .
\]
The positive sign uses the inward normal of the chamber. Passing to the cylinder limit gives precisely the right side of (E3) on these tests. The rim estimate completes (E3) without any bound on graph derivatives.

**Strict margin.** The inner measures are supported at heights at most zero, a fixed distance from a small closed neighborhood of $(x_*,Y)$. At fixed A and m their convergence as $t\downarrow0$ gives smooth convergence of the layer columns there, by continuity of the differentiated kernels and bounded total variation. In the subsequent upper limit (E3) does the same on a fixed compact source set. Frame normalization at the moving zero is continuous by interior estimates and invertibility of the limiting gradient matrix. Hence by Lemma 2 the normalized derivative norm is below $0.965$ in the tuned upper problems for all sufficiently small heights and large m, and below $0.97$ on each resulting family for all sufficiently small positive t. The former uniform statement follows by contradiction using heights tending to zero and indices tending to infinity. The gap threshold may depend on A and m. Lemma 1 proves the assertion for entire loops, including a closed interval of positive h values in their common small range. These estimates compare an independent disk pressure budget with the shell gradients, without reconstructing a mixed wave or assuming a match to select the coefficients.

Finally at a fixed positive gap under smooth wall convergence with the exact isolated doublet, inverse convergence as in Lemma 3 and local smooth Dirichlet estimates after boundary identification give convergence of frames, conormal measures and interior derivatives. Thus the open derivative bound persists. This completes the proof.


Use AGENTS.md to verify the above proof for the statement.