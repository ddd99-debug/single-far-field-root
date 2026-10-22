started_at_utc: 2026-10-21T11:18:04.610258+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a15e2e-c47e-70e2-90a2-a9a2e2eead96
--------
user
Run_id: 20261021T111804Z_b9f9b472a69e. Statement: # Complete exposed-contact and N/X entrance for the original CB pair

Fix a real number k>0 and a unit vector d in R^3 before choosing any obstacles, and set p(x)=exp(ik d dot x), with coefficient exactly one. For j=1,2 let D_j be a nonempty bounded open subset of R^3 with path-connected material, complete connected compact embedded one-sided C-infinity boundary Gamma_j=boundary(D_j), and connected own exterior G_j=R^3 minus closure(D_j). Here one-sided means that near every boundary point the material and its exterior occupy the two sides of one smooth embedded graph. No restriction on handles or genus is imposed.

Let U_j=p+s_j be the actual sound-soft total field on its complete own exterior: U_j is locally H^1 up to Gamma_j, (Delta+k^2)U_j=0 in G_j, U_j=0 on all of Gamma_j, and s_j is outgoing. Use the full complex far-field normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4 pi r)+O(r^-2)
for omega in the unit sphere, and assume F_1(omega)=F_2(omega) for every omega. Let nu_j be the unit normal from D_j into G_j and let q_j=partial_nu_j U_j be the actual fluid-side normal source.

Let E be the unbounded connected component of G_1 intersect G_2. Define
    B=Gamma_1 intersect Gamma_2 intersect boundary(E),
    T={x in B: nu_1(x) cross nu_2(x) is nonzero}.
Define C to be the set of x in B for which a neighborhood has coincident original walls, coincident material sides, and a common local exterior half-neighborhood contained in E.

The following conclusions hold.

1. U_1=U_2 on E. The exposed intersection is the disjoint union B=C union T. An exposed contact with nu_1=nu_2 belongs to C; an exposed contact with nu_1=-nu_2 is impossible. The set C is relatively open and closed in each complete Gamma_j, so its common patches propagate to complete connected boundary components of both obstacles. In this CB class C nonempty implies D_1=D_2. Consequently a distinct original pair has C empty and B=T.

2. T is a compact smooth embedded one-dimensional manifold without boundary, possibly empty. It is therefore a finite disjoint union of smooth embedded circles. For each connected circle K in T, the angle
    theta_K=arccos(nu_1 dot nu_2)
is constant on K and belongs to pi Q intersect (0,pi). The opening of the tangent common-fluid wedge is
    alpha_K=pi-theta_K,
so alpha_K/pi is also rational and lies in (0,1). The two exclusive-fluid tangent sectors each have opening theta_K, while the common-material tangent sector has opening alpha_K.

More precisely, at every x in T there is a smooth local coordinate box V with coordinates (a,b,t), where Gamma_1={a=0}, Gamma_2={b=0}, G_1={a>0}, and G_2={b>0} inside V. The whole local common-fluid quadrant {a>0,b>0} is contained in E. Hence the two actual fields glue to a smooth Helmholtz solution on V intersect (G_1 union G_2), and for every Cartesian multiindex beta their complete actual one-sided boundary derivatives satisfy
    partial^beta U_1(x)=partial^beta U_2(x).
In particular grad U_1(x)=grad U_2(x)=0 and q_1(x)=q_2(x)=0. These assertions hold all along every circle. A sufficiently small neighborhood of each whole circle can be chosen so that all its common-fluid points lie in E.

3. The original materials intersect: D_1 intersect D_2 is nonempty. If D_1 and D_2 are distinct, exactly one of the following alternatives holds.

(N) T is empty and, after exchanging the original labels if necessary,
    closure(D_-) is compactly contained in D_+.
Here D_- and D_+ are exactly D_1 and D_2 in some order; no union, intersection, filled obstacle, hybrid, or replacement pair occurs. In this case E=G_+ and the original whole boundaries are disjoint.

(X) T is nonempty and is the finite collection of exposed constant-rational-angle circles described in part 2, with exactly its actual-domain and jet conclusions.

For avoidance of an unintended domain extension, all identifications of the two actual fields are confined to E and the stated local overlaps already proved to lie in E. No equality of U_1 and U_2 on a hidden bounded component of G_1 intersect G_2 is asserted. There is no assertion that hidden intersections are transverse or have finitely many components. No PDE field is assigned to common material; smooth extensions used for finite Taylor arguments are not Helmholtz continuations through material. Neither alternative (N) nor (X) is excluded here. No orthogonal circle, analytic wall, Taylor convergence, absence of resonance, extra illumination, or CB/SC uniqueness is concluded.
. Proof:
# Proof of the complete original-pair entrance

## 0. Exact dependencies and proof sources

The mathematical predecessors are the accepted native facts
    2c98210dc59fde04
and
    4cd51a75ed22d09d.
Only their following exact portions are used.

Fact 2c98210dc59fde04, part 1 and its opening hypotheses, supplies smoothness of each actual field up to its own complete smooth wall and finite full boundary order at every wall point for every real field Im(exp(-i vartheta)U_j), for each real constant vartheta. Taking vartheta=-pi/2 gives finite order for Re U_j. It imposes no material or boundary connectedness, so the present CB obstacles satisfy its assumptions. We do not redo its boundary-frequency proof or assume that an arbitrarily selected low-order coefficient is nonflat.

Fact 4cd51a75ed22d09d, part 1, supplies U_1=U_2 on the unbounded common-fluid component E for the present same fixed coefficient-one plane and complete FF4 data. Its hypotheses allow the current smooth CB pair. No equality on a hidden component, zero-extension H^2 assertion, or source deletion is taken from it.

The proof technique for exposed contact is from the historical source
C033_COMPLETE, "Complete carrying exposed-contact dependency / Exposed component rigidity for the original physical pair", at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md,
fixed repository commit 5afeef3da02a27edf671e3b35f90083fd504ec03,
SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c.
Its selected assertions 1--3 state: for the same complete sound-soft data, exposed equal-normal contact is local same-side common wall, exposed opposite-normal contact is impossible, common exposed patches propagate to complete boundary components, and the remaining exposed intersection is a finite union of constant-rational-angle transverse circles. Its proof Lemmas A--E are reconstructed in Sections 2--5 below. The source itself and its historical verdict are not premises.

The topology and disjoint-field mechanism were read in historical source C044, "Actual component recombination and nested-pair reduction" (S.md), and "New topology, whole-field construction and source proof" (N.md), at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/.
Both are at the same fixed commit. Their SHA256 values are respectively
f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7
and
bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6.
The precise source assertion used as a guide is C044(A): if T is empty, the union of a general original pair is exhausted by finitely many separated complete outer original material components, and each other original component lies strictly inside one of them or is that same component. C044(B),(D) then exclude disjoint original materials by actual-field gluing. For the present CB hypotheses Sections 6--8 give a direct proof on the original pair. No general component-recombination theorem, newly constructed obstacle, or unverified source assertion is invoked as a black box.

All other steps are proved in this proof. No external published theorem is used to import a missing contact, nesting, or uniqueness assertion.

## 1. Elementary domain facts and the finite Taylor input

Put Omega=G_1 intersect G_2. Since the obstacles are bounded, Omega contains the exterior of some ball, a connected set. Every unbounded component of Omega meets that set, so E is its unique unbounded component. Components of an open subset of R^3 are open: a small ball about any of their points stays in the open set and in the same component. In particular E is open, nonempty, and proper. It is proper because it misses the nonempty open D_1. Thus boundary(E) is nonempty; otherwise E would be both open and closed in connected R^3.

One has
    boundary(E) subset Gamma_1 union Gamma_2.                 (1)
Indeed, a point off both walls either lies inside at least one open material, and then cannot be approached by E, or lies in Omega. In the latter case a connected small ball stays in Omega; if it meets E it lies in the same component E, making its center interior to E rather than a boundary point. This proves (1). Also no point of boundary(E) lies in the interior of either material.

A finite smooth extension across an own wall will be used only to compute Taylor polynomials. Here is an explicit construction adequate for every occurrence. Flatten the graph z=f(s), s in R^2, by t=z-f(s). For a function v(s,t) smooth for t>=0, and a fixed nonnegative integer M, choose real coefficients c_1,...,c_(M+1) satisfying
    sum_(ell=1)^(M+1) c_ell (-ell)^r=1,  0<=r<=M.
The coefficient matrix is a Vandermonde matrix on the distinct numbers -1,...,-(M+1), so it is invertible. For t<0 sufficiently small set
    v_ext(s,t)=sum_(ell=1)^(M+1)c_ell v(s,-ell t);
for t>=0 retain v. The displayed equalities match all normal derivatives through order M and, after tangential differentiation, all mixed derivatives of total order at most M. Thus this is a C^M extension on a smaller chart. It need not satisfy any PDE at t<0.

For u=Re U_j and a wall point translated to 0, fact 2c98210dc59fde04 supplies a least degree m>=1 with nonzero full Taylor term P_m. Choose the preceding finite extension with M>=m+1 when needed. The lower Taylor terms are zero, and differentiating the actual equation on the true side and taking boundary limits yields
    Delta P_m=0.                                            (2)
For m>=2 this follows by equating degree m-2 in Delta u+k^2u=0; for m=1 it holds for every linear polynomial. If the wall has tangent plane z=0 at 0, substitution of a smooth wall parametrization into the zero trace gives
    P_m(s,0)=0.                                             (3)
Only the finite jet is involved in (2),(3).

## 2. The accumulating-open-set tangent-sheet argument

We prove the local assertion needed for both tangencies. Let u be Re U_j in a graph chart with true fluid side z>f(s), zero trace on z=f(s), and let the contact point be (s,z)=(0,0). Let g be another smooth graph with
    f(0)=g(0)=0, Df(0)=Dg(0)=0.
There is no open set A in the s-disk, with 0 in its closure, such that
    g(s)>f(s),  u(s,g(s))=0  for every s in A.                (4)

To prove this, take the finite least degree m from Section 1 and a C^(m+1) extension u_ext. Define on a small full s-disk
    H(s)=integral_0^1 partial_z u_ext(s,f(s)+t(g(s)-f(s))) dt.
For s in A, the whole vertical segment from f(s) to g(s) is on the true solution side or its wall. The fundamental theorem of calculus gives
    (g(s)-f(s)) H(s)=u(s,g(s))-u(s,f(s))=0.
Its positive prefactor gives H=0 on the open set A. Consequently every derivative of H of order at most m-1 is zero on A and, by continuity and accumulation at 0, is zero at 0.

Since f(s),g(s)=O(|s|^2), the homogeneous term of degree m-1 of H is exactly
    partial_z P_m(s,0).                                     (5)
For detail, the derivative of the degree-m field term has degree m-1; its terms containing z acquire strictly higher s degree after substituting z=f+t(g-f)=O(|s|^2). Every higher field term contributes degree at least m, and every lower field term is zero. This proves (5), including m=1. Hence partial_z P_m(s,0)=0.

A harmonic polynomial with both its value and its normal derivative zero on z=0 must be zero. To verify this directly, write P_m=sum_r z^r h_r(s), with h_r=0 beyond its degree. Equations (2),(3),(5) give h_0=h_1=0 and
    (r+2)(r+1)h_(r+2)=-Delta_s h_r
for all nonnegative r. Induction makes every h_r zero, contradicting P_m nonzero. This proves the local assertion.

In particular no cone or thickness estimate on A, no lower bound on g-f, no division by a source amplitude, and no convergence of an infinite Taylor series was used.

## 3. Parallel exposed contact and common-wall propagation

Take x in B.

If nu_1(x)=nu_2(x), translate and rotate to x=0 and these normals equal to e_3. In a sufficiently small cylinder each D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Choose the cylinder so both graphs stay below a fixed interior top height and above its bottom. Its common exterior is
    z>max(f_1(s),f_2(s)).
It is connected: raise two points to that fixed height, join them horizontally there, and descend. It meets E because x is in boundary(E), so it is wholly contained in E.

At every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1. Approach it from this common exterior. Equality on E and the complete zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, Section 2 applied to Re U_1 is a contradiction. Exchanging the two indices in this argument also excludes accumulation of {f_1>f_2}. If f_1 and f_2 differed arbitrarily close to 0, an infinite subsequence of such differences would have one of these two signs. They therefore coincide on a smaller disk. The material sides agree, and the common exterior half-chart lies in E. Thus x belongs to C.

If nu_1(x)=-nu_2(x), take nu_1(x)=e_3, and write locally
    D_1={z<f(s)}, D_2={z>g(s)},
with f,g tangent to z=0 at the origin. The local common exterior consists of fibers f(s)<z<g(s) where g>f. Let A be the projection onto the s-disk of the portion of E in a small cylinder containing these graphs between its horizontal faces. The projection of an open set is open. Since x is in boundary(E), there are points of A tending to 0. For s in A the fiber (f(s),g(s)) contains a point of E and is a connected subset of Omega, so the entire fiber lies in E. Letting z increase to g(s) and using U_2's zero trace gives U_1(s,g(s))=0. Section 2, now applied to exactly this accumulating open A and Re U_1, is a contradiction. This uses only the fibers incident to E and makes no claim about inaccessible fibers.

Every exposed intersection is now either in C or has nonparallel normals. The definitions make C and T disjoint, proving B=C union T.

By definition C is relatively open in each Gamma_j. For relative closedness in Gamma_1 take x_l in C with x_l tending to x in Gamma_1. The sets Gamma_2 and boundary(E) are closed, so x lies in B. Smoothness of the normals and nu_1(x_l)=nu_2(x_l) imply nu_1(x)=nu_2(x). The proved same-normal argument puts x in C. This establishes closedness in Gamma_1. The identical sequence argument with Gamma_2 as the containing surface establishes closedness in Gamma_2. A relatively clopen set is a union of complete connected components. In the current class both complete boundaries are connected, so C nonempty forces
    Gamma_1=Gamma_2=C.

This equality of boundaries implies equality of the obstacles under the given connected-exterior hypotheses. The connected G_1 avoids Gamma_2 and lies in the disjoint union D_2 union G_2; it meets G_2 near infinity, so G_1 is contained in G_2. Applying this argument to connected G_2 and Gamma_1 gives the reverse inclusion. One-sidedness implies closure(G_j)=G_j union Gamma_j and D_j=R^3 minus closure(G_j), so D_1=D_2. Thus a distinct pair has no exposed common patch or exposed parallel tangency.

## 4. Local exposed transverse geometry, closedness, and compactness

At x in T choose smooth local wall defining functions a,b positive on G_1,G_2 respectively. Their gradients are independent at x. Add a coordinate t whose differential is nonzero along the intersection of their tangent planes. The inverse function theorem supplies a sufficiently small rectangular coordinate box V in (a,b,t). There the two walls are a=0 and b=0, and their only intersection is the t-axis a=b=0.

The common-fluid quadrant a>0,b>0 in this box is connected. Because x is exposed, it meets E, and therefore it is wholly contained in E. Every point of the local t-axis is in its closure and outside E, so is in boundary(E). Shrinking the box retains nonparallel normals throughout its axis. Consequently T in this box is the entire smooth open axis interval. This proves the local embedded-manifold assertion, with no local boundary.

For global closedness, take any convergent sequence x_l in T. Its limit x is in the closed set Gamma_1 intersect Gamma_2 intersect boundary(E), which is bounded. If its normals remain nonparallel then x is in T. Opposite limiting normals are forbidden by Section 3. If the limiting normals agree, Section 3 gives coincident walls on a neighborhood of x, in which there are no transverse intersection points; this contradicts x_l tending to x. Thus every limit lies in T. It is closed and bounded in R^3, hence compact. This is the step that excludes accumulation through either sort of tangency and accumulation onto a common boundary component; local transversality alone would not have proved it.

For completeness, finitely many connected interval charts cover this compact manifold, and every such chart lies in a single connected component. There are therefore only finitely many components. Each is a circle: the smooth unit vector field
    V_T=(nu_1 cross nu_2)/|nu_1 cross nu_2|
is tangent and never zero. On a compact component its integral curves exist for all real times. Each orbit is open by a one-dimensional flow chart, so connectedness forces one orbit to be the whole component. A nonperiodic orbit would give a bijective local diffeomorphism from R onto the component, hence a homeomorphism, contradicting compactness. Thus the orbit has a positive period; the closed subgroup of its periods is discrete because the flow is locally injective, and is LZ for some L>0. The induced map R/(LZ) onto the component is a bijective local diffeomorphism and gives a smooth circle. The original local submanifold charts give its embedded, rather than merely immersed, inclusion.

The neighborhoods V just constructed cover every circle. The common-fluid portion of each lies in E; their union is a neighborhood of the whole circle with the same property. If a metric tubular neighborhood is desired, compactness of the circle places a sufficiently small one inside this union. No conclusion about the geometry outside these exposed neighborhoods is used.

## 5. Complete jets and the constant rational angle

On the common-fluid quadrant from Section 4, U_1=U_2. Equality of all Cartesian derivatives holds there because both are smooth solutions on open own-fluid domains. At x on the local axis take a sequence from that quadrant to x. Smoothness up to each own wall gives
    partial^beta U_1(x)=partial^beta U_2(x)
for every multiindex beta. On V intersect (G_1 union G_2) the two fields therefore glue on their open overlap to a smooth solution of the same Helmholtz equation. They are not defined by this gluing in the common material.

Their zero wall traces imply grad U_j(x)=q_j(x)nu_j(x). The two gradients coincide, and independent real normals are also linearly independent over C, forcing q_1(x)=q_2(x)=0 and the common gradient to vanish.

To analyze the angle, use Re U_1 and its common finite jet with Re U_2. By fact 2c98210dc59fde04 its leading polynomial P_m at x is nonzero and harmonic. The zero trace of each actual field makes it vanish on that wall's tangent plane. Take orthonormal coordinates (y_1,y_2,z) with the z-axis their intersection line and write
    P_m=sum_(a=0)^m z^a p_a(y_1,y_2).
Choose the largest a for which p_a is nonzero. Harmonicity gives Delta_y p_a=0, since the potentially contributing coefficient p_(a+2) is zero. Vanishing of P_m on either tangent plane makes every p_a zero on the corresponding line in the y-plane. The selected p_a has degree n=m-a>0, since a nonzero constant cannot vanish on a line.

Let theta=arccos(nu_1 dot nu_2), so 0<theta<pi. In the oriented normal plane, the intersection of the two half-planes nu_j dot y>0 is the common-fluid tangent sector. Each allowed half-circle of directions has width pi, and their center directions differ by theta, so their overlap has width
    alpha=pi-theta,  0<alpha<pi.                             (6)
Choose polar angle phi so its two boundary rays are phi=0 and phi=alpha. The common-material sector is its negative and has the same width; the remaining two sectors have width theta.

A homogeneous harmonic polynomial of positive degree n in two variables is
    p_a(r,phi)=r^n(A cos(n phi)+B sin(n phi)).
This follows by inserting r^n h(phi) into the planar Laplacian, giving h''+n^2h=0. Vanishing on phi=0 gives A=0, and nonzero p_a gives B nonzero. Vanishing on phi=alpha then gives sin(n alpha)=0. Hence alpha/pi is rational and, by (6), theta/pi is rational.

The angle theta is continuous on each connected component of T. A continuous image of a connected set in R is an interval, whereas an interval with distinct endpoints contains irrational multiples of pi. Because this image lies in pi Q intersect (0,pi), it is a single point. This proves both constant angles. No constancy of the order m, uniform choice of leading amplitude, or analytic wall has been assumed.

## 6. The complete exposed boundary when T is empty

From now on suppose D_1 is distinct from D_2 and T is empty. Section 3 gives C empty, so
    Gamma_1 intersect Gamma_2 intersect boundary(E) is empty. (7)

For j=1,2 put S_j=Gamma_j intersect boundary(E). It is relatively closed in Gamma_j. To prove relative openness, take x in S_j. By (7) it is not on the other wall. It cannot be in the other material, by (1) and exposure, so it is in the other own exterior. Choose a sufficiently small own-wall chart whose closure avoids the other material and wall. Its exterior half-chart is connected and meets E, so belongs to E. All points of its wall patch are therefore in boundary(E), proving the required openness.

Connectedness of the entire original Gamma_j now gives
    S_j is either empty or all of Gamma_j.                  (8)
At least one is all, since boundary(E) is nonempty and satisfies (1). This proves complete exposure exhaustion for the original CB pair without first recombining any materials.

## 7. Both original boundaries cannot be exposed

Suppose both S_1=Gamma_1 and S_2=Gamma_2. Equation (7) makes the two boundaries disjoint. Neither can meet the other's material because it lies in boundary(E); hence
    Gamma_1 subset G_2,  Gamma_2 subset G_1.                 (9)

We first show closure(D_1) and closure(D_2) are disjoint. The connected material D_1 avoids Gamma_2, by (9). Since R^3 minus Gamma_2 is the disjoint union of the open sets D_2 and G_2, connectedness puts D_1 entirely in one of them. It cannot be contained in D_2: that would imply closure(D_1) subset closure(D_2), contradicting the nonempty Gamma_1 subset G_2 in (9). Thus D_1 subset G_2. Its closure misses the open D_2, and (9) says its interior and boundary also miss Gamma_2. Therefore closure(D_1) misses closure(D_2). This uses actual material connectedness, not merely a property of a newly formed union.

We next prove Omega=E without assuming that two own exteriors automatically have connected intersection. Let H=Omega minus E. It is open, as a union of the other open components of Omega, and bounded, since E contains the entire far exterior. If H were nonempty, its boundary would be nonempty. Every point of boundary(H) is outside Omega: at an Omega point a small connected ball belongs either to E or to one of the other components, and so cannot be a boundary point of H. Since closure(H) lies in closure(Omega), it follows that
    boundary(H) subset boundary(Omega) subset Gamma_1 union Gamma_2.
