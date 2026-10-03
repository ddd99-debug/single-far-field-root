# Subsidiary physical chart test: exact shell spectrum does not attach the actual source

AUTHOR_RESEARCH. This is a bounded source-origin countertest, not the lane's main attained-state estimate and not a new zero-control state. It uses an asymmetric degree-seven outer perturbation, and does not pursue the separate mirror-symmetric competitor assigned to C. Historical shell rank-two and Hadamard identities are preparation only; the nontrivial test below realizes an exact nonlinear shell chart and evaluates the ACTUAL source field on it.

## Statement

At the exact C095 seed radii a,b, there is a real analytic one-parameter family of valid, strictly nested, axisymmetric ball-like materials

    A_s=B_a,
    B_s={r theta:0<=r<b+rho_s(theta)},
    rho_s=s P7+x0(s)P0+x3(s)P3+x6(s)P6,
    xj(s)=O(s^2),                                     (S1)

for which the COMPLETE axisymmetric Dirichlet eigenspace of -Delta at eigenvalue 1 on B_s\closure(A_s) has dimension exactly two. Every complementary radial/angular eigenmode is retained in the construction. The claim is about the axisymmetric restriction, not the entire nonaxisymmetric multiplicity.

Nevertheless, for every sufficiently small nonzero s, every lambda in the original cylinder, t=0, z=0 and c1=c2=0, the actual inner-obstacle total field U0(lambda) has nonzero full outer trace. In the reference angular L2 norm,

    ||U0((b+rho_s)theta)||_L2(S2)
      >= [5 |alpha|/sqrt(181)] sqrt(4pi/15) |s|.        (S2)

The inner material has barycenter zero exactly. No free source or shell field is substituted for the true outgoing solution. Thus even an exactly realized double-eigenvalue shell chart is not a zero-control scattering chart.

## Dependencies and complete spectral reduction

At the seed, the exact radial proof and stored directed checks exclude resonances l=1,2,4,5,6; the all-degree energy argument excludes every l>=7 since b^2<49<l(l+1). The only resonant radial degrees are 0 and 3. In the AXISYMMETRIC space each contributes one function, so the entire eigenspace is

    E=span_R{e0,e3}, e0=phi0(r), e3=phi3(r)P3(mu).

The full three-dimensional shell has all seven azimuthal l=3 modes; they have not been called absent. Since both geometry and incident family in this test are axisymmetric, the axisymmetric space is invariant and all its degrees are kept.

Here is a complete complement solve rather than a finite-mode eigenvalue approximation. Let H be the real axisymmetric H1_0 space of the round shell, and W its closed L2-orthogonal complement to E. Pull the nearby shell back by a radial diffeomorphism equal to the identity near the inner sphere and carrying the outer sphere to its graph. Its fixed-domain symmetric form at frequency one is

    a_rho(v,w)=integral [A_rho grad v . grad w-J_rho v w].

The coefficients are convergent matrix power series in the C2-small graph and are bounded perturbations of the round coefficients. The form is bilinear for its complexification. On H the round form is the positive Dirichlet form minus the compact L2 term. Compactness follows from the angular-energy tail and the one-dimensional radial compactness argument already given in C095 analytic_foundations. Thus it is Fredholm, with kernel exactly E. On W its restriction is invertible: a weak kernel on W would have a_rho0(v,e)=0 automatically for e in E and hence be a full kernel orthogonal to E, so would be zero; the same compact perturbation argument yields a bounded inverse. This keeps the COMPLETE infinite complement.

For each nearby rho and i=0,3 solve uniquely in W

    a_rho(e_i+y_i,w)=0 for every w in W.

The inverse is a convergent Neumann series about the round W inverse. Consequently y_i depends analytically on rho in H. Put v_i=e_i+y_i and

    F_ij(rho)=a_rho(v_i,v_j), i,j in {0,3}.             (S3)

The matrix F is real symmetric for real rho and analytic. Every weak solution of the full frequency-one Dirichlet problem is exactly sum c_i v_i with F c=0: decompose any solution into E+W and use uniqueness of the W solve. In particular its axial kernel has dimension two exactly when ALL three entries of F vanish. Regularity of these eigenfunctions up to the smooth analytic boundaries follows from the uniformly elliptic Dirichlet equation, using local energy/difference-quotient estimates and its normal equation; no finite spectral truncation is involved.

## Exact finite derivative and nonlinear realization

At the origin y_i=0. The derivative of (S3) is the actual shape derivative of the form on kernel vectors. For outer normal speed h and fixed inner wall, integration by parts gives

    F'_ij[h]=-b^2 integral_S2 h (partial_r e_i)(b)(partial_r e_j)(b) dOmega.

One can verify the sign directly: differentiate the pulled energy form, write its integrand as the divergence of

    (grad e_i.grad e_j-e_i e_j)V
       -(V.grad e_i)grad e_j-(V.grad e_j)grad e_i,

use Delta e_i=-e_i and the zero boundary values, and take V.hat_n=h. The outer term is minus the normal product; the inner deformation is zero. Contributions involving y'_i vanish because e_i is in the full round kernel.

