# Independent hostile audit of the actual central-defect enclosure

Authoritative statement: `STATEMENT_N.md`, SHA256
`1bc1cd58dfac07b9ad3286e809e3f44f4c9c2896f65f4a6a90d1e692da6a11dc`.
Authoritative proof: `ACTUAL_N_FULL_TAIL_COUNTERTEST_FROZEN.md`, SHA256
`af009bd895c7e608fe08c09f8a1cd3b4c060a6ec50d31f3359fc7ffee52cc800`.
Authoritative program: `actual_N_interval_evaluation_v3.py`, SHA256
`39d849b6bc9dbf63d9b90aba8cd09101b30dd82c15fd8d6c3ccad1093ba6e74b`.
Author v3 output SHA256:
`8f608acc1cedd070104ef58bd0a82f971a56a0e54ceb97f6e2bbf47c5bc68cbb`.

Finding: no substantive gap was found in the frozen, explicitly scoped
computer-assisted conclusions. In particular, the degree-79 sign test
encloses the actual infinite first-order field's completed quadratic
defect, provided the complete stated M33 inverse proof is included as
carrying input. This local review is not a native-verifier verdict.
No asymptotic nonrange or original-goal conclusion is inferred.

## 1. Snapshot and version boundary

The complete initial draft and every initial numerical version were copied
before review. The draft SHA256 was
`9624e268bf5b3123958ed5a0f3498a8dcf4455c184ea3c855c84ee563e108f35`.
The later frozen proof adds the explicit linear-incidence and purely
outgoing second-order qualification to the norm claim. Its mathematical
error argument is otherwise the same. Both snapshots remain separate.

V1 used B_0=10^30 and six targets. V2 used the directly checked B_0=10^5
and expanded targets, but both used the incorrect outer G-tail factor
5^l. Those two versions are historical computations, not valid premises
for the accepted infinite-tail enclosure. V3 changes that factor and its
ratio check to 8^l, records Re tau, and explicitly asserts the stated signs
and lower bounds. Exact source diffs are retained in this review directory.

The unversioned aliases are not a coherent replay packet: the initial
unversioned `.py` and `.log` equal v1, while the unversioned `.json` equals
v2. This was reported to the author and controller. The frozen statement
unambiguously names v3; this alias issue therefore does not contaminate
its mathematics. Do not publish or use an unversioned alias as if it were
the authoritative v3 run.

## 2. Exact object and finite solve

The coefficients use the original M33 first-order operator, indexed by
2,...,129 in its two parity blocks. Its d_j is
`j(j-1)/(2(2j+1))`. This is not the new outer m=-1/3 operator. The code's
matrix entries and forcing match the full M33 system HS=q exactly.

The finite vector S^F solves the principal system and is extended by zero.
The Acb solve encloses its value at the actual roots. The whole root boxes
are enclosed by exact rational bisection, and fixed derivative signs on
the original brackets identify the same M33 roots. The code directly
computes j_l as sqrt(pi/(2r)) J_(l+1/2)(r), avoiding cancellation from
Hankel real parts. The installed `arb.bessel_j(self,n)` documentation
confirms that self is the argument and n the order. The y and lambda
recurrences, including lambda_0=-h_1/h_0, have the correct convention.

The code checks ||S^F||_infinity<10^6. Acb interval arithmetic encloses
finite roundoff and root uncertainty; the analytic omitted-tail error
is added separately. A successful finite solve alone is not treated as
an infinite inverse proof. The carrying M33 result is the full bound
||H^(-1)||<2000, supported by its own complete analytic and finite proof.

## 3. Residual to the full infinite first-order error

For j>=126, the standard radial bounds give
`|r_j|<= (3/2)8^j/(2j+1)!!` and `|tau_j|<=2 xi^(j+1)`.
The bound for |r_j| is smaller than that for |r_(j-2)|, while
`|e_j|>xi^(j-1)/5` and xi>1/2. Consequently

`|q_j| <= 15*2^(j-1)*8^(j-2)/(2j-3)!!`
`        = (15/128)16^j/(2j-3)!! < Q_j`.

