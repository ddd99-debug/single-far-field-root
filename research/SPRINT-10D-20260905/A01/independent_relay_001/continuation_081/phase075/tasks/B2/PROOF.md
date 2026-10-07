# Complete exact calculation — C081 B2

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Author calculation; no child verifier call. Original problem remains unresolved.

## 1. Actual-pair distribution identity and the inaccessible-wall pairing

Fix the original k>0, d, and p(x)=exp(ik x dot d). Suppose D1,D2 are an actual admissible equal-data pair, only conditionally. Let Gj=R3 minus closure(Dj), Gammaj=boundary(Dj), and nuj point from Dj into Gj. Let E be the unbounded component of G1 intersect G2. Rellich and interior unique continuation give U1=U2 on E; this says nothing by itself about its bounded components. Define Vj=Uj on Gj and Vj=0 on closure(Dj). Dirichlet trace zero implies Vj is locally H1 and continuous. Integration by parts against a compactly supported smooth test function gives

    (Delta+k^2)Vj = qj delta_Gammaj,   qj=partial_nuj Uj.             (1)

The sign is positive: the exterior-domain inner normal is -nuj. There is no dipole because the whole trace is zero. The difference w=V1-V2 is compactly supported, locally H1, zero on D1 intersect D2, and

    (Delta+k^2)w=q1 delta_Gamma1-q2 delta_Gamma2.                    (2)

There are no extra intersection-curve measures: (2) is the difference of two already justified global distributions. No transversality of the two walls is required.

Testing (2) with conjugate(w), using compact support and H1 duality, gives the exact signed relation

    integral_R3 (|grad w|^2-k^2|w|^2)
       = integral_Gamma1 q1 conjugate(V2)
         + integral_Gamma2 q2 conjugate(V1).                       (3)

Indeed w=-V2 on Gamma1 and w=V1 on Gamma2. The right side is real although its individual summands need not be. Every nonzero integrand on Gamma1 lies where the other total field U2 is defined and the exterior side of Gamma1 belongs to a BOUNDED component of G1 intersect G2; likewise with indices reversed. On Gamma1 inside closure(D2), V2=0. On a Gamma1 patch accessible from E, U2=U1=0 by the common field and continuity. This localization is valid without declaring equality on inaccessible walls.

Thus an argument setting the right side of (3) to zero must either exclude bounded common-exterior components or prove their missing cross traces vanish. If G1 intersect G2 has only E, (3) reduces to the indefinite Helmholtz energy equality, not to coercivity. The overlap core remains zero in w but its two separating source walls remain in (2).

## 2. Exact smooth crossing geometry for a hostile source test

This section constructs an AUXILIARY source model, not an actual sound-soft pair. It preserves the fixed plane, outgoing condition, smooth bounded individual obstacles with connected exteriors, genuinely crossing walls, complete signed monopole accounting, nonzero equal full far fields, zero overlap-core difference and a nonzero inaccessible-cavity difference. Its failure of the physical whole-wall condition is computed exactly in section 6.

Use the original d as axis, r=|x|, t=x dot d/r. Set

    R=pi/k, a=R/10, b=1/4, delta=1/10,
    h(t)=0                         if t>=-b,
         exp(4+1/(t+b))            if t<-b,
    lambda_plus(t)=1+delta t,
    lambda_minus(t)=1-delta t.

For r>0 put

    F_plus(x)=(((r-R)/lambda_plus(t)-a)/a)^2+h(t),
    F_minus(x)=(((r-R)/lambda_minus(t)-a)/a)^2+h(-t),
    Dplus={F_plus<1}, Dminus={F_minus<1}.                            (4)

Neither set meets r<=R. These are exact formulas at the original k,d; no transformed incident amplitude is involved.

Smoothness: h is C-infinity, flat at -b; h(-1/2)=1 and h'(-1/2)=-16. On Fplus=1, either the radial squared factor has nonzero radial derivative or its value is zero and h(t)=1. In the latter case t=-1/2, grad(t) is nonzero and h'(t) is nonzero. Hence grad(Fplus) never vanishes on its level1. The same proof applies to Fminus. Their boundaries are compact smooth regular level surfaces, and their sublevel sides are one-sided. All radii lie between R and R+2a(1+delta).

