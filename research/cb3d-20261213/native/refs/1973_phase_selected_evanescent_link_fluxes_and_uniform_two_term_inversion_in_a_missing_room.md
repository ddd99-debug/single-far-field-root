# Recovering the intensity and current inside a missing component by phase-selected evanescent fluxes

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0,\ |d|=1\). For one original body \(D\) write \(U=U_D\), \(F=F_D(\cdot;d)\) and take any bounded connected component \(W\) of the nonzero set of \(U\) in the own exterior. Every distinct equal pair has such a component on at least one side, outside the unbounded common fluid. Define
\[
 I=1_W |U|^2,\qquad J=1_W\Im(\bar U\nabla U).
\]
In formulas for interior derivatives of \(U\) or its modulus, extend the resulting integrands by zero. \(I,J,\nabla I\) use their continuous representatives.

Take orthogonal real unit vectors \(n,a\), a real number \(s\), a real \(\gamma\), and \(t>0\). Write
\[
  b_t=(k^2+t^2)^{1/2},\qquad
  h_t=e^{-t n\cdot x+i b_t a\cdot x},\qquad z=e^{ts+i\gamma},\qquad
  V=U/h_t,\qquad f=U-z h_t.
\]
For \(J_f=\Im(\bar f\nabla f)\), form the single oriented flux
\[
           Q_t(n,a,s,\gamma)=
             \frac1{2\pi}\int_W J_f\cdot
                               \Im\frac{\nabla V}{V-z}\,dx.          \tag{1}
\]
Integrate off the zero fiber. This equals the flux of \(J_f\) across the inverse image in \(W\) of almost every open ray from \(z\), oriented by increasing argument about \(z\). At regular values this is a compact aperture after adjoining its boundary \(V=z\) in \(W\). For singular values the ray interpretation uses absolutely convergent integrals for almost every ray. There is no restriction on the regularity of \(\partial W\).

The measured column selects phases which remove **all** spanning ambiguity. Namely for
\[
             \eta_t=(b_t a-i t n)/k,\qquad
             \Im(e^{-i\gamma} F(\eta_t))=0,                           \tag{2}
\]
at regular values any compact oriented spanning surface of the same oriented link in \(G_D\) gives (1). Here \(F(\eta_t)\) is the unique analytic continuation along the complexified great circle. If it vanishes, any phase is allowed. Neither the evanescent test nor the displaced field requires an additional incident experiment.

Let \(P_s=\{x:n\cdot x=s\}\) with ordinary plane area. There is a two-term formula, **uniform over all orthogonal frames, all real offsets and all phases**, as \(t\to+\infty\):
\[
 \begin{split}
   4\pi Q_t(n,a,s,\gamma)
        &=t\,B(n,a,s)+C(n,a,s)+o(1),\\
 B(n,a,s)
        &=\int_{P_s} I\,dS-2\int_{n\cdot x>s} a\cdot J\,dx,\\
 C(n,a,s)
        &=\int_{W\cap\{n\cdot x>s\}}
               \left(\frac{|\Im(\bar U\nabla U)|^2}{|U|^2}
                      -|\nabla |U||^2+k^2|U|^2\right)dx\\
        &\quad-\int_{P_s}
             (\partial_n I+2 a\cdot J)(\log |U|-\tfrac12)\,dS .         \tag{3}
 \end{split}
\]
Use zero for the surface integrand at and beyond the frontier of \(W\). No angular average of the displacement \(z\) is taken.

Thus just the leading coefficients for both signs of \(a\), over the frames and offsets, recover \(W\), \(I,J\) and \(U|_W\) up to a constant unit factor. Also on **every** plane meeting \(W\) there is a choice between \(a,-a\) for which the entire circle of target values \(|z|=e^{ts}\) lies in \(V(W)\) for all sufficiently large \(t\). This holds uniformly where the planar intensity integral is bounded below by any fixed positive constant. These are recovery and necessary conditions using the flux family (1). The potential being integrated and the links are physical interior quantities. Equation (2) alone does not supply them from FF4.

## Proof

### 1. The bounded component, currents and the measured period

If there is an equal distinct pair \(D,D'\), label so \(D'\setminus\bar D\) has an open part, possible by smooth one-sidedness. Equality of the exterior fields in the unbounded joint fluid follows from Rellich uniqueness and continuation. The relative frontier of that fluid in \(G_D\) is on the other wall and has \(U=0\) by continuity. Choose a nonzero point in the open part above, using unique continuation from the incident end. Its nonzero component cannot reach the unbounded joint fluid and is bounded, since the joint fluid contains the end. All arguments below apply to any bounded \(W\) as stated.

