# Independent geometry and fourth-order audit

Run: 20260910T124101Z_41af890810ad  
RH_MODE: AUDIT_RH  
Role: bounded independent mathematical auditor  
Requested model policy: gpt-6-astra / ultra; effective backend identity remains UNVERIFIED.  
Visibility: the submitted prompt, local AGENTS.md, the sequential-verification skill, and this auditor's own outputs. No other run, author workspace, or audit was read.

The current GEOMETRY.md and FOURTH_ORDER.md were read in their written order from the complete copies in prompt.md (lines 1424–2263). The introductory statement and local definitions were read first. This audit found no critical mathematical error or gap in the assigned downstream arguments. The root separately audits the generic inverses, exact certificates, and actual input constructions in PROOF Lemmas 1–6; this report does not accept those premises from historical acceptance and does not make the whole submitted package globally conditional.

## Exact scope and dependencies

The original target remains fixed positive k, fixed d, coefficient-one exp(i k x·d), and the full admissible smooth connected-exterior obstacle class. The local objects are the two simple positive j1 roots a<b, real nonzero A_r=j1'(r), q=rho exp(i phi), U0=j1 q, the selected first field F=p+s1, W=F-U0, and the selected repaired second field Z=J+s2. All radial primes are taken before restriction. Heights are dimensionless and physical heights are divided by k.

The used input signatures are: factorial outgoing traces and v=conjugate(u) at both walls for F; the exact real r_l,s_l scalar representation and factorial r_l h_l(a), geometric s_l bounds for Z1 and J; the complete factorial (-1,3) solution satisfying (G5); and the complete m=0,2 paired inverses for cubic construction, with m=0,1,2,3 for the fourth noncentral pairs. Actual source membership is checked below. None of those signatures is inferred from a finite diagnostic.

## Sequential checks: GEOMETRY.md

### Definitions and input boundary

Differentiating j1''+2j1'/r+(1-2/r²)j1=0 gives, at a zero, j1''=-2A/r and j1'''=(8/r²-1)A. Both formulas have the stated signs. The first-wall equations give u=-A rho h and v=-A rho conjugate(h), consistent with v=conjugate(u). Since v=rho² psi, h/rho=-conjugate(psi)/A; thus H is real and smooth, including at the poles. Formula (G2) follows by substituting these identities. The scalar formulas (G3) and their convergence properties are used with exactly the parent-audited signature above.

The incidence I2=(1-eps)U0+eps p+eps²(1-eps)J/2 has derivatives U0, p-U0, J, -3J at orders zero through three, and endpoint p. No coefficient of the original endpoint is changed.

### Lemma 1: second height and polar division

For B=Z+2HF'+H²j1''q, direct multiplication gives precisely the three amplitudes (G7). The scalar equation gives Im B1=g+2 Im(conjugate(h)U+hV)=0. Equation (G5) gives B3-conjugate(B_-1)=0. Hence B/q is real off the poles.

Since W'=F'-Aq, the second composition equation is equivalent to K=2H-B/(Aq). Substitution of j1''=-2A/r gives all three coefficients in (K), including 2h²/r and 4|h|²/r.

The polar argument is complete: z3, h-bar V, and rho h-bar² all contain rho³. Thus B3 contains rho³, its paired B_-1 contains rho³, and the quotient's order +/-2 amplitudes contain rho². The central B1 contains rho; its quotient is a real smooth t function. Uniqueness follows on rho>0 and then by continuity. This proves exactly the stated real smooth second height, not a nonlinear zero wall.

### Lemma 2: factorial traces and inward extension

The supplied positive Hankel-modulus bound (G8) gives the ratio (G9) on each fixed annulus. Repeated use of h_l'=l h_l/r-h_(l+1) adds only fixed polynomial factors in l: the shifted double-factorial ratio is a product of finitely many O(l) terms.

For fixed azimuthal order, the angular functions equal (omega1 +/- i omega2)^m P_l^(m)(omega3). The monomial-coefficient bound 3^l follows from b_(l+1)<=2b_l+b_(l-1); finitely many derivatives add polynomial factors. A factorial trace therefore dominates every differentiated series by the summable expression (G10). Uniform termwise differentiation supplies a smooth Helmholtz field on every compact annulus with r>0, including an actual neighborhood below a.

