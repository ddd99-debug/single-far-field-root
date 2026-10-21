# C156 coordinator forcing-sensitive flux check

AUTHOR_RESEARCH, not independent review and not a physical exclusion.
This check uses the same shell candidate phi_0 and its complex inner normal
q. It introduces no independent loading. The direct finite Hankel route
remains selected.

For the convention Phi=exp(ik|x-y|)/(4 pi |x-y|), put

Gq(theta)=(4 pi)^(-1) integral_Gamma q(y) exp(-ik theta.y) dS_y.

The exact identity

Im Phi(x-y)=k/(16 pi^2) integral_S2 exp(ik theta.(x-y)) dtheta

and symmetry of the real and imaginary kernel give

Im integral_Gamma conjugate(q) S_Gamma q = k ||Gq||_(L2(S2))^2.

All diagonal limits are regular for the imaginary kernel. Fubini is valid
for the smooth traces used here. If H phi_0=p throughout D, continuous
trace on Gamma implies the necessary relation

Im integral_Gamma conjugate(q) p = k ||Gq||^2.

Neither side has a forcing-independent opposite sign. In particular the
actual sound-soft plane-wave density gamma_D satisfies S_Gamma gamma_D=p
in D, and therefore satisfies precisely this identity. Thus the optical
flux identity cannot itself be a plane-annihilating dual row. A useful
finite certificate would need an additional, nonautomatic restriction
specific to q being in the complete shell trace space, not merely q being
a physical single-layer source. The positive/semidefinite radiation Gram
matrix alone does not supply that restriction.

The identity does not claim that every shell q is gamma_D, that a collision
exists, or that all possible dual certificates fail. It only tests the
proposed optical-flux shortcut with its actual prescribed right side.
