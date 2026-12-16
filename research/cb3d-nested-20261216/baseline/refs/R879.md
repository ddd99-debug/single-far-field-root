# Real displacements of the physical scattering Wronskian

## Statement

For one nonempty bounded smooth sound-soft solid with connected exterior in three dimensions, a fixed positive frequency and a coefficient-one unit incident plane, the Hermitian displaced Wronskian of its total field on enclosing surfaces vanishes exactly on the displacement diagonal. With the normalization below it has inertia \((m-1,1,0)\) on any \(m\ge2\) distinct displacements. The proof gives a strictly positive quadratic-to-constant lower bound for the phase-aligned real gap. If an original strictly nested pair has the same complete complex far field at the given plane, the two whole-wall flux identities below hold through first contact under admissible translations. For every finite family of distinct nonzero admissible translations the corresponding traces of the translated inner total field on the fixed outer wall are complex-linearly independent. The first-contact calculation tests precisely the possible whole-wall implication of pointwise contact.

## Proof

## Fixed data

Let \(D\) be a bounded smooth sound-soft solid with connected exterior in \(\mathbb R^3\). Set \(p(x)=e^{ikd\cdot x}\), with \(k>0\) and \(d\in S^2\), and write \(U_D=p+s_D\). The far field is normalized by \(s_D(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). Put
\[
 I=\int_{S^2}|F|^2\,d\theta,\qquad
 d\mu=I^{-1}|F|^2\,d\theta,\qquad
 \phi(t)=\int_{S^2}e^{ik\theta\cdot t}\,d\mu(\theta).
\]
The Dirichlet condition and exterior uniqueness give \(I>0\). Indeed \(F=0\) would imply \(s_D=0\) in the exterior and hence \(p=0\) on the wall. Analyticity of the far field gives \(\operatorname{supp}\mu=S^2\).

For \(s,t\in\mathbb R^3\), choose a sphere strictly enclosing \(\bar D-s\) and \(\bar D-t\), and use its outward normal. Set
\[
 W(s,t)=\int_{S_R}\big[\partial_\nu U_D(x+s)\overline{U_D(x+t)}
             -U_D(x+s)\partial_\nu\overline{U_D(x+t)}\big]\,dS.
\]
The translated flux formula at the end of *two-phase-wall-tensor-and-interior-direction-recovery-for-arbitrary-fixed-pairs-v2.md* gives
\[
 W(s,t)=\frac{2ikI}{16\pi^2}
   \big[\phi(s-t)-e^{ikd\cdot(s-t)}\big]. \tag{1}
\]
The enclosing radius can depend on both shifts. In propagating the flux to infinity, the outgoing–incoming spherical flux contributes the first summand, and both plane–spherical fluxes acquire the common phase \(e^{ikd\cdot(s-t)}\). Their coefficient follows from \(W(0,0)=0\) on the Dirichlet wall. This argument needs one genuine physical body.

## The complete real zero set

For the entire function \(J(t)=1-e^{-ikd\cdot t}\phi(t)\) one has
\[
 \Re J(t)=\int_{S^2}\big[1-\cos\big(k(\theta-d)\cdot t\big)\big]\,d\mu(\theta).
 \tag{2}
\]
If the integral vanishes for a real \(t\), its continuous nonnegative integrand vanishes on all of \(S^2\). The connected image \(k(S^2-d)\cdot t\) then lies in \(2\pi\mathbb Z\), and its diameter \(2k|t|\) forces \(t=0\). Therefore the real zero set of \(W(s,t)\) is precisely \(s=t\). Even the modulus of the spherical average satisfies \(|\phi(t)|<1\) away from zero, by the equality criterion in the triangle inequality.

There exist constants \(0<c\le C\), depending on the specific data, such that
\[
 c\min(|t|^2,1)\le \Re J(t)\le C\min(|t|^2,1)
 \qquad(t\in\mathbb R^3). \tag{3}
\]
At zero the leading term is \(k^2t^\mathsf T M t/2\), where \(M=\int(\theta-d)(\theta-d)^\mathsf T\,d\mu\) is positive definite, and the error is \(O(|t|^4)\). At infinity \(\phi(t)\to0\) uniformly in direction. For instance, uniformly approximate the smooth spherical density by finite sums of spherical harmonics. Each fixed harmonic contributes a spherical harmonic of \(t/|t|\) times a spherical Bessel function \(j_\ell(k|t|)\) that tends to zero. Compactness handles the intervening annulus. Equation (2) also gives the exact physical distance formula
\[
 \big\|(e^{ik(\theta-d)\cdot t}-1)F\big\|_{L^2(S^2)}^2=2I\Re J(t).
 \tag{4}
\]
For the untwisted function \(K(t)=\phi(t)-e^{ikd\cdot t}\), the Helmholtz spherical mean centered at zero vanishes at every radius because \(K(0)=0\). Equations (1)–(2) show precisely why this mean identity cannot force a simultaneous zero of its real and imaginary parts on a displacement sphere.

## Two actual walls and their configuration space

Assume temporarily that there is a strictly nested pair \(\bar C\subset D\) matching at the chosen \(k,d\). Denote the solid-to-fluid derivative on the outer wall by \(q_D=\partial_\nu U_D\). For a feasible displacement \(t\), where \(\bar C-t\subset D\), the field \(U_t(x)=U_C(x+t)\) is smooth on and outside \(\partial D\). The outgoing difference \(Z_t=U_t-e^{ikd\cdot t}U_D\) has boundary datum \(U_t|_{\partial D}\) and far field \(H_t=(e^{ik\theta\cdot t}-e^{ikd\cdot t})F\). Exterior Green identities in the normalization above read
\[
 \int_{\partial D} Z_tq_D\,dS=H_t(-d),\qquad
 \int_{\partial D} Z_t\bar q_D\,dS=H_t(d)-\frac{ik}{8\pi^2}\int H_t\bar F\,d\theta .
\]
They follow by propagating the bilinear and sesquilinear fluxes to infinity as in *single-plane-translation-pressure-obstruction-for-an-exact-shell-doublet-v3.md*. In particular,
\[
\begin{split}
 B(t)&:=\int_{\partial D}U_t q_D\,dS
       =-2iF(-d)\sin(kd\cdot t),\\
 A(t)&:=\int_{\partial D}U_t\bar q_D\,dS
       =\frac{ikI}{8\pi^2}e^{ikd\cdot t}J(t),\\
 \Im\big(e^{-ikd\cdot t}A(t)\big)
     &=\frac{k}{16\pi^2}\big\|(e^{ik(\theta-d)\cdot t}-1)F\big\|_2^2 .
\end{split} \tag{5}
\]
These identities continue to every first-contact limit of feasible translations. At the limit every point of \(\partial D+t\) lies in the closure of the exterior of \(C\), and smooth one-sided regularity of the true field gives uniform convergence of the boundary traces on this compact surface. The point of tangency supplies the local Dirichlet value \(U_t(x)=0\). The integrated quantity in the last line of (5) remains strictly positive at every nonzero such displacement.

If \(t\ne0\) is feasible and \(kd\cdot t\in\pi\mathbb Z\), the matrix integrating each of \(\Re U_t,\Im U_t\) against each of \(\Re q_D,\Im q_D\) has determinant \(|A(t)|^2/4>0\). Indeed \(B=0\) makes the diagonal entries equal and the off-diagonal entries opposite. In particular this holds for every nonzero sufficiently small displacement perpendicular to the incident direction. This uses both phases measured at the single original plane.

## Independence of displaced traces

For distinct real \(t_1,\ldots,t_m\) the functions \(e^{ik\theta\cdot t_j}\) on \(S^2\) are linearly independent. Otherwise an outgoing finite sum of point sources at \(-t_j\) has zero far field. Rellich's lemma and unique continuation on \(\mathbb R^3\setminus\{-t_j\}\) make the sum zero away from its poles. Its singularity at each pole isolates the corresponding coefficient.

This gives two consequences for finite displacement tests.

1. For any \(m\ge2\), the Hermitian matrix \([16\pi^2 W(t_i,t_j)/(2ikI)]_{ij}\) has exactly \(m-1\) positive and one negative eigenvalue. Its positive term \([\phi(t_i-t_j)]_{ij}\) is a strictly positive Gram matrix by independence and full support of \(\mu\). Subtracting the rank-one plane-wave Gram matrix preserves positivity on a hyperplane. The zero diagonal of the difference makes its trace zero, hence the final eigenvalue is strictly negative.
2. At the hypothetical nested match, take any finite family of distinct nonzero feasible displacements. The corresponding traces \(U_C(\,\cdot+t_j)|_{\partial D}\) are linearly independent over \(\mathbb C\). Indeed, if a linear combination with coefficients \(a_j\) vanishes, exterior uniqueness makes the same combination equal to \(bU_D\) outside \(D\), where \(b=\sum_j a_j e^{ikd\cdot t_j}\). Its far field gives \(F(\theta)(\sum_j a_je^{ik\theta\cdot t_j}-b)=0\). The exponential sum vanishes after subtraction of \(b\) on the full sphere by analyticity, and the first result applied also to \(t=0\) gives all coefficients zero. Feasibility holds on a neighborhood of zero, so arbitrarily many independent such traces exist. The finite-dimensional bounded paired space in the cited wall-tensor note imposes both wall traces to be zero at the **same fixed pair**. This explains why its finite dimension never supplies a linear dependence for this translation orbit.

## A physical first-contact check independent of equality

Take sound-soft balls \(C=B_a,\ D=B_b\), \(0<a<b\), and \(t_*=(b-a)e_1\). The two spheres touch internally at one point after the shift. At zero frequency the true normalized total fields are \(U_a(x)=1-a/|x|\) and \(U_b(x)=1-b/|x|\). The derivative from the solid to the fluid on \(\partial B_b\) is \(1/b\). Newton's spherical mean identity gives
\[
 \int_{|x|=b}U_a(x+t_*)\,\partial_\nu U_b(x)\,dS
  =\frac1b\int_{|x|=b}\left(1-\frac a{|x+t_*|}\right)dS
  =4\pi(b-a)>0.
\]
The same integral with the physically complex plane-wave fields and the conjugated outer conormal is nonzero at all sufficiently small positive \(k\). To justify the limit for these balls, the Helmholtz single-layer trace converges in operator norm from \(H^{-1/2}\) to \(H^{1/2}\) to the invertible Laplace single-layer trace in dimension three. Smooth sphere and plane data give convergence in higher Sobolev norms by the same elliptic inverse argument. Thus the total-field and conormal traces converge uniformly on the compact sets used here, including contact from the exterior side. This example tests a deduction made solely from first-contact geometry. The balls do not have the same scattering column.

The result determines the full real nodal set of the genuine displaced Wronskian and the configuration-space wall integrals at a hypothetical nested match. A derivation from the original matching assumption of any further zero at a nonzero feasible displacement would itself exclude that pair. The known simultaneous Dirichlet condition holds only at the original position, and (5) describes exactly what replaces it throughout the translated configurations. The fixed-pair uniqueness conjecture remains open.
