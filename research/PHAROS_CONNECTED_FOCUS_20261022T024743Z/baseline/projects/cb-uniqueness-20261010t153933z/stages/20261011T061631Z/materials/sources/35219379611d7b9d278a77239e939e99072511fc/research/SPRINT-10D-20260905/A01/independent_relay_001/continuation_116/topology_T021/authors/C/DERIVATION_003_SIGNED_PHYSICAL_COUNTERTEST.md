# C116 author C — exact degree-seven physical countertest

AUTHOR_RESEARCH; no independent review or verification. This is a fixed-design local departure test for the SAME source templates, with unrestricted complete nearby walls. It is not a new real inverse, protection budget, state, or whole-target exclusion. The old C100/C101 finite-source departure mechanism is explicitly credited below.

## Statement and hypotheses

Fix the exact old radii a,b and fixed normalized p=exp(i y3), m,h,r1,r2 from the shared family. Use the actual full outgoing inner solver. There exist delta>0 and C_q>0, depending on this fixed design and chosen C2 graph norms, such that the following holds. Let

    A={r omega:0<=r<a+rho_A(omega)},
    B={r omega:0<=r<b+rho_B(omega)},
    eta=||rho_A||C2+||rho_B||C2<delta,

where rho_A,rho_B are arbitrary real smooth whole-sphere functions; they need not have finite angular support or be axisymmetric. Choose delta small enough to keep the whole walls separated, radial interiors ball-like, and both entire exteriors connected. In particular the whole B boundary lies in A-fluid. If 0<t<1 and this actual field has both full zero walls for

    I=(1-t)e^(i chi)(m+(u+i/10)h)+t p
                    +e^(i chi)(u+i/10)(c1 r1+c2 r2),

with u in [2/25,9/100], chi real and c arbitrary real, then

    eta >= [15(b-a)/(2ab C_q)] t/(1-t).              (P1)

At t=1 there is no such exact augmented state in this neighborhood, for ANY real controls. By taking delta smaller one can exclude every t>=1/2 in this same local neighborhood. No numerical value of delta or C_q is claimed. The controls are allowed to be arbitrarily large; the proof eliminates their ACTUAL complete responses, not their seed approximations.

## Dependencies and what is reconstructed

C095 `infinite_inverse.tex`, an:seed-data, an:seed, an:control-definition and their complete proofs fix the exact source and seed fields. Its an:controls proof gives

    Delta_j=j_j(b)-E_j j_j(a)!=0, j=1,2,
    r_j=gamma j_j P_j/(alpha_seed v Delta_j),
    M_0 r_j=kappa P_j, kappa=gamma/(alpha_seed v)!=0.

Here v=1/10 and alpha_seed=-(ab)^(-1); this scalar is distinct from the amplitude-vector notation in DERIVATION_002. C095 `analytic_foundations.tex`, an:radial-asymptotics and an:cfie, including the actual all-angular layer inverse proof, supply complete forward continuity. The relevant proof was read in full and is restated at the scope used below. No real shape inverse or zero-state theorem is imported for trial geometries.

## 1. A signed nonzero coefficient with no decimal certificate

Set

    phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a),
    H_l=j_l+i y_l, E_l=H_l(b)/H_l(a).

The exact radial ODE and Wronskian give phi_l(a)=0 and phi_l'(a)=-a^-2. An elementary bound from C100 author A section 1 suffices: the positive root T*=ab of 2T*^2+15T*+75-20pi^2=0 lies in (0,5), by 3<pi<22/7 and (22/7)^2<10. Hence a=T*/b<5/6, and b=a+2pi<299/42, so b^2<56. This does not use any numerical root enclosure.

For l=7 put w=r phi_7. Its exact equation is

    w''=(56/r^2-1)w, w(a)=0, w'(a)=-1/a.

The coefficient is positive on [a,b]. Initially w<0; while w<0 its derivative is strictly decreasing. Thus it cannot have a first zero after a, and integrating w' gives

    w(b)<-(b-a)/a,
    phi_7(b)<-(b-a)/(ab).                            (P2)

