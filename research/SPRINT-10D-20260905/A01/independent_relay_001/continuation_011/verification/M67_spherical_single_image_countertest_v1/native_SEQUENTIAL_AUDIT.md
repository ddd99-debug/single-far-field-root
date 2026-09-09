# Sequential verification audit

Run: 20260909T040544Z_23dff32adc85

RH_MODE = AUDIT_RH. Allowed history: supplied statement/proof, specified primary PDF, primary mathematical references, and this run's independent derivations. Prior verdicts were not used.

## Statement: hypotheses and verification boundary

- k,R>0; y in R^3, Y=|y|>R, y*=R^2 y/Y^2; actual outgoing exterior Dirichlet field for part 1.
- Kelvin test on an annulus avoiding the origin, N>=2, exterior source normalization Delta v=-delta_y and zero spherical boundary data.
- Part 3 uses actual harmonic Green field in R^3 and a continuous kernel smooth in a neighborhood of (Y,Y), with nonzero stated diagonal value; fixed r>Y sufficiently close to Y.
- Exact version bound by SHA256; full interior distribution equation, no extra origin/ray sources; no broader inverse-problem claim.

k>0 and Y>R ensure phase variation and nonzero Volterra diagonal; radiation is deliberately supplied by an admissible example, not imported into source lemma hypotheses; N=2 and N=3 normalizations checked separately.

Critical errors: 0. Gaps: 0.

## Section 1. Source scope and exact claim

**Document identity.** Local exact PDF SHA256 verified. Title/authors/date match. Printed pp.4-6 extracted, rendered to PNG, and visually read completely; ball application printed pp.7-8 read in text.

**Lemma 2.1 hypotheses.** Printed exterior domain is R^N minus closed B_R; y is strictly exterior. Equation 2.1 supplies source -delta_y and zero spherical Dirichlet data, with no radiation assumption in lemma.

**Lemma 2.1 conclusion.** Printed analytic extension excludes only y*. Equation 2.2 expressly places (Delta+k^2)u=(R/|y*|)^(N+2)delta_y* in B_R. Since this contains a Dirac at an interior point, the distribution interpretation across that point is intrinsic; no added origin/ray source is stated.

**Full remarks.** Remark 2.1(i) discusses other extension formulas/boundary conditions without weakening the finite-y conclusion. Remark 2.1(ii) excludes the center only for the |y| to infinity plane-wave discussion.

**Later use.** Printed p.7 uses continuation on all R^N with only the image point removed. No alternate finite-y source scope repairs the literal lemma.

Critical errors: 0. Gaps: 0.

## Section 2. Equations (2.1)-(2.4): actual field and infinite series

**Fundamental solution normalization.** Phi_k=1/(4pi rho)+ik/(4pi)+O(rho); radial Helmholtz equation holds off source and small-sphere flux tends to -1, so (Delta+k^2)Phi_k=-delta. The k^2 volume contribution tends to zero.

**Nonzero denominators.** For z=kR>0, j_l and y_l are real. h_l=j_l+i y_l can vanish only if both vanish, contradicting Wronskian z^-2. Finite low-degree terms therefore cause no exception.

**Large degree and geometric ratio.** Half-integer normalizations yield the displayed double-factorial forms. Substitution gives scalar l-th summand asymptotic -R/(4pi Y r) [R^2/(Y r)]^l; this directly checks all k powers, factorial cancellation and threshold R^2/Y.

**Uniform derivatives.** On a compact positive radial interval, spherical Bessel power series give uniform large-degree bounds. Recurrences f_l'=l f_l/z-f_(l+1) show a fixed derivative order adds only polynomial degree factors. Legendre derivatives add polynomial factors as well, uniformly in t in [-1,1]. Thus (2.4) provides a summable polynomial times q^l with q<1.

**PDE and analyticity.** Uniform convergence through second derivatives permits termwise Helmholtz equation. All higher derivatives converge; constant-coefficient elliptic analytic regularity applies. Since R^2/Y<R<Y, s is regular on a collar of the sphere and near y.

Critical errors: 0. Gaps: 0.

## Section 2. Equation (2.5), boundary cancellation and radiation

**Addition formula.** Set DLMF u=kY, v=kr, alpha=angle(x/r,y/Y), w=k|x-y|. The convergence condition is r<Y. Combining cos(w)/w=-sum j_l(v)y_l(u) and i sin(w)/w=i sum j_l(v)j_l(u) gives i sum j_l(v)h_l^(1)(u), hence prefactor ik/(4pi).

**Spherical zero trace and source.** At r=R the scattered series is exactly the negative incident expansion, with uniform convergence since R/Y<1. Its scattered summand is smooth at y and all exterior points, so u has exactly the prescribed exterior source.

