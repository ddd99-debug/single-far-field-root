# Independent composition crosscheck of S019 §§4–8

Terminal verdict: **PROVED**, for the stated conditional composition. Native local verdict: `correct`. Critical errors: **0**. Gaps: **0**.

`RH_MODE=AUDIT_RH`. S014, S016 and S019 were read completely, in that order. This is a separate challenge of the error/dependency boundary after completing the moment audit. It does not alter that audit. No additional computation or model call was performed.

## Statement, hypotheses and dependencies

Assume the unchanged actual M02 source and finite/infinite existence dependencies, and provisionally the FULL Psi_1 B17 asymptotic of S019 (25). The reviewed claim is that the exact composition transfers that asymptotic to the actual source and forces failure of the precise QTAIL condition. The subreview checks S019 §§4–8 against S014's exact source/angular/radial/overflow definitions and S016's comparison/first-radiation filtration. It does not independently establish B17 or rerun the M02 finite certificate.

The critical notation map is: S019 `M_7 = Z_b−QZ_a` is S016 `mathcal E_7` in N19. It is distinct from S016's later `M_7=M−M_1`. The equations explicitly fix those meanings. S019 `H_3` is S016's actual-minus-comparison E_3 source error. The former carries b; the latter does not.

## Sequential checks


### 1. S019 §4: class definitions versus S016 filtration:elementary-classes

Status: `checked`. S_s is a pointwise degree bound CK^l/(l!)^s and E_s is its Taylor analogue. Fixed shifts, polynomial/geometric coefficient weights and finite changes preserve these classes. Ordinary function products use convolution and preserve the weaker common E_s class; they do not add exponents as pointwise sequence products do.

Critical errors: none. Gaps: none.

### 2. S019 §4: weighted parity tails

Status: `checked`. For an upper tail, (n+j)!≥n!j! factors out the output factorial. Polynomial weights can be absorbed into a larger geometric rate, leaving a uniformly convergent j series. A small factor at output n multiplying another class's full tail adds the two pointwise factorial exponents. This justifies the mixed output/summation-index errors below.

Critical errors: none. Gaps: none.

### 3. S019 §4: every angular shell

Status: `checked`. The rotated Legendre coefficients are nonnegative and their sum S_l(1)≤3^l. Thus the nth angular coefficient is bounded by C∑_{l≥n}(3K)^l/(l!)^s≤C'(3K)^n/(n!)^s. Every lower monomial and finite input entry remains present; the cutoff in degree is not a cutoff of the Taylor series.

Critical errors: none. Gaps: none.

### 4. S019 §4: E_s entire growth

Status: `checked`. For real s≥1, ∑a_n^s≤(∑a_n)^s for nonnegative a_n. Substituting a_n=(K|w|)^(n/s)/n! yields the stated E_s growth bound. In particular E_3 has order at most 1/3 and exponential type zero, without a carrier b.

Critical errors: none. Gaps: none.

### 5. S019 (11) versus S014 (17),(18) and S016 (N17)

Status: `checked`. Insert |f_{n+2j}|≤CK^(n+2j)/((n+2j)!)^s into the exact divided-difference formula and divide by n!. This gives exactly the displayed factor [n!/(n+2j)!]^(s−1), at most one. The remaining exponential j! series is uniformly bounded because 4n+10≥10. Thus the COMPLETE Q preserves E_s, with no discarded j.

Critical errors: none. Gaps: none.

### 6. S019 (12) versus S016 fixed native comparison and (N5)

Status: `checked`. The high-degree G^0,f^0,x^0,u^0,U^0 definitions, cutoffs 128/130 and the full D^0 parity sum agree exactly. The notation DeltaQ_l is Q_{l+2}−Q_l, disambiguated from the outgoing scalar s_l. U_r,D_r thereafter mean comparison factors, while V_r,T_r stay actual.

Critical errors: none. Gaps: none.

### 7. S019 (13) versus S016 (N7),(N8)

Status: `checked`. Writing h=y(η+i) gives the normalized transport exactly; η'=−1/(r²y²) by the stated Wronskian gives σ=σ^0/(1+η²), ζ=λ^0−ησ^0/(1+η²). The signs and denominators match S016. η,θ,σ^0∈S_2 imply real transport correction S_4, imaginary leading correction S_2, σ−σ^0∈S_6 and ζ−λ^0∈S_4.

