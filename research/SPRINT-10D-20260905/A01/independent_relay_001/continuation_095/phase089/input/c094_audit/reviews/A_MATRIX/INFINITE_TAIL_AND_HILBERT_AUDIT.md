# Independent analytic completion of the A_MATRIX certificate

Label: VERIFIED_IN_REVIEW, for the explicitly scoped spherical base matrix and its Hilbert completion only.

The derivation and source were frozen in INDEPENDENT_ASSEMBLY_BINDING.json before any implementation comparison or execution. The exposure limitation recorded there applies to this whole review. This document reconstructs the infinite estimates used with the fresh directed interval runs; a finite matrix computation alone is not its conclusion.

## 1. Radial control beyond every numerical degree

Set q=a/b with the exact radii in the submission. The fresh interval computation proves 0.7<a<0.71, 6.9<b<7, 0.100<q<0.101, -0.21<alpha<-0.20, 8<beta<9 and gamma<-2. For x=a,b set v_l(x)=-y_l(x) and R_l=x v_l/[(2l-1)v_(l-1)]. It proves at l=32 both 0.97<R32<1 and 1<v32 x^33/63!!<2.

The exact recurrence is R_(l+1)=1-x^2/[(2l+1)(2l-1)R_l]. If R_l is in [0.97,1] and l>=32, the subtracted quantity is positive and at most 49/(65*63*0.97)<0.03. Hence induction keeps every R_l in [0.97,1] and keeps v_l positive. The normalized v_l/[ (2l-1)!! x^(-l-1)] acquires each factor R_l. The sum of all losses after32 is bounded by the telescoping series 49/[2*0.97*63]<1/2. The elementary finite-product inequality product(1-d_j)>=1-sum d_j, followed by its limit, gives

`(1/2)(2l-1)!! x^(-l-1) <= v_l(x) <= 2(2l-1)!! x^(-l-1)` for every l>=32.

From the absolutely convergent regular series, the normalized absolute sum for j_l is at most exp[49/(2(2l+3))]<2. Therefore `|j_l(x)|<=2 x^l/(2l+1)!!`. Put `t_l=4*7^(2l+1)/[(2l+1)!!(2l-1)!!]`. Then |j_l/v_l|<=t_l. Exact integer arithmetic bounds t32 below 4.169e-35; its successive ratio is 49/[(2l+3)(2l+1)], so it decreases to zero.

Write s_x=j_l(x)/v_l(x). Direct division of H_l(b)/H_l(a), with H_l=j_l-i v_l, gives

`er_l=(v_l(b)/v_l(a))(1+s_a s_b)/(1+s_a^2)>0`,
`|ei_l|/er_l=|s_b-s_a|/|1+s_a s_b| <= 2t_l/(1-t_l^2)`.

Thus this last ratio is below rho=10^(-18), uniformly for every l>=32. The ratio er_(l+1)/er_l is q times R_(l+1)(b)/R_(l+1)(a), times a correction bounded by `(1+t_l^2)^2/(1-t_l^2)^2` and its reciprocal. With the strict rational slack above it lies in [0.096,0.105]. The v bounds also give `er_l>=0.2 q^(l+1)` and `|E_l|<=6 q^(l+1)`. These estimates include every degree beyond220; degree220 is only a working array bound, not a theorem cutoff.

## 2. Every tail entry, including backward couplings

In shifted row r=n+3, a single multiplication by P3 has columns n,n+2,n+4,n+6. Its leading coefficient M_(n+3,n)>=5/16 follows either from the triple recurrence or from the reduced rational expression. Double multiplication has columns n-3,n-1,n+1,n+3,n+5,n+7,n+9. Its intermediate indices are exactly among n,n+2,n+4,n+6. In particular no large er_(n-3) enters a backward coefficient: those coefficients contain ei at an intermediate index at least n. This is the reason the backward terms are superfactorially small.

For n>=32 and |u|<=0.1, the diagonal denominator D_n=A_(n+3,n)(u) has no two-M term, by parity. Its v-part has one sign because alpha<0<beta. Its imaginary correction is smaller than 1.001 rho times the beta leading part. Consequently