At any such point only one wall is present because the two closed obstacles are disjoint. Its sufficiently small common-fluid region is the connected exterior half-chart. That half-chart lies in E, since every original wall point is exposed. But points of H approaching this boundary point would have to lie in the same half-chart, which is impossible. Thus H is empty.

Because the closed obstacles are disjoint, the two open sets G_1 and G_2 cover R^3. On their overlap Omega=E the actual fields agree. They glue to an entire smooth Helmholtz solution U. The difference s=U-p is an entire Helmholtz solution and agrees with either original outgoing scattered field near infinity.

Here is the elementary outgoing uniqueness argument for this entire field. For an orthonormal spherical-harmonic basis Y_lm, with -Delta_(S^2)Y_lm=l(l+1)Y_lm, project s(r omega) onto Y_lm. Each radial coefficient c_lm(r) solves
    c_lm''+(2/r)c_lm'+[k^2-l(l+1)/r^2]c_lm=0
on r>0. Its two independent solutions are the spherical Hankel functions h_l^(1)(kr) and h_l^(2)(kr). The Sommerfeld condition removes the second coefficient: its leading term is a nonzero multiple of exp(-ikr)/r and (partial_r-ik) of that term has nonzero order r^-1, whereas the first Hankel term has this residual of order r^-2. Radial ODE uniqueness keeps the same outgoing coefficient for all r>0. But h_l^(1)(kr) has a nonzero singular leading term of order r^(-l-1) at 0, whereas c_lm(r) is bounded there because s is smooth. Its coefficient must also be zero. Completeness of the Y_lm then gives s=0 on every sphere and throughout R^3.

Consequently U=p. On any original wall its value is also the limit of the zero trace of its original total field, so p would vanish there. This contradicts |p(x)|=1 for every real x and the nonempty boundary of the nonempty bounded obstacle. Thus both complete original boundaries cannot be exposed.

## 8. Exactly one exposed boundary gives the original strict nesting

By Sections 6--7, exactly one complete boundary is exposed. Exchange the original labels and call its obstacle D_+, the other D_-. Then
    boundary(E)=Gamma_+,  Gamma_- intersect boundary(E)=empty.
We have E subset G_+. It is relatively open in G_+, and its relative boundary is contained in boundary(E) intersect G_+, which is empty. Thus it is relatively closed as well. The given connectedness of G_+ and nonemptiness of E imply
    E=G_+.                                                   (10)

D_- is disjoint from E, so (10) gives D_- subset closure(D_+). In fact D_- subset D_+: an interior point of the open D_- cannot lie on Gamma_+, since every neighborhood of a one-sided smooth wall point contains G_+ points, contradicting that inclusion. Therefore closure(D_-) subset closure(D_+).

If closure(D_-) met Gamma_+, the intersection point could not be interior to D_- by the preceding argument, so would lie in Gamma_- intersect Gamma_+ intersect boundary(E). This contradicts (7). Hence closure(D_-) is a subset of D_+. It is compact because D_- is bounded, and disjoint from the closed boundary Gamma_+, so it is compactly contained in D_+. Equation (10) also proves the asserted equality of the unbounded common exterior with the original outer own exterior. The entire argument has retained the two original obstacles.

## 9. Material intersection and exhaustiveness

If D_1=D_2, nonempty material intersection is part of the hypotheses. For a distinct pair with T empty, Section 8 gives strict nesting of the nonempty original material, so again the materials intersect.

For a distinct pair with T nonempty, take a transverse exposed point. In the local coordinates of Section 4 the nonempty quadrant a<0,b<0 belongs to D_1 intersect D_2. Thus the original materials intersect in this case as well.

The conditions T empty and T nonempty are exclusive and exhaustive. Sections 6--8 prove (N) exactly in the former case, and Sections 4--5 prove all of (X) in the latter. In particular, strict nesting cannot occur in (X), because strict nesting makes the two original boundaries disjoint. This completes the claimed N/X entrance.

All component and compactness statements refer to the exposed set T. The proof never assigns equality to an inaccessible common-fluid component. The only artificial extensions were the finite C^M extensions in Section 1, used for Taylor coefficients; no Helmholtz equation was imposed there. The fields used in the gluing argument in Section 7 were the original actual fields on their true open exteriors, whose union was proved to be all of R^3 in that contradiction case. This argument supplies no exclusion of either surviving alternative and no general uniqueness theorem.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T111804Z_b9f9b472a69e/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, verify the cited facts, and write the verdict to the specified JSON file.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc "rg --files -g 'AGENTS.md' -g 'GUIDANCE.md' -g 'SKILL.md' -g '2c98210dc59fde04.md' -g '4cd51a75ed22d09d.md' . ../fact_graph ../expert_guidance" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md
../fact_graph/facts/2c98210dc59fde04.md
../fact_graph/facts/4cd51a75ed22d09d.md

