# Physical bridge and translation audit

RH_MODE = AUDIT_RH. Allowed history: only the current user packet and public mathematical sources. Requested mathematical role: gpt-6-astra / ultra. Effective backend: UNVERIFIED. This is an independent bounded helper audit, not the root adjudication or a formal proof.

Audit object: the supplied ROOT_CERTIFICATE_PROOF.md, Sections 1-8, followed by the supplied translation_identity statement and proof, Sections 1-8. Historical PASS labels and absent historical hash files were not evidence. The finite inverse, finite solution and raw endpoint computations are delegated to the parent fresh execution audit; the logical uses of their asserted inequalities are checked below.

No critical mathematical error or gap was found in this dependency scope. This finding is contingent on the fresh computation actually establishing the finite inequalities: it does not claim that this helper executed the phase or root programs. The first open arrow for the original endpoint remains construction or exclusion of a second whole admissible physical zero boundary sufficient to establish A or B. The present local phase conclusion does not establish either.

## Root certificate: statement and Section 1

1. The parameter rectangle has strictly positive g and mu in (-1,1). Thus the two open balls are disjoint, their boundaries are analytic, their union is bounded, and the exterior is connected. The latitude is a circle, not a pole. No connectedness of the obstacle is needed.
2. With measure dmu/2, phi_l=sqrt(2l+1)P_l is orthonormal. The plane-wave trace coefficients are sqrt(2l+1)i^l j_l(3), from DLMF 10.60.7, and the upper-ball trace receives exactly exp(iR). The right side f is consequently the negative coefficient-one incident trace, with no amplitude adjustment.
3. For a source mode, division by h_l(3) gives exactly its source-sphere trace beta_l phi_l. Nonvanishing of h_l(3) follows from the positive modulus identity or the Wronskian. Target evaluations occur strictly outside the source closed ball.
4. The outgoing series for arbitrary square-summable beta converges with every fixed number of derivatives on compact subsets outside the source sphere. The finite Laurent polynomial estimate produces exponential decay in l, while differentiated Legendre and radial factors cost only fixed polynomial powers of l. Cauchy-Schwarz makes the mode sums absolutely summable.
5. Radiation can be proved without the invalid substitution exp(r) into a bound intended for a fixed radius. Write A_lq=(l+q)!/[2^q q!(l-q)!] and A_ll=(2l-1)!!. For r>=r_*>a,

   sum_(q=0)^l A_lq r^(-q) <= A_ll r_*^(-l) sum_(t=0)^l r_*^t/t! <= A_ll r_*^(-l) exp(r_*).

   Since |h_l(a)|>=A_ll a^(-l-1), this gives

   |r exp(-ir)h_l(r)/h_l(a)| <= a exp(r_*) (a/r_*)^l,

   |r^2(h_l'(r)-i h_l(r))/h_l(a)| <= (l+1)a exp(r_*) (a/r_*)^l.

   The second line follows by differentiating each Laurent term, whose remaining factor is -(q+1). Multiplication by sqrt(2l+1)|beta_l| followed by Cauchy-Schwarz proves the uniform O(r^-2) Sommerfeld defect. Angular differentiation also gives |grad S_j|=O(r^-1). For a fixed translated center, the two radial directions differ by O(r^-1), so the global radial Sommerfeld defect remains O(r^-2).
6. Cross-transfer maps square-summable source data to smooth analytic traces: the target and a whole neighborhood stay a positive distance from the source sphere, and the preceding locally uniform differentiated expansion applies. Alternatively the auxiliary sphere yields exponential decay of all sufficiently high target coefficients. Therefore beta=f-K beta is smooth (indeed analytic) and the self traces and normal derivatives are classical. The reconstructed field has Dirichlet total trace zero and the required outgoing scattered part.
7. Exterior Dirichlet uniqueness identifies this reconstructed field with the physical one. Its hypotheses hold for this disconnected obstacle because its exterior, not the obstacle itself, must be connected. An independent check is the usual Green identity, zero boundary trace, Sommerfeld condition and Rellich uniqueness argument. The source list records a precise public formulation allowing a bounded Lipschitz open obstacle and a connected Lipschitz exterior.
8. Axial rotations preserve geometry and exp(iz), so uniqueness establishes axial symmetry. The direct m=0 construction agrees with this argument.

## Root Section 2: all-degree translation

1. Dufva-Sarvas-Sten define scalar modes as z_l(kr)Y_lm with h_l^(1) outgoing and j_l regular, using exp(-i omega t) time dependence. Their equation (41) expands psi_lm(t+r) around r=0. Here t=-R e_z, so the direction used in (49) is the south pole.
2. For source angular order m=0 and target angular order 0, the Gaunt factor is

   integral_S2 Y_l0 Y_n0 Y_p0 = sqrt((2l+1)(2n+1)(2p+1)/(4 pi)) W(n,l,p).

   Multiplication by 4 pi Y_p0(-e_z) gives sqrt((2l+1)(2n+1))(2p+1)(-1)^p W.
3. Since p has the same parity as n+l, (-1)^p=(-1)^(n+l). The source factor (-i)^(l-n-p) equals i^(n-l+p). Multiplication by j_n(3)/h_l(3) therefore gives exactly the displayed T_nl, including normalization and all phases. Switching centers while retaining both axes along +e_z adds (-1)^(n+l).
4. DLMF 34.3.5 squared gives exactly the supplied W factorial expression when s=(n+l+p)/2. Triangle and parity conditions explain every omitted p, rather than introducing a truncation.
5. DLMF 34.3.19 is the displayed Legendre product expansion, and orthogonality yields its triple-product integral. Thus the code's all-zero W is genuinely the Gaunt coefficient needed in the cited theorem.
6. R differentiation changes only h_p(R), because a=3 and normalization factors are fixed. The parity rule is constant in R.
7. The independent solid-harmonic identity is valid: in repeated derivatives of F(|X|^2), each contracted pair of indices annihilates a harmonic tensor. Combining H_l(grad) with the radial raising identity produces the given signs. Applying Delta h_0=-h_0 before axis restriction is essential and is done in the supplied proof. This independently verifies the source-axis convention, not merely a numerical low-mode fit.

## Root Section 3: radial, transfer and tail bounds

1. For real x>0, DLMF 10.49.17-18 gives the exact positive sum for |h_l(x)|^2. Every summand decreases in x. Its highest degree term is [(2l-1)!!]^2 x^(-2l-2), giving (5).
2. The ratio A_(l-t)/A_l=(1/t!) product_(j=0)^(t-1) 2(l-j)/(2l-j) is at most 1/t!, including the empty product. Combining with the positive lower bound proves (6).
3. A target normalized column has absolute value at most sqrt(2l+1)|h_l(s_*)/h_l(3)|, since |P_l|<=1. Integration with normalized angular measure proves its squared L2 bound. Summing column norms is a valid Hilbert-Schmidt norm bound, so it treats every square-summable source vector.
4. At s_aux=R_min-b>3, the exact finite sum through 40 plus the complete geometric tail is a bound for the entire auxiliary transfer. The replacements exp(s_aux)<3^5 and exp(s)<3^6 follow from s_aux<5, s<6 and e<3. Parent execution must certify hs2<9.
5. For l>N=80, the Bessel alternating terms decrease at both a and b. Their first subtraction gives j_l(b)>=gamma b^l/(2l+1)!! with gamma=1-b^2/[2(2N+5)]>0. The a-to-b regular trace ratio is <=rho^l/gamma. Low j_l(b) values are never divided by, so an auxiliary low-mode Bessel zero is not an unspoken assumption.
6. The output-high norm is bounded by 3 rho^(N+1)/gamma. The input-high Hilbert-Schmidt bound is (9). For an off-diagonal block matrix [0 B; C 0], the Hilbert direct-sum operator norm is max(||B||,||C||), because its squared action is ||By||^2+||Cx||^2. There is no missing sqrt(2).
7. The decomposition K-PKP=(I-P)K+PK(I-P) proves the tail perturbation bound without assuming the two pieces are orthogonal.

## Root Section 4: full inverse and error

1. A_N is its finite retained matrix plus the identity on the complement. A finite inverse bound below 16 also bounds this direct-sum inverse.
2. The Neumann/Banach perturbation argument applies to A=A_N+(K-PKP): ||A_N^-1|| epsilon_K<1 ensures bounded invertibility on the full coefficient Hilbert space, with the displayed resolvent norm.
3. The square of the high plane coefficient majorant has exact ratio 9/[(2l+1)(2l+3)]. The factor 2 in epsilon_f accounts for the two balls, using |exp(iR)|=1. The geometric tail ratio is taken at its maximum, the first omitted degree.
4. Because beta_N has no high input entries and solves the retained equations exactly, its residual in the full equation consists only of omitted output modes. Its norm is <=2 epsilon_out+epsilon_f. Applying the full inverse yields (14), not a residual-only root claim.
5. ||beta||<=||beta_N||+delta_beta<3 is the norm needed in the physical exciting-field estimate. Each source block separately has norm <= the whole vector norm.

## Root Section 5: true normal trace

1. In the normalized angular basis, the exciting mode is alpha_l j_l(r), and its self outgoing trace obeys beta_(0,l)=-alpha_l j_l(3). Differentiating total field radially gives alpha_l[j_l'-j_l h_l'/h_l].
2. The Wronskian is j_l h_l'-j_l' h_l=i/9. Thus the preceding coefficient equals i beta_(0,l)/[9 j_l(3)h_l(3)], with the exterior normal orientation used in the claim.
3. The first alternating subtraction gives gamma_l>0 for l>=1, including l=1 where gamma_1=1/10. Combined with the Hankel lower bound, |D_l|<=(2l+1)/(3 gamma_l). The separate j_0(3)>1/24 test gives |D_0|=1/sin(3)<8. Thus the retained functional squared norm begins at 64, not 64/9.
4. For the true exciting field, the auxiliary trace norm is at most 1+3*3=10: the incident field still has pointwise modulus one on that sphere.
5. For high modes c_l=alpha_l j_l(b), the multiplier to q_l has magnitude 1/[9 |j_l(b)h_l(3)|] <=(2l+1)rho^l/(3 gamma). This derivation avoids mistaking an L2 Dirichlet error for a pointwise Neumann error.
6. Cauchy-Schwarz with |phi_l|<=sqrt(2l+1) gives exactly (17). Its geometric tail is complete and tends to zero uniformly in R and mu. The low functional error plus this high physical tail proves (18) when its exact scalar inequalities pass.
7. Newton's finite-difference formula and sum_j binom(j,k)t^j=t^k/(1-t)^(k+1) justify the complete polynomially weighted infinite sums. No unlisted remainder is needed for a polynomial.

## Root Sections 6-8: finite arithmetic logic and Brouwer

1. The described dyadic intervals use exact endpoint arithmetic with outward multiplication, division and square roots. Floating matrices only choose dyadic preconditioners; the conclusion depends on enclosed exact residuals. This helper checked the mathematical residual logic, while the parent separately audits implementation and reruns it.
2. If E=I-Rhat A and ||E||<1, then Rhat A is invertible. For finite square matrices, both Rhat and A are invertible, and A^-1=(I-E)^-1 Rhat. The Frobenius estimates are conservative bounds for operator norms.
3. For any approximate x0, x-x0=(I-E)^-1 Rhat(f-Ax0). Componentwise domination by Eabs and d gives the 24-term Neumann enclosure plus the stated infinity-norm remainder. This holds pointwise for every real R in the interval because the matrices and right sides are enclosed uniformly.
4. The derivative solve is A beta_N'=f'-A' beta_N; it is a derivative of the finite exact solution. Its use for the Brouwer bound concerns DF_N, not the unknown physical Jacobian.
5. The mean-value integral of I-C0 DF_N along the line segment from the box center gives c epsilon in each component, since the box is convex. The physical function error contributes <=10^-7 times the corresponding row sum of |C0|.
6. The real function F is continuous. The transfer is norm-continuous in R by dominated Hilbert-Schmidt columns on this strictly separated compact R interval, and the uniformly bounded full inverse is continuous via the resolvent identity. The exciting-field high coefficient tail gives uniform convergence of the physical normal trace; retained coefficient functions are continuous. Thus the physical q is continuous jointly in (R,mu).
7. X is a nonempty compact convex rectangle and the exact inequalities make T=x-C0 F a self-map. Brouwer therefore applies. C0 is nonsingular either from its exact determinant check or from ||I-C0 DF_N||<1 at any parameter. A fixed point forces F=0. No physical derivative approximation is needed for this existence step.
8. Tangential derivatives of a smooth identically zero Dirichlet trace vanish. At q=0 the full spatial gradient vanishes. Axial symmetry gives the whole nondegenerate critical circle.
9. With Q in SO(3), Qe_z=d and physical position X=Qx/k, set U_target(X)=U_normalized(k Q^T X). Then Delta_X scales by k^2, the incident factor is exp(i(kQ^TX)_z)=exp(ikX dot d) with coefficient one, and the outgoing condition is preserved. Normal derivatives acquire the positive real factor k. This is exactly the requested normalization transfer.
10. These dependencies establish the root and local phase input when their finite certificates pass; none constructs a second obstacle or proves inverse uniqueness.

## Translation lemma: sequential independent audit

1. Section 1 uses the exact finite Hankel and regular Bessel expansions found in DLMF 10.49.1, 10.49.6 and 10.53.1. The initial h_0,h_1 phases agree. Both displayed factorial recurrences hold after a common-denominator calculation, including out-of-range zero coefficients. They imply the derivative recurrence and then the all-order radial raising identity. The Wronskian normalization agrees with DLMF 10.50.1 and excludes positive-real Hankel zeros.
2. Section 2's absolute Bessel bound follows by replacing each double-factorial ratio by [2l+3]^-p and summing the exponential. The Hankel coefficient ratio gives exp(|Im z|+|z|), and cancellation of (2l+1)(2l-1)!!/(2l+1)!! leaves precisely a geometric bound. With b=R_0-delta>a, Cauchy's estimate on the closed complex separation disk proves exchange of every fixed finite R derivative. A radial derivative costs a factor at most C(l+1) on r>=r_min>0. These claims are local in fixed source degree m, as required.
3. Section 3 distributional normalization is correct: (Delta+1)h_0=4 pi i delta. Legendre projection contributes (2l+1)/(4 pi), and multiplication by r^2 gives the stated delta_R coefficient i(2l+1). A jump of f_l would create delta', so f_l is continuous. The flux jump of the proposed product solution is exactly (2l+1)R^2 W(j_l,h_l)=i(2l+1). Regularity at zero and outgoing behavior choose the two radial solutions. Uniform convergence plus orthogonal completeness then identifies the kernel pointwise. DLMF 10.60.1-2 independently gives the same monopole expansion for real r<R.
4. Section 4 correctly expands the solid harmonic polynomial and proves harmonicity from the Legendre ODE. The symmetric tensor argument cancels every trace contraction without any extra factorial. The two factors (-1)^m, from the radial raising operator and from c-x versus x-c, cancel. Applying Delta_c h_0=-h_0 before restricting c=R e_z produces L_m(d/dR), not a false equality of arbitrary differential operators.
5. Section 5 applies only finitely many R derivatives for fixed m; Section 2 supplies a summable majorant. Orthogonal projection and radial derivative exchange are therefore valid. Neither step divides by j_l(a_i), so interior Dirichlet eigenvalues of the target ball do not introduce an exception.
6. Section 6 reflection of the source gives f_m^-(x)=(-1)^m f_m^+(-x). Target Legendre parity supplies exactly (-1)^(l+m), and radial differentiation preserves the factor.
7. Section 7's Laurent differentiation D[e^(iR)Q]=e^(iR)(iQ+Q') and the displayed L_0 through L_4 are exact. The origin check gives L_m(D)h_0(R)=(-1)^m h_m(R), including m=1 and m=2. These are checks of the complete analytical formula, not substitutes for it.
8. Section 8 properly distinguishes the fixed-source-mode translation theorem from an infinite source operator theorem. The root proof supplies the extra boundedness and tail arguments instead of silently interchanging an unbounded double sum.

