# Independent finite-N and direct-third reconstruction

Run: `20260909T002735Z_cc09b51f4648`.
Helper: `spectral_audit`; `RH_MODE=AUDIT_RH`; inherited GPT-6 Astra / ultra.
Input: original submitted `../prompt.md`, appended finite-order and direct-third proofs, approximately lines 592–1527. Previous verdicts and finite numerical agreement are not premises.

No genuine error or gap was identified in these two groups. The review below follows the submitted group order. First-order existence/certificate and frozen quadratic construction are explicit carrying inputs separately checked by the root; the review checks how their exact formulas and estimates enter the two groups. This report does not replace those independent carrying checks or the root's final verification.

## Finite-order group, Section 1: the fixed prefix

The data retained are U_1=W_p-U_0, the previously fixed U_2=Z with graph coefficient g, and the direct U_3=T with graph coefficient h. The new induction starts at n=4. For N=3 the collection of new v_4,...,v_N is empty and the direct third theorem supplies the conclusion. No induction step changes a coefficient in the fixed prefix.

The incident polynomial has coefficient p-U_0 at degree one, v_j at degrees j>=2, and base U_0. The common finite total polynomial therefore has exactly that incident and the outgoing part epsilon V_p+sum epsilon^j U_j^s. This verifies the coefficient convention needed later.

## Finite-order group, Section 2: angular algebra and coefficient classes

For each fixed azimuthal order m the factor e^(im phi)(1-t^2)^(|m|/2) is the polynomial Psi^m or conjugate(Psi)^(-m) on the real sphere. Multiplication of two such factors produces the same factor for m+n and an integer nonnegative power of 1-t^2. Entire finite-exponential-type amplitudes are closed under finite products and under F(t) -> conjugate(F(conjugate(t))). Hence all products and real projections used in the induction preserve the class.

Cauchy estimates for an entire amplitude of finite exponential type give Taylor coefficients bounded by C A_1^n/n!. Multiplication by the fixed order-m factor raises polynomial degree by |m|. Thus a Taylor polynomial through degree l-|m|-1 is orthogonal to every degree-l harmonic. The remaining tail has size C B^l/l!; all fixed shifts and polynomial factors are absorbed by increasing B. Conversely, at a fixed m the normalization of associated Legendre polynomials and their fixed derivative order cost only polynomial factors in l. Their full coefficient formula bounds the residual polynomial by C^l(1+l)^q(1+|t|)^l. Summation with an A1 bound proves an entire amplitude of finite exponential type. Low-degree exceptions are finite and harmless.

The radial class fixes M,C,A separately for each coefficient field. It asserts no bound common to all induction orders. This is exactly the class needed for finite induction.

## Finite-order group, Section 3: complete radial estimates

The finite Hankel-square polynomial has highest coefficient D_l^2. Direct division of its factorial coefficients gives

    A_(l,q-1)/A_(l,q) = 2q/[(2q-1)(l+q)(l-q+1)].

The displayed upper estimate by 2/[(l+1)(l-q+1)] is valid: q<=l and q>=1 imply q(l+1)<=(2q-1)(l+q). Repeated comparison of terms from the highest degree bounds the normalized positive sum by exp(2r^2/(l+1)); taking its square root gives (3.2). The normalized regular series is bounded by exp(r^2/[2(2l+3)]), giving (3.3).

The exact reversed finite Hankel expression has products p_(l,s) with all factors in (0,1]. Extending the summands by zero when s>l and dominating by M^s/s! on 0<r<=M proves uniform dominated convergence. Its limit is e^(ir)e^(-ir)=1. The real part of i h_l is -y_l, so the normalization U_l has precisely the stated sign and tends to one. The regular normalized power series tends to one by the same factorial domination. This establishes eventual bounds 1/2<=J_l,U_l<=2 without a formal asymptotic substitution.

For all l>=2 the positive Hankel polynomial exceeds Q_1, hence the phase increase between a and b lies in (0,pi). This gives Delta_l>0 for every such degree, not only for large l. For l=0, pi<b-a<3pi/2 excludes determinant zero. The l=1 compatibility is therefore the only resonance.

The eventual positive product j_l(b)|y_l(a)| is at least (b/a)^l/[4a(2l+1)]. The competing product is at most 16(a/b)^(2l+1) times this product and eventually at most half. Consequently the precise lower bound is (b/a)^l/[8a(2l+1)], as asserted.

