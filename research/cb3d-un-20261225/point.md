# UN.4 · A singular radial multiplier after the long-arm stress test

Author manuscript, separate from the native submission. Keep the notation of [the radial test](statement.md), $Y=X/R$, $c=d\cdot Y$. Write
\[
 H_o^\#=\int_{\partial\Omega}(Y\cdot n)|r|^2,\qquad
 L_o^\#=\int_{\partial\Omega}(1/R+ik(1-c))\,r\bar p,\quad
 C_o^\#=4\pi+2k^2\int_\Omega(1-c^2)/R .
\]
A match forces, for every $o\in\Omega$, on the **same** physical density,
\[
 2\Re L_o^\#-H_o^\#
 = C_o^\#+2\int_E \frac{|(I-Y\otimes Y)\nabla s|^2}{R}
 > C_o^\# .                                                         \tag{P}
\]
It is important that the constant point cost $4\pi$ survives even if an arbitrarily thin central connector has capacity approaching zero. This test targets the long connected shells in [the countercheck](authors/radial-test.md), where the linear growth of $-H_o$ can conceal the cost in the first energy estimate.

Indeed for $a=1/R$ put
\[
 Z=2\Re\{(Y\cdot\nabla\bar s+(a+ik)\bar s)\nabla s\}
       -Y(|\nabla s|^2-k^2|s|^2)-|s|^2\nabla a.
\]
Outside the pole $\operatorname{div}Y=2a$, $DY=(I-Y\otimes Y)/R$, $\Delta a=0$ and the $ik$-term is a constant multiple of a conserved current. Thus $\operatorname{div} Z=2|(I-Y\otimes Y)\nabla s|^2/R$. Pure radiation gives zero limiting flux through large spheres about the pole, since $(\partial_R+1/R-ik)s=O(R^{-3})$ and the remaining terms are $O(R^{-4})$ pointwise. At the wall use $\nabla s=rn-ikdp$, $s=-p$ to get
\[
 Z\cdot n=(Y\cdot n)|r|^2-2\Re((a+ik(1-c))r\bar p)
              -2k^2(1-c)(d\cdot n)-\partial_n a.
\]
The last two terms integrate to the stated $C_o^\#$ because $d\cdot\nabla c=(1-c^2)/R$ and $-\Delta a=4\pi\delta_o$. Equivalently excise a small sphere, where the bounded $c$-term costs vanishing flux. Use the opposite normal for $E$. At zero angular energy $s$ is radial on all sufficiently large spheres, hence a single outgoing monopole there and by continuation throughout $E$. Its modulus and the prescribed phase cannot both satisfy the wall condition, as in the strictness proof of (C). This proves (P) including arbitrary hidden chambers.

For the full trace space the form $H_o^\#+\lambda\Pi$ is positive for sufficiently large real $\lambda$. Indeed on $\ker\Pi$ apply the same identity to $u=S^+r$ inside $\Omega$, vanishing on the boundary. With an excision at $o$ the boundary contribution from the pole, using normal pointing toward the pole, tends to $-4\pi|u(o)|^2$; all terms of order at most $1/R$ there cost vanishing flux. Thus
\[
 H_o^\#=4\pi|u(o)|^2+2\int_\Omega |(I-Y\otimes Y)\nabla u|^2/R .
\]
The edge justification is the weighted cutoff argument in [the manuscript](radiation.md). Vanishing gives a regular radial mode near the pole, zero there, hence zero by its radial ODE (the regular solution is a multiple of $j_0$). Connectedness and the layer jump force $r=0$. Use the same finite dimensional argument and optical identity as for (A). The point test admits the same averaging and completion of squares, and also positive combinations with (C) using dimensionally consistent factors.

For mixed incidence the outgoing trace is $-p-\mathcal Hh$ and could still be $-p$ if the correction vanishes on the wall. If $s=U-p$ is retained instead, the wall still has the stated trace, but the incoming coefficient $b_-(\omega)$ at order $1/R$ gives outward flux $4k^2\int|b_-|^2$ at infinity. For example write $s=(e^{ikR}b_++e^{-ikR}b_-)/R+O(R^{-2})$. The radial part of $Z$ has leading term $|(\partial_R-ik)s|^2$ and the tangential derivatives are lower order, so the sign and constant follow directly. Thus the equality for $2\Re L_o^\#-H_o^\#$ loses this positive incoming flux. A common separated wall in a pure experiment instead retains an extra real boundary integral that is not supplied by either difference chamber.

## Additional constraints and remaining gap

