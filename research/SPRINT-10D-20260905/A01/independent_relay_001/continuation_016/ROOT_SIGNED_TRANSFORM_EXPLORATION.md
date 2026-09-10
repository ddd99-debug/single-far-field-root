# Root signed-transform exploration — not a verified conclusion

This is a new exact algebraic reformulation and an unproved research suggestion.
It is not a QTAIL result or an original physical endpoint. It has not been
independently fresh verified; the running native signed-transform lane chooses
its own method. No prior audit verdict is a premise.

Let p_l(R)=i^(-l) P_l(iR). The finite explicit Legendre formula makes every
nonzero coefficient of this real polynomial positive: each (-1)^j in P_l
is cancelled by i^(-2j). Chain differentiation gives
P_l''(iR)=-i^l p_l''(R). Using the actual rotated real components U,V,D,T
defined in ACTUAL_SOURCE_PROOF (3), define absolutely convergent transforms

    A_U^±(R)=sum_l (±1)^l U_l p_l''(R),
    A_V^±(R)=sum_l (±1)^l V_l p_l''(R),
    D^±(R)=sum_l (±1)^l D_l p_l(R),
    T^±(R)=sum_l (±1)^l T_l p_l(R).

All are evaluated at the SAME one of the two radii. The complete actual
factorial coefficient bounds justify products; no top angular shell is
selected. Direct substitution gives

    E(iR)=-A_U^+ - i A_V^+,
    E*(iR)=-A_U^- + i A_V^-,
    B(iR)=D^+ + i T^+,
    B*(iR)=D^- - i T^-.

Consequently the even part in t of the real-coefficient entire source
F_r(t)=(E*B-E B*)/(i A_r) satisfies the exact identity

    Re F_r(iR)
      =[-A_U^- T^+ + A_V^- D^+
        -A_U^+ T^- + A_V^+ D^-]/A_r.

Here coefficient-star is NOT pointwise conjugation at iR. The minus signs
from the two derivatives are essential. This formula automatically includes
every lower Legendre product contribution. However the second wall still
requires the exact coefficient multiplier Q_l in the P_l' basis; replacing
that multiplier by evaluation at alpha R would be an additional unproved
step. Neither positivity of the plus transforms nor a finite asymptotic
expansion controls the minus transforms or the final two-wall difference.

Root primary retrieval, tool web calls turn341/turn342:
[NIST DLMF 16.11](https://dlmf.nist.gov/16.11) was opened, including its
definitions of the exponential formal expansion and case p<=q-2, formula
16.11.9. For the auxiliary series sum z^m/(m!)^3, the formal parameters
are p=0,q=2,b1=b2=1, kappa=3, nu=-1; the negative-argument expansion
contains two branch contributions. This only suggests the oscillatory
cubic-saddle mechanism. The actual V sequence is not this hypergeometric
sequence, and no uniform transfer or signed-sum error estimate has been
proved from the page. No external asymptotic theorem is imported here.

Searches on Borel transforms and analytic functionals returned potentially
related work. The attempted arXiv HTML1907.02617v2 open failed with an
internal retrieval error; no theorem or proof from it was read or used.
Search summaries about indicator diagrams or convolution do not establish
the required endpoint singularity or any support theorem for this source.

The executable next mathematical question is whether an exact transform
class for the actual recurrence survives the complete two-radius
subtraction with nonzero exponential growth on an unbounded sequence.
The new native task was actually launched as20750/root9983b3. This note
does not prescribe its route or count as its result.
