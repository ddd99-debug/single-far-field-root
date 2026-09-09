# Independent audit of the canonical seed and prefix dependencies

Run: `20260909T020023Z_09f6ad23641d`.

Role: subordinate independent dependency auditor. `RH_MODE=AUDIT_RH`.
History visibility: the submitted statement and proof packet only. No earlier verdict, collaborator conclusion, repository control state, or omitted historical argument was used as a premise. The inherited mathematical model policy is gpt-6-astra / ultra.

## Scope and finding

This audit checks the submitted carrying arguments needed to establish the actual seed through degree three and the single deterministic continuation for every later degree. It does not adjudicate the main spectral-frame construction, which the root verifier audits separately. It also does not import the Borel theorem or the unrelated reflected-sector/full-field claims in the appended historical sources.

No critical error or mathematical gap was found in this dependency scope. In particular the actual TOTAL fields U2 and U3 have zero regular degree-one coefficients; that assertion is not made about v2 and v3. The full cubic graph coefficient is retained. The all-order sequence follows from one prefix operation whose formulas contain no final truncation parameter.

## 1. Finite-order companion, in textual order

1. **Seed and conclusion.** The incident polynomial and total polynomial match: U0 + epsilon U1 has incident (1-epsilon)U0 + epsilon p, because U1=Wp-U0. The outgoing part starts at degree one. The fixed U2 and U3 are the radial total solutions of their supplied constructions. The theorem is for each fixed N; none of its constants is stated uniformly in N.

2. **Angular algebra.** For fixed finite azimuthal support, multiplication produces the integer nonnegative power (1-t^2)^((|m|+|n|-|m+n|)/2). It preserves smooth polar behavior and finite exponential type after an enlargement of constants. A Taylor polynomial of the amplitude through degree l-|m|-1, multiplied by the corresponding coordinate monomial, has spherical degree at most l-1. Orthogonality therefore gives the claimed factorial coefficient bound. In the reverse direction the fixed-order associated-Legendre normalization costs only powers of l; the finite polynomial coefficient bound and factorial sum give an entire amplitude of finite exponential type. Fixed shifts and polynomial factors in l can be absorbed into larger geometric constants.

3. **Radial estimates and all-degree resonance exclusion.** The positive Hankel polynomial has backward ratio 2q/[(2q-1)(l+q)(l-q+1)]. Its proposed upper bound follows from (q-1)(l+2q)>=0. Summing the ratios bounds the square modulus by the exponential with exponent 2r^2/(l+1), hence gives the stated modulus bound after a square root. The regular series has the stated factorial denominator. With alpha geometric and beta bounded by a geometric factor divided by (l!)^2, every fixed derivative converges on every real compact annulus away from zero, and its fixed-radius angular coefficients satisfy A1.

   The reversed finite Hankel normalization is exact: the relative s-th coefficient is (-ir)^s/s! times the product of 2(l-q)/(2l-q). Each factor is in (0,1], and fixed s gives limit one; the exponential majorant proves uniform convergence on a fixed real compact radial interval. Taking the real part gives the normalized y_l limit. The normalized j_l whole series likewise tends to one.

   The phase argument excludes every l>=2: Q_l>Q_1 on the whole positive axis, whereas the degree-one phase advances exactly pi between the consecutive j1 roots. At l=0, b-a=pi+atan(b)-atan(a) lies strictly between pi and 3pi/2. At l=1, the root Wronskian excludes a zero irregular value. There is no unexamined finite set of resonant degrees.

   In the tail, the larger determinant product is at least (b/a)^l/[4a(2l+1)]. The smaller/larger ratio is at most 16(a/b)^(2l+1), eventually below 1/2. Thus the denominator lower bound with 8a(2l+1) is valid. Finitely many nonzero remaining determinants enter only constants.

4. **Interpolation and entire/outgoing split.** The two Cramer formulas have the correct signs. The l=1 choice alpha=0 and beta=F_a/y1(a) matches both traces precisely under P1 F_b=tau P1 F_a. A1 data together with the determinant estimate give geometric alpha and A2 beta. The solid-harmonic formula makes the regular series normally convergent on every complex ball, including the origin. The identity (alpha+i beta)j-i beta(j+i y)=alpha j+beta y is exact. The outgoing sum is identified by its full trace with the spherical outgoing Dirichlet solution; no nonuniform large-radius interchange is required.

