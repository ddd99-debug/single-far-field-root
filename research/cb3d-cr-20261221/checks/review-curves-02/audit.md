# 圆边压力匹配证明核验记录

原生 Rethlas 运行 20261221T125837Z_c5a819f402f7

核验对象为[原始提交](prompt.md)中的证明。以下按原文顺序列出推演记录，保留英文符号和章节编号。最终判定见 [verification.json](verification.json)。

本地版本为 887cc464，工作区已有修改。核验时上游版本为 e7e48a6d。模型为 gpt-6.3-astra，推理设置为 max。此次核验未进行 Lean 形式化。

精确代数复算见 [T 的系数递推](verify_coefficients.py) 和 [J 与 M 的极坐标计算](verify_polar.py)。

## 命题范围、圆边展开与系数复算

### 1. Statement and proof input, U1, Y1, PD1, YC1

Hypotheses extracted before proof verification. Smooth signed one-sided wall with a single right circular seam and connected exterior, room and envelope with M reflection. J is y reflection when imposed. Full Dirichlet problem at k=1 and the two real parts of the same unit e^{iz} solution. Common normal from Q into E. Robin imaginary part uniformly coercive only for the loss. Seek actual complete even doublet with uniform gaps, all same-frame seam equalities, closed-face C^s approximation, geometric and field limits and then summably sparse exact angular readings on each member. Sector before Y only. On final controls distinguish NC1, PD.1 with angular strip and cubic YC bounds, and the finite higher Taylor difference bounds for YC.5. PD applies to arbitrary fixed modes. No exact identity or divergent construction is a goal. The supplied markdown includes the identified proof and two arithmetic listings.

### 2. Theorem E, (E1)–(E8)

The conjugation gives +1/(4ρ²). M invariance forces the even Dirichlet strip frequencies 2+4p. At resonance the λ derivative of the harmonic has trace −(π/4)sin(mπ/4), which fixes (E5) and gives +40 T10/π for the pressure into E at the negative face. The center normalization in (E6) is consistent with the polynomial part.

### 3. Theorem E, (E9)–(E11)

Flattening has diagonal identity at the rim and uniformly controlled inverse. Multiplying by R² costs at most R for the second order perturbations. Angular difference testing uses l+1 angular graph derivatives and the transverse H² estimate uses two more solution derivatives. The transverse energy and Poincaré inequality are unweighted in w. Nondivergence conversion is justified by the Lipschitz chart and the tangential estimates.

### 4. Theorem E, (E12)–(E14), parameter estimates and zero test

The L² strip condition removes growing solutions. Splitting at δ gives a summable kernel for the high modes and convergent integrals after subtracting the finite low modes. At step m the retained error is R^(m+1/2), so no earlier frequency can reappear. The face lift uses the degree-two start to save one graph derivative. l_m=j+2N+1−2m leaves j+1 derivatives at the end. Analytic extraction by uniform strip limits and finite Fourier projections is valid. A smooth-wall total has a smooth one-sided derivative on the transverse face, incompatible with a nonzero s⁹ log s term.

### 5. (T1)–(T5), local five-jet and tenth obstruction

Independent symbolic recurrence in verify_coefficients.py used exact rational operations with arbitrary angular data. The comparison trace at degrees 3–6, T₂ and T₆ all vanish. Subtracting (T4) from the full provisional scaled trace gives zero, including the K derivatives. The m±2 divisors in (T3) are 4(m+3) and 12(m+1). The angular Y terms cancel. At m=6 the multiplier is −4/(105 b²), yielding (T5).

### 6. (T6)–(T9), actual shape response and trial

The first new lower degrees n−3,n−2 use the stated harmonic divisors. The h₄ contributions combine to 2n−16. Projection of the two L terms gives (T7) with f−√2s₀/b. Lower-coefficient feedback in (T8) is necessary and present. The independent series check of log radius minus P₅(v) through degree five returned zero. Positive odd difference gives the radial interval room. Tangency at the seam and its derivative remove translations and tilt, and the sixth coefficient rules out axial rotations.

## 外场、谱与形变

### 7. O1–O3, static scattering and two directions

Uniform polynomial multiplier convergence and nonzero real-frequency flux give the required truncated inverse by compact perturbation. The two static solutions are positive in their respective halves, and the cubic corner barrier has leading Laplacian 2(a+u). The first angular variation is the transverse incident derivative. The separated-ball returns give O(1/R) and the center return gives O(b) constant plus O(b²) nonconstant. The determinant on opposite arcs is at least b|μ| in scaled data, and division by the Frobenius bound gives (O.6).

### 8. O4, attachments and complete low spectrum

Tree attachments preserve the disk faces. Finite joining segments have zero H¹ capacity by the stated logarithmic cutoff. Compact trace and Gårding bounds then give exterior convergence on a common collar. Interior min-max recovery uses compact tests and zero extensions. Projection to the three ground states preserves the dihedral representation. The invariant line is the simple ground state so the plane has one repeated eigenvalue. The endpoint signs permit tuning.

### 9. O5–O6, (O.7)–(O.8)

Parity isolates the two lines. Local Cauchy uniqueness excludes proportional squared normal derivatives, so the two controls exist. The localized ninth jet changes the C⁶ mixed norms by O(δ³), explaining why the direct 2λc term dominates. The Baire argument on the countable interior charts can use independent one-jets and their J copies, with the retuning on the buried wall only.

### 10. O8, real pressure rank and Hadamard formula

At an equal cluster energy minus mass kills the moving-frame terms, and an open-set relation of the three products would force a constant ratio. Half-room positivity and the rotated odd mode yield noncoincident zeros of the even and odd conormals. The orthogonality conditions for an extension of h precede its use. Green's identity with the fixed lift gives the negative sign in (O.12). The two rank improvements use distinct parity constraints. Only the cluster differentiation mechanism is needed in U.

### 11. P1–P2, (P.1)–(P.7)

Distinct weighted moments are independent. The displacement derivative size δ^(m−4) permits the stated parameter disk, where variation of the form on the old state is O(δ²) in dual energy. Cauchy estimates and inner dilation give δ^(2−l+j(m−4)) up to logarithms. The Eulerian subtractions reproduce the boundary traces including the one-half second coefficient. Only m=6,j=2 can survive beyond the linear response.

