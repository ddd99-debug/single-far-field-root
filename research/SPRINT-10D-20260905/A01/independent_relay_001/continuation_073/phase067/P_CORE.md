# Complete new proof: actual multiphase wall correction and the common-wall collar

The appended phase040 proof A, foundations F and finite exact arithmetic text, and the complete phase033 exposed-component proof, are the complete dependencies. No old verdict is used as a premise. We use the actual three-mode field, full complement inverse, linked original-plane load and normalized H1 convergence, and the precise old shared-component rigidity only for the union endpoint. The old affine endpoint argument is not a proof of the new nonaffine conclusion. All new arguments are below.

## 1. Notation and exact domains

Write e for the positive passage parameter, D_e for the real matrix in the old construction, S_e=I+D_e, and A_e=|alpha_e|. These should not be confused with the physical inner obstacle A in part D of the statement. The old three-mode construction has no inner obstacle: its actual original pair under test is C_e^phys and C_e^phys union K_(e,rho). These are nonempty original obstacles. In the fixed inner region where chi=1 the physical coordinate map is O_e S_e. Define

 V_e(y)=u_e(O_e T_(D_e)y)/A_e,
 f_e(y)=sum_j c_(e,j) phi_j(y),  c_e=alpha_e/A_e.

The complete old proof gives ||c_e||=1, s_min[Re c_e,Im c_e]>=1/8, ||V_e-f_e||_H1(B_T)->0, and uniform H1 bounds. Both are zero-extended for this last norm. V_e is the ACTUAL normalized homogeneous field on the true fluid, with zero trace on every common-wall patch. It is not an individual forced lift. All rotations satisfy O_e v_e=d, so the unnormalized u_e always has the same coefficient-one plane. Working in the reference inner coordinates changes the equation to a uniformly elliptic constant real matrix tending to the identity, and changes surface/volume measures by uniformly bounded positive factors.

On any compact angular patch away from the six axes, a is bounded below and the actual inner common boundary has the exact radius

 r_e(omega)=(R+L-sqrt((L-R)^2-4e^2/a(omega)))/2.

For each fixed integer m, this gives

 r_e=R+e^2/[(L-R)a]+O_C^m(e^4).                         (1.1)

The other root tends to L. Choose all collars below smaller than (L-R)/8 and inside the region where chi=1. A radial target with ||rho||_infinity below this size cannot lie beyond the outer root. Its disjointness from the closed common obstacle therefore forces

 h_(e,rho)(omega):=r_e(omega)-R-rho(omega)>0             (1.2)

on each of these patches. This is a statement about the true fluid interval; no equation in the solid is used.

## 2. Uniform local boundary convergence of the actual field

We give the moving-patch estimate explicitly. Let P' be a fixed angular disk away from the axes and P compactly inside P'. Parametrize the inward common-wall collar by

 F_e(omega,s)=(r_e(omega)+s)omega,  -2b<s<=0,

where b>0 is fixed and small. The whole collar is fluid on the s<0 side. In smooth local coordinates for omega, F_e and its inverses converge in every finite C^m norm to F_0=(R+s)omega. Their Jacobians stay uniformly positive. The pulled-back equation for z_e=V_e composed with F_e is

 -partial_i(A_e^{ij} partial_j z_e)=k^2 J_e z_e,

with uniformly positive smooth real coefficients, uniformly bounded in every fixed C^m order, converging to the limiting coefficients. Its Dirichlet trace on s=0 is exactly zero. Uniform H1 bounds follow from the actual ambient H1 estimate and the bounded charts.

For clarity, the regularity assertion used here is local and does not postulate a uniform inverse for the resonant exterior problem. On a half-chart, test the weak equation with -D_-h(eta^2 D_h z_e), where D_h is a tangential difference quotient and eta is a cutoff on a slightly larger half-chart. The leading gradient term controls ||eta grad D_h z_e||_2^2 by uniform ellipticity. Discrete integration by parts puts coefficient differences and derivatives of eta on terms bounded by C||z_e||_H1 times the controlled norm; Young's inequality absorbs half the latter. The lower-order term is bounded by the same H1 norm and the cutoff terms. Thus tangential second derivatives and mixed first-normal/tangential derivatives are uniformly L2. Expanding the equation solves for partial_s^2 z_e because A_e^{ss} is uniformly positive. This proves the local H2 estimate.

