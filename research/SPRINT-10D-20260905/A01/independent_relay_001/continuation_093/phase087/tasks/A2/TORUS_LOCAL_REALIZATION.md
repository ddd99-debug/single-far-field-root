# Actual axisymmetric torus scattering as a local illumination device

Author: C093 A2. RH_MODE=RETHLAS_ONLY. Requested model gpt-6-astra/ultra; effective backend UNKNOWN. This is a new author-side physical bridge derivation, not an independently verified original counterexample. Only the axisymmetric sector is claimed. The original problem remains unresolved. First draft 2026-10-01 13:04 UTC.

## Exact proposed scoped statement

Fix the original k>0 and rotate coordinates so that the original incidence is p(x)=exp(ik z), with coefficient one. Let K be any fixed compact subset of C^3. Enlarging K slightly when derivative estimates are wanted is understood. Let

 B_beta(x)=J_0(k sin(beta) sqrt(x_1^2+x_2^2)) exp(ik cos(beta) x_3),  0<beta<pi.

The displayed expression is entire: the J_0 power series makes it a single-valued entire function of x_1^2+x_2^2. For any finite list of fixed beta values, arbitrary bounded continuous coefficient functions z_j(lambda) on a compact parameter space can be realized, to any prescribed positive error in the holomorphic sup norm on K, as the scattered part of the ACTUAL sound-soft solution for p on a finite union C_lambda of coaxial circular solid tori. All torus tube radii are fixed positive numbers. Their center-circle distances are sufficiently large finite numbers, varying continuously with lambda. The same family has a local AXISYMMETRIC outgoing Green correction bounded by a quantity tending to zero on K x K as the distances grow. The coefficient functions may be periodic; the torus family then is periodic as well.

The claim is approximation of full local analytic fields and the actual projected Green operator. It is not exact far-field matching and does not itself supply either of the two required whole zero walls. No prescribed layer density is an input. Sections 1--8 provide the proposed proof; section 9 identifies the distinct nonlinear return still needed.

## 1. Fixed finite geometry and the actual combined-field equation

For beta in (0,pi), R>0, and a fixed cross-section disk B={u^2+v^2<a^2}, define

 T(R,beta,a) = {((R sin(beta)+u) cos(phi),(R sin(beta)+u) sin(phi),-R cos(beta)+v): (u,v) in B, phi in R/(2pi Z)}.

For R sin(beta)>a this is a bounded smooth solid torus. Its outward normal at the surface is (n_u cos(phi),n_u sin(phi),n_v), and its area element is (R sin(beta)+u) ds dphi, where ds is arclength on Gamma=boundary B. A finite collection with distinct meridian centers separated by order R has disjoint closures for large finite R. Its exterior is connected: the meridian half-plane minus finitely many disjoint closed disks lying away from the axis is path connected, and rotating meridian paths gives paths in the three-dimensional exterior. Adding a bounded local ball or either of two local ball-like materials still leaves that exterior connected when the tori lie outside the containing ball.

Use Phi_3(x,y)=exp(ik|x-y|)/(4pi|x-y|), eta>0 fixed, and the actual combined potential D-i eta S. Its exterior Dirichlet trace is

 A_R sigma=(1/2 I+K_R-i eta S_R)sigma.

The density solves A_R sigma=-p|boundary C. Rotation invariance and uniqueness imply that the physical solution is axisymmetric. We therefore solve on X=product_j C(Gamma_j), with its maximum sup norm. This is an invariant subspace of the genuine three-dimensional operator, not an averaged substitute incidence. Once a density solves its trace equation, the combined potential is an actual outgoing solution with the required whole boundary value. Uniqueness of the exterior Dirichlet scattering problem identifies it with the physical scattered field.

## 2. Exact same-torus kernel, including its diagonal

