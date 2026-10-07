# Exact physical backflow in an explicit smooth cup

RH_MODE = RETHLAS_ONLY. Author-side complete candidate; no native verifier has been run by this helper. All constructions use the prescribed coefficient-one plane and the actual outgoing sound-soft solution. The original same-data uniqueness problem is not resolved.

## Dependencies and scope

The standard properties of the physical smooth exterior Dirichlet solution used below are stated explicitly: for a bounded one-sided smooth obstacle with connected exterior, the outgoing solution exists uniquely; its total field is smooth up to the exterior boundary, real analytic in the exterior, and its outgoing part and first spatial derivatives are O(|x|^{-1}) uniformly at infinity. These are the same physical solution properties used in the supplied complete complex-envelope proof, Sections 1–2. Real analyticity also follows locally by applying harmonic analyticity to U(x) exp(kt) in four real variables. The outgoing derivative estimate follows by differentiating the smooth far-field expansion, or by the exterior spherical expansion. No theorem from the native or web search is imported.

Other tools are integration by parts, mollification of continuous distributionally divergence-free vector fields, the identity theorem for real analytic functions on a connected open set, and elementary smooth cutoff construction. The proof below provides the actual geometry and every required flux implication. The numerical sphere scouts are not premises.

# lemma lem:zero_extended_physical_current

## statement

Let k>0 and let D be any admissible smooth sound-soft obstacle. Write U for its actual coefficient-one plane-wave total field and

    j = Im(conjugate(U) grad U) in G_D.

Extend j by zero to the obstacle and its boundary; call the resulting vector field J. Then J is continuous on R^3 and div J=0 in the sense of distributions. If d is the incident direction, j dot d is real analytic on connected G_D and

    j(x) dot d = k + O(|x|^{-1})

at infinity.

## proof

Write U=v+iw with real v,w. Then j=v grad w-w grad v and

    div j = v Delta w-w Delta v = -k^2 v w+k^2 w v = 0.

Smoothness up to the boundary and U=0 there give j=0 on the entire boundary, so its zero extension is continuous. For any compactly supported smooth test function, integration by parts in the exterior gives no boundary term because j=0 on the material boundary. Therefore div J=0. This argument permits arbitrarily many boundary components as long as D has the stated smooth compact boundary.

The interior analyticity of v,w and their derivatives makes j dot d real analytic. Since p=exp(ik x dot d), grad p=ik d p, and u^s and grad u^s are O(|x|^{-1}), expansion of Im(conjugate(p+u^s) grad(p+u^s)) gives j=kd+O(|x|^{-1}). QED.

# lemma lem:explicit_admissible_cup

## statement

In coordinates x=(x_1,x_2,z), put r=(x_1^2+x_2^2)^(1/2). Define

    b(t)=0 for t<=0, and b(t)=exp(-1/t) for t>0,
    eta(s)=b(4-s)/(b(4-s)+b(s-1)),
    B(r)=sqrt(16-r^2),
    h(r)=B(r)-6 eta(r^2),                    0<=r<4,
    D={r<4, -B(r)<z<h(r)}.

Then D is bounded, open, has a one-sided C-infinity boundary, and has connected exterior. The cylinder

    C={r<2, -3<z<1}

has its closed side and closed bottom compactly contained in D. The open cylinder

    V={r<1, 0<z<1}

is contained in G_D.

## proof

The denominator defining eta is positive for every real s: its two summands could both vanish only if s>=4 and s<=1. Thus eta is smooth, equals one for s<=1 and zero for s>=4, and takes values in [0,1]. Its use as eta(r^2) is smooth at the axis.

For r<=2, B(r)>=sqrt(12), and hence

    h(r)-(-B(r)) = 2B(r)-6 eta(r^2)
                    >=2 sqrt(12)-6>0.

For r>=2 the cutoff is zero, so the obstacle is exactly the ball of radius four there. Its upper boundary on r<2 is the smooth graph z=h(r); it stays strictly above the lower spherical boundary. At r=2 the graph joins the original spherical boundary with all derivatives, because eta is smooth and identically zero on r>=2. Near r=4 the boundary is the unchanged sphere, so the graph coordinate singularity of B at r=4 creates no boundary singularity. The lower boundary, upper graph, and unchanged spherical part therefore form an embedded one-sided smooth boundary. Boundedness and openness are immediate.

Every exterior point inside the radius-four sphere lies above the upper graph: the lower spherical boundary remains unchanged. Increasing z on the vertical ray at this point's fixed r stays above h(r) until the ray exits the sphere. Every exterior point can therefore be joined to the connected region outside the ball. This proves connectedness of G_D without imposing any extra target hypothesis.

For r=2 and -3<=z<=1 one has

    -sqrt(12)<-3<=z<=1<sqrt(12)=h(2),

so the closed side of C lies strictly inside D. On its bottom z=-3, 0<=r<=2, the bounds

    -B(r)<=-sqrt(12)<-3,
    h(r)>=sqrt(12)-6>-3

