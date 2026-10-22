# Reference-field identifiability criterion extracted from C142

This is structural reuse of the accepted main proof. It is a conditional theorem with explicit, reference-field hypotheses. It is not a new unconditional nonellipsoid uniqueness theorem and is not used as a premise of T_quartic_product. In particular condition C4 below remains a separate whole-coordinate-layer exclusion; it must be certified independently.

## 1. Objects and independently inspectable hypotheses

Fix the original real k>0 and unit d, with coefficient-one plane p(x)=exp(ik d.x). A CB obstacle means a nonempty bounded path-connected open material with compact embedded one-sided C-infinity connected full boundary and connected own exterior. Fix a reference CB obstacle K. Set Q={omega in C^3:omega.omega=1}, with bilinear dot and Hermitian norm. No assumption in this criterion refers to an unknown competing obstacle's symmetry, analyticity, convexity, star shape, size, nesting or containment of the exceptional set.

**C0 — actual coordinates and reference geometry.** Supply sigma>=0, a compact exceptional set Sigma contained in one real affine plane, and a real analytic diffeomorphism

    X:(sigma,infinity) x S^2 -> R^3\Sigma.

Supply b0>sigma such that partial K=X({b0} x S^2), Sigma is inside K, and dist(partial K,Sigma)>0. The inverse coordinates are denoted z(x),omega(x). Their real Jacobian is invertible everywhere off Sigma, so their local complexifications are biholomorphic near real points. The CB assumptions on K include connected material and exterior, which will select its material once full boundary equality is obtained. These are properties of the reference geometry, not of a competitor. If another exceptional geometry is proposed, the accessible-wall facts proved below must be paid afresh; planarity is a concrete sufficient condition here.

**C1 — the actual continuation, with its equation.** Let Omega_sigma=C\[-sigma,sigma], interpreting sigma=0 as C*. Supply a single-valued holomorphic function W on Omega_sigma x Q and a real normalization phase theta0 such that

    U_tilde(x)=exp(i theta0) W(z(x),omega(x))

is a real analytic Helmholtz solution on ALL R^3\Sigma and agrees on the actual exterior G_K with the total field of K for the original p. In particular W(b0,omega)=0 for real omega. A formula which merely solves a formal separated equation, or agrees only with chosen modes, does not meet C1. The real Helmholtz equation throughout this continuation domain is required; complex holomorphy alone would not imply it.

**C2 — full same-plane phase and actual response control.** Supply q>0, a fixed real unit vector v, and a holomorphic phase Phi on Omega_sigma x Q, real on real coordinates, satisfying

    Phi(z,omega)=k d.X(z,omega)-theta0

for real z>sigma, omega in S^2. Thus Phi is the original incident phase in these coordinates; v is its certified leading angular direction, not a newly chosen incidence. Define on the WHOLE product, before any line restriction,

    S=exp(i Phi)-W,
    W^sharp(z,omega)=conjugate(W(conjugate(z),conjugate(omega))),
    S^sharp(z,omega)=conjugate(S(conjugate(z),conjugate(omega))),
    A=exp(-iqz)S,    A^sharp=exp(+iqz)S^sharp.

Require Phi^sharp=Phi and supply fixed certified C>=1, B>=0, C_Phi>=0 and Z>=max(1,sigma+1) for which, for EVERY omega in Q and |z|>=Z,

    max(|A|,|A^sharp|)<=C exp(B(1+||omega||))/|z|,           (C2a)
    |Phi-qz v.omega|<=C_Phi(1+||omega||).                  (C2b)

The constants must be obtained from given reference formulas and actual-source/operator estimates, not defined by an unknown norm of the desired continuation. A usable independent certificate is an all-mode construction with explicit summable bounds and fixed physical trace norms, as in C142. A bounded-angular Green estimate alone does not certify (C2a) on all of Q. Replacing (C2a)-(C2b) by another sufficient curve estimate would require a new stated proof, not a renamed condition.

**C3 — legal slicing interface.** The complex manifold is the actual Q in C1, its real form is S^2 in C0, and near every real point the complexification of X has nonzero Jacobian. For omega0 in S^2 other than +/-v and any real orthonormal tangent pair u1,u2 at omega0, use BOTH full lines

    ell_+=u1+i u2, ell_-=u1-i u2,
    omega_+(mu)=omega0+ell_+(mu-v.omega0)/(v.ell_+),
    omega_-(mu)=omega0+ell_-(mu-v.omega0)/(v.ell_-).          (C3)

They lie in Q, their denominators are nonzero, and ||omega_+/- (mu)||<=a_line+b_line|mu|. These facts follow from the stated geometry and reality of v, and are proved below. C3 is made explicit to prevent substitution of an arbitrary complex slice, one real wall parameter, or a conjugate line in place of the full reflected function on the same line. It adds no analyticity hypothesis on a competitor.

