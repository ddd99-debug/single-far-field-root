# A02 author result and precise limitation

AUTHOR_UNVERIFIED. No new accepted fact or original-pair exclusion.
The whole derivation is WHOLE_HERMITIAN_TEST.md, with its additional
complete-source calculation in TRACE_TRANSLATION_TEST.md. The standing
original-source definitions are reproduced in SOURCE_INTERFACE.md.

Fix the original coefficient-one p=exp(ik d.x), the two unchanged CB
obstacles, and their own fields, under the exact orthogonal exposed-loop,
nowhere-zero-twist D0/P-zero entrance of accepted ca96da6a801f83a9.
After one unit phase rotation let the actual real/imaginary origins be
positive even n<m with amplitudes alpha h_n,beta h_m. Put N=n+m,
Delta=m-n, sigma_j=(-1)^(j/2), lambda=-sigma_n sigma_m,
omega=(1,lambda), f_i=(d.nu_i)q_i, and
H_i=(Lambda_i+Lambda_i*)/2 for the COMPLETE outgoing own-exterior DtN map.
For the fixed smooth even radial cutoff chi_epsilon and real periodic
A,B (in particular A=cI_R,B=cJ_nm), set a=chi_epsilon A,b=chi_epsilon B.

The author expansion of the entire assigned test is

 -2 sum_i omega_i Im<a f_i,H_i(b f_i)>
   =epsilon^N L0+epsilon^(N+1)L1
       +epsilon^(N+2)log(epsilon_0/epsilon)Llog+O(epsilon^(N+2)).

Here, with Omega=AB'-BA', D_j=d.e_j and u=psi',

 L0=alpha beta nm Delta K_nm
                   integral h_nh_m u(D_2²-D_1²)Omega,

K_nm>0 is the explicit cutoff integral (3.4). L1 is the complete
curvature/first-source formula (5.2), and Llog is the explicit two-by-two
local differential form (6.1)--(6.2), including the k² and all curvature
terms. The global outgoing response and all higher source constants are
retained in the O(epsilon^(N+2)) finite part. No uniform class constant,
analytic boundary or interior inverse is asserted.

Every zero-coefficient case is included. Both power terms must be
subtracted before taking the old single-layer logarithmic normalization.
If all three coefficients vanish, the full finite response remains and
has not been set to zero or signed.

The complete original single-layer form B_epsilon has zero logarithm
from the signed sum of its two diagonal blocks. Its two cross blocks
each contribute alpha beta nm M_nM_m sigma_n/(2pi) times
integral h_nh_m tau Omega. Its full coefficient for the assigned weights
is therefore -2alpha beta nm M_nM_m sigma_n sign(tau)p_nm/pi.
For lambda=-1, the wall2 sum source has the explicit separate coefficient
in (8.3), and cancels the relative/relative form's additional u term.
The complete zero-extension commutator identity and full outgoing
Calderon relation in Section 9 keep all these sources and responses.

A materially different test sums the three mathematical derivatives
(partial_zr-ik d.zr)U_i over an orthonormal basis of R³. It uses only the
same original plane and source. Its epsilon^N term vanishes identically.
After its explicit curvature term (T4), its logarithmic coefficient is

 -(2alpha beta nm Delta M_nM_m/pi) integral h_nh_m Omega Q_nm,

 P_nm=3(x²-y²)/4+[4-(n+1)(m+1)/2](a²-e²)-(N+6)(ay+ex)/2,
 Q_nm=[tau(ey-ax-16ae)-xe'-ya']/2-uP_nm.

Here a,e are the two quadratic wall coefficients and x,y,tau are the
original frame functions. All frame derivatives were included in this
contraction. Its full true-fluid forcing remains (T2).

These are new evaluated source identities, not an incompatible bound.
Neither weighted auxiliary scalar is known to vanish or have the sign
needed to restrict R_nm+p_nm=0 or D9 C0-8C9=0. The all-zero periodic
coefficient branch remains. The old full rational collapse remains
conditional and is not used to justify the new operator calculation.
The main analytic review point is the uniform two-scale remainder;
the metric sign correction is documented in COMPUTATION_LEDGER.md.