Critical errors: none. Gaps: none.

### 8. S019 (14) versus S016 (N14)

Status: `checked`. Multiplying the original recurrence by i^l turns each two-degree shift into a minus sign. The resulting fixed-point equation is z_l=−φ_{l−2}−φ_l−p_{l−2}z_{l−2}+(t_{l−2}−p_l)z_l+t_lz_{l+2}, exactly as displayed.

Critical errors: none. Gaps: none.

### 9. S019 §4: uniform parity expansion of rational coefficients

Status: `checked`. After denominator division by Q_j, the constant difference Q_{j+2}/Q_j−1 has modulus at least 1/4. A fixed sufficiently small complex polydisk in the four η variables provides a uniform analytic neighborhood; polynomial coefficient weights and S_1 forcing factors are tracked separately. Negating all real η variables conjugates the quotient, so real terms have even and imaginary terms odd total degree.

Critical errors: none. Gaps: none.

### 10. S019 §4: real filtration from the unchanged recurrence

Status: `checked`. The actual z∈S_1 and p,t∈S_2 first give z−u^0∈S_3, hence Im z∈S_3. In the real part, Re p/Re t∈S_4 times Re z∈S_1 and Im p/Im t∈S_2 times Im z∈S_3 give S_5, together with the S_5 real forcing error. This obtains Re z−u^0∈S_5 without solving a substituted-head recurrence.

Critical errors: none. Gaps: none.

### 11. S019 §4: exact transported classes

Status: `checked`. Multiplication by the exact normalized transport gives U^act−U^0∈S_5 from the S_5 real difference, S_4 times S_1, and S_2 times S_3. It gives V∈S_3. R_l(r) is an allowed geometric factor. Arbitrary but fixed finite head differences belong to every S_s and are retained.

Critical errors: none. Gaps: none.

### 12. S019 (15) versus S014 (9), S016 (N15b)

Status: `checked`. Both full commutator identities agree term by term: diagonal signs, incident j/y terms, alternating parity factor, ζ difference and σ sum all match. Radial differentiation is before restriction, not differentiation of a wall identity.

Critical errors: none. Gaps: none.

### 13. S019 §4: D^act−D^0 including the potentially growing y factor

Status: `checked`. The σV terms have exponent 2+3=5; ζ corrections multiplying U have 4+1=5; the λ^0 tail acts on an S_5 difference. The plane term is handled exactly by y(σ−σ^0)=−η²/[r²y(1+η²)], with 1/y∈S_1 and η²∈S_4. It is invalid to bound y itself by a small class, and the proof does not do so. The complete weighted tails preserve these exponents.

Critical errors: none. Gaps: none.

### 14. S019 §4: actual T class

Status: `checked`. The σU and jσ terms are S_3; the λ^0 parity tail preserves V∈S_3; higher corrections are smaller. Therefore actual T∈S_3, consistent with S014 and S016.

Critical errors: none. Gaps: none.

### 15. S019 (16): exact uncarried error identity

Status: `checked`. Subtracting C_r^0 from C_r^act leaves exactly Ev[V''(−w)(D^act−D)−(U^act−U)''T(−w)]/A_r. The imaginary factors V,T were not changed in this subtraction. Each term pairs E_5 with E_3, hence belongs to E_3; the full Q bound preserves that class. Thus H_3=Psi_act−Psi_0∈E_3. No type-γ_r factor multiplies an arbitrary E_3 error.

Critical errors: none. Gaps: none.

### 16. S019 §5 definitions versus S016 (N9)–(N11),(N15a),(N18)

Status: `checked`. All forcing numerators, DeltaQ denominators, recurrence coefficients, V^[1] transport, T^[1] full parity sum and cutoffs 132 match exactly. Psi_1=C_b^1−QC_a^1 uses complete Q and contains the full explicit residual R_1, not only the model M_1.

Critical errors: none. Gaps: none.

### 17. S019 §5: first imaginary forcing sign

Status: `checked`. The first-order quotient is (N+iB)/[2(DeltaQ−ie)]. Its imaginary part is B/(2DeltaQ)+Ne/(2DeltaQ²), with a PLUS sign. The displayed φ^1 therefore agrees with the exact normalized quotient.

Critical errors: none. Gaps: none.

### 18. S019 §5: seventh-factorial recurrence error