The complete plane response at the seed is

    (M_0 p)_l=(2l+1)i^l[j_l(b)-E_l j_l(a)]
             =(2l+1)i^(l+1)phi_l(b)/H_l(a).

For l=7, i^8=1, so its SIGNED exact value after multiplication is

    H_7(a)(M_0 p)_7=15 phi_7(b)<-P_*,
    P_*=15(b-a)/(ab)>0.                              (P3)

This is a statement about one coefficient of the full actual field. It does not assert that the field has only finitely many modes. Multiplication by the finite nonzero H_7(a) is an explicitly declared test-functional normalization; it is not a lower bound in an unrescaled physical trace norm.

## 2. Eliminate both actual controls on every nearby geometry

Pull the full outer trace back to the fixed sphere by X_B(omega)=(b+rho_B(omega))omega. For any such trace F, put

    ell_j(F)=(2j+1)/(4pi) integral_S2 F(omega)P_j(omega3)dOmega.

These are bounded linear test functionals. They use the chosen reference pullback measure, not a claim that the actual surface area equals b^2 dOmega. The true surface areas and normals are in the physical forward solution and its layer kernels. The functionals detect necessary consequences of a pointwise whole-wall zero on arbitrary nonaxisymmetric geometries.

Let M_Phi f=Tr_B[f+P_A(-f|A)] be the complete actual response. Define

    G_Phi=(ell_i(M_Phi r_j))_(i,j=1,2),
    beta_Phi=(ell_7(M_Phi r1),ell_7(M_Phi r2)),
    v_Phi(f)=(ell_1(M_Phi f),ell_2(M_Phi f))^T,
    T_Phi f=H_7(a)[ell_7(M_Phi f)-beta_Phi G_Phi^-1 v_Phi(f)] . (P4)

At the exact spheres G_0=kappa Id, beta_0=0. Therefore G_Phi remains invertible for sufficiently small eta, by the actual forward-continuity estimate below. For all those geometries, EXACTLY

    T_Phi r1=T_Phi r2=0.                             (P5)

The response matrix G_Phi, the row beta_Phi, and every response inside T_Phi are recomputed mathematically on the SAME current geometry. No column is frozen to P1/P2 away from the seed. Allowing complex scalar combinations in this necessary-condition elimination only enlarges the possible source class; it does not introduce complex physical controls.

## 3. Actual forward Lipschitz estimate and signed persistence

At a C2 graph near a, pull the complete combined-field operator to S2:

    T_A=1/2 Id+K_A-i V_A.

For N=r^2 omega-r grad_S r, J=sqrt(N dot N), the single/double layer kernels are G(X(omega),X(nu))J(nu) and N(nu) dot grad_y G(X(omega),X(nu)). The true tangency N(nu) dot dX_nu=0 makes the double-layer numerator O(|omega-nu|^2). The differences from the sphere kernels are bounded by C eta/|omega-nu|. Integrating their absolute values in either variable gives ||T_A-T_a||L2->L2<=C eta. This is the complete operator, with no angular cutoff.

