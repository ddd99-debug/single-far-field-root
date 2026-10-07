# Independent dependency and scope review: B2 global follow-through

Terminal verdict: CHECKPOINT.

RH_MODE=RETHLAS_ONLY. Nonauthor reviewer R_DEPENDENCY; requested gpt-6-astra/ultra, effective backend identity UNVERIFIED. This is a bounded independent review, not native service acceptance. No verifier, new model, child agent, memory initialization, service change, Git action, or outside-workspace read was performed. Original alternatives A/B remain UNRESOLVED.

## Reviewed object and result

The complete B2 `global_followthrough/PROOF.md`, result, failed arrows, exact-check source/output and dependency graph were read. The main distributional split, all four interface/source signs, translation and dilation bookkeeping, retained plane/scattered interference, and toroidal phase-cut calculation are valid with their stated conditional antecedent. They do not exclude B4's bounded global component. The original Section 6 had one real scope error: `Sigma` must be the entire boundary of a component whose closure lies in the physical exterior for its Sigma-only layer formula. A closed nodal surface lying in the exterior alone does not imply that condition. The COMPLETE subsequent `PROOF_REPAIRED.md` was independently read and closes this finding, as recorded in the repair addendum below.

The original proof snapshot is SHA256 `8ba205b534ba5ba1ce745ae59f4e9a112ad57adf77720d58c3013965eecd10c7`. All source identities and eleven exact binding/bound checks are recorded in `DEPENDENCY_BINDINGS.json`; all eleven passed. This audit did not replay the full N=128 historical certificate. The stored bound checks are not represented as a new infinite-system computation.

## Exact antecedent and dependencies

The input is one actual original smooth sound-soft obstacle, its connected exterior `G`, the fixed `k>0`, fixed unit direction `d`, and the actual coefficient-one total field `U=exp(ik x.d)+s`. The component `V` is a bounded connected component of the GLOBAL nonzero set in `G`, not a local vortex neighborhood. B4 supplies the zero extension in `H1_0(V)` and the exact Dirichlet energy identity. The B4 statement and proof were read again here; their supporting foundations had already been read in this reviewer's earlier complete B4 review. Neither B4 acceptance nor any model verdict is a mathematical premise.

B4's arbitrary-pair reduction includes hidden common-fluid components, rough contacts, and critical zero boundaries. The present argument starts after that reduction and does not impose smoothness or finite perimeter on `boundary(V)`. The later smooth formulas are separate special cases. No equality of fields in an inaccessible common-fluid pocket is used.

For historical comparison I read the complete stress derivations in phase051 Sections 1–3 and 7–8. The small-obstacle monotonicity construction and its appended foundations are not needed by this follow-through and were not wholesale reaudit targets. I read phase013 `SV.md` and COMPLETE `PV.md`, including all analytic sections, the complete embedded certificate and retained output; the previously truncated Section 7 and remaining code were explicitly reread. `SV.md` is byte-identical to `S2.md`, but `PV.md` is NOT byte-identical to `P2.md`. The relevant carrying proof is therefore bound to PV, not silently substituted by P2. The old physical current/phase result `S.md` and `P.md`, including the all-mode construction and Section 6, were also inspected for deduplication and the separate flow extension.

## Independent reconstruction of the rough split

With the stated stress, direct differentiation gives

`div T = Re((Delta U+k^2 U) grad conjugate(U)) = 0`.

On a physical wall the tangential derivatives vanish. For the obstacle normal `nu` pointing into `G`, this gives `T nu = nu |h|^2/2`. The characteristic function of the exterior has distributional gradient `+nu delta_Gamma`, hence `div(1_G T)=+nu|h|^2 delta_Gamma/2`.

The compact tensor `T_V=1_V T` is locally integrable. Its divergence is defined by `-integral_V T:grad X`; no derivative of the characteristic function has to be a measure, and no product of an H^-1 source with an L2 gradient is formed. Its support lies in `boundary(V)`. Subtraction gives exactly

`div(T_D-T_V) = nu|h|^2 delta_Gamma/2 - sigma_V`.

On a genuinely smooth boundary patch with outward normal `n`, `grad(1_V)=-n delta`, so the interior stress source is `-n|q|^2 delta/2`. A flat-wall test confirms both signs: on `V={x<0}`, `U=q x` gives `Delta(U1_V)=-q delta` and `div(T1_V)=-q^2 delta/2`; on the exterior `G={x>0}`, `U=h x` gives the two positive physical-wall sources. Thus `LU_D=+h delta_Gamma`, `Lf=-q delta_boundaryV` on a smooth interface, and the remainder has the opposite interface source. If a patch of the component boundary is physical, `n=-nu` and `q=-h`; the distributional subtraction cancels exactly where it should, with no duplicate source.

