# D003 — complete finite detached-ball response, with the actual background return
AUTHOR_RESEARCH. This is a direct reconstruction of a standard small-obstacle tool, not a new CB realization or claimed novelty. It pays the detached-ball arrow in D002; the whole-connected and cumulative-cost arrows remain.

## Fixed physical hypotheses and spaces
D is one fixed lawful smooth bounded sound-soft material with connected own exterior. k,d,p are unchanged. Fix x in G_D and r0>0 with closed B_(4r0)(x) in G_D. No opponent field is used. For 0<epsilon<r0, D_epsilon=D union B_epsilon(x) has its complete ordinary sound-soft response U_epsilon. It is at this point a TWO-component material. Let U=U_D[p].

Let P_D be the complete outgoing Dirichlet forward map on the old D. Its actual Green kernel is
 G_D(y,z)=Phi(y-z)+P_D[-Phi(.-z)|boundary D](y),
 Phi(v)=exp(ik|v|)/(4pi|v|).
For y,z in B_(2r0)(x), the second term R_D(y,z) is smooth in both real variables. Its bounds depend on the fixed complete forward inverse and the true separation r0. They are NOT a real shape inverse or seed constants.

On the unit sphere use ALL real orthonormal harmonics and H^s weights (1+l(l+1))^s. The Laplace single layer S0 has eigenvalues1/(2l+1), so S0:H^-1/2->H^1/2 is an isomorphism; its inverse norm in these specified norms is at most2. No angular truncation occurs.

## All-mode scaled inverse
Represent the correction using G_D:
 U_epsilon(y)=U(y)-int_partialB_epsilon G_D(y,z) sigma_epsilon(z)dS_z.
It already vanishes on EVERY old wall. Put tau(eta)=epsilon sigma_epsilon(x+epsilon eta). The remaining entire sphere equation is
 (S_(k epsilon)+epsilon R_epsilon)tau=U(x+epsilon .),
where S_z is the unit-sphere Helmholtz single layer and R_epsilon has kernel R_D(x+epsilon omega,x+epsilon eta).

For real 0<z<=1/2, the complete eigenvalues of S_z are
 lambda_l(z)=i z j_l(z) h_l^(1)(z).
The l=0 value is exp(iz)sin(z)/z=1+O(z). For l>=1 the regular and irregular Frobenius solutions have leading terms
 j_l=z^l/(2l+1)!! times(1+e_l),
 y_l=-(2l-1)!! z^(-l-1) times(1+f_l).
Their coefficients after the leading term obey, respectively, denominators
 2n(2l+1+2n), and 2n(2l+1-2n).
For all integer n>=1,l>=1,
 2n|2l+1-2n|>=2l.
Thus both relative tails are absolutely bounded by z²/(2l-z²). The irregular solution contains no added regular solution: the two have opposite parity under z->-z; these are the standard integer-order spherical solutions. Consequently
 sup_l (2l+1)|lambda_l(z)-1/(2l+1)| <= C z
for an absolute finite C. Indeed the real product term differs by O(z²/l), and (2l+1) z j_l² is bounded by C z³ for l>=1; l=0 is handled exactly. These estimates follow from the displayed convergent series and include every l,m.

For the regular background kernel, bounded derivatives of order at least two in each sphere variable give
 ||R_epsilon||_(H^-1/2 -> H^1/2)<=C_D,x
uniformly for epsilon<r0. One direct justification is duality in eta followed by one omega derivative: the C² kernel bounds its eta H^1/2 norm and its first omega derivative's eta H^1/2 norm uniformly. This gives an H^1 output bound, hence H^1/2. All these derivatives are of the actual separated Green return.

Therefore
 ||S_(k epsilon)+epsilon R_epsilon-S0||<=epsilon C(k,D,x,r0).
For epsilon with 2 epsilon C<1/2, the Neumann series on H^-1/2 after applying S0^-1 is genuinely convergent. It supplies the full density, without any interior resonance being ignored. In particular, since S0(1)=1,
 ||tau-U(x)1||_(H^-1/2)<=C' epsilon.
C' is bounded in terms of the displayed inverse margin and the actual C² norm of U near x. The equation makes the trial representation the actual U_epsilon by whole-exterior outgoing uniqueness; no artificial load is left.

## Complete angular output and mutual feedback
The full far-field coefficient of G_D(.,z), in exp(ikr)/(4pi r) normalization, is
 G_D^infty(theta,z)=U_D(z;-theta).
This is mixed reciprocity for the SAME complete background problem. It can be obtained from Green's bilinear identity between G_D(.,z) and the actual unit-plane response U_D(.;-theta), excising a small ball at z and retaining the outgoing sphere term; both old-wall terms vanish because both functions are zero there. The singular flux at z gives evaluation at z. There is no complex conjugation in this identity.

All angular derivatives of U_D(z;-theta) are bounded on the compact true-fluid ball around x: differentiating the incident e^(-ik theta.y) on the fixed compact old wall, applying the same bounded forward map and evaluating its separated potential gives the bounds. Hence, for every fixed finite m,
 F_epsilon(theta)-F_D(theta)
   =-epsilon int_S2 U_D(x+epsilon eta;-theta)tau(eta)dS_eta
   =-4pi epsilon U(x)U_D(x;-theta)+E_epsilon(theta),
 ||E_epsilon||_(C^m(S2))<=C_m epsilon².
Pairing tau with the smooth eta kernel uses H^-1/2-H^1/2 duality, not a pointwise density bound. The constants depend on fixed true Green/forward norms, x,r0,k,m and U; they are not uniform over an unproved geometry region. ALL radiation modes and the change on the OLD wall are included by G_D.

For the actual pair residual F=F1-F2, changing D1 in this way gives
 ||F+delta F||²-||F||²
   =-8pi epsilon Re[U(x)Z(x)]+O(epsilon²),
where Z is exactly D002's complete residual-generated response. At its positive-sign point this is strictly negative for a sufficiently small but finite epsilon. The quadratic norm term is part of the stated O(epsilon²), controlled by the displayed full output estimate and fixed F norm.

## Remaining physical and terminal gaps
This establishes only a detached physical addition, not a CB pair: boundary and material are disconnected. To preserve CB one must independently prove a finite-thickness connection changes the COMPLETE output by less than the paid descent margin and is smooth, connected, exterior-connected and preserves non-diagonal witnesses. A capacity/Mosco limit is only useful after its actual source, full outgoing inverse and output topology are paid. It supplies no small strong-geometry norm merely from small volume.

Even with that finite step, no fixed-factor contraction, bounded enclosing region, cumulative reach/analytic-width/strong-smoothness control or exact endpoint has been proved. One negative derivative is not the requested terminal bridge. This tool is kept secondary pending the actual cost/compactness follow-through.

No external theorem was imported from the public search abstracts. Sphere separation, Green identity and elementary Sobolev duality are reconstructed here. The Frobenius estimate is standard preparation, not novelty. Independent correctness review NOT_RUN; fresh NOT_SUBMITTED; formalization NOT_FORMALIZED.