exec
/bin/bash -lc 'cat ../fact_graph/facts/2c98210dc59fde04.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat ../fact_graph/facts/4cd51a75ed22d09d.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 4cd51a75ed22d09d
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [edce6d1507222d53]
glossary_introduces: {}
external_refs: [{"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorem 3.45 and proof, printed pp.73--74: compact H_0^1 to L^2 embedding for arbitrary bounded open O in R^3. Sections 4.8--4.10, Theorems 4.23 and 4.25 and proofs, printed pp.105--109: variational compact self-adjoint resolvent and complete finite-multiplicity eigenbasis, with no simple first eigenvalue assumed. Boundary regularity 4.30--4.31 is inherited only at the smooth original-wall scope of predecessor edce6d1507222d53, never applied to the filled boundary.", "grounding": "Matlas query for bounded-open compact Dirichlet resolvent was run in B33; its 0801.4893 Theorem 3.1 hit includes an unneeded H^2 assertion and was not used. Original Hunter text and proofs were read directly in browser; main's exact source audit was also read.", "role": "direct standard input", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revised 18 June 2014"}, {"key": "HS2009", "authors": ["Evans M. Harrell II", "Joachim Stubbe"], "title": "Trace identities for commutators, with applications to the distribution of eigenvalues", "arxiv": "0903.0563", "year": 2009, "cited_for": "Prior exponential-multiplier method only: Theorems 2.1--2.2/proofs, Section 3 Proposition 3.1 and spectral moments (3.6)--(3.8), opening Section 6. No black-box trace theorem is used; all needed single-field moments are proved in this submission.", "grounding": "B32 exact Matlas search and original v1 read are recorded in its preserved SOURCE_SCOPE_LEDGER.md; B33 reread the indicated original text.", "role": "method provenance, not imported theorem", "version": "v1"}, {"key": "DH2009", "authors": ["Semra Demirel", "Evans M. Harrell II"], "title": "On semiclassical and universal inequalities for eigenvalues of quantum graphs", "arxiv": "0911.1896", "year": 2009, "cited_for": "Prior pointer only: Theorem 2.13 and the exponential-multiplier step in Theorem 2.11 proof through (2.24). No graph vertex or spectral-ordering hypotheses are imported.", "grounding": "B32 Matlas returned Theorem 2.13; exact v1 source and proof step reread in B33.", "role": "method pointer, not imported theorem", "version": "v1"}]
---

## statement
# Complete original-plane modulation and source-cost theorem

Fix k>0 and d in S^2 before choosing the obstacles, and keep the incident
plane p(x)=exp(ik d.x) with coefficient exactly one. Let
L=Delta+k^2 and T=partial_d-ik. For j=1,2, let D_j be a nonempty bounded
open subset of R^3 with complete compact embedded one-sided C-infinity
boundary Gamma_j and connected own exterior G_j=R^3\closure(D_j).
No material or boundary connectedness is needed for the formulas below;
in their CB application both are retained, with the material path connected.
Let U_j=p+s_j solve LU_j=0 in G_j and U_j=0 on all Gamma_j, locally H^1
up to that wall. Assume s_j are outgoing, meaning
(partial_r-ik)s_j=o(r^-1) uniformly, and have the SAME complete complex
FF4 far field F:
s_j(r omega)=exp(ikr)F(omega)/(4pi r)+O(r^-2).

Let E be the unbounded connected component of G_1 intersect G_2,
O_j=G_j\closure(E), and u_j=U_j|O_j. The common field on E is denoted U.
Let nu_j be the normal from material into fluid, q_j=partial_nu_j U_j,
delta_j=d.nu_j, d_T,j=d-delta_j nu_j and h_Gamma,j=div_Gamma_j nu_j.
All wall integrals use the complete original wall with its surface area.
All volume integrals use Euclidean measure. Set
v_j=T U_j=T s_j, t(omega)=d.omega, w(omega)=1-t(omega),
A(omega)=-ik w(omega)F(omega), gamma=k/(16pi^2),
E_D=gamma integral_S2 |A|^2, Fwd=2gamma k integral_S2 w|F|^2.
On any own exterior define the antilinear map Jz=p^2 conjugate(z),
a_j=Re(U_j/p), b_j=Im(U_j/p), e_j=JU_j-U_j=-2ip b_j,
and f_j=Le_j=4ik Jv_j. Restrictions to E are written without j.
Write B_R={|x|<R} and S_R=boundary B_R.

For any bounded nonempty open set O in R^3, let H_0^1(O) mean the
H^1-closure of C_c^infinity(O). Use the variational Dirichlet Laplacian
A_O with domain {z in H_0^1(O): Delta z in L^2(O) distributionally}.
It is the positive self-adjoint operator associated with integral|grad z|^2.
Put L_O=k^2-A_O, H_O=ker L_O, Pi=the orthogonal projection on its
ENTIRE eigenspace, Q=Id-Pi, g_O=dist(k^2,spec(A_O)\{k^2}), and
R_O=(L_O|H_O-perp)^(-1)Q. Inner products are
(z,y)_O=integral_O conjugate(z)y. Norms without region below are over O.
Let (e_l) be a complete orthonormal eigenbasis, A_O e_l=lambda_l e_l,
with every eigenvalue repeated according to multiplicity. The notation
grad_(d-perp)z=grad z-d partial_d z is the transverse gradient.

Under these definitions, the following is one integrated theorem.

1. Filled-domain entrance and the full modulation loss.
U_1=U_2 on E. Every O_j is bounded, its boundary is contained in
Gamma_1 union Gamma_2, and if O_j is nonempty then u_j is nonzero,
belongs to H_0^1(O_j), and L_Oj u_j=0. If D_1 differs from D_2, at least
one O_j is nonempty. Empty O_j is allowed; all its volume quantities
are zero and spectral assertions requiring nonzero u are not applied.

The variational operator on every bounded O has compact resolvent,
finite-dimensional H_O and g_O>0. No regularity or finite number of
components of boundary(O), global H^2 domain, simple first eigenvalue,
nonresonance, or uniform spectral gap is assumed. Multiplication by a
smooth function with bounded derivatives through order two on a
neighborhood of closure(O) preserves Dom(A_O).

For any nonzero u in H_O put N=||u||^2 and X=||partial_d u||^2.
Then ||grad u||^2=k^2 N, 0<=X<=k^2 N and Pi partial_d u=0.
For real a!=0, put m_a=exp(iak d.x), z_a=m_a u,
f_a=L_O z_a and h_a=Q z_a. The complete formulas are
f_a=m_a(2iak partial_d u-a^2 k^2 u), Pi f_a=0, h_a=R_O f_a,
(z_a,f_a)=-a^2 k^2 N, ||f_a||^2=4a^2 k^2 X+a^4 k^4 N,
||Qm_a u||^2>=a^2 k^2 N^2/(4X+a^2 k^2 N)>=a^2 N/(a^2+4),
||Pi m_a Pi||^2<=4/(a^2+4).
For a=0 the last bound is also valid. In particular
||Pi p Pi||<=2/sqrt(5), ||Pi J Pi||<=1/sqrt(2).
The norm of the antilinear operator is its supremum on the unit ball.
Ordinary conjugation preserves H_O and J is an antiunitary involution.
The p-product has the actual defect L_O(pu)=p(2ikTu-3k^2u).

2. All resonant and complementary source terms.
On each nonempty O_j omit j and put u=u_j, v=Tu, z_0=Ju,
f=L_O z_0, h=Qz_0 and e=z_0-u. Then
f=4ik Jv, Pi Jv=0, h=4ik R_O Jv, Pi v=-ik u,
||v||^2=X+k^2 N, ||f||^2=16k^2(X+k^2 N),
||h||^2>=k^2 N^2/(X+k^2 N)>=N/2,
||Pi z_0||^2<=NX/(X+k^2 N)<=N/2,
||grad h||^2-k^2||h||^2=4k^2 N.
The spectral expansions retain both signs of lambda_l-k^2:
h=4ik sum_(lambda_l!=k^2) (e_l,Jv)/(k^2-lambda_l) e_l,
||h||^2=16k^2 sum_(lambda_l!=k^2) |(e_l,Jv)|^2/(lambda_l-k^2)^2,
16k^2 sum_(lambda_l!=k^2) |(e_l,Jv)|^2/(lambda_l-k^2)=4k^2 N,
and ||h||<=4k g_O^(-1)||v||.
The vector series converges in Dom(A_O)'s graph norm; the displayed
signed scalar series is absolutely convergent.
Moreover L_Oe=f, Qe=h,
||Pi e||>=(1-1/sqrt(2))||u||,
||e||^2>=(2-sqrt(2))N, and (e,f)=-4k^2 N.

Pointwise on every G_j,
|grad e_j|^2-k^2|e_j|^2=4|grad b_j|^2.
For N_j=||u_j||^2 and X_j=||partial_d u_j||^2 this gives
integral_Oj |grad b_j|^2=k^2 N_j,
integral_Oj |v_j|^2=X_j+k^2 N_j,
integral_Oj [2|grad b_j|^2-|v_j|^2]
 =k^2 N_j-X_j=||grad_(d-perp)u_j||^2.
The last quantity is strictly positive if O_j is nonempty.

3. Actual original sources and the complete weak conormal cost.
With Phi_k(x)=exp(ik|x|)/(4pi|x|), define
S_jq_j(x)=integral_Gamma_j Phi_k(x-y)q_j(y)dS_y for x in G_j.
Then
U_j=p-S_jq_j, v_j=-T S_jq_j,
f_j=-4ik p^2 conjugate(T S_jq_j),
N_j=integral_Oj |p-S_jq_j|^2,
X_j=integral_Oj |ikp-partial_d S_jq_j|^2.
Thus every coefficient (e_l,Jv_j) in part 2 is the volume pairing
(e_l,p^2 conjugate(-T S_jq_j)) of the fixed physical source.

For z in Dom(L_O) and eta in H^1(O) define the full weak conormal form
B_O(eta,z)=(eta,L_Oz)+integral_O grad(conjugate eta).grad z
                         -k^2 integral_O conjugate eta z.
It descends in its first argument to H^1(O)/H_0^1(O). On O=O_j,
B_O(v,h)=4ik integral_O p^2 conjugate(v)^2 and B_O(v,Pi z_0)=0.
On a smooth relatively open face of boundary(O) the conormal pairing
for z_0 has integrand (d.n)p^2 conjugate(partial_n u)^2,
where n is the outward filled-domain normal. The weak form specifies
the entire boundary cost without a global face decomposition.

Here L(Jv) denotes the distributional differential expression, without
assuming Jv has zero trace or belongs to Dom(L_O). On this actual field,
L(Jv)=4ik J(Tv), and the full Green difference is
(Jv,L_O z_0)-(L(Jv),z_0)
 =4ik[||v||^2+(u,Tv)]=0, since (u,Tv)=-||v||^2.
In particular the second forcing term cannot be omitted in this identity.

4. Full exterior cost and its finite-radius source work.
The fixed coefficient one implies
JU_j=p+p^2 conjugate(s_j), e_j=p^2 conjugate(s_j)-s_j.
Uniformly in omega, including the spatial derivatives used here,
e(r omega)=[exp(ikr(2t-1))conjugate F-exp(ikr)F]/(4pi r)+O(r^-2),
v(r omega)=exp(ikr)A/(4pi r)+O(r^-2),
(partial_r-ik)e=-2ik w exp(ikr(2t-1))conjugate F/(4pi r)+O(r^-2).
Define Q_j^e(R)=integral_(G_j intersect B_R)
                           (|grad e_j|^2-k^2|e_j|^2).
For R tending to infinity,
lim integral_SR |(partial_r-ik)e|^2=4E_D/k>0,
Q_j^e(R)=4 integral_(G_j intersect B_R)|grad b_j|^2
                         =2Fwd R+O(log R),
integral_(G_j intersect B_R)|v_j|^2=(E_D/k)R+O(log R),
integral_(G_j intersect B_R)|f_j|^2=16k E_D R+O(log R).
All constants here may depend on the fixed geometry, frequency and actual
field; no uniform smallness is asserted. In particular e is not outgoing,
and f is not in L^2(G_j).

For every large R the exact finite-radius equality is
integral_(G_j intersect B_R) conjugate(e_j)f_j
 =integral_SR conjugate(e)partial_r e-Q_j^e(R).
The limits and growth, with the full cross terms included, are
lim Re integral_SR conjugate(e)partial_r e=0,
lim Im integral_SR conjugate(e)partial_r e
 =2gamma integral_S2 t|F|^2=2 Im F(d)-Fwd/k,
Re integral_(G_j intersect B_R) conjugate(e_j)f_j
 =-2Fwd R+O(log R),
lim Im integral_(G_j intersect B_R) conjugate(e_j)f_j
 =2 Im F(d)-Fwd/k.
The signed optical flux has no asserted sign.

5. Both complete walls and the evaluated forward cross term.
On Gamma_j the entire traces are
v_j=delta_j q_j,
partial_nu_j v_j=d_T,j.grad_Gamma_j q_j
                  -h_Gamma,j delta_j q_j-ikq_j,
e_j=0, partial_nu_j e_j=p^2 conjugate(q_j)-q_j.
Define C_j^p=integral_Gamma_j delta_j p^2 conjugate(q_j)^2 and
B_R(v,e)=integral_SR[conjugate(v)partial_r e
                                  -e partial_r conjugate(v)].
For every sufficiently large R,
4ik integral_(G_j intersect B_R) p^2 conjugate(v_j)^2
 =B_R(v,e)-C_j^p-Fwd.
Writing z=p^2 conjugate(s) on E, the complete outer limits are
lim B_R(v,z)=0, lim B_R(v,s)=-Fwd, lim B_R(v,e)=Fwd.
Consequently
C_j^p=-4ik lim_R integral_(G_j intersect B_R) p^2 conjugate(v_j)^2.
This is a spherical improper limit, not an absolute volume norm.
The finite-radius wall term C_j^p+Fwd is included before taking limits.

6. Hidden fluid and compact relative source cancellation.
For R enclosing both obstacles, G_j intersect B_R is the disjoint union
of E intersect B_R and O_j up to a null set, and
integral_(G_j intersect B_R)|grad b_j|^2
 =integral_(E intersect B_R)|grad b|^2+k^2 N_j,
integral_(G_j intersect B_R)|v_j|^2
 =integral_(E intersect B_R)|v|^2+X_j+k^2 N_j,
integral_(G_j intersect B_R) conjugate(e_j)f_j
 =integral_(E intersect B_R) conjugate(e)f-4k^2 N_j.
Let H=(G_1 intersect G_2)\closure(E),
M_1=D_2 intersect G_1 and M_2=D_1 intersect G_2. Then
N_j=integral_Mj |U_j|^2+integral_H |U_j|^2,
X_j=integral_Mj |partial_d U_j|^2+integral_H |partial_d U_j|^2.
All hidden components, even if infinitely many, use their OWN U_j.
No equality between U_1 and U_2 on H is assumed. In particular
C_1^p-C_2^p=-4ik[integral_O1 p^2 conjugate(v_1)^2
                              -integral_O2 p^2 conjugate(v_2)^2],
|C_1^p-C_2^p|<=4k[X_1+X_2+k^2(N_1+N_2)]<=8k^3(N_1+N_2).
The bracket has hidden contribution
integral_H p^2[conjugate(v_1)^2-conjugate(v_2)^2].

Extend U_j by zero in D_j to W_j. Define H_0=W_1-W_2,
mu=q_1 delta_Gamma1-q_2 delta_Gamma2, with delta_Gamma surface area
as a distribution. Then H_0 is compactly supported H^1,
LH_0=mu and TH_0=1_G1 v_1-1_G2 v_2 is compactly supported L^2.
For distributions Jmu=p^2 conjugate(mu). The complete transformed
source equation is L(JH_0)=Jmu+4ik J(TH_0).
For the Fourier convention hat z(xi)=integral exp(-i xi.x)z(x)dx,
the compact distributions have well-defined Fourier values. At k omega,
put xi=k(2d-omega). Their exact radiation-shell cancellation is
hat(Jmu)(k omega)=-4k^2 w conjugate(hat H_0(xi)),
4ik hat(JTH_0)(k omega)=+4k^2 w conjugate(hat H_0(xi)).
The bulk source is not discarded.

7. Exact common-exterior consumer and scope.
Define
S_j(R)=integral_(G_j intersect B_R)[2|grad b_j|^2-|v_j|^2],
S_E(R)=integral_(E intersect B_R)[2|grad b|^2-|v|^2].
The source/optical identities of fact edce6d1507222d53 give
integral_Gamma_j delta_j|q_j|^2=-Fwd,
Im F(d)=gamma||F||_2^2,
Fwd-E_D/k=gamma k integral_S2[1-t^2]|F|^2>0.
With every quantity evaluated on the same original pair,
S_j(R)=S_E(R)+||grad_(d-perp)u_j||^2,
lim S_j(R)/R=lim S_E(R)/R=Fwd-E_D/k>0.
Thus the filled contribution is a finite nonnegative offset, strictly
positive whenever O_j is nonempty.

For the following conditional application ONLY, require all the exact
collar hypotheses in part 5 of fact edce6d1507222d53: its complete
cosine sheets, both admitted angles and actual sides, lower actual jet,
strict slope, full-circle common-fluid sector and absence of another
wall in that collar, together with its CB connectedness conditions.
Let C(s) and L_j(s) be exactly that fact's part 6 collar flux and COMPLETE
finite-deformation load, with its smooth multiplier extension; no part
of its wall or fluid integrals is deleted. This explicit reference
defines these two quantities and all their admissible choices.
The accepted equality C(s)+L_j(s)=-Fwd implies that the proposed lower
estimate L_j(s)>=-C(s)-E_D/k is equivalent to each of
Fwd<=E_D/k, lim_R S_E(R)/R<=0, and
lim_R Q_j^e(R)/(2R)
 <=(1/4)lim_R integral_SR |(partial_r-ik)e|^2.
The displayed estimates are conditional targets, NOT conclusions of
this theorem; under the hypothetical matching assumptions their two
sides instead have the strict values just proved.

This is a complete source-cost theorem for the stated modulation
mechanism. It does not assert A1, A2, source incompatibility, general
uniqueness, a uniform impossibility theorem for new actual-pair
estimates, or a reduction of general geometry to a cosine collar.
The exponential-multiplier moment method has prior literature
(Harrell--Stubbe 0903.0563v1); no novelty for that algebra is claimed.
No local polynomial transfer or actual-plane projection bound is included.

## proof
# Proof of the complete original-plane source-cost theorem

The sole fact-graph predecessor is edce6d1507222d53. Its one-obstacle
source representation, smooth original-wall traces, force identity,
optical identity and strict derivative loss are used at their stated
scope. Its exact collar is used ONLY for the final conditional consumer.
No assertion of the polynomial local transfer theorem or the separate
actual-plane projection estimate is used.

In the numbered calculations below R, when used as an operator, means
R_O in the statement; a scalar R is a truncation radius. The symbol w_0
in Sections 3--4 denotes the statement's z_0=Ju and is not the angular
weight w=1-d.omega. The formulas in Sections 1--8 retain their original
numbering so that the full source calculation can be checked as one unit.

## 0. Standard inputs, exact domain, and continuation scope

The external functional-analytic input is John K. Hunter, Notes on
Partial Differential Equations, revision 18 June 2014, original author
URL https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Theorem 3.45, printed pp.73--74, proves compactness of the zero-extension
embedding W_0^(1,p)(O) into L^q(R^n) for bounded open O, 1<=p<n and
1<=q<np/(n-p). Here n=3,p=q=2.
Theorem 4.23 and its proof, printed pp.105--106, give the compact
resolvent of the variational Dirichlet realization on a bounded open
set. Section 4.10, Theorem 4.25 and proof, pp.108--109, give the complete
orthonormal spectral decomposition for a real symmetric uniformly
elliptic operator: finite eigenvalue multiplicities and eigenvalues
tending to infinity. We apply this only with identity principal
coefficients and zero lower terms. Complexification gives a Hermitian
operator. No strict first-eigenvalue inequality from the printed display
is used on a disconnected O.

Here is also the operator construction underlying this application.
The form b(z,y)=integral grad(conjugate z).grad y+integral conjugate z y
is the H_0^1 inner product. The Riesz representation theorem in this
Hilbert space gives for every f in L^2 a unique y with b(z,y)=(z,f)
for all z in H_0^1 and ||y||_H1<=||f||_L2. Its map Kf=y is compact
as a map to L^2 by Hunter 3.45, self-adjoint by the displayed form,
positive and injective. Injectivity follows because Kf=0 makes f
orthogonal to the dense set H_0^1 in L^2. Its range is dense because
K=K* and ker K=0. The compact self-adjoint spectral theorem, precisely
the step in Hunter 4.25, now gives a full orthonormal eigenbasis.
A_O=K^(-1)-Id on range K has the asserted variational domain:
the form equality is equivalent to -Delta y=f-y in distributions,
and conversely any H_0^1 function with L^2 distributional Laplacian
satisfies this equality by density of test functions.
Thus eigenvalues are nonnegative and tend to infinity, with finite
multiplicities. There can be no accumulation at the fixed k^2, so the
complement spectral distance is positive, whether or not k^2 is an
eigenvalue. These are exactly the standard hypotheses needed here.
No global H^2 assertion follows from this construction or is used.

Original-wall smoothness is supplied by the one-obstacle part of
edce6d1507222d53. Its proof Section 0 applies Hunter's boundary
regularity Theorems 4.30--4.31 only to smooth own-exterior truncations,
using cutoff functions vanishing near the outer sphere. That scope is
unchanged here: it is not applied to the rough filled set O_j.
The accepted compact-surface representation also proves interior
analyticity directly. On any closed ball separated from Gamma_j,
Phi_k(x-y) and its x derivatives have uniformly convergent local
analytic expansions. Integrating against the fixed smooth q_j preserves
them, so U_j is real analytic there. An analytic solution zero on an
open subset of a connected G_j is zero throughout it: the subset on
which all Taylor derivatives vanish is relatively closed and, by
convergent Taylor expansion, relatively open.

For completeness equality of the two fields on E does not need
material or boundary connectedness. Outside a common large sphere the
accepted source integrals give for their difference a convergent
expansion exp(ikr) sum_(n>=0) r^(-n-1)a_n(omega), with all fixed angular
derivatives. To check convergence, set tau=1/r and expand
sqrt(1-2tau omega.y+tau^2|y|^2) uniformly for y on the two fixed compact
walls; its difference from 1 divided by tau has a removable analytic
singularity. The leading coefficient is the difference of the two
FF4 far fields divided by 4pi, hence zero. Substitution in L=0 yields
2ik(n+1)a_(n+1)=[Delta_S2+n(n+1)]a_n.
Every coefficient is zero by induction. The difference therefore
vanishes outside a ball and, by analyticity and connectedness of E,
on all E. No regularity of boundary(E) was invoked.

For the filled entrance used below, a point away from Gamma_1 union
Gamma_2 has a small ball contained either in a material or in a single
component of common fluid. Membership in E and in O_j is constant
locally. This proves boundary(O_j) is contained in the union of the
original walls. Any part of boundary(O_j) inside G_j lies on
boundary(E) and on the other original wall. Equality of the fields in
E and continuity up to that wall give U_j=0 there. On its own wall it
already vanishes. The zero extension W_j through its own smooth
Dirichlet wall is locally Lipschitz: on each smooth wall chart the
one-sided derivative is bounded and the trace is zero, and a finite
cover of the compact wall yields the estimate on every fixed enclosing
ball. Hence |u_j(x)|<=C dist(x,boundary O_j).

Let chi_epsilon be a Lipschitz cutoff of that distance, zero at
distance <=epsilon, one at distance >=2epsilon, with gradient at most
C/epsilon. Its error multiplied by u_j tends to zero in H^1:
the extra gradient term is bounded by C on the shrinking strip and
the integral of |u_j|^2+|grad u_j|^2 there tends to zero. The strip's
volume tends to zero; it is bounded and shrinks inside O_j to the empty
set. Each cutoff product has compact support within O_j and is
approximated in H^1 by convolution with smooth kernels of smaller
support. Thus u_j is in H_0^1. Its PDE passes to the variational
equation by density. If O_j is nonempty and u_j=0, analyticity on the
connected G_j would imply U_j=0, contrary to p+s_j at infinity.
If both O_j are empty but D_1 differs from D_2, regular openness of a
smooth one-sided material supplies a point of some D_(3-j) outside
closure(D_j), then a ball in D_(3-j) intersect G_j. That ball is disjoint
from closure(E) and lies in O_j, a contradiction. This also verifies
the nonempty-domain clause without an assumption on the crossing set.

The detailed spectral, source, and far-field calculation now follows.

## 1. Original fields, complete filled domains, and conventions

Fix the original k>0, unit d in R^3 and coefficient-one plane

    p(x)=exp(ik d.x), L=Delta+k^2, T=partial_d-ik.

Let D_1,D_2 be the original nonempty bounded smooth one-sided obstacles,
with connected own exteriors G_j=R^3 minus closure(D_j). For the CB
application their materials and complete boundaries Gamma_j are also
connected. Put U_j=p+s_j, LU_j=0 in G_j, U_j=0 on all Gamma_j, and assume
the outgoing s_j have identical complete complex FF4 far field F:

    s_j(r omega)=exp(ikr)F(omega)/(4pi r)+O(r^-2).

Let E be the unbounded component of G_1 intersect G_2. Accepted fact
edce6d1507222d53 supplies the complete own-wall source and Green
conventions and force/optical/derivative identities used below. Equality
U_1=U_2 on E in this scope follows from the direct argument in Section 0. No equality on a bounded common-fluid component is assumed.
The material-outward normals are nu_j, q_j=partial_nu_j U_j, and
delta_j=d.nu_j. All original-wall integrals below include every point,
including zeros of q_j. Define

    v_j=T U_j=T s_j,        gamma=k/(16pi^2),
    t(omega)=d.omega,       w(omega)=1-t(omega),
    A(omega)=-ik w(omega)F(omega),
    E_D=gamma integral_S2 |A|^2,
    Fwd=2 gamma k integral_S2 w |F|^2.

Here v_j is minus the field called v_D in the accepted fact; E_D is
unchanged. In particular its accepted complete-wall/source identities are

    integral_Gamma_j delta_j |q_j|^2 = -Fwd,
    Im F(d)=gamma ||F||^2,
    Fwd-E_D/k
       = k^2/(16pi^2) integral_S2 [1-t^2]|F|^2 > 0.       (1.1)

For each j put O_j=G_j minus closure(E). These bounded open filled sets
include all hidden fluid on that side. An empty O_j is allowed and all
its integrals are zero. If D_1 differs from D_2 at least one O_j is
nonempty: smooth one-sided obstacles are regular open sets, so distinct
ones have an open material piece in at least one other's own exterior.
For a nonempty O_j the restriction u_j=U_j|O_j is nonzero and
belongs to H_0^1(O_j), with L u_j=0. This interface is rederived here,
rather than imported as a verified statement from A29.

Indeed boundary(O_j) is contained in Gamma_1 union Gamma_2, so it has
volume zero. U_j vanishes at its own wall. At boundary(E) inside G_j it
equals the other field from E, and that other field has zero trace on its
original wall. Thus u_j is zero on the entire boundary of O_j. Smoothness
on compact subsets of the own exterior up to its smooth zero wall makes
the zero extension of U_j across that wall locally Lipschitz. Consequently

    |u_j(x)| <= C_j dist(x,boundary(O_j)).

Distance cutoffs removing an epsilon boundary strip converge to u_j in
H^1: the cutoff gradient is O(1/epsilon), canceled by this bound, and the
strip volume tends to zero. The cutoff functions can be approximated by
smooth compactly supported functions in O_j. This proves H_0^1 without
any Lipschitz or finite-component assertion about the filled boundary.
The PDE then gives the variational eigen-equation. Nonzero follows from
unique continuation in the connected own exterior and the nonzero plane
at infinity. No analytic collar or special crossing geometry is used.

Inner products are (f,g)=integral conjugate(f)g. On a bounded open O let
A_O be the positive variational Dirichlet Laplacian, L_O=k^2-A_O,
H_O=ker L_O, Pi its entire orthogonal projection, Q=1-Pi and

    R=(L_O|H_O-perp)^(-1) Q.

The embedding of H_0^1(O) into L^2 is compact by zero extension into a
fixed ball. Thus H_O has finite dimension and the complement inverse is
bounded. Its actual spectral distance
g_O=dist(k^2,spec(A_O) minus {k^2})>0 is retained; no smallness,
uniform spectral gap, or nonresonance is assumed. Every assertion involving
u,Pi,R below uses the full O and the entire multiplicity of k^2.

## 2. Product domains and a quantitative full-eigenspace loss

Write ell=d.x and m_a=exp(i a k ell), a real. A bounded smooth multiplier
with bounded first two derivatives preserves H_0^1(O). If z is in the
variational operator domain, Delta z is L^2, and the weak product formula
shows that the multiplied function is still in that domain. This avoids
assuming H^2 regularity at the filled boundary.

For a nonzero u in H_O, coordinate multiplication therefore gives

    L_O(ell u)=2 partial_d u,
    Pi partial_d u=0.                                    (2.1)

Pairing with EVERY eigenvector proves the second assertion. In particular
(u,partial_d u)=0, including its imaginary part. Set N=||u||^2 and
X=||partial_d u||^2. The eigen-equation gives

    0 <= X <= k^2 N,       ||grad u||^2=k^2 N.

For a nonzero a define z_a=m_a u, f_a=L_O z_a, h_a=Q z_a. Directly,

    f_a=m_a(2iak partial_d u-a^2 k^2 u),
    Pi f_a=0,             h_a=R f_a,
    (z_a,f_a)=-a^2 k^2 N,
    ||f_a||^2=4a^2 k^2 X+a^4 k^4 N.                     (2.2)

The cross terms vanish by (2.1), rather than by a real-eigenfunction
assumption. Since (z_a,f_a)=(h_a,f_a), Cauchy--Schwarz yields

    ||Q m_a u||^2 >= a^2 k^2 N^2/(4X+a^2 k^2 N)
                   >= a^2 N/(a^2+4),
    ||Pi m_a Pi||^2 <= 4/(a^2+4).                       (2.3)

Thus the original multiplication by p has compression norm at most
2/sqrt(5). This is an explicit bound, not an unnamed finite-dimensional
constant. Its source in terms of the actual v=T u is

    L_O(pu)=p(2ik v-3k^2 u).                            (2.4)

In particular multiplication by p does not preserve the PDE or the
coefficient-one incident term. The additional term in (2.4) cannot be
dropped. We use the following reflected modulation for the source test.

Let Jz=p^2 conjugate(z). It is an antiunitary involution of L^2, and
ordinary conjugation preserves H_O. Taking a=2 in (2.3) gives

    ||Pi J Pi|| <= 1/sqrt(2).                           (2.5)

There is also a direct strictness check: if u and Ju both solved L=0,
the product identity below would force T u=0. The zero extension of
p^-1 u is compactly supported H^1 with derivative zero in direction d;
its one-dimensional slices are constant and compactly supported, hence
zero. This check uses the zero Dirichlet trace, not derivative closure of
an incidence space. Estimate (2.5) is stronger than that strictness check.

## 3. The entire projected defect, resonant correction, and positive energy

For the nonempty filled domains, put u=U_j|O_j, v=v_j|O_j, and w_0=Ju.
The subscript distinguishes w_0 from the angular weight w.
Product differentiation gives exactly

    f=L_O w_0=4ik Jv,     Pi Jv=0,
    h=Q w_0=4ik R Jv,    Pi v=-ik u.                    (3.1)

To check the sign, partial_d conjugate(u)=conjugate(v)-ik conjugate(u).
The term 4ik times -ik cancels -4k^2 from Delta p^2, leaving (3.1).
The conjugation of the scalar 4ik is never suppressed in a pairing.

The complete source norms and energy are

    ||v||^2=X+k^2N,
    ||f||^2=16k^2(X+k^2N),
    ||h||^2 >= k^2N^2/(X+k^2N) >= N/2,
    ||Pi w_0||^2 <= NX/(X+k^2N) <= N/2,
    ||grad h||^2-k^2||h||^2=4k^2 N.                     (3.2)

Indeed (w_0,Jv)=(v,u)=ikN, so (w_0,f)=-4k^2N.
The eigenprojection is orthogonal for the Helmholtz form as well as in
L^2. This proves the last identity and the leakage bound by the same
Cauchy argument as in Section2.

For a complete orthonormal Dirichlet eigenbasis e_l, A_O e_l=lambda_l e_l,
these are the exact complement formulas

    h=4ik sum_(lambda_l != k^2)
             (e_l,Jv)/(k^2-lambda_l) e_l,
    ||h||^2=16k^2 sum_(lambda_l != k^2)
             |(e_l,Jv)|^2/(lambda_l-k^2)^2,
    16k^2 sum_(lambda_l != k^2)
             |(e_l,Jv)|^2/(lambda_l-k^2)=4k^2N.          (3.3)

All lower and upper eigenvalues occur in the last SIGNED sum. The zero
projection is explicitly present in (3.1)-(3.2). The standard finite
bound ||h||<=4k g_O^(-1)||v|| is valid but has no asserted small constant.

The actual correction needed to compare to the original source is

    e=w_0-u,       L_O e=f,       Qe=h,
    ||Pi e|| >= (1-1/sqrt(2))||u||,
    ||e||^2 >= (2-sqrt(2))N,
    (e,f)=-4k^2N.                                       (3.4)

Thus returning the modulated field to u costs a nonzero resonant
correction as well as its entire complement. It is not a fixed point
of the compressed modulation.

There is a useful completely real expression for this same cost. Define

    U_j/p=a_j+i b_j,              a_j,b_j real,
    e_j=J U_j-U_j=-2ip b_j.                             (3.5)

On O_j both a_j and b_j have zero trace. For any region in G_j, pointwise,

    |grad e_j|^2-k^2|e_j|^2=4|grad b_j|^2.              (3.6)

On the filled domain, writing N_j=||u_j||^2 and
X_j=||partial_d u_j||^2, equations (3.2)-(3.4) give

    integral_Oj |grad b_j|^2=k^2N_j,
    integral_Oj |v_j|^2=X_j+k^2N_j,
    integral_Oj [2|grad b_j|^2-|v_j|^2]
           =k^2N_j-X_j=||grad_(d-perp)u_j||^2 >= 0.     (3.7)

For nonzero u_j the last quantity is strictly positive: otherwise the
zero extension has zero transverse gradient, is constant on almost every
transverse plane, and compact support forces it to be zero. One can also
check (3.7) in the gauge equation Delta(a+ib)+2ik partial_d(a+ib)=0:
testing its bilinear version by a+ib gives equal gradient energies for
a and b, while (2.1) gives their sum as 2k^2N_j. No choice of the plane's
phase or coefficient is being made in this calculation.

## 4. Original q source, weak conormal pairing, and the tempting cancellation

All the entries above have their actual source, without a new density.
With Phi(x)=exp(ik|x|)/(4pi|x|), L Phi=-delta_0, accepted
edce6d1507222d53 gives on each own exterior

    U_j=p-S_jq_j,
    S_jq_j(x)=integral_Gamma_j Phi(x-y)q_j(y)dS_y,
    v_j=-T S_jq_j,
    f_j=-4ik p^2 conjugate(T S_jq_j).                   (4.1)

Consequently (3.3) is a definite full-source quadratic in this particular
q_j. Its coefficient is (e_l,p^2 conjugate(-T S_jq_j)); no free source
or chosen resonant amplitude appears. These coefficients are L^2 volume
pairings of the actual smooth field, so no unsupported interchange at a
singular surface kernel is required. In addition

    N_j=integral_Oj |p-S_jq_j|^2,
    X_j=integral_Oj |ikp-partial_d S_jq_j|^2.             (4.2)

For z in Dom(L_O) and eta in H^1(O), define the full weak conormal form

    B_O(eta,z)=(eta,L_O z)
                +integral_O grad(conjugate(eta)).grad z
                -k^2 integral_O conjugate(eta)z.         (4.3)

It is the pairing with the whole boundary conormal, not only an exposed
wall patch. If L eta=0 and z has zero Dirichlet trace, the last two terms
sum to zero. Thus on each full filled domain

    B_O(v,h)=4ik integral_O p^2 conjugate(v)^2,
    B_O(v,Pi w_0)=0.                                   (4.4)

On any smooth boundary face the integrand for w_0 is
(d.n)p^2 conjugate(partial_n u)^2, with n the outward filled-domain
normal. Formula (4.3) defines the complete expression without asserting
that all filled-boundary intersections form smooth faces. Neither the
complex square in (4.4) nor its real or imaginary part is a norm.

A possible attempt to obtain a positive forcing pairing tests against
Jv instead. It must keep the equation of that test field:

    L(Jv)=4ik J(Tv).

The exact interior Green difference for w_0=Ju is

    (Jv,Lw_0)-(LJv,w_0)
      =4ik [ ||v||^2+(u,Tv) ]=0.                       (4.5)

For the last equality, integrate T by parts with u in H_0^1:
(u,Tv)=(-Tu,v)=-||v||^2. This cancels the putative positive term on the
SAME actual field. The weak boundary identity in (4.5) is the complete
translation balance, not a wall-free coercive source identity. This is
a direct logical test of the proposed operation; no physical counterpair
or auxiliary density is constructed.

## 5. The full exterior correction retains the unit plane and is not outgoing

The same correction (3.5) is defined throughout each G_j. Crucially,
because the ORIGINAL plane coefficient is exactly one,

    J U_j=p+p^2 conjugate(s_j),
    e_j=p^2 conjugate(s_j)-s_j,
    L e_j=f_j=4ik Jv_j.                                (5.1)

The plane cancels in e_j by this exact identity, not by a new incidence.
It has zero trace on the complete own wall, but its forcing is noncompact.
For r large both original exteriors have the same e,v,f. Uniformly in
omega, with first spatial derivatives included in the remainders,

    e(r omega)=[exp(ikr(2t-1))conjugate(F)
                         -exp(ikr)F]/(4pi r)+O(r^-2),
    v(r omega)=exp(ikr)A/(4pi r)+O(r^-2),
    (partial_r-ik)e
       =-2ik w exp(ikr(2t-1))conjugate(F)/(4pi r)
                                                    +O(r^-2). (5.2)

These differentiated expansions follow by differentiating the accepted
compact smooth-wall source integral (4.1). They imply the exact positive
Sommerfeld defect

    lim_(R->infty) integral_SR |(partial_r-ik)e|^2
                       =4 E_D/k > 0.                   (5.3)

It would therefore be incorrect to treat J U as p plus an outgoing field,
or to use an outgoing homogeneous Green identity for e.

We give all the exterior quadratic costs. For any enclosing R_0 and
R tending to infinity, ordinary spheres are centered at the original
origin used for F and p; B_R={x:|x|<R}, S_R=boundary(B_R). Put

    Q_j^e(R)=integral_(Gj intersect B_R)
                          (|grad e_j|^2-k^2|e_j|^2).

Then

    Q_j^e(R)=4 integral_(Gj intersect B_R)|grad b_j|^2
                       =2 Fwd R+O(log R),
    integral_(Gj intersect B_R)|v_j|^2
                       =(E_D/k)R+O(log R),
    integral_(Gj intersect B_R)|f_j|^2
                       =16k E_D R+O(log R).             (5.4)

These costs are not finite outgoing energies. For completeness, any smooth
angular amplitude c satisfies

    integral_S2 exp(2ikr(t-1))c(omega)domega=O(r^-1).     (5.5)

Average c over rotations about d and integrate once in t from -1 to 1;
the average is smooth up to both endpoints. This proves (5.5) with its
endpoint terms retained. With z=p^2 conjugate(s), the leading real
Helmholtz energy of z-s is

    4k^2 w [ |F|^2
                 +Re(exp(2ikr(t-1))conjugate(F)^2) ]
                                      /(16pi^2 r^2).

Its nonoscillatory sphere integral is 2 Fwd. The oscillatory part is
O(r^-1) after sphere integration, and all differentiated remainder terms
contribute O(r^-1) there as well. Radial integration proves (5.4).
The other two formulas follow directly from the A expansion and |f|=4k|v|.
The constant term and O(log R) are allowed to depend on the unchanged
original geometry and source; they are not claimed small.

The signed flux and the full source-work pairing also have definite values:

    lim_R Im integral_SR conjugate(e)partial_r e
          =2 gamma integral_S2 t|F|^2
          =2 Im F(d)-Fwd/k,
    lim_R Re integral_SR conjugate(e)partial_r e=0,
    Re integral_(Gj intersect B_R) conjugate(e_j)f_j
          =-2 Fwd R+O(log R),
    lim_R Im integral_(Gj intersect B_R) conjugate(e_j)f_j
          =2 Im F(d)-Fwd/k.                            (5.6)

To see every cross term, the leading sphere integrand, after pulling
surface area back to the unit sphere, is

    ik/(16pi^2) {2t|F|^2
              -(2t-1)exp(2ikR(t-1))conjugate(F)^2
              -exp(-2ikR(t-1))F^2}.

Both oscillatory integrals tend to zero by (5.5); the nonoscillatory term
gives the flux in (5.6). Green on the own exterior truncation, using
e_j=0 on its complete inner wall, gives

    (e_j,f_j)_(Gj intersect B_R)
       =integral_SR conjugate(e)partial_r e-Q_j^e(R).

This proves the source-work formulas, including the forward optical term.
The limiting flux in (5.6) has no asserted sign. In particular neither
this flux nor the bulk forcing can be replaced by the outgoing norm E_D.

## 6. Mixed Green: the forward term is paid before cancellation

At every point of the complete own wall,

    v_j=delta_j q_j,
    partial_nu_j v_j=d_T.grad_Gamma_j q_j
                         -h_Gamma_j delta_j q_j-ikq_j,
    e_j=0,       partial_nu_j e_j=p^2 conjugate(q_j)-q_j. (6.1)

Here d_T=d-delta_j nu_j and h_Gamma_j=div_Gamma_j nu_j.
The first two formulas are minus the accepted v_D traces. The last
formula has no derivative-of-p contribution because U_j vanishes there.
Define the complex original-source wall moment

    C_j^p=integral_Gamma_j delta_j p^2 conjugate(q_j)^2.

For every sufficiently large R, Green gives, with the material-outward
wall normal and hence the negative inner fluid normal,

    4ik integral_(Gj intersect B_R) p^2 conjugate(v_j)^2
      = B_R(v,e)-C_j^p-Fwd,
    B_R(v,e)=integral_SR[conjugate(v)partial_r e
                                    -e partial_r conjugate(v)]. (6.2)

The Fwd term in this equation is indispensable: the complete own-wall
pairing is C_j^p-integral delta_j|q_j|^2=C_j^p+Fwd.

Here is its exact outer-sphere evaluation. For z=p^2 conjugate(s),
B_R(v,z) has leading integrand

    2ik t exp(2ikR(t-1))conjugate(A)conjugate(F)/(16pi^2),

whose integral tends to zero by (5.5). The forward endpoint also has
A(d)=0. The outgoing-outgoing part is

    lim_R B_R(v,s)=2i gamma integral_S2 F conjugate(A)
                 =-Fwd.

Since e=z-s, one obtains

    lim_R B_R(v,e)=Fwd,
    C_j^p=-4ik lim_R integral_(Gj intersect B_R)
                                      p^2 conjugate(v_j)^2. (6.3)

The integral in (6.3) is the spherical improper limit furnished by (6.2),
not an absolutely convergent exterior volume norm. The two appearances
of Fwd cancel ONLY after the full source and outgoing cross term have
been evaluated. No new opposite sign remains from this pairing.

## 7. Both walls and every hidden-fluid contribution

Use R enclosing both original materials. Up to sets of volume zero,

    Gj intersect B_R=(E intersect B_R) disjoint union O_j.

All e_j,v_j,f_j agree on E. The filled-domain calculations thus give
the exact finite-radius decompositions

    integral_(Gj intersect B_R)|grad b_j|^2
        =integral_(E intersect B_R)|grad b|^2+k^2N_j,
    integral_(Gj intersect B_R)|v_j|^2
        =integral_(E intersect B_R)|v|^2+X_j+k^2N_j,
    integral_(Gj intersect B_R) conjugate(e_j)f_j
        =integral_(E intersect B_R) conjugate(e)f-4k^2N_j. (7.1)

In particular each source-work contribution from O_j is the real,
evaluated value -4k^2N_j. The corresponding full filled energy is
4k^2N_j. Subtracting the j=1 and j=2 formulas retains exactly those
finite offsets, while the exterior divergence is common.

For an explicit accounting of hidden fluid, let

    H=(G_1 intersect G_2) minus closure(E),
    M_1=D_2 intersect G_1,       M_2=D_1 intersect G_2.

Then, up to original-wall sets of zero volume,

    N_j=integral_Mj |U_j|^2+integral_H |U_j|^2,
    X_j=integral_Mj |partial_d U_j|^2
                                +integral_H |partial_d U_j|^2. (7.2)

The two terms over H use their respective OWN fields. Their differences
are never replaced by zero. This includes every bounded component,
even if there are infinitely many.

Subtracting (6.3) on the two complete original walls removes only the
common E integral and gives the finite, source-sensitive identity

    C_1^p-C_2^p=-4ik [ integral_O1 p^2 conjugate(v_1)^2
                           -integral_O2 p^2 conjugate(v_2)^2 ],
    |C_1^p-C_2^p| <=4k [X_1+X_2+k^2(N_1+N_2)]
                    <=8k^3(N_1+N_2).                  (7.3)

The first bracket equals the two material-piece integrals plus
integral_H p^2(conjugate(v_1)^2-conjugate(v_2)^2). This is its exact
hidden-fluid term. Estimate (7.3) is an actual full-source bound by
(4.1)-(4.2), not a freely prescribed wall moment. It has no opposite
phase-current sign and is not an estimate by a strict fraction of Fwd.

There is also a compact distributional check of every surface and bulk
source. Extend U_j by zero in D_j, calling the result W_j; put
H_0=W_1-W_2 and mu=q_1 delta_Gamma1-q_2 delta_Gamma2. Then H_0 is
compactly supported H^1, LH_0=mu, and T H_0 is the compact L^2 function

    1_G1 v_1-1_G2 v_2.

There is no derivative delta here, because W_j has zero trace at its
wall. Multiplication and conjugation give the complete equation

    L(JH_0)=Jmu+4ik J(T H_0).                           (7.4)

For distributions, Jmu means multiplication by p^2 after conjugation.
Writing hats for Fourier transform with exp(-i xi.x), evaluate (7.4)
on the radiation sphere k omega. Let xi=k(2d-omega). Then

    widehat(Jmu)(k omega)
       =conjugate((k^2-|xi|^2)widehat(H_0)(xi))
       =-4k^2 w conjugate(widehat(H_0)(xi)),
    4ik widehat(J T H_0)(k omega)
       =+4k^2 w conjugate(widehat(H_0)(xi)).              (7.5)

They cancel exactly. Thus transforming only the two wall densities and
discarding the bulk defect would create a spurious radiating source.
The compact calculation keeps the hidden field U_1-U_2 inside H_0 and
uses the actual source equation, not extra off-shell measurements.

## 8. Exact comparison with E_D/k and the remaining A2 inequality

The calculation has transferred the full spectral loss to the original
source and has evaluated its exterior cost. To identify precisely what
is and is not supplied, define on the unchanged fields

    S_j(R)=integral_(Gj intersect B_R)
                                  [2|grad b_j|^2-|v_j|^2],
    S_E(R)=integral_(E intersect B_R)
                                  [2|grad b|^2-|v|^2].

Equations (3.7),(5.4),(7.1) prove

    S_j(R)=S_E(R)+||grad_(d-perp)u_j||^2,
    lim_R S_j(R)/R=lim_R S_E(R)/R=Fwd-E_D/k>0.           (8.1)

The complete bounded filled contribution is positive and finite. It
does not create an opposite sign; divided by R it tends to zero. Both
the Fwd growth coefficient and the E_D/k growth coefficient are carried
by the common unbounded exterior. Merely strengthening the compression
norm or the bounded-domain spectral gap does not change these identities.

For the A2 application, retain the exact accepted collar hypotheses and
the complete quantities C(s),L_j(s) in part6 of edce6d1507222d53. No such
collar is claimed for an arbitrary CB pair. That accepted identity is

    C(s)+L_j(s)=-Fwd.

Thus its proposed independent A2 lower bound

    L_j(s)>=-C(s)-E_D/k

is equivalent, on this same actual source, to Fwd<=E_D/k. The present
global multiplier realizes its exact unpaid comparison in either form

    lim_R S_E(R)/R <= 0,                                (8.2)

or, equivalently,

    lim_R Q_j^e(R)/(2R)
       <= (1/4) lim_R integral_SR |(partial_r-ik)e|^2.    (8.3)

The left side in (8.3) is Fwd and the right side is E_D/k, with EVERY
term evaluated in (5.3)-(5.6). An independent two-wall geometric proof
of (8.2) would be a contradiction to (1.1). None is supplied by the
bounded spectral loss: the exact filled term in (8.1) has the other
sign and only contributes a finite offset. The complete source moment
(7.3) is complex and bounded, not the signed exterior growth estimate
(8.2). Equation (4.5) shows why pairing the defect against its transformed
derivative cannot turn it into that estimate by discarding a bulk term.

This does not prove (8.2) impossible for a hypothetical distinct matching
pair. It identifies the additional physical comparison required for
this mechanism. No arbitrary outgoing test field is substituted for
the original source, and no statement about a uniform estimate on free
densities is used to reject an actual-pair estimate.


## 9. Detailed convergence, Green-domain, and scope checks

A smooth multiplier m with bounded derivatives through order two on
closure(O) takes C_c^infinity approximants to H_0^1 approximants, and
Delta(mz)=m Delta z+2grad m.grad z+(Delta m)z is L^2 for z in Dom(A_O).
This proves the product-domain claim for coordinate multiplication and
every m_a used in Section 2, without a boundary regularity theorem.
Pairing L_O((d.x)u)=2partial_d u with any y in H_O gives
(y,partial_d u)=(L_Oy,(d.x)u)/2=0.
The case a=0 of the compression bound is ||Pi||<=1.

The spectral coefficient of h is 4ik(e_l,Jv)/(k^2-lambda_l) away from
the full kernel. Since
sup_(lambda_l!=k^2) (1+lambda_l^2)/(k^2-lambda_l)^2 is finite, Parseval
gives convergence of this series in the graph norm of A_O. Moreover
sum |(e_l,Jv)|^2/|lambda_l-k^2|
 <=g_O^(-1)||Jv||^2<infinity.
The signed sum in (3.3) is therefore absolutely convergent, retaining
every lower eigenvalue, and gives the same Helmholtz energy by spectral
diagonalization. No sign has been attached to an individual denominator.

The correction estimates in (3.4) include the kernel. Since
||Pi Ju||<=||u||/sqrt(2), the triangle inequality gives
||Pi(Ju-u)||>=(1-1/sqrt(2))||u||.
Also ||Ju-u||^2=2N-2Re(u,Ju), while
|(u,Ju)|=|(u,Pi Ju)|<=N/sqrt(2). This proves the second bound.
The identity (u,f)=0 gives (Ju-u,f)=(Ju,f)=-4k^2 N.
Using the zero Dirichlet trace, its real part is minus the Helmholtz
energy of e. With e=-2ip b, the pointwise positive identity (3.6)
then proves all the filled b-integrals in (3.7).
If grad_(d-perp)u=0, zero extension of u, legitimate for H_0^1, has
zero transverse derivatives. Its Sobolev restrictions to almost every
transverse plane are constant, and compact support forces those
constants to be zero. Thus a nonzero u has a strictly positive last
quantity in (3.7).

For the weak conormal form, if eta belongs to H_0^1, the defining
distributional equation for z makes B_O(eta,z)=0. If instead L eta=0
weakly and z belongs to H_0^1, density gives
integral grad(conjugate eta).grad z-k^2 integral conjugate eta z=0.
The actual v is H^1(O), because the original field is smooth up to its
own wall in a bounded enclosing set. These observations prove (4.4)
from L_Oh=f and L_OPi w_0=0. They also justify the use of the full
H^1/H_0^1 conormal functional without assuming trace charts everywhere.

In (4.5) L(Jv) is the differential expression, not a declaration that
Jv lies in the Dirichlet operator domain. The actual U is smooth on
the closure of its filled region from its own fluid, so v,Tv and the
displayed source terms are L^2 there. Distributional integration by
parts using u in H_0^1 gives
(u,Tv)=(-partial_d u+ik u,v)=(-Tu,v)=-||v||^2.
Complex scalar conjugation in the first slot gives
(L(Jv),Ju)=-4ik(JTv,Ju)=-4ik(u,Tv), which proves the cancellation
with the sign printed in (4.5).

For the sphere averaging step (5.5), the rotation average about d of a
smooth function c on S^2 is a smooth function of t on [-1,1]. Near
each pole, Taylor expansion in two tangent coordinates followed by
circular averaging removes odd degrees and produces powers of
1-t^2; the same argument applied to derivatives gives endpoint
smoothness. Therefore integration by parts in
2pi integral_(-1)^1 exp(2ikr(t-1))bar c(t)dt bounds it by C/r,
including its endpoint terms. The actual F is smooth by its compact
source integral. Thus every stated oscillatory cross term has this
bound. Differentiating that same compact integral gives the uniform
O(r^-2) derivative remainders used in Sections 5--6. Sphere integration
of the energy remainder is O(1/r) and radial integration is O(log R),
while all flux remainders in Sections 5--6 tend to zero. This supplies
the finite-radius and full far-field justification for all those limits.

The hidden-domain decompositions in Section 7 are measure identities:
their omitted sets lie on Gamma_1 union Gamma_2, a volume-null set.
They use no finite-component decomposition and no equality of the fields
on H. Extending the zero-trace fields by zero creates no first-derivative
surface delta. Their difference vanishes on E and outside an enclosing
ball; hence H_0 is compactly supported H^1. The source equation follows
from the accepted distributional original-wall equation. Product
differentiation for a compact distribution z gives
L(Jz)=J(Lz)+4ik J(Tz).
Also hat(TH_0)(xi)=i(d.xi-k)hat H_0(xi) and
hat(Jz)(eta)=conjugate(hat z(2kd-eta)).
Since |k(2d-omega)|^2=k^2(5-4t), substitution gives both signs in
(7.5), with no off-shell physical measurement assumption.

Finally, all C(s),L_j(s) references in Section 8 mean the exact part 6
formulas of edce6d1507222d53 under every part 5 hypothesis. The sphere
origin used for this proof need not be the collar center: multiplying
F by the unit phase exp(ik omega.o) does not change E_D or Fwd.
The current proof does not use any collar for its parts 1--6 or for
the displayed identities for S_E. Only its conditional A2 translation
uses that additional geometry. Substituting the independently evaluated
limits (5.3) and (5.4) into (8.3) gives Fwd<=E_D/k exactly, and
(8.1) gives the equivalent nonpositive S_E growth target.
No such contrary estimate has been deduced from the spectral loss.

## 10. Prior method and non-conclusions

Harrell and Stubbe, Trace identities for commutators, with applications
to the distribution of eigenvalues, arXiv:0903.0563v1 (2009),
Theorems 2.1--2.2 with proofs, Section 3 Proposition 3.1 and formulas
(3.6)--(3.8), and the opening Section 6 unitary identities, record the
exponential-multiplier commutator/moment mechanism. Their operator G
is linear and domain-preserving, their H self-adjoint, and their P a
spectral projection. Here these correspond to m_a,A_O,Pi only after
the product-domain check. The antilinear J is introduced separately
using ordinary conjugation and the real Dirichlet operator.
The individual moments and compression bound have been derived in full
in Section 2; no abstract trace theorem is invoked as a proof premise.

Demirel and Harrell, On semiclassical and universal inequalities for
eigenvalues of quantum graphs, arXiv:0911.1896v1 (2009), Theorem 2.13
and the exponential step in the proof of Theorem 2.11, were a pointer
to that original method. No graph vertex, topology, or low-spectrum
ordering hypothesis is transferred to a filled domain.
These two citations acknowledge method overlap and do not furnish an
original scattering-source estimate.

The conclusion is exactly the complete modulation/source-cost statement.
All resonances, hidden fluid, original-wall source data and outgoing
cross terms remain. A1/A2, a weaker matching-pair contradiction, and
general CB/SC uniqueness remain unproved by this calculation.
It does not establish that an independent opposite geometric estimate
is impossible. The local polynomial transfer and the separate actual-plane
projection are outside this theorem and are not premises.

## intuition
A full Dirichlet eigenspace has a numerical plane-modulation loss, but applying that modulation to the unchanged physical field pays a nonzero resonant correction and a noncompact source. The exact exterior cost and all two-wall/hidden-fluid terms determine the S_E comparison; no contrary A2 estimate is asserted.

 succeeded in 0ms:
---
fact_id: 2c98210dc59fde04
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [edce6d1507222d53, e134fee5ad2d6fa8]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete actual-wall source rank and phase current

Fix k>0 and d in the unit sphere S^2, and retain the coefficient-one
incident plane p(x)=exp(ik d·x). Let D be a nonempty bounded open subset
of R^3 with complete compact embedded one-sided C-infinity boundary
Gamma and connected own exterior G=R^3\closure(D). Let U=p+s be its
actual sound-soft field: (Delta+k^2)U=0 in G, U=0 on all of Gamma,
and s is outgoing. Use the full complex far-field convention
s(R omega)=exp(ikR)F(omega)/(4 pi R)+O(R^-2), uniformly in omega in S^2.
The solution is locally H^1 up to the wall and therefore smooth there,
as supplied in fact edce6d1507222d53. Put q=partial_nu U, where nu points
from D into G. Every wall derivative below is its actual fluid-side
limit. The material and boundary need not be connected.

Let g be the induced metric on Gamma, nabla_Gamma its Levi-Civita
covariant derivative, and d_Gamma its exterior derivative. Tensor norms
and inner products use g. Define the real one-form and its dual vector
field
    kappa=Im(conjugate(q)d_Gamma q),       K=kappa^sharp.
Area means induced two-dimensional surface measure.

1. At every y in Gamma and for every real theta, the real field
w_theta=Im(exp(-i theta)U) has a nonzero finite full boundary Taylor
derivative. At every y the complex tangential derivatives of q span
C over R. Equivalently, in every smooth wall chart centered at y there
are finite multiindices alpha,beta with
    Im(conjugate(partial^alpha q(y))partial^beta q(y)) != 0.
There are integers N,M>=0 and constants c,c_K>0, depending on this
fixed field and its complete wall, such that
    sum_(j=0)^N |nabla_Gamma^j Im(exp(-i theta)q)(y)|^2 >= c
        for every y in Gamma and theta in R,
    sum_(j=0)^M |nabla_Gamma^j kappa(y)|^2 >= c_K
        for every y in Gamma.
In particular the complete current jet is nonflat at every wall point,
including every critical zero of q.

Here is the first nonzero current term in smooth coordinates z=(z1,z2)
centered at y. Let P_m be the first nonzero homogeneous Taylor term of q,
of degree m>=0. If Omega=Im(conjugate(P_m)dP_m) is nonzero, it is the
first homogeneous term of kappa, of coefficient degree 2m-1. If Omega=0,
one constant phase rotation makes P_m=A_m real and nonzero. The first
nonzero imaginary homogeneous term then has some degree n>m; call it
B_n. The first term of kappa is
    A_m dB_n-B_n dA_m,
of coefficient degree m+n-1, and its contraction with
E_z=z1 partial_z1+z2 partial_z2 is (n-m)A_m B_n != 0.
These are finite Taylor assertions; convergence of wall jets is not
asserted.

2. Put S=d nu on the tangent bundle, H=tr S, and |S|^2=tr(S^2).
For the actual fluid collar x=y+t nu(y), t>=0, let
J=Im(conjugate(U)grad U). Its divergence in G is zero, and
    U(y+t nu)=tq-(H/2)t^2 q
       +(t^3/6)[(H^2+|S|^2-k^2)q-Delta_Gamma q]+O(t^4),
    Im(conjugate(U)d_y U)=t^2 kappa+O(t^3),
    J(y+t nu)·nu(y)=-(t^3/3)div_Gamma K+O(t^4).
The second formula is the tangential covector pulled back to Gamma;
its vector version has first term t^2 K. The remainders are uniform
on compact wall charts with any fixed number of tangential derivatives.
Only t>=0 in actual fluid is involved.

3. There are C,epsilon_0>0 and integers N_0,M_0>=1, depending on U and
the entire Gamma, such that for every real theta and
0<epsilon<=epsilon_0,
    area{y: |Im(exp(-i theta)q(y))|<=epsilon}
        <= C epsilon^(1/N_0),
    area{y: |kappa(y)|<=epsilon}
        <= C epsilon^(1/M_0).
Thus q cannot lie in any fixed real complex line exp(i theta)R on a
positive-area subset of Gamma, and kappa is nonzero almost everywhere.
No constants uniform over a class of geometries or fields are asserted.

4. For the following curve assertions, let D_1,D_2 and U_1,U_2 each
satisfy the one-obstacle hypotheses for this same p. Assume their
complete complex far fields agree. Let E be the unbounded connected
component of G_1 intersect G_2, and let C_curve be a smooth embedded
closed curve contained in Gamma_1 intersect Gamma_2 intersect boundary E
where the two normals are not parallel. Only on E are the fields
identified. Their complete one-sided Cartesian jets agree on C_curve;
there grad U_j=0 and q_j=partial_nu_j U_j=0.

For either original wall choose smooth periodic coordinates (s,r)
near C_curve, with s arclength of period L>0 and r=0 the curve. Define
a_l(s)=partial_r^l q_j(s,0)/l! for integers l>=1. With a prime meaning
d/ds, put
    D_ij=Im(conjugate(a_i)a_j),
    E_ij=Im(conjugate(a_i)a_j').
The exact finite-jet identities, written as formal Taylor series only,
are
    kappa_r ~ sum_(1<=i<j) (j-i)D_ij r^(i+j-1),
    kappa_s ~ sum_(i,j>=1) E_ij r^(i+j),
    D_ij'=E_ij-E_ji,
    d kappa=2 d(Re q_j) wedge d(Im q_j).
Here kappa=kappa_r dr+kappa_s ds on the selected wall.
At every point of C_curve at least one finite mixed s,r derivative
of these current components is nonzero, although kappa itself is zero
on the curve.

If on a connected arc a single constant phase rotation gives
    Re q_j=A(s)r^a+O(r^(a+1)),
    Im q_j=B(s)r^b+O(r^(b+1)),
where 1<=a<b are integers and A,B are smooth real functions with AB
nowhere zero, then
    kappa_r=(b-a)AB r^(a+b-1)+O(r^(a+b)),
    kappa_s=(AB'-BA')r^(a+b)+O(r^(a+b+1)).
All curve remainder assertions hold with fixed tangential derivatives
on compact subarcs.

The exact transport that can be applied to a rigorously derived
amplitude equation is as follows. On a connected interval let
sum_(l=0)^r c_l(s)A^(l)(s)=F(s), with r>=1, smooth real c_l,
c_r nowhere zero, and smooth complex A,F. Set
Y=(A,A',...,A^(r-1))^T, f=e_r F/c_r, and let B be the real companion
matrix whose superdiagonal entries are one and last row is
(-c_0/c_r,...,-c_(r-1)/c_r). The vector e_r is the last coordinate
vector. For W=Im(conjugate(Y)Y^T),
    W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
For two systems Y_i'=B_iY_i+f_i, Y_j'=B_jY_j+f_j with real matrices
and possibly different sizes, M_ij=Im(conjugate(Y_i)Y_j^T) satisfies
    M_ij'=B_iM_ij+M_ijB_j^T
             +Im(conjugate(f_i)Y_j^T+conjugate(Y_i)f_j^T).
If f=0 and Phi(s,s0) is the real fundamental matrix, then
W(s)=Phi(s,s0)W(s0)Phi(s,s0)^T. If f=0 and B is L-periodic, then W(L)=M W(0)M^T,
where M=Phi(L,0). If this solution Y is also L-periodic, then
W(0)=M W(0)M^T. The latter additional hypothesis holds for the
actual smooth periodic amplitudes when this identity is applied
on the closed curve.
For r=2, w=Im(conjugate(A)A') obeys
    w'=-(c_1/c_2)w+Im(conjugate(A)F)/c_2.
These statements do not remove forcing or allow division at a zero
of the top coefficient.

Here is a precise conditional periodic-kernel consumer. On wall 1
let V=span_R{Re U_1,Im U_1}, a two-dimensional real space of actual
fields. For w in V put
a_l[w](s)=partial_r^l(partial_nu_1 w)(s,0)/l!.
Define V_n={w in V: a_l[w] identically zero for 0<=l<n}, n>=1.
Then V_1=V, V_n eventually equals {0}, and
    sum_(n>=1)dim_R(V_n/V_(n+1))=2.
For any index set A of positive integers and any real linear
differential operators L_n with smooth periodic coefficients, suppose
V_n=V_(n+1) for n outside A and
    L_n a_n[w]=0 for every w in V_n, n in A.
With ker_per L_n={a in C-infinity(R/(LZ);R):L_n a=0}, one has
    2 <= sum_(n in A)dim_R ker_per L_n.
Thus a proved upper bound of one would exclude such a pair.
Existence of a family with that upper bound is not asserted; a
leading recurrence by itself supplies no such bound. In particular
a later forced amplitude is not replaced by a homogeneous one.

5. There is the following explicit consequence in the exact additional
scope of fact e134fee5ad2d6fa8(B). Suppose the loop of part 4 is
orthogonal, nu_1·nu_2=0. Orient its parametrization gamma by
gamma'=nu_1 cross nu_2, put tau=nu_1'·nu_2, and assume tau is nowhere
zero on the whole loop. In the exact tube
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s), write the walls as
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x), with
f(s,0)=f_y(s,0)=g(s,0)=g_x(s,0)=0. Define
beta_1=f_yyy(s,0), beta_2=g_xxx(s,0), delta=beta_1-beta_2.

After a single constant phase rotation of both physical fields, their
real and imaginary parts have distinct even transverse orders m<n
and nowhere-zero real leading amplitudes a_m,a_n:
their leading homogeneous normal polynomials are respectively
a_m(s)Im(x+iy)^m and a_n(s)Im(x+iy)^n. The predecessor supplies these
orders and amplitudes, including
    a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau), l=m,n.
For wall 2 use r=x and set A=m a_m, B=n a_n. For wall 1 use r=y and set
A=-m(-1)^(m/2)a_m, B=-n(-1)^(n/2)a_n.
On each wall put D_mix=AB. It is nowhere zero on the entire loop and
    D_mix'=[-tau'/tau+(m+n+2)delta/(6tau)]D_mix,
    D_mix(s)=D_mix(0)|tau(0)|/|tau(s)|
       exp((m+n+2)/6 integral_0^s delta/tau),
    kappa_r=(n-m)D_mix r^(m+n-3)+O(r^(m+n-2)),
    kappa_s=(n-m)delta D_mix/(6tau) r^(m+n-2)
                +O(r^(m+n-1)),
    Im(conjugate(partial_r^(m-1)q_j)
                     partial_r^(n-1)q_j)|_(r=0)
        =(m-1)!(n-1)! D_mix != 0.
The current and determinant are unchanged by the constant phase
rotation. Periodicity recovers only the already accepted condition
integral_0^L delta/tau=0. It supplies no further exclusion after that
condition holds, and explicitly retains the later physical phase.

6. The local limitation is real: for every k>0 there are two smooth
transverse local zero walls with accessible straight intersection,
smooth nonanalytic wall germs, and a common actual local-fluid
Helmholtz field U=exp(iks)v(x,y), with v=xy+h and h flat at (0,0),
whose first-wall source in coordinate r=x is
    q(s,r)=exp(iks)Q(r), Q(r)=r+flat(r), Q real smooth.
They satisfy
    Im(conjugate(q_r(s,0))q_sr(s,0))=k,
    kappa_s=k Q(r)^2, kappa_r=0.
The proof supplies the complete functions, the actual local fluid
domains, and both normal source distributions. Each local field has
no analytic full-neighborhood continuation across its edge.
This is a local diagnostic, not a bounded physical scattering pair,
a closed-loop example, or an outgoing source for p.

The theorem concerns the complete original physical source. It proves
neither a source-budget upper inequality nor phase locking of an
actual boundary-control kernel. It does not exclude a general matching
pair or establish general N/X/CB/SC uniqueness. All constants in parts
1 and 3 concern a fixed actual field, and every equality and continuation
is confined to the specified actual fluid domains.

## proof
# Proof

## 1. Dependencies, actual domains, and interior continuation

The predecessors are edce6d1507222d53 and e134fee5ad2d6fa8.
The first supplies smoothness up to the complete original smooth wall
and the actual outgoing/source convention under precisely the
one-obstacle hypotheses here; its proof Section 0 was read.
The second is used only for the orthogonal, nowhere-zero-twist
consequence in Section 9 of this proof, with all its hypotheses retained.
Its full statement and carrying physical-phase consequence were read.

The finite-boundary-order argument below is reproduced and checked
in full. It is not imported by enlarging the planar-third-angle
statement of f240adcc527d81d1. Its proof Section 1 and the historical
C044 proof contain this argument, but here the argument itself is part
of the submission. The open-patch constant-phase obstruction already
appears in ccec61f8b1a236b2; the present conclusion concerns finite jets
at every point and the resulting complete current and area estimates.
No unverified general-curve recurrence is a premise.

For completeness, the interior continuation and common-exterior
identification used here have direct constant-coefficient proofs.
For a smooth Helmholtz solution u in a ball, Green's formula with
Phi_k(z)=exp(ik|z|)/(4pi|z|), satisfying
(Delta+k^2)Phi_k=-delta_0, gives its values on a smaller ball as
integrals over the larger sphere of u and its normal derivative
against Phi_k and its normal derivative. The kernels are separated
from their singularities. At an interior point their square-root,
reciprocal and exponential power series converge in a complex
neighborhood uniformly in the sphere variable. Termwise integration
therefore yields a convergent power series for u. This proves interior
real analyticity. The set of points where the entire jet of an
analytic solution is zero is relatively closed by continuity of
each derivative and relatively open by Taylor convergence. In a
connected domain an open zero set consequently propagates throughout.

For the common-exterior identification, the complete original-source
formula in edce6d1507222d53(1) gives
 s_j(x)=-integral_(Gamma_j)Phi_k(x-y)q_j(y)dS_y.
It applies separately in each actual G_j, and in particular outside
one ball containing both original walls. Thus v=s_1-s_2 is a signed
sum of two fixed compact-source integrals there. The smooth densities
and compact surfaces justify all derivatives of these separated kernels.

In this compact-source representation put x=R omega and t=1/R.
Since
 |R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
the kernels, after factoring exp(ikR)/R, have genuinely convergent
power series in t near zero, uniformly in omega and y and with all
fixed angular derivatives. The apparent quotient
[sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity.
Thus
 v(R omega)=exp(ikR)sum_(h>=0)R^(-h-1)b_h(omega),
where b_0=F_v/(4pi). Substitution in the polar Helmholtz equation gives
 2ik(h+1)b_(h+1)=[Delta_(S^2)+h(h+1)]b_h.
Here Delta_(S^2) is the unit-sphere Laplace-Beltrami operator. If F_v=0, induction makes every b_h zero.
Convergence gives v=0 outside a sphere, and interior continuation
propagates this only through its connected domain. Applied to s_1-s_2,
this proves U_1=U_2 in the unbounded common component E. No regularity
or connectedness of the entire boundary of E is needed.

For every real theta the field
 w_theta=Im(exp(-i theta)U)
is a smooth real solution with zero Dirichlet wall trace. It is not
zero in G: along x=R d it equals
 sin(kR-theta)+O(R^-1),
which tends to one along R=(theta+pi/2+2pi h)/k as integers h tend to
infinity. If it vanished on an interior open set, the preceding
continuation argument would make it zero in connected G, a contradiction.
The same reasoning applies to every nontrivial real linear combination
of Re U and Im U, since it is a nonzero constant multiple of some w_theta.
It also proves their real linear independence. These components of the
one fixed physical field do not introduce a second incident measurement.

## 2. Complete finite-boundary-order proof

We first prove the following local harmonic assertion in dimension b.
Let Omega be the side x_b>f(x') near zero, where f is real smooth,
f(0)=Df(0)=0 and the operator norm of D^2 f is at most M_f.
Let v be real harmonic in Omega, smooth to and zero on its graph,
and nonzero on every interior open subset. Then its full jet at zero
is nonzero. All radii below are chosen so that the balls remain in
this graph chart; no artificial chart boundary enters an integral.

For an interior center y and radius t put X=x-y, w=t^2-|X|^2, and
integrate over Omega intersect B_t(y):
 H_y(t)=integral v^2 w,
 I_y(t)=integral |grad v|^2 w^2,
 J_y(t)=integral (X·grad v)^2 w.
The quantities are nonnegative and H_y(t)>0. The graph trace of v
and the vanishing spherical weight eliminate the corresponding
boundary terms. Integrating div(v grad v w^2) gives
 I_y=4 integral v(X·grad v)w.                            (2.1)
Integrating div(X v^2 w) and differentiating H_y gives
 t H_y'=(b+2)H_y+I_y/2.                                (2.2)
Indeed div(X v^2 w) integrates to zero and its integral is
 (b+2)H_y+2 integral v(X·grad v)w
                 -2t^2 integral v^2,
while H_y'=2t integral v^2.

Let nu_Omega be the outward normal of the graph side. The product
rule and Delta v=0 give
 div(|grad v|^2 X-2(X·grad v)grad v)=(b-2)|grad v|^2.
On the graph grad v=(partial_nuOmega v)nu_Omega, so this vector's
outward flux is -(X·nu_Omega)|grad v|^2. Integrating against w^2,
using grad(w^2)=-4wX, yields
 t I_y'=(b+2)I_y+8J_y+B_y,
 B_y=integral_(graph intersect B_t(y))
             (X·nu_Omega)|grad v|^2 w^2.                (2.3)
In detail the integrated identity is
 -B_y=(b-2)I_y-4 integral |grad v|^2 |X|^2 w+8J_y.
Replace |X|^2 by t^2-w and use
I_y'=4t integral |grad v|^2 w to obtain (2.3).
Thus the boundary term has the displayed plus sign.

Cauchy-Schwarz in (2.1) gives I_y^2<=16H_yJ_y. On a radius range
where X·nu_Omega>=0 on the graph, the quotient N_y=I_y/H_y obeys
 N_y'=B_y/(tH_y)+8J_y/(tH_y)-N_y^2/(2t)>=0.            (2.4)
By (2.2), d(log H_y)/d(log t)=b+2+N_y/2, so log H_y is convex
as a function of log t. All these identities hold at regular radii
and then in integrated form: the weighted integrals are absolutely
continuous, and the zero weights remove the spherical edge terms.
For 0<t_1<t_2<t_3 in this range,
 log[H_y(t_2)/H_y(t_1)] <=
 [log(t_2/t_1)/log(t_3/t_2)]log[H_y(t_3)/H_y(t_2)].       (2.5)

It remains to arrange the sign without any convexity of the wall.
Fix A_f>M_f+1. For each sufficiently small r>0 put a=A_f r^2 and
y=a e_b, which is interior. At a graph point with |x|<=r,
 (x-y)·nu_Omega=
 [x'·Df(x')-f(x')+a]/sqrt(1+|Df(x')|^2)>=0.
To check the estimate, write
 x'·Df(x')-f(x')=
 integral_0^1 t x'^T D^2f(tx')x' dt;
its absolute value is at most M_f|x'|^2/2.
Every point of B_(r-a)(y) lies in B_r(0), so (2.4)-(2.5) apply
for all t<=r-a with this fixed center y.

Define the positive nondecreasing function
 G_0(r)=integral_(Omega intersect B_r(0))v^2(r^2-|x|^2).
Centers separated by a obey the pointwise comparison
 (t^2-|x-y|^2)_+ <= ((t+a)^2-|x|^2)_+.
When the left side is positive,
 |x|^2-|x-y|^2<=2a|x-y|+a^2<=2at+a^2,
which proves the comparison, including its support. Interchanging
the centers proves the reverse-center version. Hence for
 t_1=r/4-a, t_2=r/2+a, t_3=r-a,
which are positive and ordered for sufficiently small r,
 H_y(t_1)<=G_0(r/4), H_y(t_2)>=G_0(r/2),
 H_y(t_3)<=G_0(r).
Substitution in (2.5) is legitimate in both ratios and gives
 log[G_0(r/2)/G_0(r/4)] <= L(A_f r)log[G_0(r)/G_0(r/2)],
 L(e)=log[(1/2+e)/(1/4-e)]/
                         log[(1-e)/(1/2+e)].            (2.6)
The function L is positive and smooth near e=0, with L(0)=1,
so L(e)<=1+C_f e on a fixed small nonnegative interval.

Choose r_0 in that interval and put r_h=2^(-h)r_0 and
F_h=log[G_0(r_h)/G_0(r_(h+1))]>=0. Formula (2.6) gives
 F_(h+1)<=L(A_f r_h)F_h,
 F_h<=F_0 exp(C_f A_f sum_(j>=0)r_j)=:C_*<infinity.
Consequently
 G_0(r_h)>=G_0(r_0)exp(-h C_*).
For r_(h+1)<=r<=r_h use G_0(r)>=G_0(r_(h+1)).
Since r_h=2^(-h)r_0, this gives G_0(r)>=c_* r^B for some
finite positive B and c_*>0, after increasing B if needed.
If every Taylor derivative of v at zero vanished, smooth Taylor
estimates in a flattened boundary chart would give
|v(x)|<=C_q|x|^q on the one-sided chart for each positive integer q.
The chart distance and |x| are locally comparable. Integration would
give G_0(r)<=C'_q r^(2q+b+2), contradicting the fixed power lower bound
when 2q+b+2>B. This proves the harmonic assertion.

For a real Helmholtz field w in three dimensions, the function
v(x,z)=exp(kz)w(x) is harmonic in the four-dimensional product of its
one-sided chart with a z interval. The product boundary is a smooth
graph independent of z, and v has zero graph trace. Nontriviality on
each interior open subset is inherited from w. If the entire jet of w
at a wall point were zero, so would be the jet of v at that point
with z=0. The harmonic assertion excludes this. Applied to the
w_theta of Section 1, this proves the finite boundary order for
every constant real phase at every original wall point. This proof
never constructs a Helmholtz field inside material and never assumes
convergence of a smooth boundary Taylor series.

## 3. The complete original source jet and compactness

In a smooth fluid normal collar the Euclidean metric is
dt^2+g_t, with
 g_t(v,w)=g((Id+tS)v,(Id+tS)w).
Writing H_t=partial_t log(sqrt(det g_t)), the real collar equation is
 U_tt+H_t U_t+Delta_(g_t)U+k^2 U=0.                      (3.1)
At t=0 its value is zero and U_t=q.

Fix y and theta and suppose every tangential derivative at y of
Im(exp(-i theta)q) is zero. Every tangential derivative of w_theta
itself at t=0 is already zero, from the entire Dirichlet trace.
We prove by induction on normal order that
partial_y^alpha partial_t^j w_theta(y,0)=0 for every multiindex alpha.
Orders j=0,1 are the two data just stated. For j>=2, differentiate
(3.1) j-2 times in t and arbitrarily in y. The coefficient of
partial_t^j is one. Every other term is a smooth real coefficient
times a derivative with normal order at most j-1, possibly with
more tangential derivatives. The induction hypothesis makes all
such terms zero. Thus the full one-sided jet is zero. This contradicts
Section 2. Smooth coordinate changes preserve flatness.

If all complex tangential q derivatives at y spanned a real space
of dimension at most one, there would be a real theta annihilating
their imaginary parts after multiplication by exp(-i theta).
This is precisely the excluded case. The span is therefore C,
and two finite derivatives have a nonzero real two-by-two determinant,
equivalently the imaginary determinant in part 1 of the statement.

For the uniform order, write q_R=Re q, q_I=Im q, and define the
symmetric real two-by-two matrix
 G_N(y)_(ab)=sum_(j=0)^N
       <nabla_Gamma^j q_a,nabla_Gamma^j q_b>,
       a,b in {R,I}.
Covariant and coordinate derivatives up through a finite order are
related by triangular real transformations with the identity at the
top order. Thus they generate the same span. At every y some finite
N makes G_N(y) positive definite by the just proved rank result.
This remains true on a neighborhood by continuity. A finite cover
of compact Gamma and monotonicity G_(N+1)>=G_N as quadratic forms
give a single N for which G_N is positive definite everywhere.
Its least eigenvalue has a positive minimum c.
The unit coefficient vector (-sin theta,cos theta) has quadratic
form exactly
sum_(j=0)^N|nabla_Gamma^j Im(exp(-i theta)q)|^2.
This proves the claimed phase-uniform bound on the complete wall.

## 4. First nonzero source current, including critical zeros

Take smooth coordinates z on the wall at a point. Section 3 ensures
that q has a first nonzero finite homogeneous Taylor polynomial P_m.
Multiplying finite Taylor expansions shows that the first possible
current coefficient is Im(conjugate(P_m)dP_m), of degree 2m-1.
If it is nonzero, no higher q term can contribute at that degree.

If it is zero, write P_m=A+iB with real homogeneous polynomials.
If A is identically zero, rotate by a constant phase first. On a
connected ball where A!=0, A dB-B dA=0 says d(B/A)=0.
The ratio is a real constant c there; the polynomial B-cA vanishes
on an open set and hence is the zero polynomial (successive
one-variable polynomial identities prove this). Therefore P_m has
one constant complex phase globally. Rotate to make it real A_m.
Section 3 still excludes vanishing of all imaginary derivatives,
so the rotated imaginary part has a first nonzero homogeneous
polynomial B_n at a finite n>m.

Write the rotated q=a+ib. Its current is a db-b da. The first
homogeneous coefficient is
 A_m dB_n-B_n dA_m,
because a starts at m and b at n; every unused term has strictly
higher coefficient degree. Euler's identities for homogeneous
polynomials give its contraction with E_z as (n-m)A_m B_n.
Both factors are nonzero polynomials and n-m>0, so this product
is nonzero. Thus the current has a nonzero finite jet at this point.
This covers m=0, for which the first possible expression
Im(conjugate(P_0)dP_0) is zero, and all critical zeros m>=1.
All order comparisons are finite smooth Taylor comparisons.

At each point some finite tensor derivative of kappa is nonzero.
For a sufficiently large finite M its squared derivative sum is
positive on a neighborhood. The finite-cover argument on compact
Gamma, followed by a positive minimum, gives c_K and one M for the
whole wall. No convergence or geometry-uniform order has entered.

## 5. The actual one-sided fluid current

The metric formula in Section 3 gives
 H_t=tr[S(Id+tS)^(-1)], H_0=H,
 partial_t H_t|_0=-tr(S^2).
At t=0 all tangential derivatives of U vanish. Evaluate (3.1) and
its first t derivative there:
 U_t=q, U_tt=-Hq,
 U_ttt=(H^2+|S|^2-k^2)q-Delta_Gamma q.                   (5.1)
In differentiating Delta_(g_t)U, the derivative of its coefficients
acts on a zero tangential jet; the remaining term is Delta_Gamma q.
Taylor's theorem gives the stated cubic field expansion with
smooth tangential remainders.

For J=Im(conjugate(U)grad U), the Helmholtz equation and real k give
 div J=Im(grad(conjugate(U))·grad U-k^2|U|^2)=0.
The pulled-back tangential one-form is
Im(conjugate(U)d_y U)=t^2 kappa+O(t^3).
Conversion to physical tangential vectors uses g_t and Id+tS,
both agreeing with their t=0 values to order t, so the leading
vector term is t^2 K.

For the normal component write U=tq+t^2 a+t^3 b+O(t^4), where
a=-Hq/2 and b is one sixth of the last expression in (5.1).
The coefficient at t^2 of Im(conjugate(U)U_t) is
Im(conjugate(q)a)=0. Its coefficient at t^3 is
2Im(conjugate(q)b)=-(1/3)Im(conjugate(q)Delta_Gamma q).
The product rule gives
div_Gamma K=Im(conjugate(q)Delta_Gamma q),
since the contraction of conjugate(grad_Gamma q) with grad_Gamma q
is real. This proves the displayed normal component and its sign.
In particular its first normal divergence cancels the first tangential
divergence, as required by div J=0.
For every mixed tangential jet of kappa, the corresponding mixed jet
of the coefficient of t^2 in the actual pulled-back current equals it.
Nonflatness therefore has a genuine fluid-side coefficient.
No sign of div_Gamma K or nonzero integrated flux is claimed.

## 6. Whole-wall sublevel estimates

We prove the elementary real one-dimensional estimate used here.
Let f be C^r on a bounded interval, r>=1, and |f^(r)|>=a>0 everywhere
on it. If the set S_e={x:|f(x)|<=e} has length ell>0, select
r+1 ordered points x_0,...,x_r in its closure with consecutive
spacings at least ell/(2r). One way is to use the distribution
function of Lebesgue measure restricted to S_e and choose successive
measure quantiles; coordinate distance is at least the intervening
measure. If an endpoint is not attained in the open interval,
approximate from within it, leaving the factor 2 in the spacing.
At each chosen point |f|<=e by continuity. The order-r divided
difference is
 sum_(j=0)^r f(x_j)/product_(l!=j)(x_j-x_l),
and its modulus is at most (r+1)e(2r/ell)^r.
Repeated Rolle's theorem applied to f minus its degree-r interpolation
polynomial identifies this divided difference with f^(r)(xi)/r!
for a point between the selected endpoints. Its modulus is at least
a/r!. It follows that
 length S_e <= C_r(e/a)^(1/r).                            (6.1)
Limit approximations handle unattained quantiles; sets of length zero
already obey the estimate.

Let f_theta(y)=Im(exp(-i theta)q(y)). At every point of the compact
product Gamma times R/(2pi Z), Section 3 gives a nonzero finite
coordinate derivative of f_theta. If its order r>=1, the symmetric
order-r derivative tensor is nonzero. Its homogeneous directional
polynomial cannot be identically zero; therefore some fixed coordinate
direction v has partial_v^r f_theta!=0 there. On a sufficiently small
rectangular coordinate patch, with one axis in direction v, and
sufficiently small phase interval, its absolute value has a positive
lower bound. If order zero suffices, |f_theta| itself has a positive
lower bound on such a product patch.

Choose finitely many smaller rectangles and phase intervals covering
the compact product, with the derivative lower bounds valid on each
whole rectangle. For fixed theta use all patches whose phase
interval contains theta. They cover Gamma at this theta. Apply (6.1)
on each line slice in the chosen direction, integrate in the other
coordinate, and use bounded smooth surface Jacobians. The largest
positive derivative order across these finitely many patches, or
one if none is positive, is an integer N_0>=1. Choose epsilon_0<=1
below every order-zero lower bound. Those patches then contain no
sublevel points. For r<=N_0 and 0<epsilon<=1,
epsilon^(1/r)<=epsilon^(1/N_0).
Summing the finite slice bounds proves the first area estimate,
uniformly in theta for this one fixed q.

For kappa, at each point Section 4 gives a nonzero finite coordinate
derivative of at least one of its real coordinate components.
Apply the same directional argument to that scalar component.
On a fixed chart |kappa|<=epsilon implies that component's absolute
value is at most C_patch epsilon by metric comparability.
A finite cover of Gamma gives an integer M_0>=1 and the second
area estimate. Enlarge C and decrease epsilon_0 to handle both.
The total wall area is finite. Letting epsilon decrease to zero
and using continuity from above of finite measure proves the
positive-area fixed-phase exclusion and area-zero current zero set.
An intersection curve has surface area zero, so the next section's
identically zero current on that curve is consistent with this result.

## 7. General exposed curves and the full coefficient tower

By Section 1 the two fields agree on E. At a transverse exposed
point choose the two smooth wall defining functions as two coordinates,
with their positive values denoting their own fluid sides; a third
coordinate runs along their intersection. A sufficiently small
coordinate box has connected common-fluid positive quadrant. Since
the point is in boundary E, the quadrant meets E and hence lies in E.
All Cartesian derivatives of the fields agree there. Smoothness to
each own wall makes their boundary derivative limits agree at the
curve. The zero wall trace implies
grad U_j=q_j nu_j on C_curve. Equality of these vectors and the
nonparallel real normals force both q_j and the common gradient to
be zero. This argument applies to every curve point and asserts
no equality on bounded common-fluid components.

The curve has a periodic unit tangent. In each oriented wall its
cross product with the wall normal is a nonvanishing conormal.
A smooth tubular wall coordinate along that vector supplies signed
r and periodic s on a sufficiently small collar of the compact curve.
Any specified smooth such coordinates may be used. Since q_j(s,0)=0,
its finite Taylor coefficients are a_l, l>=1. Multiplying finite
Taylor polynomials for conjugate(q_j)partial_r q_j gives coefficients
j Im(conjugate(a_i)a_j). The terms with i=j are zero; pairing the
(i,j) and (j,i) terms leaves (j-i)D_ij. The s component has coefficient
E_ij at degree i+j. The product rule gives
 D_ij'=Im(conjugate(a_i')a_j)+Im(conjugate(a_i)a_j')
       =-E_ji+E_ij.
Writing q_j=u+iv also gives
d kappa=d(u dv-v du)=2du wedge dv.
These statements hold to every finite order with Taylor remainders.
No convergence of the displayed infinite notation is used and no
inverse metric occurs in these covector identities.

The full current jet at every point of this curve is nonzero by
Section 4 applied to the original wall. The value itself vanishes
because q_j=0. If after one constant phase rotation the real and
imaginary sources begin at a<b with coefficients A,B, substitute
those two finite expansions into u dv-v du. The first transverse
term is (b-a)AB r^(a+b-1); the first longitudinal term is
(AB'-BA')r^(a+b). Higher real coefficients cannot change these terms
because the imaginary part has no degree below b. This proves the
two-phase coefficient formulas with their complete order conventions.

## 8. Forced transport and the conditional periodic consumer

For a regular scalar differential equation in the statement, solving
only for its highest derivative gives Y'=BY+f. Reality of B and
the product rule applied to conjugate(Y)Y^T yield
 W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
The same product rule for conjugate(Y_i)Y_j^T proves the mixed-system
identity, including both forcing terms and unequal matrix sizes.
When f=0, differentiating Phi(s,s0)^(-1)Y(s) shows it is constant.
The real fundamental matrix is invertible, because its inverse solves
the inverse linear equation with identity initial value. Therefore
W(s)=Phi W(s0)Phi^T and rank, including zero versus nonzero, propagates
on that regular connected interval. Periodic coefficients and actual
periodic Y give the stated monodromy constraint on W. This constraint
is necessary, not a converse reconstruction of Y. Directly differentiating
w=Im(conjugate(A)A') in the second-order case gives
w'=Im(conjugate(A)A''); insertion of the equation proves its forced
formula. If F=0, integration gives the loop condition
[exp(-integral_0^L c_1/c_2)-1]w(0)=0.
For an equation of order one its homogeneous complex solutions have
constant phase, but the mixed-system identity can still carry a
nonzero determinant between different onset degrees. All divisions
in this paragraph require the stipulated nonzero top coefficient.

For the physical filtration, V has dimension two by Section 1.
The source on the selected curve is zero for every element of V,
so V_1=V. The map w -> a_n[w] on V_n has kernel exactly V_(n+1).
It consequently induces an injective real map
 V_n/V_(n+1) -> C-infinity(R/(LZ);R).                     (8.1)
If w lies in every V_n, every transverse derivative of its source
vanishes as a function along the whole curve. Every further s
derivative also vanishes. Thus the complete tangential jet of
partial_nu_1 w is zero at every curve point. The collar induction
in Section 3 makes its full field jet zero there. If w were nonzero,
it would be a nonzero multiple of a w_theta and violate Section 2.
Hence the intersection of the descending V_n is {0}.

A decreasing sequence of subspaces of a two-dimensional space can
have only two strict dimension drops. After its last drop it is
constant; since its intersection is zero, it eventually is zero.
Dimension differences therefore telescope to
sum_(n>=1)dim(V_n/V_(n+1))=dim V=2.
Under the statement's additional hypothesis L_n a_n[w]=0, (8.1)
has image in ker_per L_n. Degrees outside A contribute zero by
hypothesis. Summing the dimension inequalities proves the consumer,
also if one of the kernel dimensions or their sum is infinite.
No L_n, bound on that sum, or general-geometry monodromy conclusion
has been assumed without being stated as an extra hypothesis.
In applying a derived coefficient recurrence, it must apply
homogeneously to the first nonzero coefficient of each actual
real phase in the indicated filtration. The equations of subsequent
coefficients may be forced, and the product-rule identities above
retain that forcing.

## 9. The existing orthogonal loop, with both physical phases retained

All hypotheses of e134fee5ad2d6fa8(B) now hold: the original same-plane
pair, exposed smooth closed orthogonal loop, exact stated tube and
wall graphs, and nowhere-zero real tau. That predecessor's statement
gives a constant phase rotation, distinct even field orders m<n,
and everywhere nonzero real amplitudes a_m,a_n for the physical
real and imaginary components. It gives the full logarithmic
transport
 a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau)
for each l=m,n, with beta_1,beta_2 the third wall derivatives,
including their factorial convention. It also gives the two
complete leading normal-source signs:
wall 2 multiplies a_l by l, and wall 1 multiplies it by
-l(-1)^(l/2).

Thus on either fixed wall the real source begins at a=m-1 with
coefficient A, and the imaginary source begins at b=n-1 with
coefficient B, exactly as defined in the statement. Their real
multipliers are constants in s. Adding and subtracting the two
logarithmic equations yields
 (AB)'=[-tau'/tau+(m+n+2)delta/(6tau)]AB,
 AB'-BA'=(n-m)delta AB/(6tau).
