# Annular repair and the actual outgoing kernel: downstream author research

This file is outside req1. It records executed derivations, not a nonlinear existence theorem. The exact all-mode first field and both velocities are retained. No arbitrary load or finite truncation replaces them.

## 1. What the fixed-disc test actually says

The new submitted tail asymptotic concerns the actual h_a, and the essential singularity concerns dot T, the derivative of a composed geometric Schwarz map. It does not concern the singularities of the scattered field. In particular, a physical outgoing field is allowed to have sources anywhere strictly inside the inner obstacle. Iteration to the contraction point 0 is an unnecessarily strong sufficient construction, not a physical admissibility condition. Rejecting that construction does not reject an annular inverse.

The apparent common-disc obstruction can also be seen in the cohomological equation. If T_t(w)=lambda w+t g(w)+..., lambda=q^2, a coordinate change w+t psi(w) has first conjugacy equation
psi(lambda w)-lambda psi(w)=-g(w)+lambda_1 w.
For Laurent index n!=1, psi_n=-g_n/(lambda^n-lambda); the n=1 term is absorbed by lambda_1. For negative n, the denominator grows geometrically, so this equation suppresses, rather than enlarges, the negative Laurent tail. It has a holomorphic solution on C minus {0} for the actual factorial tails. It does not produce a map univalent on a common punctured neighborhood for fixed t. This direct repair test is why no physical exclusion is inferred from the submitted essential singularity.

## 2. Exact annular coordinate velocity for BOTH actual walls

Let A_n,B_n be the Laurent coefficients in S, so h_a(cos theta)=A_0+2 sum_(n>=1) A_n cos(n theta), and likewise h_b with B_n. They are real. Use the normalized reference annulus q<|w|<1 and write a physical meridian map
Phi_t(w)=b w+t V(w), V(w)=w sum_(n in Z) v_n w^n.
Allow the inner reference radius q_t=q+t ell to vary; keep the outer reference radius 1. Define
v_0=B_0, ell=(A_0-q B_0)/b,
v_n=2(B_n-q^(n-1) A_n)/(1-q^(2n)),
v_-n=2(q^(n-1) A_n-q^(2n) B_n)/(1-q^(2n)), n>=1.             (A)
Then v_n+v_-n=2B_n and q^(n+1)v_n+q^(1-n)v_-n=2A_n. Taking real parts of e^(-i theta)V(r e^(i theta)) proves that the outer and inner normal velocities are EXACTLY h_b and h_a, respectively, the latter including the constant b ell from q_t. The mean constraint is not silently discarded. Tangential velocities are simply the reparametrization supplied by the conformal map.

Both Laurent tails in (A) are factorially bounded; hence V is holomorphic on C minus {0}, with real Laurent coefficients. Its negative coefficient v_-n has leading term 2q^(n-1)A_n, so its factorial scale is b/2, even though the inner wall velocity has scale C/2. The positive tail is bounded by the outer factorial bound plus the same suppressed inner term. This is a concrete coordinate repair, not proof of a field correction.

For every FIXED compact annulus r_0<=|w|<=r_1 with 0<r_0<q<1<r_1, V and all derivatives are bounded on a slightly larger annulus. The difference quotient |V(w)-V(z)|/|w-z| is bounded there: use a derivative bound for nearby pairs in small discs and compactness for separated pairs. Thus Phi_t is injective on that annulus for sufficiently small |t|, since its difference quotient is b+t times the quotient of V. Its derivative is nonzero as well. Real coefficients imply Phi_t(bar w)=conjugate(Phi_t(w)). On the real meridian axes its imaginary part has the form y times a positive analytic function near t=0. Therefore the images of the two circles, revolved around the Z-axis, are real analytic embedded walls near the two spheres. The pole neighborhoods are regular: real part is even and imaginary part odd in the local polar angle, with nonzero first transverse derivative. They bound admissible balls for sufficiently small t. Their first normal velocities are the complete prescribed ones. No zero-trace property is asserted at t!=0.