Connected exterior: for each angular direction where h(t)<1, Dplus occupies exactly one radial interval

    R+a lambda_plus(t)(1-sqrt(1-h(t)))
      < r < R+a lambda_plus(t)(1+sqrt(1-h(t))).                     (5)

There is no radial interval when t<=-1/2. A point outside closure(Dplus) can move radially either to the inner ball B_R or to the outside of the containing ball without crossing Dplus. The inner ball connects to infinity along the missing ray t=-1. These paths prove Gplus connected. Reflection t -> -t proves Gminus connected. The same interval description proves each obstacle is connected, although that is not needed by the original class.

At each t at least one of h(t),h(-t) is zero. Its radial interval begins at R and has width at least 2a(1-delta). The other interval, when present, starts no higher than R+a(1+delta). Since 1+delta<2(1-delta), the intervals overlap. Consequently their union is one radial shell

    Dplus union Dminus = { R<r<R+B(t) }

with positive continuous B(t), lying between 2a(1-delta) and 2a(1+delta). Therefore

    Gplus intersect Gminus = B_R union E,
    E={r>R+B(t)}.                                                   (6)

The common inner cavity B_R is bounded; E is the unbounded component. There is a nonempty overlap core. On |t|<b both inner walls are r=R. Their OUTER walls are

    r=R+2a(1+delta t),  r=R+2a(1-delta t).

They cross transversely at t=0,r=R+2a. Their level-set normals there are proportional to omega minus/plus (2a delta/r)d; these are nonparallel. Thus the construction is not a disjoint or nested obstacle example.

## 3. Smooth signed densities supported on the inaccessible inner walls

Define rho(s)=exp(-1/s) for s>0 and rho(s)=0 for s<=0, and

    eta(t)=rho(t+b)/(rho(t+b)+rho(b-t)).                             (7)

The denominator never vanishes. This is smooth, equals0 for t<=-b, equals1 for t>=b, is strictly increasing on (-b,b), and obeys eta(-t)=1-eta(t). Put

    phi(x)=sin(kr)/(kr), phi(0)=1,
    q=partial_r phi(R)=-1/R.

Define smooth densities on the COMPLETE respective obstacle boundaries by

    alpha_plus = -q eta(t) on the inner spherical wall r=R,
                 0 on the remainder of Gamma_plus;
    alpha_minus = q(1-eta(t)) on the inner spherical wall r=R,
                  0 on the remainder of Gamma_minus.              (8)

The nonzero support of each is contained in the part where its own h is zero. The smooth flat cutoff makes extension by zero smooth across the end of the spherical patch. On the inner walls both obstacle normals are -omega; alpha here denotes a source coefficient, not an asserted physical normal derivative. Both signed layers are retained. Their difference as a measure is

    alpha_plus delta_Gamma_plus-alpha_minus delta_Gamma_minus
        = -q delta_S_R = (1/R)delta_S_R.                            (9)

No layer on an inaccessible wall has been deleted.

## 4. Outgoing fields and exact cavity defect

Let Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|), so (Delta_x+k^2)Phi_k=-delta_y. Set

    Aplus(x)=-integral_Gamma_plus Phi_k(x,y) alpha_plus(y)dS_y,
    Aminus(x)=-integral_Gamma_minus Phi_k(x,y) alpha_minus(y)dS_y.    (10)

Each is outgoing, smooth and homogeneous on its own connected exterior. Its distributional source is exactly alpha_j delta_Gamma_j. A single layer is continuous across its sheet. No dipole or point source has been omitted.

Here is a direct evaluation of the complete constant-density sphere layer, avoiding any uninspected potential-theory theorem. For r>0, spherical polar integration with s=|x-Romega| gives

    integral_S_R Phi_k(x,y)dS_y
      =R/(2ikr)[exp(ik(R+r))-exp(ik|R-r|)].                         (11)

Its r=0 value is the continuous limit R exp(ikR). Since kR=pi, multiplication by q=-1/R gives

    q integral_S_R Phi_k(x,y)dS_y
       =phi(x) if r<R, and 0 if r>=R.                              (12)

