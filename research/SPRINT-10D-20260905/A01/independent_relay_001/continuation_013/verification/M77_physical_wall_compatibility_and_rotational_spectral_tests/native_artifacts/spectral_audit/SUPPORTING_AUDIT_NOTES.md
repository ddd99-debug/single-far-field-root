# Independent second audit: supporting Sections 2–5 and item 8

Run: `20260909T080955Z_2ee7ec0415d4`.

RH_MODE: `AUDIT_RH`. Evidence boundary: current complete user statement/proof and current instructions only. No earlier verdict, author agreement, or historical source-read assertion was used. Requested model/effort: `gpt-6-astra` / `ultra`; effective backend: `UNVERIFIED`. Root separately audits the Potthast source and its applicability. This helper reconstructs the deductions beginning with supporting Section 2, in their supplied order, and then the added-obstacle bridge.

No critical error or gap was found in this second delegated portion. The qualifications concerning smooth real controls, stronger range norms, auxiliary fields, and the physical existence premise are essential and are preserved below.

## Assumptions and dependencies

The physical incident field remains exactly exp(ik x·d), with k>0 real. D is bounded and smooth, its exterior G is connected, and its physical field U is zero on Γ=∂D. The compact connected smooth embedded closed surface Σ is contained in G and has U=0 everywhere on it. Thus Σ and Γ are positively separated. Normals point outward from D and from the bounded side B of Σ. Both q_D and q are smooth complex functions. The shape controls h on Γ and s on Σ are smooth and real in the physical derivative problem.

The source-based derivative theorem is treated as an explicit dependency handled separately by root, not accepted here from its citation. With that dependency, its outgoing derivative w_h has boundary data -h q_D and zero incident-field derivative. The remaining checks use direct differentiation, Green identities, spectral decomposition, and the displayed exact radial formulas.

## Supporting Section 2: real projection and smooth divisibility

At a moving physical boundary point y+t hν_D, differentiation of U_t=0 gives w_h+h∂ν_D U=0. Tangential derivatives vanish because the initial trace is identically zero. At a moving remote wall point x+t sν_Σ, the corresponding chain rule gives L(h,s)=A h+s q, with A h=w_h|Σ. Real compactly supported normal extensions in the disjoint tubular neighborhoods realize the two smooth motions. Their small ambient diffeomorphisms preserve separation, smoothness, and connectedness of the original exterior.

For a prescribed smooth complex residual r=f-A h, a real multiplier s must satisfy r=q s. Multiplication by conjugate(q) and taking imaginary parts gives the necessary condition Im(conjugate(q)A h)=Im(conjugate(q)f). If q never vanishes, this condition is equivalent to r/q being real; its value is Re(conjugate(q)r)/|q|², a smooth real function because the compact surface has a positive minimum of |q|. At zeros of q, the exact condition remains r∈q C∞(Σ;R); projected compatibility alone is weaker.

The local example verifies that even vanishing of the residual on the zero set is insufficient. For U_0=e^(iky)t(x²-t²/3), the x and t second derivatives of its polynomial factor are 2t and -2t, while the y derivatives cancel k². For W=e^(iky)x, its polynomial factor is harmonic and the same y cancellation holds. On t=0, q_0=e^(iky)x² and r=e^(iky)x. Their projected product is x³, a real function; r vanishes where q_0 vanishes. Yet their real quotient is 1/x off the zero line and cannot extend continuously. This is a local auxiliary Helmholtz calculation at h=0, not a physical counterexample or an assertion that other controls cannot change the residual.

The sufficiency statement concerning smooth divisibility is for a fixed smooth h, as defined in this section. The later mathematical L² extension of h does not by itself furnish a smooth physical shape control.

## Supporting Section 3: flux identity, nonzero q, and scope

The region E=B\closure(D) is bounded and smooth, possibly disconnected. Since Σ is positively separated from D, no connected component of D crosses Σ; Γ∩B is a union of complete boundary components. The boundary of E is Σ together with Γ∩B. Its normal is ν_Σ on Σ and -ν_D on Γ∩B. Summing Green identities over any components is legitimate.

Because k is real, conjugate(U) and w_h satisfy the same Helmholtz equation in E. The complete zero trace of U on ∂E gives

    0 = ∫∂E [conjugate(U)∂νw_h - w_h∂νconjugate(U)]
      = -∫Σ w_h conjugate(q) + ∫Γ∩B w_h conjugate(q_D)
      = -∫Σ w_h conjugate(q) - ∫Γ∩B h|q_D|².

This independently verifies the sign in the stated formula. Its right side is real for real h. The additional wall-motion term s q contributes ∫Σ s|q|², also real. Therefore the functional ℓ(f)=Im∫Σ conjugate(q)f annihilates L.

