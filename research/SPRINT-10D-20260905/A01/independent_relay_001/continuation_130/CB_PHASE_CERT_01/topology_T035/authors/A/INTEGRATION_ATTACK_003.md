# A003 — bounded author attack on the actual integration

Terminal verdict: CHECKPOINT

No mathematical or code error was found in the inspected fixed-object integration after reconstructing the interfaces below. This is an AUTHOR followthrough, not a fresh nonauthor review or verifier acceptance. I did not rerun either integration, change a parameter/order, inspect a peer verdict, or extend discovery. The exact existing certificate002 output encloses Theta in [352.45227393028919,352.87763860232515] and K4 below4938.75838113944177. The original confocal object remains a calibration; no matching root, transverse descent, or CB/SC uniqueness follows.

## Frozen material inspected and actual return

Read FULL scripts/integrate_certificate_001.py, scripts/integrate_certificate_002.py, lead/M001_RADIAL_ALGEBRA_AND_SCHEME.md, lead/M002_RADIAL_SERIES_PROOF.md, B/001_EARLY_BOUND.md, and B/004_INTERFACE_AND_ERROR_LEDGER.md. The previously completed A proof and all MODE_00,...,MODE_17 inputs remain unchanged. I parsed the entire existing certificate002 RESULT.json and all18 RADIAL_MODE files, including all exact rational output intervals. The recorded source hashes match all18 actual A input files, the used lambda intervals contain their A intervals, all36 recorded radial-denominator-square lower bounds are positive, and each field has ordinary output coefficients0,...,22. INTEGRATION_INSPECTION_003.json binds every inspected file by bytes and SHA256 and records these checks. It is output inspection, not a duplicate scattering computation.

The initial attempted paths lead/scripts/... did not exist; the actual scripts are under T035/scripts/. The initial combined result display was truncated; the entire integration001 source was reread in ranges1–118 and119–end, integration002 was read separately in full, and every result JSON was subsequently fully parsed by the read-only inspector. No missing content was inferred from the clipped display.

Run001's preserved ERROR.txt records only an interval denominator not separated from zero. That is not evidence of a zero physical outgoing solution. Run002 imports the same mathematics and changes BITS/DEN from240 to768, reinitializes PI at that precision, and changes only its output directory. It completed and retained the positive denominator bounds. I did not reproduce run001 or assert an independently measured breakdown trace beyond the recorded exception. The user/lead's absolute-grid explanation is consistent with the code and the precision-only repair.

## 1. Actual upper and lower Schur reconstruction

Let D_l=l(l+1), a_l=D_l+4(beta_l²+beta_(l+1)²), and b_l²=down(l)up(l), using the rational unnormalized off-diagonal entries from A. For the actual same-parity tail T_L, positivity of compressed4mu² gives T_L-lambda >= (D_L-lambda)I. Its Schur pivot

 t_L = 1/<e_L,(T_L-lambda)^(-1)e_L>

therefore satisfies t_L>=D_L-lambda. Its scalar Schur complement is a_L-lambda minus a nonnegative term, so t_L<=a_L-lambda. Consequently the code's initial interval [D_L-lambda_upper,a_L-lambda_lower] contains the ACTUAL infinite-tail pivot. It is not a Dirichlet finite-section replacement.

Backward propagation t_l=a_l-lambda-b_l²/t_(l+2) is the exact tail Schur identity. With interval arithmetic and the checked positive pivots it gives u_l/u_(l-2)=-down(l-2)/t_l. For the lower finite block, the leading pivots f_l=a_l-lambda-b_(l-2)²/f_(l-2) are negative because the entire block lies below lambda_n. Its final value is at most D_(n-2)+4, strictly less than D_n for n>=2; n=0,1 have no lower block. Back substitution gives u_l/u_(l+2)=-up(l)/f_l. Both loops in the script use the correct indices and signs.

The anchor u_n=1 is legitimate: if the actual coefficient at n vanished, the invertible lower and upper blocks would force every coefficient to vanish. Scaling an eigenfunction changes neither its physical response nor the quotient used below. Dependencies between interval occurrences of lambda are discarded only to enlarge the enclosure; this cannot make the bound optimistic.

The implementation uses L=64 for even modes and L=65 for odd modes. The metadata's radial_angular_cutoff64 denotes the common even base, not a claim that the odd section stops at64; the report should state64/65 explicitly.

## 2. Full norm, endpoint, and incident tails

For every l beyond L, M002's actual resolvent bound gives |u_(l+2)/u_l|<=down(l)/[D_(l+2)-lambda]. Since down(l)<4 and the denominator increases, the code's r_u=4/[D_(L+2)-lambda_upper] is a uniform geometric bound less than1. Thus its tail_l1=|u_L|r_u/(1-r_u) pays the full endpoint sum, and tail_l2sq=w_(L+2)|u_L|²r_u²/(1-r_u²) pays the full L2 tail because the weights decrease. The script adds the latter as [0,tail_l2sq] to N=sum w_l u_l² and widens s=sum u_l by tail_l1. It checks s excludes0. N contains the strictly positive anchor contribution w_n.

