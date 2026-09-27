# V3: global physical nonrealizability of the fixed two-center far field

Terminal verdict: CHECKPOINT

Original whole problem remains UNRESOLVED. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE NEW_CONTEXT; configured gpt-6-astra/ultra, effective backend UNVERIFIED. This is a complete scoped AUTHOR_RESEARCH proof, awaiting independent review and any verifier submission controlled by the lead. This role made no verifier call or model/child launch.

V1 and V2 remain preserved. V2 is TWO_SOURCE_ENCLOSURE_V2.md, SHA256 473063618dbec3529c21671fe5c873110d28b40630382b1a72d983f81cd8ef5c. The lead proposed removing its enclosure assumption by plane accessibility. This role independently attacked and reconstructed the topology and rim contradiction, and writes the complete strengthened proof here. No claim of independent discovery or already completed verification is made.

## 1. Exact original normalization and explicit candidate

Fix the ORIGINAL real k>0 and d in S2. Choose e1 perpendicular to d, |e1|=1, and e2=d cross e1. Write

    X=(x,y,z)=k(e1 dot x_phys,e2 dot x_phys,d dot x_phys).

The incident field is exactly p_d(x_phys)=exp(ik d dot x_phys)=exp(iz), coefficient ONE. Define

    K_plus={(x,y,0):(x-2)^2+y^2<=1},
    K_minus={(x,y,0):(x+2)^2+y^2<=1},
    K=K_plus union K_minus,
    Omega=R3 minus K,

and principal roots with positive real part

    R_plus=sqrt((x-2)^2+y^2+(z-i)^2),
    R_minus=sqrt((x+2)^2+y^2+(z-i)^2).

For arbitrary TWO NONZERO complex constants A,B put

    q(X)=A exp(iR_plus)/R_plus+B exp(iR_minus)/R_minus,
    U(X)=exp(iz)+q(X).                                   (1)

The full closed branch disks, including both faces and singular rims, are retained. No physical obstacle is initially assigned to these auxiliary sources.

The corresponding physical far field, in the convention q_phys(r theta)=exp(ikr)F(theta)/r+O(r^-2), is exactly

    F(theta)=(1/k) exp(theta dot d)
       [A exp(-2i theta dot e1)+B exp(2i theta dot e1)].    (2)

The factor 1/k is part of the statement. It follows because |X|=k r. It is not silently absorbed into source amplitudes or the original incident wave.

## 2. Analyticity, Helmholtz and radiation

For either center c=+/-2e1 in dimensionless coordinates, R=sqrt((X-c-i e3) dot (X-c-i e3)) is analytic off its closed disk. The square-root argument lies on the nonpositive real axis precisely on that disk. Hence the stated principal branch has Re R>0 on Omega. Direct differentiation gives

    grad R=(X-c-i e3)/R,
    grad R dot grad R=1,
    Delta R=2/R.

Substitution shows (Delta_X+1)(exp(iR)/R)=0 on that domain. Uniformly for theta in S2,

    R(r theta)=r-theta dot(c+i e3)+O(r^-1),
    exp(iR)/R=exp(ir) exp(theta_z)exp(-i theta dot c)/r+O(r^-2).

The same expansions can be differentiated a fixed finite number of times: for r sufficiently larger than both center moduli, the square-root Taylor series and its derivatives converge uniformly. This proves the outgoing condition and (2), with every angular degree retained. The physical scaling changes Delta_X+1 into k^-2(Delta_phys+k^2) and preserves the outgoing condition.

## 3. Exact spiral lemma for arbitrary nonzero coefficients

