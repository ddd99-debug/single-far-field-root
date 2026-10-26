# A Sobolev path-safety certificate at the fixed W2 endpoint

Status: AUTHOR/UNVERIFIED. This is one proposed W4 intermediate result, not a fact-graph node and not a finite-halving theorem. No review or fact_submit was invoked. The initial-probe capacity restriction in tasks/WORKER_COMMON.md and TASK.md applies. All historical input is inherited at its stated scope; no native registration is replayed.

## 1. Statement and fixed input

Let D0 be exactly the selected D_W2,new of PROBLEM.md. Keep B, k>0, d, the coefficient-one plane p=exp(ik d·x), the selected finite n and positive h, every hidden fluid region, every channel, all angular modes, the material-outward normal, physical surface area, and complete FF4 fixed. Let Gamma=partial D0 and Omega_a=B_(a/k) minus closure(D0), a=45,56. Let A_45,0^+ and A_56,0^- be the complete weak operators on V_a={u in H1(Omega_a):u|Gamma=0}, with the exact outgoing/incoming sphere DtN. Their inverse norms are M45 and M56. Let u0=U_D0[p] on Omega_45 and q0=partial_nu u0.

The retained historical premises are: this particular D0 is smooth and legal; the two complete inverses are finite; it has positive gap, reach, radius44 clearance, marked channel/zero/support and corridor margins; its residual e0 is positive; and the W3 full finite-response formula applies to smooth graphs in its complete C1 analytic graph ball. The input lock and reading ranges are in READING_LEDGER.md. These are external premises of this author candidate, not invented accepted predecessors.

Fix the complete tubular extension support K strictly inside B and radius44/k, as in W3 author001 section1. Let b be a smooth real vector field supported in K, Phi_b=I+b, F_b=I+Db, j_b=det F_b and C_b=j_b F_b^{-1}F_b^{-T}. Norms H4 of ambient displacements mean H4(R3); norms H4 of functions on Omega_45 or Gamma mean their usual fixed-domain physical Sobolev norms. Fix finite smooth atlases once. Norm-comparison constants below include these atlases and their possibly microscopic scales. When controls are mentioned, phi0,r0 denote fixed real smooth wall controls supported in the buffered nonzero q0 patch, with integral r0 dS0=0; their quarter-target accuracy is specified in PRICE_AND_WINDOW.md.

The proposed result is the following.

There is an independently forward-defined number r_H>0 such that every smooth path b(t), t in [0,1], supported in K with

    sup_t ||b(t)||H4(R3) <= r_H                                      (S1)

has the complete outgoing45/incoming56 inverses with specified finite bounds, positive actual gap/reach/channel/corridor margins, the correct physical scalar conormal and density, retained transverse zeros and nonzero supports. Every finite order of its higher data is priced from the actual corresponding derivatives of b; no uniform higher-order bound follows from (S1).

There is also a directional version: replace the H4 majorant for q by (S8) below, retaining separately the inverse and geometric tests. This charges a complete reference solve of the actual coefficient-field defect.

For a single graph, a forward extension constant E_H gives an admissible surface H4 allowance eta_H. The full finite-response window then has ordinary safety row

    e0 ||phi0/e0||H4(Gamma) <= eta_H/3,                             (S2)

instead of the old sufficient e0 P6_cert<=eta6/3. The already-paid W3 H4 control estimate can be inserted directly into (S2), without a mollifier power. The unchanged nonlinear and integer-window restrictions are displayed in PRICE_AND_WINDOW.md. Actual D0 satisfaction of that new window is not asserted.

This uses the path-specific alternative explicitly permitted by PROBLEM section4 item4. It is not a declaration that any large C6 debit is safe. The actual C6 Eulerian debit is still recorded by the finite polynomial (S12); (S1) is the additional safety certificate.

## 2. A complete reference forcing operator

Let F2 be the closed subspace of H2(Omega_45) consisting of functions supported in closure(K) intersected with closure(Omega_45). Define T f to be the solution of

    (Delta+k^2) z=f in Omega_45,
    z|Gamma=0,
    partial_r z=Lambda_45^+ z on S45.

The sign convention is A_45,0^+ z=-integral f conjugate(test). Thus the complete weak inverse gives ||z||H1<=M45 ||f||H2. This construction retains the entire fluid domain and all sphere modes.

