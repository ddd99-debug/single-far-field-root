# Source applicability and proof boundary

## Fixed local mathematical sources

The exact problem and input packet are authoritative. READ_LEDGER.json binds their bytes and the relevant historical files actually read. Full reading is distinguished from byte verification.

- R016 C001 was read in full for the complete-doublet winding theorem, actual disk source, source-versus-physical slope calculation, full complementary modes and zero-set limitations. No old circular certificate was rerun. None of its positive numerical lower bounds is a carrying input to the new geometry.
- R016 MAIN003 was read in full, repairing a truncated tool response with ranged reads. Its complete character exclusion and qualitative neighborhood remain scoped to its stated old family. They are not applied to the new cubic shear.
- R015 MAIN004 was read in full. Its exact body/conormal transfer, zero-extension signs and coefficient cancellation were personally reconstructed in PERSONAL_DERIVATION.md §4. These identities require a smooth strictly nested pair, both zero wall values, the actual original outer source and outgoing exterior response; all those hypotheses are retained when the identity is used. Its author status is unchanged.
- R016 REPORT, PROOF_INVENTORY and REVIEW_SCOPE were read in full. Historical EPERM was before evaluator launch and is not acceptance or mathematical refutation. New MAIN004 additions and C003 event evidence are not promoted.
- R001_FULL_SOURCE was read for the exact two-dimensional source/radiation normalization and same-original-plane scope. Its separate radiation-matrix theorem is not a premise of the present construction. R001_ERRATA was read; none of its older contact claims is used here.

## Primary special-function definitions actually opened

paper_id=NIST-DLMF; arXiv_id=not applicable.

- [10.2](https://dlmf.nist.gov/10.2), formula_ids 10.2.1 and 10.2.2: Bessel ODE and the complete J_n series. The series used is J_n(x)=sum_(j>=0)(-1)^j(x/2)^(n+2j)/(j!(n+j)!), for integer n>=0 and real x>0. It converges absolutely; termwise substitution verifies the ODE. Its absolute series gives the angular-tail inequality used here directly.
- [10.8](https://dlmf.nist.gov/10.8), formula_ids 10.8.1 and 10.8.2: integer-order Y series. The actual n=0,1 instances, expanded with H_j=sum_(l=1)^j 1/l and H_0=0, are included below. The general noninteger formulas are not applied.
- [10.5](https://dlmf.nist.gov/10.5), formula_ids 10.5.2 and 10.5.3: W(J_n,Y_n)=2/(pi x), W(J_n,H_n^(1))=2i/(pi x). The proof note was inspected, and the used identity is independently recovered from W'=-W/x and the small-x leading series. Thus it is not used as an unread paper black box.
- [10.17](https://dlmf.nist.gov/10.17), formula_id 10.17.5: opened as an outgoing-normalization crosscheck. No Olver asymptotic remainder theorem is imported; the required fundamental solution and far-field normalization are already fixed by the local problem. Its linked book proof was not inspected and no new bound is attributed to it.

The full integer-order n=0,1 computational series, with t_(n,j)=(-1)^j(x/2)^(n+2j)/(j!(n+j)!), are

    J_n=sum_j t_(n,j),
    Y_0=(2/pi)(log(x/2)+EulerGamma)J_0
         -(2/pi)sum_j H_j t_(0,j),
    Y_1=(2/pi)(log(x/2)+EulerGamma)J_1-2/(pi x)
         -(1/pi)sum_j(H_j+H_(j+1))t_(1,j).

Termwise differentiation of the first two n=0 series gives J_1=-J_0' and Y_1=-Y_0'. Substitution gives the two Bessel ODEs; J_0~1 and Y_0'~2/(pi x) fix the Wronskian constant. H^(1)=J+iY. These local checks are sufficient for the kernel split, Wronskian signs and the displayed numerical formulas. Their floating implementation is not an interval proof.

No external paper theorem, model consensus, uninspected literature claim, alternate physical illumination, point-source event or finiteness reproof is used. The primary-source browsing was permitted; the refused theorem-search service was not called.
