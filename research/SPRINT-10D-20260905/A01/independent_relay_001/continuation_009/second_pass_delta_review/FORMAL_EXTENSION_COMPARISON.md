# Minimal full-text comparison: native formal extension versus retained M48/M49

This is an additional comparison in the same bounded task. It does not
modify the native files, rerun their scripts, or submit a verifier.

## 1. Exact source version and reading boundary

The complete native source is

    .runtime/generation/results/relay001/continuation_009_second_pass/FORMAL_EXTENSION_ATTACK.md

Its byte-exact snapshot, read in full, is

    FORMAL_EXTENSION_ATTACK.snapshot.20260909T001249824Z.md
    captured UTC: 2026-09-09T00:12:49.8246663Z
    source last-write UTC then: 2026-09-09T00:07:57.7685890Z
    bytes: 18264
    SHA-256: 0df4261b47058a1e82128178be44b4d324504f231e7c2ec7946f6302130b7566

The relevant complete retained mathematical texts reread here are:

- [F1] continuation_008/third_order_attack/FINITE_ORDER_REALIZATION.md,
  all seven sections. It is the initial complete proof in
  continuation_008/verification/M48_finite_order_realization_and_entire_space_countertests/proof.md.
- [F2] continuation_008/entire_continuation_attack/PROOF.md,
  all seven sections, and LINEAR_SCALE_DIAGNOSTIC.md in full.
  Both occur as complete accompanying files in that M48 packet.
- [F3] continuation_008/log_radius_inverse_test/PROOF.md, all six sections,
  and FRECHET_INVERSE_COUNTERMODEL.md, all five sections. These are the
  corresponding complete main/model texts in
  continuation_008/verification/M49_log_radius_inverse_and_scope/proof.md.

EMBEDDED_SOURCE_BINDING.json records exact normalized contiguous containment,
locations and source-byte hashes in those two complete packets. It distinguishes
reading the complete relevant mathematical proofs from mechanically hashing
their entire packets. This comparison did not reread or replay every unrelated
appended proof, JSON table or certificate in the 533337-byte M48 package.
It uses no verdict as a substitute for a proof and does not recertify the
canonical seed's entire transitive certificate chain.

## 2. Main recursion: the canonical result is already covered

The native theorem conditions on a first-order seed and proves that it extends
to all formal orders, with actual finite-truncation boundary errors and a
subsequent fixed-domain far-field estimate. The complete retained F1 already
proves the following stronger canonical realization conclusion:

For every fixed N, keeping the actual canonical first coefficient and the
already selected second and third coefficients, one can choose further real
analytic radial coefficients and entire Helmholtz incident coefficients so
that the actual full scattered far fields differ by O(epsilon^(N+1)) in
every fixed C^m norm. Every outgoing coefficient is an actual field on
all r>0. The proof gives a uniform inverse for each fixed N and converts
the whole boundary residual into the actual far-field estimate. F1 also
records endpoint-preserving finite incident polynomials, expressly without
control of the obstacles at epsilon=1 or a common analytic path for all N.

Thus the native conclusion does not discover or newly remove a finite-order
obstruction for the canonical seed. Its main calculation is already present,
with the same exact load and resonance mechanism, in F1.

| Native calculation | Complete retained counterpart |
| --- | --- |
| Delta_l vanishes exactly at l=1, with the large-l lower bound (b/a)^l/[8a(2l+1)] | F1 Section 3, including all finite degrees and the same constant |
| Positive finite Hankel-square polynomial and phase comparison | F1 (3.1)--(3.7); F1 additionally derives normalized fixed-radius limits from a finite-sum dominated-convergence argument |
| Two-trace Cramer solution, A geometric and B factorial-square | F1 Section 4, (4.1)--(4.5) |
| v=(A+iB)j and s=-iBh, globally entire regular part and outgoing common field | F1 Section 4, including inward collars and the fixed-sphere radiation identification |
| True moving-shell flux at the first uncancelled order | F1 Section 5, especially (5.1)--(5.4), with the explicit complete load (5.2) |
| All degree-one compatibility has one real missing condition | F1 (5.3)--(5.5); F3 Section 2 |
| Real quadratic correction on one boundary, leaving the other fixed | F1 (5.5), in the Psi, conjugate-Psi and t basis |
| Finite-order residual gives actual approximate scattering | F1 Section 6, with the full pulled-back inverse and trace-to-far-field estimate |
| No N-uniform estimate or exact nonzero-parameter pair follows | F1 Section 7; F2 and F3 give specific nonlinear-space countertests |

