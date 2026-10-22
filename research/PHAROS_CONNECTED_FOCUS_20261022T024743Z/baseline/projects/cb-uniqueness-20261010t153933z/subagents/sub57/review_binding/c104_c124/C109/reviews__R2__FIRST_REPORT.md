# R2 independent first report — C109/T014 packet01

Terminal verdict: **PROVED**

This is a scoped independent informal mathematical audit of all five conclusions of the declared complex forward theorem, under its stated geometric and ordinary physical bounds. It is not a proof-service response, formal proof, root adjudication, acceptance of a changed packet, or completion of CB/SC. No carrying repair has been substituted for the submitted proof.

**First false or unsupported carrying arrow: none found.** In conclusion 4, “any level c” is read within the real foliation declared in the hypotheses, a <= c <= b. The packet does not establish a result for additional real levels outside that foliation. This contextual domain qualification and the noncarrying historical assertions in Part V are recorded below.

## 1. Role, isolation, and exact byte binding

Role: R2, fresh NONAUTHOR reviewer; no descendants and no context fork. The assignment specifies gpt-6-astra with reasoning effort ultra and backend UNKNOWN. This interface supplies no independent runtime model/effort attestation; I neither changed model/configuration nor claim to have verified hidden runtime metadata. Backend remains UNKNOWN.

The entire authorized packet was read: STATEMENT.md (53 lines), PROOF.md (554 lines), DEPENDENCIES.md (27 lines), priors/C037_A.md (170 lines), and CHECKSUMS.sha256 (4 lines). Initial combined tool output was truncated; separate bounded reads subsequently covered every proof and prior line. Nothing is counted as read solely from the truncated output. No authors directory, lead draft, peer review, verdict/service record, or native memory contents were consulted.

| Source | Bytes | SHA256 |
|---|---:|---|
| STATEMENT.md | 5743 | 6e82c76d6cf65d1e60b00dd935a1349fd6b276e755ca0241c221a9763f318323 |
| PROOF.md | 44936 | f8affe01c2b8f5f60bc57fa7d1e05f8be7f88f07059f4407eb408003e6f8ed60 |
| DEPENDENCIES.md | 3481 | 4233afca00b0a168b820abfb46e509b5922d0005c93f6cccdd51906fc8ecb348 |
| priors/C037_A.md | 23727 | a42d425e9fc44999c5f08afa54e8d3d05a84f33905397581cf89e4d00df249c3 |
| CHECKSUMS.sha256 | 323 | d3b66f850f704b5cbf83fe8cde8ce1f9baf2be4282be6962351f9b86f2f08dc2 |

The statement/proof hashes match the assignment. All four entries of the supplied checksum manifest match the files. The manifest's own hash is independently recorded above. Hashes identify bytes, not mathematical truth.

## 2. The exact mathematical scope audited

The hypotheses fix k > 0, p = 1/4, 0 < Q < 1, a = log Q = -D, sigma > 0, delta > 0, H = sigma + D, b > H + 2 delta, and eta > 0. The meridian is conjugation-real and holomorphic on a neighborhood of the closed annulus with logarithmic bounds -H-eta and b+eta. The actual real levels a <= s <= b must already form a smooth regular outward nested foliation by complete boundaries, with connected material exteriors and the stated pole, chart, metric, coefficient, and nonzero-branch bounds. These hypotheses include real geometry; complex coefficient regularity alone is insufficient.

The fields are the actual outgoing Dirichlet solutions of those obstacles. The inputs F_A and, independently, F_B are ordinary real-domain forward bounds, including their gauge conventions and truncated physical exterior. They are not assumed critical-width inverses. The angular spaces are the full zonal weighted spaces with every l >= 0; the physical sphere solver retains all (l,m). The conclusions audited are exact increasing-width propagation, a compact one-polynomial-order normalized transfer remainder and its reflected incoming version, the actual moving-domain DtN and its Riccati identities, the positive-width order-zero remainder and quantitative transfer inverse, and the non-small spheroidal example. No arbitrary two-wall field, real normal inverse, additional zero-control state, or original-plane endpoint is inferred.

## 3. Independent reconstruction of the full dependency chain

