# Complete new proof: planar derivative, exact grading, support and physical relocation

The exact complete old spectral/outgoing/matching proof is appended, explicitly labeled as dependency text. Its G_A is the inner-obstacle-only kernel in its operator-cost section; the complete matching appendix uses G_D with D=A union C. The new proof never substitutes one for the other. All subsequent fields are either actual original-unit-plane responses or explicitly constructed homogeneous continuations. Only scattered fields, not total fields, are outgoing.

## 1. Exact reused spectral setting and the parity it really supplies

The complete proof in AppendixI establishes isolation of the first radial l=1 triplet in1<r<2, using the full radial min-max bounds, not finite truncation. In particular lambda_* lies strictly between pi²+1/2 and pi²+2; its only angular resonance is l=1. The radial graph and pulled-back energy/mass forms are analytic in epsilon and commute with D4. The standard xy summand has rank2, is complex irreducible, and the first variation splits it from the z summand. Thus at sufficiently small positive epsilon its complete eigenspace has dimension2. Every assertion below uses that complete eigenspace.

Horizontal reflection sigma also commutes with the operator and the Riesz projection, and is identity on the base xy summand. Restricting the projection to that summand remains an equivariant isomorphism for small epsilon. Therefore sigma is identity on the COMPLETE continued doublet. This is the previously established parity argument, supplied here to identify its exact use, not newly counted.

Scaling x=L_epsilon y with L_epsilon=sqrt(lambda_xy)/k puts the eigenvalue at original k². The physical incident coefficient stays one: p(x)=exp(ik x·d) becomes exp(i sqrt(lambda_xy)y3). Outgoing e^(i sqrt(lambda_xy)|y|)f(yhat)/|y| becomes e^(ik|x|)L_epsilon f(xhat)/|x|. A fixed rotation aligns axis3 with the original d and composes far-field arguments only. Thus geometry, radiation and equality of full data are preserved, without replacing the originally fixed k,d.

If T=0, the restriction of the actual u to Omega is a member of E: it is homogeneous and zero on BOTH whole walls. It cannot be zero by interior unique continuation in its connected actual exterior and the nonzero incoming plane. The old full matching argument supplied in AppendixI gives T=0 iff J=0 iff complete data equality. We use no small-residual replacement of this exact interface.

## 2. Planar analytic continuation on the actual fluid only

Let Pi={x3=0}. Because B is a positive radial graph outside the centered A sphere and C is separated from B, Omega intersect Pi is a connected open annular set. Under T=0, the evenness just proved implies

                    partial_3 u=0 on Omega intersect Pi.        (2.1)

At every point in the actual fluid, u is real analytic. One direct interior justification is the harmonic lift exp(kt)u(x), which is harmonic in four real variables because (Delta+k²)u=0. Its convergent harmonic Taylor expansion on interior balls, and restriction to t=0, gives real analyticity; the argument applies to both real and imaginary parts. Therefore f(x1,x2)=partial_3u(x1,x2,0) is real analytic on Y=Pi minus (cl A union cl C). It is NOT asserted to solve the planar Helmholtz equation. The real analytic identity theorem along a chain of planar balls continues (2.1) over the connected component Y0 containing the shell section.

If Y0 is unbounded, it contains a point outside a disk enclosing the compact obstacles. The entire exterior of that disk in Pi is connected and contained in Y, so it belongs to the same component. The actual outgoing scattered field s has the full Green representation on one fixed enclosing sphere, with both its value and normal derivative. For example, with the usual sphere normal and Phi_k=e^(ik|x-y|)/(4pi|x-y|), the representation is a signed sum of the single-layer term Phi_k partial_nu s and the double-layer term partial_nu_y Phi_k s; the consistent signs do not affect the following bound. Differentiating in the fixed Cartesian direction d is legitimate away from this sphere. Both differentiated kernels are O(1/|x|), uniformly in the sphere variable and direction at infinity. Their finite smooth boundary norms hence give partial_d s=O(1/|x|). The appended exterior foundation justifies the radiation representation and trace regularity. No normal source is omitted.

