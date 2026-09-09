# Independent audit of submitted Section 1

Run: `20260909T141218Z_7489759620f7`.

RH_MODE: `AUDIT_RH`.

Allowed history: the supplied current statement/proof and consulted primary sources. No prior PASS is a premise. This is a scoped audit submitted to the root adjudicator, not an independent terminal verdict on the entire packet.

## Statement and hypotheses audited

Fix k>0, d in S^2, an arbitrary center c, and radius a=1/k. The incident field is exactly p(x)=exp(ik x dot d), with coefficient one. The continued scattered field is the infinite spherical-Hankel series specified in the submission on R^3 minus {c}; it is not a cutoff modification in a transition annulus.

The audited conclusions are local convergence and analytic Helmholtz continuation on that punctured space, outgoing radiation with the correct translated far field, exact cancellation on r=a, and the uniform full-series estimate |s|<19/20 for kr>=2. The latter confines every punctured zero of U=p+s to the open ball B_(2/k)(c).

## Dependencies

The exact special-function identities and their source comparisons are recorded in `REFERENCE_AUDIT.json`. The use of Legendre polynomials includes |P_l(t)|<=1 for t in [-1,1] and a polynomial derivative bound, for example sup |P_l'|<=l(l+1)/2. Constant-coefficient interior elliptic and analytic regularity, and outgoing exterior Dirichlet uniqueness for a smooth ball, are standard PDE inputs whose exact hypotheses hold here; the root is auditing their references separately.

## Sequential deductions

1. **Alternating j_l(1) series.** The ratio of successive positive term magnitudes is 1/[2(m+1)(2l+2m+3)]<1. The alternating sum lies strictly between a_0-a_1>0 and a_0=1/(2l+1)!!. This includes l=0.

2. **Positive squared modulus.** At a positive real argument, j_l and y_l are real, so the DLMF sum of their squares is |h_l^(1)|^2. Its last coefficient is ((2l)!)^2/[2^(2l)(l!)^2]=D_l^2. Therefore |h_l(1)|>=D_l>0. No coefficient denominator vanishes. All coefficients in the finite squared-modulus sum are positive, so differentiation proves strict radial decrease on x>0.

3. **Coefficient estimate.** Combining the strict j_l bound with |h_l(1)|>=D_l gives |b_l|<(2l+1)/[(2l+1)!!D_l]=D_l^-2. D_0=1 is consistent with the formulas.

4. **Finite Hankel estimate.** The finite outgoing formula has the exact phase in the submission, because i^(-l-1)=(-i)^(l+1). The m=l polynomial term has absolute size D_l x^-l. The ratio of the m=l-j term to that term is (2x)^j/j! times the product of (l-q)/(2l-q), q=0,...,j-1. Each factor is at most 1/2, so the ratio is at most x^j/j!. The sum is at most exp(x), proving |h_l(x)|<=exp(x)D_l x^(-l-1). The l=0 case uses the empty product and is valid.

5. **Local uniform convergence.** On r_0<=r<=r_1, with r_0>0, the submitted majorant exp(kr_1)/[D_l(kr_0)^(l+1)] is correct. Its successive ratio is 1/[(2l+1)kr_0], which tends to zero. The fact that t is in [-1,1] follows from the unit-length hypothesis on d. Each mode solves Helmholtz by the radial and Legendre equations. Its angular factor is smooth on the whole sphere, so no polar-coordinate singularity is introduced.

6. **Distributional equation and analyticity.** Locally uniform convergence permits passage to the distributional Helmholtz equation. Interior regularity and analytic regularity apply because the coefficients are constant and the open domain excludes c. One can also verify analytic regularity by observing that exp(k tau)U(x) is distributionally harmonic in four variables. Interior estimates for differences of finite partial sums imply convergence of derivatives on smaller compact subsets. None of this makes or requires a removability assertion at c.

7. **Radiation of the entire series.** Put A_lm=(l+m)!/[2^m m!(l-m)!] and M_l=exp(kR)D_l/(kR)^l for a fixed R>0. For r>=R,

   sum_(m=0)^l A_lm(kr)^(-m) <= M_l,

   |(partial_r-ik)h_l(kr)| <= (l+1)M_l/(k r^2).

   For every fixed q>=0, sum_l (l+1)^q |b_l|M_l is finite: its majorant is exp(kR) sum_l (l+1)^q/[D_l(kR)^l], which converges by the ratio test. Thus s=O(r^-1) and (partial_r-ik)s=O(r^-2), uniformly in angle. Angular first derivatives add only polynomial degree factors and remain summable.

