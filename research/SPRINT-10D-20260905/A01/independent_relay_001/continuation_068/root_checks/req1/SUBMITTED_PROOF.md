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


---

# Dependency D: exact prior submitted A-E statement

# Localized real physical shape control through second order

This is a complete supporting statement for mechanism P, not the original uniqueness theorem or an original counterpair.

Fix the original k>0,d in S2 and p(x)=exp(ik x dot d), coefficient one. Let B,C be nonempty bounded open one-sided C-infinity obstacles with disjoint closures. Assume the exteriors of B, C and B union C are connected. No connectedness of the obstacles or their boundaries, symmetry, convexity, size or spectral-multiplicity restriction is imposed. Let Xi be ANY nonempty relatively open subset of Gamma_C=boundary C. All normals point out of the solid into the fluid.

For real rho in C_c^infinity(Xi), let C_(t,rho) be the obstacle with boundary x+t rho(x)nu_C(x), for all sufficiently small positive and negative t. It is realized by a smooth ambient diffeomorphism fixing B and infinity. Let U_t=p+s_t be the ACTUAL sound-soft solution for B union C_(t,rho), with outgoing s_t and zero total trace on ALL boundaries. Set

    G(t,rho)=partial_nuB U_t|Gamma_B,
    J1(rho)=d_t G(0,rho),
    J2(rho)=d_t^2 G(0,rho).

The derivatives are Eulerian on the fixed B and exist smoothly there. View Y=L2(Gamma_B;C) as a REAL Hilbert space with pairing Re integral conjugate(z)y.

**(A) Full real adjoint.** Put g=partial_nuC U_0. For z in Y let v_z be the outgoing homogeneous exterior Dirichlet solution with whole traces conjugate(z) on B and zero on C, interpreted by the L2 boundary solution. It is smooth near C; put q_z=partial_nuC v_z. Then

    <z,J1(rho)>_R = -integral_C rho Re(g q_z).

Thus z annihilates all J1(rho), rho supported in Xi, exactly when Re(g q_z)=0 on Xi. No division at zeros of g is intended.

**(B) A first-order annihilator cannot persist through every second physical response.** If z annihilates all J1(rho) and all J2(rho), rho in C_c^infinity(Xi;R), then z=0. Equivalently, every NONZERO first-order annihilator is detected by some actual second shape derivative supported in Xi. Consequently

    closure_R span {J1(rho),J2(rho):rho in C_c^infinity(Xi;R)} = Y.

For a first-order annihilator the exact quadratic formula is

    <z,J2(rho)>_R = 2 Re integral_C rho q_z Lambda_CC(rho g),

where Lambda_CC is the FULL outgoing Dirichlet-to-Neumann block on C with zero Dirichlet trace on B. Every interaction with B and all components of C is retained.

**(C) Projected and actual-family scope.** The same dense-real-span statement holds after orthogonal projection Q onto the complement of ANY finite-dimensional complex subspace N of smooth functions on Gamma_B. In every sufficiently small C-infinity normal-graph neighborhood of C, using controls supported in Xi, the closed real affine hull of the ACTUAL normal traces G is all Y (and its projection is QY). This is a statement about affine hulls and shape jets. It asserts neither density of the nonlinear attainable set, a two-sided quadratic cone, a bounded right inverse, quantitative correction, nor attained zero.

**(D) Exact physical consequence for a hypothetical nested ambiguity with a common obstacle.** Additionally let A be original-admissible, closure(A) compactly contained in B, Omega=B minus closure(A) connected and smooth, and assume A union C has connected exterior. Let E be the COMPLETE complex Dirichlet k^2 eigenspace on Omega, with no multiplicity bound, and N(E)={partial_nuB phi|Gamma_B:phi in E}. If the actual fields for A union C and B union C have identical complete complex far fields for the SAME fixed unit plane, then for EVERY Xi above there exists one real smooth rho supported in Xi such that, for ALL sufficiently small t!=0, the complete complex far fields of A union C_(t,rho) and B union C_(t,rho) differ. The projected normal mismatch leaves zero at first or second order in t. All old A/B and common C components remain; topology and original admissibility persist.

This last assertion starts from an explicitly hypothetical exact pair and explicitly perturbs its common C. It does not construct such a pair, exclude isolated pairs, infer an arbitrary connecting path, cover the no-common-component or transverse-contact alternatives, or prove original full-class uniqueness. Original problem remains UNRESOLVED; no original formalization is claimed.


---

# New downstream extension (E): actual descent and the remaining phase-lock

Retain ALL definitions and hypotheses of S(A)-(D), supplied in full with this statement. Fix N and Q as in (C), independently of the controlled C-shape. Define the actual complete normal-mismatch objective

    F(C)=Q partial_nuB U_(B union C),
    J(C)=1/2 ||F(C)||_L2(Gamma_B)^2.