On Pi the SAME unit plane has partial_d p=ik. Consequently

                    partial_d u=ik+O(1/|x|),                   (2.2)

contradicting the continued zero because k>0. This proves the actual planar-access statement.

For finite pairwise closed-separated balls C, its nonempty intersections with Pi are finitely many pairwise separated closed disks or points. They and the central closed A disk are separated; C is separated from B. The complement of this finite collection is path connected. To see this directly for any two exterior points, enlarge each disk slightly, and each point to a small disk, retaining pairwise disjointness and avoiding those points. A polygonal path joining the points meets only finitely many enlarged disks. Replace each part inside one enlarged disk by an arc of its boundary. These arcs avoid all actual removed disks and all other enlarged disks. A small perturbation handles a tangency to an enlarged disk if needed. This yields a fluid path. Equivalently join to a point beyond a common enclosing disk and continue to infinity. Thus Y0 is unbounded and T!=0 for every such finite configuration. No estimate on radius, distance, number, mass or interaction norm entered. The result neither describes the closure of an infinite packing nor supplies a lower bound along varying finite configurations.

## 3. Holomorphic actual inner Cauchy data through the degeneracy

Work temporarily in the dimensionless base annulus Omega0={1<r<2}. Choose a C∞ radial cutoff chi equal0 on a fixed inner collar and1 on an outer collar. The map

 Psi_epsilon(r,n)=(r+chi(r)[epsilon P2(n3)+epsilon² H4(n)],n)    (3.1)

is a real diffeomorphism for sufficiently small real epsilon, with derivatives and determinant given by polynomials and convergent inverse series in a small COMPLEX parameter disk. Pull back the Dirichlet problem and conjugate its positive volume density by the holomorphic square root near1. The energy/mass or equivalent conjugated forms depend holomorphically as bounded maps H1_0 to H^-1. A fixed positive shift at epsilon=0 is invertible. On a small complex disk its inverse follows from the norm-convergent Neumann series of the form perturbation. Composing with the compact L² embeddings gives a holomorphic compact shifted inverse K_epsilon on the fixed L² space, mapping into H1_0, as in the full spectral proof.

The contour for the unperturbed triplet stays in its resolvent by the same small-operator inverse argument. Let P_epsilon be the full rank3 Riesz projection, holomorphic even at epsilon=0. Let Pi_xy be the fixed finite-group standard-isotypic projection. The product P_epsilon Pi_xy is a holomorphic projection of rank2 on that small disk: both operators commute, and its restriction at0 is precisely the xy space. Its close restrictions give isomorphisms, not purported mutual inverses. This construction does NOT divide by lambda_xy-lambda_z, which vanishes at0.

The group action on its rank2 range is equivalent to the complex standard irreducible D4 representation. K_epsilon commutes with that action and so is scalar there. Its scalar kappa(epsilon) is holomorphic (use the trace in the analytic frame), is nonzero near0, and lambda(epsilon)=kappa(epsilon)^(-1) minus the fixed shift is holomorphic. For real epsilon it is the actual lambda_xy. Define the analytic frame by applying this projection to the two fixed base real modes and undoing the density conjugation. It is real for real epsilon, spans the complete xy branch, and is holomorphic in H1. No complex physical obstacle is asserted; complex epsilon is only a parameter for estimates on the fixed domain.

We spell out the needed regularity upgrade. On the fixed inner collar Psi is identity and its density factor1. The frame satisfies (-Delta-lambda(epsilon))e_i=0, with zero trace at r=1. On a smaller such collar, uniform boundary elliptic estimates give an H² bound by its H1 norm and the equation, uniformly on each closed smaller parameter disk. They follow by flattening the fixed sphere, using tangential difference quotients, and using the equation for the second normal derivative; the constant is fixed because lambda stays in a compact set. The same argument, with commutators of fixed smooth coefficients, gives every fixed H^m bound. The weak holomorphy already known in H1 and these local bounds imply strong holomorphy in H² on a still smaller collar: Cauchy integrals agree in H1, are bounded in H², and their weak H² identities follow by density; local boundedness plus weak holomorphy gives Banach-valued holomorphy. Equivalently apply the fixed boundary estimate to Cauchy difference quotients. Taking the bounded H²-to-H^(1/2) normal trace therefore makes

           g_i(epsilon)=partial_r e_i(epsilon,1,.)           (3.2)