### 12. P3–P4, (P.8)–(P.11)

The degree 2−m denominator and the cubic trace fix both signs. The residual after lifting is square integrable. The inner constant is −mπ/2 and both face contributions have the same sign. The moment of order m kills the singular δ⁻² term and the next surviving one gives (P.3). The scaled quadratic profile has unique finite energy by log-strip Poincaré, so both its reality and the varying-baseline limit follow. Projection removes the quadratic term and gives (P.4).

### 13. D4, R2 and R4

The first positive degree-one root is simple and lies strictly between π and 3π/2, with higher angular levels separated by the Rayleigh potential. The flux products at the ball scale by r_*²a². Spectral convergence here needs compact-interior recovery and weak support, supplied in the later uses. Contour bounds and differentiation of the restricted form keep errors proportional to the split cluster distance, giving the uniform contraction after choosing independent controls.

## 接缝的低阶方程

### 14. F1–F2

For Q, p=−u flips both the linear term of T and the conormal conversion. Without exchange symmetry all even sector frequencies occur, with separate lifts. The high central eigenvalue and the separated ball give the full three-dimensional cluster. Rotation leaves one line and a two-dimensional plane. Two rotational controls restore those levels. Four allowed matrix entries have independent wall products on a latitude annulus. This is a preliminary geometry only.

### 15. F3

In the disconnected geometry the leading complex scalar times a real static field stays bounded after the mean/first-harmonic matrix T_b. The O(b) perturbation of the local static inverse survives its condition number O(1/b). At fixed b the weak-limit comparison for arbitrary bounded collar inputs gains strong local energy by cancellation of identical sources on the collar. Shrinking the tube after fixing b suffices.

### 16. F4, (F.4)–(F.6)

Bessel bounds give j₁<4<2j₀. Transverse disk Poincaré absorbs the weighted tube term with α′<j₀ and small-volume Sobolev absorbs the mass. The order-one lift is regular on the axis and has four transverse variables. Positive data on the pole cut and the downstream spectral gap allow comparison. Harnack chains cost powers of η, absorbed by β>j₁/ϑ. Sector lower barrier and boundary decay bound the normalized local energy. These estimates are only needed for the initial neck geometry.

### 17. F5–F6

The interior tests pair invertibly with the whole triplet. Energy inversion on its complement uses both spectral gaps. Testing the bordered solutions gives the symmetric matrix and differentiating with fixed moments gives (F.8). The square of the local small amplitude bounds the end motion, while 2α>β controls the large normalization. Real shifts rotate the data as well as the graphs. The trigonometric maximum estimate then permits complex shifts of size c/M. The two true exterior components are treated as a real system.

### 18. G1–G3

Checking a displacement on both arms gives +F for the exterior Dirichlet data and −F in the chamber. End retuning costs the square of the small unnormalized flux and δ². The adjoint trace estimate requires only L² data on the thin annulus. The second-degree inner constant equals −π. The fourth sine terms of opposite signs cancel for paired controls. Adding the two responses gives 16/π with the mean c and the specified basis velocity.

### 19. W1–W2

Projection of (W.2) gives ωY′+ω′Y/3. Orthogonality with the integrable weight |ω|^(−2/3) fixes μ with positive denominator. Endpoint factoring gives (W.4), regular at both simple zeros. The reflected complex conjugation, integral bounds and two differentiations give the N³ cost in a smaller strip.

### 20. W3–W4

The Fourier sum loses at most (N′)^(k₀+1) against δ^(1/2)N⁵, covered by D₀. The high tail is from the new physical solution. With N′/N growing only logarithmically, the recurrence successively improves each fixed power and all fixed real graph norms are summable. Reflection leaves d_Q as a new equation. This first iteration alone gives only leading order.

### 21. B1–B3

At the arc pole exchange kills the fourth sine. Differentiating the radial solutions gives −1/(2(l+1)) at the arc, and the two singularities have distinct inverse-square and logarithmic leading orders. This produces independent speeds on one side. Subtracting the localized disk kernel leaves an H⁻¹ source in two dimensions. Inward rounding allows zero-extension convergence, also for differentiated forms on fixed supports. The divided difference in (B.4) is taken at the same shape, and the potential difference divided by ε² tends to one.

### 22. B4

Ordered meridian graphs and the annular opening preserve the single crossing and the two cores. Positivity on the newly opened arc gives convex averages of the corner ratios with leading coefficient included in the weights. At fixed ε the pole continuity permits taking ℓ sufficiently small without a transmission lower bound. The product selection keeps the full prototype cluster tuned.

### 23. H1–H3

The P,U sign convention and the halves of Y,D in A,B₁ eliminate the leading coupling. Direct calculation of the degree-six trace of d sin4φ gives ±4kd canceled by the cosine in (H.4). In the singular pairing the lower terms cancel by exchange parity and endpoint vanishing. The remaining constant is −2π and the two highest operator inversions give the coefficient 1/192.

### 24. H4–H5

Products of derivative orders +1,+3,+5 with −5,−3,−1 give (H.7) and (H.8). At endpoint zeros of D the surviving transverse factor is 6/24−1/18=7/36. Two independent second derivatives set the compatibility conditions. The remaining odd integrand has a periodic even primitive, and the discarded discrepancy terms are quadratic plus the controlled Fourier tails. The nonresonant fifth degree follows by uniqueness.

### 25. C2

For the stated m, an integral γ is odd, so there is no even Taylor monomial of power γ. Taylor subtraction to q>γ controls each derivative by an integrable t^(q−1−γ). The singular homogeneous term cannot extend evenly with q derivatives. Equality of the two endpoint primitives is exactly the specified finite-part condition.

## 高阶消元与迭代

### 26. J1–J3