Here is a forward H4 bound for T, without assuming high regularity of a deformed wall. On the fixed complete reference wall use the Dirichlet H4 estimate with H2 forcing. Its difference-quotient proof is 9c Part II.2, formulas R13--R15, read directly; W2 section5.2 reproduces it. In fixed flattened charts, two successive tangential difference-quotient estimates and division by the positive normal coefficient recover derivatives through four. Cutoffs and lower derivatives cost the global H1 norm. For the reference Laplacian all coefficient derivatives are fixed. Interior charts have the same estimate without a boundary face.

No artificial-boundary regularity is being assumed at S45. The source is zero on a fixed annulus containing S45. Extend z outward by the full outgoing spherical solution with its H1/2 trace. Its H1 norm on a fixed bounded outer annulus is at most C_ext times the inner H1 norm, including the trace constant. C_ext follows from the exact outgoing multipliers/series at this fixed radius; it is not a truncation. The two traces and normal derivatives match because the inner condition is the same full DtN, so this extension solves homogeneous Helmholtz across S45 in distributions. Interior regularity on a smaller annulus now supplies H4 through S45. The complete wall, interior, and sphere-annulus covers are finite.

Consequently a fixed forward constant C_reg,4 satisfies

    ||T f||H4(Omega_45)
       <= C_reg,4 [1+(1+C_ext)M45] ||f||H2 =: T4 ||f||H2.             (S3)

C_reg,4 is formed from the fixed charts, cutoff derivatives, collar separations, k and the reference elliptic estimates. It is not selected by success of a deformation. The same argument for the original plane load, extending the total field as p plus its outgoing scattered field, gives a finite forward U4>=||u0||H4. The extra exterior-annulus norm of p and its fixed traces is explicit and included in U4. Also fix Q0>=||q0||C1.

Let Z4 be the closed subspace of H4(Omega_45) with zero inner trace and homogeneous outgoing boundary condition at S45. T maps F2 into Z4. All subsequent inverses on Z4 use this fixed space.

## 3. Sobolev coefficient perturbations, with no C4 or C6 smallness assumption

On this fixed three-dimensional smooth domain H3 is an algebra. For completeness, in Leibniz derivatives of a product through order three, a third derivative is paired with an L-infinity factor, and a second derivative with a first derivative. H3 embeds into W1,infinity, so these terms are bounded in L2. A fixed extension operator and the finite atlas give a constant A3 for the matrix-valued product estimate. This does not assert that a bounded H4 family has bounded C4 norm.

Since Db is in H3, the matrix inverse series for (I+Db)^{-1}, the cubic determinant formula and their products imply, on a fixed small preliminary H4 radius r_alg,

    ||C_b-I||H3 + ||j_b-1||H3 <= C_coef ||b||H4.

For example choose A3||Db||H3<=1/2. The inverse-minus-identity series is bounded by 2||Db||H3; expand det(I+Db) as its linear, quadratic and cubic terms, then multiply the two inverse factors. This supplies C_coef by the displayed finite polynomial and a geometric-series bound. All coefficients equal the reference coefficients outside K.

Write L_b=div(C_b grad .)+k^2 j_b and Delta L_b=L_b-L_0. Applying the H3 algebra estimate to (C_b-I)grad w and (j_b-1)w, and then taking one divergence, gives a forward L4 with

    ||Delta L_b w||H2 <= L4 ||b||H4 ||w||H4.                        (S4)

One may take L4 to be the derivative/norm-comparison factor times A3 C_coef(1+k^2). The operator in (S4) maps H4 into F2. The highest derivative of b used is its fourth weak derivative; no W3,infinity coefficient estimate for the deformed equation is used here.

Define N_b=T Delta L_b on Z4. If theta_b=||N_b||_(Z4->Z4)<1, then

    w_b=-(I+N_b)^(-1) T Delta L_b u0,
    u_b=u0+w_b,
    ||w_b||H4 <= D_b/(1-theta_b),
    D_b:=||T Delta L_b u0||H4.                                      (S5)

This is a convergent fixed-space Neumann series, not an elliptic estimate with unpriced coefficients of the new material. Since L0 w_b=-Delta L_b(u0+w_b), u_b solves the transformed equation, has zero complete inner trace and the original unchanged plane load on S45. The independently paid weak uniqueness below identifies u_b with U_(Phi_b D0)[p] composed with Phi_b.

The coarse sufficient estimates for (S5) are

    theta_b <= T4 L4 ||b||H4,
    D_b <= T4 L4 U4 ||b||H4.                                       (S6)

