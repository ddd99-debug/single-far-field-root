# Testing an unrestricted outer wall against the actual plane forcing

AUTHOR C, independent research; no nonauthor acceptance. This is a concrete further test after the fixed finite-block countertest in PROOF.md. It is still a seed-neighborhood obstruction and is explicitly NOT C101 main success, a beyond-seed cost estimate, or a CB/SC terminal theorem.

All definitions, actual seed, physical forward problem, source/control family, fixed original p, and one-sided jet construction are as in PROOF.md, C1–C3b. The source is exactly (1); no amplitude-rescaling control is added. The inner radius rho_A belongs to V_N, with N=3 the definite case, but the OUTER wall is now an arbitrary sufficiently small real smooth radial graph around b. In particular no bound on its angular support is imposed, even at nonzero source parameters. All real inner harmonics are allowed, not only zonal ones.

The mechanism being tested is: solve one real outer zero equation nonlinearly with ALL outer modes, then try to make its remaining complete phase residual zero by moving the finite inner geometry and permitted source parameters. It does not use a pointwise bounded inverse of the full two-wall system.

# lemma O1: exact all-angular outer-wall elimination

## statement

Near any seed parameter lambda0, the actual inner field determines a unique real radius r_eta(theta) near b satisfying one real component of the outer zero equation. This radius is jointly real analytic in the finite parameters eta=(rho_A,t,z,c,lambda) and theta. Every sufficiently close smooth outer radial zero wall must be this graph. The remaining full equation is a real-analytic Hilbert-valued residual in eta, involving every angular mode.

## proof

Remove only the seed's specified source phase by writing W_eta(r,theta)=e^(-i chi)U_eta(r theta). With zeta=u+iv, v=1/10 fixed, define the real-linear scalar maps

    R_lambda f=(zeta*conj(f)-conj(zeta)*f)/(zeta-conj(zeta)),
    S_lambda f=(f-conj(f))/(zeta-conj(zeta)).

For real parameters they take real values and f=R_lambda f+zeta S_lambda f. The denominator 2iv is a fixed nonzero source constant, not a normal trace; this operation does not divide by a zero of the physical normal.

At the actual seed W0=phi0+zeta phi3 P3, so

    R_lambda W0(r,theta)=phi0(r),
    partial_r R_lambda W0(b,theta)=alpha0=-1/(ab)!=0.            (O1)

The actual inner outgoing field is jointly analytic on a fixed real/complex neighborhood of r=b, because that neighborhood is strictly separated from A and its layer kernels are analytic. Complexification of the real-linear maps is by reflecting coefficient Taylor series, not by treating moving complex arguments as complex conjugates. Thus R_lambda W_eta is real analytic in all finite parameters, r and sphere charts. Its radial derivative stays away from zero uniformly on S2 in a small neighborhood of (b,eta0).

For an explicit scalar construction, iterate

    r -> b-[R_lambda W_eta(r,theta)-alpha0*(r-b)]/alpha0.

After shrinking the neighborhood, this is a contraction in a fixed small r-disk, with derivative modulus at most 1/2 and image in that disk. The same bounds hold on slightly smaller complex parameter/angular charts. Uniform convergence of the analytic iterates gives the analytic root r_eta(theta). Compactness of S2 supplies common margins and uniqueness glues the chart constructions. This is an exact scalar implicit solution, not a finite-mode fit. In general r_eta has infinitely many angular coefficients.

Set

    Z(eta)(theta)=S_lambda W_eta(r_eta(theta),theta).             (O2)

It is real analytic into real L2(S2), by uniform analytic continuation on the chosen compact charts, or differentiation of the bounded analytic kernels and the scalar root. Every outer radial graph sufficiently close to b which is a full zero wall must solve its R equation, hence must equal r_eta by uniqueness; it is a full zero wall exactly when Z=0. The scalar ||Z||L2^2 is real analytic and vanishes exactly for the full remaining wall equation. This Hilbert norm encodes exact zero only and is not used as the weighted analytic adjoint. QED.

# lemma O2: the actual plane response has an unavoidable infinite phase tail

## statement

Let U_p be the ACTUAL total field for the inner ball B_a under p=e^(ix3), and let q_b=partial_r U0(b)=e^(i chi)(alpha0+beta0 zeta P3), beta0=-1/(b^2 E_3), a real nonzero constant. Then

    D(theta)=Im[conj(q_b(theta))*U_p(b,theta)]                   (O3)

has infinitely many nonzero spherical harmonic coefficients. Consequently no finite angular function can cancel this phase forcing, even after allowing an arbitrary real outer normal velocity.

## proof

Exterior Dirichlet uniqueness gives the complete expansion

    U_p(r,mu)=sum_(l>=0) (2l+1)i^l
          [j_l(r)-j_l(a)H_l(r)/H_l(a)]P_l(mu),
    F_l:=(U_p(b))_l=(2l+1)i^l[j_l(b)-E_l j_l(a)].               (O4)

The same inner field supplies the outer trace; it is not the outer ball's own scattering density. All l occur. At fixed positive a<b, the radial power-series estimates give, with D_l=(2l-1)!! and A_l=b^l/D_l,

    F_l=i^l A_l(1+O(1/l)),
    |E_l j_l(a)/j_l(b)|=O((a/b)^(2l+1)).                       (O5)

The first O term may be treated as complex; it tends to zero. These are exact asymptotic estimates proved by factoring the leading terms in the convergent radial series. No truncated numerical tail or sign at a sampled l is used.

Multiplication by P3 has only shifts -3,-1,+1,+3. Write

    (P3 F)_l = d_l F_(l-3) + e_l F_(l-1)
                               +f_l F_(l+1)+g_l F_(l+3).