Changing the sixth sine at fixed leading term reverses its center sign. The spherical multiplier variation acts only on degree zero, so it contributes a static constant-input multiple, not a new angular direction. With a fixed small cell, co-normalized static and Poisson solutions have bounded local energies before the tiny passage is fixed. The antisymmetric fourth response cancels on the two rays. At degree six the linear terms have opposite signs while the quadratic transmission at scale σ is the same real multiple. Taking the four-dimensional self-map after fixing ε,σ and the jet cutoff preserves all required margins.

### 27. J4–J5

The absolute logarithmic moment requires the additional −log δ amplitude. At order s⁻¹ in the fourth response the two products are equal. At −2 in the sixth test the possible log would pair at power zero with an arbitrary leading homogeneous datum, which the integrable Green identity excludes. The lower inner responses and the cylinder normalization −3π enter before the basis addition. Projection of (J.13) gives γ=1/3.

### 28. J6 and the exact finite-sum check

The p reflection changes the s⁻¹ sign on I only. An independent calculation using Δ(r^n e^{ilφ})=(n²−l²)r^(n−2)e^{ilφ} in verify_polar.py returned a₁₂−a₀₃=14/15, a₁₄−a₀₃=−472/15. The transport identities give ℓ₂=2ℓ₀ and ℓ₄=5ℓ₂/4. Thus the period is (14−590)/15 times ℓ₀, equal to −192ℓ₀/5. The physical scaling divisor is 2^(5/2).

### 29. J7–J8

The commutator is 4ωF‴+6ω′F″−2ωF′. Moving the first part onto F′ gives leading −20x⁻³. On D the contributions −150+175/3−300−20 give −1235/3. Compact tests followed by approximation with sin⁴ factors preserve both endpoint conditions. The tenth test uses both individual exterior responses and the b²-suppressed sixth coefficient. The jet cutoff is O(δ) through six radial derivatives. The threshold and quadratic iteration follow with the remaining constants fixed before b.

### 30. K1–K2

The Gram convention respects the exchange parity of the sine term even for the nonpolynomial recurrence. If rows vanish, a reflected regular solution removes the resonant source and odd degrees have no kernel. Two factors sin(lπ/4) cancel in β_l and physical scaling leaves b². The finite-part Taylor cutoff introduces powers δ^(j+1−l) with logarithms, canceled by the finite Gram duals without disturbing the prescribed jets.

### 31. K3–K4

The Green extraction includes the actual s_i(ε) lower limit and the inner constant, removing just −mπ/2 times the unknown response. Derivatives at fixed coordinates cancel the chart term. The remainder O(s^(1/2)) against speeds of size δ⁻¹ times fixed logs gives δ^(1/3). In the high-pulse case angular estimates on the form derivative give the strong version. Rescaling by an inverse power of the finite graph bound D normalizes derivatives, and transverse estimates require no inverse power of the suppressed angular coefficient.

### 32. L1–L2

At relative order five there is no product with the relative-four log because no first correction exists. Reflection on I contributes (−1)^j, and the other ratio is τ_m by exchange. The m−2 inner terms and the indicated high-jet inner terms cancel by opposite parity. Direct inversion of the two frequency divisors at order three and the three at order five gives a_m=−m/((m−3)(m−1)), b_m=2m/(3(m−1)). Their combination 4γ_m+6+b_m/a_m is 16/3. Independent polar substitution for m=6,8,...,24 also matched these coefficients.

### 33. L3–L6

The regularity obstruction is one finite part for non-even γ and is two endpoint Taylor coefficients when γ is even. The two leading compact-test powers in (L.6),(L.8) differ by 5/3. In the endpoint case an interior test handles the additional period. Substitution into (L.9) removes R_k and leaves the individual change (L.10), compensated with the factor b². The free V in (L.12) cancels from (L.13) while leaving (L.14). Division by β_m in this second construction requires fixed positive b. Angular differentiation, Taylor subtraction, projection and finite integrations incur fixed powers at each fixed grade.

### 34. M1 and accompanying order-fourteen code

Independent symbolic verification in verify_coefficients.py returned (X²+X)/405 for 32T10, zero at the intervening resonance, and 64/9009+244X/45045−4X²/1287 for 128T14. The monic commutator contributes −(4h+2)h(h+1). Testing the model transport gives the factor −17/9 after adding the second derivative, and (4h+2)17/9−2(h+3)+2/3=358/27. The three powers are linearly independent. The subsequent grade-ten compensation acts through β₁₀, leaving the pivot at b=0.

### 35. M2–M3

For the scaled annuli the nonlinear tail starts at σ^(m−6) times logs. The surviving lower changes are equal for m divisible by four and cancel in their difference. The d_i density adds −4m d_iY before division by mπ/2. The corrected two-sector matrices are nonsingular. The direct T14 slope is 1/26−1/6=−5/39. The product choices and true positive weighted averages are made in the correct order, followed by the fixed normalized exterior comparison. At fixed n, the high-frequency estimate absorbs polynomial losses by taking the initial power sufficiently large.

### 36. N1–N2

The auxiliary affine map uses actual baseline data. Its new entry can have an earlier response only at m−2 when m is divisible by four. At m≡2 mod 4 the relative-third term at m−2 cancels even before matching d. The possible direct jets are those in (K.3). Relative orders through five use field degrees at most seven and graph jets through six. Thus the differential of the extra term needs the individual responses through degree six.

### 37. N3

A pulse of size ε^(m−6) has gradient size ε^(m−7) times logs, permitting the large complex disk at fixed geometry. The perturbation of the forms on the unperturbed modes has energy-dual size O(ε²). Inner extraction and Cauchy bounds give ε^(2m−12−l) times logs for quadratic and later terms. At m≥14 this suffices. Interpolation at spacing ε^(1/12) on a fixed input ball gives the stated second-derivative loss ε^(−1/6). No product of two changed leading inputs survives in the affected trace row.

### 38. N4–N6

In (N.7) the low response is differentiated before replacement and determined by the solve through ten. Later grades have minimum moment seven. For σ(L′+4)<1/6 the derivative error is absorbed until the stopping index, while A/3>P puts the initial error below threshold. Aσ>1 forces arbitrarily many steps. The summed graph has polynomial high bounds and C^(m−7) cost O(ε times logs), permitting the fixed-grade final solve. Increasing controlled orders and geometric allocations preserve each older pivot. Only seam jets are forced on this triplet geometry.