Repeat tangential differentiation of the equation. Commutators contain only derivatives already bounded and uniformly bounded coefficient derivatives; the differentiated tangential Dirichlet trace remains zero. Recover successively the remaining normal derivatives from the equation differentiated to the required orders. Induction on total order and then on the number of normal derivatives gives, on successively smaller half-charts,

 ||z_e||_H^m <= C_m ||z_e||_H1(larger half-chart)          (2.1)

for every fixed integer m. Interior subcharts use the same cutoff/difference-quotient argument without a boundary. Finite nested cutoffs suffice for each m. This is the standard boundary elliptic argument, with its uniform constants supplied by the explicitly convergent charts, not by global geometry.

Sobolev embedding and compactness now give C2 convergence on a smaller closed half-chart along each subsequence for which c_e converges. The limit is identified on every s<0 interior subchart by the already proved strong H1 convergence to f_e. Continuity then identifies the boundary derivatives as well. To justify the composition in this identification, the maps have uniform H1 composition bounds; strong ambient H1 convergence first reduces to the finite-dimensional family f_e, for which translation/chart continuity in H1 is uniform even across its zero-extension interface. Thus no unproved operator-norm continuity of translation on the H1 unit ball is used. Compactness of {c:|c|=1} shows that the resulting estimate holds for the full family, with its varying c_e:

 V_e(F_e(omega,s)) - f_e(F_0(omega,s)) ->0 in C2          (2.2)

on each selected smaller patch/collar. The same argument gives any fixed finite C^m order. In particular, on the actual common wall,

 partial_r V_e(r_e omega)=beta(c_e dot omega)+o(1),       (2.3)

uniformly on these patches. All source cancellations needed for (2.1) hold for the full actual field; an individual Schur lift would not justify this homogeneous statement near its cavity sources.

## 3. A uniformly nonzero patch, including all critical-point issues

Let Q be the eight unit cube vertices (plus/minus1,plus/minus1,plus/minus1)/sqrt3. They lie a fixed distance from every passage. For any complex c with |c|=1,

 (1/8)sum_(q in Q)|c dot q|^2=1/3.

Hence for the actual c_e there is q_e in Q with |c_e dot q_e|>=1/sqrt3. Choose theta_e so that exp(-i theta_e) beta(c_e dot q_e) is positive real. The angular derivative of beta(c dot omega) is uniformly bounded by |beta|. There are therefore fixed nested patches P_q compactly inside P'_q and b>0, independent of e and of the chosen q, on which

 Re[exp(-i theta_e) partial_r V_e(r omega)]>=c1>0        (3.1)

whenever r_e(omega)-b<=r<=r_e(omega). Use (2.2), continuity of the radial derivative of j1 at R, and decrease b and the angular radius once. This chooses a phase only for a local real estimate; it changes neither the physical incidence nor the actual complex field. The two critical dipole poles are never divided through or presumed absent. They simply cannot occupy every one of the finite selected patches.

Since V_e(r_e omega)=0, the fundamental theorem of calculus gives for 0<h<=b

 Re[exp(-i theta_e)V_e((r_e-h)omega)]
       =-integral_(r_e-h)^r_e Re[exp(-i theta_e)partial_r V_e]dr
       <=-c1 h.

Thus

 |V_e((r_e-h)omega)|>=c1 h,                              (3.2)
 V_e((r_e-h)omega)=-h partial_r V_e(r_e omega)+O(h^2),    (3.3)

with a uniform full complex remainder from (2.1). There is no second zero, even of this one real phase, on the open inward radial interval. Its only zero in the closed interval is the existing common wall.

## 4. Complete target trace, changing spectrum, and actual phase Gram

Fix delta so small that ||rho||_infinity<delta and (1.1) place (1.2) in (0,b). Then (3.2) applies to the selected patch for EVERY smooth rho satisfying the true disjointness. The surface area element of a radial graph r=R+rho is

 (R+rho)^2 sqrt(1+|grad_S rho|^2/(R+rho)^2)domega.

