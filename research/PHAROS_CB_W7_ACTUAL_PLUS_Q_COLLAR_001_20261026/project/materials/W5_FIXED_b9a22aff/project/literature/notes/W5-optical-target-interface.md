# W5: target-dependent shape correction and optical compatibility

2026-10-24 · inherited-method synthesis and literature transfer advice · no fact/review.

## Exact inherited interfaces inspected

W3 author001 PROOF §2 and §3, as locally bound under W4 materials, gives the full-FF4 optical projection and the real physical-mean-zero pair operator. W4 `results/max2/DIRECTIONAL_CURVATURE.md` §§1–4 is **AUTHOR/UNVERIFIED**, at old `D_W2`; it organizes finite projected defects and optical completion but does not prove an ordinary-only accurate target control. W4 acceptance does not cover that draft.

At an actual current material `E`, with its own total-field conormal `q`,

`ell_E(Z)=Im F_Z(d)-2 gamma Re integral F_Z conjugate(F_E)`,

`gamma=k/(16 pi^2)` and the project's FF4 convention. Here `F_E` denotes the scattered far field of the unit incident plane. The inherited identities are

`ell_E(Obs E_E^+ f)=Im integral f conjugate(q) dS`,

`ell_E(Obs(U_B-U_E))=gamma ||F_(U_B-U_E)||L2^2`.

Hence ordinary real `q phi` and the phase datum `i r/(4 conjugate(q))` have zero optical functional when `integral r dS=0`. Actual small shape directions are optical tangent, while an actual finite field difference has the quadratic optical defect. Optical compatibility is necessary here, not an assertion that every compatible target has a cheap ordinary realization.

## Transfer to an actual target

For a desired remaining residual `T`, W3 uses `Z=R-T`, the fixed outer response `W=Obs E_B^+(i q_B)`, and

`Zc=Z-[ell_E(Z)/ell_E(W)] W`.

The denominator is controlled by `ell_E(W)>=m_B-2 gamma C_W ||R||X`. This must hold at the actual intermediate state. The correction uses the outer response as an observation vector; it does not move `B` or alter illumination. The actual correction is still made by an inner real control.

For the balanced pair, W3's full incoming dual gives

`xi K(phi,r)=integral phi Re(q conjugate(a_xi)) +(1/4) integral r Im(a_xi/q)`.

Thus target-adjoint correlation can be retained before separate norm bounds. The auxiliary adjoint problem is a proof device, not a new physical illuminating wave. The incoming56 inverse, complete collar, nonzero supports, physical density, `q^-1`, corridors and smoothing constants must be rebuilt or bound at `E`. A far-field-only adjoint from another paper cannot replace the dual for the annulus-plus-far-field `H2` space.

The external [Ivanyshyn–Kress–Serranho theorem](https://doi.org/10.1007/s10444-009-9135-6) (2010, Theorem 3.3) helps retain this correlation by eliminating a density variation jointly with the shape variation. It assumes an exact forward density and excludes interior Dirichlet eigenvalues in its single-layer formulation. Its Corollary 3.4 additionally excludes Neumann eigenvalues. The proof substitution and Remark 3.5 show why an independently updated density must be replaced by the new physical forward density. Transfer the elimination algebra to the existing complete weak solver or a justified combined-field formulation; do not import those spectral exclusions.

## The finite-realization price remains separate

At a newly certified local base, set `A_b=A_0+Delta_b`, `u_0=A_0^-1 f`, `u_1=-A_0^-1 DA(0)[b]u_0`. The old unverified draft proposes combining

`d_b=(Delta_b-DA(0)[b])u_0+Delta_b u_1`

before applying the full inverse. Its error expression is `-C A_b^-1 d_b`. A finite relative-resolvent series must retain its tail and recoupling; a small projected first term does not bound the entire error. The optical completion then uses a continuous legal path and a bound on the projected error on every prefix, not only at the endpoint.

The concrete ordinary test in that draft is `B_dir(1,phi)<=e/160` plus full path safety. For W5 both `e` and every operator in that test must refer to the actual base. Conversion to the required global `e_in/2` endpoint cannot be omitted. For nonzero phase, the complete mixed implementation terms and any integer window remain. Splitting a step does not automatically reduce cumulative ordinary drift.

## A topology-of-observation caution

An `L2(S2)` dense-range statement cannot be promoted to density in the project's `H2(S2)` observation. Evaluation at `d` is bounded on `H2(S2)` and not on `L2(S2)`. Thus the optical functional can impose a closed real constraint in the former setting without contradicting an `L2` density statement in the latter. Real/complex control spaces and the mean constraint must also be matched.

**Unpaid:** an actual target-accurate real control with useful directional gain, a safe complete realization within its forward prices, and a finite endpoint/termination argument. Positive derivative gain or numerical Newton performance alone pays none of those combined requirements. No computation was performed; no new optical theorem was claimed.