Suppose F(C)!=0 and J is stationary under every real smooth normal graph supported in Xi. Let z=F(C), let v_z and q_z be the ACTUAL outgoing adjoint boundary solution in (A), and put g=partial_nuC U_(B union C). On any small patch V compactly contained in Xi where g!=0, write

    g=R exp(i theta), R>0,    q_z=i b conjugate(g), b real smooth.

Then:

1. If at some x in V the two surface covectors db and dtheta are nonparallel, or dtheta!=0 and db is a negative scalar multiple of dtheta, there exists ONE real rho in C_c^infinity(V) such that for every sufficiently small nonzero t, the ACTUAL admissible same-unit-plane solution satisfies J(C_(t,rho))<J(C).

2. Consequently a nonzero local minimum in the C-infinity normal-graph topology must satisfy, on every such patch,

       db=lambda dtheta, lambda>=0 wherever dtheta!=0.

   In a local phase coordinate this means b=beta(theta), beta'>=0. At critical phase points this principal-symbol conclusion alone imposes no additional pointwise condition.

The proof uses the complete second derivative and every B/C interaction. It selects a finite smooth high-frequency real shape and THEN a sufficiently small physical deformation; it gives no uniform step size, bounded inverse or infinite iteration. It does not exclude the monotone phase-locked case, prove existence/absence of positive-residual local minima in general, establish attained zero, or solve the original inverse problem. In the shell case N=N(E), J=0 is the exact OLD matching interface (8.1); no spectral subspace is allowed to vary independently of the walls.


# Dependency D: exact prior submitted complete proof

# Complete proof of new extension (E)

The entire submitted proof of (A)-(D) is appended as an exact dependency below. The following proof adds a physical objective test; it does not use the first verifier verdict as a premise. All boundary normals, fields, shape charts and the full outgoing DtN block are those already defined. In particular B and N are fixed while C moves.

## E1. Exact complete objective Hessian

The actual normal trace G is smooth under every fixed smooth normal-graph direction. Since Q is fixed and orthogonal, stationarity and the C2 expansion give

    J'(0)=<z,J1(rho)>_R=0,
    J''(0)=||Q J1(rho)||^2 + <z,J2(rho)>_R,     z=QG(0).       (E1)

The adjoint statement (A), proved in dependency section4, gives Re(gq_z)=0 on Xi. On V choose a smooth phase of the nonzero g, and put b=-i q_z/conjugate(g), which is real by that condition. This division is local only; no conclusion is made at zeros of g. By dependency section5,

    H_z(rho):=<z,J2(rho)>_R
             =2 Re integral_C rho q_z Lambda_CC(rho g).      (E2)

The curvature term was canceled by actual stationarity, not omitted from the physical derivative. Every B and C interaction remains in Lambda_CC. A second normal acceleration would add a first derivative, also invisible at stationarity.

## E2. Full symmetric operator, including the diagonal

Let Rop and Iop be the real and imaginary kernel parts of Lambda_CC. Dependency section2 proves that Rop is a real, bilinearly symmetric classical pseudodifferential operator of order1 with principal symbol r_1=-|xi|, and Iop has a smooth symmetric real kernel. Localize inside V; kernels involving disjoint cutoffs are smooth. Write g=u+i v with real boundary functions u,v, and use M_f for multiplication. Expanding (E2) and symmetrizing gives H_z(rho)=integral rho A rho with

 A = M_v[M_b,Rop]M_u-M_u[M_b,Rop]M_v
     -M_(bu)Iop M_u-M_u Iop M_(bu)
     -M_(bv)Iop M_v-M_v Iop M_(bv).                         (E3)

To check the first line without losing a diagonal term, expand it as

 M_(bv) Rop M_u+M_u Rop M_(bv)
 -M_(bu) Rop M_v-M_v Rop M_(bu).

Its quadratic form is precisely twice integral rho b[v Rop(u rho)-u Rop(v rho)]. The four Iop terms similarly equal minus twice integral rho b[u Iop(u rho)+v Iop(v rho)]. Thus (E3) is an operator identity for the quadratic form, not just an off-diagonal kernel calculation. The radiation term is retained and is smoothing.

Set T=[M_b,Rop]. Because multiplication commutes,

    M_v T M_u-M_u T M_v = M_v[T,M_u]-M_u[T,M_v].              (E4)

Two commutators therefore lower the order from1 to-1. In particular any order0 or lower symbol of Rop contributes only order-2 or lower in (E4). There is no uncanceled order0 multiplication term.

