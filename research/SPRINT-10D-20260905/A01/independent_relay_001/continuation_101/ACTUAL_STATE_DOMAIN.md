# Root reading copy

Detailed native-relative links in this document resolve from `topology_T006/`; the complete original and referenced dependencies are preserved there.

# Actual state domain and frozen targets

This stage uses RH_MODE=RETHLAS_ONLY in the existing topology context and same root-owned Goal, linked to c018_topology/T005 and baseline 31e2f8d81b27c189c7e67a2755442c879aa2b6de. Requested mathematical model/effort: gpt-6-astra/ultra. Backend identity UNKNOWN. No Goal operation is asserted by this document.

The original fixed data are k>0, d in S2, and the coefficient-one incident plane p_d(x)=exp(ik d dot x). Materials are bounded smooth sound-soft solids; every physical boundary component has zero total trace, only the scattered part is outgoing, and each material has its own complete connected exterior. The full complex far field is observed in all directions. CB requires connected material and connected whole boundary. SC additionally requires simple connectivity. Neither target is replaced by a near-sphere, convex, star-shaped, analytic, nested or path-connected subclass. Both remain UNRESOLVED.

Calculations use y=k O^T x with Oe3=d; p_d(x)=exp(iy3), material dimensions scale back by 1/k. Frequency and incident amplitude are not controls. Strict nesting A compactly contained in int B is a selected construction class only. It makes evaluation of the inner exterior solution on the whole outer wall legal. No nonnested opponent-solid evaluation is made.

For actual real nested materials let P_A be the complete outgoing exterior Dirichlet solution operator, E=Tr_B P_A, and M f=Tr_B f-E Tr_A f. The total inner field is U=g-P_A Tr_A g. Exact states satisfy M g=0. Then this same U and same outgoing scattered part, restricted to the exterior of B, solve the outer problem. All boundary conditions and angular modes are retained.

For q_z=exp(-iz)q0(lambda;x+ze3), epsilon=1-t and g=epsilon q_z+t p, real z is finite at each t<1. At an ACTUAL exact state with t>0, e=M(q_z-p)=M q_z/t and Mp=-epsilon e. With a=partial_nuA U and b=partial_nuB U from this SAME field, L(h_A,h_B)=-E(a h_A)+b h_B. The actual inner barycenter derivative is ell(h_A)=|A|^-1 integral_(partial A)(x3-z(A))h_A dS. The centered real velocity condition is ell(h_A)=0. No complex normal zero is divided out.

The explicit state available for exact seed calculations is t=0,z=0, A=B_a(0), B=B_b(0), with

    T=(-15+sqrt(160 pi^2-375))/4,
    a=-pi+sqrt(pi^2+T), b=a+2pi,
    phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a),
    U0=e^(i chi)(phi0+zeta phi3 P3), zeta=u+i/10,
    q0=e^(i chi)(-i H0(a)j0-i zeta H3(a)j3 P3).

Here u lies in [2/25,9/100], H_l=j_l+i y_l. The exact radial identities in the author proofs verify both complete zero spheres, a>0, b>a and an outgoing remainder singular only inside the solids. These are distinct nested balls, hence SC as well as CB. Their source is AUXILIARY_INCIDENT. The launch forcing is e=-Mp; the positive-t identity involving division by t is inapplicable here.

The old SECTION gives existence of some small-positive-t auxiliary zeros under its own complete analytic/certificate hypotheses. No unique, simple or continuous lambda branch follows. No explicitly known positive-t spherical state, endpoint pair, or globally continued exact family has been used as a base in the new calculations. Where a calculation assumes an actual positive-t state, the statement says so and does not assert existence beyond the old chart.
