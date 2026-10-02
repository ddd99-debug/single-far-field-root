# C096 T001 — TOPOLOGY author candidate

Role: one bounded author; RH_MODE=RETHLAS_ONLY; requested/configured model gpt-6-astra, reasoning ultra, fork none. No backend identity independently asserted. Allowed history: task packet, required mapped frozen inputs, own notes. No other author/reviewer or new lead mathematics read.

CB=UNRESOLVED. SC=UNRESOLVED. The carrying result below is a restricted obstruction, not a theorem for either full target. Independent review and the lead-owned verification service have not occurred in this author workspace.

## Fixed physical setting

Fix k>0 and d in S². The incident field is exactly p(x)=exp(ik d·x), coefficient one. For j=1,2 let D_j be a nonempty bounded open subset of R³ with one-sided C∞ boundary, connected material and connected exterior G_j=R³\overline{D_j}. Its actual total field U_j=p+s_j solves (Δ+k²)U_j=0 throughout G_j and U_j=0 on every point of ∂D_j; s_j is outgoing and has normalization

    s_j(rθ)=exp(ikr) f_j(θ)/(4πr)+O(r^-2).

Equality of data means f_1=f_2 as the entire complex function on S². Neither a finite-mode equality nor an arbitrary local loading is substituted.

## Carrying theorem T: nested shared smooth wall obstruction

Under the fixed physical setting, suppose additionally D_1⊂D_2 and ∂D_1∩∂D_2 contains a nonempty relatively open subset of ∂D_1. If f_1=f_2, then D_1=D_2.

Equivalently, a distinct nested pair of connected smooth obstacles with connected exteriors that retains a common open wall cannot have the same actual far field for the same fixed unit plane wave.

All additional assumptions are displayed: nesting and a shared open wall are indispensable to the present proof. The boundaries need only be C∞; no real analyticity, nonvanishing normal density, simple spectrum, nonresonance, axisymmetry, or smallness of a connector is assumed. The proof selects a suitable boundary contact point; it does not presume an interior cone at a preselected tangential cusp.

## Supporting topology statements

1. If D is bounded, nonempty and path connected, with a smooth one-sided boundary and connected exterior, then its boundary is connected. Thus the boundary-connectivity condition in CB follows already from these other assumptions.
2. Within precisely this embedded smooth category, SC consists of interiors of smoothly embedded closed 3-balls. In particular SC is a proper subset of CB. The implication uses π₁(D)=0 as a hypothesis, then obtains genus zero and an embedded ball; it never infers π₁=0 from H₁ alone.
3. Begin with disjoint embedded 3-balls and m solid tori, and join nodes by finitely many positive-radius 1-handles whose incidence graph is a tree, with disjoint end disks and disjoint handle interiors. After smooth corner rounding, the result is a handlebody of genus m and has π₁≅F_m. It is CB; it is SC exactly when m=0.

## Explicit finite geometry tested by T

Let χ(t)=0 for t≤0 and χ(t)=exp(-1/t²) for t>0. Define

    D_1={x:|x|<1},
    D_2={rθ:θ∈S², 0≤r<1+(1/10)χ(θ_3)}.

Both are smooth bounded embedded balls, hence SC and CB. The second radius lies between 1 and 1+1/(10e), so every final dimension is positive. They share the southern hemisphere wall. They are different, witnessed at θ=e_3, where the radii differ by 1/(10e). Theorem T gives f_1≠f_2 for every fixed k>0 and d∈S². This is an exact rejected geometry, not a same-data counterpair and not a thin-tube limit.

## Scope and first open arrow

T blocks the nested, common-wall connector route even when one allows nonanalytic C∞ seams. The supplied analytic shared-patch identity concerns two analytic complete surfaces; T is different and uses the actual Helmholtz field, outgoingness and unit incidence.

The first open arrow toward the full targets is: construct or exclude an exact same-data pair outside the nested shared-wall class, while preserving all physical walls and CB/SC. Nothing here settles that arrow. Old C081/C084 fill/split proofs are absent from INPUT_MANIFEST.json and unavailable within allowed inputs; no claim about their detailed correctness is made.

Reproduction: follow PROOF.md and SOURCES.md; no numerical solver or hidden computation is involved. All external results used are stated with their exact assumptions and source identifiers. Source PDFs and extracted text are in downloads/.
