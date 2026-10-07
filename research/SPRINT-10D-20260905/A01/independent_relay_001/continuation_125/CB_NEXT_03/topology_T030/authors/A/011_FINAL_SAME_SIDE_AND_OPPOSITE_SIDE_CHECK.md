# A011 — final orientation/source follow-through

Evidence: AUTHOR_RESEARCH, NOT_SUBMITTED. ROOT_STEER_002 and M006 read FULL. This completes the queued source-patch check without adding radius, finite-jet or norm variants.

## Same material side: an OPEN relative-source zero is forbidden

Keep the SAME actual original k,d,p, entire smooth connected walls and connected own exteriors, and assume the two materials are distinct with equal full far fields. Let P be a nonempty common relatively open original-wall patch on which the material sides agree. Choose an ambient chart meeting no other wall sheets, let t increase into the common fluid, and let nu=nu1=nu2. Its fluid half-chart lies in one actual common-fluid component J, which may be bounded and hidden from E.

The exact own-side and distributional data are

    V=U1-U2 for t>0,       V=0 for t<0,
    V|P=0,                partial_nu V|P=q1-q2,
    LV=(q1-q2) delta_P within the chart.

Suppose q1-q2 vanished IDENTICALLY on a nonempty open subpatch. In a smaller ambient ball LV=0 distributionally. The H1 zero extension is then analytic there and is zero on the open material side. Therefore V=0 throughout the ball. This derives U1=U2 in the actual fluid collar, and interior continuation derives equality on its specific connected component J.

Apply A004's completely stated same-component common-patch proof to J: the coincidence set with this same orientation and equality component is clopen on each whole connected original boundary. At a limiting contact, the local common upper fluid is connected and lies in J; the full finite-boundary-order/no-tangent-sheet argument excludes detachment for either graph sign. Hence both entire boundaries and materials coincide, contradiction.

Thus, for distinct original materials, q1-q2 is not identically zero on ANY nonempty open subpatch of a same-side common wall. This includes hidden same-side common patches. Equality on J is a conclusion of the stated local source condition, never inferred from far fields alone. Isolated or lower-dimensional zeros remain allowed; no positive lower bound, pointwise assertion or stability estimate follows.

## Opposite material sides: cancellation is not silence

If the two material sides are opposite, take nu1=+partial_t and nu2=-partial_t, with D1 on t<0 and D2 on t>0. There is no common fluid in this small two-sided chart. The actual defect is

    V= U1 for t>0,       V=-U2 for t<0,
    partial_t V(0+)=q1,  partial_t V(0-)=q2.

It has zero value trace and derivative jump q1-q2, so the local source remains (q1-q2)delta_P. Conditional equality of those actual densities would remove the source locally, but V would carry nontrivial actual fields on BOTH sides. There is no open zero side from which analytic continuation could force V=0. No same-data realization of such cancellation is asserted here, and its impossibility is not proved by the support theorem.

Accordingly, Gamma1 union Gamma2 subset support(V) must NOT be strengthened to support(LV)=Gamma1 union Gamma2. This is the precise orientation distinction requested by ROOT and M.

## Global comparison field

Every global source comparison in the final packet uses sigmaj=Wj-p. It is -p inside Dj and actual sj only in Gj. It belongs to H1_loc and solves L sigmaj=qj delta_Gammaj, with outgoing behavior only required at infinity. No physical scattered field is continued through its material. A009 independently made this repair before reading M006; M006 agrees as an AUTHOR reconstruction, not as independent acceptance.

## Exact prior comparison

C097 E_STATEMENT explicitly requires a common patch whose fluid collar belongs to the UNBOUNDED common component. Its complete proof E_PROOF was read and retains both graph signs and true fluid segments. Its printed theorem does not apply directly to the hidden patch considered here. The present argument supplies equality on J from the OPEN normal-difference zero, then repeats the old local common-patch proof there. This is an old proof adaptation with a precisely enlarged conditional patch scope, not a new continuation principle.

C088 R2 PROOF, read FULL, already gives Wj=p-Sjqj, the complete actual trace substitution, separated-obstacle non-scattering exclusion and the warning that a selected COMPONENT source is not the COMPLETE physical source when common background remains. A009 cuts only WHOLE original connected wall carriers after A004 has allocated them, so its plane contradiction uses the complete actual source. It does not import C088's analysis-test illuminations as physical controls.

First unpaid terminal bridge: a connected nonzero actual compact discrepancy can still satisfy all established source/patch restrictions. No remaining argument here excludes or realizes its full original-p pocket/Cauchy system.
