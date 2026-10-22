# R2A17 self-audit and exact status

AUTHOR_UNVERIFIED. This is the author's audit of the whole S/P object,
not independent verification, native acceptance, or a substitute for
the sole gate. TASK.md says no fact_submit; none was called.

## The assignment's substantive checks

1. **Independent domains first.** S.md fixes one actual finite legal
   body, analytic reference chart/collar, its actual q-image and
   annuli, a separate width ρ and norm bound M for the actual-area
   mean-zero profile space, and the entire complex observer/FF4
   compacts. The profile ball is not an output image. This is the
   fixed-body option in TASK; it is not a theorem on the independently
   specified moving-base ball of R2A16.

2. **Actual PDE, not a smooth-kernel inference.** P.2 gives a complete
   local zero-Dirichlet factorial recurrence, including the finite
   weak H² entrance, nonzero starting norm, every lower-order
   coefficient and every normal derivative. P.3 pays the full
   original-plane norm with K_*, and separated Green/FF4 loads with
   K_* or C_E. Analyticity is local to the actual analytic patch;
   distant C∞ geometry is retained in the full solver.

3. **Nonhomogeneous DtN.** P.3 subtracts a local constant-normal
   trace lift, pays both of its tangential derivatives, includes its
   full global H^{1/2} trace norm, and writes the complete conormal
   formula before noting the simplification in an orthogonal collar.
   P.5 applies that estimate at s_+ with an explicitly exponentially
   growing input norm. The output width is independent of amplitude,
   so it is independent of N. There is no hidden high-norm cost.

4. **Real coordinates, area and division.** P.3 proves the real q
   inverse by a normalized derivative majorant, retains the actual
   inverse-Jacobian and image margins, computes the induced area
   density and reciprocal via the real calculus, and uses a cutoff
   supported away from zeros for 1/q. Here q analyticity was itself
   proved from the PDE at order 1. No source holomorphic continuation
   is asserted for a Gevrey-s function with s>1.

5. **Arbitrary profiles and full finite mixing.** P.4 gives the
   compact annular divergence lift with actual μR, including the
   periodic antiderivative and its exact zero-mean condition. It
   constructs Gevrey cutoffs and a finite positive tensor basis.
   λ=1+2M/δ_0 pays the profile amplitude; normalized envelopes have
   a common Gevrey-s pair. Successive fixed phase scalings pay all
   sum/difference noncriticality conditions. No carrier count grows
   with N, and no positive root is taken at a vanishing support edge.

6. **Whole quadratic and cubic response.** Native91c's repaired
   §6a–§7 calculation was read and reused at its exact fixed-body
   scope. Its explicit C8 dependence makes (6.2) uniform over the
   normalized Gevrey profile ball. The full g_N is formed before
   applying the exact second-jet identity. Both Hessian cross terms
   and the complete cubic actual-forward remainder appear in (6.4).
   The original wrong-P5 version is not used.

7. **Prescribed ε.** N=ceil((A log(1/ε))^s), t=sqrt(εN), and
   t²/ε=N hold for every positive sufficiently small ε. The first
   variation uses an upper stretched-exponential bound only. There
   is no assumption on m_N's lower decay or monotonicity. Equations
   (7.3) and (7.5) give a finite threshold simultaneously paying
   accuracy, actual Taylor validity, geometry, and the entire norm.
   The integer switches do not give positive-ε continuity; the
   theorem does not claim it.

8. **Full Gevrey norm and explicit rate.** P.5 records each width
   reduction, including composition, nonhomogeneous forcing, local
   PDE, reciprocal/cutoff and products. The fixed ρ_+ in (5.11)
   is strictly positive. The proof gives C_G λ ε^α for any α<1/2,
   not just convergence of every finite C^j seminorm. Finite
   Sobolev/C^j bounds in P.6 are used only for the forward Taylor
   estimate, not to prove the Gevrey bound.