All fixed radial derivatives introduce finitely many neighboring indices and polynomial factors. Since D_l<=2^l l!, an A2 irregular coefficient times D_l still has an A1 bound after geometric factors are incorporated. Angular derivatives similarly cost only fixed polynomial or degree-shift factors. The complete fields and all derivatives thus converge on every real compact annulus away from zero.

## Finite-order group, Section 4: entire/outgoing interpolation

The Cramer expressions solve the two radial boundary equations with exactly the stated signs. The determinant lower bound and D_l/l!<=2^l give geometric regular coefficients. E_l>=(l+1)! supplies the second factorial in the irregular coefficient estimate. The finite resonant degree is solved for all three m by beta_1m=F_a,1m/y_1(a), alpha_1m=0, with the second trace supplied by the complete projected compatibility.

The split is exact:

    (alpha+i beta)j_l + (-i beta)h_l = alpha j_l+beta y_l.

The solid-harmonic expansion uses x dot x, the complex bilinear polynomial, and is entire also at the origin. On each complex compact ball the harmonic polynomial grows by at most a geometric and fixed polynomial factor in l, while the regular-series denominator supplies E_l. Geometric alpha+i beta coefficients therefore yield locally normal convergence on all C^3. Enlarged compact sets and Cauchy estimates give all complex derivatives, and the Helmholtz equation holds termwise everywhere.

For the Hankel sum the A2 estimates give smooth convergence on every real compact annulus r>0. At any fixed r_0>0 its smooth trace has a unique outgoing spherical Poisson extension with coefficient -i beta_lm. Modal equality identifies that extension with the constructed sum. This proves genuine radiation and smooth far field without interchanging an infinite angular series and a large-radius asymptotic.

## Finite-order group, Section 5: the full induction and moving flux

Expansion of each epsilon^j U_j(R+d_R) gives the coefficient of degree n exactly as (5.2): sum over 0<=j<n and 1<=s<=n-j, with the ordered positive compositions k_1+...+k_s=n-j. The factor 1/s! is the ordinary radial Taylor factor. No s=0 term can contribute at degree n because j<n. Every sum is finite. Fixed derivative traces belong to the angular class and its algebra property handles all products.

The finite P_epsilon^<n is an exact Helmholtz field throughout r>0. The actual moving shell is therefore in its domain, including inward perturbations of the inner sphere. Its boundary trace first begins at degree n. Since its leading normal derivative is kappa_R Psi, the complete degree-n flux is

    Im integral conjugate(epsilon^n L_R) kappa_R Psi R^2
      = -epsilon^n R^2 kappa_R Im integral conjugate(Psi)L_R.

Normal and area corrections, and the next normal derivative terms, contribute only at degree n+1. Divergence zero equates the two outward-from-the-ball fluxes because the annulus's inner outward normal is their negative. This gives (5.3), with the correct sign and physical area factors. The Wronskian relation for tau then proves Im(delta_+)=0.

The exact projections are 4/5 onto conjugate(Psi) and 2/5 onto t, while Psi^3 and t Psi^2 have no degree-one component. The constant produces Psi. The displayed real conjugate-paired correction therefore controls one real Psi coefficient and two complex coefficients, exactly five real parameters. The correction involves global sphere polynomials, so both poles are included. Substitution gives all three complex l=1 trace compatibilities.

Adding epsilon^n rho_n changes degree n of the boundary trace only by U_0'(R)rho_n=kappa_R Psi rho_n. All products with positive-order fields or old displacements enter at higher degrees. Adding epsilon^n U_n contributes only U_n(R) at degree n. These two contributions cancel the old load exactly, leaving the prefix unchanged.

The actual U_1 has geometric incident coefficients and A2 outgoing coefficients, so is in the radial class. The frozen quadratic and constructed direct-third fields have the same class by their explicit interpolation formulas. Their graph coefficients lie in the real angular algebra. Thus the induction starts with the fixed third seed and runs through any chosen finite N.

## Finite-order group, Sections 6–7: genuine errors and endpoint polynomials

For a fixed N all coefficients and all required derivative bounds are finite. Small real epsilon makes the two graphs positive, nested and contained in fixed compact annular neighborhoods. Finite Taylor's theorem gives the actual residual O(epsilon^(N+1)) on both entire surfaces in every fixed smooth norm.

On the fixed truncated exterior, the zero-inner-trace Helmholtz form with exact outer outgoing DtN is Fredholm of index zero: a positive mass addition is coercive and the removed mass operator is compact. Its kernel is zero because every imaginary DtN multiplier is strictly positive, forcing each outer trace coefficient to vanish, after which Cauchy uniqueness gives zero field. No positive lower bound uniform in harmonic degree is claimed or needed for this kernel argument. The inverse persists uniformly along the small graph path by a Neumann series.

