# A prefix of the actual HE readings that would pay for the full pressure

## HT1. A quantitative threshold

Use the circular right-angle physical room and the readings in (HE.1), with the common actual exterior on the tested member. Allow both walls to vary between experiments. In particular the pressure $P_E$ is always recomputed for the true unit plane and the current full exposed boundary. The two $P_Q$ components come from actual real Dirichlet modes on the entire current chamber at one. Their angular parity is even as in HE.

The following estimates are uniform under these local priors. Use physical units or the fixed scaling of F, with $b>0$ fixed. Use the physical conormals on the full face. Fixed sign, unit and nonsingular collar factors in a pressure convention are undone on the collar when passing to the physical conormal. In particular a cylindrical conjugating factor in the local formulas is never used at an axial point on a remote patch.

* Both sides in the signed real graph chart have a fixed collar around the full circle and uniform bounds on the real graphs through order eight, with the two-sided quadrant charts of HT1a on a common real box. On that real collar the graphs extend to a fixed angular strip with bounded first derivatives and uniformly small change of the gradient matrices for small angular shifts. A uniform angular strip with bounded mixed derivatives through order two suffices. The angular condition concerns **real** arm parameters.
* There is a possibly shrinking radius $0<R\le R_0$ such that the signed graph is holomorphic in $|u|<R$ times a fixed angular strip, with $|H|\le C |u|^3$. Assume (E7) and the low-jet conventions of HE, in particular no exterior log through degree six. The two graded test parameters satisfy
$$
                         M R^2\le C_0,\qquad M\ge10,
                                                               \tag{HT.1}
$$
with $M$ even. A larger analytic disk can of course be restricted.
* On the positive face require that the dimensionless physical graph $H(z,\vartheta)$ be jointly holomorphic and bounded by $C|z|^3$ for
$$
       0<|z|<r_0,\quad
       \Re z>D_0 |z|^2,\qquad |\Im\vartheta|<c_0\Re z ,
$$
with fixed $r_0,D_0,c_0>0$ and periodic real angle. The actual pressures on both sides then have the uniform tangent-disk continuation proved in HT1a. For propagation to the rest of the face use analytic graphs with uniform holomorphic bounds and margins on finitely many charts covering the compact remainder outside a fixed small collar. Require two-sided boxes meeting no other walls with common real sizes there, a uniform area bound and a connected uniformly covered route from a fixed open patch in the collar. This means finitely many chains with bounded numbers of patches, uniform real graph sizes, bounded metric and inverse bounds and uniformly sized real overlaps, as used in HT1b. The collar patch can be taken in $h/2<q<h$ for the common $h$ of HT1a. We state separately what follows without this last propagation.

Write $L_*\ge1$ for one plus upper bounds on the energy norms of the fields in the physical collars and compact regions used for propagation. No higher derivatives of the modes are charged in $L_*$. Constants below are uniform for fixed margins in these assumptions. HT1c verifies these priors for the small physical chart families used below, specifying the negative cutoff convention for the angular estimates. The same proof of HT from HT2 onward also works if the positive holomorphic graph assumption is replaced by (HT.16) as a direct field hypothesis, retaining the stated real and angular bounds, signed complex disk and the compact route when needed.

**Theorem HT.** Take all the following actual tests through Fourier frequency $K$ on both real components:
$$
 \begin{array}{ll}
       d_n & (2\le n\le M,\quad n\ \mathrm{even}),\\
       e_n & (6\le n\le M-4,\quad n=2\bmod4).
 \end{array}                                                     \tag{HT.2}
$$
No $e_2$ test is needed. If the indicated Fourier coefficients are zero, put $J=\min(M,K)$. More generally assume for $S\ge1$ that each normalized Fourier coefficient of $d_n$ multiplied by $R^n$, and of $e_n$ multiplied by $R^{n+4}$, has modulus at most
$$
                      L_* R^{-p} C_1^n e^{-S}
                                                               \tag{HT.3}
$$
for fixed $p,C_1$. Here Fourier normalization is the ordinary orthonormal one, and there is no further grade weighting. In that case put $J=\min(M,K,S)$. Then, once $J R$ is sufficiently large, on the full observed face
$$
        \|P_Q-P_E\|_{L^2(\Sigma)}+\sqrt{\Phi}
                                   \le C L_* e^{-c J R}.
                                                               \tag{HT.4}
$$
Without the analytic route through the rest of the face the same bound for the pressure holds on a fixed full circular collar of positive length. The true Robin estimate uses the actual full-face result and the uniform lower dissipative bound in (1).

In particular, inside a uniformly safe family with bounded physical mode and exterior energies, a feasible **prefix** of (HE.1) through $M$ with angular bandwidth $K$ and $\min(M,K)R\to\infty$ would already give vanishing full pressure error. In a smooth converging legal family with the nontrivial separation retained this would give the counterexample by the actual gluing. No relative smallness of all the other log coefficients is added as an assumption. They are controlled by the two specified families through the equation. The high block of HE does not provide the asserted prefix or this angular threshold.

## HT1a. From a uniform positive graph to the actual pressures