Here are the leading-symbol calculations, with their convention explicit. In a local chart use left quantization with kernel exp(i(x-y) dot xi)/(2pi)^2. Taylor expansion of a multiplier a(y) about x in the oscillatory integral gives

    sigma([Op(t),M_a])_(m-1)=(1/i) partial_xi t_m dot da.

The remainder has order m-2 by the next Taylor term and integration by parts in xi. This establishes the commutator rule being used rather than requiring an extra inverse theorem. For T=[M_b,Rop],

    t_0=i db dot partial_xi r_1=-i db dot xihat.

Consequently the order-1 symbol of (E4) is

    [u db dot (I-xihat tensor xihat)dv
       -v db dot (I-xihat tensor xihat)du]/|xi|
      =R^2[db dot dtheta-(db dot xihat)(dtheta dot xihat)]/|xi|,
                                                                  (E5)

since u dv-v du=R^2 dtheta. Calculations at a geodesic frame prove the invariant surface-metric formula. The smoothing Iop terms do not change (E5). In tangent dimension2, with tau a unit vector perpendicular to xi, (E5) equals R^2 db(tau)dtheta(tau)/|xi|. This confirms both the sign and the coefficient.

## E3. A genuine real physical descent direction

If the two covectors are nonparallel, their product is negative in some direction tau. If they are negatively parallel and dtheta!=0, it is likewise negative in any direction not orthogonal to dtheta. Pick the perpendicular cotangent direction xi and shrink to a chart on which the symbol remains strictly negative at the nonzero differential of a smooth real coordinate phase psi. Choose a nonzero real smooth bump chi supported compactly in that chart and set rho_n=chi cos(n psi).

The B/C cross map J1 has a smooth kernel: multiply the fixed smooth g by rho, solve the full exterior Dirichlet problem, and restrict the normal derivative to separated B. This is exactly the separated smoothing assertion of dependency section1; it does not neglect multiple scattering. Repeated integration by parts against exp(plus or minus i n psi), whose phase has no critical point on the support, gives ||QJ1(rho_n)||=O(n^-L) for every L. Finite-rank Q changes neither smoothness nor this bound.

For the localized operator A of order-1, its full classical symbol and the same oscillatory Taylor expansion give

    A(chi exp(i n psi))
      =exp(i n psi)[n^-1 a_-1(x,dpsi)chi+O_L2(n^-2)].

This formula can be obtained by splitting its kernel into a diagonal chart and a smooth remainder, shifting the Fourier variable by n dpsi, and using the first symbol Taylor term. The compact support and |dpsi|>0 bound make the remainder uniform on this one chart. For a general coordinate phase the stationary-phase expansion gives the identical leading term; a linear coordinate phase suffices here. The symbol a_-1 in (E5) is real and even in xi. Pairing the two signs in cos, with cross terms removed by integration by parts, yields

    H_z(rho_n)=(1/(2n)) integral chi^2 a_-1(x,dpsi)dS+O(n^-2).

The leading integral is strictly negative. Equation(E1) is therefore negative for all sufficiently large integers n. Choose ONE such finite n, and fix rho=rho_n. C2 Taylor expansion of the ACTUAL physical objective, together with J'(0)=0, now gives

    J(C_(t,rho))=J(C)+(t^2/2)J''(0)+o(t^2)<J(C)

for every sufficiently small t!=0 of either sign. Since rho is a fixed smooth compactly supported real function, those graphs are embedded and arise from an ambient diffeomorphism fixing B and infinity, as in dependency section3. All original topology, components, radiation and unit-plane normalization remain intact. The required smallness of t may depend badly on n; no quantitative nonlinear inverse or iterative convergence is asserted.

## E4. Necessary phase-lock at a positive-residual local minimum

A C-infinity local minimum admits every sufficiently small t rho along each fixed smooth rho. It therefore cannot have a point with a negative direction in (E5). In a two-dimensional real tangent plane, the eigenvalues of sym(db tensor dtheta) are

    (db dot dtheta plus or minus |db||dtheta|)/2.

Nonnegativity in all directions, when dtheta!=0, is equivalent to db=lambda dtheta with lambda>=0 (including db=0). At a phase-regular point, use theta as one coordinate. The relation annihilates derivatives of b along the other coordinate, so locally b=beta(theta), beta'=lambda>=0. No assertion about a global single-valued phase or passage through zeros of g is made. This proves exactly(E).

## E5. Physical scope and first remaining implication

This is a test of the complete actual objective, not a scalar inclusion-order conjecture. In the shell setting J=0 has the exact interface proved in dependency section8, with every old A and C wall retained. Nevertheless (E) leaves the monotone variable phase-lock unresolved and supplies no compactness, uniform step size, common inverse or attained zero. A no-positive-local-minimum statement would itself still not guarantee existence of a minimizing admissible geometry. No original uniqueness/counterpair conclusion follows. The separately saved local Cauchy hostile example and global flux tests are AUTHOR_RESEARCH, not parts of this submitted assertion or proof.