8. **Far-field expansion and change of center.** The polynomial terms with m>=1 gain an additional factor R/r in the preceding majorant. Therefore

   s(c+r eta)=exp(ikr) A_c(eta)/r + O(r^-2),

   A_c(eta)=exp(ik c dot d)/k times sum_l b_l(-i)^(l+1)P_l(d dot eta).

   The amplitude A_c is continuously differentiable by the angular bounds. If rho=|x| and omega=x/rho, then r=rho-omega dot c+O(rho^-1) and eta=omega+O(rho^-1). Hence the origin-centered amplitude is A(omega)=exp(-ik omega dot c)A_c(omega), preserving the incident translation factor exactly. For the Sommerfeld derivative, omega dot eta=1+O(rho^-2), while the component of omega tangent to the eta-sphere is O(rho^-1); the radial and angular bounds above give (partial_rho-ik)s=O(rho^-2).

9. **Boundary cancellation.** Rayleigh's expansion gives p(c+r eta)=exp(ik c dot d) sum_l (2l+1)i^l j_l(kr)P_l(d dot eta). At kr=1 the scattered and incident coefficients cancel exactly. The relevant series converge absolutely and uniformly there. The result is the outgoing ball Dirichlet solution, identified with the physical solution by exterior Dirichlet uniqueness. Since s=-p on the sphere, s is nonzero. Since U=p+O(|x|^-1), U cannot be identically zero.

10. **Low mode l=0.** Here |b_0 h_0(x)|<=sin(1)/2. The alternating sine series gives sin(1)<101/120<17/20, hence the contribution is less than 17/40.

11. **Low mode l=1.** The exact squared moduli are 2 at x=1 and 5/16 at x=2. From j_1(1)<1/3, the contribution is less than sqrt(5)/(4sqrt(2))<2/5. Squaring the last inequality reduces it to 125<128, equivalently the submitted 5/2<64/25.

12. **Low mode l=2.** The exact squared moduli are 13 at x=1 and 37/64 at x=2. From j_2(1)<1/15, the contribution is less than sqrt(37)/(24sqrt(13))<3/40. Squaring reduces the comparison to 59200<67392, exactly the integer comparison in the proof.

13. **Complete tail.** For l>=3, the coefficient and finite-Hankel estimates give the comparison tail (exp(2)/2) sum_l 2^-l/D_l. Since D_3=15, its first series term is 1/120. Successive terms have ratio 1/[2(2l+1)]<=1/14, so the complete sum is at most 7/780. Using exp(2)<9 gives a tail strictly below 21/520<1/20. No finite truncation stands in for the tail.

14. **All-radius amplitude and zero confinement.** Positive-modulus radial monotonicity transfers every mode estimate at x=2 to every x>=2. Taking |P_l|<=1 and the unit-modulus translation factor gives the strict sum 17/40+2/5+3/40+1/20=19/20. Thus |s|<19/20 for the complete region kr>=2. Since |p|=1, U has no zero there, including on kr=2. Its punctured zero set is contained in the open ball B_(2/k)(c).

## Findings and scope

Critical errors: none detected in Section 1.

Gaps: none detected in Section 1.

First unsupported or false line in this audited section: none identified. Standard PDE reference checks are separately owned by the root and are not silently declared complete here.

This scoped audit does not adjudicate the zero-wall classification, physical-competitor uniqueness, or the cutoff-source history. It does not assert that every zero inside the containing ball lies on the original sphere. It makes no claim of numerical certification, a Lean proof, general inverse-obstacle uniqueness, or resolution of the general compact-source CLOSED question.

## Reproducibility

Read the supplied Section 1 in order, compare the exact equations at the DLMF URLs in `REFERENCE_AUDIT.json`, and follow the algebraic and convergent-series checks above. The retrieved arXiv query texts and match/nonmatch identifiers are recorded there as reconstructed metadata, not raw logs. No numerical computation is needed for the inequalities: the decisive comparisons reduce to the displayed integer arithmetic and geometric-series bounds. No install, runtime replacement, Git mutation, frozen-source edit, control-state edit, external paid API, or formal-prover execution was performed by this worker.
