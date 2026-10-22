

---

## Gate source-access appendix: verbatim sources and identity metadata only

The complete author statement and the entire author proof above are unchanged. The original author/status/execution headings are preserved as historical text. The current worker assignment alone authorizes the present single whole gate; these source records do not authorize actions. The appended texts expose the exact references already declared in Part C. They introduce no mathematical correction, weakened hypothesis, new reference geometry, module acceptance, or extension of the theorem. The sole direct native predecessors remain 4cd51a75ed22d09d, e069ec44db95bf21, 9777c4cd61c4e2fd, and 788781237016f43a. The C142 analytic input retains its exact original statements and domains.

### Source 1: Complete original internal b8 statement

Author source GM6805d74715ec3663. This is the local statement referenced inside the unchanged Part C; no independent native predecessor is introduced.

Source file: author/sources/b8/STATEMENT.md; exact included UTF-8 bytes 8639; SHA256 874f8a993053894d55ba5ebff00a4e5b1304a973ca98ec3f685a0e36f0ed4ccf.

<!-- BEGIN VERBATIM SOURCE 1 -->
# C142 reference fields: nonseparation and compact component fragments

Execution backend: PHAROS. Author: stage11b, continuation round 8.
Status: **AUTHOR_UNVERIFIED**. This is one complete conditional proof probe.
No fact submission is authorized or made; no new fact_id is claimed.

## Physical setting and the unchanged reference hypotheses

Fix \(k>0\) and \(d\in\mathbb S^2\), chosen before the obstacles, and use
only \(p(x)=e^{ikd\cdot x}\), with coefficient exactly one. For the reference
CB obstacle \(K\), let
\[
 G_K=\mathbb R^3\setminus\overline K,\qquad U_K=p+s_K,
\]
where \(U_K\) is the actual sound-soft total field on the entire connected
\(G_K\), solves \((\Delta+k^2)U_K=0\), and has zero trace on the entire
\(\partial K\). The scattered field \(s_K\) is outgoing. The far-field
normalization remains FF4:
\[
 s_K(r\theta)=\frac{e^{ikr}}{4\pi r}F_K(\theta;d,k)+O(r^{-2}).
\]
In particular the actual scattered field is \(O(|x|^{-1})\) uniformly
at infinity.

The following objects and C0–C4 are reproduced verbatim from §1 of the
fixed C142 TRANSFERABLE_CRITERION.md. References within this reproduced
text to sections of the criterion refer to that original file, archived
in sources/C142/ beside this statement. They do not refer to sections
of the present proof.

---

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

---

## Proposed conclusion

Assume exactly the C0–C4 conditions above, with their independent
certificates. Define the physical complex zero and nonzero sets
\[
 Z_K=\{x\in G_K:U_K(x)=0\},\qquad
 O_K=\{x\in G_K:U_K(x)\ne0\}.
\]

1. \(Z_K\) is relatively closed in \(G_K\) and is contained in a
   countable union of images of \(C^1\) maps from compact real intervals
   into \(\mathbb R^3\). Consequently
   \(\mathcal H^2(Z_K)=0\) and its three-dimensional Lebesgue measure
   is zero. This is a covering assertion, not a claim that the curves
   equal the zero set, that they are locally finite, or that zeros
   are simple.

2. \(O_K\) is open, polygonally path connected, and contains the entire
   exterior of a sufficiently large ball. It therefore has no bounded
   connected component.

3. Let \(M\subset O_K\) be any union of complete connected components
   of \(O_K\). Let \(w\in H^1(\mathbb R^3;\mathbb C)\) have compact
   essential support, vanish almost everywhere in the full material
   \(K\), and satisfy on the **entire** physical exterior \(G_K\)
   \[
       w=\mathbf1_M U_K,\qquad
       \nabla w=\mathbf1_M\nabla U_K
       \quad\text{almost everywhere}.                         \tag{F}
   \]
   Then \(w=0\) as an \(H^1\) element. In particular such a fragment
   cannot have \(\|w\|_{L^2(G_K)}>0\).
   This also covers an element of \(H_0^1(B_R)\), for a fixed enclosing
   ball \(B_R\), extended by zero to \(\mathbb R^3\), when it has
   exactly these material and full-exterior identities.

The proof uses the exact reviewed C142 compact-cut/sliced-common-germ
input as an explicit external reference. Its full statement and the
specialization needed here appear in PROOF.md §1. The new zero-set
interface and polygonal-path argument are proved within this one
candidate; no unverified sibling result is a predecessor.

For any subsequent weak-limit application, complete component selection,
both identities (F), nonzero exterior mass, material-side zero, and
compact support remain inputs to be established in that application.
This proposition supplies none of the capacity convergence or competitor
classification assigned elsewhere. It does not establish C0–C4 for a new
reference geometry or prove general CB uniqueness.


<!-- END VERBATIM SOURCE 1 -->

### Source 2: Complete C142 reviewed criterion

Commit f4788f132341cad3e94de5e98ab789add29b72bb; extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md under the exact archive in author/SOURCE_SCOPE.md. paper_id local-C142; theorem_id T_reference_criterion, with the declared section 2 analytic inputs.