For radiation, the positive polynomial for |r h_l(r)|² is decreasing in r, giving r|h_l(r)|<=a|h_l(a)| for r>=a. The recurrence and the same bound for l+1 give a polynomial-in-l majorant for r|h_l'-i h_l|/|h_l(a)| on the whole exterior. Each fixed degree has vanishing Sommerfeld remainder. Factorial summation justifies its limit and angular derivatives. This is an actual radiation proof.

The regular j_l series and geometric s_l bounds give all derivatives of J on bounded sets. Its leading solid harmonics and the entire power series in r² remove the origin. This stronger extension statement uses factorial traces; it is not asserted for arbitrary rapid traces.

### Lemma 3: second-order approximate family

The identities in (APP) follow from the exact I2 polynomial. At eps=0 the pulled-back trace and its first two derivatives are respectively 0, W+AqH, and Z+2HW'+H²j1''q+AqK, and all vanish by already checked equations. The integral Taylor remainder has the correct factor eps³/2 and weight (1-tau)².

The fields are defined on both sides of the moving walls by Lemma 2. Compactness therefore bounds the remainder in every C^m norm. A small common parameter interval preserves positive radii and a strict gap greater than (b-a)/2. Positive smooth radial graphs are embeddings, bound distinct nested open sets, and have connected exteriors via radial paths to a large sphere. Scaling by 1/k is exact. The common field has outgoing scattered part but only an O(eps³) boundary residual; it is not claimed to be either exact physical solution.

### Lemma 4: complete cubic equations

Direct composition gives
T+3HZ'+3KW'+3H²W''+3HKj1''q+H³j1'''q+AqM=0.
Substituting W'=F'-Aq and W''=F''-j1''q yields (M3):
M=-B/(Aq)+3K+6HK/r-6H²/r+(1-8/r²)H³.

All seven coefficients in (QC) were checked by multiplying HZ', KF', and H²F''. In particular K_odd=2H, while HZ' and H²F'' have only even modes. Thus Q_-1=6hU, Q1=6(conjugate(h)U+hV), and Q3=6conjugate(h)V, with no other odd terms. The four even coefficients agree term by term with the submitted formulas.

Reality of B/q is exactly B_m=conjugate(B_(2-m)), producing the three paired equations and Im t1=3g in (CUBIC). Upper partner orders 4,3,2 force the corresponding lower B amplitudes to contain rho^4,rho³,rho². After division, the quotient has its required orders 3,2,1 with smooth normalized amplitudes. The central real order-one amplitude divides smoothly by rho. Both even pairs are retained.

### Lemma 5 and corollary: I2 scalar obstruction and explicit path change

On unchanged I2, T=-3J+s3. The central equation yields y_l Re alpha_l+j_l Im alpha_l=3r_l y_l+6s_l j_l. Nonzero determinants for l>=2 force alpha_l=3r_l+6i s_l. At l=1 the existing compatibility fixes Re alpha1=3r1 and leaves Im alpha1 free.

Since r_l,s_l are real, |alpha_l|²=9r_l²+36s_l², so factorial r_l h_l(a) makes rapid alpha_l h_l(a) equivalent to rapid s_l h_l(a), exactly QTAIL. For fixed azimuthal order, repeated spherical-Laplacian integration by parts gives necessity of rapid coefficients for a smooth trace; polynomial harmonic derivative bounds give sufficiency. The exterior Hankel estimates support smooth outgoing convergence down to a. There is no inward-extension assertion from rapidity. The (-1,3) equation is exactly three times (G5).

Adding eps³(1-eps)J preserves endpoints and derivatives through order two and changes the third incident derivative from -3J to +3J. Thus T_odd=3Z has exactly the required incident and outgoing parts. This is the explicit I3 path change, not a proof of the unchanged I2 cubic jet.

### Lemma 6: actual factorial cubic sources and full cubic jet

A factorial associated-Legendre series has normalized amplitude bounded by C exp(B|t|) on the entire t plane, by the 3^l monomial bound and factorial summation, absorbing fixed polynomial factors into B. Fixed radial derivatives preserve this property using the radial recurrence and shifted Hankel bounds; regular J and p have the same property. Taylor-coefficient conjugation also preserves it.

The normalized functions h/rho, beta/rho² and kappa are entire of finite exponential type. For beta this follows from the upper B3 divided by rho³, so no unproved endpoint cancellation is assumed. In (QC), conjugate(Q0)-Q2 is entire of finite exponential type, and [conjugate(Q_-2)-Q4]/rho² is in that same class. The respective powers are rho² for Q_-2 and rho^4 for Q4. These are exactly m=0 and m=2 inverse inputs.

The factorial coefficient conversion is valid. Taking an m-fold entire antiderivative preserves finite exponential type after enlarging constants. Cauchy's estimate at radius l/max(1,T) bounds its l-th derivative on [-1,1] by C K^l. Rodrigues and l integrations by parts give coefficient bound C(2l+1)K^l/(2^l l!). Termwise m-th differentiation on compact sets then gives the desired R_l^(m) expansion, with the integration polynomial disappearing.

The paired inverse outputs therefore give factorial E in modes -2,0,2,4; Lemma 2 gives its inward extension. Together with T_odd=3Z, all cubic equations hold, and Lemma 4 supplies real smooth M.

The identity M_even=6(K-2H) checks independently. B_odd/q=-3A K_even-3j1''H²; therefore -B_odd/(Aq)=3K_even-6H²/r. The remaining even terms in (M3) are 3K_even+12H²/r-6H²/r, leaving 6K_even. All other terms are odd, and M has only orders -3 through 3.

Expanding I3 gives exactly the -eps^4 J term in (APP3). Vanishing derivatives through order three, inward extension, compactness, and Taylor's remainder yield the actual O(eps^4) C^m residual and the asserted small-parameter geometric admissibility.

### Lemma 7: fourth equation and all poles

The fourth composition derivative is exactly
Y+4HT'+6KZ'+6H²Z''+4MW'+12HKW''+4H³W'''
 +(4HM+3K²)j1''q+6H²Kj1'''q+H^4j1''''q+AqN.
