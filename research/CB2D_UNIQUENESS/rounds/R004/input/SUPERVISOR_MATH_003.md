# Candidate actual offset calculation: full signed-mode energy, not a free A

Supervisor author calculation for immediate reconstruction by main/A/C. This is not independently reviewed, not a new physical illumination, and not an exclusion. It develops SUPERVISOR_MATH_002 into a specific proposed answer for the existing actual K. The basis functions below only decompose the ORIGINAL outgoing s determined by the original F; no new obstacle problem, chosen density or matching experiment is solved.

## Candidate statement

Use the original global coordinates and Fourier coefficients F_m=(1/(2pi)) integral F(theta)exp(-im theta)dtheta. Let T0 be the entire primitive normalized T0(0,0)=0 in (S1) of SUPERVISOR_MATH_002. I obtain the candidate

    K(z,w)=T0(z,w)-sum_(m in Z\{0}) sign(m)|F_m|^2.       (S2)

In particular K(0,0)=-sum sign(m)|F_m|^2. This sum is convergent, signed, and determined by the full ORIGINAL data. It is NOT ||F||^2/(2pi), is not asserted nonzero, and must not be turned into a positive constant. The origin can lie in material: K and T0 are entire mathematical functions, not the physical field there.

## Modal derivation to check carefully

Outside a sufficiently large original circle, write the exact convergent original expansion

    H=sum h_m J_m(kr) exp(im theta), h_m=i^m F_m,
    s=(i/4)sum h_m H_m^(1)(kr) exp(im theta).

The project's radiation normalization gives these factors: H_m^(1)(kr) has leading sqrt(2/(pi kr))exp(i(kr-m*pi/2-pi/4)); multiplying (i/4)i^m gives precisely exp(i*pi/4)/sqrt(8*pi*kr). The reflected field is the conjugate of this same s, with H_m^(2), not a second experiment. All integer m, including m=0 and every resonant possibility, remain.

Let b(Q)=integral_lambda gamma, gamma=alpha(U,H#)-alpha(U#,H), for one positive z deck at fixed w. From the already reconstructed actual M002 convention b=-iK. The terms alpha(p,H#)-alpha(p#,H) are entire closed forms, so their projected closed-loop integrals vanish exactly. Therefore b is computed from gamma_s=alpha(s,H#)-alpha(s#,H). This is an equality for the ORIGINAL source, not removal of any mixed-source remainder; mixed trace formulas must still be retained elsewhere.

For a single diagonal modal term use H=h J_m(kr)e^(im theta), s=(i/4)h H_m^(1)(kr)e^(im theta). For characteristic polar variables z=r e^(i theta),w=r e^(-i theta),

    d_minus f = i r f_r dtheta - (i/r) f_theta dr,
    alpha(f(r)e^(im theta),g(r)e^(-im theta))
       = (2m/r) f g dr+i r(g f'-f g')dtheta.

Using H^(1)+H^(2)=2J and H^(1)-H^(2)=2iY, the two reflected terms cancel the dtheta coefficient and give

    gamma_s,mm = -m |h_m|^2 J_m(kr)Y_m(kr) dr/r,
    eta_mm=alpha(H_m,H_m#)=2m |h_m|^2 J_m(kr)^2 dr/r.    (S3)

The positive z deck at fixed w is r -> exp(i*pi)r and theta -> theta+pi. For m != 0, J_m(t)Y_m(t) tends to -1/(pi |m|) as t->0, while all remaining terms in the half-turn integral tend to zero; for negative m, J_-m Y_-m=J_m Y_m. Thus the entire extension of b_mm has

    b_mm(0,0)=i sign(m)|h_m|^2,
    K_mm(0,0)=i b_mm(0,0)=-sign(m)|F_m|^2.             (S4)

For m=0, (S3) is identically zero and its contribution is zero. The half-turn and negative-mode signs must be checked; do not substitute a full radial turn or a physical circle loop. The shrinking step is for the explicit individual Bessel concomitant, whose expression is analytic on its punctured characteristic cover, not an extension of the original physical U through its original source wall.

## Off-diagonal modes and infinite-series justification

For a finite outgoing expansion, polarize the bilinear expression in h_m and conjugate(h_n). Each pair has the same deck differential db_mn=-i eta_mn with eta_mn entire. Its physical-generator period is zero: the angular integral has the factor exp(i(m-n)theta) when m!=n, and the diagonal radial formula has zero angular coefficient. Hence b_mn is single-valued on the base, and because its differential has an entire primitive, it extends to C^2 up to one constant.

Under (z,w)->(exp(i beta)z,exp(-i beta)w), that pair has weight exp(i(m-n)beta). Its actual deck loop integral has the same covariance. At the fixed origin the constant must vanish unless m=n. This is coordinate covariance of modal terms, not a family of auxiliary physical measurements. Summing finite terms proves (S2) for a finite expansion.

For the original infinite expansion, do not integrate a divergent near-origin physical series. Instead choose a fixed compact deck loop with both |z| and |w| larger than a circle enclosing the original source. The original compact smooth source gives superexponential Fourier coefficient decay and normal convergence of the outgoing expansion and first derivatives on that loop. Therefore b_M converges to the ACTUAL b there. Also H_M,H_M# and their derivatives converge uniformly on compact C^2 sets, so the normalized entire primitives T0_M converge to T0. Evaluate the constants at the fixed exterior base point, then let M increase. The convergent signed sums of |F_m|^2 give (S2). Only afterward evaluate the entire K at the origin.

This convergence paragraph needs a full paid bound from the original compact source or the exact exterior multipole theorem; do not merely assert that smooth F is enough for outgoing-mode convergence at every radius. Native retrieval/primary sources can verify the precise fixed-order/small-argument Bessel identities and addition-series convergence, or derive the needed source coefficient bound directly. The actual F satisfies much more than generic smoothness because it is the Fourier transform of the fixed compact q ds.

## Potential use and limit

If correct, this determines the unknown offset in the EXISTING K rather than introducing another joint-zero condition. It exposes the signed full-modal quantity that a proposed actual-source exclusion must control. It gives no sign on an off-diagonal common component, and no proof that its value there differs from T0. Symmetry can balance positive and negative modal energies; do not infer a contradiction from N>0.

Please reconstruct rather than accept. Decide whether (S2) yields a real additional source incompatibility when coupled to H=H#=0 and the SAME actual S. If it only supplies a constant formula with no usable control, archive that exact limit and continue B's independent mixed-arrival attack; do not claim that computing an offset closes corner tails, N2, X2, or CB2D.
