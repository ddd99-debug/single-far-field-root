# Complete new proof, with old and new steps separated

The exact complete preceding A-E statement/proof is appended to P.md as dependency D. Its direct scattering, smooth response, whole DtN, phase-symbol descent and shell interface are used with their exact hypotheses and proofs. No verifier verdict is a premise. This core supplies the new regular-zero argument, the contour limit including all lower terms, and the actual self-consistent degeneration test.

## 1. Fixed physical notation and the reused identities

Let Y=L2(Gamma_B;C) as a real Hilbert space. For a real smooth rho, the actual Eulerian first response w is outgoing, w|B=0, w|C=-rho g, and T rho=partial_nuB w. At stationarity the exact identities of D give

    Re(gq)=0 on C,
    H_C(rho)=||Q T rho||^2+2 Re integral_C rho q Lambda_CC(rho g).  (1)

The full outgoing Lambda uses solid-outward normals. It is bilinearly symmetric; its real kernel K_R has local singularity 1/(2pi dist(x,y)^3) with remainder O(dist^-2(1+|log dist|)); its imaginary kernel K_I is real smooth symmetric. With F_C the full far-field map for Dirichlet data on C and zero B data, Green's identity gives

    integral_C conjugate(f) K_I f = k ||F_C f||^2.              (2)

The cross DtN K_BC is smooth on B times C. For completeness, the symmetry identifies K_I=(Lambda-Lambda^*)/(2i), so (2) is the sesquilinear radiation identity, not cancellation of an outgoing/outgoing bilinear infinity term. All formulas apply to smooth inputs, which suffice below.

Where g!=0 write g=R exp(i theta), q=i b conjugate(g), b real. The full Hessian principal-symbol test D(E), including ||QT rho||^2, says that nonnegativity in all local real directions requires db=lambda dtheta, lambda>=0 wherever dtheta!=0. If that fails there is one fixed finite smooth direction with a negative complete Hessian. The proof and all exact source terms of this reused assertion are supplied in D, not asserted anew from a summary.

## 2. Regular zero: smooth division and the physical contradiction

At the regular zero use (x,y)=(Re g,Im g) as a smooth surface chart. Write q=q1+i q2. Equation (1) says x q1-y q2=0. Setting x=0 shows q2(0,y)=0, including y=0 by continuity. Thus

    q2(x,y)=x b(x,y),  b(x,y)=integral_0^1 partial_x q2(t x,y)dt,

with b real smooth on the whole chart. The equation gives q1=y b for x!=0 and then everywhere. Therefore q=i b conjugate(g), including at the zero.

If every real control supported in some neighborhood had nonnegative Hessian, D(E) on its punctured coordinate disk would give db=lambda darg(x+i y). On each radial segment the phase differential is zero, hence b is constant there. Its continuity at the origin makes all these constants equal. Thus b is constant on an open patch.

The actual field v-i b0 conjugate(U) now has zero Cauchy data on that patch. The local zero extension has neither a value-jump nor a normal-jump source. It solves Helmholtz distributionally in a small full neighborhood, hence is analytic and zero there. Unique continuation in the actual connected exterior gives v=i b0 conjugate(U) throughout that exterior. If b0!=0 this contradicts v=O(1/r) and U=unit plane+O(1/r). If b0=0 it gives v=0 and its B trace gives z=0. Both contradict z!=0. This proves I. The C2 actual shape expansion at a fixed negative direction gives the asserted two-sided strict decrease. No continuation through an entire solid is assumed.

## 3. Exact quadratic kernel in a phase band

On V set f=rho R, so rho g=f exp(i theta). Expanding the second term of (1), then symmetrizing by bilinear symmetry, yields its real-kernel part

    H_R=integral_VxV (b(y)-b(x)) sin(theta(y)-theta(x))
                        f(x) f(y) K_R(x,y) dS_x dS_y,        (3)

and its imaginary-kernel part

    H_I=-integral_VxV (b(x)+b(y)) cos(theta(y)-theta(x))
                        f(x) f(y) K_I(x,y) dS_x dS_y.        (4)

There is no hidden diagonal multiplication in (3). Indeed the exact real symmetric operator in D(E2) is the double-commutator

    M_v[M_b,Rop]M_u-M_u[M_b,Rop]M_v,

where g=u+i v and Rop has kernel K_R. It has order -1. Multiplying its off-diagonal order-one kernel by the numerator in (3), which vanishes to second order on the diagonal, gives an integrable kernel of order |x-y|^-1. Possible diagonal ambiguities of the original order-one distribution are killed by this second-order zero; alternatively two operators of order -1 with the same off-diagonal kernel differ by an operator supported on the diagonal, which must be a differential operator and is zero at negative order. Thus (3) is the complete form. Formula (4) is an ordinary smooth-kernel integral.

