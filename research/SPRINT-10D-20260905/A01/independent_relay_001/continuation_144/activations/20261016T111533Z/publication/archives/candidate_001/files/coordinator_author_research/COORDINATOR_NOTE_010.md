# C144 coordinator note010 — paid off-wall regular slice contacts

UNACCEPTED proposed source-germ lemma. This uses the FULL005 germ, not merely its zero curve. It does not assert a new zero on K, a complete source chain, or a finite endpoint budget. Please test it independently before incorporating it.

## Proposed construction
Write the original first contact as Y_*=(R_*,i b) in the adapted real X/height coordinates, with b>0. The original closed planar disk of radius b about R_* at height0 is D-free in its interior and touches closure(D). Also the real point (R_*,a) stays outside D for all sufficiently small real a, since R_* has the original x1=z_*>rho and D is strictly inside K.

For a real height a define the compact material slice Dbar_a={X:(X,a) in closure(D)} and
r(a)=dist(R_*,Dbar_a),
with r(a)=infinity if the slice is empty. Then r(0)=b. Compactness shows liminf_{a->0} r(a)>=b: a sequence with bounded distances has a limit in Dbar_0.

Choose interior material points tending to one original contact. Each has a small material ball. The height values in that ball contain an interval. Sard's theorem applied to the C-infinity height function on the compact Gamma_D gives a regular value a_j in that interval; choose the balls shrinking to the contact. Then a_j->0, Dbar_(a_j) is nonempty, and limsup r(a_j)<=b. Therefore r_j:=r(a_j)->b. This does not require the original contact height to be regular, Morse, or nonflat.

Set Y_j=(R_*,a_j+i r_j). For all sufficiently large j, Y_j lies in the ALREADY PAID full three-complex-variable005 germ ball about Y_*. It need not lie on P=0, and U_+(Y_j),U_-(Y_j) are not asserted to vanish.

Every closest point a_j^source in the real height-a_j slice lies on Gamma_D. Since a_j is a regular height, the horizontal normal projection is nonzero. The empty disk fixes its orientation, giving nu_D(a_j^source).n_j>0, with n_j=(R_*-a_j^source_X)/r_j. The local hypotheses of the transverse reverse-strip calculation are thus available for these actual contacts.

## Required initial-label match
A full paid germ at Y_j must match the ORIGINAL physical-side formula, not just be assigned that formula. Fix a sufficiently small delta>0 relative to the005 ball. The lower-semicontinuity bound gives r(a)>b-delta/2 for all sufficiently small |a|. At the common lower imaginary height T=b-delta, all such real-a targets are in a nonincident principal-root physical-side corridor. Connect the already matched height0 side through this corridor, then increase T at the chosen a_j only to a value strictly below r_j. Keep the whole path in the005 ball by first choosing delta and then j. The real base remains in G_D throughout. This should supply an actual OPEN overlap and preserve both full-sharp labels.

## What this could and could not add
If the matching argument and017/018 estimates are correct, apply the reverse-null construction to a fixed sufficiently large j and any fixed compact subsegment of
a_j^source+h(Y_j-a_j^source), 0<h<1.
This yields actual source charts beyond the old local ball where the domain comparison is paid, EVEN WHEN THE ORIGINAL height0 contact was critical. It is not a uniform estimate as j->infinity and gives no germ at the original critical source or at h=0.

The second zero wall and the actual source remain those of the same D. No obstacle, incident direction, frequency, or illumination is changed. Only an evaluation point and slicing coordinates inside an already supplied full germ are chosen. No fictitious zero wall condition is imposed at the off-Q Y_j.

This remains a possible source-input improvement, not a global result. A complete forward Green deformation, all side/cap charges and any strict endpoint budget are still missing. Do not silently strengthen the existing packet's statement or inherit acceptance for this additional construction.