**C4 — separate whole-layer exclusion certificate.** For each real b>sigma, b!=b0, independently establish

    integral_S2 |W(b,omega)|^2 dOmega >0.                   (C4)

This is only about the explicit one-parameter family of entire coordinate layers. It is not an assumption that arbitrary second real zero surfaces do not exist. C0-C3 will force a regular unknown accessible wall to one of these layers; C4 then chooses which one. Section 4 below gives the exact full energy certificate that verifies C4 for ellipsoids, and identifies which separated tools it uses. A proposed reference without a proved C4 has not met this criterion. Neither smooth forward solvability nor a calculation at finitely many angles establishes C4.

## 2. The compact-cut curve statement being reused

The exact carried analytic theorem is: if a closed connected pure one-dimensional analytic subset C of C_mu x (C_z\[-1,1]) has |z| bounded over every bounded mu disk and

    |Im(q_*(mu-1)z)|<=L(1+|mu|),
    q_*>0, r0>=4, L>=q_* r0,

then the presence of a point with real z>1 implies z is constant on C. This requires no proper projection, finite global sheet number, radial graph, removable cut endpoint or field value on the cut. The local analytic-set fact used with it is that a proper common holomorphic zero set in a complex surface has a closed pure curve part, with finitely many local parametrized branches, and its connected curve components are closed analytic. This is local finiteness, not a finite global covering.

Exact sources: C140_PROOF.md Lemmas 5.1-5.2, commit c7189317c2cfe897a3077d80c41489dd2d02114f, SHA-256 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0; the local analytic-set construction is C139_PROOF.md section 2.2, commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848, SHA-256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a. Full statements and paths are in DEPENDENCIES.md. paper_id values are local-C140 and local-C139, theorem_id values are the indicated sections, arXiv_id not applicable. Both carrying arguments were read. The full curve proof is also reconstructed in accepted C142 PROOF.md Lemma 6.1, SHA-256 f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353.

Its key end control is explicit: compact closure over a bounded base disk adds points only on [-1,1]. On |mu-1|<=R the function tanh(pi q_*(mu-1)z/[8L(R+2)])/(mu-1) has base-circle bound 1/R and nonzero-end bound pi q_*/[4L(R+2)]<=1/R. Compact maximum comparison yields a global bound on |z|. The floored fiber envelope log max(1,sup_fiber |z|) is upper semicontinuous, subharmonic and bounded above; its positive constant value is attained, giving constant z by the analytic-branch maximum principle and connectedness. The segment is not silently deleted.

For sigma>0, replace z by z/sigma and q_* by q sigma, enlarging L if necessary. For sigma=0, a germ through any positive b may be restricted to Omega_h for any 0<h<b; apply the same rescaling to that component. Its constant-z conclusion is a local conclusion for the original germ. This uses no trace on an artificial cut.

## 3. Proof that C0-C4 imply the original reference identifiability

First pay the curve hypotheses from the full field. At a simultaneous W=W^sharp=0 put g=Phi-qz. Exactly

    exp(ig)=A, exp(-ig)=A^sharp,
    |z| exp(|Im g|)<=C exp(B(1+||omega||))                 (3.1)

when |z|>=Z. Dropping the exponential bounds |z| on every bounded angular subset of the common-zero set. Taking logarithms and using (C2b) gives

    |Im(qz(v.omega-1))|<=L0(1+||omega||)                  (3.2)

there, for a specified finite L0 obtained from log C,B,C_Phi. For |z|<Z, the direct bound qZ(1+||omega||) pays (3.2) after increasing L0. Thus it holds on the full common-zero set.

The vectors ell_+,ell_- satisfy omega0.ell=ell.ell=0 and span the complex angular tangent plane; hence the displayed affine lines lie in Q. Since v is real, v.ell=0 would give both v.u1=v.u2=0, forcing omega0=+/-v. This proves the nonzero denominators in C3. On either line, v.omega=mu and its norm grows at most linearly in |mu|. Equations (3.1)-(3.2) therefore supply local radial boundedness and the precise phase inequality in section 2, with a finite line-dependent L. The same-line common zero set is proper: at omega0 real and z sufficiently large positive, |exp(iPhi)|=1 while |S|=O(1/z) by C2a. The common set cannot be the entire complex surface. Its curve component containing any given common germ is consequently a closed analytic curve, to which section 2 applies. Every such germ through positive real z>sigma has constant z.

Now fix ANY TASK-defined CB competitor D with equal COMPLETE COMPLEX far field at the original k,d. Let G_D=R^3\closure(D), M=partial D, and let O_infinity be the unbounded component of G_D\Sigma. It is unique because the complement of a sufficiently large ball is connected and lies there. Define

    A_acc={x in M\Sigma: some sufficiently small whole connected
            exterior wall half-chart at x lies in O_infinity}.  (3.3)

