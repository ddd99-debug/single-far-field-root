# An exact incoming atom in the graph primitive with one unresolved radial term

HM author theorem. This is a nonlinear, all-orders statement for the **auxiliary** test (O4). In particular the fields constructed here have a certified failure of physical smoothness at the visible rim.

## 1. Result and limitation

There is a fixed real $k$ as close as desired to, and above, the second positive zero of $J_0$, and there are real smooth nonrotational graph openings in finite legal $J$-even mirror housings for which the actual primitive image at $k$ contains
$$
                 e^{ikz}+c\,J_0(k\varrho)                          \tag{C15}
$$
for each sufficiently large finite $|c|$ (the graph depends on $c$). The graph is near one fixed radial graph, has the same circular orthogonal rim jets, and includes the entire positive closing wall over the hidden aperture. The extra measure is exactly $c$ times the uniform probability measure on the horizontal great circle. The designated atom has coefficient **one**, with no other point masses. The construction solves the full mixed problem with derivative in the outgoing oblique kernel. The required $c=0$ is excluded in this neighborhood, uniformly in the remaining housing. Also the mixed total of (C15) cannot extend smoothly to the true wall at the rim. Neither the first edge condition for this illumination nor the auxiliary pole produces the other zero cap.

In fact in place of $\epsilon e^{ikz}$ in (C1) one may use a sufficiently small entire horizontal incident field in the translated norms below for the mixed equation. The $J$ conclusion uses even incident fields. We give the proof for the single-atom perturbation.

## 2. Choosing the seed and the fixed parameters

Use the real-frequency radial step crossing of guide-pole.md, with the threshold coupling of hm95-disk.md or mirror-hm95.md. Apply rooms-oblique-step.md to radial turns with exact parabolic collars. Concretely take the lower disk formulas of guide-smooth.md, setting the angular terms to zero and using a radial bump $h$ with $h_{12}\ne0$. This satisfies (39). At each fixed large finite length the limiting winding on sufficiently small real rectangles is nonzero, hence so is the winding for all sufficiently thin turns. Choose the rectangles and turns so $k>\rho_2$, with $5.5<k<5.6$. The radial nonzero kernel has a nonzero radial planar Helmholtz primitive by oblique.md §3, necessarily a nonzero multiple of $J_0(k\varrho)$ by regularity at the center and the radial ODE. The corresponding mixed total has first coefficient zero by the derivative energy test.

Now apply hm95-radial.md, using only real radial graph adjustments in a compact subannulus of the negative wall away from both crossing circles. Keep $k$ fixed and maintain $A=0$, obtaining (C5) while keeping a thinner exactly parabolic collar. The full kernel can be kept one-dimensional by the full-space conclusion of guide-plane.md and the convergence of primitive spaces in §6a of rooms-oblique-step.md, followed by openness of the invertible complementary block for the fixed smooth member. The graph $f_*$ is fixed from now on. All housing margins at this finite member are strict off the two rims. Use the controls of guide-control.md on the outer collar within the negative wall. We may make that collar as thin as needed **before** choosing the controls. Signs and graph derivatives are unchanged at the two circles. These choices are made before imposing the sufficiently small upper bound on the perturbation. We assert no uniform continuation radius as the sleeve length grows.

## 3. Exact iteration

Write $P_\epsilon=J_0(k\varrho)+\epsilon e^{ikz}$ with $\epsilon\ne0$ complex. The unknown is a real height. We solve $\mathfrak A(f,P_\epsilon)=0$ in the notation of guide-control.md. We may start at $f_0=f_*+|\epsilon|^2 h_{\rm pass}$ where $h_{\rm pass}$ is any fixed real smooth $J$-even function flat at the rims, whose rotations are holomorphic with bounded $C^{100}$ norm in $|\Im\ell|\le2$. This small extra term will ensure there is no rotational patch. The incidence perturbation is bounded by $C|\epsilon|$ in the required translated norms on the fixed truncation, by its explicit entire formula.

Use widths $\sigma_0=1$,
$$
 \ell_j=(j+10)^{-2},\qquad \sigma_{j+1}=\sigma_j-2\ell_j,\qquad
 N_j=\lceil N_0(3/2)^j\rceil .