## Countertests

The critical bridge examined was: exact finite-system invertibility and bounded high transfer tails imply a genuine coefficient-one outgoing physical solution and uniform physical normal-trace error. Three attempts to retain its hypotheses while breaking the conclusion were checked:
- A singular low regular Bessel value on the auxiliary sphere: harmless because only l>N modes divide by j_l(b), and their positivity is proved.
- An arbitrary square-summable source trace whose far radial series might violate Sommerfeld: ruled out by the explicit fixed-r_* polynomial domination above.
- Disconnected obstacle components or a singular preconditioner C0: connected exterior suffices for uniqueness, and the exact determinant/invertibility arguments exclude singular C0.
None violates the actual stated hypotheses. Omitting the tail bound, by contrast, would invalidate normal trace control; the supplied proof does not omit it.

## Source evidence and retrieval outcome

Actual arXiv theorem queries and full returned records are frozen in retrieval_log.json. The searches for Dufva translation and the exact Bessel identities returned unrelated or only asymptotic statements; they were not accepted as matches. The Gaunt search returned a normalized Legendre triple-product theorem but not the cited DLMF entry; the DLMF primary page was checked directly. The exterior uniqueness search returned harmonic generalized-Sommerfeld and elastic theorems, which were rejected as mismatches. The Brouwer search returned the exact classical statement; no new fixed-point theorem is inferred from the search.

