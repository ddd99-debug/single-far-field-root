# The two regular coefficients needed for nonlinear control at a circular mouth

HM author proof. This note records estimates for the actual mixed total near a **fixed** real radial seed. Uniformity here is local in the graph at that seed, with a fixed wavenumber. The graph perturbations may be flat to all orders at the edge yet nonzero in every collar. We also need their small complex translates in the azimuth. None of these complex graph parameters describes a physical material.

## 1. Setting and data

Use the unit disk in $u=(y,z)$, $\ell=\arg(z+iy)$, and $\varrho=|u|$. Suppose the real smooth radial graph $f_*$ is exactly $(\varrho^2-1)/2$ near its rim. Use the mixed problem (60) of rooms-oblique-long.md, Dirichlet on the whole graph and Neumann on the exterior plane, with tangential incident wave $P(u)$ solving $(\Delta_u+k^2)P=0$ and regular on the fixed enclosing disk. Use $P$ or an entire horizontal Herglotz wave on the truncation, with the exact outgoing lower end. In the application
$$
              P=J_0(k\varrho)+\epsilon e^{ikz}.                    \tag{C1}
$$
The first term is the unit-mass uniform integral of the horizontal waves, by the exponential power series. It is a different incidence from the single atom.

Pull back the mixed total for $f=f_*+h$ to the reference domain by $x\mapsto x+\chi(x)h(u)$ with $h$ extended by zero outside the disk. Here $\chi=1$ on a neighborhood of all reference graph heights and is zero for $x$ far below them, with the perturbation supported inside the truncation. Require $h$ smooth and flat on the rim and small in $C^P$, where the integer superscript $P$ in a function norm denotes a differentiability order, chosen at least 100 throughout this proof. The same letter without a superscript denotes the incident field. Only finitely many derivatives are needed. We specify the choices below. The variational operator on the fixed energy space and its analytic continuation to small complex $h$ are given by the change of variables, with no conjugation of the deformation parameters. The mixed inverse at the real reference exists by the even end and energy argument of oblique-edge.md §1. The inverse series gives holomorphic dependence in a fixed small complex ball, bounded also as an operator from the energy dual to the energy space. The outer end load depends linearly and continuously on the incident data, for example their $C^2$ norm on a fixed larger disk in the horizontal variables. The data cause no change of the homogeneous wall and plane conditions.

We use azimuthal rotation of both the graph and the incidence. It rotates the solution in the reference domain. Thus the same estimates for a holomorphic family of rotated data apply to the rotated solution by continuation, with constants controlled by the norms on that family. In particular one need not evaluate a merely smooth function at a complex point in the normal direction.

## 2. Local coordinates and assertion

Write
$$
 \xi=1+(S+X)/2,\qquad \eta=1+(S-X)/2,\qquad
 \varrho=\xi\eta,\qquad x=(\xi^2-\eta^2)/2,
 \qquad (S,X)=t(\cos\theta,-\sin\theta).
$$
The sector is $0<\theta<\alpha=3\pi/4$. The plane is $\theta=0$, the reference wall $\theta=\alpha$, $\eta=1$, $t=\sqrt2(1-\varrho)$ there. In the transverse variables the scale factor is $d=( (\xi^2+\eta^2)/2)^{1/2}$. Conjugate the pulled-back total by multiplying by $\sqrt{\varrho}$, and denote the result by $Y$. In the unperturbed collar the equation for $Y$ is
$$
     \big[\Delta_{S,X}+d^2(k^2+\varrho^{-2}(1/4+\partial_\ell^2))\big]Y=0 .
                                                                    \tag{C2}
$$
This follows by the planar conformal change and removal of $\varrho^{-1}\partial_\varrho$. The mixed conditions are Dirichlet at $\alpha$ and $\partial_\theta=0$ at zero. Pullback errors for the actual collar have coefficients flat in $t$ at zero through as many finite orders as used below. There is no change of the Neumann condition on the plane.

