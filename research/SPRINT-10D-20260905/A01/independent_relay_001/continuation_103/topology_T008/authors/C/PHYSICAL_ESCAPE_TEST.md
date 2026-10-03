# Extension attack: two-center confinement and the remaining physical escapes

AUTHOR_RESEARCH. This is the main bounded C attack after the OLD_LOCAL_COROLLARY in CONTINUUM_PASSAGE.md. It derives an actual source-specific estimate on complete zero states, including states outside the old section if they satisfy its explicit physical hypotheses. It does not construct such a state or invoke a conditional degree theorem in place of the estimate.

## 1. Precise proposed extension being tested

The candidate is to continue the compact connected zero set by preventing its physical state from escaping a bounded region, without requiring t to be a regular monotone time. One tempting missing step is: bounded auxiliary parameters and centered ball topology keep the whole two-wall state compact. We test the actual spatial escape first, then the contact and analytic-budget issues. The finite core, its boundary zeros and all tail derivatives remain obligations.

Use normalized k=1,d=e3. Let a_* be the ORIGINAL frozen C095 inner seed radius, H_l=j_l+i y_l, and

    q_z(x)=exp(i chi-iz)[-i H0(a_*) j0(r_z)
                     -i zeta H3(a_*) j3(r_z)P3(mu_z)],
    r_z=|x+z e3|, mu_z=(x3+z)/r_z,
    g=(1-t)q_z+t p, p=exp(ix3).

Regular solid modes define the source at r_z=0. All z,chi,u,v are real, zeta=u+iv, c1=c2=0. Fix a bound |zeta|<=Zeta. This covers the original compact u interval and fixed v, and any separately justified bounded v interval; no fixed-v inverse is transplanted.

Let A,B be smooth bounded materials, closure(A) contained in B, with connected exterior of A and connected complete boundary of B. Both actual SC balls in the selected class meet these topological assumptions. Let

    U=g+w, w=P_A[-g|boundary A], U|boundary B=0.

All points of boundary B belong to A's fluid. Only w is outgoing. Assume actual inner budgets

    A subset Ball(0,R_A), area(boundary A)<=S_A,
    ||(1/2 I+K_A-i S_A_layer)^(-1)||_(L2(dS)->L2(dS))<=K_A0.

The integral operator is in actual physical surface measure. Its double- and single-layer kernels use G(x,y)=exp(i|x-y|)/(4pi|x-y|), material-outward normals and coupling -i. The bound is the COMPLETE physical forward Dirichlet inverse, not a real-wall inverse. We assume its existence and bound exactly as written; C095 proves them in its old neighborhood. We do not assert a new global bound from topology or radius alone.

## 2. A source bound independent of all real centers

Put

    Q0=|H0(a_*)|+Zeta |H3(a_*)|, G0=1+Q0,
    Dq=|H0(a_*)|+37 Zeta |H3(a_*)|.

The exact spherical integral identity gives

    q_z(x)=integral_S2 a_z(omega) exp(ix.omega) dOmega,
    a_z=exp(i chi+iz(omega3-1))/(4pi)
          [-i H0(a_*)+zeta H3(a_*)P3(omega3)].

Since z is real and |P3|<=1, its L1 norm is <=Q0. Hence |q_z(x)|<=Q0 on ALL real space, uniformly in z,chi and the allowed zeta. Every fixed Cartesian derivative has the same upper bound, since differentiation multiplies the density by products of components of i omega. In particular |g|<=G0 on the entire inner boundary. This is an exact source identity, not a new illumination freedom.

For r_z>=1 the finite recurrence gives

    j0(r)=sin(r)/r,
    j3(r)=(15/r^4-6/r^2)sin(r)+(1/r-15/r^3)cos(r).

Therefore |j0(r)|<=1/r and |j3(r)|<=37/r, so

    |q_z(x)|<=Dq/|x+z e3| whenever |x+z e3|>=1.       (E1)

This full-function bound does not truncate the infinitely many translated angular modes around the material center.

## 3. The true scattered-field bound with every source and surface factor

The actual combined-field density is

    mu=-(1/2 I+K_A-i S_A_layer)^(-1)(g|boundary A).

Its outgoing potential equals w by the whole inner trace and outgoing uniqueness. Thus

    ||mu||_2<=K_A0 sqrt(S_A)G0, integral|mu|dS<=S_A K_A0 G0.

For r=|x-y|,

    |G(x,y)|<=1/(4pi r),
    |partial_nu_y G(x,y)|<=[1/r+1/r^2]/(4pi).

