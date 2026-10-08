# 002. What an actual normal zero does at the complete outer zero wall

Author derivation; no independent verification or acceptance is asserted.

## Exact statement and additional hypothesis

Use the fixed hypothetical physical pair and write Sigma=partial B, n=n_B, q=q_B^p. The field in the following calculation is the actual U_A on its own exterior. It is defined on both sides of Sigma because closure(A) is strictly inside B. On the outside it equals U_B.

Suppose y0 in Sigma is a transverse zero of q: q(y0)=0 and the real two-by-two derivative

    D_Sigma(Re q, Im q)(y0): T_y0 Sigma -> R^2

is invertible. This is an ADDED hypothesis for this local statement. It is not asserted that q has such a zero, nor that every zero is transverse.

Then, near y0, the zero set of U_A consists of Sigma and a single additional smooth curve crossing Sigma normally. On either side of Sigma this curve is a regular vortex of the same index sigma=+1 or -1, when measured in parallel copies of the same oriented tangential coordinates. Thus a complete Dirichlet wall does not, by itself, terminate such a vortex or cancel its circulation.

## PDE calculation, with curvature signs fixed

Use normal coordinates X(y,t)=y+t n(y), with t>0 in G_B and t<0 in the shell. Let H(t) be the sum of the principal curvatures of the parallel surfaces, in the convention H=2/R for the outward sphere. Let II be the second fundamental form of Sigma. Then

    Delta = partial_t^2 + H(t) partial_t + Delta_(Sigma_t),
    H'(0)=-|II|^2.

Set V(y,t)=U_A(X(y,t)). Its exact Cauchy data are V(y,0)=0 and V_t(y,0)=q(y). Evaluating the Helmholtz equation and its t derivative gives

    V_tt(y,0)=-H q,
    V_ttt(y,0)=(H^2+|II|^2-k^2)q-Delta_Sigma q.

Indeed, all tangential derivatives of V(y,0) vanish. In differentiating Delta_(Sigma_t)V, the derivative of the operator acting on V(y,0)=0 contributes zero, and the remaining term is Delta_Sigma q. Therefore

    V(y,t)=t q(y) - (t^2/2) H(y)q(y)
            + (t^3/6)[(H^2+|II|^2-k^2)q-Delta_Sigma q](y)
            + O(t^4).

This is a local identity for the actual full Cauchy data, with no mode selection. Define the smooth quotient

    a(y,t)=V(y,t)/t for t!=0,
    a(y,0)=q(y).

Smoothness at t=0 follows directly from V(y,t)=t integral_0^1 V_t(y,st) ds; no analytic boundary assumption is needed.

At (y0,0), a=0 and a_t=-Hq/2=0. The implicit function theorem, applied to (Re a,Im a), gives a unique smooth y=y(t) near y0 with a(y(t),t)=0. Its first derivative vanishes:

    y'(0)=0.

Thus X(y(t),t)' at zero is n(y0), proving normal incidence of the vortex curve. In any local surface chart the second derivative is

    y''(0)=(1/3)[D_Sigma(Re q,Im q)(y0)]^(-1)
                    (Re Delta_Sigma q, Im Delta_Sigma q)(y0).

The factor 1/3 is from a_tt(y0,0)=-Delta_Sigma q(y0)/3. No sign is imposed on this bending by the calculation.

For t!=0, V=t a. The tangential real Jacobian of V at the zero is t times that of a, so its determinant has the same sign as det D_Sigma(Re q,Im q)(y0): the real scaling multiplies the determinant by t^2. A small positively oriented tangential circle around y(t) therefore has winding sigma on both sides. This follows by the invertible linear approximation and a nonvanishing straight-line homotopy on a sufficiently small circle. The wall factor t contributes only a constant phase of zero or pi and cannot reverse the winding.

## Exact local stress test, not a physical candidate

In coordinates (x,y,t), the functions

    W_+(x,y,t)=(x+i y) sin(k t),
    W_-(x,y,t)=(x-i y) sin(k t)

solve (Delta+k^2)W=0 exactly. In a neighborhood of t=0 they vanish on the whole planar wall, their normal data are k(x +/- i y), and their normal vortices have indices +1 and -1. Direct differentiation proves all of these assertions. This tests only an attempted LOCAL PDE sign prohibition or a claim that a zero wall cannot be crossed by a vortex.

These are not fields for the original scattering problem: no bounded toroidal material is supplied, W-p is not the required outgoing scattered field on a full own exterior, and no original-p Cauchy load is realized. Their normals must not be substituted for q_A^p or q_B^p. The example refutes the local shortcut, not any physical-pair claim.

## Consequence for the proposed toroidal-period attack

If the actual q_B^p has a transverse zero, small circles around the crossing vortex in the shell already realize the type of nonzero periods demanded by M8. Such circles contract in the full shell when the vortex is put back. They are not the two fundamental torus periods. Thus even perfect knowledge of the latter two periods would not, on its own, remove all M8 periods.

For nontransverse zeros the above implicit-function argument gives no classification. Those zeros remain in the problem; no generic-position perturbation, no assumption of isolated zeros, and no preservation of equal data under perturbation is claimed.

## First unsupported physical implication

The source-sensitive step would have to show that the ACTUAL q_B^p of any hypothetical pair cannot have these transverse zeros (and separately control nontransverse zeros), or provide a different global incompatibility that survives them. Neither the exact wall jet nor the coefficient-one normalization proves that step. This is missing input, not a proved absence or existence of such physical zeros.

## Scope and reproduction

This is a conditional local diagnostic beyond the particular content read in M8, not a new terminal bridge. Its ingredients are the stated exact Cauchy data, the displayed normal-coordinate Laplacian, the implicit function theorem, and a proved degree calculation. One can reproduce it symbolically by differentiating the PDE twice at the wall as above; no numerical check, private source, or external theorem from the literature search is required.
