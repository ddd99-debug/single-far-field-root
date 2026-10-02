# Finite real trial pair and its actual fields

## Hypotheses and definitions

Fix the original arbitrary k>0 and d in S2. Set X=kx and t=d.omega. This change of coordinates does not vary the physical k or incident coefficient. The incident field is exactly p(x)=exp(ik d.x)=exp(iX_z) in axes with z parallel to d.

Let z=(a,alpha,beta,delta,g0,g1,g2,g3,g4) lie in the closed box

    3<=a<=6, .25<=alpha<=.65, -.25<=beta<=.25,
    -.15<=delta<=.15, 3.3<=g0<=4.5, |g1|,...,|g4|<=.25.

Define R_-(t)=a[1+alpha P2(t)+beta P3(t)+delta P4(t)], H(t)=sum_(l=0)^4 g_l P_l(t), and R_+(t)=R_-(t)+H(t). Physical materials are

    D_±={r omega:0<=kr<R_±(d.omega)}.

Initial z=(4,.45,.12,0,3.5,0,0,0,0). The final numerical-control node, interpreted as exact decimal geometry, is

    (5.6102224336505575,.6228378347626219,.25,-.15,
     3.3,-.25,.25,-.25,-.25).

These are legal trial pairs, not a same-data pair. Exact all-angle geometry and whole-path bounds are proved in PROOF.md. Both materials and boundaries are connected, each material contracts to its origin and is SC, and both physical exteriors are connected. Both walls are genuinely nonspherical. Strict separation holds everywhere, so no shared exposed wall or hidden-fluid issue occurs. The common unbounded fluid is exactly G_+; the shell D_+\closure(D_-) is fluid only for the inner problem.

## Actual physical fields

For each actual D_± let U_±=p+s_± be the unique exterior sound-soft total field: (Delta+k^2)U_±=0 in G_±, U_±=0 on the entire own boundary, and s_± alone is outgoing. No value of U_+ in its solid is used.

On Gamma_+, F=U_-|Gamma_+ and q=partial_nu+ U_-|Gamma_+ are legal traces of the INNER field. The actual outer density is instead q_plus=partial_nu+ U_+|Gamma_+. They are distinct off root; the staged MATH-004 formula q-q_plus=Lambda_out F is respected. Membership in a mixed-DN trace space is never used as collision.

In dimensionless coordinates use Phi(X,Y)=exp(i|X-Y|)/(4pi|X-Y|). With normal from inner material into fluid, the complete outgoing combined potential is

    s_-=(D-iS)phi,
    (I/2+K-iS)phi=-exp(iX_z) on the WHOLE Gamma_-.

The coupling parameter1 here is a representation choice, not an incident coefficient or adjustable physical source. S and D are the complete single and double layer potentials, K the boundary principal value double layer. Density phi is solved from -p and is not a real geometry control or a free complex load. Equivalently the original PDE definition can be used directly. The full source-dependent residual is F=p+(D-iS)phi on Gamma_+.

If a fixed outer truncation is used to solve this exact problem, its condition must be (partial_r-Lambda_out)U=(partial_r-Lambda_out)p with the entire exterior DtN. The numerical diagnostic instead uses outgoing source fields directly and imposes no artificial outer radiation wall.

## Actual approximation used

The finite diagnostic uses ring sources with radii alpha_src R_-(t_j), 0<alpha_src<1. In this paragraph alpha_src is a numerical source placement factor, not the shape's alpha. Each source circle is strictly inside the actual material. Its kernel is the average over azimuth of exp(i distance)/distance. The inner -p equation determines all complex coefficients by two-pass complex QR least squares. No source coefficient is optimized as an independent physical control.

Azimuthal ring integration, boundary collocation and quadrature are finite numerical approximations. The exact physical solution is axisymmetric by uniqueness, but the code's finite ring quadrature has an unbounded-in-this-packet alias error. Every polar angular order remains in the exact PDE; none is declared zero merely because the code uses finitely many sources. The raw source coordinates and coefficients used at the endpoint checks are in logs/frozen_fields_and_cost_v1.json.

No guarantee of exact representation by the chosen interior source surface is assumed. The public MFS review explicitly discusses this issue. All numerical values remain UNCERTIFIED.
