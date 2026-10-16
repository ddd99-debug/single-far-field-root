# C143 root research: full source sign flip, interior resonance, and an unpaid spectral step

AUTHOR_RESEARCH / exploration. This note does not extend packet004 acceptance or T_Q1. Same activation and clock. No auxiliary incident wave is used to claim the fixed-plane theorem.

Let Gamma be a fixed admissible wall and let gamma be the ACTUAL material-to-fluid normal derivative for p=exp(i kappa delta.x). Write S+ and S- for the outgoing and incoming single layers with kernels exp(+-i kappa R)/(4pi R) on the ORIGINAL real source wall. In the physical exterior u=p-S+gamma. The identity S+gamma=p in the material interior is a source representation identity, not analytic continuation of the exterior total field.

A simultaneous odd square-root flip changes Phi+ to -Phi-, so the corresponding returned integral branch is u_flip=p+S-gamma. If its WHOLE Gamma trace is zero, then the entire Helmholtz function
 E_delta=2p-(S+-S-)gamma
has zero Gamma trace. E_delta is NOT identically zero: (S+-S-)gamma is the Herglotz integral of the smooth actual far field and is O(1/r) along real infinity, whereas |p|=1. Thus E_delta restricted to the material is a nonzero Dirichlet eigenfunction. This immediately implies kappa^2 is an interior Dirichlet eigenvalue, but DOES NOT exclude the resonant case.

Do not infer the incoming normal derivative equals -gamma from equality of the single layers outside. At interior resonance single-layer densities have a silent kernel. This is exactly a place where dropping all interior resonance would fake a contradiction.

For a FIXED material with eigenvalue multiplicity m, there can be at most m distinct incident directions delta for which this specified full-wall odd-return condition holds. Indeed E_delta_j are entire. A vanishing finite linear combination inside extends to all real space and would make sum c_j exp(i kappa delta_j.x)=O(1/|x|). Its mean square on a radius-R ball tends to sum |c_j|^2 (distinct frequencies have vanishing normalized cross averages), hence all coefficients vanish. The interior eigenfunctions are linearly independent. This is only a finite-dimensional consequence, NOT an all-incidence exclusion and NOT an actual target-loop realization.

For the fixed octahedral quartic K, actual scattering covariance sends this specific condition at delta to its finite O_h orbit. Hence it would force interior multiplicity at least the orbit size, which is 6 for an axial direction, 8 for a body diagonal, and 48 for a generic direction. No uniform multiplicity bound below those numbers has been proved at arbitrary kappa. Finite symmetry representations do not exclude accidental eigenvalue coincidences. Therefore this line has a concrete resonant gap, not a completed contradiction.

A tentative route via a negative real part of the exterior DtN was screened against primary literature. Lakshtanov, arXiv:0810.3268v3, Theorem1, gives the imaginary-part outgoing flux and a lower-half-plane spectral exclusion; it does NOT supply the needed negative real-part coercivity. Its theorem/proof were read at https://arxiv.org/html/0810.3268 (section1). Spence's https://people.bath.ac.uk/eas25/sima_final.pdf gives norm estimates, not an imported real-part sign. No theorem from either paper is a carrying premise here. Standard positive imaginary flux must not be used as negative real-part energy.

No new source-cycle identification, physical far-branch match, excluded competitor class, or T_Q1 proof is claimed. This is a diagnostic for the exact all-source odd branch, not a license to replace arbitrary transported periods by one scalar copy of the full source.