$$
The limiting width is positive. The data norm $|\cdot|_\sigma$ is the shifted $L^2$ norm of both real components as in guide-control.md. The graph norm $[\cdot]_\sigma$ there uses $C^{100}$. For a pair of real analytic periodic functions and $0<b<\sigma$, the elementary Fourier bounds are
$$
 \begin{split}
   |(1-P_N)y|_{\sigma-b}&\le 2 e^{-Nb}|y|_\sigma,\\
   \sup_{|\tau|\le\sigma-b}\|S_\tau y\|_{C^2}&\le C b^{-3}|y|_\sigma
                                      \quad(0<b<1).
 \end{split}                                                       \tag{C16}
$$
Indeed split into positive and negative frequencies, use the corresponding boundary shift, then Cauchy–Schwarz against $(1+|m|)^2e^{-b|m|}$ for the second estimate. The same statements hold with the harmless fixed component change of (C10).

Maintain all translated data in a sufficiently small fixed ball on $|\Im\ell|\le\sigma_j$. In this ball (C10) holds and the analytic mixed map has uniformly bounded first and second derivatives into $L^2$ for each translate by guide-primal.md. Use a closed smaller ball leaving room for segments of updates. Let $r_j=|\mathfrak A(f_j,P_\epsilon)|_{\sigma_j}$ and impose
$$
                       r_j\le e^{-N_j\ell_j}.                     \tag{C17}
$$
Choose $N_0$ large first and then $|\epsilon|$ sufficiently small that the initial data and residual satisfy these conditions, by (C5) and continuity.

On the strip of width $\sigma_j-\ell_j$ use (C16) to bound $a_0$ in (C10) by $C\ell_j^{-3} r_j$. Consequently (C9) with $N=N_j$ has inverse bounded by two there for sufficiently large $N_0$. Put
$$
   H_j=-\mathscr R (P_{N_j} D_f\mathfrak A(f_j,P_\epsilon)
                   \mathscr R P_{N_j})^{-1}P_{N_j}\mathfrak A(f_j,P_\epsilon),
       \qquad f_{j+1}=f_j+H_j .
$$
This is a real $J$-even graph change. Its $C^{100}$ size on this intermediate strip is at most $C(1+N_j)^{104}r_j$ by (C14). In particular its sum fits the reserved small ball by increasing $N_0$. The linear residual $y_j=\mathfrak A(f_j,P_\epsilon)+D_f\mathfrak A[H_j]$ has zero Fourier coefficients through $N_j$ and intermediate norm at most $C(1+N_j)^{104}r_j$. The tail estimate in (C16), followed by the quadratic Taylor estimate at each shift, gives
$$
       r_{j+1}\le C(1+N_j)^{208}
             \left(e^{-N_j\ell_j}r_j+r_j^2\right)
           \le 2C(1+N_j)^{208}e^{-2N_j\ell_j}.                    \tag{C18}
$$
This is at most $e^{-N_{j+1}\ell_{j+1}}$ simultaneously for all $j$ if $N_0$ is large. Indeed $N_{j+1}\ell_{j+1}\le1.6 N_j\ell_j$ and $\inf_j N_j\ell_j/\log(2+N_j)$ tends to infinity with $N_0$. This proves the induction. The same estimates prove summability of the displacements at **every** fixed differentiability order by the last observation of (C14).

Thus $f_j\to f_\epsilon$ smoothly, the change from $f_*$ is flat at both rims, and $\mathfrak A(f_\epsilon,P_\epsilon)=0$ by continuity. The solution stays arbitrarily close in the needed finite norm to the radial one by choosing $N_0$ and then $|\epsilon|$ as above. The limiting graph may be taken to converge to $f_*$ as $\epsilon\to0$ even with one fixed choice of $N_0$: each fixed finite update tends to zero by induction and the bounds give a summable majorant at every order. This proves convergence without changing the geometry separately for each accuracy.

## 4. The actual primitive and the first failed physical tests

The mixed total has energy derivative by (C3). Since $P_\epsilon$ is independent of $x$, that derivative is outgoing. It has zero trace on the exterior plane. Condition (O1) applied to the zero graph trace gives the oblique condition on open graph patches, and the weak identity holds through the edge by the logarithmic cutoffs of oblique-edge.md §1. The volume equation and all boundary data are those of the same mixed solution. Its derivative cannot vanish identically: otherwise the scattered term is constant along negative half-lines, hence zero by decay, which would force $P_\epsilon$ to vanish on the disk. The primitive of that derivative with outgoing lower end is precisely the scattered term, so its image under $\mathcal B$ is $P_\epsilon$. Dividing by the nonzero complex number $\epsilon$ gives (C15) with $c=1/\epsilon$, with no approximation of the angular spectrum.