The sharper D_b is itself an independently defined forward datum: compute Delta L_b from the proposed actual displacement, apply it to the fixed actual total field u0, then solve once on the complete fixed reference exterior. It is not the norm of a cheapest successful control or an assumption about the deformed solution.

## 4. Complete inverses and the scalar conormal

H4(R3) embeds continuously into C2, with constant S2, and hence into C1 with constant S1. Choose a preliminary radius r_pre<=min(1,r_alg,1/(16S2)). The complete weak-form coefficient calculation of W3 author001 section1 gives separate c45,c56 such that

    ||A_a(b)-A_a(0)||_(V_a->V_a*) <= c_a ||b||C1.

Fix independently desired inverse upper bounds J45>M45 and J56>M56, using any smaller remaining strict inherited eligibility cap where that cap is consumed. Put

    kappa_a=min(1/4, (1-M_a/J_a)/2).

Requiring M_a c_a S1 ||b||H4<=kappa_a, for BOTH radii, gives inverse norm at most M_a/(1-kappa_a)<J_a. In particular this treats incoming56 separately, not by transferring outgoing45 to another radius. If no inherited upper cap is consumed, J_a=2M_a is one explicit choice. Physical/reference H1 norm conversion is separately bounded by the change of variables. For d1=||Db||infinity<1, one sufficient common conversion factor is

    N(d1)=max{(1+d1)/(1-d1)^(3/2), (1+d1)^(3/2)/(1-d1)}.

Thus the physical inverse bound is at most N(d1)^2 M_a/(1-kappa_a). Prescribed physical caps, if used, are reduced by this factor before selecting kappa_a and the displacement radius.

Set a_b=|F_b^{-T}nu|. Since the pulled total field has zero trace, its tangential derivative on Gamma is zero. The exact identities are

    nu_b composed Phi_b=F_b^{-T}nu/a_b,
    q_b composed Phi_b=a_b partial_nu u_b,
    (Phi_b|Gamma)^*dS_b=J_b,surf dS0,
    J_b,surf=j_b a_b.                                               (S7)

In particular an area Jacobian is never substituted for the scalar normal factor.

Let C_tr,q be the fixed normal-trace/embedding bound H4(Omega_45)->H5/2(Gamma)->C1(Gamma), including the marked chart conversions. The second arrow holds in two surface dimensions. Take this embedding BEFORE multiplying a_b. The C1 product estimate only requires a_b in C1, which uses b through C2. Matrix differentiation on the preliminary radius gives ||a_b-1||C1<=L_a S2 ||b||H4 and ||a_b||C1<=A_a, with independently fixed L_a,A_a. Therefore

    ||q_b composed Phi_b-q0||C1
      <= C_mul [ ||a_b-1||C1 Q0
                    + ||a_b||C1 C_tr,q D_b/(1-theta_b) ].           (S8)

This is the proposed directional safety relation. Both theta_b and D_b retain the actual operator product. It can be used whenever its displayed tests, the separate weak inverse tests, and the actual C2 geometry tests pass.

For a uniform H4 sufficient certificate impose T4 L4||b||H4<=1/4. Equations (S6)--(S8) give

    ||q_b composed Phi_b-q0||C1 <= Q_H ||b||H4,
    Q_H=C_mul[L_a S2 Q0+(4/3)A_a C_tr,q T4 L4 U4].                 (S9)

Neither a uniform H6 collar constant nor a small C6 displacement was used to prove (S9). Such higher constants are paid later if a control construction consumes them.

## 5. An explicit admissible radius and retained margins

Let r_ref>0 be the reference complete reach lower bound and g0>0 the gap to B. Let c44>0 be the clearance to radius44/k and c_path>0 the minimum clearance of the already chosen finite complete-fluid corridors. Fix all relevant protected-set clearances. Let eps_tube>0 be the fixed C2 normal-map/regraph perturbation threshold obtained from the reference finite charts and their separated-pair margin, as in W2 section5.7.

For each marked zero disk write A_i for the reference real derivative, lambda_i>0 for its smallest singular value and r_i>0 for the disk radius, chosen so that the derivative varies by at most lambda_i/4 there. Include the smaller q-coordinate disk and expanded support annulus used by the actual controls. Let eps_q>0 be the minimum of the converted thresholds lambda_i/8, lambda_i r_i/16, the q-coordinate derivative and value thresholds, and q_min/4 on that expanded support. These are the REMAINING thresholds at D0, not initial W1 margins reset to their original values.

