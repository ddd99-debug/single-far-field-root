# Complete proof of the scoped support theorem

This proof addresses exactly STATEMENT.md. It does not prove the original CB or SC conjecture. The only nontrivial local imported module is the complete smooth-wall finite-boundary-order/tangent-sheet proof in dependencies/C033_COMPLETE.md; its exact hypotheses and use are set out below. Historical verdicts are not premises.

## 1. Actual fields, complete radiation, and mathematical zero extensions

Write L=Delta+k^2. Local smooth-boundary Dirichlet regularity gives U_j smooth to each own boundary chart. This is ordinary local regularity, with no uniform geometry estimate and no interior nonresonance assumption. A zero Dirichlet trace permits extension by zero through that OWN wall as an H1loc function W_j. For a compact smooth test function psi, integration by parts on the true exterior, whose inner boundary normal is -nu_j, gives
  <L W_j,psi>=integral_Gammaj q_j psi dS.
Thus
  L V=q1 delta_Gamma1-q2 delta_Gamma2.                     (1.1)
No physical continuation through solid is asserted.

Let E be the unbounded component of G1 intersect G2. Equality of full far fields gives U1=U2 on E. To recall the complete mechanism, outside a sphere enclosing both bodies the outgoing difference has every spherical-harmonic coefficient a_lm h_l^(1)(kr). Its coefficient of exp(ikr)/(4 pi r) is 4 pi (-i)^(l+1)a_lm/k. Equality of all complex far-field modes forces every a_lm=0; interior unique continuation then propagates equality through E. No bounded common-fluid component is identified by this step. Consequently V is compactly supported.

Helmholtz solutions are real analytic inside their genuine domains; for real components this follows from the harmonic lift exp(kt)u(x) in one additional variable. Interior unique continuation applies on each connected own exterior. Re U_j cannot vanish in any nonempty open subset of G_j: otherwise it vanishes everywhere there, whereas at x=(2 pi N/k)d the actual plane and outgoing O(1/N) remainder give Re U_j=1+O(1/N).

We will also use the following complete global fact. If F is H1loc on R3, L F=0 distributionally and F is outgoing outside a ball, then F=0. Elliptic regularity makes F smooth everywhere. Its regular spherical coefficient in each l,m is a_lm j_l(kr), while its exterior outgoing coefficient is b_lm h_l^(1)(kr). Both value and radial derivative agree on any enclosing sphere. The Wronskian of j_l and h_l^(1) is nonzero at positive real radius (equivalently, j_l contains a nonzero incoming Hankel part). Hence a_lm=b_lm=0 for EVERY l,m; completeness gives F=0. This is not a finite-mode test or a first-kind boundary inverse.

## 2. No actual normal is zero on an open own-wall patch

Suppose q_j is identically zero on a nonempty relatively open own-wall patch. In a smaller ball meeting only that patch, (1.1)'s one-obstacle version gives L W_j=0 across the wall. Elliptic regularity and unique continuation from the open material side, where W_j=0, give U_j=0 on an open subset of its true exterior. Continuation in connected G_j contradicts the coefficient-one plane at infinity. Therefore q_j is not identically zero on ANY nonempty open own-wall patch. Pointwise normal zeros are allowed.

## 3. The exact local finite-order module

The carrying original in dependencies/C033_COMPLETE.md proves the following statement with its full proof: a nonzero real Helmholtz solution on a connected neighborhood on one side of a smooth graph, smooth to and zero on that graph, has a nonzero derivative of finite order at EVERY boundary point. It assumes no analytic wall, positive normal derivative or uniform order.

Its proof lifts to a harmonic equation in dimension4. For a boundary graph with Hessian bound M, shifted centers y=A r^2 e_n, A>M+1, make the boundary Rellich term nonnegative on the relevant balls. With
 H_y(s)=integral v^2(s^2-|x-y|^2),
 I_y(s)=integral |grad v|^2(s^2-|x-y|^2)^2,
the exact identities are
 H_y'=(n+2)H_y/s+I_y/(2s),
 s I_y'=(n+2)I_y+8 J_y+B_y,
 B_y=integral_boundary ((x-y).nu)|grad v|^2(s^2-|x-y|^2)^2 >=0.
Cauchy-Schwarz gives monotonicity of I_y/H_y. The full source proves the weight comparisons with centers at distance A r^2 and obtains a dyadic doubling inequality whose factors are 1+O(r). Their product converges, giving a finite power lower bound that contradicts an infinite-order zero. The signed normal, center range, all weight comparisons and harmonic lift are in the exact full dependency and must be checked, not inferred from this recap.

We reproduce the resulting tangent-sheet argument, since it is the local use in the current proof. Let u be such a nonzero real solution in z>f(s), u(s,f(s))=0, and let g be a second smooth graph tangent to f at0. There cannot be an open set A accumulating at0 with g>f and u(s,g(s))=0 on A.

Indeed choose a smooth extension u_tilde through the wall only to name jets, not as a physical/PDE extension, and set
 F(s)=integral_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau.