The native matrix right inverse is a different coordinate presentation of
the identical rank-five real map. Indeed if
c=delta_+(e_x+i e_y)+delta_-(e_x-i e_y)+delta_0 e_z, then

    c_x-i c_y=2 delta_+.

Its condition Im(c_x-i c_y)=0 is exactly Im(delta_+)=0. The native
fourth-moment expression

    P_1(Psi theta^T A theta)
       =[((tr A)I+2A)(e_x+i e_y)/5].theta

agrees with the old coefficients 4/5 and 2/5. For its explicitly constructed
real symmetric M, A=(5M-(tr M)I)/2 has tr A=tr M and therefore
((tr A)I+2A)/5=M, so its advertised right inverse is correct.
This is a useful independent derivation, not a new compatibility condition.

## 3. Two literal scope differences must not be erased

It would be inaccurate to call every native quantifier identical to F1.

First, native conditions on ANY appropriate first-order seed and permits
new choices already from order two. F1's stated theorem fixes the canonical
seed and preserves specified coefficients through order three. Its induction
is reusable, but that reuse is different from claiming that F1's literal
statement quantifies over all seeds.

Second, native uses the full A1 coefficient class

    |F_lm|<=C B^l/l! uniformly for all |m|<=l,

without a finite azimuthal-band condition. F1's induction is stated in a
finite-azimuthal-band algebra. F2 proves all-m A1 implies global angular
holomorphy; F3 already treats the full all-m supergeometric angular space,
its linear radial inverse and exact nonlinear flux. These existing results
cover the relevant linear/flux mechanisms, but F1's stated recursive theorem
does not itself assert the all-m extension.

The native extension of the angular algebra is legitimate. For completeness,
a degree-n product coefficient is bounded by

    C sum_(l+j>=n) (1+l+j)^M B_1^l B_2^j/(l! j!)
      =C sum_(s>=n) (1+s)^M (B_1+B_2)^s/s!
      <=C' H^n/n!.

To verify the last step, absorb (1+s)^M into a fixed geometric factor and
use sum_(s>=n) C0^s/s! <= e^C0 C0^n/n!. All-m multiplicities and harmonic
suprema contribute only a fixed polynomial factor. Rotation derivatives
preserve degree and cost polynomial powers of l. Fixed radial derivatives
also cost only finite shifts and polynomial factors under the j/y bounds.
Thus the stated class survives each finite induction step.

For the entire regular part uniformly in m, the plane-wave integral for
j_l(r)Y_lm has no Taylor terms of degree below l by harmonic orthogonality.
On each complex spatial compact its absolute value is therefore at most
C_K K_1^l/l!, uniformly up to polynomial normalization factors. Summing
2l+1 modes and the geometric regular coefficients is harmless. This checks
that the absence of a finite azimuthal band is not hiding a convergence
failure in the native two-trace lemma.

These are a modest conditional general-seed/all-m extension relative to
F1's literal theorem. They do not strengthen the already realized
canonical finite-order trajectory or establish a common convergence
radius, a smooth all-order trajectory, or exact equality.

## 4. The escaping-source example is different and mathematically valid

