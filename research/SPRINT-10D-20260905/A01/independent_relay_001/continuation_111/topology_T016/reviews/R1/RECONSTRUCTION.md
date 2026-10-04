# R1 independent mathematical reconstruction of packet001

This is supporting work for the first independent report, limited to the byte-bound T016 packet. It contains no carrying repair, replacement theorem, or new research claim. All indices in the calculation below use column j=0,1 for the two real phase coordinates; these are columns 1,2 in the statement's matrix notation.

## 1. Exact seed, forcing and imported computation

The prescribed radii satisfy b-a=2pi, ab=tau0 and 2tau0^2+15tau0+75-20pi^2=0. These identities give the degree-0 and degree-3 resonances. The decomposition

    phi_l(r)=-i H_l(a)j_l(r)+i j_l(a)H_l(r)

has the stated signs. The Wronskian gives phi'_l(a)=-a^-2 and phi'_l(b)=-1/(b^2 E_l) at the resonant degrees. Since v>0, the imaginary part of either real-sphere normal factor can vanish only where P3=0; the remaining constant factor is nonzero there. The seed has both whole zero walls, a strictly positive shell gap, and only its scattered summand is outgoing.

The complete plane coefficients are (2l+1)i^l j_l. Removing the actual outgoing continuation of its inner trace gives f_l=(2l+1)i^l[j_l(b)-E_l j_l(a)]. Phase normalization yields cos(chi)f+sin(chi)(-if). These are two real coordinates of one fixed plane, not two independently admitted incident fields. Expanding Im(Bsharp Fwall)=0 yields exactly A and r in the statement, including both factors in M ei M and the minus sign in -v beta M Re g. At the seed only, row zero is redundant because ei0=ei3=f0=f3=0 and alpha E0=beta E3.

The four supplied nonnegative M coefficients follow by applying the Legendre multiplication recurrence three times. Their column sum is one, M_(n+3,n)>=5/16, and the complete shifted row support is max(0,n-3)..n+9. In particular, two-M feedback to smaller columns is present.

I read the old finite-certificate algorithm, literal data and full infinite proof. The old algorithm's decimal intervals use separately directed endpoints; midpoint inverses and midpoint trial vectors are only exact finite-decimal candidates. Their validity is established by subsequent interval residuals, not by midpoint elimination. The first 32 rows include all columns through 40. The data show one parameter cell covering the whole I, so one fixed rational preconditioner P=diag(Rpre,I) is available throughout I. The bound on I-P Bhigh is on the entire operator after adjoining the analytic tail, not just its square head. Its finite head implies Rpre is invertible. Thus P and I-P Bhigh supply a two-sided inverse on ell-infinity.

The scalar lineage was additionally checked without running that old solver. Exact rational Machin sums enclose the supplied pi; the polynomial in a obtained from the two identities above brackets the supplied a interval at both endpoints; exact rational interval arithmetic validates b, qbar, alpha, gamma and the resonant beta expression. The packet's old source differs from the embedded original source only in importing os and guarding a Windows path-prefix operation. Four standalone old proof files equal their embedded C105 copies byte for byte. The full old CERT objects agree. No old finite inverse or degree-200 solve was replayed.

For every degree l>=32, the positive irregular recurrence ratio stays in [.97,1]. Its normalized product loses less than 49/(2*.97*63)<1/2. Together with the entire regular series this proves the stated two-sided y estimates, the real propagation ratios and the degree-dependent small imaginary part. Those estimates, not sampled tail entries, give the all-row tail bound <.035965, including backward columns. The full derivative source r'_j uses the four source degrees n,n+2,n+4,n+6. The displayed coefficient bound 288/(.049 qbar)<60000 and b^2/a<70 gives |r'_j/D_n|<=3G_n. The same calculation for r_j gives G_n. Since G_(n+1)/G_n=70/(2n+1), the largest value for n>=32 is G35; its supplied integer bracket was independently checked.

The degree-200 endpoint candidates are different from the new dual trial. Their old residual check runs through shifted row 203. At n>=204 every candidate contribution vanishes by the exact bandwidth, so G204 bounds all remaining residuals. This plus the complete inverse and the full low-row sums proves the two endpoint determinant enclosures. The record check separately verifies the interval determinant products from the recorded compatibility entries at both endpoints. I do not attribute a fresh endpoint solve to this review.