The substitutions W^(j)=F^(j)-j1^(j)q give every sign and factor in (HEIGHT4), with Q4star as stated.

Twice differentiating the radial ODE gives
j1''''+(2/r)j1'''+(1-6/r²)j1''+(12/r³)j1'-(12/r^4)j1=0.
At a root this reduces to j1''''/A=4/r-40/r³.

The explicit I3 polynomial has fourth incident derivative -24J. Products of the already established supports place Q4star in modes -3 through 5. The same phase reflection pairs (-3,5), (-2,4), (-1,3), (0,2), with real central mode 1. The upper factors rho^5,rho^4,rho³,rho² pass to the lower amplitudes of B4star and produce quotient factors rho^4,rho³,rho²,rho. Thus (PAIR4) plus standard smooth amplitudes is necessary and sufficient for real smooth division and the stated fourth height.

### Scoped theorem and scope limitations

The theorem is the combination of the preceding results with their explicitly identified input signatures. It keeps the I2 and I3 conclusions separate, preserves the exact physical coordinate change and endpoint, and does not claim exact nonlinear or endpoint obstacles. The downstream fourth-order paper advances the earlier displayed next arrow to the scalar QTAIL4 criterion. Historical provenance text in the GEOMETRY header is not used as mathematical evidence; its correction is assigned to the root's packet/provenance audit.

## Sequential checks: FOURTH_ORDER.md

### Definitions

The current I3 is exactly the one used above. Q4 agrees with Q4star, and f=24 Im J1-Im(Q4)_1 is the correct real central source because Y=-24J+s4. The u_l,v_l formulas are the real two-by-two inverse for y_l u_l+j_l v_l=f_(r,l), with determinant D_l=y_l(a)j_l(b)-y_l(b)j_l(a). Their symbols are distinct from the earlier r_l,s_l.

### Lemma 1: actual factorial source

All relevant field amplitudes and fixed radial derivatives have entire normalized amplitudes of finite exponential type. The upper-partner formulas give the same property for H,K,M after polar division. For any product of azimuthal modes m_j, the total rho power sum |m_j| is at least |sum m_j| and has the same parity. Thus every order-one product in Q4 contains rho times an even extra power, which is a polynomial in 1-t². Products and coefficient conjugation preserve finite exponential type. The checked antiderivative/Rodrigues argument therefore gives factorial f_l for the actual infinite sources, not only finite products.

### Lemma 1: moving-shell flux and degree-one compatibility

The exact Helmholtz polynomial Uapp and its two radial graphs are well-defined across both boundaries. Their boundary trace has expansion eps^4 C_r/24+O_(C^s)(eps^5), where C_r=-24J+Q4+qL_r and L_r is real. This follows from the checked fourth derivative with no fourth height; the lower three derivatives vanish. Fixed smooth fields and polynomial graph maps justify the order-five remainder.

For a radial graph R(omega), the oriented normal derivative times area is
sigma [R² partial_r U- grad_S R·grad_S U] dOmega.
At eps=0 this is sigma r² A_r q dOmega; corrections are O(eps). Multiplication by an O(eps^4) Dirichlet trace leaves these corrections at order at least five. No graph-measure or tangential term survives at order four.

Helmholtz gives div Im(conjugate(Uapp) grad Uapp)=0 exactly. Integrating over the shell uses sigma_b=+1 and sigma_a=-1. The order-four coefficient is therefore the stated signed sum of r² A_r integral Im(conjugate(C_r)q). The qL_r contribution is zero since L_r is real. The azimuthal integral equals 2pi integral rho f_r dt with a positive sign: Im(conjugate(C1)rho)=-rho Im C1=rho f_r. Orthogonality gives integral rho f=4 f1/3 because R1=rho and integral_(−1)^1 rho² dt=4/3. Consequently b² A_b f_(b,1)=a² A_a f_(a,1). No fourth inverse, radiation assumption, numerical residual, or unproved scalar compatibility enters this flux proof.

### Lemma 2: all four actual noncentral pairs

J has only mode 1. The parity argument makes each source conjugate((Q4)_(-m))-(Q4)_(m+2) equal rho^m times an entire finite-exponential-type function for m=0,1,2,3. The coefficient conversion provides exactly the generic inverse input class, so the parent-audited inverses apply without extra low-mode hypotheses.

The pole statement concerns the total paired B=Y+Q4 amplitudes: the equations force B_-m=conjugate(B_(m+2)), and hence the lower B amplitude acquires rho^(m+2). The quotient then has factor rho^(m+1). This does not require the unforced outgoing lower amplitude z_-m alone to acquire that extra factor. Read in its phase-equation context, the submitted pole argument is valid.

### Proposition 3: precise fourth trace iff

For l>=2 the central outgoing coefficients are necessarily u_l+i v_l. The l=1 equation is compatible by COMP4, fixes the real part to -a² A_a f_(a,1), and permits an arbitrary imaginary part; zero is an allowed choice. Parent-audited determinant estimates combined with factorial f give factorial u_l h_l(a) and geometric v_l bounds.

Since u_l and v_l are real, there is no coefficient cancellation. A smooth outgoing central trace is equivalent to rapid v_l h_l(a), exactly the displayed QTAIL4 weighted sums. Projection of any smooth outgoing fourth field onto azimuthal mode 1 and then R_l preserves the smooth coefficient requirements and produces this same system. Additional azimuthal sectors cannot change its central equations, so necessity holds even without a forced-support restriction on the candidate s4.

Conversely, QTAIL4 gives a smooth outgoing central series down to a. Adding the four established noncentral paired solutions gives every forced phase equation. Their standard spherical factors and pair cancellation, together with the central smooth order-one amplitude, give the real smooth quotient and fourth height through (HEIGHT4). This proves exactly a smooth exterior trace-jet criterion. It does not prove inward continuation of its possibly merely rapid scalar fourth trace.

## Findings and reproduction

Critical errors found in this assigned scope: none.  
Gaps found in this assigned scope: none.

No numerical computation or executable artifact was needed. Reproduce the algebra by multiplying the displayed finite azimuthal expressions and differentiating the composition four times in the eps^n/n! convention; reproduce the analytic implications from (G8), the derivative recurrence, monomial estimates, and the explicit antiderivative/Rodrigues argument. The exact inverse computations and current actual-input constructions must be adjudicated from PROOF.md and their actual source/logs by the root; this report does not reproduce or certify them.

No external paper theorem is imported in either assigned file. The DLMF links are identified as normalization background; the radial formulas actually used are supplied locally. No external theorem acceptance is used here.

Terminal verdict: CHECKPOINT. This names the retained mathematical route status, not a detected local proof failure. The selected route's first open mathematical arrow is the actual fixed I3 source satisfying QTAIL4. QTAIL4 is explicitly left open and is not counted as a gap in a proof whose claim is its exact equivalence. Higher compatibility, inward extension where needed, nonlinear integration, and the coefficient-one physical endpoint remain beyond the proved scope. No global verification verdict or canonical state was written by this bounded auditor.