## 解析图与延拓

### 39. S2

The tubular defining-function quotient is smooth because the prescribed six transverse coefficients cancel. Convolution preserves the rotational symmetry when used in V, and convergence in analytic cap charts follows by displacing the Gaussian contour locally. The regularized radial square roots have nonzero selected branches at real points away from the seam, and errors in the collar are exponentially flat. Formula (S3) is exact there. The separate-wall pullbacks differentiate without differentiating a rough inverse graph.

### 40. S3–S4

The angular exponent is dominated by the radial damping when B≥4. Subtraction of the monomial on small radial disks permits fixed derivatives, and the Fourier sum requires B(r−k)>L+1. The positive Gram matrix gives the two half-line moments. Dyadic decay makes the changed form O(δ²) on the large amplitude disk. The full moving chart rather than a fixed inner geometry is needed for (S13). For the P4 limit the weight s⁻⁸|χ(s)| is integrable.

### 41. V1–V2

The reference surface is rotational with a smooth continuation. Flat finite-mode end patterns preserve the jets. A real shift rotates both test moments and data, and small complex shifts only require a bounded inverse of the prescribed forms. Half-line dual moments with logs are invertible. Transforming the actual speed at fixed meridian coordinate subtracts h_s times its tangential component, leaving the prescribed term plus (V.2). This flat error beats any finite singular order at polynomial angular cost.

### 42. V3–V4

With D₀>6 and σ<1/4 the bandwidth times the square root of the pulse scale tends to zero. Thus the absolute angular sums in the sector and on the compact remainder converge. The high pulse costs ε^(m−8) times logs in the quadratic weighted norm. The flat reparametrization is inverted only in a smaller sector. The real seed approximation keeps L fixed, and its witness is larger than the exponentially small tube changes. Tangency on a patch would extend and the seam eliminates all axes except the witnessed one.

## 固定领圈与小孔传递

### 43. Collar supplement N1 and G2

The outgoing spherical identity gives the sign, modulus and growth of the logarithmic derivative. Zero-trace source estimates and bilinear Green symmetry yield the L² transposition bound. Odd reflection in one face makes the other C^(1,1) by orthogonality. Traces extended by zero are legitimate for the actual chamber trace using the zero buried side. The auxiliary Robin problem on a connected room is Fredholm with zero kernel by coercivity and Cauchy uniqueness. The two g components pair bilinearly in V, so the minus imaginary trace is the nonnegative quadratic loss.

### 44. Z1–Z2

Only the cluster and local regularity arguments of Z1 are imported. The full reservoir is supplied later by U3. Smooth compact controls, the uniform contour and converging frames give a uniform restoring derivative. Flattening costs small C¹ with bounded second derivatives. The layer has a uniform vertical Poincaré estimate from the zero face, and the remote kernel construction uses transposition at smooth patches and right-angle H² at the rim. Cauchy uniqueness gives scalar density on each receiving subdisk.

### 45. Z3

The strictly positive kernel vector permits a positive decomposition after a real right inverse. Finite quadrature precedes the choices of tube radii. A product joining two disks can first be contracted in collars and then connected by one narrow interior tube, with independent local point moves. Thin-volume compactness leaves the layer gap. The local singularity is in L^(6/5) in volume and the remote observation kernel is continuous. The diagonal H¹ estimate and surface L⁴ trace cost η⁻¹ times the L² trace squared, hence each passive mouth receives O(η³) of normalized mass.

### 46. Z4

The screen trace condition passes away from the shrinking disks, with capacity-zero rim curves. Complementary projection removes both isolated reservoir modes, and the sign of the right side in (Z6) is negative. Localized negative-energy extension, including its cutoff correction, gives two copies of |D| plus an L²-bounded remainder at fixed layout. Rescaling the inverse by a_i and the area by a_i² explains the cubic window weights. The observation uses the full normalized mode, with no uncontrolled residual divided by a vanishing transmission rate.

### 47. Z5

Positive-thickness steps inside the screened room give compact-interior recovery. The fluid strip replaces the many tube sections by a disk and the stepped product joins two balls along one disk at each end. The extra volume vanishes at fixed layout. Lipschitz graph smoothing by a transverse flow preserves topology. Each successive retuning and conormal error is chosen after the fixed window normalization. The optional path-length estimate uses the vanishing clearance and is not needed in U.

### 48. Z6

Orthogonality follows by testing the homogeneous equation with both complete modes. The sign of the radiation pairing matches the common normal. Zero extensions into the fixed housing and the full gap give a contradiction to a normalized nonzero limit in the orthogonal complement. Two test pairings recover coefficients (1,i) in the weighted normalization. In U the Robin argument is separate and needs no uniform bound on the real parts. No fixed-template exclusion of zero is used.

## U 内室二重谱与全暴露面逼近

### 49. U1–U2, large template

Radius twelve and a sufficiently large fixed separation allow the O(1/R) two-obstacle return estimate. Axial translation preserves e^{iz}, and the background has nonzero Im(C̄D_z). Inserting the center and then taking the connected-tube limit uses the exterior estimate alone. The second field is local on the unopened cell. Its two positive meridian factors have convex kernel ratios and a uniform coercive inverse. There is no spectral assertion about Q⁰. In the local iteration arc values stay fixed up to the basis, the adjoint is nonresonant, and the graph supports are common. The resulting w is local and has matching jets only.

### 50. U3

The four independent homogeneous quadratic products on an open cone let one raise just the odd line while keeping the even block equal to I. A three-control minor persists by continuity. The equal-length directions at azimuths 0,±2π/3 contain zero strictly inside the triangle and J preserves their two components. The flattening and retuning leave a fixed doublet separated from all other eigenvalues. Three radius π+1/4 test balls fit in a radius-twelve housing, for example with centers on one in-plane diameter separated by 7.

### 51. U4