Let z_geom>0 be the minimum of

    g0/4, c44/4, c_path/4, 1/16, 1/(16r_ref), eps_tube/2,
    each protected-set clearance/4,
    half the remaining endpoint next-use gap reserve (if consumed).

Choose

    r_H=(1/2) min{r_pre,
            kappa45/(M45 c45 S1), kappa56/(M56 c56 S1),
            1/(4T4 L4), z_geom/S2, eps_q/Q_H}.                    (S10)

A vanishing harmless coefficient contributes no restriction; replacing denominators by max(1,denominator) gives a conservative everywhere-defined version. Every nonzero term is a reference forward quantity. No actual control price occurs in (S10).

For every path satisfying (S1), global invertibility of I+b follows by contraction, since ||Db||infinity<1/16. Orientation, the entire material/exterior, connectedness, topology and strict nesting inside B are preserved. All maps fix a neighborhood of the boundary of B and the sphere observers.

The full nonlocal reach estimate is

    reach(Phi_b Gamma)>=r_ref(1-d1)^2/(1+d1+r_ref d2),
    d1=||Db||infinity, d2=||D2b||infinity.

The choices in (S10) give at least 25r_ref/32. This estimate uses the quadratic normal-chord inequality for every pair of reference wall points and the ambient Taylor formula; it includes pairs on distant sheets. Channel cores retain at least 15/16 of their reference clearance by the global lower Lipschitz bound. The gap is at least g0-||b||C0, and the protected and corridor clearances remain positive. Fixed downstream fluid balls remain fluid; local moving cap balls can be kept in their prechosen smaller margins. Thus the finite propagation step count need not be reset along the path.

Equation (S9) is strictly below eps_q. The map x->x-A_i^{-1}Q_b(x) is a contraction on each smaller marked disk, with derivative bound below 3/8 and the paid center displacement. It gives the actual moving zero with positive derivative singular value. The reference q-coordinate disk remains injective on its smaller convex domain; the expanded support has |q_b composed Phi_b|>=3q_min/4. Inverse chart derivatives follow by differentiating Q_b composed Q_b^{-1}=I.

For d1<1 the physical area has bounds

    (1-d1)^3/(1+d1) <= J_b,surf <= (1+d1)^3/(1-d1).

Density and its reciprocal in an actual q chart are obtained by composing this positive Jacobian with that chart and its inverse, not by identifying it with a_b. If a profile is transported, phi_b composed Phi_b=phi0 and r_b composed Phi_b=r0/J_b,surf. Direct integration then gives integral r_b dS_b=integral r0 dS0=0.

## 6. Graphs, all actual costs, and restart data

The fixed tubular extension H_rho(y+s nu(y))=beta(s)rho(y)nu(y) maps H4(Gamma) to H4(R3), with a finite E_H. To see this, differentiate in the fixed tubular coordinates up to order four: each term is a fixed smooth coefficient times a tangential derivative of rho of order at most four and a derivative of beta. Integrate in the bounded normal variable, then use the finite chart/Jacobian comparisons. This retains the microscopic tube width.

Let S_Gamma,1 be the surface embedding H4->C1 and r_A the complete C1 analytic graph radius at D0. Define

    eta_H=(1/2) min{r_H/E_H, r_A/S_Gamma,1}.                      (S11)

If a graph path and the auxiliary straight/mixed segments have H4 norm at most eta_H, then (S1) and the complete response ball both hold. The paths used in PRICE_AND_WINDOW.md have such a bound by the sum of the three absolute graph components.

Here is a complete Eulerian debit bound even when the higher derivatives are large. Suppose the same finite graph path obeys sup||rho(t)||Cm<=G_m and integral||partial_t rho(t)||Cm dt<=2G_m for every order being recorded. Let E_m be the fixed Cm extension bound and B_m=E_m G_m. Let d<1 be a certified bound on sup_t||D H_rho(t)||infinity. The H4 safety certificate already permits d=1/16, even if the separate majorant B_1 is wasteful. One may also use a smaller proved bound such as min{B_1,S1 E_H sup_t||rho(t)||H4}. Define inverse-derivative bounds I_1=(1-d)^(-1), and, for j>=2,

    I_j=(1-d)^(-1) sum_{partitions pi of {1,...,j}, |pi|>=2}
                     B_|pi| product_{Q in pi} I_|Q|.

