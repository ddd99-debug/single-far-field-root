# Full shell resonance and two-phase defects

AUTHOR_RESEARCH diagnostic; no new exclusion is claimed from these identities.

Fix the original k,rho and the complete finite-dimensional real Dirichlet
eigenspace E of the shell K\rho K at k^2. Take a full real orthonormal
basis phi_j, 1<=j<=r, including every multiplicity. Let
q_j=partial_(nu_D)phi_j on Gamma, where nu_D is opposite the inner shell
normal. Under collision U_D in the shell is sum_j z_j phi_j, so the SAME
actual gamma is sum_j z_j q_j. No basis mode can be removed.

The interior Hankel equations then read

    B_(n nu),j=int_Gamma t^-_(n nu) q_j,
    B z=c,  c_(n nu)=4pi i^n k^n/(2n-1)!! conjugate(Y_(n nu)(d)).

The full row family B separates E. If Bz=0 for all n,nu, the addition
theorem makes S_Gamma(sum z_j q_j)=0 in a centered inner ball, hence in D.
Zero Dirichlet trace and exterior uniqueness make it zero outside D too;
the normal jump makes sum z_jq_j=0. The corresponding shell eigenfunction
has both zero Cauchy traces at Gamma and is therefore zero by UCP.
Thus a finite full degree cutoff N0 already has column rank r. This
follows from finite-dimensional descending kernels; it is not an assertion
of a uniform cutoff or conditioning. At this fixed k,rho one can write

    z=(B_N0^* B_N0)^(-1) B_N0^* c_N0.

This formula includes the exact low residual c_N0-B_N0 z as well as the
infinite remaining residuals c_(n nu)-B_(n nu)z. All must vanish for a
collision. Positive moments are M_l=F_l z with
F_(lm),j=int_Gamma t^+_(lm)q_j. Neither finite rank nor the Gram inverse
estimates the l-root of F_l z. Treating this as a weighted estimate would
repeat the rejected finite-dimensional-kernel shortcut.

There is also a literal full-phase shell identity. For eps=+1 or -1 put
v_(q,lm)^eps=exp(eps i k s)s^q conjugate(Y_lm), s=|x|, and
Z_(q,lm)^eps=int_shell U_D v_(q,lm)^eps. Green's identity, using the
two zero walls under collision, gives

    X_(Gamma,q,lm)^eps-X_(Sigma,q,lm)^eps
      =[q(q+1)-l(l+1)] Z_(q-2,lm)^eps
                          +2 eps i k(q+1) Z_(q-1,lm)^eps,

where X_Gamma=int_Gamma gamma v and X_Sigma=int_Sigma gamma_K v.
The signs follow from shell normal -nu_D at Gamma and +nu_K at Sigma.
This explicitly retains both phases and the actual outer response.
Its volume moments require further bounds; it does not close the radial
offset recurrence. In particular the quartic finite band at q=-l-1
cannot reach q=l at a uniformly bounded offset depth: the gap is 2l+1.
This concrete defect system was screened before the complex-rotation
estimate supplied genuinely different analytic input.