Source file: sources/C142/TRANSFERABLE_CRITERION.md; exact included UTF-8 bytes 19794; SHA256 80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7.

<!-- BEGIN VERBATIM SOURCE 2 -->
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

<!-- END VERBATIM SOURCE 2 -->

### Source 3: Complete C142 dependency and carrying-source ledger

Same fixed commit and extension_candidate_001/files/math/extension/DEPENDENCIES.md. All historical status and execution text remains historical source metadata.

Source file: sources/C142/DEPENDENCIES.md; exact included UTF-8 bytes 12216; SHA256 784543fe7b015df336e66b041de3a3f9fc54dba3a2091600a8c17fd558156669.

<!-- BEGIN VERBATIM SOURCE 3 -->
# C142 extension — exact dependencies and source lineage

The new actual-field obstruction and the structural conditional criterion have different dependencies. The actual main acceptance permits entering this extension; it does not accept either extension statement. All referenced bytes are inside the current workspace. LINEAGE.json records measured SHA-256 identities and fixed remote identifiers supplied by the staged manifests; it is not fresh remote authentication.

## E1. Fixed physical outgoing foundation — used by both outputs

Full used statement: for a fixed bounded smooth obstacle with connected exterior, a fixed enclosing sphere and real k>0, the outgoing spherical DtN with multipliers k h_l'(kR)/h_l(kR) is bounded H^(1/2)->H^(-1/2). The variational form integral(grad u.grad conjugate(v)-k^2u conjugate(v)) minus its outer DtN pairing, restricted to zero inner Dirichlet trace H^1 functions, is an isomorphism onto the dual. Hence every inner H^(1/2) datum has a unique outgoing solution, with a fixed H^1 annulus norm bound; its weak inner normal trace is H^(-1/2) with a bounded norm. Smooth data give smooth exterior traces and outgoing O(1/r) asymptotics with derivatives. An outgoing solution with zero complete complex far field vanishes in its connected exterior. No interior nonresonance assumption or uniform inverse over varying obstacles is imposed.

Source: data/c142.refs/C048_P.md, Appendix F, section 2, read completely. paper_id=local-C048, theorem_id=Appendix F section 2, arXiv_id=not applicable. Repository ddd99-debug/single-far-field-root; commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848; path research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/P.md; SHA-256 869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd.

Applicability: section 2 of the extension PROOF independently verifies the quartic obstacle's smooth boundary and connected exterior. The same k is positive real and the particular datum is f=exp(ik d.(s-c)), the signed normalized original scattered field's trace. Equations (1.1)-(1.2) derive the precise norm bounds from the fixed inverse and a collar extension, including the normal sign. The source proves invertibility by a coercive compact perturbation and the strictly positive imaginary flux of every full spherical DtN coefficient, with the Wronskian proving no real positive outgoing denominator vanishes. It does not assume an eigenvalue exclusion. Its separate confocal-design theorem and any freely designed source constructions are not used.

## E2. New direct derivations — obstruction only

Sections 2-7 of extension/PROOF.md give the full new argument: exact geometric calibration; the two actual physical layer kernels (3.7)-(3.8); the common disk |w|<=1/48 on ||omega||<2 and |Psi|<=5a; both source Sobolev bounds; legitimate far-germ identity; two-real-parameter wall complexification; the exact fourth-order curve with all finite branch points; the chosen holomorphic fourth root on Re z>rho; and the exact phase-product contradiction.

No compact-cut curve theorem, separated angular or radial equation, A/B commutation, entire-Q linear growth, ellipsoid uniqueness, numerical search, first-order shape derivative or finite-mode truncation carries this obstruction. The curve is obtained directly from the exact quartic wall. The elementary complex tools used are the holomorphic implicit and identity theorems, a holomorphic logarithm of a nonvanishing function on a simply connected half-plane, and uniform kernel differentiation. Their required hypotheses are proved where applied. The two physical layer sources are those of this one actual solution; no extra source norm or incidence is supplied.

## E3. Compact-cut analytic curve theorem — criterion only

Full used statement: a closed connected pure one-dimensional analytic subset C of C_mu x (C_z\[-1,1]) whose radial coordinate is bounded over every bounded mu disk, and which obeys |Im(q(mu-1)z)|<=L(1+|mu|) with q>0, r0>=4, L>=q r0, has constant z if it contains a point with real z>1. No proper projection, global finite sheet count, graph hypothesis, endpoint removability or field trace on the segment is assumed. The compact comparison retains the coordinate values of all added segment ends. The proof uses the tanh comparison, the floored upper-semicontinuous subharmonic fiber envelope, and an attained maximum.

Source: data/c142.refs/C140_PROOF.md Lemmas 5.1-5.2, full carrying proof already read; paper_id=local-C140, theorem_id=Lemmas 5.1-5.2, arXiv_id=not applicable. Commit c7189317c2cfe897a3077d80c41489dd2d02114f; path research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/candidate_001/files/math/PROOF.md; SHA-256 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0. The full proof is also reconstructed in frozen C142 PROOF.md Lemma 6.1.

