# Actual axisymmetric spectral return at the critical nodal cutoff

AUTHOR_RESEARCH. RH_MODE=RETHLAS_ONLY. This new packet concerns the specified actual nodal-wall family and its complete restored incidence. It preserves all earlier proofs. No independent verification is claimed here. The original arbitrary-obstacle coefficient-one-plane problem remains unresolved.

## 1. Exact objects and scope

Fix k>0 and d∈S². Put

    c=√(4π), L=2π, s=(−15+√(40L²−375))/4,
    x=(−L+√(L²+4s))/2, y=x+L, a=x/k, b=y/k,
    w0(r)=c sin(kr−x)/(kr), I0=c j0(kr).

The exact arithmetic in `../RESONANT_SCHUR_ADDENDUM.md` proves 0<x<1, y²<56, and that the COMPLETE reference shell Dirichlet eigenspace at k² consists of degree0 and degree3, with dimension8. Its axisymmetric subspace about d has dimension2. That complete proof and its exact rational certificate were read; no exhaustion is assumed from an approximate spectrum.

For n≥0 define

    α_n=(2n+1)i^n−c 1_(n=0),
    v_n(r)=Re(e^(ix)α_n)j_n(kr)+Im(e^(ix)α_n)y_n(kr),
    W_N(r,θ)=Σ_(n≤N) v_n(r)P_n(θ·d).

For positive ε let the two actual whole nodal walls be the small real branches

    w0(r_j+f_j(θ))+εW_N(r_j+f_j(θ),θ)=0,
    r_a=a, r_b=b.                                      (1)

The exact field e^(−ix)(w0+εW_N) is the actual common total field for these two obstacles under the auxiliary incidence (1−ε)I0+εp_N. All its singularities lie at the origin inside both obstacles. The incidence tested for physical return is the COMPLETE

    Iε=(1−ε)I0+ε exp(ikX·d),                          (2)

with its entire infinite plane expansion restored. No equality for(2) is assumed.

R6 `NODAL_FULL_TAIL_RETURN_PROOF.md` and R4 `NODAL_MOVING_CUTOFF_RETURN_PROOF.md`, both read in full, construct the whole real smooth nodal graphs and give uniform fixed-collar estimates. The present new argument computes the actual high-frequency quadratic spectral term, keeps the full axisymmetric complement, and controls its moving-cutoff remainder. It asserts simplicity only in the invariant axisymmetric subspace. Nonaxisymmetric shell eigenfunctions are retained in the full problem and are not claimed absent.

## 2. The complete axisymmetric two-dimensional cluster

Use the fixed-shell form and Riesz construction in R4 Sections3–4, now on the closed subspace of H0¹(Ω0) invariant under rotations fixing d. Radial collar extensions of axisymmetric f commute with these rotations, so the full pullback energy and mass operators, their inverse square roots, and their contour resolvents preserve that subspace. At f=0 the isolated k² cluster in this subspace has rank2, not a selected rank2 truncation of a larger axisymmetric cluster.

The resulting real symmetric matrix L_f has exactly the TWO complete axisymmetric eigenvalues in that spectral window. Its construction uses the whole compact operator and the whole complementary resolvent. It is analytic on one fixed small C¹ graph ball. The matrix inverses, inverse square roots and contour resolvents are norm-convergent power series there; differentiating three times on a smaller ball gives a uniform third derivative. Thus

    tr L_f=2k²+T1[f]+T2[f,f]+O(||f||_(C¹)³),             (3)

where T1,T2 are fixed continuous real multilinear forms. The constant is independent of N.

The uniform third derivative here requires only the fixed C¹ graph norm: the pullback coefficient matrices depend analytically on the first derivative of a bounded-linear collar extension of f. Every differentiated inverse or contour resolvent is a finite sum of products of those uniformly bounded coefficient derivatives and inverses on the same fixed ball. Neither a spectral gap depending on N nor derivatives of order N enter that bound.

One of these two eigenvalues is EXACTLY k² on every nodal graph(1), because w0+εW_N is a nonzero real axisymmetric Dirichlet eigenfunction there. It is nonzero on a fixed interior patch for small ε||W_N||. Consequently

    Λ(ε,N):=tr L_(f_(ε,N))−2k²                         (4)