The spherical eigenvalues are i a^2 H_l(a)[j_l'(a)-i j_l(a)]. The Wronskian excludes every low-degree zero, and the all-degree radial series give their limit 1/2. Thus T_a has a bounded inverse, and the resolvent/Neumann formula gives a uniformly bounded actual inverse and a Lipschitz inverse difference in a small graph neighborhood. For the fixed finite source space spanned by m,h,p,r1,r2, its input traces vary Lipschitzly with the graph. The resulting complete densities do too.

Every nearby B is strictly separated from A. Its layer evaluation kernels, with all actual area/normal factors, therefore vary Lipschitzly in the same real C2 neighborhood; the direct incident evaluations do likewise. Hence M_Phi on this fixed finite SOURCE space is Lipschitz into L2 of the full pulled trace, with constants independent of arbitrary incident coefficients when the source is normalized in that finite source space. This is a finite-dimensional input domain, not a finite-dimensional field approximation.

Apply the bounded ell_j and matrix inversion near G_0=kappa Id. There are finite positive C_p,C_m,C_h for which

    |T_Phi p-T_0 p|<=C_p eta,
    |T_Phi m|<=C_m eta, |T_Phi h|<=C_h eta.            (P6)

The last two use the exact seed full zeros M_0 m=M_0 h=0. Choose delta so C_p delta<P_*/2. Then

    Re T_Phi p<-P_*/2,
    |T_Phi q0(lambda)|<=C_q eta,
    C_q=C_m+(sqrt(181)/100)C_h>0,                    (P7)

enlarging C_q if necessary. The bound |u+iv|<=sqrt(181)/100 is exact. No unknown state or numerical sample enters these constants.

## 4. Consequence of the FULL equation and endpoint contradiction

At a genuine complete augmented zero, M_Phi I=0. Apply (P4) and use (P5). For all actual real controls, without any bound on their sizes,

    (1-t)T_Phi q0+t T_Phi p=0.                      (P8)

For 0<t<1, (P7) implies

    t P_*/2 <=t|T_Phi p|=(1-t)|T_Phi q0|
                 <=(1-t)C_q eta.

This is (P1). At t=1, (P8) contradicts (P7). Taking delta<P_*/(4 C_q) also excludes t>=1/2. Full zero walls imply every tested row is zero, so this necessary contradiction cannot be evaded by untested angular modes. The geometry-dependent functionals themselves retain all modes through the actual solver.

## 5. Scope, predecessors and rejected extrapolations

This is a local lower displacement/exit test, not an upper geometry cost. Its constants belong to one fixed neighborhood. It cannot be reset along unknown later shapes. It does not show a large physical displacement beyond that neighborhood, prevent later recovery, or prove CB/SC uniqueness.

C100 author A section 7 already proves the full high-source-tail distance and homogeneous-scaling failure. The present test is on the actual field response rather than the source norm, but it is not permission to re-register those old estimates.

C101 `REAL_CONTROLS_AND_DEPARTURE.md` already tests actual finite source responses near the spheres and warns that their source-side independence does not prove a real shape inverse. Its referenced `results/c018_topology/T006/lead/FINITE_SOURCE_CHART_EXIT_001.md` was read in full. That predecessor proves a stronger finite-source injectivity/departure statement for |source center| large, using a ten-dimensional compactified input family. The present z=0 test does not literally have that large-center hypothesis; nevertheless its forward-continuity/finite-test mechanism is the same standard local method. It is recorded as a precise specialized countertest, not a carrying new C116 result or a global novelty claim. No source-center escape is asserted here.

C101 p002_PROOF's finite-inner/all-outer theorem is a different local exclusion: it assumes a fixed finite harmonic space for the inner graph and uses analytic arcs/full tails. Here neither wall is finite harmonic, but the conclusion only constrains this near-sphere neighborhood at substantial t. Neither result excludes C105/C111 small-t full infinite-dimensional states.

First open arrow: a genuinely new source-specific real response estimate on actual states beyond the whole old sufficient region, paying complete source, geometry, analytic-width and endpoint-control costs. This derivation does not cross it.

## Reproduction and original data

Verify the exact l=7 ODE sign with b^2<56, the two fixed control responses M_0 r_j=kappa P_j, and the actual forward Lipschitz proof. Substitute into (P4)-(P8). The target l=7 was fixed before any check. No arithmetic program, float, MFS, collocation, optimization, parameter scan, numerical continuation or interval sweep was used. All computation here is symbolic in the displayed exact design.

Return to physical x=Oy/k with Oe3=d_original. The same incidence becomes exp(i k d_original dot x), the entire controls compose with this similarity, the materials scale by 1/k, and outgoingness and both complete zero walls are preserved. The dimensionless graph distance eta corresponds to the scaled physical graphs; the fixed original k,d are not retuned.