The true unit normal, physical area and complete density remain in the integral. If |x|>=max(2R_A,2), then r>=|x|/2>=1 for every y on A, and

    |partial_nu_y G-iG|<=3/(4pi r)<=3/(2pi|x|).

Consequently

    |w(x)|<=W/|x|,
    W=3 S_A K_A0 G0/(2pi).                           (E2)

This is a direct bound for the actual outgoing solution; no far-field truncation, independent assignment of a wall density, or assumed exterior extension is used.

## 4. New source-specific enclosure on the complete zero set

Fix t_min>0 and take ANY actual state above with t in [t_min,1]. Set

    Rq=max(1,4Dq/t_min),
    Rw=max(2R_A,2,4W/t_min),
    R_out=Rw+2Rq.

Then

    closure(B) subset closed Ball(0,R_out),            (E3)

uniformly over ALL real source centers z. There is no assumed outer area, outer diameter, outer radial graph, old analytic chart, or outer solver bound in (E3).

Proof. At every complete outer zero,

    t=|t p(x)|<= (1-t)|q_z(x)|+|w(x)|.

If both |x|>=Rw and |x+z e3|>=Rq, (E1)-(E2) bound the right side by t_min/2, contradicting t>=t_min. Thus

    boundary B subset Ball(0,Rw) union Ball(-z e3,Rq). (E4)

If |z|>Rw+Rq, the two balls have disjoint closures. Connectedness of the WHOLE outer boundary implies it lies entirely in one. It cannot lie entirely in the source ball: a bounded domain whose entire boundary lies in a closed ball itself lies in that ball, whereas it must contain the nonempty A lying in the disjoint material ball. To prove the elementary enclosure assertion, if an interior point lies outside the ball, follow the ray from the ball center through that point; boundedness gives an exit point on the domain boundary farther from the ball center, a contradiction. Hence in this case B is contained in Ball(0,Rw).

If |z|<=Rw+Rq, both balls in (E4) lie in closed Ball(0,Rw+2Rq). The same elementary enclosure argument proves (E3). The touching-ball case is included here. No supposition that a zero barycenter lies inside a nonconvex material was needed. QED.

Interpretation. Under the stated INNER forward budgets, an outer wall cannot follow a remote source center to spatial infinity while t remains bounded below. A putative long connector would have boundary points outside both allowed balls, where the actual unit-plane component cannot be canceled. This is a pointwise whole-field argument, not thin-tube or closed-slot convergence. It also does not freeze either wall.

## 5. Test of uniformity down to the initial slice

The restriction t>=t_min cannot simply be dropped. There is an exact countertest with the SAME frozen q0, c=0,z=0, centered SC materials and uniformly bounded inner geometry. This family is OLD C101 material, explicitly credited to authors/B/DEFORMED_ADJOINT_CONTROL.md; it is not a new state discovery here.

For n>=1 set

    T_n=(-15+sqrt(160 n^2 pi^2-375))/4,
    a_n=-n pi+sqrt(n^2 pi^2+T_n), b_n=a_n+2n pi,
    phi_l,n(r)=j_l(r)y_l(a_n)-y_l(r)j_l(a_n).

The exact j3,y3 recurrence gives the double-zero determinant factor

    15(a_n^2+b_n^2)-75a_n b_n-225-6a_n^2 b_n^2=0,

equivalent to 2T_n^2+15T_n+75=20 n^2 pi^2. Thus phi_0,n(b_n)=phi_3,n(b_n)=0. Let a_*=a_1, fix an allowed zeta and chi, and define

    d_l=-i exp(i chi) H_l(a_*) times (1 for l=0, zeta for l=3),
    U_n=sum_(l=0,3) d_l [j_l(r)-j_l(a_n)H_l(r)/H_l(a_n)] P_l(mu).

Every H_l(a_n) is nonzero by the real Wronskian. This is precisely q0 plus the actual outgoing solution for A_n=Ball(0,a_n), and it vanishes also on the ENTIRE boundary of B_n=Ball(0,b_n). The Hankel singularity is inside A_n; the field is used only in the actual fluid exterior. All other incident and scattered coefficients are exactly zero because this auxiliary incident has only the two displayed modes, not because the original plane is being truncated. At t=0 the required plane coefficient is exactly zero.

Rationalizing a_n gives

    a_n=T_n/[sqrt(n^2 pi^2+T_n)+n pi] ->sqrt(10)/2,
    b_n -> infinity, a_n/b_n ->0.