The functions A and B are nowhere zero, hence so is D_mix=AB.
Solving this scalar real equation gives its displayed formula with
|tau(0)|/|tau(s)|; the absolute value is legitimate because continuous
tau is nowhere zero and therefore has constant sign. Inserting these
identities into Section 7 proves both current coefficients.

At r=0 the derivative of order m-1 of the rotated q_j is
(m-1)! A, a real number. The imaginary part of its derivative
of order n-1 is (n-1)! B. Any real coefficient at that latter
degree contributes only a real product. Hence their imaginary
determinant is (m-1)!(n-1)!AB, nonzero everywhere.
Both the current and this determinant are invariant under the
constant phase rotation. Since the exponential in D_mix is real
and D_mix is nonzero and periodic, periodicity says exactly
integral_0^L delta/tau=0; this condition already belongs to the
predecessor. The computation furnishes no new exclusion if that
condition holds. It demonstrates the retained later phase of the
actual original source rather than a realization of arbitrary
solutions of the scalar equations.

## 10. Complete local smooth-wall diagnostic

This section reproduces the carrying local construction rather than
invoking an unexplained historical label. It is the construction in
C055, continuation_055/phase045/native_phase_045/P.md, Sections 7-10,
read at the exact fixed source recorded in the source ledger.
It is used only for the local limitation, not as an original pair.