This supplies the constant-free Q_j used in the code. The quotient
Q_(j+1)/Q_j=16/(2j-1) is decreasing and below one in the required tail.

The infinite residual H S^F-q vanishes at every finite row. In the
remaining rows, the only nonzero finite-vector couplings occur at 130
and 131; all are bounded by the full M33 tail row norm times 10^6.
Thus the residual norm is at most Q_130+10^-200 M. Applying the *full*
inverse gives exactly equation (5). The numerical upper error is

`epsilon_S < 4.087 * 10^-96`.

This is a bound on the actual full vector, not an estimate obtained by
comparing two finite cutoffs. The same bound implies ||S||<=M+epsilon_S.

## 4. Weighted tails and high-mode contributions to low modes

At finite indices 2<=l<=129, the difference
Y_l-Y_l^F=(S_l-S_l^F)-(S_(l+2)-S_(l+2)^F) is bounded by
2 epsilon_S, including l=128,129 where the finite shifted value is zero.
The 128 finite weights are bounded by 131^5. In the tail, the exact row
identity gives

`|Y_l| <= 2[Q_l+30l H*_(l-2)(M+epsilon_S)]`.

Both weighted ratios in the proof are correct: their respective maxima
are `(16/259)(133/132)^5` and
`(131/130)(133/132)^5*64/(257*259)`, each below 1/8. Summing the complete
geometric majorants gives exactly the factor 16/7 and the term at l=130
in E_Y. Hence E_Y bounds the full weighted l^1 difference, not merely
an omitted high-degree trace value.

The positive Hankel-square identity gives |tau_l|<=1 at both radii.
Its coefficients increase with l, giving |h_(l-1)(R)/h_l(R)|<=1.
Since R>4, the derivative recurrence gives |lambda_R,l|<=l+2; l=0
also satisfies this via i-1/R. No upper radius 5 is needed or used for
this lambda estimate.

The P_l'' maximum and lambda bound make the K and L errors no larger
than E_Y. For P, a high input coefficient affects every lower same-parity
output through B. The full column sum after multiplication by lambda is
bounded by

`(l+2)^3 + 2(l+2) sum_(j<l)(2j+1)`
` = (l+2)^3+2(l+2)l^2 <=5(l+2)^3`.

The proof sums this entire column. Thus it includes low output degrees
generated by arbitrarily high input modes; those terms are not discarded
because a finite polynomial was used for the central computation.

For the physical plane residual G, the correct bound is
`|g_R,l| <= (2l+1)8^l/(2l-1)!!` at both radii. The ratio at l=130 is
`8*263/261^2`, and it decreases thereafter. This proves the full G-tail
bound in (7). V3 uses precisely this outer-radius bound. The resulting
common K,L,P uniform error satisfies

`epsilon < 2.018 * 10^-82`.

## 5. Complete quadratic error and coefficient normalization

The finite P is computed from the exact representation
`lambda B bar(alpha^F)+G^F`. The proof does not pretend that the
truncated outgoing field satisfies the outer boundary relation exactly.
The actual representation follows from the exact M33 boundary equation
and `j_l'-lambda_l j_l=-i/(R^2h_l)`, so it is valid at both radii.

For two factors U,V with finite bounds B_0 and errors epsilon,

`||UV-U^F V^F|| <= 2 B_0 epsilon+epsilon^2`.

Apply this to KP and K#L. On the real interval |1-t^2|<=1, conjugation
preserves norms, and |kappa_R|^-1<9. Therefore the full q error is at
most `36 B_0 epsilon+18 epsilon^2`, which is below the stated
`100 B_0 epsilon` because B_0=10^5 and epsilon<1. Every mixed product
and every product of two tails is included. This covers the potentially
dangerous high-high interactions before projection.

The actual finite triangle bounds were checked by the program. The largest
one is the inner L bound, below 90178, so B_0=10^5 is valid. The certified
q sup-error is approximately 2.01775102567615 * 10^-75.

