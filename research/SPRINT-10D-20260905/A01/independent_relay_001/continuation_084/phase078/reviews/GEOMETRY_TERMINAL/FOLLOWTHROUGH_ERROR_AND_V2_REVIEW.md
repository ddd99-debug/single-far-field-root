# Bound scope review: follow-through draft and V2

Independent GEOMETRY_TERMINAL scope check, RH_MODE=RETHLAS_ONLY. This review is OUTSIDE req1. No verifier call or new research branch was launched. The four-section draft and complete V2 were read, together with the referenced lead wall test, R2 full construction and physical-repair addendum for the scope of section 3.

## Exact binding

- POST_LOCAL_FOLLOWTHROUGH_DRAFT.md: `58ef1974e207494021a0b766b6a8cfb71d4883d72f8b6bcc78890ddc061ee2bf`.
- POST_LOCAL_FOLLOWTHROUGH_V2.md: `bcb4ea640ab1462cff2cb9797a94d0e9bf78274fdd25c7e67da32742b9eb6fd3`.

The original rejected bytes and V2 are copied into this review directory. The R3/R4 carrying scopes are those already bound in the full reviews, not a service verdict.

## First false arrow in the original draft

Section 1's second paragraph infers, for ell=o+R a, that raw measured far-field finite azimuthal support implies zero far field of P_M(L_ell)s. This is false for an axis offset from the measurement origin. The required translation phase was omitted.

Writing the standard expansion as s(r theta)=exp(ikr) f(theta)/r+O(r^-2), the centered expansion is

    s(o+r theta)=exp(ikr) f_o(theta)/r+O(r^-2),
    f_o(theta)=exp(ik theta dot o) f(theta).

For L_a=(a cross theta) dot grad_(S2), the original-origin far field of L_ell s is

    exp(-ik theta dot o) L_a[exp(ik theta dot o) f(theta)].

The polynomial version follows by iteration, retaining the two phase factors. Thus finite azimuthal support must be imposed on f_o, unless the axis passes through the measurement origin.

Exact physical hostile test: take a nonempty ball centered at the measurement origin and d=a. Its actual standard far field is azimuthally invariant by direct scattering uniqueness under rotations through the origin. Choose o perpendicular to a and nonzero, so ell is a different parallel axis. The ball is not invariant about ell. More explicitly L_a f=0 but the far field of L_ell s equals ik[(a cross theta) dot o]f(theta), which is not identically zero: the linear factor is nonzero on an open set, and the nonzero analytic ball far field cannot vanish on that entire set. The ball far field is nonzero because zero far field would force the nowhere-zero plane itself to satisfy the ball's Dirichlet trace. Already M=0 contradicts the original raw-f inference.

This diagnostic and corrected covariance calculation were authored in this review; the root assigned their separate independent check to PHYSICS. No result of that separate check is presumed here.

## V2 delta and same-data transfer

V2 inserts exactly the required centered amplitude and conjugated angular operator and explicitly rejects the raw-f inference for offset axes. The replacement calculation is correct. No incident field or measured normalization is changed: this is the exact coordinate-center transformation of the same outgoing field.

The first paragraph's SAME-DATA transfer was valid before the repair. U1=U2 on the open common component E implies equality of every local differential expression there. P_M(L)U2 solves Helmholtz on its actual connected exterior, so its open zero continues globally. No rotated point inside material is evaluated. The J=0 axisymmetric-competitor conclusion remains scoped and does not give uniqueness among axisymmetric obstacles.

Previously reviewed R4 uses x=o+r theta and retains the corresponding plane phase in its actual radial calculation. The identified error is in this follow-through paragraph, not that bound R4 argument. This report does not claim to re-audit unrelated bytes of the pending req1 package.

## Exact failed compact-difference bridge

V2 makes explicit that the artificial enclosure contains support(w_alpha), including its complete nonzero wall source, strictly in its interior. Under that condition the R3 source identity proves that w_alpha is NOT a homogeneous Dirichlet k^2 eigenfield there. A nonzero distribution supported strictly inside the enclosure has a nonzero pairing with some interior compact test, contrary to the weak homogeneous eigen-equation. Compact support and zero exterior-boundary trace alone do not meet the chamber eigenspace premise.

This defeats precisely the attempted route “put R3's compact difference in a rotational enclosure and apply the whole homogeneous Dirichlet eigenspace representation.” It does NOT prove that w_alpha cannot satisfy some finite-angular differential identity for another reason, that every source-free subregion fails to contain a zero chamber, or that all alternative treatments of the nonzero source are impossible. Neither the draft nor V2 asserts those stronger conclusions. The title “does not force” is appropriate when read with this exact failed bridge.

The large-sphere |U|>1/2 observation correctly excludes that artificial sphere as a whole zero wall, because the scattered part decays and the plane has modulus one. It does not exclude every possible finite enclosure. R3's valid one-active-component reduction still supplies no rotational chamber and authorizes no background deletion.

## Remaining sections and one wording correction

Section 3 correctly confines the realization failure to the single complex-distance ansatz, and the complete-wall repair identity to the two specified fixed domains. The correction w_j=u_Dj^s-c Phi_j removes c from the resulting actual field; the explicit irrational-contact geometry then excludes equal physical far fields only for that pair. The lead wall test's no-open-zero-surface conclusion concerns one complex-distance response, not arbitrary sums or arbitrary actual scattered fields. The summary does not promote the nonzero-wall branch model to a sound-soft counterpair.

One wording correction remains in V2 section 3: “two globally defined outgoing Helmholtz fields ... with the original plane” should identify the TOTAL fields as having outgoing SCATTERED PARTS. The full R2 source document states this correctly; p+c Phi_j is not itself outgoing. This is a labeling correction, not a new mathematical mechanism.

Section 4 retains the correct terminal boundary: the reduced source-bearing active component remains open, and no all-class realization or exclusion follows from the two scoped tools. Its proposed next decision does not claim mathematical impossibility of untried alternatives.

First open original arrow: exclude or construct the remaining one-active-filled-component same-data pair with arbitrary unchanged actual background. The present note supplies no solution of that arrow.

Terminal verdict: CHECKPOINT.