holomorphic with values in L²(S²). At any fixed finite higher order the same bootstrap on the pulled-back smooth elliptic problem gives smooth material parameter derivatives up to BOTH boundaries. Complex strong ellipticity is retained on the small disk; finite commutator estimates and the H1 bound give the required local bounds. We only need a COMMON disk for the L² data in(3.2); finite smooth jets at0 require no uniform bound over all derivative orders.

Choose rho>0 with its closed disk strictly inside these holomorphy disks, and let C be the maximum L² norm of both g_i on |epsilon|=rho. The vector-valued Cauchy formula yields the genuine expansion and bound

           g_i(epsilon)=sum_n epsilon^n g_(i,n),
           ||g_(i,n)||<=C rho^(-n).                         (3.3)

The disk and C depend only on the dimensionless fixed graph construction and spectral contour, not C or original k,d.

## 4. All-order angular grading from finite shape jets

Let e_n be the factorial-normalized Eulerian coefficient of either analytic frame at0. It is a smooth function on the CLOSED base annulus, defined as follows without supposing spatial extension of the moving eigenfield: take the finite material derivatives through order n, and compose their finite jets with the formal inverse of(3.1). Finite chain rules define a unique smooth coefficient at each order. On any strictly interior compact set these agree with the ordinary derivatives of the actual physical family for sufficiently small real epsilon. Hence differentiation of its equation gives, throughout the open base annulus and by smooth boundary limits,

 (-Delta-lambda_*)e_n=sum_(j=1..n)lambda_j e_(n-j),
 e_n(1)=0.                                                 (4.1)

At the outer boundary the material trace is exactly zero. Its finite chain rule is the coefficient identity obtained from

 sum_j epsilon^j sum_q h(epsilon,n)^q/q! partial_r^q e_j(2,n)=0,
 h=epsilon P2+epsilon² H4,

where ONLY terms of total parameter order at most n are used. Thus

 e_n(2)=-sum_[j<n; a,b>=0; a+2b=n-j]
                P2^a H4^b/(a!b!) partial_r^(a+b)e_j(2).      (4.2)

There is no assumption of a convergent spatial Taylor series across the moving outer wall. Formula(4.2) is an identity of finite smooth jets, valid for every finite n separately.

At order0 the frame is the radial l=1 x,y pair. Suppose all earlier e_j have angular degree at most2j+1 at every r. The restrictions of P2 and H4 are spherical polynomials of degree2 and4. Products of spherical polynomial restrictions of degrees a,b have degree at most a+b: multiply their ambient polynomial representatives and use the finite harmonic decomposition of a polynomial. Radial differentiation does not change degree. Therefore each outer term in(4.2) has degree at most

              2a+4b+(2j+1)=2n+1.                          (4.3)

The right side of(4.1) has degree at most2n-1. For each l>2n+1 every radial harmonic coefficient consequently solves the homogeneous unperturbed radial equation with zero Dirichlet values at1,2. The COMPLETE annular spectrum from AppendixI says lambda_* occurs only for l=1; hence those high coefficients are zero. No unknown high-mode homogeneous term is possible. Resonant gauge freedom at each order is only degree1 and does not violate the bound. Induction proves degree(e_n)<=2n+1. Since(3.1) is identity on the inner collar, its actual Taylor normal coefficient is partial_r e_n(1), so

                  degree(g_(i,n))<=2n+1.                    (4.4)

This is the new grading of the exact parameter coefficients. It is not a finite-mode replacement of the physical eigenfield.

## 5. Construct the full continuation and all derivative bounds

