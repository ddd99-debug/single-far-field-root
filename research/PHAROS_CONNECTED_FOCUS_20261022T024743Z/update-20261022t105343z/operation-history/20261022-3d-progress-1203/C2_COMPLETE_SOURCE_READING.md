# Independent complete reading of the C2 target-adapted source

Reader: native helper sub61. Date: 2026-10-22 UTC. Execution backend: PHAROS.
Status: **ADVICE_ONLY; complete reading finished; not clean as written.**
This is the bounded return requested by
`tasks/parallel6-20261022/HELPER_C2_WHOLE_SOURCE_READ.md`.

I read the entire new statement and proof, not just the author audit or
the new curved-tube section. There is one concrete, load-bearing
form-convention defect at P line 309, equation (4.1): the receiver form
is not defined as sesquilinear, while the explicitly defined outgoing
form is bilinear. With that bilinear reading the asserted coercivity is
false. The intended repair is local and is consistent with the later
conjugated weighted test. After making that interpretation explicit for
purposes of the rest of this reading, I found no further independent
mathematical gap in the stated fixed-design approximation argument.
This is neither acceptance of the packet nor a counterexample to its
approximation conclusion. No C2 native verdict was produced here.

The first unpaid arrow in the written source proof is therefore the
properly defined receiver energy estimate. The separate first unpaid
arrow toward the original problem remains exact real whole-wall
closure. Moreover, n36's actual toroidal housing is outside this
packet's spherical-housing theorem, even if this packet is later
corrected and accepted in full.

**Complete-read binding.** All five files below were read in full from
`workers/stage11n/results/launch-20261022/C2_TARGET_ADAPTED_COLUMNS/`.
The proof was read in contiguous ranges 1–260, 261–530, 531–790,
791–999. Actual SHA256 values were checked against the author's primary
hash record and agree. These are file checks, not mathematical computation.

| File | Lines actually read | SHA256 |
|---|---:|---|
| S.md | 1–290, complete | `3007a467f6c7029cd7c759b2e629db4c4b06f7f890e43c4e68c1d41a200cd3b7` |
| P.md | 1–999, complete | `59a9fc14df050a4a197dd5f396faadd89b1f7264fafe2e1b22c2ae1ac6018312` |
| RESULT.md | 1–46, complete | `64cc21e97b0a5e1650599ca257136fd87506619d468740df28eb4e239777e57f` |
| SOURCE_LEDGER.md | 1–112, complete | `a81da2f198b8df9852c95dedb8f92481fb3f1b877ce3b72d189e9fa99ce8b496` |
| SELF_AUDIT.md | 1–67, complete | `17873443040d2758e8039622d2513c559e11afe3cf25cd541f7cc0ffc3dc0371` |

`REPORT_BINDING.json` and the metadata in `NATIVE_GM_READBACK.json`
identify author return `5e7a9fd441ac1856`, timestamp
2026-10-22T03:13:17.706806+00:00, status unverified, fact_id null, and
report `worker_report/stage11n/20261022T031328Z.md`. This review binds to
the five hashes above. It does not transfer the author's reading credit
or any earlier independent opinion into a correctness judgment.

The assignment, PROBLEM.md, the current top of GUIDANCE.md, and the
complete parallel6 START_HERE.md/POLICY.json were read. The current
six-role advisory authorization supersedes the old two-share metadata;
this bounded helper did not change any allocation. The current public
`workers/stage11n/TASK.md` was read only to identify n36's actual consumer
scope, not to take over its toroidal construction question.

The following supporting readings were made at their exact scopes:

- The saved native `SOURCE_710f3a7e2925744b.md`, lines 1–672: complete
  statement and carrying proof §§1–4. Its later descent proof §§5–10
  was not reread. The accepted scalar theorem was checked as scalar
  provenance, not used to certify the new three-moment curved family.
