# H002: check of the one-order gain at the exact critical width

This records the lead's author-level caution and the subsequent independent check. The old C095 proof supplies boundedness at the increasing angular weight, expressly not a two-derivative gain. This note claims only ONE order for the complete normalized transfer difference and needs a small actual fluid collar.

## Exact state and collar prerequisite

Use the actual positive C105 S0, not a sphere and not another source. Its retained meridian annulus is wider than H=sigma+log(1/Q). Pick delta>0 with H+2delta<Hret. Its whole physical exterior contains X_r for 1<=r<=exp(delta). This follows from the old regular conformal chart and strict nesting; the original outer wall is the level r=1. There is no added obstacle at exp(delta).

The exact rescaling Phi_c(w)=Phi(exp(delta)w), Q_c=Q exp(-delta), b_c=b exp(delta) requires original map arguments in [exp(-H),exp(H+2delta)]. The same C095 outgoing propagation proof, with the same whole exterior field and its true exterior conormal at the rescaled outer level, supplies a bounded solution map

    g in A_sigma^(1/4) ->
    y in sup_(log Q<=s<=delta) A_(sigma+s-log Q)^(1/4).

At delta=0 this is the old forward Green construction with strict perturbation slack. Its rescaled Green kernels and actual pulled conormal depend continuously on delta on a smaller fixed geometry domain. All finite Hankel denominators stay nonzero and the uniform high-order radial estimates hold on a compact radial interval. Choose delta small enough to keep the strict forward Neumann bound. No claim about a non-small state follows from this step.

## Kernel calculation

The exact inner-zero/outgoing Green kernel uses the old Wronskian and does not depend on choosing a zero outer trace. It has

    |G_l(0,s')| <= C/(l+1) exp(-(l+1/2)|s'|),
    |Z_l(0)| <= C/(l+1) exp(-(l+1/2)delta),
    Z(s)=-G(s,delta).

Evaluate its full integral equation at s=0, including the actual boundary term Z(0)DeltaB y(delta). The physical conversion is still y=exp(s/2)sqrt(M)w, normal=(r sqrt J)^(-1)partial_s and area=r^2 M sqrt J dOmega.

For the volume term the normalized output has exponential weight exp(H l), while its input at s' has exp((H+s')l). The comparison factor is exp(-l s'). Hence multiplying the kernel by l+1 is uniformly bounded over the WHOLE radial interval:
- s'<=0: the remaining factor is exp(s'/2);
- s'>=0: it is exp(-(2l+1/2)s').

Minkowski gives ONE polynomial gain. Integrating over the whole critical interval does not give a second 1/(l+1) factor for s'<0. A two-order assertion would be unsupported.

At the conormal interface s'=delta the OLD corrected bound is exactly DeltaB:A_(H+delta)^p -> A_(H+delta)^(p-1). It loses one order. Comparing with normalized output A_sigma^(p+1) now leaves

    (l+1)^2 * |Z_l(0)| * exp(-delta l)
       <= C(l+1) exp(-(2l+1/2)delta).

This is bounded. The conormal loss is paid by the REAL COLLAR reverse-propagation exponential, not by a claimed lower-order DtN difference, not by weakening sigma, and not by discarding the boundary term.

The reference diagonal normalized transfer differs from sqrt(Q) by O(1/(l+1)). Therefore K^+-sqrt(Q)I maps A_sigma^p to A_sigma^(p+1). Incoming reflection gives the same bound. In the same sigma space this is compact and has O(1/n) approximation numbers.

## What the check does not prove

If delta=0, the boundary estimate only gives order zero after its lift, exactly as the lead cautioned. The collar, spare annular width and actual collar forward bound are indispensable. No ordinary unweighted smoothing or compact embedding below sigma replaces them.

For a geometry outside the old chart, the collar forward bound must be established on that geometry; it is not assumed from connected exterior or smooth walls. The principal real operator still contains the transported OUTER multiplier at width H and INNER multiplier at width sigma. Compact transfer difference alone does not make their reflected difference invertible.

H_OPERATOR_DERIVATION.md retains those factors, computes the shifted Toeplitz symbol, proves its scalar principal factorization, and keeps all low/core/source/gauge obligations. No original-plane endpoint or non-small protected continuation is inferred.

