# Root 19:51: a complete formal row preprocessing for the new logarithmic load probe

AUTHOR DERIVATION, UNVERIFIED. Conditional on the full fixed-gap leading
symbol established in X21/FULL_LOG_LOAD_PROBE.md, itself UNVERIFIED.
No new actor, origin, physical source, frequency, geometry or review.
This is advice for the original main's existing X continuation.
It neither resumes the rejected raw quadratic envelope nor establishes
an analytic bound, convergence, divergence, or general uniqueness.

## 1. The exact object and its phase normalization

Use the full derivative Lcal and its TWO-character-eliminated resonant
operator Lscr from X21's post-terminal probe. Fix the same EXISTING
(q,sigma), with m fixed, and work on positive resonant excess degrees
s=3,6,... and the actual angular offset cone. Do not replace Lscr by
its displayed top coefficient. It retains S/J, both character feedbacks
and the whole formal canonical background.

Lscr raises resonant excess degree by at least3. For output degree v
define the diagonal phase operator

    (Theta w)_v=exp(-i(v-3)alpha) w_v,

and set Rcal=Theta Lscr, y=Theta w. Thus Lscr x=w is EXACTLY
Rcal x=y. Theta is a unit modulus operation on real angular norms;
no shifted bottom compatibility is dropped.

The probe asserts, at gap3j and on every fixed finite set of input
offsets,

    Lscr_(s+3j,s)
      =exp(i s alpha)[(iD)^j-(-iD)^j]s^j/j! * I
                                           +O(s^(j-1)).       (1)

Its printed display states the action on offset0. The extension to a
fixed finite offset set uses the SAME argument: m plus that offset
is fixed, all angular differential costs at a fixed gap are bounded,
and the top wall-displacement coefficient is angular-independent.
This extension needs to be checked together with the unverified probe,
not promoted from its printed scalar conclusion by assumption.

Since exp(-3i(j-1)alpha)=eta^(j-1), normalization gives

    Rcal_(s+3j,s)
      =[(iD)^j-(-iD)^j]s^j/j! * I+O(s^(j-1)).            (2)

For odd j the extra eta power is1; for even j the displayed leading
coefficient is0. Both alpha values and both leading signs are retained.
In particular

    Rcal_(s+3,s)=2iD s I+O(1),
    Rcal_(s+9,s)=-i D^3 s^3 I/3+O(s^2).                 (3)

All constants may depend on q, gap and the fixed finite offset set.
This is NOT a uniform-in-gap or full-cone analytic estimate.

## 2. A source-preserving cancellation, not deletion of a row

For any operator R raising degree by at least3 define

    Psi(R)=2 arsinh(R/2)/R
           =I-R^2/24+3R^4/640-5R^6/7168+...,
    Acal=Psi(Rcal) Rcal.

This is a FORMAL operator series. At every fixed output cutoff only
finitely many powers contribute, so it is defined without an analytic
functional calculus. Psi has constant term I and thus a unique formal
unit inverse. The EXACT equation equivalence is

    Rcal x=y  <=>  Acal x=Psi(Rcal)y.                    (4)

Every composition uses the complete noncommuting coefficient operators
in their actual order. No angular differential factor is commuted
through a coefficient, and no forcing is set to zero merely because
the canonical base solution is homogeneous. Once the earlier S/Schur
forcing and bottom conditions have been retained, (4) is just a unit
lower row operation on that resulting system. All original bottom
conditions remain separate, and the final delayed residual must still
be carried through its actual three-degree shift.

The first nontrivial exact truncation is

    Acal=Rcal-Rcal^3/24+O(degree shift15),
    y_new=y-Rcal^2 y/24+O(degree shift12).                (5)

For input s and output s+9, only three gap3 factors can enter Rcal^3.
Using (3) at the shifted indices s,s+3,s+6 gives

    (Rcal^3)_(s+9,s)
        =(2iD)^3 s(s+3)(s+6)I+O(s^2)
        =-8iD^3 s^3 I+O(s^2).

Its coefficient -1/24 contributes +iD^3 s^3/3 and cancels the
displayed cubic term in (3). The residual at that gap is O(s^2);
nothing says it vanishes. After the delayed diagonal inverse an
O(s) load may still remain. Formula (5) explicitly gives the source
correction that a homogeneous-only cancellation would miss.

## 3. Why this cancels the entire top fixed-gap family FORMALLY

