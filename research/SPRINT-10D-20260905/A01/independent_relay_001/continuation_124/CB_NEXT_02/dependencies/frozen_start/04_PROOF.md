# Complete proof

## 1. Conventions and the exact full source

Use s(r omega)=exp(ikr)f(omega)/r+O(r^-2); the fundamental solution is Phi=exp(ik|x|)/(4pi|x|), so (Delta+k^2)Phi=-delta_0. This differs by a factor4pi from project conventions that put4pi in the denominator of the farfield expansion. No source amplitude is rescaled.

Write K=kR and t=d.x/|x|. The complete sphere field is
U_R(x)=sum_(l>=0) (2l+1)i^l [j_l(k|x|)-j_l(K)h_l^(1)(k|x|)/h_l^(1)(K)] P_l(t).
Its incident series is exactly exp(ik d.x). Every angular degree is retained. Zonal symmetry is a consequence of the actual sphere and incident; subsequent translations need not be axisymmetric.

Here j_l,y_l are the real spherical Bessel solutions and h_l=j_l+i y_l. The Wronskian j_l y_l'-j_l' y_l=1/x^2 shows h_l(K)!=0 for positive real K. To verify the Wronskian, the radial equation makes it C/x^2 and the leading terms j_l~x^l/(2l+1)!!, y_l~-(2l-1)!!x^(-l-1) give C=1.

For completeness the tail and continuation estimates used below do not require a finite truncation. Put D_l=(2l-1)!!, d_l=(2l+1)!!. The regular Frobenius series has
j_l(x)=x^l/d_l sum_(n>=0) b_n x^(2n),
b_0=1, b_n=-b_(n-1)/[2n(2l+1+2n)].
Therefore |sum b_n x^(2n)|<=exp(|x|^2/[2(2l+3)]).
The singular solution has
y_l(x)=-D_l x^(-l-1) sum_(n>=0) a_n x^(2n),
a_0=1, a_n=a_(n-1)/[2n(2l+1-2n)].
No denominator is zero. The series converges everywhere after the displayed singular factor, by the ratio test. It is the y_l solution: its leading term is correct and its parity is (-1)^(l+1), opposite to the regular solution, so a regular addition is excluded. For l>=1 and every n>=1,
2n|2l+1-2n|>=2l.
For 1<=n<=l this follows from concavity of n(2l+1-2n) and its endpoint minima; for n>=l+1 it follows directly from n(2n-2l-1)>=l+1. Hence, for |x|^2<2l,
|sum_(n>=1) a_n x^(2n)|<=|x|^2/(2l-|x|^2).
In particular at fixed K and sufficiently large l, |y_l(K)|>=D_l K^(-l-1)/2. At each fixed complex annulus 0<m<=|x|<=M the same series bounds y_l from above by C D_l m^(-l-1), and bounds j_l by C M^l/d_l. Combining these estimates gives, with constants depending on the annulus and K,
|j_l(K)h_l(x)/h_l(K)| <= C L^l/d_l.
Legendre polynomials on a bounded complex t-set have a geometric upper bound; this follows directly from their finite coefficient formula. Thus the full scattered series converges normally in a complex neighborhood of every real compact set disjoint from0. Termwise derivatives of every finite order are lawful there by the same larger-neighborhood bound. This proves the auxiliary analytic continuation used here, including a two-sided collar of the sphere; it is not an assumed physical continuation through an unknown material.

The outgoing behavior is also complete. The finite formula
h_l(x)=(-i)^(l+1) exp(ix)/x sum_(n=0)^l i^n (l+n)!/[n!(l-n)!(2x)^n]
shows that on real r>=r0>0 its polynomial sum in1/(kr) is dominated by its absolute sum at kr0. In reverse order, the ratio of its (l-m)-coefficient times (kr0)^m to its l-coefficient is at most (2kr0)^m/m!; therefore that sum is at most exp(2kr0)D_l(kr0)^(-l). Multiplying by j_l(K)/h_l(K) leaves a normally summable factorial majorant. For the first radial radiation derivative, the same argument adds a factor at most l+1. Every fixed angular derivative order is controlled by the bounded-complex-angular majorant and Cauchy estimates already given above; its bound may depend on the derivative order, and no single l+1 bound is asserted for all orders. One can take the farfield limit term by term:
f_R(omega)=(i/k)sum_(l>=0)(2l+1)j_l(K)P_l(d.omega)/h_l(K).
It is smooth, indeed analytic, and depends only on d.omega. It is nonzero: otherwise orthogonality forces every j_l(K)=0, whereas the regular-series bound gives j_l(K)>0 for all sufficiently large l. The normal q(nu)=partial_r U_R(R nu) is analytic and has coefficients
q_l=-i(2l+1)i^l/[kR^2 h_l(K)].
In particular q_0=exp(-iK)/R!=0. There is consequently a point nu0 with q(nu0)!=0 and a_n=a.nu0!=0: the open set where q is nonzero cannot be contained in a great circle.