### 3.1 Actual outgoing solver and all-mode outer radiation

PROOF lines 9–28 and 219–273 give the appropriate physical foundation. The finite expression for H_l is the outgoing spherical Hankel solution. Its conserved radial flux is z^2 Im(conj(H_l) H_l') = 1 on positive real z. Thus no real radial denominator vanishes and Im(k H_l'/H_l) = 1/(k R^2 |H_l|^2) > 0, including l = 0.

The reversed coefficients satisfy 0 <= alpha_(l,j) <= 1 and l(1-alpha_(l,j)) <= j^2 after extending them by zero. Consequently Z_l = 1 + O(1/l) uniformly on fixed complex disks, and Cauchy estimates give Z_l' = O(1/l). On a fixed positive radial interval this proves the stated complete eigenvalue estimate, -(l+1)/R + O(1/(l+1)), without excluding finitely many troublesome modes. The m independence is essential and is retained.

I also checked the radiation reconstruction used after the variational solve. For r >= R1 > R, absolute values in the finite outgoing polynomial are bounded by evaluating its positive coefficient majorant at R1. Reversing that polynomial bounds this majorant by a constant times (2l-1)!! (k R1)^(-l); division by the denominator at R gives geometric decay proportional to (R/R1)^l. A radial radiation derivative introduces only a polynomial l factor and r^(-2). This justifies the complete smooth harmonic summation and Sommerfeld attachment described in the packet; no finite angular approximation is needed.

On the truncated real exterior, the positive-volume-mass and positive sphere-principal-part comparison form is coercive. The volume mass difference is compact by bounded-domain compactness; the full sphere remainder is compact between the trace scales. This is a Fredholm problem of index zero. The imaginary-part identity makes the entire sphere trace of a kernel element zero. The natural sphere condition gives zero normal trace; gluing the zero exterior and Helmholtz continuation on the connected exterior kills the kernel. The finite-rank reduction then establishes the actual variational inverse. The boundary is an obstacle exterior boundary, so an interior or shell Dirichlet eigenvalue is not a missing hypothesis.

The ordinary trace, lifting, local elliptic regularity, and connected-domain continuation arguments are used in their real smooth-domain scope. Their explanations in the packet suffice here; no external analytic pseudodifferential result or unseen historical proof is needed.

### 3.2 Metric, regular gauge, both poles, and physical energy

Let rho = e^s M sin(theta) denote cylindrical radius. Conformality gives meridian scale e^s sqrt(J), and hence the three metric entries are e^(2s) J, e^(2s) J, and e^(2s) M^2 sin^2(theta). For an axisymmetric field this gives exactly the first-derivative terms 1+M_s/M and cot(theta)+M_theta/M in PROOF line 67.

Conjugating by h = e^(s/2) sqrt(M) removes these first derivatives relative to the spherical angular Laplacian. The resulting operator is

    y_ss - (N+1/2)^2 y + W y = 0,
    W = k^2 e^(2s) J + (J/M^2-1)/(4(1-mu^2)).