The a_n have positive upper and lower bounds. The inner areas and the forward combined-field inverse norms are uniformly bounded: for a radius in the compact closure of {a_n}, its eigenvalues are i a_n^2 H_l(a_n)[j_l'(a_n)-i j_l(a_n)]. Each is nonzero, tends uniformly to 1/2 as l->infinity, and the finite remaining minima on the radius interval are positive. The proof uses the complete radial estimate already read in C095, not a numerical scan.

Therefore the full zero set at t=0 is not spatially compact even with fixed source, zero material barycenter, strict nesting, SC topology and uniform inner forward budgets. The new observation here is its role as an exact compactness countertest to the proposed extension, not ownership of the old family.

This does NOT prove that the component K_phys from CONTINUUM_PASSAGE.md connects to any n>1 state or escapes through them. The old C101 full-density argument excludes positive-t concentric pairs in this source family; it is not transferred to deformed pairs. A continuous extension out of the old slab must use genuinely deformed full walls and cannot be supplied by relabeling these auxiliary states.

## 6. Exact contact test after spatial enclosure

Spatial enclosure does not prove positive separation. There is, however, an exact source/geometry condition at any closest pair. Let x in boundary A and y in boundary B realize d=dist(boundary A,boundary B)>0. Smoothness implies y=x+d nu_A(x). The entire segment is in the closed actual shell: meeting either material boundary earlier would contradict its minimal length. Define f(s)=U(x+s nu_A(x)) for 0<=s<=d. Then f(0)=f(d)=0, f'(0)=partial_nuA U(x), and exact Taylor integration gives

    d partial_nuA U(x)=-integral_0^d (d-s)
                         partial_(nu_A(x))^2 U(x+s nu_A(x)) ds.

If M2 is the supremum of the indicated ACTUAL directional second derivative on this segment, then

    |partial_nuA U(x)| <=(M2/2)d.                      (E5)

No derivative in a solid, analytic continuation through a material, seed normal replacement, or truncation enters (E5). It includes the full actual source and scattered response. Thus, under a uniform fluid-side M2 bound, contact escape forces the actual conormal at closest points to tend to zero. Conversely a supplied positive conormal lower bound there would force d>=2q_min/M2.

The C102 global L2 two-phase estimate does not provide this pointwise q_min. Neither (E3) nor a bounded source supplies it. A uniform M2 bound itself requires adequate inner boundary/forward regularity; it is not inferred from the L2 inverse alone. We have no actual sequence proving contact occurs and no estimate excluding the conormal degeneration on a beyond-section set. This is missing evidence, not an impossibility result.

## 7. Exact boundary reached by this extension attack

The proposed compactness closure has been tested rather than merely stated. It yields a NEW explicit positive-t outer enclosure under actual inner budgets, and an exact physical contact diagnostic. Its stronger all-t compactness premise fails on known exact auxiliary states. None of these arguments bounds inner real shape length, the inner complex analytic width, variable modulus in a compact interval, high-row reflected products, or the two surviving finite compatibility coordinates. In particular bounded radius does not itself control the full analytic tails.

No actual new state outside SECTION has been constructed; no fold has been classified. The genuinely first missing physical arrow for extending this mechanism is a uniform inner analytic/forward state budget on an attained continuing zero set beyond SECTION. Once that is supplied, (E3) removes outer spatial escape; it still leaves the complete tail/core boundary and, without further information, contact/embedding limits. We do not replace that missing estimate with a conditional degree claim.

The lead's FIXED_WALL_SOURCE_CENTER_TEST_001.md was read in full after this route was selected. Its finite-dimensional source-injection argument blocks a fixed-wall continuous center bypass only. It supplies no bound uniform under moving walls and is not a premise of (E1)-(E5).

## 8. Reproducibility, scope and original data

All formulas can be checked by hand: use the exact j0,j3 recurrence, the explicit Green kernel derivative, Cauchy-Schwarz with actual dS, the two-ball connectedness argument, and Taylor's integral remainder on the actual closest fluid segment. exact_checks.py records only a small polynomial factorization check and exact rational inequalities, not a scattering solve or certificate replay. The old escape family source and derivations have been read completely. Original k,d are restored by x=Oy/k, Oe3=d; all radii and the final enclosure divide by k, and the incident plane becomes exactly exp(ik d.x).

No shell eigenvalue simplicity, symmetry of a hypothetical beyond-section state beyond its source class, free two-phase fields, or finite-mode p is assumed. The enclosure itself needs no axial symmetry of the surfaces. CB and SC are not solved, and no full-class uniqueness or exact original-plane pair is claimed. This author result is NOT_SUBMITTED and NOT_FORMALIZED; only the lead may decide whether it merits independent review.