is exactly the excess over k² of the other axisymmetric eigenvalue, whether or not the two eigenvalues coincide. No choice of a differentiable eigenvector through the double eigenvalue is needed to define this scalar.

The first coefficient is the exact m=0 Hadamard slope

    μ0<0,                                               (5)

independent of N≥6. Indeed it is −B_00/G3 in the notation of the Schur proof, with G3>0 and the normalized B_00 in (165903,165904). The radial row is zero, not removed. Only degrees≤6 enter this first derivative.

## 3. The true nodal displacement and a uniform cubic remainder

Write q_j=w0'(r_j)=c/r_j. For any fixed finite real Helmholtz field v, the nodal displacement for w0+t v has expansion

    f_j(t)=t h_j+t² z_j+O(t³ M³),
    h_j=−v(r_j)/q_j,
    z_j=−[h_j ∂r v(r_j)+(1/2)h_j² w0''(r_j)]/q_j.       (6)

Here the error is in C¹, uniformly whenever |t|M is small, where M bounds a fixed C^4 collar norm of v plus1. To justify uniformity, differentiate the exact equation w0(r_j+f)+t v(r_j+f)=0 three times in t. The denominator w0'(r_j+f)+t v_r(r_j+f) stays bounded away from zero. Product, chain and quotient rules give ||∂t^p f||_(C¹)≤C M^p for p=1,2,3 on |t|M small; one angular derivative requires at most four derivatives of v. Taylor's integral remainder proves(6). The same estimates ensure the nodal graphs exist on this interval. This is a genuine moving-cutoff bound, not fixed-N little-o notation.

More explicitly, taking one angular derivative after the third t derivative uses at most v_(rrrθ), and all additional factors are products of derivatives of f of already bounded orders divided by the same nonzero denominator. Thus C^4 on ONE fixed collar is sufficient for the asserted C¹ third-order remainder; no analytic composition theorem on a finite-regularity Banach space and no N-dependent smooth norm is invoked.

For v=W_N the explicit Bessel/Legendre collar estimates give M_N≤C K^N D_N, D_N=(2N−1)!!. Combining(3),(6) yields

    Λ(ε,N)=ε μ0+ε² Q_N+R_(ε,N),
    |R_(ε,N)|≤C ε³ K^(3N) D_N³.                        (7)

Q_N is the complete quadratic coefficient for the actual nodal path. It includes the second displacement z and the full complementary eigenfunction response. Constants are fixed before N and ε are chosen. The first coefficient is(5).

## 4. Exact second coefficient for high angular inputs

Let ψ(r,θ)=f3(r)Y30(θ), where Y30=√(7/(4π))P3(θ·d), f3 is any nonzero real degree-three radial shell eigenfunction, and

    G3=∫_a^b f3(r)² r² dr>0,
    ρ_j=f3'(r_j)/q_j=r_j f3'(r_j)/c.

Take first v=v_n(r)P_n, with n≥10. Its first spectral matrix on the full reference E is zero: products of degree0 and3 have degree at most6. The first physical correction ψ1 solves (Δ+k²)ψ1=0 in the ENTIRE shell with boundary value

    ψ1(r_j,θ)=ρ_j v_n(r_j)P_n(θ·d)Y30(θ).              (8)

Its angular degrees are n−3,n−1,n+1,n+3. They all lie outside E and are nonresonant. For each degree the radial solution is the exact two-endpoint Bessel solution. This is the whole complementary response for this input, including its entire radial spectral content, not an outgoing exterior replacement or a selected radial mode. Choosing ψ1 orthogonal to E fixes its otherwise possible resonant addition.

