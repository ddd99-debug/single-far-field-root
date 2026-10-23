# R18 local Gevrey estimates with variable smooth remote geometry

ADVICE_ONLY — source-reading helper sub67 — 2026-10-22 UTC.
Execution backend: PHAROS. This is a scope/dependency audit for the existing
stage11r2a/r2b work, not a new theorem, proof assignment, or verification.
H and the original endpoint remain unproved.

**Provenance correction, 2026-10-22 continuation.** The original note is
preserved byte-for-byte as an explicitly
[superseded snapshot](../../subagents/sub67/provenance_20261022T1922Z/R18_REMOTE_GEOMETRY_SCOPE_ADVICE.SUPERSEDED.md),
SHA-256 `fbe58631f39245381462e7f1ffe2073beb96ca64548d60e62825cffd60623f40`.
Its old 55/60/50 observer/cutoff descriptions did not describe its recorded
FINAL R38 hashes. The current R38 S/P were freshly read WHOLE, 227/827 lines,
including the complete norm and cutoff arguments. They still have the
recorded hashes `93cfe5d0797f0d8e7ac3c4573cac1124d5ecec5db1d29ab0255de3731c374334`
and `d98044962a20e58962e8ea42a2451758d4e9f1dc4d4df7a53f88c63810746264`.
The initial 217/785-line bodies named below are instead the author's
superseded draft. The body changed between that initial reading and the
final hash capture; no change since the recorded FINAL hashes is observed.
The previous note wrongly combined those two versions. The corrected
account below credits the already-paid AUTHOR conversion without promoting
it to native acceptance. Exact evidence is in the
[provenance ledger](../../subagents/sub67/provenance_20261022T1922Z/README.md).
The r2a passages below retain their earlier partial-reading scope; the
current complete R21 packet is separately reviewed in
[R21_REENTRY_WHOLE_ADVICE.md](R21_REENTRY_WHOLE_ADVICE.md).

**Finding.** A globally Gevrey seed is not an R18 premise. Its statement
expressly allows a merely smooth wall outside one protected analytic reference
patch. P.5 even allows arbitrary complete H^(1/2) trace data, with Gevrey
regularity required only on the protected patch. P.6 keeps the complete remote
wall in the Green correction and full outgoing inverse. These are concrete
reasons to pursue a local-Gevrey/remote-smooth class.

However, R18's independent base family S3 changes only a supported local graph
over ONE fixed complete body. Its common constants are not a stated theorem
over independently variable remote walls. The accepted carrying result
9c6765dbbdd8695f DOES supply uniform finite-order estimates for arbitrary
smooth, sufficiently small complete ambient deformations. Combining that
result with the local factorial recursion, the kernel estimates and the
finite-symbol construction over a new hybrid class is a further uniformity
lemma. The recommendation below specifies that lemma; it does not assert it.

The new stage11r2a statement already proposes this hybrid class and an extra
local regularity price for ordinary controls. During final readback its P1,
P1a and P2 became available: they now contain an AUTHOR attempt at this
extension and a master-observer comparison. Those sections were read and are
mapped below. The appropriate use of this note is to check that existing
consumer's constant accounting, using stage11r2b's full forward accounting.
It is not a request to duplicate either worker's proof.

**Sources and present observer.** References `P.n` and parenthesized numbers
below refer to native accepted [R18, aa9b6ba2ea9d515f](../../fact_graph/facts/aa9b6ba2ea9d515f.md).
References `R1`–`R31` refer to Part II of native accepted
[9c6765dbbdd8695f](../../fact_graph/facts/9c6765dbbdd8695f.md).
Their embedded AUTHOR headings are historical submitted bytes, not a reversal
of their native acceptance. The current r2b [S](../../workers/stage11r2b/results/real_residual_closure_20261022/S.md)
and [P](../../workers/stage11r2b/results/real_residual_closure_20261022/P.md),
and r2a [S](../../workers/stage11r2a/results/real_residual_closure_20261022/S.md)
and [P](../../workers/stage11r2a/results/real_residual_closure_20261022/P.md),
are AUTHOR_RESEARCH, not accepted predecessors.

The [shared INTERFACE](INTERFACE.md), fixed at 18:56 UTC before seed
qualification, requires

\[
A=\{50/k<|x|<52/k\},\qquad A_+=\{46/k<|x|<54/k\},
\]
\[
\|w\|_X^2=\|w\|_{H^2(A)}^2+\|F_w\|_{H^2(\mathbb S^2)}^2.
\]

All permitted ambient displacements have support in \(|x|<44/k\); the full
outgoing weak-form sphere may be \(S_{45/k}\). The far field is the entire
complex FF4 function on the real sphere. The analogous larger-domain norm
uses A_+. Neither physical material B nor its wall is the fixed observer.

