# Carrying B dependency: n>=18, exactly as used by integration002

AUTHOR_RESEARCH. This frozen carrying dependency keeps the actual finite head n=0,...,17 and the high tail beginning18. The n>=12 variant and the optional N24 estimate in earlier files are unused attempts, not replacements for this chain. No independent acceptance is claimed.

## Statement

For the SAME actual axial sound-soft spheroids c=2,a1=5/4,a2=3, original incident exp(iy3), use real unit-L2(-1,1) angular S_n and outgoing H_n~exp(2i xi)/xi. In the project convention s=exp(ir)F/(4pi r), write F_j=sum f_jn S_n. Then for every n>=18, with z=2a_j,

 |H_n(a_j)| >=(4/3)(2n-1)!!z^(-n-1),
 |f_jn| <=6pi sqrt2 z^(n+1)/(2n-1)!!,
 sum_(n>=18)|f_jn|^2 <=72pi^2[z^19/35!!]^2/(1-z^2/37^2).             (T)

These bounds include every angular mode and contain no unspecified operator constant.

## Dependencies

Read completely: T025 packet005 STATEMENT_A, PROOF_A, ENDPOINT_DETAIL_A, DEPENDENCIES_AND_DELTA_A and SOURCE_BINDINGS; current three mandatory T034 sources; lead M001 and M002. The mathematical dependencies are the regular complete angular system, lambda_n in[n(n+1),n(n+1)+4], actual f_jn=-8pi I_n(a_j)/H_n(a_j), |I_n|<=sqrt2, and the exactly normalized outgoing series

 H_n=(2i/s_n)sum_l i^l u_l h_l(2xi), S_n=sum u_l P_l, s_n=S_n(1).

Lead M002 proves its ODE, full convergence, differentiated convergence and outgoing normalization. Its proof was inspected; no verdict supplies these facts. Coefficients u_l are absolutely summable by angular smoothness. Their parity is n modulo2 by continuous deformation from the simple Legendre eigenvalues; simplicity for the entire deformation follows from the regular endpoint Wronskian.

## Proof of (T)

In ordinary unnormalized Legendre coefficient coordinates, V=4mu^2 has nonnegative entries and column sums4. Only indices differing by2 couple. For n>=18 remove index n. On the lower parity block l<=n-2, lambda-D_l>=4n-2. The positive Neumann-series inverse of lambda-D_lower-V_lower has l1 norm<=1/(4n-6). Its single forcing coefficient from index n is4n(n-1)/[(2n-1)(2n+1)]<1. Therefore choosing u_n>0 gives

 u_l>=0 below n; sum_(l<n)u_l<=u_n/(4n-6).             (1)

On the upper block D_l-lambda>=4n+2, so its full inverse has l1 norm<=1/(4n-2). The forcing has l1 norm<=4u_n. Thus

 sum_(l>n)|u_l|<=4u_n/(4n-2).                           (2)

These same inverse estimates show u_n cannot vanish. Sign conjugation by(-1)^((l-n)/2) makes the upper offdiagonals negative and leaves positive diagonal. Its inverse is nonnegative by a convergent Neumann series, so (-1)^r u_(n+2r)>=0. The infinite-system assertions follow on l1, not by assuming zero coefficients after a finite cutoff. Equations(1),(2) give

 |s_n/u_n-1|<=1/(4n-6)+4/(4n-2)<=167/2310<1/8,
 0<s_n<9u_n/8.                                        (3)

Put L_l(z)=(2l-1)!! z^(-l-1). The exact spherical-Neumann Frobenius series is

 -y_l(z)=L_l(z)sum_(m>=0) z^(2m)/[2^m m! product_(r=1)^m(2l-2r+1)].   (4)

The coefficient recurrence follows directly by substituting z^(-l-1)sum b_m z^(2m) in the spherical radial ODE. It matches y0=-cos(z)/z and the integer-order recurrence, and converges for every finite z. Through m=l its terms are positive. Beginning with the pair m=l,l+1, the signs alternate and the absolute first ratio is z^2/[2(l+1)]<=36/38<1 for l>=18; subsequent ratios decrease. The alternating tail beginning m=l is nonnegative. In particular the leading m0 term yields

 -y_l(z)>=L_l(z), l>=18, z=5/2 or6.                    (5)