If q vanished identically, U would have both zero Dirichlet and normal traces on a surface patch. Extend U from one local side of that patch by zero to the other side. The two zero traces eliminate both interface distribution terms, so this extension is a weak Helmholtz solution on a small neighborhood. Its harmonic lift makes it analytic; since it vanishes on one open side, it vanishes throughout that neighborhood. Unique continuation then makes U zero on connected G, contradicting its incident wave plus decaying outgoing remainder. Hence ∫Σ|q|²>0. In particular ℓ(iq)=∫Σ|q|², so the real functional is nonzero. For the real complex-L² pairing Re∫f conjugate(g), its representing vector is i q because Re(-i∫f conjugate(q))=Im∫f conjugate(q). Thus the adjoint-kernel sign is consistent.

This cokernel does not imply physical impossibility. Directly, J=Im(conjugate(U)∇U) has zero divergence: both |∇U|² and -k²|U|² are real. Integrating over E, the original zero Dirichlet trace eliminates the Γ flux and gives zero flux through any such Σ, including a surface on which U is not zero. At an initially zero wall, differentiating this identity gives Im∫Σ conjugate(L(h,s))q=0, the negative of the displayed annihilator. Thus every actual physical tangent satisfies the conservation condition automatically. The target iq tests arbitrary trace surjectivity, not the existence of a hypothetical wall or of a constrained nonlinear method.

## Supporting Section 4: Poisson kernel, adjoint, compactness, and exact range

The sign of the Poisson formula follows from the Green normalization rather than a convention guess. Normalize the outgoing Dirichlet Green function by (Δ+k²)G_D=-δ. In exterior Green representation, the normal on Γ is -ν_D and G_D vanishes there. The outer sphere bilinear boundary term vanishes for two outgoing fields. Thus w(x)=∫Γ ∂ν_D(y)G_D(x,y) w(y)dS_y. Defining P by this outward-from-D derivative gives

    A h(x) = -∫Γ P(x,y)q_D(y)h(y)dS_y.

Existence and uniqueness of the exterior Dirichlet Green problem at real k do not require excluding interior Dirichlet eigenfrequencies. Its construction is the outgoing free fundamental solution plus the exterior homogeneous solution correcting its boundary trace. Reciprocity, or the same bilinear Green identity with two poles, yields the symmetry needed to use the y-variable formula. Standard local boundary regularity away from the pole, with parameter differentiation in separated x, makes this kernel smooth on Σ×Γ. The smooth compact separated surfaces and q_D therefore give a smooth integral kernel for A.

Every fixed number of x derivatives of A h is bounded by a constant times ||h||_L²(Γ), by differentiating this kernel and applying Cauchy–Schwarz. The same is true of K h=Im(conjugate(q)A h). For a fixed finite Sobolev exponent s, bound sufficiently many additional derivatives and apply compact Sobolev embedding on compact Σ. This proves compactness into H^s(Σ), in particular into real L²(Σ). Extending h to L² is a mathematical enlargement of the original smooth real control class.

As a real integral operator, K has kernel

    a(x,y) = -Im[conjugate(q(x))P(x,y)q_D(y)].

For real η, Fubini therefore gives

    K*η(y) = -Im[q_D(y)∫Σ η(x)conjugate(q(x))P(x,y)dS_x].

There is no complex conjugation of P or q_D in this real adjoint formula. The exact flux identity applied against every smooth real h, followed by L² density, yields K*1=0.

The range test is the real Hilbert-space Picard criterion. Nonzero singular vectors satisfy K e_j=σ_j f_j and K*f_j=σ_j e_j, with the e_j spanning (ker K) perpendicular and the f_j spanning closure(range K). If K h=g, then the e_j coefficients of h must equal (g,f_j)/σ_j; square summability and g perpendicular to ker K* follow. Conversely those conditions define an L² vector h by its square-summable singular expansion, and continuity of K gives K h=g because g lies in the closed span of the f_j. The finite-rank case uses the same argument with a finite sum. Orthogonality alone specifies only the closure of the range.

The right-inverse prohibition has the stated fixed-topology scope. If Y is an infinite-dimensional closed subspace of an ambient fixed L² or H^s target, carrying that inherited norm, and R:Y→L²(Γ) is bounded with K R equal to the inclusion/identity on Y, compactness of K makes the unit ball of Y relatively compact in its own norm. An orthonormal sequence contradicts this. Likewise, compact surjectivity onto an infinite-dimensional Hilbert target with this topology would give a bounded inverse after restricting to (ker K) perpendicular, which is impossible.

This argument does not rule out equipping a compatible range with a stronger norm, using an unbounded inverse, or solving for special defects. The supporting proof states those exclusions explicitly. The top-level wording about a closed Hilbert target should be read in the fixed ambient Sobolev/L² setting specified here, rather than as a prohibition of every possible stronger range norm. Finally, an L² singular expansion is not itself a smooth physical h, and real smooth divisibility of f-A h remains required for a genuine smooth wall speed s.

## Supporting Section 5: exact all-degree Hankel benchmark

On a spherical harmonic, the outgoing radial solution is h_l^(1)(kr), so the trace transfer is τ_l=h_l^(1)(kR)/h_l^(1)(ka). The denominator is nonzero for positive real ka: the real and imaginary spherical Bessel solutions have nonzero Wronskian. Independently, the positive modulus polynomial derived below also proves nonvanishing directly. All norms in this benchmark are the specified angular L²(S²) norms; using physical surface measures would add only fixed radius factors.