Write A=R sin(beta), rho=A+u, rho'=A+u', z=-R cos(beta)+v, z'=-R cos(beta)+v',

 delta=|(u,v)-(u',v')|, b=sqrt(rho rho').

For observation azimuth zero, source azimuth phi, the distance is

 r(phi)^2=delta^2+4b^2 sin^2(phi/2).

The axisymmetric single-layer kernel, with respect to ds', is EXACTLY

 K^S_R(s,s') = rho'/(2pi b) J_b(delta),
 J_b(delta)=integral_0^(2b) exp(ik sqrt(delta^2+t^2))/sqrt(delta^2+t^2) * (1-t^2/(4b^2))^(-1/2) dt.       (2.1)

The coefficient follows by taking phi in [-pi,pi] and substituting t=2b sin(phi/2). The infinite-line counterpart is

 J_infty(delta)=integral_0^infty exp(ik sqrt(delta^2+t^2))/sqrt(delta^2+t^2) dt,
 Phi_2(delta)=J_infty(delta)/(2pi)=i H_0^(1)(k delta)/4.       (2.2)

The integral is understood as an improper oscillatory integral for delta>0. One can identify it without importing a ring approximation: integrate Phi_3 along an infinite straight direction with an outgoing exponential regulator, apply Delta_2+k^2 to the integral, and pass to the outgoing limit. Its logarithmic singularity is -(2pi)^(-1) log(delta), and the outgoing radial ODE fixes the unique Hankel solution in (2.2). The logarithmic coefficient also follows directly by integrating 1/sqrt(delta^2+t^2) on a fixed short interval. As an independent normalization check, t=delta sinh(s) turns J_infty into integral_0^infty exp(ik delta cosh(s)) ds; the two real formulas in NIST DLMF 10.9.9, valid for k delta>0, give exactly (pi i/2)H_0^(1)(k delta). Source https://dlmf.nist.gov/10.9 (paper_id DLMF; formula_id 10.9.9; no arXiv id). No thin-torus theorem is invoked by this elementary identity.

Here is the required norm-level estimate, with k fixed and 0<=delta<=D fixed:

 E_b(delta)=J_b(delta)-J_infty(delta),
 |E_b|+|partial_delta E_b|+|partial_b J_b| <= C b^(-1/2).       (2.3)

At delta=0 the first difference and its first delta derivative are interpreted by their continuous limits. Neither individual J is finite there. No assertion of infinite smoothness at that diagonal is made: smaller terms such as b^(-2) delta^2 log(delta) are present.

Detailed elementary proof of (2.3): put L=sqrt(b), increasing b so L>2D+2. For 0<=t<=L, the weight differs from one by at most C t^2/b^2. The absolute integral of this difference against 1/sqrt(delta^2+t^2) is at most C L^2/b^2=C/b. Its delta derivative is bounded using

 |partial_delta(exp(ik r)/r)| <= C delta(1/r^2+1/r^3),  r=sqrt(delta^2+t^2).

Multiplication by t^2/b^2 makes the integral uniformly bounded, including delta=0; the resulting bound is at most C(L+log(2+L))/b^2, hence smaller than C b^(-1/2). For the infinite tail t>=L, the phase derivative t/sqrt(delta^2+t^2) is bounded away from zero. One integration by parts, with amplitude 1/sqrt(delta^2+t^2), gives an O(1/L) bound. Its delta derivative is absolutely integrable and also O(1/L).

For the weighted tail L<=t<=b, the same integration by parts applies, since the weight and its derivative have uniformly bounded variation there and amplitude O(1/t). The endpoint and variation terms are O(1/L). For b<=t<=2b put t=2b sin(theta), theta in [pi/6,pi/2]. The amplitude is 2b/sqrt(delta^2+4b^2 sin^2(theta))=O(1), with bounded variation. The phase derivative has magnitude at least c b(pi/2-theta) away from the endpoint, and the second derivative is O(b). Split off the interval pi/2-theta<=b^(-1/2); its absolute contribution is O(b^(-1/2)). Integrate by parts on the remainder. The endpoint term and the integral of |phase''|/|phase'|^2 are O(b^(-1/2)); the amplitude derivative term is no larger. This proves the bound on E_b. The delta derivative of the weighted tail is absolutely O(1/L) before the final endpoint and O(1/b) at that endpoint, using the displayed derivative formula, which proves the second bound.

For clarity, differentiating a singular moving endpoint is avoided for the last estimate. In theta coordinates the complete derivative is the convergent integral

 partial_b J_b = integral_0^(pi/2) exp(ik r) [2 delta^2/r^3 + 2ik(1-delta^2/r^2)] dtheta,
 r=sqrt(delta^2+4b^2 sin^2(theta)).                         (2.4)

On theta<=L/b the second term contributes O(L/b), and the integral of the first is O(1/b), since sin(theta) is comparable to theta. On the rest the bracket has bounded variation, uniformly in delta<=D, while the phase derivative is bounded below by c b cos(theta). Splitting off the same endpoint interval and integrating by parts proves O(b^(-1/2)). At delta=0 the integral must be taken as its delta-downarrow-zero LIMIT: its first term concentrates near theta=0 and tends to 1/b, rather than disappearing after pointwise substitution. This term was already included in the O(1/b) bound. The derivative of the finite part is therefore 1/b+2ik integral_0^(pi/2) exp(2ikb sin(theta)) dtheta. It obeys the same bound. All estimates are uniform for rho=A+O(1), rho'=A+O(1).

Thus

 K^S_R = (rho'/b) Phi_2(delta) + (rho'/(2pi b)) E_b(delta).

Since rho'/b=1+O(1/R), the difference from the two-dimensional single-layer kernel obeys

 |K^S_R-Phi_2| <= C[R^(-1/2)+R^(-1)(1+|log(delta)|)].        (2.5)

The double-layer source-normal derivative must account for the surface factor. Exactly,

 K^D_R = partial_(n') K^S_R - (n_u'/rho') K^S_R.            (2.6)

Here partial_(n') differentiates u',v' before restriction to Gamma. The identities

 partial_(n')(rho'/b)=(rho'/b)n_u'/(2rho'),
 partial_(n')b=b n_u'/(2rho'),
 |partial_(n')delta|<=C delta on Gamma x Gamma

give, by (2.3),

 |K^D_R-partial_(n') Phi_2(delta)| <= C[R^(-1/2)+R^(-1)(1+|log(delta)|)].       (2.7)

The last geometric estimate uses the quadratic contact of a smooth curve with its tangent; it is explicit for a circle. In particular partial_(n')Phi_2 is bounded at the diagonal up to harmless delta^2 log(delta) terms. The normal derivative of E_b is bounded by (2.3), not assumed smooth to all orders.

The logarithm is uniformly integrable on the fixed circle. Taking the absolute kernel integral therefore proves the ACTUAL operator estimates

 ||S_R-S_2||_(C->C)+||K_R-K_2||_(C->C) <= C R^(-1/2).       (2.8)

This is sufficient for the fixed-space inverse below. No unproved Sobolev or analytic norm convergence of torus densities is used.

## 3. The two-dimensional combined-field inverse and all torus interactions

On the fixed smooth circle Gamma, A_2=1/2 I+K_2-i eta S_2 is an automorphism of C(Gamma). Here are the usual ingredients in this specific setting. The logarithmic S kernel is compact on C: truncate the logarithmic diagonal, whose absolute integral is uniformly small, and approximate the remaining continuous kernel by finite-rank kernels. The same applies to K, whose diagonal is still weaker. Thus A_2 is Fredholm of index zero.

If A_2 sigma=0, the combined potential has outgoing zero Dirichlet trace in the disk exterior and hence vanishes there. For the disk, this exterior uniqueness follows directly by expanding on an enclosing circle in the outgoing Hankel modes; the imaginary boundary flux is the sum of their nonnegative squared amplitudes, while the zero inner boundary contributes no flux. The interior field w has trace w=-sigma, by the double-layer jump, and satisfies partial_n w=i eta w, by the single-layer normal jump. Green's identity gives 0=eta integral_Gamma |w|^2, so w and its normal derivative vanish on Gamma. Interior uniqueness from both Cauchy data (or the regular Bessel expansion in the disk) gives w=0 and sigma=0. This proves injectivity and therefore bounded invertibility. The potential jumps used here follow from their local logarithmic singularities; the smooth Helmholtz remainder has no jump.

For a finite torus collection choose R_j=c_j R+O(1), with beta_j fixed in (0,pi), c_j>0 fixed, and all pairs (c_j sin(beta_j),-c_j cos(beta_j)) distinct. In an off-diagonal block the source/target distance is

 r(phi)^2=rho_i^2+rho_j^2-2rho_i rho_j cos(phi)+(z_i-z_j)^2.

It is bounded below by cR. Its only azimuthal stationary points are phi=0,pi, where |r''| is comparable to R. After including the source area factor, both the S kernel amplitude and the D kernel amplitude are uniformly bounded with a fixed finite number of azimuthal derivatives. Splitting intervals of length R^(-1/2) around the two stationary points and integrating by parts on their complements, exactly as above, proves that each averaged cross kernel is O(R^(-1/2)), uniformly in the two meridian variables. The source normal differentiation in D only inserts bounded factors and preserves these estimates. Consequently every off-diagonal C->C block is O(R^(-1/2)). This includes all direct and repeated scattering; no ray shadow is dropped.

For A_0=diag(A_(2,j)) we now have

 ||A_R-A_0||_(X->X)<=C R^(-1/2).

For large finite R the Neumann series for I+A_0^(-1)(A_R-A_0) gives

 ||A_R^(-1)||<=2||A_0^(-1)||,
 ||A_R^(-1)-A_0^(-1)||<=C R^(-1/2).                       (3.1)

Thus resonant growth in other azimuthal sectors is irrelevant to this axisymmetric assertion. We do not claim a uniform full three-dimensional inverse. Use of the combined field avoids bare-single-layer interior resonance obstructions even within this sector.

## 4. The exact plane load and the local field coefficient

On torus j the ORIGINAL plane trace is exactly

 p|Gamma_j=exp(-ik R_j cos(beta_j)) exp(ik v).

Let sigma_j^0 be the fixed actual two-dimensional combined-field density satisfying A_(2,j) sigma_j^0=-exp(ik v). Equation (3.1) gives the complete coupled physical densities

 sigma_(R,j)=exp(-ik R_j cos(beta_j)) sigma_j^0 + O_X(R^(-1/2)).       (4.1)

For x in a fixed complex compact and y on torus j write e_phi=(cos(phi),sin(phi),0),

 v_phi=sin(beta)e_phi-cos(beta)e_z, omega_phi=-v_phi,
 y=R_j v_phi+u e_phi+v e_z.

The outgoing square-root branch is well defined for large R_j, and uniformly on that compact,

 |x-y|=R_j+sin(beta)u-cos(beta)v+omega_phi dot x+O(R_j^(-1)).

The plus sign follows from v_phi=-omega_phi. A rejected minus sign in the first handwritten display is preserved in the v1 file; every subsequent field coefficient there and here uses this corrected plus sign.

Hence Phi_3 has leading factor exp(ik R_j) exp(-ik omega_local dot s) exp(ik omega_phi dot x)/(4pi R_j), with omega_local=(-sin(beta),cos(beta)). The source-normal derivative inserts ik v_phi dot n to leading order. Combining this with the area factor and (4.1) gives

 s_(T_j)(x)=exp(ik R_j(1-cos(beta))) C_(beta,B) B_beta(x)+O_K(R^(-1/2)),

 C_(beta,B)=sin(beta)/2 integral_Gamma (ik v_local dot n-i eta) sigma^0(s) exp(ik v_local dot s) ds,
 v_local=(sin(beta),-cos(beta)).                            (4.2)

The azimuthal average is precisely B_beta, including all its angular modes. The bound is in the holomorphic sup norm on any fixed complex compact; source kernels there are O(1/R), source area is O(R), and density errors are O(R^(-1/2)). Their analytic target derivatives follow by Cauchy estimates on a slightly larger fixed compact. No analytic density estimate is needed.

An equivalent coefficient in terms of the ACTUAL two-dimensional total normal derivative q_B is

 C_(beta,B)=-(sin(beta)/2) integral_Gamma q_B(s) exp(-ik omega_local dot s) ds.       (4.3)

This follows from the exact exterior Green representation s_B=-S_2 q_B; matching its outgoing coefficient with that of the combined potential gives (4.3). It also proves that eta is only a representation parameter, not a physical control.

## 5. Nonzero coefficients from an actual fixed disk

For B the disk of radius a, expand the true incident exp(ik v) in polar Fourier modes. The scattered field in mode n is minus the incident regular coefficient times J_n(ka) H_n^(1)(kr)/H_n^(1)(ka). Taking the total normal derivative and using the Wronskian J_n H_n' - J_n' H_n=2i/(pi ka) gives

 q_n=-(2i/(pi a)) i^n exp(-in theta_d)/H_n^(1)(ka), theta_d=pi/2.

Fourier integration in (4.3), with theta_omega=pi/2+beta, gives the exact convergent coefficient

 C_(beta,a)=2i sin(beta) sum_(n in Z) [J_n(ka)/H_n^(1)(ka)] exp(in beta).       (5.1)

This includes every two-dimensional angular mode. As a decreases to zero,

 J_0(ka)/H_0^(1)(ka) = [1+(2i/pi)(log(ka/2)+gamma)+o(1)]^(-1),
 sum_(n!=0)|J_n(ka)/H_n^(1)(ka)|=O((ka)^2).

Here are details that prevent a nonuniform fixed-order asymptotic from being used in an infinite sum. Put z=ka. The regular series gives |J_n(z)|<=(z/2)^n exp(z^2/4)/n!. For 0<z<=1, J_n(z)>0 by its alternating decreasing series. The exact integer-order Y_n series consists of a negative finite sum whose first term is -(n-1)!(2/z)^n/pi, the nonpositive term (2/pi)log(z/2)J_n(z), and an infinite remainder. The latter has coefficients psi(m+1)+psi(n+m+1), of absolute value at most C(n+m+1). Its absolute size is at most C(n+1)(z/2)^n exp(z^2/4)/n!. Relative to the displayed negative leading term this is at most C(n+1)(z/2)^(2n)/(n!(n-1)!), uniformly bounded by C' z^2 for every n>=1. Thus, after fixing a small z0>0, |Y_n(z)|>=(n-1)!(2/z)^n/(2pi) for all n>=1 and 0<z<z0. Consequently

 |J_n(z)/H_n^(1)(z)| <= 2pi exp(1/4)(z/2)^(2n)/(n!(n-1)!),

whose sum is O(z^2). The exact Y_0 series gives the first displayed asymptotic. Its leading reciprocal-log term dominates O(z^2), so the complete sum in (5.1) is nonzero uniformly in beta before multiplication by sin(beta). For beta in any fixed compact subinterval of (0,pi), C_(beta,a) is therefore nonzero for every sufficiently small positive a. One fixes such an a ONCE. No collapsing tube is an endpoint; the small-radius limit only establishes a nonzero coefficient for a legal fixed finite tube.

For reproducibility these power series are NIST DLMF formulas 10.2.2, 10.2.3--4 and 10.8.1--2, with real positive z and integer n; H_n=J_n+iY_n. Formula 10.8.1 follows by inserting the J_nu series into Y_nu=(cos(pi nu)J_nu-J_(-nu))/sin(pi nu), taking the removable integer limit, and differentiating Gamma reciprocals. Its finite negative sum comes from the n reciprocal-Gamma zeros in J_(-nu). This supplies the derivation as well as the exact context of the cited formulas. Sources: https://dlmf.nist.gov/10.2 and https://dlmf.nist.gov/10.8 (paper_id DLMF; no arXiv id).

## 6. Continuous periodic real geometry controls; no free densities

Fix beta,a and m=|C_(beta,a)|>0. To realize any bounded continuous complex function z(lambda), choose an integer N with

 sup_lambda max(|Re z|,|Im z|)<2Nm.

Put alpha(lambda)=arccos(Re z/(2Nm)), gamma(lambda)=arccos(Im z/(2Nm)). Then

 z=Nm[exp(i alpha)+exp(-i alpha)+exp(i(pi/2+gamma))+exp(i(pi/2-gamma))].       (6.1)

Use 4N separate tori, N copies for each phase. The tube radius and beta are fixed; only R_j varies. Choose large reference radii R_j^base, separated by order R, such that k R_j^base(1-cos(beta)) is a multiple of 2pi. Their deviation from chosen distinct c_j R is bounded independently of R. If theta_j(lambda) is the relevant displayed phase, set

 R_j(lambda)=R_j^base+[theta_j(lambda)-arg C_(beta,a)]/[k(1-cos(beta))].       (6.2)

The argument of the FIXED nonzero C is chosen once. There is no argument of z and no phase unwrapping. Every radius is continuous; if z is periodic in lambda then the physical geometry is periodic. The offsets in (6.2) are bounded. Therefore every separation and operator estimate survives uniformly over the compact parameter set. Formula (4.2) and (6.1) realize z B_beta to O(R^(-1/2)). The complex coefficient is produced by real obstacle locations under the original plane; it is not a prescribed source density.

Repeat with a finite list of beta values, using distinct reference meridian centers for all tori. This proves the finite Bessel-beam synthesis part of the proposed statement.

## 7. Simultaneously small axisymmetric local Green backreaction

Let P_0 denote averaging over rotations about the z-axis. For complex local source y in a fixed compact, use the axisymmetric free incident kernel P_0 Phi_3(.,y). On each remote torus its sup norm is O(1/R), uniformly and holomorphically in y. The uniform physical inverse (3.1) gives densities O_X(1/R). Their combined potentials on a fixed complex target compact are O(1/R), by the same separated-kernel/area calculation as section 4. Hence the genuine axisymmetric Dirichlet Green correction satisfies

 ||P_0(G_(C_R)-Phi_3)P_0||_(holomorphic K x K)<=C_K/R.       (7.1)

The notation means the regular correction kernel, so it has no local source diagonal singularity. Derivatives in both local variables follow on smaller compacts by Cauchy estimates. This includes source-normal derivatives needed for local reflected layer operators. It DOES NOT assert unrestricted m!=0 Green control.

Any fixed finite regular spherical mode has O(1/R) values on the remote tori, since its degree is fixed and its physical radial factor j_l(k r) is O(1/r). The same argument therefore gives an O(1/R) local scattered perturbation for each such incident mode. In particular the historical finite regular incidence controls, if used later, retain their local values to this order. This statement does not yet prove the nonlinear inverse persists.

The stronger feedback form is also direct. If w is any axisymmetric outgoing field outside a fixed central sphere and its Cauchy data there are bounded by M, its Green representation gives O(M/R) values on every remote torus. The actual combined-field inverse and separated evaluation then give ||S_C[w]||_K<=C_K M/R on ANY prescribed fixed larger complex compact K. For the finite regular controls the same estimate follows from their real far-field decay. This supplies compact analytic feedback, not just the point-source Green test. The complete finite-projection formulation and real-infinity check for Q1,Q2 are in CONDITIONAL_TERMINAL_RETURN.md.

All physical maps depend continuously on the real radius parameters: split the averaged boundary kernels into an epsilon diagonal strip with uniformly small logarithmic absolute integral and its uniformly continuous complement, then apply the inverse resolvent identity. Separated target kernels are uniformly continuous on each fixed larger complex compact, and the central outgoing load is continuous through its fixed-sphere Green representation. Hence no discontinuous choice of physical density or scattering solution is hidden in the periodic geometry construction.

## 8. Approximation of the actual required auxiliary local load

An axisymmetric entire regular field with finite spherical degrees is a zonal smooth Herglotz integral of B_beta. This is the elementary plane-wave expansion integrated against the corresponding Legendre polynomial; it also follows by comparing the regular radial ODE and its leading Taylor coefficient. On a fixed complex compact, the integrand and every fixed target derivative are continuous uniformly in beta. Riemann quadrature therefore approximates its WHOLE analytic field, uniformly for bounded coefficient families, by finitely many B_beta with beta in (0,pi).

The original p=B_0 may likewise be approximated on that compact by B_beta with a small fixed positive beta. This uses continuity of the entire power series, not a change in the original illumination. One first chooses finitely many beta and coefficients to achieve the desired analytic error, then fixes tube radii and torus count, and only then takes the torus distances sufficiently large finite. The required field to synthesize is q_target-p, so the physical direct p is explicitly retained. Thus section 6 gives

 U_(C_lambda)[p]=p+s_(C_lambda)[p] approximately q_target(lambda)

in the chosen full analytic local norm, simultaneously with (7.1). All constants may depend on the chosen quadrature, tube radii and angular positions, but are finite and fixed before choosing R. A very small beta only increases the finite phase-displacement constant in (6.2); it does not invalidate the order of choices.

## 9. Scope, hostile tests, and the first original-target gap

The following repairs are included in the argument: actual combined-field densities instead of assigned densities; all same-torus near-diagonal terms; the opposite-arc stationary contribution; all off-diagonal and repeated scattering through a block inverse; exact unit-plane loads; three-dimensional fluid access; axisymmetry; fixed positive tube radii; holomorphic local target estimates; and continuous periodic REAL geometry controls.

It remains to independently check every analytic estimate in this author proof. No verifier has been invoked. This file is not a terminal proof of the original problem.

Even accepting sections 1--8, the first original-target implication still needing a COMPLETE carrying proof is:

 **Uniform physical background perturbations of the historical axisymmetric two-wall construction, with the REAL finite controls and their degree/winding retained, produce an exact finite admissible pair when both auxiliary control coefficients vanish.**

Small local field error alone does not prove this implication. It must control the full actual exterior operator, every analytic width and tail, the nonlinear error, the finite compatibility map and its uniform topological margin. The lead is reconstructing that older inverse and its precise perturbation hypotheses. A2 does not assume it here. Once that arrow is established, the endpoint would be at one sufficiently large FINITE R, with all tubes positive and all walls distinct; the R=infinity limit is not a legal endpoint and is not asserted to be one.

## 10. Sources, reproducibility and exposure

This proof is an elementary operator derivation; no retrieved torus asymptotic theorem is used as a black box. Native theorem search for precisely the large-major-radius fixed-tube operator claim returned irrelevant results. The primary publisher abstract of Argatov--Sabina, "Acoustic diffraction by a thin soft torus," Wave Motion 45 (2008) 846--856, DOI 10.1016/j.wavemoti.2008.03.001, describes a FORMAL thin-tube asymptotic in a different low/medium whole-object frequency regime. It is not a premise. The exact cylinder and kernel formulas can be reproduced from the Bessel radial ODE, its Wronskian, and the displayed integral substitutions; no numerical scattering or optimizer is used.

Historical exposure is recorded separately in EXPOSURE.md. The old l0/l3 auxiliary seed is credited to phase017; phase020/021 local nonlinear continuation and winding are historical author material and are NOT imported as proved premises in sections 1--8. The complete nonlinear carrying proof must be reconstructed before any original terminal claim.