9. **Legality and physical zero.** P.8 pays the complete ambient
   isotopy, unchanged observer and positive gap, and uses native9c
   C6→C1 actual-conormal continuity with a quantitative q-disk
   degree/derivative margin. Geometry is fixed near the original
   zero, but its conormal is not prescribed there; a nearby actual
   transverse zero persists. Both physical signs use the original
   coefficient-one p separately.

## Direct stress checks

The following checks were performed as internal steps, not promoted
into separate facts or a new counterexample project.

* **Global H^{1/2} term cannot be dropped.** On the same actual body,
  choose a nonzero smooth trace b supported on an open patch disjoint
  from the analytic source patch. The full outgoing solution E_Db
  has zero local Dirichlet trace. If its normal derivative vanished
  throughout an open part of that patch, extension by zero through
  the patch would solve the constant-coefficient Helmholtz equation
  distributionally (both value and normal jumps are zero). Local
  unique continuation, and then continuation in the connected own
  fluid, would force E_Db=0 and contradict the nonzero trace b.
  Thus an estimate using only the local norm of b is false. This
  test is compatible with (3.8), which retains the global term and
  its full inverse cost. It refutes the omitted-term shortcut, not
  the present theorem or the physical mechanism.

* **Amplitude must not enter the output growth constant.** In the
  composition bound (1.6), the N-dependent outer amplitude A_N
  multiplies the result; the growth constant depends on its fixed
  derivative scale B and on the fixed inner Q. The local PDE
  recurrence likewise makes H_U linear in E+J_F while B_U is
  independent of them. This prevents an N-dependent width collapse.
  Deriving only a separate finite C^j estimate would not pass this
  check and is not used for the requested norm.

* **Equal-order endpoint is not smuggled in.** If s_+=s, the exponent
  a in (7.2) becomes one; (7.3) is unavailable and the relative
  constants matter. The proof specifically uses a<1. This is a
  failure of this endpoint budget, not a counterexample to any
  same-order physical theorem.

* **Nonzero starting norm and normal derivatives.** Setting F=0 in
  (2.12) leaves N_{-2},N_{-1},N_0 and hence the actual global solution
  norm in M_T. The normal induction (2.18) includes all β, not only
  tangential ones. These checks exclude the two most damaging
  shortcuts in a boundary factorial argument.

* **Factor/sign and normalization.** The compensated trace is
  2i h Im(conj(q)Λ(qh))/conj(q). Native91c gives its N-scaled limit
  as ±(i/2)E_D[r/conj(q)]. Multiplication by t²/(2ε)=N/2 gives
  exactly ±i/4. The full FF4 kernel uses its built-in 1/(4πR)
  convention, so no extra 4π is inserted.

* **Support and periodicity.** The radial integral in (4.3) vanishes
  above b_1 precisely because it is A_r-A_r. Periodicity of B_r
  uses ∫μr=0; omitting μ would generally invalidate it. The total
  g_N has h_N as a factor, so remote DtN response does not enlarge
  its support. The q chart is injective on V_mid, preventing extra
  physical preimages after composition.

The direct proof screen is complete at author level; no counterexample
to its stated fixed-body hypotheses was found. That is not a correctness
verdict. The full local recurrence and all-order compensator estimate
remain substantive new author claims requiring whole-object review.

## Scope limits and next useful work

The constants can be poor. The full resonant inverse enters amplitudes
and q-inverse widths; finite phase rescalings, small annulus clearances,
observer clearance and the order gap enter the threshold. In particular
the exponent s_+/(s_+-s) is visible in L_G. No h-uniformity is claimed.

The output need not be analytic and is only controlled at order s_+.
The proof does not claim a uniform moving-base pseudodifferential
remainder, a same-order self-map, a common final iteration width,
an actual target in the response class, an inverse price proportional
to ε, or summable corrections. Historical C127/C095 mechanisms are
credited at their scopes; this does not transplant their endpoints.

Recommended next step is one whole-object read at the fixed-body
two-order scope, particularly P.2–P.5. Any later iteration/target
consumer needs new quantitative input and must respect N41's actual
cost obstruction and the same-body support geometry. No automatic
successor or gate is authorized in this round.
