# C003 — actual torus symmetry constrains a complete second wall

AUTHOR_RESEARCH. This independently derived analytic step concerns EXACTLY A001's actual field. It does not assert a second wall exists or promote a local toy exclusion into CB uniqueness. The original h<1/(2k) collar is already rejected by M003 and is not reopened here.

## 1. Fixed actual source and exact symmetries

Use A001's orthonormal axes d,b,a, with b=a cross d, and fixed original p=exp(ik d.x). The material is

    A={ (rho-3/k)^2+z^2 < 1/k^2 },
    x=rho(cos(phi)d+sin(phi)b)+z a.

Let R_a reflect z to -z and R_b reflect the b coordinate to its negative. Each is an orthogonal reflection preserving A, the ENTIRE exterior G_A, and p pointwise. Thus U_A composed with either reflection satisfies the same complete exterior Dirichlet problem; its scattered part remains outgoing. Exterior uniqueness gives

    U_A(R_a x)=U_A(x),       U_A(R_b x)=U_A(x) on ALL G_A.       (C3.1)

This uses the actual unit-plane source. Rotations about a do not preserve p, and no rotational symmetry of U_A is asserted. No Fourier modes have been removed.

## 2. Statement with the exact critical-set alternative

Let B be a bounded smooth connected material with connected whole boundary Sigma and connected exterior, with closure(A) strictly inside B. Require Sigma wholly in true G_A, and suppose U_A=0 on ALL Sigma. No star-shapedness, normal graph, toroidal topology, analyticity of Sigma, or smallness is assumed. Put

    q=partial_nuB U_A on Sigma,
    C={x in Sigma:q(x)=0},      R=Sigma minus C.

Then the following implications hold for EACH of R_a,R_b.

1. If R is connected and contains a point fixed by the reflection, then the reflection preserves Sigma and B.
2. In particular, if C is finite (including empty), BOTH reflections preserve Sigma and B.

Consequently a complete nested zero wall which breaks either actual field reflection must have an infinite actual critical-normal set. More precisely, either its regular part is disconnected or every intersection with that reflection plane is critical. This is a necessary structural alternative, not an exclusion of such critical walls. A nonrotational wall can satisfy both reflections and is NOT excluded.

## 3. Local sheet identification without physical continuation through solid

At x in R, U_A=0 along Sigma implies grad U_A=q nu_B, since every tangential derivative of its zero trace vanishes. Choose a constant complex c, depending only on this local point, with Re(c q)!=0. The real function f=Re(c U_A) is smooth and has nonzero gradient there. Its zero set is a unique smooth hypersurface in a sufficiently small neighborhood by the ordinary real implicit-function theorem.

Every smooth two-dimensional zero sheet of U_A passing through x is locally an open part of this same f=0 hypersurface. To see this explicitly, its tangent lies in ker df and has the same dimension; projection to the IFT base coordinates has invertible differential, so its local graph must equal the unique graph for f=0. This does not assume that the entire f=0 sheet is a complex zero sheet.

Both Sigma and its reflected copy lie inside G_A and consist of complex zeros by (C3.1). Whenever they intersect at a point of R, the preceding argument identifies their local sheets. All fields used here are values of the SAME known U_A in its own true fluid; none is continued into A or an opponent solid.

## 4. Propagation on the whole regular part

Fix one reflection S. The set R intersect S(Sigma) is relatively closed in R because S(Sigma) is compact. It is relatively open by the local sheet identification. It is nonempty if R contains a point fixed by S. Hence, when R is connected, R is contained in S(Sigma).

The regular part R is dense in Sigma. Otherwise q would vanish on a nonempty open patch of Sigma, as would U_A. Since Sigma lies entirely in true fluid, zero extension of one side of the existing solution across this smooth patch has no value or normal jump. It is a weak homogeneous Helmholtz solution across the patch, hence smooth and identically zero on its open zero side; unique continuation would make U_A zero near the patch and then throughout connected G_A. This contradicts p plus an O(1/r) scattered field. Thus C has empty relative interior. Taking closure gives Sigma contained in S(Sigma), and applying S gives equality.

The equality of boundaries also gives equality of the bounded materials. For a bounded connected one-sided smooth material with connected boundary, its exterior is the unbounded side and its material is the bounded side. Equivalently two regular open bounded domains with the same complete boundary and the specified connected sides cannot choose different sides locally without violating connectedness. Therefore S(B)=B.

## 5. Why finitely many critical points cannot enable symmetry breaking

A connected smooth two-dimensional closed surface remains path connected after finitely many points are removed: modify a path locally by small arcs in surface coordinate disks to avoid those points. Hence finite C implies R is connected.

For either reflection plane Pi, A intersects Pi in a nonempty open planar set; closure(A) subset B makes B intersect Pi nonempty and open in Pi. It is bounded. The boundary in Pi of any nonempty bounded planar open set is infinite. For instance choose an interior point and its small contained disk; in every planar radial direction the bounded set has a first exit, and these exits occur on distinct rays. Every such planar boundary point is in Sigma intersect Pi. Thus finite C cannot contain all of Sigma intersect Pi, and R has a fixed point. Section 4 applies to both reflections.

No lower bound on q is assumed in this finite-critical-set version. Critical points are retained, not divided out. Infinite critical sets, branch changes through critical curves, and disconnected regular sheets remain genuine alternatives.

## 6. Interface with the proposed complete real-wall construction

If a candidate complete COMPLEX zero wall is produced using the task's global real-wall chart with Re(eta grad U_A.nu_0)>=kappa>0, then grad U_A cannot vanish anywhere on it. Since tangential derivatives vanish on a complex zero wall, q is nowhere zero. Its eventual matched wall must therefore inherit both reflections, even if the test multiplier or its parameterization was not symmetric. This is a necessary property of a completed match; it does not show a real-component wall exists or impose symmetry on an unmatched real wall.

The remaining reflection-symmetric but nonrotational case allows arbitrary dependence on both torus angles consistent with alpha -> -alpha and phi -> -phi. A001's high-m symmetric-wall exclusion cannot be applied to that larger class. Neither C3.1 nor the sheet argument creates new illumination data.

## 7. Dependencies, cost, limits, reproduction

Dependencies are actual forward uniqueness (mandatory source04 section2 states its full Green/radiation/continuation argument), the elementary real implicit-function theorem, connectedness, zero-Cauchy patch uniqueness (the zero-extension argument is given above), and the elementary path/planar facts explicitly proved here. No external paper or previous verdict is a premise. This is an exact full-field statement: no tail bound or numerical cost is discarded because no series is truncated. The argument is qualitative and gives no quantitative bound on critical-set size, normal amplitude, reach, phase residual or nonlinear correction.

Nearest-prior screen: C081 B4 and its foundations were read FULL for phase/topology context; their phase-period theorem does not supply this particular two-reflection application. This is not a complete prior/novelty audit. Worldwide and full-corpus novelty UNKNOWN. C033 exposed-parabola T1–T3, C120 high-flux selected direction, and the old high-m rotational theorem are not carrying premises and are not reproved here.

FIRST OPEN APPLICATION ARROW: obtain source-specific information on the actual torus U_A's complete nonrotational zero sheets (including their critical sets), sufficient to construct or exclude a legal second wall. The symmetry alternative alone does not do so.

Reproduction: check the two reflections preserve BOTH A and p; apply complete exterior uniqueness; use the local IFT only at grad U_A!=0; propagate via the open-and-closed regular intersection; handle finite critical sets by the two elementary topology arguments. General disjoint/nonnested CB has not been reduced to this nested statement. Full CB/SC remains unresolved.