Let f_l be the radial IVP in S. It has no spectral denominator. With t=log r, a=l+1/2 and f_l=e^(-t/2)v_l, its equation is

 v_l''-a²v_l+lambda e^(2t)v_l=0,
 v_l(0)=0, v_l'(0)=1.

Duhamel on0<=t<=log R gives

 v_l(t)=sinh(at)/a - (lambda/a)int_0^t sinh(a(t-s))e^(2s)v_l(s)ds.

Set Y(t)=e^(-at)|v_l(t)|. Since e^(-at)sinh(at)<=1/2,

 Y(t)<=1/(2a)+|lambda|/(2a)int_0^t e^(2s)Y(s)ds.

Gronwall proves

 |f_l(r,lambda)|<=r^l/(2a) exp(|lambda|(R²-1)/(4a)).         (5.1)

This includes l=0. The differentiated Duhamel formula gives |v_l'|<=C_R e^(at), with C_R uniform in l and lambda in its compact parameter image: its integral is bounded by |lambda|int e^(2s)Y(s)ds. Returning to r gives |partial_r f_l|<=C_R r^l. The ODE and its successive r derivatives then give for every fixed j

 |partial_r^j f_l(r,lambda)|<=C_(R,j)(1+l)^(2j) R^l,
                          1<=r<=R,                       (5.2)

by induction; coefficients r^-1,r^-2 and their derivatives are bounded there, and the only angular coefficient is l(l+1). The exponent2j is a harmless overestimate. Constants may depend badly on R but contain no extra exponential factor in l.

Write g_l for the entire degree-l projection in L². From(3.3),(4.4), Tonelli and Cauchy-Schwarz over the at most2n+2 nonempty degrees yield, for every fixed s>=0 and R>=1,

 sum_l(1+l)^s R^l ||g_l(epsilon)||
 <=sum_n |epsilon|^n sum_(l<=2n+1)(1+l)^s R^l ||(g_n)_l||
 <=C_s R sum_n(1+n)^(s+1)(|epsilon|R²/rho)^n.              (5.3)

This is finite if |epsilon|R²<rho. On a degree-l spherical harmonic block, each fixed C^m norm is bounded by a polynomial in l times its L² norm, by the spherical Sobolev estimate (or the differentiated addition formula). Combining this with(5.1)-(5.3) proves uniform convergence of the full radial series and every fixed spatial derivative on1<=r<=R. Cartesian derivatives are controlled by radial/angular derivatives since r>=1. Thus termwise Helmholtz is legitimate and the sum has exact zero inner value and radial derivative g_i.

In a full inner spherical collar the original eigenfield has its usual complete harmonic expansion. Each coefficient solves the same radial IVP with those Cauchy data, so it equals g_(lm)f_l there. The convergent constructed series is therefore the ORIGINAL eigenfield in that collar. Interior unique continuation identifies it on the connected original shell (which is within r<R after choosing R>3). This is a constructed homogeneous extension, not equality assumed inside any obstacle.

Decrease epsilon0 so0<epsilon<epsilon0 implies the old spectral hypotheses and R_epsilon=sqrt(rho/(2epsilon))>3, and the outer graph is inside3. Then epsilon R_epsilon²=rho/2 and all preceding estimates apply on every compact interval up to that radius. The constants are dimensionless; scaling gives physical radius L_epsilon R_epsilon. No estimate is asserted uniformly for arbitrary noisy inner data, and none exchanges a finite radius with an infinite one at fixed nonzero epsilon.

## 6. Apply the actual continuation to EVERY common shape in its support

Suppose T=0 and cl C is strictly contained in the physical ball of radius L R_epsilon. The actual shell field is a complex linear combination e of the complete two-dimensional frame. The preceding proof constructs the corresponding W as a smooth homogeneous k-Helmholtz field on1<|x|/L<R_epsilon, zero on A, before C is considered. Let s be a radius strictly between the maximum support of cl B union cl C and L R_epsilon. Choose a thin complete collar of S_s still below that continuation radius and outside all solids.