## 2. Source, radiation and domain bookkeeping for the translations

Since a.d=0, p(x+epsilon a)=p(x-epsilon a)=p(x). Hence W_(epsilon,c)-p is outgoing outside the two shifted singular points, for EVERY complex c. It solves homogeneous Helmholtz wherever x+epsilon a and x-epsilon a are nonzero. Its farfield is
f_(epsilon,c)(omega)=[c exp(i tau)+(1-c)exp(-i tau)] f_R(omega),
tau=k epsilon a.omega.
This uses the entire response, not finitely many spherical harmonics.

If a compact smooth source representation is desired, choose a smooth cutoff chi which is0 on a small ball and1 outside a slightly larger ball. Then chi s_R is a globally smooth outgoing field and its Helmholtz source is
(Delta+k^2)(chi s_R)=2 grad chi.grad s_R+(Delta chi)s_R.
It is supported in the CLOSED transition annulus, which can be strictly inside the prospective material. The full source, including both terms and both translated copies, is retained; it is not independently selectable physical loading. The proof itself only needs the explicit punctured-space fields.

If a bounded open E contains0 and all its boundary is outside the closed ball of radius R-delta, then it contains that ball: otherwise a segment starting at0 and ending at an omitted point would have a first boundary exit in the ball. Choose epsilon0 so |epsilon| |a|<R-delta and with strict clearance. Then both singularities lie in E. Thus W is defined in E's entire own exterior; no unknown field is evaluated in another solid. If its full boundary trace is zero and its exterior is connected, W is the actual original-p solution by outgoing Dirichlet uniqueness. A quick proof of that uniqueness is to subtract two solutions, use the imaginary part of the exterior Green identity to obtain k||f||_2^2=0, use the full outgoing spherical expansion outside an enclosing sphere to get zero there, and then unique continuation in the connected exterior. No interior nonresonance is used.

## 3. Exact optical test for all complex weights

Every actual sound-soft original-p field with the convention above obeys
Im f(d)=k||f||_2^2/(4pi).
Here is the normalization check. On a large sphere Green's identity for U and its conjugate has zero inner-boundary term, and
int(U partial_r conjugate(U)-conjugate(U)partial_r U)=0.
The outgoing-outgoing term tends to -2ik||f||_2^2. The two incident-scattered terms have sum 4pi(f(d)-conjugate(f(d)))=8pi i Im f(d). To justify these limits without assigning an L2 norm to an incident delta, expand the outgoing field through order r^-2 with smooth angular coefficients using Green's representation on a fixed enclosing sphere. The elementary angular integration-by-parts formula
int_S2 exp(i t d.omega)H(omega)domega
 =2pi[exp(it)H(d)-exp(-it)H(-d)]/(it)+O(t^-2)
applies to each smooth coefficient. It follows by first integrating over azimuth, then integrating the resulting smooth function of d.omega by parts; the polar averages are smooth at the endpoints. Subleading terms are o(1). These calculations also follow directly from the normally convergent series for U_R. This gives the displayed identity, including its sign and factor.

Set w=2c-1, so the multiplier is cos tau+i w sin tau. Reflection omega -> omega-2(a.omega)a/|a|^2 preserves d.omega and |f_R|^2, while reversing tau. The cross term in the squared modulus is odd. Thus
||f_(epsilon,c)||_2^2-||f_R||_2^2=(|w|^2-1)J_epsilon,
J_epsilon=int_S2 sin^2(k epsilon a.omega)|f_R(omega)|^2 domega.
For epsilon!=0, J_epsilon>0. Indeed f_R is nonzero on an open patch, and the zero set of sin(k epsilon a.omega) has empty interior. Also f_(epsilon,c)(d)=f_R(d). Since f_R itself is physical, the optical identity for a proposed physical f_(epsilon,c) forces |w|=1. This excludes all weights off that circle globally, but gives no sufficiency on it. Optical averaging and tangent consequences are established predecessor tools; this part is not advertised as a new theorem about obstacles.

## 4. Uniform real-wall test on the entire conservation circle

