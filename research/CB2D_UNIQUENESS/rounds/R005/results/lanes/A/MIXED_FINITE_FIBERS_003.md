# R005 A003: original-plane fiber nontriviality and local finite mixed correspondences

Evidence level: AUTHOR_RESEARCH. Same original source, same connected normalized S, same canonical R and actual angular measure. This is a different global continuation probe after A001/A002; it is not a proof of M or a nonauthor review.

## 1. Hypotheses and exact dependencies

Retain the original smooth Jordan material D, G=C minus cl(D), original fixed k>0 and p=exp(lambda z+eta w), lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha), actual q, and both original phases. In particular neither lambda nor eta is zero. Use the actual component C and its proper normalization S from R002 M_GLOBAL_LOG_LIFT_004. Properness here is of normalization over compact subsets of Omega=G x G*, not of either coordinate projection.

The exact complete source representation is R002 I/GLOBAL_PRODUCT_SOURCE_GROWTH_002, with the one-sided traces and interior identity from N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001. R004 LOCAL_SOURCE_CHART_003 supplies the reference-lift trace construction. These bodies were read completely. The new R005 main M_ATOMIC_COORDINATE_BALANCE_001 supplies a source majorant, rederived below in the needed boundary case. New B M004/M006 supply local boundedness of R at every finite mixed base; their relevant arguments are reconstructed in section 2, so the author status of those inputs is not silently promoted.

No entire continuation in w across Gamma* is asserted. A fixed boundary-z fiber is holomorphic only on the legal logarithmic cover of G*. Parameters at the z-source wall are one-sided smooth, not holomorphic across that wall.

## 2. Reconstruction of the finite mixed sheet input

The entire source pair H,H# satisfies H_zw=-(k^2/4)H and reflection. H is nonzero. The set Z={H=H#=0,H_z H_w=0} is locally discrete. Here is the needed proof, including repeated factors. If Z contained a curve chi=0, factor H=chi^m h at a generic smooth point, h nonzero. If m=1, H_z H_w=0 gives chi_z chi_w=0 on that curve. If m>=2, the coefficient of chi^(m-2) in the PDE gives m(m-1)h chi_z chi_w=0. Thus one characteristic derivative vanishes identically on the irreducible branch: it is a segment of a horizontal or vertical line. Entire continuation makes H and H# vanish on that full line. Reflection gives a perpendicular line on which H vanishes. At the intersection, the recurrence (p+1)(q+1)c_(p+1,q+1)=-(k^2/4)c_pq and the two zero axis traces make every Taylor coefficient zero, a contradiction. The finite local normalized branches of an analytic plane curve show that any accumulation of isolated points of Z would also yield such a curve. Thus Z is discrete.

Suppose bases of actual points of S tend to b=(b_z,b_w) in Gamma x G* while |R| tends to infinity. In a fixed local log L0 write n=(R-L0)/(2pi i). The complete reference phases u0,v0 and their first two one-sided derivatives are bounded. The exact equations u0-i n H/2=v0-i n H#/2=0 give H(b)=H#(b)=0. If H_w(b) is nonzero, a single C2 extension and the parameter implicit theorem applied to H+2i u0/n give graphs w=phi_n(z) over the same connected fluid half-chart; b_w is strictly inside G*, so no corner sign is needed. Their C1 limits are the regular H-zero graph. The other full phase vanishes on the open actual branch, hence everywhere on this connected graph. It lies on the same C, with the same integer n and normalization lift. Evaluating at one fixed interior z produces points in a common compact subset of Omega with unbounded R, contradicting normalization properness. Therefore a mixed high-sheet limit would belong to Z_w={H=H#=H_w=0}.

This remaining discrete exceptional set is removed without an angular genericity assumption. Around an alleged exceptional mixed base choose a small ball whose closure stays away from Gamma* and whose sphere avoids Z_w. An anchor of the same connected S can be chosen outside that ball. Follow a path to the anchor and take its first base exit. Until that exit the local integer n is constant. Compactness of the sphere gives a high-sheet limit that is either interior, excluded by properness, or a regular mixed point, excluded by the preceding paragraph. Hence R is locally bounded at every finite mixed base. The w-mixed statement is the coordinate exchange.

Consequently, on a sufficiently small mixed product chart, actual points of S occur on only finitely many integers relative to one fixed L0. No uniform bound as the other coordinate tends to infinity is obtained.

