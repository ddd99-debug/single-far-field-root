# Independent physical check of the finite-basis inference

Role: GEOMETRY, nonauthor check of PHYSICS's supplied countertest. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE / NEW_CONTEXT. No children, verifier, control edits, or original-theorem promotion. This check does not review GEOMETRY's own G3/G4 claims.

## Exact inputs and statement under review

SHA256 of the B1 files actually read:

| File under phase_081/tasks/B1 | SHA256 |
|---|---|
| FIXED_GEOMETRY_RETURN.md | ec8884d58d8e78ab9bb92642e3e8ccad14dc4a24174e0fa664c27821dac5d12b |
| PHASE_SENSITIVE_RETURN.md | 1afba1efad081c7fb75b1087d55f9710c9326c86d3c357f3c16db151f71421fc |
| PROOF.md | 8d65532072a85b45b1fae943b037c5001abc4c99752af9c4cd932225ffd984e2 |

The first file's section 4 says: "Equality of this finite basis of quadratic values implies equality of the entire hierarchy, because every other form is its real linear combination." The preceding target is allowed to come from an unknown different obstacle. The inference to equality with that external target is false. The following independently reconstructed actual-obstacle test supports PHYSICS's objection.

## Physical normalization and complete countertest

Fix k>0, d in S^2 and D=B_R(0), R>0. Use exactly p(x)=exp(ik d·x), U=p+s, and B1's convention s(rθ)=exp(ikr)f(θ)/r+O(r^-2). There is no extra 4π multiplying f. With material-to-fluid normal, complete-wall Green flux is

 B_Γ(a,b)=(1/(2i))∫_Γ[conj(a)∂νb-b∂νconj(a)]
          =k∫_(S^2)conj(a∞)b∞.

These factors follow by expanding both outgoing fields on an enclosing sphere; the inner boundary's outward normal is -ν. The physical optical theorem is Im f(d)=k∫|f|²/(4π)>0. Nonzero f follows independently from outgoing uniqueness: f=0 would give s=0, contradicting s=-p on the nonempty complete wall. Far fields here are analytic by their compact smooth boundary-source representation.

The fixed-geometry one-component return w_λ has trace λp. Consequently w_λ=-λs and A_λ=-λf. Every real or imaginary hierarchy entry restricted to this return space is a real scalar times |λ|². Choose a unit e perpendicular to d, T_e=e·∇, and the single actual intensity entry

 C=H_f(T_e,T_e)=k^3∫(e·θ)^2|f(θ)|²dθ>0.

Its restriction C|λ|² is a basis for the real span of ALL restricted Hermitian forms, whose dimension is exactly one. Positivity uses the nonzero analytic far field and the fact that the zero set of e·θ has empty interior. This explicitly avoids choosing a polynomial symbol that vanishes identically on the characteristic sphere.

Now take the actual external target D_t=D+td, with t≠0. Both balls are bounded smooth one-sided obstacles with connected exteriors. The exact physical solution

 U_t(x)=exp(ikt)U(x-td)

has incident term exactly p with coefficient one and complete Dirichlet trace zero. Its outgoing expansion gives

 f_t(θ)=exp[ikt(1-θ·d)]f(θ).

Thus every constant-coefficient intensity Gram value is unchanged, f_t(d)=f(d), and λ=-1 satisfies both the chosen finite basis equation and the full complex forward equation. Since f(d)≠0, the latter equation already fixes λ=-1 in this one-component example.

Nevertheless an actual omitted hierarchy entry differs. Put a=d×e, b=d, m_b=b·(θ-d), and R_a^S=(a×θ)·∇_S. The legal plane-annihilating composition is R_a T_b. Its far field is ik R_a^S(m_b f), whereas T_eU has far field ik(e·θ)f. Therefore

 K_f=k^3∫(e·θ)conj(f)R_a^S[(d·θ-1)f]dθ.

For φ=kt(1-θ·d), the vector identity ((d×e)×θ)·d=-e·θ gives R_a^Sφ=kt(e·θ). Substitution, with all outgoing flux factors retained, yields

 K_(f_t)-K_f=-i k^4 t I,
 I=∫(e·θ)^2(1-d·θ)|f(θ)|²dθ>0.

The weight is nonnegative and positive off a great circle (the forward point already lies on that circle); f is nonzero on an open patch. Hence the imaginary Hermitian part of this hierarchy entry changes for every t≠0. The sign, power k^4, and absence of any further 4π factor agree with B1's specified convention. Rotation is about the same fixed origin on both problems; these are differential observables of each original solution, not new illuminations.

## First false line and precise repair

On the candidate space, Im K_(A_λ)=(Im K_f/C) H_(A_λ). On the translated target, this relation fails by -k^4 t I. Linear dependence of restricted quadratic forms does not force an external target's right-hand sides to obey that dependence. That is the first false implication in the quoted finite-basis paragraph.

The countertest is an actual admissible pair with different full complex far fields, not an original same-data pair. Indeed f_t cannot lie in span_C{f}: otherwise its phase ratio would be constant on a nonempty open patch, whereas exp[ikt(1-θ·d)] is nonconstant there for t≠0.

Three conclusions must be separated:

1. If the target lies in the same fixed response span, equality of a basis of restricted forms DOES imply equality of the full target hierarchy. The nonzero forward value then fixes the remaining phase.
2. Even for an arbitrary external target, the finite basis plus nonzero forward value gives AT MOST ONE fitting candidate λ: two candidates with the same selected values have identical complete hierarchies to each other, and the full reconstruction plus the common nonzero forward anchor makes them equal. This pairwise uniqueness statement survives.
3. A finite fit to an arbitrary external target does NOT certify a full-hierarchy fit, existence of an exact response to that target on D, or full far-field equality. The explicit λ=-1 above disproves that assertion. The full infinite hierarchy reconstruction and the fixed-geometry at-most-one theorem are unaffected.

## Dependencies, reproduction, and remaining boundary

The check uses the complete outgoing Green flux, ordinary smooth exterior Dirichlet scattering, outgoing uniqueness, and compact boundary-source analyticity as spelled out in the read B1 packet. Translation, all powers/signs, positivity, and the finite-dimensional restriction argument were recomputed here. No numerical solver, partial-wave truncation, or verifier verdict is used. Reproduce by expanding U_t, then differentiating exp(iφ) inside the displayed K integral.

Actual native search for the translation law returned arXiv:1907.05249 Theorem 4.1 (two-dimensional acoustic-elastic setting) and arXiv:1610.05879 Theorem 2.2 (two-dimensional two-incidence setting). Neither is imported as a theorem for this three-dimensional sound-soft problem; the law above is proved directly. The raw search result is persisted in native memory with this check.

Original target remains UNRESOLVED. First original open arrow remains equality of the full original far field ⇒ equality of arbitrary admissible obstacle geometry. This bounded review closes the requested physical normalization/scope check only.

Terminal verdict: CHECKPOINT
