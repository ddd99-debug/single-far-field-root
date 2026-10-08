# Safe head cutoff: n=0,...,11 is sufficient for a finite error budget

AUTHOR_RESEARCH, 2026-10-08. M002_RADIAL_SERIES_PROOF.md was read FULL and its actual outgoing normalization and convergence were checked against the coefficients used below. No independent acceptance is claimed.

The exact rational run `exact_bounds_RETURN_v2.json` supplies every individual response upper bound for n=12,...,17 at BOTH unchanged arguments5/2 and6. It uses a strengthened analytic sign proof, not a new geometric scan. For the spherical-Neumann hypergeometric series, let T_m be the absolute terms after factoring L_n=(2n-1)!! z^(-n-1). Terms0,...,n are positive. Group

 T_(n-1)+T_n-T_(n+1)
 =T_(n-1)[1+z^2/(2n)-z^4/(4n(n+1))] >=0

for n>=11 and z<=6: the bracket's numerator is a concave quadratic in z^2, positive at0 and36 (at n11 its value after multiplication by4n(n+1) is96). The remaining alternating series starts with a positive term and decreasing magnitudes, since its first ratio is at most36/[6(n+2)]<1. Thus -y_n(z)>=L_n(z) for n>=11.

For n>=12 the lower contamination factor

 delta_n(z)=512 z^2/[(4n-6)(2n-1)(2n-3)]<1,

and s/u_n<9/8. The exact outgoing series therefore gives

 |H_n(a)| >=(16/9)(1-delta_n(2a))L_n(2a).

For12<=n<=17 bound the unit-L2 incident projection more sharply than sqrt2. Put B_l(z)=z^l/(2l+1)!! and

 p_(n,l)=product_(r=l,l+2,...,n-2) [n(n+1)-r(r+1)-4]^-1.

The compressed lower angular resolvent gives0<=u_l/u_n<=p_(n,l). The Legendre plane integral gives |j_l(z)|<=B_l(z) (Rodrigues plus integration by parts). For the upper tail the product |u_l|B_l divided by its preceding product is <=1/100, uniformly at n>=12,z<=6. Since |u_n|<=sqrt((2n+1)/2)<5 for these six modes,

 |I_n(a)| <=10[sum_(l<n,same parity) p_(n,l) B_l(2a)+(100/99)B_n(2a)].

Together these give the exact response bounds printed in the v2 return. The largest outer one is n12:

 |f_(2,12)| <=14093715487252694364/553652439494139610625 < 26/1000.

The n13 outer bound is <1/2000, subsequent ones are much smaller. Combined with B001's n>=18 sum, these support the conservative total omitted spheroidal-norm budgets

 inner: ||sum_(n>=12) f_(1n) S_n||_L2(-1,1) <1/10^11;
 outer: ||sum_(n>=12) f_(2n) S_n||_L2(-1,1) <3/100.

The final exact squared-sum inequalities for these two displayed rounded budgets will be recorded in the next bound-script return; v2 already records their unrounded rational summands. No individual n12..17 phase is fabricated. A may keep its existing n0..11 finite head; its actual coefficient error ledger must add these omitted-mode norm budgets. If this conservative outer0.03 uncertainty obscures the final sign, the already bounded modes12..17 can be computed explicitly, but doing so is not required merely to obtain a finite all-error interval.

Ordinary-output tail after24 is separately bounded by1/8000 for EACH exact full response using the same actual angular system; it is not confused with the omitted-spheroidal-mode uncertainty. Both interface rows23 and24 remain explicitly in the finite phase computation, requiring ordinary coefficients through26.
