# A calibrated mirror with two full resonances and two aperture derivatives

HM author theorem. This uses critical.md and ports.md, with no radial graph assumption on the full obstacle. It also tests the possibility of taking a zero aperture derivative by choosing the correct linear combination in a degenerate eigenspace.

## 1. Result

At $k=1$, for $p=e^{iz}$, one can choose a single legal smooth $J$-symmetric pair with the complete topology of the prompt and positive apertures, volumes and separations of the two rims. On this pair the following statements hold simultaneously.

* The Dirichlet eigenspace at one of **each** of $Q$ and $H$ has real dimension exactly two in the full space. Both doublets are $J$ even and the $H$ doublet is $M$ even. Both are isolated from all other eigenvalues. In particular the physical upper chamber admits a two-dimensional real space of Neumann returns at the aperture.
* The actual equation $C_+C_-a=a$ has a two-dimensional complex kernel coming from the complete $Q$ doublet. On this kernel the aperture derivative $h_I$ is injective as a function of $a$. The two independent real modes can therefore give genuinely different reflected branches in $H$, in both phases, with a positive lower singular value of the derivative map at fixed normalization. These are exact chamber states. In particular the independent $H$ doublet cannot just be substituted for their restrictions.
* A real scalar Helmholtz field satisfies the mixed conditions on the complete circular outer collar, including the two local walls. Yet $Ta=\beta$ has **no** solution with any finite $L^2$ budget because the collar admits only one independent real phase. Here $\beta$ is for the actual chosen filled envelope. Both real projections of that pressure must be accounted for, as in critical.md. Thus no genuine matching pair or full hidden fields of such a match are asserted. The actual visible real test (8) cannot vanish for any constant phase.
* The two prescribed spectral equalities and the strict inequalities can be kept exact under the construction below. In fact the complete materials have no open rotational patch.

## 2. The two spectra in the limit

Use coordinates $y=r\sin\phi,z=r\cos\phi$. Let $\alpha,\beta_1$ be the first positive zeros of $J_0,J_1$, respectively, and put
$$
   a^2=(9\beta_1^2-\alpha^2)/8,\qquad
   T=\pi(1-\beta_1^2/a^2)^{-1/2},\qquad h=T/2,\quad g_0=3T/2 .
$$
The comparison domains on the disk $r<a$ have $-h<x<h$ and $-g_0<x<h$. They have lengths $T,2T$. All that is needed about the transverse levels below one is
$$
  \alpha<\beta_1<a<j_{2,1},j_{0,2},j_{1,2}.
$$
Here are elementary checks. The series
$J_m(t)=(t/2)^m\sum_{j\ge0}(-t^2/4)^j/(j!(m+j)!)$
gives $J_2>0$ on $(0,4]$ by retaining through $j=3$ as a lower bound (the cubic is positive and decreasing for $t^2/4\in[0,4]$). Thus $J_1/t$ decreases there. Direct alternating brackets through indices 10 and 11 give opposite signs in that order at the two endpoints of $(3.83,3.84)$ for $J_1$ and $(2.40,2.41)$ for $J_0$ (positive on the left). Also $J_0(4)<0$. Since $J_0'=-J_1$, this counts their zeros through four. The bounds give $a<4$. Higher angular orders have higher first radial levels by the radial energy quotient. Separation into cylinder eigenfunctions now shows that both clusters at one are isolated triples, with transverse factors
$$
 R_0=J_0(\alpha r/a),\quad
 R_1=J_1(\beta_1 r/a)\cos\phi,\quad
 R_2=J_1(\beta_1 r/a)\sin\phi .
$$
The axial sine indices from either end are $(3,1,1)$ and $(6,2,2)$ respectively. The first two factors are even under $J$, the last odd. All three first-cylinder modes are $M$ even. The middle plane of the shorter cylinder lies in the interior of both, and all three long-cylinder modes have zero derivative there.

## 3. Exactly tuning the cylinders and breaking the zero derivative

Allow four real $J$-even smooth displacements supported in a fixed annulus strictly inside the disk, acting on the upper graph $f=h$ with scale parameters $s$, and four more on $g=g_0$ with parameters $t$. The former move both ends of the short cylinder with equal outward sign. Only its top end moves in the long cylinder. The latter move only the bottom end of the long cylinder. Also allow an independent control $w$ on $g$ with profile $\psi(r)\cos(4\phi)$, $\psi\ge0$ smooth and nonzero supported on the same annulus. Use profiles analytic in its open interior, flat at the two endpoints. In particular one can take the four profiles for either end to be a common positive bump of that kind times
$$
                       R_0^2,\ R_0R_1,\ R_1^2,\ R_2^2 .
$$
These four products are independent on the annulus. Comparing the orders one and two in angle, then the two radial squares (extend to the center), proves this.

