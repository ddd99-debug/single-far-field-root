# C002 — actual prolate residual destroys the sphere small-order premise

AUTHOR_RESEARCH candidate, independent role C, SAME J034/v1. This file records a source-specific countertest, not a general-CB obstruction or a theorem promotion. No current peer work was read. All constants below first use normalized coordinates k=1, f=2 and the project far-field convention s=e^(ir)F/(4pi r). The physical restoration is in section8.

## 1. Exact statement and hypotheses

Let a1=5/4, a2=3 be the two J034/v1 prolate walls. Let their actual original-plane residual be R=F1-F2 and g=conj(R). Let a_j denote the actual material-outward normal derivative of the complete zero-wall response to the SAME entire testing field H_g(y)=integral_S2 g(theta)e^(-i theta.y)dtheta. Write

  w_j(mu)=f sqrt((a_j^2-mu^2)/(a_j^2-1)),
  A_j(mu)=w_j(mu) a_j(mu).

Then each A_j has an entire continuation in the complex variable mu of order EXACTLY1 and exponential type EXACTLY f=2. More precisely there is a smooth b_j on [-1,1], analytic on (-1,1), nonzero and with distributional support exactly [-1,1], such that

  A_j(z)=integral_-1^1 exp(if z v)b_j(v)dv.                   (1)

Thus the actual SAME-pair adjoint trace does not have the order-at-most1/2 property used in the spherical S2 source proof. This conclusion concerns the metric-stripped angular trace; the raw normal includes the known algebraic factor w_j^-1. It does not prove that Re(q_j a_j) vanishes, nor that there is no useful real direction. It identifies a false premise in a literal transfer of the old complex-order argument.

## 2. Complete dependency scope

Fully read and used: T025/review_packet005/PROOF_A.md sections1–6 and8, STATEMENT_A.md, ENDPOINT_DETAIL_A.md. The ingredients used here are reconstructed angular/radial equations, real complete angular basis, actual plane projections, outgoing Wronskians, the fixed-domain DtN estimate, the focal density realization with all-order decay, and the high-order shell contradiction. Prior reviews/verdicts are not used. No numerical or arbitrary-load example occurs.

Fully read only for exact comparison: T033/final_candidate002/PROOF_S_SOURCE_CHAIN.md. Its sphere conclusion is not a premise here. We do not re-review S/F or import its signed sphere moment.

Standard elementary dependencies used explicitly: uniqueness for scalar second-order ODEs, dominated convergence, Cauchy coefficient estimates, Stirling's formula, and the Poisson approximate identity for a continuous density. All source statements/proofs actually used are inside these local full sources or are proved below. No external paper is imported.

## 3. Prolate finite-Fourier identity, including constants

Set P(xi)=xi^2-1. Use the real L2(-1,1)-orthonormal angular basis S_n with s_n=S_n(1)>0 and parity S_n(-v)=epsilon_n S_n(v), epsilon_n=(-1)^n. Parity follows because the real even-potential angular operator commutes with reflection and has simple regular eigenvalues; continuation from the Legendre operator preserves the eigenvalue order and parity (no crossing of simple eigenvalues). Eigenvalues satisfy n(n+1)<=lambda_n<=n(n+1)+f^2.