`|D_n| >= v beta er_n M_(n+3,n)(1-1.001 rho) > 0.049 q^(n+1)`.

Normalize by this *actual* denominator. With qp=0.105 and ar=21/800, the sum of the other one-M real terms is bounded by

`Qre=(16/5)[3 ar qp^3+qp^2+qp^4+qp^6]`.

The u-dependent one-M imaginary contribution is at most rho Qre. The unmixed alpha ei term contributes at most 0.84 rho qp^3. The quadratic term has at most16 intermediate products. Their coefficient ratio `(u^2+v^2)/v<=0.2`, while division by M_(n+3,n) costs at most16/5. Its full row sum is consequently at most10.24 rho. Thus, over **all** off-diagonal entries,

`Qtail=[Qre(1+rho)+10.24rho+0.84rho qp^3]/(1-1.001rho) < 0.035965`.

INDEPENDENT_CERTIFICATE.json stores this exact rational number, not a rounded substitute. Replacing rho by `rho_n=4t_n=16*7^(2n+1)/[(2n+1)!!(2n-1)!!]` is still valid in the same estimates. In particular the sum of all backward coefficients is <20 rho_n. This verifies the infinite backward block used both in the supremum inverse and its analytic Hilbert completion.

## 3. One genuinely infinite inverse

The independent code stores all entries of its 32 by32 preconditioner R as exact terminating decimal rationals. It checks every entry of I-RH and also every entry of -R times the core-to-tail block, whose complete support is columns32..40. In the independent trace-composition enclosure this yields, uniformly for u in [0.08,0.09],

`||I-diag(R,I) Bcal||_infinity < 0.351069 <1`.

The larger number compared with the author's 0.288140 is caused by interval dependency in composing the trace factors; both are sufficient and no sharpened author bound was needed by the independent calculation. The tail contribution is the analytic Qtail just proved, with its backward couplings retained. The author code, replayed subsequently without editing, also completes and yields its stated sharper bound.

Since the finite principal block I-RH has norm<1, RH is invertible in finite dimensions, hence R is invertible. Therefore P=diag(R,I) is an automorphism of the full sequence space. Writing K=I-P Bcal, the series sum_(j>=0)K^j P converges in operator norm and is a two-sided inverse of Bcal on the full l-infinity space. Its norm is bounded by `||P||/(1-||K||)`. No block has been discarded, and no assertion about a finite-section inverse substitutes for this argument. Continuity in u follows from the finite polynomial dependence and the uniform nonzero normalized tail denominators, so the inverse and the full two load solutions are continuous on the parameter interval.

## 4. The forcing and the full residual beyond the computed vector

For l>=32, the exact plane mismatch satisfies `|f_l|<=16 b^l/(2l-1)!!`, by the regular and outgoing estimates above. This majorant decreases with l. In shifted row n the mixed forcing samples only indices n..n+6. Its numerator divided by |gamma| is bounded by `59.28 b^n/(2n-1)!!`; division by D_n and `b/q=b^2/a<70` therefore gives

`|g_n|<=G_n=20000*70^n/(2n-1)!!` for either phase column.

G_n decreases for n>=35. The numerical candidate h is an exact-decimal vector supported through N=200. The independent interval run checks its true complete normalized residual in each row n=0..203. For n>=204, the smallest possible column is n-3>=201, so no coefficient of this vector remains and the residual is just -g_n. Hence its entire uncomputed residual is bounded by G204, which is below3.733e-64. Combining this with the infinite inverse gives complete solution errors <6.159e-64 at0, <1.770e-63 at0.08 and <2.820e-63 at0.09, in each of the two columns. The low compatibility rows have finite support, so multiplying by their full absolute row sums encloses the exact C entries and determinant.

The fresh independent bounds imply the rational consequences

* 111320 < det C(0) < 111322;
* 53365 < det C(0.08) < 53367;
* -41184 < det C(0.09) < -41181.

These are full-infinite compatibility signs. A nonzero real kernel vector at an intermediate u is equivalent to a physical phase after normalization because the two forcing columns are exactly f and -i f. At u=0 invertibility of C excludes every phase. SO(2) averaging extends that last obstruction to arbitrary smooth real nonaxisymmetric candidate velocities; it does not create an inverse on the other azimuthal sectors.

