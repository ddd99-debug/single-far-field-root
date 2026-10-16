# Independent supplemental audit: S8 and S9

Role: nonauthor physics/topology/quantifiers reviewer. RH_MODE=AUDIT_RH. Status: AUDIT_FINDING_ONLY. Model policy: gpt-6-astra / ultra. This report was formed independently without another reviewer's report or messages. It does not amend the frozen first report.

No substantive error was found in the accurately scoped S8 or S9. I independently recomputed the physical source signs, radiation/optical/force constants, the complete-wall flow argument, both strip tails, the logarithmic coefficient, and the full stress boundary terms. Neither result proves original uniqueness. S8 retains the complete joint diagonal kernel; S9 excludes only the specified fixed-profile finite-negative-budget argument.

## 1. Integrity and exact reading

All five entries in `addon_002/FROZEN_MANIFEST.json` match their SHA256 and byte count. The reviewed manifest SHA256 is

`2536917e85ded9d9e4feb38630e1e896e5c09e18f734b2d7fef084b150269b96`.

The unchanged first report has SHA256

`e2a81cd53aeecf9804283681c7aa6e0548f6642600d371c4e91efb6502875eb0`.

The exact check is recorded in `SECOND_INTEGRITY.json`; the new dispatch is preserved in `SECOND_PROMPT.md`. The full original target and original planar identities remain those read in the first frozen packet. No k, d, incident amplitude, source convention, wall condition, or material hypothesis was changed.

Paths below are relative to `addon_002/`. Write `R/` for `results/cb2d/CB2D-R001-20261016/math/` and `P/` for `data/cb2d/CB2D-R001-20261016.refs/sources/Pharos07/`.

| File | Exact reading range | Role |
|---|---:|---|
| `R/ROOT_FULL_SOURCE_RADIATION_001.md` | 1–96, complete | S8 candidate |
| `R/ROOT_TRANSVERSE_STRIP_COST_001.md` | 1–91, complete | S9 candidate |
| `P/round29/CANDIDATE_STATEMENT.md` | 1–280, complete | Exact historical scope, including retained joint kernel |
| `P/round29/CANDIDATE_PROOF.md` | 1–483 and 802–978 | Complete §§0–3 and §6; includes all requested source/flow sections |
| `P/MAIN_01_COMPACT_RELATIVE_SOURCE.md` | 1369–1707 | Complete §§18–20a |

Truncated aggregated displays were repaired by smaller rereads. `SECOND_READING_RANGES.json` and `raw/addon_002_readback.log` preserve a reproducible line-numbered record. The historical proofs were not read outside these ranges, and no historical accepted label was a premise. No new external theorem was imported: the supplied calculations and the original elementary PDE/source inputs suffice.

## 2. S8: actual radiation Gram strictness

### Exact objects and dependencies

The field is the original actual s=U−p on its own connected exterior G. The two derived fields are `(ik−d·∇)s=(ik−d·∇)U` and `K_o s`, where `K_o=J(x−o)·∇` and o is any real center. Spatial derivatives and the rotation generator commute with Helmholtz. Differentiation of the fixed compact layer source gives the outgoing condition and differentiated far field; these operations do not create new physical illuminations or replace the original density q.

About o, the scattered expansion has far field `F_o(θ)=exp(ikθ·o)F(θ)`. Since K_o is exactly angular differentiation in those centered polar coordinates, its far field is H=∂_t F_o. The other derived far field is A=ik(1−d·θ)F_o. The positive phase factor and the center contribution inside ∂_t F_o are both necessary and are present. All angular channels are retained.

The needed foundations are the original smooth actual solution and trace, interior analyticity/UCP, full outgoing uniqueness, a local real flow box, and ordinary Green identities. The constant-modulus lemma is proved directly. No boundary finite-order lemma, q-nonvanishing assumption, analytic boundary, interior resolvent, or spectral simplicity is required.

### Independent reconstruction of strictness

The actual F is nonzero: F=0 would give s=0 in G, hence p=0 on the nonempty whole wall, impossible for a unit plane wave. Consequently `∫(1−d·θ)|F_o|²>0`, because the nonnegative weight vanishes at just one direction and F is smooth. In particular E_D>0.

If the Gram determinant vanished, equality in Cauchy–Schwarz gives H=ζA for one constant complex ζ, including the possible H=0 case. Full-circle integration shows `Re∫H overline(F_o)=0`. Hence