## 2. Fixed normalization and derivatives in the complete space

For n>=32, the two-M term cannot enter A_(n+3,n) by parity. The actual tail denominator is affine in u and nonzero. The displayed bound on D'_n/D_n gives |D_n(u)/Dstar_n-1|<.055e-18. Head denominators do not move. P commutes with this tail row rescaling, so the old contraction yields ||I-PT||<.289 and ||T^-1||<5.623/.711<8. The solution for the fixed-Dstar equation is the same actual h_j as in the old moving-D equation.

Writing K=I-PT=K0+K1 x+K2 x^2, x=(u-.085)/.005, evaluation at 0,+1,-1 gives the three stated coefficient bounds. Consequently ||K'||<=289 and

    ||T^-1 T'|| <= 289/.711 < 407.

This bound involves P T', not an unjustified division by P or a finite inverse. The same quadratic bound gives a common complex strip with ||K||<1. V_j is affine and its separately derived full tail and derivative tail are bounded there. Resolvent differentiation is therefore legitimate in operator norm. For real u,

    h'_j=T^-1 V'_j-T^-1 T' h_j,
    ||h_j||<=8 Vmax_j,
    ||h'_j||<=8 Vprime_max_j+407(8 Vmax_j).

The finite head is evaluated directly; the infinite source bounds use G35 and 3G35 with the fixed-Dstar factor. No unknown source coordinate is set to zero.

The old Hilbert completion also has a valid separate argument. On a sufficiently late weighted tail the forward shifts remain small and the superfactorial backward shifts remain small, even after conjugation by exp(sigma n)(n+1)^(-1/4). Row and column Schur bounds give a Hilbert tail inverse. A positive-width vector is bounded; uniqueness on the unweighted tail identifies the Hilbert solution with the already constructed ell-infinity solution with the same head. This proves membership and surjectivity, not just formal agreement of matrices. It supplies the old analytic section's spaces; it is not substituted for the ell-infinity/finite-ell1 pairing in the new computation.

## 3. New enclosure semantics and all residual coordinates

The new interval primitives use BigInt endpoints on the 10^-110 grid. Negative floor division is corrected, reciprocals reverse endpoints and reject intervals containing zero, and multiplication checks all four products. The small Number operations are integer indices and rational-coefficient numerators/denominators well below 2^53. Neither a floating Bessel calculation nor floating physics enters.

The finite Hankel polynomial is an exact formula, not a radial truncation. Using b-a=2pi gives E_l=(a/b)S_l(b)/S_l(a). The Wronskian identity gives

    exp(ia) f_l=(2l+1)(-1)^l ei_l conjugate(S_l(a))/a.

The code then multiplies by cos(a)-i sin(a); the phase sign is correct. The 80-term trigonometric formula has a valid 1/80! bound because 0<a<1. Exact resonances at l=0,3 are used. Although the code stores modes only through 40, every participating intermediate degree is present: its largest actual matrix row is 34, hence a nonzero first M factor requires intermediate degree at most 37. Larger omitted intermediate indices have zero coefficient in those evaluations. The infinite physical field is covered separately by the proved tail estimates.

A Taylor-model polynomial has interval coefficients and a bounded function remainder. These coefficients need not be exact derivatives. Multiplication carries every degree up to 16 and transfers degrees 9..16 and all remainder products into the new remainder. For division, any enclosed polynomial q is completed by the full residual (a-bq)/b on the whole domain. Odd and positive even powers are bounded with the appropriate ranges. Lost dependence only enlarges these sets.

The derivative code constructs a separate actual-u first jet with u'=1, even though its value variable is x=200(u-.085). Products and quotients propagate derivatives by exact chain rules. The quotient formula is (a'-(a/b)b')/b. There is no differentiation of an unknown Taylor remainder. Symbolic unit pivots and eliminated zero entries may be replaced by exact 1 and 0 with zero derivatives: they refer to the underlying exact rational Gaussian identities, not to midpoint rows. All divisions are guarded throughout I.

For Q obtained by deleting the lower triangular entries in rows n>=12, the transposed 12-column solve followed by the ascending 20-column recurrence solves psi Q=b. Keeping two backward-feedback corrections gives

    b-(psi0+psi1+psi2)T_FF=-psi2 Delta.

