# Two Dirichlet faces along a local analytic space curve

HM author proof. This is an alternative to the angular wave method of radius.md. It uses the two characteristic variables and the integration estimates of aperture-goursat.md, and the scaled analytic face extension of aperture-local.md. It allows an open edge arc, so no angular regularity hypothesis is required elsewhere on a closed edge.

## 1. Statement and coordinates

Let a local three-dimensional wedge have two real analytic faces up to a common embedded real analytic space curve. At the point in question the opening into the prescribed side is $\omega$ with
$$
                           0<\omega<2\pi .
$$
We include reentrant openings. The faces are assumed regular up to the arc and have the indicated side convention. At $\omega=\pi$ the same proof applies to two analytic half-faces with a common tangent plane. Suppose a solution $U$ of $(\Delta+k^2)U=0$ is smooth up to the closed local wedge, in the sense of continuous limits of all fixed-order Cartesian derivatives, with zero Dirichlet values on both faces. Then it extends as a real analytic solution through the edge near that point. The result also holds for complex fields. All arguments below are local on smaller compact subarcs.

Choose arclength $y$ near the point $y=0$, tangent $e_0=\gamma'(y)$ and a locally parallel analytic normal frame $e_1,e_2$. This frame is obtained by solving $e_i'=-(\gamma''\cdot e_i)e_0$ from an orthonormal normal pair at zero. Differentiation preserves orthonormality and normality. Set
$$
   X=\gamma(y)+\xi e_1(y)+\eta e_2(y),\qquad
   J=1-\kappa_1(y)\xi-\kappa_2(y)\eta,\quad
   \kappa_i=\gamma''\cdot e_i .
$$
The metric is $d\xi^2+d\eta^2+J^2dy^2$, with $J>0$ on a small tube. For $z=\xi+i\eta,w=\xi-i\eta$ and $Y=\sqrt J\,U$, direct calculation gives
$$
 Y_{zw}=\mathcal L(z,w,y,\partial_y)Y,\qquad
 \mathcal L=-\frac14\left[
        k^2+\frac{\partial_y^2+(\kappa_1^2+\kappa_2^2)/4}{J^2}
       -\frac{2J_y}{J^3}\partial_y+\frac{5J_y^2}{4J^4}
                                   -\frac{J_{yy}}{2J^3}\right].
                                                                    \tag{D1}
$$
Here $\xi=(z+w)/2,\ \eta=(z-w)/(2i)$. Indeed the transverse first derivatives of the original operator have coefficients $J_\xi/J,J_\eta/J$, removed by the multiplication, and $J$ is affine in the transverse variables. The remaining tangential second derivative in divergence form is $J^{-1/2}\partial_y(J^{-1}\partial_y(J^{-1/2}Y))$. Thus $\mathcal L$ is of order at most two solely in $y$, with analytic coefficients bounded on a fixed small bidisk times a complex neighborhood of the arc. These coefficients need not be symmetric in $z,w$.

Choose the initial frame so that at the point in question the faces have limiting polar arguments $0,\omega$ into the chosen wedge. Let $r=(\xi^2+\eta^2)^{1/2}$ in real coordinates and let the lifted argument be $\theta$. In these coordinates the actual faces are $\theta=\theta_j(r,y)$ for $j=0,1$ with
$$
            \theta_0(0,0)=0,\qquad \theta_1(0,0)=\omega .
$$
The angle functions are real analytic in $(r,y)$ down to zero. In fact each regular face in the normal chart can be parametrized at fixed $y$ by its projection onto its transverse tangent ray at the edge. Its signed radius is that parameter times an analytic nonzero factor equal to one at the edge. Analytic inversion and division by radius give the angle functions. In particular the holomorphic face equations in the characteristic variables may be written as
$$
         z=T_0(w,y),\qquad w=T_1(z,y)                                \tag{D2}
$$
respectively, by inverting $r e^{-i\theta_0}$ and $r e^{i\theta_1}$. Their derivatives at the vertex at $y=0$ are $1,e^{-2i\omega}$, respectively, with argument shifts on the angular cover taken as $0,-2\omega$. Both maps vanish at zero, their characteristic derivatives are uniformly bounded and their $y$ derivatives are bounded by a constant times the input modulus. Arbitrarily small errors in the two indicated argument shifts can be obtained uniformly by reducing the complex $y$ neighborhood and the characteristic radii.

