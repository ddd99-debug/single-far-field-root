# Lead-cap inspection and exact hidden-cell refinement

Author-side independent mathematical check of results/c018_topology/T027/lead/002_HIDDEN_COMMON_FLUID_CONFIGURATION.md, FULL read at observed 2026-10-07T02:47:35Z. The lead note is author evidence, not an acceptance. The initial C1 derivation preceded this peer exposure.

## Object selection and unchanged physics

Use the lead's smoother ball-like caps as the ACTIVE continuation object C122-C1-GEOM-002. The toroidal object 004 remains a valid earlier mechanism test; it is not silently identified with this one. The C1 hidden-angle theorem 005 has general hypotheses and is now explicitly instantiated anew. C2 should continue GEOM-002, with its own actual fields, not reuse any field or operator from 004.

Rotate coordinates so e3=d, scale x=y/k, keeping p(x)=exp(ik d.x)=exp(i y3), coefficient exactly one. Set epsilon=1/20 and c=1+epsilon=21/20. With mu=omega_3, define

    eta(s)=0 for s<=1,
    eta(s)=integral_1^s (s-v) exp(-1/(v-1)) dv for s>1.

The undeformed cap D_+^0 in dimensionless y=r omega is

    ((r-1)/epsilon)^2 + eta((1-mu)/(1+mu)) < 1,

and D_-^0 is its equatorial reflection. The missing stereographic pole has a neighborhood disjoint from the material. The lead's convex stereographic preimage proves each is a smooth closed ball up to diffeomorphism; the explicit fluid escape route proves each own exterior connected. These arguments were checked, not inferred from a verdict.

Fix a smooth radial cutoff lambda_r equal to 1 on [1/2,3/2], zero for r<=1/4 and r>=2, using the usual monotone exp(-1/s) step on the two transition intervals. Let L_lambda=sup|lambda_r'| and set

    w=min(1/1000,1/(100(1+L_lambda))).

Fix a smooth even chi(mu) that is 1 for |mu|<=w/2, zero for |mu|>=w, and nonincreasing in |mu|, again using that same monotone smooth step. Define the actual radial diffeomorphisms

    Psi_+(r,omega)=(r+c mu chi(mu)lambda_r(r))omega,
    Psi_-(r,omega)=(r-c mu chi(mu)lambda_r(r))omega.

Their radial derivatives are positive because c w L_lambda<21/2000<1/2. Their displacements are <epsilon/4. They are identity near zero and infinity. Set D_+=k^-1 Psi_+(D_+^0), D_-=k^-1 Psi_-(D_-^0). Each remains smooth ball-like, with connected material, whole boundary and own exterior. Fix Sigma=boundary B_(3/k).

The direction of this geometry's axis is the original d. No theorem for off-axis incidence is imported. No assertion of absent symmetry is made. All actual fields and responses are those of THESE changed materials.

## Correction to the full local graphs, preserving the lead's jet conclusion

For mu>0 in the cap overlap, define

    F(mu)=1-sqrt(1-eta((1+mu)/(1-mu))),
    s(mu)=c mu chi(mu).

The PLUS cap is on its eta=0 hemisphere. Its outer and inner radii are

    b_+=1+epsilon+s,       a_+=1-epsilon+s.

The MINUS cap's exact radii are

    b_-=1+epsilon-epsilon F-s,
    a_-=1-epsilon+epsilon F-s.

For mu<0 obtain the formulas by equatorial reflection and exchanging signs. The flat terms epsilon F are not identically zero on an open southern/northern half-neighborhood. Thus the lead's displayed linear graphs near the equator are exact first-jet descriptions, not exact two-sided graph functions. Since F is flat at 0, its claimed exposed normal angle pi/2 is unchanged.

On |mu|<w, eta((1+|mu|)/(1-|mu|)) <= 2 mu^2/(1-|mu|)^2 < 1/1000. Thus both radial half-widths exceed epsilon sqrt(999/1000), while the centers differ by <=2 c w<epsilon/2. The radial intervals overlap there. Outside that belt, the two centers coincide and their intervals are nested wherever both caps exist. Hence in EVERY direction their union is one radial interval, not two separated bands. It contains the full annulus claimed by the lead.

