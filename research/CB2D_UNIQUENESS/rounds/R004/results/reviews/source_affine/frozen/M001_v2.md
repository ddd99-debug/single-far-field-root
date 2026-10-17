# R004/M001 v2 — Actual source-action offset from the full original far field

Status: AUTHOR_RESEARCH; candidate scoped proof, not independently reviewed.
RH_MODE=RETHLAS_ONLY. This reconstructs supervisor MATH_002/003 rather than importing their conclusion. It computes the existing invariant K, not a new illumination or density. No N2/X2/CB2D exclusion is claimed.

## Exact statement and hypotheses

Let D, k, d, p, U=p+s, q and F be precisely the original legal sound-soft obstacle data. Use z=x+iy, w=x-iy, and the original fixed global coordinate origin. Let H be the entire actual source transform, H# its swap-conjugate, and let the forms and logarithmic cover be exactly R003/M002:
 alpha(f,g)=g(f_z dz-f_w dw)-f(g_z dz-g_w dw),
 gamma=alpha(U,H#)-alpha(U#,H), eta=alpha(H,H#).
A positive z deck at fixed w adds 2pi i to the source logarithm and changes U,U# by -iH/2,-iH#/2. Its gamma integral b satisfies b=-iK, where K=T-A is the invariant entire action coefficient. These conventions and the exactness/physical period proof were read in full in R003/M002 and B/SOURCE_ACTION_002, and reconstructed below as needed.

Put F_m=(2pi)^(-1) integral_0^(2pi) F(t)exp(-imt)dt,
 lambda_t=(ik/2)exp(-it), mu_t=(ik/2)exp(it).
Then
 T0(z,w)=(4pi^2)^(-1) integral integral F(t)bar(F(s))
          i cot((t-s)/2) {exp[(lambda_t-lambda_s)z+(mu_t-mu_s)w]-1} dt ds
is an entire primitive of eta with T0(0,0)=0, and the ACTUAL coefficient is
 **K(z,w)=T0(z,w)-sum_(m!=0) sign(m)|F_m|^2.**             (1)

The double integral defining T0 is ordinary after removable diagonal cancellation. The sum in (1) is absolutely convergent and signed; it is not the optical norm. The origin need not be in G: only the entire invariant is evaluated there, not the physical field.

## Bearing sources and reading boundary

Fully read in this execution:
R002 math/M_GLOBAL_LOG_LIFT_004.md;
R002 lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md;
R003 math/M_ACTION_DECK_COCYCLE_002.md;
R003 lanes/B/SOURCE_ACTION_002.md.
They specify the actual source, two phases and deck cover; no older acceptance label is used instead of their proofs. The outer-wall analyticity/normalization construction is not needed for (1), only for later application to the given S.

Primary special-function identities: DLMF 10.2.2 (J integer series), 10.8.1 (Y nonnegative integer series), 10.4.1-3 (negative integer parity and H1=J+iY, H2=J-iY), 10.2.5 (fixed-order outgoing asymptotic). Native theorem search M_SEARCH_001 found no directly applicable theorem; no retrieved theorem is imported. These identities are explicit definitions/series; the needed bounds and continuation are derived here. Raw requests and actual returns: input/M_SEARCH_001.json, runtime/M_SEARCH_001_RETURN.json, input/M_WEB_001.json, runtime/M_WEB_001_RETURN.json, input/M_WEB_002.json, runtime/M_WEB_002_RETURN.json. First web persistence failed and was paid in the immediately following call, recorded separately.

## 1. Entire primitive

The actual angular representation is H=(2pi)^(-1) integral F(t)exp(lambda_t z+mu_t w)dt, and H# uses bar(F(s))exp(-lambda_s z-mu_s w). This follows by Fubini from the compact q source and the angular J0 formula (or its exponential power series).

Near t=s modulo 2pi, the exponent difference is O(t-s), uniformly with every field derivative on compact field sets. Thus cot times (exp difference -1) has a removable singularity and uniformly bounded derivatives. Differentiation under the compact angular integral is legitimate. The two algebraic identities
 i cot((t-s)/2)(lambda_t-lambda_s)=lambda_t+lambda_s,
 i cot((t-s)/2)(mu_t-mu_s)=-(mu_t+mu_s)
give exactly dT0=eta. Normalization at zero is immediate. Reality under # follows either directly or from eta#=eta and the real normalization.

## 2. Exact modal normalization for the original fields

Choose a>0 with the original closed source contained in {|y|<=a}. Write h_m=i^m F_m. The original outgoing field, not another scattering problem, has
 H=sum_(m in Z) h_m J_m(kr)exp(im theta),
 s=(i/4)sum_(m in Z) h_m H_m^(1)(kr)exp(im theta).       (2)
The first equality follows by expanding the exponential angular representation. For the second, angular Fourier coefficients of the smooth exterior s solve the Bessel ODE; outgoing behavior removes the H2 coefficient. The original uniform far-field normalization fixes its H1 coefficient: multiplication of
 sqrt(2/(pi kr))exp[i(kr-mpi/2-pi/4)]
by (i/4)i^m gives exactly exp(i*pi/4)exp(ikr)/sqrt(8pi kr). Thus every signed m and m=0 have the asserted coefficients. No termwise asymptotic of an unproved infinite series is used: the ODE/asymptotic argument applies to each fixed Fourier coefficient first.

Reflection is the analytic continuation of the conjugate of this SAME field:
 H#=sum bar(h_m)J_m(kr)exp(-im theta),
 s#=(-i/4)sum bar(h_m)H_m^(2)(kr)exp(-im theta).
For negative m use J_-m=(-1)^m J_m and the same parity for Y and both Hankel functions; it is incorrect to replace signed angular orders by unsigned ones without these factors.

## 3. Paid normal convergence on the fixed deck loop

Set Q=integral_Gamma |q|ds. This is finite for the actual smooth source. Expanding the incident kernel gives
 F_m=-(-i)^m integral_Gamma J_m(k|y|)exp(-im arg y)q(y)ds.
For j=|m| the J series and (j+l)!>=j! give
 |F_m| <= Q exp((ka)^2/4) (ka/2)^j/j!.                 (3)
The expression at y=0 is understood by its polynomial power series, so no angular singularity is introduced.

The integer Y series is
 Y_j(t)=-(t/2)^(-j)/pi sum_(l=0)^(j-1) (j-l-1)! (t^2/4)^l/l!
       +(2/pi)log(t/2)J_j(t)
       -(t/2)^j/pi sum_(l>=0)[psi(l+1)+psi(j+l+1)]
                                  (-t^2/4)^l/[l!(j+l)!].
Here psi(n+1)=H_n-EulerGamma. On any fixed compact lifted annulus 0<c<=|t|<=C with bounded log t, the finite sum is bounded by
 (j-1)! (2/|t|)^j exp(C^2/4)/pi.
The remaining sums are at most a constant times (j+1)(C/2)^j/j!: use |psi(l+1)+psi(j+l+1)|<=C0(j+2l+2), then sum l/l! and 1/l!. Relative to (j-1)!(2/|t|)^j these remainders are uniformly bounded for j>=1, because the ratio has a factorial-squared denominator and at most exponential numerator. Thus on that lifted compact set
 |H_j^(1)(t)|+|H_j^(2)(t)| <= C1 (j-1)!(2/|t|)^j.    (4)
The constant may depend on the chosen compact set, which suffices. First derivatives satisfy the analogous bound with an extra polynomial factor in j, by termwise differentiation of these convergent series (or the directly differentiated series); m=0 is a single bounded mode.

Take a fixed positive z deck loop with |z|=R>a, w=R>a. Along it choose r=sqrt(zw) continuously, theta=(log z-log w)/(2i). Then r makes a positive HALF turn and theta increases by pi. On a sufficiently small compact neighborhood of this loop in its log cover, both |z|,|w| remain greater than a. Combining (3)-(4), for m=j>0 the singular angular factor is
 |r|^(-j)|exp(ij theta)|=|w|^(-j);
for m=-j it is |z|^(-j).
Consequently terms of the outgoing and reflected series and their first derivatives are bounded by C (j+1)^N (a/rho)^j, where rho=min(|z|,|w|)>a on the chosen compact neighborhood. These summable bounds prove normal C1 convergence there. H and H# converge normally on every compact subset of C^2, directly from their entire J series and (3).

The modal series agrees with actual s on the real exterior by its Fourier coefficients. Both are holomorphic on the local complex exterior and then on the connected log cover of the FAR exterior product {|z|>a, |w|>a}; equality on an open physical slice implies equality of all Taylor coefficients in complexified x,y, hence their analytic continuations agree. We therefore integrate the actual field on the fixed allowed loop. No infinite physical expansion is evaluated near or inside the material.

## 4. Remove only the entire incident contribution to this period

Because p,p#,H,H# solve the complex Helmholtz equation, alpha(p,H#)-alpha(p#,H) is closed and entire on C^2. Its projected closed-loop integral is zero by contraction in C^2. Therefore the ACTUAL deck integral b equals the integral of
 gamma_s=alpha(s,H#)-alpha(s#,H).
This is removal of an entire closed-form period, not removal of any regular or mixed trace remainder. The original p remains in every original phase equation and source boundary condition.

The M002 differential law gamma after one deck = gamma-i eta gives db=-i eta and b=-iK. The latter is also Sigma(T_1Q)-Sigma(Q)=-i(T-A). Physical generator periods vanish by the full original source pairing; this exactness was reconstructed in the bearing proof. It fixes K rather than allowing a normalization at will.

## 5. Finite diagonal modes and half-turn constant

For radial f,g and signed m,
 d_minus f=i r f_r dtheta-(i/r)f_theta dr,
 alpha(f(r)e^(imtheta),g(r)e^(-imtheta))
   =(2m/r)fg dr+i r(g f'-f g')dtheta.
For the diagonal coefficient h_m bar(h_m) in gamma_s, insert (2):
 gamma_s,mm=-m|h_m|^2 J_m(kr)Y_m(kr)dr/r,
 eta_mm=2m|h_m|^2 J_m(kr)^2 dr/r.                     (5)
The dtheta coefficients cancel exactly using H1+H2=2J. The positive-z deck is r -> exp(i*pi)r, not a physical circle and not a full radial revolution.

For j=|m|>=1 the displayed integer series gives, uniformly on a shrinking lifted half circle,
 J_m(t)Y_m(t)=-1/(pi j)+o(1).
All polynomial correction terms have positive powers after the leading product, and t^(2j)log t tends to zero. Negative orders have the same product. Since integral dr/r=i*pi on the half circle, the entire extension of its deck integral has
 b_mm(0,0)=i sign(m)|h_m|^2.
For m=0, (5) is identically zero. Thus K_mm(0,0)=i b_mm(0,0)=-sign(m)|F_m|^2.

This shrinking computation is for a single explicit analytic Bessel expression. It is not continuation of the original infinite field through the source.

## 6. Off-diagonal terms and the infinite limit

For each ordered pair (m,n), let gamma_mn be its polarized contribution. It is closed on the log cover of C* x C* and changes by -i eta_mn after a positive z deck, with eta_mn entire. Its physical-generator period is zero: for m!=n the angular factor exp(i(m-n)theta) integrates to zero, and for m=n (5) has no angular component. Consequently its deck integral b_mn is a well-defined holomorphic function; changing its input deck changes the integrand by an entire exact form and does not change that loop integral. Thus b_mn is single-valued on C* x C* and db_mn=-i eta_mn.

An entire normalized primitive T0_mn of eta_mn then makes b_mn+iT0_mn constant on the connected base. This proves extension to C^2 without assumptions about the original physical field inside its source. Under real rotations (z,w)->(e^(i beta)z,e^(-i beta)w), this pair and its deck integral have weight e^(i(m-n)beta). Therefore b_mn(0,0)=0 when m!=n. This covariance is of exact algebraic modal terms, not of a varied physical illumination.

Finite truncation now gives (1). For the original infinite field, normal C1 convergence on the ONE fixed exterior deck loop proves b_M -> b there. Normal entire convergence of H_M and derivatives proves T0_M -> T0, by integration along a fixed finite segment. Evaluate the invariant constants at the fixed exterior basepoint before taking M->infinity. By (3), sum |F_m|^2 converges, so the constants converge to the signed sum in (1). Only after this passage is K evaluated at the origin.

## 7. Actual-data consequence and first unpaid step

Equation (1) pays the previously unspecified offset using only the ORIGINAL complete far field. Its sign is indefinite, and it is not the nonzero norm ||F||^2/(2pi). It gives no proof that K is nonzero on every common H=H# component or that the SAME actual S cannot approach a zero-K component. The full mixed source remainder and actual arrival integers have not disappeared.

The next exact obligation for corner-only tails is a restriction on the actual reachable common components, not merely the computation (1). Positive-mass mixed arrivals remain a separate unresolved obligation. General N2, X2 and original CB2D remain unresolved. Reproduce the source bound (3), fixed-loop bound (4), signed half-turn (5), off-diagonal covariance, then take the limit at the fixed exterior basepoint. No numerical evidence, auxiliary incidence, zero-kernel assumption or finite-mode replacement is used.


## Version note
The v1 proof is preserved. This v2 specifies that the normally convergent outgoing modal series is continued only on the far exterior product, not automatically on all G x G*. This is the domain used by the fixed-loop limit. No conclusion is strengthened.
