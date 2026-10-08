# A006 — independent reconstruction of ROOT's flat-contact countertest

Status: OLD_APPLICATION, AUTHOR reconstruction, not independent acceptance. A003 and the earlier finite-eigenspace proof are preserved verbatim; no new variant or radius is proposed. This addendum controls the increment classification.

## Exact source fully read

Read the COMPLETE 10_C033_COMPLETE.md staged at data/c018_topology/T028.refs/sources/10_C033_COMPLETE.md. Its carried statement, all of the finite-boundary-order proof including the signed boundary-frequency term, and Lemmas A–E were read. Only the single-field finite-order Lemma1 and tangent-secondary-sheet Lemma A are used here. This is not an invocation of the global exposed-pair theorem on a hidden component.

Lemma A's exact local content: a nonzero real Helmholtz solution, smooth up to a one-sided C-infinity graph z=f(y), zero there and defined on z>f(y), cannot also vanish on another smooth tangent graph z=g(y) over an open set accumulating at the tangency, with g>f on that set. No interior cone, analytic boundary, or positive lower bound on the sheet gap is required. Its proof integrates the normal derivative between the graphs; the resulting smooth divided difference vanishes on the accumulating open set, so its entire jet vanishes. The finite nonzero harmonic boundary jet from Lemma1 would then have both zero value and zero normal polynomial on a plane, forcing that polynomial to vanish. The source proves finite boundary order by the harmonic lift and the signed weighted-frequency estimate, without assuming a nonzero first normal derivative.

## Reconstruction on the ACTUAL A003 cup

At s0=1/2, the actual lower wall is

    r_-(s)=m(s)-h(s)sqrt(1-eta(s)),
    r_-(s)-R=h(s)eta(s)/(1+sqrt(1-eta(s))).

For s<=s0 the gap is exactly0. For s>s0 sufficiently close it is strictly positive. Because eta is C-infinity flat at s0, this gap is flat to EVERY order there. The multiplier h is smooth and positive; the denominator tends to2. Thus the wall has the same tangent plane, indeed all jets, as the sphere at every point of the circle s=s0,r=R.

The material lies immediately OUTWARD of its lower wall. Its true own fluid lies on the INWARD side r<r_-(s). On the open set s>s0 near that circle, the sphere r=R is therefore strictly in G_D, with an actual open fluid region R<r<r_-(s) between the sheets. It is not a trace read inside material.

If U_S=lambda U on H with lambda nonzero, the actual inner-wall covering argument in PROOF.md Section3 gives U=0 on the entire sphere. In particular U has a genuine secondary zero sheet on that inward fluid open set. Use local Cartesian coordinates with positive graph height pointing INWARD, the normal out of D. The own wall is z=f, its true fluid is z>f, and the secondary sphere is z=g>f on the accumulating open set. The normals and true sides are exactly those of Lemma A.

The real component u=Re U is nonzero on every open piece of G_D: otherwise interior analyticity and connected own exterior give Re U=0 everywhere, whereas along x=(2pi N/k)e3 outside D it equals1+O(1/N). Both actual zero sheets are also zeros of u. All hypotheses of the fully read local Lemma A are satisfied, yielding a contradiction.

The same check shows directly that f_0=U|sphere_R is NOT identically zero for A005: a supposed full-sphere zero gives the same secondary sheet. It does not require any chamber eigenvalue calculation. Rotating the argument gives the other two nonzero traces.

## Correct classification and scope

Removing the exposed outer shared wall in A003 did NOT remove this old tangent-secondary-sheet obstruction at its inner flat departure. The complete spherical eigensum proof already saved is a correct alternative old-method calibration, but is not needed as a new carrying theorem. A005's exact disjoint-trace and source-normal calculation remains useful as a bounded multiple-survivor test; its nonzero-trace input can now be paid directly by this old local lemma.

No claim is made about a nonseparable chamber lacking this tangent contact, all finite-orbit geometries, or any new matched state. The ROOT note was treated as a proposed check, not as a verdict or proof premise.