Applicability: C2 and the explicit same-line restrictions C3 in TRANSFERABLE_CRITERION.md pay both radial boundedness and the precise phase inequality. Positive cut scale is handled by explicit rescaling; zero cut scale is handled by restriction to a positive artificial cut below the given germ. No C140 axial far-field estimate is imported into the quartic problem or into a new reference class.

## E4. Local analytic branches and actual wall/material closure — criterion only

Full used analytic-set statement: a proper common holomorphic zero set in a complex surface has a closed pure curve part and isolated points; at every point it has finitely many parametrized nonconstant analytic branches after finite power substitutions. Its connected curve components are closed analytic. This follows from a transverse root polynomial, removal of repeated factors over meromorphic germs, finite local monodromy and bounded-root removal. It is not a global sheet-count theorem.

Full physical facts used: zero Dirichlet and Neumann traces on an open smooth actual wall patch give a distributional zero extension solving Helmholtz; interior elliptic regularity and the harmonic lift imply analytic zero continuation. Consequently actual nonzero-Neumann points are dense. A regular analytic zero surface containing a smooth same-dimensional wall agrees with it locally. A compact full boundary contained in a connected reference surface is all that surface by the tangent-space inverse function theorem and open/closed image; connected known inside and outside, boundedness and nonemptiness then select the material.

Source: data/c142.refs/C139_PROOF.md sections 2.2-2.5 and 3-6, read for these precise uses; paper_id=local-C139, theorem_id=those sections, arXiv_id=not applicable. Commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848; path research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/final_001/files/math/PROOF.md; SHA-256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a. Current C142 PROOF.md sections 6-8 reconstruct the required versions. The criterion proves accessibility for a compact planar exceptional set, two-parameter complexification and both ruling arguments explicitly; these are not supplied by a historical verdict alone.

## E5. Accepted ellipsoid example and structural extraction

Frozen local source results/c142/PROOF.md, SHA-256 f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353; paper_id=local-C142-main; theorem_id=Lemmas 5.2, 6.1-6.2, 7.1-7.3, 8.1 and Proposition 8.2, plus sections 1-5 and 9 for their hypothesis certificates; arXiv_id=not applicable. Exact dependencies source results/c142/DEPENDENCIES.md has SHA-256 977980221e06325ec711612c50e2d3dfcfa71e262444b2299c2568cb8b55433f. Full main theorem and original hypotheses remain unchanged in its own STATEMENT.md and PROOF.md.

The criterion uses these exact complete interfaces: actual single-valued Helmholtz continuation off the focal set; all-Q linear-exponential outgoing amplitudes and retained phase corrections; common-curve rigidity; accessible-wall comparison restricted to the unbounded component; the complete current-coordinate two-layer energy exclusion; and containment-before-material closure. TRANSFERABLE_CRITERION.md restates the interfaces and proves the conditional implication. It explicitly separates the whole-layer certificate from local wall rigidity. A/B exact commutation, bandwidth, separated radial construction and full spectral tails certify the ellipsoid hypotheses; they are not axioms of the abstract criterion.

The main accepted statement is T_ell: any positive ellipsoid axes, any original real k>0 and real unit d, and any TASK-defined smooth CB competitor, with equality of the complete complex far field for that same coefficient-one plane, imply equality of obstacles. Strict triaxial and oblate are its new coverage; sphere and prolate have the exact historical C139/C141 scope. General two-nonellipsoid CB remains unresolved. None of this turns the new criterion into an unconditional nonellipsoid theorem.

## E6. Author inputs, exact defect and correction

The authoritative extension selection and proposed countertest are the exact current user instruction preserved in INPUT_PROMPT.md, plus INPUT_FOLLOWUPS.md. The original fixed task and upgrade are data/c142.md and data/c142.refs/{TASK.md,UPGRADE_10H.md,START_AUTHORIZATION.md}; their exact bytes/hashes and staged remote bindings are retained in LINEAGE.json. UPGRADE_10H sections 4.1-4.2 authorize a single probe only after the main gate. data/c142.refs/MATH_NOTE.md remains a candidate note, not an accepted premise.

The coordinator Green note 001, SHA-256 6fa7478c3e4e3177c2e4fb81e03a4f11d08f759d206fa3ec4474a7454bef34a1, is author research about the ellipsoid Green interface. The extension kernels are rederived directly for x=c+a O z omega and bounded complex angles, with actual quartic sources. No ellipsoid recurrence is imported.

New data/c142.refs/COORDINATOR_EXTENSION_BOUND_002.md and its separate _ERRATUM.md are read and hashed without modification. The exact finite-angle budget is verified by differentiation in PROOF equation (6.5). The raw note's initial exponent i*q*a*z*(mu-1) has an extra a; the same note's parenthetical correction and the separate erratum specify i*q*z*(mu-1), q=ka. The extension uses only that dimensionally and algebraically correct phase, derived from the original plane. Our S is minus the normalized scattered field, whereas note 002's S is the scattered field: our H=P-S has positive right sides in (7.1), while H=P+S has two negative right sides. Either exact convention has product one. This is a sign convention, not a second physical problem.

