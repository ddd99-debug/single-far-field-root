# N55 audit of the achieved scope

1. Same start: all objects come from one affc tau0 initial design.
   The h limit is a proof about selecting that initial scale, not
   a later h reselection or iteration. No R27/N54 instance is glued in.
2. Physical normalization: fixed k,d and coefficient-one p. Complete
   own fluids, inner walls, volume forcing, original load, full FF4,
   Gram cross terms and all three coefficients remain.
3. Strain is fixed before success. Both whole bodies move. The
   geometry test proves loss of circular-torus symmetry only.
4. Raw/normalized distinction: bounded raw w_dot and v_dot do NOT
   imply bounded normalized derivatives. Only theta_h^2 times the
   literal physical tangent is passed to a limit. All four terms
   in (P4.1) are paid, including the actual outer derivative.
5. Sign test: residual is U_B-U_D. Therefore its exact derivative
   is +E_D(q_D f_D)-E_B(q_B f_B). Its leading detuning term is
   +H M^-1 Q_str c/theta_h^2, while U_dot_D has the negative sign.
6. Center-translation test: the R0 term in V.n_K is odd and has
   zero Schur integral. The nonzero term comes from strain.
7. Full-mode test: Q_str is a 3-by-3 matrix obtained after solving
   the full complementary problem. It is not the scalar response
   of a chosen mode. Its negative definiteness ensures Q_str c!=0.
8. Radiation test: the lower bound uses the COMPLETE ordinary
   far-field Gram, multiplied by 4pi for the actual X norm. It
   gives a lower bound on the identified vector, not on every
   control direction and not by reversing an inverse upper bound.
9. Initial-scale quantifiers: kappa_* is fixed before n,h. The
   convergence threshold may depend on the final finite design.
   The negative conclusion covers every sufficiently small h at
   that n; it does not cover every isolated larger h.
10. Compensation test: preserve theta_h^-2 Re S_h with the same
    frozen reference moments and all six actual equations. Its
    velocity is real and has a nonzero, generally order-one,
    fixed-design limit. The compensated geometry is stated
    separately. The affine geometry is not used as its geometry.
11. Countertest of overreach: after compensation Re S_dot=0, so
    the literal theta_h^-2 lower bound disappears. This explicitly
    prevents using the literal result as an all-control no-go.
12. Compensated upper bound: C_n/theta_h is only an upper bound.
    There is no sign or residual-relative lower bound for Xi_h.
    An exact finite-h cancellation by additional real controls
    remains possible and unproved.
13. C0 derivative countertest: epsilon sin(t/epsilon^2) preserves
    the initial value and converges uniformly to zero but has
    unbounded derivative at zero. This is a logical diagnostic,
    not a physical counterexample. Neither affc nor 428 C0 error
    is differentiated. No derivative claim from N52 is used.
14. Geometry: all channels are transported ellipses in the literal
    path. The protected tuning map is identity near the channels,
    mouths and housing. Full reach, gap, maps, normals, area and
    finite regraphs are charged by actual formulas. No Gevrey or
    transverse-conormal condition unused by this probe is imposed.
15. Endpoint scope: no finite relative field path, new U_Bt deep
    continuation, finite escape theorem, H input/reentry, exact
    second zero wall or equal-FF4 pair is claimed.
16. Correctness status: all new mathematics is AUTHOR_UNVERIFIED.
    No new lemma is used as a fact downstream. Current accepted
    428 status is acknowledged; historical N54 files are untouched.
