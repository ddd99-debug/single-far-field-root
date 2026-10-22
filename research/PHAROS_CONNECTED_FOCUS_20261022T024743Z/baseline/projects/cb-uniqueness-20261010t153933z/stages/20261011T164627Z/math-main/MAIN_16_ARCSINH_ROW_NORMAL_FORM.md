# Main16 — arcsinh preprocessing and the unchanged canonical right remainder

2026-10-11 19:57UTC. MAIN SYNTHESIS, UNVERIFIED as a new application.
No new worker/review. Full ops1951 advice read and compared with the EXACT
accepted d4f96bc7e23da36d statement part1 and proof's uniqueness/Schur argument.
This note accepts neither the unverified high-excess count nor convergence.

## 1. Checks of the operator advice

For the full resonant derivative Lscr, output phase
Theta_v=exp(-i(v-3)alpha) changes its gap3j leading phase by
exp(-3i(j-1)alpha)=eta^(j-1). This is1 for odd j; for even j the proposed
top coefficient vanishes. Thus the operator advice's leading normalization
is consistent for BOTH alpha values, conditional on the probe's extension
from offset0 to every fixed finite offset set. That extension is an unpaid
check until made by an author/verifier; it is not a full growing-cone estimate.

Rcal=Theta Lscr raises degree by3. The formal unit

    Pcal=Psi(Rcal)=I-Rcal^2/24+3Rcal^4/640-...,
    Acal=Pcal Rcal

is well-defined at each cutoff, in its exact noncommuting differential order.
The equation changes from Rcal x=y to Acal x=Pcal y, not to Acal x=y.
Three gap3 factors give -8iD^3s^3 at gap9; multiplying by-1/24 cancels
-iD^3s^3/3. The source correction -Rcal^2y/24 is essential. This checks
the advertised principal cancellation without asserting an analytic norm.
All-gap leading-symbol inversion removes one highest power only, with no
control on its lower powers or their dependence on the gap.

## 2. Transport to the actual normalized delayed rows

There is a further constraint from accepted d4's right-normal-form theorem.
Suppose the full delayed log derivative has been normalized on the same
resonant STATE into a differential matrix

    E=Dcal-B=(I-Z)(Dcal-R),                               (1)

where the diagonal is the monic angular Helmholtz pencil (in offset coordinates
its conjugate by exp(i sigma mu(q)theta)), and each entry of R has angular
order at most1. This is the same algebraic division procedure as accepted d4,
not a claim that the log coordinate state equals the amplitude state.
At each fixed gap the canonical background has finitely many Fourier modes,
so its coefficients are legitimate smooth differential coefficients even
if the full formal canonical log does not converge.

Let J remove the three-degree delay and N normalize the nonzero scalar
coefficient of the angular pencil. Retain the output row BELOW the shifted
system as a separate bottom compatibility. The actual arcsinh operation on
normalized rows is the conjugate

    M=N J Pcal J^(-1) N^(-1),   E_new=M E, F_new=M F.      (2)

Here J^-1 inserts the prescribed zero bottom row on the compatible range;
no bottom equation is silently inverted. Because Pcal is identity plus
strictly lower degree shifts, M is unit lower, with differential entries.
Scalar N factors may depend on the row; they do not change this filtration.
Every finite-cutoff product is meaningful before any limit or norm.

Now apply the uniqueness statement of accepted d4: a unit lower DIFFERENTIAL
left multiplication preserving Dcal cannot change the order<=1 right remainder.
Indeed substituting(1) into(2) gives

    E_new=M(I-Z)(Dcal-R).                                (3)

Its complete right reduction therefore has

    R_new=R,  I-Z_new=M(I-Z),
    (I-Z_new)^(-1)F_new=(I-Z)^(-1)F.                      (4)

The same ordered algebra keeps the FULL reduced forcing unchanged. This is
not a claim that one may ignore the new source at the raw-row stage; that
would violate(2). Rather its simultaneous transformation cancels exactly
when the complete right normalization is finished.

To see the uniqueness mechanism directly, compare two such factorizations
at their first differing strictly lower entry. Their remainder difference
of angular order<=1 equals a differential quotient times the monic angular
operator of order2. A nonzero quotient would have order at least2, impossible.
Induct over the degree gaps. The argument makes no high-excess asymptotic
assumption and applies equally to the offset-conjugated pencil.

## 3. Exact implication and its limits

Thus an arcsinh LEFT ROW OPERATION by itself does not change the canonical
right-reduced recurrence or its fully reduced forcing for a fixed state.
The cancellation of a raw high-degree coefficient can reappear through the
quotient and older-row terms in right normalization. This is compatible with
the operator advice, which carefully claims only raw leading-symbol gain.
It explains why this gain alone should not be announced as a new canonical
source cancellation or a smaller final right recurrence.

This does NOT show that every analytic estimate using the preprocessed
unreduced equations must fail. Such an estimate could exploit correlations
that are lost by an entrywise positive right-remainder bound. A simultaneous
STATE change (for example the true nonlinear log/amplitude coordinate map)
is different: accepted d4 explicitly requires it to be conjugated and
right-reduced afresh. MAIN15 identifies that input change and its unknown
analytic bounds. The full nonlinear residual also has the derivative of
the left factor away from a zero; it cannot be discarded there.

The next useful X22 calculation should distinguish these three objects:
(1) raw log principal rows, (2) canonical right remainder in that same state,
and (3) any actually changed state/complete source. An analytic gain requires
a bound on the full signed solution or on a legitimate state transformation,
not the formal existence of Psi alone. No new physical source/seed or arbitrary
forcing inverse is assumed. The actual canonical estimate/general X remains
OPEN. This is advice inside the already assigned X22 source-transport question;
N24 retains the sole whole review and the original deadlines are unchanged.
