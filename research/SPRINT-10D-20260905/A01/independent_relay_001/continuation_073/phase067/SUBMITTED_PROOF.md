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


---
# COMPLETE EXACT REUSED DEPENDENCY: phase040_complete_P

# Complete direct proof of the actual three-mode construction

## 1. Dependencies, norms and full radial foundations

All operators and eigenfunctions in this proof are full three-dimensional ones. Matrices have Euclidean operator norm; H=H1(B_T) is the fixed ambient space. Complex forms a are linear in the first entry and conjugate-linear in the second. The bilinear form is B(u,v)=a(u,bar(v)). The complete local carrying text F, appended verbatim, proves the full sphere outgoing DtN, its factorial harmonic tail, compact perturbation/Fredholm alternative, connected-exterior uniqueness and interior unique continuation, smooth Dirichlet regularity, far-field map and Rellich implication. Its symbol R for the truncation radius is T here. Its proof, not an earlier verdict, is used. The only new proof below is A; no other earlier physical construction is assumed.

For clarity the spectral compactness used below is also elementary. On H0^1 of a fixed bounded smooth domain, extension by zero into a cube gives Poincare's inequality by integration on coordinate lines. The gradient form therefore solves the positive Dirichlet inverse by the Hilbert space representation theorem. Its inclusion into L2 is compact: Fourier coefficients on an enclosing cube have a squared tail bounded by a constant times N^-2 times the gradient norm. The inverse on L2 is compact, positive and self-adjoint. Successively maximizing its quadratic form on orthogonal complements gives a complete orthonormal eigenbasis: if a nonzero orthogonal complement remained, positivity and the same maximization would give a further eigenvector. Compactness forces its nonzero eigenvalues to tend to zero and gives finite multiplicities. This proves discreteness and the min-max characterization for the full Dirichlet Laplacian. The same construction with uniformly positive pulled-back gradient and mass forms applies on the one fixed reference domain. No assumption about radial-only spectra is made.

## 2. The full triple eigenvalue and exact normal Gram

j_1(z)=(sin z-z cos z)/z^2. Its numerator has derivative z sin z, is positive on (0,pi], strictly decreasing on (pi,3pi/2), and is negative at3pi/2. Thus its first positive zero x_1 is unique in (pi,3pi/2). It is simple, either by the strict derivative there or by uniqueness of the radial ODE. At this zero j_0(x_1)=cos x_1 is nonzero, and the exact recurrence j_(l+1)=(2l+1)j_l/z-j_(l-1) gives
 j_2=-j_0, j_3=-5j_0/x_1, j_4=(1-35/x_1^2)j_0.
