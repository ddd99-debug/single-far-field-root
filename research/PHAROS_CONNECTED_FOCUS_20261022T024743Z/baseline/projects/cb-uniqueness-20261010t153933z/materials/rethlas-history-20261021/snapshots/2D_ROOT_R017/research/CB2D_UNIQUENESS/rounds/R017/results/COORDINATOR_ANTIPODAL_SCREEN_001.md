# R017 coordinator 001 — the antipodal edge of the cheap rank screen

Date: 2026-10-21 UTC. AUTHOR_RESEARCH, not independently accepted. This is a small front-screen, not the R017 main success or a complete N2[2] theorem. No auxiliary physical incidence is solved. Original k,d, coefficient-one p, complete walls, zeros, kernels and outgoing conditions remain.

## Scope and historical overlap

The full R016 COORDINATOR_SYMMETRY_SOURCE_RANK_002.md at baseline 43412bc6f74a28d98507c17b6289978d88bbb53f was read after an indexed duplicate search. Its ordinary real incoming-rank bound is retained: odd N rotations force at least 2N real dimensions, even N give at least N by THAT argument. R016 MAIN001/MAIN003 and C001 supplied related invariant-sector and winding screens. No rebranding of those results is intended.

The additional edge considered here is a TWO-direction orbit containing antipodes. The incoming real rank is only two, but the outgoing remainder and the impossibility of a one-dimensional sinusoid vanishing on a full bounded Jordan wall exclude the residual real relation. This gives four real independent shell functions. It does not generally improve an even N orbit to 2N: real non-scattering combinations of more than two plane directions cannot be deleted.

## Claim

Suppose a hypothetical original same-data strictly nested pair is invariant under a Euclidean isometry g whose linear part carries d to -d. Then its COMPLETE real Dirichlet annular kernel has dimension at least four. In particular, no such pair belongs to N2[2].

More generally, if any common isometry moves d, a hypothetical N2[2] matching is impossible. A possible N2[2] endpoint can have only common symmetries that fix d (identity, or reflection parallel to d); this statement imposes no symmetry assumption on the general target.

## Full proof of the antipodal part

Let U be the SAME actual U_D, equal to U_Omega in the common outer exterior. Its restriction to A is a complex Dirichlet eigenfield. The composed field U(gx) is defined in the same G_D and is zero on both original walls. Multiplication by the constant unit phase induced by the translation part of g makes its incoming term p_-=exp(-ik d.x). Call the resulting field U_-; call U_+=U. These are compositions of the already known actual field, not new scattering measurements.

Both scattered parts s_+,s_- are outgoing and O(r^-1/2), with all angular tails retained. Suppose a real relation among Re U_+, Im U_+, Re U_-, Im U_- vanishes on A. Equivalently,
    Re(c_+ U_+ + c_- U_-)=0 on A
for some c_+,c_- in C. Unique continuation of this REAL Helmholtz solution makes the relation hold throughout connected G_D. At infinity its plane part tends to zero. Independence of the two exponentials exp(+-ik d.x) then gives
    c_- = -conj(c_+).
For example this follows by averaging the squared real plane sum along long lines parallel to d; the decaying scattered terms have zero limiting mean.

Thus P=c_+ p_+ -conj(c_+)p_- is purely imaginary. The actual field combination W=c_+ U_+ -conj(c_+)U_- is also purely imaginary, so S=W-P is a purely imaginary outgoing Helmholtz field. Its outgoing flux is zero because conjugate(S) partial_r S is real. The full two-dimensional outgoing Green flux and Rellich give S=0 in G_D. Hence W=P.

On the entire original wall, W=0. If c_+ is nonzero, this says
    sin(k d.x + arg(c_+))=0 for all x on Gamma_D.
The continuous function k d.x+arg(c_+) on connected Gamma_D must lie in one single element of pi Z. Consequently the whole Jordan curve lies in a straight line, impossible for a nonempty bounded open material. Therefore c_+=c_-=0. The four REAL restricted fields are linearly independent, proving dim_R K_A >=4. No source or common normal zero was divided out.

## Other common symmetries

If gd differs from both d and -d, the real incoming parts of the two composed fields have the four distinct Fourier atoms +-kd and +-k gd. A real relation is already impossible by plane-wave independence and outgoing decay; hence again dim_R K_A>=4. This uses the old incoming-rank argument, not the new antipodal step.

Every isometry preserving a bounded nonempty material has no nonzero translation component when its linear part is identity. Its relevant incident direction is determined by its orthogonal linear part, and constant translation phases are harmless. Thus any common symmetry that moves d falls into one of the two preceding cases. This also handles a half-turn about an arbitrary center and a reflection reversing d. Symmetries fixing d are NOT excluded: their invariant real sector must contain the two physical phases, exactly as in R016.

## What this does not provide

This is a cheap screen for proposed geometries, not a reason to search another symmetric family or a proof that asymmetry supplies a root. It does not exclude a higher-multiplicity pair, assert any actual q nonvanishing, solve either exterior response on a new wall, or establish full N2[2]/N2/X2/U/B. A source or winding event is still not a near-root.

The rank proof is source-specific in its ORIGINAL single-plane plus outgoing decomposition, but is only a partial geometric class exclusion. General nonsymmetric N2[2] still needs a different mechanism. Do not spend large numerical resources certifying this already screened subclass as rank2.

No mature complete-branch candidate arises. A fresh targeted challenge is needed before any acceptance of this new antipodal strengthening. The proof uses R001's complete two-dimensional outgoing flux/Rellich, with its original normalization, and elementary real-phase independence. Historical proof grades are not promoted.
