# R_004 late supplied geometry dependencies

Verdict: CHECKPOINT. This is a targeted reconstruction of the two carrying geometry files that became available after FIRST_REPORT_004 was frozen. The first report is preserved without amendment. It correctly recorded their absence at its own read boundary. No author feedback about the new P_002 proof is used to change its algebra or physical bridge.

At the later preservation check, the guard in freeze_stage_004.js stopped with the observed error “Previously absent input is now present; review before freezing” (tool chunk 77fa7c, exit 1). This happened before that script wrote any JSON manifest. At 2026-10-20T20:43:12Z, R001_BOUNDARY_ORDER.md and R001_ACTIVE_CELLS.md had been read completely from the allowed data directory, along with a complete reread of R001_GEOMETRY.md. Their bytes are checked against the hashes previously recorded in P's read ledger. No outside-workspace access or prohibited retrieval was used.

This resolves the first report's missing-input limitation to the extent established below. It does not resolve the source incompatibility problem, certify a general branch, or repair P's new proof. These are supplied predecessor proofs reconstructed by the same participating reviewer, not a new reviewer theorem.

## Boundary finite order and its exact signs

For a real harmonic v vanishing on a smooth graph, use Y=x-y, w=s^2-|Y|^2, and the weighted H,I,J of the supplied boundary-order proof. The boundary value v=0 and sphere weight w=0 give

    I=4 integral v (Y.grad v) w,
    s H'=(n+2)H+I/2.

For the Rellich vector A=|grad v|^2 Y-2(Y.grad v)grad v,

    div A=(n-2)|grad v|^2,
    div(A w^2)=(n-2)|grad v|^2 w^2
                  -4 |Y|^2 |grad v|^2 w+8(Y.grad v)^2 w.

The graph flux is -(Y.nu)|grad v|^2 w^2. Consequently, with B the *positive-sign* integral of (Y.nu)|grad v|^2 w^2,

    s I'=(n+2)I+8J+B.

Thus N=I/H has derivative B/(sH)+8J/(sH)-N^2/(2s), nonnegative when Y.nu>=0 because I^2<=16 HJ. This checks the boundary sign and every weighted bulk term before using monotonicity.

