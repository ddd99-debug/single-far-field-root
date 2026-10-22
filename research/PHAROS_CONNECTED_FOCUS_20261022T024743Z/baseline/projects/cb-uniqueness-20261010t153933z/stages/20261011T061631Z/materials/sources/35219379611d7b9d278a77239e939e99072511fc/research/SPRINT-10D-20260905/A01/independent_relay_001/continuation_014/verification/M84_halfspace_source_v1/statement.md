# C014 half-space source test: normalized statements

Author-side mathematical result, 2026-09-09. No native verifier or Lean run has been performed in this helper. The controller must independently check the actual proof before assigning a verification status.

Fix any k>0 and H in R. Coordinates are x=(x',z), and the incident field is exactly p(x)=exp(ikz), with coefficient one. Set Phi_k(x)=exp(ik|x|)/(4*pi*|x|), so (Delta+k^2)Phi_k=-delta_0. For a compact distribution g supported strictly below z=H, put v=Phi_k*g and U=p+v in z>=H.

The two proposed exclusions are distinct:

* PATCH: U cannot vanish on a nonempty open real-analytic graph wholly above H.
* CLOSED: U cannot vanish on the entire boundary of a nonempty bounded smooth domain wholly above H.

Results proved in PROOF.md:

1. **PATCH is false, even for g in C_c^infinity, and even for an upward-oriented graph with normal vertical component greater than sqrt(3)/2.** The exact construction uses the outgoing sound-soft sphere series, its continuation to every positive distance from its center, and a smooth radial cutoff that puts the source strictly below H. No numerical matching, changed incidence, incoming scattered component, or infinite-order point distribution is used.
2. For compact distribution sources, the exact upper-half-space scattered angular amplitude A_H is an L^1 function. The representation retains propagating and evanescent frequencies and has at most an integrable inverse-square-root grazing singularity. The trace need not belong to L^2. Nonzero upper fields of this compact-source class cannot have their evanescent spectrum identically zero.
3. **CLOSED remains unresolved in the general smooth-domain class.** Exact necessary conditions: on every open subset above H, Re U and Im U are linearly independent over R. Thus a connected smooth domain with zero total boundary must have k^2 as a Dirichlet eigenvalue of multiplicity at least two. In particular, simple eigenvalues are excluded. A whole spherical zero boundary above H is excluded, including all spherical eigenvalue multiplicities.

The PATCH example is an auxiliary source counterexample, not a pair of physical obstacles. It reproduces one physical ball's exterior scattered field using an active smooth source below H. That ball itself extends above H. No obstacle lying below H has been shown to reproduce the source field under the same plane incidence. The cutoff source does not supply the sound-soft boundary condition for a smaller obstacle. Neither alternative of ORIGINAL_PROBLEM.md is resolved.

Exact counterexample parameters, requiring no normalization of the given k:

    a=1/k, c=(0,0,H-a/2), r=|x-c|, t=(z-c_3)/r;
    b_l=-(2l+1)i^l j_l(1)/h_l^(1)(1);
    s(x)=exp(ik c_3) sum_{l>=0} b_l h_l^(1)(kr) P_l(t), r>0.

Let chi(r) be smooth, zero for r<=a/8 and one for r>=a/4. Define w=chi*s, extended by zero around c, and g=-(Delta+k^2)w. Then g is smooth and supported in a/8<=r<=a/4, hence in z<=H-a/4. Moreover w=Phi_k*g. On

    Gamma={ (x', H-a/2+sqrt(a^2-|x'|^2)) : |x'|<a/2 },

we have U=exp(ikz)+w=0 exactly, z>H, and nu_z>sqrt(3)/2.