This set is nonempty and relatively clopen in M\Sigma. For openness shrink a wall chart. For relative closedness, a chart at a limit point off Sigma avoids Sigma and has connected exterior half; it intersects an accessible nearby collar, hence lies in the same component. For nonemptiness let n be a unit normal to a plane containing Sigma. The nonempty open material D has a point off that plane. Choose one sign of n so the maximum height h of closure(D) above that plane is positive. At a maximizing wall point x_*, the ray x_*+t n, t>0, is outside closure(D), stays at positive height, avoids Sigma and reaches infinity. Its initial part meets the exterior half-chart, whose connectedness gives accessibility. No assertion that G_D\Sigma is connected is made.

The fixed physical Rellich theorem and unique continuation give U_D=U_tilde only on O_infinity: they agree outside a large ball by equal far fields and both solve Helmholtz on this component. At an accessible wall chart, C1 continues U_tilde across the chart while U_D is its actual smooth exterior restriction. Therefore their actual traces give

    U_tilde=0,  grad U_tilde=(partial_nu U_D)nu_D on A_acc.  (3.4)

Actual nonzero-Neumann points are open dense on every wall patch. If both Dirichlet and Neumann traces vanished on a nonempty patch, extending U_D by zero through that patch would have no interface terms in the distributional Helmholtz equation. Interior elliptic regularity and the harmonic lift exp(kt)U_D make that extension analytic; zero continuation then forces U_D=0 throughout connected G_D, contradicting p+O(1/r), |p|=1. This uses the actual fluid and does not assume analyticity of M. Moreover omega=+/-v describes two one-dimensional coordinate curves off Sigma, whose union cannot contain a two-dimensional wall patch. Thus regular accessible points with nonzero Neumann trace and omega!=+/-v are dense in A_acc.

At such a point the invertible real coordinate map gives dW as a nonzero complex scalar times a real conormal. Choose a constant phase so Re(exp(-i theta)W) has nonzero real gradient. Its real analytic zero surface contains the smooth wall and has the same dimension; their local implicit graphs agree. The wall is therefore locally real analytic as a consequence. Complexify BOTH real wall parameters. The identity theorem in each variable gives W=W^sharp=0 on the resulting smooth complex hypersurface, and dW!=0 makes this exactly the local hypersurface {W=0}. This proves legal complex slicing of the actual wall.

If W_z=0, one of ell_+,ell_- has nonzero angular derivative. On that same line the implicit equation W=0 has a graph mu=psi(z), with nonconstant z, contained in the full common hypersurface. This contradicts the constant-radius common-germ conclusion. Thus W_z!=0. Each of the two lines now gives a local graph z=psi_+(mu) or z=psi_-(mu); each is common-zero and constant-radius. Their derivatives show d_omega W=0. On a small connected regular accessible real wall patch, dW=W_z dz=0 along the wall, so z=b is constant. Its angular projection is an open sphere patch; real analytic identity on connected S^2 gives W(b,.)=0 on the ENTIRE layer. Only now is C4 invoked: it forces b=b0. Density gives

    A_acc subset partial K.                               (3.5)

Finally dist(partial K,Sigma)>0 implies that the closure of A_acc in M cannot approach Sigma. Its relative closedness from (3.3) becomes closedness in all M. It is also nonempty and open in M; the original connectedness of M gives A_acc=M. Thus M subset partial K. Between these two-dimensional smooth surfaces the inclusion has invertible tangent derivative, so its image is open; compactness makes it closed. The connected reference surface is therefore the entire M. Since R^3\partial K is the disjoint union of connected K and connected unbounded G_K, and D has that same full boundary, D has open-and-closed intersection with each. Boundedness excludes G_K, and nonemptiness forces K. Hence D=K.

This proof compares no hidden fluid component, assumes no competitor inclusion of Sigma, and uses positive distance only AFTER the actual accessible-wall containment (3.5).

## 4. How ellipsoids pay the hypotheses; what is not a criterion premise

For nonround ellipsoids the accepted C142 coordinates have sigma=1,

    X=c+f diag(z,sqrt(z^2-alpha),sqrt(z^2-1))omega,
    q=kf, 0<=alpha<=1, b0=a1/f.

At 0<=alpha<1, Sigma is the actual planar focal disk; at alpha=1 it is the focal segment. At alpha=0 the middle square root is exactly z and the oblate endpoint is paid directly. These facts certify C0. A sphere uses sigma=0, Sigma={c}, X=c+a z omega. Sphere and prolate are historical C139/C141 coverage, not new extension outcomes.

