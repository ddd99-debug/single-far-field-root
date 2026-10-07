# Additive precision fixes to the frozen affine proof

STATEMENT.md and PROOF.md remain byte-for-byte frozen. These details make the open-set and differentiated-asymptotic steps explicit.

## Open union of complete escaping trajectories

In PROOF.md Section 6 fix R with closure(D) contained in B_R(o). For the genuine screw, take ALL initial transverse vectors y_perp perpendicular to a with |y_perp|>R, and all real z_0. For EACH such initial point,

    x(t)=o+R_(Omega t)y_perp+(z_0+h t)a

stays in the actual exterior, solves the full constant-coefficient restriction ODE, and escapes at both ends when h is nonzero. Its restriction of s is zero by the two-sided ODE lemma. At t=0 these initial points exhaust the OPEN set

    {x: |(I-a a^T)(x-o)|>R}.

Thus s vanishes on an open subset of the connected actual exterior and analytic continuation applies. One fixed-rho cylinder alone would only be a surface; rho is varied over the whole interval (R,infinity). For translations use all y perpendicular to b with |y|>R and all line parameters. Their union is the open set of points whose distance from the line Rb exceeds R. This supplies the same open-set conclusion.

## All differentiated remainder orders used by the affine leading term

In the fixed-sphere Green representation, source y stays in a compact sphere. For r sufficiently large and x=r theta, the function

    |x-y|=r sqrt(1-2 theta dot y/r+|y|^2/r^2)

has a convergent power series in 1/r uniform in theta, with every fixed number of theta derivatives. Factoring exp(ikr) out of exp(ik|x-y|)/|x-y| leaves r^-1 times an analytic function of 1/r with smooth angular coefficients; the same holds after source-normal differentiation. Integrating its convergent expansion against the fixed smooth Cauchy data gives

    exp(-ikr)s(r theta)=sum_(j=0)^M r^(-1-j) f_j(theta)+R_M,
    partial_r^alpha partial_theta^beta R_M=O(r^(-M-2-alpha))

for any fixed alpha,beta and arbitrarily large M. Local sphere charts suffice for angular derivatives. Taking M larger than the finitely many derivatives in P(L) justifies every remainder differentiation in Section 3. The radial phase contributes ik; only r q(theta) partial_r acting on that phase increases the algebraic r order. This proves the asserted leading term and O(r^(N-2)) remainder even with growing affine coefficients. No truncated field is substituted for the actual scattered field.

## Wording and source authority

Any phrase "constant polynomial" in RESULT.md or the final paragraph of PROOF.md concerning a proposed annihilator means "polynomial with constant coefficients," as stated unambiguously in frozen STATEMENT.md. A degree-zero nonzero polynomial is excluded in PROOF.md Section 1. The field-adapted countertest now has the controlling corrected version SCOPE_COUNTERTEST_V2.md; its v1 and original remain preserved. Phase_013/S2.md and P2.md are unsubmitted drafts and are not the carrying physical-vortex source. The corrected dependency is SV.md/PV.md with reqv.json/respv.json, and that old native verdict is not assigned to this new selected affine result.

The original target remains unresolved. The single first open arrow is obtaining finite affine-flow polynomial closure from an arbitrary actual bounded global nonzero component and its whole zero walls.