## 3. Every fixed finite-sheet source-boundary fiber is nonzero

Fix b in Gamma. For each a in Gamma the normalized exterior log l_a(z)=log((z-a)/(z-a0)) has a one-sided trace at z=b except at a=b, where its logarithmic singularity is integrable in the source integral. Write t_a=(b-a)(w-conj(a)). On the legal logarithmic cover of G*, the complete boundary trace is

u_b(w)=exp(lambda b+eta w)-integral E(t_a)q(a)ds
 + (1/(4pi))integral J(t_a)[R_b(w)+l_a(b)+l_a*(w)]q(a)ds.       (3.1)

The same formula with E^c, conjugate(q), and exp(-lambda b-eta w) defines v_b. All integrals converge locally uniformly in w together with their w derivatives. At a=b, t_a=0 causes no extra singularity: J and E are entire and the only remaining singular factor is the integrable l_a(b). Thus each is holomorphic on that legal cover. Formula (3.1) keeps the complete source; it is not a boundary continuation of a truncated arc potential.

For b in any compact portion of Gamma, the integral of |l_a(b)q(a)| is uniformly bounded. To see this, smooth compact Gamma has length(Gamma intersect B(b,r))<=Cr for small r; layer cake bounds the negative logarithm, while the positive logarithm and the normalized imaginary branch are uniformly bounded on a finite tubular cover. The same proof works for one-sided z near b. On a sufficiently large fixed ray in G*, l_a*(w)=O(1/|w|) uniformly in a. The exact positive series give |J(t)|<=exp(k sqrt(|t|)) and |E(t)|+|E^c(t)|<=C(1+|t|)exp(k sqrt(|t|)), including all harmonic-number coefficients, since H_j<=j+1.

Choose a path in G* from the starting fiber point to a sufficiently large point of the ray w=r exp(-i arg eta), then continue along that ray. This is a legal path because G* is connected and contains the complement of a large disk. The chosen finite initial sheet is continued; no sheet is selected to force a zero. Along the ray,

R_b(w)=log(b-a0)+log(w-conj(a0))+2pi i n_1,

with a fixed integer n_1 determined by that finite path. Thus the FULL source correction in (3.1) satisfies

|u_b(w)-exp(lambda b+eta w)|
 <= C_b(1+r)^N(1+log r+|n_1|)exp(C_b sqrt(r)).          (3.2)

The incident term has modulus exp(Re(lambda b)+|eta|r), so it cannot be canceled identically along this ray. Identity on any nonempty fiber disk would continue to the whole connected legal cover and contradict (3.2). Therefore u_b is not identically zero on any branch. For v_b choose the opposite ray, on which -eta w has positive real part. Both fiber nontrivialities are proved; the first alone is enough for the next section. The same assertion for fixed interior z follows from the identical estimate, with no boundary trace issue.

This proof is genuinely original-plane dependent. It does not use an auxiliary incidence, and the plane coefficient is exactly one. It establishes nontriviality for every finite branch, not a global finite zero count or a bound uniform over all sheets.

## 4. A finite local root multiset with one-sided parameters

Fix a finite mixed base (b,c), one of its finitely many actual local integers n, and a small w-disk D_c compactly contained in G*. Let u_n(z,w) be the full phase on that reference sheet. By section 3, choose the disk radius so that u_n(b,w) has no zero on its boundary and c is its only zero inside. Write its finite multiplicity as m. Shrink the one-sided z-neighborhood Q so that u_n remains nonzero on the contour for every z in the closure of Q. Uniform convergence and the argument principle give exactly m zeros in D_c, counted with multiplicity.

This conclusion requires no Weierstrass theorem across Gamma. For ell=1,...,m set

P_ell(z)=(1/(2pi i)) integral_(boundary D_c) w^ell (partial_w u_n/u_n)(z,w) dw.

These are the power sums of the m roots. They are holomorphic for z in Q and at least C2 up to the source arc, by the already established full source traces and contour separation. Newton identities construct the unique monic degree-m polynomial P(z,w) having that root multiset. Its coefficients have the same one-sided regularity. For each fixed z the quotient u_n/P is holomorphic and nonzero on D_c, with removable singularities at those finitely many roots. Holomorphic removability in the interior parameter region gives the usual local unit factor there; no two-sided analyticity at z=b has been asserted.

