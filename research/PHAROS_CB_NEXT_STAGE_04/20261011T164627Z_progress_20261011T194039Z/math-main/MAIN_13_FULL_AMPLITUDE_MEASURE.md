# Main13 — a direct full-shell amplitude measure and the phase-average consumer

2026-10-11 19:35UTC. PERSONAL DERIVATION, UNVERIFIED, no submission.
Read the full OPS_HEARTBEAT_1921_PHASE_AVERAGE and the current N23 measure
construction. This is exposed synthesis, not a fresh independent review.
Native overlap searches and exact statement readback184062570f94c998 precede
the argument. It is a Kato-type amplitude calculation, not claimed novel.

## 1. A direct regularization, separate from an unproved N23 premise

Keep the SAME actual U,p,q,r and original full shell Omega. Accepted ccec
supplies the common smooth closed-shell field, both zero wall traces and
L U=0, L=Delta+k^2. Set rho=|U|, S=|U|^2 and J=Im(bar(U)grad U).
Extend rho by zero outside Omega. For epsilon>0 let

    rho_epsilon=sqrt(S+epsilon^2)-epsilon in Omega,
    rho_epsilon=0 outside Omega.

Its value and first derivatives vanish on BOTH physical walls. Thus its
full-space Laplacian has no wall delta at positive epsilon. Directly,

    Delta rho_epsilon
      =lambda_epsilon-k^2 S/sqrt(S+epsilon^2),

    lambda_epsilon
      =[|J|^2+epsilon^2|grad U|^2]/(S+epsilon^2)^(3/2) >=0.       (1)

Indeed Delta S=2|grad U|^2-2k^2S and
S|grad U|^2-|Re(bar(U)grad U)|^2=|J|^2, component by component.
No response v_h or source-ball limit occurs here.

A smooth test equal to one near the closed shell yields

    int lambda_epsilon=k^2 int S/sqrt(S+epsilon^2)
                         <=k^2 int rho.                       (2)

The zero extensions rho_epsilon converge uniformly and in H^1 to rho.
For the gradient convergence, the formula Re(bar(U)grad U)/sqrt(S+eps^2)
is bounded by |grad U| and converges almost everywhere to the weak gradient
of |U|; the zero set has volume zero by accepted1840. Both wall traces vanish.
The other term in(1) converges in L1 to k^2rho. Consequently the positive
measures lambda_epsilon dx converge distributionally along the FULL limit to

    nu=Delta rho+k^2rho dx,       nu>=0,
    nu(R^3)=k^2 int_Omega rho.                            (3)

Uniform mass and common compact support extend this convergence to each
continuous compact test by uniform smooth approximation. Thus (3) is a
finite positive measure on the complete closed shell; no wall exhaustion
of the source-ball theorem1840 was invoked.

## 2. Interior and wall classification with the actual exceptional set

Off Z={U=0}, ordinary differentiation identifies

    dnu=|J|^2/rho^3 dx=rho|grad arg U|^2 dx.              (4)

The local argument is sufficient; no global phase is chosen. Positivity
and finiteness of nu make this nonnegative density globally integrable.

Here is the bound that controls the remaining sets. The zero extension
rho is globally Lipschitz. For a nonnegative smooth cutoff equal to one
on B_r and supported in B_(2r), the distribution(3) gives

    nu(B_r) <= C ||grad rho||_(infinity,B_2r) r^2
                       +C k^2 ||rho||_(infinity,B_2r) r^3.       (5)

These are weak gradients of the zero extension. On a fixed bounded
neighborhood the right side is at most C0 r^2 for 0<r<=1. A cover by
balls with sum r_j^2 arbitrarily small therefore shows that nu charges
no set of zero H^2 measure.

Use ONLY the interior GEOMETRY clause of accepted184062570f94c998:
Z=R union E, with R the regular real hypersurface locus and E locally
H^2-null. Apply(5) on a countable interior exhaustion. Then nu(E)=0.
This imports no physical-wall estimate from that fact.

On a local oriented R patch, use signed normal coordinate t. Analytic
division gives U=t a(s,t), with a(s,0)=partial_n U nonzero. Hence
rho=|t||a(s,t)|. Its normal derivative has jump2|a(s,0)|; elementary
integration by parts gives the singular density

    2|partial_n U| dH^2 on R.                            (6)

The expression is orientation independent. Weighted total area is finite
by(3), even if the whole unweighted interior area is not controlled as
the walls are approached.

At a physical-wall point with nonzero conormal, the corresponding one-sided
collar has rho=t|a(s,t)| for inward distance t>=0, and is zero on the other
side. Its distributional wall density is |a(s,0)|. This equals |q| at the
inner wall and |r| at the outer wall, regardless of the shell normal sign.

No wall-critical measure is omitted. At a wall point with grad U=0,
continuity of grad U makes the local gradient bound in(5) arbitrarily
small; rho vanishes at that point and is bounded by the same small
constant times distance. The compact critical subset of each smooth
wall can be covered in finitely many charts by O(h^-2) radius-Ch balls.
For h small enough, every such ball meeting that subset has nu mass
at most C epsilon h^2. Summing and then letting epsilon decrease to
zero proves zero critical-wall mass. This uses the finite area and
smooth charts of the PHYSICAL walls, not a finite-perimeter assertion
for a positive-part level set.

Combining these disjoint pieces proves, at this AUTHOR level,

    nu=1_(Omega minus Z) |J|^2/rho^3 dx
          +2|partial_n U| H^2|R
          +|q|dS_Gamma-+|r|dS_Gamma+.                     (7)

Every exceptional interior point and every wall-critical point has been
accounted for. R may be empty. There is no claim of uniformity over shape
responses, or permission to differentiate this identity in a field parameter.

## 3. Full amplitude balance and the exact remaining gap

The mass in(3) and decomposition(7) give

    k^2 int_Omega |U|
      =int_(Omega minus Z) |U||grad arg U|^2
        +2 int_R |partial_n U|dH^2+||q||_1+||r||_1.       (8)

This independently explains the operator's phase-average identity and
identifies its residual nu_0 using the accepted interior geometry. To
compare the two constructions, write w=U/p=rho exp(i psi) locally.
The phase-average source has density rho|grad psi|^2 away from Z;
adding its drift2k rho Dpsi and k^2rho completes the square to(4).
The singular measures in(7) are unaffected by that absolutely continuous
change. The wall coefficient |q|+|r| agrees with the two-wall average.

The accepted nonzero-period clause e1a550f65eb9c368 additionally forces
the first integral in(8) to be strictly positive. Otherwise J would
vanish on every nonzero component by continuity; every local phase
gradient would vanish and all phase periods would be zero. A nonzero
period instead gives a point with J!=0 and therefore an open positive
contribution. Thus the actual pair necessarily satisfies the STRICT
bound

    ||q||_1+||r||_1+2 int_R |partial_n U|
                              < k^2 int_Omega |U|.       (9)

This is still a NECESSARY inequality, not an inconsistent one. The PDE
and complete zero walls already explain (8). The period adds strictness,
not an opposite outgoing-source estimate. A useful N producer must
independently force the reverse inequality for the SAME actual U,q,r,
or some other incompatible constraint, without a spectral-size premise,
free density, new incident data or a hypothetical equal-data path.

No extra worker/review is requested. Existing N23 may compare this advice
within its authorized scope; X21 retains the sole whole angular call.
N/X/CB/SC remain OPEN and the original stage04 cutoff is unchanged.