The only pseudodifferential inputs are the full local DtN construction and shape regularity already proved in the appended dependency. The new commutator and oscillatory-test computations are supplied above. No numerical truncation, formalized opaque bridge, old verdict or private unavailable proof is used.


---

# Complete exact dependency: prior submitted proof (A)-(D)

# Complete proof of S(A)-(D)

## 0. Scope, conventions and dependence boundary

All notation and hypotheses are exactly those of S. This proof establishes a nonlinear-response tool and the stated conditional destruction of a nested common-component ambiguity; it never assumes that such an ambiguity exists. The shell matching equivalence in section8 is an old construction interface, reproduced completely for checking the new downstream use. It is not a reduction of arbitrary original pairs. No prior correct verdict or historical numerical result is a premise. The new argument is the second-order local kernel test in sections5--7 and its physical application.

Write L=Delta+k^2 and Phi^+(x,y)=exp(ik|x-y|)/(4pi|x-y|), so L Phi^+=-delta_y. Phi^- is its complex conjugate. The normal nu points from each obstacle solid into its exterior. An outgoing homogeneous solution w has w(r omega)=exp(ikr)w^infinity(omega)/r+O(r^-2), with differentiated asymptotics. The total physical U=p+s is NOT outgoing; s and its shape derivatives are outgoing.

We give the boundary-solution, local kernel and differentiation arguments below. They are standard direct-scattering foundations reconstructed at the needed scope, not newly claimed inverse results. Primary sources used to check these foundations and their actual applicable statements are listed in section10. They supply no uniqueness or attainability theorem for the original problem.

## 1. Direct exterior facts and rough dual fields

For a finite union of disjoint compact smooth boundary components Gamma with connected exterior, the outgoing Dirichlet problem is uniquely solvable for smooth traces and in the L2 boundary-solution sense. One construction uses the combined potential D^+mu-i eta S^+mu, eta real nonzero, and its exterior boundary operator A=I/2+K^+-i eta S^+. Here S has kernel Phi, D has kernel partial_nu_y Phi, and K is the principal-value boundary double layer. On a smooth two-dimensional surface S and K have order minus one; their off-component blocks are smooth. Thus A is Fredholm of index zero on L2 and on the standard Sobolev scale.

For completeness, injectivity has no interior eigenvalue exception. A density in its nullspace produces an outgoing exterior field with zero whole trace. Green's identity gives zero imaginary flux at infinity, hence zero far field and zero exterior field. The jump relations then give its interior field on each occupied component a homogeneous impedance boundary condition with nonzero purely imaginary coefficient. Its interior Green identity forces zero boundary value, and then zero Cauchy data imply zero interior field. The jumps give zero density. The Fredholm alternative yields the inverse. This proof works component by component on the bounded side and uses connectedness only for exterior uniqueness; it assumes no connected obstacle or boundary. If desired eta's sign can be reversed together with the potential convention; its nonzero imaginary impedance is the only point used.

The radiation and uniqueness assertions can be checked directly: outside an enclosing sphere the complete spherical-harmonic radial expansion has only outgoing spherical Hankel factors. The leading outgoing coefficient of each factor is nonzero, so zero far field forces all coefficients to vanish. Analytic unique continuation then gives zero in the connected fluid. Green's first identity yields the nonnegative infinity flux k||w^infinity||_L2(S2)^2. Constant-coefficient unique continuation follows, for example, by harmonic lifting e^(kt)w(x) into four dimensions and harmonic analyticity. No continuation through an obstacle is inferred.

The same combined-potential construction for L2 data gives an outgoing solution smooth in the open exterior. If the data vanish on Gamma_C and are merely L2 on the separated Gamma_B, the solution and its normal trace are smooth to C: in the boundary equation the B-to-C block is smoothing, and elliptic regularity for the order-zero diagonal equation gives smooth C density. This also follows from local Dirichlet regularity. The far-field kernel is smooth jointly in angle and boundary position. The cross maps between separated boundary components, including trace-to-normal maps, have smooth kernels. In particular the bilinear pairings below extend to every z in L2(Gamma_B) by smooth approximation. If v_z=0 in the fluid, its L2 Dirichlet trace gives z=0.

The incoming problem is defined by complex conjugating the outgoing one, with conjugated data. It has the same Sobolev mapping properties. These are boundary solutions, not extra physical incident fields.

## 2. Local Dirichlet-to-Neumann kernel, with resonance and radiation retained

Let Lambda^+ be the outgoing DtN map for the WHOLE exterior of B union C; Lambda^- is incoming. Both use the solid-outward nu. They act from H^s(Gamma) to H^(s-1)(Gamma). The following exact local facts will be used:

