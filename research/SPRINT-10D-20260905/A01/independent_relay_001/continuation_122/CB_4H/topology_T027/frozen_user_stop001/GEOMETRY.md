# Complete finite geometry for T2 and T3

This is part of the mathematical object, not a matching construction. Every response is the true response of the whole material to the fixed original plane.

## 1. Explicit cutoffs and the initial materials

Work first in dimensionless y=r omega, mu=omega_3. Set epsilon=1/20 and c=1+epsilon=21/20. Define the fixed smooth convex function
eta(s)=0 for s<=1,
eta(s)=int_1^s (s-v)exp[-1/(v-1)]dv for s>1.
Then eta'>=0, eta''=exp[-1/(s-1)]>0 on s>1, it is flat at1, and eta(s) tends to infinity. In particular eta is C-infinity and convex.

Let omega(q), q=(q1,q2) in R^2, be stereographic coordinates from the south pole:
omega(q)=(2q1,2q2,1-|q|^2)/(1+|q|^2).
Thus |q|^2=(1-mu)/(1+mu). Define
K_+={ (1+epsilon t)omega(q): t^2+eta(|q|^2)<1 },
K_-={ (y1,y2,-y3): y in K_+ }.                       (G1)

Choose any real C-infinity lambda(r) with0<=lambda<=1, lambda=1 on[1/2,3/2], and lambda=0 for r<=1/4 or r>=2. Such cutoffs exist by the usual explicit exp(-1/x) smooth-step construction. Put L_lambda=sup|lambda'|<infinity and
w=min(1/1000,1/[100(1+L_lambda)]).
Choose any even C-infinity chi(mu) with0<=chi<=1, chi=1 for|mu|<=w/2, and chi=0 for|mu|>=w. No sign of a tangential wall speed is imposed.

Define global radial maps, with the origin fixed,
Phi_±(r omega)=[r±c mu chi(mu)lambda(r)]omega.        (G2)
Their radial derivatives are at least1-cwL_lambda>1-c/100>0. They are the identity near0 and outside B_2. Each ray is mapped increasingly onto itself. The maps are therefore orientation-preserving global C-infinity diffeomorphisms, with smooth inverse; angular dependence causes no origin issue because the maps are the identity there. Set
D_+^dim=Phi_+(K_+),   D_-^dim=Phi_-(K_-).           (G3)
All cutoff choices here are fixed before forming the material. They are mathematical shape definitions, not feedback or independent illumination.

## 2. Smoothness, topology and positive thickness

The open set V={(q,t):t^2+eta(|q|^2)<1} is bounded and convex. Indeed eta is convex and nondecreasing on[0,infinity), so eta(|q|^2) is convex; eta's growth bounds q and |t|<1. On its level boundary, the gradient (2eta'(|q|^2)q,2t) is nonzero: if t=0 then eta=1 forces |q|>1 and eta'>0. Thus its entire boundary is C-infinity. It is star-shaped about0 with each ray meeting that boundary once and transversely, since
(q,t)·grad[t^2+eta(|q|^2)]=2t^2+2|q|^2eta'(|q|^2)>0
on the boundary. This gives a smooth radial parametrization of its boundary by S^2. Its interior is homeomorphic to an open ball (and its closure to a closed ball), hence connected and simply connected with connected entire boundary.

The map (q,t)->(1+epsilon t)omega(q) is a smooth coordinate diffeomorphism onto its image, since r is positive and the finite q range avoids the missing south pole. It sends the entire smooth boundary of V to that of K_+. Hence K_+ is a bounded smooth ball-like material, including the joining rim of its two radial faces. Reflection gives the same for K_-. Formula(G2) preserves all these topological and smooth properties. A positive collar radius exists for each compact smooth boundary; no limiting zero-thickness attachment is used. The material contains nonempty open balls and has strictly positive local thickness.

For completeness each initial own exterior is connected by actual paths. At any angular direction in the cap base eta<1, the material is one closed radial interval in the compact annulus1-epsilon<=r<=1+epsilon. A fluid point above that interval can move outward to a free outer sphere. A fluid point below it can move inward to a free sphere r<1-epsilon. Directions absent from the cap connect those two free spheres (for K_+, the south-pole direction and a neighborhood are absent). A point in an absent direction already has a free radial path. These paths join the whole own exterior to infinity. Reflection and each global diffeomorphism preserve this property for(G3). No connectedness of the COMMON fluid is asserted.

## 3. The exact exposed faces and their own sides

All points of K_± have1-epsilon<r<1+epsilon, where lambda=1. For mu>=0 the K_+ radial interval is exactly(1-epsilon,1+epsilon), because |q|^2<=1 and eta=0. For mu<=0 the reflected assertion holds for K_-.