Columns 32..40 are computed directly, and every later coordinate is exactly zero by bandwidth. Thus the 32 inner and 9 outer residual coordinates are the entire dual defect. Differentiating the same exact identities gives the entire derivative defect, with the same support. The independently written record check visits all output intervals and verifies the complete residual sums for N and both value/derivative adjoints. The reproduced files retain every coordinate and every polynomial coefficient/remainder.

For a finite row psi, (L-psi T)h is bounded by its finite ell1 norm times ||h||infinity. This requires no identification of the full dual of ell-infinity with ell1. For the signed N trial the forcing is the second phase column j=1, so

    N=(R22 L1-R12 L2)h_1.

The cancellation of the two raw R products is exact. The full source norm, about 2.25e19 before the inverse factor, remains in the error bound. The very small dual defect is what makes the new estimate useful. The whole-interval output gives 108.707909<N<145.810426 after complete error enlargement, hence N>108.

For each low row and phase, the exact decomposition is

    C=a+e h,
    C'=a'+e' h+e h'.

Both defect terms are paid. In each of the four differentiated determinant products the error is bounded by eA|b|+eB|a|+eA eB. All four cross terms are included. The independently checked exact record arithmetic gives the strict rounded enclosure

    -14655747 < F' < -4876522 < -4800000.

The bound uses the exact output intervals: combining separately rounded displays for approximate F' and its error would unnecessarily lose a unit in the lower bound. The entry bounds |C_rj|<1000 and |C'_rj|<60000 also follow from the full errors.

## 4. Common analytic section, physical domains and retained constant row

This step is essential to the physical consequence. The numerical result alone is not a proof of a nonlinear section. I reconstructed the used C095 foundations and C105 Parts I–V, not their historical descriptions of acceptance.

The old meridian space has twelve bounded logarithmic derivatives on an annulus, with H_infinity greater than the largest log(1/Q) plus a fixed positive inner width. X_L controls the entire regular input on a fixed larger complex compact. The conformal formulas for M,J,Z have removable pole divided differences. Their actual material-outward normal is (r sqrt J)^-1 partial_s and their area density is r^2 M sqrt J. Neither is reset to its spherical value.

The full exterior conormal is the variational inverse on a fixed truncated exterior with the exact outgoing outer spherical DtN. The proof first obtains a bounded spherical inverse and then a norm-small complex coefficient perturbation. Its sign agrees with material-outward normals. The quarter-power angular norm comes from the exact complex-rotation weight P_l(cosh(2tau)), rather than from an unproved spatial-analyticity upgrade. The repaired higher-order estimate uses the differentiated input: A_tau^(r+1/4) to A_tau^(r-3/4), only r=0,4. The r=4 input is not replaced by an undifferentiated r=0 input.

In the meridian gauge y=exp(s/2)sqrt(M)w, the exact potential includes (J/M^2-1)/(4(1-mu^2)); its pole singularities cancel. The Green equation retains the actual outgoing conormal at the outer wall. Its increasing angular width cancels the forward radial decay in all degrees; it is not a shell Dirichlet inverse and needs no shell spectral nonresonance. The spherical transfer uses every Hankel degree, with nonzero denominators. Perturbation in that normalized full space gives the physical transfer. Its outgoing gluing is only imposed on w, not on the incident-plus-scattered field.

The real projection divides by b_R, close to the nonzero constant alpha on the whole complex ellipse. It does not divide by individual complex normal factors. The output multiplication factors are transported through Q^-N before comparison with the seed. For complex Q, multiplication by Q^N is the isometric identification of the two weighted coefficient spaces up to harmless diagonal phases. The exact normalizer on high row n+3 is (Q/qbar)^(n+1)D_n(u), and both low rows retain their actual coordinates. All multiplier remainders and both complete source response columns enter the perturbation estimate. This gives a full augmented inverse with a uniform small-neighborhood bound independent of the angular loss delta.

C105 complexifies real coefficient coordinates with paired plus/minus fields and outgoing/incoming companion solvers. The minus companion is a proof device; it is not a second free physical incidence. The paired Green identity on the same shell supplies the missing constant. Its seed coefficient is -8pi i b^2 v alpha, nonzero, and remains so with the actual normals and area. The real form has coefficient -4pi b^2 v alpha. The inner value terms vanish; inner normal sources have already entered the inverse. Consequently the full residual, including its constant mode, has the quadratic bound, rather than only its projection.