C=sum i^l u_l j_l(x)=I_u/2. Hence its omitted angular tail has modulus at most sqrt(tail_l2sq/2), from the actual unit-amplitude plane's L2 norm sqrt2. Widening both complex components by that bound is conservative. This use of an L2 tail is valid for the bounded plane functional; the code does NOT use it for the outgoing Hankel functional.

## 3. Outgoing radial series and explicit full tail

M001's radial differential identity matches the angular recurrence: differentiating f_l=i^l h_l gives f_l''=-C_l f_(l-2)-D_l^angular f_l-A_l f_(l+2); the radial differential expression on f_l(c xi) is therefore the transposed rational angular coefficient relation. For l=0 the identity reduces to j0''=-j0/3+2j2/3, fixing its sign.

M002 supplies the required normal convergence of the full series, including differentiated series on every compact xi>1. The finite Hankel polynomial has absolute bound exp(x)(2l-1)!!/x^(l+1). Its product with the actual angular coefficient has successive bound

 r_l=(4/x²)(l+1)(l+2)/[(l+2)(l+3)-lambda].

For all l>=L, r_l is bounded by the code's r=(4/x²)max(1,(L+1)(L+2)/[(L+2)(L+3)-lambda_upper]). To see the all-l claim, write the final ratio as1+(lambda-2l-4)/[(l+2)(l+3)-lambda]. While the numerator is positive, it decreases and the positive denominator increases; after the numerator becomes nonpositive, the ratio is at most1. No asymptotic-only ratio is used.

Because x is exactly5/2 or6, exp(x)<729. Thus |u_L|729(2L-1)!!x^(-L-1)r/(1-r) bounds the COMPLETE omitted radial series, exactly as implemented. Interval uncertainties of every finite coefficient already enter the finite sum. The code checks r<1 and both actual radial denominators are separated from zero after this full tail is added.

M002's outgoing normalization is also paid: at a fixed x0>2, the finite Hankel polynomials provide a summable domination for x exp(-ix)h_l(x), uniformly x>=x0. Dominated convergence yields sum u_l i^l h_l(2xi) ~ -i s exp(2i xi)/(2xi); differentiated convergence follows with an additional polynomial l factor. Therefore H=(2i/s)B is the actual outgoing solution with H~exp(2i xi)/xi. This does not interchange infinity limits using the growing exp(x) compact-interval estimate.

## 4. Physical normalization and ordinary output conversion

For the project convention s_scattered=exp(ir)F/(4pi r), the exact separated response is

 F=-8pi sum_n [I_u(a)/(N H(a))]u.

Substituting I_u=2C and H=2i B/s gives each summand

 F_n=(8pi i s C/(N B))u.

This is precisely g=Z(0,8)*Z(PI*s)*csum/(Z(norm)*bsum). Its sign, factor2 from the plane projection, factor2 from c, normalization N, and project4pi factor all agree. There is no free source or independently chosen radial phase. Multiplication by sqrt(w_l) correctly changes the coefficient of P_l into that of the unit ordinary Legendre e_l.

## 5. Reconstructed all-n bound used by the code

The integration uses B001's n>=18 bound; it does not use B004's separate N24 or omitted n>=12 budgets. I reconstructed the specific bound needed here rather than importing a favorable label.

In the unnormalized coefficient ell1 norm, multiplication by4mu² has nonnegative entries and column sums4. The lower forcing from u_n is up(n-2)<1. Its diagonal gap is at least4n-2, so a positive Neumann inverse gives sum_(l<n)|u_l|<=u_n/(4n-6), with lower coefficients nonnegative. The upper block's diagonal gap is at least4n+2; its forcing is down(n)<4. Thus sum_(l>n)|u_l|<=4u_n/(4n-2). Conjugating by alternating signs makes its inverse positive, so i^l u_l have the same phase for l>=n. These estimates imply |s|<9u_n/8 for n>=18.

Put L_l(x)=(2l-1)!!/x^(l+1). The elementary spherical-Neumann series is

 -y_l(x)/L_l(x)=sum_(q>=0) (-1)^q(x²/4)^q/[q!(1/2-l)_q].

It follows from the l=0 cosine series and the spherical recurrence (equivalently the half-integer Frobenius series). Terms0,...,l are positive; the next is negative and the remaining signs alternate. For l>=18,x<=6, the ratio after term l is x²/[2(l+1)]<=36/38<1 and subsequent absolute ratios decrease. Pairing the tail beginning at term l therefore shows -y_l(x)>=L_l(x). This is a full-series sign, not a finite mode check.