For the proof extend \(U|_W\) by zero and denote the extension by \(u\), so \(I=|u|^2\). It is compactly supported and Lipschitz. Indeed the field is smooth up to the physical wall on the relevant compact part of its closed exterior and zero on every frontier point of \(W\). The gradient bound gives the Lipschitz estimate by using a segment when it stays inside and its end pieces up to first exit otherwise. Its weak derivatives are the ordinary ones on \(W\) and zero off \(W\) almost everywhere. In particular \(u\nabla u,\bar u\nabla u\) and the products with any fixed first directional derivatives are continuous Lipschitz with compact support by the same argument, using bounded second derivatives inside \(W\). This gives the stated representatives and \(I\in C^1\). We use \(\operatorname{div}J=0\) distributionally, since the expression vanishes by the equation inside \(W\), and a Lipschitz vector field zero on the complement has zero derivatives there almost everywhere.

The functions \(h_t\) are nonvanishing Helmholtz solutions. \(V-z\) has volume-null zero set by analyticity in \(W\) and its nonzero limit \(-z\) on the frontier. For fixed parameters the integrand of (1) is bounded even near that fiber. Indeed \(f=h_t(V-z)\), so the factor \(|V-z|\) in the current cancels the possible reciprocal singularity. For completeness, the rank of \(V\) is two almost everywhere. On the connected exterior use \(U=p_d(1+O(|x|^{-1}))\) with the error differentiated once still \(O(|x|^{-1})\). At infinity the gradients of log modulus and local phase of \(V\) tend to \(t n,kd-b_t a\), which are independent because \(k d\cdot a-b_t<0\). An analytic minor is therefore nontrivial on every open part of the exterior.

To see the ray description, \(\arg(V-z)\) has gradient \(\Im(\nabla V/(V-z))\) off the fiber. Coarea on the open set off the fiber shows that (1) is the angular mean of the oriented fluxes. The absolute values are integrable in angle by the preceding bound, and the ray surfaces off the fiber are smooth for almost every angle by Sard's theorem. These fluxes are constant almost everywhere in angle. Test the divergence-free \(J_f\) against a smooth periodic function of this angle minus its value at \(\arg(-z)\), times a cutoff vanishing on \(|V-z|\le\epsilon\), one on \(|V-z|\ge2\epsilon\), with first derivative bounded by \(C/\epsilon\). For small \(\epsilon\) this is a Lipschitz test of zero trace on the frontier, belonging to \(H^1_0(W)\) by truncating its absolute value from below and approximating the compactly supported truncations. In that argument the weak gradient vanishes almost everywhere where the test vanishes. The cutoff error tends to zero by the vanishing factor \(|V-z|\) of the current and volume-nullity. Passing to the limit shows that the fluxes annihilate every angular derivative, as asserted. An empty fiber can still allow closed preimage surfaces, so absence of a boundary link by itself is not used to infer zero flux.

For regular \(z\), the ray not passing through zero stays separated from zero, so the preimage is compact after adjoining the smooth boundary link. The normal for increasing argument induces the link orientation \(\nabla\Re V\times\nabla\Im V\). Differences of two oriented compact surfaces with this same boundary are cycles in \(G_D\). Their flux for a divergence-free field in \(G_D\) is an integer times its flux on a large sphere. Indeed \(H_2(G_D;\mathbb Z)=\mathbb Z\) by Alexander duality on the three-sphere with the two-component compact locally contractible set \(\bar D\cup\{\infty\}\). A large sphere is primitive by degree about a point of \(D\).

The flux of \(J_U\) is zero on a large sphere by the true zero boundary condition. That of \(J_{h_t}\) is zero by the equation on all space. For the mixed current \(K=(\overline{h_t}\nabla U-U\nabla\overline{h_t})/(2i)\) it is
\[
 \frac1{2i}\int_{\partial D}e^{-ik\eta_t\cdot x}\partial_n U\,dS
                         =i F(\eta_t)/2
\]
where in this integral the normal is the material-outward one. Indeed the zero extension of the full total has Helmholtz source \((\partial_n U)dS\). The outgoing fundamental solution has source minus the point mass, so the scattered part is the negative outgoing single layer by whole-space outgoing uniqueness. Its amplitude is the negative pressure integral, agreeing on real directions with the measured FF4. Restrict this entire integral in the direction variable to \(\cos\zeta\,a+\sin\zeta\,n\) and continue from real \(\zeta\) to \(-i\operatorname{arsinh}(t/k)\) by the one-variable identity theorem. This proves the formula. The period of \(J_f\) is therefore \(\Im(\bar z F(\eta_t))\), giving (2).

### 2. Exact cancellation before passing to the limit