The target must be compatible on the overlapping observation regions. In (U.4) the adjoint has L v=b₀1_V and negative distributional Dirichlet data on K_a. Smoothing the functional away from the disk gives local homogeneous estimates, and annihilation supplies the other zero Cauchy datum. Connectedness forces v=0 on the remainder. The prescribed w near the closed vertex region and matching h on the overlap permit the finite normal Taylor correction elsewhere. High-order vanishing permits compact support approximation of LΨ in H^q. This proves the needed simultaneous closure. J averaging commutes with both observations. The cutoff to g costs only fixed powers of a⁻¹ against a flat difference.

### 52. U5

Point kernels are norm-continuous into both L²(V_a) and C^s(K_a) by inverse duality and local regularity on separated sets. Positive decomposition precedes quadrature and the choice of distinct paired sites. Each large disk is symmetric with mirrored halves. The connecting arc can lie in the symmetry plane while the site diameter is perpendicular to its fixed diameter. Mirrored disk isotopies, web and smoothing leave the control patches clear.

### 53. U6

The estimate on passive mouth masses in Z3 uses no choice of observation norm. Fix the finite layout, then tube radius, then weights via r_i³=b_i/(c_*m_i), then openings. Projection removes the whole isolated reservoir cluster. The separated layer and odd gap keep the complete adjacent gaps open. At fixed α=ε³ smooth the screens and web with errors o(α) in the chosen observations by local convergence. This yields (U.7), the geometric assertions and O(α) local energy for the initial unnormalized modes.

### 54. U7

The bordered problem uses two interior tests and the three entries of the even symmetric matrix. Its uniform bound follows from the complete gaps. On the local support each unnormalized test mode has energy O(α), so (F.8) integrated along the fixed-control change gives O(α²‖H‖) in the matrix. Restoring parameters obey (U.9). Division by α in the distant forcing still gives a bounded change. Remote pressures are controlled on common unchanged collars. Undoing the sign and basis gives precisely T_b^−1 B T_b e/α.

### 55. U8–U9

The cutoff shift is confined to the finite-angular-band chart and never rotates a port or an interior test. Analytic variation of the energy forms costs O(c) for shifts c/M. Local extraction gives the required tails. For a requested s first fix a truncation degree above s+2 in the continuity estimate, then raise n so n−5 covers the needed fixed graph orders. Caccioppoli on V_a controls energy on r<7a/8. Finite matching removes logs, so differentiated annular remainders give convergence on r≤3a/4. This overlaps r≥a/2 and yields a closed-face estimate. The choice of the (U.7) error follows the starting bandwidth.

### 56. U10

Only the positive reference and a short signed continuation need rotational analytic approximation. The retuning remains buried. Common truncation of both scalars preserves the signed jets and U8 acts inside the smaller band-limited collar. The nonrotation witness and each strict C^s tolerance persist by the fixed-member iteration and increasing grade. Bi-Lipschitz continuity and energy convergence of the initial unnormalized frames give (U.13) after the small basis changes. Compact-interior inclusion and vanishing extra volume can be imposed on a finite exhaustion.

### 57. U11–U12

Subtracting each zero-trace comparison mode makes the data −f_i. With pairing conjugate-linear in the first entry, the imaginary part gives the sum of positive H forms bounded by d_j times trace length and hence (U.14). For U_A orthogonality removes both conormals. The pulled-back exterior maps converge, and the mass term is compact relative to H^(1/2) traces, giving (U.15) with the outgoing sign. A normalized violating subsequence would have zero far field and trace, then vanish on S by the gap and on Ω by both orthogonality conditions. The gradient inequality excludes it. The two independent test pairings give (a₁,a₂)→(1,i), and α_j times the L² length of the real phase projection tends uniformly to the norm of (cos φ,−sin φ), namely one. Reflection gives convergence for the other physical far field. No exact equality is inferred.

## Y 完整角向曲线的同步校正

### 58. Y1–Y2

For Y the field on the chamber side is minus W_Q of (U.8). On the zero wall the weight contributes only multiplication of the derivative. The radial coordinate s and the damping σ refer to the fixed rotational surface. For real shifts the angular map agrees on each side with its own shifted parameter. Extending the meridian displacements with their separate angular arguments therefore does not evaluate the buried wall at complex angles. Small local changes of forms and fixed frame tests permit analytic continuation to the stated shift lines. The line L² norms see cosh(2νl), equivalent to the weights in (Y.4).

### 59. Y3

The leading field derivative is 2sc, and the degree-four particular contributes −s³L₀c/6. The fourth cosine has zero first normal derivative on the tangent rays. The real-shift Taylor expansion can be taken arbitrarily long before applying the two-constants estimate on an interior strip with reserved positive margin. This proves (Y.6) without analyticity of c. The determinant of the radial quadratic variation is −ω′(s²−R²)/12. Taylor expansion in angular difference about the observation gives (Y.9) with the separate value error. The lower bounds on ω²+λ² persist by C² closeness.

### 60. Y4

At a fixed zero of the velocity the variation of the normal is tangent and the gradient is normal. Thus the signed variation of the jump is the negative sum of the two outward maps, with the reflected exterior contribution. The two same-face half-space derivatives have coefficient 1/(2π) each. Differentiating the image-subtracted kernel on the opposite ray gives 6Rs/(2π) with exponent −5/2. Periodization preserves this sign.

### 61. Y5

Double odd reflection starts at degree two and gives a 5/2 decay exponent in three-dimensional gradient norm. The fixed-ratio perturbation gives 9/4. Conormal point evaluation from a ball of radius a consequently costs a^(−3/2) min(1,R/a)^(3/4). Weighted angular derivative systems retain this decay. Extending the evaluation by local homogeneous replacement on zero-wall tests and using the transpose global inverse gives the product D_ℓ ℓ⁻³. Distant control and multiplier terms carry the product edge gain (Rs)^(3/4), including for the bordered chamber.

### 62. Y6

Taking the same shifts in the comparison charts leaves O(a²) coefficient differences to a rotational representative and O(a) to the flat pullback on scaled patches. The annulus sum converges since both exponents are below three. Cutoff commutators are at fixed distance and have the two evaluation gains. Near the diagonal the distant part of one-functional comparison uses the scaled-local-dual gain (R/a)^(9/4), sufficient for exponent two. Freezing the local half-space yields an even homogeneous principal kernel; comparison of the errors costs R^(a₀−1)ℓ⁻². Oddness of the deleted linear datum in tangent-normal coordinates rules out a surviving tangential derivative. The rotational sine integral vanishes by change of real angle before continuation.