On each perturbed domain reduce the isolated cluster by the spectral projection onto it, with real frames orthonormalized from the original modes and respecting $J$, and subtract the identity matrix. The four entries are the three even symmetric entries and the odd scalar. These maps are real analytic in the small parameters. Indeed a smooth change in disjoint end collars fixing the central slice pulls mass and energy to analytic forms on a fixed $H^1_0$ space. The resolvent on a small enclosing contour is analytic by the local norm series. Integrate there and use the positive matrix square root to normalize. The first variation at the unit triple is minus the integral of the outward displacement times each product of normal derivatives. This follows by differentiating the equations and the zero traces, then testing against the original modes.
In this calculation the derivative of the moving basis vectors in the original eigenspace cancels, and displacements stay away from all cylinder edges. Therefore each diagonal four by four derivative block is an invertible weighted Gram matrix up to nonzero row scalings. The full derivative in $s,t$ is triangular with these blocks.

Solve first for the eight zero entries with small $w$. The implicit $s,t$ have zero derivative at $w=0$ by angular orthogonality. At that point the derivative of each moving long-cylinder eigenfunction satisfies the homogeneous Helmholtz equation with bottom data a nonzero multiple of $\psi\cos(4\phi)R_j$ and zero data elsewhere. A change of frame adds original modes with zero central derivative and is irrelevant. For $j=0,1$ respectively these give independent nonzero central derivatives, in order four and orders three and five. Indeed after expansion in transverse disk modes of level $\mu>1$ the transfer multiplier for bottom data at $x=-g_0$ to derivative at zero is
$$
     -\sqrt{\mu-1}\,\cosh(\sqrt{\mu-1}\,h)/
                               \sinh(\sqrt{\mu-1}\,2T).
$$
None vanish and each indicated angular profile is nonzero. Consequently on any fixed central subdisk the two derivatives are independent for sufficiently small nonzero $w$ by analyticity in space and differentiability there. Fix such a $w$. Solve for the two odd entries to equal a sufficiently small positive $\gamma$ and all even entries still zero. The strict rank and the invertible parameter derivative persist. Both even clusters remain isolated and the short-cylinder pair remains $M$ even by continuity of the reflection representation, since the short domain stays symmetric. This finishes the tuning at the auxiliary cylinders. Their vertical sides will not be used as physical walls.

## 4. Finite smooth materials

Take a small positive $\delta$ and put $b=a+\delta,\ a_i=a-2\delta$. Use interval bodies $f<x<g$ on $r<b$. Away from the rim regions use the perturbed cylinder end functions of §3 with the additional term $\delta y^2 z$ on each. Here $g$ denotes the **positive** coordinate of the back face. Keep the same eight adjustable controls in their fixed annulus and the chosen $w$.

Use the following local profiles, ordered radially for $f$:
1. The central profile just specified.
2. The profile $(a_i^2-r^2)(1+\delta z)/(2a_i)$ at $r=a_i$.
3. The wall from critical.md §5 centered at $r=a$, expressed as $x=f(u)$ by the implicit coordinate change ($dr/d\upsilon=c$ at the circle).
4. The lower sign of $x=h/2+\delta y^2z\pm\sqrt{b-r}$ near $b$.

Keep profiles 2 and 3 for $|r-a_i|<\delta/8$ and $|r-a|<\delta/8$ respectively, the last for $r>b-\delta/8$, the first up to $a_i-\delta$. Interpolate consecutive profiles in the intervening open intervals by the standard increasing flat cutoff $e^{-1/t}/(e^{-1/t}+e^{-1/(1-t)})$ of the affinely rescaled radius. For $g$ keep its central profile to $a+\delta/4$ and interpolate to the upper sign of profile 4 by $b-\delta/8$. Where the two fold interpolations overlap, the central $g$ and the upper fold value both exceed each of the two lower profiles. Thus $g>|f|$ throughout the open disk, and $f$ changes sign only at $a_i,a$, being negative in between. All assertions follow for sufficiently small $\delta$ from the signs and strict clearances in the central region and the displayed profiles. At the fold $r=b-(x-h/2-\delta y^2 z)^2$ is a smooth surface with nonzero radial derivative of the defining function.

As in geometry.md the midpoint and half-width divided by $\sqrt{b^2-r^2}$ (the division applies only to the half-width) give a smooth fiber affine image of the ball, extending across the fold and to an ambient diffeomorphism by positive continuation. This gives all own material and fluid requirements. The mirror common fluid has exactly the outer component and $H=\{r<a_i,\ |x|< f\}$ by the fiber sign and the escape path outside the fold. The disk $I$ has radius $a_i$. In the inner disk $Q$ runs from $-g$ to $f$, in the annulus $a_i<r<a$ from $-g$ to $f$, and in the outer ring $a<r<b$ from $-g$ to $-f$. Its interior continues at the transition radii as in ports.md. The two intersection circles, the hidden volume and the two distinct material volumes have positive size. In particular a fixed interior cylinder around the origin stays in $H$, and a cylinder over a smaller disk with $h$ plus a fixed margin below $x<g_0$ minus that margin stays in $A$ outside $B$. The new circle at $a_i$ has nonzero transverse slope; all interfaces are Lipschitz, with the same normal conventions.