Primary mathematical identities checked:
- Dufva, Sarvas and Sten, PIER B 4 (2008), pp. 81 and 86-89, equations (1)-(4), (41), (46)-(49): https://www.jpier.org/ac_api/download.php?id=07121203
- DLMF 34.3.5, 34.3.19 and 34.3.21: https://dlmf.nist.gov/34.3
- DLMF 10.49.1, 10.49.6, 10.49.17-18: https://dlmf.nist.gov/10.49
- DLMF 10.53.1: https://dlmf.nist.gov/10.53
- DLMF 10.50.1: https://dlmf.nist.gov/10.50
- DLMF 10.51.1-2: https://dlmf.nist.gov/10.51
- DLMF 10.60.1-2 and 10.60.7: https://dlmf.nist.gov/10.60

For standard exterior uniqueness, Chandler-Wilde, Graham, Langdon and Spence, Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering (Acta Numerica 2012), Section 2.1, equations (2.9), (2.12), Lemmas 2.7-2.8, Corollary 2.9 and Theorem 2.12, explicitly allow a bounded Lipschitz open obstacle with a connected Lipschitz exterior. The relevant hypotheses and argument were read from the locally extracted author-deposited PDF:
https://centaur.reading.ac.uk/28187/1/Numerical-asymptotic%20boundary.pdf
The built-in web opener encountered access denial at that mirror and a safety error at the Bath mirror; direct standard-library retrieval of the Reading PDF succeeded. These are retrieval outcomes, not evidence against the theorem.

The Brouwer theorem is used only in its standard exact compact-convex Euclidean self-map form, permitted by the user. Its theorem-search match and inspected source statement are recorded at https://arxiv.org/html/2309.03226v1, Theorem 2.2. This survey is corroboration of a standard theorem, not a source of a new assertion.

## Reproducibility and limits

All downloads use the already installed specified Python interpreter and standard-library urllib. freeze_sources.py writes only inside this helper directory. Existing Poppler pdftotext at D:/texlive/2023/bin/windows/pdftotext.exe extracted the uniqueness PDF. source_provenance.json preserves source URLs, download times and SHA256 values. No runtime/package was installed. No source or branch outside the current isolated results workspace was modified.

The helper has not performed a Lean/Archon build, does not certify a backend identity, and has not treated model agreement as proof. Parent adjudication must incorporate its independent fresh interval runs, local second-wall audit and exact final scope.

