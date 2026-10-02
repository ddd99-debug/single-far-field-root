# Round2 exact geometry and physical equations, with preserved early stages

## Final shifted-curvature selection, 2026-10-02

This paragraph supersedes the parameter selections in the historical sections below; those sections remain as the actual exploration log. The first packet outside round2 is immutable. The unshifted candidate STATEMENT/PROOF/JET_COMPATIBILITY bytes are preserved in evidence/unshifted_candidate/.

For the explicit eta=0 core of the final finite family choose b0=-2/5, tau in[1/40,1/20], any a>0, and

    rho±(omega)=a[1±w+w^2/2-(2/5)w^2(1-w^2)+tau*w^2*omega2*omega3].

Here w=omega1, e1 is perpendicular to the original d, and e3=d. The radii satisfy 63a/160<=rho±<=401a/160, and the sphere of radius3a encloses both. Each material is a smooth radial ball with connected own exterior. Their common fluid is exactly r>max(rho+,rho-), connected by radial escape; there is no hidden common fluid. Their crossing circle is w=0,r=a, with normal angle pi/2, and they share no open wall. The two bounded radial difference lobes are mirror images. Neither union nor intersection is treated as a legal smooth replacement obstacle.

In seam coordinates X=x1/a, T=sqrt(x2^2+x3^2)/a-1, psi=arg(x2+i*x3), put b=-2/5+tau*cos(psi)*sin(psi). Then b''=-4(b+2/5), not -4b. The independent general-b calculation retains b'', b''' and b'''' until cancellation, and gives the exact operator in JET_COMPATIBILITY.md for every allowed leading degree N=2mod4. Its principal coefficient b(1+2b) is negative; its real potential is strictly greater than12/5, uniformly for every N>=2 and every (ka)^2>0. Periodic weighted energy excludes the nonzero leading coefficient supplied by the smooth-wall finite-order lemma. The resulting claim is an all-scale exclusion for this family, with no rationality condition on tau and no algebraic restriction on (ka)^2. It is an author candidate, pending fresh independent review.

The exact shifted moment calculation geometry_moments_shifted.js proves three distinct centered second moments throughout tau in[1/40,1/20]; hence neither individual material has any continuous rotation axis. This is a finite family at nonzero tau, without a matched axial base or an implicit-function continuation. The coefficient-one physical plane and the complete affine sphere load are retained in ORIGINAL_PLANE_MATCHING.md.

Role C, same native/Goal01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. RH_MODE=RETHLAS_ONLY, requested gpt-6-astra/ultra, fork none, backend UNKNOWN. Only round2 and native append-only memory are writable. First packet remains unchanged. Full C033 and ROOT_CONTRIBUTION_CORRECTION.md were read: C-angle is old scope, and its previous sphere/ellipsoid test is calibration.


## Final supported real controls

The final STATEMENT.md also allows every real smooth eta with support in {|omega1|>=1/4} and sup norm at most1/10. Add a*eta(omega) to rho+ and a*eta(R omega) to rho-. Then 47a/160<=rho±<=417a/160<3a. For |w|>=1/4, |eta(omega)-eta(R omega)|<=1/5<2|w|; in the remaining belt both controls vanish. Thus the radial difference keeps the sign of w and the only crossing is the same circle. All its wall jets, including the needed fifth order, are unchanged. Reflection preserves the original plane; the changed geometry has its own changed actual field. The full exclusion holds with no derivative bound on eta and no field-closeness assumption. Nonaxisymmetry is certified only for the explicit eta=0 core. The complete proof and full Cauchy relation emptiness are in PROOF.md and ORIGINAL_PLANE_MATCHING.md.

## Proposed finite family and a newly checked parity obstruction

Choose e1 perpendicular to the original d, set e3=d and choose e2 completing an orthonormal frame. Reflection R negates x1 and preserves p. Write w=omega1, v=omega2, z=omega3. For a>0 and tau in[1/8,1/4], the proposed graphs are

    rho±(omega)=a[1±w/sqrt3+tau*w²*v*z].

Since |w²*v*z|<=w²(1-w²)/2<=1/8, rho±/a>=1-1/sqrt3-1/32>0. They are finite positive smooth radial graphs, so each is a smooth embedded ball with connected exterior. Reflection interchanges them. Their difference is2a*w/sqrt3, so they are nonnested, meet only on w=0, and have no shared open wall. Their union is radial, hence common fluid is connected by outward radial escape and there is no hidden common-fluid component.