Status: `checked`. Odd parity gives Im φ−φ^1∈S_7 and Im p−P,Im t−J^op∈S_6. Subtraction of the explicit v^1 formula leaves exponents 7, 6+1, 2+5 and 4+3. The fixed actual recurrence and the finite head are preserved.

Critical errors: none. Gaps: none.

### 19. S019 §5: seventh-factorial transport and complete commutator

Status: `checked`. The remaining transported imaginary errors have exponents 4+3,6+1,2+5 in addition to Im z−v^1. In T−T^[1], σ-tail and diagonal errors have 2+5 or 6+1; ζ corrections have 4+3; the λ^0 tail preserves S_7. The incident error j(σ−σ^0) has 1+6. The mixed-tail argument is uniform over all parity shifts.

Critical errors: none. Gaps: none.

### 20. S019 (18) versus S016 (N19): exact mixed error and notation map

Status: `checked`. The v^7 and t^7 definitions give Z_r exactly, with no extra cross terms because U,D are the same comparison functions in Psi_0 and Psi_1. S019's M_7=Z_b−QZ_a equals S016's mathcal E_7 in N19. It is NOT S016's later symbol M_7=M−M_1 in the model-residual discussion. S019 explicitly defines its own symbol and uses it consistently; the change of notation does not alter the equation.

Critical errors: none. Gaps: none.

### 21. S019 (20): exact carrier for U^0

Status: `checked`. High-degree Q_j is comparable to α^(j+1), its adjacent ratio stays separated from one, and j_j(b)/Q_j is bounded by Cβ^j/(2j+1)!!. Thus f_j^0 has this bound; its two shifted terms give U_l^0(r)≤Cγ_r^l/(2l−3)!! after multiplication by R_l(r). This recovers the exact base γ_r without an ε enlargement.

Critical errors: none. Gaps: none.

### 22. S019 (20): exact carrier for D^0

Status: `checked`. The full λ^0 difference is at most C(s+1), so the D^0 parity tail is bounded by a fixed polynomial weight times γ_r^n/(2n−3)!! using factorial ratios. Its incident 1/y term has the same bound since r≤γ_r at r=a,b. No sharp carrier is inferred merely from generic finite type.

Critical errors: none. Gaps: none.

### 23. S019 (20): all-shell sharp carrier bound

Status: `checked`. In the complete angular sum, (n+1/2)_s/(n−1/2)_{2s}=1/[(n−1/2)(n+s+1/2)_{s−1}]≤(n−1/2)^(−s) for high n. Additional polynomial weights are ≤(n+1)^d(2s+1)^d. The uniformly bounded exponential series and L_n/(2n−3)!!=(2n−1)/n! give the stated exact base γ_r. Fixed derivatives and all finitely many Taylor outputs are absorbed in constants/polynomial weights.

Critical errors: none. Gaps: none.

### 24. S019 (21): mixed convolution and finite carrier heads

Status: `checked`. Coefficient multiplication uses (n)_m≤n^m and (n−m+1)^d≤(n+1)^d. It gives the exact γ_r^n factor times ∑(Kn/γ_r)^m/(m!)^s≤exp(Cn^(1/s)). A finite polynomial G is included in this calculation and may still create a carrier-type term. No E_7 closure for the product is claimed.

Critical errors: none. Gaps: none.

### 25. S019 §5: all-j sharp transfer of a mixed bound

Status: `checked`. Use (n+2j)^p≤n^p+(2j)^p and (n+2j+1)^d≤(n+1)^d(2j+1)^d in the divided-difference formula. After factoring (αγ)^n(n+1)^d exp(An^p), the complete remaining j sum is bounded by ∑[γ²(1+α²)/10]^j(2j+1)^d exp(A(2j)^p)/j!, finite for p<1. Hence Q changes only the carrier base from γ to αγ, with no truncation or carrier slack.

Critical errors: none. Gaps: none.

### 26. S019 (19),(22): assembled exact source identity

Status: `checked`. The seventh-factorial mixed products have carrier γ_b=b at the outer wall and αγ_a=b after full inner Q. Thus n!|M_{7,n}|≤Cb^n(n+1)^d exp(Kn^(1/7)). Combining the two exact subtractions yields Psi_act=Psi_1+M_7+H_3, where H_3 remains the distinct uncarried E_3 term.

Critical errors: none. Gaps: none.

### 27. S019 (23): Borel behavior of H_3