For all l>=0 the exact finite polynomial formula

 h_l(z)=(-i)^(l+1)e^(iz)/z sum_(m=0)^l (l+m)!/[m!(l-m)!](i/(2z))^m

gives |h_l(z)|<=exp(z)L_l(z)<512L_l(z). To see the first inequality, divide by the magnitude of the last polynomial term; the term r steps before it is bounded by z^r/r! because2^r(l)_r/(2l)_r<=1. The second inequality is certified by the saved rational24-term exponential sum plus full geometric remainder; it does not require floating arithmetic.

For a fixed parity L_(l+2)/L_l=(2l+3)(2l+1)/z^2 increases with l, so its maximum over the lower finite string is at an endpoint. Exact rational checks L8(6)>=L0(6), L7(6)>=L1(6), increasing subsequent ratios, and smaller z show L_l(z)<=L_(n-2)(z) whenever l<n of the same parity and n>=18. Rotate V_n=sum i^l u_l h_l(z) by i^(-n). The entire upper-tail imaginary component, including l=n, has one negative sign by(5) and upper coefficient sign alignment. Its magnitude is at least u_n L_n. The real j_l part cannot cancel it. All lower contamination is at most

 512 L_(n-2)sum_(l<n)u_l
 <=u_n L_n *512z^2/[(4n-6)(2n-1)(2n-3)]
 <=u_n L_n *1024/4235 <u_n L_n/4.                      (6)

Absolute convergence, already paid by M002, justifies taking this component of the full sum. Hence |V_n|>=3u_n L_n/4. From H_n=2i V_n/s_n and(3),

 |H_n| >=2*(3/4)/(9/8)*L_n=(4/3)L_n.

Using the actual coefficient f_jn=-8pi I_n/H_n and |I_n|<=sqrt2 proves the coefficient inequality in(T). Its consecutive positive majorants have ratio z/(2n+1)<=z/37 for n>=18. Sum their squares as a geometric majorant to obtain(T). This completes the carrying high-mode estimate.

## Exact computation and integration002 interface

The carrying arithmetic appears in exact_bounds_RETURN_v3.json: contamination1024/4235<1/4; angular off-n sum167/2310<1/8; endpoint factorial comparisons; rational exp(6) upper126331054945913789/313143377421875<512; and both squared tails with pi<=22/7. That run's extra n12/ordinary-N24 calculations are unused here. The n>=18 formula used by integrate_certificate_001.py/main, and inherited unchanged by002.py, is exactly(T), with its own outward pi enclosure.

Integration002 uses ordinary output N=20, not the optional N24 bound. Its `eps[j]` is the triangle sum of all eighteen actual finite-n output tails after20 plus the high-n norm from(T): each finite tail is computed from the enclosed actual angular coefficients through64/65 plus its full Schur-resolvent remainder. This is a valid ordinary-output norm bound; no substitution of spheroidal cutoff for output cutoff is made.

Both ordinary interface rows19->21 and20->22 are present: the scalar loop l=0,...,20 includes every offdiagonal term with at least one index<=20, and all required output coefficients0,...,22 are enclosed. The remaining block is Q20(1-mu^2)Q20, of operator norm<=1; therefore its complete error is pi eps1 eps2. The script separately widens EACH output coefficient component by the high-n norm(T), which is conservative for a complex coordinate. Finite-coefficient interval errors, coefficient-to-output transformation, all-n response uncertainty, both interfaces and the remaining output-tail block are thus distinct accounted terms in the code structure.

Normalization check of the code: `csum=I_u/2`, `bsum=s_u H/2i`, hence `g=8i*pi*s_u*csum/(N_u*bsum)=-8pi I_u/(N_u H)`, exactly the coefficient multiplying u(mu). The output vector multiplies by sqrt(2/(2l+1)) as required. This cross-check does not certify A's eigenvalue intervals or the whole integration code; those remain independent audit dependencies.

## Scope and first open arrow

This author result supplies the high-mode and interface/error dependency actually used in integration002. Its positive scalar interval has been reported by lead but is not inherited as acceptance. The first remaining stage arrow is independent reconstruction of the complete frozen finite-coefficient/series/tail/integration packet, followed by the required existing verifier. General CB/SC, a matched root and a claim of transverse descent do not follow from this tail lemma.