### 63. Y7

For unshifted Gaussian columns the odd column gives the second row. With x=t² the Laplace weights obey g′=−f and g′/f′ is the inverse mean of z. Its strict increase gives a nonzero ordered determinant against 1,f,g. At k=0 one subtracts the constant g(1) against the zero-mean columns, with a dominated log difference. At infinity x=kt gives two even columns with strictly increasing g/f and nonzero odd moment. The sixth-degree subtractions vanish under this scaling. Uniform exponential bounds with d small justify continuity at both ends and hence a uniformly bounded inverse in the scaled columns.

### 64. Y8–Y9

Each velocity has a zero at its own radius and order sixteen at the other readings. On the real arm the profile and e^(−d|l|s) absorb any fixed derivative loss, giving the tail from minimizing c√(R/s)+d|l|s. On the tangent disk the flat coordinate errors are smaller than Re u, and reserving angular decay gives an exponential in |l||u|². Inversion uses Cauchy disks of radius comparable to |u|², with no left half-plane sector after Y.

### 65. Y10

In (Y.21) the transverse decomposition has a bounded linear minimum-square-norm selection. For (Y.23) the primitive is applied to odd data, and the two parts recover Kf through λ²/(λ²+ω²) and ω²/(λ²+ω²). Zero frequency of the derivative requires no inversion. The KλB term costs τ‖B‖ in u₁, so τ(1+|log τ|) can be made small first. Fourier convolution after J_K^−1 or D_K^−1 loses at most one weight power for the frequency shift. The constant source at the diagonal is exactly parallel to P because the tangent metrics coincide.

### 66. Y11

Moving the unwrapped q line multiplies the shifted input by the factor (Y.25). The two copies normalize a=1/π times the power kernel. The constant, (s²−R²)/2 and angular Q terms produce J_K/K, R and −i sgn(l)∂_k m_k respectively before imposing the moments. They give exactly u₀, Rλu₁, ωD_Ku₂ in the projected variables. At l=0 the last term is zero. For the two remote flat terms the scaled distance is ≥1/τ. After the zero-mean subtraction the derivative estimate uses 1/(2/τ+t)≤τ and the bounded function x(1+|log x|)e^(−cx), giving O(τ) uniformly even at low positive k.

### 67. Y12

The support length is at most C min(K,L) after weighting, while ten angular integrations gain (1+kh)^−10, h=L/K. Below h=1 the linear vanishing is essential. For j=0 one also removes the odd radial linear contribution on even shells below K/⟨k⟩. For j=1,2,3 summation gives O(1), O(K(1+|log τ|)), O(KR). At k<1 the complete rotational cancellation permits e^{ilq}−1, gaining kL/K. It is exact at zero. Distant translates have the Rs gain only for the complete reflected kernels. These facts give (Y.27).

### 68. Y13

A difference of the observation constants could produce a first-order term if the two outward principal kernels were separated. Their identical tangent symbol removes it exactly under det(P,·). The remainder is integrable after using the zero of the profile. With τ fixed the linear and radial comparison errors and Y3 remainders cost o(K) or are controlled after D_K^−1. The remaining quadratic angular coefficient is −3λ and contributes the stated logarithmic B term. Continuity is in the current projected derivative, avoiding an unbounded change of output projections.

### 69. Y14, finite-list inverse

Near an old reading the six angular integrations for cross terms cost at most ℓ⁻⁹ against a zero of order sixteen. Simultaneous angular derivatives absorb the Sobolev convolution weights. The new-to-old operator costs R^(2+3/4) from source pressure, width, and edge gain. In the other direction R^(3/4) is divided by R for the reading and by K for the transverse component. The product is R^(3/2), allowing block substitution. Old-to-old convergence follows from fixed separation and flatness of old profiles at zero.

### 70. Y14, modified basis and scalar

At the matched starting field det(c,cX)=0. For the next moment, |ω|^(−2/3)(ωY′+ω′Y/3) is the signed derivative of |ω|^(1/3)Y, with zero endpoint values. The dyadic bulk bound for height H₀ is δ^(3/2)H₀. After j>k₀+2 simultaneous differentiations, summing angular characters permits the integrable weight in (Y.28). The data norm p absorbs the profile losses. Thus an O(R^(−5/4)) line correction changes the scalar by at most O(R^(1/4)), preserving the needed margin. The neighborhoods use fixed finitely many derivatives with polynomial radius costs.

### 71. Y15

The decrease of width at each step is ≥c/N, permitting polynomial losses at the next width. The real restoring parameters are held common under reparametrization. Central velocities supported inside a fraction of the smallest radius see at least s^(3/4) in the distant kernel; integration against a δ⁻¹ profile suffices for (Y.31). On the remaining part the profile is exponentially small. In the auxiliary tail estimate R√N≥N^(1/4) for N≥R^(−4), so the line tails beat every fixed power and exp(−c log²N). Truncating the directions as well as the graph for this estimate allows the differentiated real seam bounds. Actual line equations remain untruncated.

### 72. Y16

Inverting the current projected derivative yields exact cancellation of the unprojected first variation because the projections are jointly invertible on each line. The response of H₀ is subtracted on every row and H₁ replaces the bare basis direction only once. The denominator in the scalar equation survives truncation. The remaining principal solves have zero basis speed. Angular exponents precede D₀; derivative errors and the central effect can be made O(N⁻⁴ E_*). The Taylor bound is applied on the next narrower width to the common retuned graph. This gives (Y.33) and summability in each fixed norm.

### 73. Y17

For fixed readings, a pulse of bandwidth O(ε^(−σ₁) times logs), σ₁<1/4, leaves shifted first derivatives O(ε^(m−7) times logs) and has rapidly small local changes at every observation. Inverse differentiation gives the required comparison in separated variables. The derivative of the added affine term applied to H_i uses individual low responses but has no degree-two component. After selecting σ₁ and A in order the enlarged intermediate recurrence yields the stopping error, and the final finite iteration preserves the list. Increasing derivative tolerances and summable width losses give all orders.