No new source note, acceptance label, model consensus or backend launch metadata replaces a proof step. No path bound is promoted to a localized pole theorem.

## E7. Main acceptance versus extension review

Read records: results/c142/ACCEPTANCE.json, EXTENSION_GATE.json, review_001/ACTUAL_RESPONSE.json, REQUEST.json, REQUEST_BINDING.json, NATIVE_REQUEST_BINDING.json, NATIVE_RETURN_BINDING.json, NATIVE_VERIFICATION.json, FINAL_PACKET_BINDING.json and their source provisions. The main actual response says correct, with empty critical_errors and gaps. It is bound to request SHA-256 cc65e22c5894f42b836b9cd534ecc59fed58dbc4a9c3a9e96f552adfba3e7fba, actual-response SHA-256 caaeee74e939d792e0c97ae413acca1abd048b4781c5aa02524981bed385c421, native-verification SHA-256 777106a1c1534817a6d7dfd5565b0a77fb9bde1c45511a22f9d3dc8989539313, and native run 20261015T174455Z_bf98fee39a42. The request contains the frozen main proof verbatim. Its native prompt binding reports Windows-newline equivalence, not exact logical byte equality. Backend attestation is UNKNOWN; external launcher paths are recorded metadata and are not read by this author.

The extension has no independent response yet. BINDING_CHECK.json checks local bytes and request/return linkage; it is not a proof verifier. REVIEW_READY.json will freeze this extension for the coordinator's distinct native review with independent_acceptance=false. The sole author dispatches no roles, verifier, Horizon or publication.

<!-- END VERBATIM SOURCE 3 -->

### Source 4: C140 exact radial-domain definition

Verbatim source lines 153–157, commit c7189317c2cfe897a3077d80c41489dd2d02114f; original entire source SHA256 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0.

Source file: sources/C140/PROOF.md; exact included UTF-8 bytes 207; SHA256 80cdf5b3af714f64bb832b151a82574bdc39b28c1ec749d80a08c4479014455e.

<!-- BEGIN VERBATIM SOURCE 4 -->
## 2. Outgoing radial construction and combined monodromy

Set Omega=C\[-1,1]. This complex radial domain differs from the physical
focal segment. Its fundamental loop surrounds both regular singularities.


<!-- END VERBATIM SOURCE 4 -->

### Source 5: C140 complete Lemmas 5.1–5.2

Verbatim source lines 465–591 from that same fixed C140 source; paper_id local-C140; theorem_id Lemmas 5.1–5.2. This exposes the already declared carrying source, without adding a new hypothesis or conclusion.

Source file: sources/C140/PROOF.md; exact included UTF-8 bytes 6185; SHA256 445f8a46a4c6f15d53dcc3d2513aac5dbeeeefe4632a4b09630282d3edb8a4b6.

<!-- BEGIN VERBATIM SOURCE 5 -->
## 5. Every finite and infinite curve end is paid

### Lemma 5.1 — compact maximum comparison with the segment retained

Let C be a closed connected pure one-dimensional analytic subset of
C_eta x Omega_xi. Suppose |xi| is bounded on C over each bounded eta disk.
For a bounded base disk D, let K be the closure in C^2 of C over closure(D).
Then K is compact. Every point of K not in C has xi in [-1,1].

Suppose F is holomorphic on a neighborhood of the actual portion of C
under consideration, extends continuously to K, and |F|<=b0 on both the
base-circle portion and every added segment end. Then |F|<=b0 on C over D.