5. **Order-n load and moving flux.** The finite Taylor coefficient formula enumerates every term: j<n precludes an s=0 contribution at degree n. The products preserve the angular class. Each finite field solves Helmholtz on an actual inward and outward collar, so the moving-shell divergence theorem is applicable. The first trace term is epsilon^n L_R,n. The outward-from-the-ball current flux is therefore -epsilon^n R^2 kappa_R Im integral(bar(Psi)L_R,n); normal, area and derivative corrections of order epsilon contribute only at n+1. This sign and the opposite inner shell orientation give the displayed two-radius flux relation.

   At the roots tau=a^2 kappa_a/(b^2 kappa_b). Thus delta_plus is real. The exact projections P1(Psi bar(Psi)^2)=4 bar(Psi)/5 and P1(Psi theta_z bar(Psi))=2 theta_z/5, together with the two zero azimuthal projections, justify the 5/4 and 5/2 corrections. All six complex-coordinate real components of the degree-one compatibility are addressed: five are supplied by the real graph span and the remaining condition by flux. The correction is polynomial on the entire sphere and contains no division by Psi. Adding the new coefficients affects degree n only through U_n(R)+kappa_R Psi rho_R,n, leaving the earlier prefix unchanged.

6. **Actual finite remainder.** For a fixed N the polynomial graphs stay in disjoint fixed collars and are positive and nested on a sufficiently small interval. Their residuals are O(epsilon^(N+1)) in every fixed C^m by finite Taylor expansion. The outgoing DtN multipliers have nonpositive real part and strictly positive imaginary part. A coercive mass shift, compactness of the removed mass map, and outer Cauchy uniqueness prove invertibility of the fixed truncated exterior problem even at these interior ball eigenfrequencies. A small pulled-back perturbation remains uniformly invertible. A supported trace lifting supplies the inhomogeneous Dirichlet bound. Subtracting the common polynomial leaves a genuinely outgoing error with precisely the negative residual datum. Its fixed-sphere trace and its full far field have the asserted order. Smooth parameter dependence and interior elliptic estimates identify the same coefficients as the actual finite Eulerian coefficients.

7. **Endpoint polynomial.** The incident perturbation is epsilon^(N+1) times one fixed entire field for this N, so linearity and the uniform direct bound retain the order of the far-field contrast. Substitution at epsilon=1 yields p. This gives neither graph admissibility nor equal far fields at that parameter, nor a common endpoint-preserving infinite path.

## 2. Direct third-order construction

The root ODE gives j1''(R)=-2 kappa_R/R and j1'''(R)=(8/R^2-1)kappa_R. The third trace contains exactly T + f Z' + g W' + (f^2/2)W'' + f g U0'' + (f^3/6)U0''' + h U0'. Consequently eta=h-2fg/R+c_R f^3 and the actual graph coefficient h=eta+2fg/R-c_R f^3 have the stated signs and factors. W=Wp-U0 is used here throughout.

The quadratic finite field has an actual collar extension by its A2 coefficients. Its first nonzero trace is cubic, so all omitted geometric corrections enter at degree four. The real extra multiple of Psi makes no contribution to the imaginary current. The full degree-one load permits m=0; its two real components are corrected by the theta_z terms, while flux supplies reality of delta_plus. The target traces satisfy all degree-one conditions.

The union of third-load azimuthal orders is {-2,-1,0,1,2,3,4}; this includes the m=1 part of W introduced by -U0. Its products retain A1. The radial construction and its entire/outgoing split are the same justified interpolation mechanism. Setting its total alpha_1m=0 does not set the incident degree-one coefficient alpha_1m+i beta_1m to zero.

The fixed-domain outgoing-DtN argument supplies the required finite fourth parameter derivative. The genuine first, second and third coefficients have the prescribed incident parts and the full trace equations, so exterior outgoing uniqueness identifies them with W, Z and T respectively. The full cubic h_b is generally nonzero even though eta_b=0; both full cubic graph functions are fixed in the later seed.

## 3. Quadratic construction and polynomial incident paths

