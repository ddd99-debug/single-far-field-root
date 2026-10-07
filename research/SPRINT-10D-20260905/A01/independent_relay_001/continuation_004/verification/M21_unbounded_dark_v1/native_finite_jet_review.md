# Independent finite-jet appendix audit

Run_id: 20260908T160654Z_779bc5f31b7a

RH_MODE = AUDIT_RH. Allowed history: the exact supplied proof packet only. This is a bounded mathematical subreview, not the final aggregate verdict. No historical verdict was used.

## Scope and hypotheses

Audited the complete finite-point-jet classification appendix, Sections 1–8, in its written order. The abstract assumptions are: a real spherical multiplier T with eventual nonzero coefficients and neighboring ratios tending to rho and rho^(-1), where 0<rho<1; independent real vectors a,b defining Y; and a complex distribution supported at a finite set. The application additionally imports the supplied denominator-isolation statement for j_l(beta), l != 1.

## Result

No critical error or reasoning gap was identified in this appendix. The separation lemma and the exact polar algebra prove the stated classification, including its smooth-correction variant. The classification applies at order at most one exactly as used by the main proof: nonzero atoms are excluded everywhere, and every surviving dipole must be supported at a zero of Y and have the prescribed real phase matching.

First unsupported or false line within the abstract finite-jet proof: none identified.

## Sequential reconstruction

### Finite-jet appendix §1: multiplier assumptions and Theorem 1 conventions

- The eventual ratio a_(l+1)/a_l -> rho in (0,1) yields a geometric upper bound and hence C-infinity convergence of the zonal Legendre series with all fixed derivatives.
- Real independent a,b make Y vanish at exactly the two antipodal points q_±; both a,b are tangent there.
- Positive evaluation derivative convention is carried consistently into eta_q and all subsequent pairings.

Critical errors: none. Gaps: none.

### Finite-jet appendix §2: exact harmonic reduction (2.1)-(2.9)

- The degree-(l-1) product component equals (grad u dot grad psi_l + l u psi_l)/(2l+1); subtracting it gives the degree-(l+1) component.
- Duality of the real multiplier T gives Pi_l R_T mu=A_l Pi_l F+B_l Pi_l W with the stated sign of W.
- Degree zero is separately handled: T applied to u times a constant is a_1 u times that constant and W annihilates constants.
- The neighboring multiplier assumptions imply A_l/a_l -> c>0 and l B_l/a_l -> d>0.
- Multiplication by u,v connects only adjacent degrees, so smooth z gives rapid decay after division by a_l.

Critical errors: none. Gaps: none.

### Finite-jet appendix Lemma 2, §3.1: diagonal jet asymptotics

- The finite Taylor expansion at scale 1/l follows from the exact P_l^(r)(1) formula and yields J_0(|x-y|).
- Applying top homogeneous jet symbols gives the positive diagonal integral in (3.5). A nonzero homogeneous polynomial cannot vanish on the whole real unit circle.
- A degree-n and degree-(n+1) top-symbol cross term has odd total degree and integrates to zero, preventing cancellation after weighting the latter by l^(-1).

Critical errors: none. Gaps: none.

### Finite-jet appendix Lemma 2, §§3.2-3.4: separation and antipodal support

- In the integral representation of P_l(cos vartheta), at fixed nonpolar vartheta each D-th coordinate derivative is bounded by a constant times l^D times the modulus to power l-D; Gaussian endpoint localization contributes l^(-1/2).
- With n=max(ord F,ord W-1), all diagonal top terms survive at scale C_l l^(2n), their mixed term vanishes, and all lower-order/off-diagonal terms are negligible.
- The n=-1 case gives squared norm of order l^(-1), which also contradicts rapid decay.
- Pushforward under the antipodal map gives the exact (-1)^l identity for every jet. Applying the preceding argument along even and odd degrees annihilates both sum and difference jets, hence all original jets.

Critical errors: none. Gaps: none.

### Finite-jet appendix §4: exclusion away from the zeros of Y

- Where u or v is nonzero, F=0 permits the exact real-distribution representation mu=Y lambda.
- Substitution yields W=div(X lambda) for X=(a cross b) cross theta.
- At any nonzero X(q), the top jet symbol of div(X lambda) is the product of the nonzero linear symbol X(q) dot xi and the nonzero top symbol of lambda. Thus it cannot vanish.
- Disjoint local tests separate contributions at distinct source points.

Critical errors: none. Gaps: none.

### Finite-jet appendix §5: exact polar classification

- The invertible real matrix converting (x,y) into (u,v) converts (nu_R,nu_I) into (mu_R,mu_I) with the same determinant factor in both F and W.
- With positive evaluation derivative jets, multiplication by coordinates differentiates the jet polynomial, yielding Q_xi-P_eta=0.
- Using that equation, all orthographic curvature terms in W cancel exactly, leaving xi Q-eta P=0.
- Polynomial coprimality yields P=xi H,Q=eta H; rotation invariance forces H to be a real polynomial in xi^2+eta^2.
- The intrinsic recurrence Delta J_m=J_(m+1)-(2m+1)(2m+2)J_m follows from the exact chart Laplacian and Euler identities on homogeneous jets; its monic triangular form spans exactly real polynomial Laplacians of eta_q.

Critical errors: none. Gaps: none.

### Finite-jet appendix §6: completion and countertests

- The smooth-correction alternative implies the hypotheses of Lemma 2, hence F=W=0 and the polar classification; classified sources conversely make every harmonic block vanish, including exceptional low degrees.
- Direct differentiation gives T eta_q=Y K'(theta dot q) with the correct positive sign.
- T eta_q cannot vanish because the source would otherwise have only finitely many harmonic coefficients and would be smooth and point-supported.
- The displayed formula for Delta(Y H(t)) has the correct -4t H' term.
- Since the highest-order term of a nonconstant polynomial Laplacian of eta_q has odd order at least three, there are no atomic or genuine quadrupole exceptions.

Critical errors: none. Gaps: none.

### Finite-jet appendix §§7-8: spherical transfer application and dependency scope

- The fixed-argument j_l power series gives the stated first correction and O(l^-2) remainder, hence both adjacent ratios with rho=alpha/beta.
- Nonvanishing denominators are imported from the separately supplied parent denominator-isolation appendix; that boundary is explicit and is outside this bounded subreview.
- The matched values Y(q_i)=g_i and Im(conj(g_1)g_2) !=0 put both source points off the two zeros and make the real coefficient vectors independent.
- The application concludes only the phase obstruction conditional on a nonzero finite-jet source; it does not claim to supply the aperture compactness or the moving-wall bridge.

Critical errors: none. Gaps: none.

## External-reference boundary

This appendix imports no theorem from an external paper. Its harmonic identities, jet separation, and polynomial classification are derived in the packet. Its spherical-transfer application relies on the separately supplied denominator-isolation appendix; the root audit owns that dependency check. No literature search was used as a substitute for any of the displayed derivations.

## Reproducibility and scope limitations

Reproduce the audit by checking the displayed harmonic multiplication identities, differentiating the finite Legendre Taylor expansion, treating each antipodal parity separately, and solving the two polynomial equations at each pole. The eight detailed statement-check records are persisted in memory/20260908T160654Z_779bc5f31b7a/statement_checks.jsonl under reviewer finite_jet_audit. No numerical experiment, formal proof, runtime change, source edit, or global claim promotion is part of this subreview. Main-screen compactness, thickening, and the overall theorem remain the root audit's responsibility.