## 2. Starting sectors along true rays

We justify the estimates for solving the complex Cauchy problem along a finite set of strictly interior normal rays. These estimates will permit overlapping characteristic sectors all the way to the faces. No separation of modes in $y$ is involved.

### Uniform radial holomorphy

There are constants $c>0,r_*>0$ such that at every real point of the wedge on a fixed smaller subarc with normal radius $r<r_*$ the solution extends to a real ball of radius $c r$ with
$$
                     |U|\le C r,\qquad |\nabla U|\le C.             \tag{D3}
$$
For points near a face this refers to an extension through that face. To justify uniformity, in rescaled annuli of radii between $r/2$ and $2r$ the two faces are uniformly separated by a positive fraction of $r$, after possibly shrinking the arc and decreasing $r_*$. In the normal chart two boundary points with radii in that range cannot approach one another in scaled distance. If they did, their $y$ coordinates would differ by $o(r)$ and their unit transverse directions would converge to the same direction, excluded since the two limiting rays differ and stay uniformly distinct. The normal chart is uniformly bi-Lipschitz on the tube. Thus a sufficiently small fixed multiple of $r$ about a point near a face meets only one smooth analytic boundary patch, away from the edge and the other face.

Lift by $e^{kt}$ to a harmonic function. At a face use orthogonal graph coordinates on a patch of scale $r$. The rescaled graph heights are analytic with uniform bounds on fixed complex boxes, by the compact analytic face neighborhoods and the subtraction of the center height as in aperture-local.md §2. The scaled solution has $H^1$ norm $O(r)$ since $U$ vanishes on the edge and has bounded first derivatives. The value estimate follows also by integrating along small arcs at fixed radius to a zero face. The real analytic continuation proof in aperture-local.md §2 now applies with those scaled data, retaining the $O(r)$ factor in its energy estimates and Taylor bounds. It supplies a fixed positive scaled ball through the face, with this value bound and gradient bound $O(r)$ in scaled coordinates. Interior points separated from the faces use a usual interior ball. Choosing $c$ uniformly smaller in the two cases proves (D3). A ball at a given point only needs to give its local analytic germ.

For a ray of constant argument $\theta_*$ strictly inside the wedge for all sufficiently small $r$ on a contiguous subarc, put
$$
                D(r,y)=Y(r,\theta_*,y),\qquad
                E(r,y)=-\frac{i}{r}Y_\theta(r,\theta_*,y).
$$
Both have smooth limits of all radial derivatives at zero by Cartesian smoothness, since $Y_\theta/r$ is the ordinary transverse derivative along the unit direction perpendicular to the ray. The spherical Poisson calculation of aperture-local.md §3 for the harmonic lift and its Cartesian first derivatives gives a common holomorphic radius at least $c' r$ along the complex ray parameter at each real center $r$. The real bounds (D3) give uniform bounds on a fixed smaller complex disk. The elementary factors from $\sqrt J$ are analytic there. Patching along the positive real axis gives a pointed sector of some half-angle $\beta_0>0$, uniform independently of how close the chosen interior rays are to the faces as long as they are in the real wedge. As in aperture-local.md §3 the bounded complex extension and smooth real jets give uniform complex radial derivative bounds on smaller sectors by the logarithmic rectangle estimate.

### Analyticity along the edge

We need a joint complex neighborhood in $y$ for the radial sector. It is enough to work with finitely many strictly interior rays chosen after the uniform $\beta_0$ is known. Reduce the radius and the real $y$ interval so that each selected ray, and a fixed small angular interval around it, stays inside the wedge. All cuts are away from the ends of the given edge arc.

On the truncated wedge use the actual Dirichlet data at the outer truncation and the two arclength ends. The zero-data form is coercive by the angular Poincaré estimate $\|v\|_2\le C r_*\|\nabla v\|_2$, following by integration between the two boundary angles in the stated metric. Use simultaneous changes
$$
       r'=r e^{b\chi(r,y)},\qquad y'=y+c\chi(r,y),
$$
where $\chi$ is one near the target arc and zero near the artificial faces. To preserve the physical angular faces use also
$$
 \theta'=\theta+\sum_{j=0}^1
             \chi_j(\theta)\left[\theta_j(r',y')-\theta_j(r,y)\right].