The actual fluid G_(A union C) intersect B_s is connected. Indeed every point therein can be joined to infinity within the connected open exterior. The path up to its first crossing of a radius in the obstacle-free collar stays in the truncated fluid. Every such point therefore joins that same complete collar, which is connected. Slightly decreasing the chosen crossing radius below s proves the asserted connectedness. This argument uses the compact support of ALL components; it does not presume C itself simply connected or discard a common component.

Both W and the actual u solve Helmholtz in this connected truncated fluid and agree on Omega. Unique continuation makes them agree there and on the full collar. Define a new field to equal W inside S_s and actual u outside S_s. They agree on a neighborhood, including all derivatives, so the result is smooth and homogeneous on the ENTIRE exterior of A, including the previously occupied C. It is zero on A and has EXACTLY the old unit plane plus outgoing scattered part outside S_s. No auxiliary incident field was introduced.

This is not zero extension or moment-based deletion of a source. On every C wall W agrees with the actual fluid-side value and normal trace by limits from that side. Its constructed interior continuation has those same traces, so there is no artificial jump. On the artificial splice sphere both value and normal terms match. The original signed normal layers of the zero extension of u were never asserted to vanish; a DIFFERENT, genuinely homogeneous extension was explicitly constructed instead.

Exterior uniqueness for fixed A now identifies the new field with the actual U_A. That field is D4-invariant because A and the original incident plane are invariant and its scattered part is outgoing. On Omega it equals e in the complete E, which has no invariant vector. Thus it is zero on Omega, impossible for its original unit plane by unique continuation. Contradiction. This proves C and the support cost(3). The same exact old matching interface gives J>0; M>0 follows for every actual u from its nonzero incoming wave and connected exterior. No quantitative relation for small T or small J is inferred from this exact argument.

## 7. Execute a finite off-plane escape, with the old mouth limits explicit

Let R=10L,w=L, eta=1/100 and b(n)=(3/4-n3)/2+eta n1+eta n1n2. Define C by ((r-R)/w)²<b(n). If b<=0, then n3>=3/4-3eta=18/25. On this geodesically convex north cap, Hess_S b is at least (9/25-3eta) times the spherical metric: Hess_S(-n3/2)=(n3/2)metric, Hess_S n1 has norm<=1, and Hess_S(n1n2) has norm<=2. It is strictly positive. A critical zero would imply b(north)>=0 by integrating on the cap geodesic to north, whereas b(north)=-1/8. Thus0 is a regular value. The nonempty negative set is convex in this cap and hence a disk; the positive angular base is connected.

The complete spatial level boundary is regular: when r!=R its radial derivative is nonzero; at r=R the angular gradient is nonzero. The radial support lies in R±w sqrt(7/8+3eta/2), thus strictly between8L and11L. The radial-fiber aperture path proof in AppendixI, including correct strict-rim handling, proves C and the A/C,B/C exteriors connected and all walls separated from B inside3L. These are finite smooth geometries, not a sealing limit.

On the equator b>=3/8-3eta/2>0. Its section is an entire annular band and the shell's planar component is bounded. The negative aperture is strictly above the plane, so the three-dimensional exterior still connects through it. No vertical reflection preserves C: equality of radial fibers implies equality of the analytic b functions; their degree-one part eta n1-n3/2 fixes the only possible vertical plane as the first/third plane, and the degree-two eta n1n2 term reverses there.

The lower-halfspace inner fluid is bounded, but its C rim is not orthogonal to Pi. At n3=0, partial_(n3)b=-1/2, so the level normal has vertical component1/(2r)!=0 on both radial C faces. The old phase061 mouth theorem also assumes nu dot d=0, unlike this nu=d plane. Neither its verdict nor an unsupported reflected-incidence extension is used.

This example really escapes the planar-access and vertical-reflection tests. Nevertheless for epsilon further small so R_epsilon>11, section6 excludes its actual T=0, and excludes EVERY other common shape in that support, without any rim/contact assumption. The separate off-plane author test records its additional variable-angle defect; that old contact application is not needed for the stronger support conclusion here. A trivial stabilizer was never a near-root or a substitute for the whole wall.