1. Lambda^+ is bilinearly symmetric; its off-diagonal distribution kernel K(x,y), measured against surface area, satisfies K(x,y)=K(y,x).
2. Im K is smooth everywhere on Gamma times Gamma.
3. At x in any component and y=exp_x(te), with unit tangent e and t>0 small,

       Re K(x,y)=1/(2pi t^3)+O(t^-2(1+|log t|)).                 (2.1)

The CC block has these facts locally on C. Remote components change lower and smooth terms but not (2.1).

Here is a derivation that does not invert a possibly resonant single layer. Exterior Green representation, with these normals, is w=D^+f-S^+Lambda^+f. Taking the exterior trace of D gives

       S^+ Lambda^+ = -I/2 + K^+.                              (2.2)

On a smooth surface S^+ is elliptic of order minus one with principal symbol 1/(2|xi|_Gamma). To see the symbol, flatten in geodesic coordinates. Its leading kernel is 1/(4pi|x-y|); in two tangent dimensions the Fourier transform of 1/|h| is 2pi/|xi|. The remaining kernel terms have one lower order. The normal numerator in K^+ is nu_y dot(x-y)=O(|x-y|^2), so K^+ has order minus one. The smooth Taylor expansions of the surface and exp(ik r) give the usual classical symbol expansions to any order; off-component terms are smooth.

An elliptic parametrix P of S^+ is obtained by taking principal symbol 2|xi|_Gamma and recursively canceling the successive lower-order symbols. At each step multiplication by the nonzero principal symbol determines the next correction; smooth cutoff summation of these homogeneous corrections gives P S^+=I+R with R smoothing. This is a LOCAL high-frequency construction, not a global inverse, and is unaffected by interior Dirichlet eigenvalues. Equation (2.2) gives

       Lambda^+ = P(-I/2+K^+) - R Lambda^+.

Thus Lambda^+ is a classical operator of order one, with principal symbol -|xi|_Gamma and remainder of order zero. The composition R Lambda^+ is smoothing by the Sobolev mapping property. In tangent geodesic coordinates the off-diagonal inverse Fourier kernel of -|xi| is +1/(2pi|h|^3). The sign and constant can also be checked by differentiating at x_3=0 the halfspace Poisson kernel x_3/[2pi(|h|^2+x_3^2)^(3/2)]. An order-zero symbol has off-diagonal kernel O(|h|^-2(1+|log|h||)): decompose into dyadic frequency annuli, integrate by parts on each annulus to get C_N 2^(2j)(1+2^j|h|)^(-N), and sum; the harmless logarithm accommodates exceptional homogeneous terms. Geodesic area and metric corrections do not change the leading coefficient. This proves (2.1).

For the imaginary part, subtract the incoming version of (2.2):

 S^+(Lambda^+-Lambda^-)
     =(K^+-K^-)-(S^+-S^-)Lambda^-.

The difference Phi^+-Phi^-=i sin(kr)/(2pi r) is a smooth function of r^2 even at r=0. Both S differences and K differences are therefore smoothing. Applying the SAME parametrix shows Lambda^+-Lambda^- smoothing, including the remainder R(Lambda^+-Lambda^-). Since Lambda^- is entrywise conjugate to Lambda^+, this proves smoothness of Im K. Equivalently the sesquilinear flux identity gives (Lambda^+-Lambda^{+*})/(2i)=k F^*F, whose kernel is smooth; no infinity term may be dropped in that identity.

Finally outgoing-outgoing Green identity on a truncated exterior gives integral f Lambda^+ h = integral h Lambda^+ f. The infinity terms cancel bilinearly: the leading ik terms are equal and the remainder integral tends to zero by differentiated outgoing asymptotics. This proves symmetry and justifies use of the symmetric off-diagonal kernel. All of these statements apply to arbitrary finite boundary component sets in the stated smooth connected exterior.

## 3. Smooth physical normal graphs and complete first/second response

For each fixed rho in C_c^infinity(Xi;R), extend rho nu to a smooth compactly supported vector field in a tubular neighborhood of C, zero near B. For small positive and negative t its normal graph is embedded and bounds an obstacle obtained by an ambient diffeomorphism. All original components/topology and the connected exteriors persist. The same construction fixes A too when section8 is used.