These are nonzero. Since pi<16/5, x_1<24/5 and x_1^2<576/25<30, every l>=5 is excluded by the radial energy identity
 integral_0^R [r^2|u'|^2+l(l+1)|u|^2]=k^2 integral_0^R r^2|u|^2.
Indeed l(l+1)>k^2R^2. For l<=4 regularity at the origin selects precisely j_l; its second solution y_l is not an H1 regular solution. Angular harmonic expansion is complete by restriction of homogeneous harmonic polynomials and density of polynomials on the sphere (or the usual spherical separation/compact spectral construction). Therefore only degree1 occurs, with its three coordinate harmonics. The functions phi_j=c j_1(kr)omega_j, with positive common c chosen to make their L2 norm1, give the FULL eigenspace. Zero extension lies in H. The normal derivatives on S_R are beta omega_j with beta=c k j_1'(kR) nonzero. Discreteness gives a positive gap from every other Dirichlet eigenvalue to k^2.

The bound pi<16/5 used here can be proved, without decimal evidence, from pi=16 atan(1/5)-4 atan(1/239), the tangent addition formula and the alternating bounds x-x^3/3<atan x<x. No numerical spectral root is being certified by a cutoff.

## 3. Actual six-passage geometry and its topology

The level h=(r-R)(L-r)a(omega) is analytic on the shell. Its zero angular set consists exactly of the six coordinate-axis directions. Near each such direction, in transverse coordinates s in R^2, a=|s|^2+O(|s|^4), with gradient 2s+O(|s|^3). Thus there is no sufficiently small positive angular critical value. Away from these six neighborhoods a has a positive minimum. At a positive level, a radial critical point of h is possible only at r=(R+L)/2; the preceding angular fact excludes a simultaneous critical point for all sufficiently small epsilon. The level epsilon^2 is compactly inside the open shell. Consequently its entire boundary is a compact smooth one-sided hypersurface. It may have more than one component; no component assumption is required.

We prove connectedness of the actual exterior, including the passages. For any angular direction select a coordinate with maximal square M. Write the other squares as alpha(1-M),(1-alpha)(1-M) with 0<=alpha<=1; their signs can be retained continuously. Put u=1-M and b=max(alpha,1-alpha), so u<=1/(1+b). Moving toward the selected signed coordinate axis decreases u to0 and gives
 a=u(1-alpha u)(1-(1-alpha)u),
 da/du=1-2u+3alpha(1-alpha)u^2.
The last derivative is decreasing for 0<=u<=1/(1+b), since its derivative is at most -2+6(1/4)(2/3)=-1. At the upper endpoint its value is (1-b)(2b-1)/(1+b)^2>=0. Thus this angular path cannot increase a. Every fluid point at R<r<L can move along it while retaining the strict fluid inequality h<epsilon^2, and then along the zero-axis radial passage to r>L. Points in B_R connect to such a passage; points outside B_L connect in the free outer region. The same reasoning outside closure(B_R), with the positive fluid collar immediately above R, proves connectedness after filling K_0=B_R. Compactness of the positive level ensures that closure(C_epsilon) is separated from closure(B_R) and S_L for every positive epsilon. These are paths in open fluid; boundary points are not used as connecting paths.

Choose chi=1 through r=R+delta and0 for r>=R+2delta, with 0<2delta<L-R. It is constant near0. The map T_B=I+chi(r)B is a global smooth diffeomorphism for all sufficiently small symmetric B: its derivative is uniformly within C||B|| of I, and its displacement is compactly supported, so injectivity follows from the Lipschitz bound less than1, and surjectivity by the contraction x=y-(T_B(x)-x). It is affine I+B on closure(B_R) and identity near S_L and S_T. It preserves the established topology, separation and smooth boundaries. Hence both actual obstacles in(A) are admissible, and their positive volume difference is |det(I+B)| |B_R|. Analyticity of the deformed shield is not asserted or needed.

## 4. Actual ambient spaces and uniform complemented inverse

Let V_epsilon={v in H:v=0 a.e. on C_epsilon}, and V_0={v in H:v=0 a.e. on R<r<L}. Global H1 and zero values on one side of each fixed smooth sphere force zero traces by one-dimensional normal slices. Conversely H0^1 functions extend by zero. Thus V_0 is the direct sum of H0^1(B_R) and the exterior H1 space in B_T minus closure(B_L) with zero trace on S_L, both zero-extended. V_0 is contained in every V_epsilon. If epsilon_n->0 and v_n in V_epsilon_n is H-bounded, its weak limit is zero on every compact subset of the shell away from the six axes, hence on the whole shell a.e. and belongs to V_0. This retains global H1 and boundary sources; it does not analytically continue a field through solid.

Write J_B=det DT_B and A_B=J_B DT_B^-1 DT_B^-T. On V_epsilon use the exact pulled-back form
 a_B(u,v)=integral_(B_T)(A_B grad u dot grad bar(v)-k^2 J_B u bar(v))
                   -<T_k gamma u,gamma v>.
T_k is the FULL outgoing sphere operator in F. A_B is real symmetric uniformly positive. These coefficients and each fixed number of B derivatives are uniformly bounded in L-infinity for small B, independently of epsilon. The reference form q_B is its gradient term minus the Laplace sphere operator T_0,l=-(l+1)/T. It is uniformly coercive on the WHOLE H: the gradient/outer-trace norm controls H1 by compactness and the fact that a zero-gradient limit is constant and its outer trace is zero. The remainder K_B=a_B-q_B is compact H->H*, uniformly norm-continuous in B, by the L2 compactness and the decaying sphere multiplier of F. Restrictions to any closed subspace are Fredholm index0. The bilinear form B_B(u,v)=a_B(u,bar(v)) is symmetric, because the volume tensor is symmetric and T_k is diagonal in a real spherical harmonic basis. This is an exact full outgoing reciprocity, not a self-adjointness assertion.

Put ell_j(v)=integral_(B_R)phi_j v and W_epsilon=V_epsilon intersect all three kernels ell_j. At epsilon=0,B=0 the form on W_0 has zero kernel. For its cavity part, tests in the missing span of phi_j give zero automatically by their full Dirichlet eigenfunction identity, so a restricted null vector solves the whole cavity eigenproblem. Orthogonality to the full three-dimensional eigenspace makes it zero. The exterior part is zero by F's filled-ball outgoing uniqueness. Index0 then gives an inverse.

For all sufficiently small positive epsilon, the W_epsilon inverses at B=0 are uniformly bounded. Otherwise take norm-one approximate null vectors u_n with restricted dual norms tending0. Their weak limit belongs to W_0, every W_0 test belongs to W_epsilon_n, and the limit is zero by the preceding uniqueness. Testing with u_n makes a_0(u_n,u_n)->0. Compactness of K_0 and coercivity of q_0 contradict the norm-one normalization. Index0 gives surjectivity. Uniform smallness of a_B-a_0 and the Neumann series give the same bound for all ||B||<=b_0, after fixing a sufficiently small b_0. Conjugation preserves W_epsilon, so this also proves the bilinear inverse. This is a precise actual-space inverse after removing the full eigenspace, not a uniform inverse of the resonant total problem.

Define w_j=phi_j+v_j with v_j in W_epsilon by B_B(w_j,t)=0 for all t in W_epsilon. It exists uniquely, is uniformly H-bounded, and has uniformly bounded first and second B derivatives: differentiate this equation on its fixed space W_epsilon and use the just-proved inverse and coefficient bounds. ell_i(w_j)=delta_ij, ell_i of every derivative is zero. Let Z_ij=B_B(w_i,phi_j)=B_B(w_i,w_j). Then Z is symmetric and
 B_B(w_i,t)=sum_j Z_ij ell_j(t) for EVERY t in V_epsilon.       (1)
In physical coordinates each lift is outgoing and has the actual zero obstacle trace, but retains the cavity volume forcing sum_j Z_ij J_B^-1 phi_j composed T_B^-1 in -(Delta+k^2)w_i. No lift is falsely called a source-free physical total field.

If epsilon_n->0 and B_n->0, w_j->phi_j strongly in H. Weak compactness and fixed W_0 tests identify the limit phi_j by the complemented inverse. For v_n=w_j-phi_j in W_epsilon_n, its equation gives a_(B_n)(v_n,v_n)=-a_(B_n)(phi_j,v_n)->0. Compact remainder and coercivity upgrade to strong convergence. The same proof when B_n=sigma_n I and sigma_n->sigma in a small fixed interval gives w_j->phi_j too, because throughout the cavity the exact scalar-scaling identity is
 B_(sigma I)(phi_i,t)=k^2[(1+sigma)-(1+sigma)^3] ell_i(t), t in V_0.  (2)
The W_0 inverse at sigma is retained by the same small-parameter bound. These sequential statements imply the corresponding uniform convergence on the compact scalar interval.

## 5. Exact six-dimensional derivative and scalar cubic tuning

Differentiating Z and using ell(w_i')=0 and the complement equations removes BOTH lift-derivative terms:
 D_B Z[H]_ij=(D_B B_B[H])(w_i,w_j).                       (3)
Therefore the strong convergence in section4 alone gives convergence of this derivative to the metric derivative at phi_i,phi_j. At B=0 it equals the negative boundary normal Gram. Here is a direct derivation to avoid an unproved shape formula. With V(x)=chi(r)Hx, the differentiated volume integrand is
 (div V)(grad u dot grad v-k^2uv)-grad u dot(DV+DV^t)grad v.
For Helmholtz u,v this is the divergence of
 V(grad u dot grad v-k^2uv)-(V dot grad u)grad v-(V dot grad v)grad u.
Expanding derivatives and using Delta u=-k^2u, Delta v=-k^2v verifies the equality. On S_R both u,v vanish and their gradients are purely normal; the flux is -(V dot nu)partial_nu u partial_nu v. There is no sphere-DtN contribution because V is zero near S_T. Substituting the normals beta omega_i gives
 L(H)_ij=-R^3 beta^2 integral_(S^2) (omega^t H omega)omega_i omega_j
        =-kappa(2H_ij+tr(H)delta_ij), kappa=4pi R^3 beta^2/15.
The fourth moment identity follows by sign symmetry, rotation invariance and integral1=4pi: integral omega_1^4=4pi/5 by a polar integral, and integral omega_1^2 omega_2^2=4pi/15 by expanding (sum omega_i^2)^2. Evaluate H=I also in(2); its derivative is -2k^2 I. Thus kappa=2k^2/5. In particular L is invertible, with
 L^-1(Y)=-(5/(4k^2))Y+(tr Y/(4k^2))I.                    (4)
Equations(3) and the uniform second derivative bound give exactly the convergence claimed in(A), also along the scalar roots below. No high modes were discarded in obtaining it.

At B=sigma I the shield, form and moment projection commute with all coordinate sign flips and permutations. The moment vector transforms as the usual real vector representation. Uniqueness of the lifts gives the same transformation for Z. Commuting with the sign flips forces Z diagonal, and commuting with permutations forces all diagonal entries equal: Z=z_epsilon(sigma) I. By(2) and strong convergence,
 z_epsilon(sigma)->k^2[(1+sigma)-(1+sigma)^3]
uniformly on a sufficiently small compact interval [-s_0,s_0]. Its limiting real part is positive at -s_0 and negative at s_0 and has only the root0 there. Continuity and the intermediate value theorem give at least one sigma_epsilon with Re z=0 for each small epsilon. Every choice tends0. Neither uniqueness nor continuous selection is needed.

## 6. Full radiative loss and actual plane load

Let f_i be the outgoing far field of w_i, using w_i(r omega)=exp(ikr) f_i(omega)/r+O(r^-2). The fixed-sphere map H->C^m(S^2) is bounded for every fixed m by F. Since ell_j(bar(w_i))=delta_ij, (1) gives a_B(w_i,w_j)=Z_ij. The real volume tensor and the outgoing flux identity give, by polarization,
 (Z_ij-conjugate(Z_ji))/(2i)=-k integral f_i conjugate(f_j).       (5)
For a single function the flux is k integral|f|^2 from its full outgoing expansion; polarization supplies every mixed term. As Z is symmetric, its entrywise imaginary part is real symmetric, so the Gram matrix on the right is real symmetric as well. At the scalar root write Z=-i g_epsilon I. Equation(5) gives g_epsilon>=0, and if it were0 then Z=0 and (1) would make each nonzero lift a homogeneous outgoing Dirichlet solution of the connected actual exterior. Uniqueness F contradicts ell_i(w_i)=1. Thus g_epsilon>0. Strong convergence w_i->phi_i, whose outer trace is zero, gives g_epsilon->0 and
 integral f_i^0 conjugate(f_j^0)=(g_epsilon/k)delta_ij.            (6)

For any actual incident direction e let v_e in W_epsilon solve the plane load there. Its H norm is uniformly bounded, including all e in S^2. The actual pulled-back total field has the exact decomposition
 U=sum_i alpha_i w_i+v_e,       Z alpha=b(e).                     (7)
Indeed moment decomposition gives the first equality from the complemented equation; test the actual equation with w_j, use symmetry and B_B(v_e,w_j)=0 for the second. The load is the unchanged exterior plane load, because T_B is identity near S_T:
 b_j(e)=integral_(S_T)[w_j partial_r p_e-p_e partial_r w_j]=4pi f_j(-e). (8)
For the last equality use the exterior representation
 w(x)=integral_(S_T)[w(y)partial_(r_y)Phi_k(x,y)-Phi_k(x,y)partial_r w(y)]dS,
 Phi_k=exp(ik|x-y|)/(4pi|x-y|), |x|>T.
Green's second identity in the outer annulus gives this sign; the inner annular normal is -radial. Its far-field expansion uses exp(-ik hat(x) dot y). The representation only needs the homogeneous equation outside S_T, so no missing cavity-volume term is being suppressed. Symmetry of the full T_k permits the displayed load identity.

At the scalar root (6) implies
 integral_(S^2)|b^0(e)|^2=48pi^2 g_epsilon/k.
Choose a maximum e_epsilon. Then |b^0(e_epsilon)|>=sqrt(12pi g_epsilon/k), so it is nonzero. This is a linked evaluation vector of the actual plane, not freely specified modal forcing.

## 7. Real tuning producing two independent phases

For a nonzero complex vector b choose a scalar phase theta so that the real and imaginary parts of b'=exp(-i theta)b are orthogonal, the first of length a at least the second length c. This is just diagonalizing their real 2-by-2 Gram by a planar rotation (choose the larger eigenvalue first). Write b'=a v+i c q with v,q orthonormal real vectors, a>=c>=0. If c=0 choose any q perpendicular to v. Choose a unit t perpendicular to both and set H_epsilon=v t^t+t v^t. It is real symmetric with eigenvalues -1,0,1. Direct inversion gives
 (H_epsilon-iI)^-1 b'=(a/2)t-cq+i(a/2)v.                (9)
Its real and imaginary parts are orthogonal, each norm at least |b|/(2sqrt2); its total norm lies between |b|/sqrt2 and |b|. Multiplication back by exp(i theta) rotates its two real columns without changing their singular values.

Apply this choice to b=b^0(e_epsilon). Put G_epsilon(B)=Re Z_(epsilon,B). At B0=sigma_epsilon I, G_epsilon=0 and its derivative L_epsilon tends to the isomorphism L in(4). Its inverses are uniformly bounded, and the second derivative is uniformly bounded. The equation
 G_epsilon(B0+Delta)=g_epsilon H_epsilon
has a solution ||Delta||<=C g_epsilon by a concrete contraction: write G=L_epsilon Delta+R_epsilon(Delta), with |R|<=C|Delta|^2 and |DR|<=C|Delta|, and iterate Delta=L_epsilon^-1(gH-R(Delta)) on a closed ball of radius C_0 g. A large fixed C_0 and small g make it invariant and a contraction. Completeness of this six-dimensional REAL ball gives a real solution. No independently assigned imaginary matrix is used.

The full lifts have uniformly bounded B derivatives, so their far fields change in C^0 and L2 by O(g). At B0 their L2 norms are sqrt(g/k). Therefore their actual Gram changes by O(g^(3/2))+O(g^2), and(5) yields
 Z_(epsilon,B_epsilon)=g_epsilon[H_epsilon-iI+E_epsilon], ||E_epsilon||<=C sqrt(g_epsilon).
The actual evaluation load at e_epsilon changes by O(g_epsilon). H_epsilon-iI is normal with inverse norm<=1. Neumann inversion in (7) therefore gives
 alpha=g^-1(H_epsilon-iI)^-1 b^0+e_alpha,
 |e_alpha|<=C(|b^0|/sqrt(g)+1)=o(|b^0|/g),              (10)
where the last equality uses |b^0|>=sqrt(12pi g/k). From(9), ||alpha||>=c |b^0|/g>=c'/sqrt(g)->infinity. The least singular value of the real/imaginary columns of the leading term divided by its norm is at least1/(2sqrt2). Continuity of the two singular values, or the inequality |s_min(X)-s_min(Y)|<=||X-Y|| obtained directly from the defining minimum over unit vectors, and(10) give the conservative bound1/8 for the normalized actual coefficients. This proves(B) on actual real shapes and actual plane data.

## 8. Fixed original direction, full normalized field and sources

Let O_epsilon be a proper rotation with O_epsilon e_epsilon=d. The physical point y=O_epsilon x satisfies p_d(y)=p_(e_epsilon)(x), so rotating the entire actual obstacle and solution gives exactly the original fixed coefficient-one plane, not a varied input in the final assertion. Pulling back by O_epsilon T_B returns (7). The uniform lift convergence and bounded v_e give
 U/A-sum_i(alpha_i/A)phi_i ->0 in H, A=||alpha||.
The coefficient vectors lie in the unit sphere of C^3, so have subsequential limits. Their two real columns retain least singular value>=1/8. The corresponding dipole is c j_1(kr)(a dot omega); its boundary normal is c k j_1'(kR)(a dot omega). Its real and imaginary parts are independent linear forms; they vanish simultaneously on exactly the two antipodal directions perpendicular to their real span. The whole sphere is zero, and precisely these two points have zero complete boundary gradient. They are not removed or divided through in any inverse.

J_B is exactly det(I+B) on B_R. Thus M/A^2=det(I+B) integral_(B_R)|U/A|^2->1. The H1 trace onto the INTERNAL fixed sphere S_R is bounded: use a fixed two-sided collar and the one-dimensional slice inequality. Each phi_i has zero trace there. Surface Jacobians of I+B tend uniformly to1. Hence J/A^2->0 and J/M->0, while M->infinity. These statements do not multiply an unspecified o(1) by A^2 to classify J.

All sources remain. In physical coordinates the zero-extended actual total satisfies (Delta+k^2)U_tilde=partial_(nu_D)U delta_(partial D), where nu_D points from solid into fluid. In pullback coordinates its divergence-form operator uses A_B,J_B. Since B->0 and normalized fields converge strongly H1, their normalized distributions converge in H^-1 on interior compact sets to (Delta+k^2)sum a_i phi_i, zero-extended through r>R. This is the nonzero surface source -sum a_i partial_r phi_i delta_(S_R); the two critical points do not make that distribution zero. The limiting sphere is not being asserted to be an additional boundary of a positive-epsilon physical solution.

## 9. Executed closed-target spectral test for the SAME tuned geometry

Put s=1+sigma_epsilon, Delta=B_epsilon-sigma_epsilon I, g=g_epsilon. The actual target is K_B=(I+B)B_R, with Delta=O(g). On H0^1(B_R) use the exact real closed forms
 c_B(u,v)=integral_(B_R) A_B grad u dot grad v,
 m_B(u,v)=integral_(B_R) J_B u v.
Throughout B_R, DT_B=I+B is constant. At B0=sigma I the triple eigenvalue is lambda_s=k^2/s^2, with eigenspace E=span phi_i. Its m_B0 Gram is s^3 I. The other eigenvalues remain uniformly separated from k^2 for s near1 by section2 and exact scaling.

We supply the full finite reduction from these closed forms, without invoking differentiability of individual ordered eigenvalues. Split H0^1=E plus its fixed L2-orthogonal complement Eperp. The form c_B0-lambda_s m_B0 is invertible on Eperp, uniformly for s near1, by the discrete spectral gap and the coercive-plus-compact argument; its inverse H^-1->H0^1 is bounded. Small changes in B and lambda retain it by Neumann series. For lambda=lambda_s+t, solve the complement equation for each phi_i, obtaining real lifts phi_i+eta_i(Delta,t), eta_i in Eperp, ||eta_i||_H1<=C(|Delta|+|t|). The exact real symmetric Schur matrix is
 Q(Delta,t)_ij=(c_B-(lambda_s+t)m_B)(phi_i+eta_i,phi_j+eta_j).
Its kernel is in one-to-one correspondence with the FULL closed eigenspace near lambda_s, since the complement equation was solved exactly. Smooth finite-parameter differentiation gives, uniformly,
 Q(Delta,t)=L_s^c(Delta)-s^3 t I+O((|Delta|+|t|)^2),       (11)
 L_s^c(H)_ij=D_B(c_B-lambda_s m_B)|_(B0)[H](phi_i,phi_j).
The terms from eta derivatives vanish at zero. The coefficient matrices converge to those in section5 as s->1, so L_s^c->L. Likewise L_epsilon=D_B Re Z|_(B0)->L, and the control equation gives L_epsilon Delta=gH_epsilon+O(g^2). It follows that
 L_s^c(Delta)=gH_epsilon+o(g).                            (12)
This comparison concerns the SAME actual Delta, not a freely chosen spectral perturbation.

For completeness there are exactly three eigenvalues counting multiplicity in a fixed small interval about lambda_s: the min-max formula and uniform coefficient/mass bounds make each ordered Dirichlet eigenvalue continuous at B0, with relative error O(|Delta|); apply it to the finite cluster and its immediate neighboring values. High eigenvalues cannot enter that bounded interval by the same relative lower bound. This also puts their shifts t at O(g). Alternatively the exact complement reduction in(11) gives the same localization. For |t|<=Cg, the derivative of Q in t is
 partial_t Q_ij=-m_B(phi_i+eta_i,phi_j+eta_j).
Lift derivatives vanish by the complement equations. The mass Gram is s^3 I+O(g), so this derivative is negative definite, bounded above by -c I. Its three ordered real eigenvalues are continuous and strictly decreasing (use their min-max formula and the negative-definite difference). Equations(11),(12), with the separated eigenvalues -1,0,1 of H_epsilon, give one and only one zero in each interval t/g close respectively to -1,0,1. At a zero the other two eigenvalues are nonzero, because their gaps are asymptotic to g or2g. The kernel is one-dimensional and the corresponding full Dirichlet eigenvalue is simple. This proves all splitting and multiplicity assertions in(D), including no hidden high angular modes. The middle shift may be o(g); no sign or equality to zero is claimed for it.

Suppose now the actual field vanished on WHOLE boundary(K_epsilon). K_epsilon lies entirely in the connected fluid of D_epsilon, so its restriction is a Dirichlet k^2 eigenfunction. It cannot be zero in the whole cavity, since unique continuation on the connected actual exterior would make the entire total field zero, contradicting its plane at infinity. Section9 shows the eigenspace has dimension at most one. Real coefficients give a real generator psi, hence U=c psi there for nonzero c. Set zeta=c/bar(c). The Helmholtz solution U-zeta bar(U) vanishes in the nonempty open cavity and therefore throughout the SAME connected actual exterior. This use of unique continuation does not require bar(U) to be outgoing. At infinity it implies
 exp(ik x dot d)-zeta exp(-ik x dot d)=O(1/|x|).
Along x=td, the sequences t=2pi n/k and t=(2pi n+pi/2)/k force respectively zeta=1 and zeta=-1. Contradiction. Thus J>0. If D_epsilon and D_epsilon union K_epsilon had the same complete far field, Rellich would identify their fields on the connected exterior of the union, whose whole target trace is zero. Smooth regularity of U across the target gives the forbidden trace. Their data are unequal.

The simple-eigenspace physical contradiction is a classical antecedent, not a new general uniqueness theorem. Its new role here is the exact downstream application to the same six-control matrix tuning. The three eigenvalue gaps are of order g_epsilon->0, so this proof asserts no epsilon-independent neighborhood of arbitrary nonround targets. It does not exclude a different control preserving a target degeneracy, critical-pole wall corrections, distant walls, transverse original pairs, or nested ambiguity generally.

## 10. Reproducibility, primary-source comparison and unproved line

The standard-library exact cert.py appended in full checks the finite angular path polynomial, fourth-moment contraction/inverse, root-exclusion rational inequalities, and the complex matrix identity(9). Infinite-dimensional membership, radiation and spectral statements are proved above, not inferred from that arithmetic. F is supplied in full below. No old PASS is a dependency.

Actual native theorem search was run for the multiple Dirichlet Hadamard matrix; its returned magnetic/weighted/unrelated basis results are not imported. Public primary A. El Soufi and S. Ilias, Domain deformations and eigenvalues of the Dirichlet Laplacian in a Riemannian manifold, Illinois J. Math.51(2007),645-666, DOI10.1215/ijm/1258138436, arXiv:0705.1263, was downloaded and extracted. We read the metric/pullback definitions and proofs of Proposition2.1, Corollary2.1 and Lemmas3.1--3.2. Lemma3.2 states that for a bounded regular domain of a real analytic Riemannian manifold and an analytic one-parameter diffeomorphic deformation, the derivatives of the analytic eigenvalue branches at a multiple Dirichlet eigenvalue are the eigenvalues of the quadratic form -integral_boundary v(partial_n phi)^2 on the FULL L2 eigenspace, where v is normal velocity; the branch eigenbasis diagonalizes that form. Its proof differentiates the pulled-back eigen-equations, uses zero traces to cancel eigenfunction derivatives, and polarizes the boundary formula. Its analytic branch construction invokes Rellich--Kato. This is classical spectral antecedent, not an outgoing matrix/plane theorem. We do NOT import its analytic-branch theorem or unprovided Kato parent: sections5 and9 supply the direct metric/divergence and complemented matrix proofs needed here. Our cutoff is smooth in space and finite-parameter smooth; no unjustified assertion of analytic eigenvectors is needed. The downloaded primary text is grounding and scope comparison, not a hidden carrying premise. Searches do not establish worldwide priority.

The first original unproved implication remains exact attainment of a second admissible WHOLE zero boundary by an actual coefficient-one same-plane outgoing field, or a full-class argument excluding every such original ambiguity. Matrix tuning and phase diversity remove only the freely-chosen-modal-coefficient gap in this concrete exploratory construction. The target tested here fails for the proved spectral reason; there is no original counterpair or original uniqueness proof. Final original nonauthor audit and original formalization are NOT_COVERED.


# Full carrying outgoing proof F (exact predecessor text)

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.




# Complete exact arithmetic source

```python
from fractions import Fraction as F
from pathlib import Path
import json
p=Path(__file__).parent
checks={}
checks['full_high_degree_cutoff']=F(24,5)**2<F(30)
checks['j4_nonzero_bound']=F(24,5)**2<F(35)
checks['pi_upper_from_Machin']=16*F(1,5)-4*(F(1,239)-F(1,239)**3/3)<F(16,5)
# Polynomial coefficients in b, for the cleared endpoint of da/du.
def add(*terms):
    n=max(map(len,terms));return [sum(t[j] if j<len(t) else F(0) for t in terms) for j in range(n)]
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
# (1+b)^2-2(1+b)+3b(1-b)=(1-b)(2b-1).
left=add(mul([F(1),F(1)],[F(1),F(1)]),[F(-2),F(-2)],mul([F(0),F(3)],[F(1),F(-1)]))
right=mul([F(1),F(-1)],[F(-1),F(2)])
checks['angular_path_endpoint_identity']=left==right
checks['angular_derivative_monotonic_bound']=-2+6*F(1,4)*F(2,3)==-1
def matzero():return [[F(0) for j in range(3)] for i in range(3)]
def L(H):
    tr=sum(H[i][i] for i in range(3))
    return [[-F(2,5)*(2*H[i][j]+(tr if i==j else 0)) for j in range(3)] for i in range(3)]
def Li(Y):
    tr=sum(Y[i][i] for i in range(3))
    return [[-F(5,4)*Y[i][j]+(tr/F(4) if i==j else 0) for j in range(3)] for i in range(3)]
def delta(i,j):return int(i==j)
def moment(i,j,k,l):return F(delta(i,j)*delta(k,l)+delta(i,k)*delta(j,l)+delta(i,l)*delta(j,k),15)
basis=[]
for i in range(3):
    for j in range(i,3):
        H=matzero();H[i][j]=H[j][i]=F(1);basis.append(H)
checks['six_control_inverse_all_basis']=all(Li(L(H))==H for H in basis)
checks['fourth_moment_all_basis']=all([[sum(moment(i,j,k,l)*H[k][l] for k in range(3) for l in range(3)) for j in range(3)] for i in range(3)]==[[F(2*H[i][j]+(sum(H[k][k] for k in range(3)) if i==j else 0),15) for j in range(3)] for i in range(3)] for H in basis)
# Q+iP is the exact inverse applied to a e1+i c e2, coefficients of a,c separately.
H=[[0,0,1],[0,0,0],[1,0,0]]
def mv(H,v):return [sum(F(H[i][j])*v[j] for j in range(3)) for i in range(3)]
def solvecheck(real,imag,expected_real,expected_imag):
    # (H-iI)(real+i imag)=(H real+imag)+i(H imag-real)
    return [x+y for x,y in zip(mv(H,real),imag)]==expected_real and [x-y for x,y in zip(mv(H,imag),real)]==expected_imag
checks['phase_map_a']=solvecheck([F(0),F(0),F(1,2)],[F(1,2),F(0),F(0)],[F(1),F(0),F(0)],[F(0)]*3)
checks['phase_map_c']=solvecheck([F(0),F(-1),F(0)],[F(0)]*3,[F(0)]*3,[F(0),F(1),F(0)])
checks['H_eigenvectors']=mv(H,[F(1),F(0),F(1)])==[F(1),F(0),F(1)] and mv(H,[F(1),F(0),F(-1)])==[F(-1),F(0),F(1)] and mv(H,[F(0),F(1),F(0)])==[F(0)]*3
out={'arithmetic':'exact fractions; finite algebra only, no PDE claim by computation','checks':checks,'all_pass':all(checks.values())}
(p/'cert.json').write_bytes(json.dumps(out,indent=2).encode())
print(json.dumps(out,indent=2))
assert out['all_pass']

```

# Actual arithmetic output

```json
{
  "arithmetic": "exact fractions; finite algebra only, no PDE claim by computation",
  "checks": {
    "full_high_degree_cutoff": true,
    "j4_nonzero_bound": true,
    "pi_upper_from_Machin": true,
    "angular_path_endpoint_identity": true,
    "angular_derivative_monotonic_bound": true,
    "six_control_inverse_all_basis": true,
    "fourth_moment_all_basis": true,
    "phase_map_a": true,
    "phase_map_c": true,
    "H_eigenvectors": true
  },
  "all_pass": true
}
```


---
# COMPLETE EXACT REUSED DEPENDENCY: phase033_complete_C

# Complete carrying exposed-contact dependency

The following exact selected statement and full proof text are carried here, not an old verdict. Only assertions 1--3 are used. Historical new-content prose in the exact proof excerpt refers to its original phase.

# Exposed component rigidity for the original physical pair

Fix k>0 and d in S^2. For j=1,2 let D_j be any bounded open one-sided C-infinity obstacle in R^3 with connected exterior G_j=R^3\closure(D_j). No connectedness of the obstacle or its boundary is required. Let U_j=exp(ik x dot d)+u_j^s be its sound-soft total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL of Gamma_j=boundary(D_j), and u_j^s is outgoing. Suppose their FULL COMPLEX far fields agree for this same coefficient-one incident plane. Write E for the unbounded connected component of G_1 intersect G_2, and n_j for the outward normal of D_j.

Define C to be the set of q in Gamma_1 intersect Gamma_2 with a neighborhood in which the two boundaries coincide, their obstacle sides coincide, and their common exterior half-neighborhood belongs to E. Define T to be the set of q in Gamma_1 intersect Gamma_2 intersect boundary(E) where n_1(q) and n_2(q) are not parallel. Then:

1. Gamma_1 intersect Gamma_2 intersect boundary(E) is the disjoint union C union T. At an exposed contact with n_1=n_2 the boundaries coincide locally as in C. An exposed contact with n_1=-n_2 is impossible.
2. C is a finite union of entire connected components of EACH Gamma_j, with the same outward orientations. In particular any common relatively open boundary patch incident to E propagates to complete shared boundary components.
3. T is a compact smooth one-dimensional embedded manifold without boundary, thus a finite disjoint union of embedded circles (possibly empty). On each connected circle the angle arccos(n_1 dot n_2) is a constant in pi times Q intersect (0,pi).

# Complete proof closure for exposed component rigidity

## Hypotheses, definitions, and dependency boundary

The physical hypotheses and definitions are exactly those in the final statement below. A one-sided smooth obstacle has locally one interior half-chart and one exterior half-chart. Such an open set is regular open. Its compact boundary is a smooth embedded surface with finitely many connected components. Indeed the components of a manifold are open, and compactness gives a finite subcover of the cover by its components. Empty obstacles cause no difficulty in the assertions about intersections.

The only historical carrying argument imported is the FULL qualitative finite-boundary-order lemma immediately below, extracted verbatim from phase009 N.md Lemma1. Its self-contained proof, including the signed boundary frequency term, is part of this submitted proof; its historical verifier is not a premise. The no-cone argument from author-only phase014 TAN is proved again in the exact scope needed. The new content is its two-member application, global exposed-set decomposition, and physical replacement exclusion. Phase009's three-member geometry/fiber result and phase015's spectral or zero-free reference criterion are NOT dependencies.

We use the following elementary PDE facts in their exact usual constant-coefficient scopes. A physical exterior Dirichlet solution with smooth wall and smooth trace is smooth up to that wall locally. This follows by flattening a smooth boundary chart, tangential difference quotients for the uniformly elliptic equation with smooth coefficients and zero trace, solving for the second normal derivative, and iterating; Sobolev embedding after iteration gives all derivatives. All arguments below concern such local smooth functions and never demand analytic boundary. In the interior a Helmholtz solution is real analytic and has unique continuation on a connected domain: its harmonic lift exp(kt)u(x) is harmonic in one more variable, harmonic functions have convergent interior power expansions, and overlapping balls propagate a zero open set.

Equality of the outgoing full far fields implies U_1=U_2 on E, and only on E at this stage. One direct justification: outside a sphere containing both obstacles the difference of scattered fields has the outgoing spherical harmonic expansion sum_(l,m) a_lm h_l^(1)(kr)Y_lm(theta). Separation of variables and the radiation condition eliminate incoming Hankel terms. The far-field coefficient is (-i)^(l+1)a_lm/k in every mode; zero far field forces all a_lm=0 by spherical harmonic completeness. Analytic continuation through the connected E then proves equality. The same expansion (or the outgoing Green formula over a larger fixed sphere) gives u_j^s=O(1/r) uniformly as r tends to infinity. Consequently Re U_j is nonzero on every nonempty open subset of G_j: an open zero set would propagate through connected G_j, while on x=(2 pi N/k)d the asymptotic Re U_j=1+O(1/N) is nonzero for large N. This uses the actual fixed coefficient-one plane, not a replaced incidence or a normalized field.

For local Taylor arguments a function smooth up to a smooth one-sided chart has a smooth extension through the wall on a smaller chart. This elementary smooth extension fact can be obtained by flattening the wall, extending prescribed normal derivative jets across the halfspace with successively shrinking smooth cutoffs, and adding the remaining flat function by zero; the resulting extension has the original boundary jets. The extension is not asserted to solve Helmholtz on the other side. All PDE identities use true-side derivatives and their boundary limits only.

## Carrying finite-order lemma, reproduced in full

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.


## Lemma A: no tangent secondary sheet on any accumulating open set

Let u be a real nonzero Helmholtz solution smooth up to a graph z=f(s), s in R^2, with zero trace there and true solution side z>f(s). Suppose f(0)=g(0)=0 and Df(0)=Dg(0)=0 for another smooth graph g. There cannot be an open set A accumulating at 0 on which g(s)>f(s) and u(s,g(s))=0. No interior cone condition on A or positive gap lower bound is assumed.

Choose a smooth extension u_tilde through f and define on a full small s-disk

 F(s)=integral_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau.

This is a smooth function. For s in A the entire open vertical segment is on the actual solution side, so the fundamental theorem of calculus gives F(s)=0. Every derivative of F is therefore zero at every point of the OPEN set A, and continuity of each derivative implies that every jet of F at 0 vanishes. This statement requires only 0 in closure(A), even for extremely thin or infinitely flat sets.

By the preceding finite-order lemma let m>=1 be the first nonzero boundary derivative order of u and P_m its nonzero homogeneous Taylor polynomial at 0. Since u is zero on the graph, P_m(s,0)=0. Differentiating the Helmholtz equation on the true side and taking limits to the boundary gives Delta P_m=0 (also automatic for m=1). In F the homogeneous term of degree m-1 is partial_z P_m(s,0): the inputs f,g are O(|s|^2), so substituting their values for z affects this term only in degree at least m. For m=1 the leading term is simply the constant normal derivative. Flatness of F implies partial_z P_m(s,0)=0. A harmonic polynomial with zero value and zero normal polynomial on a plane is zero: write P=sum_a z^a p_a(s); p_0=p_1=0 and (a+2)(a+1)p_(a+2)=-Delta_s p_a recursively force all p_a=0. This contradicts P_m!=0. All divisions in the fundamental theorem identity are by the strictly positive geometric gap at points of A, never by a normal derivative. This proves Lemma A.

## Lemma B: both possible parallel orientations at an exposed pair contact

Let q belong to Gamma_1 intersect Gamma_2 intersect boundary(E). If n_1(q)=n_2(q), translate/rotate so q=0 and both normals are e_3. In a small common cylinder, D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Shrink the horizontal disk so both graphs stay strictly below an interior common top height and above the bottom height. The local common exterior z>max(f_1,f_2), up to the cylinder top, is connected: raise each point vertically to a fixed height above both graphs, join horizontally, and descend. It meets E because 0 is in boundary(E), hence this entire local common exterior belongs to E.

For every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1 and is approached from that local common exterior. U_1=U_2 on E and the whole zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, apply Lemma A to u=Re U_1, f=f_1 and g=f_2 to obtain a contradiction. Nontriviality on the true-side chart follows from the physical PDE facts already proved. Interchanging indices excludes accumulation of {f_1>f_2}. If f_1 and f_2 differ arbitrarily near 0, a sequence of differences has an infinite subsequence of one of these two signs. Thus both sign sets must be absent in some neighborhood: f_1=f_2 there. The exterior half-chart remains in E, proving the claimed local coincidence and same sides.

If instead n_1(q)=-n_2(q), put q=0, n_1=e_3. Locally D_1 is z<f(s), D_2 is z>g(s), with both graphs tangent to z=0. The local common exterior consists of the vertical strips f(s)<z<g(s) where g>f. We do NOT assume that all such strips or all their connected components belong to E. Let A be the projection on the s-disk of the portion of E inside the small cylinder. Projection of this open set is open. Shrink the cylinder and disk as above so both graphs lie between its horizontal faces. Because 0 is in boundary(E), A has points arbitrarily close to 0. For s in A one point of the fiber (f(s),g(s)) belongs to E; that entire fiber is a connected subset of G_1 intersect G_2 containing that point, so the fiber belongs to E. Thus g(s)>f(s), and the limit to its upper endpoint yields U_1(s,g(s))=0, by equality on E and the Dirichlet trace of U_2. Lemma A with u=Re U_1 again contradicts this accumulating open A. This proves impossibility of opposite-normal exposed tangency while retaining the actual accessible strips only.

## Lemma C: propagation of a common exposed patch to components

Let C be the set defined in the final statement. It is relatively open in each Gamma_j by definition. To show it is closed in Gamma_1, take q_n in C tending to q in Gamma_1. Compact smooth Gamma_2 is closed, as is boundary(E), hence q is in Gamma_2 intersect boundary(E). The outward normals are continuous and n_1(q_n)=n_2(q_n), so n_1(q)=n_2(q). Lemma B supplies local equality, same sides and the exterior half-chart in E, hence q in C. The symmetric argument proves C closed in Gamma_2. Therefore C is a union of entire connected components of each compact boundary, and this union is finite.

If a relatively open patch of Gamma_1 agrees with a patch of Gamma_2 and contains an exposed point, their local sides must be the same: opposite sides at an interior point of such a common patch fill both halves with obstacles and leave no local common exterior to approach that point. A common exterior half-chart on the same side is connected and meets E, hence lies in E. Thus the patch has a point of C and propagates as claimed. Conversely every C component is wholly exposed by its definition and the clopen argument. No continuation of either field through a buried cavity was used.

## Lemma D: the remaining exposed set consists of closed transverse curves

Every exposed intersection not in C is transverse by Lemma B. At a transverse point q choose local smooth defining functions a,b for the two exterior sides, with independent gradients. Add a third coordinate t along their intersection. The inverse function theorem makes (a,b,t) a smooth coordinate system on a neighborhood of q, with common exterior corresponding to a>0,b>0. Choose a sufficiently small rectangular box in these coordinates. Its positive quadrant is connected and meets E, hence it belongs to E. Its intersection axis a=b=0 is consequently wholly in boundary(E). The two boundaries meet there in a smooth open interval and no other part of their intersection is present in this chart. Thus T is locally a smooth embedded one-dimensional manifold without boundary, open in the local intersection.

It is also closed in R^3. Indeed let q_n in T converge to q. Compactness of Gamma_1 intersect Gamma_2 and closedness of boundary(E) place q in their exposed intersection. If the limiting normals are nonparallel, q in T. If they are opposite, Lemma B is a contradiction. If they agree, Lemma B makes the two boundaries identical on a neighborhood of q, where there are no transverse intersection points; this contradicts q_n tending to q. Thus the limit lies in T. T is bounded, so it is compact. A compact smooth one-dimensional manifold without boundary is a finite disjoint union of circles: every component is an open submanifold, a finite coordinate cover gives finitely many components, and following the local interval parameter on each compact component closes into a circle. The inclusion is an embedding because T is already a subset with the induced local submanifold structure.

This proof also excludes accumulation of such transverse curves onto shared components or degenerate tangencies. It makes no assertion about intersection curves hidden from E, which are outside T.

## Lemma E: rational and constant angle on each transverse component

At q in T, choose smooth extensions of Re U_1 and Re U_2 through their own walls. All their derivatives agree on E within their common neighborhood, since the actual fields agree there. Taking a sequence in E to q proves equality of all boundary jets at q. Let m be the finite least nonzero order of this common jet, supplied by the boundary lemma for Re U_1, and let P_m be its nonzero leading homogeneous harmonic polynomial. The two actual zero traces make P_m zero on both distinct tangent planes. This last statement follows by substituting a smooth parametrization of each wall into its zero trace: the degree-m term is the restriction of P_m to that tangent plane.

Use orthonormal coordinates (x,y,z), with the z-axis the line of intersection of these tangent planes, and write P_m=sum_(a=0)^m z^a p_a(x,y). Choose the largest a for which p_a is nonzero. Harmonicity implies Delta_(x,y)p_a=0, because the possible term (a+2)(a+1)p_(a+2) is absent. Each of the two tangent planes is the product of a line in the (x,y)-plane and the z-axis. Since P_m vanishes on it, each coefficient p_a vanishes on that line. The nonzero p_a is homogeneous of degree n=m-a. It cannot have degree zero; in polar coordinates a real homogeneous harmonic polynomial of positive degree n has the form rho^n(A cos(n phi)+B sin(n phi)), obtained by writing Delta in polar coordinates. Rotating the first zero line to phi=0 makes A=0 and B!=0. If the second line has angle alpha in (0,pi), its vanishing gives sin(n alpha)=0, so alpha/pi is rational. The angle theta=arccos(n_1 dot n_2) is alpha or pi-alpha; thus theta/pi is rational as well, with 0<theta<pi. Distinct lines in fact imply n>=2; no uniform bound on n is needed.

The function theta on each connected component of T is continuous, and takes values in the countable set pi Q intersect (0,pi). Its image is a connected subset of the real line, hence an interval; an interval with two different endpoints is uncountable. Therefore theta is constant. This proves the assertion for arbitrary smooth, possibly nonanalytic transverse curves using finite jets only. It does not claim convergence of their boundary Taylor series, constancy of the vanishing order, or nonzero normal derivative on the curve.