At w=0 both radii are a and their spherical gradients are ±a*epsilon*e1. The tau term and its first derivatives vanish there. The normals are (omega∓epsilon*e1)/sqrt(1+epsilon²), so their normal angle is2arctan(epsilon)=pi/3 for epsilon1/sqrt3. This is inside C033's permitted rational-angle scope. An early sentence omitted epsilon before immediately restoring it; the complete formula here is the corrected one.

For actual exterior fields, uniqueness and p(Rx)=p(x) imply U_-(x)=U_+(Rx) on the true G_-. Equal farfields would then imply U_+=U_+ composed with R throughout the R-invariant common fluid, so every boundary Taylor jet at a crossing is reflection-even. No field is evaluated inside its own material.

In transverse coordinates x=x1, t=outward radial displacement at the seam, the two tangent walls are t=±epsilon*x. Their common exterior wedge is t>epsilon*|x|. The first finite nonzero harmonic Taylor jet has a highest seam-axis coefficient Q_n that is harmonic in(x,t), reflection-even in x, and zero on both lines. Polar angle phi measured from t-axis gives Q_n=c*r^n*cos(n*phi). For epsilon1/sqrt3 the boundary rays have phi=±pi/3; cos(n*pi/3) is nonzero for every integern. Thus this entire original family is excluded by actual-response reflection parity. It is a mixed Dirichlet/Neumann-angle mechanism with public precedent, not a new free-standing rational-angle theorem.

## Surviving corrected family for the main round2 attack

To avoid spending this round on that symmetry exclusion, change the finite family to

    rho±(omega)=a[1±w+(1/2)*w²+tau*w²*v*z], tau in[1/8,1/4].

Now rho±/a>=1-|w|+(1/2)w²-1/32>=15/32>0. It is still a pair of reflected smooth embedded balls, nonnested with no shared open wall, and its whole common fluid is connected by radial escape. The crossing is the circle w=0,r=a, and its normal angle is pi/2. The reflection-even leading transverse harmonic polynomial t²-x² is allowed; more generally the allowed degrees are n=2 modulo4. Thus neither C033 nor the just-tested mixed-angle parity excludes this family.

The tau term breaks the obvious rotational symmetry about e1 when tau is nonzero. No claim about all possible continuous axes is used before checking it. These are actual finite radial materials, not a limit or a perturbation about a matched seed.

## Mature parameter selection (supersedes the exploratory interval above)

The completed curved-edge attack selects the finite interval tau in[1/16,1/8], and for the exclusion takes rational tau, for example tau=1/8. Exact centered second-moment calculations in geometry_moments.js prove three distinct eigenvalues throughout this interval, excluding every continuous rotation axis, not merely the obvious e1 axis. The radial lower bound improves to31a/64 and the upper bound is161a/64; an enclosing sphere of radius3a is valid.

The curvature calculation in JET_COMPATIBILITY.md and the global argument in PROOF.md show that equal data would force lambda=(ka)^2 to be algebraic. An explicit finite excluded endpoint is tau=1/8, lambda=100+sum_(m>=1)10^(-m!), a=sqrt(lambda)/k. This has ka>10 and uses no small-body limit. It is a necessary-exclusion theorem, not an equal-data construction.

## Fixed physical matching condition

For each sign, U±=p+s± solves Helmholtz on its whole own exterior, zero on its entire actual wall, s± alone outgoing. The exact necessary and sufficient equal-data condition is that the actual full farfield f+ satisfy f+(R theta)=f+(theta) for every observation direction. This follows from f-(theta)=f+(R theta); it does not supply such a response or license independently choosing an even solution.

Choose any sphere Sigma_R enclosing the finite pair. Retain the complete relation C± of B_R minus closure(D±), including all Dirichlet kernels and compatibility equations. Actual total trace v satisfies

    (v,Lambda_out*v+b_p) in C+ intersection C-,
    b_p=(dr-Lambda_out)p,
    Lambda_out Y_lm=k*h_l'(kR)/h_l(kR) Y_lm,
    (b_p)_lm=-4*pi*i^(l+1)/(k*R²*h_l(kR))*conj(Y_lm(d)).

All l,m and all interior resonances remain. The first new nonautomatic task is higher-order compatibility of the actual even Helmholtz field with these curved pi/2-crossing walls, including the edge-circle dependence and every allowed leading degree. The rational local jet alone cannot resolve it.