For a test field constant near the compact support, the gradient vanishes, so the total vector pairing of `sigma_V` is zero. For the dilation field, `trace T=-|grad U|^2/2+3k^2|U|^2/2`; B4's exact energy identity yields `<sigma_V,x>=-k^2 integral_V|U|^2`. The exterior remainder retains the opposite mass term. Both statements remain valid on the rough component. They give no sign contradiction.

## Infinity and normal orientations

In the smooth separated illustration, the inner normals of the exterior remainder are `-nu` on the obstacle and `-n` on the component. These give exactly the two negative boundary terms in (8). Adding the complete interior identity (9) cancels the nodal-interface term; it does not cancel or delete the physical obstacle wall.

For independent checking of the leading cross stress, put `v=omega.d`. Its contraction with the sphere normal is

`k^2[(d+v omega)-(v-1)omega] Re(p conjugate(s))`

`= k^2(d+omega) Re(p conjugate(s))`.

The latitude endpoint formula applied to `(d+omega) conjugate(F)` has zero backward endpoint and forward endpoint `2d conjugate(F(d))`. Its real part is `-4pi k d Im F(d)`. The scalar current cross term similarly is `-4pi Im F(d)`. Thus the optical cancellation and the momentum expression `k^2 integral(omega-d)|F|^2` have the correct constants and signs for the coefficient-one incident plane. The pure scattered positive flux is not the total-field flux. Uniformly smooth angular next terms justify the vanishing remainder; these are available from the usual smooth compact-obstacle outgoing expansion carried in the earlier packet.

The plane stress is `k^2 d tensor d`, so both its finite-radius dilation boundary flux and bulk trace are `(4pi/3)k^2 R^3`. No outgoing-only zero limit is available for the total field. The strictly positive forward drag, for a nonempty actual obstacle with nonzero far field, belongs to its actual normal source; the nodal eigenfunction density is not a second isolated plane-wave scattering response.

## Toroidal hostile test

For a smooth meridional disk bounded away from the axis, the weighted first Dirichlet eigenfunction is positive in the interior. The variational form has smooth positive weight and bounded potential; the compact embedding, Euler equation and positivity argument apply. Scaling lengths by `sqrt(lambda)/k` changes the eigenvalue to `k^2`. For integer nonzero `m`, `u=f exp(i m phi)` is single-valued and zero-free inside the solid torus, and has the entire zero Dirichlet boundary.

The phase energy is exactly `2pi m^2 integral_Q f^2/rho`. On the cut `0<phi<2pi`, the two outward normals have opposite signs, the area element is `d rho dz`, and the current in the positive angular direction is `m f^2/rho`. The summed boundary contribution is therefore `(2pi m)(m integral_Q f^2/rho)`, with the same positive sign for negative as for positive m. This equals the energy. The arctangent version also has a nonzero cut jump: `atan(2pi m)-atan(0)` multiplied by the signed current. A bounded branch is not a continuous global test across that cut.

For the rotational vector field, symmetry of T and antisymmetry of its derivative give zero contraction identically, not just at a sampled tensor. The toroidal wall normal has no angular component, so the boundary torque vanishes as well. Positive phase energy therefore does not force positive net torque of this type. This example is an auxiliary exact eigenfield, not an actual plane-wave obstacle configuration or a globally separated physical component.

## Actual vortex reference and contribution boundary

The phase013 theorem concerns ONE obstacle consisting of the two balls of radius `5/k` centered at `+/-8d/k`, one incident plane of coefficient one, and both complete zero walls. Its complete infinite inverses and full complements are part of PV, rather than inferred from finite root fitting. The meridian zero is unique and has positive real Jacobian throughout the certified square. The supplied code binds exactly to the embedded PV code, and its retained output binds exactly to PV's embedded output. Exact Fraction checks give normalized derivative variation `211205847/1250000000 < 0.17`, a positive determinant lower bound, and boundary error below the square radius. I did not turn the old response's `correct` verdict into a premise.

At a zero, writing `U=a+i b` independently gives

`partial_rho J_z = a_rho b_z - b_rho a_z = det D_(rho,z)(a,b)`.