Here is the filtration argument, avoiding a claim of convergence.
Represent the leading coefficient at gap3j by its homogeneous
polynomial degree j in the large input s. For any fixed total gap,
there are finitely many compositions. A shifted factor (s+c)^j has
the same degree-j leading term as s^j. The leading coefficients in
(2) are scalar angular-independent multiples of I, so their leading
symbols compose by ordinary multiplication; all ordered angular
effects and at least one lower-degree factor enter lower powers.

Consequently the leading-symbol generating series of Rcal is

    r(zeta)=2 sinh(iD zeta).

Applying the coefficientwise FORMAL series to that leading-symbol
identity gives

    2 arsinh(r(zeta)/2)=2 arsinh(sinh(iD zeta))
                      =2iD zeta.                       (6)

The last identity is the formal inverse-series identity at zero,
not a global assertion about complex branches. Thus conditional
on (1), the full preprocessed operator has

    Acal_(s+3,s)=2iD s I+O(1),
    Acal_(s+3j,s)=O_(q,j,finite offsets)(s^(j-1)), j>=2. (7)

This removes ONE highest power at each higher fixed gap, including
the entire odd family in the probe. It is not the previously
refuted assertion that all raw or right-reduced rows are quadratic.
The bound in (7) still has an exponent increasing with j; its
constants have no control as j grows. This calculation therefore
does not close the target analytic majorant.

## 4. Actual nonlinear residual and the first unpaid step

The operator above is the linearization at the ACTUAL formal zero
after both nonresonant characters have been eliminated. Applying
Psi to this linearization alone does not prove a bound for the
nonlinear canonical coefficients.

If one uses the degree-raising derivative Rcal(f) of a normalized
nonlinear residual G(f), a possible formal nonlinear preprocessing
is G_tilde(f)=Psi(Rcal(f))G(f), wherever this degree filtration is
established. It preserves zeros because its left factor is a unit.
At a zero its derivative is Psi(Rcal)Rcal; away from a zero the
additional derivative of Psi multiplied by G must be RETAINED.
This is a proposed continuation, not a proved analytic map estimate
or an independently accepted nonlinear theorem.

A useful next calculation is the complete s+9 remainder after (5),
including all finite-q/angular/background/source terms, and then a
uniform bound on the resulting ordered all-gap series and its
transformed source. Alternatively one can test whether the full
nonlinear signed residual supplies the same compensation without
taking absolute values too early. The operator Psi(Rcal) may itself
lose analytic radius uncontrollably. No estimate for it or its inverse
has been proved here. Its exact formal existence does not buy an
analytic inverse or a common canonical-axis ball.

The native accepted supplied-data theorem3a277d1db76a1842 remains
valuable but does not supply this row-operation bound. The unverified
fixed-q large-excess probe and MAIN11's fixed-excess large-q compactness
remain distinct regimes. The physical/general-geometry consumers and
N/X/CB/SC are unchanged OPEN. N24 retains the original main's one
whole review slot; no second call is requested by this advice.

## 5. Explicit same-state right-normal-form limitation (added 20:03UTC)

After reading MAIN16 completely, root independently reread the actual
accepted d4f96bc7e23da36d statement part1 and its proof's right-division
uniqueness and Schur output-parametrization argument, not only a summary.
The following limitation is now part of this note.

For the SAME resonant state, write the normalized delayed system as
E=(I-Z)(Dcal-R), with monic second-order diagonal Dcal and right remainder
R of angular order at most1. The conjugated arcsinh row operation M is
unit lower differential. Its ENTIRE equation is

    E_new=M E, F_new=M F.

The accepted uniqueness mechanism gives exactly

    R_new=R, I-Z_new=M(I-Z),
    (I-Z_new)^(-1)F_new=(I-Z)^(-1)F.

At the first differing gap, a remainder of order<=1 cannot equal a
nonzero differential quotient times a monic order2 pencil. Induction
fixes every gap. The delay's bottom compatibility remains separate.
Thus Section3's formal raw leading-symbol gain DOES NOT improve the
canonical right-reduced recurrence or fully reduced forcing in the same
state. That gain must not be reported as canonical source cancellation.

A possible analytic estimate on unreduced signed equations, or the
actual nonlinear change h=F z^q exp(qf) together with MAIN15's complete
off-solution boundary residual, requires independent estimates. Neither
is supplied by a formal left unit. This narrows the useful next question
to the full signed state/source transformation and its genuine analytic
norm, rather than repeating a raw coefficient cancellation. The existing
X22 task already asks that question; no new assignment is requested.
This application remains UNVERIFIED, with accepted d4 cited only in its
exact right-normalization scope. No new fact acceptance is claimed.