Normalize the outgoing radial function H_n by H_n(xi)=e^(if xi)/xi+O(xi^-2). Its logarithmic endpoint coefficient is B_n!=0 and

  P Im(conj(H_n)H_n')=f,
  H_n(xi)=B_n log(xi-1)+O(1).

The actual axial incident projection I_n(xi)=integral_-1^1 e^(if xi v) S_n(v)dv has exact outgoing/incoming decomposition

  I_n=(-i s_n/f)H_n+(i epsilon_n s_n/f)conj(H_n).           (2)

Indeed the two coefficients follow from integration by parts at infinity, and the residual radial solution has zero incoming/outgoing coefficients and hence vanishes. The regular angular equation, analytically continued in its variable, is precisely the regular radial equation. Both S_n(z) and I_n(z) are regular at1. Therefore

  I_n(z)=kappa_n S_n(z),
  kappa_n=I_n(1)/s_n=-epsilon_n/B_n !=0.                  (3)

For the last equality, the Wronskian gives
P(I_n H_n'-I_n' H_n)=-2 epsilon_n s_n=2 B_n I_n(1).
This also constructs the entire continuation of S_n by I_n/kappa_n, so no unproved continuation through either regular singular endpoint is needed. The finite Fourier integral operator has Hilbert-Schmidt norm2 on L2(-1,1), whence |kappa_n|<=2. Its kernel is symmetric, and (3) applies to every n without a mode cutoff.

## 4. The actual residual and the same source on both receivers

The old proof constructs the actual focal densities

  h_j(f v)=sum_n d_jn S_n(v),
  d_jn=B_n I_n(a_j)/H_n(a_j),
  F_j(mu)=4pi integral_-f^f h_j(t)e^(-i mu t)dt.            (4)

Each d_jn decays faster than every fixed exponential in n. This was proved using the regular radial comparison and the fixed-geometry DtN estimate, not assumed from smoothness. The densities are smooth through both endpoints, and analytic on the open interval. They reproduce the entire actual own wall; the source layer is mathematical, not a physical field asserted inside either solid.

Let Delta d_n=d_1n-d_2n. Equation(4), conjugation and (3) give the ACTUAL testing coefficients

  g_n=integral_-1^1 g(mu)S_n(mu)dmu
     =4pi f kappa_n conj(Delta d_n).                     (5)

The whole-wall radial derivative for the original plane, calculated from (2), is

  Q_jn=2 epsilon_n s_n/[P(a_j)H_n(a_j)].                 (6)

For a smooth axial Herglotz density g, stationary phase yields incoming radial coefficient 2pi i g_n/f. Dividing it by the incoming coefficient i epsilon_n s_n/f in (2) shows that its regular radial coefficient is [2pi g_n/(epsilon_n s_n)]I_n. Subtract the actual outgoing zero-wall response. Consequently

  A_j(mu)=sum_n [4pi g_n/(P(a_j)H_n(a_j))] S_n(mu).        (7)

These are two receivers with the same g, not independent test fields. An equivalent direct check of the Herglotz multiplier is to use its regularity and its complete incoming far-field expansion. No delta_d is used as an L2 source.

## 5. The transformed actual density and full support

Define

  b_jn=16pi^2 f conj(Delta d_n)/[P(a_j)H_n(a_j)],
  b_j(v)=sum_n b_jn S_n(v).                              (8)

The old exact estimate |B_n/H_n(a_j)|<=C(1+n)^2 exp(C n), together with 1/B_n=-epsilon_n kappa_n and |kappa_n|<=2, gives an exponential upper bound for 1/H_n(a_j). Thus b_jn decays faster than every fixed exponential. Polynomial endpoint derivative bounds from ENDPOINT_DETAIL_A and fixed-order elliptic bounds give smooth convergence on [-1,1]; the interior complex-ODE bounds in T025 section6 give analyticity on (-1,1). These are all-n statements.

Equations(3),(5),(7),(8) now prove (1), first on real z and then everywhere by the convergent integral. Termwise integration is justified by uniform smooth convergence of b_j and the bounded kernel on each compact complex set.

For completeness the actual residual is nonzero without importing an old verdict. If its nth coefficient were zero, the outgoing coefficients -I_n(a1)/H_n(a1) and -I_n(a2)/H_n(a2) would agree. Their common total radial field v_n would vanish at both endpoints. For EACH n>=6, lambda_n>=42>f^2 a2^2=36. Green's identity on [a1,a2] gives

  integral [P|v_n'|^2+(lambda_n-f^2 xi^2)|v_n|^2]dxi=0.

Hence v_n is identically zero, contradicting its nonzero incoming coefficient in (2). Therefore R_n!=0 and Delta d_n!=0 for EVERY n>=6. In particular b_j is nonzero, with nonzero coefficients for every n>=6. Since b_j is analytic on the connected open interval, it cannot vanish on an open subinterval. Its zero extension therefore has exact support [-1,1]. This is stronger than merely asserting the tail is small: no finite-degree tail is the actual source.

## 6. Exact entire growth without a Paley-Wiener black box

The integral(1) gives |A_j(z)|<=||b_j||_L1 exp(f|Im z|), so its exponential type is at most f and its order at most1.

We prove the matching lower type using ordinary moments m_l=integral_-1^1 v^l b_j(v)dv. They satisfy limsup |m_l|^(1/l)<=1. If this limsup were r<1, the series

  C(z)=sum_(l>=0) m_l/z^(l+1)

would be analytic for |z|>r. For |z|>1 it equals the Cauchy integral integral b_j(v)/(z-v)dv. By analytic continuation the same equality holds in each upper/lower half-plane outside |z|<=r. Thus at any x in (r,1), its upper and lower boundary values agree. But their difference is

  lim_(epsilon down0) integral b_j(v)[1/(x+i epsilon-v)-1/(x-i epsilon-v)]dv
   =-2pi i b_j(x),

by the Poisson approximate identity. Therefore b_j=0 on (r,1), contradicting its full support/analyticity. Hence limsup |m_l|^(1/l)=1.

If A_j had exponential type sigma<f, choose sigma<sigma'<f. Cauchy's estimate on radius l/sigma' gives

  |m_l| <= C l! (sigma'/l)^l exp(l)/f^l.

Stirling yields limsup |m_l|^(1/l)<=sigma'/f<1, a contradiction. Consequently the exact type is f; in particular the order is exactly1. This proof handles complex-valued b_j and all possible cancellation/endpoint flatness. A lower bound from one signed endpoint has not been assumed.

## 7. What is actually falsified, and what remains open

Falsified transfer premise: the metric-stripped actual adjoint on J034/v1 has order<=1/2 in the prolate angular variable, as in T033's spherical polynomial argument. Both actual receivers here instead have exact type2/order1, even though their transformed coefficients decay faster than every fixed exponential and the original compact-wall g has factorial spherical tails.

Not falsified: a different nonannihilation argument; a source-specific signed correlation; a finite descent; an adequately budgeted off-confocal correction. We have NOT proved either G_j=Re(q_j a_j) is identically zero or nonzero. No product-growth shortcut, division by q_j, normal-zero exclusion, or arbitrary matrix is used. The first unproved carrying arrow remains an actual signed/nonannihilation estimate for the complete real two-wall response that B can combine with a paid step.

At R=0, g=0 and both A_j vanish. The nonzero-support argument then has no premise. All residual source/gradient identities become automatic; the present countertest cannot become a whole-CB uniqueness proof.

## 8. Physical normalization and reproducibility

For y=k O^T x, physical F_x=F_y/k and g_x=g_y/k. Normal derivatives satisfy q_x=k q_y and a_x=a_y, because the physical Herglotz density carries the factor1/k. Thus the normalized A_j above is also w_j times the physical testing normal, and its angular order/type is unchanged. Physical E_x=E_y/k^2. No factor4pi or k has been suppressed in an energy claim.

Reproduce by reading the four exact T025 packet files, reconstructing equations(2)–(8), using the given a1,a2,f and n>=6 inequality, then applying the elementary moment argument. No numerical scattering, truncation, random search, outside-workspace source, fresh service or Lean is needed. Author correctness only; independent review and service NOT_SUBMITTED by this leaf.