`0=−k Im(ζ) ∫(1−d·θ)|F_o|²`,

so ζ is real. The actual derived outgoing fields have equal far fields and therefore `K_o s=ζ(ik−d·∇)s` throughout the connected own G. Put `Y(x)=J(x−o)+ζd`; then `Y·∇s=ikζs`.

Suppose Y·ν is nonzero at any original-wall point. A smaller smooth wall patch and one sign of short flow time map into the own fluid and sweep out an open subset of G. No portion of a flow through solid is used. Along each such actual-fluid segment the evolution equation and continuous starting trace s=−p preserve |s|=1, because ζ is real.

On a ball where an outgoing Helmholtz field has nonzero constant modulus, write s=C exp(iφ). The real and imaginary PDE parts give |∇φ|²=k² and Δφ=0. The identity `Δ|∇φ|²=2|Hess φ|²` gives Hess φ=0. Thus s equals a nondecaying plane wave on the ball and, by analytic continuation, on all G, contradicting the actual r^(−1/2) decay. Therefore Y·ν=0 at **every** original-wall point.

Taking the full true-side traces of the derivative identity gives

`[J(x−o)·ν+ζ(d·ν)]q=K_o p`.

The bracket is zero by the flow argument, without dividing by q or omitting its zeros. Hence K_o p=0 on the entire Γ. Since p never vanishes, `d·J(x−o)=0` on Γ. This nonconstant affine coordinate cannot vanish on the entire boundary of a nonempty bounded open material: its maximum and minimum on the compact closure occur on the boundary, and would force the material into the same affine line. This contradiction excludes Gram equality. Thus E_D, E_K, and the determinant are strictly positive for every real o under the original hypotheses.

The planar change from the 3D predecessor is real and correctly paid: a 3D rotation may have an axis parallel to d, making Kp identically zero. The nonzero planar rotation J and d∈S¹ have no such axial exception. The local flow/constant-modulus mechanism itself is reused, not new. The conclusion is strict at each fixed physical configuration; no geometry-uniform coercivity constant follows.

Notation only: in S8 lines 45–48, `K_o·ν` denotes the coefficient vector `J(x−o)·ν`. Writing that vector explicitly would avoid overloading the differential operator notation. This is not a mathematical gap.

## 3. S8: independently recomputed two-dimensional constants

Let `c_2=exp(iπ/4)/sqrt(8πk)`. Then `|c_2|²=1/(8πk)`. For outgoing v and s,

`lim ∫C_R [overline(s)∂_r v−v∂_r overline(s)] ds = 2ik|c_2|² ∫F_v overline(F) = i/(4π) ∫F_v overline(F)`.

Similarly the outgoing radiation norm has factor `k|c_2|²=1/(8π)`. Thus β=1/(4π) and γ=1/(8π) are correct. They are not the 3D coefficients.

For a smooth outgoing v on the same G, set f=v|Γ and g=∂νv. The double-minus-single representation gives

`F_v(θ)=∫Γ[-ik(θ·ν)f−g]exp(−ikθ·y)ds`.

Green with overline(p) makes the outer plane contribution −F_v(d). Green with overline(U) uses inner fluid normal −ν and gives the complete source identity

`∫Γ f overline(q)ds = F_v(d)−iβ∫F_v overline(F)`.

Here F_v is explicitly at the original origin, as stated in S8. In centered notation the forward term would be `exp(−ikd·o)F_(v,o)(d)` and the product integral would use F_(v,o) overline(F_o). These are identical formulas, so there is no missing center phase.

For v=s, the left side is overline(F(d)); hence `2i ImF(d)=iβ||F||²`, proving

`ImF(d)=||F||²/(8π)>0`.

This is positivity of the **imaginary part**, not a claim that complex F(d) is positive real.

For v=e·∇s, e real constant, its boundary value is `(e·ν)q−ik(e·d)p` and its far field is `ik(e·θ)F`. Substitution yields

`e·Q+ik(e·d)overline(F(d)) = ik(e·d)F(d)+βk∫(e·θ)|F|²`.

Using the optical identity gives exactly

`Q=∫Γν|q|²ds=−βk∫(d−θ)|F|²`.

Therefore Q·d=−Fwd<0. Finally,

`Fwd−E_D/k = γk∫[2w−w²]|F|² = γk∫[1−(d·θ)²]|F|²>0`.