The precise native construction does not occur in the complete F2/F3 texts
compared here. F2 uses actual outgoing monopole boundary composition to
produce complex angular poles, excessive log-radius growth and zero radius
in fixed weighted entire norms. F3's Lambert model has an identity inverse
but is explicitly not a Helmholtz equation.

Native instead keeps every Taylor coefficient a globally entire spatial
Helmholtz solution and keeps the zeroth coefficient exactly the original
plane. This preserves an additional relevant condition in the method
countertest. The following independently checks the complete claim.

Put z=x.d, q=x.x (bilinear on complexified space), and take the holomorphic
germ at t=0 of

    s(t,x)=(1+2tz+t^2q)^(1/2), s(0,x)=1,
    F(t,x)=exp(ik(s(t,x)-1)/t)/s(t,x).

On each fixed complex spatial compact, choose |t| so small that
|2tz+t^2q|<1/2. The chosen root is analytic, s-1 is divisible by t,
and all apparent t=0 singularities are removable uniformly on the compact.
Its Taylor coefficients V_n are finite polynomial expressions in x times
exp(ikz). For real positive t on the corresponding near-origin region,

    F(t,x)=exp(-ik/t) exp(ik|x+d/t|)/(t|x+d/t|).

This solves the exact Helmholtz equation away from -d/t. Differentiating
the analytic germ proves (Delta+k^2)V_n=0 on every compact, hence globally.
Thus each V_n is entire on C^3 and is a genuine Helmholtz coefficient.

On the real line x=z d, the branch as a t-germ is s=1+tz. Therefore

    F(t,z d)=exp(ikz)/(1+tz),
    V_n(z d)=(-z)^n exp(ikz).

At x=-R d the scalar Taylor radius is exactly 1/R. Since R is arbitrary,
there is no common positive analytic Taylor radius for a globally defined
field family with these coefficients. For each fixed positive t the
continued real-space germ is singular at -d/t, with nonzero coefficient of
1/|x+d/t|. The complement of that point is connected, so a globally smooth
Helmholtz replacement agreeing near the origin would agree by unique
continuation throughout the punctured space and would be unbounded at that
point. That is impossible.

The axial equality s=1+tz is used only as a germ near t=0 for each fixed z.
It need not and must not be interpreted as the positive radial root on
both sides of the escaping source at a fixed t. With this branch scope,
the native radius and pole arguments are sound.

This example is an additional exact inference countertest in the compared
set. It has no obstacle pair, and its nonzero-t field is deliberately not
an entire incident field. It does not prove that the actual canonical
recursion diverges.

## 5. Consequence for the proposed next investigation

Neither native nor retained arguments assert the existence of one C-infinity
parameter family with all desired formal jets, Herglotz incidence at each
nonzero real parameter, and far-field difference flat to every order.
Such an assembly would be a genuinely different next statement.

The escaping-source example excludes automatic analytic Taylor realization.
It expressly does not exclude a smooth realization with flat modifications.
Conversely, even a successful smooth Borel assembly with flat far-field
difference would not give exact far-field equality: a nonzero smooth
function can be flat at zero. The subsequent flat-to-exact step requires
additional information. No result of that kind is claimed in this review.

For the original fixed-plane problem, neither all finite truncations nor
a hypothetical flat approximation changes the need for an exact admissible
pair with the coefficient-one plane, or a proof excluding all such pairs.

## 6. Disposition

The canonical finite-order recursion, rank-five correction, full radial
range and actual fixed-N far-field conclusions should be labeled overlap
with the complete M48 mathematical proof. The all-m/general-seed quantifier
is a limited extension, with the all-m linear/flux framework already
available in M49. The escaping-source formula is a distinct useful exact
countertest preserving coefficientwise entire Helmholtz structure.

These distinctions give no reason to repeat an entire canonical finite-N
verification. If separately retained, the new formula and its exact
analytic-versus-smooth scope can be checked as a small method lemma.
No native check, Git action, B action, numerical replay, or source edit
was performed for this comparison.