We prove the field estimate here, including its uniformity on moving members. The meridian change is the cubic case of the one in PD2–PD4 (equivalently the meridian part of FC3). The proof below requires no continuation result for either field as input. The fixed real collar may be taken small depending on its chart bounds and $b$, independently of $R$. All constants in this section are independent of $M$ and $R$.

**Claim.** With the real chart and positive graph hypotheses of HT1, there are fixed $h>0$, $C$ and an integer $p_4$ such that at every real $\theta$ the two components of each actual pressure $P_Q,P_E$ extend holomorphically in $q$ to
$$
                    |q-h|<h,\qquad
                    |P(q,\theta)|\le C L_* |q|^{-p_4}.
                                                               \tag{HT.16}
$$
For this claim the signed complex disk and the fixed angular strip on the real negative arm are unnecessary. We need the angular part of the positive holomorphic graph hypothesis and the uniform real bounds on both arms. Those separate hypotheses on the signed disk and real angular regularity will be used in HT2 for the coefficient estimates.

Work with the unconjugated physical fields in the dimensionless coordinates of F1, thus $q=a$ and the observed surface is $u=H(q,\theta)$ by reflection. Here $H$ denotes the dimensionless graph of HT. The real pressure direction is from $Q$ to $E$. For the two sides put
$$
 q=X+H(\sigma Y,\theta),\qquad u=\sigma Y+H(X,\theta),
                 \qquad \sigma=+1\ (E),\quad -1\ (Q).
$$
In this calculation $X,Y$ are local quadrant coordinates. The box has $0<X,Y<r_b$ and periodic real $\theta$. The zero sides are $X=0$ and $Y=0$, with the latter observed. The adjacent sides are portions of the actual walls by the graph and reflection conditions. These are uniformly regular real chart boxes by the low jets and the common collar.

In $(q,u,\theta)$ the gradient matrix in the weak form, up to a constant common factor, is $\operatorname{diag}(R_c,R_c,R_c^{-1})$, with mass $b^2 R_c$ and $R_c=1+(q+u)/\sqrt2$. This follows by scaling the cylindrical Dirichlet integral. Write $A,m$ for their pullbacks to the quadrant box. If $J$ is the Jacobian of the displayed chart, these pullbacks use the factor $\sigma\det J$ and the gradient matrix is also multiplied by $J^{-1}$ on the left and $J^{-t}$ on the right. At the edge the coefficients are $I,b^2$.

Fix small $t>0$ and put $\delta=\kappa\sqrt t$ in this section alone. Use smooth real cutoffs $0\le\eta,\beta\le1$, with $\eta$ supported in $(1/2,2)$ and one near $1$, and $\beta$ on $[0,\infty)$ one near zero and zero from one on. Use
$$
 \begin{split}
  f(X,Y)&=\delta\,\eta(X/t)\beta(Y/(L\delta)),\\
  Z_\lambda&=X+\lambda f,\qquad
       |\Re\lambda|<c_0 t/\delta,\qquad |\Im\lambda|<1 .
 \end{split}                                                     \tag{HT.17}
$$
First fix $L$ so $|f_Y|\le1/10$. We have $|f_X|\le C\delta/t$. Fix $c_0$ sufficiently small. For real $\lambda$ this is a diffeomorphism in $X$ preserving the box and its zero sides and fixed near the other sides for sufficiently small $t$. The real field composed with this change will be the starting point for continuation.

On the support of the change, $\Re Z_\lambda\asymp t$ and $|Z_\lambda|\le C(t+\delta)$. For $\kappa$ and then $t$ sufficiently small the graph domain of HT1 contains polydisks of radii $c' t$ at $(Z_\lambda,\theta)$ for each real $\theta$, by $\delta^2=\kappa^2 t$. The first derivatives of $H(Z_\lambda,\theta)$ are bounded by $C(t+\delta)^3/t$ by Cauchy's formula. The other term $H(\sigma Y,\theta)$ is evaluated at real arguments only and has first derivatives $O_L(\delta)$ by the uniform real bounds and $Y\le L\delta$. In particular the algebraic formulas for the coefficients give
$$
   |A(Z_\lambda,Y,\theta)-I|+|m(Z_\lambda,Y,\theta)-b^2|
                  \le C\big((t+\delta)^3/t+L\delta\big).
                                                               \tag{HT.18}
$$
Their derivatives in the real coordinates through order four on this set cost at most a fixed power of $1/t$, using the larger polydisks and the real chart bounds. The constants are uniform.

The further pulled-back coefficients use
$$
   J_f=\begin{pmatrix}d&e&0\\0&1&0\\0&0&1\end{pmatrix},
        \quad d=1+\lambda f_X,\quad e=\lambda f_Y,\qquad
   A_\lambda=d J_f^{-1} A(Z_\lambda,Y,\theta)J_f^{-t},
        \quad m_\lambda=d\,m(Z_\lambda,Y,\theta).