The whole upper Neumann contribution to i^(-n)B has one negative sign and magnitude at least u_n L_n. The lower contamination is at most512 u_n L_(n-2)/(4n-6), since exp(6)<512 and |h_l|<=exp(x)L_l. The lower L_l maximum in each parity occurs at an endpoint by log-convexity; L8(6)>L0(6) and L7(6)>L1(6) give L_l<=L_(n-2) for all lower same-parity l when n>=18. These two comparisons reduce to15!!=2027025>6^8=1679616 and13!!=135135>6^6=46656; smaller x only improves them. The contamination ratio is at most18432/76230<1/4. Hence |B|>=3u_n L_n/4 and |H|=2|B|/|s|>=4L_n/3.

The unit-normalized actual incident coefficient is at mostsqrt2, so |f_jn|<=6pi sqrt2 x^(n+1)/(2n-1)!!. Squaring and summing for n>=18 gives exactly

 72pi² x^38/[(35!!)^2(1-x²/37²)],

the `sq` expression in the script. This is the full actual high-spheroidal-mode norm bound. No finite head coefficient is used to infer an unknown tail sign.

## 6. Output errors, both interfaces, and the observed interval

For each ordinary coefficient0,...,22, a unit output functional bounds the omitted spheroidal contribution by high[j]. Widening each real and imaginary component by that number is conservative even though those contributions are correlated. The separate output tail epsilon_j,20 is the triangle sum of each finite actual mode's projected tail plus the same omitted-mode norm. These are different uses of the same bound, neither an omitted term nor an assumed independent source.

The code loops through l=20. Its off-diagonals therefore retain all head pairs as well as BOTH cross-boundary rows19->21 and20->22. Exactly the block Q20(1-mu²)Q20 remains. Its norm is at most1, giving pi epsilon1 epsilon2 as the omitted error. The recorded error is in[1.02326e-15,1.02327e-15]. The recorded ordinary tail norms are enclosed above by4.38546586e-12 and7.427152154137595e-5.

The norm sum sum_n |g_n|²N_n uses genuine orthogonality of actual distinct angular eigenfunctions. Adding the high-mode square bound pays the full norm. Thus K4<=(3pi/4)||F1||_L2(-1,1)||F2||_L2(-1,1), as coded, has the correct azimuthal constant.

All rational interval operations examined round outward. The sine/cosine Taylor remainder, j_l geometric remainder, finite Hankel polynomial and Machin arctangent remainder are conservative. Square-root lower/upper endpoints use integer isqrt; complex division first checks a strictly positive lower bound for the denominator modulus square. The768-bit repair changes enclosure resolution, not the selected actual object or formulas.

The existing result therefore survives this bounded author attack: its full enclosure is strictly positive, not a descent sign. This audit found no first unsupported mathematical/code line within the reconstructed chain. The remaining acceptance arrow is independent nonauthor reconstruction and the required verifier on the exact frozen object. This author report cannot supply that independence or promote the stage's mathematical/acceptance status by itself.

## Final scope correction and completed status

The lead's complete M003_COMPLETE_CERTIFICATE_PROOF.md has now been read FULL. Its rounded bounds352<Theta<353 and K4<4940 follow from the inspected exact output. Its finite-growth implication is correct: for0<tau²<=2/5, the Taylor bound gives Delta E>=(352/2-4940*(2/5)/24)tau²=(281/3)tau²>=88tau², and physical restoration divides energy by k². This does not produce descent or a CB/SC endpoint. The additional explicit geometry/chart-norm calculations in M003 remain C's separately supplied author dependency; this bounded integration audit does not claim a new independent recomputation of those constants.

One minor evidence-wording correction is needed in M003 Section6: "Every square-root interval is checked by integer squaring" is not literally what the integration code executes. A's angular helper explicitly asserts the squared comparisons; the integration helper constructs its outward endpoints directly with integer isqrt and a conservative upper increment, without a separate squaring assertion. The correct wording is "Square-root enclosures are constructed from exact integer isqrt bounds; the angular helper additionally checks the squared inequalities." The actual interval rule is sound, so this is a provenance correction, not a mathematical rejection or a reason to rerun the calculation.

The current explicit lead instruction supersedes this report's preceding generic reference to a subsequent verifier: the known verifier permission denial remains NOT_SUBMITTED. No verifier call will be made or retried, and no acceptance is inferred from that absence. The historical sentence is retained above; INTEGRATION_ATTACK_003.v1.md preserves its exact pre-correction bytes. Two fresh nonauthor contexts are a lead-owned next action, not an action taken or an acceptance claimed by this author.

AUTHOR followthrough is COMPLETE. No concrete mathematical/code error remains within the inspected angular/radial/output integration and finite-growth implication. No integration was rerun, no new calculation branch was opened, and no owned request/process/descendant remains pending. This report is author evidence only, with verifier status NOT_SUBMITTED and nonauthor acceptance not claimed.