For small positive mu define
F(mu)=1-sqrt[1-eta((1+mu)/(1-mu))].
It is smooth and flat at0, positive when mu>0 is small. Near the equator let s=c mu chi(mu). The four actual radial boundary values for mu>0 are
outer D_+: c+s,
inner D_+: 1-epsilon+s,
outer D_-: c-epsilon F(mu)-s,
inner D_-: 1-epsilon+epsilon F(mu)-s.                (G4)
The negative-mu formulas follow by reflection. These are the ACTUAL complete material walls in this collar. The nonzero flat opposing corrections are retained, not replaced by a false linear formula.

On0<mu<w/2, chi=1, and the outer exposed D_+ face is exactly r=c(1+mu); it is farther out than D_-'s outer face. On-w/2<mu<0 the outer exposed D_- face is exactly r=c(1-mu). Atmu=0 the outer faces meet at r=c. The normals there are proportional to e_rho-e_3 and e_rho+e_3, respectively, so they are transverse and orthogonal; each OWN wall remains smooth through the intersection. The half-faces bounding the common OUTER quadrant are thus precisely
r=c(1+|mu|), with the two actual wall labels on the two signs.
Every point with |mu|<w/2 and r>c(1+|mu|) has an outward radial path avoiding both materials all the way to infinity. In particular the local common quadrant is in the unbounded common exterior, not a hidden cell.

To see the exact T1 chart, put X=y/c, ell=cL/k and choose a,b<1 near1. Then
|X|=2/(a^2+b^2),   mu=(a^2-b^2)/(a^2+b^2).
The face a=1 gives |X|=1+mu withmu>0; b=1 gives |X|=1-mu withmu<0. For both a,b<1, |X|>1+|mu|. A sufficiently small common delta puts the whole product inside |mu|<w/2. No solid value or inaccessible equality is used.

## 4. Differentness and hidden fluid are both real

Take mu=w/4>0 and r=c, at any fixed azimuth. It lies inside D_+ because
1-epsilon+c mu < c < c+c mu
(the left inequality follows c mu<2epsilon), and outside D_- because its outer radius in(G4) is strictly less than c. Reflection gives a point in D_- outside D_+. These are finite fixed distinctness witnesses, so neither the claim nor the allowed corrections collapse to an identical pair.

The common fluid is not falsely declared connected. Both materials avoid the ball r<9/10: their minimum radius is at least1-epsilon-cw>9/10. Meanwhile their UNION contains the entire sphere r=1 in its interior. For mu>=0, the D_+ interval is(1-epsilon+c mu chi,1+epsilon+c mu chi), and c|mu chi|<=cw<epsilon makes1 an interior value. The reflected D_- interval handles mu<=0. Any path from the central ball to infinity crosses r=1, so the central common fluid is trapped in a bounded common component. We neither discard that component nor identify the two actual fields there under same far fields. The proof of T1 uses only the separate exposed OUTER arc.

No enumeration of other comparison cells is required for this statement; all remain in the actual own exteriors. The global PDE is never replaced by independent pocket eigenfields.

## 5. Restore the original fixed source and a fixed enclosing sphere

Fix O_d orthogonal with O_d e_3=d. For each L in[5pi,15pi] set
D_±(L)=(L/k)O_d D_±^dim.
The physical incident is the SAME p(x)=exp(ik d·x), which in y coordinates is exp(iL y3). Both actual scattering problems have the original physical k and p. The local proof uses kappa=cL>0; it does not change the physical frequency to tune a root.

Every dimensionless material point has r<=c+cw<11/10. Therefore |x|<(33pi/2)/k<30pi/k, so Sigma=partial B_(30pi/k) encloses the WHOLE pair for every L. Every mode of the exact outer condition
(partial_r-Lambda_out)U=(partial_r-Lambda_out)p
is retained. Only the scattered part is outgoing. Standard exterior well-posedness applies separately to each smooth compact material with connected own exterior.

This proves all geometry and physical hypotheses claimed in T2. Its unequal far fields follow from T1, not from a small-volume assumption, thin-shell estimate, numerical residual, or a fictitious matching base. The family remains SC as well as CB, but that is an application and not a restriction imposed on the original whole-CB problem.

## 6. Actual finite corrections of T3

The set A in T3 protects an OPEN angular subinterval, the exact half-faces near it and their radial free paths. Shrink delta and the working arc inside J_0 if necessary. A global diffeomorphism fixing A cannot import solid into A by injectivity. Thus the new pair meets exactly the same exposed-arc assumptions even if it loses all global symmetry and changes hidden-cell topology elsewhere. Each entire material is the ambient-diffeomorphic image of its former ball-like material, so its own topology and exterior connectivity are preserved. Different tangent half-faces inside A certify D'_+!=D'_-.

The recomputed fields U'_± use every NEW wall and the original p. T1 applies to these new physical fields; no old Cauchy datum or field is assumed unchanged outside a moving wall. This completes the geometric part of T3.