For the derivative-Legendre projection, the numerator is the weighted
integral against P_l' and the denominator is
`2l(l+1)/(2l+1)`. Using max |P_l'|<=l(l+1)/2 and integral(1-t^2)=4/3
gives the operator bound `(2l+1)/3`. This matches the code exactly;
there is no missing spherical 2pi factor, because it cancels in this
scalar coefficient projection.

The program multiplies the complete finite polynomials, then integrates
the weighted polynomial and takes its imaginary part. This equals the
specified q_R on the real interval. It enlarges each real coefficient
ball by the analytic projection error before using actual tau_l in n_l
and C_l. The output transfer is never moved onto an input factor. Root,
finite-solve and polynomial arithmetic errors remain inside the Acb balls.

The installed Arb radius constructor was independently checked to enclose
the upper endpoint of a ball-valued radius; the proof does not rely on
using merely that radius's midpoint. This check is recorded in
`REPLAY_INSPECTION.json`.

## 6. Independently reproduced signs and magnitude bounds

The exact v3 source was copied to `replay_v3/` and run with existing
Python 3.12.14 and python-flint at 2048 bits. Exit code was zero, stderr
empty. All 48 rows, error bounds, finite function bounds and source hash
match the author JSON exactly. The only different JSON field is the
timestamp. Full command and output hashes are in `REPLAY_METADATA.json`.

The following are the replay's enlarged, actual-infinite enclosures, not
the unenlarged finite-polynomial values:

| Quantity | Enclosure |
| --- | --- |
| n_79 | [8.03014326836e-61 +/- 3.18e-73] |
| m_77 | [754292995.917138 +/- 6.34e-7] |
| m_79 | [-1970407275.621 +/- 3.82e-4] |
| C_40 | [126248620830259780828960933201998829598562.196873257307583 +/- 7.06e-16] |
| C_60 | [4.499648714846192066558404775933854487e70 +/- 6.24e33] |
| C_80 | [1.816993720405e102 +/- 3.57e89] |

The complete balls are also retained in `REPLAY_INSPECTION.json` and the
full output. The program's strict comparison gives |C_40|>10^41. The corresponding
strict comparisons also give |C_60|>10^70 and |C_80|>10^102.

At l=75, q_a,75, q_b,75 and Re tau_75 are all strictly positive.
Independently dividing the signed inner and outer contributions gives
`-Re(tau_75)q_a,75/q_b,75 = [-0.174353252476820919 +/- 6.27e-19]`.
Hence the stated reinforcement rule fails. The sign of m_79 is separated
from zero by over twelve relative decimal orders, after the complete
tail error has been included. This negates the specific rule m_l>0 for
every l>=40, not every possible later-threshold or oscillatory rule.

## 7. Norm consequence and final scope

For a purely outgoing second-order coefficient with the fixed canonical
first derivative, the central equations force
`c_l=C_l-iq_a,l`. Thus |c_80|>=|C_80|. In the convention
`exp(i phi)sqrt(1-t^2)P_l'`, the angular squared norm is
`4pi l(l+1)/(2l+1)`. At l=80 its square root is greater than 10.
Orthogonality excludes cancellation by other degrees or azimuthal sectors,
so the stated L^2(S^2,dOmega) lower bound >10^103 follows.

The frozen proof correctly limits that claim to the two specified linear
incident paths, for which the epsilon^2 coefficient is purely outgoing.
The interpolation change is absorbed by a real displacement and leaves
the central imaginary forcing unchanged. If an arbitrary quadratic
incident term were allowed, the same outgoing-only deduction would not
follow; the frozen statement does not allow one. Its epsilon^2 convention
also fixes the factor of two relative to a second derivative.

The norm is large but finite. No universal upper bound has been violated.
These certificates do not show nonrapid decrease, actual second-order
impossibility, a positive-type lower bound for N, a nonlinear family,
the fixed plane endpoint, original uniqueness, or a physical same-data
counterexample. The complete M33/M34 proofs remain explicit mathematical
dependencies, not prior verifier verdicts. No additional worker, native
call, installation, Git operation, B action, publication, or Goal mutation
occurred in this review.