The four real coefficients are uniformly bounded by the Legendre three-term recurrence. The upward coefficient satisfies

    d_l = leading(P3)*leading(P_(l-3))/leading(P_l) -> 5/16>0,
    leading(P_j)=2^(-j) binomial(2j,j).

Meanwhile A_l/A_(l-3)=b^3/[(2l-1)(2l-3)(2l-5)]=O(l^(-3)) and A_(l-1)/A_(l-3)=O(l^(-2)); the other ratios are smaller. Put C=e^(-i chi)*beta0*conj(zeta), which is nonzero. Taking the l-th coefficient of (O3) therefore gives

    D_l^(phase)=d_l A_(l-3) Im[C i^(l-3)]+o(A_(l-3)).          (O6)

The alpha0 F_l contribution is lower by O(l^(-3)). Among the four residue classes of l modulo four, at least one has |Im[C i^(l-3)]|>=|C|/sqrt(2). Along that infinite class, (O6) is nonzero for all sufficiently large l. This proves the assertion without assuming any phase sign or shell simplicity. The normalization is the P_l expansion; orthonormal harmonic coefficients differ by a nonzero real factor, so nonvanishing is unchanged.

For a real outer normal velocity h, Im[conj(q_b)*q_b*h]=0 identically. Thus an arbitrary all-angular real h cannot affect (O3). No division by q_b occurs. QED.

# lemma O3: nonlinear and delayed activation cannot evade the phase test

## statement

There is no analytic exact-state arc in the parameters of O1 with t(s)>0, starting from a seed, even with the unrestricted outer graph r_eta from O1.

## proof

Let t(s)=kappa s^m+O(s^(m+1)), kappa>0, be its first nonzero plane coefficient. By C3 and the genuine inner-fluid pullback C3b, the Eulerian U_n for n<m have finite angular support: the incident jets are finite and the inner boundary is a finite-harmonic radial graph. This conclusion uses ONLY the inner geometry and physical outgoing solver; the outer geometry has not been truncated.

For n<m, the coefficients of r_eta(s)-b are also finite angular sums. To see this, differentiate the EXACT real root equation R_lambda[e^(-i chi)U_s(r_s theta)]=0. At order n the only new radius coefficient is multiplied by the nonzero CONSTANT alpha0 in (O1). The other terms involve finite angular U_j, j<=n, finite prior radius coefficients, and scalar lambda derivatives. Induction proves finite support. Division here is only by alpha0, not by a variable complex normal or one of its zeros.

At order m, C3b shows the inner boundary value U_m(a) is finite angular: its moving-wall remainder uses finite inner-radius coefficients and U_j with j<m. Since U_p(a)=0 and g_m=kappa p+finite regular modes, outgoing spherical Dirichlet uniqueness gives

    U_m=kappa U_p+V_m,

where V_m has finite angular support on the entire reference exterior. The complete order-m OUTER zero equation is

    kappa U_p(b)+q_b h_m+G_m=0,                               (O7)

where h_m is the real order-m coefficient of its radius (not assumed finite angular), and G_m is finite angular from V_m and the previously determined moving-wall/source/parameter jets. Every derivative of t,z,lambda,c in C3.1 is retained; center speed is not treated as a free source column. At the spherical base a radial velocity is the true normal velocity.

Multiply (O7) by conj(q_b) and take imaginary parts. The arbitrary h_m disappears by REALITY, while Im[conj(q_b)G_m] still has finite angular support because q_b has degrees 0,3. The remaining term kappa D from (O3) has infinitely many nonzero coefficients by O2. This is impossible. QED.

# theorem O: unrestricted outer-wall rescue fails in this local competitor

## statement

Fix any finite N>=1, particularly N=3, and the exact task source (1) with all real z,c,lambda parameters retained. Near every auxiliary seed, there is NO exact state with t>0 whose inner material is a sufficiently small V_N radial deformation of B_a and whose outer wall is ANY sufficiently close smooth real radial graph around b. The exclusion is uniform in a neighborhood of the compact seed lambda cylinder. There is no bound uniform in N and no assertion about a nonlocal outer wall, an inner wall with unrestricted angular content, or a positive-t base state outside this neighborhood.

## proof

O1 identifies every possible nearby smooth outer wall with its unique exact real-component graph; no regular root selection is assumed. Its remaining exact zero set Z=0,t>0 is semianalytic in the finite parameters (inner geometry plus the actual source coordinates). The primary rectilinearization theorem stated and checked in C5 therefore supplies an analytic positive-t arc if such exact states accumulate at a seed. O3 excludes that arc. Compactness of the seed cylinder gives a common neighborhood as in theorem C. All geometries used in this neighborhood have distinct, positively separated complete SC walls and connected exteriors. The actual inner outgoing solution, both complete traces and every angular mode are retained throughout. QED.

## Meaning and honest boundary

This tests a concrete infinite-mode geometry mechanism: giving the outer wall ALL modes does not rescue a finite-harmonic inner deformation near this seed. The obstruction is the actual full plane phase forcing (O3)–(O6), not an arbitrary dual polynomial, a worst-direction inverse estimate, or a finite residual. It permits ordinary and arbitrarily delayed plane activation and, through the complete analytic zero set, rules out a flat or discontinuous choice of nearby roots as well.

It does not reach a new actual positive-t state beyond the original chart. The unresolved competitor is to move the INNER wall with genuinely infinite angular content (or use a nonlocal geometry), compute its actual outgoing field, and control its full nonlinear phase correction. The finite-N exclusion neighborhoods may shrink with N; allowing all inner modes is not a limit of this theorem. No endpoint pair, source-specific beyond-seed cost bound, or general CB/SC exclusion is supplied. This is an honest researched boundary, not C101 main success.
