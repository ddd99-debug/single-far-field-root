# Hostile geometry and outgoing-inverse test 002

AUTHOR_RESEARCH by Attack-prior, 2026-10-04. This responds to the exact lead file TWO_SIDED_LENS_ATTEMPT_001.md. It is not an independent nonauthor review or acceptance.

## 1. The stated far-level premise is substantive and sufficient for the elementary lens bookkeeping

Put a=log Q, H=sigma-a and b>H+2delta. For theta(s)=min(H+s,b-s), theta(a)=sigma provided b+log(1/Q)>sigma, which follows from the stated b bound. The tent is nonnegative and one-Lipschitz. For s in [a,b], s-theta(s)>=-H and s+theta(s)<=b. An eta-wider angular ellipse uses map arguments in exp(-H-eta)<|w|<exp(b+eta). This is the exact asymmetric annulus needed; a short real collar alone does not supply it.

An injective meridian map alone does not prove that increasing r moves outward. For example Phi(w)=-1/w is holomorphic and injective on a real-symmetric annulus, has Phi'(r)>0 and positive imaginary part on its upper half, but its revolved spheres shrink with r. The lead separately requires all [Q,exp(b)] levels in the exterior of X_Q with outward nesting. That requirement excludes this example. Do not drop it when abbreviating the hypotheses.

The lead's bounded exponential multiplier E_K is not a Galerkin truncation: degrees above K remain and are weighted by exp(theta K). Its Lipschitz degree increment is bounded by |l-n|. At high OUTPUT degree l>L, the reference Green diagonal supplies (l+1)^(-1); multiplication is bounded before this diagonal. Thus a high-input split is not a substitute for the written high-output split. For low output l<=L, one may estimate the actual unweighted Wy and pay exp(theta_max L). Both steps retain all modes.

## 2. Global Joukowski geometry, including the poles

Let Phi(w)=B(w+gamma/w), B>0, gamma>0. If |w|,|z|>sqrt(gamma),

    Phi(w)-Phi(z)=B(w-z)(1-gamma/(wz)).

The last factor is nonzero for distinct points, so Phi is globally univalent there. Phi'=B(1-gamma/w^2) is also nonzero there. For w_+w_-=r^2,

    M=B(1-gamma/r^2),
    J=B^2[(1-gamma/r^2)^2+4(gamma/r^2)(1-mu^2)],
    K=(gamma/r^2)/(1-gamma/r^2)^2.

The apparent poles at mu=+-1 are removable exactly, not just by a real limit. On real r>sqrt(gamma) the surface is

    Z=B(r+gamma/r)mu,
    Y=B(r-gamma/r)sqrt(1-mu^2).

Both semiaxes have positive r derivatives; these are strictly nested prolate spheroids. Their smooth closed surfaces bound balls topologically; their exteriors are connected. Every larger-r level lies in the fluid exterior of X_Q, and no new zero wall is imposed. Normals and area remain (r sqrt(J))^-1 partial_s and r^2 M sqrt(J) dOmega.

The branch-critical complex zeros of J are mu=+-cosh(log(r/sqrt(gamma))). The map branch points are w=+-sqrt(gamma). Hence the lead's stronger annular margin

    Q exp(-sigma-eta)>sqrt(gamma)

keeps the full tent ellipses away from them. When gamma/Q^2=1/2 the inner axial ratio is exactly 3; the margin is sigma+eta<(log 2)/2. This is an actually non-small legal geometry example for the forward theorem, with arbitrary large finite far level. It is not a double-zero scattering state.

## 3. Actual outgoing source countertest; no arbitrary Riccati solution

Put a real Helmholtz point source at the positive focus z_f=2B sqrt(gamma), inside X_Q. On the spheroid its physical distance is

    R=B(r+gamma/r-2 sqrt(gamma)mu)>0 on the real wall,
    |X_r-z_f e3|^2=R^2.

Thus w=exp(ikR)/(4pi R) is an actual outgoing homogeneous exterior solution with its own exact inner Dirichlet trace. Its complex trace pole is mu=(r+gamma/r)/(2sqrt(gamma)), at angular width L(r)=log(r/sqrt(gamma)). Since M is constant in mu, the regular gauge does not cancel this pole. Its width increases by exactly log(r/Q): L(r)-L(Q)=log(r/Q).

This test does NOT refute C1. If the inner datum is used at sigma<L(Q), its pole stays the same strictly positive width beyond sigma+log(r/Q). Conversely it concretely excludes using real smoothness alone to choose arbitrary analytic width: taking sigma at or beyond L(Q) violates the analytic input/domain requirement. The pole survives for every fixed k>0 because exp(ikR)=1 at R=0. No new source is inserted into the original-p problem; this is a test of the all-input exterior solution map only.

## 4. Pure outgoing transfer has extra injectivity; the real shape map does not inherit it

If the lead's new estimate and same-width remainder proof are completed, the PURE normalized outgoing transfer K=sqrt(Q)I+R, with R:A_sigma^p -> A_sigma^(p+1), is Fredholm index zero. At a fixed actual outward-nested geometry, Kg=0 implies the outgoing field has zero Dirichlet trace on X_1. Whole-exterior uniqueness outside X_1 makes it zero there; unique continuation through the connected exterior of X_Q then makes g=0. Therefore this particular K is a bounded isomorphism at that fixed geometry. This uses actual uniqueness, not index alone.

The inverse identity, in its safe order, is

    K^-1-Q^-1/2 I = -Q^-1/2 R K^-1.

It supplies the same one-order gain for the inverse remainder after the base-space inverse is known. It supplies no explicit uniform inverse norm over an unbounded/noncompact family. A quantitative family inverse still needs an estimate; ordinary forward F alone is not claimed to give that estimate.

Most importantly this injectivity argument applies to a single outgoing trace map, NOT to the source-dependent reflected difference in C108 (8)-(9), and NOT to the allowed zero-control finite core. C102 TAIL_AND_CORE already states this distinction. No new real-wall inverse or original-p state follows.

## First open arrow and reproduction

For this role: turn the lead's geometric lens estimates into a completely stated all-mode bound with explicit dependence on W multiplier, finite cylinder/gauge constants and the ordinary physical F, before using the inverse consequence above. The exact geometry and source identities can be checked by expanding the three displayed rational formulas; no floating computation is required. All statements here remain author findings, conditional where explicitly stated.
