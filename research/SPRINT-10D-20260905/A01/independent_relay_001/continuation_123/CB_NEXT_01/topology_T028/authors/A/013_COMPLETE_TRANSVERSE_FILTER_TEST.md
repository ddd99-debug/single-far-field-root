# A006: full-source transverse filtering, conservation, and real-wall closure

AUTHOR_DERIVATION; not independently reviewed or service-verified. This is ONE continued joint-generator test, not a new radius search. All fields are correlated filters of a known actual response. The standard optical identity is derived for normalization and is NOT claimed new; the contribution attempted is its exact consequence for these full actual-source generators and the separate real-wall test when conservation passes.

## 1. Physical normalization and the full optical identity

For any nonempty bounded smooth sound-soft material D with connected exterior, let U=p+s be its actual field for p=exp(ik d.x), k>0, and write

s(r omega)=exp(ikr) f(omega)/r+O(r^-2).

The complete zero wall and Green's identity imply

Im integral_(|x|=r) partial_r U conjugate(U) dS=0.

The incident self term has integral zero; the scattered self term tends to k integral_S2 |f|^2. The cross term tends to-4pi Im f(d). For completeness, integrating first in the polar variable mu=d.omega and then by parts gives, for smooth H,

integral_S2 exp(it mu)H(omega)domega
=2pi/(it)[exp(it)H(d)-exp(-it)H(-d)]+O(t^-2).

Apply this to the two cross terms, with t=kr: their leading sum is

2pi[conj(f(d))-f(d)+2Re(exp(2it)f(-d))],

whose imaginary part is-4pi Im f(d). Far-field remainder and its derivative contribute o(1); the usual full expansion is justified directly for the exact sphere series and by exterior regularity for a physical bounded obstacle. Therefore

Im f(d)=k/(4pi) integral_S2 |f(omega)|^2 domega.          (A13.1)

This identity uses the zero wall and ONLY outgoing scatter. It does not assign outgoing flux positivity to the total field. Any proposed farfield violating(A13.1) cannot be the actual same-plane farfield of a lossless sound-soft obstacle, irrespective of its shape or topology.

## 2. The directional-derivative generator fails globally

Use the exact actual U_R and nonzero real a perpendicular to d from011. The generated field V_epsilon=U_R+epsilon a.grad U_R has the original plane and correlated scatter. Its COMPLETE farfield is

f_epsilon(omega)=[1+ik epsilon(a.omega)]f_R(omega).       (A13.2)

Consequently f_epsilon(d)=f_R(d), while

||f_epsilon||_2^2-||f_R||_2^2
=k^2 epsilon^2 integral_S2 (a.omega)^2 |f_R(omega)|^2.    (A13.3)

The integral is strictly positive. The actual seed cannot have identically zero farfield: outgoing uniqueness would then give s_R=0 and contradict p's nonzero trace on the complete sphere. At a point where f_R!=0 it remains nonzero on an open patch; that patch is not contained in the great circle a.omega=0. Thus its weighted integral is positive.

For EVERY nonzero real epsilon, (A13.2) violates(A13.1), since the actual seed satisfies it. Thus this generator cannot be the full actual same-plane farfield of ANY lossless sound-soft obstacle. This strictly strengthens the near-wall failure in011, but it is still a rejection of this generator, not of the original CB/SC target. No finite-mode approximation occurs: the norm is the integral of the entire actual f_R.

The retained source is also visibly nonzero: the factor1+ik epsilon(a.omega) never vanishes for real epsilon, so a nonzero f_R stays nonzero. The cutoff source in011 cannot disappear through an entire-local-field cancellation.

## 3. Complete nonlinear positive transverse averages supply only translations

Let mu be a compactly supported probability measure on the REAL plane d-perp. Generate

V_mu(x)=integral U_R(x+y) dmu(y)

where x avoids the compact union of shifted source sets. Every translated incident is exactly p(x), so the original coefficient remains one; only translated scattered fields are averaged. This field is homogeneous Helmholtz and outgoing modulo p outside its compact source. It is an all-tail correlated source, not a prescribed set of farfield moments. Candidate materials must contain that whole source support before the generated field could be physical.

Its exact farfield is

f_mu(omega)=M(omega)f_R(omega),
M(omega)=integral exp(ik omega.y)dmu(y), M(d)=1.

Triangle inequality gives |M|<=1. More precisely the FULL radiated-norm deficit is

