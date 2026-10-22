# Matrix and operator norm audit

AUTHOR INTERNAL AUDIT, not a verifier verdict. This audit classifies every
norm-bearing role in the main theorem and both complete N27 carrying
modules; token replacements alone are not the justification.

| Role and location | Correct norm and argument | Dimension cost / consequence |
|---|---|---|
| Product map T_l and its adjoint, S A / main P §1 | Frobenius inner product on Sym_n, L² on E_l. Off-diagonal entries count twice, as in sum_(i,j) M_ij Y_iY_j. | Singular spectrum and sqrt(8pi) inverse bound unchanged. |
| Closed geometric derivative, S A3 / main P §§2,5 | Map L²(E_l) -> (Sym_n,F); inverse is a linear map between those spaces. | Its inverse bound sqrt(2pi)/k² is unchanged and has no hidden sqrt(n). This is not the inverse of an n-by-n coefficient matrix. |
| Fekete evaluation, S B3 / main P §3 | Columns of E^(-1) have Euclidean norm <=sqrt(4pi); sum squares gives Frobenius <=sqrt(4pi n), hence the operator bound. | The explicit sqrt(n) was already paid. No dimension-free E inverse is claimed. |
| Ambient T_f and T_B, main §4 / N27 §1 | Supremum of Euclidean operator norm of spatial derivative; L² f or Frobenius B bounds it from above. | Spatial dimension is three. Geometric finite-control extension constants remain allowed to depend on l. |
| Entire complementary inverse, main §4 / N27 §§2--3 | Induced norm H¹ dual -> H¹ on the full moment complement; mass and DtN norms are operator norms between their stated Sobolev spaces. | No finite-matrix Frobenius convention applies; no tail is deleted. J_l, M_l and thresholds stay nonuniform in l. |
| Schur size, main §5 | Full residual map has norm A_l h^(3/2), correction map <=M_l A_l h^(3/2). Pairing gives ||Z||_op<=M_l A_l²h³ and ||Z||_F<=sqrt(n)M_l A_l²h³. | sqrt(n) is explicit in C_l. C1's constant never had an l-uniform bound. |
| Schur derivative and Hessian, main §5 | Induced L²->F and L² times L²->F norms. Bilinear matrix operator estimates convert by sqrt(n). | These factors enter C_l; the geometric inverse bound still comes from the exact singular spectrum. |
| Main nonlinear inverse and Lipschitz root, main §5 | Frobenius-to-L² inverse. Perturbation at zero <1/(4a0) and variation on the root ball <1/(4a0). | Total <1/(2a0) gives inverse <=2a0 along the whole root segment, preserving C2's exact stated constant. |
| N27 affine shape inverse, N27 §4 | Sym_3 with Frobenius inner product splits orthogonally into trace and traceless parts; inverse norm is 5/(4k²). | Entrywise bounds cost at most 3; operator-to-Frobenius conversion costs sqrt(3). Both are fixed and now stated. |
| Complex parameter Cauchy estimates, N27 §10A.5 / main §6 | Domain is Frobenius Sym_3, respectively L² E_l; target is the full stated function space. | Orthonormal coordinates cost sqrt(6), respectively sqrt(d_l), d_l=(l+1)(2l+1), after coordinate Cauchy estimates. Constants are not uniform in l. |
| Columnwise to column-operator control, S F12 / main §7A | C^n with Euclidean norm to the full Banach space. sum |c_j|<=sqrt(n)||c||_2. | Exact displayed e_H has sqrt(n); all angular modes remain in each column. |
| Gram formation, main (7A.10) / N27 §7 | ||F_h^*F_h-F^*F||_op <=(||F_h||_op+||F||_op)||F_h-F||_op. | A Frobenius Gram estimate costs an additional sqrt(n); N27 uses sqrt(3). |
| Linked load evaluation, main (7A.10) | Euclidean norm of the evaluation row is bounded by the operator norm C^n->C^0. | No sqrt(n) is needed if this operator error is already given. Entrywise C^0 errors first cost sqrt(n). |
| Full Gram lower bound D4 | Singular values are Euclidean; the retained degree-l block only gives a lower bound on the full Gram. | All factors (4pi n)^2 and the final (l+1)^8 remain unchanged. Other degrees contribute a positive matrix. |
| Passive extension E4 and rank-one formula, main §8 | Matrix operator norm bound 3||Y||_op/sigma_min X, respectively 3||r||_2/||z||_2. | If used as a geometric target, ||A||_F<=sqrt(n)||A||_op. At fixed n, t_h²||A||_F=o(h³). |
| Coefficient inverse, main §8 and N27 §11 | Im(z*(A-ikG)z)=-k z*Gz gives sigma_min>=kg. Thus inverse operator norm <=1/(kg). | Frobenius bound is sqrt(n)/(kg), or sqrt(3)/(kg_*) in N27. Both carrying estimates have been rewritten and proved. |
| Inverse perturbation, main (8.1), S F13, N27 §11 | Gram error is operator norm; actual inverse <=2/(kg), acting on Euclidean load/vector errors. | A Frobenius bound on the Gram error can be substituted as an upper bound with no new factor. No Frobenius inverse is multiplied by a vector as if dimension-free. |
| Actual response error, main (8.2) / N27 (11.1) | Column Banach operator norms times Euclidean coefficient norms, plus separate full background norm. | No unnormalized error is multiplied by the divergent alpha_h. |
| N27 even-source covariance and lower bound S5/(11.2) | Exact covariance is a trace identity. Use ||E||_HS<=||EM^(-1)||_HS||M||_op. | The denominator is ||M||_op². The inverse upper bound is also operator norm; HS and matrix Frobenius are not conflated. |
| Conditional wall inverse, main §9 / N27 §11 | A separately supplied real Banach-space right inverse, not a finite matrix inverse. | No value or existence of that inverse is asserted. |

The native A=0 countertest is now explicitly included:
||(-ikG)^(-1)||_F=k^(-1)(sum lambda_j(G)^(-2))^(1/2), while its
operator norm is 1/(k lambda_min G). For n>1 this forbids the rejected
Frobenius estimate.

The quantitative conclusions are consequently precise. The geometric
Frobenius-to-L² inverse retains its degree-independent bound. D4 retains
its polynomial bound on the full normalized Gram. It implies
||G^(-1)||_op <= (l+1)^8/(c_cell w_min² k) and
||(A-ikG)^(-1)||_op <= (l+1)^8/(c_cell w_min² k²).
Their Frobenius variants multiply by sqrt(n). These observations do not
make the complementary inverse, aperture threshold, analytic wall atlas,
or phase-conditioned choice of A uniform in l.

No uncorrected historical norm inequality is incorporated into P.md.
