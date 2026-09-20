# Complete scoped extension: critical-phase testing and an actual rotation-generated adjoint

Fix the original k>0,d in S2 and the coefficient-one p(x)=exp(ik x dot d). Let nonempty A,B,C be bounded open one-sided C-infinity obstacles in R3, closure(A) compactly contained in B and closure(C) disjoint from closure(B), with connected smooth Omega=B minus closure(A). Require the exteriors of A,B,C,A union C,B union C to be connected; allow every component/boundary topology satisfying these hypotheses. Let E be the COMPLETE Dirichlet eigenspace at k^2 in Omega, N(E) its entire outer normal-trace image on Gamma_B, and Q the complex L2(Gamma_B) orthogonal projection onto N(E)^perp. A,B,E,N(E),Q are fixed.

Use only the actual sound-soft field U=U_(B union C)=p+s, with s outgoing and U zero on WHOLE B/C boundaries. Normals point from solid into fluid. Set G=partial_nuB U, z=QG, J=||z||^2/2. The actual residual adjoint v is the outgoing Helmholtz solution with WHOLE boundary values conjugate(z) on B and zero on C. Put g=partial_nuC U and q=partial_nuC v. Assume z!=0 and full stationarity under every smooth real C normal variation. Let H_C(rho) be the COMPLETE objective Hessian, including the positive squared first-response norm. All variations are supported by ambient diffeomorphisms fixing A,B and infinity; no boundary/component or source is removed.

Let K_BC(y,x) denote the full outgoing cross Dirichlet-to-normal kernel from C to B with zero B data; F_C(omega,x) is the far-field kernel for that same full boundary solve, using exp(ikr)/r. These smooth cross/output kernels include every B/C interaction. No separately prescribed dual, incidence, projection or cavity forcing is allowed.

## IV. A full-Hessian condition at a critical phase point

Suppose g(x0)!=0. On a neighborhood write g=R exp(i theta), R>0, theta real smooth, and q=i b conjugate(g), b real smooth as supplied by stationarity. Suppose dtheta(x0)=0. If H_C is nonnegative on all real smooth controls supported in that neighborhood, then

    db(x0)=0 OR Hess(theta)(x0)=0,                         (CP1)

and

    ||Q K_BC(.,x0)||_L2(B)^2
       -2 k b(x0) ||F_C(.,x0)||_L2(S2)^2 >=0.             (CP2)

The Hessian in CP1 is the intrinsic surface Hessian (equivalently the coordinate second derivative at this critical point). No claim is made that b(x0) has a specified sign. If CP2 is strictly negative, EVERY neighborhood of x0 supports a real smooth rho with H_C(rho)<0. One such fixed finite rho gives actual admissible two-sided strict decrease J(C_t)<J(C) for all sufficiently small nonzero t. The same conclusion follows if CP1 fails.

More precisely, whenever CP1 holds, choose an orthonormal surface chart xi at x0 and a nonnegative chi in C_c^infinity(R2) with integral one. The smooth finite controls

    rho_delta(xi)=delta^-2 chi(xi/delta)/R(xi)

satisfy the exact COMPLETE Hessian limit equal to the left side of CP2. A point-supported source or limiting deformation is not asserted admissible. At the same point actual bilinear reciprocity gives

    b(x0)^2 |g(x0)|^2
       <= ||z||_L2(B)^2 ||Q K_BC(.,x0)||_L2(B)^2.         (SC)

SC is a lower bound on the B-response cost, not an upper bound forcing CP2 to be negative. CP1-2 are necessary tests, not sufficient conditions for semistability or a classification of all stationary geometries.

## V. Obstruction to a finite-scale physical adjoint realization

Let ell=a+R d be any line parallel to the ORIGINAL incidence direction. Write V(x)=d cross (x-a), L=V dot grad. Suppose C as a WHOLE is invariant under every rotation about ell. No symmetry of A or B is required. Suppose also the following WHOLE B compatibility holds for one nonzero constant gamma in C:

    conjugate(QG)=gamma (V dot nu_B)G on Gamma_B.         (RS)

Then the complete Hessian is NOT nonnegative in all real smooth C directions: there exists such a direction with H_C(rho)<0, giving actual admissible two-sided strict descent at this stationary point.

The mechanism is exact: gamma L U is an actual outgoing homogeneous field because Lp=0. Its whole C trace is zero and its B trace equals the right side of RS. Thus RS identifies it with the actual self-consistent adjoint v, and q=gamma Lg on C. Periodicity of the actual rotation orbits, full stationarity, and complete-Hessian nonnegativity would force q=0 on an open C patch and hence z=0, contradicting the opening assumption.

No geometry satisfying RS and nonzero stationarity is asserted to exist. This excludes only semistable stationary seeds with this exact derivative-generated adjoint matching; it does not exclude arbitrary residual adjoints, arbitrary C, or all stationary residuals. B's trace and all other components remain in the condition and in the actual field. This is not a finite angular-mode truncation, an angular average of the incidence, or a continuation through an obstacle solid.

## Physical and original scope

IV-V are new supporting tests of the self-consistent shell control mechanism P. They do not assert that every stationary system has a regular normal zero, a violated phase-contour/critical-point inequality, or an adjoint of the form RS. They neither produce a nonzero stationary semistable geometry nor prove its general impossibility, and they do not prove a positive-residual local minimum or a controlled zero endpoint. All original full-class alternatives remain UNRESOLVED, original formalization NOT_COVERED. The supporting shell subclass is not a reduction of general competing obstacles.