- C1 recovery directory
  `workers/stage11a/results/launch-20261022/C1_COMPLETE_FINITE_SOURCE_GATE/RECOVERY_20261022T0245Z/`:
  complete NATIVE_VERDICT.json, BINDING.json, ROUND_REPORT.md,
  REJECTION_READBACK.json, and RECOVERED_EXTERNAL_REFS.json. The complete
  GM obstacle `fd18ce77dff0d561` was read from its public readback, and
  the native GM lookup also succeeded when used without a project
  override. The initial project-qualified lookup failed; that was an
  access error, not a mathematical result.
- The original frozen C1 error-bearing passages were inspected directly:
  S.md lines 19–62; P.md lines 239–290 and 376–459. The recovered native
  rejection is run `20261022T023052Z_6641978313f5`, wrong / one critical
  error / zero listed gaps. Its bound proof hash is
  `6003afbd5dd09896d7f54f93539afe50975ff59888d5498a04f9c5bc1f1255b6`;
  verdict hash is
  `044ef188d6cb4b86865e2b72c01367b1da77ca2f4dd2843e124aff2125fd4c5c`.
  No complete rereading of C1's full proof or 3,137-line native log is
  claimed, and no part of that rejected packet is treated as accepted.
- The saved c9b870abbc056ca4 statement was read completely (204 lines),
  the saved 536348d713ad1b11 statement completely (98 lines), and the
  saved c20a00c4648e849b final unconditional theorem at lines 755–825.
  Native fact_get confirmed all four named fact IDs, including 710f,
  are retrievable. Earlier internal oblate modules were not reread.
