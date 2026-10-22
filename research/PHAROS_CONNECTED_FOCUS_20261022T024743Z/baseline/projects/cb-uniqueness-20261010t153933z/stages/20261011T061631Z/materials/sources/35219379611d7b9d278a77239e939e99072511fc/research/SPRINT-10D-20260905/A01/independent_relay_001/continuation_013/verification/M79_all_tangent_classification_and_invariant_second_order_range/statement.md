# Complete physical tangent freedom and invariant second-order range

problem_id=relay001/continuation_013_central_range.
RH_MODE=RETHLAS_ONLY; history visibility is the current input, its explicitly
staged references, complete selective retained dependencies, and fresh work.
Requested gpt-6-astra / ultra; effective backend UNVERIFIED.
This is a complete scoped author candidate for controller-owned verification.
The original fixed-plane alternatives A and B remain unresolved.

## Objects and hypotheses

Set k=1,d=e_z temporarily. Let a,b be the unique roots of sin r-r cos r in
(4493/1000,4494/1000) and (7725/1000,7726/1000), respectively. Let
Psi(theta)=theta_x+i theta_y, t=theta_z, M=1-t^2, U0=j1(r)Psi,
kappa_R=j1'(R), h_l=j_l+i y_l. All real and complex spherical functions use
the conventions in CORE_PROOF Section 1 and the reproduced retained proof.

A common homogeneous physical tangent is a smooth outgoing Helmholtz field
H on r>=a with H(R)=-kappa_R Psi h_R for real smooth h_a,h_b on S2.
There is NO angular ansatz on these fields or speeds. A first tangent for
the literal incident path (1-epsilon)U0+epsilon exp(ix_z) is a common smooth
total first derivative W, equal to that incident derivative plus one common
outgoing correction, with W(R)=-kappa_R Psi f_R for real smooth f_R.

The particular tangent Wp and f_R are the actual infinite c006 construction
reproduced in PROOF.md, with W=Wp-U0. Define its full K_R,L_R,P_R as in
CORE_PROOF (1), and

    d_R=(2/kappa_R)Im(K_R P_R+M conj(K_R)L_R),
    d_R=sum_{l>=1}d_{R,l} P_l',
    Delta_l=d_{b,l}-[y_l(b)/y_l(a)]d_{a,l},
    chi_l=a^(l+1)b^l/[(2l-1)!!(2l+1)!!].

The last definition of Delta is needed only for sufficiently large l, where
y_l(a) is nonzero. Rapid decrease means that l^N times the absolute value
is bounded for every nonnegative integer N. No unknown asymptotic or sign
pattern of the actual sequence is a hypothesis of the statements below.

Formal second-order solvability means there exist one smooth outgoing Z on
r>=a and real smooth radial accelerations g_a,g_b satisfying the twice
differentiated zero-trace equations for

    r_R=R+epsilon f_R+epsilon^2 g_R/2,
    U=U0+epsilon W+epsilon^2 Z/2.

It is a boundary jet condition, not a claim of a nonlinear equal-data path.

## Scoped conclusions

1. The entire real space of common homogeneous physical tangents is
   H=i beta h1 Psi, h_R=beta y1(R)/kappa_R, beta real. Hence every actual
   first total derivative for the prescribed linear incident interpolation is
   W_beta=(Wp-U0)+i beta h1 Psi. Define its shifted representative by
   Wp_beta:=W_beta+U0=Wp+i beta h1 Psi. The real boundary speeds are
   f_beta,R=f_R+beta y1(R)/kappa_R. This covers all azimuths and both poles.

2. The surviving line integrates into an exact global auxiliary family.
   For every real eta let c=-eta/(eta+i) and let R_n>0 be the unique root
   R_n-arctan R_n=n*pi-arctan eta, n=1,2. The two balls have identical
   physical scattered field c h1 Psi for the SAME incident U0. Their gap
   is >pi for every eta. At zero the derivatives agree with the homogeneous
   and quadratic formulas. This family does not change the incident to a
   plane wave.

3. For every beta, the full formal smooth second-order problem is solvable
   if and only if it is solvable at beta=0, and if and only if the ACTUAL
   sequence Delta_l/chi_l is rapidly decreasing. The equivalence covers
   the complete quadratic correction, central degree 1 and all paired
   side sectors, including polar regularity.

4. With Lambda_l=h_l'/h_l=alpha_l+i beta_l, beta_l=1/(R^2|h_l|^2),
   C_R=alpha_0 M-M alpha_2, and the COMPLETE incident residual G_R,

       (kappa_R/2)d_R
       =[K_R C_R(K_R#)-K_R# C_R(K_R)]/(2i)
        +Re[K_R beta_0(MK_R#)+M K_R# beta_2 K_R]+Im(K_R G_R).

   The diagonal of C_R cancels exactly; its strictly degree-lowering
   entries and the Gaunt rules are given in CORE_PROOF (20)-(21). Every
   term and both radii are retained. The normalized central equivalence
   is proved by exact elimination and fixed-radius factorial estimates.

5. Every smooth second-order realization, for EVERY real beta with no
   magnitude restriction, has normalized angular L2 inner acceleration
   >10^319. The bound uses the complete retained mode-200 certificate and
   exact projection invariance, not a uniform bound on beta-growing loads.
   Scaling to the original k divides physical radii and accelerations by k.
   There is no acceleration bound in the original obstacle class.

6. The auxiliary entire loads d_a=0,d_b=sum_{l>=8}chi_l P_l' have forced
   z_l=c_l h_l(a) tending to 1, while sum Im(c_l) zeta^l is entire and
   Q_l=-(2l+3)(2l+5)Delta_{l+2}/Delta_l tends to 0. Therefore entireness
   of that generating function is not sufficient for a smooth trace, and
   |Q_l|>=1 is not necessary for nonsmoothness. These are counterexamples
   to converses only, not claims about the actual quadratic load.

## Dependencies and evidence boundary

PROOF.md contains the complete retained M78 statement/proof (including the
controlling first-order and full-load source and certificates), the complete
new helper proof, the new source and complete 8253-row bound certificate,
fresh replay evidence, and the new lead derivation with the combined theorem
last. The all-p result combines 252 finite Acb blocks with an explicit
uniform bound for all p>=126 and all remaining angular indices. The finite
family alone is not its proof. Exact arithmetic tests of polynomial identities
are regression evidence beside the written all-degree proofs.

The submitted M78 request is pending in the current input. Its outcome is
not presumed. No native verifier was invoked in this pass; current user
instructions reserve complete fresh verification for the controller/root.
No verified original blueprint is produced.

## Exact first open arrow and original endpoint

The ACTUAL complete invariant central residual Delta_l/chi_l
-> either rapid decrease or a proved infinite-subsequence failure.

The full stored 2..700 scan cannot settle this. Its Q560<0 disproves an
even positive-sign cone. The odd finite window and fitted exponent15 are
not infinite asymptotics. No sign or lower bound on a single summand of the
commutator replaces control of the whole two-radius residual.

A failure of smooth second-order range here would exclude all C2 paths
through this base with this prescribed incident interpolation. It would
not prove unrestricted uniqueness A. A solvable jet would still need
nonlinear persistence and continuation to epsilon=1 to approach B. The
global auxiliary family keeps incident U0; it is not a fixed-plane pair.
The final section of blueprint.md reproduces the complete exact original
statement, with its original admissibility and quantifiers unchanged.