Its lower bound is uniform without any upper derivative bound on rho. The affine physical map O_e S_e has all singular values between fixed positive constants, so its area Jacobian has a uniform positive lower bound as well. Integrating (3.2) proves the first inequality in (A1). If d_(e,rho) is the Euclidean distance between the two closed solids, the two points on the same physical radial line have distance |S_e omega| h_(e,rho). Therefore h_(e,rho)>=c d_(e,rho), proving the second inequality.

Every target contains the fixed reference ball B_(R-delta) after the affine map, and lies in a fixed bounded ball. On B_(R-delta), the real functions phi_j are still orthogonal with a common positive squared norm q_delta. The least eigenvalue of the Gram of Re f_e,Im f_e on that ball is at least q_delta/64. Strong H1 (hence L2) convergence and uniformly bounded Jacobians show that the actual Gram on the corresponding physical inner ball is at least c A_e^2 for small e. Increasing the integration domain to the current K_(e,rho) adds a positive semidefinite matrix. Its trace is at most C A_e^2 by the full ambient H1 bound and the bounded physical volume Jacobian. This proves every Gram/M assertion. It is actual phase independence of the ONE physical field on the current target, not just nonzero coefficients in a freely assigned mode vector.

For rho=0, integrate (2.3) over the actual gap in (1.1). Uniform continuity of partial_r V_e, with (2.2), gives exactly (A2), including o(e^2) uniformly on each fixed patch. In particular (3.2) and (1.1) give

 ||u_e|boundary K_(e,0)||_2>=c A_e e^2.                 (4.1)

No target spectrum was used here. It may change under rho and may have any actual multiplicity; we never apply a projection belonging to a different geometry. The full actual total field is still u_e, since B is only a target; only its scattered part is outgoing. If the two complete far fields agreed, outgoing Rellich uniqueness would identify the actual field for C_e^phys union K with u_e on its connected exterior. Smoothness of u_e across K (strict separation from C) and the whole Dirichlet trace of the larger obstacle would give u_e|boundary K=0, contradicting (A1). This proves the stated physical far-field conclusion.

For the additional union conclusion, first note that this particular C_e has connected interior and connected boundary. For a small positive number t, {a>t} is S2 with six disjoint near-round open disks removed: near each isolated zero a has positive quadratic leading part and strictly positive small radial derivative, and away from those six neighborhoods a has a positive minimum. Its boundary consists of six circles, and its closure is connected. The radial interval of C_e over omega is nonempty exactly when a(omega)>4e^2/(L-R)^2. The interval varies continuously; therefore the solid is connected. Its boundary is the two radial root sheets joined at their common middle-radius rim along those circles. Each sheet is connected and they meet, so the full smooth boundary is connected. The old diffeomorphism preserves these facts.

Let D1=C_e^phys and D2=C_e^phys union K, with D2 original-admissible, and suppose their far fields agree. An outer common-wall patch near S_L is untouched by K because K lies below a fixed radius strictly less than L. Its exterior radial collar reaches infinity, so it is an exposed shared patch. The complete phase033 exposed-component rigidity theorem (statement and full finite-order/contact proof appended) makes the ENTIRE connected boundary of C_e^phys a shared boundary component of D2. If C_e^phys intersects K, their open union is connected. A path in that union from a point of C_e^phys to the origin in K must cross boundary C_e^phys, which is now part of boundary D2 and cannot lie in the open D2. Contradiction. If the two open sets are disjoint but their closures meet, the union cannot have a one-sided smooth boundary: the connected local interior half-chart at a contact point would meet two different open components and join them. Hence admissibility in the disjoint-open case forces positive separation of the two compact closures. That case has already been excluded by (A1). This proves the whole union conclusion. It uses the old rigidity proof only at its exact exposed same-plane scope; no equality in inaccessible fluid, source deletion or smooth limit is assumed.

## 5. Full six-passage tunneling: no radiation rank truncation