This positive annular construction refutes any attempted inference that the essential singularity of dot T by itself prevents an admissible geometric continuation. The permitted t interval depends on the chosen compact annulus. There is no exchange of radius and parameter quantifiers. No globally univalent conformal map of the whole exterior is claimed.

## 3. The exact PDE after this repair, including the axis

Write w=s+i y, Phi=X+i Y, and U(X,Y) for an axisymmetric physical field. Set u(s,y)=U(X(s,y),Y(s,y)). Since Phi is conformal in the meridian plane, the ORIGINAL three-dimensional Helmholtz equation becomes
u_ss+u_yy+(Y_s/Y)u_s+(Y_y/Y)u_y+|Phi'|^2 u=0,
equivalently div(Y grad u)+Y |Phi'|^2 u=0.                    (B)
This follows by the chain rule: the planar Laplacian acquires |Phi'|^-2 and U_Y=|Phi'|^-2(Y_s u_s+Y_y u_y). The original axisymmetric term Y^-1 U_Y is retained.

Because Phi has real coefficients, Y=y A(s,y^2) with A positive and analytic near the real shell. Consequently
Y_s/Y=A_s/A, Y_y/Y=1/y+A_y/A.
The last ratio A_y/A is odd in y and equals y times an analytic function of s,y^2. On axisymmetric functions even in y, equation (B) is the standard regular three-dimensional axisymmetric operator plus analytic lower-order terms; the apparent 1/y term is its usual cylindrical coordinate expression. The axis cannot be discarded as an unimportant isolated set.

In independent characteristic variables xi,eta, physical coordinates are Phi(xi),Phi(eta), and (B) reads
4u_xi,eta - 2[Phi'(eta)u_xi-Phi'(xi)u_eta]/[Phi(xi)-Phi(eta)]
 + Phi'(xi)Phi'(eta)u=0.                                    (C)
At Phi=bw this is 4u_xi,eta-2(u_xi-u_eta)/(xi-eta)+b^2 u=0. Before scaling, the original formula is 4U_xi,eta-2(U_xi-U_eta)/(xi-eta)+U=0. A square-root gauge removes first derivatives away from the axis but creates the potential 1-1/(xi-eta)^2; it therefore does not license use of an entire-coefficient two-dimensional Riemann kernel through the axis.

The incidence in phase017 (I) is already entire in physical space and equals the coefficient-one plane at t=1. Composing it with Phi on this annulus preserves the correct local PDE pullback, but does not impose the missing second zero wall. A meridian conformal map defined only on an annulus also does not turn a local solution of (B) into a globally outgoing physical solution. One can extend the associated small real displacement smoothly with a cutoff to a global axisymmetric diffeomorphism equal to the identity far away; this introduces the corresponding variable coefficients outside the annulus, and radiation must still be imposed. Solving a bounded-shell Dirichlet problem without that exterior condition is the previously excluded surrogate.

## 4. Source-contour calculation and its precise limit