A useful way to test more than one center is to retain the angular energy in (P). For $o\in\Omega$ and direction $\eta$ the lower bound by the angular gradient applies on every piece of the exterior sphere $o+\rho S^2$, with prescribed trace on its intersection with the envelope. At almost every $\rho$ the intersection curves are smooth away from transverse corners by Sard on faces and edges. In polar coordinates the last term in (P) is
\[
 2\int_0^\infty \rho^{-1}\int_{\{\eta:o+\rho\eta\in E\}}
         |\nabla_{S^2}s(o+\rho\eta)|^2\,d\eta\,d\rho .
\]
For a lower bound one can minimize each angular energy with the true boundary values $-p$ and free constants on components without boundary. The actual field is admissible and all radii can be treated sheet by sheet on regular intervals, using smooth domain charts or the infimum over a countable dense family of zero-trace perturbations there. No exterior Dirichlet-to-Neumann map is used. This decreases the available slack but does not show it must be exhausted. In a ball centered at $o$ the angular slices have no partial face almost everywhere and this particular refinement vanishes.

Inserting the chamber test $e_j-p$ at both boundaries of $Q_j$ does not automatically improve (P). On each such chamber it solves Helmholtz and has trace $-p$. Integrating the same divergence there cancels its two contributions, leaving exactly the interior angular energy and, for a pole in that chamber, $4\pi|e_j(o)-p(o)|^2$. The direct two-wall use of (C) has the same cancellation with the demodulated chamber energy. At this step another independent sign or upper estimate is required. In particular a direction of diminished loss in the exterior does not imply that a zero-loss continuation exists.

## Exterior centers and the force test

Use the same symbols for $o$ outside the filled obstacle. For a match excise the pole in $E$ instead. The inward-facing sphere contributes $-4\pi|s(o)|^2$ and the geometric integral through the wall has no point mass. This gives
\[
 2\Re L_o^\#-H_o^\#-2k^2\int_\Omega(1-c^2)/R
 =4\pi|S^+r(o)|^2+2\int_E |(I-Y\otimes Y)\nabla s|^2/R .              \tag{P-out}
\]
The angular term is strictly positive, since a radial outgoing field about a fluid point would be singular there unless zero. This gives a pressure test without assigning the trial layer any interior physical status. The integrals converge by smoothness near the pole and angular decay at infinity.

Take $o=-t v$ for each fixed unit $v$ and let $t\to\infty$. The left side tends to
$2k(1-d\cdot v)\Pi-v\cdot\int_{\partial\Omega}n|r|^2$
by the optical equality. The angular term has limit, in general **nonzero**,
\[
 \frac{2k^2}{16\pi^2}\int_{S^2}(1-v\cdot\omega)|F(\omega)|^2\,d\omega .
\]
Here is the verification. Off a fixed large ball write
$\nabla s=ik\,\omega e^{ik\rho}F(\omega)/(4\pi\rho)+O(\rho^{-2})$ with $x=\rho\omega$. The square error after replacing the gradient in the integrand of (P-out) is bounded in absolute value by $C\rho^{-3}/|x+tv|$. Its integral from a fixed radius to infinity is $O((1+\log t)/t)$, by the spherical integral $4\pi/\max(\rho,t)$ of the Newton kernel. The bounded region costs $O(1/t)$. The main radial integral after $\rho=tu$ has integrand
\[
 \frac{1-(v\cdot\omega)^2}{|u\omega+v|^3}
 =\frac{d}{du}\frac{u+v\cdot\omega}{|u\omega+v|}.
\]
For almost every angle its integral on $[0,\infty)$ equals $1-v\cdot\omega$, bounded by two, so dominated convergence applies. The point term tends to zero. This proves
\[
 \int_{\partial\Omega} n |r|^2
   =\frac{2k^2}{16\pi^2}\int_{S^2}(\omega-d)|F(\omega)|^2\,d\omega .      \tag{F}
\]
Equivalently use the conserved translation stress, the multiplier with any constant real vector. The projection on $d$ is strictly negative by nonvanishing and continuity of $F$. The unsigned point lower bound alone at infinity does not prove (F), since the far angular contribution must be retained. In the mixed case this argument would have the additional incoming flux and different large-radius gradient, along with the changed optical identity.

This distinguishes an actual pure match from trial states with zero resultant. For instance if $|r|^2$ on the envelope is invariant under rotations of order at least three about a line and reflection across a perpendicular plane preserving the envelope, the left side vanishes. This is true for a single rotation character with any fixed reflection parity on a symmetric envelope. One must establish the symmetry of the density or its modulus, not only that of the geometry. For a space spanned by the two characters $\pm1$ and even under horizontal reflection, on an envelope of order $m\ge4$, the same vanishing holds for every linear combination. The horizontal components of $n$ have weights $\pm1$ and $|r|^2$ has weights $0,\pm2$, none giving a zero sum mod $m$; reflection kills the vertical component. For $m=3$ this last argument fails for combinations, although it works for an individual character.

Correction note. In the first working transcription of (P), the pointwise geometric term was written as $2k^2 c(d\cdot n)$, omitting $-2k^2(d\cdot n)$ from the constant $ik$ in the multiplier. The corrected pointwise formula above agrees with the independent substitution in the author calculation. The missing term integrates to zero on the entire envelope, so neither integrated formula changes. The derivative of $h=(1/R+ik(1-c))\bar p$ in the auxiliary Green calculation has the two $R^{-2}$ terms with **equal** sign. See [the point-test draft](authors/point-test.md).
