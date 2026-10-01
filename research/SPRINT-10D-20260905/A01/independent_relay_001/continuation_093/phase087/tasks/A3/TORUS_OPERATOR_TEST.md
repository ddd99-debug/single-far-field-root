# A3 author hostile test of the distant-torus physical replacement

AUTHOR_RESEARCH. RH_MODE=RETHLAS_ONLY. No independent verifier or nonauthor review has occurred. Original target UNRESOLVED. This is a new author argument, not a verdict on A2's drafts (which were not read).

## Scope and verdict of this test

The fixed-cross-section coaxial torus proposal survives the elementary passivity and scaling attacks. An explicit kernel calculation gives a credible complete route to its key *axisymmetric* operator limit, with quantitative local illumination and feedback scales. It does not by itself construct two original equal-data obstacles: an actual nonlinear two-wall inverse that accepts the resulting background operator is a separate carrying dependency.

The assertions below use finitely many tori, fixed positive cross-section radius, fixed cone parameters strictly between -1 and 1, and normalized mutual separations bounded below. No estimate uniform at grazing/endpoints, no infinitely growing number of tori, and no general nonaxisymmetric inverse is asserted.

## 1. Exact torus geometry and the physical integral equation

Use cylindrical coordinates around the ORIGINAL direction d, with z=x.d. Let a>0 be fixed. For A>a and z_c real, the torus boundary is

    y(s,phi)=((A+a cos s)cos phi,(A+a cos s)sin phi,z_c+a sin s),
    0<=s,phi<2pi.

Its enclosed solid is the ordinary solid torus. It is bounded, real analytic, one sided and has connected exterior. The unit normal is

    nu(s,phi)=(cos s cos phi,cos s sin phi,sin s),

and dS=(A+a cos s) a ds dphi. Write dl=a ds for arclength on the fixed meridian circle gamma(s)=(a cos s,a sin s). All kernels below act on L2(gamma,dl), not on a surface norm with an omitted A-dependent weight.

Let Phi_k(r)=exp(ikr)/(4pi r). Use the actual outgoing combined layer

    v=(D_A-i eta S_A)phi, eta>0 fixed,
    (1/2 I+K_A-i eta S_A)phi=-p|Gamma,

with p=exp(ikz), the material-to-fluid normal, and densities constant in phi. The full geometry and incident plane are invariant under rotations about d, so uniqueness makes the physical response axisymmetric. The equations include the entire torus wall; they are not a prescribed-screen-density model.

## 2. Exact averaged single-layer kernel

For target meridian parameter t and source s, set

    r_t=A+a cos t, r_s=A+a cos s,
    delta=|gamma(t)-gamma(s)|,
    B=sqrt(r_t r_s).

The source-target distance is EXACTLY

    D(phi)^2=delta^2+4B^2 sin^2(phi/2).

Hence the single-layer kernel in the fixed dl measure is

    K_A^S(t,s)=sqrt(r_s/r_t)/(2pi)
       integral_0^(2B) exp(ik sqrt(delta^2+u^2))
       /[sqrt(delta^2+u^2) sqrt(1-u^2/(4B^2))] du.             (2.1)

The substitution is u=2B sin(phi/2), taking both halves of the azimuthal circle. The formal limiting integral is not an unknown geometric-optics coefficient: it is the actual two-dimensional outgoing fundamental solution

    Phi_k^(2)(delta)=i H_0^(1)(k delta)/4
       =1/(2pi) integral_0^infinity
             exp(ik sqrt(delta^2+u^2))/sqrt(delta^2+u^2) du.    (2.2)

The integral is understood in the outgoing Abel sense (k replaced by k+i epsilon, then epsilon decreases to zero). Formula (2.2) follows either by Fourier transformation in the straight axial variable of the 3D fundamental solution or by its radial two-dimensional Helmholtz equation, logarithmic singularity and outgoing asymptotic. These three properties uniquely characterize iH0^(1)/4.

## 3. Quantitative kernel estimate, retaining the opposite arc

For fixed k,a and all large A, the following integrable bound holds for s!=t:

    |K_A^S(t,s)-Phi_k^(2)(delta)|
       <= C[A^(-1/2)+A^(-1)(1+|log delta|)].                 (3.1)

Here and below log delta can equivalently be replaced by log|2 sin((s-t)/2)|, changing a fixed constant.

Details of the oscillatory estimate are important. Split the original phi integral with a smooth cutoff equal to one near phi=0 modulo2pi and supported in |phi|<pi/3. On the complementary arc the distance is comparable to A. Its only stationary point is phi=pi, and

    |partial_phi^2 D(pi)|=B^2/sqrt(delta^2+4B^2) >=c A.