||f_R||_2^2-||f_mu||_2^2
=1/2 integral integral integral_S2
  |exp(ik omega.y)-exp(ik omega.y')|^2 |f_R(omega)|^2
  domega dmu(y)dmu(y').                                  (A13.4)

For every y!=y', the inner integral is positive: the phase-difference zero set has empty interior on the sphere, and f_R is nonzero on an open patch. If mu is not a point mass, the product measure gives positive mass to y!=y', so(A13.4)>0. Yet f_mu(d)=f_R(d). Optical identity(A13.1) therefore excludes EVERY non-point-mass positive compact transverse average as an actual lossless same-plane obstacle response. A point mass yields exactly U_R(x+y0), hence an actual translated sphere. The same argument applies to any nonzero actual seed with the stated incident and regular farfield; it does not depend on the sphere's separation formula.

This is a global source-class rejection of a natural nonlinear full-response generator. It does not claim signed or complex source measures are positive, and does not exclude them. Neither shared walls nor small shells enter the proof.

## 4. A genuinely complex correlated correction can pass conservation

The positivity restriction matters. To test its sharpness, take the SAME full actual sphere field, fixed a perpendicular to d, and a fixed complex c. Define the two-translate generator

W_(epsilon,c)(x)=c U_R(x+epsilon a)+(1-c)U_R(x-epsilon a),
w=2c-1.

This retains p EXACTLY because both shifts are transverse and the coefficients sum to one. Its retained sources lie at the shifted singularities (or the shifted compact cutoff supports), with no source in the hypothetical exterior after enclosing them. All original angular tails are retained and coherently mixed.

Put tau=k epsilon(a.omega). Its full farfield is

f_(epsilon,c)(omega)=[cos(tau)+i w sin(tau)]f_R(omega).

The actual sphere has f_R(omega) depending only on d.omega. Reflection of omega across the plane perpendicular to a preserves |f_R|^2 and reverses tau. Hence the odd cross term integrates to zero and

||f_(epsilon,c)||_2^2-||f_R||_2^2
=(|w|^2-1) integral_S2 sin^2(tau)|f_R|^2.                (A13.5)

For every epsilon!=0 the integral is positive by the same open-patch argument. Forward amplitude is unchanged. Thus the ENTIRE optical identity passes exactly iff |2c-1|=1. This is a whole-source equality, not a finite necessary-moment fit and not evidence that a wall exists.

There are nontranslation complex examples, e.g. c=(1+i)/2, w=i. Its multiplier is cos(tau)-sin(tau); (A13.5) is exactly zero. This disproves any inference that optical equality alone forces this complex generator to be a translation or a physical obstacle.

## 5. The same conservation-passing generator fails the real-wall test

Assume c is fixed, |w|=1 and c is neither0 nor1. Then Im w!=0. On a fixed regular sphere point nu0 with q_R!=0 and a_n=a.nu0!=0,

W_(epsilon,c)=U_R+epsilon w D U_R+O(epsilon^2).

A real radial wall displacement h would require, at first order,

[h+w a_n]q_R=0.

Its imaginary component is(Im w)a_n q_R and cannot vanish. This is not only a formal-family failure: choose alpha=arg q_R(nu0) and apply the real analytic implicit-function theorem to Re(exp(-i alpha)W_(epsilon,c)(r nu0)). Its unique real zero near R has r=R-epsilon Re(w)a_n+O(epsilon^2). At that zero the imaginary component is

epsilon |q_R(nu0)| (Im w)a_n+O(epsilon^2),

which is nonzero for sufficiently small nonzero epsilon. The same fixed-ray first-exit argument from011 excludes ANY bounded enclosing E whose complete boundary lies in a sufficiently thin fixed annulus about R. It requires no assumed axisymmetry, radial graph family or simple shell eigenvalue.

If w=1 or-1, c=1 or0, the exact generator is simply one translation and its complete sphere wall exists. Thus, among fixed two-translate mixtures, either optical conservation already fails globally, or a nontrivial conservation-passing mixture fails nearby REAL-wall closure. Only the two actual translations pass both tested gates. This does NOT classify epsilon-dependent coefficients tending to translation, arbitrary many signed/complex sources, distant walls, or nonperturbative correlated generators.

## 6. Substantive boundary and relation to the original target

This test went beyond source identities: it used a full actual original-p response to generate exact correlated all-tail candidates, paid their true compact sources and outgoing gluing, computed their complete conservation defect, constructed an exact complex family that passes that defect, and then identified its unpaid/false real-wall implication. Neither free q nor an unproved inverse was used.

It produces NO new complete two-wall pair and NO full-CB exclusion. The successful complete correction inside the tested positive family is only translation; the larger fixed two-translate complex family has the failures proved above. The next construction would need a nontranslation source correlation outside those restrictions, with a true complete real wall and then a distinct full return. No such candidate is exhibited and no automatic new family is proposed.

## Reproducibility, dependencies and evidence

Direct differentiation of the exact complete actual field; Green identity with all own walls; the printed elementary angular integration-by-parts asymptotic; compact-source convolution and translation; positivity/Fubini for the nonnegative measure; one real analytic implicit-function theorem and the elementary ray-exit argument. These dependencies are fully scoped above. No external paper theorem, exact numerical algebra, floating scattering, MFS, parameter scan, optimizer, continuation, certificate replay, reviewer verdict or verification service is a premise. Comparison basis: FULL read C098 frozen proof and its physical/source appendix; FULL C121 A003/A007/C006/C008. Conservation, translation and IFT are standard, and broader novelty is UNKNOWN.