For physical meridian target (Z,rho), source (Z',rho'), and azimuth phi, set
D(phi)=(Z-Z')^2+rho^2+rho'^2-2rho rho' cos phi.
The actual outgoing ring kernel is the azimuthal integral of exp(i sqrt(D))/(4 pi sqrt(D)), with the branch fixed by positive real distance on real separated points. The sign convention for the fundamental solution is immaterial to the singular set, but the outgoing exponential is not changed.

With xi=Z+i rho, eta=Z-i rho, xi'=Z'+i rho', eta'=Z'-i rho', its endpoint factors are EXACTLY
D(0)=(xi-xi')(eta-eta'),
D(pi)=(xi-eta')(eta-xi').                                    (D)
Under a common univalent meridian map Phi they become products of differences of Phi at the corresponding arguments. On a fixed compact annulus where Phi_t is univalent,
[Phi_t(z)-Phi_t(z')]/(z-z')
extends across the diagonal to Phi_t'(z), is bounded away from zero, and is analytic in t and its arguments. Hence endpoint collision divisors in (D) are unchanged under this deformation. This is a positive geometric fact on actual coupled contours, not an arbitrary kernel counterexample.

Away from those divisors, a LOCAL branch of the ring integral can be continued by deforming the azimuth contour whenever its square-root zeros do not pinch that contour. At a fixed real separated source/target pair the distance has a positive minimum, so uniform compactness supplies such a local parameter neighborhood and a directly bounded outgoing kernel, with derivatives. The exact endpoint calculation does NOT, by itself, provide a single choice of cycles through the entire complexified source/target family. Zeros at intermediate phi may cross a chosen contour; branch selection and cycle deformation have to be proved, not identified with the absence of endpoint collisions.

More importantly, even a kernel continuation does not yet prove the density/source estimate required for the inverse. The density here must be the actual normal-derivative source or an exactly equivalent outgoing representation of the physical field. Its continuation and all-mode bounds on the deformed contour are not established by the geometry of (D). Replacing it by an arbitrary smooth or analytic prescribed density would repeat a previously rejected implication.

## 5. Primary-source comparison and the first failed application

Savina, arXiv:1009.1262, Theorem 3.1 and proof sections 4.1--4.5 were read in full. The construction splits the fundamental solution, builds reflected Cauchy-Goursat kernels by Volterra equations, and deforms contours; it retains an integral correction. Its local nonsingular complexified curve and coefficient domains are essential. The axially symmetric coefficient 1/rho and the continued density above are not supplied by that theorem. We do not import its point-reflection exclusions as physical exclusions, nor assume that an individual integral vanishing would force its integrand to vanish.

Colton, Glasgow Math. J.18 (1977),125--130, DOI 10.1017/S0017089500003165, Theorems 1--2 and their complete proofs were read. The radial Volterra transmutation proves a spherical reflection domain and relates Helmholtz continuation to harmonic continuation in a starlike exterior. It uses a spherical zero wall or prescribed sphere trace. Applying it after Phi would change the operator to (B), so the original radial kernel cannot be silently reused.

Conway--Cohl, arXiv:0910.1193, equations (2)--(27) and their derivation were read. Their ring integral gives (D) directly; no hypergeometric continuation or global density theorem is imported. Their normalization of the fundamental solution has the opposite sign because they use a positive delta on the PDE right side.

Epstein--Greengard--Hoskins--Jiang--Rachh, arXiv:2409.06988v2, definitions 1--6, Theorem 1, Lemmas 2--8 and the core compactness/injectivity proofs were inspected. The analytically continued density result uses a compact perturbation of a half-plane, monotone complex tails with a square-root branch of controlled sign, weighted outgoing decay, and a kernel that vanishes when both arguments lie on the flat tails. Their C^(alpha,beta) space is a weighted space on those particular complex tails, not an arbitrary analytic-wall space. The closed two-wall annulus has neither these flat tails nor their vanishing kernel block. The step that would apply their compactness/right-inverse argument to (N) is unsupported. This is missing applicability evidence, not a counterexample to their theorem or to our physical continuation.

The executable repair suggested by these proofs is narrower than a global Schwarz iteration: formulate a density estimate on a FIXED annulus containing the actual real walls and a source surface strictly inside the inner obstacle, use (D) to select outgoing ring-kernel cycles, and prove bounded invertibility for the actual coupled residual with finite entire-incidence controls. It must include axis regularity, the nonlocal correction, all signed normal sources and the real-wall constraint. The current calculations establish the characteristic geometry and its actual first-field tail, but do not establish that density estimate. Thus they do not turn the base inverse into a nonlinear inverse.

## Checkpoint boundary

The common finite-pole disc construction fails for the actual first field, while an annular geometric repair remains possible and has been explicitly executed to its exact PDE and source-kernel test. No actual density singularity, nonlinear wall pair, or general pair exclusion is proved. This is a researched limitation of the selected construction with a specific remaining estimate, not a claim that every route is exhausted.

Exactly one first open physical arrow: a nonzero-parameter real-wall/outgoing solution of the coupled two-wall equation (N), or a justified coupled replacement preserving the prescribed full first field and globally entire incidence. The coefficient-one plane endpoint remains downstream.