A fixed H^(1/2)-to-H^1 lifting of the inner residual, supported away from the outer sphere, gives a uniform H^1 bound on its solution. Thus (6.2) follows by trace continuity. The difference between the actual total field and the finite polynomial is outgoing because their entire incident parts are equal. Its boundary datum is exactly the negative residual. The fixed-sphere Green map is bounded H^(1/2)->C^m for every fixed m, using the smooth observation kernels and the bounded DtN map into H^(-1/2). The actual scattered far fields consequently differ from the common outgoing polynomial by O(epsilon^(N+1)). Their difference has the stated order.

Smooth inverse dependence and local elliptic estimates give the corresponding field remainder on every fixed compact subset of the open base exterior. Outside the truncation sphere the same conclusion follows through the outgoing spherical extension and local estimates. The constructed coefficients are therefore genuine Eulerian coefficients of the physical families.

The endpoint modification is epsilon^(N+1) times the fixed entire field -sum_(j=2)^N v_j. Linearity in the incident field and the same uniform inverse bound show that its scattered response is O(epsilon^(N+1)), despite the epsilon dependence of the obstacles. At epsilon=1 the incident terms cancel algebraically to p. Neither admissibility nor small error at that endpoint follows or is claimed. There is no exchange of N and epsilon limits and no common entire-function bound across N.

## Direct-third group, Sections 1–4: its exact frozen load and correction

The direct proof uses W=W_p-U_0 and the already fixed g,Z,v_2. Differentiating the j_1 equation gives j_1''(R)=-2kappa_R/R and j_1'''(R)=(8/R^2-1)kappa_R. The complete cubic coefficient is

    T+f Z'+g W'+f^2 W''/2+fg U_0''+f^3 U_0'''/6+h U_0'.

Thus Q^(3)=f Z'+g W'+f^2 W''/2 and eta=h-2fg/R+c_R f^3 give the stated third boundary equation. No interpolation shift is omitted: it is already in W and in the frozen g.

Canonical A1 and quadratic A2 coefficient estimates establish actual inward collars before the flux computation. On the quadratic graphs the finite exact field U_0+epsilon W+epsilon^2 Z has first nonzero trace epsilon^3 B_R. The degree-three current is exactly the negative imaginary Psi projection of B_R times R^2 kappa_R. The extra real multiple of kappa_R Psi drops out, yielding the stated Q^(3) compatibility. The 4/5 and 2/5 projections then resolve the m=-1 and possible m=0 components as well as the real m=1 component. All corrections are real global polynomials before h is reconstructed.

## Direct-third group, Sections 5–8: regularity and physical realization

W has azimuthal sectors 0,1,2; f has -1,1; g has -2,-1,0,1,2; Z has -1,1,3. Hence the complete Q^(3) has support contained in {-2,-1,0,1,2,3,4}, with A1 coefficients by the angular algebra. The regular correction eta adds only finitely many modes. Cramer interpolation, the full determinant estimate, and the same solid-harmonic/Hankel arguments produce entire v_3 and genuine outgoing T^s with actual inward collars, satisfying both complete boundary identities.

The cubic graph and cubic entire incident give a smooth pulled-back inverse and smooth right-hand side. Four bounded parameter derivatives in each fixed norm follow from that inverse and the local elliptic estimates; alternatively the already justified finite residual argument gives the same order directly. Subtracting through degree three leaves zero incident remainder for this cubic path. Outgoing uniqueness identifies the first and second coefficients with the fixed W,Z and the third with T. Thus the common scattered coefficients are 0,V_p,Z^s,T^s and the genuine full far-field difference is O(epsilon^4) in every fixed C^m norm.

The new selected v_3 is not asserted equal to -v_2 from the earlier endpoint-preserving cubic quadratic construction. The fixed-third-seed finite-N construction respects this distinction and starts altering the data only at order four.

## Evidence boundary and reproducibility

All calculations above are reconstructed from the submitted formulas and full estimates. The appended finite Fraction checks are transcription evidence only; they cannot prove the all-degree identities, collar convergence, flux identity or finite-N physical remainder. No such finite output or historical native status was used as an existence proof here. The first-order infinite inverse/certificate and the frozen quadratic construction remain named carrying mathematical proofs rather than imported statuses.

No first unsupported implication was found within either delegated group. The review records for these groups were appended to `statement_checks` with helper tags `spectral_audit_finiteN` and `spectral_audit_direct_third`.
