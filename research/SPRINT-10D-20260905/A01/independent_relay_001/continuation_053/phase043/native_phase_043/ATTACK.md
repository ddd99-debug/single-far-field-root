# Downstream whole-wall and passivity tests

AUTHOR_ONLY. This file is outside req1 and has no inherited independent verdict. It records the actual downstream application of the common-ball candidate, rather than counting that candidate as original uniqueness.

## 1. What the common original field does and does not determine

Let D1,D2 be an ACTUAL same-plane pair for the purpose of this conditional argument. In their unbounded common exterior Omega, U1=U2=U. On every exposed part of a wall that lies in the other exterior, this U has the full zero trace. Common components retain their sources. Define h_j^d=partial_nu U_j and h_j^z=partial_nu G_j(.,z), each on its own complete wall. Zero extension gives

 L U_j,ext=h_j^d delta_(partial D_j),
 L G_j,ext=-delta_z+h_j^z delta_(partial D_j),  L=Delta+k^2.

The outgoing representations are U_j=p-Phi*(h_j^d delta) and G_j=Phi(.-z)-Phi*(h_j^z delta). Thus equality of the measured column says

 integral_(partial D1) e^(-ik hat x dot y) h_1^d(y)dS
 =integral_(partial D2) e^(-ik hat x dot y) h_2^d(y)dS

for all hat x. It does not supply that identity for h_j^z. In the exact added-ball solution the old-wall reaction is

 partial_nu w_j(x)=integral_(partial B_epsilon(z)) partial_nu_x G_j(x,y) rho_j(y)dS_y.

It generally differs for the two backgrounds even though U(z) is common. Dropping this old-wall reaction is the first false MODEL substitution in a free-monopole transport calculation. The exact kernel in req1 retains it. Neither of the whole-wall zero conditions equates the Dirichlet response to a new incident point source.

The reference-ball paper inspected in LIT uses genuinely extra point-source and superposed measurements; those are precisely the missing operator inputs. Its common reference wall does not manufacture them from a single unperturbed plane column.

## 2. Optical identity keeps the cross terms

For the chosen normalization each actual lossless sound-soft obstacle obeys

 Im F_D(d;d)=k/(4pi) integral_S2 |F_D(hat x;d)|^2.

This is the usual physical optical identity: integrate Im(conjugate(U) partial_r U) on an enclosing sphere. Its inner-wall contribution is zero; the outgoing-outgoing term tends to k integral|F|^2, the plane-plane term is zero, and the plane/outgoing interference tends to -4pi Im F(d;d). The latter follows by stationary phase of exp(ikR(1-d dot hat x)); at hat x=d the Hessian in orthonormal tangent coordinates is kR times the identity, and the opposite stationary point contributions cancel between the two cross terms. Equivalently one can evaluate the plane/spherical-wave Wronskian term by term using the full spherical expansion in F. This identity concerns the forward direction d, not exact backscatter -d.

Write the actual expansions of req1 as

 F_j,epsilon=F-epsilon P_j+epsilon^2 Q_j+O(epsilon^3),
 P_j=U(z)U_j(z;-hat x), Q_j=beta_j P_j,
 C=P_1-P_2, Q=Q_1-Q_2.

Use inner product <a,b>=integral a conjugate(b), linear in its first entry. Subtract the TWO optical identities, each for its own actual augmented obstacle, and compare coefficients. They give exactly

 Im C(d)=k/(2pi) Re<C,F>,
 Im Q(d)=k/(4pi)[||P_1||^2-||P_2||^2+2 Re<Q,F>].

The second difference of squares is

 ||P_1||^2-||P_2||^2=||C||^2+2 Re<C,P_2>.

Neither the background term involving Q nor the P_2 cross term is zero from equality of the original far fields. Thus the attempted positive-energy repair does NOT produce ||C||^2=0. This is an executed algebraic test on the exact physical perturbation, not an arbitrary replacement operator or a claimed realized counterpair. It does not prove that a distinct unperturbed pair exists. The generic separation candidate is fully compatible with these identities; passivity supplies a real constraint, not a transported equality.

## 3. Center selection and smallness repairs

Choosing a center at a zero of U makes both the first and second terms of req1(A) vanish. That fact does NOT enforce the complete trace on the new sphere. In particular an individually invisible sufficiently small ball would require U to solve the homogeneous Dirichlet problem inside that ball. For epsilon<pi/k the ball's first Dirichlet eigenvalue is (pi/epsilon)^2>k^2, so that solution is zero in the ball and then throughout Omega, contradicting the original plane. The eigenvalue follows by spherical harmonics: the l=0 radial ground state is sin(pi r/epsilon)/r; the nonnegative l(l+1)/r^2 angular term makes every other ground quotient larger. This tests individual invisibility only; it does NOT prove that the two perturbed responses cannot agree at an exceptional center.

Sending probe centers to infinity can make perturbations small, but it supplies no exact equality at a fixed center and no uniform lower bound from(B). No parameter path of actual ambiguities, adjustment of the old walls, or finite family of probes with exact cancelling complete far fields was constructed. A joint correction of both old walls would require real shape functions solving the entire far-field equation, with their old-wall normal sources retained. Writing that new inverse equation is not solving it, so no auxiliary inverse theorem is proposed here.

## 4. Researched boundary

The attempted physical transport from a single common plane field to Green equality fails at the old-wall reaction and at the retained optical cross terms. The complete theorem, if verified, establishes conditional generic destruction of an ambiguity by a common addition, not nonexistence of the original ambiguity. Stability under all such additions would indeed force uniqueness, but no original hypothesis supplies that stability; invoking it would simply assume new data. There is no claim that the original transport implication is REFUTED by an existing pair, because no original pair has been constructed.

This mechanism has no justified remaining original-target step from these identities alone. The first unresolved physical implication for a Green route is an additional consequence of the TWO UNPERTURBED whole walls that determines the missing point-source response, without assuming new measurements or invariance under additions. A different construction or uniqueness mechanism remains available. No all-route impossibility follows.