Let z=x+iy, eta_0=pi/48, and for j=1,2,3 let S_j be the punctured
sector with continuous argument
 -pi/2-j eta_0 < arg z < pi+j eta_0.
These intervals have width less than 2pi. Put
w=exp(-i pi/4)z. On S_3 choose the holomorphic square-root branch
for which |arg w|<13pi/16, and define
 H_flat(z)=exp(-w^(-1/2)).
Then |H_flat(z)|<=exp(-c|z|^(-1/2)) with c=cos(13pi/32)>0.
Every derivative of order l is a finite sum of H_flat times powers
of w^(-1/2) and w^(-1); for 0<|z|<1 its absolute value is at most
C_l|z|^(-3l/2)exp(-c|z|^(-1/2)).
All these derivatives decay faster than any positive power of |z|.

Choose a real smooth angular cutoff chi equal to one on the closed
angular interval of S_1 and supported within S_2. Define
h(z)=chi(arg z)Re H_flat(z) on S_3, zero outside its angular support,
and h(0)=0. Such a cutoff is smooth on the angle circle since its
support avoids the omitted negative-quadrant ray. Angular derivatives
cost only powers of |z|^(-1), so the derivative bounds just given
show that h is real C-infinity on a small disk and all its derivatives
at zero vanish. On S_1 it equals Re H_flat and is harmonic.
Let v(x,y)=xy+h(x,y). It is exactly harmonic on S_1 and its Taylor
series at zero is xy, but no harmonicity is claimed in the angular
transition region.