Put $\lambda=2/3$, $\phi_j=\sqrt{2/\alpha}\cos(\lambda_j\theta)$, $\lambda_j=(2j+1)\lambda$. Denote the leading coefficients by $A,C,D$ at exponents $\lambda,2,10/3$ in $Y$. More precisely there is an expansion
$$
 Y=A t^\lambda\phi_0+C t^2\phi_1+
    t^{\lambda+2}P_A(\ell,\theta)+D t^{10/3}\phi_2+Y_{\rm rem},
 \qquad t^{-7/2}Y_{\rm rem}\in H^2(d\log t\,d\theta),              \tag{C3}
$$
locally at zero, with 12 azimuthal derivatives of the remainder in the same norm in $L^2(d\ell)$. Here $P_A$ is the solution with the same angular boundary conditions of
$$
  ((\lambda+2)^2+\partial_\theta^2)P_A
            =-[k^2+1/4+\partial_\ell^2] A\,\phi_0 .
$$
There is no resonance at $\lambda+2$. The coefficients $A,C,D$ have at least 12 bounded derivatives in $\ell$, and all coefficient, remainder and data-to-solution estimates in these norms are uniform and locally Lipschitz in the stated finite norms. They are holomorphic in a small complex neighborhood of the data. The coefficient $A$ is the one in (E2) because the transverse coordinates agree to first order and $\sqrt{\varrho}=1$ on the rim.

## 3. Estimates for (C3)

Here are details of the regularity and the shifts in weight. They also specify the uniformity needed in the iteration.

* On a smaller collar the energy of up to 30 azimuthal derivatives is bounded by the original energy. Apply tangential difference quotients, testing by the square of a radial cutoff times the quotient, as in oblique-edge.md §2. Coefficient commutators contain known energy derivatives, and the undifferentiated $L^2$ bound on the new quotient uses one previous gradient. The real part of the principal form remains uniformly positive for small complex perturbations. The homogeneous plane and wall data are preserved. On the rest of a compact wall the ordinary single-face estimates follow in the same way by flattening and recovering normal derivatives from the equation.
* On each annulus $t\asymp r$ use balls of radius $c r$ meeting at most one face. Rescale to unit balls, take tangential difference quotients and solve for the second normal derivative using uniform ellipticity. This gives (E3) also for the complex pullback. For a differentiated equation, the commutator terms with two derivatives of earlier unknowns are bounded after multiplication by $r$, by induction. Angular Poincaré in the sector bounds $Y/t$ in volume by the energy, also for the azimuthal derivatives. Summing with bounded overlap gives $Y$ in strip $H^2(d\log t\,d\theta)$ near zero with the same estimates for at least 26 azimuthal derivatives. For instance strip derivatives are combinations of $t^j$ times derivatives of transverse order $j\le2$, and volume has density comparable to $t^2$ relative to the strip.
* With $\tau=\log t$, multiply (C2) and its perturbation by $t^2$. Use a cutoff equal to one near zero. The equation becomes
$$
   (\partial_\tau^2+\partial_\theta^2)Y
       =-t^2 d^2(k^2+\varrho^{-2}(1/4+\partial_\ell^2))Y+F .
$$
Away from zero the cutoff commutators are in $L^2$. The remaining part of $F$ near zero is in $t^6 L^2$ on the strip with at least 22 azimuthal derivatives. Indeed the change of coefficients of transverse derivatives through order two uses at most two graph derivatives, and their azimuthal derivatives are $O(t^6)$ by Taylor's formula from the zero rim jets. The explicit factor $t^2$ absorbs strip differentiation. These arguments take far fewer than 100 input derivatives, with room for derivatives of coefficients in the annular estimates.