The strictness follows from smooth nonzero F, which cannot be supported only at ±d. Every source, wall term, and angular channel is retained in these calculations.

## 4. S8: joint pair and coverage limits

For an equal-data pair, choose the same o for both sides. A and H agree, and the radiation norm of the difference of two coefficient combinations is

`γ||(c_D,1−c_D,2)A+(c_K,1−c_K,2)H||²`.

The proved independence implies that its kernel is exactly `{c₁=c₂}`, a two-dimensional complex diagonal subspace. It is not the zero subspace. Actual matching derived fields lie in precisely that kernel. The argument neither equates the two own fields on hidden common fluid nor removes any original source or resonant kernel. It applies separately to every original material, independently of pair nesting, tangency, or intersection complexity.

No unsupported line was found inside the stated S8 conclusion. A false promotion would be “the one-obstacle Gram is positive definite, therefore an equal-data pair is impossible.” The candidate explicitly rejects that promotion at lines 84–92. The missing fixed-source comparison remains missing.

## 5. S9: exact logarithmic negative budget

Finding: no substantive error found for the declared fixed nonzero real h∈C_c∞(R), `V=h(y)n`, `a=h'(y)`, n=Jd, and the actual original s. The qualifier “fixed” and the prescribed transverse strip are essential.

For y in any fixed compact interval, the compact original source and differentiated kernel expansion give

`s(td+yn)=c_2 |t|^(−1/2)exp(ik|t|)F(±d)+O(|t|^(−3/2))`.

Indeed r=|t|+O(|t|^(−1)), θ=±d+O(|t|^(−1)), and ∂_y r=O(|t|^(−1)). Angular derivatives introduce another r^(−1). Derivatives of the compact layer integral are uniform over that y interval. Consequently

`|s|²=|F(±d)|²/(8πk|t|)+O(|t|^(−2)),    ∂_y s=O(|t|^(−3/2))`.

The same differentiated calculation gives `∂_t s=±ik c_2 |t|^(−1/2)exp(ik|t|)F(±d)+O(|t|^(−3/2))`, as needed for the real end flux. This is a derivative of the fixed source representation, not an unjustified differentiation of a bare pointwise remainder.

For sufficiently large |t| the entire compact y support lies in G. The term `2|h'| |∂_y s|²` is integrable, since its tails are O(|t|^(−3)). For the potential term,

`(1/2)∫_(G,|t|<T)(h''')_+|s|² = [(|F(d)|²+|F(−d)|²)/(16πk)] [∫(h''')_+] log T+O(1)`.

The uniform O(|t|^(−2)) error is integrable. Since the positive-part map is 1-Lipschitz,

`|(-B_h)_+−[(h'''/2)|s|²]_+| ≤ 2|h'| |∂_y s|²`.

Thus both advertised negative budgets have the exact same leading C_h log T and bounded remainder. Every finite wall addition changes only the bounded part.

C_h is strictly positive for every allowed nonzero h and every original nonempty obstacle. The optical identity already audited gives F(d)≠0 even if F(−d)=0. A nonzero compactly supported smooth h cannot have h'''≡0; since ∫h'''=0, its positive part has positive integral. No generic-direction assumption or additional illumination is needed.

The important dimensional changes are correctly explicit. In the 3D predecessor, |s|² on a fixed cylinder is O(|t|^(−2)), hence integrable. Here it is O(|t|^(−1)), producing the logarithm. Also, a transverse t-invariant compact divergence-free field has h'=0 in one transverse dimension and must vanish. This does not rule out a field with a longitudinal component, a t-dependent profile, or a different noncompact geometry.

## 6. S9: signed stress and complete wall payments

I recomputed the stress divergence with the stated unhalved tensor. For real V,a,

`div J_s = ∇overline(s)·[2 sym DV+(a−divV)I]∇s + [k²(divV−a)−(1/2)Δa]|s|²`.