FINAL R38 already uses the 45/k weak sphere, 44/k support and exactly this
master H2/H2 Hilbert norm, together with A_+. P section 3, lines 261–340,
gives the full sphere trace-to-H2 maps, including a convergent all-harmonic
operator bound (3.1), O_X and O_+, and the 44/k–45/k fixed trace collar.
It separately pays the historical Y-to-X and Y-to-Y_plus comparisons by
the complete enclosing toroidal source representation, including angular
derivatives through order two. These are already-present AUTHOR arguments;
the discarded 55/k weak / 60/k–61/k H1-C0 / 50/k-support draft is not the
current source. The historical C0 far-field bound alone is not used to
claim H2 control. No inward continuation or additional measured data is
needed for these final forward maps. What remains unpaid is a relative
Y_plus/X bound, actual H affordability and regularity reentry, not this
observer/cutoff conversion.

## 1. Exact constant map

Distinguish four inputs throughout:

- **Full inverse:** the actual complete exterior weak inverse on the fixed
  pullback domain, including every cavity/channel/source component. R18 calls
  its reference norm K_* and obtains 2K_* on its graph ball.
- **Remote finite data:** complete reference smooth atlas, finite ambient
  derivative bounds, Jacobian lower bounds, global trace/lift equivalences,
  observer clearances and any finite jets requested by P.8. They are not
  factorial bounds.
- **Local Gevrey data:** the protected physical flattening, all its tangential
  AND normal coefficient derivatives, local radii, support margins and
  ellipticity bounds.
- **Actual field/trace entrance:** the unit-plane load, the complete H1 field,
  and complete H^(1/2) traces. They are retained, not replaced by a finite-mode
  or complementary inverse.