Each index on the right in an inverse factor is smaller than j. For the actual Eulerian velocity v_t=partial_t H_rho(t) composed (I+H_rho(t))^{-1}, Faà di Bruno and the integrated derivative bound give, in the sum-of-derivative norm,

    c_m=integral ||v_t||Cm dt
       <= 2 B_0+2 sum_{ell=1}^m sum_{pi partition of {1,...,ell}}
                         B_|pi| product_{Q in pi} I_|Q|.            (S12)

In (S12), derivative norms are multilinear operator norms and the Cm norm is their sum through m. If the fixed project convention instead uses coordinate partial-derivative norms, include its finite order-m norm-comparison factor. In particular c_6 is a finite explicitly charged quantity. Unlike the small-high-norm simplification of W3, no assumption B_j<=1 for j>=2 is used. The complete inverse path, normals, density and regraph derivatives are obtained from these same finite partition and matrix formulas. Their high-order prices may be large.

For every actually used higher field order s, form the coefficient bounds through s-1 from the finite derivatives of b through s, and apply the complete wall H^s estimate with forcing in H^(s-2), together with the separately paid weak inverse. For a requested C^j conormal, s=j+4 is a conservative choice. Trace, the scalar normal factor and finite product sums then bound that derivative. The incoming source problem is handled with its own inverse M56/(1-kappa56) and its separated source collar. The actual q-inverse chart derivatives, physical density/reciprocal derivatives, source kernels and the complete DtN norms consumed by the control construction are recomputed from these paid finite data. No high-order uniformity is inferred from the H4 safety radius.

At an endpoint with positive residual the fixed full inverse, actual q charts and finite corridors therefore give the same type of finite renewable control data as W3. If the quarter-target window in the companion file holds, the endpoint residual is in [7e0/32,9e0/32], its angle with the fixed V is at least 7/9, and its norm is smaller than e0. The frozen W1 angle threshold is mu=eta/8<=1/8, so it passes strictly. Residual-dependent outer reserves improve; the next-use gap reserve was separately included in z_geom. The fixed B optical reserve also improves. The companion file gives an explicit upstream Y2 ratio bound and the formula for renewed control prices.

Whole-path physical legality was proved by (S1). Along the interior of this one graph no renewed target, residual normalization, optical projection or ac6 residual-angle lemma is consumed: all profiles and carrier constants were fixed at D0, and the response estimate only uses the complete analytic graph ball. Thus no small-step tau_cap is silently applied with tau=1. If one elects to use an intermediate lemma requiring those extra path qualifications, its own extra tests must be imposed; this certificate does not assert them for free.

## 7. Stress tests and what this does not settle

The Sobolev claim does not purport to control C6 by H4. In one fixed smooth wall patch take rho_N=N^(-5) chi cos(N theta), with chi nonzero and theta a local coordinate. Its H4 norm is O(N^(-1)) while its C6 norm grows like N on a smaller patch. Its complete tubular extension has the same H4 upper bound. For all sufficiently large finite N the new safety test applies, and each high-order cost is finite but not uniformly small. This demonstrates a change in the norm charged for safety, rather than a larger declared number in the old C6 ball. These test paths have no asserted quarter-target accuracy or useful residual progress.

The inverse comparison and D_b in (S8) can still be expensive on the actual microscopic D0. T4, L4, U4, E_H and Q_H may be large; the new radius is not numerically proved larger than an old radius. The claim is the independently justified change of the ordinary input price to H4 and the actual-defect alternative, not a favorable unevaluated comparison.

The first new unpaid row is e0 p_H<=eta_H/3 (or its explicit W3 H4-price sufficient version), followed by the ordinary quadratic row and the complete integer window. Neither their truth nor their negation on D0 is proved here. No obstruction to all physical paths follows. The finite-halving goal remains open.

## 8. Dependency boundary

Carrying original text: W3 author001 PROOF sections1,3--6,10; W3 PARAMETER_WINDOW; W3 author002 PROOF sections3--5; W2 PROOF sections0--2,3 finite-test part,5,6--8; 9c incorporated Part II.1--5; W1 PROOF section0 only for the frozen angle-threshold relation. Exact paths, hashes and read cursors are in READING_LEDGER.md. The specialized finite carrier formula retains W3's scoped N37/classical-calculus premises; this candidate changes its safety inputs, not its complete operator identity.

The external paper arXiv:2011.10344v1, Theorem3 and sections5.1/6.1, was read as a scope check. It uses W^(k+1,infinity) deformation norms, so it does not establish the H4-deformation claim in this file and is not a proof premise. The H4 statement is derived here through the fixed reference forcing operator and the H3 algebra estimate. No new external theorem is used as a black box.