The terms containing ∇a cancel because `∇|s|²=2Re(overline(s)∇s)`. Setting a=h' and V=h n leaves exactly `B_h=2h'|∂_y s|²−(1/2)h'''|s|²`, including the coefficient 1/2 and its sign.

On every original wall point, `s=−p` and `∇s=qν−ikpd`. Expanding the tensor before specializing V gives

`T(s)V·ν=(V·ν)|q|²−2k(V·d)Im(overline(p)q)+2k²(d·ν)(V·d)`.

Only the last two terms vanish when V·d=0. The scalar corrections remain

`a Re(overline(s)∂νs)=−h'Re(overline(p)q)`,

`−(1/2)|s|²∂νa=−(1/2)h''(n·ν)`.

Thus the complete wall term in S9 lines 69–75 is exact. There is no division by q, no missing critical wall point, and no treating h' overline(p) as a homogeneous Helmholtz solution. All wall fees are finite because Γ is compact and the actual q is smooth.

Choose transverse sides outside the support of h and its derivatives; they may also be chosen outside the material. Their current is zero. On t=±T, the tensor cross term is O(T^(−2)), since ∂_t s=O(T^(−1/2)) and ∂_y s=O(T^(−3/2)). The scalar real flux is O(T^(−2)); its apparent O(T^(−1)) leading product is purely imaginary. The ∇a longitudinal component is zero. End fluxes therefore vanish over the fixed finite transverse interval. The inner fluid normal is −ν, giving

`lim_(T→∞)∫_(G,|t|<T)B_h + ∫Γ[h(n·ν)|q|²−h'Re(overline(p)q)−(1/2)h''(n·ν)]ds=0`.

The signed volume expression is the **declared strip improper integral**, equivalently the cross-section-first integral. It is not an absolutely convergent Lebesgue integral of B_h. After integrating over y, its possible 1/|t| term is multiplied by ∫h'''=0 and vanishes, leaving an O(|t|^(−2)) tail. This conditional cancellation is fully compatible with the divergent positive and negative budgets. No arbitrary-exhaustion independence is established or needed.

The complete infinite tail is therefore accounted for in two distinct ways: as a positive logarithmic contribution to the negative budget, and as an exact signed cancellation under the specified exhaustion. It is never deleted. Applied to a pair, every own G_j and own q_j still includes the corresponding hidden fluid. Subtracting fields first on common E may cancel a common tail, but it also removes common positive contributions and supplies no independent favorable comparison. The candidate explicitly allows such separately justified alternatives and renormalizations.

## 7. Findings, repairs, and the remaining target arrow

| Category | S8 | S9 |
|---|---|---|
| Integrity | Candidate and copied dependencies match the frozen manifest | Same |
| Exact hypotheses | Original unit p, own connected G, complete smooth wall, arbitrary real center | Same original physics; fixed nonzero transverse compact profile stated explicitly |
| Dependencies | Actual source/derived radiation, local real flow, constant-modulus calculation, full Green pairing | Same compact source, S8 optical identity, direct stress differentiation and uniform strip asymptotics |
| Physical source | Full q and K_o p retained, including q=0 points | Full q,p cross term and geometric scalar wall fee retained |
| Coverage | One-obstacle result for every original material; pair comparison only uses equal far field | Entire own exterior and both infinite strip tails; no hidden equality assumption |
| Actual scoped proof | No substantive error found | No substantive error found |
| Uniqueness limit | Joint diagonal matching kernel survives | Only this fixed finite-negative-budget bridge fails; other methods remain open |

No repair to either substantive theorem was identified. The optional S8 vector/operator notation clarification is harmless. Future use of S9 must preserve its improper-integral meaning, fixed-profile quantifier, and complete source fees; broadening any of these would require a new proof.

The historical transfer is accurately delimited: round29 supplies the real-flow/constant-modulus mechanism and full source bookkeeping, while the planar argument removes the 3D axial exception and recalculates the radiation factors. MAIN §§18–20a supply the stress and source-payment structure; the present logarithmic divergence and absence of a nonzero one-dimensional solenoidal transverse profile are actual dimension-dependent changes. The special historical two-wall collar hypotheses are not imported into the unrestricted planar statements.

There is no first unsupported implication inside the stated S8 or S9 proof chain. The original problem still has exactly the same first open arrow:

**The complete source condition for the preselected unit plane wave ⇒ no surviving full filled comparison cell or strict nested annulus can carry the actual second zero wall.**

This report is a scoped independent informal audit. No whole-problem verification service or formalization was used or claimed. No source was manufactured, no incident direction or amplitude was changed, and no physical counterexample was sought. Reproduction consists of the exact source and stress algebra, the stated compact-source asymptotics, and the complete ranges listed above; there are no numerical residual claims.

CHECKPOINT