To construct actual zero sheets, for x!=0 and |t|<1/4 write
 v(x,xt)/x^2=t+h(x,xt)/x^2.
Every derivative of the second term is a finite sum of derivatives
of h times powers of x^(-1); flatness makes it smoothly extend to
x=0 with every x derivative zero, uniformly for these t.
The smooth implicit function theorem, whose t derivative here is
one at (0,0), gives a smooth flat T(x) solving this zero equation.
Thus f(x)=xT(x) is a smooth flat function with v(x,f(x))=0.
Interchanging x and y yields smooth flat g(y) with v(g(y),y)=0.
After shrinking the disk,
 |f(x)|<=eta|x|, |g(y)|<=eta|y|, eta<min(1,sin(eta_0)/2).
Their graphs intersect only at zero: x=g(f(x)) implies
|x|<=eta^2|x|. Their tangent lines are the coordinate axes.
Away from zero each graph lies in S_1, and
v_y(x,f(x))=x+flat(x), respectively v_x(g(y),y)=y+flat(y),
is nonzero at sufficiently small nonzero points.

The graphs are nonanalytic at zero. On the positive real axis,
 h(x,0)=exp(-x^(-1/2)cos(pi/8))
                           cos(x^(-1/2)sin(pi/8)).
At x_h=(sin(pi/8)/(2pi h))^2 for positive integers h this is
strictly positive. If the flat f were analytic, it would vanish
identically near zero, contradicting its zero equation at these
x_h. The identical computation on the positive imaginary axis
proves nonanalyticity of g.

Choose rho>0 small enough for all these assertions and let
Q_loc=B_rho^2 times (-1,1), with third coordinate s. Within this
open cylinder define the relative solids and actual fluid sides
 D_1loc={y<f(x)}, G_1loc={y>f(x)},
 D_2loc={x<g(y)}, G_2loc={x>g(y)}.
Their internal walls are Sigma_1={y=f(x)} and Sigma_2={x=g(y)}.
They are smooth one-sided sheets meeting along x=y=0 with normals
(0,1,0) and (1,0,0). Their common exterior contains the positive
diagonal (x,y)=(a,a) for sufficiently small a>0, so the edge is
accessible.

The actual-domain check is essential. A nonzero point outside S_1
has angle between pi+eta_0 and 3pi/2-eta_0 and therefore
 x<=-sin(eta_0)|z|, y<=-sin(eta_0)|z|.
But f(x)>=-eta|z| and g(y)>=-eta|z|. It follows that y<f(x) and
x<g(y); the point lies inside both local solids. Consequently the
union of the two local exteriors is contained in S_1 times (-1,1).
The cutoff transition is hidden inside both solids. On the full
union of actual local fluid domains the functions
 U_j(x,y,s)=exp(iks)v(x,y)
therefore solve (Delta+k^2)U_j=0, agree on the common fluid, and
have zero trace on their entire internal own sheet. They are smooth
up to those sheets. Their real and imaginary parts are independent:
on the positive diagonal v>0 and the functions cos(ks),sin(ks)
are real linearly independent on (-1,1) for k>0.

Their full smooth jets at the edge equal those of exp(iks)xy.
If either admitted an analytic full-neighborhood continuation at
(0,0,s_0), its Taylor series would force equality with exp(iks)xy
in a neighborhood. Along x=y=a>0, however,
h(a,a)=exp(-(sqrt(2)a)^(-1/2))>0.
Those diagonal points lie in each actual fluid domain arbitrarily
near the edge. The asserted continuation is impossible. This is
a local statement with smooth walls, independent real phases
as local functions, and the exact homogeneous equation on
both actual fluid sides.