$$
The smooth angular cutoffs are one near their own faces, zero near the other, and zero on the selected ray intervals. They can be fixed since the selected rays have positive margins. They and $\chi$ are evaluated at the original coordinates. For small real $b,c$ the changes are bi-Lipschitz and preserve the wedge. In detail the map in $(r,y)$ is a small diffeomorphism of its rectangle and the angular map is strictly increasing taking both endpoints to the required endpoints. In the polar differential frame $(dr,r\,d\theta,dy)$ the matrices and their inverses are bounded at the edge scale. Equivalently the radius and arclength map has bounded derivatives and bounded inverse derivatives, and the angular changes have bounded derivatives with their physical angular displacement multiplied by the radius. On the local sector the straight-line distance of two points in a transverse plane is comparable to radial distance plus the smaller radius times their angular difference, with a comparison depending on an upper opening strictly below $2\pi$. These bounds persist for nearby arclengths by the smooth chart and by keeping all angle intervals inside a single slightly larger interval of width less than $2\pi$.

The pulled-back energy coefficients are analytic in $b,c$ in the bounded form norm. Indeed the same polar differential frame gives matrices with the bounded analytic ratio $r'/r$ and the analytic chart coefficients evaluated at the displayed arguments. Volume weights transform by the corresponding bounded analytic factors, and all cutoff derivatives involving changes of $y$ with $r$ vanish near $r=0$. The holomorphic dependence uses the extensions of the ordinary real Jacobian formulas. As in aperture-local.md §4, lifting by the given solution and operator inversion give an analytic energy family. For real parameters it is the actual shifted field.

Put $t=\log r$. On the inner angular intervals about the chosen rays, the shifts reduce to ordinary translations in $t,y$. Hence for every multi-index $\lambda$ in these two variables the derivatives
$$
                 D^\lambda U,\qquad D^\lambda U_\theta
$$
have norms at most $C^{|\lambda|+1}|\lambda|!$ in $L^2(dt\,d\theta\,dy)$ on a smaller inner sector. In fact the angular gradient bound follows immediately from the energy estimate in the polar metric. The unweighted mass follows by the angular Poincaré inequality on the whole sector for the parameter derivatives, whose traces vanish at both angular endpoints. Restrict only afterwards to the region of pure translations. The same bounds for $Y$ follow by analytic multiplication. By (D1),
$$
                     Y_{\theta\theta}=4e^{2t}\mathcal L Y-Y_{tt}.
$$
Thus the same type of factorial bounds hold for the $y$ derivatives of $Y_{\theta\theta}$ by the product rule, taking slightly larger exponential constants. One-dimensional trace on the fixed angular interval now gives $L^2(dt\,dy)$ bounds of that type for $D(r,y)$ and $rE(r,y)$.

The local angular extension argument in aperture-local.md §4 applies to $D$ and $rE$ on the smaller subarc. To be explicit, use the auxiliary coordinate $y=\rho\cos\varphi$ with small $\rho>0$. The tangential factorial estimates imply a bounded holomorphic extension to a $\varphi$ strip with values in $L^2(dr)$, by Sobolev in $y$ and Taylor expansion there, using $dr=r\,dt$. Therefore the Fourier coefficients of $D$ and $rE$ in $\varphi$ have exponentially small $L^2(dr)$ norms. The same is true for $E$. Indeed its coefficients are uniformly bounded for real $r$ by (D3). Split the squared integral at $r=e^{-a|m|}$ for angular order $m$ with sufficiently small $a>0$. The smaller-radius interval contributes $O(e^{-a|m|})$ and the larger interval loses at most $e^{2a|m|}$ against the squared integral of the coefficient of $rE$. Finitely many low orders are harmless.

Using the radial bounds already proved, logarithmic rectangles and finite differences as in aperture-goursat.md §4 give the desired joint sectorial estimates for $D,E$, including common full Taylor asymptotics. Invert $\varphi$ near $\pi/2$ to recover a complex neighborhood of $y=0$. All angular losses in the **radial sector** can be fixed as fractions of the original $\beta_0$. The exponential decay rate in the auxiliary Fourier order can depend on the chosen strictly interior rays and the real subarc. Thus there is a fixed positive usable radial sector half-angle $\beta$ smaller than $\beta_0$, chosen also less than $\pi/4$, for any finite set of such rays after shrinking the $y$ neighborhood and the radial upper bound.

## 3. Two independent characteristic germs