The terms multiplying a or b vanish. The certified positive determinant therefore gives opposite local current signs on the two radial sides; scaling back to x multiplies by positive powers of k. This is a valid corollary of the old actual-field theorem, but the existence of physical backflow itself is already old: phase013 S/P proved it by the boundary-normal-phase construction. The vortex circle is locally rank two and cannot be promoted to a whole zero wall, bounded global nonzero component, or same-data obstacle pair.

New contribution relative to the precise historical texts inspected: localization of the stress and linear sources directly on B4's arbitrary rough GLOBAL component, explicit retained-cut/zero-torque accounting, and the local derivative corollary from the old vortex certificate. The optical theorem, smooth stress identities, original physical backflow, and phase-period obstruction are inherited material. No worldwide novelty claim has been reviewed.

## One clarification and the first open arrow

Section 6 writes the single-layer formula `U1_V = integral_Sigma Phi_k q` for a “smooth closed nodal interface Sigma wholly in G.” The formula is valid for the separated case `Sigma=boundary(V)` and `closure(V) subset G`. Those conditions should be explicit. If Sigma is only an exterior closed nodal surface surrounding the old obstacle, V can also have physical-wall boundary. In that situation the physical-wall source cannot be omitted from `Lf`, and a layer over Sigma alone is not the complete zero extension. This is a limitation of that sentence, not an error in (3)–(7), whose distributions retain every boundary part. The issue and exact repair were sent to root.

Even under the separated hypothesis the compact interior field makes its complete normal layer nonradiating; this is a compatibility condition, not a contradiction. Turning a realized component into another admissible obstacle additionally requires the full matched Cauchy data and original geometric/admissibility conditions. A rough component alone is not a counterpair.

Exactly one first open arrow remains: exclude, or physically realize with a second admissible wall, a bounded GLOBAL nonzero component of an actual coefficient-one-plane sound-soft field. These tested current/stress/phase arguments do not close that arrow and do not prove that all future global multipliers fail.

## Reproduction and protocol scope

Run `audit_bindings.py` from the generation workspace with the already installed Python. It reads fixed local files, checks source/statement bindings and exact stored bounds, and writes only this review's `DEPENDENCY_BINDINGS.json`. It does not run the author check in place, rewrite old certificate data, or invoke a verifier. The full historical N=128 certificate remains reproducible from its own bound source, but was not rerun for this bounded dependency review.

Current native req1 accounting is supplied by root as 1 submitted / 1 completed / 0 pending. Neither this follow-through nor the separate flow extension is included in that service acceptance. Review correctness and native service acceptance are distinct.

## Repair addendum: complete repaired object independently checked

The complete `PROOF_REPAIRED.md`, `RESULT_REPAIRED.md`, `REPAIR.md` and `REPAIR_BINDINGS.json` were read. The repaired proof has SHA256 `9336726cc041527022374cbbcbfdb4d3cab3cb78a596d5362bc2a52d7994fee7`. Its Section 6.1 explicitly requires Sigma to be the ENTIRE smooth boundary and closure(V) to be compactly contained in G. Section 6.2 treats an entire smooth boundary split into nodal Sigma and physical Gamma_V. With `n_V=-nu_D`, its formulas are correctly

`f=S_Sigma q-S_GammaV h`, and `Lf=-q delta_Sigma+h delta_GammaV`.

Applying `L Phi=-delta` independently confirms both signs. The far-field cancellation concerns that entire signed combination, not each summand. Section 6.3 confines the rough and partial-contact cases to the full compact distribution `zeta_V`. The original rough split is unaffected. The initial Section 6 finding is CLOSED for this repaired submission; it remains recorded against the original version. The bound original and repaired bytes match the author's repair-binding hashes.

The complete final proof also contains the extra toroidal test with the globally defined vector `grad(theta)=m e_phi/rho`. Independently, its derivative in the orthonormal cylindrical frame has only the two equal rho/phi entries `-m/rho^2`. The stress's rho/phi and z/phi entries vanish because amplitude derivatives and angular phase derivatives differ by a factor i. Their contraction and the wall work are zero. Thus using a global phase-gradient vector instead of the multivalued scalar does not rescue this particular positive-multiplier claim. This extension remains an auxiliary toroidal eigenfield test, not a physical component.

No remaining mathematical gap was found in the repaired scoped B2 claims. The original first open arrow and CHECKPOINT status are unchanged. The independently reviewed author-originated complete-flow extension is reported separately in `COMPLETE_FLOW_REPORT.md`, with its own exact source identity and scope.