The actual seed outer normals are alpha and beta P3. In coordinates (F00,F03,F33), the derivative columns for outer graph controls P0,P3,P6 are

    P0: (-4pi b^2 alpha^2, 0, -4pi b^2 beta^2/7),
    P3: (0, -4pi b^2 alpha beta/7, 0),
    P6: (0, 0, -400pi b^2 beta^2/3003).                (S4)

All diagonal entries of this triangular 3x3 Jacobian are nonzero. The exact integral in the last entry follows from the P6 coefficient 100/231 in P3^2 and integral P6^2 dOmega=4pi/13. The P7 derivative is zero because each product of seed normal factors has degree at most six, and P7 is orthogonal to it. These are finitely many exact integral calculations, not a computation of the whole field by finitely many modes.

For completeness, analytic local solvability of F=0 can be obtained directly. Let J be the invertible Jacobian (S4), x=(x0,x3,x6), and consider x -> x-J^-1 F(x,s). Its x derivative is zero at (0,0). On a sufficiently small common complex polydisk it is a contraction with constant <=1/2. Since F(0,s)=O(s^2), it maps a ball |x|<=C|s|^2 into itself after increasing C. Its iterates converge uniformly and analytically in s; reflection and uniqueness make x(s) real for real s. Hence (S1) satisfies F=0 EXACTLY and the full axial kernel dimension is two. This argument is for the complete elliptic form, not an eigenvalue equation in a truncated subspace.

For sufficiently small |s|, b+rho_s remains positive and greater than a by a fixed gap, and its radial graph is an embedded analytic sphere. The inner ball is centered and unchanged. The degree-seven coefficient is exactly s and cannot be canceled by the three correction modes, so the outer material is nonround and is not merely a translate for s!=0. Each entire material has connected exterior.

## Actual source-specific residual, with no assigned shell eigenfunction

Under q0(lambda) the actual total field exterior to A_s=B_a is exactly

    U0=e^(i chi)[phi0(r)+zeta phi3(r)P3(mu)]

for every s. Its outgoing part is the exact C095 finite Hankel field with singularity only at the origin, inside A_s. Thus the outer trace in (S2) is the actual physical trace in the common fluid.

For real r and mu, the old real projection satisfies

    R_lambda[e^(-i chi)U0(r,mu)]=phi0(r).

Because phi0(b)=0 and phi0'(b)=alpha!=0, there is a fixed real radius window in which

    |phi0(b+h)|>=|alpha| |h|/2.

For small s the whole graph lies in that window. Orthogonality of the FOUR graph modes gives

    ||rho_s||_L2 >= |s| ||P7||_L2=|s|sqrt(4pi/15).

The norm of R_lambda on C viewed as R2 is sqrt(1+(u/v)^2)<=sqrt(181)/10 on the task cylinder. Apply this pointwise and integrate to obtain (S2). The lower bound is a full-function estimate uniform in lambda. It is not a small numerical residual or a fabricated near-root.

This test holds at t=0 with the exact auxiliary source. It does not assert exclusion for every possible translated source center, for a source-dependent moving lambda/t family, or for all zero-control states. It cannot be turned into a positive-t finite-inner theorem without its additional hypotheses; the separately read C101 result already covers that local question in its own N-dependent scope.

## The exact attachment equation that a successful spectral chart would need

For any smooth nested shell in such an axial double-eigenvalue chart, let b_i be the physical OUTER normal traces of a real eigenbasis, and let

    D_B g=partial_nu g-T_B(g|boundary B)

use the COMPLETE outgoing exterior DtN of the actual outer material. Then a two-wall total field with entire incidence g exists if and only if

    D_B g in span_C{b_0,b_3}.                         (S5)

Necessity: the actual total field belongs to the shell eigenspace, and its exterior restriction is the unique outer-obstacle total field, giving the same complete normal trace. Sufficiency: a shell eigenfunction with normal trace D_Bg has the same zero value and normal derivative on B as g+P_B[-g]. Joining them across B gives a weak Helmholtz field without a surface source, smooth by local elliptic regularity, zero on the entire inner wall and outgoing after subtracting g. Exterior uniqueness identifies it with the actual A field. No value inside A or through material has been used.

Equation (S5) is an infinite function equality on the actual boundary. All angular modes, both Cauchy datasets, actual normal/area factors and the original source remain. The example (S1)-(S2) fails it for the actual q0 despite its exact shell spectrum. Consequently solving F=0 alone is not a source realization, and a finite spectral discriminant cannot manufacture a starting zero-control state.

## Conclusion of the bounded test

This is a new written source-specific countertest to a proposed STATE ORIGIN, not a new physical obstruction to all continuation. It furnishes no actual zero-control state beyond the old section. The missing estimate for this route is the actual full-function source attachment (S5), with its tail and parameter/geometry cost; (S4) does not supply it. This subsidiary branch is closed at that researched boundary.

Reproduction: use the full seed radial proof and exact stored radial certificate, the fixed-domain Neumann complement solve and contraction above, and direct Legendre orthogonality. No external spectral theorem was imported as a black box, no certificate was replayed, and no floating computation occurred.
