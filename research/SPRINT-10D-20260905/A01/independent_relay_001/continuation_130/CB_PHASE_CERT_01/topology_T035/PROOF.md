# Complete candidate proof: fixed-response positive transverse phase certificate
Candidate, pending independent cold reconstruction. No fresh/Lean acceptance. This proof concerns one fixed actual pair and one rigid path.

## 1. Actual operator and normalization
Normalize y=k O^T x, Oe3=d. Let c=2 and prolate surfaces xi=a1=5/4,a2=3; their axes are (3/2,3/2,5/2) and (4sqrt2,4sqrt2,6). Each entire exterior has its actual sound-soft solution U_j=exp(iy3)+s_j. Only s_j is outgoing. Set s_j=e^(ir)F_j/(4pi r)+O(r^-2). The complete T025 PROOF_A Sections1-3, included as an original dependency, constructs the smooth-domain outgoing response, the complete real angular eigenbasis of A=L+4mu², and its actual separated projections. That proof is used for its arguments, not its old conclusion or evidence label.

For real regular S_n, lambda_n lies in [n(n+1),n(n+1)+4], parity n, unit L2(-1,1) norm, S_n(1)>0. Completeness is the selfadjoint compact-resolvent spectral theorem on the regular spherical domain, and endpoint simplicity/parity are proved in the included source. Let H_n~e^(2ixi)/xi be the unique outgoing radial solution. The actual response has spheroidal coefficient f_jn=-8pi I_n(a_j)/H_n(a_j), I_n(a)=int e^(2ia mu)S_n(mu)dmu. Flux (xi²-1)Im(conj(H)H')=2 proves real nonvanishing. It does not supply a numerical denominator and is not used as one.

## 2. Complete radial expansion and its numerical tail
Write an arbitrarily real-scaled actual eigenfunction u=sum u_l P_l, s=sum u_l, N=sum 2u_l²/(2l+1). M002, included in full, derives rather than imports
 H=(2i/s)sum_l u_l i^l h_l^(1)(2xi), I_u=2sum_l u_l i^l j_l(2xi).
Its proof uses the angular Jacobi recurrence, the spherical Bessel derivative recurrence, a complete positive-tail resolvent, factorial coefficient bounds and dominated outgoing asymptotics. All real xi>1 and both poles are included; the series is not a field evaluated through material. Its angular coefficients come from the actual eigenfunction.

In particular, for x=2a, define C=sum u_l i^l j_l(x), B=sum u_l i^l h_l(x). Then the actual contribution to F is g_n u, where
 g_n=8pi i s C/(N B).                                                (2.1)
The project 4pi factor and c=2 are both present. This is invariant under nonzero real rescaling of u.

For any last retained same-parity degree L and certified Lambda>=lambda, the full next angular coefficient obeys |u_(l+2)|<=4 A_l|u_l|/((l+2)(l+3)-Lambda), A_l=(l+1)(l+2)/((2l+1)(2l+3)). Let ru=4/((L+2)(L+3)-Lambda)<1. Then the omitted l1 coefficient sum is <=|u_L|ru/(1-ru), and its weighted L2 square <=[2/(2L+5)]|u_L|²ru²/(1-ru²). The endpoint s is enclosed with the l1 bound and N with the nonnegative L2 square. The incident C error is <=sqrt(tail_L2_square/2) by the original plane's L2 norm sqrt2 and C=I/2.

The finite Hankel polynomial is
 h_l(x)=(-i)^(l+1)e^(ix)/x sum_(m=0)^l (l+m)! i^m/[m!(l-m)!(2x)^m].
The leading-term comparison gives |h_l(x)|<=e^x(2l-1)!!x^(-l-1). For x in {5/2,6}, e^x<729 follows from e<3. Set
 r=(4/x²) max(1,(L+1)(L+2)/((L+2)(L+3)-Lambda)).
If r<1, the entire omitted B error is at most
 |u_L|729(2L-1)!!x^(-L-1) r/(1-r).                                  (2.2)
To justify a bound for every higher degree, the rational ratio minus1 equals (Lambda-2l-4)/((l+2)(l+3)-Lambda); it decreases while positive, and otherwise is <=0. Thus the displayed maximum dominates all later ratios. Our fixed L=64 for even and65 for odd modes satisfies r<1 in every recorded instance. Complex rectangular errors enlarge both components, conservatively.

## 3. Finite actual eigenvalue and coefficient determination
The accompanying exact angular script computes n=0,...,17 in fixed Legendre sections through32/33, with 110-bit rational Sturm bisection. Its full proof is included, plus the six-mode extension. The residual includes BOTH the remaining finite pivot and the escaped degree34/35 coefficient, in the true weights 2/(2l+1). For the normalized polynomial v and midpoint m, rho>=||(A-m)v||. Full min-max intervals separate every other same-parity eigenvalue by g>4rho, so the spectral theorem places the actual lambda_n in [m-rho,m+rho]. No finite matrix spectrum is silently substituted for the actual infinite operator.

Integration does not use L2 closeness to control a Hankel functional. It takes ONLY those actual lambda intervals and solves complete coefficient ratios with u_n=1. This normalization is lawful: lambda lies above the entire lower same-parity block and below the entire upper block. If u_n=0, invertibility of both blocks would make u=0.

Let a_l=l(l+1)+4(beta_l²+beta_(l+1)²), b_l²=16 beta_(l+1)² beta_(l+2)². For the complete upper tail starting at L, its Schur pivot t_L satisfies
 L(L+1)-lambda <=t_L<=a_L-lambda.
Indeed the compressed operator is >=L(L+1)I, so its resolvent diagonal is <=1/(L(L+1)-lambda); conversely elimination subtracts a nonnegative quadratic form from a_L-lambda. Propagate t_l=a_l-lambda-b_l²/t_(l+2) backwards. All these pivots remain positive. The finite lower pivots are negative and propagated from the parity bottom. The actual unnormalized ratios use the exact rational down/up entries printed in the script. Interval evaluation with outward rounding therefore contains every actual u_l through L. This retains both infinite upper-tail return and the eigenvalue uncertainty.

## 4. Complete high spheroidal response tail, n>=18
For n>=18 normalize u_n>0. In unnormalized Legendre coordinates, 4mu² has nonnegative entries and column sums4. The lower block diagonal lambda-D_l is >=4n-2; its incoming coefficient from n is 4n(n-1)/((2n-1)(2n+1))<1. A convergent positive Neumann inverse gives u_l>=0 below n and sum_(l<n)u_l<=u_n/(4n-6). Above n the diagonal D_l-lambda is >=4n+2. The absolute Neumann estimate gives sum_(l>n)|u_l|<=4u_n/(4n-2). Conjugating by the alternating parity sign makes the upper Jacobi inverse positive (or apply the positive tail resolvent successively), so (-1)^r u_(n+2r)>=0. Smoothness ensures absolute summability and legitimizes these infinite-block equations. Hence |s|<(9/8)u_n.

Put L_l(x)=(2l-1)!!x^(-l-1). The Frobenius solution y_l is
 -y_l(x)/L_l(x)=sum_(m>=0) (-1)^m (x²/4)^m/[m!(1/2-l)_m].             (4.1)
This identity follows by substitution in the spherical Bessel equation, matching the leading singular coefficient, and parity: the regular j_l addition has opposite parity, so is absent for the standard y_l fixed by y_0=-cos(x)/x and its recurrence. The series converges by its coefficient ratio. Terms0,...,l are positive. Starting at m=l, successive terms alternate with magnitude ratio x²/[2(m+1)|2m+1-2l|], at most36/38<1 for l>=18,x<=6, then decreasing. Pairing that alternating tail gives -y_l(x)>=L_l(x).

The finite Hankel polynomial implies |y_l|<=|h_l|<512L_l for x<=6. The bound e^6<512 is established by the exact exponential sum and geometric remainder in B's supplied rational check; it can also be proved from e<11/4 and (11/4)^6<512. For e<11/4, sum through1/3! is8/3, and the tail starting1/4! is <=(1/24)/(1-1/5)=5/96, giving87/32<11/4. Within each parity L_(l+2)/L_l=(2l+1)(2l+3)/x² is increasing. The exact comparisons L8(6)>=L0(6), L7(6)>=L1(6) show max_(l<n,same parity)L_l(x)<=L_(n-2)(x) for n>=18 and x=5/2,6.

After rotating the full radial sum by i^(-n), every upper Neumann term has the same negative sign; the j terms lie in the perpendicular real component. The lower block can oppose it by at most
 512 u_n L_(n-2)/(4n-6) <= u_n L_n *18432/76230 <u_n L_n/4.
Consequently |H_n(a)| >=(2/|s|)(3/4)u_n L_n >=(4/3)L_n. Since the ACTUAL unit angular plane projection is <=sqrt2,
 |f_jn|<=6pi sqrt2 (2a_j)^(n+1)/(2n-1)!!.
The full omitted L2 norm squared is therefore bounded by
 h_j²=72pi² (2a_j)^38/(35!!)^2 /[1-(2a_j/37)^2].                   (4.2)
No unquantified DtN norm enters this tail.

## 5. Ordinary-output coefficients, two interfaces and all errors
Let e_l=sqrt((2l+1)/2)P_l. For l<=22 compute sqrt(2/(2l+1))sum_(n<18)g_jn u_nl by interval arithmetic, and enlarge each real/imaginary component by h_j from (4.2). This encloses the exact ordinary coefficient a_jl of the FULL response, not just the finite spheroidal head. The ordinary tail beyond N=20 is bounded by
 epsilon_j <=sum_(n<18)|g_jn| ||sum_(l>20)u_nl P_l||_L2 +h_j,
using every retained coefficient through64/65 plus its infinite angular tail. The total axial norm is bounded by sqrt(sum_(n<18)|g_jn|²N_n+h_j²), using actual orthogonality.

Twice applying mu e_l=beta_(l+1)e_(l+1)+beta_l e_(l-1) gives the task's band expression. The code includes all diagonal l<=20 and cross terms l=0,...,20; l=19,20 are BOTH interfaces to21,22. The remainder is precisely the bilinear pairing of the two l>20 tails through multiplication by1-mu², whose L2 operator norm is<=1. Hence the final tail error is <=pi epsilon_1 epsilon_2. All finite coefficient intervals, normalization, angular, radial, high-n, output, interface and rounding errors have already entered before this final enlargement.

Azimuthal integration gives K4=(3pi/4)int_-1^1(1-mu²)²|F1F2|dmu <=(3pi/4)||F1||_L2||F2||_L2. This is the bound evaluated with the preceding complete norms.

## 6. Exact execution, failures and asserted rational conclusions
Angular calculations use Python standard-library Fraction and integer square roots. Radial integration uses exact Fraction arithmetic with outward absolute dyadic rounding. Trigonometric polynomials of degree159 have real Taylor remainder <=x^160/160!. The regular j_l sum keeps100 terms and bounds its decreasing absolute tail by the first omitted term divided by1 minus the next ratio. Pi uses 16atan(1/5)-4atan(1/239), with exact100-term alternating-series remainders; the elementary tangent identity and angle range identify this as pi. Square-root enclosures are constructed from exact integer isqrt bounds; the angular helper additionally checks the squared inequalities. Division asserts zero is excluded. Complex division uses the nonnegative squared-modulus enclosure.

Run001 at240bits failed a denominator assertion, because its absolute grid underresolved high angular coefficients before multiplying by large Hankel values. It was not discarded or interpreted as a zero of H. The immutable run002 raises only the grid to768bits; same fixed geometry, modes0..17, radial degree64/65 and outputN20. It returned exit0 and all36 radial denominators separated from zero. Exact output fractions give
 352 < Theta < 353,       K4 < 4940.                                (6.1)
The tighter outward decimal interval is [352.45227393028919,352.87763860232515]; K4<4938.75838113944177. These decimals are outward renderings of rational endpoints, not floating scattering. RESULT.json and every actual mode/error return are included and hash-bound. The proof relies on the algorithms and full estimates above, not passed flags alone. Reproduction must preserve the frozen files: copy the packet corpus to a review-local working directory before running its scripts.

## 7. Same finite path and physical implication
For D1(tau)=D1+tau e1, d=e3, actual exterior uniqueness gives F1_tau(theta)=e^(-i tau theta1)F1(theta). The full source is unchanged because e1.d=0. Axisymmetry of the original F1,F2 cancels the odd azimuthal sine term, so for E_y=||F1_tau-F2||²/2,
 E_y(tau)-E_y(0)=int(1-cos(tau theta1))Re(F1 conj F2).
Taylor's pointwise remainder gives |Delta E-Theta tau²/2|<=K4 tau^4/24. By (6.1), for 0<tau²<=2/5 (which is <6*352/4940),
 E_y(tau)-E_y(0)>=88 tau²>0.                                      (7.1)
Restore physical length tau/k and energy E_x=E_y/k²: growth is >=88tau²/k².

The complete geometry/strong-cost proof is included as GEOMETRY.md. For |tau|<=1 the inner body is contained in radius7/2 and the outer contains radius4sqrt2, giving gap>=4sqrt2-7/2. The fixed ball B_(1/2)(5e3) witnesses differentness. Both materials, entire boundaries and own exteriors stay connected and materials remain ball-like. Reaches are9/10 and16/3. A smooth ambient translation supported inside radius5 fixes the outer wall and enclosing sphere. No opposing-solid field evaluation occurs.

In GEOMETRY.md's explicit six-chart C^{6,1/2} norm, eta=e1.nu=5omega1/sqrt(25-16omega3²) has norm<=57078377648739. The integrated physical normal-speed cost in the transported atlas is <=|tau|57078377648739/k. The actual local graph acceleration is -II(e1_T,e1_T), with its separate proved bound; it is not a straight normal graph and no stationarity is assumed. The local normal graph is only used where paid; the larger finite rigid path is defined directly.

## 8. Exact scope and first remaining arrow
This establishes a positive transverse response calibration for one old-excluded confocal anchor and its specified small transverse path. It supplies neither a contraction, a near-root, a new protected matching range, an exact original-plane equal-data pair, nor CB/SC uniqueness. Those targets remain unresolved. Standard separation/radial series/band algebra/rigid translation are reused tools; the proposed current increment is the all-error actual cross-response sign and its finite-path consequence. Worldwide/corpus firstness is not claimed. The next physical arrow would require a different paid source-correlated real deformation with a full error decrease; this certificate does not forbid one and does not authorize a next stage.