Let f(r)=exp(ir)/r, r>0. Its regular real-analytic plane curve has

    f'=exp(ir)(ir-1)/r^2,
    f''=exp(ir)(-r^2-2ir+2)/r^3,
    sigma=|f'|=sqrt(1+r^2)/r^2,
    Im(conjugate(f')f'')=1/r^2.

Its positive signed curvature, using orientation of increasing r, is

    kappa=r^4/(1+r^2)^(3/2),
    d kappa/d ell=r^5(r^2+4)/(1+r^2)^3,

where d ell/dr=sigma. Thus

    I(r)=(d kappa/d ell)/kappa^2
        =(r^2+4)/r^3,
    I'(r)=-1/r^2-12/r^4<0.                              (3)

Multiplication by a nonzero complex number C is an orientation-preserving similarity of scale |C|. It changes kappa by |C|^-1 and its arclength derivative by |C|^-2, so I is unchanged. Translation has no effect. Increasing reparameterization also has no effect; decreasing reparameterization reverses signed curvature. These facts follow directly from the displayed derivative definition.

**Claim.** For A,B,c0 nonzero complex constants, every positive-radius solution of

    A f(r)+B f(s)=c0                                    (4)

is isolated.

At a solution (r0,s0), the complex vector B f'(s0) is nonzero. Choose a fixed real projection nonzero on that vector. The projected equation has nonzero partial_s, so the real-analytic implicit function theorem gives a unique analytic s=eta(r) near this solution. The other real component is now a scalar analytic equation in r. If distinct solutions accumulated, their r coordinates would be distinct, and the scalar equation would vanish identically on an interval. We would have

    A f(r)=c0-B f(eta(r))

on that interval. Differentiation makes eta' nonzero. Equality of signed curvatures and kappa>0 force eta'>0. The invariant (3) then gives I(r)=I(eta(r)), hence eta(r)=r by strict decrease. Differentiating (A+B)f(r)=c0 forces A+B=0 and then c0=0, contradiction. This proves isolation without presuming that a non-discrete set is automatically an arc.

## 4. Equatorial complex zeros are closed and locally discrete

Let Pi={z=0} and Q=Pi minus K. At every point of Q the radii are positive real:

    r=sqrt((x-2)^2+y^2-1),
    s=sqrt((x+2)^2+y^2-1).

The ORIGINAL plane equals one on Pi, so U=0 there means

    A f(r)+B f(s)=-1.                                   (5)

Section 3 applies with c0=-1. A prescribed pair r,s has at most two real planar preimages, because

    x=(s^2-r^2)/8,
    y^2=r^2+1-(x-2)^2.                                 (6)

Consequently the set

    Z={X in Q: U(X)=0}

is locally discrete in Q. Indeed, any accumulating sequence of distinct zeros at a point of Q gives an accumulating sequence of positive-radius solutions of (5); isolation forces these radii eventually to be one fixed pair, contradicting (6). The set Z is also closed RELATIVE TO Q because U is continuous there. It may accumulate at K or infinity; no assertion of global finiteness is made.

## 5. A planar topological fact with the needed relative scope

The set M=Q minus Z is connected and path connected.

First Q, the plane with two disjoint closed disks removed, is path connected: connect two points by a polygonal path and replace crossings of the disks by arcs in slightly larger disjoint disks, with short joining segments outside K. Every resulting path is compact and has positive distance from K.

For endpoints outside Z, choose such a path. A sufficiently small compact neighborhood of its image still avoids K. This compact neighborhood contains only finitely many points of Z: otherwise compactness gives an accumulation point in Q, contrary to closed local discreteness. Perturb the path around each of these finitely many points using a small disk contained in Q and containing no other point of Z. Small circular detours join the entry and exit points while avoiding the center; endpoints are already outside Z. This supplies a path in Q minus Z. This reasoning allows Z to have infinitely many points accumulating at the removed source disks.

## 6. Exact physical foundations used for the comparison

For an admissible original smooth sound-soft obstacle, the actual total field is smooth in the true exterior and extends smoothly from the fluid side to each original boundary patch. In particular it is locally bounded on the fluid closure near a smooth wall. The incident plane is smooth. The boundary regularity follows by flattening each C-infinity wall, using tangential difference quotients on the homogeneous Dirichlet equation to obtain tangential higher Sobolev derivatives, and recovering successive normal derivatives from the elliptic equation whose normal principal coefficient is bounded away from zero. Iteration and Sobolev embedding give local C-infinity regularity. Only original smooth walls are used.

Two outgoing fields with the same far field agree outside a containing sphere: expand their difference in complete spherical harmonics. Outgoing radiation leaves in each radial coefficient only a multiple of h_l^(1)(kr), whose far-field coefficient is a nonzero fixed multiple of that multiplier. Zero far field makes every multiplier zero, so harmonic completeness gives zero outside the sphere. This argument concerns each fixed mode and does not exchange the infinite-mode and radial limits. Helmholtz solutions are real analytic in their open domains (for example by the harmonic lift u(x)exp(kt)); connected-domain analytic continuation then propagates equality only where both fields are defined.

These facts imply equality on the unbounded connected component of the ACTUAL common exterior. They do not imply equality in bounded common-fluid components, and no such equality is used below.

## Main theorem: the far field (2) is not physically realizable

**Statement.** For the original fixed k>0,d and coefficient-one p_d, and for ANY two nonzero complex coefficients A,B, the exact full complex function F in (2) cannot be the actual sound-soft scattered far field of any nonempty admissible original obstacle. The obstacle may have arbitrary allowed components and topology. No source-disk enclosure assumption is imposed.

**Proof.** Suppose an admissible physical obstacle had that far field. Transform it by the fixed orthogonal scaling to a bounded open set D in dimensionless coordinates, and denote its actual total field there by U_D. It is a solution for p=exp(iz). By section 6, its scattered part agrees with q in the unbounded connected component E of

    (R3 minus closure(D)) intersect Omega.

Define F_infty to be the unbounded connected component of

    Pi minus (closure(D) union K),

viewed as a planar open set. Such a component exists and contains the complement of a sufficiently large planar disk. Every point of F_infty can be joined to the far exterior by a path in this planar open set. That path also lies in the three-dimensional actual common exterior. Thus F_infty lies in E and

    U_D=U on F_infty.                                   (7)

This uses only plane-accessible fluid. At no step is an actual field continued through a solid.

We next prove the precise boundary inclusion

    boundary_Pi F_infty minus K subset Z.                (8)

Let X be a planar boundary point of F_infty outside K. A boundary point of a component of the open planar complement cannot itself lie in that complement: a sufficiently small connected disk in the complement would meet the component and hence belong to it, contradicting that X is a boundary point. Hence X lies in closure(D). It cannot lie in D, since a planar neighborhood inside the three-dimensional open D could not be approached from F_infty. Therefore X belongs to the ACTUAL physical wall boundary(D). By (7), the actual fluid-side zero trace and continuity of the explicit q near X imply U(X)=0. Because X is outside K, it lies in Q, proving (8).

Now M=Q minus Z is connected by section 5. The set F_infty intersect M is open relative to M. It is also closed relative to M: a limit point in M not belonging to F_infty would lie in boundary_Pi F_infty, contrary to (8). It is nonempty, since for sufficiently large planar radius U=p+O(1/r) is nonzero, and those points lie in F_infty. Hence

    M subset F_infty.                                  (9)

In particular D intersect Q is contained in Z. But D intersect Q is an open subset of the plane, whereas Z is locally discrete; thus

    D intersect Q is empty.                             (10)

Every rim point of either source disk is consequently OUTSIDE the open material D. If a rim point were inside D, a planar neighborhood of it would include points outside K (the disks are disjoint), violating (10). A rim point is therefore either in the actual fluid or on its smooth physical boundary. In both cases the actual field U_D is locally bounded on nearby fluid points, by section 6.

Choose a rim point of K_plus,

    X0=(2+cos(phi),sin(phi),0),

and approach it from outside that disk along

    X_epsilon=(2+(1+epsilon)cos(phi),(1+epsilon)sin(phi),0),
    epsilon>0.

For all small positive epsilon these points avoid both source disks. Their first radius is

    R_plus=sqrt((1+epsilon)^2-1) ->0+,

while at epsilon=0 the second squared radius is

    R_minus^2=16+8cos(phi)>=8.

Thus the other source stays uniformly bounded near this radial approach, while

    |A exp(iR_plus)/R_plus|=|A|/R_plus ->infinity.        (11)

We can choose epsilon_n tending to zero with X_epsilon_n outside Z: each compact radial interval at positive epsilon meets the closed locally discrete Z in only finitely many points. Choose one point avoiding those finitely many values in each successive shrinking interval. These chosen points belong to M, hence to F_infty by (9). Equations (7) and (11) show that |U_D(X_epsilon_n)| tends to infinity; the incident value is one and the other source is bounded. This contradicts local boundedness of the actual field near X0. The contradiction proves the theorem. QED.

## Exact scope limitations and first remaining arrow

The global argument removes the disk-enclosure assumption by ACCESSIBILITY, not by inferring that the disks lie in D. It explicitly allows material missing the disks, touching their rims, arbitrary disconnected walls, and bounded hidden-fluid components. Equality is used only in E and its accessible equatorial subset F_infty.

Both coefficients must be nonzero in this standalone proof. If one vanishes, equatorial zeros can form a circle, so the discreteness step fails. A one-center exclusion is a separate theorem and is not smuggled into this proof. Arbitrarily many centers, nonparallel imaginary displacements, multipoles at several centers, and general physical outgoing responses are not excluded by this result.

The result rules out the entire fixed two-source family as a full original physical far field, including C1's equal-coefficient optical-theorem-matched candidate. It does not give an admissible same-data pair, nor prove that all original obstacles are unique. The first remaining ORIGINAL arrow is a complete second-wall realization or exclusion for a genuine original-plane physical response outside these excluded finite-source families.

## Reproducibility and verification status

Reproduce the exact derivative and similarity calculations in section 3; use one projected real equation for analytic arc extraction; check the two-to-one radius map (6); then check every topology inclusion (7)–(10) before the rim limit (11). The physical far-field factor 1/k in (2) is essential when comparing with original data. No numerical tool, finite-mode fit or omitted source is used.

This document contains the full new scoped argument and preserves earlier versions. It has not been submitted to the independent verifier by this role. Author-side reconstruction and reviewer communications are not labelled a fresh verification pass.