| Source step | Displayed constants and dependency | Actual scope and remote-variation obligation |
|---|---|---|
| P.1, (18)–(25): local flattening | F_f(z,t)=X_0(z)+(t+f#(z))nu_0(z). Set r_a=min(rho/4,r_ref), r_c=r_a/2, M_0=\|J_0^-1\|_(s,r_a), M_J=\|J_0\|_(s,r_a), and C_mat=M_0 M_nu[2+2rho^-1 D_1(s,r_a/rho)]. The test C_mat delta<=1/2 gives J_f^-1 bound 2M_0. With V_J=2M_0, W_J=M_J+1/(2M_0), J_b=6W_J^3, I_b=6V_J^3, C_der=r_a^-1 D_1(s,1/2), the proof takes H=1+k^2+2V_J^2+6I_b C_der J_b V_J^2, A=max(1,r_c^-1), lambda_0=W_J^-2, Lambda_0=4M_0^2. | These are LOCAL geometric coefficient bounds. Smooth cutoff behavior outside the collar is expressly excluded from the factorial argument. Independent remote motion that is identity on this collar leaves these coefficients unchanged; a moving local ordinary chart must instead have its own bounded local Gevrey flattening. No global analytic extension is used. |
| P.1, (25)–(26): global entrance | C_ext delta sum_(j<=6) N_j rho^-j(j!)^s bounds the ambient C6 displacement. K_* C_pert\|V_f\|_C1<=1/2 gives \|B_f^-1\|<=2K_* and \|U_f composed Phi_f\|_H1<=2K_*\|ell_p\|. | This uses native9c R8 for the COMPLETE weak form. R18 applies it to its local graph family. Native9c itself permits remote smooth deformation in the small full ambient ball. A new product class must pay the TOTAL displacement and the inverse at the chosen 45/k reference sphere. |
| P.2, (27)–(30): finite local admissibility | E_1=3HA, E_b=3H, E_c=k^2; R_0 obeys lambda_0^-1(3E_1R_0+2E_bR_0+4E_cR_0^2)<=1/4. C_tr depends on lambda_0,Lambda_0; C_D=10^6(1+lambda_0^-1)(1+Lambda_0+E_b+E_c)(1+C_chi)^2; C_st is a fixed multiple of C_D(1+R^-2). | These are local coefficient/collar constants, with no spectral coercivity premise. Remote coefficients do not occur in this recurrence. They affect the incoming H1 solution norm. Uniform local charts and collar sizes, not smoothness alone, are needed for a uniform family. |
| P.3, (31)–(46): all derivatives | Start with E=\|u\|_H2 and forcing pair J,A_F. Set C_5=10^6 C_D(1+H), x=AR, y=A_FR, lambda_PDE=16(1+C_5)(1+x+y), M=lambda_PDE^2 max(1,4C_5)(E+J). Then B=max(1,2lambda_PDE/R,2A_N,A_G), tau=max(2,80H_N), H_U=max(M,4J_G,E), D=B tau. The pair is A_U=C_S R^-3/2 H_U D^2 J_(s,2), B_U=2D; A_q=H_nu A_U B_U J_(s,1), B_q=B_nu+2B_U. | The entire normal-coefficient induction (42)–(43) is retained. Amplitudes are linear in E+J; growth constants/widths do not depend on that amplitude. This is the precise local mechanism, proved in R18 for its family. A remotely varying family must first provide its common finite entrance E, local H,A,ellipticity and gaps. |
| P.4, (47)–(48): actual conormal | E<=C_st C_pull 2K_*\|ell_p\|, J=0, A_F=1. q_f(X_f(z))=sqrt(a_33)partial_t u(z,0). Set r_q=1/(2B_q), C_q=4A_q. | q is the actual physical scalar normal derivative of the coefficient-one-plane field. Remote amplification is in the full 2K_*\|ell_p\|, not discarded. Local factorial control of q does not imply that q or its chart is unchanged by remote motion. |
| P.5, (49)–(53): nonhomogeneous full DtN | A complete reference lift has norm C_L; the full weak-form norm is M_form (R18's M_B, not the outer obstacle). C_E=C_L(1+2K_* M_form). For B_b=\|b composed X_f\|_(s,rho_b), r_b=min(r_c,rho_b/2), C_F=H[1+2rho_b^-1 D_1(s,r_b/rho_b)+4rho_b^-2 D_2(s,r_b/rho_b)]. J=C_F B_b, A_F=max(1,r_b^-1), and E<=C_st[C_pull C_E\|b#\|_H1/2+C_b1 B_b+C_F B_b]. | The global trace can be arbitrary H^(1/2); only its local restriction must have the displayed Gevrey bound. The exact conormal includes the nonzero tangential lift term sum_a a_3a/sqrt(a_33) partial_a b_0 in (53). Common output r_Lambda=1/(2B_Lambda) is not preservation of rho_b. Moving remote geometry requires common C_L, M_form, pullback/trace equivalences and full inverse bounds. |
| P.6, (54)–(60): Poisson kernel | Whole-wall/observer clearance ell and b<ell/2 give r_y=ell/(16sqrt(3)), S_Phi=exp(k(b+ell/16))/(2pi ell). L_Phi=C_Gamma C_chart1 S_Phi(1+3/r_y), H_Phi=C_vol C_pull S_Phi(1+3/r_y). For G_f=Phi_k-E_f[Phi_k|Gamma_f], E_G<=C_st(H_Phi+C_pull C_E L_Phi). | L_Phi is the COMPLETE trace load, requiring only finite whole-wall pullback data. P.6 explicitly says no high-order distant wall regularity is needed here. The correction uses E_f on the whole wall. These formulas are uniform on R18's fixed-remote family; their application to moving remote walls needs uniform clearance, finite pullbacks and C_E. |
| P.6, (61)–(63): FF4 kernel | L_Z=C_R(1+\|T_R\|)(1+k Z_max)^2 exp(k R_out Z_max); full field entrance 2K_*L_Z. K_f(zeta,y)=partial_nu U_f[y;p_zeta], p_zeta=exp(-ik zeta dot y), with no extra 4pi under FF4. Source pairs (A_P,B_P),(A_Z,B_Z) give (60),(63), with observer factors beta! eta_o^-|beta| and beta! eta_zeta^-|beta|. | Mathematical test-plane loads retain all directions and are not new physical illuminations. Source width is independent of observer derivative order. At the new sphere/margins these load and observer constants must be rebuilt or explicitly bounded; old enclosing-body observer constants are not free. |
| P.7, (64)–(75): actual q chart and density | Native9c's C_shape from R29 plus the TOTAL C6 displacement pays (65) and the fixed W+,W image. With singular-value bound sigma_q, L_inv=max(1,sqrt(2)/sigma_q), a_inv=min(1/4,1/[16(1+L_inv A_Q B_Q)]), r_inv=a_inv/(2B_Q L_inv), r_Z=min(r_inv/2,eta_w/4). Then mu_min=m_J^2/L_Q^2, mu_max=W_J^2/sigma_q^2 and r_div=min(a_0/32,eta_ann/4). | C1 persistence is already available for arbitrary small smooth ambient maps from native9c. R18's factorial inverse/metric/area estimates are proved over its local ball. They require the ACTUAL new q, uniform local factorial pairs and common image margins under remote variation. Since r_inv depends on A_Q, the full inverse can affect the q-coordinate widths even though the zero-forcing PDE growth B_q is amplitude-independent. |
| P.11, (110)–(112): finite Taylor domain | A transported complete collar extension has common C1/C6 norms from finite G_j. Impose 4K_* C_pert r_T<=1/2 plus all geometry/output gaps; the complexified coefficient inverse is bounded by 4K_*. The actual observation map has cubic remainder C_T\|rho\|_C1^3. Finite controls satisfy \|h_N\|_C^m<=C_m sqrt(lambda_phase)N^m and \|g_N\|_C^m<=C_m lambda_phase N^(m+3). | The coefficient/inverse argument uses finite ambient norms, not remote Gevrey norms. It is written for an ambient extension of a normal height; keeping the observer surfaces separated is essential. Its bases are still R18's local family, and its theorem consumes the annular h_N,g_N. It supplies no new-base remote Gevrey/reentry theorem. Uniform extension constants, actual inverse and the master output map must be paid for a larger family. |

All norms in this table use R18's component-summed convention. Its corrected
pair-to-norm conversion is m A(1-Br)^(-d), with m the number of output
components. The PDE recurrence lambda_PDE above is distinct from the phase
tensor construction constant lambda_phase.

The especially useful fixed-family consequence of P.5 is

\[
|\Lambda_f b\circ X_f|_{s,r_\Lambda}
 \le C_\Lambda\bigl(|b\circ X_f|_{s,\rho_b}
                  +C_E\|b^\#\|_{H^{1/2}(\Gamma_*)}\bigr).
\]

For trace data supported away from this local patch, the local trace term is
zero. Its effect on the local conormal is still present through the second
term. This is a local homogeneous Dirichlet regularity argument; it is not an
upgrade of an arbitrary smooth smoothing kernel to Gevrey regularity.

## 2. Exactly what already varies uniformly

**Accepted native9c, full ambient variation.** R1–R10 fix one complete smooth
reference body and allow every smooth displacement in a sufficiently small
C6 ball, supported inside a fixed outer sphere. They do not freeze the
remote part of the wall. R4 bounds the full pulled coefficients A_b,J_b in
W^(3,infinity), with ellipticity; R5–R7 bound their differences, derivatives
and quadratic remainders; R8 is the C1-to-weak-operator perturbation bound.
R13 gives uniform H4 local estimates on complete wall collars, including
remote charts. R18/R20/R22/R24 give the complete H4 difference and derivative
estimates, retaining both source terms in R21. R26–R29 give the correct
physical conormal factor and C6-to-C1 continuously Frechet differentiable
map for arbitrary smooth ambient displacements. R31 covers full normal
graphs. The paragraph after R25 permits every fixed higher Sobolev order
along a sufficiently regular smooth family, with its own finite coefficient
bounds; it asserts no all-order factorial bound.

Here “fixed reference body” does not mean that its actual remote wall remains
fixed. It means the domains are pulled back to that body. It supplies no
uniform statement across degenerating references or across arbitrary large
paths whose inverse constants have not been bounded.

**Accepted R18, fixed-remote base family.** The all-order local estimates in
P.1–P.7, and the finite complete-operator estimates used in P.8–P.11, are
common over S3's independent local graph ball. Remote trace data, observer
points and mathematical test-plane loads vary within their displayed bounds;
the base remote geometry does not vary independently. P.8.1 states this
explicitly: “The remote wall contributes only fixed finite smooth
derivatives.” P.11 supplies a finite Taylor neighborhood at these bases;
it does not re-establish S3 for a new complete wall.

**Current r2b author mechanism.** P sections 1–2 pay ambient embeddings,
inverse maps, reach, complete normal extensions and finite regraphs. Sections
4–5 use the exact full weak problem and all inverse derivatives for BOTH
materials; section 6 pays complete conormal/source norms, section 7 the
actual phase-chart C1 margins. These mechanisms allow remote variation
without global Gevrey bounds. Their quantitative extension beyond native9c,
their path formulas, and their FINAL master-observer bounds remain an author
candidate, not another accepted uniform theorem. The observer conversion is
already present at that AUTHOR level; it is not an outstanding draft edit.

**Newly available r2a author extension.** P1 (1)–(4) introduces the complete
inverse caps and q-chart margins on its full C^J normal-graph ball. P2
(5)–(9) replaces R18's small local Gevrey matrix-Neumann step by the adjugate
identity and a quantitatively bounded positive reciprocal; this matters
because its local norm M is bounded but need not be small. It then supplies
the same full H1 entrance to the local recurrence. P2 (10)–(11) supplies a
finite derivative-request tree for the remote atlas and retains R^40 Lambda.
Its final paragraphs address the two complete Taylor maps and actual q/area
transport. These are precisely new remote-family claims, explicitly proved
as an AUTHOR extension rather than represented as R18's original scope.
They have not become native accepted facts. Their appearance means the
obligation in section 5 now has a candidate carrying argument in the
existing lane, not that another author should be dispatched to prove it.

## 3. Finite remote jets that must not disappear

For P.1–P.7 the local factorial recursion does not need all-order remote
coefficient bounds. A fixed-reference small C6 ambient class supplies the
weak inverse and q-chart continuity, and finite trace/pullback bounds supply
the entrances. The bare C1 Taylor map into a separated real observer likewise
does not need a Gevrey remote atlas.

Reusing the ENTIRE R18 response and its constants C_2,C_3 requires more than
this low-order observation. P.8 uses finitely many, potentially high, remote
smooth derivatives:

- In (76), the complete finite DtN bound at order j depends on G_(j+6),
  collars, the trace lift and 2K_*. G_j itself uses reference/graph chart
  derivatives through j+3. The reference remote bounds are fixed in R18.
- The backward request rule (79) is
  L=J+2r+ceil(|m-J|)+4 and d(m,r,J)=max(r+J,r+2L).
  Coordinate conversion (80) uses q=2r+2ceil(|m|)+16,
  J=ceil(|m|)+q+4 and input derivatives through 2J+2q+4.
- In (83) the forty-correction operator E_40 and EXACT remainder R^40 are
  retained. Requested seminorms include order-one seminorm 40 for E_40 and
  order-minus-forty seminorm 28 for R^40. The C28 remainder-kernel allowance,
  (76) and (86) yield the C12 full physical remainder, including remote
  geometry and radiation. No interior single-layer inverse is substituted.
- P.11's finite bounds (110) additionally request the finite DtN/geometry
  norms for the chosen displacement orders, for instance C6 protection.
  They do not assert one common bound for every m.

Thus use a FINITE, declared derivative-request list, obtained by this
algorithm, for the whole-response consumer. Call its largest required ambient
order J_req after including the graph-extension conversions. Preassign bounds
for those derivatives; do not pretend C6 smallness bounds them. No numerical
value or optimality of J_req is supplied by this note. No uniform factorial
bound on that list, or on every remote derivative, is needed by this finite
calculus. Conversely a smooth path's having finite derivatives at each
order is not a uniform bound over an unbounded smooth input class.

The current r2a S2 already names a backward-request J>=6; its newly available
P2 (10) specifies the tree and enlarges its largest leaf order by six and to
at least 20. This is the exact location of the proposed remote derivative
accounting. Its S2 also correctly says that
local t,rho,M and additional seminorms are input data, not common constants
over their unrestricted union. Uniformity is only over a bounded slice
with fixed positive margin/width floors and fixed amplitude/finite-jet caps.

## 4. Minimal recommended independent parameter class

For one fixed finite m and positive h, start with the accepted seed's
complete smooth reference pair and its protected exposed analytic patch.
The seed proof 0344 P sections 7–8 preserves an unmodified housing
neighborhood separated from mouths/routes and supplies an actual transverse
q-zero and annulus there. It does not make the rounding or routes analytic.
R18 P.1's f=0, s=1 preliminary argument can provide the analytic local
q-coordinate chart from such an analytic physical patch; this also retains
the full field norm. That preliminary use does not require a globally
analytic seed.

The least additional structure suggested by the source is the following
hybrid class, declared before the target, carrier frequency or desired error:

1. **Whole pair and ordinary geometry.** Smooth ambient embeddings, identity
   outside 44/k, acting on both complete walls. Specify finite atlas/collar
   data, inverse/Jacobian bounds, positive gap/channel/tubular margins, and
   the finite smooth jets requested above. A single ambient map can realize
   independent normal velocities on the two disjoint collars, as in r2b
   P section 2. The class does not require any housing patch to be fixed.

2. **Local phase neighborhood only.** On a larger protected D collar, require
   the physical flattening to have fixed order s>1, positive width rho,
   finite Gevrey norm, positive Jacobian and fixed real collar margins. In
   the first normal-graph chart this can simply be a bound on
   f_D composed X_0 on V_mid, together with the reference analytic chart.
   f_D need not be supported in the phase annulus, or in R18's old S3 support
   set. No analogous Gevrey requirement is needed on B for this inner phase
   mechanism. If a phase mechanism is also used on B, it needs its own
   protected local hypotheses.

3. **Independent remote smooth directions.** In a local product description,
   take a smooth ambient V_rem supported away from that larger local collar,
   with \|V_rem\|_C6<=beta and the finite C^j caps just specified. Compose
   I+V_rem with the local chart map, keeping the latter's protected collar
   inside the identity region of the former. V_rem may act on the remaining
   housing, mouths, tubes, cavity/tuning regions and the ENTIRE outer wall.
   Its derivatives outside the collar need not obey any Gevrey bounds.
   This support restriction belongs to the remote coordinate in a product
   chart, not to the total ordinary motion. An equivalent class uses full
   heights f_D,f_B with a local seminorm on f_D and finite complete-wall
   norms, as in r2a S2. No product decomposition is asserted for a function
   whose local restriction fails that seminorm.

4. **Full inverses and source feedback.** At the 45/k weak sphere set
   \(\mathcal B_{J,\Phi}\) to the complete pulled weak operator, J=D,B.
   Specify actual inverse caps \(\bar K_D,\bar K_B\), full weak-form bounds,
   trace/lift/pullback constants and the fixed plane load norms. In a first
   small neighborhood these caps are certified by native9c's Neumann test
   from the reference inverses, with TOTAL displacement. In a larger
   independently specified corridor they are separate quantities to bound
   along the WHOLE path. They are not complement-inverse bounds and cannot
   be inferred from connectedness or a small observed residual.

5. **Actual q-image, support and area margins.** Fix W,W+, the nonzero-q
   annuli and all edge margins. Use the complete C6-to-C1 estimate to pay
   R18 (65), or independently certify common actual q-image/singular-value
   margins on a larger path. Obtain the factorial q pair from the local PDE
   and full inverse, not by assuming the desired q bound. Transport a
   reference profile by mu_0/mu_Phi so its physical mean remains zero.
   Neither the zero position, the q map nor the area is held fixed.

This is a suggestion for an independent input class, not a declaration that
its positive caps are affordable or that a successful H motion belongs to it.
A small chart certifies only a local step. If H needs a finite migration,
use finitely many declared chart pieces and pay their regraphs, local
regularity margins, inverse maxima, q-images and all forward increments.
Do not shrink the allowed whole-wall motion to a tiny fixed-housing class
merely to invoke R18. Do not infer from the existence of a finite smooth path
that its constants are useful relative to the original residual.

**Phase support versus ordinary controls.** R18's h_N,g_N are supported in
the actual protected nonzero-q annulus; its divisions use a larger annulus.
Those are phase-generator restrictions. Ordinary a_D,a_B may be nonzero on
the complete walls, including near the phase zero and throughout housing.
For this local Gevrey route, an ordinary inner control crossing the protected
patch must additionally have a paid local Gevrey bound at a positive width.
Away from that patch, only the required finite smooth costs apply. An
arbitrary smooth control or smallness in finitely many C^j norms does not
supply that local Gevrey bound. This is exactly the unpaid condition (G) in
r2a S3, which an actual correction/price must provide. It is not permission
to remove necessary ordinary control directions.

The product description's V_rem=0 near the phase chart does not set remote
feedback to zero there. For example, the exact normal-variation formula
(r2b (5.2), also the carrying shape calculus) contains

\[
\dot q=-\Lambda_D(q_D a_D)-H_Dq_Da_D
\]

in the scalar material pullback for a purely normal velocity. If a_D vanishes
near the phase patch, the first term there generally remains. Arbitrary
actual source/reaction/Gram/receiver feedback must be recomputed through
the complete operator. Moving B independently also changes the actual
outer field and residual; q_B is never a trace of U_D.

## 5. The precise new lemma to incorporate in the existing consumer

**Proposed obligation, NOT established here:** *uniform local Gevrey and
finite response bounds on an independently bounded, remotely variable
complete-wall class.*

For one predeclared bounded slice of the class in section 4, prove all of the
following together, using the master real X and, where needed, A_+:

1. Pull both complete weak problems to fixed reference domains at 45/k.
   Prove the uniform weak inverse/trace/lift bounds from the declared finite
   geometry and inverse caps. The original load remains exactly the same
   coefficient-one plane load. Derive local flattened coefficient bounds
   from the LOCAL graph/flattening data; impose no remote factorial bounds.
   In particular replace the occurrence 2K_* in R18 by the appropriate
   complete cap \(\bar K_D\), and M_B by the actual weak-form bound, so
   \(C_E=C_L(1+\bar K_D M_{\rm form})\). All reference-to-physical norm
   equivalences must be recorded.

   If the allowed local Gevrey norm is bounded but not small, also pay the
   coefficient inversion by determinant lower bounds and the real
   reciprocal/composition recipes. R18's condition C_mat delta<=1/2 cannot
   simply be imposed on a different large-M slice by renaming M. The new
   r2a P2 (6)–(9) is the existing author implementation of this adaptation.

2. Carry P.2–P.6 uniformly over BOTH independent local and remote parameters,
   with the starting norms
   \(C_{\rm st}C_{\rm pull}\bar K_D\|\ell_p\|\),
   \(C_{\rm st}(H_\Phi+C_{\rm pull}C_E L_\Phi)\), and
   \(C_{\rm st}C_{\rm pull}\bar K_D L_Z\).
   Obtain same-order positive-width bounds for the actual local q, the
   complete DtN with arbitrary global H^(1/2) trace, and the full Poisson
   and FF4 kernels in the real source variable. Constants must be explicit
   functions/recipes of the independent ledger, not suprema of unknown
   high-order solutions or of successful outputs.

3. Establish the common actual q-image and then rerun P.7's real inverse,
   metric, surface area and reciprocal recipes on that family. Produce
   uniform sigma_q, r_inv, r_Z, mu_min, r_div and physical mean transport.
   This is more than persistence of a zero and more than a finite C1 bound.
   Keep the amplitude dependence in (68), including its full-inverse cost.

4. For the COMPLETE R18 response, transfer P.8's finite request list and
   (76), (83)–(87) with the declared remote smooth jet caps. Preserve
   R^40 Lambda and all incoming/outgoing/radiative terms. Then supply common
   Taylor/extension constants in P.11 for complete ordinary and phase
   displacements, including their mixed terms. A conservative translated
   Taylor condition is 2\bar K_D C_pert r_T<=1/2 at an inner base, with the
   corresponding outer condition and geometry margins; the complexified
   inverse is then bounded by 2\bar K_D in that construction. This is a
   requested certificate, not a new asserted bound. No favorable source
   cancellation, six-knob freeze or shell nonresonance is added.

5. Pay the master observation map. R18 (60),(63) already show why taking the
   finitely many real observer derivatives needed for H2 need not consume
   a fresh source width for each derivative. The new proof must establish
   the full trace-to-H2(A)/H2(S2) bounds and, when used, those for A_+ with
   the actual 45/k sphere and fixed gaps. Track their constants in C_1,C_2,
   C_3 and C_T. The P.7 q-coordinate kernel transport must still use the
   actual density. No modes or angular directions may be discarded.

The first three parts are the precise local regularity extension; the fourth
prevents silently promoting only those parts to the whole R18 response; the
fifth prevents silently changing the consumer norm. All are already aligned
with the existing r2a/r2b tasks. The newly available r2a P1/P1a/P2 attempts
these obligations in its small full-graph class. This note supplies no
separate proof or acceptance of their new uniform combination, no same-order
width-trade proof and no reentry proof.

For an arbitrary remote variation parameter xi, the load/inverse variation
must continue to satisfy the full identity

\[
\mathcal B_\Phi\,\partial_\xi w_\Phi
   =-(\partial_\xi\mathcal B_\Phi)w_\Phi.
\]

Its higher mixed form is r2b (5.1). This is how arbitrary actual source
feedback is retained. If a consumer uses tunable coordinates, their actual
motions enter this identity and the geometry cost; they cannot be held
constant as reduced-model quantities while the physical wall moves.

## 6. Consequences for the current drafts and honest remaining gaps

The current r2a S2/S3 has the right qualitative separation: complete smooth
wall heights, local Gevrey D data, and condition (G) for ordinary inner
controls. S4's uniform extension is a NEW author assertion with a now
available candidate proof in P1/P2; native R18 alone is not a citation for
that enlarged family. Its same-order/reentry work remains with that author.

The revised r2a S1 now uses the master X. P1a fixes auxiliary tubes of
widths 1/(4k), 1/(2k) about closure(A), a representation sphere at 47/k,
and angular sigma=1/32 with enlargement 2sigma. It records clearance
5.5/k from walls inside 44/k, a real observation polydisk radius
r_x=1/(8sqrt(3)k), and the explicit comparison

\[
C_{\rm sp}^2=\operatorname{vol}(A)
 \sum_{|\beta|\le2}(\beta!)^2r_x^{-2|\beta|},\qquad
\|w\|_X\le\max(C_{\rm sp},C_{\rm ang})\|w\|_Z,
\]

where Z is its auxiliary complete complex sup norm and C_ang is its fixed
angular-atlas/Cauchy derivative factor. It charges that factor to the
phase/Taylor constants. This is an author attempt to pay the forward
Z-to-X comparison; it does NOT give X-to-Z control of the actual target,
the relative larger-domain bound M<=L e, or an A_+ estimate by name. An
A_+ consumer must pay that domain separately. The present note has read
P1/P1a/P2, not verified the complete 806-line reentry proof.

The r2b forward draft keeps the right full objects. In its notation, the
weak coefficients are det(F)F^-1F^-T and det(F); S7/P section 4 bound their
displacement derivatives by C_n=a_n+k^2 d_n. P (5.1) yields W_0=M F_p,
W_1=F_p M^2 C_1, W_2=F_p(2M^3 C_1^2+M^2 C_2), and
W_3=F_p(6M^4 C_1^3+6M^3 C_1C_2+M^2 C_3). Its E_s, P_s and K_(q,j,J)
in (6.1)–(6.5) separate finite coefficient/collar costs from the complete
inverse. These are the natural finite constants to connect to R18. FINAL
R38 P section 3 already pays its master output map and also A_+ as AUTHOR
estimates. Naming these finite constants does not establish affordability.

The r2b dilation corridor changes both complete bodies; on the bodies its
map is locally analytic scaling even though its ambient cutoff is merely
smooth. It therefore illustrates why a local regularity requirement need
not freeze housing or demand a globally Gevrey deformation. Its FINAL
cutoff already equals one through 42/k and zero by 44/k (S lines 181–186,
P section 9 lines 697–717); all body trajectories stay below 41/k. It
therefore fits the master support class. The derivatives
v_j=a||D^j(chi x)||_infinity and the flow recurrence (1.4) charge the
finite ambient transport cost; the final 45/k problem and O_X/O_+ charge
the weak/output maps. These AUTHOR arguments establish a geometrically
legal test corridor, not an H corridor. Its actual inverse maximum,
relative residual/frequency response and phase-preservation budget remain
unpaid. The earlier request to change this cutoff was stale.

The resulting status is precise:

- A simultaneous independent geometry/remote-jet/inverse/local-width
  ledger qualifying a selected finite positive-scale H instance is unpaid.
- The full family extension has an r2a author carrying argument; r2a's
  Z-to-X and FINAL R38's full real sphere-to-X/A_+ and historical Y-to-X/A_+
  conversions are already written at AUTHOR scope. There is no native
  accepted combined result or relative larger-domain bound from them.
- An affordable ordinary correction with its local Gevrey (G) cost and all
  required full housing/outer-wall motion is unpaid.
- A whole migration's source/residual/phase costs relative to the ORIGINAL
  e, rather than merely finite constants or a smaller post-preparation
  residual, are unpaid.
- Actual simultaneous satisfaction, on a selected seed, of the proposed
  same-class reentry budgets, including local order/width/total graph,
  remote finite-jet caps and all three R18 errors at epsilon=theta B(e),
  is unpaid.

R2b's P section 8 specifically warns that a generic full inverse can have
scale t_h^-2 while the special original-plane field has a better bound.
Its reconstructed scale estimates are part of the current author proof;
they are not an h-uniform extension of R18. A complementary inverse, the
special source cancellation or a pointwise bound along one path cannot
replace the declared full family inverse. Neither local regularity nor
finite forward estimates prove an H improvement or an exact endpoint.

## 7. Reading and change ledger

- Read the complete current INTERFACE and both activation tasks, and the
  complete prior R18_REGULARITY_SOURCE_ADVICE. The previous note's complete
  R18 reading is not repeated as a new whole-proof audit.
- Fresh project-pinned fact_get, omitting project arguments, for R18 and
  native9c, both with proof. Reread R18's full statement, P.0–P.7 and P.11;
  P.8.1–P.8.4 were read for the finite remote derivative dependence.
- Read native9c's statement, P.I section 0 and complete P.II.1–II.5. Its
  whole transversality/rank proof and historical appendices were not newly
  audited. An accidentally oversized local READBACK display was truncated;
  no reading credit is claimed for its unseen remainder. The carrying
  material used here was read from the fresh native proof in bounded ranges.
- HISTORICAL INITIAL READ: read r2b S/P, 217/785 lines, now preserved by its
  author as superseded_observer_draft; these were NOT the final bodies
  identified by the r2b hashes below. Read
  the initial r2a S, 257 lines. On final readback reread the revised full
  r2a S, 266 lines, and read the newly published P1/P1a/P2, lines 1–317 of
  its 806-line P. No whole proof audit of that new P is claimed.
  Also read the available carrying
  0344 P sections 7–8 for exposed-wall separation and actual phase charts.
  This is not a fresh whole-seed or whole-archive audit.
- Snapshot SHA-256 values: INTERFACE
  `943c301372924a7a58b647f88e05fa89d27cf90f9ee8cb004bee5a030f4876e1`;
  r2b S `93cfe5d0797f0d8e7ac3c4573cac1124d5ecec5db1d29ab0255de3731c374334`;
  r2b P `d98044962a20e58962e8ea42a2451758d4e9f1dc4d4df7a53f88c63810746264`;
  initial r2a S `be70ed831456d28a5974dbcbb1d26b9f466f7d6952d46bb75a4ea49ee29cf731`;
  revised r2a S `e064cc269d2a2daa9082ed8940226fdbcc4f90e7a9cf2f4a137975b496885b66`;
  newly read r2a P `5e6218216bd533f0faa3b1ff21d954bd0669ea232650c159191d78707e800033`.
  The r2b hashes identify the FINAL 227/827-line author files, not the
  initial 217/785-line read. This version mismatch was the original
  provenance error. The current continuation read the FINAL S/P whole,
  and FINAL RESULT/SELF_AUDIT whole, from read-only home copies. Its before/
  after source hashes agree and match those final r2b hashes. The other
  hashes retain their historical meaning as evolving author snapshots.
- No new external literature premise or external-paper reading credit;
  this note audits the supplied native proofs and current public drafts.
  No computation, fact submission, gate, dispatch, helper, Goal/control
  action, worker-local memory read, frozen mutation or publication.
  The sole intended write is this activation-owned advice file.