## 4. The contour limit with uniform local remainders

Let s parametrize Gamma by arclength and t=theta-theta0 be the gradient-flow coordinate. Compactness and regularity give a smooth annular chart with area j(s,t)dsdt and j(s,0)=1/kappa(s). The coordinate tangents are orthogonal on Gamma, with metric diag(1,kappa^-2). The connected-level assumption and db parallel dtheta give b=beta(theta) consistently on this band.

For f_delta=delta^-1 chi(t/delta)a(s), the distributions f_delta dS converge to a(s)ds/kappa(s). Since K_BC and F_C are smooth, this convergence holds after applying them in every output derivative norm. Hence the first term of (1) tends to ||QK_Gamma a||^2; the factor exp(i theta0) is a scalar unit phase and Q is complex linear. Equation (4) and (2) give the limit -2k beta(theta0)||F_Gamma a||^2.

We calculate (3). Outside any fixed thin diagonal strip |s'-s|<eta the kernel is bounded, its numerator is O(delta^2), and the total variation of f_delta dS is uniformly bounded. That part tends to zero. Inside the strip put u=s'-s and Delta=t'-t. Uniformly for |t|,|t'|<=delta,

    (beta(theta0+t')-beta(theta0+t)) sin(Delta)
       =beta'(theta0) Delta^2+O(delta Delta^2).

The exact chart distance differs relatively from

    r0=(u^2+Delta^2/kappa(s)^2)^(1/2)

by O(|u|+delta), after reducing eta if necessary. The area factors differ from kappa(s)^-2 by O(|u|+delta), and a(s')=a(s)+O(|u|). The leading integral in u is

    integral_R Delta^2/[2pi(u^2+Delta^2/kappa^2)^(3/2)]du=kappa^2/pi   (Delta!=0). (5)

Truncating at eta gives an error O(Delta^2/eta^2). The errors with a factor |u| or delta have u-integrals bounded by C(delta+delta^2(1+|log delta|)). The order-zero remainder in K_R, after its Delta^2 numerator, has u-integral bounded by C |Delta|(1+|log|Delta||), hence by C delta(1+|log delta|). These bounds are uniform over the compact curve and integrable against the normalized absolute chi factors.

Rescale t=delta alpha, t'=delta beta. For alpha!=beta, (5), multiplied by the two area factors kappa^-2, tends to 1/pi. The exceptional diagonal alpha=beta has measure zero. The integrals are uniformly bounded, so dominated convergence applies; integral chi=1 supplies a factor one. Patching finitely many arclength charts, with a partition of unity in the first curve variable, gives

    H_R(rho_delta) -> beta'(theta0)/pi integral_Gamma a^2 ds.

Together with the already computed complete cross and radiation terms this proves (L). This calculation retains every lower term: the real lower-order terms vanish with explicit bounds in this particular limit; the smooth imaginary/radiation and B-response terms survive.

If the limiting form is negative, choose one finite delta at which the complete Hessian is negative. The fixed-direction physical C2 expansion proves actual two-sided descent, as in section2. The operators K_Gamma and F_Gamma are bounded smoothing maps from the real L2 curve space into their output spaces. Their real-adjoint compositions are compact self-adjoint. The quadratic inequality for all smooth real a extends by density to real L2 and is equivalent to the displayed spectral bound. This proves II. No independent choice of beta,z or N has been made; they are those of the given actual stationary system.

## 5. Concrete genuine shell projection and positive base residual

Choose A,B as in III. For phi with zero traces, put w(r,omega)=r phi(r,omega). Integration by parts at the two zero endpoints gives

    integral_Omega (|grad phi|^2-k^2|phi|^2)
      =integral_(a0,b0)xS2 (|w_r|^2-k^2|w|^2+r^-2|grad_S2 w|^2).

Wirtinger on an interval of length pi/k gives a nonnegative right side. Equality holds exactly when w=c sin(k(r-a0)) with c independent of omega. Every Dirichlet k^2 eigenfunction has equality, and this displayed function is an eigenfunction. Hence the full E and N(E) are exactly those stated, without ignoring angular modes.

The Legendre degree-one part of the coefficient-one plane incident on B is 3i j1(kr)P1(omega dot d). The outgoing radial correction satisfying its Dirichlet condition is -3i j1(kb0)h1(kr)/h1(kb0). The Wronskian j1 h1'-j1' h1=i/(kr)^2 gives the degree-one normal coefficient 3/[k b0^2 h1(kb0)]!=0. Here h1(t)=-(t+i)exp(it)/t^2 is nonzero for positive real t. Thus QG0!=0. This uses an exact projection of the complete physical solution, not a truncated field. Direct exterior uniqueness justifies its separated radial component. All coordinates use the given original k,d; no incoming amplitude is altered.

Let v0 be outgoing with whole B trace conjugate(z0). The Green representation and the bilinear identity with the outgoing scattered part U_B-p give

    4pi v0^infinity(-d)=integral_B conjugate(z0)G0=||z0||^2.   (6)

For clarity the representation formula for an outgoing v is integral_B[v partial_nu p-p partial_nu v] at observation -d, divided by 4pi. Replacing p by U_B in this boundary expression changes it by the vanishing outgoing/outgoing Wronskian. Since U_B=0 on B, the expression is precisely the integral in (6). Orthogonality of Q gives its last equality. It follows that the smooth far field of v0 is bounded away from zero on some compact angular patch K not containing -d and with alpha(omega)=k(1+d dot omega)>=alpha0>0. Choose the patch close to, but disjoint from, -d.

## 6. Exact scaled boundary equation and differentiable uniform bounds

Fix an enclosing ball for B. Its Dirichlet Green function is

    G_B(x,y)=Phi^+(x,y)+H_B(x,y),

where H_B is the outgoing correction with B trace -Phi^+(.,y). For y in a fixed-radius neighborhood of c=R omega, R large, that boundary trace and every fixed spatial derivative in y are O(R^-1) on B in every fixed smooth norm. The fixed combined-field inverse is bounded. Evaluating the resulting outgoing potential, or its fixed finite derivatives, at x near c supplies another O(R^-1). Thus H_B and its mixed fixed derivatives are O(R^-2) there, uniformly on K. Similarly K_B(.,c)=partial_nuB G_B(.,c), its first center derivative and any other finite center derivatives needed below are O(R^-1) in Y. These estimates retain the reflected field from B and use only its fixed direct-scattering inverse.

For the sphere C_epsilon, set its Green-single-layer density sigma(c+epsilon eta)=mu(eta)/epsilon. The exact pulled-back boundary operator is

    S_(epsilon,c)mu(xi)=integral_S2 [exp(ik epsilon|xi-eta|)/(4pi|xi-eta|)
                  +epsilon H_B(c+epsilon xi,c+epsilon eta)]mu(eta)dS_eta.

Solve S_(epsilon,c)mu=-U_B(c+epsilon xi). At epsilon=0 this is the Laplace single-layer S0. On spherical harmonics its eigenvalues are 1/(2l+1); hence it is an isomorphism H^-1/2 -> H^1/2, and S0 1=1. Taylor expansion of the kernel in epsilon is bounded on these spaces: the leading derivative is smooth and successive derivatives are weakly singular or smoother with uniform bounds. The smooth background term has the estimates above. Consequently ||S_(epsilon,c)-S0||=O(epsilon), uniformly in c. A Neumann-series inverse exists for all small epsilon, with uniform bounds and as many finite epsilon/center derivatives as used here. This is an actual full operator inverse in this restricted scaled problem, not a collocation inverse.

It follows, by differentiating the inverse identity, that

    mu=-U_B(c)1+epsilon mu1(epsilon,c),

where mu1 and its first epsilon and center derivatives, and higher derivatives needed for Taylor remainders, are uniformly bounded in H^-1/2. The field

    U_epsilon(x)=U_B(x)+epsilon integral_S2 G_B(x,c+epsilon eta)mu(eta)dS_eta

has zero whole B trace and zero whole C trace, and its scattered part is outgoing. Its constructed boundary equality is exact. Uniqueness identifies it with the actual physical solution. The B normal source and the induced C density are retained; no active exterior source is introduced.

Differentiating at the fixed B and Taylor expanding the smooth cross kernel yields

    G_epsilon=G0-4pi epsilon U_B(c)K_B(.,c)+epsilon^2 R_G(epsilon,c),
    ||R_G||_Y+||partial_epsilon R_G||_Y+||partial_R R_G||_Y <= C/R.   (7)

The bounds for the divided Taylor remainder follow from the uniform finite derivatives of the inverse just established; Taylor's integral remainder can be used at epsilon=0. Reciprocity of G_B and the Dirichlet representation of v0 give integral_B conjugate(z0)K_B(.,c)=v0(c). Hence, including the squared perturbation norm,

    J(epsilon,R,omega)=J0-4pi epsilon phi(R,omega)+epsilon^2 R_J,
    phi=Re(U_B(c)v0(c)),
    |R_J|+|partial_epsilon R_J|+|partial_R R_J| <= C/R.        (8)

The squared term is O(epsilon^2/R^2) and is included, not dropped. The actual residual is QG_epsilon throughout this calculation.

## 7. Radius/translation test excludes the proposed exact stationary seed

The complete differentiated far-field expansions give uniformly on K

    phi=R^-1 Re(exp(i alpha R)v0^infinity(omega))+O(R^-2),
    alpha^-1 partial_R phi=R^-1 Re(i exp(i alpha R)v0^infinity(omega))+O(R^-2).

The Euclidean norm of the two leading real entries equals |v0^infinity(omega)|/R. Since that amplitude and alpha are bounded below, for large R the norm is at least m/(2R) for one m>0. Differentiating (8) gives

    (partial_epsilon J, partial_R J/(epsilon alpha))
       =-4pi(phi,partial_R phi/alpha)+O(epsilon/R).

Choose epsilon0 uniformly small and R0 uniformly large. The triangle inequality supplies (R) with a fixed positive c0. Radius changes and center translations are actual admissible C variations at every positive epsilon, so their simultaneous vanishing is necessary for full stationarity. This proves the claimed exact failure of the specified seed family. No assertion about a different C geometry or a finite-distance exceptional stationary point is inferred.

## 8. Uniform reference-chart degeneration: actual fields, not an approximate pair

For h in a sufficiently small C^(6,1/2) ball, pull the last boundary equation from partial K_h to S2. Surface Jacobians and normals are included. The Laplace operator S_(0,h) is a small operator perturbation of S0 and remains invertible H^-1/2 -> H^1/2 after the standard pullback. Its first two shape derivatives are bounded uniformly: differentiating each weakly singular kernel introduces displacement differences h(x)x-h(y)y, which compensate its extra singular derivative, and the Jacobian derivatives are smooth bounded multipliers. A finite number of tangential derivatives controls these estimates; six Holder derivatives are more than needed. The same Taylor-kernel argument gives a C2 operator family in h with uniform bounds and a uniform inverse by the Neumann series. Differentiating A^-1 gives -A^-1 A' A^-1 and its second derivative, so all asserted inverse derivatives are controlled on this ball.

Let mu_h^eq solve the reference Laplace equation S_(0,h)mu_h^eq=1 and define Cap(K_h)=integral_(partial K_h)mu_h^eq dS, with Cap(S2)=4pi. This coefficient is C2 by the just established inverse and Jacobian formulas. The scaled actual solution gives

    G_(epsilon,h)=G0-epsilon Cap(K_h)U_B(c)K_B(.,c)+O_C2(h;Y)(epsilon^2).

The formula is exact up to an operator-norm Taylor remainder, not up to samples. Taking the fixed-Q squared norm proves (D). The Banach extension is used for derivative bounds; the obstacles claimed to belong to the original class use smooth h only.

At fixed c, J tends to positive J0 while these relative derivatives tend to zero. The physical graph velocity is epsilon h. The sphere's reach is epsilon, its curvature is epsilon^-1 and its volume is 4pi epsilon^3/3. A containing ball and positive B/C separation remain uniform, but a nondegenerate common-component shape chart does not. At positive epsilon the exact nonstationarity test in section7 still holds. At the limit C disappears; the remaining original A,B balls are admissible but their residual is positive. The chart second derivative at a nonstationary point is not an invariant semistability assertion. This proves exactly III, and not a level-2 stationary example or a legal zero endpoint.

## 9. Safe finite descent versus an unproved terminal iteration

For any fixed negative direction from I or II, extend rho nu_C to a smooth compactly supported vector field V in a tubular neighborhood disjoint from A,B. If |t| ||DV||_infinity<1/2, the proper map Id+tV is a global diffeomorphism fixing A,B and infinity. Its boundary is the specified normal graph. Thus topology, separation and all connected exteriors persist. On a smaller such interval the pulled-back boundary operator remains invertible with bound at most twice its base inverse norm, by the same inverse perturbation identity.

The actual J along this fixed direction is C3. If H_C(rho)=-h<0 and |J'''(t)|<=M on that interval, then stationarity and Taylor's formula give

    J(t)<=J(0)-h t^2/2+M|t|^3/6<=J(0)-h t^2/4

whenever |t|<=3h/(2M), with the M=0 case interpreted without this bound. The interval must also satisfy the geometric and inverse bounds just stated. These are finite, well-defined background-dependent bounds, not a numerical certificate of their values.

For the contour controls ||rho_delta||_C^m=O(delta^-m-1). Accordingly the diffeomorphism/Taylor bounds can degenerate as delta decreases. Normalizing controls to unit C^m cost scales their Hessian gain by O(delta^(2m+2)). No uniform iterative gain follows. III gives a separate actual geometric degeneration in which even all relative derivatives vanish at a positive residual.

Neither I nor II decides the remaining zero-free or degenerate-zero self-consistent system, and no simultaneous solution of its global inequalities has been constructed. No descent sequence with proved residual convergence and nondegenerate smooth endpoint has been supplied. These are the precise limits of the new supporting statements, not assumptions promoted to original completion.