The kernel remains a complex line because one invertible complementary block at the radial seed stays invertible and there is a nonzero kernel vector by construction. In particular the pure plane is absent: its nonradial component is nonzero while the extra uniform measure gives the nonzero radial function $c J_0(k\varrho)$. The relative distance of the plane from the primitive line tends to $\sqrt{1-\|J_0(k\varrho)\|_{L^2(D)}^2/\pi}>0$ as $\epsilon\to0$, using the angular average projection. This is a statement at the new fixed $k$ rather than at the transverse threshold. No other completion can change that restriction. Moreover the nonzero coefficient $D_*$ in (C5) persists uniformly around the circle for the unrescaled mixed total, hence also remains nonzero on division by $\epsilon$. The last paragraph of guide-primal.md excludes smooth extension through the true rim even for this mixed input. There is no inference of a second physical zero face, much less of equality of the complete far fields.

## 5. Breaking rotation on the actual solids

Use the two circles of guide-smooth.md with radii $a$ and 1. For $w=\varrho^2$ write
$$
       L(w)=\exp\{-1/(w-a^2)^2-1/(w-1)^2\}
$$
extended by zero at these two radii. Take $h_{\rm pass}=L(w)e^z$ in the unit disk, zero across the outer rim. It meets the rotation-strip requirement and is flat at both rims. Positivity, signs and room decomposition are unchanged for small perturbations by the simple radial derivatives at the rims and the strict margins elsewhere.

At any fixed radius $0<\varrho<1$ other than the inner rim, the controlled part of the final height, and its first derivatives, contain only finitely many angular Fourier modes. Indeed (C8) is supported where $1<M t<2$, which permits only finitely many $M$ on a compact interval away from zero in $t$. The finitely many low profiles cause no difficulty. Thus on each such circle the graph function is a trigonometric polynomial plus $|\epsilon|^2 L(w)e^z$. This latter term rules out any local infinitesimal rigid symmetry on the lower sheet.

Write the rigid field as $B+\omega\times(x,y,z)$. Its tangency identity on $x=f$ is
$$
    B_x+\omega_y z-\omega_z y
      -(B_y+\omega_z f-\omega_x z)f_y
      -(B_z+\omega_x y-\omega_y f)f_z=0 .
$$
An open patch gives the identity on angular intervals over a radial interval. At each such radius the functions $1,e^z,e^{2z}$ are independent over the Laurent polynomials of $e^{i\ell}$. Indeed put $z=\varrho(\zeta+\zeta^{-1})/2$ and continue to $\zeta\in\mathbb C^*$, then let positive $\zeta\to+\infty$ and separate the largest exponential. Thus the $e^{2z}$ coefficient gives
$$
        -2\omega_z y L'(w)+\omega_y(2z L'(w)+L(w))=0.
$$
Choose a radius with $L'\ne0$. Varying the angle gives $\omega_z=\omega_y=0$. The $e^z$ coefficient now requires
$$
       2L'(w)(B_y y+B_z z)+L(w)(B_z+\omega_x y)=0 .
$$
It follows that $B_z=0$ and $2L'(w)B_y+\omega_x L(w)=0$ on an interval. As $L'/L$ is nonconstant on each such interval, both coefficients vanish. So does $B_x$.

Outside the disk use the upper and terminal lower faces and interpolation of guide-smooth.md. On $1<\varrho<5/4$ use its outer model $F_o$ with the angular flat factor, which has the same jets through the rim. The symmetry check there and the fold diffeomorphism apply without change. This proves smooth legitimacy, the single hidden chamber with positive disk, the material overlap and distinct mirror body claims in §1. The figures for their sizes in guide-smooth.md follow by the same fiber integrals with the actual new $f$ and arbitrarily small changes at the fixed member. Rescale to any desired real wavenumber by the positive length factor in guide-smooth.md. Such scaling changes neither $c$ nor the relative primitive gap.