The displayed m=-1,1,3 product formulas follow directly from f=-(Psi K+bar(Psi)K#)/kappa and Wp'=A+Psi^2 L. The M33 all-tail row estimate strengthens its bounded solution to A1, which persists through Y=S-S_shift, B Y and the incident addition defining X. Fixed radial transfer derivatives cost only geometric and polynomial factors, giving the required A1 bound for the full quadratic load.

Current conservation for Wp with its actual whole traces gives reality of delta_plus. The real polynomial correction and the 4/5 projection solve both nonzero degree-one sectors; m=0 is absent for this quadratic load. The radial total Z is constructed with zero regular l=1 coefficients and has the required two traces.

For the interpolating incidence U1=Wp-U0, the whole second trace is Z+f U1'+kappa Psi(g-f^2/R)=0. Substitution of g=h^(2)+f+f^2/R reduces it exactly to the equation used to construct Z. No incident/total coefficient confusion or missing interpolation term remains.

The supplied curved-right-hand-side supplement correctly handles the endpoint-preserving cubic incidence. Its degree-three incident remainder is -epsilon^3 v2 and is generally nonzero. Across the artificial sphere the remainder is glued as epsilon^3 v3 plus the outgoing Poisson extension of its residual trace. Both Cauchy traces match, and interior regularity gives the strong third-order remainder. Subtracting the incident remainder in the scattered trace gives the same O(epsilon^3) far-field conclusion. The purely quadratic path is the v3=0 special case. The unrelated paired-block sufficiency claim in the older physical source is not needed for this reasoning.

## 4. First-order infinite construction and certificate

The Legendre identity defines the complete triangular B, and the two real-phase trace requirements yield [B diag(tau)-diag(bar(tau)) B]Y=d(b)-diag(bar(tau))d(a) with the displayed signs. Direct subtraction of consecutive same-parity residuals gives exactly e_j H S-(R_(j-2)-R_j). The missing low S entries have coefficients d0=d1=0; rows zero and one are recovered from the vanishing tail residual rather than discarded.

For j>=128, the modulus ratio bound is below 3/4. Also |tau_(j-2)|>4q^(j-1)/5, hence |e_j|>q^(j-1)/5. The real-axis j and h bounds give |delta_l|<=8q^(l+1)H_l*. Division gives |delta_j/e_j|<15H_j* and |delta_(j-2)/e_j|<40H_(j-2)*. With d_j<=j/4, their full row sum is bounded by 15(1+j/2)H_j*+20(j-2)H_(j-2)*<=30jH_(j-2)*. The stated H-ratio proves the monotone bound for every j>=130. The two omitted finite-to-tail entries satisfy the same bound. These are all-tail deductions, not sampled inequalities.

The finite block inverse bound below 1000 and the exact tail inequality imply ||H0^-1(H-H0)||<10^-197. Thus the actual infinite operator is invertible on ell-infinity by a convergent Neumann series, with norm below 2000. The forcing bound and tail row equation give A1, hence all angular and radial convergence, and L_j tends to zero. The original full boundary system follows.

The polar reconstruction is an identity on the whole sphere: Wp=(1-t^2)K#+Psi^2 K=2Psi Re(Psi K). It yields the real analytic real speed without division by a vanishing base normal derivative, and speed zero at the poles.

### Fresh finite replay

The supplied Python certificate was extracted without altering its code and executed with:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260909T020023Z_09f6ad23641d/seed_certify_complex_dipole.py' --output 'results/20260909T020023Z_09f6ad23641d/seed_certificate_replay.json'
```

The fresh execution completed with status PASS at 768-bit Arb/Acb precision. Both 64-row inverse enclosure lists, the rational root brackets, and all remaining parsed JSON fields match the supplied certificate exactly. The source, fresh JSON, raw process log and parsed comparison are preserved in this run directory. This reproduces the finite matrix and root checks only. The infinite inverse is justified separately by the analytic inequalities above.

- Executed source SHA-256: `43b9a184bff93eaf9b9305b1c1b50efc4f88727cb90b9b930415dd3c27532e00`.
- Fresh replay JSON SHA-256: `ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436`.
- Files: `seed_certify_complex_dipole.py`, `seed_certificate_replay.json`, `seed_certificate_replay.log`, `seed_replay_comparison.json`.

## 5. Deterministic all-order prefix in the M55 carrying source

Sections 1--3 restate the already verified finite n operation without any final-order N. Natural-number recursion therefore fixes a single infinite prefix-consistent sequence. At each stage all products and field derivatives exist by the previously established A1/A2 invariants, the real compatibility is supplied by actual moving-shell flux, and radial interpolation uses only proved nonzero denominators. The same operation sets every later outer graph coefficient to zero, every later inner coefficient to the real Q span, and every later total regular l=1 coefficient to zero.

The actual first, quadratic and full direct cubic choices are fixed before applying the n>=4 operation. The endpoint-preserving finite polynomials are correctly excluded from the definition of the infinite jet. The statement that every s_n exists on r>a/2 follows because each is actually defined on all r>0; no intersection of decreasing order-dependent collars is used.

The later Borel realization theorem, its pointwise Herglotz approximation and its smooth flatness conclusions are not used to prove any of these structural jet facts. Their complete omitted Borel theorem is therefore outside this audit's mathematical dependency boundary. Similarly, only the actual normalized Bessel limits from the appended symbol source are relevant here; they are also proved independently by the finite-Hankel dominated-convergence argument in the supplied finite-order companion.

## Issue lists for root aggregation

```json
{
  "scope": "required canonical seed and deterministic infinite-prefix dependencies",
  "critical_errors": [],
  "gaps": [],
  "certificate_replay": "PASS; parsed output exactly matches supplied certificate",
  "limits": "Does not adjudicate the main spectral-frame argument or unused Borel/reflected-sector carrying claims. No global original fixed-plane result is inferred."
}
```