## 8. Exact two-background estimate for a remote fixed template

We now execute the simplest larger-support repair, not merely recommend it. Fix an actual smooth C_* with connected exterior, contained in a ball of radius a_* about0. Let C_p=p+R C_*, R in SO(3), and let |p| be sufficiently large. The outgoing Dirichlet solution operators E_A and E_(C_p) map WHOLE boundary H^(1/2) data to homogeneous outgoing fields on their true connected exteriors. They include all components and interactions internal to their own obstacle. Their existence/boundedness follows from the full exterior foundation supplied. Translation and rotation conjugate E_(C_p) to the fixed E_(C_*); no inverse bound is lost under those rigid motions.

The A radii L_epsilon remain in a compact interval near L0=sqrt(lambda_*)/k. Pulling back their complete variational problems to a fixed annulus and using the bounded inverse as in AppendixI gives uniform E_A bounds for0<=epsilon<=epsilon1. From Green representation on fixed-radius enclosing spheres, retaining both trace and normal terms, the cross-wall maps

 X=gamma_A E_(C_p),   Y=gamma_(C_p) E_A

satisfy ||X||,||Y||<=K/|p| between the respective pulled-back H^(1/2) spaces, uniformly in epsilon and R. To justify the target Sobolev estimate rather than just pointwise decay, differentiate the kernel in the bounded receiving coordinates a fixed number of times. All these derivatives stay O(1/|p|), and source traces are bounded in their H^(1/2),H^(-1/2) norms on the fixed enclosing sphere by the single-obstacle inverse. This gives a C^1 receiving bound and hence the required H^(1/2) norm. The same proof bounds E_(C_p) on the entire fixed collar of B by K/|p|.

Represent the actual total field on the common exterior as

                 u=p_d+E_A f+E_(C_p)g.

Impose the complete Dirichlet trace on BOTH walls:

                 f+Xg=-p_d|A,
                 g+Yf=-p_d|C_p.                           (8.1)

The original plane traces have uniformly bounded H^(1/2) norms under these pullbacks: translation supplies only the modulus-one phase exp(ik p·d), and rotations vary in a compact group. For |p| large, ||YX||<1/2, so substitution in(8.1) gives a genuine full inverse and uniform ||g||. Then ||f+p_d|A||=||Xg||<=K/|p|. The reconstructed field solves all original walls and radiation, and exterior uniqueness identifies it with the ACTUAL A/C_p response; no prescribed active or complex physical load is being substituted for that response.

The A-only physical field is u_A=p_d+E_A(-p_d|A). On the complete B surface, E_A maps its boundary data boundedly into L² because B stays a positive distance away; that bound is uniform for small epsilon. Along with the preceding direct C_p-to-B estimate this proves

                    ||T(epsilon,C_p)-T(epsilon,empty)||<=K_*/|p|.   (8.2)

This includes all two-background feedback through(8.1). It is not the first term of a discarded interaction series.

There is a strictly positive uniform lower bound for the empty-C trace as epsilon tends0. Here one low angular coefficient is sufficient for a lower bound, and the complete field is not replaced by it. In dimensionless coordinates at epsilon=0, set kappa=sqrt(lambda_*). The coefficient of normalized Y00 in the actual unit-plane inner-ball total field is

 sqrt(4pi)[j0(kappa r)-j0(kappa)h0^(1)(kappa r)/h0^(1)(kappa)]
       =sqrt(4pi) exp(-i kappa) sin(kappa(r-1))/(kappa r).

At r=2 it is nonzero, because pi<kappa<sqrt(pi²+2)<2pi. The spherical functions here follow directly from sin z/z and -i exp(iz)/z; the coefficient-one plane projection is sqrt(4pi)j0. Thus the COMPLETE trace has positive L² norm. Smooth dependence of the actual ball response on its radius and of the target surface on epsilon supplies c>0 with ||T(epsilon,empty)||>=c for small epsilon. The exterior inverse and fixed target collar justify this continuity independently of the target resonance.