**Proof.** Local boundedness of xi gives compactness. Closedness inside
C x Omega shows that only the deleted segment can contain an added radial
point. If |F(p)|>b0, choose b'>b0 with 0<b'<|F(p)|. Let M_K bound
|eta|^2+|xi|^2 on K. Choose epsilon>0 with
epsilon M_K<log(|F(p)|/b'). The upper-semicontinuous function

    log|F|+epsilon(|eta|^2+|xi|^2),  log 0=-infinity,

attains a finite maximum away from zeros of F, added ends and the base circle.
On a nonconstant local parametrized analytic branch through that point,
log|F| is harmonic, while the other term has Laplacian
4epsilon(|eta'|^2+|xi'|^2). This is nonnegative and is not identically zero
on any branch disk. An interior maximum would make the pullback constant,
a contradiction. A ramified parametrization may have derivative zero at its
center, but not identically on a neighborhood. Vertical branches are covered
by the xi' term. ∎

The local branch facts used here are the precise elementary analytic-set
construction reconstructed in C139_PROOF.md §2.2: near each point a proper
analytic set in a complex surface has finitely many nonconstant local
parametrizations of each one-dimensional component, obtained from
Weierstrass root polynomials, finite local monodromy and removable bounded
roots after a power substitution. The one-dimensional part is closed and
pure, and its connected components are closed analytic subsets. No finite
global sheet count or proper projection is asserted. See DEPENDENCIES.md
for the complete imported statement and fixed local binding.

### Lemma 5.2 — constant radial coordinate for curves through xi>1

Suppose the C of Lemma 5.1 satisfies, for q>0 and L>=qr with r>=4,

    |Im(q(eta-1)xi)|<=L(1+|eta|).                         (5.1)

If C contains a point with real xi=b>1, then xi is constant on C.

**Proof: global radial bound with nonzero endpoint costs.**
For R>1 put L_R=L(R+2), g=q(eta-1)xi and, over |eta-1|<=R,

    F_R=tanh(pi g/(8L_R))/(eta-1),
    F_R(1,xi)=pi q xi/(8L_R).                            (5.2)

On the curve, (5.1) implies |Im g|<=L_R. The tanh argument has imaginary
part at most pi/8, so no pole occurs near this compact curve portion and
|tanh|<=1 there: use
|tanh(x+iy)|^2=(sinh^2x+sin^2y)/(sinh^2x+cos^2y).
The apparent singularity at eta=1 is removable, since F_R is xi times an
analytic function of g. On the base circle, |F_R|<=1/R.

At every added end xi is in [-1,1]. Thus
|pi g/(8L_R)|<=pi q R/(8L_R)<=pi/32<1/2.
The elementary estimate |tanh w|<=2|w| for |w|<=1/2 gives

    |F_R|<=pi q/(4L_R)<=1/R                             (5.3)

there, also at eta=1. For completeness the elementary estimate follows
from |sinh w|<=sinh|w| and
|cosh w|>=1-(cosh|w|-1)=2-cosh|w|:
sinh s/(2-cosh s)<=2s for 0<=s<=1/2. One may bound
sinh s/s<=sinh(1/2)/(1/2)<11/10 and 2-cosh s>4/5 to obtain it.
The segment's nonzero xi is retained in (5.3); neither xi nor the field
has been assigned zero.

F_R is continuous on the compact K from Lemma 5.1: its poles avoid the
actual curve by (5.1) and avoid the added segment ends by the displayed
small-modulus bound. The lemma now gives |F_R|<=1/R over the whole disk.
At a fixed curve point let R tend to infinity. The tanh Taylor expansion
at zero, including the removable eta=1 value, yields

    |xi|<=8L/(pi q)=:R_bar.                              (5.4)

This rules out every infinite radial end without assuming a proper
projection or an algebraic curve.

**Proof: floor envelope and all remaining finite ends.**
Define on the entire eta plane

    u(eta)=log max(1,sup{|xi|:(eta,xi) in C}),             (5.5)

where an empty fiber contributes 1. It is finite, nonnegative and bounded
above by log R_bar. Whenever the supremum exceeds 1, a maximizing sequence
has an attained limit inside Omega: its modulus excludes the deleted segment.
For eta_j tending to eta, a positive limsup of u similarly has a limiting
actual fiber point. If the limsup is 0, nonnegativity suffices.
Therefore u is upper semicontinuous, including at empty fibers.

Let h be harmonic on a neighborhood of a closed disk, with u<=h on its
circle. Since u>=0, the harmonic minimum principle gives h>=0 in the disk.
Choose a holomorphic H with Re H=h. Apply Lemma 5.1 to

    F=xi exp(-H(eta)).

On the base circle |F|<=1. At an added segment end,
|F|<=exp(-h)<=1 because |xi|<=1. Consequently all actual fiber values
satisfy |xi|<=exp(h), and the floor 1 does too. Thus u<=h throughout.
For h harmonic in the disk and continuous on its closure, replace h by
h(center+s(eta-center)) plus the uniform boundary error, 0<s<1, and let
s increase to 1. These functions extend past the original disk and converge
uniformly to h. This proves full harmonic comparison, hence subharmonicity
of the finite upper-semicontinuous u.

A bounded-above subharmonic function on C is constant. The precise
one-variable fact is recalled in C139_PROOF.md §2.5: any positive mass of
its nonnegative distributional Laplacian would force logarithmic growth
of circle means by the Jensen/Riesz formula; zero mass leaves a harmonic
function bounded above, hence constant. Here the constant is positive
because the given fiber has b>1.

Take an attained fiber maximum xi_* with |xi_*|=exp(u)>1. The holomorphic
coordinate xi has this global maximum modulus on C. The maximum modulus
principle makes xi=xi_* on every local branch through a point with that
value. By the finite local branch description the locus {xi=xi_*} is
relatively open, and it is closed. Connectedness makes it all of C.
The original point forces xi_*=b. ∎


<!-- END VERBATIM SOURCE 5 -->

### Source 6: C139 complete local analytic-set construction

Verbatim section 2.2, source lines 88–95; commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848; entire source SHA256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a; paper_id local-C139.

Source file: sources/C139/PROOF.md; exact included UTF-8 bytes 1971; SHA256 f6834cc05b5f855a373a40a17931cd413289d726a55fc02de6d83e00fbbe62c6.

<!-- BEGIN VERBATIM SOURCE 6 -->
### 2.2 Closed pure analytic curve carrying the germ

Let Z={W_A=W_A^sharp=0} in M=C_μ×C*_t (the order of coordinates here is μ,t). It is closed analytic and has no two-dimensional component, since W_A is nonzero somewhere: for example W_A(t,0)→1 along real t→∞.

The local analytic-set facts used here are supplied with their construction in C138 §4. A nonzero defining holomorphic f near a point can be put in coordinates (u,v) such that f(0,v) is not identically zero. Choose a small v-circle enclosing just its root at 0. For small u, the argument principle fixes a finite root count. Contour integrals of v^j f_v/f and Newton identities give a monic polynomial in v with holomorphic u-coefficients and those roots. Removing repeated factors over the field of meromorphic u-germs and shrinking the base disk leaves distinct roots on the punctured disk, with finite monodromy. A finite power substitution u=w^m makes each monodromy cycle single-valued. The root is bounded and tends to 0, so it extends holomorphically to w=0. The resulting finitely many nonconstant disks w↦(w^m,v(w)) exhaust the local zero set of f. Restricting the other defining functions to these disks either retains the entire branch or leaves only an isolated zero after shrinking.

Consequently Z's one-dimensional part Z_1 is relatively closed, analytic and pure one-dimensional. It is locally connected; at each of its points a sufficiently small representative consists of finitely many branches through that point. A connected component C of Z_1 is therefore relatively open and closed in Z_1, locally a union of all the branches through each of its points, and closed analytic in M. It is pure one-dimensional. A nonconstant common-zero germ lies in Z_1 and its connected representative lies in one such C. This construction requires finitely many branches locally, not finitely many sheets globally. It does not claim closedness in all of C² or analytic structure at t=0.


<!-- END VERBATIM SOURCE 6 -->

### Source 7: C139 exact envelope and planar Liouville source

Verbatim section 2.5, source lines 129–145, from that same fixed source. It is included for the explicit reference made inside C140 Lemma 5.2; the current proof does not acquire new sphere premises from this appendix.

Source file: sources/C139/PROOF.md; exact included UTF-8 bytes 2475; SHA256 fa7259e35050528aadb53740c27dcb30013dae9eac802e850f6e4bec5c254ef6.

<!-- BEGIN VERBATIM SOURCE 7 -->
### 2.5 Fiber envelope, maximum and constant radius

Define on the entire μ-plane

    r(μ)=sup({|t|:(μ,t)∈C}∪{0}),
    u(μ)=log r(μ), log 0=−∞.

A positive fiber supremum is attained: (13) bounds a maximizing sequence, and a limit with nonzero modulus remains in C. Similarly, for μ_n→μ_0, any positive limsup of r(μ_n) is attained in the limit by a nonzero fiber point over μ_0. Hence r, and therefore u, is upper semicontinuous, also at empty fibers where r=0. The function u is bounded above by log(8L/π) and finite somewhere because C is nonempty.

If h is harmonic on a neighborhood of a closed disk and u≤h on its boundary, take a holomorphic H with Re H=h on a slightly larger disk. Apply the compact comparison to F=t exp(−H(μ)), which is zero at every added center end. Its boundary modulus is at most 1, so u≤h throughout the disk. For h only harmonic in the disk and continuous on its closure, dilate its argument toward the center by 0<s<1 and add the uniform error of this dilation. These harmonic majorants extend past the original boundary and converge uniformly to h. The same comparison follows by taking s↑1.

Thus u satisfies the full harmonic-comparison criterion for a subharmonic function on C. This criterion permits the value −∞: decreasing continuous boundary majorants, after lower truncation, give the sub-mean inequality by their Poisson extensions and monotone convergence. An upper-semicontinuous locally upper-bounded function with these inequalities, not identically −∞, is subharmonic. A bounded-above subharmonic function on the entire plane is constant: positive mass of its nonnegative distributional Laplacian in any fixed disk would force logarithmic growth of its large-circle means by the Jensen/Riesz formula; zero mass leaves a harmonic function bounded above, hence constant. Since u is finite somewhere, its constant is finite. Write r_0=exp(u)>0.

Take an attained maximum (μ_*,t_*) with |t_*|=r_0. The coordinate t has global modulus at most r_0 on C. On every local branch through any point where t=t_*, the maximum modulus principle makes it constant t_*. The set {t=t_*} in C is closed and, by the finite local branch description, also open. It is nonempty, so connectedness gives t=t_* on C.

This checks in particular that empty fibers and arbitrary center ends were not discarded from the envelope, and that a maximum on one branch was not silently propagated to unrelated branches.


<!-- END VERBATIM SOURCE 7 -->

### Source 8: Original C142 ACTUAL_RESPONSE

Fixed commit f4788f132341cad3e94de5e98ab789add29b72bb; final_001/files/math/extension/review_001/. Native original run 20261015T183053Z_461eca6eceb8. This is only the original criterion/extension review, not acceptance of the present theorem.

Source file: sources/C142/review_001/ACTUAL_RESPONSE.json; exact included UTF-8 bytes 3015; SHA256 f8d7cb47c783e285e35f4de1b323f99ac023c99366142b1eb3377184de7299a3.

<!-- BEGIN VERBATIM SOURCE 8 -->
{
  "verification_report": {
    "summary": "Both extension claims were checked separately, in the submitted mathematical order, and no critical error or gap was found.\n\nT_quartic_product is proved for every fixed a>0, real c, real orthogonal O, real k>0, real unit d, epsilon in (0,1], and 0<R<rho_epsilon. The geometry establishes a bounded nonempty strictly convex real analytic obstacle with connected smooth full boundary, connected exterior, and unequal axial and diagonal radii excluding an ellipsoid. The fixed outgoing foundation and collar lift bound the two actual physical traces. The signed normalization V=-exp(-ik d.c)u^s, q=ka, exterior double-layer-minus-single-layer formula, physical normals and surface factors are consistent. The common square-root branch gives holomorphic source kernels with the required Sobolev bounds; conjugation supplies both amplitude estimates on the same connected angular neighborhood. Far-exterior identity legitimately identifies these germs with hypothetical H and its full reflection. Two real wall parameters give the common complex wall before restriction to the ruling. The nonzero fourth-order coefficient, four simple branch zeros and order-four pole are correct. The right-half-plane logarithm carries the local common-zero germ to the positive tail, where |Lambda|<=1. There the exact original phases give A A^sharp=1, contradicting |A A^sharp|<=C_epsilon^2/z^2. The full-ray maximum |Lambda|^4=1/2+1/(8epsilon), attained at z=sqrt(2), and the stated Hermitian angular norm bound are correct.\n\nT_reference_criterion is proved conditionally under C0-C4. The full phase and all-Q amplitude hypotheses supply precisely the bounded-radius and phase estimates required on both legal ruling lines. The compact-cut carrying proof retains all segment ends and treats ramification without assuming proper projection. Actual field comparison is confined to the infinity-accessible fluid component. Dense nonzero-Neumann points, two-parameter wall complexification and both rulings reduce accessible patches to whole coordinate layers. C4 is invoked only after that reduction and remains an independent whole-layer exclusion. Positive distance from the exceptional set then closes the entire connected boundary, and the material argument gives D=K. The separate ellipsoid energy certificate and spherical threshold are consistent with their supplied carrying proofs.\n\nThe required local C048, C139, C140 and C142 carrying texts were read and their supplied hashes matched. The preserved author-note scale typo is explicitly corrected and is not used in the proof. This verdict concerns only these two extension claims: it does not re-adjudicate frozen T_ell, establish quartic single-incidence uniqueness or nonuniqueness, locate a singularity, exclude alternative continuation domains, or assert uniform source or inverse bounds as epsilon tends to zero.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

<!-- END VERBATIM SOURCE 8 -->

### Source 9: Original C142 NATIVE_VERIFICATION

Fixed commit f4788f132341cad3e94de5e98ab789add29b72bb; final_001/files/math/extension/review_001/. Native original run 20261015T183053Z_461eca6eceb8. This is only the original criterion/extension review, not acceptance of the present theorem.

Source file: sources/C142/review_001/NATIVE_VERIFICATION.json; exact included UTF-8 bytes 3013; SHA256 e55c315288a2c3c6448656a738850490a37fcdbdcd612a54a755cb0132ab1cde.

<!-- BEGIN VERBATIM SOURCE 9 -->
{
  "verification_report": {
    "summary": "Both extension claims were checked separately, in the submitted mathematical order, and no critical error or gap was found.\n\nT_quartic_product is proved for every fixed a>0, real c, real orthogonal O, real k>0, real unit d, epsilon in (0,1], and 0<R<rho_epsilon. The geometry establishes a bounded nonempty strictly convex real analytic obstacle with connected smooth full boundary, connected exterior, and unequal axial and diagonal radii excluding an ellipsoid. The fixed outgoing foundation and collar lift bound the two actual physical traces. The signed normalization V=-exp(-ik d.c)u^s, q=ka, exterior double-layer-minus-single-layer formula, physical normals and surface factors are consistent. The common square-root branch gives holomorphic source kernels with the required Sobolev bounds; conjugation supplies both amplitude estimates on the same connected angular neighborhood. Far-exterior identity legitimately identifies these germs with hypothetical H and its full reflection. Two real wall parameters give the common complex wall before restriction to the ruling. The nonzero fourth-order coefficient, four simple branch zeros and order-four pole are correct. The right-half-plane logarithm carries the local common-zero germ to the positive tail, where |Lambda|<=1. There the exact original phases give A A^sharp=1, contradicting |A A^sharp|<=C_epsilon^2/z^2. The full-ray maximum |Lambda|^4=1/2+1/(8epsilon), attained at z=sqrt(2), and the stated Hermitian angular norm bound are correct.\n\nT_reference_criterion is proved conditionally under C0-C4. The full phase and all-Q amplitude hypotheses supply precisely the bounded-radius and phase estimates required on both legal ruling lines. The compact-cut carrying proof retains all segment ends and treats ramification without assuming proper projection. Actual field comparison is confined to the infinity-accessible fluid component. Dense nonzero-Neumann points, two-parameter wall complexification and both rulings reduce accessible patches to whole coordinate layers. C4 is invoked only after that reduction and remains an independent whole-layer exclusion. Positive distance from the exceptional set then closes the entire connected boundary, and the material argument gives D=K. The separate ellipsoid energy certificate and spherical threshold are consistent with their supplied carrying proofs.\n\nThe required local C048, C139, C140 and C142 carrying texts were read and their supplied hashes matched. The preserved author-note scale typo is explicitly corrected and is not used in the proof. This verdict concerns only these two extension claims: it does not re-adjudicate frozen T_ell, establish quartic single-incidence uniqueness or nonuniqueness, locate a singularity, exclude alternative continuation domains, or assert uniform source or inverse bounds as epsilon tends to zero.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
<!-- END VERBATIM SOURCE 9 -->

### Source 10: Original C142 FINAL_PACKET_BINDING

Fixed commit f4788f132341cad3e94de5e98ab789add29b72bb; final_001/files/math/extension/review_001/. Native original run 20261015T183053Z_461eca6eceb8. This is only the original criterion/extension review, not acceptance of the present theorem.

Source file: sources/C142/review_001/FINAL_PACKET_BINDING.json; exact included UTF-8 bytes 1889; SHA256 0f1cb63f9cec0334e0ff15eb380c15442d914ead05a6023da18afe73a78d3fae.

<!-- BEGIN VERBATIM SOURCE 10 -->
{
  "at": "2026-10-15T18:39:41.797294+00:00",
  "request_sha256": "2893a792ac8788c7c5e90ed965230dbcd76eb2880cf435d72afa7f477f6ec55f",
  "verdict": "correct",
  "critical_errors": [],
  "gaps": [],
  "files": [
    {
      "file": "STATEMENT.md",
      "bytes": 3369,
      "sha256": "8321c2c941ce7d7d640d1c7ff8ce120a578b8cd914b92f61d13adf58cfd65ef5",
      "current_sha256": "8321c2c941ce7d7d640d1c7ff8ce120a578b8cd914b92f61d13adf58cfd65ef5",
      "unchanged": true
    },
    {
      "file": "PROOF.md",
      "bytes": 23650,
      "sha256": "9e4e9ff4c18b0050ec0a044b362db04a9ba5f0578cb59afdc860635d79ac4831",
      "current_sha256": "9e4e9ff4c18b0050ec0a044b362db04a9ba5f0578cb59afdc860635d79ac4831",
      "unchanged": true
    },
    {
      "file": "DEPENDENCIES.md",
      "bytes": 12216,
      "sha256": "784543fe7b015df336e66b041de3a3f9fc54dba3a2091600a8c17fd558156669",
      "current_sha256": "784543fe7b015df336e66b041de3a3f9fc54dba3a2091600a8c17fd558156669",
      "unchanged": true
    },
    {
      "file": "TRANSFERABLE_CRITERION.md",
      "bytes": 19794,
      "sha256": "80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7",
      "current_sha256": "80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7",
      "unchanged": true
    },
    {
      "file": "ACTUAL_FIELD_AND_SCOPE.md",
      "bytes": 4254,
      "sha256": "214fd542ac57ae819c5fc1d77e8e1aa72f208216f066d075d7c9dd9b168d77b5",
      "current_sha256": "214fd542ac57ae819c5fc1d77e8e1aa72f208216f066d075d7c9dd9b168d77b5",
      "unchanged": true
    },
    {
      "file": "SOURCE_COUNTERCHECKS.md",
      "bytes": 6678,
      "sha256": "704ead077af57afc88effafbb866d6ced31692958ba69f5811c5193845ad9861",
      "current_sha256": "704ead077af57afc88effafbb866d6ced31692958ba69f5811c5193845ad9861",
      "unchanged": true
    }
  ]
}

<!-- END VERBATIM SOURCE 10 -->

### Source 11: Original C142 NATIVE_RETURN_BINDING

Fixed commit f4788f132341cad3e94de5e98ab789add29b72bb; final_001/files/math/extension/review_001/. Native original run 20261015T183053Z_461eca6eceb8. This is only the original criterion/extension review, not acceptance of the present theorem.

Source file: sources/C142/review_001/NATIVE_RETURN_BINDING.json; exact included UTF-8 bytes 401; SHA256 5f196707aa373e5369133152aee50bc2cf2b01509c370e6d21eb08149b68db57.

<!-- BEGIN VERBATIM SOURCE 11 -->
{
  "at": "2026-10-15T18:38:34.356751+00:00",
  "native_run_id": "20261015T183053Z_461eca6eceb8",
  "native_verification_sha256": "e55c315288a2c3c6448656a738850490a37fcdbdcd612a54a755cb0132ab1cde",
  "request_sha256": "2893a792ac8788c7c5e90ed965230dbcd76eb2880cf435d72afa7f477f6ec55f",
  "verdict": "correct",
  "actual_native_return": true,
  "HTTP_used": false,
  "semantic_match": true
}

<!-- END VERBATIM SOURCE 11 -->