On A the entire intervening segment is true fluid, so the two zero values imply F=0. Every derivative of F is zero on A and by continuity at0; F is flat there. Rotate/translate so f(0)=g(0)=0 and Df(0)=Dg(0)=0. Let P_m be the nonzero first homogeneous Taylor term of u, supplied by the finite-order lemma. True-side differentiation of L u=0 and passage to the boundary give Delta P_m=0; zero wall trace gives P_m(s,0)=0. The degree m-1 term of F is partial_z P_m(s,0), since f,g are O(|s|^2). Hence this normal polynomial is zero too. A harmonic polynomial with both value and normal zero on a plane is zero: in P=sum z^a p_a(s), p0=p1=0 and (a+2)(a+1)p_(a+2)=-Delta_s p_a imply all coefficients zero. Contradiction. All physical field evaluations were on the true side; only jets used the smooth extension.

## 4. Common-patch propagation in a KNOWN equality component

Let J be ANY connected component of G1 intersect G2 on which U1=U2 has independently been established. It may be bounded. Assume a nonempty common open wall patch has the same material side and its common fluid collar in J. We prove D1=D2 using the ENTIRE connected boundaries.

Let C_J consist of all such common-wall points with local same-side coincidence and a common fluid half-neighborhood in J. It is relatively open in both original walls and nonempty. Take x_n in C_J tending to x in Gamma1. Compactness of Gamma2 puts x in Gamma2; continuity of the normals gives nu1(x)=nu2(x). In a small cylinder write the two walls z=f_j(s), both fluids upward, tangent at x. Choose a fixed top height above both graphs. The region above max(f1,f2) and below this top is connected, lies in both true exteriors and meets J through a nearby x_n collar. It therefore lies wholly in J.

If f2>f1 on an open set accumulating at x, equality in that common top region and the zero trace of U2 imply U1(s,f2(s))=0 on that set. The tangent-sheet result of section3 applied to Re U1 contradicts this. Interchanging the indices handles f1>f2. If the graphs differed arbitrarily near x, one of these open sign sets would accumulate there. They must consequently coincide near x, with the same sides and a collar in J. Thus x belongs to C_J.

So C_J is closed as well as open in Gamma1. Connected Gamma1 gives C_J=Gamma1. Local coincidence and compactness make Gamma1 an open and closed nonempty subset of connected Gamma2, hence Gamma1=Gamma2 with the same sides. Each connected material is a component of the complement of that common entire boundary; their common inward collar puts them in the same component. Thus D1=D2.

Crucially, this proves an implication conditional on equality in J. It does NOT propagate far-field equality from E into an arbitrary hidden component. The old C097 exposed-patch statement required J=E; the current local proof uses the same method once equality in the chosen J has been supplied.

## 5. Every whole original wall lies in supp(V)

Assume for contradiction that x in Gamma1 has an ambient ball on which V=0. Then L V=0 there. If any point of Gamma1 in a smaller ball lay off Gamma2, a further open patch disjoint from Gamma2 would have q1 delta_Gamma1=0 by (1.1), contradicting section2. Hence Gamma1 locally lies in Gamma2; two embedded smooth surfaces of equal dimension with this local inclusion coincide after shrinking the chart. In graph coordinates the inclusion makes their graph functions equal. Their one-sided material orientations are either the same or opposite.

If they are opposite, on one open half-ball V=U1, since that true G1 side lies in D2. Its assumed vanishing contradicts the nontrivial actual U1. No U2 is evaluated in D2.

If the sides agree, V=U1-U2 on the common fluid half-ball and V=0 on the common material half-ball. The assumed V=0 gives equality on an open subset of one actual common-fluid component J, and analyticity propagates equality within J. Section4 then gives D1=D2, contrary to the printed distinctness hypothesis.

This proves Gamma1 subset supp(V); the same proof with indices exchanged proves Gamma2 subset supp(V). In particular S is nonempty. Together with section1, it is a nonempty compact set. No conclusion identifying supp(LV) was used.

## 6. Relative actual source on a same-side hidden patch

Let P be any same-side common open patch. In a smaller ball its common normal is nu=nu1=nu2, and
 V=0 on the common material side,
 V=U1-U2 on the common fluid side,
 L V=(q1-q2)delta_P.
If q1-q2 vanished identically on any nonempty open subpatch, choose such a ball inside it. Then V is a homogeneous Helmholtz distribution throughout that ball and zero on its open material side. Elliptic regularity and unique continuation give V=0 in the ball, contradicting section5. This proves conclusion3, whether the fluid side is in E or a bounded J. Isolated zeros, lower-dimensional zero sets and arbitrarily small norms are not excluded.

For comparison only: on an OPPOSITE-side common patch, V is U1 on its own G1 side and -U2 on its own G2 side. With normal into G1 the derivative jump is still q1-q2. Cancellation of that source would leave no open material side on which V=0, so the preceding implication does not apply. No realized cancellation or exclusion of it is asserted.

## 7. Connectedness by separation of WHOLE actual sources

