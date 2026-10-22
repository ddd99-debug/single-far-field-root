# B006 — direct test of A003 on its actual source domain

FULL read: A/003_COMPLETE_SOURCE_GENERATOR.md and lead/003_COMPLETE_FACTOR_AND_SOURCE_TEST.md. This is an author calculation on that exact generator, not a replacement finite-mode model. A003 is not refuted: its unrestricted complex source remains unclosed.

## 1. Source identities and domain checked

Normalize k=1,d=e3 exactly as A003. Write Hsrc=i h1-h2, sigma=p Hsrc, and U_sigma=p+Phi*sigma, with both h_j real smooth supported in K subset B_rho, rho<min a. This is a compact interior source with actual clearance min a-rho>0 and finite positive wall gap inf(b-a)>0. The auxiliary potential is defined on R3\K and solves Helmholtz there; in particular its entire proposed A-exterior is legitimate. Nothing is evaluated through an unknown physical solid.

For t=|x-y|-(z-y3), direct differentiation gives partial_z t=-t/|x-y|, |grad t|^2=2t/|x-y|, Delta t=2/|x-y|. Consequently Delta Si_0(t)=2 cos(t)/|x-y| and partial_z Si_0(t)=-sin(t)/|x-y|. Thus D Si_0(t)=i exp(it)/|x-y| for D=partial_z+(i/2)Delta. A003's source normalization sigma=p(i h1-h2), including the sign on h2 and the factor 1/(4pi), is correct.

No phase-lift or rational-phase law follows from these identities. Generic source integrals have genuinely nonrational complex phase, so B004 cannot be applied to the unrestricted h1,h2. The zero walls still require U_sigma(a(omega)omega)=U_sigma(b(omega)omega)=0 for ALL omega; both complete Cauchy components would follow by its already valid same-plane/outgoing domain, exactly as A003 states.

## 2. Exact source substitution: real-amplitude corrections cannot change the field

Take another allowed source sigma+delta_sigma supported in the SAME K and set W=Phi*delta_sigma. Both U_sigma and U_sigma+W have the same coefficient-one incident plane and outgoing remainder on G=R3\cl(B_rho). This connected domain contains the WHOLE proposed shell and the containing-sphere exterior.

If a proposed finite source correction preserves phase on even one shell open patch, in the precise signed sense

    Im((U_sigma+W) conjugate(U_sigma))=0,

then B005 applies and yields W=0 on G. Hence the correction changes NEITHER complete wall trace, and neither value nor normal data on B. It cannot repair a nonzero residual at either wall. This conclusion permits complex zeros of U_sigma and W; it uses their product and analyticity, not a quotient or nonvanishing normal.

The same exact conclusion holds for an infinitesimal phase-preserving source direction: Im(W conjugate(U_sigma))=0 on a shell open patch already implies W=0. Indeed its asymptotic leading term is r^(-1)Im(exp(i r(1-omega3))w_far(omega))+O(r^(-2)); the two radial subsequences force the whole w_far to vanish. There is no smallness hypothesis or linearized geometric inverse in this argument.

Thus the unrestricted A003 generator escapes B004 only by keeping genuine phase-changing source freedom. Its real densities are two components of a complex source, not automatically two physically realized controls. Every nontrivial exterior source correction changes phase on every fluid open set.

## 3. Actual nonradiating source kernel, with ALL phases retained

The zero exterior correction in section 2 does NOT imply delta_sigma=0. For any complex psi in C_c^infinity(int K), set

    delta_sigma=-(Delta+1)psi.

Since (Delta+1)Phi=-delta, integration by parts in the compact source gives exactly

    Phi*delta_sigma=psi.

It vanishes on G and on both wall collars. This is an exact full source null direction, not a finite farfield null vector. Every harmonic coefficient and both Cauchy components vanish there. If K has no interior, the specified smooth volume-source class itself must be interpreted appropriately; nonzero C_c^infinity densities require nonempty source-support interior.

The formula translates into A003's TWO real variables without changing the original p. Put psi=p(alpha+i beta), alpha,beta real compactly supported. Since

    (Delta+1)(p(alpha+i beta))
      =p[(Delta alpha-2 partial_z beta)
             +i(Delta beta+2 partial_z alpha)],

the exact allowed null direction is

    delta_h1= -Delta beta-2 partial_z alpha,
    delta_h2=  Delta alpha-2 partial_z beta.             (6.1)

Both supports stay in K. This records explicitly why a source-density inverse is not available before quotienting its nonradiating directions.

Even the additional h2=0 restriction would have a real infinite source kernel; it is not an independent inverse. For any real compactly supported eta set psi=p D eta, D=partial_z+(i/2)Delta. Then

    (Delta+1)psi=(i/2)p(Delta^2+4 partial_z^2)eta,
    delta_h1=-(1/2)(Delta^2+4 partial_z^2)eta,
    delta_h2=0.                                         (6.2)

The potential correction equals this compactly supported psi and hence is zero at every physical wall point. The equality can also be checked on A003's complete farfield: for xi=omega-e3,

    |xi|^2=-2xi3,
    (|xi|^4-4xi3^2)=0,

so the Fourier multiplier of (6.2) vanishes identically on the entire shifted unit sphere. This is an exact ALL-angle identity with no truncated tail. Equation (6.2) is diagnostic reuse of A003's displayed fourth-order operator, not a claim that h2 should be removed from the actual joint construction.

## 4. Complete physical limitation and the first open arrow

Sections 2–3 do not show that A003 cannot solve its two entire-wall equations. They distinguish two actual source effects: phase-preserving changes are exteriorly null, while phase-changing changes may alter both wall residuals but still need a joint full solve. No normal-trace density is selected independently of U_sigma; if a pair existed, q would be its actual derivative.

The first open arrow remains: produce or exclude h1,h2,a,b with the stated positive source clearance and positive wall gap that satisfy A003.5 on BOTH complete walls, using a phase-changing correction with controlled complete source and field tails. No inverse, root, nearroot, new geometric range or endpoint has been obtained.

These are source-specific analytic checks and source-kernel diagnostics; the contribution remains a scoped mechanism screen at most, not P1/P2/D1. Reproduction is by the displayed exact differential identities and compact-support integration by parts. No numerical computation, floating search, sweep, service request, or imported source-support theorem is used.