Choose R_* so(8.2) is at most c/2 for |p|>=R_*. These copies cannot have T=0. All remaining rigid copies have support within R_*+a_*, regardless of their closeness to B; no inverse bound for that near family is required. Since L_epsilon is bounded below and R_epsilon tends infinity, decrease epsilon_*(C_*,k) so R_*+a_*<L_epsilon R_epsilon. Section6 excludes ALL the remaining allowed copies. This proves D with its correct quantifier: for each fixed template there is a sufficiently small epsilon threshold; there is no threshold uniform over all changing templates.

## 9. Hostile countertest: analytic parameter dependence alone is insufficient

For clarity about the decisive grading, choose fixed a>0,k0>0,b=a+pi/k0 and u0(r)=sin(k0(r-a))/r. It is positive inside the annulus, zero on its two walls, with nonzero derivative at b. Its k0² eigenvalue is the simple ground eigenvalue: after v=r u, the l=0 first interval eigenvalue is k0² and every l>0 adds a strictly positive centrifugal potential. Place a fixed point p outside r=b and let h=Re G_(B_a)(k0;x,p), with the ACTUAL outgoing inner-ball Dirichlet kernel before taking its real part. h is real analytic on a neighborhood of the closed shell, zero on the inner sphere, and has the nonzero real singularity1/(4pi|x-p|) at p.

The real analytic implicit function theorem, uniformly on the compact outer sphere where u0'(b)!=0, gives a real analytic zero graph r=b_alpha(n) for u_alpha=u0+alpha h for small alpha. It stays outside A, bounds a smooth shell, and u_alpha is an actual real Dirichlet eigenfield there. Simplicity persists by the spectral gap/continuous pullback inverse; its eigenvalue remains exactly k0². For every nonzero alpha this branch nevertheless retains its pole at the FIXED p, so no continuation radius tending to infinity is possible.

Its first graph coefficient is -h(b,n)/u0'(b), and has infinitely many harmonic degrees. Otherwise, in every sufficiently high degree h would have zero trace on both shell spheres and solve the nonresonant l>0 radial equation, hence vanish. In the shell h would then be finite-angular, and the finite radial IVPs would extend it smoothly to all real r>a. Unique continuation in the connected punctured exterior would equate that extension to h up to p, contradicting its singularity. Therefore the first shape coefficient does NOT obey a finite degree-per-order bound. This test invalidates the broad inference from analytic parameters alone, but not the actual polynomial graph proof. It is an auxiliary real-field example, not an original-unit-plane counterpair or external physical source used in the main construction.

## 10. Contributions, dependencies and first remaining arrow

The weighted spherical continuation and bandwidth principles in phases020/021/026/034 are antecedents. The new exact input is(4.4) for THIS actual analytic moving-shell branch and the resulting constructed continuation radius and full-common-support exclusion. The source-filling uniqueness interface is old, but used only after the complete continuation was proved. The all-finite-ball obstruction is the actual planar derivative application, stronger than the previous restricted operator-budget test. The remote-template estimate is a full actual two-response calculation that prevents the simplest relocation repair; its Green/outgoing tools are classical, and no priority claim is made.

Targeted primary context was inspected in Panda-Hazra, arXiv1212.1565v1, SectionII and equations(1)-(18): their bounded perturbed spherical-domain setup and finite-order boundary expansions are classical antecedents. No convergence radius or original-plane matching theorem is imported from it. The full analytic spectral projection argument and needed regularity estimates are supplied above and in AppendixI, whose Suzuki-Tsuchiya context is already specified exactly. No external theorem is used outside its hypotheses.

A fixed positive epsilon still allows common shapes beyond the proved radius, with genuinely different size/shape/response. Nothing here constructs full matching there or excludes all such geometries. Neither finite nonattainment nor support growth determines infinite-packing limits or a uniform positive trace bound. The original full class is not reduced to this shell. First unproved physical arrow: complete actual matching with a common geometry changing beyond these support/template restrictions, or a different nonperturbative shell with its true full spectral interface. Original UNRESOLVED.