For an expansion ψ+tψ1+t²ψ2 and λ=k²+t²λ2+..., the exact second boundary value is

    ψ2(r_j)=−h_j ψ1_r−z_j f3'(r_j)Y30
                     −(1/2)h_j² f3''(r_j)Y30
       =−h_j[ψ1_r−ρ_j v_n'(r_j)P_nY30].                (9)

The last equality is exact: w0''(r_j)=−2q_j/r_j and f3''(r_j)=−2f3'(r_j)/r_j on both zero walls. The true nodal z_j cancels the curvature term. Omitting z_j would give a different, incorrect leading symbol.

Green's identity with (−Δ−k²)ψ2=λ2ψ gives

    λ2 G3=∫_∂Ω0 ψ2 ∂νψ.                               (10)

At the inner wall ν=−e_r; at the outer wall ν=e_r. This fixes the sign. The radial branch is exactly pinned: for ψ proportional to w0, ψ1 is the same multiple of v, and(9) is zero. Thus the radial row/column of the second effective matrix is zero. In the axisymmetric rank2 cluster, λ2 is precisely the coefficient of the scalar(4).

The radial assertion is also explicit in the full reduced matrix, including possible basis changes. For pure high inputs or their sums, the first reduced matrix K1 is zero on the complete reference E. Write the exact pinned eigenvector in the fixed reduced coordinates as e0+t e1+O(t²), where e0 is the radial vector, and L(t)=k²Id+t²K2+O(t³). The exact equation L(t)e(t)=k²e(t) gives K2e0=0. Symmetry gives e0^T K2=0 as well. Hence it is the whole radial row and column that vanish, not only a single Rayleigh quotient; polarization preserves this assertion for high-high mixed coefficients.

Polarization gives the exact quadratic form for a sum of high modes. Introduce σ_a=−1,σ_b=1 and the two-by-two radial map

    D_l=k [[j_l'(x),y_l'(x)],[j_l'(y),y_l'(y)]]
            [[j_l(x),y_l(x)],[j_l(y),y_l(y)]]^(-1),
    S_l=diag(−a²,b²) D_l.                              (11)

The primes in(11) differentiate the Bessel argument. S_l is symmetric by the radial Wronskian. It maps the two COMPLETE boundary values to weighted outward normal derivatives. For one mode n let v=(v_n(a),v_n(b)) and z=diag(ρ_a,ρ_b)v. If P_nY30=Σ_l g_(n,l)Y_l0, formulae(9)–(10) give the exact numerator

    G3 Q_nn=Σ_l g_(n,l)²
       [z^T S_l z−Σ_j σ_j r_j² ρ_j² v_n(r_j)v_n'(r_j)]. (12)

For n,m the corresponding symmetric bilinear expression replaces the second term by one half the sum with n and m interchanged and uses g_(n,l)g_(m,l). Both walls and the exact shell complement remain in this formula.

## 5. Inner dominance, with both actual phase parities retained

For n≥1,

    v_n(r)=(2n+1)[cos(x+nπ/2)j_n(kr)
                              +sin(x+nπ/2)y_n(kr)].     (13)

For even n the absolute sine coefficient is sin x; for odd n it is cos x. Both are fixed strictly positive numbers because 0<x<1. Neither parity can be discarded. At each fixed positive z, the convergent Bessel series give

    y_n(z)=−D_n z^(−n−1)(1+O(1/n)),
    j_n(z)=z^n/[(2n+1)D_n](1+O(1/n)).                  (14)

The estimates, and any fixed finite number of their radial derivatives, are uniform on fixed compact positive intervals. In particular, writing A_n=v_n(a),

    |A_n|=(2n+1)|sin(x+nπ/2)|D_n x^(−n−1)(1+O(1/n)),
    v_n(b)/A_n=(a/b)^(n+1)(1+O(1/n)),
    |A_(n−1)/A_n|≤C/n.                                (15)

The regular j_n term is smaller than any inverse power of n relative to the y_n term. The ratio in the second line has this accuracy because the same nonzero sine coefficient occurs at both walls.

The exact matrix(11), the Wronskian and(14) give, with q=a/b<1,

    (S_l)_aa=Λ_l+O(l q^(2l)),
    (S_l)_ab=O(l q^l),   (S_l)_bb=O(l),
    Λ_l=−a²k y_l'(x)/y_l(x).                           (16)

Fixed powers of a,b have been absorbed in constants. For example solve with value1 at a and0 at b by the combination y_l(kr)−[y_l(y)/j_l(y)]j_l(kr); its derivative-to-value ratio differs from k y_l'(x)/y_l(x) by O(l q^(2l)). The same explicit inverse gives the other two bounds. Equations(15)–(16) prove that all outer and cross-wall contributions to(12), and their polarized versions with |n−m|≤6, are bounded by C|A_n A_m| times a fixed polynomial in n times q^(2n−6). They are exponentially smaller than |A_n A_m|n^(−5); they have not been set to zero.

One further term of the exact y_l series gives

    Λ_l=a(l+1)−k²a³/(2l−1)
          −k^4 a^5/[(2l−1)²(2l−3)]+O(l^(−4)).         (17)

For completeness write y_l(z)=−D_l z^(−l−1)(1+A z²+B z^4+C z^6+...), with A=1/[2(2l−1)], B=1/[8(2l−1)(2l−3)] and C=1/[48(2l−1)(2l−3)(2l−5)]. Logarithmic differentiation gives z²/(2l−1) and z^4/[(2l−1)²(2l−3)] in z y_l'/y_l. Its z^6 coefficient is 6C−6AB+2A³=2/[(2l−1)³(2l−3)(2l−5)]=O(l^(−5)), so no additional order-l^(−3) term is hidden there. The remaining convergent series and its differentiated tail are O(l^(−4)) after expanding to four fixed powers; their ratios are bounded by C/l until the alternating tail, which is smaller than every inverse power. This proves(17). For bounded integer shifts, the omitted rational z^4 term changes by O(l^(−4)). Thus using only the first two displayed terms in weighted differences incurs O(n^(−5)), because each angular product weight is O(1/n).

## 6. Exact angular cancellation and its sign

Expand

    P_n P3=Σ_(s=−3,−1,1,3) c_s(n)P_(n+s),
    g_(n,n+s)²=7 c_s(n)²/[2(n+s)+1].                   (18)

All c_s are exact rational functions of n, obtained by three applications of

    tP_l=[(l+1)P_(l+1)+lP_(l−1)]/(2l+1),
    P3(t)=(5t³−3t)/2.

The accompanying standard-library Fraction script expands these exact rational functions at t=1/n, not floating point eigenvalues. It proves the following rational coefficients by exact additions and multiplications:

    Σ_s s g_(n,n+s)²=−2709/(512n^4)+O(n^(−5)),
    Σ_s s²g_(n,n+s)²=819/(128n)+O(n^(−2)),
    Σ_s [1/(2n−1)−1/(2n+2s−1)]g_(n,n+s)²
                          =−819/(256n^4)+O(n^(−5)).     (19)

In the first and third lines the coefficients of n^(−1),n^(−2),n^(−3) are EXACTLY zero. The remainders are rigorous rational-function asymptotics: the denominators in(18) are products of 2n plus fixed integers, so their Taylor series converge for |1/n| below a fixed positive radius.

Combining(12),(16)–(19), the actual single-mode quadratic coefficient is

    Q_nn=−C_* A_n²/n^4 (1+O(1/n)),
    C_*=(ρ_a²/G3)[2709a/512+819k²a³/256]>0.             (20)

This sign includes the leading Bessel correction. Keeping only the planar principal normal symbol would miss a contribution of the SAME order in this axisymmetric calculation.

For mixed modes n,m, the Gaunt supports overlap only when n−m is even and |n−m|≤6. Put m=n−j, j=2,4,6. The inner polarized difference has the weights

    g_(n,l)g_(m,l)[Λ_l−(Λ_n+Λ_m)/2].                   (21)

The exact recurrence script proves that the coefficients through n^(−3) vanish here too. The n^(−4) principal coefficients for j=2,4,6 are respectively

    −945/256,  −1575/1024,  0,

and the n^(−4) coefficients multiplying k²a³ are respectively

    −567/1024,  +315/512,  +1575/1024.                 (22)

These mixed contributions need not have a common sign; in addition A_n A_m may have either sign. The useful conclusion is the uniform bound

    |Q_nm|≤C |A_n A_m|/(max(n,m))^4                  (23)

for all sufficiently large n,m. There are only four allowed gaps, so the rational remainders are uniform. All forbidden gaps give zero exactly, rather than merely a small tail.

## 7. Why all remaining quadratic terms are controlled

The high-high coefficients above are coefficients of the COMPLETE scalar Taylor coefficient Q_N, not a surrogate quadratic form: they were obtained by polarization of the actual nodal path and the exact complementary boundary problem. Any terms involving one of finitely many low degrees contribute only finitely many additional coefficients. There is no unbounded high-low coupling hidden in the Riesz projection.

Here is the precise selection argument for that last assertion. The first boundary perturbation of ψ=f3Y30 by degree m has angular degrees between |m−3| and m+3; its inhomogeneous spectral forcing, when present, has degree3. The reduced reference resolvent is diagonal in angular degree. The first correction to the pinned radial vector has exactly the input degrees. The mixed second boundary terms multiply one first input by the other first correction and pair against degree0 or3. Each nonzero angular integral therefore requires |n−m|≤6 (and the corresponding parity); the terms containing first eigenvalue coefficients pair a high angular correction with degree0 or3 and vanish when that high degree exceeds6. Normalization terms have the same zero angular pairings. Thus a fixed low mode interacts only with finitely many neighboring degrees. The exact radial pin removes its trace contribution; it does not delete any complement. Equivalently these are all terms obtained by differentiating the full rank2 Riesz trace twice, with the same angular selection. This argument also covers any low direction whose first splitting happens to vanish, since the trace and its derivatives are defined without eigenbranch choices.

Choose one fixed large cutoff n0 beyond the estimates above. The contribution from pairs with min(n,m)≤n0 is consequently a fixed constant for N≥n0+6. For all other pairs use(20),(23). Equation(15) implies that for N/2≤n<N, |A_n/A_N|≤(C/N)^(N−n), after enlarging C. The sum below N/2 is smaller than every inverse power of N relative to |A_N|, by the same recurrence ratio and the fixed finite initial segment. Hence

    Σ_(n,m≤N,(n,m)≠(N,N)) |Q_nm|
                         ≤C A_N²/N^6+O(1),             (24)

where a symmetric double sum may count each mixed pair twice without changing the bound. To see the top off-diagonal order explicitly, N and N−1 cannot interact by parity; the first possible pair is N,N−2 and its amplitude ratio is O(N^(−2)). The next diagonal is N−1,N−1 with squared ratio O(N^(−2)). Their coefficient bound is O(N^(−4)); every lower pair is smaller. No sign assumption on mixed entries is needed.

Consequently the COMPLETE quadratic coefficient is

    Q_N=−C_* A_N²/N^4 (1+O(1/N))<0                    (25)

for all sufficiently large N. This retains the actual even and odd plane coefficients and the entire nodal eigenfunction W_N.

## 8. The uniform actual remainder at the critical cutoff

Take the R6 critical cutoff, the smallest N with D_N≥ε^(−1/2). Then

    ε^(−1/2)≤D_N<(2N−1)ε^(−1/2),
    N=o(log(1/ε)),  K^N=ε^(−o(1)).                     (26)

Equation(15) gives A_N² comparable, with fixed positive constants, to N² D_N² x^(−2N−2). Therefore the actual cubic remainder in(7) obeys

    |R_(ε,N)|/[ε² A_N²/N^4]
         ≤C ε D_N N² (K³x²)^N
         ≤C ε^(1/2) N³ (K³x²)^N →0.                 (27)

The whole graphs exist since εK^N D_N→0. By(5),(25),(27), both the linear term ε μ0 and the quadratic term ε² Q_N are strictly negative, and the remainder is negligible relative to the latter. Thus

    Λ(ε,N)<0                                         (28)

for every sufficiently small positive ε at the critical cutoff. One exact axisymmetric eigenvalue remains k²; the other is strictly below k². The COMPLETE real AXISYMMETRIC eigenspace at k² is exactly one-dimensional. No statement about additional nonaxisymmetric eigenvalues at k² follows or is needed.

More generally the same proof applies whenever N→∞ and ε D_N K_*^N→0 for one sufficiently large fixed K_*>1. This absorbs the polynomial factors in(27) and the graph-existence constants. In particular every cutoff D_N=ε^(−aExp+o(1)) with fixed 0<aExp<1 satisfies this condition. This optional extension still assumes ε>0: for negative ε the first and second terms may compete. At the literal critical choice(26) the quadratic term also dominates the linear term because εD_N² x^(−2N)/N²→∞, but no negative-parameter conclusion is needed here.

## 9. Return to the complete actual incidence

The two nodal obstacles and the complete incident field(2) are invariant under rotations fixing d. By outgoing exterior uniqueness each actual total field for(2) is axisymmetric. Suppose their complete complex far fields agree. Rellich gives equality on the outer exterior; the inner-obstacle total field U consequently vanishes on BOTH whole nodal walls. Its real and imaginary parts belong to the complete axisymmetric shell eigenspace at k², which is one-dimensional by(28). Hence U=zψ_real on the open shell, for a nonzero complex constant z and one real eigenfunction.

U cannot be zero on the shell: unique continuation would make it zero on the connected inner exterior, impossible because its nonzero plane component εp_d cannot be canceled at infinity by the radial I0 and an outgoing scattered field. Choosing the phase of z and applying unique continuation to Im(e^(−i arg z)U) gives a real-phase total field on that entire exterior. Along X=rd, however,

    Im(e^(−i arg z)U(rd))
       =ε sin(kr−arg z)+O(1/r),

which cannot vanish for all large r. This contradiction uses the complete plane tail and the actual outgoing solution. Therefore the complete restored far fields are unequal for these same actual nodal obstacles.

At the critical cutoff, R6's separate complete-response estimate still gives their upper bound O(ε^(2−o(1))). The result here adds strict nonzero response for this specified family; it is not a lower rate bound and not original arbitrary-obstacle uniqueness.

## 10. Dependencies, computation and first remaining arrow

The carrying local dependencies are the complete R3 exact rank/exhaustion proof, R4 fixed-chart full Riesz proof and whole-wall construction, and R6 exact whole nodal pair and full restored-tail response proof, all read. Higher uniform derivatives, true nodal displacement, the complete high-mode complement, all angular coefficients and cubic comparison are supplied above. The new native arXiv theorem search was performed; its genuine unrelated results are saved in `SEARCH_RAW.json` and no retrieved theorem is imported. No new external theorem is used to stand in for the calculation.

`gaunt_axisymmetric_exact.py` uses only Python standard-library rational arithmetic. It reconstructs the exact Legendre recurrence and prints every coefficient through order7, including the mixed terms with both signs. `gaunt_axisymmetric_exact.json` is its real output. These are exact algebraic identities; they are not a numerical PDE or eigenvalue computation. The large-n remainder bounds are justified in the proof rather than inferred from a finite sample. The previously frozen packets remain byte-preserved.

The first unproved original arrow is a static exclusion or an exact admissible realization for an arbitrary original coefficient-one-plane pair, without assuming this radial seed, axisymmetry or its finite-field nodal construction. No construction at ε=1 is provided. This author proof has not been independently reviewed or sent to a verifier.

# Main scoped theorem

## statement

For the exact fixed k,d,x,y,a,b,c and actual whole nodal graph pair(1), choose for each sufficiently small positive ε the smallest integer N with (2N−1)!!≥ε^(−1/2). Then the complete real axisymmetric Dirichlet k² eigenspace of the actual intervening shell has dimension exactly one. The two actual distinct smooth nested sound-soft obstacles therefore have unequal complete complex far fields under the SAME COMPLETE incidence (1−ε)c j0(k|X|)+ε exp(ikX·d). With R6's physical-response estimate, their full residual is strictly positive and at most ε^(2−o(1)). They retain exact equal far fields for the explicitly auxiliary truncated incidence (1−ε)I0+εp_N.

The spectral and nonmatching conclusions also hold for any positive sequence ε→0,N→∞ satisfying εD_N K_*^N→0 with a fixed sufficiently large K_*, in particular D_N=ε^(−aExp+o(1)) for every fixed 0<aExp<1. No simplicity assertion is made about nonaxisymmetric shell modes, and no uniqueness assertion is made for arbitrary original-plane obstacles.

## proof

Sections2–3 retain the complete axisymmetric cluster and pinned eigenfunction and give the uniform cubic Taylor formula. Sections4–7 compute its actual complete quadratic coefficient with exact complementary shell response, prove the principal cancellation through order N^(−3), and establish its strictly negative top-mode dominance. Section8 controls the full moving-cutoff remainder and leaves exactly one axisymmetric eigenvalue at k². Section9 uses axisymmetry of the actual full incident response and unique continuation to rule out equal restored far fields, while R6 supplies the independent full-residual upper estimate. Every wall, actual phase coefficient, incident mode and complementary radial response is retained. This proves the scoped statement.

Original status: UNRESOLVED. Terminal verdict: CHECKPOINT.
