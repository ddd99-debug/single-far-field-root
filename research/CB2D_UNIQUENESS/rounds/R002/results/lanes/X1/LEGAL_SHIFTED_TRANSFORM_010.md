# A legal transform on the actual curved fluid union

Round R002, role X1, RH_MODE=RETHLAS_ONLY. Actual UTC tool reading at the start of this calculation: 2026-10-16T07:28:56Z. This is a local author lemma, not endpoint continuation or an X2 proof.

## Hypotheses and dependencies

At an exposed transverse switch place the vertex at 0. In a fixed small ball the two actual fluids have defining functions phi_j of class C-infinity, with phi_j(0)=0, |grad phi_j(0)|=1, and fluid j given by phi_j>0. Their intersection has a nonempty tangent sector of opening alpha in (0,pi). Set n_j=grad phi_j(0). The actual glued field is defined only on G_R=B_R intersect ({phi_1>0} union {phi_2>0}); it is obtained from the two own-fluid fields, which agree on the common sector. No hidden-fluid identification beyond this local overlap is used.

The smooth defining functions and the gluing are supplied by the original smooth-wall hypotheses and the previously read transverse-switch foundation. The Vekua transform below uses the full proof and assumptions audited in VEKUA_SOURCE_AUDIT_009.md.

## Lemma: an interior point sees the entire local union

There are eta>0 and R_0>0 such that, for 0<R<R_0, one can choose a_R=R e/4 with |e|=1 and n_j dot e>=eta for both j, and G_R is star-shaped about a_R. In fact each individual local fluid B_R intersect {phi_j>0} is star-shaped about a_R.

### Proof

Choose e strictly in the common tangent sector and eta=min_j n_j dot e>0. Bound the Hessians of the defining functions in the fixed ball by M. Taylor's formula gives phi_j(a_R)>=eta R/4-MR^2/32. For x in B_R with phi_j(x)>0 and 0<=t<=1, let y=(1-t)a_R+tx. Convexity of the ball keeps y in B_R. The elementary second-derivative interpolation inequality gives

    phi_j(y) >= (1-t)phi_j(a_R)+t phi_j(x)
                -(M/2)t(1-t)|x-a_R|^2.

Since |x-a_R|<=5R/4, the right side is positive for 0<=t<1 when R is sufficiently small depending on eta and M; it is positive at t=1 by hypothesis. For example require phi_j(a_R)>=eta R/8 and (25M/32)R^2<eta R/8. Thus the entire segment lies in the same true fluid as its endpoint. Taking the union proves the claim. The same inequalities give an interior ball about a_R of radius comparable to eta R.

This proof works for arbitrary smooth wall curvature and flat oscillations; it does not assume the union is star-shaped about the switch itself.

## Exact legal harmonic representation

Let c=k^2/4 and let u be either actual real phase of the glued Helmholtz field. Put y=x-a_R and write u_a(y)=u(a_R+y). The two-dimensional inverse Vekua operator is

    H_a(y)=u_a(y)
      +sum_{l>=1} c^l |y|^(2l)/[(l-1)!l!]
           integral_0^1 (1-t)^(l-1)t^(l-1)u_a(ty)dt.       (10.1)

Every point sampled in (10.1) belongs to the true fluid union by the lemma. The audited Vekua theorem applies with interior origin a_R, and H_a is harmonic there. The domain is star-shaped and hence simply connected, so it has a harmonic conjugate; write H_a=Im f_a for a holomorphic f_a. The forward transform recovers u exactly:

    u(z)=Im sum_{l>=0} (-c)^l (bar z-bar a_R)^l
                          I_a^l f_a(z)/l!,              (10.2)

where I_a is the holomorphic primitive based at a_R and I_a^0 is the identity. For l>=1 one can use the legal segment [a_R,z] to evaluate its iterates. The imaginary additive normalization of f_a is fixed by H_a; its real additive constant is harmless because its forward transform is real.

Apply the same construction to v, obtaining g_a on the SAME domain and with the SAME base point. If gamma_1 and gamma_2 are the two complete actual zero arcs, their four half-arcs satisfy the EXACT coupled boundary system

    Im T_a f_a(gamma_j(s))=0,
    Im T_a g_a(gamma_j(s))=0,       j=1,2.               (10.3)

Boundary values in (10.1)--(10.3) are one-sided smooth limits where an arc bounds the union and ordinary interior values on its other half. Formula (10.3) keeps both phases and both complete arcs; it does not introduce a Schwarz-function germ for a merely smooth curve.

## Quantitative gain and the new issue

The inverse kernel in (10.1) gives

    ||H_a-u||_(C^0(G_R)) <= C k^2 R^2 ||u||_(C^0(G_R))

for kR bounded; C is independent of R after the fixed geometry is chosen. The l-th term is bounded using |y|<=5R/4 and the beta integral (l-1)!^2/(2l-1)!. Thus a phase of order m is approximated by a harmonic function to order R^(m+2) on each shrinking union. The analogous estimate holds for the other phase at its own actual order.

However, a fixed shifted inverse need NOT preserve vanishing jets at the vertex: H_a(0) contains integrals of u along the nontrivial segment [a_R,0]. The flatness-preserving inverse in drafts 006--008 was centered at 0. Replacing it by (10.1) solves the path-legality problem but creates an endpoint normalization problem. An analytic-plus-flat splitting at 0, a scale-compatible recentering, or a direct estimate for the nonlinear system (10.3) must still be proved.

## First unpaid line and reproducibility

The first unpaid line in this approach is: the legal shifted pair and the two smooth zero arcs in (10.3) imply endpoint analytic continuation, or yield a vertex-normalized exact coupled system with a controlled nonlinear remainder. Neither conclusion is asserted here.

Reproduce the geometry lemma by the displayed Hessian interpolation inequality. Reproduce the representation by the inverse and forward radial kernels in the audited source, after translating by a_R. No computation, numerical certificate, or external theorem beyond that fully read transform is used.