**Finite sums and fixed boundary traces.** Every finite h_l partial sum is outgoing. On any L>R its Cauchy traces converge in every C^m norm by the geometric estimate.

**Exterior layer representation.** Green's identity for each finite outgoing sum gives representation using its value and normal derivative on S_L and Phi_k. Its outer-sphere term vanishes by finite-sum outgoing asymptotics; no interior eigenvalue restriction enters.

**Trace limit and radiation.** For x on any compact set outside S_L, layer kernels and derivatives are bounded on the integration surface, so the trace limit equals the series. The limit is a compact-surface layer field; explicit Phi_k and its source-normal derivative give O(r^-1) field and O(r^-2) Sommerfeld defect uniformly in direction. Add Phi_k(x-y), outgoing for large r, to get the asserted actual field.

**Role of exterior uniqueness.** The submitted proof does not depend on an external existence/uniqueness theorem; the optional physical interpretation is not a carrying premise.

Critical errors: 0. Gaps: 0.

## Section 3. Equations (3.1)-(3.4): distributional patching and uniqueness

**Exact supposition.** The hypothesized interior object is a distribution on all B_R with sole source C delta_y*. This is stronger than an arbitrary punctured-domain analytic function, precisely as printed Eq.2.2 requires.

**Interface.** Analytic continuation of the constructed collar fixes both Dirichlet and normal traces. Patching on the sphere introduces neither a surface delta nor its normal derivative, giving -delta_y+C delta_y* globally.

**Subtraction signs.** (Delta+k^2)(Phi_y-C Phi_y*)=-delta_y+C delta_y*. Consequently w is globally distributionally homogeneous.

**Regularity at alleged singular points.** Elliptic regularity applies to all distributions satisfying the homogeneous constant-coefficient equation, including across y*, y and 0. No growth or removability assumption is inferred from radiation.

**Outgoing character of w.** Outside a large ball w is the actual outgoing u minus two outgoing point fields, so it inherits uniform O(r^-2) Sommerfeld defect.

**Radial projections.** Each spherical harmonic coefficient solves a_lm''+2a_lm'/r+(k^2-l(l+1)/r^2)a_lm=0. Smoothness at zero excludes y_l, leaving A_lm j_l(kr).

**Eliminate incoming component.** Fixed-degree asymptotics and the derivative recurrence give (partial_r-ik)(A j_l(kr))=A exp[-i(kr-l*pi/2)]/r+O(r^-2). Projecting the uniform Sommerfeld estimate therefore forces each A=0. Completeness of spherical harmonics gives w=0.

Critical errors: 0. Gaps: 0.

## Section 3. Equations (3.5)-(3.6): every-constant contradiction and scope

**Distance identity.** For |x|=R, |x-lambda^2 y|^2=lambda^2|x-y|^2 follows from lambda Y=R. Both distances are positive.

**Boundary algebra.** Phi_y-C Phi_y*=0 gives C=lambda exp[ik(1-lambda)d]. Signs and factor lambda are correct.

**Contradiction for any C.** Distance d covers the full interval [Y-R,Y+R]. Its right-hand side has derivative ik(1-lambda)lambda exp[ik(1-lambda)d], nowhere zero because k>0, 0<lambda<1. Arbitrary phases at the endpoints cannot remove variation on the interval.

**Printed coefficient and concrete instance.** |y*|/R=lambda, hence printed coefficient in N=3 is lambda^-5. For R=k=1, Y=2 it is 32, but boundary cancellation would require modulus 1/2. Changing to 1/2 leaves phase variation.

**Admissibility and limitations.** A radiating member of a lemma's larger non-radiation-restricted solution class is a valid counterexample. The argument is limited to whole-ball single-Dirac continuations and does not classify arbitrary isolated singularities, excluded-center solutions or branch sets.

Critical errors: 0. Gaps: 0.

## Section 4. Equations (4.1)-(4.4): Kelvin distribution normalization

**Differential covariance.** For p=(R/|x|)^(N-2), Delta p=0 away from zero, including N=2 with p=1. Differentiating p(v composed with I) cancels first-order cross terms and leaves (R/|x|)^(N+2)(Delta v) composed with I. The submitted negative extension adds the leading minus sign.

**Distribution extension of covariance.** On annuli excluding 0, inversion is a smooth diffeomorphism. Smooth multiplication, differential operators and pullback are continuous on distributions; approximation by smooth distributions extends the identity, including at y*.

**Jacobian.** DI(y*)=(R^2/r*^2)(Id-2nn^T); the second factor has eigenvalues -1,1,...,1. Hence absolute determinant (R/r*)^(2N). Dirac pullback evaluates a test function at y* with inverse determinant, yielding (r*/R)^(2N)delta_y*.