All amplitudes and their finitely many phi derivatives are bounded uniformly. Away from pi, partial_phi D is bounded below by cA on fixed subarcs. A single integration by parts away from pi and the elementary nondegenerate stationary-phase estimate near pi bound this ENTIRE complementary contribution by C A^(-1/2). It is not zero and may have an oscillating factor exp(2ikA).

For completeness the only stationary-phase bound needed here can be proved directly. A neighborhood |phi-pi|<=A^-1/2 contributes at most C A^-1/2 by its length. On its complement within a fixed neighborhood, |D'|>=cA|phi-pi| and |D''|<=CA. Integrate exp(ikD)=(ikD')^-1 partial_phi exp(ikD) by parts on both sides. Endpoint terms are O(A^-1/2); the integral with D''/(D')^2 is bounded by C A^-1 integral_(A^-1/2)^c t^-2 dt=O(A^-1/2); the amplitude-derivative term is O((log A)/A). This proves the bound without importing a stronger asymptotic expansion.

In the near arc use u as in (2.1), so u<=B and

    (1-u^2/(4B^2))^(-1/2)-1 = O(u^2/B^2).

For 0<=u<=U0, where U0>4a+1 is fixed, the absolute error integral is O(B^-2) uniformly in 0<=delta<=2a, because u^2/sqrt(delta^2+u^2)<=u. For U0<=u<=B, the phase derivative u/sqrt(delta^2+u^2) is bounded below. Integrating by parts once, including the derivatives of the cutoff and weight, bounds the error by C/B: the amplitude is O(u/B^2) and its derivative has L1 norm O(1/B). The omitted tail of (2.2) is also O(1/B), by the same nonstationary integration by parts with amplitude O(1/u). This proves

    K_A^S=sqrt(r_s/r_t) Phi_k^(2)(delta)+O(A^-1/2).

Finally sqrt(r_s/r_t)=1+O(A^-1), and the two-dimensional fundamental solution has at most a logarithmic singularity. This proves (3.1). The logarithmic singularity is kept, not incorrectly bounded pointwise on the diagonal.

## 4. Exact normal-source numerator and the double layer

The source-normal numerator is particularly useful for auditing the torus limit:

    nu(s,phi).(y(s,phi)-y(t,0))
       =delta^2/(2a)+cos(s) u^2/(2r_s).                     (4.1)

The first term is precisely the meridian-circle numerator. The second term is the azimuthal curvature correction; dropping it before estimating would not be legitimate. Thus the averaged double-layer kernel equals

    sqrt(r_s/r_t)/(2pi) integral_0^(2B)
      exp(ikD)(ikD-1)/D^3
      [delta^2/(2a)+cos(s)u^2/(2r_s)]
      /sqrt(1-u^2/(4B^2)) du,                               (4.2)

where D=sqrt(delta^2+u^2).

The first term tends to the actual 2D circle double layer. The preceding near/opposite-arc split still applies. In the near arc the additional curvature term has coefficient O(A^-1). On [0,U0] its absolute integral is bounded by C(1+|log delta|), because

    integral_0^U0 u^2/(delta^2+u^2)^(3/2) du
      <=C(1+|log delta|),

and the ikD part is integrable uniformly. On [U0,B], its amplitude and derivative have uniformly bounded oscillatory integrals: its large-u leading amplitude is the constant ik, so the single integration by parts gives O(1), NOT an incorrectly claimed absolute-integrability bound. Multiplication by A^-1 yields O(A^-1). On the opposite arc, the full (4.2) amplitude is O(1), and its stationary-phase contribution is O(A^-1/2). The main meridian numerator has smaller tails, since it contains delta^2. Consequently

    |K_A^D(t,s)-K_2D^D(t,s)|
       <= C[A^(-1/2)+A^(-1)(1+|log delta|)].                 (4.3)

This includes both principal trace kernels. Their identical +1/2 jumps are supplied by the local flat-wall singularity, so they cancel in the difference of the combined boundary operators.

## 5. A genuine operator limit and a uniform physical inverse

The right sides of (3.1),(4.3) have uniformly bounded integrals in s and in t. Schur's inequality therefore gives, on the fixed meridian L2 space,

    ||B_A-B_2D||_(L2->L2)<=C A^-1/2,
    B_A=1/2I+K_A^D-i eta S_A,
    B_2D=1/2I+K_2D^D-i eta S_2D.                            (5.1)

The limiting operator is invertible. Here is the complete needed uniqueness argument. If B_2D phi=0, the outgoing combined potential has zero exterior Dirichlet trace, so exterior Green/Rellich uniqueness makes it zero outside the disk. Its interior trace is -phi and its interior normal derivative is -i eta phi, by the double- and single-layer jumps. Thus the interior potential satisfies partial_nu v=i eta v. The imaginary Green identity gives eta integral_boundary |v|^2=0; then its whole Cauchy data vanish, so v and phi vanish. On a smooth circle the two trace kernels are at worst logarithmic and compact on L2, making B_2D a compact perturbation of 1/2I with index zero. Injectivity therefore gives a bounded inverse.

One may establish the exterior disk uniqueness directly: expand any outgoing exterior solution into Fourier modes c_m H_m^(1)(kr)exp(imtheta). Each boundary coefficient is c_m H_m^(1)(ka). For real positive ka, J_m and Y_m have no simultaneous zero, since their Wronskian is 2/(pi ka), so every H_m^(1)(ka) is nonzero. Zero whole boundary trace forces every c_m to vanish. The layer jumps used above follow by subtracting the local flat-boundary singular kernel; its normal integral is +/-1/2, while the remaining logarithmic kernel is integrable. Their signs here are D^+-D^-=phi and partial_nu S^+-partial_nu S^-=-phi, with + the exterior side.

For large A the Neumann series applied to B_A B_2D^-1 gives a uniform bound on B_A^-1 and convergence of inverses at rate O(A^-1/2). This is an actual outgoing torus Dirichlet solve, not an imposed density. It suffices to work in the invariant axisymmetric sector: no claim about all azimuthal sectors uniformly as A grows is required for an axisymmetric counterpair construction.

## 6. Plane illumination limit and its exact coefficient

Fix mu in (-1,1), set s_mu=sqrt(1-mu^2), and take

    A=R s_mu, z_c=-R mu.

Let phi_0 solve the exact 2D circle combined equation for incident exp(ik z). The torus density is

    phi_R(s)=exp(-ikR mu)[phi_0(s)+O_L2(R^-1/2)].             (6.1)

For x in a fixed compact region around the origin, the layer kernel expansion is uniform over the ENTIRE torus:

    Phi_k(x-y)=exp(ikR)/(4pi R)
       exp(ik(s_mu a cos s-mu a sin s))
       exp(-ik[s_mu cos phi,s_mu sin phi,-mu].x)
       [1+O(R^-1)].                                       (6.2)

Only the fixed cross-section and fixed observation coordinates enter the remainder; the large azimuthal displacement is retained exactly in its direction. The normal derivative of the kernel has the corresponding leading multiplier -ik omega_mu.nu_gamma, where omega_mu=(-s_mu,mu) in meridian coordinates.

Define the ACTUAL 2D scattering coefficient

    M(mu)=integral_gamma [-ik omega_mu.nu_gamma-i eta]
                exp(-ik omega_mu.gamma(s))phi_0(s) dl_s,
    C(mu)=s_mu M(mu)/2.

Combining (6.1),(6.2), the full torus scattered field satisfies

    v_R(x)=exp(ikR(1-mu)) C(mu)
             exp(ik mu z) J0(k s_mu rho)+O(R^-1/2).         (6.3)

The coefficient is not freely selected: it comes from the exact 2D disk response. It is nonzero uniformly in the observation angle when ka is sufficiently small. To see this, the disk's m=0 scattering coefficient is -J0(ka)/H0^(1)(ka), of size comparable to 1/|log(ka)|, while the sum of all |m|>=1 coefficients is O((ka)^2) from the convergent Bessel series. The angular phases have modulus one, so the monopole dominates uniformly. This small-cross-section choice is made once; no cross-section tends to zero in (6.3).

Here the uniform tail, not just a fixed-m asymptotic, is required. For 0<z sufficiently small and integers m>=1, the J series gives |J_m(z)|<=exp(z^2/4)(z/2)^m/m!. The finite negative-power part of Y_m starts with -(m-1)!(2/z)^m/pi and has terms of the same negative sign. Its remaining logarithmic and convergent regular series, from the integer-order formula, is bounded relative to that leading term by a constant times (z/2)^(2m)(1+|log z|+log(m+1))/(m!(m-1)!), uniformly in m; this tends uniformly to zero with z. Thus |Y_m(z)|>=(m-1)!(2/z)^m/(2pi) for a sufficiently small fixed z0 and all m>=1. Consequently

    sum_(m>=1)|J_m(z)/H_m^(1)(z)|
       <=2pi exp(z^2/4)sum_(m>=1)(z/2)^(2m)/(m!(m-1)!)=O(z^2).

For m=0 the exact regular series gives J0(z)=1+O(z^2), Y0(z)=(2/pi)(log(z/2)+gamma)J0(z)+O(z^2), proving the stated monopole lower order and dominance. The source identities read were NIST DLMF 10.8.1, 10.8.2, and 10.5.2: integer-order Y series, the order-zero logarithmic series, and W{J_m,Y_m}=2/(pi z), respectively; source URLs https://dlmf.nist.gov/10.8 and https://dlmf.nist.gov/10.5. Their small-argument proof uses these convergent series, not a large-order/fixed-order limit exchange.

The same convergence holds uniformly on any fixed complex neighborhood of the local x region: for large R the distance branch is holomorphic there and the exponential is bounded by a constant depending on that fixed neighborhood. This matters because mere real C12 convergence would not by itself supply a fixed analytic-width forcing norm.

## 7. Local-source feedback is genuinely smaller

Let Sigma be a fixed compact smooth local axisymmetric wall, disjoint from the remote torus, and let psi be an axisymmetric local single- or double-layer density in its natural fixed Sobolev trace space. Its incident trace on the torus is O(R^-1) in meridian L2, uniformly as an operator in psi. This follows directly from the separated 3D kernel and its fixed-source derivatives: every source-target distance is comparable to R, while Sigma has fixed size. It does not replace the torus by a far-field point scatterer.

The uniform inverse in (5.1) makes the torus response density O(R^-1). The map from a meridian L2 density to its field near the origin has uniformly bounded norm: surface area contributes O(R), the separated kernel contributes O(R^-1), and the finite meridian measure is fixed. Therefore the returned local field is O(R^-1), in every fixed local analytic neighborhood for which the original source layer is defined:

    ||local background Green correction||<=C/R.            (7.1)

The output is a regular analytic field near Sigma, so derivative/trace variants follow by fixed-neighborhood Cauchy estimates. This retains the complete axisymmetric source density; it is not a low-mode calculation. No estimate for arbitrary nonaxisymmetric densities is asserted.

Thus the scales O(1) in (6.3) and O(R^-1) in (7.1) are consistent with reciprocity and passivity. The remote obstacle intercepts a plane wave on an O(R) area, while a localized source arrives with O(R^-1) amplitude. There is no reciprocal contradiction.

## 8. Finitely many tori and nonautomatic restrictions

For finitely many such tori assume their meridian centers, divided by a common large R, are distinct and have positive pairwise separation; all normalized cylindrical radii stay positive. The inter-torus azimuthal kernel has distance comparable to R, stationary points only at azimuth0 and pi, and phase second derivative of size R at both. Stationary phase therefore gives off-diagonal meridian operators O(R^-1/2), including double layers. The finite block combined equation remains uniformly invertible by the same Neumann argument. Thus the conical illumination coefficients add to leading order, while all mutual physical feedback is retained at a vanishing error.

At fixed mu, bounded changes of R change the phase kR(1-mu) without changing the limiting magnitude C(mu). Several positively separated tori with that same mu can therefore synthesize complex coefficients by finite phasor sums. This is a parameter construction, not a claim that one torus has freely assignable density. Uniform estimates fail if mu tends to +/-1 during the limit, if normalized centers collide, or if the number of tori tends to infinity without additional control. To approximate a desired incidence to ONE fixed tolerance, a finite set of cone angles away from the endpoints can instead be chosen first, then R made large.

## 9. Exact remaining physical implication

The operator calculation provides a plausible physical approximation mechanism in the correct original unit plane, within an exactly axisymmetric geometry. It still does NOT establish that the old coupled two-wall inverse accepts arbitrary small perturbations of BOTH its incidence and its outgoing Green operator in the specific common analytic spaces, uniformly across the needed parameter set. Reading phase020 S verifies only zonal Y_l0/axisymmetric meridian scope; reading phase021 S verifies a specific affine-incidence family and coefficient cancellation. Those statements alone do not imply this new parameterized background-operator inverse.

The first unproved terminal arrow for this support packet is therefore:

    the actual torus-generated (incident field, Green operator) perturbation
      -> an exact two-whole-wall solution of the coupled real nonlinear problem,
         with the SAME finite torus background in both physical obstacles.

That arrow must retain every torus, all local modes, full resonances, and physical exterior connectivity. It cannot be replaced by local field approximation, a prescribed-current ring, the half-space image formula, or an appeal to a statement whose proof only varies affine incidence.

## Reproducibility and audit scope

All formulas are analytic and exact until the explicitly estimated large-R limits. No floating-point scattering computation or new environment was used. The kernel identities (2.1),(4.1),(4.2), the near/opposite-arc split, and the Schur/Neumann bounds are the carrying calculations to reconstruct. This is author evidence requiring independent checking, especially the uniform kernel estimates and exact analytic source/output spaces. No terminal claim or inherited verifier verdict is attached.
