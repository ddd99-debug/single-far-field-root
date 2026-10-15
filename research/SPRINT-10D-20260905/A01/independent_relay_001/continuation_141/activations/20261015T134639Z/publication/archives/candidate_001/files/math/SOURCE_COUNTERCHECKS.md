# C141 source-specific counterchecks and derivation audit

These are author checks, not independent review or accepted predecessor
extensions. They distinguish rejected inferences from a false target theorem.

## C140 axial response versus the new joint response

C140's accepted response and its actual bound candidate use m=0. Copying
its lift constant to all m would omit the positive energy term
f integral chi^2 m^2/P. For every nonzero m this is generally nonzero.
The new proof retains it and uses m^2<=Lambda with the fixed factor
P(x0)^-1. Both the compact spectral gap and potential norm are uniform in
m, so their compressed-resolvent proof is reconstructed on every m-sector.
All 2n+1 orders are explicitly counted in (5.3), including m comparable to n.

C140's Lemma 5.2 is different: its exact statement is an abstract curve
lemma and may be reused once its actual assumptions hold. They are proved
afresh on each ruling, with the h(z) phase retained and line-dependent
constants. The proof uses its nonzero cut cost and floor 1; it does not
copy the older sphere's zero-at-center envelope.

## MATH_NOTE: outgoing construction and normalization

The suggested weighted associated-Legendre route works after the exact
normalization in PROOF §3. In the author's convention

    w_l=sqrt((2l+1)(l+M)!/[2(l-M)!]), J_l=i^l w_l h_l(qz).

The coordinator's w_l includes i^l and omits 1/sqrt(2). This is a common
nonzero scalar independent of l, so both conventions have exactly the
same ladder recurrence. The new proof's endpoint constant matches its
own E_l normalization, rather than mixing the conventions.

The complete algebra was checked for arbitrary l,M: the lower factor
(l-M) and weight ratio give +i alpha_l; the upper negative coefficient
and phase ratio -i give +i alpha_(l+1). The lower term is absent at l=M.
The g_M conjugation retains both 2M/z in the first derivative coefficient
and -M(M+1)/z^2 in the zeroth coefficient. Squared finite-case diagnostics
alone cannot establish these signs.

For fixed M the factorial weight has polynomial growth in l, but this is
not a joint bound. At l=M it equals sqrt((2M+1)(2M)!/2), already much
larger than a fixed polynomial in M. Accordingly the fixed-M growth is
used only in the individual analyticity proof (3.8); it is never used
as a uniform multiplier when summing n,m. The actual fixed inverse and
normalized compact-circle estimate (4.6) supply that missing uniformity.

The nonzero outgoing constant is proved by the entire reduced angular
factor and its endpoint Taylor recurrence, not by assuming a DLMF
normalizing sum is nonzero or by dividing by a physical a_nm. The exact
outer series is single-valued, so the generator of pi_1(Omega) fixes the
outgoing germ. This proves the needed continuation without assuming all
radial solutions or individual endpoints have trivial monodromy.

## MATH_NOTE and the same-line sharp issue

The proposed order of operations is essential. A concrete counterexample
to commuting restriction with coefficient reflection is

    omega0=e3, d=e1, ell=e1+i e2,
    omega(mu)=e3+mu(e1+i e2), F(omega)=omega2.

This line lies in Q and mu=d.omega. Full Fsharp=F, so
Fsharp(omega(mu))=i mu, while (F restricted to this line)^sharp=-i mu.
Thus they are not the same function. This is an algebraic counterexample
to a tempting intermediate identity, not an obstacle counterexample.
The new proof defines full Wsharp on Omega x Q first and restricts it
to the same selected line as W.

## COORDINATOR_RULING_AUDIT_001

Actually read and checked. The dimension count is correct provided H is
shown to be the full smooth local hypersurface {W=0}. The new proof
complexifies both real wall parameters and proves this equality by dW!=0.
If W_z=0, a transverse ruling produces a curve with z a genuine local
parameter. If W_z!=0, both rulings produce graphs z(mu). The compact-curve
law acts on each complete common germ. Applying this pointwise on an open
regular patch, rather than only at one point, forces z constant there.
The exceptional omega=±d coordinate curves and Sigma are treated by
closedness, dimension and density, not by requiring uniform line constants.

## COORDINATOR_UNIFORM_ANGULAR_002

Actually read and checked. The complex addition identity is correct when
the second polynomial variable is coefficient-reflected and evaluated at
bar(omega). The new proof supplies its real-form continuation and derives
the required Legendre integral bound from the generating function. Its
actual-plane coefficient estimate uses Taylor orthogonality directly,
avoiding any need to import a Bessel plane-wave expansion. The physical
extra m^2/P term and scaled-state lower-left entry agree with the note.

## COORDINATOR_EXACT_RECURRENCE_CHECK

Actually read: 144 supplied integer cases concern squared ladder magnitudes,
with the phase signs expressly left to analytic algebra. The record also
reports a general conjugation numerator cancellation and an unavailable
SymPy import. No diagnostic is relabeled an independent review or an
all-index proof. This author did not run numerical scattering or a scan.
The new proof derives the all-index identities explicitly.

## C048: the axial label is not widened

The original S(A) fixes the third axis to the incident d. Its actual
request/return was read and byte-bound. C141 does not cite that statement
with changed direction quantifiers. Instead Lemma 8.1 reconstructs the
all-m energy, finite continuation and integrable-potential estimate using
two complete confocal zero walls. It uses only |exp(ikd.x)|=1 for real d;
neither axisymmetry nor a nonzero individual coefficient is needed.

## Source and scope conclusion

No counterexample to T_pro_all was found or claimed. No actual native
rejection of a C141 proof occurred in this author lane. The unaccepted
research notes are explanatory contributions whose mathematics is rebuilt
in PROOF.md. Missing source evidence, insufficient estimates, and false
intermediate identities are recorded separately from the target theorem.