Status: `checked`. Since |H_{3,n}|≤CK^n/(n!)³, its normalized Borel coefficients are ≤CK^n/(n!)². The Laurent series converges normally on every compact subset of ζ≠0. For |ζ|≥b/2, its modulus is bounded by (2C/b)∑(2K/b)^n/(n!)²≤(2C/b)exp(2√(2K/b)). This proves boundedness near b.

Critical errors: none. Gaps: none.

### 28. S019 §6: H_3 can be absorbed only with the stated bound

Status: `checked`. The supremum of (K/b)^n/(n!)² is finite because b>0. Thus H_3's normalized coefficients also obey C_*b^n and may be included in the mixed upper if desired. The stronger bounded-Borel assertion remains separately valid.

Critical errors: none. Gaps: none.

### 29. S019 (24): exterior mixed-error estimate

Status: `checked`. On ζ=b+iy, a_y=log(|ζ|/b)=0.5log(1+y²/b²)>0 and is comparable to y². Splitting Kn^(1/7)−a_yn into [Kn^(1/7)−a_yn/2]−a_yn/2 bounds the first part by C a_y^(−1/6) via elementary maximization. The remaining polynomially weighted geometric sum is O(a_y^(−d−1)). Taking logs yields O(y^(−1/3)), including logarithmic factors.

Critical errors: none. Gaps: none.

### 30. S019 §6: two finite-head locations

Status: `checked`. A finite radiation error multiplied by D or U'' can have carrier b and an exterior Borel pole; estimate (24) includes it. The finite original spectral mismatch polynomial and H_3 instead have bounded Borel transforms near b. The proof distinguishes these and does not delete the unknown actual head.

Critical errors: none. Gaps: none.

### 31. S019 (25),(26): explicitly conditional B17 use

Status: `checked_conditional`. B17 is a hypothesis about the full fixed Psi_1 of (17), not a proved premise of this crosscheck and not merely an amplitude/model statement. For y>0, λ=√(τ/y)e^(iπ/4), so Re(2λ)=√(2τ/y)=√(b³/(2y)). The nonzero prefactor has only logarithmic modulus growth, and relative error 1+O(√y) stays away from zero. Thus (26) follows if (25) holds.

Critical errors: none. Gaps: none.

### 32. S019 §6: common original Borel convergence domain

Status: `checked`. The sharp carrier estimates for Psi_1 with s=3, for M_7 with s=7, and type zero for H_3 give type at most b. Their Borel series converge absolutely on |ζ|>b. Since |b+iy|>b for every nonzero real y, the comparison uses the original convergent series and needs no unstated continuation across a cut.

Critical errors: none. Gaps: none.

### 33. S019 (27): conditional survival of B17 through both errors

Status: `checked_conditional`. The mixed upper logarithm O(y^(−1/3)) and bounded H_3 are dominated by the B17 lower logarithm c y^(−1/2)+O(log(1/y)), with c>0. Consequently B(M_7+H_3)/B(Psi_1)→0 and B(Psi_act)/B(Psi_1)→1. Unknown but finite head constants do not change this rate comparison.

Critical errors: none. Gaps: none.

### 34. S019 §6 after (27): exact conditional type b

Status: `checked_conditional`. Conditional exterior unboundedness at b rules out normalized coefficient limsup smaller than b, because the defining Laurent series would then converge normally near b. The known upper gives equality b. Exponential majorants and Cauchy at n/T give the usual equivalence with entire exponential type. Evenness means odd coefficients vanish, so the same limsup is realized along even n.

Critical errors: none. Gaps: none.

### 35. S019 (28) versus S014 (24): QTAIL necessity

Status: `checked`. QTAIL gives |s_lh_l(a)|≤C_Nl^(−N) for every N. The radial bounds imply |j_l(b)−Q_lj_l(a)|≤Cb^l/(2l+1)!!, and |h_l(a)|≥(2l−1)!!/a^(l+1). Substitution in the exact mismatch identity gives (28), with no lower bound on an individual signed mismatch needed.

Critical errors: none. Gaps: none.

### 36. S019 (29): exact double-factorial comparison

Status: `checked`. Using (2l−1)!!=(2l)!/(2^ll!) and (2l+1)!!=(2l+1)(2l−1)!!, the inverse product is 4^l/[(2l+1)binom(2l,l)²(l!)²]. The lower central-binomial bound 4^l/(2l+1) yields exactly (2l+1)/[4^l(l!)²].