## 5. Smooth physical interpretation of the base solution

For H_n=sup_(m>=n)|h_m| and n>=35, the normalized equations imply

`H_n <= G_n+20 rho_n ||h||_infinity+0.04 H_n`.

This uses the just-checked backward entries rather than treating the recurrence as upper triangular. Since rho_n/G_n is bounded and tends to zero, |h_n|<=C70^n/(2n-1)!!<=C70^n/n!. The Legendre recurrence bounds P_n(z) on every fixed complex disk by an exponential in n; hence the velocity series and every derivative converge normally there. The inner velocity is entire in mu.

The propagated F is likewise entire. Compatibility on the real interval says B#F=BF#. The identity theorem extends it to all complex mu. B and B# have no common complex zero, because subtracting their defining polynomials gives P3=0 if both vanish, incompatible with alpha!=0. Consequently F vanishes at each zero of B to its full multiplicity, so h_b=-F/B is entire and real on the real interval. This checks the potentially hidden phase-zero division.

The outgoing series with its constructed inner trace has coefficients decreasing superfactorially. Reversing the finite spherical Hankel polynomial bounds the coefficient sum after division by |H_l(a)| uniformly for every r>=a, with only a polynomial factor in l for each fixed derivative. The same bound with one additional l factor dominates r(partial_r-i)S. Each individual mode satisfies radiation, and dominated convergence over the superfactorial coefficient sequence proves the full Sommerfeld condition uniformly in angle. Thus the base linear solution is a genuine outgoing field with both whole boundary traces, not a finite-mode fit.

## 6. Legendre to orthonormal analytic Hilbert spaces

The exact coefficient conversion is in INDEPENDENT_DERIVATION.md. For p=1/4 the Legendre norm is equivalent to

`sum e^(2sigma n)(n+1)^(-1/2)|h_n|^2`.

Conjugating the shifted matrix by w_n=e^(sigma n)(n+1)^(-1/4), a forward shift costs at most an asymptotically-unit polynomial factor times an exponential factor <=1. A backward shift costs at most e^(3sigma) times an asymptotically-unit polynomial factor, multiplying the superfactorially small rho_n. Thus for sufficiently large tail start N0 the absolute off-diagonal row sum is <0.1. Each column has at most12 possible off-diagonal entries, so its column sum is <1.2. The Schur estimate is then sqrt(0.12)<1/2. This argument is uniform for sigma in any fixed compact positive interval and u in the stated compact interval.

The weighted tail inverse is a convergent Neumann series. Given a weighted forcing, first use the certified supremum inverse. Its finite head is bounded by the weighted forcing norm because sigma>0. Solve the weighted tail equation with that fixed head; its head contribution has finite support because the matrix is banded. The resulting weighted solution is bounded. Uniqueness of the unweighted tail equation identifies it with the original supremum solution. This proves bounded surjectivity and injectivity in the weighted Hilbert space, not an unjustified transfer from l-infinity to l2.

The two real controls append precisely the missing rows1 and2, while row0 stays omitted. This proves the base Hilbert isomorphism R5 with all angular degrees and the correct half-power conversion. It is the matrix dependency needed by the later deformed-wall perturbation theorem, not a verification of that later theorem's PDE hypotheses.

## 7. Downstream boundary and first unsupported implication

No unsupported line was identified within the matrix, real-control, radial-tail, endpoint-sign, or weighted-Hilbert claims just enumerated. They are VERIFIED_IN_REVIEW at that scope.

The assertion in R section3 that the **actual deformed** operator R8 is a small perturbation of R5 additionally requires the exact-width PDE propagation and actual analytic-normal estimates of N/J. Those hypotheses are not consequences of the base interval certificate. This lane does not certify N/J, the nonlinear iteration, Module II's local-input SECTION, the torus operator, or the compact return. Those are NOT_REVIEWED here, not counterexamples or gaps inferred from the scope boundary. SECTION and the terminal original-plane assertion may not be marked verified on the strength of this report alone.