At r=R both expressions have zero trace. Equations (8)-(12) prove EXACTLY

    Aplus-Aminus = phi 1_B_R.                                     (13)

This difference is compactly supported and H1, zero on the entire overlap core and indeed on all r>=R, but nonzero at every point of B_R. In particular it is nonzero in the inaccessible component of (6). Equality on E does not glue these two solutions on Gplus union Gminus.

Both fields may be written with the SAME coefficient-one fixed plane:

    Tplus=p_d+Aplus,  Tminus=p_d+Aminus.                            (14)

They solve the homogeneous equation in their own exteriors, and only their scattered parts Aplus,Aminus are outgoing. Their difference and all conclusions (13) are unchanged. Thus changing the incidence is not responsible for the gluing failure.

## 5. Equal NONZERO complete far fields

Use the normalization A(r hatx)=exp(ikr)A^infinity(hatx)/r+O(r^-2). Equation (13) proves equality of the entire complex far-field functions. It also follows directly that their difference is qR^2/(4pi) times

    integral_S2 exp(-ikR hatx dot omega)domega
       =4pi sin(kR)/(kR)=0.

The common far field is nonzero, not merely an equality of two nonradiating layers. At hatx=d,

    Aplus^infinity(d)=-(R/2) integral_-1^1 eta(t)exp(-i pi t)dt
                     = i R J/2,
    J=integral_0^1 (2eta(t)-1)sin(pi t)dt.                          (15)

Symmetry makes the cosine integral zero. Since eta(t)>1/2 for 0<t<b and eta(t)=1 for t>=b,

    (1+1/sqrt(2))/pi < J < 2/pi.                                 (16)

In particular both individual source fields radiate. Treating their signed cancellation as separate nonradiation is false, even though both obstacle exteriors are connected and the overlap-core defect is zero.

## 6. Exact physical obstruction; no counterpair

At any equatorial point x=Romega with omega dot d=0, the kernel Phi_k(x,Rtheta) is unchanged by reflection theta dot d -> -(theta dot d). By eta(-t)=1-eta(t), the eta-weighted layer is exactly half the full constant-density sphere layer. Equation (12) says that full layer is zero on r=R. Hence

    Aplus(x)=Aminus(x)=0,
    Tplus(x)=Tminus(x)=p_d(x)=1.                                  (17)

This equatorial circle lies on BOTH complete inner walls. Thus BOTH candidates violate the sound-soft boundary condition by the exact amount1. They are not physical scattering solutions for Dplus,Dminus. Arbitrarily rescaling BOTH source fields by any complex constant does not change (17), so a scalar amplitude repair cannot fix the whole-wall error. More generally every smooth reflection-complementary partition (7) has this same obstruction.

Consequently this example does NOT refute original alternative A and does not realize alternative B. It refutes only the tempting implication that same plane, outgoing radiation, equal far fields, connected individual exteriors, overlapping smooth crossing source supports and zero overlap-core defect suffice for global gluing or separation of the two signed sources. The missing condition is the actual whole-wall Dirichlet response, including its coupled normal source. It is not a missing sign in (9).

For the actual pair in section1, Vj must separately vanish inside its own obstacle, not merely have V1-V2 vanish in the overlap. The fields (14) fail that individual zero-extension requirement as well as (17). This distinction is essential: the example keeps a source model honest but supplies no physical realizability.

## 7. Sources, histories and exact scope

The only old carrying material read was phase_051/S.md, P.md, ATTACK.md and resp1_obj.json, after the lead identified the proposed stress route as a duplicate. Those stress/pressure conclusions are not claimed new and are not premises of sections2-6.

Primary retrieval: Emilia Blasten and Hongyu Liu, *Scattering by curvatures, radiationless sources, transmission eigenfunctions and inverse scattering problems*, paper_id/arXiv1808.01425, Lemma2.5 and Lemma3.5. The actual PDF was downloaded and its text extracted with the already installed pdftotext; both proofs and their local definitions were read. Lemma2.5 assumes a bounded Lipschitz volume-source domain with CONNECTED complement, density in L-infinity, and an H2_loc outgoing solution. It separates distinct volume-source components. Here we have surface measures, overlapping sheets and a disconnected common complement, so it is NOT applicable. Its proof extends an H2_0 component solution by zero and uses the connected complement precisely to establish that vanishing. Lemma3.5 gives equality only at points connected to infinity through the common exterior, which is exactly the restriction preserved in section1. No new conclusion here imports either result as an unchecked black box: the source countertest is evaluated directly in (11).