$$
Outside the support they are unchanged. There is no complex conjugation in the coefficients. For $\lambda=a+i\tau$ write $W=\operatorname{diag}(|d|,1,1)$. With $A=I$, the real part of $W A_\lambda W$ has upper left entry
$$
        (1+(a^2-\tau^2) f_Y^2)\Re d+2a\tau f_Y^2\Im d ,
$$
other diagonal entries $\Re d$, and only the first two entries couple, with off-diagonal value $-|d|a f_Y$. Since $|\Re d-1|+|d|\,|a|\le C c_0$ for $t\le\delta$, this dominates $c I$ with $c>0$ by reducing $c_0$. Real part gives the Hermitian part here because the matrices are symmetric. The norm of $W J_f^{-1}$ is bounded. Thus the change due to (HT.18) in this weighted matrix and in the real mass term costs at most
$$
            C(1+\delta/t)\big((t+\delta)^3/t+L\delta\big).
$$
The upper limit at $t=0$ is bounded by $C(\kappa^4+L\kappa^2)$ and is sufficiently small by choosing $\kappa$ before taking $t$ small. We have proved
$$
      \Re A_\lambda\ge c\,\operatorname{diag}(|d|^{-2},1,1),
              \qquad |\Re m_\lambda|\le C .
$$
On the whole box use the ordinary real estimate off the support. Choose $r_b$ small enough for the real mass bound to be absorbed by the $Y$ derivative via one-dimensional Poincaré on zero-boundary variations. One may then restrict $t$ further for the support. This gives coercivity on the periodic $H^1$ space with zero traces on all four sides, with inverse cost polynomial in $1/t$ since $|d|\le 1+C\delta/t$.

For one of the four fields use its actual $H^1$ function on the original real box as the fixed lift of its boundary values. With that lift $V$, solve for $U_\lambda-V$ in the zero-boundary space so that
$$
    \int\big(A_\lambda\nabla U_\lambda\cdot\overline{\nabla w}
                    -m_\lambda U_\lambda\bar w\big)=0
$$
for every test $w$ in that space. The coefficients are bounded holomorphic functions of the parameter in the rectangle, with polynomial growth in $1/t$. This follows from the margins in (HT.18) and the formula for $J_f$. Coercivity gives an inverse by the coercive form theorem.
 The inverse is holomorphic by its local Neumann series, hence $U_\lambda$ is $H^1$-holomorphic with bound $C t^{-p} L_*$ for some fixed power. For real $\lambda$, weak change of variables and uniqueness show that it is exactly the actual field evaluated under the reparametrization. The remote data on the two outer sides are unaltered, and the other two sides retain zero values. In particular resonance of the entire room causes no difficulty.