show that the entire closed bottom also lies in D. These sets are compact, so each has a neighborhood inside D.

Finally, when r<1, eta(r^2)=1 and h(r)=B(r)-6<=-2. Hence every point with r<1 and 0<z<1 lies strictly above h(r) and in G_D. QED.

# lemma lem:zero_aperture_flux

## statement

For the physical total field outside the cup above with incident direction e_3, and for every t in (-3,1),

    integral_{r<2, z=t} J_z dx_1 dx_2 = 0.

In particular this holds for every t in (0,1), although the field is nonzero in an open central part of the cavity.

## proof

Apply div J=0 to the bounded cylinder C_t={r<2,-3<z<t}. Its side and bottom lie in D by the preceding estimates, so J is zero there. Only its top disk can contribute to the flux.

For completeness, the possible intersection of the top disk with the material boundary needs no transversality assumption. Mollify J on R^3. Every mollified field is smooth and divergence free, so its flux over the piecewise smooth boundary of C_t is zero. Continuity of J gives uniform convergence of its mollifications on the compact boundary, and passing to the limit gives the flux identity. The side and bottom terms vanish. QED.

# theorem thm:physical_cup_backflow_at_every_frequency

## statement

For every prescribed k>0 and every prescribed real unit vector d, there exists an explicitly specified bounded open obstacle D_d with one-sided C-infinity boundary and connected exterior such that its actual coefficient-one incident plane-wave sound-soft total field

    U_{D_d}(x)=exp(ik x dot d)+u^s_{D_d}(x),

with u^s outgoing, has points x_+ and x_- in its fluid cavity at which

    Im(conjugate(U_{D_d}) grad U_{D_d})(x_+) dot d > 0,
    Im(conjugate(U_{D_d}) grad U_{D_d})(x_-) dot d < 0.

Indeed, after aligning d=e_3, both signs occur in G_D intersect {r<2, alpha<z<beta} for every 0<alpha<beta<1. The obstacle D_d is a rotation of the explicit cup in the preceding lemma and is independent of k.

## proof

First set d=e_3 and use the explicit cup D. Fix any 0<alpha<beta<1. Suppose j_z>=0 throughout the fluid part of the mouth slab {r<2,alpha<z<beta}. On material points J_z=0 by definition. Therefore J_z is nonnegative on every whole disk {r<2,z=t}, alpha<t<beta.

The aperture-flux lemma gives zero integral on every such disk. A continuous nonnegative function with zero integral on a disk vanishes on the disk: a strictly positive value would imply a positive integral on a neighborhood of that value. Consequently J_z=0 throughout the whole slab. In particular j_z=0 on the nonempty open fluid cylinder {r<1,alpha<z<beta}.

The real analytic identity theorem on connected G_D now gives j_z=0 everywhere in G_D. The far-field identity j_z=k+O(|x|^{-1}) contradicts k>0. Thus a point with j_z<0 exists in the fluid mouth slab. Applying the same argument to an assumed nonpositive j_z shows that a point with j_z>0 exists there as well. This proves the exact two-sign assertion without identifying the points numerically.

For arbitrary prescribed d, choose an orthogonal rotation R in SO(3) with R e_3=d, and set D_d=R D. Put U_d(x)=U(R^{-1}x). The Laplacian and Sommerfeld radiation condition are invariant under R; the incident part becomes exp(ik (R^{-1}x) dot e_3)=exp(ik x dot d), with coefficient still exactly one. The boundary trace is zero on the entire rotated boundary. Exterior uniqueness identifies U_d with the actual physical field for D_d. Its current obeys j_d(x)=R j(R^{-1}x), so j_d(Ry) dot d=j(y) dot e_3. The two sign assertions and all admissibility conditions transfer exactly. QED.

## First false implication and limitation

The implication

    actual coefficient-one plane + full smooth sound-soft boundary + outgoing
        => Im(conjugate(U) grad U) dot d >= 0 throughout the exterior

is false, by the explicit family above. The construction proves an exact counterexample to this intermediate sign claim for every k,d. It does not construct two obstacles with equal far fields, and it does not claim that the cup has a bounded connected component of {U!=0}. Backflow itself is insufficient to produce such a component.

The first remaining arrow for the original phase-topology route is:

    actual physical field and full zero boundaries
        => exclusion of an ambiguity-producing bounded nonzero component
           with nonzero integer phase period.

Current conservation does not supply this implication through an incident-direction sign assumption, because the latter is already false for genuine admissible physical scatterers.

## Reproducibility

All defining functions and inequalities appear above. The proof requires no floating-point computation, root-finding, approximation, additional incidence, external paid API, runtime installation, or finite-mode truncation. Existing scout scripts and raw outputs are preserved only as failed searches preceding the exact geometric argument. A parent-controlled fresh native verifier can use this complete file together with its exact theorem statement; this helper has generated no verifier result.