For clarity, if the right side of the strip equation lies in $t^\beta L^2$ and $\beta>0$ avoids the angular spectrum, the solution is the sum of the free powers below $\beta$ and a $t^\beta H^2$ remainder toward $-\infty$. The proof is to solve with denominators $(\beta+i\zeta)^2-\lambda_j^2$ by Fourier transform in $\tau$ and angular expansion, then compare to the cutoff function order by order, exactly as for weight one in (E2). Negative powers are excluded by the initial energy. Positive powers above $\beta$ are excluded by the cutoff at $+\infty$ and weighted square integrability there. The finitely many coefficients are bounded by comparison on a fixed strip. The same proof works with a known finite list of lower free powers already subtracted using a cutoff.

First use weight $3/2$, giving $A$ and a $t^{3/2} H^2$ remainder. Reinsert this into the right side. Only $-t^{\lambda+2}(k^2+1/4+\partial_\ell^2)A\,\phi_0$ needs to be removed for weight $7/2$, since $\lambda+3>7/2$. Subtract the indicated particular solution with a cutoff and shift to $7/2$. This gives (C3), with more than 12 azimuthal derivatives after the two shifts and one-dimensional Sobolev embedding. All comparisons are by bounded linear maps or products of the preceding quantities. Local holomorphy can also be checked by the energy-space Cauchy integral on smaller complex disks, using the uniform strengthened estimates to pass the integral to each of the indicated Hilbert norms. Holomorphic maps bounded on a slightly larger ball have bounded first and second derivatives on the smaller ball. This proves the Lipschitz and quadratic Taylor estimates used below.

## 4. Pressure at the wall

Let $q=\partial_\nu U$ on the graph, normal out of the lower fluid. For complex perturbations this denotes the analytic pullback with the square root of the metric factor continued from the real graph. Write $q=q_A+q_{\rm reg}$, separating just the traces of the $A$ and $P_A$ terms of (C3) with their actual metric factors. At the Dirichlet face the pulled-back conormal uses only the transverse angular derivative because the trace vanishes. Its coefficient is the reference $(d\sqrt{\varrho}\,t)^{-1}$ up to a relative error $O(t^6)$ including the azimuthal derivatives used here. Hence
$$
 \begin{split}
  |q_A|&\le C_*\|A\|_{C^2}\,t^{-1/3},\\
  q_{\rm reg}
    &= c_1 C(\ell)t(1+\gamma_1 t)+
                      c_2 D(\ell)t^{7/3}+E,\\
   \|E\|_{L^2(dt/t,\ t\asymp r)}
    &\le C_* r^{5/2}.                                             \tag{C4}
 \end{split}
$$
Here $c_j=\phi'_j(\alpha)$ are real nonzero numbers, $\gamma_1$ is the linear coefficient of $(d\sqrt{\varrho})^{-1}$ on the reference face, and $C_*$ denotes a bound independent of $r$ and small data perturbations. For the last estimate use the trace of the first strip derivative of $t^{-7/2}Y_{\rm rem}$ in (C3). It holds uniformly in $\ell$ with at least six azimuthal derivatives and with Lipschitz estimates for differences. The $q_A$ bound with $j$ azimuthal derivatives uses $C^{j+2}$ of $A$. In the same collar the full $q$ belongs to wall $L^2$ since $-1/3>-1/2$. Outside this collar all the local wall estimates are ordinary smooth estimates. The preceding proof also covers any fixed smooth radial seed obtained by varying the wall away from the collar before starting the iteration.

The condition $A=0$ gives $U_x$ in the energy space by (C3) and the coordinate equivalence. Conversely a nonzero $A$ prevents it. No vanishing of $D$ follows. In fact a nonzero $D$ gives a definite obstruction to a smooth true wall solution through the rim: the trace on the visible ray contains a nonzero $t^{10/3}$ term after removal of the smooth $C$ contribution. The strip remainder in (C3) is $O(t^{7/2})$ pointwise there by Sobolev on translated strips with angular trace, using also the azimuthal estimates. Thus the trace cannot be $C^4$ at such a point.
