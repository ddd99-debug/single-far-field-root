# A03 internal audit

This is AUTHOR self-audit, not independent checking or native verification.
No new fact is asserted accepted.

1. Normals and jumps. Material normal nu is the negative inner-fluid
   normal. For zero extension of a nonzero-trace field Z,
   L Z^0=1_G LZ+(partial_nu Z)delta+div(nu Z|Gamma delta).
   For Z=-P(nu_z rho), this gives exactly both terms in (5.3a).
   The decomposition div(z_T rho delta)=div_Gamma(z_T rho)delta
   supplies -H^curv nu_z rho, with the stated sign.

2. Source sign. L S=-Id, W_i=p-S mu_i, L W_i=mu_i. With a compact
   cutoff a, S L(aW_i)=-aW_i. These signs give the minus in (5.4),
   the E cancellation in (5.5), and the plus in (5.2).

3. Physical h=1 check. When h is one on the complete wall, C_i(hq_i)=0,
   Z=-v_i and T S mu_i=-v_i^0. This is exactly the original source.
   Off-wall extensions of h cancel from the boundary correction.

4. Phase h=1 check. For b_i the corrected source is C_i b_i=r_i^I;
   it cannot be set to zero. The identity becomes
   T S(b_i delta)=-P_i(nu_i b_i)^0+S(r_i^I delta).
   In material, S(r_i^I delta)=T P_I; in the own exterior it supplies
   the Poisson response to T P_I. The same correction is recovered
   independently from the universal distributional C_i formula.

5. Two different signs. The selected own-response trace has omega=(1,lambda)
   and common-E adjoint test V_1+lambda V_2. The original B's imaginary
   source has signs (1,-lambda); for lambda=-1 it is a sum. The current
   formulas do not identify these arrays.

6. Hermitian factor two. With q=a_i+i b_i after the fixed phase rotation,
   -2 Im<a q,H b q> is -2 times the real-phase skew. The C_i normal
   contraction is minus that skew, proving (5.3b) with factor +2.
   Its curvature, -ikd and h r_i^I terms all cancel by ab=ba. They do
   not cancel in the different two-variable cross-wall potential.

7. Complete source/optical check. For the original actual q_i and real h,
   the C_i formula and outgoing flux identity give exactly

   Im integral_Gamma_i h conjugate(q_i)nu_i.C_i(h q_i)
    =-k integral_Gamma_i h^2(d.nu_i)|q_i|^2
     -gamma_k sum_r ||F_(P_i(h(z_r.nu_i)q_i))||_2^2.

   At h=1 the left side is zero, and the sum of the three derivative
   columns yields the accepted force identity. Polarizing in two real
   weights controls their symmetric combination; the antisymmetric
   imaginary difference is (2.7). Thus the positive outgoing norm is
   not an unsigned source bound for the selected skew. This is only
   an internal consistency check, not a new positive-Gram deliverable.

8. Outgoing conjugation. P_sharp=conjugate(p)-i beta_k int e^(-ik theta.x)
   conjugate(F(theta)) follows from S-conjugate(S)=2i Im S and the
   actual source Fourier sign -F. Both the forward plane term and the
   radiation term in (7.3) were retained before the skew cancellation.
   The field T P_I is entire but need not be outgoing; the compact
   h E_i^I and the normal h r_i^I are distinguished.

9. Low n, zero cases. The source-free-extension argument checks n=2
   explicitly, rather than using a false separation of frequencies 1
   and -1. Zero conormals are never divided out. Zero/proportional
   primitives make the exact selected skew zero. The all-zero C0/C1/C9
   branch is not identified with primitive vanishing or discarded.

10. Domain and tails. w_R is compact H^1 from the accepted relative
    source theorem. No product of two intersecting surface delta
    distributions is used in (5.1). All remaining products are volume
    L2/H1 pairings with smooth compact multipliers. H uses each own
    field. Full Lambda/Poisson/Green kernels retain low frequencies and
    smooth global terms, and no smallness is assigned to them individually.

11. Normalization. The original B logarithm remains the two cross blocks
    (6.2), with cancellation of its signed diagonals. Ordinary full
    continuity gives epsilon^(n+m), not epsilon^(n+m+2). The auxiliary
    FF kernel is full and smooth, yielding epsilon^(j+1) for the actual
    odd phase density. No uniform near-field-to-radiation bound is proved.

12. Scope. All uses of ca96/aa913 retain their exact entrance. edce is
    used at its one-obstacle scope. ccec contributes only its explicit
    one-obstacle patch-source conclusion. No nested geometry, third
    angle, material PDE continuation, deformation within a matching
    set, or extra measured incident column is used.

Unresolved review obligations: every NEW claim is still author-only;
a fresh reader should check the distributional C_i source and kernel
classification, the four-term identity (5.1), the phase correction and
its selective cancellation, and the scope of the fixed-geometry norms.
The missing target estimate is not a proof gap hidden behind a claimed
uniqueness result; uniqueness is explicitly not concluded.
