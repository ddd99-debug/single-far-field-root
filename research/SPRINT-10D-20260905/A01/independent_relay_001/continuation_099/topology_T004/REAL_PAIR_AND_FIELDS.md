# Actual finite materials and source bookkeeping

The original fixed k>0, d in S2 and coefficient-one p(x)=exp(ik d·x) are unchanged. Every physical material below has its OWN total field U_D=p+s_D, solving Helmholtz throughout its connected exterior, zero on EVERY complete material wall; only s_D is outgoing. The far-field convention is s_D(r theta)=exp(ikr)f_D(theta)/(4pi r)+O(r^-2). No complex source coefficient is a geometric control.

## A: nested finite nonspherical radial family

In X=kx and t=d·omega, set

    R_-=a(1+alpha P2(t)+beta P3(t)+eta P4(t)),
    R_+=R_-+sum_(j=0)^4 g_j P_j(t),
    D_±={r omega:0<=kr<R_±(d·omega)}.

The entire tested box is 3<=a<=6, .25<=alpha<=.65, |beta|<=.25, |eta|<=.15, 3.3<=g0<=4.5, |g1|,...,|g4|<=.25. The initial node is (4,.45,.12,0,3.5,0,0,0,0); the stored final node is (5.6102224336505575,.6228378347626219,.25,-.15,3.3,-.25,.25,-.25,-.25). These are trial pairs, not roots.

The full-box bounds .825<=R_-<=12.3, 2.3<=R_+-R_-<=5.5 and |R_-'|<=29.7 give positive smooth radial embeddings. Both solids are embedded-ball interiors, hence SC and CB; their entire boundaries and own exteriors are connected. The nonzero polynomial P2 coefficients and degree comparison with the radial equation of any shifted axial sphere prove nonsphericity. The exact all-angle Euclidean wall distance exceeds .12/k. See authors/A/PROOF.md and the separate literal typo correction in PACKET01_ERRATA.md. Exact decimal-rational path bookkeeping bounds the integrated maximum normal speeds by6.989/k and8.233/k along the25 stored polynomial nodes. This certifies geometry only.

On Gamma_+=partial D_+, F=U_-|Gamma_+ and q=partial_nu+ U_- are legal true-fluid traces. The common fluid is exactly the connected outer exterior G_+; the positive shell is fluid for U_- and solid for the other physical problem. F=0 is equivalent to equal entire complex far fields by exterior uniqueness and Rellich. No estimate for small F is inferred. The outer density q_plus=partial_nu+U_+ is distinct off root, with q-q_plus=Lambda_out F.

The exact forward equation can be written with the complete outgoing combined potential s_-=(D-iS)phi and (I/2+K-iS)phi=-p on the whole inner wall in scaled coordinates. Density phi is determined by this physical equation. A's finite ring-MFS coefficients approximate this response and are never free controls. Every numerical field, derivative, phase residual and far-field comparison remains UNCERTIFIED; finite ring quadrature, boundary sampling and resolution agreement do not bound the whole error.

## B: triaxial and smooth-patch tests

Take the actual inner ellipsoid with semiaxes (1,6/5,7/5)/k, its third axis parallel to d. It is analytic, strictly convex, nonspherical, SC and CB. Two separate true outer geometries were tested: distant homothetic ellipsoids with scale R>2, and complete outward parallel bodies at a sufficiently small but strictly positive distance delta. Each has connected exterior and positive wall separation. The parallel body's three support-axis differences remain nonzero, so it is nonspherical as well.

A separate C-infinity outer embedded ball is obtained from a sufficiently large enclosing sphere by a compactly supported flattening and radius-dependent local rotation, both identity near the inner ellipsoid. It contains a true planar patch in the transverse reflection plane of the inner field. On that patch q=0 while |F|>=1/2. Both ambient maps and all true walls are specified in authors/B/PROOF.md Section7. This is a smooth-category example, not an analytic outer wall and not a matched pair.

## C: nonnested bowls and hidden fluid

Choose an axis e and write t=e·omega. The base materials are

    D_sigma^0={(r-R)^2<a²(c-sigma t)}, sigma=±1,
    a=1/k, R=4/k, c=1/2.

For the initial oblique competitor e perpendicular d, multiply r by 1+(1/10)Re[(omega·d+i omega·(e cross d))^12]. This real positive radial map is smooth near the materials, which stay away from0. An explicit stereographic change of variables maps each base solid to a ball. Thus the full corrugated solids are smooth SC/CB materials with connected individual exteriors, distinct and nonnested. Their boundaries intersect in two closed curves; their MATERIALS also overlap in an open set. There is no common open wall.

The common fluid has an unbounded component E and a bounded chamber H. Equal far fields would identify the two fields ONLY in E. C's comparison fills the envelope and uses ONE actual field in V=int(R3\E)\closure(D1), keeping the hidden fluid; it never assigns an opponent's hidden-facing wall an unjustified zero condition or evaluates a field inside its own solid. Its energy zero extension is not a homogeneous PDE continuation through a material.

C also tests real first-harmonic radial symmetry breaking and a separate axial un-corrugated pair e=d. These are actual source specifications, not realizable auxiliary waves. Their exact contact geometry is already excluded by the fully read C033 exposed-angle result; see lead/C_BOWL_CONTACT_SCOPE.md. Any retained axial floating solve remains a diagnostic of these physical fields, not a surviving same-data seed.

## Full physical interface retained throughout

If a numerical or analytic truncating sphere is introduced, the TOTAL field must obey (partial_r-Lambda_out)U=(partial_r-Lambda_out)p, with the whole outgoing DtN. All resonance relations, hidden zero-trace modes, original walls and all angular orders remain. No volume-small cap, seam, tube, free Green load, second adjustable incident phase, fixed old spectral projection, or unproved full inverse was used to close a matching equation. No new material connector is claimed.

## Final clarification binding

FINAL_CLARIFICATIONS.md governs the route-local first arrow, nonzero patch residual, without asserting spatial constancy or nonconstancy, exact-ring versus numerical-quadrature distinction, original polynomial-path scope and superseded candidate wording. It adds no carrying theorem and changes no original target quantifier. The initial frozen object and original author records remain unchanged.
