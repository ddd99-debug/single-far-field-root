# C003 — shared concrete hidden-component test inside J036/v1

AUTHOR object announcement and analytic derivation. This is a specialization of D in the unchanged two-copy setup, not a replacement physical problem. Model request Astra/ultra, backend UNKNOWN. No numerical scattering or new role.

## Exact geometry

Choose orthonormal e1,e2,e3 with e1 perpendicular to the fixed d, S reflection across x1=0, w>0, L=10w, a=3/4 and epsilon=1/8. For x=r n (r>0, n in S2), set

    b0(n)=(a-n1+epsilon n2)/2,
    b1(n)=(a+n1+epsilon n2)/2=b0(Sn),
    D={((r-L)/w)^2 < b0(n)}.

This is the finite aperture template in C077, with a specific tilt so the TWO reflected faces have a varying angle. C077's actual source proof is prior art, not new freedom. No exact response equality is assumed.

The entire boundary is smooth: at its points r!=L the radial derivative of F0=((r-L)/w)^2-b0 is nonzero; when r=L, b0=0 and its sphere gradient is nonzero because a<sqrt(1+epsilon^2). D is bounded and away from the origin. Its angular base {n1-epsilon n2<a} is a spherical disk, and each radial fiber is an interval. Hence D is connected. Its boundary consists of the two radial disk faces smoothly joined at their common rim, so the whole boundary is connected. The own exterior is connected: the inner and outer radial free regions connect through the nonempty aperture n1-epsilon n2>a. Thus D is a lawful smooth CB material (indeed this disk-fiber geometry is ball-like; no use of that stronger assertion is needed).

Since b0+b1=a+epsilon n2>=5/8, max(b0,b1)>0 everywhere. The union of the two materials has, on each ray, one interval centered at L, of half-width w sqrt(max(b0,b1)). Therefore the actual overlap G_D intersect G_(S D) has EXACTLY TWO components:

    H={0<=r<L-w sqrt(max(b0,b1))},
    O_infty={r>L+w sqrt(max(b0,b1))}.

H is a bounded star-shaped common-fluid chamber. Each OWN exterior remains connected via its aperture. This explicitly retains a hidden component without inferring orbit access.

## Actual-field obstruction on H

Suppose U=lambda U_S on H for a nonzero constant lambda. Both actual fields have their complete own zero wall and are smooth up to it. Along the tied inner faces n1=0, put

    n(t)=(0,t,sqrt(1-t^2)), -1<t<1,
    b=(a+epsilon t)/2, r=L-w sqrt(b).

These points lie on BOTH material boundaries. The common inward sector belongs to H, so the equality gives proportional full true-side jets. Multiplying U_S by lambda causes no new physical field: it is used only in this local identity. The full C033 finite-boundary-order and harmonic-leading-polynomial proof carried in C076/C077 then forces the angle beta between the two wall normals to lie in pi Q at every point. Continuity on this arc forces beta to be constant. The proof does NOT need H to reach infinity, nor equal far fields of D and S D. It only needs the assumed actual local equality and nontriviality of a real component of U, established from its original unit plane on connected G_D.

Direct Euclidean differentiation gives

    cos beta(t)=1-2/Q_-(t),
    Q_-(t)=16(10-sqrt(b))^2 b+1+epsilon^2(1-t^2),
    Q_-'(t)=8 epsilon(10-sqrt(b))(10-2sqrt(b))-2epsilon^2 t.

Here 5/16<b<7/16<1, so Q_-' >72-1/32>0. The gradients are nonparallel because their equal nonzero radial parts preclude negative proportionality, and their e1 tangential parts have opposite nonzero signs. Thus beta is NOT constant. Contradiction.

Consequently no nonzero constant proportionality U=lambda U_S is possible on this actual hidden component, for the original fixed k,d and every positive w. This is an exact physical obstruction to the M002 handoff in this concrete family; it is not a field constructed from arbitrary chamber data.

## Exterior component and coefficient relevance

The tied OUTER faces have r=L+w sqrt(b), and the same argument gives Q_+(t)=16(10+sqrt(b))^2 b+1+epsilon^2(1-t^2), with Q_+'=8epsilon(10+sqrt(b))(10+2sqrt(b))-2epsilon^2t>0. Thus there is no constant proportionality in O_infty either. A relation aU+bU_S=0 with one coefficient zero would make an actual field vanish on an open set and is also impossible. The two copies are linearly independent on BOTH entire overlap components.

Ordinary seams and M002 one-survivor availability seams therefore cannot implement a coefficient change for this D. The only intersections of the two original walls are the two transverse tied circles, so the signed complementary-plane open-patch escape in C002 is absent here. This does not exclude a different D_2 whose entire exterior uses the unchanged U and whose whole boundary is a new zero wall. It eliminates the tested two-copy recombination mechanism for this concrete D, not all second-zero-wall constructions or CB uniqueness.

## First open arrow and provenance

First open arrow for the general J036 mechanism: find an actual CB geometry supporting full constant-complex proportionality of its original fixed-plane field and reflected copy on a hidden overlap component, with complete source-normal matching and a lawful different global wall. The present family supplies a fully explicit failure, not an existence witness.

C077 already used tied inner faces and nonconstant angles to attack a three-rotation aperture. This two-reflection tilted-aperture calculation is a direct specialization/adaptation of that OLD mechanism. Targeted increment: it tests the exact current two-copy hidden handoff in a one-component CB material; no worldwide or whole-corpus novelty claimed. Final read scope/hashes and complete expanded proof will be recorded before closeout.