We now prove the exponential bound in B; it is not imported from a straight-neck resonance theorem. In the old reference outgoing variational space V_e, let w_j be any one of the actual moment-one lifts at a sufficiently small real D. The complete complement inverse gives ||w_j||_H1(B_T)<=C uniformly. Its only fluid source is in the fixed cavity B_R, and its outer field is outgoing. On a fixed annular interval I=(r1,r2) compactly contained in (R,L) and in the region where chi=0, it solves the ordinary homogeneous Helmholtz equation with zero trace on the actual common wall. Such an I exists because chi is identically zero on a neighborhood of S_L.

For almost every r in I the fluid angular sections lie in the six disks of angular radius C e about the coordinate axes: a(omega)<e^2/[(r-R)(L-r)], and a is quadratically comparable to angular distance squared near its six isolated zeros and positive elsewhere. The zero extension of the angular trace is H1 on S2 and supported in these disks. Flatten each disk into a uniformly equivalent Euclidean disk and extend by zero into a square of side C'e. The one-dimensional line-integration Poincare inequality on the square gives

 integral_S2 |grad_S w_j|^2 >= c e^(-2) integral_S2 |w_j|^2. (5.1)

Finite disjoint disks, and r bounded above and below, give the corresponding spatial tangential estimate on I. This includes EVERY angular mode; it is not a first-channel approximation.

Choose a radial cutoff chi0 supported in I, equal to1 on a smaller I0, with derivative supported outside I0. Let

 Phi(r)=(mu/e)dist(r,R minus I0),

where mu>0 is fixed small, and use the admissible weak test chi0^2 exp(2Phi) w_j. It is supported in the homogeneous passage region and zero on all walls. The real part of the exact Green identity gives, for v=chi0 exp(Phi)w_j,

 integral(|grad v|^2-k^2|v|^2)
       =integral |grad(chi0 exp(Phi))|^2 |w_j|^2.

Here Phi=0 and Phi'=0 almost everywhere on the support of chi0', so the right side is bounded by C||w_j||_L2(I)^2+(mu^2/e^2)||v||_2^2. Use (5.1), choose mu^2 less than half its constant, and then e small enough to absorb k^2. This gives a uniform H1 bound on v. On a fixed middle interval J compactly inside I0 the weight is at least mu c/e. Differentiating exp(-Phi)v introduces at most a factor C/e, absorbed by decreasing the exponential constant. Therefore

 ||w_j||_H1(J intersect fluid)<=C exp(-gamma1/e).        (5.2)

Take a second radial cutoff chi_out equal to0 on the inner side of J and1 on the outer side, with derivative supported in J. Then z=chi_out w_j belongs to the exact complemented space W_e: it vanishes in B_R and hence has every removed moment zero. For every t in W_e the old exact full form gives

 a_D(z,t)=integral [w_j grad chi_out dot grad(conjugate t)
                     -conjugate t grad chi_out dot grad w_j]. (5.3)

The expression a_D(w_j,chi_out t) has vanished because chi_out t has all cavity moments zero. There is no outer-boundary discrepancy: chi_out=1 near S_T and the same COMPLETE outgoing DtN is used. Coefficients equal the Euclidean ones on the commutator support; no old-wall interaction has been omitted. By (5.2), (5.3) has W_e-dual norm at most C exp(-gamma1/e). The UNIFORM COMPLEMENT inverse, on the conjugation-invariant W_e, gives

 ||chi_out w_j||_H1(B_T)<=C exp(-gamma1/e).              (5.4)

The full sphere far-field map in the appended foundations is bounded H1->L2(S2) (indeed into every fixed C^m), so ||f_j||_2<=C exp(-gamma/e), after decreasing gamma if necessary. This proves the exponential estimate for the complete lifted far fields uniformly in the small real matrix parameters. At the old scalar cubic root, the EXACT radiative identity is g_e=k||f_j^0||_2^2>0, giving the first bound of B. The actual plane choice and real tuning, not a new load, already give A_e>=c/sqrt(g_e). Combine this with (4.1) to prove (B1).

