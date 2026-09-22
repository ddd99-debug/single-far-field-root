# C078 / phase072: complete non-C3 forcing, failed transfer and exact representation repair

The original full-class problem remains **UNRESOLVED**. This is a **CHECKPOINT** with scoped verified mechanism countertests and a representation repair. **No new original physical gap is closed; no same-data pair or new exclusion of the image pair is proved.**

## Complete actual geometry

For a>0, R>3a, h=a/2, b>R+2a, c_z!=0, L>0, take the complete solid tori
K_±={(sqrt(x_1^2+x_2^2)-R)^2+(z∓h)^2<a^2},
and invert about c=(b,0,c_z): I(x)=c+L^2(x-c)/|x-c|^2, D_±=I(K_±).
All four have smooth analytic boundaries and connected exteriors; each pair has connected common exterior and two exposed contact circles of normal angle pi/3. No nonidentity rotation about either image contact-circle axis preserves both image walls. This is an entire genuinely non-C3 geometry, not just a fifth-order perturbation or another finite rotation group. It is not asserted to be a common zero-wall pair.

## Exact full response and genuine global input

[Exact A-D statement](phase072/SUBMITTED_STATEMENT.md) and [complete proof](phase072/SUBMITTED_PROOF.md).

For each ACTUAL image-obstacle unit-plane response, V_j=(L/r)U_(D_j) composed with I satisfies (Delta+k^2 L^4/r^4)V_j=0 on its whole old exterior minus c and vanishes on its whole old wall. The proof keeps all volume, normal, area and nonzero-trace terms. The complete angular system has convolution by every strictly positive Fourier coefficient of L^4/r^4. There is no homogeneous projected equation inherited from phase071.

The original global input becomes the exact asymptotic data
V_j(c+r omega)=(L/r)exp(ik c dot d+ikL^2 omega dot d/r)
+L^-1 exp(ikL^2/r+ik c dot omega)f_(D_j)(omega)+O(r).
The coefficient-one incident field and every direction of the actual full far field are retained. The proof also retains the full inhomogeneous outer-sphere DtN relation. No new physical source or independently chosen forcing is introduced.

All three pulled-back C3 characters are nonzero on every open part of their actual common evaluation domain. On actual fluid circles of radius b passing at height c_z+delta, the TOTAL pullback has delta ||T_delta||_2^2 -> L^2/(2b), whereas a cutoff to |m|<=N captures at most C(2N+1)[1+log(b/delta)]^2. This is a full actual-field countertest to finite-character/finite-band closure, not a two-wall matching theorem. Its common incoming term cancels in the difference of the responses.

## Transfer attempt, actual repair and countertest

The naive transferred old field Z_j=(L/r)U_(K_j) composed with I has a nonzero full constant-k residual k^2(1-L^4/r^4)Z_j. No homogeneous Helmholtz addition removes that residual. The actual correction E_j=U_(D_j)-Z_j has
epsilon^3 integral_(epsilon<r<r_0)|grad E_j|^2 -> 4pi k^2 L^6/3.
The TWO-response calculation instead gives
epsilon integral|grad(E_+-E_-)|^2 -> k^2 L^2 ||f_(K_+)-f_(K_-)||_L2(S^2)^2.
Thus individual divergence does not exclude equality of the new far fields. The complete finite-cutoff outgoing repair, with all induced source terms and every physical wall, is carried in the proof; its cost applies only to this specified singular trial.

The attempted blanket obstruction was then challenged and repaired. [Exact E statement](phase072/SUBMITTED_STATEMENT_REQ2.md), [complete E proof with all A-D dependencies](phase072/SUBMITTED_PROOF_REQ2.md): subtracting the known plane exactly gives g_delta->g_0 in L2 with O(delta^(1/4)), and Fourier projections approximate this family uniformly. Factoring the outgoing phase gives a real-analytic directional field F with
r^2 F_rr+(2r-2ikL^2)F_r+Delta_(S^2)F=0,
F(0,omega)=exp(ik c dot omega)f_D(omega).
This is a direction-resolved outgoing representation, not a Cartesian continuation through c, free outgoing data, or a physical second-wall correction. It shows why the first total-field tail/cost cannot support a universal impossibility claim.

The author-only [return to real control](phase072/REAL_CONTROL_RETURN_TEST.md) retains the actual real normal velocity times the actual complex normal derivative and all target transport/weight terms. Regularization supplies no additional independent complex controls. This follow-through has no inherited fresh verdict.

That target-trace formula presupposes actual fluid evaluation. For the present intersecting pair it cannot be applied to the entire other wall, parts of which lie in the first solid. No field extension through those parts is licensed. The full far-field difference of the two separate physical problems is the valid complete comparison residual used in the next decision below. The displayed transformed asymptotic is likewise a consequence of the actual full field, not by itself a sufficiency theorem for arbitrary candidates.

## Evidence and contribution boundary

Both actual independent calls returned correct with no critical errors or gaps: [A-D return](phase072/resp1_structured.json), [E return](phase072/resp2_structured.json). The exact inputs were frozen before their observed returns; exposed wrapper/text/structured objects and original native start events are bound in root_checks. No returned proof echo, raw HTTP receipt or private verifier transcript is claimed.

Grade: **scoped RETHLAS_VERIFIED for exact A-D and separate E1-E2 only**, without canonical promotion. Classical transformations, outgoing expansions and Fourier tools are not novelty claims. Prior phase014 is provenance, and phase069 stopped an initial duplicate. C033, circular resonance, sparse propagation and F040 are not carrying premises of this new proof. [Dependency/coverage table](phase072/DEPENDENCY_COVERAGE_TABLE.md) and [root scope assessment](ROOT_SCOPE_ASSESSMENT.md) distinguish all roles. Lean NOT_RUN; formalization NOT_COVERED. Configured mathematical roles remain Astra Ultra; hidden backend identity UNVERIFIED.

Compared with phase071, complete nonsymmetric geometry and actual global forced-character activity replace finite-order auxiliary forcing. What has NOT changed is the lack of a common physical response, an estimate contracting its full actual residual, a legal controlled near-root or endpoint. No-contact, strictly nested, inaccessible-contact and general comparison geometries remain unclassified.

## First open arrow and one decision

The first open physical arrow is a bounded-cost REAL geometric correction of the two actual full responses that equates their entire outgoing data while preserving all walls and a finite admissible distinct endpoint. The representation repair does not establish this arrow.

**One recommended next decision:** stop treating inversion or angular regularization itself as a matching generator. Test the actual full difference f_(D_+)-f_(D_-) in its own negative-residual direction under legal real normal deformations, including the nonlinear remainder and geometric cost; retain this family only if it supplies controlled correction or a data-specific obstruction. No next phase is automatically dispatched.