Exact A/B commutation, including first-order terms, is a TOOL producing the complete joint L2 basis and radial equations in this example. It is not a hypothesis of the criterion. Finite spherical-degree bandwidth is a TOOL proving the full high/low spectral leakage, entire angular growth and factorial coefficients of this one plane. It is not a hypothesis either. The real outgoing radial construction, fixed-wall inverse and both Green layers give actual modal identities, source bounds, a common infinity radius and single-valued monodromy. The all-degree sums with multiplicities and fixed derivative tails then pay C1 and C2a. Formal separation alone pays neither.

For C2b the actual phase is

    Phi=q[z d1 omega1+sqrt(z^2-alpha)d2 omega2
                         +sqrt(z^2-1)d3 omega3],
    Phi-qz d.omega=q d2(sqrt(z^2-alpha)-z)omega2
                         +q d3(sqrt(z^2-1)-z)omega3.

Both nonzero corrections are retained; their norm is bounded by q||omega||. At alpha=0 only the middle correction vanishes. In all cases v is the original direction expressed in the frame. The two full reflections and both ruling directions pay C3.

The SEPARATE test of C4 is the full current-coordinate energy identity, accepted C142 Lemma 8.1, not a slogan about no second wall. If two whole layers at 1<a0<b1 have zero trace, project the complete W onto its complete joint basis Y_j. With P=(z^2-alpha)(z^2-1), S=sqrt(P), joint eigenvalues 0<=beta_j<=lambda_j, every coefficient r_j obeys

    (S r_j')'+(q^2 z^4-lambda_j z^2+beta_j)r_j/S=0,
    r_j(a0)=r_j(b1)=0,
    integral S|r_j'|^2+integral (lambda_j z^2-beta_j)|r_j|^2/S
                              =q^2 integral z^4|r_j|^2/S.  (4.1)

For lambda_j>q^2 b1^4/(a0^2-1), (4.1) forces r_j=0 exactly. Compact resolvent, with all multiplicities, leaves finitely many modes. Each remaining real radial equation, after v_j=P^(1/4)r_j, has the form v_j''+(q^2+V_j)v_j=0 with real V_j=O_j(z^(-2)). Its energy obeys |E_j'|<=|V_j|E_j/q, so r_j=O(1/z). The finite continued field is therefore O(1/r) on the actual smaller-layer exterior. It agrees on the open shell with the original reference continuation, so ordinary unique continuation there makes it equal at infinity, contradicting the coefficient-one plane plus outgoing response. This exact elimination occurs ONLY after the second ENTIRE layer has been proved; it is no finite-mode approximation. It certifies C4 independently of the curve argument. For a sphere the same identity is integral z^2|r_nm'|^2+n(n+1)integral|r_nm|^2=q^2 integral z^2|r_nm|^2, with threshold n(n+1)>q^2 b1^2.

An alternative reference could certify C4 by another exact integral or geometric argument. Until supplied, C4 remains visible and open for that reference. The criterion has eliminated a requirement to use A/B or a particular separated construction, but has not eliminated the full-field hypotheses those tools establish.

## 5. Relation to the single quartic probe and exact limits

The equal-axis quartic reference is admissible and nonellipsoidal, but spherical coordinates do not make its boundary a single constant layer: r(theta) varies by (2.1) in PROOF.md. Accordingly this probe is not simply an instance of C0-C4 with an unproved label. The new obstruction directly tests the analytically natural whole-quadric product continuation of its ORIGINAL field in those coordinates. It disproves that specific continuation premise even without demanding the stronger all-Q linear growth of C2a. It does not assert that every other coordinate system or angle-cut/branched domain fails.

There is no unconditional new CB reference class from this criterion extraction. The exact missing generalization is a replacement, proved continuation and growth/slicing mechanism for the actual nonellipsoid field, together with an independent whole-layer or other global wall exclusion and accessible-boundary closure. The current single probe supplies a concrete obstruction to one specified continuation route, rather than relabeling those missing inputs.

# conditional theorem T_reference_criterion

## statement

For any reference CB obstacle K, any original real k>0 and real unit direction d with coefficient-one plane exp(ik d.x), if the independently specified reference geometry and actual-field conditions C0-C4 above hold, then equality of the COMPLETE COMPLEX far fields between K and ANY TASK-defined smooth CB competitor D at that same k,d implies D=K. No nesting, exceptional-set inclusion, symmetry, analyticity, convexity, star shape, smallness, spectral simplicity or direction restriction is imposed on D. Condition C4 is an explicitly separate whole-coordinate-layer hypothesis requiring its own certificate. No unconditional nonellipsoid instance is asserted.

## proof

Section 3 proves this statement using the fully stated compact-cut theorem in section 2 and the fixed physical exterior foundation. Section 4 specifies how the frozen ellipsoid proof certifies every hypothesis and which methods are only certification tools. The result is structural reuse; its independent review is part of the present extension packet, not inherited from the main acceptance label.
