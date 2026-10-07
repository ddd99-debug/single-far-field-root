# Two explicit clarifications to the mixed-lower author candidate

AUTHOR_MATHEMATICAL_CANDIDATE; NOT_FRESH_VERIFIED. The original frozen
native files remain unchanged. This note accompanies, rather than silently
edits, their complete statements and proofs. It does not assert the actual
signed lower or an original physical endpoint and is not part of M98.

## The comparison commutator tail

HEAD_SENSITIVITY_PROOF.md, comparison-leading proof, asserts that the parity
tail defining D^0_n is O(U^0_n/n). The displayed bound
|lambda^0_j|<=C(j+1) by itself gives only O(U^0_n). The weaker bound already
suffices for that lemma's ultimate estimate
|D^0_n|<=C(n+1)gamma^n/B_n. To justify the stronger intermediate statement
as written, the following additional difference estimate is sufficient.

Uniformly for the fixed radial interval [a,b], the radial expansion with its
first radial derivative gives

    lambda^0_l(r) = y_l'(r)/y_l(r)
                 = -(l+1)/r + O(1/l).

This expansion follows from the complete reversed finite-Hankel argument
and differentiated remainder in AUDIT Section2; alternatively use the
exact derivative recurrence y_l'=l*y_l/r-y_(l+1), and the complete normalized
Y estimates with a fixed first-order truncation. In that calculation, the
factor B^Y_(nu+1)/B^Y_nu equals 1+O(nu^-2), so multiplication by 2nu/r in
y_(l+1)/y_l leaves an O(1/l) remainder. The full proof of this fixed-shift
quotient estimate is also in AUTHOR_NATIVE_BRIDGES of the earlier complete
complex-order candidate. No derivative of an uncontrolled remainder is used.

For n sufficiently large and every integer s>=1 it follows that

    |lambda^0_(n+2s)(r)-lambda^0_n(r)|<=C(s+1),             (C1)

because the two remainder bounds are each at most C/n and the exact
leading difference is -2s/r. The constant is independent of n and s.
The full comparison asymptotic in the head-sensitivity lemma gives

    |U^0_(n+2s)/U^0_n|
      <=C (gamma^2/4)^s/(n-1/2)_(2s).

Since every factor of the denominator is at least n-1/2, the sum of
(s+1) times this quotient is O(n^-2), uniformly for large n: it is bounded
by C sum_(s>=1)(s+1)t_n^s with t_n=gamma^2/[4(n-1/2)^2]->0.
Multiplying by the outer factor 2(2n+1) and using (C1) proves the complete
parity tail is O(U^0_n/n), as claimed. No finite angular or radial shell
has been removed. The plane term and subsequent angular conversion are
exactly as in the unchanged head-sensitivity proof.

This is a supplementary justification of a true intermediate estimate,
not a claim that the original displayed absolute bound alone implied it.
The full finite inverse, actual source, and comparison definitions remain
separate supplied dependencies in any acceptance request.

## Borel notation

In BOREL_PROOF.md, the line beginning "nu_B=BU" introduces the transform
subsequently denoted "u_B". Throughout that displayed application, read
the single symbol as u_B = B U. Then

    u_(2,B)(zeta)=zeta^2 u_B(zeta)-zeta U(0)-U'(0).

The exact four-product formula (B3), its derivative signs, and all proof
lines are otherwise unchanged. This explicit naming correction asserts no
new continuation or surviving singularity. In particular a normally
convergent Borel operator formula does not by itself establish a nonzero
singular germ for the actual forced solution.