- Krejčiřík–Šediváková, arXiv:1203.1189v1: the already saved original
  extracted text `workers/stage11n/downloads/1203.1189v1.txt`, lines
  220–365 and 498–666, was read for Theorem 2.1, the coordinate map,
  metric and form. The primary [arXiv version record](https://arxiv.org/abs/1203.1189)
  was also checked. Its result is a shifted norm-resolvent comparison;
  it supplies no exponential relative transmission claim. No black-box
  use of it is needed for the candidate's new Wronskian calculation.

**The precise defect and its size.** In the new packet S §2 explicitly
defines the outgoing pullback form B_u as bilinear. P §2, line 168,
correctly repairs the reference energy to

    Q(v) = integral |grad v|^2 - <Lambda_Lap Tr v, conjugate(Tr v)>.

P lines 190–195 also explicitly use the conjugated approximate null
vector. Thus the particular missing conjugation in C1's reference Q
has not been repeated there.

However, P lines 306–330 introduce `a_rec` without a formula or a
sesquilinear convention and assert

    Re a_rec(u,u) >= c ||u||_H1(receiver)^2.                 (4.1)

It is asserted for arbitrary admissible complex inlet data and their
homogeneous outgoing receiver solutions. If a_rec is the restriction
of the stated bilinear outgoing form, take any nonzero such solution
u. The field i*u belongs to the same solution class and

    a_rec(i*u,i*u) = -a_rec(u,u).

Adding the claimed inequalities for u and i*u gives
`0 >= 2c ||u||^2`, which is impossible. Restricting the estimate to
solutions, rather than all H1 fields, does not cure this: the solution
class is closed under multiplication by i. It also cannot be repaired
by restricting the tuning parameter to real values; the actual fields
and cut data remain complex.

This is specifically the receiver part of the C1 native criticism,
now checked against the entire new text. It is not a conclusion drawn
merely from C1's rejection. The accepted scalar source is more precise:
its saved proof lines 475–477 explicitly calls a_out **sesquilinear**.
The new candidate omitted that declaration. Its P lines 370–385 do
explicitly test against the conjugated field, so they support the
intended sesquilinear interpretation but do not define a_rec in (4.1).

A sufficient local textual correction would be to define, in physical
coordinates and with bilinear boundary duality,

    a_rec^E(v,w)
      = integral_receiver (grad v . grad conjugate(w) - k^2 v conjugate(w))
        - <Lambda_T Tr v, conjugate(Tr w)>,

or equivalently `a_rec^E(v,w)=B_rec(v,conjugate(w))`, and use
`Re a_rec^E(u,u)` in (4.1). In dimensionless coordinates the mass is
one and the DtN is rescaled accordingly. There is no extra boundary
condition or artificial-cut energy term in this definition.

Repair size: **localized definition/conjugation correction plus a check
of the downstream weighted identity**, not a new mode, new geometry,
or new curvature theorem. The compactness argument in lines 313–330
then addresses the right quadratic energy: the limit is a zero-wall
outgoing filled-housing solution; compact mass and outgoing-minus-Laplace
terms vanish; the positive gradient/Laplace reference energy remains.
The common receiver contributes `exp(2B_h) Re a_rec^E(w,w)` in the
weighted identity. Under this explicit correction I found no further
defect in that argument. I have not silently edited the author packet.

Its importance is mathematical, although the correction is small:
(4.1) supports (4.3), which supports both the corrected Wronskian and
the normalized exit cell, and hence (6.3), (6.4), and the final source
law. A missing fact_id is a separate procedural status and is not the
reason this written chain needs correction.

**Whole-proof examination beyond that defect.** The following are
independent reading conclusions, conditional on the explicit receiver
energy correction where that estimate enters. They are not partially
accepted facts.

| Obligation and exact P location | Result of scrutiny |
|---|---|
| Geometry, lines 8–120 | Finite disjoint routes in three dimensions have positive clearance after smoothing; equal leading action uses the actual length a_p=ell_p. The mollified minimum enlarges fluid, leaves only two active constraints at each corner, and preserves the complete wall gluing. The genus m-1, material connectivity, and connection of cavity, tubes and own exterior are addressed. The six controls are protected from every channel and junction. |
| Complete cavity and complement, lines 122–195 | The l=1 first radial eigenvalue has exactly three angular modes. The l=0 eigenvalues lie on either side; l>=2 have strictly higher first radial eigenvalue. The ambient weak-limit argument retains all other cavity, channel and exterior modes. Its energy conjugation is correct here. |
| Six real controls at the actual root, lines 197–237 | The localized quadratic functions give an invertible Gram on Sym_3 even on one open patch. The actual outgoing derivative, rather than a second closed eigenvalue condition, gives the real root Re Z=t_h^2 A with u_h=O(h^3). Constants may depend on the finite design. |
| Original load, forcing and full Gram, lines 239–288 | The moment decomposition retains the complete volume forcing. Reciprocity gives b_h=4*pi*F_h(-d), with ordinary far-field columns. Conjugated energy gives Im Z=-k F_h^*F_h. Complex symmetry makes the entrywise imaginary part Hermitian, hence G_h is real symmetric. No port loads or cross terms are chosen independently. The complementary background has coefficient one and an absolute O(h^3) observation error. |
| Complete receiver and weights, lines 296–401 | The receiver is common to every mouth and includes the entire exterior. The fixed deficit mu/r_p-b_(p,h)>0 pays O(1/h) curvature errors. This is the location of the mandatory definition correction above. With it, the bounds have exp(-mu/h), with only a fixed multiplicative loss. |
| Corrected growing test, lines 403–492 | The actual relatively parallel tube metric is used. The transverse correction cancels the order r^-1 residual; its inverse is on the whole transverse complement. The Wronskian extracts the decaying first coefficient and cancels the reflected one. The error scaling is consistent; see the explicit check below. |
| Entire high tail, lines 494–530 | A fixed positive straight end collar permits a full sequence-space two-end estimate. The high incoming sequence has a spectral-gap exponential after normalization; reflected exit modes are retained for the cell. The length/radius expansion includes exp(mu beta_p). |
| Cells and physical prefactor, lines 532–628 | The entrance and exit equations use the complete disk/half-space energy spaces. The blowups retain the entrance linear background and full lift forcing. Exit uniqueness is applied after subtracting the prescribed growing component. The factor -q*eta/k^3 times r_p^3 is dimensionally consistent, and gives a_p^3, not an unspecified equal-action weight. |
| Same-root normalized estimates, lines 630–681 | Protected geometry makes the trace holomorphic on a fixed-space complex control ball of radius c*h^2. Its uniform L1 size is O(t_h), so Cauchy gives O(t_h/h^2); the actual root displacement O(h^3) costs O(h*t_h). This is the required relative estimate. It is not an absolute polynomial error divided by t_h. |
| Whole analytic observation norm, lines 688–727 | The complete harmonic addition bound and M_j <= C(L/a_*)^(j+1), with exp(sigma)L<a_*, give the actual bounded holomorphic kernel and tangential derivative. The norms used for the column maps are induced C^3-to-X or C^3-to-C0 operator norms. No function-valued Frobenius substitution occurs. |
| Actual target and margins, lines 729–814 | The accepted sphere continuation is used at its exact scope. The thin complete annulus has first Dirichlet eigenvalue at least 4k^2, proving independence of Re g and Im g. The transverse third profile supplies a nonzero orthogonal Gram entry. The optical identity follows from this same W and V, not prescribed independent Neumann data. |
| Quadrature and passive correction, lines 816–935 | Vector cell masses and small row perturbations give full Banach-operator convergence and distinct inner directions. The geometric beta values retain the a_p^3 factor. Both b and G change with the quadrature; rho_m corrects their actual optical defect. The full rank-two symmetric interpolation is valid. |
| Quantifiers and endpoint, lines 937–999 | The order is accuracy, then a finite design, then all sufficiently small positive h. No joint m/h uniformity or legal limiting obstacle is asserted. No exact second zero wall is inferred from approximation. |

In particular, the nontrivial curved transfer calculation is internally
more than a norm-resolvent analogy. With U=g^(1/2)w and
`chi=2*mu^2*(-Delta_D-mu^2)^(-1)_perp[(c.t)psi_1]`, radial symmetry
makes the right side perpendicular to psi_1. Substitution of
`V_+=exp(kappa_r*s)(psi_1+r*chi)` cancels

    exp(kappa_r*s)/r * [L_perp chi - 2*mu^2*(c.t)*psi_1].

All remaining residual terms are bounded after removing the
exponential. The physical weighted L2 bound in (4.3) is O(h^4) for
its square. Dividing the volume measure by r^2 gives
`||exp(kappa_r*s)U||_L2(ds dt)=O(h)`. Pairing with the corrected-test
residual and restoring r^2 gives O(h^3). The endpoint Wronskian has
coefficient `2*kappa_r*r^2`, of order h, so

    A_out*exp(kappa_r*ell) - A_inlet = O(h^2).

The inlet amplitude is O(h), giving relative O(h) when its leading
coefficient is nonzero. Zero components are handled by an absolute
normalized limit, without dividing by Y_a(xi_p). For the other incoming
modes, the complete two-end block yields a bound of the form
`C*h^(-N)*exp(-(sqrt(lambda_2)-mu)*s_0/(2r))`; polynomial trace losses
are harmless here because s_0 is fixed and positive. None of these
checks removes the need for the correctly defined receiver energy.

The finite passive correction also checks out on its own terms. For
`c0=(1,i,0)`, let `E_m=c0^*G_m c0` and
`rho_m=-Im(c0^*b_m)/(k E_m)`. The displayed quadrature bounds make
E_m positive and rho_m lie between 1/2 and 3/2. Then

    Im((rho_m*c0)^* b_m) + k*(rho_m*c0)^*G_m*(rho_m*c0) = 0,

and the derivative of the radial optical function at this root is
`k*rho_m*E_m >= k*E0/4`. The real/imaginary columns have smallest
singular value rho_m. The stated A_m formula therefore solves
`(A_m-i*k*G_m)c_m=b_m` using precisely the same finite load and full
Gram. The finite-dimensional Frobenius norm for real controls is not
being used as a substitute for a field-space norm.

**The exact possible downstream source interface.** Only after a
corrected complete source packet passes its whole native gate could
n36 cite the following as a source fact, and then only in its stated
geometry and target class:

1. The housing is the fixed sphere `C=B_((z1+1)/k)` and the reference
   cavity is `B_(z1/k)`. A fixed finite routed list, compact beta box,
   and six protected real controls produce entire legal CB materials.
   The real root is the same root in the receiving asymptotics and in
   the exact outgoing Schur system.
2. At that root, with `t_h=h^3 exp(-mu/h)`, the full columns converge
   as `t_h^(-1)w_h -> H` in the induced C^3-to-X norm and their ordinary
   far fields converge in C^3-to-C0. The limits are

       H_a = gamma sum_p a_p^3 exp(mu beta_p) Y_a(xi_p) P_(y_p),
       b_a = 4*pi*H_a^infinity(-d),       G = F^*F.

   The actual quantities satisfy `Z=t_h^2 A-i*k*G_h`,
   `b_h=4*pi*F_h(-d)`, `G_h=F_h^*F_h`, and `Z alpha_h=b_h`, with the
   complete complementary background retained.
3. If G is positive and `(A-i*k*G)c=b`, equations (6.5)–(6.7) bound
   the actual whole field by `V+Hc`. The bound contains the full
   aperture mass error, diameter times total variation, linked load
   error, and Gram error. For the candidate's target-adapted finite
   designs, `V+H_m c_m` approaches the specified complete target W
   on one fixed complex collar.
4. The packet's more general target clause still keeps this **fixed
   spherical housing**. It requires an actual same-p target continued
   to all of G_C, three real profiles, a positive full Gram, the
   rank-two optical compatibility/margin, and a compatible fixed
   observation space. It is not an arbitrary-housing theorem.

n36's stated housing is instead an inward parallel solid torus, with
major radius 32/k and minor radius 8/k-delta. Its compatible cavity,
complete receiver, Poisson kernel in a whole analytic collar, actual
target continuation, and profile margins are not supplied by the
spherical theorem. The new curved Wronskian is a promising local
ingredient for that reconstruction; it does not by itself transfer
the entire source theorem to the torus. This distinction is a scope
restriction, not an additional flaw in the spherical approximation.

Even the corrected source interface supplies convergence, not a
quantified nonlinear wall-repair budget: e_mass(h) in P line 648 tends
to zero without an explicit rate from the cell compactness argument;
constants may deteriorate with the finite design; and the six-coordinate
Cauchy estimate is not an inverse for arbitrary real changes of both
complete walls.

For the original pair, one still needs one finite design, one h>0,
and two distinct legal complete materials at positive separation,
with the actual original-plane residual vanishing on the entire
second wall. The first variation at a candidate has the full form

    D T(f,sigma) = v_f|Sigma + sigma * partial_N U_D|Sigma,
    v_f|partial D = -f * partial_n U_D,

with real f and sigma, the full outgoing solution v_f, and the same
actual retuning root if retuning is included. An inverse or joint-degree
argument must deal with its complete phase compatibility and zeros,
and compare its inverse, nonlinear, analytic-width and geometric
margins with the actual residual at that same positive h. None is
provided by finite passive interpolation or smallness in X.

For the specific spherical target, c9b870abbc056ca4 already rules out
a distinct exact enclosing zero wall. The prolate and oblate facts
retain only their stated strong-analytic axial neighborhoods. These
are countertests on an exact closure, not objections to the claimed
approximation and not general exclusions of toroidal targets. No
further sphere-root search, added chamber/port/mode, two-ground-cavity
task, or successor investigation is recommended or launched here.

Only this requested public report was written. No author packet was
edited; no new actor, gate, fact submission, mathematical computation,
private-memory access, fact/GM backing-file edit, Goal/model/account
change, external message, upload or publication occurred. The bounded
independent reading ends with this return.