**Coefficient and sign.** The two minus signs cancel. Multiplying the differential weight by the inverse Jacobian gives (r*/R)^(2N-(N+2))=(r*/R)^(N-2). This is 1 for N=2 and lambda=R/Y for N=3, differing from the printed coefficient for all N>=2 and Y>R.

**Boundary assumption.** Zero Dirichlet data is not needed for the local Jacobian calculation, but is needed for the negative Kelvin transform to match both Cauchy traces at the sphere. Its absence from the coefficient algebra is harmless, not an unused necessary premise.

**Explicit harmonic check.** v=Phi_0(x-y)-lambda Phi_0(x-y*) has only -delta_y outside, zero spherical trace, and decay at infinity. Inversion identities |I(x)-y|=(Y/|x|)|x-y*| and |I(x)-y*|=(r*/|x|)|x-y| show its negative Kelvin transform equals the same formula inside. The interior source is +lambda delta_y*.

Critical errors: 0. Gaps: 0.

## Section 5. Equations (5.1)-(5.4): fixed-radius logarithmic asymptotic

**Diagonal and radius.** For N=3, source Eq.2.14 becomes exactly -k^2(Y^2-R^2)/(4Y), nonzero under the hypotheses. Continuity gives r>Y close enough with K(r,Y) nonzero. Choose r inside the smooth neighborhood of (Y,Y), then eta small enough that the integration subinterval remains inside it and inside (R,r).

**Regular contributions.** The image-source distance on R<=s<=r is bounded below by R-r*>0. At fixed r>Y, v(r,tau) remains bounded. Away from |s-Y|<eta the source denominator is at least eta, so continuity on the compact interval bounds all nonsingular contributions.

**Exact singular distance.** |s theta-y|^2=(s-Y)^2+2sY(1-cos tau), where tau is the angle in radians. The 3D source coefficient is 1/(4pi).

**Kernel replacement.** Local smoothness gives |K(r,s)-K(r,Y)|<=C|s-Y|. The denominator is at least |s-Y|, making the error integrable with a uniform constant. Mere continuity alone would not suffice for this O(1) step, but the submitted smoothness supplies it.

**Completed square.** With t=s-Y and h=2sin(tau/2), the denominator squared equals (t+Yh^2/2)^2+Y^2h^2(1-h^2/4). This is positive for small positive tau.

**Integral expansion.** The two endpoints after the shift tend to opposite nonzero values +/-eta. The asinh endpoint difference is 2log(1/epsilon)+O(1), with epsilon=Yh sqrt(1-h^2/4) asymptotic to Y tau. Thus it equals 2log(1/tau)+O(1); Y enters only the bounded term.

**Final coefficient.** Multiplication by K(r,Y)/(4pi) yields K(r,Y)/(2pi)log(1/tau)+O(1). Since the coefficient is nonzero, the expression cannot be regular on that ray point.

Critical errors: 0. Gaps: 0.

## Section 5. Inverse Volterra singularity-transfer implication

**Conditional premise.** The submitted argument does not assert the inverse equals the explicit decaying harmonic Green globally. It supposes an inverse extends across the removed ray as a harmonic distribution with only source -delta_y.

**Local form under that premise.** Subtracting Phi_0(x-y) gives a homogeneous harmonic distribution near y, hence a smooth harmonic remainder by elliptic regularity; the assumed extension is also smooth on compact ray portions away from y.

**Apply local logarithm.** The same local source term therefore produces the nonzero logarithm in Tv. Smooth remainder contributions cannot cancel it. An actual Helmholtz Green field is smooth at a chosen fixed r>Y, contradicting Tv=u there.

**Scope.** This refutes the asserted preservation/removal of the ray in the source proof. It neither identifies the actual continuation's complete singular set nor rules out a Volterra inverse on the slit domain.

Critical errors: 0. Gaps: 0.

## Section 6. Excluded-center limit and scope

**Annular union.** For r2>Y the reflected inner radius is R^2/r2>0. Taking the union over arbitrarily large r2 gives exactly 0<|x|<R, omitting y*; zero belongs to none of the annuli.

**Missing source argument.** Annular continuation alone supplies no value or removability at zero. If an extra distributional source existed there it would violate the whole-ball source equation; if the whole-ball homogeneous equation holds there, elliptic regularity removes any singularity.

**Finite-y source comparison.** The source's finite-y lemma and later p.7 use have no additional center exclusion. Remark 2.1(ii) concerns a different limiting setup, so it cannot supply a hidden qualification.

**No overclaim.** The submitted conclusions remain about the combined whole-ball single-Dirac assertion. No inference about minimal actual singularities or weaker punctured-domain claims is made.