Write \(\alpha=|h_t|^2\). Then
\[
    J_f=\alpha\Im(\overline{V-z}\nabla V)+|V-z|^2J_{h_t},\qquad
    \operatorname{div}(\alpha\nabla V)=-2i J_{h_t}\cdot\nabla V .
\]
The restriction of \(V\) belongs to \(H^1_0(W)\) by the same truncation argument. Multiply the quotient equation by \(\bar V\), integrate by parts, and take real parts. This gives
\[
      \int_W J_{h_t}\cdot\Im(\bar V\nabla V)
                   =-\frac12\int_W\alpha|\nabla V|^2 .
\]
The integral of \(J_{h_t}\cdot\nabla V\) vanishes as well. Inserting into (1) and using the polar decomposition of the gradient gives the diagonal flux identity
\[
 \begin{split}
 4\pi Q_t&=\int_W \alpha\big(|\nabla V|^2-2|\nabla|V-z||^2\big)\\
     &=-\Re\int_W \alpha\,\frac{\overline{V-z}}{V-z}
                                                \nabla V\cdot\nabla V .
 \end{split}                                                         \tag{4}
\]
The last square is complex bilinear. Put \(y=n\cdot x,\ l=a\cdot x\) and use the functions, extended by zero as above,
\[
  D=(\nabla u)^2-k^2 u^2,\quad
  B_1=2u(n-i a)\cdot\nabla u,\quad
  T_t(x)=\frac{\overline{u-e^{t(s-y)+i(\gamma+b_t l)}}}
                         {u-e^{t(s-y)+i(\gamma+b_t l)}} .
\]
Values of the quotient at zeros can be set to zero. By \(t^2-b_t^2=-k^2\), the product in the last line of (4) is
\[
                  T_t(x)(D+t B_1)+O(t^{-1}|u||\nabla u|).
\]
Here the exact replacement of \(b_t\) by \(t\) was only in the linear coefficient, never in the exponential. The implicit bound is uniform. In particular the order \(t^2\) term has disappeared pointwise.

On \(y>s\) replace \(T_t\) to leading order by \(T^+=\bar u/u\), zero where \(u=0\). On \(y<s\) use \(T^-=\exp(-2i(\gamma+b_t l))\). For all nonzero \(u\), with an absolute constant,
\[
    |T_t-T^+|\le C\min(1,e^{t(s-y)}/|u|),\qquad
    |T_t-T^-|\le C\min(1,e^{t(y-s)}|u|).                              \tag{5}
\]
These follow by splitting at a factor two in the moduli, using boundedness for comparable moduli. Thus in the \(D\)-integral the error tends uniformly to zero. To see this, take a thin strip about \(y=s\), with uniformly small volume on the support. Elsewhere first omit \(0<|u|<\delta\), with arbitrarily small \(\int |D|\) by absolute continuity and convergence, and then apply (5). On the zero set \(D=0\) almost everywhere.

The integral of \(D T^-\) over \(y<s\) tends uniformly to zero. We use repeatedly the following elementary uniform Fourier decay. If \(g\in L^1(\mathbb R^3)\) has fixed compact support, the functions \(1_{\{n\cdot x<s\}}g\) form a relatively compact family in \(L^1\) by compactness of the frame and bounded-offset parameters and dominated convergence, including the empty or full cuts for offsets outside a fixed interval. Fourier transforms tend uniformly to zero at growing frequency on such a family by finite approximation and Riemann–Lebesgue. The argument works for a compact family of \(g\)'s by the same continuity. For \(t B_1 T^-\) on this half-space integrate by parts once in the \(a\) direction with no boundary term because \(a\perp n\). The functions \(B_1\) are Lipschitz with compact support. Their directional derivatives form a compact subset of \(L^1\) by their fixed finite linear span and bounded coefficients. Uniform Fourier decay after this integration, with \(t/b_t\) bounded, gives \(o(1)\) again.

The contribution from the \(T^+\) terms on \(y>s\), including the negative real part, equals exactly \(t B\) and the volume term of \(C\) in (3). Indeed
\[
 \Re(T^+ B_1)=\partial_n I+2 a\cdot J,\qquad
 -\Re(T^+ D)=|J|^2/I-|\nabla|u||^2+k^2 I
\]
where \(u\ne0\), with zero extensions. Integrate the first normal derivative from the plane to infinity.

### 3. The boundary layer left by the rapid phase

It remains to integrate
\[
      t B_1\big(T_t-1_{\{y>s\}}T^+ -1_{\{y<s\}}T^-\big) .
\]
Write \(\xi=t(y-s)\). For each plane integral identify points by orthonormal coordinates
\(x=(s+\xi/t)n+l a+q(n\times a)\). After this substitution the factor \(t\) is canceled by the Jacobian. The new integrand has an integrable uniform bound
\[
            C e^{-|\xi|}1_{\{|l|,|q|\le C_0\}}
\]
by (5), bounded \(u,\nabla u\) and the factor \(u\) in \(B_1\).