The actual solution and its pullback to a fixed collar are twice smoothly differentiable in t, and smoothly so on every fixed fluid compact set. One way to check this without a nonlinear inverse assumption is to pull the combined-field equation in section1 back to the fixed boundary. Its kernels are smooth in t as bounded operators on each smooth-boundary Sobolev scale. Every differentiated singular kernel contains displacement differences V(x)-V(y), which compensate its extra singular derivative; the surface Jacobian and normal derivatives are included. Taylor's formula with integral remainder gives the operator derivatives. The inverse is differentiable by A_t^-1-A_0^-1=-A_0^-1(A_t-A_0)A_t^-1, iterated once more. The pulled-back plane data are smooth. Potentials away from the moving boundary are differentiated directly. Local elliptic regularity for the pulled-back smooth-coefficient equation gives the smooth one-sided boundary derivatives. These observations establish the needed C2 dependence for each fixed smooth rho, not a uniform inverse over arbitrary moving geometries.

Differentiating U_t(x+t rho nu)=0, holding the base point and base normal fixed, gives the EULERIAN fields w=U'_0 and a=U''_0:

       w|B=0,                 w|C=-rho g,
       a|B=0,                 a|C=-2rho partial_nu w-rho^2 partial_nu^2 U.

Both w,a are homogeneous and outgoing because the prescribed incident plane is fixed. On the old C, U=0 and all tangential derivatives of its trace vanish. The normal-coordinate Laplacian is partial_nu^2+H partial_nu+Delta_Gamma at the boundary, so partial_nu^2 U=-H g. Therefore

       a|C=2rho Lambda_CC(rho g)+H rho^2 g.                   (3.1)

Lambda_CC is the FULL block with zero B data; it includes all interaction with B and all C components. In particular it is not a free-space or single-component approximate multiplier. B is fixed, so J1=partial_nuB w and J2=partial_nuB a without omitted normal-motion terms. A curve with a second normal acceleration eta would add -eta g on C, hence J1(eta); that addition vanishes when tested by a first-order annihilator.

## 4. Exact real adjoint and the fixed-plane phase facts

For z smooth first, v=v_z is outgoing with traces (conjugate(z),0). Green's bilinear identity with w, using the negative obstacle normals on the fluid side, gives

       integral_B conjugate(z) partial_nu w
          = integral_C w partial_nu v
          = -integral_C rho g q,                             (4.1)

where q=partial_nu v on C. The outgoing-outgoing infinity integral is zero as in section2. The corresponding identity with a has +integral_C a q on the right. Smooth approximation in z, and the smooth cross-boundary kernels from section1, extend (4.1) to all z in Y. Taking real parts and using arbitrary compactly supported real tests proves (A).

Two elementary but essential physical facts hold on EVERY nonempty C patch. First g cannot vanish identically on an open patch. Second, where g is nonzero its phase cannot be constant on any open patch. Indeed, zero Cauchy data for a smooth Helmholtz field on a smooth boundary patch permit zero extension across that patch: both the normal delta and the Dirichlet double layer vanish. The extension is distributionally homogeneous, hence analytic by elliptic regularity; it is zero locally and then in connected G. If g vanished on a patch this applies to U. If g had constant phase theta_0, it applies to Im(exp(-i theta_0)U). Both conclusions contradict the fixed plane at infinity: U=p+O(1/r), and along suitable points t_n d the real or imaginary component of exp(-i theta_0)p equals one. This does not require an analytic obstacle.

There is also a constant-multiplier obstruction. If on some open C patch

       q=i a_0 conjugate(g),       a_0 real constant,

then v-i a_0 conjugate(U) has zero Cauchy data there. Unique continuation on the ACTUAL connected G gives v=i a_0 conjugate(U) on G. The left side is outgoing and O(1/r); for a_0!=0 the right side has modulus |a_0|+O(1/r) at infinity. Thus a_0=0, then v=0 and z=0. This uses no incoming-part deletion and no extension through a whole obstacle solid.

## 5. Full quadratic response and the singular-kernel test

Suppose z annihilates every first derivative for rho supported in Xi. Then Re(gq)=0 on Xi. Pair (3.1) with v using (4.1)'s Green relation. The curvature term is zero precisely because of this condition, yielding

       <z,J2(rho)>_R=2 Re integral_C rho q Lambda_CC(rho g).    (5.1)

Now suppose this is zero for every real rho supported in Xi. Polarization, first for functions with disjoint supports, and the symmetry of K, give the pointwise off-diagonal identity

       Re{[q(x)g(y)+q(y)g(x)]K(x,y)}=0                       (5.2)

for every distinct x,y in Xi. More explicitly, polarization gives the integral of this smooth off-diagonal function against arbitrary pairs of disjoint real bump functions; shrinking their supports gives (5.2). No claim about the kernel on the diagonal is needed.

Choose a small connected patch V compactly inside Xi with g nonzero. This is possible by section4. On V write

       g=R exp(i theta), R>0,        q=i b conjugate(g),

where theta is a smooth local phase and b is REAL and smooth; the last assertion follows from Re(gq)=0. This notation is local only and never divides at a zero of g.

