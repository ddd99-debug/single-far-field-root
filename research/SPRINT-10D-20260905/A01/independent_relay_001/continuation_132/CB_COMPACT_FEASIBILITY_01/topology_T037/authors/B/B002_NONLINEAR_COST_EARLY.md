# B002 — first exact nonlinear cost, independent of Jacobian rank

AUTHOR_RESEARCH, current J037. Uses B001 notation G=kF/(4pi), x=n pi, dimensionless REAL wall motion g (physical g/k). This is not a claimed finite correction or full-data root.

## Exact monopole test

For the true constant radial motion g=1, the sphere remains a sphere and

G_0(x+t)-G_0(x)=-exp(-it)sin(t).

Therefore D G_0[1]=-1, D^2 G_0[1,1]=2i, and

Im(G_0(x+t)-G_0(x)+t)=sin^2(t) >= 4t^2/pi^2 for |t|<=pi/2.

Every n>=1 has EXACTLY the same nonzero quadratic curvature. Increasing n makes the anchor's degree-one difference O(n^-2), but does NOT make the nonlinear low-output remainder O(n^-2 t^2). This is an actual original-p family, not an arbitrary model counterexample. A pair correction varying only one radius retains this cost. Coordinated two-wall cancellation is possible in some directions and must be established for the chosen real correction; this test does not exclude it.

## Complete second shape derivative, including all source return

On the reference dimensionless sphere let Q=partial_r U and let T_x be the exact exterior outgoing Dirichlet-to-Neumann map:

T_x P_l = [h_l'(x)/h_l(x)]P_l, all l>=0.

The first field derivative w_g has boundary -g Q. Differentiating U_t(x+t g,omega)=0 twice gives, on the sphere,

z_{g,g}= -2g partial_r w_g - g^2 partial_r^2 U
       = 2g T_x(gQ)+2g^2 Q/x.

Here partial_r^2 U=-2Q/x because the complete trace U(x,.) is zero and hence its spherical Laplacian is zero. The mixed derivative has boundary

z_{g,h}=g T_x(hQ)+h T_x(gQ)+2ghQ/x.

Its actual scaled farfield is

D^2G_l[g,h]=(-i)^(l+1) (z_{g,h})_l/h_l(x).

There is no free density and no finite PDE solve. If g,h have degrees at most J, a FIXED retained output l needs only source Q_s with s<=l+2J by the two Gaunt selections, but the full derivative still has infinitely many output degrees. An order-m derivative generally brings source degrees through l+mJ; paying a second-order polynomial alone is not a bound on the whole nonlinear remainder.

## Inverse/radius consequence and exact limitation

Let B be a norm bound for a selected real right inverse of the ACTUAL low-output derivative, eta=||B H(0)|| the selected Newton displacement, and L a Lipschitz bound for the derivative on a protected parameter ball. A conventional contraction estimate requires a paid product of the form B L eta < c and a ball containing the displacement. The constant-direction identity above forces L>=2 in norms in which a unit constant one-wall motion and the scaled complex monopole have unit norms. It does not itself lower-bound the directional preconditioned Hessian; a better tailored proof may exploit cancellations.

Thus a large-n rank calculation, even if nonsingular, cannot infer a paid nonlinear step from ||H(0)||=O(n^-2) without the actual inverse/source alignment and higher remainders. No claim is made that every corrector fails. The full outgoing condition remains (partial_r-Lambda_out)U=(partial_r-Lambda_out)p.

## Current first open arrow

Pay the selected real low-output correction's preconditioned full nonlinear remainder inside one fixed geometric protection. A full-data correction or an N-uniform inverse is not obtained here.