Both real normal speeds are reconstructed by one Laurent map, including the two means and dQ=Q(A0-B0). The outer tangential transport term is retained; the exact inner trace makes its inner counterpart zero. Uniform estimates are delta^-15 for the geometry correction and delta^-40 for the new residual. The double-exponential residual majorant makes these corrections summable while preserving positive limiting width and all source/geometry margins.

For analyticity, the crucial point is C105's one fixed external parameter domain. Initial paired residuals are uniformly O(t) there; a single small t disk closes every complex step by the same majorant. Local operator holomorphy is justified on fixed smaller Banach widths around arbitrary complex states. Uniqueness identifies overlapping constructions and choices of smaller width. The local state radii may shrink with delta_n without shrinking the external t,u,chi domain. Uniform summability on that external domain permits Banach Cauchy formulas to pass to the limit. Thus this same old selected section, its controls and its fixed-space physical recovery are analytic. Merely analytic individual iterates would not have sufficed.

At t=0 its geometry and center do not depend on lambda. Analytic division by t therefore gives G=G_seed+t W_G and z=t W_z. The first-step augmented equation has sign Ah-d_j P_j=r, so c/t at zero is C(u)e(chi); subsequent increments are O(t^2). The actual exterior inverse and radial chart recovery remain on fixed smaller domains. Positive radius, injective embeddings, strict nesting and connected complete exteriors persist. The source continuation proof gives a fixed generating sphere strictly inside the inner body with positive clearance; after centering its center is -z e3.

## 5. Root, phases and local inverse

