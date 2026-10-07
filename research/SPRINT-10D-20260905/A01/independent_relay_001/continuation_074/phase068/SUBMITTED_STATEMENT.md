# Closed-contact transport and a finite analytic two-obstacle test

## Common physical hypotheses and conventions

Fix k>0 and d in S^2 first. An admissible obstacle D is a bounded open subset of R^3 with a one-sided C-infinity boundary and connected exterior G_D=R^3\closure(D); neither D nor its boundary is required to be connected. Its actual total field is U_D(x)=exp(ik x dot d)+u_D^s(x), with (Delta+k^2)U_D=0 on G_D, U_D=0 on the WHOLE boundary, and u_D^s outgoing. Write f_D for its complete complex far field, using u_D^s(x)=exp(ik|x|)f_D(x/|x|)/|x|+O(|x|^-2). Only the scattered part is outgoing.

The following is a scoped necessary-condition/exclusion theorem, not full original-class uniqueness and not a counterpair.

## A. Necessary cubic-jet balance at an entire exposed contact circle

Let D1,D2 be any two admissible obstacles with f_D1=f_D2 for this same unit plane. Let E be the unbounded component of G_D1 intersect G_D2. Suppose their boundaries contain the circle parameterized, after a rigid choice of coordinates, by gamma(s)=(R cos(s/R),R sin(s/R),0), with s in R/(2pi R Z), R>0. Define theta=s/R and tubular coordinates

Phi(s,X,Y)=((R+xi)cos(theta),(R+xi)sin(theta),eta),
xi=cos(theta)X-sin(theta)Y, eta=sin(theta)X+cos(theta)Y.

Assume the entire circle is in boundary(E), and in some whole tubular band the two actual boundary sheets have the smooth graph expansions

X=-Y^2/(2b)+mu1(s)Y^3+O(Y^4),
Y=-X^2/(2b)+mu2(s)X^3+O(X^4),

respectively, for some b>0. Here mu1,mu2 are real smooth periodic functions and the remainders are jointly C-infinity and periodic; their values and all higher jets are otherwise unrestricted. No analytic extension through either solid is assumed. Obstacle sides may be any consistent one-sided choices. No restriction is placed on other boundary components or other intersections outside the specified band.

Then

integral_0^(2pi R) [mu1(s)-mu2(s)] ds = 0.

This conclusion covers every possible finite leading vanishing order of the actual field at the circle; order two is not an extra hypothesis.

## B. A finite analytic family passing the old contact-angle tests

Choose the circle axis parallel to the already fixed d. There exists an absolute epsilon>0 such that the following construction is valid whenever R>0, 0<b/R<epsilon, and |mu|b^2<epsilon. In the Phi coordinates put

f1_mu(X,Y)=X^2+Y^2+2bX-2b mu Y^3,
f2(X,Y)=X^2+Y^2+2bY.

Let t_mu be the unique root near b of t[(1+mu t^2)^2+1]=2b, and set p_mu=(x_mu,y_mu)=(-t_mu-mu t_mu^3,-t_mu), r_mu^2=x_mu^2+y_mu^2. At this point define q_j=grad_(X,Y) f_j, j_j=-y_mu(q_j)_X+x_mu(q_j)_Y, and

a_mu(s)=1+[cos(s/R)x_mu-sin(s/R)y_mu]/R,
beta_mu(s)=[q1 dot q2+R^-2 j1 j2/a_mu(s)^2]/[|q2|^2+R^-2 j2^2/a_mu(s)^2],
w_mu(X,Y)=(X^2+Y^2)^2/r_mu^4.

Define the actual solids

D1_mu=Phi({X^2+Y^2<9b^2, f1_mu-beta_mu(s)w_mu f2<0}),
D2=Phi({X^2+Y^2<9b^2, f2<0}).

These are distinct bounded real-analytic solid tori, with one-sided smooth boundaries and connected exteriors. The tube rim is not an obstacle boundary. Their entire boundary intersection consists of the two curves Phi(s,0,0) and Phi(s,p_mu). Both are exposed to the unbounded common exterior and both have orthogonal outward normals at every point. There are no coincident patches or parallel contacts. Thus these specific contact-angle/parallel-contact conditions from the old exposed-component theorem do not themselves exclude the family.

Nevertheless, for every nonzero mu in this interval,

f_D1_mu != f_D2

as complete complex far fields of the SAME actual prescribed plane. This follows from A at the first curve, whose cubic coefficients are mu and zero. No equality or inequality of the physical fields at the balanced value mu=0 is asserted. In particular that point is not claimed to be a root, near-root or candidate counterpair.

## C. Complete physical response and a legal correction-size bound

For any fixed admissible D, enclose its closure strictly inside a sphere S_L, put X=B_L\closure(D), and V={v in H1(X):v|boundary D=0}, with its standard H1 norm. Let A0:V->V* be the exact exterior Helmholtz form with the full outgoing DtN on S_L, and N=||A0^-1||. Let v0=U_D|X, V0=||v0||_H1. For a real smooth compactly supported h, vanishing near S_L and outside B_L, set t=||Dh||_infty. Let D_h=(I+h)D and v_h=U_D_h composed with (I+h) on X. Suppose t<=1/4 and N c0 t<=1/2, where c0=16(1+k^2) and c2=40(1+k^2).

The exact pulled form uses J_h=det(I+Dh), M_h=J_h(I+Dh)^-1(I+Dh)^-T, and the unchanged full outgoing DtN and unit-plane forcing. Its first derivative A1[h] has coefficients J1=div h and M1=(div h)I-Dh-Dh^T. With v1=-A0^-1 A1[h]v0,

||v_h-v0||_H1 <= 2N c0 V0 t,
||v_h-v0-v1||_H1 <= N(c2+2N c0^2)V0 t^2.

Let K:V->L2(S^2) be the bounded map from the outer trace to its full outgoing far field, and C_far=||K||. Then the same bounds multiplied by C_far hold for f_D_h-f_D and f_D_h-f_D-Kv1. For a differentiable path I+epsilon h, the actual Eulerian derivative is outgoing and has boundary trace -rho partial_nu U_D on EVERY old wall, rho=h dot nu. No target surface is inserted as a boundary condition.

In particular take D=D1_mu* from B with a fixed nonzero legal mu*, and F*=f_D1_mu*-f_D2, delta*=||F*||_L2>0. The family admits a smooth real ambient realization near mu*. Every exact equality with D2 reached by a deformation satisfying the displayed neighborhood bounds would require

||Dh||_infty >= delta*/(2N c0 V0 C_far).

For the actual one-parameter family, if h_mu=(mu-mu*)h1+O_C1((mu-mu*)^2), its full data difference has the genuine linear-response plus quadratic-remainder expansion implied above. No value of N, delta*, contraction factor, or attainability is inferred from a finite sample or from these estimates. This is a fixed-base complete-response bound, not a uniform inverse over moving geometries, and not a claim that a linear obstruction prohibits all nonlinear repair.

## Exact scope

A is the new closed-contact restriction; B is its finite analytic physical test, including the correction of a separate old angle obstruction. C supplies full physical feedback, remainder and correction-size accounting for that test. It does not establish a correction in the direction of the actual residual. Arbitrary same-data pairs are not reduced to A's contact geometry, and neither nesting nor an interpolating path is assumed. No original terminal alternative is claimed.