For each selected ray $\theta_*$ set $z=e^{i\theta_*}v$, $w=e^{-i\theta_*}u$ and denote the unknown by $P(v,u,y)$. On the diagonal $v=u=r$ the required value is $D$ and the derivative $P_v-P_u$ is $E$. Let $\mathcal L_*$ have the coefficients (D1) in these variables. Solve
$$
 P(v,u)=\tfrac12(D(v)+D(u))+\tfrac12\int_u^v E(b)\,db
        -\int_u^v\int_u^b\mathcal L_*(b,c)P(b,c)\,dc\,db .         \tag{D4}
$$
Differentiating shows $P_{vu}=\mathcal L_*P$ and the two correct diagonal data. This formula does not require symmetry of the coefficients. The straight segment triangular integration contributes $|v-u|^{2n}/(2n)!$ after $n$ substitutions, by integrating powers of the difference of the two inner arguments over the ordered triangle as in (A6). The same Cauchy cost $[C(n/b_*)^2]^n$ on an allowed $y$-radius loss $b_*$ proves convergence at small radii. The proof of full Taylor asymptotics is identical to (A6). On a neighborhood of the physical ray the constructed solution agrees with the actual $Y$ by analytic Cauchy uniqueness, since the ray surface is regular away from the edge and both transverse Cauchy traces agree there.

Choose finitely many strictly interior rays with gaps less than $\beta/2$, the first and last within $\beta/4$ of the two endpoint directions $0,\omega$. Shrink the arc and radii for all the estimates above. The characteristic products on adjacent rays overlap near real interior points strictly between them. In fact one can move from each chosen ray through those intervening physical angles within its complex neighborhood, using ordinary interior continuation and taking $r$ small. Hence the constructed functions agree on the overlapping product sectors by the holomorphic identity theorem in the three Cartesian chart variables and continuation. At their respective axes define
$$
                      a(z,y)=Y(z,0,y),\qquad b(w,y)=Y(0,w,y).
$$
They have zero value at the vertex because the physical field vanishes there. The overlapping sectors give, for some small $\delta>0$, data $a$ on arguments $(-\delta,\omega+\delta)$ and $b$ on $(-\omega-\delta,\delta)$ on the logarithmic cover. We can and do choose $\delta$ so small that each of these intervals has width less than $2\pi$. The Taylor asymptotics of each germ agree on every overlap. Reconstruct by
$$
 Y(z,w)=a(z)+b(w)+\int_0^z\int_0^w
                  \mathcal L(v,t)Y(v,t)\,dt\,dv .                  \tag{D5}
$$
This is exactly the nonsymmetric version of (A7), with the same convergence and uniqueness estimates. It agrees with the preceding local solutions by integration of their equations and therefore with the original physical solution throughout the wedge by continuation. At the two faces (D2) it vanishes on the lifted germs near the physical labels $(0,0)$ and $(\omega,-\omega)$. This follows first on the actual real faces by continuity, then by holomorphic uniqueness in the complex face parameter and $y$.

## 4. Passing along the angular cover

The graph transfer (A11)–(A15) requires only that the characteristic datum on the **source** interval be known and that the face have zero data on the overlap where the target datum is already available. It does not require the two characteristic data to be the same. For example using the first face, the equation
$$
       P(z,w)=a(z)-a(T_0(w,y))
            +\int_{T_0(w,y)}^z\int_0^w
                           \mathcal L(v,t)P(v,t)\,dt\,dv            \tag{D6}
$$
gives the continued $b(w)=P(0,w)$. The second face uses the interchanged equation with $w=T_1(z,y)$ to continue $a$ from $b$. At each step the two input sectors of the transfer are narrow enough to be convex, and the graph maps the target sector into the source sector. Thus both integrations give the factorial estimates of (A12)–(A14). In particular potential derivatives of the endpoint due to its $y$ dependence are handled by those very estimates. All that is required in place of a fixed vertex derivative is a uniformly controlled argument error and the derivative bounds of (A9), available after shrinking here. The transfer preserves the full Taylor asymptotics by (A15) on an open overlap.

For completeness the following choice of labels maintains all the required face identities, including at a reentrant opening. Choose $0<\epsilon<\min(\omega,\delta,\pi)/20$. Shrink the $y$ neighborhood and radii so that each argument error in (D2) is less than $\epsilon/2$. Start with the two upper endpoints $A=\omega+\delta,\ B=\delta$ of the intervals for $a,b$, respectively. At each completed step maintain $A-B=\omega$ and keep the same lower endpoints. Perform the following two transfers.

