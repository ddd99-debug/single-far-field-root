# 005. Physical interpretation of the exact sphere exception

AUTHOR_RESEARCH. This tests the remaining actual-q condition from006–007 without an angular truncation or an assumed cross-section sign.

For the actual sphere D=B_R, z=kR, write q_-(t)=q(-t), c=k/(16pi^2), and F_D in the stage's no-hidden-4pi normalization. The exact time-reversal source identity proved by its full radial coefficients is

 N_D[conjugate(F_D)]=i(q^*-q_-)/(2c).

Consequently the real shape gradient of J(D)=||F_D||_L2(S2)^2 is

 J'[h]=-2 integral_wall h Re(q N_D[conjugate(F_D)]) dS
       =-c^-1 integral_wall h Im(q q_-) dS.

Thus the exceptional entire identity q q_-=q^*q_-^* is exactly stationarity of this one-sphere TOTAL scattering cost under every smooth real wall speed. This is not the two-obstacle residual stationarity, and it does not assert that any such stationary sphere exists.

For the dilation h=1 the full Legendre orthogonality calculation gives

 integral_wall q(t)q(-t)dS=4pi R^2 sum_(l>=0)(2l+1)Q_l^2,
 Im Q_l^2=2k^2 j_l(z)y_l(z)/(z^4 |h_l(z)|^4),
 J(R)=64pi^3/k^2 sum_(l>=0)(2l+1)|j_l(z)/h_l(z)|^2,
 dJ/dR=-128pi^3/(k z^2) sum_(l>=0)(2l+1)j_l(z)y_l(z)/|h_l(z)|^4.

All series and their fixed-radius derivatives converge absolutely by the factorial tails. The last identity also follows directly from the radial Wronskian (j/h)'=-i/(z^2 h^2), so its sign and normal convention are checked independently against the real shape formula.

An actual strictly positive derivative would exclude the exceptional identity, but that positivity has NOT been established. Phase-shift monotonicity of an individual partial wave does not prove it: the l=0 contribution to the derivative is negative for z in(pi/2,pi), whereas sufficiently large l have the opposite sign. This is a termwise-sign countercheck only, not a negative sign for the actual complete sum. No radius scan, finite-mode certificate, or hard-sphere monotonicity theorem is being asserted.

Translation provides no missing information: q(t)q(-t) is even under the antipodal map, so its pairing with every coordinate normal is automatically zero. Higher even wall moments remain actual whole-source quantities. Their simultaneous vanishing is stronger than the scalar dilation equation. A zero dilation derivative alone would not construct the exceptional identity or a nonzero actual residual kernel.

FIRST UNPAID ARROW: prove one complete physical even wall pairing is nonzero for each arbitrary z>0, or identify an actual exceptional radius with every pairing zero. S1 is independently testing the complete coefficient convolution. Neither the standard gradient identity nor the source converse is a solution of this arrow, a new CB state, or a general uniqueness theorem.
