# C087 B1 focused packet

Terminal verdict: CHECKPOINT

Original whole problem: UNRESOLVED. Status: AUTHOR_RESEARCH; no child verifier or formalization call.

Read FIXED_GEOMETRY_RETURN_V2.md first. It is the current addendum and uses the complete B2 STATEMENT_V2/PROOF_V2. It gives the exact lowest nonaxial mixed wall flux on every unequal component-level return:

K_D(e;a,b;λ)=λ* M_D(e;a,b)λ
 =k³∫m_e conjugate(A_λ)R_a^S(m_b A_λ),

with both full wall Cauchy traces, curvature, incident-plane normalization and all source terms retained. The homogeneous Cauchy residual vanishes on every kernel member; fitting this quadratic value to the measured value is a distinct, nonautomatic condition.

The complete phase-sensitive hierarchy determines an analytic far field up to one constant phase. Its already measured nonzero complex forward value fixes that phase. On a FIXED geometry, outgoing uniqueness then determines at most one component-level vector λ; for that geometry's actual original response it is exactly (-1,...,-1). The proof includes explicit Green signs, analytic far fields, outgoing uniqueness and complete moment reconstruction.

The finite-dimensional consequence is restricted to comparison of TWO responses in the SAME fixed response span. The prior arbitrary-target inference was false: a translated actual ball matches a chosen intensity basis and the forward value yet changes the nonaxial mixed flux. The lead and PHYSICS identified this gap independently. Both earlier addenda are preserved; only FIXED_GEOMETRY_RETURN_V2.md carries the repaired claim. No finite collection is substituted for the original unknown-geometry full data.

PHASE_SENSITIVE_RETURN.md proves the full original-wall traces for R_aT_bU, where T_b first annihilates the plane and a may be nonaxial. It provides the exact actual-geometry test

K_D+td(e;d×e,d)-K_D(e;d×e,d)
 =-i k⁴t∫(e·θ)²(1-d·θ)|f|² ≠ 0

for every nonempty actual obstacle, unit e perpendicular to d and t nonzero. The constant-coefficient-only hierarchy contains exactly intensity information; adding a nonaxial postrotation recovers angular phase. The optical theorem alone leaves two algebraic constant-phase choices in general; the measured complex forward datum removes that ambiguity. No second physical realization of the algebraic alternative is asserted.

Across different geometries the exact lowest residual factors entirely through δf=f1-f2:

K1-K2=k³∫m_e[conjugate(δf)R_a(m_bf1)+conjugate(f2)R_a(m_bδf)].

It therefore vanishes automatically for an original same-full-data pair. Its signed wall source remains q1δΓ1-q2δΓ2. The zero-extension of R_aT_bU includes the explicit layer (X·ν)(b·ν)qδΓ. Retaining it supplies no new source-support coercivity. Individual injectivity of L_D:λ↦A_λ is not joint injectivity of D↦L_D(-1,...,-1).

First open arrow: prove injectivity of the joint physical map D↦L_D(-1,...,-1) by a new geometric or source-support comparison retaining both true hidden-fluid fields and every wall load.

PROOF.md preserves the independent initial pressure/covariance derivation, complete all-mode outer forcing (∂r-Λ_out)p, and an exact two-phase auxiliary two-ball hostile test. exact_flux_test.py verifies its complete Laurent-polynomial flux for every positive radius using exact rational arithmetic. The completed small-ball sign test is nonselected after deduplication. No scoped result promotes the original claim.

Reproducibility, exact dependencies, exposure history and actual search outputs are included. CHECKSUMS.sha256 binds the frozen lane files. No new incidence, verifier pass, physical continuation through a second solid, or finite-mode equality is assumed.