1. For the first face extend $b$ through the target interval $(B-2\epsilon,B+\epsilon)$ from $a$ on $(B-3\epsilon,B+2\epsilon)$. The source lies inside the known interval for $a$. On the overlap with the known $b$, the first zero identity holds by continuation of the initial face germ from the physical label zero along increasing argument of $w$. Indeed all intermediate $w$ and their $T_0$ images are inside the known intervals. One can take a smaller common radius for this path. Thus (D6) agrees with the known $b$ on the overlap and extends its upper endpoint to $B+\epsilon$.
2. For the second face extend $a$ through $(A-2\epsilon,A+\epsilon)$ from $b$ on $(A-2\omega-3\epsilon,A-2\omega+2\epsilon)$. This source lies inside the known interval for $b$, since $A=B+\omega$. The second zero identity on the overlap follows similarly from the face germ at $\omega$ along increasing argument of $z$. The lifted $w$ images are near the label $\arg z-2\omega$, staying strictly inside the available interval. The new upper endpoint of $a$ is $A+\epsilon$.

At each stage (D5) on the enlarged intervals agrees with all earlier data by uniqueness, since its radial integrations use just the individual ray labels. Holomorphy on these intervals makes the continuation of a zero identity along the indicated path legitimate. The checks of inclusions leave a strict angular margin for small complex $y$, and the radial bounds can be decreased finitely often. Iterate until $B>2\pi+\delta$. The total loss of the complex $y$ neighborhood can be chosen less than half its initial radius, since only finitely many transfers are involved. Reserve any smaller positive radial upper bound needed by their estimates.

Now the two data on the original real wedge, and their lifts with both arguments increased by $2\pi$, are within the available intervals. Both face identities continue to those lifts by the same paths along the two faces. More explicitly, on the first face the lifted $w$ runs from its original argument near zero to that argument plus $2\pi$, with its image near the same labels. On the second face $z$ runs from the physical argument near $\omega$ to that argument plus $2\pi$, with the $T_1$ image near its argument minus $2\omega$. Shrink the real arc, the complex $y$ neighborhood and the radial size to retain endpoint margins. The independent characteristic continuations together therefore give zero Dirichlet values on **both** faces after the common radial turn.

## 5. Equality of the two sheets

Each continued datum has the same Taylor coefficients as on its original interval by the overlapping steps. Subtraction in (D5) shows that the two full fields differ by a function vanishing to every order in the common real radius on the wedge. The same holds for every fixed derivative by angular strip margin and Cauchy circles in $z,w$ of radii a small constant times the real radius. After multiplication by $1/\sqrt J$, this difference is a Helmholtz solution with zero values on both faces and it extends smoothly to the edge with zero jets.

The Kelvin and frequency argument of aperture-goursat.md §3 applies directly after harmonic lift. The only required geometric facts there are $|X\cdot\nu|\le C|X|^2$ on both faces in coordinates centered at the edge point, and the existence of a fixed vector with strictly positive scalar products with both outward normals. The latter holds whenever the normals are not opposite, since their sum has positive product with each. The two limiting normals are not opposite for $0<\omega<2\pi$, including the case where they agree. This computation uses the outward normals along the open faces, so a reentrant domain never has to lie on the same side of the analytic extensions of both faces. The local wedge is Lipschitz and transverse smoothness of the flat solution justifies the integration at the edge. Hence the difference vanishes near the edge.

Holomorphic uniqueness in the physical chart, followed by (D5) on the overlap of the products, now gives agreement of the two branches for the individual data at their axes. Indeed the constant at the vertex is zero for both. Each datum is holomorphic on a lifted interval containing one full turn plus an overlap, and the identity with its $2\pi$ shift on that overlap extends throughout the intersection by analyticity. It descends to a bounded single-valued holomorphic function of its ordinary complex variable on a punctured disk, jointly with $y$ on a common complex neighborhood. Both singularities are removable by the Cauchy formula. Reconstruction by (D5) then gives an analytic solution in a full coordinate neighborhood. The analytic normal frame chart and $J$ recover the required real analytic extension. This completes the proof.

This result concerns a smooth solution on a genuine Dirichlet wedge. A generic weak chamber mode may carry non-smooth edge powers. In the HM application the two faces and this smoothness have to come from the actual continued field, as in the local mixed argument and the physical regularity test in lip.md.
