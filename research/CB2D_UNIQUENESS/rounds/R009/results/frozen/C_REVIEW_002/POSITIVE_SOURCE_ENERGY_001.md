# R009 C — positive source energy, complete retained remainder

AUTHOR_DERIVATION; grade D. RH_MODE=RETHLAS_ONLY.

## Statement and hypotheses

Use the original fixed k,d and coefficient-one p. For a hypothetical equal-data pair let W_j be its physical zero extension and let

\[
h=W_1-W_2,\qquad \sigma=q_1\delta_{\Gamma_1}-q_2\delta_{\Gamma_2}
       =(\Delta+k^2)h.
\]

All full actual walls and their different actual densities remain. Equal data give compact support of h, not equality of the two hidden-fluid fields. We use h in H^1(R^2). For a>0 define the mathematical test operator R_a=(-Delta+a)^(-1), with Fourier multiplier (|xi|^2+a)^(-1). This a is a test parameter, not a new physical wavenumber or an illumination.

Then

\[
\mathcal E_a:=\langle\sigma,R_a\sigma\rangle
=\|\nabla h\|_2^2-(2k^2+a)\|h\|_2^2
 +(k^2+a)^2\langle h,R_a h\rangle.\tag{1}
\]

The pairing is Hermitian, conjugate-linear in its first slot. It is strictly positive whenever h is nonzero. Its source-side expression includes both self terms and BOTH cross terms. In particular equal far fields do not imply that this positive source energy vanishes.

## Proof

Take Fourier transform hhat(xi)=integral exp(-i xi.x)h(x)dx; Parseval has factor (2pi)^(-2). Since h is H^1 with compact support, sigma is H^(-1), R_a sigma is H^1, and the pairing is finite. Put t=|xi|^2. The exact polynomial division

\[
\frac{(k^2-t)^2}{t+a}=t-(2k^2+a)+\frac{(k^2+a)^2}{t+a}
\]

proves (1). The integrand on the left is nonnegative. If its integral vanishes, hhat vanishes almost everywhere off the circle t=k^2; since that circle has two-dimensional Lebesgue measure zero, hhat=0 in L^2 and h=0. Thus strict positivity is paid without simple spectrum, a geometric sign, or deleting a resonant kernel.

Writing sigma_j=q_j delta_Gamma_j gives

\[
\mathcal E_a=\langle\sigma_1,R_a\sigma_1\rangle
+\langle\sigma_2,R_a\sigma_2\rangle
-2\operatorname{Re}\langle\sigma_1,R_a\sigma_2\rangle.\tag{2}
\]

The surface pairings exist by the smooth-wall trace bound. They may equivalently be written with the full modified-Helmholtz kernel. No positivity of a density q_j, or separate pointwise source correlation, is asserted.

## Actual nested consequence

For strict nesting h is exactly U_- on A=D_+ minus closure(D_-), zero elsewhere. This is the original inner field; the zero interior branch of the outer source is not used. Both actual complete zero walls make h|A an H_0^1 Dirichlet eigenfunction, so ||grad h||^2=k^2||h||^2. Equation (1) becomes

\[
\mathcal E_a=(k^2+a)
 \big[(k^2+a)\langle h,R_a h\rangle-\|h\|_2^2\big]>0.\tag{3}
\]

This sign is compatible with resonance. Normalize |hhat|^2 dx to a probability measure. Its t-mean is k^2, and strict convexity of 1/(t+a), or the proved positive remainder itself, gives

\[
\langle h,R_a h\rangle>\|h\|_2^2/(k^2+a).\tag{4}
\]

Equality would require Fourier support on one circle and hence h=0. Thus a hoped-for opposite inequality is not supplied by Dirichlet resonance; it would contradict every nonzero compact Dirichlet eigenfunction. This is a method test, not a physical counterexample pair.

## X2: the hidden cross term remains

Use the genuine comparison sets Omega_j=G_j minus closure(E), and v_j=U_j there and zero elsewhere. The H_0^1 construction is reconstructed in the main derivation. Then h=v_1-v_2 and each v_j has Dirichlet energy k^2 times its squared L^2 norm. Their overlap is the union H of bounded common-fluid components. Define the convergent full-volume correlation

\[
\mathcal C_H=\operatorname{Re}\int_H
 (\nabla U_1\cdot\nabla\overline{U_2}-k^2U_1\overline{U_2}).
\]

No assertion U_1=U_2 on H is made. Expanding the norms gives

\[
\|\nabla h\|_2^2-k^2\|h\|_2^2=-2\mathcal C_H,
\]

and therefore

\[
\mathcal E_a=-(k^2+a)\|h\|_2^2-2\mathcal C_H
 +(k^2+a)^2\langle h,R_a h\rangle>0\quad(h\ne0).\tag{5}
\]

The hidden term cannot be discarded by testing the two Dirichlet equations against each other: v_2 need not belong to H_0^1(Omega_1), nor vice versa. No boundary regularity of H or finite hidden-component count is imposed.

## Fixed-plane test and exact failure

For every entire Helmholtz test v, compactness gives <sigma,bar v>=0 in the bilinear distribution convention. In particular the original p gives integral exp(-ikd.x) sigma=0. This remains true for R_a sigma: its exponential decay and (-Delta+a)bar p=(k^2+a)bar p give integral bar p R_a sigma=0. These are scalar linear tests; they do not set the quadratic expression (1) to zero.

The original plane actually enters through the same physical source realization W_j=p-S_jq_j, the cancellation of that same incident field in h, and the displayed original-plane test. Its stronger special content has NOT been used to force an incompatible bound on (2). The second true wall enters (2) in full and enters the nested energy identity in (3). No S, mu, source endpoint, deck integer or logarithmic branch has been altered; this is a physical-plane computation with the complete original distributional source.

First unsupported closure: equal fixed-frequency data => E_a<=0 (or E_a=0). Equations (3)-(5) instead retain positive/off-shell compact-field information. This is NOT an additional source exclusion or a renamed radiation matrix.

Next executable calculation: any proposed fixed-source estimate for the cross-wall pairing in (2) must be inserted into the COMPLETE right side, then tested against (3) and (5). An inequality forcing E_a<=0 would close this route; no such inequality is proved here. Repeating on-shell moments cannot supply it.

## Dependencies and reproduction

Original problem/source interface; R008 C comparison-domain construction (author-only, rebuilt in the main derivation); Fourier transform, Parseval and the displayed scalar polynomial division. No external paper theorem is imported. The output is an analytic derivation, not a numerical certificate. Reproduce the multiplier division, expand v_1-v_2 keeping C_H, and check the original-plane test independently from the Hermitian quadratic pairing.