Consequently there is exactly ONE bounded common-fluid component

    H={r < min(a_+,a_-)},

with the absent cap's radius ignored, together with the unbounded common exterior

    O={r > max(b_+,b_-)}.

These radial formulas are dimensionless; restore x=y/k. The central component contains a ball, is connected, and no extra hidden radial cells have been discarded.

## All wall-intersection circles and difference cells

For mu>0, b_+-b_-=epsilon F+2s>0. Thus the only outer-sheet intersection is mu=0. No outer sheet meets the other's inner sheet because the radial bands overlap with strict margin wherever the shear is active; off the shear they share center r=1 and have positive overlapping width.

The INNER-sheet difference is

    a_+-a_-=g(mu)=2 c mu chi(mu)-epsilon F(mu).

F is strictly convex and positive for mu>0 in the overlap, is flat at 0, and F(0)=0. Indeed eta is strictly increasing/convex there, (1+mu)/(1-mu) is strictly increasing/convex, and 1-sqrt(1-z) is increasing and strictly convex. Therefore F(mu)/mu is strictly increasing. Since chi is nonincreasing, the equation

    chi(mu)=epsilon F(mu)/(2c mu)

has exactly one solution mu_* in (w/2,w). The left side starts at 1 while the right side is small; at w the left side is zero and the right side positive. Strict monotonicity gives uniqueness. At that root,

    g'(mu_*)=2c mu_* chi'(mu_*)-epsilon(F'(mu_*)-F(mu_*)/mu_*)<0.

Thus all inner-sheet crossings are transverse and occur on THREE circles mu=0 and mu=+/-mu_*. They are incident to H, not O. The full pair has one exposed outer intersection circle and three hidden inner intersection circles. There are no shared open wall patches.

For mu in (0,mu_*), g>0, so the minus cap has the additional inward layer; for mu>mu_*, g<0, so the plus cap has the additional inward layer. Reflect for mu<0. Each strict material difference has TWO connected components: its main polar component, with its outer layer and its polar inner layer connected around the end of the opponent cap; and one hidden inward lens on the opposite side of the equator. The common material overlap is the connected equatorial band. These are material cells, not extra common-fluid components. Each own comparison pocket includes H AND both of the opponent's strict-difference components with their intervening fluid wall interfaces. No independent illumination may be assigned to any lens.

## Exact irrational hidden angle and actual-field consequence

At the hidden equatorial circle r=1-epsilon=19/20, flatness of F gives outward material normals proportional to

    -(19/20)e_r+(21/20)e_3,
    -(19/20)e_r-(21/20)e_3.

Thus their angle alpha has

    cos(alpha)=(19^2-21^2)/(19^2+21^2)=-40/401,
    sin(alpha)=399/401.

The angle is not a rational multiple of pi. If it were, zeta=exp(i alpha) would be a root of unity; zeta+zeta^-1=2cos(alpha)=-80/401 would be a rational algebraic integer and hence an integer, which it is not. The rational-algebraic-integer fact follows immediately by clearing denominators in a monic integer polynomial for a reduced rational root.

Apply the complete proof in 005 to the actual coefficient-one responses U_+,U_- of GEOM-002. Their difference is nonzero on EVERY nonempty open subset of H, and has strictly positive L2 norm on every ball compactly contained in H. This is a source-specific qualitative theorem, not a computed lower bound. It does not determine R=Tr_Sigma(U_+-U_-).

## Frozen continuation arrow, version 002

FIRST_OPEN_ARROW=C122-C1-EXTERIOR-TO-HIDDEN-002:

    R=0 for the same GEOM-002 actual pair  ==>  (U_+-U_-)|H=0.

This is an UNPROVED test, not a premise. If established it excludes this lawful SC/CB family because hidden equality is already impossible. The intended new work is to derive or defeat this implication from the actual whole-source/two-Cauchy-data structure. Connected whole boundaries alone do not prove it, and the lead's example never claimed otherwise.

No terminal CB uniqueness or counterpair conclusion follows. No numeric scattering or verification request was made. The exact root mu_* is specified by a proved unique scalar equation solely to account for geometry; it is not a scattering root, an optimization, or a numerical continuation.