Put Z=conjugate(g(x))g(y). Direct expansion gives

 q(x)g(y)+q(y)g(x)
       =-(b(x)-b(y)) Im Z + i(b(x)+b(y)) Re Z.

Thus (5.2) is equivalent, after multiplying by minus one, to

 (b(x)-b(y)) Im Z Re K(x,y)
       +(b(x)+b(y)) Re Z Im K(x,y)=0.                        (5.3)

Fix x in V and a unit tangent e. Set y=exp_x(te), t>0. Smooth Taylor expansion gives

 b(x)-b(y)=-t db_x(e)+O(t^2),
 Im Z=t R(x)^2 dtheta_x(e)+O(t^2).

The first product in (5.3), using (2.1), therefore equals

       -R(x)^2 db_x(e)dtheta_x(e)/(2pi t)+O(1+|log t|).

The other product is bounded because Im K is smooth. Multiply (5.3) by t and let t decrease to zero. It follows that

       db_x(e)dtheta_x(e)=0 for EVERY tangent direction e.    (5.4)

Two nonzero real linear forms on a two-dimensional tangent plane cannot have identically zero product: the union of their two kernel lines is not the whole plane. Hence, at each x, either db_x=0 or dtheta_x=0. The set where dtheta is nonzero is dense in V: otherwise theta would be constant on a nonempty smaller connected open patch, forbidden by section4. Thus db=0 on a dense set and by continuity throughout V. Since V is connected, b is constant there. The constant-multiplier obstruction of section4 forces z=0.

This proves the first assertion of (B). Notice the genuine three-dimensional surface singularity: the quadratic numerator is O(t^2), the DtN kernel is O(t^-3), and the resulting t^-1 term cannot be canceled by the smooth imaginary kernel. No finite modes, numerical coefficients, or positivity assumption about a complex field was used.

## 6. Hilbert-space conclusion and the limits of the real span

If the closed real span of the first and second derivatives were a proper closed subspace of Y, the real Hilbert orthogonal projection would give a nonzero z annihilating both sets. Section5 excludes it. This proves the dense-real-span assertion of (B). The argument treated every L2 dual: q is smooth on C by separation, and zero v implies its whole B trace z=0.

For a finite-dimensional complex N of smooth B functions, let Q be the L2 orthogonal projection onto N^perp. A real annihilator z in QY pairs with QJ exactly as with J. The same result proves density in QY.

Finally suppose a continuous real linear functional is constant on the actual normal traces of all sufficiently small graphs supported in Xi. Subtract its value at the base graph and differentiate along every t rho. It annihilates J1 and J2, hence is zero. By the affine version of real Hilbert separation, the closed real affine hull of that actual local image is Y. Every C-infinity neighborhood admits t rho for all sufficiently small t for any fixed smooth rho, so the argument applies to each such neighborhood.

This conclusion allows arbitrary SIGNED real affine combinations of distinct physical outputs. Those combinations are not themselves asserted to be physical outputs. Likewise a single graph has a nonnegative t^2 coefficient for its quadratic term. The conclusion does not identify the nonlinear attainable set or its cone, and provides no bounded right inverse or exact matching. These are substantive missing implications, not technical omissions silently filled by density.

## 7. Source and interaction accounting

For a homogeneous fluid field v with possibly nonzero trace f on a fixed wall, its zero extension across the solid satisfies

       L(1_G v)=(partial_nu v)delta_Gamma
                     +div(f nu delta_Gamma).

Testing this formula gives integral_Gamma phi partial_nu v-f partial_nu phi. Hence w and a above retain BOTH terms whenever their C traces are nonzero. The whole B normal source is also present although their Dirichlet trace there is zero. The DtN solve and its differentiated boundary conditions incorporate the induced normal response on every component. No moment identity removes any local layer. The same fixed p is used at every real deformation, with no cavity forcing or active fluid source.

## 8. Old exact shell interface, supplied completely

Under the extra hypotheses of (D), let E be the Dirichlet k^2 eigenspace on the fixed bounded smooth connected shell Omega. Standard compactness of H_0^1(Omega) into L2(Omega) makes this eigenspace finite dimensional; elliptic regularity makes its elements smooth to the boundary. The outer normal-trace map is injective: if phi and its normal trace vanish on all of B, zero Cauchy extension on any B patch followed by continuation in connected Omega gives phi=0. Thus N(E) is a finite-dimensional complex smooth subspace of Y. No multiplicity is prescribed.

For ANY sufficiently small admissible C_t separated from B, the following equivalence is exact:

    f_(A union C_t)=f_(B union C_t)
       if and only if g_B(t) belongs to N(E).                (8.1)

