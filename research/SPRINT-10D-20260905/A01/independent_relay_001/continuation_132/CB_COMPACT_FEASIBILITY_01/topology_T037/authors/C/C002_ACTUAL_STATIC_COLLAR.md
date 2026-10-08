# C002 — explicit full-source exclusion collar for the SAME phase-period pair

AUTHOR_RESEARCH; no independent review or service verdict. This is a calibrated spectral/source restriction, not a new full-CB uniqueness mechanism. All lengths below are dimensionless unless divided by k.

## Statement and hypotheses

Fix original k,d and coefficient-one p. Let a=n*pi, b=(n+1)*pi for one fixed integer n>=1, and

 eta=pi/(16 b^2).

Let rho_1(omega)=a+g_1(omega), rho_2(omega)=b+g_2(omega), where both g_j are arbitrary real C-infinity functions on S2 and ||g_j||_infty<=eta. Let D_j be the solid radial sets r<rho_j(omega)/k. Then their actual complete original-plane far fields are unequal. This includes, but does not require, the axisymmetric J037 family.

The claim concerns FULL equality only. It does not prohibit matching degrees0 and1, does not estimate their Jacobian, and gives no full residual lower bound. It is an OLD_SPECTRAL_TOOL_APPLICATION with explicit J037 constants; targeted firstness beyond the checked sources is UNKNOWN.

## Actual geometry and legal field domains

Positive radii hold since a>=pi and eta<pi/2. Also rho_2-rho_1>=pi-2eta>0, so D_1 is strictly inside D_2. Each is a smooth ball-like material with connected wall and exterior. The actual shell Omega=D_2 minus closure(D_1) is smooth, bounded and connected. It lies in the TRUE exterior of D_1; no U_2 value inside D_2 is used.

In dimensionless coordinates the shell lies in A={a-eta<r<b+eta}. Set c=a-eta, e=b+eta, w=e-c=pi+2eta. Domain monotonicity is used only for the Dirichlet spectrum, not for scattering monotonicity.

## Complete second-eigenvalue bound

On the complete spherical shell A, separation into every l,m and v(r)=r R_l(r) gives the one-dimensional Rayleigh quotient

 [int_c^e (|v'|^2+l(l+1)|v|^2/r^2)dr]/int_c^e |v|^2 dr.

For l=0 its eigenvalues are j^2*pi^2/w^2, j>=1. For EVERY l>=1 its first eigenvalue is at least pi^2/w^2+2/e^2, by interval Poincare and r<=e; all higher eigenvalues are larger. Consequently the second eigenvalue, counted with multiplicity across ALL spherical modes, obeys

 lambda_2(A)>=min{4pi^2/w^2, pi^2/w^2+2/e^2}.

This is a bound for the entire spectrum; it neither assumes simple perturbed eigenvalues nor discards nonradial modes.

Let t=1/(8b^2), so pi^2/w^2=(1+t)^(-2)>=1-2t=1-1/(4b^2). Because b>=2pi>1 and eta<=b/4, e<=5b/4. Thus

 pi^2/w^2+2/e^2 >=1+(32/25-1/4)/b^2
                          =1+103/(100b^2)>1+1/b^2.

Also t<=1/8 gives 4pi^2/w^2>=256/81>3>1+1/b^2. Therefore

 lambda_2(Omega_dimensionless)>=lambda_2(A)>1+1/b^2.

The first inequality follows directly from min-max: extend H_0^1(Omega) functions by zero into A; the embedding preserves every Rayleigh quotient and every two-dimensional trial subspace. Restoring physical scale gives lambda_2(Omega)>k^2(1+1/b^2)>k^2.

## The source supplies TWO independent real shell eigenfunctions under equality

Assume for contradiction F_1=F_2 in every mode. Their outgoing difference has zero far field, hence zero outside a sphere by the complete outgoing spherical expansion. Unique continuation in the connected exterior of D_2 gives U_1=U_2 there. Since the second wall is a positive distance from D_1, U_1 is smooth across it and its trace is zero. U_1 already vanishes on its own first wall. Thus Re U_1 and Im U_1 both belong to the real Dirichlet eigenspace at k^2 on the actual shell.

These TWO real functions are linearly independent. Otherwise real alpha,beta, not both zero, would give alpha Re U_1+beta Im U_1=0 on the open shell. Real Helmholtz unique continuation propagates this zero through the WHOLE connected own exterior of D_1. At x=t d for large t,

 alpha Re U_1(t d)+beta Im U_1(t d)
     =alpha cos(kt)+beta sin(kt)+O(1/t),

which cannot vanish identically because the first two terms attain the fixed positive amplitude sqrt(alpha^2+beta^2) along an unbounded sequence. This uses the ACTUAL coefficient-one plane, not arbitrary complex loads or an auxiliary radial wave. Hence the shell eigenspace at k^2 has dimension at least two and lambda_2(Omega)<=k^2, contradicting the paid bound.

## Costs, limitations and relation to prior work

The explicit physical graph-amplitude collar is eta/k=pi/(16 k b^2). It shrinks as n^-2; taking n to infinity would additionally violate fixed bounded support. For any single fixed n, this is a true static full-source restriction on all complete smooth radial perturbations inside the collar, including arbitrary high angular modes. It is not a rank argument and no finite-mode field is solved.

This collar does not itself bound all derivatives or give compactness. If the lead chooses a CLOSED C-infinity compact graph family inside it with fixed derivative/reach margins, every member is excluded from full matching. Standard compactness then yields some finite separating output order, but neither that order nor a quantitative residual gap has been paid here. That standard implication is not a new physical result.

C088 R4's full read proof instead starts at an AUXILIARY radial same-data seed and rules out a differentiable nonzero-plane incidence return using the complete shell spectrum. Its source mechanism is close, but its conclusion is a path restriction. C002 has fixed original p throughout and gives an explicit static collar by proving the second-eigenvalue inequality. Neither result justifies transferring C088's auxiliary-source rank/cost to the J037 plane-source Jacobian. The local eigenvalue/source obstruction is an old method; do not advertise its calibration as terminal novelty.

## Dependencies and reproducibility

No imported paper theorem is needed beyond standard complete outgoing expansion, real Helmholtz unique continuation, interval Poincare and Dirichlet min-max; all application steps and the exact shell estimate are above. The outgoing expansion and unique-continuation arguments are also explicitly reconstructed in the fully read T036 packet002 PROOF sections1-2. C033 is not used here. Independently check w, the v=rR energy transform, both min-max terms and real-source independence. No numerical calculation or finite spectrum is a premise.

First unresolved J037 arrow: exact finite-output nonlinear correction with paid cost and distinctness outside any excluded collar, followed by compatibility with ONE fixed smooth compact family as outputs increase. The present collar is not a proof of nonexistence in that broader family.