If the graph is x_n=f(x'), its fluid above it has outward normal (Df,-1)/sqrt(1+|Df|^2). Choosing y=A r^2 e_n gives

    (x-y).nu=(x'.Df-f+A r^2)/sqrt(1+|Df|^2)>=0

on the relevant graph ball for A larger than the fixed Hessian bound. Take a=A r^2 and s_1=r/4-a, s_2=r/2+a, s_3=r-a. The two-center positive-weight comparisons yield H_y(s_1)<=G(r/4), H_y(s_2)>=G(r/2), H_y(s_3)<=G(r). Convexity of log H_y in log s therefore gives

    log(G(r/2)/G(r/4)) <= L(A r) log(G(r)/G(r/2)),
    L(epsilon)=1+O(epsilon).

For r_j=2^(-j)r_0 the product of 1+C A r_j is finite. The logarithmic successive ratios of G are uniformly bounded, so G has a polynomial lower bound. Infinite-order boundary vanishing would give polynomial upper bounds of arbitrarily high degree, a contradiction. Positivity of H follows from nontriviality and interior unique continuation. All integrations occur on the real side of the wall.

For the planar Helmholtz field, v(x,t)=exp(kt)h(x) is a three-dimensional harmonic lift with the same zero graph condition. The graph has the required Hessian bound. Infinite-order h would give infinite-order v, so h has a finite nonzero leading jet. Taking one-sided PDE derivatives at the wall makes its leading homogeneous polynomial harmonic and zero on the wall tangent. A smooth extension is used only to name derivatives; it is not a PDE continuation through material.

## Accessible contacts, complete hull, and actual fields

The complete geometry text then supplies the needed implication without a uniform order bound or deletion of normal zeros. The tangential-gap argument divides by the *actual* graph gap only on open intervals in real fluid. The resulting smooth function vanishes on intervals accumulating at the contact, hence all its derivatives vanish at that point. Its first candidate term is the normal derivative of the nonzero harmonic leading polynomial along the original tangent. Zero value and zero normal derivative on that tangent force the polynomial to vanish, a contradiction. This applies to the accessible intervals of an opposite-normal narrow fluid strip as well as same-side tangencies; no hidden strip is declared equal-field fluid.

An exposed same-side common wall arc propagates by an open-and-closed argument along the entire connected original wall, giving identical materials. For a distinct pair, all accessible intersections are consequently transverse. Their set is compact and each point is isolated among intersections, so it is finite. Removing only these accessible vertices gives exposed whole arcs by the relatively open-and-closed collar argument, even if hidden intersections are infinite. The local common exterior is the convex intersection sector of the two original fluid sides. Its two incident exposed edges form a degree-two embedded finite graph.

If the two closed materials were disjoint, their common exterior would be connected and their original fluid domains would cover the plane. Equality in that exterior glues their actual fields into a global homogeneous field with the original incident plane and outgoing difference. The entire outgoing difference is zero, while the nonzero plane would have zero value on an original wall, a contradiction. Hence the closed union is connected; filling its bounded common-fluid components preserves connectedness. Jordan separation now makes its exterior boundary one Jordan curve. This is a statement about the filled comparison hull, not a replacement of either original material.

At every transverse accessible vertex, taking a derivative along the other exposed wall gives q_1=q_2=0. The first harmonic jet has both tangent lines as zero lines, so the common exterior angle alpha lies in (0,pi) and is a rational multiple of pi. These actual zeros remain; no normal is divided out.

## Complete cells and coverage used by P

If there are no accessible vertices, the hull wall is one full original wall. The other material lies inside it; tangential accessible contact has already been excluded, so nesting is strict. The nonempty comparison domain is the full smooth annulus.

Otherwise the original materials intersect nonnestedly and have nonempty exposed arcs. Their transverse crossing also gives an open common material core. For each j the complete comparison set Q_j=Omega intersect G_j has the entire hidden original Gamma_j as boundary, and the opposite-color hull arcs as its other boundary. Hidden arcs of the other wall lying inside G_j are ordinary interior curves, without a zero condition. At an accessible vertex its fluid angle is beta=pi-alpha in (0,pi). Thus the boundaries are finite degree-two smooth-arc graphs with strictly convex fluid corners; infinite hidden crossings do not add graph vertices.

The complement of Q_j is (R^2 minus Omega) union closure(D_j), a connected set because D_j meets the hull along an exposed arc. A simple closed polygon in any component V therefore encloses no complement: connectedness and an exterior point put the entire complement on its unbounded side. Its bounded interior lies in the same V. Polygonal approximation of compact loops and resolution of finitely many self-crossings show V is simply connected. The finite boundary graph then has one Jordan cycle per component and finitely many components. This reconstructs the supplied topology; no spectral cutoff is used.

Every bounded hidden common-fluid component lies completely in one component of each Q_j. It carries U_1 and U_2 separately. On each complete V the actual U_j has zero trace from its own original wall or the common exterior limit on the opposite exposed wall. Its bounded local gradient and the Lipschitz boundary give H1_0(V). Both real phases are independent: a constant real combination vanishing on V would vanish in connected G_j, while along lines x=c d+R e with e perpendicular to d and R tending to infinity, the outgoing part decays and the phase of the fixed plane varies with c. It cannot be that constant real line for all c. All resonant kernel modes remain available.

Finally the common exterior field, zero-extended into the hull, has source q_* delta_Sigma, with q_* the original outward derivative on each exposed arc. Its actual gradients vanish at the accessible vertices, and its complete conormal is L2. The global expression p-S q_* and its complete far field follow with the same source sign used by P. There is no additional vertex source and no assertion of analytic PDE continuation through material.

## Updated scope and unchanged first mathematical gap

The restored self-contained boundary-order argument, the full exposed-geometry argument, and the complete-cell argument support coverage of every hypothetical distinct original same-data pair by P's two stated geometry classes. This removes the *input* qualification in FIRST_REPORT_004; it does not expand the reverse criterion to arbitrary invented cell tuples. No mathematical repair was needed in these supplied proofs or P's new explicit-scope criterion.

The acceptance remains one targeted participating reconstruction of these carrying interfaces, not a whole-general-branch result or a fresh terminal review. The first mathematical terminal arrow is unchanged: derive strict positive original-plane defect for every distinct legal comparison geometry, or supply one exactly physically closed zero. The optical finite part, G>0, and the finite-witness identities do not provide that arrow. The source-allocation recommendation therefore does not change.