For precision we give the local boundary estimate needed to evaluate derivatives. Take nested half-balls of radii fixed multiples of $t$ about $(t,0,\theta)$ separated from $X=0$ and so small that $f$ is constant there. For a tangential difference quotient in $X$ or $\theta$, the equation for the quotient has divergence forcing consisting of first coefficient quotients times translated gradients and mass terms of the same or lower order. Test with the quotient times a squared cutoff vanishing off the larger half-ball. The quotient has zero trace on $Y=0$. Its $L^2$ norm is bounded by the preceding gradient norm on the larger half-ball. In the estimate of its gradient the positive ellipticity term absorbs one half of itself by Cauchy–Schwarz with an adjustable constant, leaving the preceding bound times fixed powers of the coefficient bounds, inverse ellipticity and cutoff derivatives. This is at most a fixed power of $1/t$, uniformly as the difference step tends to zero. Passing to weak limits and repeating with nested cutoffs gives $H^1$ bounds of this type for all tangential derivatives through order three, using successively the lower differentiated equations. To recover other derivatives, expand the divergence equation and solve for $\partial_Y^2 U_\lambda$ using $\Re(A_\lambda)_{YY}\ge c$. Differentiating that formula up to order two in increasing number of normal derivatives controls the remaining derivatives through total order four since every second derivative on its right has at most one $Y$. The coefficient bounds already proved suffice. Thus the $H^4$ estimate on a smaller half-ball is $C t^{-p'} L_*$ with fixed $p'$.

Scaled Sobolev embedding gives a polynomial bound on the first derivatives up to the flat boundary and a uniform modulus of continuity there for fixed $t$. Evaluations of those derivatives are holomorphic in $\lambda$ by locally uniform approximation with averages of the first derivatives in the interior half-balls. For real $\lambda$ the boundary evaluation at $(t,0,\theta)$ satisfies
$$
    \sigma\, \partial_Y U_\lambda(t,0,\theta)
        = \partial_u U^{\rm phys}
            \big(q=t+\lambda\delta,\ u=H(t+\lambda\delta,\theta),
                   \theta\big)
$$
in the dimensionless coordinates. Indeed $f$ is locally constant, $H_u(0,\theta)=0$ for the other arm, and $\partial_Y u=\sigma$. The zero trace on the observed side gives the physical conormal from $Q$ to $E$ by multiplying this derivative by
$$
                  b^{-1}\sqrt{1+H_q^2+R_c^{-2}H_\theta^2}.
$$
The multiplier extends holomorphically and stays bounded using the first derivative estimates above, with the branch near one inside the factor $b^{-1}$. This also handles the constant scale and any fixed conjugation by $\sqrt{R_c}$ of the pressure convention, since the trace itself is zero.

For each real $\theta$ we have obtained continuations to the rectangles $|\Re q-t|<c_0t$, $|\Im q|<\kappa\sqrt t$ with bounds $C t^{-p''} L_*$. Overlapping rectangles intersect on the real line, so their continuations agree. They cover a fixed disk $|q-h|<h$ by taking $t=\Re q$, $2h<\kappa^2$ and $2h$ below the common upper cutoff for $t$. Since $t>|q|^2/(2h)$ on this disk, (HT.16) follows. The argument uses the actual chamber and exterior fields separately and never evaluates the negative graph at a complex meridian parameter.

## HT1b. Propagation on the compact part of the exposed face

Here the boxes are away from the edge. Suppose that the uniform real compact cover and holomorphic chart priors in HT1 are available. Smallness of the pressure difference of the form $C L_* e^{-T}$ on a fixed real patch in the collar propagates to the compact remainder of $\Sigma$ with bound $C' L_* e^{-c T}$, $c>0$. We give the argument for the uniformity used in HT5.

In each chart flatten the face as an analytic graph, using real tangent coordinates and signed height on the two sides. The neighborhoods can be of a fixed small size on a finite cover, the real Jacobians and their inverses bounded, and the metric coefficients bounded on complex neighborhoods of the real parameters. Work on each half-box separately with its actual field as boundary lift. For the two tangent variables $x$ use $x\mapsto x+\eta_0(x,y)\lambda$, where $\eta_0$ is a smooth cutoff constant one on a smaller half-box, zero near the other faces, $y$ is the height and $\lambda\in\mathbb C^2$. For small real $\lambda$ this preserves the real image and for a uniformly small complex polydisk its coefficients in the algebraic weak form are holomorphic, with uniformly positive Hermitian principal part by perturbation from the real one. Shrink the box in advance so the mass term is absorbed as in HT1a. The cutoff derivative costs are fixed by that choice and can be included in the small parameter radius. The lift, holomorphic inversion, derivative estimates on smaller half-balls and real identification of HT1a now yield bounded holomorphic conormal functions on common analytic chart neighborhoods with bound $C L_*$.

After division by this bound the functions have modulus at most one. On a real subrectangle with modulus at most $\varepsilon<1$, one obtains a bound $\varepsilon^{c_2}$ on a smaller complex polydisk. Indeed hold one real coordinate fixed and use the bound on the real diameter and the unit bound on the semicircle in each half of a disk in the other coordinate.
 After scaling to unit radius, on the upper half use a rectangle $|x|<1/2,\ 0<y<1/2$ and the harmonic barrier
$$
     \cos(\pi x)\frac{\sinh(\pi(1/2-y))}{\sinh(\pi/2)} .
$$
It vanishes on the other three edges, is at most one on the bottom edge and is bounded below by a fixed positive number on the inner half-disk of radius $1/4$. Apply the maximum principle to the logarithm of the modulus with this barrier times $\log\varepsilon$, and reflect the rectangle for the lower half. Repeat for the second variable with the first already complex. To propagate within a larger analytic chart use the ordinary three-circle inequality on complex lines through the current center, with radii in fixed ratios within the chart. This gives a fixed positive power estimate at each new nearby center. At a change of chart restart from a uniformly sized real overlap by the previous rectangle argument. The number of steps and the radii and overlap ratios are uniform by hypothesis. This gives the asserted estimate. We use real patches of bounded area when integrating it.

## HT1c. Which chart families have these bounds

For HE the positive face of the initial member has a real analytic open surface, with a fixed signed germ at the entire circle. On a compact part outside a smaller fixed collar it has a finite analytic cover of the stated kind. Indeed choose local graph charts and balls meeting no other walls by embeddedness, separation and the one-room geometry. Use compactness and connectedness of the open face to add finitely many chains from the patch of the collar. For varying members a sufficiently small $C^1$ perturbation bounded and close on smaller common complex patches retains the cover, slightly decreasing margins. To see this, use the initial patch parameters and the normal coordinate of a local analytic graph. For each real tangent projection the chart Jacobian remains invertible with a uniform margin on smaller patches. A further restriction gives holomorphic inverses on fixed neighborhoods by contraction, using the common bounds for derivatives there. The real overlaps and two-sided separation persist by the finite margins and the small real movement of all faces.

On the positive parts of HE the real regularity through order eight and complex compact margins follow from (HE.7)–HE8 with the stated sufficiently strong exponential decay. In detail each analytic compact patch away from the seam has $\Re X>0$ and the complexified angular denominator bounded away from zero on a smaller neighborhood, including at a real axial point. The perturbation and its derivatives there cost at most $e^{C M}$ per unit coefficient norm. On the positive near-seam sector the same estimate, after division by the cube of the arm parameter, holds by $|1+\xi/\delta|\ge c(1+|\xi|/\delta)$ for the sector in HE8. The physical graph substitution there is valid on a fixed smaller sector still wider than a right half-plane by the cubic estimate and the derivative estimate from Cauchy on disks of relative radius. These estimates leave a fixed angular strip. In particular the graph hypothesis of HT1 on the positive tangent disk holds with fixed $D_0,r_0,c_0$ in the notation of that hypothesis. On the negative side the compact cutoff, the signed extension and the retunings cost only fixed powers of $M$ in order eight before coefficient decay as in HE5–HE8. Their real smallness is all that HT1a, HT1b require on that side. This proves the actual-field continuation and compact propagation estimates for these HE movements, without dependence on how small the final signed disk is.

For the **additional** angular regularity of the real negative graph at fixed physical $u$ used in HT2, take the version of the chart with the cutoffs made at fixed physical $u$ in HQ3 and the compact profile in $p=-u$ as in HQ2. The compact polynomial and Fourier sums extend on a fixed angular strip at cost at most $e^{C M}$ for the HE parameters. Evaluate the cutoff there on its real argument. The signed extension near zero is the analytic positive formula inverted in the physical arm parameter on a disk of radius $c\delta$ as in HQ3, using that same formula with the HE exponents.
 For fixed $u$ the inverse is holomorphic in the angular variable by the contraction there. Multiplication by the smooth cutoff of $u/\delta$ and taking finitely many real derivatives add at most polynomial factors. Thus the required angular bounds follow on a fixed smaller strip. This choice of cutoff preserves the HE construction. For the buried profile replace $s/\delta$ by $p/\delta$ in the polynomial interpolation using $p=s+O(s^4)$ and the nonzero real Jacobian, as in HQ2. The analytic continuation to the larger approximation disk and the fixed inner real interval survive this change by taking the corresponding slightly smaller margins. The signed negative extension does not act on exterior readings and has the same high vanishing bound in HE7 by HQ3. Consequently the triangular correction of HE8 is unchanged in its estimates. No claim about analyticity of an arbitrary smooth cutoff after an angle-dependent change of its real argument is needed.

The same verification applies to HQ and to the successive charts of HI4. For several scales in HQ, every positive center is at least $\delta$, so the common positive sector and the negative analytic disk persist by (HQ.3). The exponents of the profile estimates are those of HQ and the coefficient decay is chosen there to pay them. For HI4 the positive multiplications are summed at fixed $X$ and the negative changes at fixed physical $u$, with the uniform strip and compact neighborhoods and summable changes specified in that section. These bounds imply the common real boxes and positive graph and compact margins just used. In each application the signed disk for the coefficient calculation is the separately available disk in that construction. Neither the passage to (HT.16) nor the compact propagation uses uniform analyticity of the whole signed graph on a fixed disk around zero.

## HT2. Scaled power-log bounds in a fixed angular strip

Use the two physical conjugations by $\sqrt{R_c}$, taking the chamber in the same physical real coordinates as the exterior, without the optional frame sign of K1. Thus matching would mean continuation without a field sign between the two real wedges. With the exterior and chamber first-ray coordinates $p=u$ and $p=-u$ respectively, and $q=a$, put $H_R(s,\theta)=H(Rs,\theta)/R$. Flatten the scaled quadrants by
$$
 \begin{array}{ll}
 E: & (p/R,q/R)=(X+H_R(Y),Y+H_R(X)),\\
 Q: & (p/R,q/R)=(X-H_R(Y),Y+H_R(-X)).
 \end{array}                                                     \tag{HT.5}
$$
Angle arguments are suppressed. Use $r e^{i\phi}=X+iY$, $0<\phi<\pi/2$. In particular $q/R=Y$ on the observed face $X=0$. The scaled operators after multiplication by $r^2$ are of the form (HS.5), with all perturbations starting at relative two and with
$$
                          \|P_j\|\le C^j R^2.
                                                               \tag{HT.6}
$$
The norm here is the coefficient bound on a fixed angle strip. Indeed the height in the scaled chart is $O(R^2 s^3)$ with the corresponding analytic estimates, and the lower order term including the angular second derivative has factor $R^2$. The operators in (HT.5) are carried one to the other by **polynomial reflection** $X\mapsto-X$, with the formal coefficients of their analytic germs. The conormal on $X=0$ multiplied by $Rr$ is a common analytic multiplier times the angular derivative $\partial_\phi$ of the two scaled fields in opposite signs, since $X$ is the entering coordinate in both charts. This follows from the zero trace and the fact that $\partial_X$ there is the scaled physical $\partial_p$. The multiplier has nonzero constant and Taylor coefficient bounds $C^{j+1}$ in a fixed strip. A fixed constant sign or change of unit in these formulas will have no effect.

For clarity the uniform angular field input to the Mellin calculation is justified on the original real collar. Use an angular translation constant on a smaller collar, cut off inside the original one, preserving the real quadrant sides. Solve with the true field as boundary lift on that box and the translation equal to identity at the outer cutoff. For the zero-boundary difference the inverse is bounded by coercivity, choosing the fixed box small so that transverse Poincaré absorbs the mass. A small complex shift retains this estimate by the stated angular chart bounds. For real translations one has the true solution composed with the translation, so holomorphy gives energy bounds in a uniform angular strip. This uses no chamber spectral gap. On the scaled annuli the unweighted energy in log radius and transverse argument, with angular derivative weighted by $R r$, is controlled as in HS4. Values are controlled by Poincaré in $\phi$. Fixed angular derivatives on smaller strips follow by Cauchy.
 Consequently the regular annulus bound (HS.11) holds in these charts with index zero, at most a factor $C L_* R^{-p_0}$ for a fixed $p_0$, and with a radius $h>0$ in scaled units independent of $R$. For the second derivatives in $(\log r,\phi)$ use the zero-side constant Laplacian and absorb the small second-order errors on the annulus as in HS4, using the fixed angular derivative bounds for the other terms.

Use log variable $L=\log(Rr)$ even in the scaled expansion. In both quadrants write
$$
                 V=\sum_{j=2}^M r^j U_j(\phi,\theta,L)+V_{\rm rem}.
                                                               \tag{HT.7}
$$
With the divided log norms of HS3, a fixed smaller angular strip, and $H^2_\phi$ with derivative weights $(1+j)^{-l}$ for $l\le2$, we have
$$
 \begin{split}
      \|U_j\|+\|\partial_\phi U_j|_{\phi=\pi/2}\|
                           &\le C^{j+1} R^{-p_1} L_*,\\
 \|\partial_\phi V_{\rm rem}|_{\phi=\pi/2}\|_{L^2(d\log r)}
       \ \text{on } a/2<r<a
                           &\le C^{M+1}R^{-p_1}L_* a^{M+1/2}
                                               \quad(0<a<h/4).
 \end{split}                                                     \tag{HT.8}
$$
Here $p_1$ is fixed. The estimate for $U_j$ uses a smaller strip **common** to the full list. No power of $M$ occurs in the exponential base.

To verify this use (HS.12)–(HS.16) for the regular field with (HT.6). At a terminal pole $j$ make the computation through that pole, taking $B=1+j$ in (HS.14). For the last remainder take $B=1+M$. A fixed strip loss is shared over at most $B$ steps. Every visited pencil shift now has the extra factor $R^2$. The product of frequency ratios in the proof of (HS.13) costs at most $C^B$, and the remaining factor $B^l$ for $l$ steps becomes $(R^2 B)^l\le C^l$ by (HT.1). Take $h$ small for the geometric negative overshoot tail. The cutoff source on this fixed annulus costs at most $C^B R^{-p_0} L_*$. The circle and vertical contour arguments of HS4 give (HT.8), allowing fixed powers of $B$ in the base. The zero side expansion starts at degree two since the regular solution has finite energy, there is no zero-degree pole and no pole at one.
 Translation from $\log r$ to $L$ on the finite polynomials costs at most $R^{-1/A}$ in the divided norm, since $\partial_L$ has norm at most $1/A$. The same analytic estimates apply at the other endpoint $\phi=0$. Products with the analytic conormal factor preserve (HT.8), taking Taylor series through the required order and estimating the higher products by a geometric tail on a smaller annulus. At each fixed divided log coefficient the factor $Rr$ on the physical pressure gives precisely the weights $R^n$ and $R^{n+4}$ in HT1.

Combining (HT.8) with (HT.2) or (HT.3), the full angular functions of those weighted measurements have bounds
$$
                          C^{j+1}\mathcal E,\qquad
         \mathcal E=R^{-p_2} L_* e^{-c_2 J}
                                                               \tag{HT.9}
$$
on a smaller fixed angular strip, where $j$ denotes the field degree and $c_2>0$ is small and fixed. For exact zeros this is the exponential Fourier tail on a smaller strip. For (HT.3) use only frequencies through $\lfloor c_3 J\rfloor$ with a fixed sufficiently small $c_3>0$, so their strip growth is paid by the error bound. The remaining frequencies are again a tail on the fixed strip. Increase $p_2$ to cover all preceding fixed powers of $1/R$.

## HT3. Controlling every exterior log and an approximate polynomial reflection

We spell out the graded induction used here. At an integer degree $j$, let
$$
               \mathcal D_j=\partial_\phi^2+(j+\partial_L)^2 .
$$
Exterior coefficients have exchange symmetry about $\phi=\pi/4$. In the symmetric space $\mathcal D_j$ with zero side traces has a free sine only for $j=2\bmod4$. For the chamber it has one at each positive even $j$. We use the inverse of HS3 on polynomial logs with the zero constant choice on a kernel. Its weighted value norm costs $C/j$ times its $L^2_\phi$ source, and the endpoint derivative costs $C$ by the sine-series argument at (HS.17). In the presence of a free sine one can therefore prescribe the ordinary constant of the endpoint derivative instead, adding its difference divided by $\pm j$ times the sine.
Here is a useful bookkeeping observation. Include the endpoint derivative divided by $j$ in the unknown norm for a degree. In a recurrence through any terminal $m\le M$, distribute a fixed available strip loss proportionally to $j/m$ across all the grades. For a shift by $l\ge2$ of (HS.5) the cost including pencil inversion at $j$ is at most
$$
                         C^l R^2(1+m)^2/j .
                                                               \tag{HT.10}
$$
This follows from (HT.6), the two derivative weights and Cauchy estimates for $\theta$ on strips spaced by a constant times $1/m$. An earlier endpoint derivative multiplied by the analytic conormal series to prescribe a new derivative costs only $C^{l+1}$ at its shift $l\ge1$, by the ratio $(j-l)/j$. Along an increasing sequence of shifts the product of (HT.10) costs at most $C^m$, since $R^2(1+m)$ is bounded and the remaining ratios $(1+m)/j$ at distinct $j$ multiply to at most $C^m$ by the factorial estimate. The number of paths is at most exponential, including choices between the two shift types. Consequently source contributions of size $C^{j+1}\mathcal E$ at each stage give the same kind of estimate for the solution with an enlarged fixed base. Fixed polynomial factors in $j$ in an independent source are absorbed. Running this argument for each terminal $m$ gives a common smaller angular strip. A fixed number of such entire recursions can successively narrow the strip by fixed margins.

Apply the observation first to $Z_j=\partial_L U^E_j$. It solves
$$
         \mathcal D_j Z_j=
            -\sum_{l\ge2}P_l(\phi,\theta,j-l+\partial_L,
                         \partial_\phi,\partial_\theta) Z_{j-l}
                                                               \tag{HT.11}
$$
with zero sides. The polynomial index starts at two, with missing terms taken zero. At a free index the ordinary endpoint derivative of $Z_j$ is exactly the first log coefficient of the endpoint derivative of $U_j^E$. Use (HT.9) for $e_{j-4}$ and the analytic multiplier of the conormal to prescribe it, subtracting the first-log terms at lower indices. For $j=2,6$ the first log vanishes by the low compatibility. This proves
$$
                            \|Z_j\|\le C^{j+1}\mathcal E .
                                                               \tag{HT.12}
$$
In particular all the **higher** powers of the exterior log are controlled. Only a first-log datum was used at a free grade. This does not hold merely by counting the powers.
For comparison build ordinary homogeneous polynomials $V_j^*$ of degree $j$ in $X,Y$ recursively. On $r=1$ solve the ordinary exterior equation at grade $j$ against the lower **polynomial** terms using initial value zero and initial $\phi$ derivative $\partial_\phi U^E_j(0,\theta,0)$ at $\phi=0$. This gives a polynomial. Indeed before multiplication by $r^2$ the terms of degree $j-2$ from the lower degrees in the analytic Cartesian chart are homogeneous polynomials of degree $j-2$. On the circle they involve frequencies at most $j-2$ of the parity of $j$. There is no frequency $j$ in the forcing. The two homogeneous solutions have that frequency, and the initial conditions select their coefficients. No condition is imposed at the opposite endpoint in this construction.

Subtract this polynomial from the ordinary coefficient $U^E_j(\phi,\theta,0)$. The difference has zero Cauchy data at the first endpoint for the angular ODE. Apart from the lower shifted differences, its source consists of the terms in (HT.11) and the pencil involving positive log coefficients of $U^E$. These are bounded by $C^{j+1}\mathcal E$ on a smaller strip by (HT.12), including the at most two $L$ differentiations and the fixed spatial derivatives. Here the phrase “terms in (HT.11)” refers to the same lower differential operators acting at $L=0$ on the nonconstant part of $U^E_{j-l}$, not to a replacement of $U^E$ by $Z$. The angular initial-value solution with forcing $F$ is
$$
                    \int_0^\phi \frac{\sin(j(\phi-v))}{j}
                                               F(v)\,dv .
$$
Its weighted norm and divided endpoint derivative cost $C/j$ times $\|F\|_2$. The same observation (HT.10) now gives
$$
                  \|U^E_j-V_j^*|_{r=1}\|\le C^{j+1}\mathcal E
                                                               \tag{HT.13}
$$
in the full divided norm, using (HT.12) for the missing nonconstant part. The bounds include both endpoint values (with a fixed polynomial cost if needed) and derivatives. In particular $V_j^*$ has exactly zero trace on $Y=0$ on either side of zero, and only a small error on $X=0$. This polynomial construction avoids any assumption of physical continuation of a log-bearing exterior through the missing sector.

## HT4. The full chamber comparison

In the chamber set
$$
             B_j(\phi,\theta,L)= U^Q_j(\phi,\theta,L)
                              - V_j^*(-X,Y,\theta)|_{r=1}.
$$
The reflected polynomials solve the chamber equation through the given degree by (HT.5). Thus $B_j$ obeys the homogeneous graded recurrence of the form (HT.11) with the chamber operator. Its first side value is zero and its other value is bounded by $C^{j+1}\mathcal E$, independent of $L$, by (HT.13). Lift the latter by a linear function of $\phi$. The resulting source cost at the same grade is bounded by the size of the data times $C(1+j)^2$ and the lifted endpoint derivative is also bounded. These are independent sources from the exterior calculation, so this costs only a change of base.

At even $j$ the ordinary endpoint derivative at $\phi=\pi/2$ can be prescribed from $d_j$. Indeed on the reflected polynomial the angular derivative there is the **negative** of the derivative on the original polynomial. The two physically signed conormal multipliers are opposite, so the physical pressure comparison to the reflected polynomial is exactly the comparison to the exterior polynomial derivative. In using this observation we are comparing the derivative of the polynomial times the analytic multiplier of the zero-trace fields. The polynomial itself can have a small nonzero trace on $X=0$ and is not being used as a genuine zero-side field. The resulting error from replacing the exterior coefficients is controlled by (HT.13). Subtract the lower terms of the multiplier acting on the earlier chamber differences and use (HT.9). Thus the same recursion estimate proves
$$
                             \|B_j\|\le C^{j+1}\mathcal E .
                                                               \tag{HT.14}
$$
Odd grades have no angular kernel and require no reading. Equations (HT.12)–(HT.14) show that **all** coefficients of the pressure difference after multiplying by $Rr$ through field degree $M$, in the divided log norms, are bounded by $C^{j+1}\mathcal E$. In particular a finite projection argument has not silently deleted the powers of the log or the products mixing the angular frequencies.

## HT5. Cost at the actual face

Fix a sufficiently small constant $a>0$. For each real meridian the estimates just proved and (HT.8) give
$$
      \|D\|_{L^2(0<q<a R,\;d\log q)}
                       \le C L_* R^{-p_3} e^{-c_4 J},
                   \qquad D=P_Q-P_E.                           \tag{HT.15}
$$
To see this, at $q=Rr$ the log evaluation costs $(Rr)^{-1/A}$, and division by $Rr$ still leaves the integrable positive power $r^{1-1/A}$ from the first terms. Sum the finite series geometrically. For the remainder sum (HT.8) on dyadic annuli up to $a$, paying another $1/(Rr)$, and take $a$ small so the result is bounded by $C L_* R^{-p_3}e^{-cM}$. The fixed powers in (HT.15) can be absorbed into a smaller exponential rate for large $J R$, since $1/R\le J$ then.

Here are details transferring from this real interval. Let $G(q)$ be either meridian component of $D$ multiplied by $q^{p_4}/(C L_*)$, with constants so that its modulus is at most one on the fixed disk $|q-h|<h$ by (HT.16), increasing $C$ for the difference of the two pressures. On a subset of $[a R/2,a R]$ of relative length at least $1/2$ its modulus is at most $e^{-c_5 J}$ by (HT.15). Take a compact subset still of relative length at least $1/3$. The map $\mu=h/q-1/2$ takes the disk to $\Re\mu>0$. The image of the compact subset has the form $R^{-1}S$ with $S$ in a fixed positive compact interval and length bounded below by a fixed positive constant. Use the positive harmonic function
$$
                  b_S(\mu)=\int_S
                            \log\left|\frac{\mu+t/R}{\mu-t/R}\right|dt
$$
off that slit. It is continuous up to the slit, bounded there uniformly by integrability of the logarithm after scaling, vanishes on the imaginary axis and tends to zero at infinity. The minimum principle for the nonnegative superharmonic function $-\log|G|$ gives
$$
                          -\log|G|\ge c_6 J b_S .
$$
Use bounded truncations and then the limit, or the same slit comparison as in A §5. On the real segment $a R\le q\le h$, the variable $\mu$ is positive and at most each $t/R$ in that integral. Thus $b_S(\mu)\ge c_7 R/q$ by $\log((1+x)/(1-x))\ge2x$ for $0\le x<1$ and the length bound. Hence
$$
               |D(q,\theta)|\le C L_* q^{-p_4}
                                            e^{-c_8 J R/q}
$$
on that whole segment. For $J R$ large this is at most $C L_* e^{-c_9 J R}$. Combined with (HT.15) this proves the collar estimate in $L^2$ and also a uniform smallness estimate on a fixed compact open part of the collar. Use HT1b with the stipulated common margins to reach the rest of the face, starting from the patch in $h/2<q<h$. Throughout, the two sides use their own real fields. For the Robin loss subtract the two true room modes from their respective auxiliary solutions in (1). The differences have the same traces as the auxiliary solutions on $\Sigma$ and their Robin right sides are the two conormal discrepancies up to sign. The imaginary part identity (2) and Cauchy–Schwarz thus give $\Phi\le C\|D\|_2(\sum_j\|\gamma v_j\|_2^2)^{1/2}$ and $\Phi\ge c\sum_j\|\gamma v_j\|_2^2$, with $v_j$ as in (1). This gives the required bound also at $\Phi=0$. This proves (HT.4).

This criterion requires simultaneous control of the low and high readings. For example with $R=c M^{-\sigma}$ and $1/2<\sigma<1$, a sufficient range in (HT.2) is $K/M^\sigma\to\infty$. The proof used no angular resolution proportional to $M$ itself. Conversely the small positive power of angular frequency in HE cannot simply be substituted for this range. The estimate is sufficient only. It does not give a necessary frequency threshold for a matched room.