To exclude a rotation patch, the two central polynomials and the inner-rim polynomial have none. For a graph polynomial with leading cubic $P=y^2z$ or $(y^2+z^2)z$ up to scalar, the degree five term of the tangency equation of an affine skew field kills the rotations mixing $x$ with the other variables, since no nonzero constant directional derivative of $P$ is zero. Degree three kills the remaining rotation, and then all translations vanish. The fold also admits no such field. Tangency on the equator requires
$$
       b_1 y+b_2 z+(h/2+\delta y^2 z)(d_1 y+d_2 z)=0
                  \quad(r=b)
$$
for the two translations and mixed rotations. Opposite points and then the open arcs with $yz\ne0$ kill all four.
Tangency off the equator would then require an $x$ translation to equal a constant times the angular derivative of $\delta y^2z$, impossible for a nonzero remaining field. The critical profile was checked in critical.md. On an analytic transition annulus tangency would propagate to all jets at its endpoint in the adjacent analytic profile, hence to that profile. The same argument treats the compact control annulus. These open pieces form a dense set of the wall.

## 5. Persistence of both complete cluster equations

We include spectral convergence details because the thin annular part does not have common graph slope bounds. At fixed control parameters the inner portions of both chambers exhaust all compact subsets of the corresponding comparison domains. The only added regions beyond any fixed neighborhood of the closures have volume tending to zero (the graph perturbations on the core are uniform, and near the rim the entire changing collar has footprint area $O(\delta)$ and bounded height). The same assertions hold for parameters converging to a fixed value. Extend the Dirichlet functions by zero into a fixed ball. Bounded $H^1$ sequences have subsequences converging weakly there and strongly in $L^2$, with limit zero off the comparison closure by absolute continuity and the volume bound. The limit restricts to $H^1_0$ by the Lipschitz property of the limiting capped cylinder. Smooth compact tests give recovery, also with parity by averaging. This proves spectral convergence by min-max with multiplicities. In particular no additional mode can enter in an isolating interval around one. Norm convergence of the finite real cluster projections in $L^2$ follows by compactness and orthogonality, and strong $H^1$ convergence of frames at fixed parameters follows by convergence of the eigenfunction energies.

For clarity about the eight exact equations, use fixed smooth changes supported in end collars of the central control annulus to transport parameter changes from the tuned comparison parameters. These changes simply add the appropriate small graph displacement on the active ends and are independent of $\delta$ there. In the two chambers they preserve $J$, and in the shorter one also $M$. At the center take bases in the finite-body clusters converging to the comparison bases. Use the spectral projection and mass normalization of §3 on the transported forms.
On the enclosing spectral contour the inverse bound from the energy dual to the energy space is uniform by expansion in the Dirichlet basis (bounded ratios $(1+\lambda_j)/|\lambda_j-\zeta|$). All form derivatives in the parameters are uniformly bounded in this scale, yielding a common parameter ball and uniform second derivative estimates for the reduced matrices and frames. At the center the first derivatives converge as well. One way to see this is to apply the differentiated resolvent to each initial vector. Right sides converge in the ambient energy dual by strong $H^1$ convergence and the fixed coefficient perturbations. The solutions converge weakly by compact testing as above and uniqueness on the contour. Testing the equation against the solution gives convergence of the energy norms, hence strong convergence. Integrate the resulting derivatives and differentiate mass normalization. Thus the eight by eight Jacobian stays invertible with uniform inverse, and the errors at the center tend to zero. Freezing this inverse gives a contraction on a sufficiently small parameter ball for all small $\delta$. This restores the eight targets exactly with parameter changes tending to zero.

Fix one sufficiently small positive $\delta$ after the implicit tuning. The aperture rank remains two by interior elliptic convergence on a fixed subdisk, since the final converging modes solve the exact equation there. The two $H$ modes yield independent Neumann returns by reflection evenness and Cauchy uniqueness. The $Q$ modes yield all returns of the actual product by the room correspondence, with their derivative rank as claimed. Their reflected fields solve the same equation in $H$ and differ there for every nonzero combination by the nonzero odd derivative. They have not paid the exterior pressure. The rank-one collar theorem forbids this for any of them or any other input. These two rank statements concern the same finite smooth material.

This proof deliberately used the thin region only for spectral design. The physical first-equation failure uses a single circle of fixed radius, and remains true for other completions with no thin region hypothesis.