In the symmetric expansion with m = r mu and z^2 = -r^2(1-mu^2), M = Phi'(m) + z^2 Phi'''(m)/6 + O(z^4), while J = Phi'(m)^2 + z^2(Phi' Phi''' - Phi''^2) + O(z^4). Thus the polar quotient is removable at each of mu = +1 and mu = -1, with value -r^2 S(Phi)(+/-r)/6. The final gauge contains no sqrt(sin(theta)) singularity. The hypotheses on nonzero M and its branch are exactly those needed for this step.

The physical volume density is e^(3s) M J dOmega ds. Substitution of u = y/h gives the exact H1 identity (2), including the L2 term e^(2s)J |y|^2. The displayed constants G and E_geom follow by applying |v+w|^2 <= 2|v|^2+2|w|^2 to both derivatives, using the real positive metric. They are used on the entire physical shell or the indicated lifting collar, respectively.

The scalar trace inequality in lines 87–94 is valid at both endpoints as well as in the interior. Summing it with (l+1)^2 <= 2(1+l(l+1)) yields the stated uniform H^(1/2), hence H^p, bound. Applied to harmonic tails, the same estimate also gives continuity into H^(1/2). Positive sigma pays the remaining quarter derivative in the input. This establishes the unweighted bound F0 without any assumed analytic conclusion.

### 3.3 The longer complex domain and full multiplier estimate

The width theta(s) = min(H+s,b-s) is nonnegative, one-Lipschitz, satisfies theta(a)=sigma, theta(b)=0, and equals H+s throughout [a,delta]. The last assertion uses the strict b > H+2 delta. The complex meridian arguments on the eta-wider ellipses lie in the declared annulus because s-theta(s) >= -H and s+theta(s) <= b. No field is continued into material to obtain these coefficient bounds.

The Chebyshev approximation error and Legendre orthogonality give the coefficient estimate (4), with the j=0 coefficient covered by the same enlarged constant. Multiplication by P_j has bandwidth j in the normalized zonal basis, each entry has absolute value at most one, and each row and column has at most 2j+1 such entries. For the capped weight E_K, the ratio is bounded by exp(theta j)(j+1)^p. The resulting full Schur sum in (5) is finite by eta > 0, independently of K and s. Its uncapped and unweighted versions are equally valid. This is a bound on every angular mode, not an algebra assertion at an unjustified endpoint exponent.

### 3.4 Exact Green representation, finite caps first, and the limit

The Green function in lines 124–139 has zero endpoint values and derivative jump +1. It inverts only d_s^2-(l+1/2)^2. Thus y = L_a g + L_b h_b - G(Wy) has the correct sign, and h_b is the actual trace of the same field at the actual farther fluid level. No physical shell inverse or freely prescribed two-boundary data enter.

Writing the hyperbolic functions as exponentials gives the three bounds (7), including the coefficient c_T/(l+1) for G. In particular 2(l+1/2) >= l+1; l=0 is not omitted. Each finite E_K is bounded on the physical H^p space, so Y_K is finite before any absorption argument.

The high-output conjugated kernel is bounded by c_T/(L+2), since the same-degree weight ratio is at most exp(l|s-t|). Composition with the full multiplier and time integration gives c_T T M_* Y_K/(L+2). The finite choice L+2 >= 2 c_T T M_* makes this at most Y_K/2. The low-output part uses the already known physical bound, giving c_T T exp(theta_max L) M_* F0 ||g||. The two endpoint lifts contribute c_T(1+F0)||g||. All factors in (8) therefore follow without absorbing an infinite unknown norm.

For each s, the squared capped coefficient sums increase to the full sum. Their uniform estimate passes by monotone convergence and then the supremum over s, proving (9). This is noncircular. Any use of an integral in the resulting weighted space is justified by its coordinatewise measurable harmonic coefficients and the uniform bound in this separable Hilbert space; no extra endpoint analyticity premise is needed.

### 3.5 Full normalized transfer and exactly one remainder order

At s=0, Q^(-l) L_a,l(0) is exactly sqrt(Q)(1-exp(-2A_l b))/(1-exp(-2A_l T)). Its difference from sqrt(Q) decays exponentially in l. The entire actual outer trace contributes with the factor exp(-(b-H)l); b-H>0 pays the claimed polynomial order from its physical H^p norm. The volume kernel satisfies (185), so multiplying by l+1 and integrating the already established lens estimate gives the other one-order contribution.

This proves R^+: A_sigma^p -> A_sigma^(p+1). The inclusion back into A_sigma^p is compact, with diagonal singular values (l+1)^(-1). It does not imply trace class or a second gained order. On this real geometry, coefficient conjugation turns the outgoing field into the incoming field and commutes with the real gauges and N; hence the reflected companion has the same bound.

The physical injectivity argument is valid: a zero entire trace on X_1 kills the outgoing field in that obstacle's complete exterior, and continuation on the connected original exterior reaches the inner trace. Scalar identity plus compact then gives a bounded isomorphism. The stated inverse remainder identity has the correct order of factors, R^+ (K^+)^(-1), and so preserves the one-order target. No inverse boundedness on a stronger space is smuggled into that identity.

### 3.6 Moving-domain derivatives and the actual Riccati identities

A velocity field can be defined on the foliated neighborhood by V(X_s)=partial_s X_s, then cut off before the enclosing sphere. Its local flow gives the reference-domain realization used in Part II. The transformed form has coefficients det(F) F^(-1)F^(-T) and det(F), with the exact sphere term unchanged. Its inverse derivative follows from the displayed resolvent identity and local norm continuity, rather than differentiation of a merely formal inverse.

For a fixed transported datum, U_s = E - a_s^(-1) a_s E and U'_s = -a_s^(-1) a'_s U_s are consistent with zero variation of the boundary trace. The conormal is -a_s(U_s f,E g) because the exterior domain's inner normal is opposite to the material-outward normal. Differentiating yields (D1); its coefficient is exactly C_E^2 L'_s (1+K_s L_s)^2 after combining the two terms. Smooth boundary estimates applied to the difference-quotient remainder give the claimed C1 mapping H^(m+2) -> H^m, with the stated finite smooth bounds and ordinary inverse dependence. The two orders of domain slack are sufficient for conormal traces and products.

The area density is r^2 M sqrt(J), and partial_s equals r sqrt(J) partial_nu on these orthogonal real levels. Consequently the true gauged map is alpha + r^(-1) M^(-1/2) Lambda_s M^(-1/2), including both the area factor and r^(-1). This checks (D3).

For a field defined outside D_s, restriction to any nearby larger D_t is legal and remains its actual outgoing solution by uniqueness. Thus y'(t)=B(t)y(t). Differentiation at t=s on smooth data, then the established Sobolev bounds and density, gives B'+B^2=A0^2-W as H^(m+2)->H^m. Expanding B=-A0+C gives C'-A0 C-C A0+C^2=-W. The construction has already fixed the outgoing branch, and no Riccati solution is independently selected.

### 3.7 Same-width DtN cancellation and all endpoint constants

In Part II.6 use an actual starting level c, width tau>0, and ell=b-c>tau. The lens starts with tau and ends with zero width. The complete physical norm for that obstacle, not the original A norm by assertion, supplies F. The same capped proof gives (D4); L+1 >= 2 c_ell ell M_W is a conservative sufficient choice since the sharper high-output denominator is L+2.

Differentiating the complete reference formula at the inner endpoint gives G_s(c,t)=-L_c(t) and exactly

    (B(c)+A0)g = -2 A0/(exp(2 A0 ell)-1)g
               + A0/sinh(A0 ell) h
               + integral L_c(t) W(t)y(t) dt.

The first diagonal norm is at most 1/ell. For epsilon=ell-tau>0 the remote term is bounded by

    2 c_ell exp(-ell/2) exp(epsilon)/(e epsilon)

from A_l <= l+1 and sup_(x>0) x exp(-epsilon x)=1/(e epsilon). This estimate includes l=0 even when epsilon is large. The inequality theta(t) >= tau-(t-c) holds on both branches of the lens, precisely because ell>tau. It gives the stated c_ell multiplier for the volume term. These are all contributions to (D6), so its constant is sufficient and no derivative boundary term is missing.

For tau=H+c in the stated real foliation, ell-tau=b-H-2c. On c <= delta this is uniformly positive by the original strict inequality. At c=0 the inputs in (V1)–(V2) are the independent exterior-B physical norm and the correct B lens. This proves actual order-zero cancellation at positive analytic width on a real geometry; it does not assert an order-minus-one remainder or a real shape inverse.

I also checked the alternative explicit physical constants in Part III. The small-interval trace bound yields C_tr=2 sqrt(max(1,1/ell)). For the cutoff lifting the derivative and angular terms sum to at most (9/4+2/ell0^2)(l+1) per squared input coefficient. Finally C_tau <= exp(tau)(1/(4 e tau))^(1/4) follows by allowing l+1 to range over all positive reals. These estimates are conservative but valid. All appearances of F, F0, and F_B0 refer to their own specified physical domains and gauge conversions.

### 3.8 Backward Volterra construction, changing widths, and physical gluing

For v(x)=y(-x), the actual exterior-B Cauchy data are v(0)=f and v_x(0)=A0 f-C_B f. This yields (V3) with the minus sign on the volume integral and with C_B to the right of the diagonal kernel. Neither C_B nor W is commuted through that kernel.

Conjugating by J_x=(N+1)^p exp((H-x)N) turns the problem into a Volterra equation on fixed l2. The scalar kernel is

    exp(-l d) sinh((l+1/2)d)/(l+1/2)
      = exp(d/2)(1-exp(-(2l+1)d))/(2l+1),

bounded by both exp(d/2) and d exp(d/2), including degree zero. The full conjugated multiplier is norm-continuous by its uniformly convergent finite-band Legendre expansion. The kernel is strongly continuous, tends to zero in norm at the diagonal, and is uniformly bounded on the finite triangle. Thus Picard iteration on continuous l2-valued functions is legitimate. After removing exp(x/2), its nth integral bound is M_-^n x^n/n!, proving existence, uniqueness, and (V5) without assuming a shell solution.

At x=D the remaining width is exactly sigma>0. Modewise differentiation on the indicated weaker polynomial orders and the positive width give a smooth real shell solution with both prescribed Cauchy data and both regular poles. Separately solve the actual exterior-B problem. At s=0 the gauged value and s derivative of this exterior solution and the new shell solution coincide. Undoing the gauge gives the normal derivative in lines 515–516. The two Green boundary terms cancel with the actual physical area density and opposite shell/exterior orientations. There is no surface source.

The glued solution is outgoing on the complete exterior of A. Its inner gauged datum is g=v(D), so actual exterior-A uniqueness identifies it with P_A. For any z in A_sigma^p, the choice f=Q^N z satisfies ||f||_(A_H^p)=||z||_(A_sigma^p), with no additional scalar factor. Hence (V6) follows directly from (V5). Physical injectivity makes this right inverse a two-sided inverse. The proof never evaluates an already-defined exterior-B field inside B; it constructs and then glues a new shell field. Shell resonances are not discarded by this construction.

### 3.9 Non-small geometric example

For Phi(w)=B_scale(w+gamma/w), equality Phi(w)=Phi(z) implies (w-z)(1-gamma/(wz))=0. This proves univalence on |w|>sqrt(gamma), as claimed. With c=gamma/r^2 one obtains M=B_scale(1-c), J=B_scale^2[(1-c)^2+4c(1-mu^2)], and the polar quotient c/(1-c)^2. The semiaxes B_scale(r-gamma/r) and B_scale(r+gamma/r) have positive radial derivatives for r>sqrt(gamma), so all real levels in the required range are nested and regular.

With gamma/Q^2=1/2, the inner polar/equatorial ratio is three. The annulus's smallest radius is Q exp(-(sigma+eta)), which exceeds Q/sqrt(2)=sqrt(gamma) exactly under the stated sigma+eta < (log 2)/2. Thus the complex M/J and branch conditions hold over every required ellipse, including the longer outer part for any finite b. The bounded materials and their complete exteriors are linear images of the corresponding ball domains and complements, so the topology assertions hold.

The focus-distance calibration is also consistent: its squared distance factors as B_scale^2(r+gamma/r-2sqrt(gamma)mu)^2; the positive real branch gives the displayed R. Its first complex angular pole is at width log(r/sqrt(gamma)). This checks the claimed width calibration. It is not used to replace the actual all-input theorem with a special source, and supplies no unit-plane two-zero-wall example.

## 4. Comparison with the complete C037 predecessor

The whole 170-line predecessor was read for its hypotheses and outputs, not as a carrying premise or as an accepted verdict.

* Its section 0 already allows non-small meridians and fixes the same full zonal spaces. It requires regular nested complete real walls, a short outer real collar, connected exteriors, and suitable complex meridian/gauge margins.
* Its section 1 additionally certifies a complex-rotation width H_037 by nonsingular pullbacks and the genuine perturbation condition sup ||a_0^(-1)(a_z-a_0)|| <= kappa < 1. Its shell plus input width T_037=sigma+log(1/Q) must strictly satisfy T_037<H_037. Existence of some small rotated width is not a claim that it exceeds a given gap.
* Sections 2–3 give the exact gauge, a real-collar order-zero remainder, and interpolation to the positive gain beta=1-T_037/H_037. The full outgoing comparison Green equation is compact on its changing-width space under those margins.
* Section 4 already claims actual non-small propagation, compact normalized transfer remainder, physical injectivity, and bounded transfer invertibility. Its uniformity is local or over an admitted compact family, not an a priori bound along an unknown branch.
* Section 5 already treats the complete entire-incidence trace correction and a conditional quadratic source/flux calculation. The latter needs an actual whole-wall state and first field with real wall velocities, plus a spare sigma+4delta and T_037+4delta<H_037 margin. Neither a new real wall state nor the original-plane endpoint is supplied.
* Section 6 explicitly limits the result to the forward/source domain and explains the strict width obstruction. Its cited interior Laplace DtN background is not an imported outgoing analytic theorem.

The current packet substitutes an actual farther real fluid foliation and the longer meridian annulus, together with ordinary real exterior bounds. Its proofs establish a full one-polynomial-order remainder at the same exponential width and the displayed quantitative backward inverse. Non-small forward invertibility alone is therefore not new relative to this supplied prior. The packet does not establish inclusion of either admissible geometry class in the other, and this review makes no corpus-wide or worldwide priority claim. The comparison table in DEPENDENCIES.md is consistent with these qualifications.

## 5. Findings classified by type

| Type | Finding | Effect on the declared theorem |
|---|---|---|
| Mathematical error | No carrying error found in the metric, radiation, real inverse, complete mode estimates, limit, derivatives, or Volterra/gluing chain. | All five conclusions are supported under the stated assumptions. |
| Missing carrying detail | No essential missing estimate or hidden analytic inverse identified. Ordinary smooth-domain arguments are outlined in sufficient used scope. | No carrying repair requested. |
| Statement ambiguity | Conclusion 4 does not repeat a<=c<=b after “any level c.” Its well-defined context is the previously declared real foliation. | The audit covers that contextual domain only. It does not certify real levels below a merely because H+c>0. Explicitly repeating the interval would improve future wording; no bytes were changed. |
| Applicability | Actual farther real levels, complex coefficient margins, and the independent exterior-B ordinary bound are necessary inputs. | No automatic application to C105, an unspecified pair, or a shorter geometric domain. |
| Noncarrying historical detail | Part V's symbolic shape/source expression uses historical quantities not defined sufficiently here to reconstruct that separate identity. Its remarks about C105 are also not proved by this packet. | Read but not independently certified; neither is a dependency of conclusions 1–5. |
| Novelty | C037 already supplies non-small forward invertibility in its own certified-width class. | The supported differences are the current hypotheses and explicit estimates; no class inclusion or world-first assertion. |
| Terminal scope | This is a complex forward tool and transfer inverse. | No CB/SC completion, enlarged actual zero-control branch, or real shape-control inverse. |
| Runtime provenance | Requested model/effort are explicit in the assignment; actual hidden runtime identity is not exposed to this reviewer. | Recorded as an attestation limitation, not a claim of a detected downgrade. |

## 6. Exposure, reproducibility, and return state

Unavoidable outcome-like labels occurred inside the authorized predecessor itself: priors/C037_A.md line 170 says “No old PASS is a premise” and ends with “UNRESOLVED.” I saw these words only in this requested mathematical source and did not import either as evidence. The packet's proof title and declarations that it proves its theorem are author assertions, not independent outcomes. The identities named R1/R2/R3 in PROOF are equation labels, not peer reports. EXPOSURE.md records this separately.

Reproduction requires only these exact five files: verify their hashes; derive the metric and pole quotient; check the full Hankel flux/asymptotics and real variational inverse; verify the Green jump and all cap-dependent estimates before the limit; differentiate the full endpoint representation; then follow the actual moving-domain and backward Volterra/gluing constructions with their displayed domains. All checks in this report are symbolic mathematical reconstruction. No numerical experiment, external search, installation, verifier request, or source edit was performed.

At first-report freeze, all source-read requests had returned, no owned worker or descendant existed, and there was no pending mathematical/dependency request. No native memory had been read or written before this report was frozen. A later append-only, role-tagged result record may reference this immutable report; its actual request/response is to be preserved separately and cannot alter this first report. Lead retains responsibility for any further independent review, exact-byte verifier submission, and context closure.