On Sigma_1, using v_x+f'v_y=0, its outward-solid normal source is
 q(s,r)=exp(iks)Q(r), r=x,
 Q(r)=sqrt(1+f'(r)^2)v_y(r,f(r))=r+flat(r).
The real function Q has Q(0)=0 and Q'(0)=1. Therefore
 q_r(s,0)=exp(iks), q_sr(s,0)=ik exp(iks),
 Im(conjugate(q_r(s,0))q_sr(s,0))=k,
 kappa_s=kQ(r)^2, kappa_r=0,
as asserted. In particular local two-wall equations and all common
jets coexist with rank-two source jets at every edge point.

Both local normal source distributions are retained. Extend U_j
by zero into its own local solid, obtaining u_j on Q_loc.
The zero trace makes this a locally H^1 function: in a graph chart
its piecewise first derivatives are bounded on compact subsets and
there is no value jump. For any smooth compactly supported test phi
inside Q_loc, integration by parts on the fluid side, whose wall
outward normal is minus the solid normal, gives
 <(Delta+k^2)u_j,phi>=integral_(Sigma_j)phi q_j dS.
There are no lateral or end terms for this compactly supported test.
On Sigma_2 its source is
exp(iks)sqrt(1+g'(y)^2)v_x(g(y),y), also nonzero off the edge.
Both sources vanish on the edge but each distribution is nonzero;
their signed difference is nonzero since off the edge the sheets
are disjoint. No complete far field, bounded global obstacle
completion, or outgoing realization for p is supplied by this local
construction.

## 11. Scope and the remaining consumer

The proved chain starts from the original unit plane and connected
own fluid domain, obtains finite boundary order for every constant
real phase, obtains rank two of the whole tangential source jet
at every wall point, identifies its first nonzero current determinant,
and carries that coefficient into the actual fluid collar.
Compactness strengthens this to field-dependent finite orders and
area estimates on the complete original wall. The two-wall statements
retain all mixed curve coefficients and all transport forcing.
In the already accepted orthogonal subclass the explicit nonzero
later-phase determinant survives the leading constant-phase amplitude.

To turn this necessary source theorem into an exclusion one would
still have to derive, from the complete actual pair and its full
global source equations, a contradiction to this full rank/current
condition, for example flatness of the entire current at an original
wall point, or the stipulated periodic-kernel bound at most one.
Vanishing of the current on the curve is automatic and supplies no
such contradiction. The local diagnostic rules out a purely local
smooth-jet argument forcing rank one in arbitrary geometry; it does
not rule out an argument using the original complete outgoing field.
No unverified closed-restriction propagation principle or analytic
extension through material is used. No source budget, boundary-control
kernel phase locking, or general N/X/CB/SC uniqueness follows.

## intuition
Every fixed real phase of the original unit-plane field has finite boundary order. Its complete normal-source jet therefore has real rank two at every original wall point. The first mixed homogeneous determinant makes the full phase-current jet nonflat, with actual fluid coefficients and whole-wall sublevel consequences; all curve forcing and later physical phases are retained.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 项目先使用两名研究角色；工人或原生pharos sub如何分配由main依据承重问题决定。初始同时最多四个模型角色（main、研究工人/助手、正在运行的verifier合计），每项目最多一个在途验证。七名/八名登记worker不要求全部启动；禁止整批恢复旧任务、过期deadline或旧roundcap。上述并行限制是本次谨慎运行配置，不冒充用户逐字指令。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新论文；指定历史仓库与本项目已固定材料。原论文/定理必须按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

exec
/bin/bash -lc "sed -n '1,/"'^## proof/p'"' ../fact_graph/facts/4cd51a75ed22d09d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 4cd51a75ed22d09d
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [edce6d1507222d53]
glossary_introduces: {}
external_refs: [{"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorem 3.45 and proof, printed pp.73--74: compact H_0^1 to L^2 embedding for arbitrary bounded open O in R^3. Sections 4.8--4.10, Theorems 4.23 and 4.25 and proofs, printed pp.105--109: variational compact self-adjoint resolvent and complete finite-multiplicity eigenbasis, with no simple first eigenvalue assumed. Boundary regularity 4.30--4.31 is inherited only at the smooth original-wall scope of predecessor edce6d1507222d53, never applied to the filled boundary.", "grounding": "Matlas query for bounded-open compact Dirichlet resolvent was run in B33; its 0801.4893 Theorem 3.1 hit includes an unneeded H^2 assertion and was not used. Original Hunter text and proofs were read directly in browser; main's exact source audit was also read.", "role": "direct standard input", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revised 18 June 2014"}, {"key": "HS2009", "authors": ["Evans M. Harrell II", "Joachim Stubbe"], "title": "Trace identities for commutators, with applications to the distribution of eigenvalues", "arxiv": "0903.0563", "year": 2009, "cited_for": "Prior exponential-multiplier method only: Theorems 2.1--2.2/proofs, Section 3 Proposition 3.1 and spectral moments (3.6)--(3.8), opening Section 6. No black-box trace theorem is used; all needed single-field moments are proved in this submission.", "grounding": "B32 exact Matlas search and original v1 read are recorded in its preserved SOURCE_SCOPE_LEDGER.md; B33 reread the indicated original text.", "role": "method provenance, not imported theorem", "version": "v1"}, {"key": "DH2009", "authors": ["Semra Demirel", "Evans M. Harrell II"], "title": "On semiclassical and universal inequalities for eigenvalues of quantum graphs", "arxiv": "0911.1896", "year": 2009, "cited_for": "Prior pointer only: Theorem 2.13 and the exponential-multiplier step in Theorem 2.11 proof through (2.24). No graph vertex or spectral-ordering hypotheses are imported.", "grounding": "B32 Matlas returned Theorem 2.13; exact v1 source and proof step reread in B33.", "role": "method pointer, not imported theorem", "version": "v1"}]
---

## statement
# Complete original-plane modulation and source-cost theorem

Fix k>0 and d in S^2 before choosing the obstacles, and keep the incident
plane p(x)=exp(ik d.x) with coefficient exactly one. Let
L=Delta+k^2 and T=partial_d-ik. For j=1,2, let D_j be a nonempty bounded
open subset of R^3 with complete compact embedded one-sided C-infinity
boundary Gamma_j and connected own exterior G_j=R^3\closure(D_j).
No material or boundary connectedness is needed for the formulas below;
in their CB application both are retained, with the material path connected.
Let U_j=p+s_j solve LU_j=0 in G_j and U_j=0 on all Gamma_j, locally H^1
up to that wall. Assume s_j are outgoing, meaning
(partial_r-ik)s_j=o(r^-1) uniformly, and have the SAME complete complex
FF4 far field F:
s_j(r omega)=exp(ikr)F(omega)/(4pi r)+O(r^-2).

Let E be the unbounded connected component of G_1 intersect G_2,
O_j=G_j\closure(E), and u_j=U_j|O_j. The common field on E is denoted U.
Let nu_j be the normal from material into fluid, q_j=partial_nu_j U_j,
delta_j=d.nu_j, d_T,j=d-delta_j nu_j and h_Gamma,j=div_Gamma_j nu_j.
All wall integrals use the complete original wall with its surface area.
All volume integrals use Euclidean measure. Set
v_j=T U_j=T s_j, t(omega)=d.omega, w(omega)=1-t(omega),
A(omega)=-ik w(omega)F(omega), gamma=k/(16pi^2),
E_D=gamma integral_S2 |A|^2, Fwd=2gamma k integral_S2 w|F|^2.
On any own exterior define the antilinear map Jz=p^2 conjugate(z),
a_j=Re(U_j/p), b_j=Im(U_j/p), e_j=JU_j-U_j=-2ip b_j,
and f_j=Le_j=4ik Jv_j. Restrictions to E are written without j.
Write B_R={|x|<R} and S_R=boundary B_R.

For any bounded nonempty open set O in R^3, let H_0^1(O) mean the
H^1-closure of C_c^infinity(O). Use the variational Dirichlet Laplacian
A_O with domain {z in H_0^1(O): Delta z in L^2(O) distributionally}.
It is the positive self-adjoint operator associated with integral|grad z|^2.
Put L_O=k^2-A_O, H_O=ker L_O, Pi=the orthogonal projection on its
ENTIRE eigenspace, Q=Id-Pi, g_O=dist(k^2,spec(A_O)\{k^2}), and
R_O=(L_O|H_O-perp)^(-1)Q. Inner products are
(z,y)_O=integral_O conjugate(z)y. Norms without region below are over O.
Let (e_l) be a complete orthonormal eigenbasis, A_O e_l=lambda_l e_l,
with every eigenvalue repeated according to multiplicity. The notation
grad_(d-perp)z=grad z-d partial_d z is the transverse gradient.

Under these definitions, the following is one integrated theorem.

1. Filled-domain entrance and the full modulation loss.
U_1=U_2 on E. Every O_j is bounded, its boundary is contained in
Gamma_1 union Gamma_2, and if O_j is nonempty then u_j is nonzero,
belongs to H_0^1(O_j), and L_Oj u_j=0. If D_1 differs from D_2, at least
one O_j is nonempty. Empty O_j is allowed; all its volume quantities
are zero and spectral assertions requiring nonzero u are not applied.

The variational operator on every bounded O has compact resolvent,
finite-dimensional H_O and g_O>0. No regularity or finite number of
components of boundary(O), global H^2 domain, simple first eigenvalue,
nonresonance, or uniform spectral gap is assumed. Multiplication by a
smooth function with bounded derivatives through order two on a
neighborhood of closure(O) preserves Dom(A_O).

For any nonzero u in H_O put N=||u||^2 and X=||partial_d u||^2.
Then ||grad u||^2=k^2 N, 0<=X<=k^2 N and Pi partial_d u=0.
For real a!=0, put m_a=exp(iak d.x), z_a=m_a u,
f_a=L_O z_a and h_a=Q z_a. The complete formulas are
f_a=m_a(2iak partial_d u-a^2 k^2 u), Pi f_a=0, h_a=R_O f_a,
(z_a,f_a)=-a^2 k^2 N, ||f_a||^2=4a^2 k^2 X+a^4 k^4 N,
||Qm_a u||^2>=a^2 k^2 N^2/(4X+a^2 k^2 N)>=a^2 N/(a^2+4),
||Pi m_a Pi||^2<=4/(a^2+4).
For a=0 the last bound is also valid. In particular
||Pi p Pi||<=2/sqrt(5), ||Pi J Pi||<=1/sqrt(2).
The norm of the antilinear operator is its supremum on the unit ball.
Ordinary conjugation preserves H_O and J is an antiunitary involution.
The p-product has the actual defect L_O(pu)=p(2ikTu-3k^2u).

2. All resonant and complementary source terms.
On each nonempty O_j omit j and put u=u_j, v=Tu, z_0=Ju,
f=L_O z_0, h=Qz_0 and e=z_0-u. Then
f=4ik Jv, Pi Jv=0, h=4ik R_O Jv, Pi v=-ik u,
||v||^2=X+k^2 N, ||f||^2=16k^2(X+k^2 N),
||h||^2>=k^2 N^2/(X+k^2 N)>=N/2,
||Pi z_0||^2<=NX/(X+k^2 N)<=N/2,
||grad h||^2-k^2||h||^2=4k^2 N.
The spectral expansions retain both signs of lambda_l-k^2:
h=4ik sum_(lambda_l!=k^2) (e_l,Jv)/(k^2-lambda_l) e_l,
||h||^2=16k^2 sum_(lambda_l!=k^2) |(e_l,Jv)|^2/(lambda_l-k^2)^2,
16k^2 sum_(lambda_l!=k^2) |(e_l,Jv)|^2/(lambda_l-k^2)=4k^2 N,
and ||h||<=4k g_O^(-1)||v||.
The vector series converges in Dom(A_O)'s graph norm; the displayed
signed scalar series is absolutely convergent.
Moreover L_Oe=f, Qe=h,
||Pi e||>=(1-1/sqrt(2))||u||,
||e||^2>=(2-sqrt(2))N, and (e,f)=-4k^2 N.

Pointwise on every G_j,
|grad e_j|^2-k^2|e_j|^2=4|grad b_j|^2.
For N_j=||u_j||^2 and X_j=||partial_d u_j||^2 this gives
integral_Oj |grad b_j|^2=k^2 N_j,
integral_Oj |v_j|^2=X_j+k^2 N_j,
integral_Oj [2|grad b_j|^2-|v_j|^2]
 =k^2 N_j-X_j=||grad_(d-perp)u_j||^2.
The last quantity is strictly positive if O_j is nonempty.

3. Actual original sources and the complete weak conormal cost.
With Phi_k(x)=exp(ik|x|)/(4pi|x|), define
S_jq_j(x)=integral_Gamma_j Phi_k(x-y)q_j(y)dS_y for x in G_j.
Then
U_j=p-S_jq_j, v_j=-T S_jq_j,
f_j=-4ik p^2 conjugate(T S_jq_j),
N_j=integral_Oj |p-S_jq_j|^2,
X_j=integral_Oj |ikp-partial_d S_jq_j|^2.
Thus every coefficient (e_l,Jv_j) in part 2 is the volume pairing
(e_l,p^2 conjugate(-T S_jq_j)) of the fixed physical source.

For z in Dom(L_O) and eta in H^1(O) define the full weak conormal form
B_O(eta,z)=(eta,L_Oz)+integral_O grad(conjugate eta).grad z
                         -k^2 integral_O conjugate eta z.
It descends in its first argument to H^1(O)/H_0^1(O). On O=O_j,
B_O(v,h)=4ik integral_O p^2 conjugate(v)^2 and B_O(v,Pi z_0)=0.
On a smooth relatively open face of boundary(O) the conormal pairing
for z_0 has integrand (d.n)p^2 conjugate(partial_n u)^2,
where n is the outward filled-domain normal. The weak form specifies
the entire boundary cost without a global face decomposition.

Here L(Jv) denotes the distributional differential expression, without
assuming Jv has zero trace or belongs to Dom(L_O). On this actual field,
L(Jv)=4ik J(Tv), and the full Green difference is
(Jv,L_O z_0)-(L(Jv),z_0)
 =4ik[||v||^2+(u,Tv)]=0, since (u,Tv)=-||v||^2.
In particular the second forcing term cannot be omitted in this identity.

4. Full exterior cost and its finite-radius source work.
The fixed coefficient one implies
JU_j=p+p^2 conjugate(s_j), e_j=p^2 conjugate(s_j)-s_j.
Uniformly in omega, including the spatial derivatives used here,
e(r omega)=[exp(ikr(2t-1))conjugate F-exp(ikr)F]/(4pi r)+O(r^-2),
v(r omega)=exp(ikr)A/(4pi r)+O(r^-2),
(partial_r-ik)e=-2ik w exp(ikr(2t-1))conjugate F/(4pi r)+O(r^-2).
Define Q_j^e(R)=integral_(G_j intersect B_R)
                           (|grad e_j|^2-k^2|e_j|^2).
For R tending to infinity,
lim integral_SR |(partial_r-ik)e|^2=4E_D/k>0,
Q_j^e(R)=4 integral_(G_j intersect B_R)|grad b_j|^2
                         =2Fwd R+O(log R),
integral_(G_j intersect B_R)|v_j|^2=(E_D/k)R+O(log R),
integral_(G_j intersect B_R)|f_j|^2=16k E_D R+O(log R).
All constants here may depend on the fixed geometry, frequency and actual
field; no uniform smallness is asserted. In particular e is not outgoing,
and f is not in L^2(G_j).

For every large R the exact finite-radius equality is
integral_(G_j intersect B_R) conjugate(e_j)f_j
 =integral_SR conjugate(e)partial_r e-Q_j^e(R).
The limits and growth, with the full cross terms included, are
lim Re integral_SR conjugate(e)partial_r e=0,
lim Im integral_SR conjugate(e)partial_r e
 =2gamma integral_S2 t|F|^2=2 Im F(d)-Fwd/k,
Re integral_(G_j intersect B_R) conjugate(e_j)f_j
 =-2Fwd R+O(log R),
lim Im integral_(G_j intersect B_R) conjugate(e_j)f_j
 =2 Im F(d)-Fwd/k.
The signed optical flux has no asserted sign.

5. Both complete walls and the evaluated forward cross term.
On Gamma_j the entire traces are
v_j=delta_j q_j,
partial_nu_j v_j=d_T,j.grad_Gamma_j q_j
                  -h_Gamma,j delta_j q_j-ikq_j,
e_j=0, partial_nu_j e_j=p^2 conjugate(q_j)-q_j.
Define C_j^p=integral_Gamma_j delta_j p^2 conjugate(q_j)^2 and
B_R(v,e)=integral_SR[conjugate(v)partial_r e
                                  -e partial_r conjugate(v)].
For every sufficiently large R,
4ik integral_(G_j intersect B_R) p^2 conjugate(v_j)^2
 =B_R(v,e)-C_j^p-Fwd.
Writing z=p^2 conjugate(s) on E, the complete outer limits are
lim B_R(v,z)=0, lim B_R(v,s)=-Fwd, lim B_R(v,e)=Fwd.
Consequently
C_j^p=-4ik lim_R integral_(G_j intersect B_R) p^2 conjugate(v_j)^2.
This is a spherical improper limit, not an absolute volume norm.
The finite-radius wall term C_j^p+Fwd is included before taking limits.

6. Hidden fluid and compact relative source cancellation.
For R enclosing both obstacles, G_j intersect B_R is the disjoint union
of E intersect B_R and O_j up to a null set, and
integral_(G_j intersect B_R)|grad b_j|^2
 =integral_(E intersect B_R)|grad b|^2+k^2 N_j,
integral_(G_j intersect B_R)|v_j|^2
 =integral_(E intersect B_R)|v|^2+X_j+k^2 N_j,
integral_(G_j intersect B_R) conjugate(e_j)f_j
 =integral_(E intersect B_R) conjugate(e)f-4k^2 N_j.
Let H=(G_1 intersect G_2)\closure(E),
M_1=D_2 intersect G_1 and M_2=D_1 intersect G_2. Then
N_j=integral_Mj |U_j|^2+integral_H |U_j|^2,
X_j=integral_Mj |partial_d U_j|^2+integral_H |partial_d U_j|^2.
All hidden components, even if infinitely many, use their OWN U_j.
No equality between U_1 and U_2 on H is assumed. In particular
C_1^p-C_2^p=-4ik[integral_O1 p^2 conjugate(v_1)^2
                              -integral_O2 p^2 conjugate(v_2)^2],
|C_1^p-C_2^p|<=4k[X_1+X_2+k^2(N_1+N_2)]<=8k^3(N_1+N_2).
The bracket has hidden contribution
integral_H p^2[conjugate(v_1)^2-conjugate(v_2)^2].

Extend U_j by zero in D_j to W_j. Define H_0=W_1-W_2,
mu=q_1 delta_Gamma1-q_2 delta_Gamma2, with delta_Gamma surface area
as a distribution. Then H_0 is compactly supported H^1,
LH_0=mu and TH_0=1_G1 v_1-1_G2 v_2 is compactly supported L^2.
For distributions Jmu=p^2 conjugate(mu). The complete transformed
source equation is L(JH_0)=Jmu+4ik J(TH_0).
For the Fourier convention hat z(xi)=integral exp(-i xi.x)z(x)dx,
the compact distributions have well-defined Fourier values. At k omega,
put xi=k(2d-omega). Their exact radiation-shell cancellation is
hat(Jmu)(k omega)=-4k^2 w conjugate(hat H_0(xi)),
4ik hat(JTH_0)(k omega)=+4k^2 w conjugate(hat H_0(xi)).
The bulk source is not discarded.

7. Exact common-exterior consumer and scope.
Define
S_j(R)=integral_(G_j intersect B_R)[2|grad b_j|^2-|v_j|^2],
S_E(R)=integral_(E intersect B_R)[2|grad b|^2-|v|^2].
The source/optical identities of fact edce6d1507222d53 give
integral_Gamma_j delta_j|q_j|^2=-Fwd,
Im F(d)=gamma||F||_2^2,
Fwd-E_D/k=gamma k integral_S2[1-t^2]|F|^2>0.
With every quantity evaluated on the same original pair,
S_j(R)=S_E(R)+||grad_(d-perp)u_j||^2,
lim S_j(R)/R=lim S_E(R)/R=Fwd-E_D/k>0.
Thus the filled contribution is a finite nonnegative offset, strictly
positive whenever O_j is nonempty.

For the following conditional application ONLY, require all the exact
collar hypotheses in part 5 of fact edce6d1507222d53: its complete
cosine sheets, both admitted angles and actual sides, lower actual jet,
strict slope, full-circle common-fluid sector and absence of another
wall in that collar, together with its CB connectedness conditions.
Let C(s) and L_j(s) be exactly that fact's part 6 collar flux and COMPLETE
finite-deformation load, with its smooth multiplier extension; no part
of its wall or fluid integrals is deleted. This explicit reference
defines these two quantities and all their admissible choices.
The accepted equality C(s)+L_j(s)=-Fwd implies that the proposed lower
estimate L_j(s)>=-C(s)-E_D/k is equivalent to each of
Fwd<=E_D/k, lim_R S_E(R)/R<=0, and
lim_R Q_j^e(R)/(2R)
 <=(1/4)lim_R integral_SR |(partial_r-ik)e|^2.
The displayed estimates are conditional targets, NOT conclusions of
this theorem; under the hypothetical matching assumptions their two
sides instead have the strict values just proved.

This is a complete source-cost theorem for the stated modulation
mechanism. It does not assert A1, A2, source incompatibility, general
uniqueness, a uniform impossibility theorem for new actual-pair
estimates, or a reduction of general geometry to a cosine collar.
The exponential-multiplier moment method has prior literature
(Harrell--Stubbe 0903.0563v1); no novelty for that algebra is claimed.
No local polynomial transfer or actual-plane projection bound is included.

## proof

exec
/bin/bash -lc "sed -n '1,/"'^## proof/p'"' ../fact_graph/facts/2c98210dc59fde04.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 2c98210dc59fde04
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [edce6d1507222d53, e134fee5ad2d6fa8]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete actual-wall source rank and phase current

Fix k>0 and d in the unit sphere S^2, and retain the coefficient-one
incident plane p(x)=exp(ik d·x). Let D be a nonempty bounded open subset
of R^3 with complete compact embedded one-sided C-infinity boundary
Gamma and connected own exterior G=R^3\closure(D). Let U=p+s be its
actual sound-soft field: (Delta+k^2)U=0 in G, U=0 on all of Gamma,
and s is outgoing. Use the full complex far-field convention
s(R omega)=exp(ikR)F(omega)/(4 pi R)+O(R^-2), uniformly in omega in S^2.
The solution is locally H^1 up to the wall and therefore smooth there,
as supplied in fact edce6d1507222d53. Put q=partial_nu U, where nu points
from D into G. Every wall derivative below is its actual fluid-side
limit. The material and boundary need not be connected.

Let g be the induced metric on Gamma, nabla_Gamma its Levi-Civita
covariant derivative, and d_Gamma its exterior derivative. Tensor norms
and inner products use g. Define the real one-form and its dual vector
field
    kappa=Im(conjugate(q)d_Gamma q),       K=kappa^sharp.
Area means induced two-dimensional surface measure.

1. At every y in Gamma and for every real theta, the real field
w_theta=Im(exp(-i theta)U) has a nonzero finite full boundary Taylor
derivative. At every y the complex tangential derivatives of q span
C over R. Equivalently, in every smooth wall chart centered at y there
are finite multiindices alpha,beta with
    Im(conjugate(partial^alpha q(y))partial^beta q(y)) != 0.
There are integers N,M>=0 and constants c,c_K>0, depending on this
fixed field and its complete wall, such that
    sum_(j=0)^N |nabla_Gamma^j Im(exp(-i theta)q)(y)|^2 >= c
        for every y in Gamma and theta in R,
    sum_(j=0)^M |nabla_Gamma^j kappa(y)|^2 >= c_K
        for every y in Gamma.
In particular the complete current jet is nonflat at every wall point,
including every critical zero of q.

Here is the first nonzero current term in smooth coordinates z=(z1,z2)
centered at y. Let P_m be the first nonzero homogeneous Taylor term of q,
of degree m>=0. If Omega=Im(conjugate(P_m)dP_m) is nonzero, it is the
first homogeneous term of kappa, of coefficient degree 2m-1. If Omega=0,
one constant phase rotation makes P_m=A_m real and nonzero. The first
nonzero imaginary homogeneous term then has some degree n>m; call it
B_n. The first term of kappa is
    A_m dB_n-B_n dA_m,
of coefficient degree m+n-1, and its contraction with
E_z=z1 partial_z1+z2 partial_z2 is (n-m)A_m B_n != 0.
These are finite Taylor assertions; convergence of wall jets is not
asserted.

2. Put S=d nu on the tangent bundle, H=tr S, and |S|^2=tr(S^2).
For the actual fluid collar x=y+t nu(y), t>=0, let
J=Im(conjugate(U)grad U). Its divergence in G is zero, and
    U(y+t nu)=tq-(H/2)t^2 q
       +(t^3/6)[(H^2+|S|^2-k^2)q-Delta_Gamma q]+O(t^4),
    Im(conjugate(U)d_y U)=t^2 kappa+O(t^3),
    J(y+t nu)·nu(y)=-(t^3/3)div_Gamma K+O(t^4).
The second formula is the tangential covector pulled back to Gamma;
its vector version has first term t^2 K. The remainders are uniform
on compact wall charts with any fixed number of tangential derivatives.
Only t>=0 in actual fluid is involved.

3. There are C,epsilon_0>0 and integers N_0,M_0>=1, depending on U and
the entire Gamma, such that for every real theta and
0<epsilon<=epsilon_0,
    area{y: |Im(exp(-i theta)q(y))|<=epsilon}
        <= C epsilon^(1/N_0),
    area{y: |kappa(y)|<=epsilon}
        <= C epsilon^(1/M_0).
Thus q cannot lie in any fixed real complex line exp(i theta)R on a
positive-area subset of Gamma, and kappa is nonzero almost everywhere.
No constants uniform over a class of geometries or fields are asserted.

4. For the following curve assertions, let D_1,D_2 and U_1,U_2 each
satisfy the one-obstacle hypotheses for this same p. Assume their
complete complex far fields agree. Let E be the unbounded connected
component of G_1 intersect G_2, and let C_curve be a smooth embedded
closed curve contained in Gamma_1 intersect Gamma_2 intersect boundary E
where the two normals are not parallel. Only on E are the fields
identified. Their complete one-sided Cartesian jets agree on C_curve;
there grad U_j=0 and q_j=partial_nu_j U_j=0.

For either original wall choose smooth periodic coordinates (s,r)
near C_curve, with s arclength of period L>0 and r=0 the curve. Define
a_l(s)=partial_r^l q_j(s,0)/l! for integers l>=1. With a prime meaning
d/ds, put
    D_ij=Im(conjugate(a_i)a_j),
    E_ij=Im(conjugate(a_i)a_j').
The exact finite-jet identities, written as formal Taylor series only,
are
    kappa_r ~ sum_(1<=i<j) (j-i)D_ij r^(i+j-1),
    kappa_s ~ sum_(i,j>=1) E_ij r^(i+j),
    D_ij'=E_ij-E_ji,
    d kappa=2 d(Re q_j) wedge d(Im q_j).
Here kappa=kappa_r dr+kappa_s ds on the selected wall.
At every point of C_curve at least one finite mixed s,r derivative
of these current components is nonzero, although kappa itself is zero
on the curve.

If on a connected arc a single constant phase rotation gives
    Re q_j=A(s)r^a+O(r^(a+1)),
    Im q_j=B(s)r^b+O(r^(b+1)),
where 1<=a<b are integers and A,B are smooth real functions with AB
nowhere zero, then
    kappa_r=(b-a)AB r^(a+b-1)+O(r^(a+b)),
    kappa_s=(AB'-BA')r^(a+b)+O(r^(a+b+1)).
All curve remainder assertions hold with fixed tangential derivatives
on compact subarcs.

The exact transport that can be applied to a rigorously derived
amplitude equation is as follows. On a connected interval let
sum_(l=0)^r c_l(s)A^(l)(s)=F(s), with r>=1, smooth real c_l,
c_r nowhere zero, and smooth complex A,F. Set
Y=(A,A',...,A^(r-1))^T, f=e_r F/c_r, and let B be the real companion
matrix whose superdiagonal entries are one and last row is
(-c_0/c_r,...,-c_(r-1)/c_r). The vector e_r is the last coordinate
vector. For W=Im(conjugate(Y)Y^T),
    W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
For two systems Y_i'=B_iY_i+f_i, Y_j'=B_jY_j+f_j with real matrices
and possibly different sizes, M_ij=Im(conjugate(Y_i)Y_j^T) satisfies
    M_ij'=B_iM_ij+M_ijB_j^T
             +Im(conjugate(f_i)Y_j^T+conjugate(Y_i)f_j^T).
If f=0 and Phi(s,s0) is the real fundamental matrix, then
W(s)=Phi(s,s0)W(s0)Phi(s,s0)^T. If f=0 and B is L-periodic, then W(L)=M W(0)M^T,
where M=Phi(L,0). If this solution Y is also L-periodic, then
W(0)=M W(0)M^T. The latter additional hypothesis holds for the
actual smooth periodic amplitudes when this identity is applied
on the closed curve.
For r=2, w=Im(conjugate(A)A') obeys
    w'=-(c_1/c_2)w+Im(conjugate(A)F)/c_2.
These statements do not remove forcing or allow division at a zero
of the top coefficient.

Here is a precise conditional periodic-kernel consumer. On wall 1
let V=span_R{Re U_1,Im U_1}, a two-dimensional real space of actual
fields. For w in V put
a_l[w](s)=partial_r^l(partial_nu_1 w)(s,0)/l!.
Define V_n={w in V: a_l[w] identically zero for 0<=l<n}, n>=1.
Then V_1=V, V_n eventually equals {0}, and
    sum_(n>=1)dim_R(V_n/V_(n+1))=2.
For any index set A of positive integers and any real linear
differential operators L_n with smooth periodic coefficients, suppose
V_n=V_(n+1) for n outside A and
    L_n a_n[w]=0 for every w in V_n, n in A.
With ker_per L_n={a in C-infinity(R/(LZ);R):L_n a=0}, one has
    2 <= sum_(n in A)dim_R ker_per L_n.
Thus a proved upper bound of one would exclude such a pair.
Existence of a family with that upper bound is not asserted; a
leading recurrence by itself supplies no such bound. In particular
a later forced amplitude is not replaced by a homogeneous one.

5. There is the following explicit consequence in the exact additional
scope of fact e134fee5ad2d6fa8(B). Suppose the loop of part 4 is
orthogonal, nu_1·nu_2=0. Orient its parametrization gamma by
gamma'=nu_1 cross nu_2, put tau=nu_1'·nu_2, and assume tau is nowhere
zero on the whole loop. In the exact tube
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s), write the walls as
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x), with
f(s,0)=f_y(s,0)=g(s,0)=g_x(s,0)=0. Define
beta_1=f_yyy(s,0), beta_2=g_xxx(s,0), delta=beta_1-beta_2.

After a single constant phase rotation of both physical fields, their
real and imaginary parts have distinct even transverse orders m<n
and nowhere-zero real leading amplitudes a_m,a_n:
their leading homogeneous normal polynomials are respectively
a_m(s)Im(x+iy)^m and a_n(s)Im(x+iy)^n. The predecessor supplies these
orders and amplitudes, including
    a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau), l=m,n.
For wall 2 use r=x and set A=m a_m, B=n a_n. For wall 1 use r=y and set
A=-m(-1)^(m/2)a_m, B=-n(-1)^(n/2)a_n.
On each wall put D_mix=AB. It is nowhere zero on the entire loop and
    D_mix'=[-tau'/tau+(m+n+2)delta/(6tau)]D_mix,
    D_mix(s)=D_mix(0)|tau(0)|/|tau(s)|
       exp((m+n+2)/6 integral_0^s delta/tau),
    kappa_r=(n-m)D_mix r^(m+n-3)+O(r^(m+n-2)),
    kappa_s=(n-m)delta D_mix/(6tau) r^(m+n-2)
                +O(r^(m+n-1)),
    Im(conjugate(partial_r^(m-1)q_j)
                     partial_r^(n-1)q_j)|_(r=0)
        =(m-1)!(n-1)! D_mix != 0.
The current and determinant are unchanged by the constant phase
rotation. Periodicity recovers only the already accepted condition
integral_0^L delta/tau=0. It supplies no further exclusion after that
condition holds, and explicitly retains the later physical phase.

6. The local limitation is real: for every k>0 there are two smooth
transverse local zero walls with accessible straight intersection,
smooth nonanalytic wall germs, and a common actual local-fluid
Helmholtz field U=exp(iks)v(x,y), with v=xy+h and h flat at (0,0),
whose first-wall source in coordinate r=x is
    q(s,r)=exp(iks)Q(r), Q(r)=r+flat(r), Q real smooth.
They satisfy
    Im(conjugate(q_r(s,0))q_sr(s,0))=k,
    kappa_s=k Q(r)^2, kappa_r=0.
The proof supplies the complete functions, the actual local fluid
domains, and both normal source distributions. Each local field has
no analytic full-neighborhood continuation across its edge.
This is a local diagnostic, not a bounded physical scattering pair,
a closed-loop example, or an outgoing source for p.

The theorem concerns the complete original physical source. It proves
neither a source-budget upper inequality nor phase locking of an
actual boundary-control kernel. It does not exclude a general matching
pair or establish general N/X/CB/SC uniqueness. All constants in parts
1 and 3 concern a fixed actual field, and every equality and continuation
is confined to the specified actual fluid domains.

## proof

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

codex
The cited facts supply the boundary regularity, finite vanishing order, and equality on the unbounded common exterior used here. The tangency argument also checks out: its accumulating open set suffices without a thickness estimate. I’m now checking the transverse-circle and nesting arguments for missing cases.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

codex
The transverse-set argument covers limits at both kinds of tangency. The nesting proof also establishes the needed overlap connectivity before gluing the fields. I’ve completed the sequential checks and will write the verification report now.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T111804Z_b9f9b472a69e/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T111804Z_b9f9b472a69e/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T111804Z_b9f9b472a69e/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..dcc1b5e5e9dea7e1532ccd36bf5972fbdc9d3f90
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T111804Z_b9f9b472a69e/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 0–9 in textual order. The statement defines its hypotheses and objects sufficiently. The cited fact-graph statements were read: 2c98210dc59fde04 supplies smoothness and finite full boundary order for Re U_j under the stated hypotheses, and 4cd51a75ed22d09d supplies equality on E with the same incident plane and complex far-field normalization. Neither citation carries an unproven residual-narrowing premise. The historical sources are explicitly provenance rather than premises; their required conclusions are reconstructed here, so no external-paper theorem is imported.\n\nSections 1–3 correctly construct finite smooth extensions, obtain a nonzero leading harmonic polynomial, and use the accumulating open set to force contradictory zero Cauchy data for that polynomial. This excludes opposite-normal exposed contact and proves local coincidence at equal-normal contact. The clopen propagation and equality-of-obstacles arguments use the complete connected boundaries and connected own exteriors correctly. Sections 4–5 establish local exposure of the whole common-fluid quadrant, exclude all tangential limits of T, and prove compactness and the finite embedded-circle decomposition. Actual boundary jets agree by limits from E. The highest longitudinal coefficient of the leading harmonic polynomial gives rational transverse angles, and continuity makes each circle's angle constant.\n\nSections 6–8 correctly exhaust the exposed boundary when T is empty. In the both-exposed case they establish disjoint closed materials and Omega=E before gluing the actual fields on all of R^3; the spherical-harmonic outgoing uniqueness argument then yields the required contradiction with the nonvanishing incident plane. The remaining case gives strict compact containment of one original material in the other and E=G_+. Section 9 proves material intersection and exhaustiveness of N/X. No equality on hidden common-fluid components or Helmholtz continuation through common material is assumed. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T111804Z_b9f9b472a69e/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T111804Z_b9f9b472a69e/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..dcc1b5e5e9dea7e1532ccd36bf5972fbdc9d3f90
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T111804Z_b9f9b472a69e/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 0–9 in textual order. The statement defines its hypotheses and objects sufficiently. The cited fact-graph statements were read: 2c98210dc59fde04 supplies smoothness and finite full boundary order for Re U_j under the stated hypotheses, and 4cd51a75ed22d09d supplies equality on E with the same incident plane and complex far-field normalization. Neither citation carries an unproven residual-narrowing premise. The historical sources are explicitly provenance rather than premises; their required conclusions are reconstructed here, so no external-paper theorem is imported.\n\nSections 1–3 correctly construct finite smooth extensions, obtain a nonzero leading harmonic polynomial, and use the accumulating open set to force contradictory zero Cauchy data for that polynomial. This excludes opposite-normal exposed contact and proves local coincidence at equal-normal contact. The clopen propagation and equality-of-obstacles arguments use the complete connected boundaries and connected own exteriors correctly. Sections 4–5 establish local exposure of the whole common-fluid quadrant, exclude all tangential limits of T, and prove compactness and the finite embedded-circle decomposition. Actual boundary jets agree by limits from E. The highest longitudinal coefficient of the leading harmonic polynomial gives rational transverse angles, and continuity makes each circle's angle constant.\n\nSections 6–8 correctly exhaust the exposed boundary when T is empty. In the both-exposed case they establish disjoint closed materials and Omega=E before gluing the actual fields on all of R^3; the spherical-harmonic outgoing uniqueness argument then yields the required contradiction with the nonvanishing incident plane. The remaining case gives strict compact containment of one original material in the other and E=G_+. Section 9 proves material intersection and exhaustiveness of N/X. No equality on hidden common-fluid components or Helmholtz continuation through common material is assumed. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T111804Z_b9f9b472a69e/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified Sections 0–9 in textual order. The statement defines its hypotheses and objects sufficiently. The cited fact-graph statements were read: 2c98210dc59fde04 supplies smoothness and finite full boundary order for Re U_j under the stated hypotheses, and 4cd51a75ed22d09d supplies equality on E with the same incident plane and complex far-field normalization. Neither citation carries an unproven residual-narrowing premise. The historical sources are explicitly provenance rather than premises; their required conclusions are reconstructed here, so no external-paper theorem is imported.\n\nSections 1–3 correctly construct finite smooth extensions, obtain a nonzero leading harmonic polynomial, and use the accumulating open set to force contradictory zero Cauchy data for that polynomial. This excludes opposite-normal exposed contact and proves local coincidence at equal-normal contact. The clopen propagation and equality-of-obstacles arguments use the complete connected boundaries and connected own exteriors correctly. Sections 4–5 establish local exposure of the whole common-fluid quadrant, exclude all tangential limits of T, and prove compactness and the finite embedded-circle decomposition. Actual boundary jets agree by limits from E. The highest longitudinal coefficient of the leading harmonic polynomial gives rational transverse angles, and continuity makes each circle's angle constant.\n\nSections 6–8 correctly exhaust the exposed boundary when T is empty. In the both-exposed case they establish disjoint closed materials and Omega=E before gluing the actual fields on all of R^3; the spherical-harmonic outgoing uniqueness argument then yields the required contradiction with the nonvanishing incident plane. The remaining case gives strict compact containment of one original material in the other and E=G_+. Section 9 proves material intersection and exhaustiveness of N/X. No equality on hidden common-fluid components or Helmholtz continuation through common material is assumed. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T111804Z_b9f9b472a69e/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T111804Z_b9f9b472a69e/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..dcc1b5e5e9dea7e1532ccd36bf5972fbdc9d3f90
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T111804Z_b9f9b472a69e/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 0–9 in textual order. The statement defines its hypotheses and objects sufficiently. The cited fact-graph statements were read: 2c98210dc59fde04 supplies smoothness and finite full boundary order for Re U_j under the stated hypotheses, and 4cd51a75ed22d09d supplies equality on E with the same incident plane and complex far-field normalization. Neither citation carries an unproven residual-narrowing premise. The historical sources are explicitly provenance rather than premises; their required conclusions are reconstructed here, so no external-paper theorem is imported.\n\nSections 1–3 correctly construct finite smooth extensions, obtain a nonzero leading harmonic polynomial, and use the accumulating open set to force contradictory zero Cauchy data for that polynomial. This excludes opposite-normal exposed contact and proves local coincidence at equal-normal contact. The clopen propagation and equality-of-obstacles arguments use the complete connected boundaries and connected own exteriors correctly. Sections 4–5 establish local exposure of the whole common-fluid quadrant, exclude all tangential limits of T, and prove compactness and the finite embedded-circle decomposition. Actual boundary jets agree by limits from E. The highest longitudinal coefficient of the leading harmonic polynomial gives rational transverse angles, and continuity makes each circle's angle constant.\n\nSections 6–8 correctly exhaust the exposed boundary when T is empty. In the both-exposed case they establish disjoint closed materials and Omega=E before gluing the actual fields on all of R^3; the spherical-harmonic outgoing uniqueness argument then yields the required contradiction with the nonvanishing incident plane. The remaining case gives strict compact containment of one original material in the other and E=G_+. Section 9 proves material intersection and exhaustiveness of N/X. No equality on hidden common-fluid components or Helmholtz continuation through common material is assumed. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified Sections 0–9 in textual order. The statement defines its hypotheses and objects sufficiently. The cited fact-graph statements were read: 2c98210dc59fde04 supplies smoothness and finite full boundary order for Re U_j under the stated hypotheses, and 4cd51a75ed22d09d supplies equality on E with the same incident plane and complex far-field normalization. Neither citation carries an unproven residual-narrowing premise. The historical sources are explicitly provenance rather than premises; their required conclusions are reconstructed here, so no external-paper theorem is imported.\n\nSections 1–3 correctly construct finite smooth extensions, obtain a nonzero leading harmonic polynomial, and use the accumulating open set to force contradictory zero Cauchy data for that polynomial. This excludes opposite-normal exposed contact and proves local coincidence at equal-normal contact. The clopen propagation and equality-of-obstacles arguments use the complete connected boundaries and connected own exteriors correctly. Sections 4–5 establish local exposure of the whole common-fluid quadrant, exclude all tangential limits of T, and prove compactness and the finite embedded-circle decomposition. Actual boundary jets agree by limits from E. The highest longitudinal coefficient of the leading harmonic polynomial gives rational transverse angles, and continuity makes each circle's angle constant.\n\nSections 6–8 correctly exhaust the exposed boundary when T is empty. In the both-exposed case they establish disjoint closed materials and Omega=E before gluing the actual fields on all of R^3; the spherical-harmonic outgoing uniqueness argument then yields the required contradiction with the nonvanishing incident plane. The remaining case gives strict compact containment of one original material in the other and E=G_+. Section 9 proves material intersection and exhaustiveness of N/X. No equality on hidden common-fluid components or Helmholtz continuation through common material is assumed. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T111804Z_b9f9b472a69e/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T111804Z_b9f9b472a69e/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..dcc1b5e5e9dea7e1532ccd36bf5972fbdc9d3f90
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T111804Z_b9f9b472a69e/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 0–9 in textual order. The statement defines its hypotheses and objects sufficiently. The cited fact-graph statements were read: 2c98210dc59fde04 supplies smoothness and finite full boundary order for Re U_j under the stated hypotheses, and 4cd51a75ed22d09d supplies equality on E with the same incident plane and complex far-field normalization. Neither citation carries an unproven residual-narrowing premise. The historical sources are explicitly provenance rather than premises; their required conclusions are reconstructed here, so no external-paper theorem is imported.\n\nSections 1–3 correctly construct finite smooth extensions, obtain a nonzero leading harmonic polynomial, and use the accumulating open set to force contradictory zero Cauchy data for that polynomial. This excludes opposite-normal exposed contact and proves local coincidence at equal-normal contact. The clopen propagation and equality-of-obstacles arguments use the complete connected boundaries and connected own exteriors correctly. Sections 4–5 establish local exposure of the whole common-fluid quadrant, exclude all tangential limits of T, and prove compactness and the finite embedded-circle decomposition. Actual boundary jets agree by limits from E. The highest longitudinal coefficient of the leading harmonic polynomial gives rational transverse angles, and continuity makes each circle's angle constant.\n\nSections 6–8 correctly exhaust the exposed boundary when T is empty. In the both-exposed case they establish disjoint closed materials and Omega=E before gluing the actual fields on all of R^3; the spherical-harmonic outgoing uniqueness argument then yields the required contradiction with the nonvanishing incident plane. The remaining case gives strict compact containment of one original material in the other and E=G_+. Section 9 proves material intersection and exhaustiveness of N/X. No equality on hidden common-fluid components or Helmholtz continuation through common material is assumed. No critical errors, gaps, or hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
52,711
{
  "verification_report": {
    "summary": "Verified Sections 0–9 in textual order. The statement defines its hypotheses and objects sufficiently. The cited fact-graph statements were read: 2c98210dc59fde04 supplies smoothness and finite full boundary order for Re U_j under the stated hypotheses, and 4cd51a75ed22d09d supplies equality on E with the same incident plane and complex far-field normalization. Neither citation carries an unproven residual-narrowing premise. The historical sources are explicitly provenance rather than premises; their required conclusions are reconstructed here, so no external-paper theorem is imported.\n\nSections 1–3 correctly construct finite smooth extensions, obtain a nonzero leading harmonic polynomial, and use the accumulating open set to force contradictory zero Cauchy data for that polynomial. This excludes opposite-normal exposed contact and proves local coincidence at equal-normal contact. The clopen propagation and equality-of-obstacles arguments use the complete connected boundaries and connected own exteriors correctly. Sections 4–5 establish local exposure of the whole common-fluid quadrant, exclude all tangential limits of T, and prove compactness and the finite embedded-circle decomposition. Actual boundary jets agree by limits from E. The highest longitudinal coefficient of the leading harmonic polynomial gives rational transverse angles, and continuity makes each circle's angle constant.\n\nSections 6–8 correctly exhaust the exposed boundary when T is empty. In the both-exposed case they establish disjoint closed materials and Omega=E before gluing the actual fields on all of R^3; the spherical-harmonic outgoing uniqueness argument then yields the required contradiction with the nonvanishing incident plane. The remaining case gives strict compact containment of one original material in the other and E=G_+. Section 9 proves material intersection and exhaustiveness of N/X. No equality on hidden common-fluid components or Helmholtz continuation through common material is assumed. No critical errors, gaps, or hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