Critical errors: 0. Gaps: 0.

## Section 7. Outcome and research boundary

**Dependency rejection.** The exact printed lemma including its source equation fails for an admissible actual field and cannot serve as a generally valid imported dependency in that formulation.

**No global promotion.** The proof explicitly disclaims any fixed-plane obstacle counterpair, full paper result, later-version assessment, or general characterization of weaker spherical reflection. Those disclaimers match the actual derivations.

**First unsupported implication.** None identified in the submitted bounded proof. Source failures being demonstrated are distinct from defects in this proof.

Critical errors: 0. Gaps: 0.

## Reference checks

### Section 1; Sections 3 and 6: Hu--Liu Lemma 2.1 and all Remark 2.1

B_R is the ball centered at 0; exterior is the complement of its closure; source is strictly exterior; no radiation hypothesis is in Lemma 2.1. The conclusion has two parts: analytic continuation except y* and a distribution equation expressly on B_R. Read entire original proofs and both subparts of Remark 2.1, not just the lemma statement.

Exact local PDF hash matches supplied manifest; printed p.4 Eq.2.2 agrees with the submitted target and contains no additional origin/ray source. Remark 2.1(ii) center exception is limited to the plane-wave limit. Source target is correctly represented; it is being tested, not accepted as a true premise.

- [Primary source](https://www.wias-berlin.de/preprint/1952/wias_preprints_1952.pdf)

### Section 4: Hu--Liu Lemma 2.2 and Equation 2.6

Original Lemma 2.2 is on an annulus, not the whole punctured ball. Its definition Eq.2.5 is the negative Kelvin transform with exponent N-2. Eq.2.6 then replaces the pulled-back Dirac by a Dirac at y* while retaining only the differential multiplier.

Definition, domains and signs match. The submitted correction includes the missing inverse determinant; the citation is accurate although the target source equality is false.

- [Primary source](https://www.wias-berlin.de/preprint/1952/wias_preprints_1952.pdf)

### Section 5; original proof Equations 2.7-2.14 and following paragraphs

Entire printed p.5 and p.6 read and visually checked. For N=3 the weight s^(N-3) is exactly 1, so the submitted transform has the same kernel normalization and measure. At fixed r>Y close to Y, K(r,Y) is near the nonzero diagonal value.

Recomputed original integrations by parts and diagonal ODE. Eq.2.9 differentiates w, Eq.2.10 uses harmonicity on the slit domain, and Eq.2.11 integrates by parts correctly there. Boundary coefficients combine to 2r^(N-1)(K_r+K_s)+(2N-4)r^(N-2)K+k^2r^2, giving Eq.2.13; multiplying the ODE by r^(N-2) integrates to Eq.2.14. These valid slit-domain calculations do not justify reintroducing the ray. The following preservation assertion is exactly the unsupported transfer tested by the submitted logarithm. The submission assumes the relevant local kernel smoothness; it does not need to import or validate the source's separate Goursat existence theorem.

- [Primary source](https://www.wias-berlin.de/preprint/1952/wias_preprints_1952.pdf)

### Sections 2-3: DLMF definitions, asymptotics, addition formulas and fixed-degree radiation

Degree l is a nonnegative integer; j,y,h^(1) are spherical functions, not ordinary Bessel functions. Ordinary orders are l+1/2. All radial arguments are positive real, avoiding branch ambiguity. Large-degree and large-radius limits are kept separate. Addition theorem variables satisfy w^2=u^2+v^2-2uv cos(alpha), with u=kY and v=kr; convergence becomes r<Y.

Definitions/Wronskian match. DLMF 10.19 gives leading equivalences; its spherical power-series specialization, explicitly mentioned by the proof, supplies the stronger compact-uniform O(1/l) bounds. Recurrences justify all fixed derivative bounds and the large-radius Sommerfeld derivative without differentiating an uncontrolled remainder. Cosine plus i sine gives the stated ik/(4pi) prefactor. Both root and independent helper checked the primary identities.

- [Primary source](https://dlmf.nist.gov/10.47)
- [Primary source](https://dlmf.nist.gov/10.50.E1)
- [Primary source](https://dlmf.nist.gov/10.19)
- [Primary source](https://dlmf.nist.gov/10.53)
- [Primary source](https://dlmf.nist.gov/10.51.E2)
- [Primary source](https://dlmf.nist.gov/10.60)
- [Primary source](https://dlmf.nist.gov/10.23.E6)
- [Primary source](https://dlmf.nist.gov/10.52)
- [Primary source](https://dlmf.nist.gov/10.49.E2)
- [Primary source](https://dlmf.nist.gov/10.49.E6)
