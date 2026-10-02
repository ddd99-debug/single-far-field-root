# B substantive first checkpoint

Evidence level: AUTHOR_DERIVATION, not reviewed or verified. CB and SC unresolved.

## Actual finite geometry and source

Fix the original k>0, axis e3=d. Let E be the triaxial ellipsoid with semiaxes (1,6/5,7/5), and D_-=(1/k)E. For a dimensionless R>2 take D_+(R)=(R/k)E. Both complete materials are smooth strictly convex ball-like, strictly nested and nonspherical; neither has a shared wall. This is a concrete test family, not a matched seed. U=p+s is the actual coefficient-one plane response of D_- on its whole exterior. Only s is outgoing. F=U on the complete outer ellipsoid and q=its actual outer normal derivative.

Let a=partial_nu U on the inner wall and C=Tr_outer P_inner^out. The exact real differential is L(h,t)=-C(a h)+q t. This serves only to define the attack.

## Full real adjoint and first nonautomatic computation

Using Re integral(conj(test) field) as real pairing, L* psi=(-Re(conj(a) C*psi), Re(conj(q)psi)). C* is the conjugate transpose of the full outgoing Poisson kernel, hence is represented by an incoming background single layer differentiated at the inner wall. No complex inner load is a physical control.

All annihilators obey BOTH pointwise phase constraints. Where q is nonzero they have form psi=i q v with v real, subject also to Re(conj(a) C*(i q v))=0. This form does not authorize division across q zeros. Exact correction requires F-C(a h)+q t=0 at every q zero too; smooth correction requires smooth real divisibility, beyond pointwise vanishing.

First nonautomatic range question: for the actual F, does an outer real t exist such that the unique outgoing solution with outer boundary value -F-q t continues throughout the actual shell to the inner wall and has inner trace -a h for a smooth REAL h? Analyticity of the outer target alone does not answer either continuation or real divisibility.

## Named mechanism under test

Mechanism B-R: enlarge a nonspherical trial wall into the far region, use analytic/weighted inner controls, and solve the outer real phase first; hope this makes the remaining actual residual small enough for bounded correction.

At the positive e3 pole x_R=(7R/(5k))d, nu_+=d. Put M0=r|s(x_R)| and M1=r|partial_d s(x_R)|, bounded uniformly for all sufficiently large R by the full exact scattering representation. Then

 Im(conj(q)F)=-k+O(1/r),
 |K h(x_R)|<=A ||h||/r.

For real outer t the q t term disappears from this exact scalar projection, giving a lower bound ||h||>=c r whenever the full linear residual is cancelled. The constants come from the actual full inner inverse/Poisson kernel, not a truncated multipole matrix. Analytic weighting cannot remove the bound for any control norm continuously controlling the indicated physical norm. A detailed proof and the one-phase-first repair test are being written. This is a source-dependent actual-residual obstruction for this mechanism, not full-class uniqueness or exclusion of nonremote candidates.

## Strongest hostile tests retained

1. C069 does not exclude a specially attainable analytic residual; our cost must therefore be proved for F itself.
2. At q=0, the projected scalar equation is vacuous: the full complex equation and regular divisibility remain.
3. A fixed-inner far-region exclusion alone is not a terminal contribution. Joint geometry may change its scattering amplitude with R, leaving the bounded-background regime; this is the precise escape that must remain open.
4. Candidate A has not been inspected. B remains available in this same context for an actual candidate-specific test.

First open arrow: establish actual second-phase correction with geometry-preserving cost outside the tested bounded-background remote regime. No new carrying theorem or verification submission is claimed.