Critical errors: none. Gaps: none.

### 37. S019 (30): Legendre derivative growth and constant

Status: `checked`. The polynomial bound at radius R+1 and Cauchy's derivative estimate on a unit circle give |P_l'(z)|≤K_R^l with K_R=R+1+√(1+(R+1)²)=2R+O(1). A sufficiently large rapid weight absorbs the factor 2l+1. The factorial-square series is bounded by exp(2√((ab/4)K_R)), giving the precise leading constant √(2ab).

Critical errors: none. Gaps: none.

### 38. S019 (31): incompatibility under B17

Status: `checked_conditional`. The retained finite mismatch polynomial does not affect log growth divided by √R. Thus QTAIL implies order at most 1/2 and type zero; Cauchy with R proportional to n² also makes normalized coefficient roots tend to zero and the Borel transform bounded near b. This contradicts the conditional exterior behavior in (27), proving QTAIL failure only under B17 and the actual-input dependencies.

Critical errors: none. Gaps: none.

### 39. S019 §8 definitions versus S014 (13),(25),(26)

Status: `checked`. The coefficients u,v,d,t in this section are ACTUAL, as explicitly stated. Its J_r, matched M_n(m), radial lower limit and even convolution signs agree with S014. For each radial degree k=n+2j, q=k+2−m≥0; the condition m≤k+2 is exactly the stated lower limit for j. No comparison source has been substituted.

Critical errors: none. Gaps: none.

### 40. S019 §8: uniform convolution bound including endpoints

Status: `checked`. For the first J product, factorial/cubic bounds give k!m(m−1)/[(m!)³q!], controlled by binom(k+2,m)/(m!)². For the second, the change from (m−2)! to m! introduces only a polynomial in k+2, absorbed by H^k. This works for q=0,1 and m=k+2 as well as interior indices.

Critical errors: none. Gaps: none.

### 41. S019 §8: entire all-j overflow estimate

Status: `checked`. For m>n+2, replace 1/(m!)² by 1/((n+3)!)² and sum the remaining binomial coefficients by 2^(k+2). The divided-difference bound leaves a uniformly bounded exponential j! sum. Dividing the normalized coefficient by n! gives C K^n/[n!((n+3)!)²]≤C K^n/(n!)³. This is a full infinite overflow estimate, not a finite radial approximation.

Critical errors: none. Gaps: none.

### 42. S019 §8: absolute reindexing and central type

Status: `checked_conditional`. Omitting the overflow restriction still gives a convergent exponential j! majorant, so the m/j exchange is absolute. The overflow defines an E_3 function. Hence Psi_central−Psi_act∈E_3, with bounded Borel near b and the same conditional positive type b. This optional decomposition does not add a new term to the already exact identity (22).

Critical errors: none. Gaps: none.

### 43. S019 §8: older retained-head approximation boundary

Status: `scope_boundary`. The older N-dependent path theorem is expressly not used in the Borel/QTAIL implication. Its norm estimate is a separately supplied historical dependency, not derived from S014/S016 in this crosscheck. The displayed bookkeeping identity Psi_act=Psi^[N]+(Psi_0−Psi^[N])+H_3 is algebraically exact. The warning that a varying family cannot be treated as one fixed error is correct; no coefficientwise lower or new premise is inferred from it.

Critical errors: none. Gaps: none.

## Reference and computation boundary

No external-paper theorem is used in these deductions. The all-j formulas, radial algebra, factorial estimates and Borel comparisons are supplied local proofs with their hypotheses checked above. S019's older retained-head path theorem is expressly unused in the conditional implication, and is not independently certified by this restricted crosscheck. B17 is an explicit theorem hypothesis here and is assigned separate review by the root.

No computation was run for this additional review. Reproduction consists of reading complete S014/S016/S019 and following the exact source identities, the pointwise-versus-convolution factorial distinctions, and every radial j estimate above.

## First unsupported line and limitations

No unsupported or false line was found within the assigned conditional composition. The first open arrow outside its scope is the separately proposed complete-source B17 asymptotic of S019 (25), with independent validation of its actual-input dependencies. Assuming that arrow is proved, the composition yields the selected actual QTAIL obstruction. It does not prove either original physical alternative or exclude unrelated incidence paths and branches.

