# Actual remote-ball descent of a complete second-wall residual

Fix the ORIGINAL k>0 and d in S2, with coefficient-one plane p(x)=exp(ik d dot x). Let O be a nonempty bounded open one-sided C-infinity set, and A,C bounded open one-sided C-infinity sets, either of which may be empty, with closure(A) compactly contained in O and closure(C) disjoint from closure(O). Suppose D=A union C and Dplus=O union C have connected exteriors and are original admissible obstacles. No connectedness of their individual boundaries or solids is required. Let U_D=p+s_D be the ACTUAL outgoing sound-soft field, Sigma=boundary(O), f=U_D|Sigma, and J=integral_Sigma |f|^2 dS.

Use Phi_k(x)=exp(ik|x|)/(4pi|x|), so (Delta+k^2)Phi_k=-delta, and outgoing Dirichlet Green function G_D(x,y)=Phi_k(x-y)+the outgoing response with trace -Phi_k(.-y) on boundary(D). Define the outgoing residual field

  Z(c)=integral_Sigma G_D(x,c) conjugate(f(x)) dS_x,

for c in the exterior of D away from Sigma, with its continuous single-layer extension across Sigma.

(A) If J>0, the full outgoing far field Z^infinity is NOT identically zero. This is a statement about the ACTUAL full residual f, not injectivity for arbitrary surface densities. In distributional form on the exterior of D, (Delta+k^2)Z=-conjugate(f) delta_Sigma; Z vanishes on the entire boundary of D. All source and boundary terms are retained.

(B) For every fixed center c outside closure(D union O), and every sufficiently small epsilon>0 such that the ball is separated from both sets, the ACTUAL original-plane field for D_epsilon=D union B_epsilon(c) satisfies, in every fixed C^m norm on Sigma,

  U_(D_epsilon)=U_D-4pi epsilon U_D(c)G_D(.,c)+O(epsilon^2).

The constants may depend on this fixed geometry, center, k and m; no uniform estimate over unbounded families is asserted. In particular

  J(D_epsilon;Sigma)=J-8pi epsilon Re[U_D(c) Z(c)]+O(epsilon^2).

This uses an actual finite-radius sound-soft ball and the full interacting outgoing field, not a prescribed monopole as a substitute obstacle.

(C) If J>0, there exist centers arbitrarily far away for which EVERY sufficiently small positive epsilon gives a STRICT decrease of J. There also exist arbitrarily remote centers giving a strict increase. All new obstacles D_epsilon and O union C union B_epsilon(c) are admissible with the same fixed incident plane. More precisely choose theta!=-d with Z^infinity(theta)!=0. Along that ray the real part in (B) equals

  r^(-1) Re[exp(ik r(1+d dot theta)) Z^infinity(theta)]+O(r^(-2)),

so centers on suitable phase sequences give the two signs.

(D) At an ACTUALLY attained J=0, D and Dplus are an exact distinct original same-plane same-full-far-field pair, by restriction of the same physical field. Consequently any global minimizer of J among admissible finite common backgrounds C, closed under adding separated remote balls, must have J=0. Neither existence of a minimizer, infimum zero, compactness of minimizing sequences, a nonvanishing shell norm along a sequence, nor an original counterpair is asserted by (A)-(C). Descent alone does not prove the original alternative. These are tests toward a special counterpair, not restrictions substituted for full original uniqueness.