Suppose S is disconnected. By definition there is a clopen binary separation S=S_A disjoint_union S_B with both pieces nonempty. Since S is compact, S_A and S_B are disjoint compact sets of positive distance. This is a separation of the ENTIRE S, not an arbitrarily selected component of an accumulating family.

Choose a real chi in C_c^infinity(R3), equal1 near S_A and0 near S_B, with all its derivatives zero near S. Put V_A=chi V, V_B=(1-chi)V. They are nonzero compact H1 functions: a support point in either piece has a neighborhood where the respective cutoff is constant and V is not the zero distribution.

The exact distributional product formula is
 L(chi V)=chi L V+2 grad chi.grad V+(Delta chi)V.
The last two terms vanish, since their support is off S, in an OPEN region where V and its weak derivatives are zero. Thus no artificial interface source is introduced:
 L V_A=chi(q1 delta_Gamma1-q2 delta_Gamma2),
 L V_B=(1-chi)(q1 delta_Gamma1-q2 delta_Gamma2).

By section5, each entire connected Gamma_j is a subset of S. It lies wholly in S_A or wholly in S_B. If both walls lie on the same side, the other nonzero compact field piece is homogeneous on R3; unique continuation from its exterior zero set makes it zero, contradiction.

Otherwise relabel so Gamma1 subset S_A and Gamma2 subset S_B. The full equations become
 L V_A=q1 delta_Gamma1,   L V_B=-q2 delta_Gamma2.          (7.1)
Coincident-patch source cancellation is irrelevant to this branch: walls assigned to disjoint support sides cannot intersect.

Define the globally meaningful mathematical outgoing extension
 sigma1=W1-p.
It is H1loc, L sigma1=q1 delta_Gamma1, equals the ACTUAL s1 only on G1, and equals -p inside D1. Equivalently sigma1=-S1q1 for the fundamental solution convention L Phi=-delta, but no layer inverse is required for this proof. It is never a physical scattered field evaluated through solid.

By (7.1), V_A-sigma1 is a global homogeneous H1loc Helmholtz field, outgoing outside a ball. Section1's ALL-MODE uniqueness gives V_A=sigma1. Since V_A is compact, the actual s1 vanishes in a far exterior open set. Continuation in connected OWN G1 makes s1=0 throughout G1. Its actual wall trace U1=p+s1=0 would then force p=0 on Gamma1, impossible because |p|=1. This contradiction proves S connected.

## 8. Exact real scalar localization with no additional volume source

Let chi be real, smooth and compactly supported, and suppose L(chi V)=chi L V distributionally. The product rule gives the L2 compact volume commutator
 C_chi=2 grad chi.grad V+(Delta chi)V=0.
Set rho=|V|^2. Since V is compact H1, rho is W^{1,1} and
 div(rho grad chi)=Re(conjugate(V) C_chi)=0
in distributions. Testing against real chi and integrating by parts yields
 integral_R3 |V|^2 |grad chi|^2=0.                         (8.1)
V is continuous globally: each actual smooth own-side field has zero value on its wall and is glued there to zero. Thus the nonnegative integrand is continuous, and (8.1) implies grad chi=0 wherever V is nonzero, and by continuity on all S.

Every connected smooth Gamma_j is contained in S by section5. The restriction of chi to it is therefore a constant b_j, using paths on the connected smooth surface. This does not assume S is path connected. Source multiplication now gives
 L(chi V)=b1 q1 delta_Gamma1-b2 q2 delta_Gamma2.
Subtract b1 L V. The compact Z=(chi-b1)V satisfies
 L Z=(b1-b2)q2 delta_Gamma2.                              (8.2)
If b1 differs from b2, Z/(b1-b2) is a compact solution with the ONE COMPLETE actual source q2 delta_Gamma2. Subtract sigma2=W2-p; the result is globally homogeneous outgoing. Exactly as in section7, full outgoing uniqueness and actual p on Gamma2 give a contradiction. Thus b1=b2=b. Equation(8.2) is now homogeneous with compact support, so Z=0. Consequently chi=b wherever V is nonzero and by continuity on S; chi V=bV.

For a proposed mathematical blend W_chi=W2+chi(W1-W2), the exact equation is
 L W_chi=chi q1 delta_Gamma1+(1-chi)q2 delta_Gamma2+C_chi.
The conclusion concerns a promise to retain only those inherited surface sources with NO additional volume source. A nonconstant real scalar localization on the active support cannot satisfy that promise. Even the permitted global blend is not automatically a physical obstacle field. No approximate commutator bound, complex multiplier, real wall reachability or nonlinear construction is covered.



## 9. What the proof does not supply

The support theorem excludes a spatially separated exact localization of the ACTUAL compact difference. It does not imply connected int(S), positive connecting width, a filled-active-block description or a physical recombination. A support may join through contact sets. It does not convert the inhomogeneous equation (1.1) into homogeneous continuation across its source walls.

The actual complete pocket/kernel, source-range and hidden Cauchy system remains. Standard whole-source Green tests only restate the all-angle cancellation, and a positive fixed-geometry pocket norm bound is compatible with nonzero compact V. No new pair, legal correction, protected range or all-CB uniqueness conclusion is obtained here.