The two old endpoint signs and the new strict negative derivative give exactly one interior, simple u root. At it C has rank one: a zero 2-by-2 matrix would have zero determinant derivative. Its real unit kernel contains exactly two antipodal vectors. At either corresponding phase,

    det[C'e,CJe]=F'(u*).

This identity comes from differentiating det[Ce,CJe] at fixed phase and using Ce=0; no eigenvalue-simplicity assumption is needed. The actual first-order factor c/t makes this matrix exactly D_lambda d, not a surrogate response core.

The entry bounds give first-column entries <120000 and second-column entries <2000. The adjugate infinity norm is <240000; dividing by |F'| gives <1/20. The Euclidean norm is at most sqrt(2) times the infinity norm, so <1/10. This is the explicitly justified transition from the infinite ell-infinity/finite ell1 proof to Euclidean parameter norms.

Take two disjoint small parameter balls inside the old common domain. Compact-domain derivative bounds allow ||D_lambda d-B_*||_2<=5 and (1/10)B_t tau<=r/4. The preconditioned map is a contraction of the radius-r ball and its zero lies in the radius-r/2 ball. The averaged Jacobian on a segment to the zero also has inverse norm <=1/5. This proves the quantitative estimate |Delta lambda|<=|c|/(5t), not an invalid vector mean-value assertion. Analyticity gives two analytic graphs. On the compact remainder of I times S1, d(0,lambda) has a positive minimum, so uniform convergence excludes other small-positive-t zeros. At t=0 c itself vanishes on the whole cylinder; the isolation claim properly concerns d.

An old zero-control arc germ with t>0 must lie on one graph, but its own ramified parameter is not changed. The choice tau/4 specifies a positive mathematical state inside the proved domain; it is not a numerically certified value of tau or a claim about an earlier finite state.

## 6. Positive-width physical columns

The complete combined-field inverse has spherical eigenvalues i a^2 H_l(a)[j'_l(a)-i j_l(a)], nonzero and tending to 1/2. For complex C2 radial graphs close to the sphere, the kernel difference is bounded by C epsilon/|omega-omega'|; Schur estimates and the diagonal-strip limit give bounded inversion and norm holomorphy on L2. Exterior jump signs give the scattered trace -Q_j,z. Whole exterior uniqueness identifies the potential with the actual solver.

The A–B gap supplies an actual common complex kernel neighborhood. The squared-distance perturbation is at most 2D epsilon+epsilon^2; taking it below half the squared real gap keeps the principal square root nonsingular. In the separated kernel both N_A=J_A nu_A and J_A remain the actual complexified factors. An L2 density then produces a bounded holomorphic outer trace on a fixed complex angular tube. The actual source is entire and has its translated center -z e3; no new point source is inserted.

Axisymmetry and rotation covariance make the response even and periodic in theta. It descends through mu=cos(theta), including both poles by the even local expansions. Polynomial approximation on a smaller Bernstein ellipse gives exponential bounds for every normalized Legendre coefficient. Choosing one strictly smaller width rho makes the complete A_rho^(1/4) sum converge, and Banach Cauchy formulas give parameter derivatives in that same space. This supplies spatial width by the separated physical kernel, not by parameter analyticity into H1.

For the unnormalized P_l coefficients of the statement, the normalized squared weight differs by the factor 4pi(l+1)/(2l+1), bounded above and below. Thus the collar norm and the stated Y are equivalent with fixed constants. They are not identified with unweighted physical L2.

At the seed Gamma_j=exp(i chi)gamma zeta P_j/(alpha v). The two mode columns are orthogonal in the stated Y; |zeta| is uniformly positive. Hence Gamma has positive lower and finite upper Euclidean-to-Y bounds. Parameter analyticity and a single t shrinking preserve them for the actual complete deformed responses. Since the same augmented section has whole outer zero trace, complex linearity of the same exterior solver gives exactly

    R_phys=-Gamma c.

This is a vector identity, not componentwise division by c. It retains the changed high harmonics of both response columns. Every evaluation at B is in the actual fluid of A.

## 7. Finite correction, costs and source frame

At fixed positive t, evaluating the section at its corresponding root is a finite nonlinear construction. At that endpoint c=0, so the whole inner and outer wall traces for g vanish. The outgoing solution restricted to B's full exterior equals B's own scattered solution by uniqueness. Neither field is evaluated in the other's solid. This proves equality for the auxiliary illumination g, not for p alone.

Off the zero set the actual unaugmented scattered field is w=w_aug-sum c_j P_A[-Q_j,z|A]. Its derivative bounds must include control changes and changes of each response. The fixed-space analytic recovery does so. From E>=a_Gamma|c| and the parameter inverse,

    |Delta lambda|<=E/(5a_Gamma t).

Since D_lambda G=t D_lambda W_G and D_lambda z=t D_lambda W_z, geometry and center costs are O(E). Incident and field derivatives already have nonzero seed parameter dependence, so their correct bounds are O(E/t). Integrating these actual derivative bounds on the local parameter segment proves all five stated finite-step estimates. The protected gap, embedding, source, parameter and generating-sphere margins follow from the separately listed Lipschitz inequalities; no preservation is inferred merely from finite total length.

The full residual derivative is -t[Gamma Dd+(D Gamma)d]. Its second-order bound contains Gamma D2d, both mixed products and (D2 Gamma)d. The frozen proof retains each term, including those proportional to a nonzero residual. Off-zero tangential transport is already in the actual finite maps. It does not incorrectly apply the full-zero translation identity there.

The true centering is x=y-z e3 with U(x)=exp(-iz)Uhat(x+z e3). Hence exp(-iz)p(x+z e3)=p(x), the source translation derivative is +(partial3-i), and it appears once. On a currently centered body the barycenter differential is Vol(A)^-1 integral_boundaryA x3 h dS. The expression (y3-z) belongs to the uncentered frame only. The supplied repair's formulas and this theorem agree on that distinction. At a full zero, differentiating (partial3-i)U gives L(tau_A,tau_B)=M((partial3-i)g), with the stated sign and actual material normals. Real controls do not acquire an additional independent center variable.

Finally lambda' is bounded by the actual inverse and partial_t d. Composing the fixed analytic geometry, source and truncated-exterior field maps gives bounded t-rates, including the nonzero seed source/field derivatives. The field norm includes exact outgoing DtN and complete enclosing-sphere Cauchy/far-field data. A radiating field is not asserted to belong to unweighted global H1.

## 8. Boundary of this reconstruction

No gap was found in the frozen theorem with its explicitly restricted residual class and old-section domain. No repair is proposed or self-accepted. The nonautomatic new contribution is the signed complete-source estimate and complete derivative enclosure, which convert the old local section into two transverse analytic graphs and a physical section-residual correction with the proved costs. The argument supplies neither arbitrary-Y residual control nor a larger continuation range nor the coefficient-one-plane endpoint. The first unproved extension toward that endpoint is a protected zero-control continuation beyond the old-section domain with paid full geometry/source/field costs.