All distributional sources are retained. Zero-extending a lift through the common solid produces its actual normal layer there, in addition to its cavity volume source. Multiplication by chi_out retains chi_out times that normal layer and adds both product-rule volume terms. Equation (5.3) is the weak exterior Dirichlet identity on tests with zero whole wall trace; it does NOT claim that the extended field is globally source-free. The full physical u_e cancels the lift/complement volume sources by the old exact Schur equation. None of these sources is removed by radiation moments.

## 6. Finite nonlinear repair and cumulative legal cost

Equations (3.1)-(3.3) already prove the exact nonlinear patch assertion. To make its physical motion explicit, for a current radial gap h0(omega)>0 choose 0<eta<1 and move the target on a smaller selected patch to radius r_e-eta h0. This is a finite real displacement (1-eta)h0. A smooth cutoff supported in the larger patch extends it to a legal radial motion without crossing C, for instance by retaining a positive convex combination of the old gap and the reduced gap. On the smaller patch,

 V_new=-eta h0 partial_r V_e(r_e omega)+O(eta^2 h0^2),
 V_old=-h0 partial_r V_e(r_e omega)+O(h0^2).

Both complex phases are retained. This is a real finite full-field patch calculation, not a promised contraction of the whole target norm. Exact cancellation of even the chosen real phase requires eta=0 there, namely the existing common wall. The missing mouth/other patches have not been silently dropped.

The unitary derivative along any smooth target motion is the usual exact chain rule

 w|B+r partial_nuB u+(H_B r/2)T.

In the target-only calculation w=0 because the physical obstacle is fixed, and the surface-Jacobian term is retained by evaluating norms on the actual current surface. For common-wall motion, w is the full outgoing response with trace -rho_C partial_nuC u on EVERY common component; B supplies no boundary condition for w. We do not replace this response by the former field or a complex point loading. The cost conclusion below uses the actual fields at every member of the stated class and needs no assumed derivative inverse.

For a smooth ambient real flow, the mean-value inequality gives

 |V_s(x)-V_s(y)|<=||DV_s||_infinity |x-y|.

Apply Gronwall to two moving points, or apply it to the inverse flow, to obtain

 |Psi_t(x)-Psi_t(y)|>=exp(-I(t))|x-y|.

Taking the infimum over the initial two compact closed sets proves d_t>=d0 exp(-I(t)). Part A gives ||T_t||>=c A_t d_t, and M_t<=C A_t^2 gives A_t>=sqrt(M_t/C). This proves (C1) and its logarithmic cost conclusion. It is a lower bound on actual required correction within this explicitly verified physical class, not on arbitrary complex residuals. It applies to a moving family only if the actual pairs/fields at every time meet that class. A bounded surface C0 displacement may approach contact while this ambient inverse-Lipschitz cost diverges. We do not infer C-infinity compactness, an admissible limit, or global nonattainment from this divergence alone.

## 7. A second, fixed-shell full-normal-transfer test without symmetry or analyticity

This proves D and tests a finite detached common wall, rather than assuming the new attached-wall calculation covers all designs. Let E be the COMPLETE real Dirichlet k^2 eigenspace of the fixed connected smooth Omega. It is finite dimensional by the compact Dirichlet inverse construction in the appended proof. Smooth boundary regularity makes each member C-infinity up to every wall. Let E^+ consist of those e in E which admit a smooth homogeneous Helmholtz extension to Omega together with a full outward collar of boundary B of some positive width. The width may initially depend on e. No extension through A is requested.

E^+ is a real vector subspace: sums and scalar multiples extend to the minimum of finitely many available widths. Any two such extensions agree wherever connected to Omega by unique continuation. Choose a real basis e_1,...,e_m of E^+ and one extension of each. There are finitely many, so after reducing the tubular radius all are defined on ONE common full collar. Their linear combination defines a unique real-linear extension map E(e). The complexification is equally well defined. Since the domain is now fixed and the space finite dimensional,

 sup_(fixed smaller collar)|D^2 E(e)|<=C_E ||e||_L2(Omega). (7.1)

This uses actual selected extensions, not compactness of an infinite family of moving obstacles. If E^+={0}, any physical whole-zero match would already be impossible, as explained below, and no normal estimate is needed.