The finite formula follows from the outgoing order recurrence beginning with h_0=-i e^(iz)/z. Set v=z h_l^(1)(z), L=l(l+1), and Q=|v|² for real z. The ODE v''+(1-L/z²)v=0 gives, on differentiating the product,

    Q''' + 4(1-L/z²)Q' + 4L Q/z³ = 0.

The finite formula makes Q a polynomial even in 1/z with constant coefficient one: the two factors have opposite signs of i/z. Substituting Q=Σ c_j z^(-2j), the coefficient of z^(-2j-3) gives

    c_(j+1)/c_j = (2j+1)(L-j(j+1))/(2(j+1))
                 = (2j+1)(l-j)(l+j+1)/(2(j+1)).

Starting at c_0=1, this yields exactly

    c_lj = (l+j)!/(l-j)! · (2j)!/[4^j(j!)²] > 0.

Thus the cancellation-sensitive positive coefficient identity is independently derived, not assumed from the retained M11 reference or a finite check.

With ρ=a/R, the squared ratio is ρ² Q(kR)/Q(ka). Its Q ratio is the weighted average of ρ^(2j), j=0,…,l, with positive weights c_lj(ka)^(-2j). This gives the lower bound |τ_l|≥ρ^(l+1).

For the upper bound write j=l-s with s≥1. Then

    c_lj/c_l,j+1 = 2(j+1)/[(2j+1)s(l+j+1)] ≤ 2/[s(l+1)].

The inequality holds because (j+1)/(2j+1)≤1 and l+j+1≥l+1. Multiplication over m descending coefficients gives c_l,l-m/c_ll≤[2/(l+1)]^m/m!. Therefore

    c_ll z^(-2l) ≤ Q_l(z) ≤ c_ll z^(-2l) exp(2z²/(l+1)).

Use the upper estimate at kR and the lower at ka, then take square roots. The exact claimed upper bound |τ_l|≤ρ^(l+1)exp((kR)²/(l+1)) follows for every l≥0, including l=0. There is no large-l-only restriction.

For g=Σ_(n≥1)ρ^n Y_(2n,0), the squared H^s norm is controlled by Σρ^(2n)(1+2n(2n+1))^s, which converges for every finite s. Sobolev embedding consequently gives g∈C∞. If g=T f with f∈L², uniqueness of spherical harmonic coefficients would force

    |f_(2n,0)| = ρ^n/|τ_(2n)|
                ≥ ρ^(-n-1) exp(-(kR)²/(2n+1)) → ∞.

These coefficients cannot belong to any L² vector. Every finite partial sum has a finite exact inverse with coefficients ρ^n/τ_(2n), hence a smooth outgoing finite-mode solution. The argument establishes genuine nonattainability of the smooth limit despite exact finite attainability. It concerns arbitrary auxiliary complex inner Dirichlet controls and does not identify this sphere or g with a physical zero wall or a physical shape-law defect.

## Item 8 / `lem:exact_added_obstacle_bridge`

The additional chamber hypothesis has closure(Ω) compactly contained in G_D. Hence the compact boundaries are positively separated, D and Ω have disjoint closures, and D∪Ω is a bounded smooth open obstacle with boundary the disjoint union Γ and ∂Ω. Nonemptiness of Ω makes it distinct from D. Connectedness of G_(D∪Ω) is an explicit indispensable admissibility hypothesis; it is not inferred merely from interior spectral multiplicity or from separation.

The restriction of U_D to this connected new exterior solves Helmholtz, vanishes on both entire boundary parts, and retains exactly the prescribed incident wave and the same outgoing remainder at infinity. For uniqueness, the difference of two such fields is outgoing with zero Dirichlet boundary. The imaginary part of its Green energy identity gives zero outer flux. Its outgoing asymptotic expansion has limiting flux k times the squared L² norm of its far-field coefficient, so that coefficient vanishes. Rellich uniqueness outside an enclosing ball can also be reconstructed from the spherical outgoing expansion: each far-field harmonic coefficient is a nonzero constant multiple of its outgoing multipole coefficient, forcing every multipole to vanish. Unique continuation in the connected new exterior then makes the difference zero everywhere.

Consequently the restricted field is exactly U_(D∪Ω), and the full complex far fields agree at the original k,d with coefficient one. There is no transformation of a physical field, amplitude normalization change, or assertion that the construction's antecedent has been attained.

## First unsupported implication and reproducibility

No unsupported line was found within these delegated scoped deductions. Their combination still does not supply a physical D and a separated admissible chamber with complete complex zero boundary and connected enlarged exterior. That realization premise remains explicitly unproved in the submitted work. No global alternative is inferred from this audit.

All checks above are analytic reconstructions. No new code computation or literature download was needed, and no finite arithmetic output served as a proof premise. The prior helper note is preserved unchanged; this second note is a separate artifact in the authorized helper folder. Native statement-check records are appended for final root synthesis.