### 74. Y18

Each insertion begins with a fixed all-order geometry and positive width margin, so (Y.6) beats the polynomial threshold at N_in=ceil(R⁻⁴). Increases of the retained grade protect the specified finite norms. Summable changes preserve the fixed-member clearances, spectrum, frame and analytic open patch witness. Each fixed circle survives by convergence on the open face, and the common reference s makes its image a single angular graph. The radius rule implies summability. Smallness choices can be imposed separately for each member of U, retaining (U.13)–(U.16). The scalar product example concerns only a bounded holomorphic function.

### 75. Y19

For |Im θ|≤c′ Re u a fixed fraction of damping remains since Re s≥Re u/2 and σ is exponentially flat. Factoring (1+|l|)⁻² costs 2(J+6) powers of |u|⁻¹. The remaining radial sup costs the corresponding power of R⁻¹, independently of l. This gives absolute summability of the suprema and the required truncation property. Each Cauchy derivative costs two more powers on a smaller tangent disk. Arbitrarily high fixed weights are imposed on the flat circle terms only. The pre-Y sector is used only for the separate V terms.

## PD 压力延拓与零点密度

### 76. PD1–PD2

Reflection swaps the two meridian coordinates relative to E. The new Y=0 chart has E on the + side, Q on the − side, and both real walls are represented with first jets zero. The cylindrical weights are ρ,ρ,ρ⁻¹. On the support of the deformation Re Z is comparable to t and |Z|≤C(t+δ). For p=2, δ²/t tends to zero; for p=3 it is κ². Thus one has disks in both variables of radius c′t using the asserted angular width in PD.1. Cauchy bounds give (PD.5). No buried argument is complex.

### 77. PD3

The symmetric transformed constant matrix has first entry b(1+h²)/d and off diagonal −bh. Its Hermitian part has the displayed real entries. Weighting by diag(|d|,1,1) keeps J_f^−t times this weight bounded, and the off-diagonal real error is small because |Re λ|(1+|f_X|)=O(c₀). The worst weighted coefficient terms are δ^(p+1)/t²=κ^(p+1) and Lδ²/t≤Lκ². Choosing L before κ controls them. The real mass is bounded and can be absorbed in the unchanged Y-direction by small-box Poincaré. The ordinary inverse loses only a polynomial in 1/t.

### 78. PD4

The fixed lift has the correct four real traces since the deformation is tangential on Y=0. Inverting the coercive form gives the unique transformed real field and its holomorphic continuation. Local normal recovery and scaled difference quotients cost fixed powers; point evaluation follows by smooth approximation. At the measurement ∂_Y u=0 and ∂_Y a=σ, so σ∂_Y W times the positive continued metric factor is precisely the common-direction pressure. Overlapping rectangles meet on the positive axis. Taking t=Re z covers the exponent (p+1)/2 and gives a uniform polynomial bound, also after finitely many angular derivatives.

### 79. PD5

Near either imaginary ray Re(w^(5/4)) is negative of order |w|^(5/4). Away from those rays Re w controls |w|. The resulting map enters both stated regions with a regular increasing positive-axis parameter. Multiplying by w^N bounds the continued discrepancies. Center evaluation after removal of finitely many factors gives (PD.6) with the correct multiplicity and power one. Analyticity on the open connected face propagates the separate meridian identities. A fixed nonzero analytic angular slice leaves only finitely many identity meridians. Dividing by the first nonzero angular order there, using uniform derivative bounds, gives uniform center estimates on a finite cover.

### 80. PD6

The two real meridian conditions concern the same fixed modes. Zero traces give H¹ gluing and common-direction equality gives cancellation of the two outward boundary terms on the interface. The edge lies on the physical boundary. Exterior uniqueness and M invariance of the incident wave give the actual matching far fields. Scaling and rotation have the stated k⁻¹ far-field factor.

### 81. Wd2 and its use in YC3

The full strip interpolation statement is conditional on a fixed angular strip and its own sector. Only its logarithmic radial rectangle estimate is used in YC3. At each real angle a V-sector bound for a fixed angular derivative costs at worst a fixed inverse power by the c√|u| angular margin. The positive harmonic weight of the base on the smaller rectangle beats that power when the real Taylor degree is increased. Neither the Wd1 fixed strip nor a wide complex sector for the full post-Y graph is needed.

## YC 插值代价与残差

### 82. YC1–YC2

The finite real and analytic velocity norms control the bordered and exterior states, the lifts and the coefficient differences. With δ=κ√t the PD coercivity estimate is uniform modulo fixed powers of t⁻¹. The difference of inverses uses the same estimates on each solution and the difference of forms. Since the coordinate error is O(|s|³), composition takes place within disks of radius c|s|² on a smaller common disk. This proves a polynomial estimate for both the two real derivatives and finite differences. NC1 by itself is weaker than these hypotheses.

### 83. YC3, input bounds on the Y geometry

For the V contribution use the radial rectangle argument separately at real angles and on its fixed angular derivatives. In particular at real θ the cubic bound holds for the value and first angular derivative. The second angular derivative on a reduced strip is O(|u|) from the quadratic sector bound and two Cauchy losses of |u|^1/2. Taylor expansion in angles of size c Re u therefore preserves the cubic bound. For the Y terms one uses Y19 on the smaller angular strip with the chosen inverse powers. The coordinate change is exponentially flat throughout and its inverse uses |u|² disks. Increasing finite weights for the flat terms and higher real derivative tolerances for V permits the required summable allocations. No all-geometry uniformity is implied.

### 84. YC3, (YC.8)–(YC.9)

The endpoint Taylor polynomials in the PD2 chart vanish on both axes. The proposed lift has the correct boundary values. Its polynomial residual is d times the undeformed residual evaluated at (Zλ,Y) by the divergence-form change of variables. Orders ≤N−2 vanish; the deformed radius is O(√t), with only fixed derivative losses. The real Taylor remainder has the same bound. Difference estimates use the product difference and inverse identity and do not require log-free intermediate geometries. The two signed derivative polynomials cancel at Y=0 for each endpoint. Taking N large before applying the coordinate composition gives (YC.9), including the single-output assertion.