Write w=exp(i phi), phi modulo2pi. Fix the point nu0 from section1, and write q=q(nu0), a_n=a.nu0, alpha=arg q. Define the REAL function
F(epsilon,phi,r)=Re[exp(-i alpha)W_(epsilon,(1+exp(i phi))/2)(r nu0)].
It is smooth in a fixed real parameter neighborhood for small epsilon and |r-R|, uniformly in the compact phi-circle, by section1. At epsilon=0, F is independent of phi, F(0,phi,R)=0 and F_r(0,phi,R)=|q|>0. Choose delta>0 and then epsilon1>0 so throughout the closed parameter rectangle F_r>=|q|/2 and the values at r=R-delta and R+delta have opposite signs, uniformly in phi. Thus F has exactly one real root r(epsilon,phi) in that interval. It is smooth and periodic in phi by the scalar implicit-function theorem, or directly by differentiating the strictly monotone root equation.

Let g(epsilon,phi) be the imaginary part of the same phased W evaluated at this root. On the sphere all tangential derivatives of U_R vanish, so D_a U_R=a_n q at nu0. Differentiating the root equation gives
r_epsilon(0,phi)=-a_n cos phi,
g_epsilon(0,phi)=|q| a_n sin phi.

There are exact endpoint cancellations, not just first-order ones. At phi=0 the field is U_R(x+epsilon a); at phi=pi it is U_R(x-epsilon a). Their zero spheres meet the fixed ray at
r_+(epsilon)=-epsilon a_n+sqrt(R^2-epsilon^2(|a|^2-a_n^2)),
r_-(epsilon)=+epsilon a_n+sqrt(R^2-epsilon^2(|a|^2-a_n^2)).
For small epsilon these lie in the uniform interval and hence coincide with its unique real roots. Consequently g(epsilon,0)=g(epsilon,pi)=0 for every such epsilon, and g(0,phi)=0 for every phi.

These exact zeros permit a UNIFORM division at both translation limits. First
g(epsilon,phi)=epsilon g1(epsilon,phi),
g1(epsilon,phi)=int_0^1 g_epsilon(s epsilon,phi)ds.
The smooth g1 vanishes at phi=0,pi for every epsilon. Away from these points let H=g1/sin phi. Near0 divide g1 by phi using the integral of its phi derivative and then divide by sin phi/phi, which is smooth and nonzero; do the same near pi. These definitions agree and produce a smooth periodic H on the whole compact circle. At epsilon=0,
H(0,phi)=|q|a_n
also at the removable points. Uniform continuity now gives, after reducing epsilon0,
|H(epsilon,phi)|>=|q a_n|/2 for all phi.
Therefore
g(epsilon,phi)=epsilon sin phi H(epsilon,phi)
is nonzero for 0<|epsilon|<epsilon0 and phi not0 orpi. This remains true for parameter choices phi=phi(epsilon) approaching either endpoint at any rate. No unbounded division by sin phi, no fixed-weight-only asymptotic, and no claim of a uniform numerical residual gap is used.

Every COMPLEX zero on this ray in the interval must first be the unique real root of F. The preceding calculation rules it out for every conservation-circle weight other than w=+/-1.

## 5. Whole boundary, converse and exact limitations

Shrink delta<R/4 and epsilon0 further so the two source points have clearance inside B_(R-delta), and |epsilon||a|<delta/2. If a bounded open E contains0 and its entire boundary lies in the annulus, its initial ray from0 in direction nu0 has a finite positive first exit r*nu0 on its boundary. Its radius belongs to the annulus. Whole zero trace would contradict section4 for any nontranslation conservation-circle weight. Section3 already excludes all other weights when E is a legal smooth material with connected exterior. Thus c=0 or1 is necessary.

For c=1 the material is B_R(-epsilon a); for c=0 it is B_R(+epsilon a). Both contain0, have their whole boundary in the annulus, and are smooth ball-like CB and SC materials with connected exterior. Their actual field is precisely the corresponding translate because the unit plane is unchanged. These establish the converse for existence of ONE wall only. The proof does not show their farfields are equal to one another; it produces no counterexample pair.

All statements involve a fixed k,d and original unit p. No shell eigenmode, arbitrary physical loading, finite-mode approximation, normal-zero division, analytic continuation through an unproved fluid domain, or reduced topological hypothesis is substituted. The conclusions concern this entire two-translation source family and this nearby wall region. They are neither a full-CB uniqueness theorem nor a claimed new attained matching region.