For fixed \(\xi,l,q\) the phase \(\gamma+b_t l\) is to be averaged only in computing the limit of this integral, through oscillation in the integration variable \(l\). Here is the justification including uniformity. Truncate \(|\xi|\le M\), and at first keep \(s\) in a fixed bounded interval covering the supporting ball with a margin one. In the denominator of \(T_t\), multiply the quotient by a continuous cutoff vanishing for \(|u-e^{-\xi+i\vartheta}|\le\epsilon\) and equal to one above \(2\epsilon\), where \(\vartheta\) stands for the angular argument. The discarded integral is \(O_M(\epsilon)\), uniformly as \(t\) grows. Indeed at fixed \(l,q\) a necessary condition is
\[
                    \big||u(x)|-e^{-\xi}\big|\le 2\epsilon .
\]
The signed difference inside the absolute value increases with slope at least \(e^{-M}/2\) in the difference-quotient sense for large \(t\), since the Lipschitz bound of \(|u(x)|\) in \(\xi\) is \(O(1/t)\). The same estimate holds for the angular mean with \(u\) evaluated on the limiting plane. All other factors after multiplication by \(B_1\) are continuous on each of the two half intervals with their one-sided limits, since \(B_1 T^+\) extends continuously by zero. With this cutoff we may therefore replace the point in the data by \(x_0=s n+l a+q(n\times a)\) with uniformly vanishing error. For the resulting continuous periodic functions of \(\vartheta\), uniform approximation by finite Fourier sums in that angle is available on each compact half box including the frame and offset parameters (for instance by Fejér sums). Every nonconstant term at \(\vartheta=\gamma+b_t l\) integrates to zero in the limit, uniformly in all parameters by the same compact-family Fourier decay. Remove the cutoff, then send \(M\) to infinity using the common bound. For offsets beyond the specified bounded interval the remainder is uniformly exponentially small since \(|\xi|\ge t\) on the support. This proves that the limit is the integral of the phase mean on the limiting plane, uniformly also when all parameters vary with \(t\).

For \(u(x_0)\ne0\), write \(\rho=|u(x_0)|\). The angular mean of
\((\overline{u-e^{-\xi+i\vartheta}})/(u-e^{-\xi+i\vartheta})\)
is
\[
                 T^+\,(1-e^{-2\xi}/\rho^2)_+ .
\]
For \(e^{-\xi}<\rho\) expand the denominator in a geometric series in \(e^{i\vartheta}\); for the other strict inequality expand in the inverse variable, with zero constant term. The equality case is immaterial. The mean of \(T^-\) is zero. Finally
\[
       \int_{\mathbb R}
          \big((1-e^{-2\xi}/\rho^2)_+-1_{\{\xi>0\}}\big)\,d\xi
                                     =\log\rho-\tfrac12 .
\]
The expression multiplied by \(B_1 T^+\) extends continuously by zero at \(u=0\). Taking the negative real part proves exactly the surface term of \(C\). This completes (3), including phases depending on the measured column.

### 4. Inversion and attainment

By adding the two leading coefficients for \(a,-a\) and dividing by two we obtain the full plane transform of \(I\). Subtracting them gives the half-space integrals of \(a\cdot J\). Their derivatives in the offset give the corresponding plane integrals with a minus sign. By Fourier transformation in the offset, at each nonzero frequency \(\sigma n\) these data give \(\widehat I(\sigma n)\) and all transverse components of \(\widehat J(\sigma n)\). The missing component is zero by distributional divergence freedom. Continuity supplies the zero frequency; Fourier uniqueness gives both functions. Therefore \(W=\{I>0\}\) and \(J/I\) is the phase differential there. Two nowhere-zero functions with that differential and modulus have constant unit ratio on the connected \(W\).

For the whole-circle assertion let the plane meet \(W\) at \(x_*\). In a small closed ball in \(W\) about this point \(\log|U|\) and one local phase have bounded first derivatives and values. Use a short segment \(x_*+l a\) and on each normal line through it solve
\[
        t(y-s)+\log|U(x_*+l a+(y-s)n)|=0 .
\]
For large \(t\) there is a unique solution \(y-s=O(1/t)\) in the ball, smoothly depending on \(l\), with derivative \(O(1/t)\), by the intermediate value theorem and the derivative bound. On this displaced segment \(|V|=e^{ts}\), and its argument has derivative \(-b_t+O(1)\) in \(l\). All phases occur. The construction persists with uniform bounds on a neighborhood of the frame and offset, projecting \(x_*\) to each nearby plane first. Planar intensity is continuous by compact support and continuity. A positive lower bound therefore restricts to a compact set of parameters within these neighborhoods, so finitely many suffice. This proves the stated uniformity.

