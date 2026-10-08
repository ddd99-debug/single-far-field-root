# Exact S3 statement

Author proof candidate; independent review and service verification NOT_SUBMITTED.

Fix arbitrary k>0, R>0 and d in S^2, and the original unit plane
p(x)=exp(ik d.x). Let U=p+s be the actual complete outgoing-scattered
sound-soft exterior response of the material D=B_R(0), and let
q(t)=partial_nu U on its wall, t=d.n, with the normal directed into fluid.

Then the ONE fixed smooth real even wall speed H(t)=1/2-t^2 satisfies

    integral_(partial B_R) H(t) Im[q(t)q(-t)] dS < 0

for every z=kR>0. All angular modes, the whole wall, the actual radial
normalization and the complete infinite tails are retained.

More precisely, with

    T_l(z)=|j_l(z)/h_l^(1)(z)|^2,
    W(z)=sum_(l>=0) (2l+1)T_l(z)/[(2l-1)(2l+3)],
    V(z)=sum_(l>=0) (2l+1)T_l(z)/[(2l-1)^2(2l+3)^2],

the integral equals 2pi[W'(z)-8zV(z)], and the bracket is strictly negative.

In particular Im(q(t)q(-t)) is not identically zero on the physical sphere.
The entire identity q q_-=q^*q_-^* therefore fails at every positive radius.

This is a local sphere statement. It does not assert an actual two-obstacle
residual realization, global CB/SC uniqueness, or CB/SC counterexample
existence. It does not assert that the total cross section is monotone in
R. It supplies a different signed real shape direction.

The full proof, hypotheses, tails, dependencies and normal conventions are
in PROOF.md. No external mathematical source is imported as a black box.