### 85. YC4

Under w=1/s−D the modulus of (w_j−w_i)/(w_j+w_i) is exactly |R_j−R_i|/(R_j+R_i−2DR_iR_j). Divide s^M ΔF or s^(−a) ΔF by finite products. In a dyadic bin the ratio is ≤2/5 and thus ≤4/9. The last-insertion bound on any finite prefix gives the logarithmic count and the divergent weighted cost implication. Summation of (YC.5) for successive exact cancellations gives (YC.6). For r₀/j the bounded log-denominator change leaves 2/binom(2j,j), of order √j 4^(−j). The lower estimate for unit changes cannot be applied to an unnormalized disappearing residual.

## 外部结果与内部依赖

五项外部定理的检索请求均返回 HTTP 500。按核验流程改用网页原文核对定理陈述和适用条件。其余五项按提交中给出的推导核对。

### Theorem E, O2, supplement N1/G2, U11, PD6

Rellich's lemma for the Helmholtz equation in three dimensions: if an outgoing solution outside a ball satisfies the Sommerfeld radiation condition and has identically zero far-field pattern on the sphere, it is identically zero outside the ball. [Colton, Theorem 3.1](https://library2.msri.org/books/Book47/files/colton.pdf#page=14)

Rellich is applied to the outgoing difference outside a sphere, where both fields have the same incident plane wave. One may take the obstacle in that theorem to be the enclosing ball. Interior unique continuation on the connected common exterior then suffices. No claim is made about a nonradiating incident field itself.

### PD5, analytic continuation on the open face

Analytic boundary regularity for elliptic equations: a solution of the homogeneous Helmholtz equation with zero Dirichlet data on a real analytic boundary patch is real analytic up to the patch, so its normal derivative is real analytic on that patch. [Morrey, §6.6, boundary argument (6.6.24)–(6.6.40), pp. 262–265](https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf)

In analytic coordinates at each open point the scalar uniformly elliptic Helmholtz equation has analytic coefficients and the Dirichlet condition is complementing with analytic zero data. The factorial derivative estimates at the boundary apply on both sides of that patch. Multiplying by the analytic normal preserves analyticity. The cited interior assertion alone would not justify this and no boundary analyticity theorem is used at the rim.

### O4, Z5 and U6, ball topology

The smooth Schoenflies theorem in dimension three: every smoothly embedded two-sphere in Euclidean three-space bounds a smooth three-ball. [UC Davis three-manifold notes, Theorem 2.2 (Schönflies)](https://www.math.ucdavis.edu/~jcs/pubs/notes.pdf#page=3)

The embedded two-sphere to which this is applied is the completed smooth material wall after the buried disk and the opposite face are joined on a common signed C∞ chart. The bounded side is a topological ball. The intermediate screens and the nonsmooth envelope edge are not assumed smooth spheres in this invocation.

### Z1 and U3, flattening the reservoir disks

Local boundary W^{2,p} regularity for the Laplace Dirichlet problem on a C^{1,1} domain: for 1<p<infinity, zero Dirichlet boundary values and L^p right hand side give a W^{2,p} estimate up to that boundary. [Lp continuity of eigenprojections for Dirichlet Laplacians under perturbations of the domain, Theorem 4](https://wrap.warwick.ac.uk/id/eprint/202202/1/1-s2.0-S0022039626005267-main.pdf#page=7)

Use p=4 in three dimensions on the smooth reservoir patches only. Localization supplies a bounded L⁴ right hand side since the preliminary H² estimate controls gradients in L⁶. Uniformity under flattening follows from bounded C^{1,1} coefficients, the local constant half-space estimate and the small leading error in Z1. W^{2,4} yields continuous first derivatives with a positive Hölder exponent.

### Z3, Z5, U5, U6, trace inequality

The Sobolev trace embedding in dimension three maps H^1 of a bounded Lipschitz domain continuously into L^4 of its boundary. [Nittka, Theorem 2.3.10](https://webdoc.sub.gwdg.de/ebook/dissts/Ulm/Nittka2010.pdf#page=23)

With N=3 and p=2 the exponent (N−1)p/(N−p) equals 4. The bound is on the fixed Lipschitz layer, not on a degenerating whole chamber. On a disk of area O(η²), Hölder therefore gives ‖d‖₂²≤Cη‖d‖₄², which is exactly the factor used in the estimate of the passive mouth.

### E, (T1)–(T8), O1, PC2/PC11/PC12 of MT rooms-04, edge-ten.py

The five-jet, tenth obstruction and next-resonance multipliers are derived locally in E and T. The historical comparison labels and script are not hypotheses. The independent recurrence checked (T2)–(T4).

### F–N, C.1, C3, C4 and exact listings

The needed Wronskian hypotheses are provided by F3, W2 and J. The provisional polynomial rule is defined again in K1. Negative-arm jet extensions and moment tables are explicitly constructed in K2 and V2. The two rational checks were independently reproduced. No missing previous existence result is imported.

### S2–S4 and V, edge-sector.md

The regularization, width c√|u|, sector with positive margin beyond π/2 and summable analytic estimates are established in the included charts. The earlier C4 application is not needed for U. The new controls of Y use only tangent disks.

### Z2–Z6, R848 (R2476, Appendix IV), ports-body.md, U2–U11

The relevant small-window mechanism is rederived in Z3–Z5, including its kernel, complementary inverse, trace masses and topological changes. U3 supplies the independent reservoir. No earlier exclusion theorem, earlier housing or quantitative path-length bound is being used to prove U.

### PD1–PD6, pressure-disk.md, YC3 and Wd2 of wide-application.md

PD2–PD4 are contained in the submission and checked directly. The radial harmonic-measure argument of Wd2 is present. The wider uniform angular extension from Wd1 is not needed. The Blaschke estimate is proved with finite products, so no external zero-density result is necessary.