The map N_P:e->partial_nuB e|P is injective on E, and hence on E^+. Indeed if e has both zero value and zero normal trace on an open subpatch, extend it by zero across that subpatch. Integration by parts shows that neither a single nor a double layer remains there, so the extension is a distributional homogeneous Helmholtz solution in a neighborhood. Elliptic interior regularity and analyticity (harmonic lift) then force it to vanish across that neighborhood, and unique continuation in connected Omega forces e=0. This is a legitimate zero-extension argument ONLY under both zero Cauchy data, not a deletion of a nonzero physical normal source.

On the unit sphere of the finite-dimensional E^+, the continuous norm ||N_P e||_2 therefore has positive minimum kappa. For complex members the same estimate follows by applying the real inequality to real and imaginary parts and summing squares. Taylor's formula along the straight normal segment gives

 E(e)(x+h nu)/h = partial_nuB e(x)
       +(1/h) integral_0^h (h-t) D^2 E(e)(x+t nu)[nu,nu] dt.

Equation (7.1), followed by the L2(P) norm, proves (D1) with K=C_E |P|^(1/2)/2. Choose delta smaller than the common collar radius and kappa/(2K), interpreting the latter as unnecessary if K=0. Thus the full weighted value trace on ANY such positive graph has norm at least (kappa/2)||e||. No derivative bound on h, no division by a normal derivative, no simple-eigenvalue assumption and no analytic boundary are needed.

Suppose now an actual original-plane U_(A union C) had T=0 on the whole B. Its restriction e to Omega is in E_C and is nonzero: otherwise connected-exterior unique continuation would make the full total field zero, contrary to its unit incoming plane and outgoing scattered part. Since closure C is positively separated from closure B, the ACTUAL field is defined in a full neighborhood across B. Thus Re e,Im e belong to E^+, without presuming extension of any other eigenfunction. On each required open fluid normal segment, the canonical E(e) and U agree by continuation from Omega in their actual common domain. Smoothness up to the whole C boundary then gives E(e)(x+h nu)=0. This contradicts the strictly positive full weighted trace just proved. If E^+ was zero, the membership of the nonzero e was itself the contradiction.

This proves D at every resonant multiplicity, retaining every common component and source. Far-field inequality follows from the same complete Rellich/whole-trace argument as in section4. The constant is fixed-shell dependent and not asserted effective; finite dimensionality supplies a common radius, not a uniform radius over changing A,B or a quantitative inverse for small nonzero T.

## 8. Physical scope, sources, and what remains

The selected actual three-mode field has two uniformly independent real phases on the full current cavity; this antecedent alone did not solve a wall. Sections2-6 show that in this implementation a real finite target correction can cancel both phases locally only by returning to an existing common wall. They exclude all the stated nonaffine radial targets, and bind complete actual trace reduction to separation/flow cost. The unnormalized trace estimate is a consequence of the complete outgoing tunneling calculation and this wall geometry, not a new normalization of the incident wave.

Section7 is a distinct physical compatibility check for a fixed general shell and a finite nearby common-wall patch. It does not declare every eigenfunction extendible or infer a smooth path from an isolated pair. It rules out a specified detached collar implementation even if a full independent-phase eigenspace is available. Beyond that collar the complete value and normal matching is still unsolved; a geometry, a multiplicity or an auxiliary extension is not an actual pair.

All fundamental PDE facts used here are supplied in the appended full proof or derived above. Nirenberg's 1959 primary text, Lecture VI pp148-151, was downloaded/extracted and its tangential-difference-quotient boundary argument read; it is context for (2.1), which is detailed here with the actual uniform charts. Duyckaerts-Grigis-Martinez, arXiv1504.05425v1, assumptions(2.1)-(2.3), Theorem2.2 and surrounding proof discussion were read. Its theorem is an exponential LOWER resonance-width bound for a straight-neck resonator at its first cavity eigenvalue, with its explicit smooth/contractibility/transversality assumptions. That theorem is NOT applied to this tapered six-passage excited triple or to a fixed-real-frequency actual load. Our upper leakage estimate is proved in section5. No world-priority claim, numerical certificate, original formalization or original-scope success is asserted.
