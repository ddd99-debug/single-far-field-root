# B005 — actual original-p fields do not smooth the hidden cross-wall trace

AUTHOR_RESEARCH/SUPPORTING DIAGNOSTIC. This is an independent finite-jet derivation on the fixed B001 cycle after M's second request. It uses the ACTUAL forward responses, not a freely chosen local Helmholtz field. It does not assert same data for B001, a physical monodromy, or a new full-CB theorem.

## Exact local statement

Let D1,D2 be smooth one-sided materials with connected own exteriors, and let U2=p+s2 be the actual sound-soft field for the original coefficient-one plane p=exp(ik d.x), k>0. Let W2 be its mathematical zero extension into D2. Suppose q belongs to Gamma1 intersect Gamma2, the intersection is transverse there, and the angle between the material-to-fluid normals is NOT a rational multiple of pi.

Then b=gamma_Gamma1 W2 is not C-infinity in any neighborhood of q on Gamma1. This is compatible with its legitimate H^{1/2} global trace and locally Lipschitz regularity; it is not a failure of the original forward problem.

No same-data premise is needed for this regularity conclusion. In particular it cannot be promoted to a same-data counterexample. No nonzero pointwise normal assumption is made.

## Full proof of the finite-jet implication

Set u=Re U2. It is nonzero on every interior open set of G2: otherwise interior unique continuation and connectedness give Re U2=0 on all G2, whereas at x=(2pi N/k)d the actual plane plus outgoing O(1/N) term has real part 1+O(1/N).

The FULL-read C033 boundary finite-order lemma therefore applies on the true G2 side of Gamma2 at q. Let m>=1 be the least nonzero boundary Taylor order of u, and P_m its nonzero homogeneous leading polynomial. Boundary regularity makes the one-sided jets well defined. Taking the true-side limits of the Helmholtz equation shows Delta P_m=0. The zero trace on the original Gamma2 gives P_m=0 on its tangent plane Pi2.

Use a smooth local parametrization X(s) of Gamma1 with X(0)=q. Transversality divides its parameter disk into an open part in D2 and an open part in G2, separated by a smooth curve. On the material part, b=0 by mathematical zero extension. If b were smooth across q, every jet of Re b at q would be zero, by approaching from that open zero part.

A smooth extension of u through its own wall can be used for computing jets only; no Helmholtz equation is asserted on the artificial side. On the actual G2 part of Gamma1, this extension composed with X equals Re b. Continuity of each derivative to the separating curve then says that its restriction to Gamma1 is flat at q. Its degree-m term is P_m restricted to Pi1, the tangent plane to Gamma1, and hence P_m vanishes on Pi1 too.

A nonzero real homogeneous harmonic polynomial vanishing on two distinct planes forces their angle to be a rational multiple of pi. To see this directly, choose the intersection line as the z-axis and write P_m=sum z^a p_a(x,y). For the largest a with p_a nonzero, harmonicity gives Delta_(x,y)p_a=0. The vanishing on both planes makes p_a vanish on both corresponding planar lines. In polar coordinates p_a=rho^n(A cos(n phi)+B sin(n phi)); the two distinct zero lines therefore have angle l pi/n for some integers l,n. The normal angle is that angle or its supplement and is likewise rational-pi. This contradicts the stated irrationality.

Thus b cannot be smooth across q. More precisely P_m restricted to Pi1 is nonzero, so the piecewise cross trace cannot have a common C^m jet there. The order m is actual-source dependent and is not claimed uniform along the curve.

## Direct value/normal/source interpretation

If, at a particular crossing, the ACTUAL complex normal q2(q)=partial_nu2 U2(q) happens to be nonzero, choose the signed distance beta to Gamma2, positive in G2. On Gamma1,

    b(X(s)) = beta(X(s))_+ q2(q) + O(|s|^2).

The resulting first derivative jump is determined by that very q2 and by the actual transverse angle. It is not a new free interface density. If q2(q)=0, the preceding finite-jet proof still works and locates the loss at a higher finite order. The proof never upgrades open-patch nonvanishing of q2 to pointwise nonvanishing.

This is exactly compatible with the full distributional source

    (Delta+k^2)W2=q2 delta_Gamma2.

The actual field U2 remains smooth up to its own WHOLE wall. Restricting its zero extension to the OTHER transverse wall produces the corner in b. Smoothness of q2 on Gamma2, actual same-p forcing, and connectedness of Gamma1 do not make b a smooth function through that crossing.

## Application to the unchanged hidden circle

In B001 the hidden C_in has cosine (3-4sqrt(3))/13, which the exact algebra there proves has an irrational-pi angle. Therefore gamma_Gamma+ W_- and gamma_Gamma- W_+ fail to be C-infinity at EVERY point of C_in for the actual original-p forward fields.

In particular the opponent field cannot vanish on the whole adjacent hidden wall piece: that would make the cross trace identically zero on both local sides and contradict the proof. Consequently U_+ and U_- cannot agree throughout H for this actual diagnostic geometry. This conclusion concerns its actual unmatched forward fields; it does not supply or infer exposed equality. B002/B004 independently show its exposed fields cannot agree either, by the old size bound.

## Relevance to the contested global arrow

The source-specific missing step cannot be replaced by 'the original normals and walls are smooth, so their transported cross trace is smooth along the whole connected wall'. That transported trace has an actual finite-order singularity here. To prove a general same-data propagation theorem one would need a NEW consequence of exposed equality that removes these hidden cross-trace jets, while respecting both actual source jumps. Connectedness and ordinary forward regularity do not do it.

The nearest proof is precisely C033's finite boundary order plus two-plane harmonic-polynomial argument; those are fully read, not imported by verdict. C088 R2's fully read proof uses H^{1/2} cross traces, including at nontransverse and coincident intersections, and never grants global smoothness. Accordingly this is a scoped application/diagnostic of OLD machinery, with no new accepted theorem, new protected matching range, or complete carrying contribution claimed.

Reproduce using only actual-side jets, the two explicit tangent planes, and the true source-normal expansion. No local auxiliary field, source loading, scalar phase approximation, radius variant, perturbation or physical continuation through solid is used. Verification service NOT_SUBMITTED: the main original problem has no complete candidate proof.