For the forward direction, equal complete far fields give equality of the actual fields in the connected exterior of B union C_t by Rellich and unique continuation. U_(A union C_t) is already defined through the entire shell; it is zero on A and, by exterior equality and smoothness, on B. Its restriction phi is in E and its normal trace at B is g_B(t).

Conversely choose phi in E with outer normal trace g_B(t). Glue phi in Omega to the ACTUAL U_(B union C_t) outside B union C_t. The traces on B are both zero and the normal derivatives measured with the SAME nu_B agree. Green testing shows no delta or double-layer remains at this artificial interface. The glued function is weakly homogeneous and elliptic regularity makes it a smooth solution on the whole connected exterior of A union C_t. It vanishes on the WHOLE A and C_t boundaries and has exactly p plus an outgoing scattered part at infinity. Exterior uniqueness identifies it with U_(A union C_t), proving the far-field equality. The A and C normal sources remain; only the legitimately matched B interface is removed. No field has been assumed equal in an inaccessible solid.

## 9. New application: localized common-component perturbations break a given match

At the hypothetical exact pair in (D), (8.1) gives QG(0)=0 for N=N(E). The space QY is nonzero (indeed infinite dimensional), since Y is infinite dimensional and N finite. From section6 there exists rho supported in the prescribed Xi such that QJ1(rho) or QJ2(rho) is nonzero. If some QJ1 is nonzero, choose it and use the C1 expansion QG(t)=t QJ1+o(t). Otherwise all first derivatives vanish after Q, and choose QJ2 nonzero; then QG(t)=t^2 QJ2/2+o(t^2). In either case QG(t)!=0 for every sufficiently small t!=0, in L2 and hence as a complete smooth normal trace.

All these are actual admissible normal graphs and actual fields. Applying (8.1) at each such t proves that the TWO actual complete far fields differ. This is an instability statement conditional on a given exact pair, not a construction of that pair or a contradiction to its isolated existence. It preserves C and all components, and neither deletes the core nor assumes a path connecting an arbitrary pair to a different geometry. It proves exactly (D).

## 10. Primary sources checked; statements, context and limitations

1. M.S. Joshi and W.R.B. Lionheart, *An inverse boundary value problem for harmonic differential forms*, arXiv:math/9911212, Proposition3.1 and its adjacent DtN argument. In the paper's smooth compact Riemannian boundary setting, the Laplace system factors modulo smoothing into normal first-order factors whose tangential principal symbol is |xi| times identity; the boundary DtN agrees with the chosen factor modulo smoothing. Its proof recursively cancels symbol errors. We read that proof and its definitions. Only the scalar local principal-symbol method is relevant here; the paper's metric-recovery theorem and differential-form boundary conventions are NOT imported. Section2 independently derives the needed outgoing Helmholtz kernel by layer parametrices, retaining resonance and the sign of our normal.

2. E.L. Lakshtanov, *Spectral properties of the Dirichlet-to-Neumann operator for exterior Helmholtz problem and its applications to scattering theory*, arXiv:0810.3268, Theorem1 proof, equation(6). For real positive k, a smooth exterior outgoing solution with Dirichlet trace f satisfies Im integral_boundary conjugate(f) partial_nu w = k||w^infinity||^2 in the exp(ikr)/r convention. Its direct Green proof and definitions were read. This is a radiation foundation, not a fixed-plane inverse theorem. Our bilinear and incoming/outgoing identities are given separately in sections1--2.

3. M. Costabel and F. Le Louer, *Shape derivatives of boundary integral operators in electromagnetic scattering*, author preprint CoFLL_shape_derivatives_20100206.pdf, Lemma3.5, Theorem4.4 with proof, Corollary4.5, Examples4.7--4.8, Theorem4.9 with proof. The applicable statements concern smooth pulled-back weakly singular pseudo-homogeneous boundary kernels on smooth surfaces: parameter derivatives preserving the kernel class give bounded operator derivatives; an invertible operator family has derivative of inverse -A^-1 A' A^-1; potentials are smoothly differentiable away from the moving surface. We read the relevant proof and pullback definitions. We apply this only to scalar acoustic combined layers, as reconstructed in section3, not to an electromagnetic inverse result or a nonlinear inverse theorem.

Exact downloaded files, extraction commands and hashes are retained in primary/ and PRIMARY_RETRIEVAL.json. Bounded theorem/web searches did not establish priority or a direct antecedent of sections5--9. No worldwide novelty is claimed. The proof above contains its carrying local calculations and exact old interface; no unavailable historical parent or service verdict is used.

## Final scope

S(A)--(D) follows. The original full-class uniqueness/counterpair alternative remains UNRESOLVED. The next physical question is the actual SIGNED nonlinear attainable cone and a controlled exact correction of the complete shell mismatch; density of a real affine hull does not answer it. No original formalization or original terminal audit is claimed.