Thus the first-phase zero set is a finite proper correspondence over this particular fluid half-chart. This is a finite multiset statement. It does NOT give globally labelled holomorphic roots: w^2-z already prevents such labels around a parameter loop. At a multiple root the discriminant of the reduced factor can vanish; its interior zeros may accumulate at the smooth source boundary. Smooth one-sided coefficients do not make the wall analytic or give a finite global critical-value set.

## 5. Retaining the second phase and the SAME actual component

It is not legitimate simply to follow arbitrary roots of P. Start with an open piece of the actual mixed collar, whose existence from positive angular mixed mass was reconstructed in A001. Isolate its limiting fiber root by the preceding contour. Inside Q x D_c the zero set of u_n is finite over Q. Its irreducible components are finitely many: away from its discrete branch values, every component has a positive number of the at most m roots, and properness makes each component project onto the connected Q. The component containing the open collar piece has the second full phase v_n identically zero by the analytic identity theorem. Its determinant branch belongs to the SAME global C. Its normalization lift is consequently a piece of the original S, and the canonical R agrees with L0+2pi i n by its original equality on the collar and continuation.

This proves that a regular actual mixed collar cannot simply stop because a root of the first phase becomes multiple at a finite mixed base. There remains a finite local common-root correspondence over a full fluid half-chart; passage through a collision may change labels. This does not prove that a specified root has a unique smooth boundary parametrization through that collision. A decomposition of the first-phase polynomial into globally labelled roots is neither used nor available.

For completeness, the common-component polynomial can be kept continuous up to the source arc even when its roots collide there. Its degree d is fixed inside Q and its d roots stay in D_c. Near a fixed boundary parameter, every limit polynomial is a monic divisor of the limiting first-phase polynomial P(b,w), so only finitely many coefficient limits are possible. The cluster set of the bounded coefficient vector over connected shrinking half-neighborhoods is connected; therefore it is one of those finitely many points. This gives continuity, not a differentiable or analytic extension. It also shows why a boundary multiplicity cannot be treated as an infinite root fiber.

## 6. What maximal continuation has and has not paid

Starting from the actual collar, these charts allow continuation of its finite common-root correspondence whenever a limiting base is finite and mixed. The finite sheet input removes one additional obstruction: arbitrary deck escape while both coordinates stay in a compact mixed subset. A proof of M nevertheless cannot stop here.

The unresolved global alternatives include: the other coordinate approaches its source wall (a corner); it tends to infinity, with its actual integer possibly unbounded; or a continued mixed correspondence goes around the source wall and returns as a permutation of finitely many roots in a region where it stays compact. At corners the w-contour is no longer contained in G* and section 4 does not apply. At infinity the locally fixed sheet need not remain globally fixed, so (3.2) cannot be applied with an artificially frozen n. Compact cyclic continuation is also not itself contradictory: canonical R only imposes cancellation of the two coordinate windings on an actual closed lift. A negative w winding can cancel the positive z source winding.

Even a global finite correspondence over a collar of the entire source circle would not yet give M. The familiar geometric annulus zw=R0^2 between |z|=a and |z|=R0^2/a has finite fibers, opposite coordinate windings and mixed boundary circles. This is only a test of the proposed topological implication; it is not an original-source solution or a physical counterexample. The new fiber nontriviality does not remove that geometric alternative by itself.

The first open arrow in this route is: the complete original source and interior identity exclude every maximal continuation alternative of the SAME positive-mass mixed collar. Local finiteness, finite mixed sheets, or a root collision argument alone do not pay that arrow. The interior identity was retained in the source construction and all source corrections, but no new global sign or independent nonlocal correlation follows merely from counting local roots.

## 7. Reproduction and search scope

Reproduce the discrete entire critical-set proof, the same-component mixed implicit graph and first-exit argument, then the exact boundary-source majorant along a legal fixed-sheet ray. Use a w-contour away from zeros and Gamma* to form power sums and Newton identities. Continue the second phase only on an actual irreducible zero component. Finally separate collisions from source-corner, unbounded-coordinate and compact-cycle alternatives.

Native search request/response 003 is stored in runtime. No external theorem from that search is imported. Its extracted general continuous-root-enumeration statement was screened against w^2-z and cannot be used as printed; the direct contour proof above gives the narrower multiset statement actually needed. No numerical certificate, global proper coordinate map, finite total sheet assumption, wall analyticity or nonauthor verification is claimed.

Terminal verdict: CHECKPOINT.