Dedicated raw native theorem-search captures are stored in SEARCH_RAW.json, SEARCH_SOURCES_RAW.json and native memory. Earlier exploratory outputs are summarized in the memory records; no missing raw output is presented as a fresh run. Module import failures for fitz and pypdf are retained in TOOL_FAILURES.md; no packages were installed. Numerical outputs in COMPUTATION.json are diagnostic checks only; equations (4)-(17) supply the exact proof.

First open physical arrow: exclude or realize nontrivial inaccessible-cavity/source configurations while enforcing BOTH actual complete Dirichlet traces for the same p_d. Neither (1)-(3) nor the hostile example proves that arrow. The original target remains UNRESOLVED.

## 8. Full hidden-domain polarization for an ACTUAL same-data pair

This adds a physical conditional identity, with no gluing assumption and no regularity assumption on intersections. Return to the actual pair of section1. Define

    Omega_j = G_j minus closure(E),
    C = Omega_1 intersect Omega_2,
    z_j = U_j on Omega_j and 0 elsewhere.

Here C is precisely the union of ALL bounded common-exterior components. Omega_j also retains the parts of the other obstacle that are physically accessible to U_j. It is not replaced by the symmetric difference of the two solids.

Each Omega_j is bounded and U_j has zero continuous trace on its whole topological boundary. At a boundary point on Gamma_j this is its own Dirichlet condition. At a boundary point of E that is in G_j, the other obstacle wall has zero trace and equality from E gives the same zero value for U_j. The remaining wall-intersection points follow by continuity. Boundaries of E lie in Gamma_1 union Gamma_2, so no other case occurs.

Here is a direct H1_0 justification that does not assume Omega_j is Lipschitz. On a fixed containing ball, the physical zero extension V_j is Lipschitz: smooth boundary charts, smooth exterior regularity and zero trace give bounded weak first derivatives across its smooth whole wall. For x in Omega_j, therefore

    |U_j(x)| <= L dist(x,boundary(Omega_j)).

The extension z_j is itself Lipschitz: when one point lies outside Omega_j, intersect the joining segment with the boundary and use the displayed bound; when both lie inside use the Lipschitz bound on V_j. Thus z_j is compactly supported H1. Let delta_j(x)=dist(x,R3 minus Omega_j), and cut z_j off by a scalar smooth function of n delta_j that is0 for n delta_j<=1 and1 for n delta_j>=2. The derivative of the cutoff term is bounded by a constant times L on {0<delta_j<2/n}. These sets decrease to the empty set inside the bounded Omega_j, so their volumes tend to0. Dominated convergence proves H1 convergence to z_j. Each cutoff has compact support in Omega_j and can be mollified there, proving U_j|Omega_j belongs to H1_0(Omega_j).

The homogeneous equation in Omega_j may consequently be tested with U_j, yielding

    integral_Omega_j (|grad U_j|^2-k^2|U_j|^2)=0.                   (18)

The full difference w is z_1-z_2 almost everywhere. Indeed on E the original fields agree; outside E their zero extensions are exactly z_j, up to the measure-zero smooth wall union. Polarizing (18) gives the exact physical identity

    integral_R3 (|grad w|^2-k^2|w|^2)
      = -2 Re integral_C (grad U_1 dot grad conjugate(U_2)
                           -k^2 U_1 conjugate(U_2)).               (19)

Every bounded common-exterior cavity is retained on the right. For C empty this is the usual indefinite eigenfunction energy. For C nonempty, deleting its interference term is an additional unsupported step. The plane fixes the two actual phases, so replacing this term by a favorable arbitrary phase is also invalid.

Combining (3) and (19) links the inaccessible cross-wall work directly to actual cavity interference. No statement that either quantity is positive, zero, controllable, or reconstructible from the one measured datum has been proved. This is the strongest conditional relation obtained in B2; it is not a terminal original theorem.
