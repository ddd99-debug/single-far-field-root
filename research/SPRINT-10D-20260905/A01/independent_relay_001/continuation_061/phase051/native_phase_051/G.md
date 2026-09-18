## 1. Fixed exterior foundations and Green function

Appendix F is the complete fixed-domain outgoing variational, all-harmonic, analyticity and Rellich proof from phase042/F. It is supplied in full, rather than using its old verdict. Only its fixed smooth-domain statements are used; its optional reference to a section5 amplitude formula is unnecessary because its displayed Wronskian proof supplies the nonvanishing denominators. Smooth Dirichlet data have a bounded outgoing solution map: take a smooth boundary lift supported in a fixed collar, subtract it, and apply the invertible form in F to the resulting bounded functional. General H^(1/2) lifts follow in flattened charts by Fourier extension exp(-t sqrt(1+|xi|^2)); its energy is equivalent to the H^(1/2) norm. Here all boundary data used are smooth. Fixed-chart elliptic estimates from F give every needed local derivative and far-field bound.

For z in the exterior, define H_D(.,z) by that map with trace -Phi_k(.-z). It is outgoing and homogeneous throughout the exterior, including x=z, where the source is separated from the boundary. On compact subsets in both variables away from the boundary its derivatives are bounded. Analytic dependence of the smooth trace on z and the fixed bounded inverse give analyticity in z, including in local Sobolev norms of x. Interior elliptic estimates give joint local analyticity of H_D; separate power series converge uniformly on smaller polydisks. Consequently its value H_D(z,z) is well-defined and smooth analytic locally. G_D has precisely its stated fundamental singularity and zero trace on the WHOLE old wall. Empty D has H_D=0.

The kernel is symmetric, G_D(x,z)=G_D(z,x), WITHOUT complex conjugation. Apply Green's second identity to the two outgoing Green fields on a large truncated exterior with small spheres around their distinct poles removed. The inner obstacle term is zero because both traces vanish. The two small-sphere terms are, with opposite signs, the two regular evaluations; Phi has coefficient1/(4pi r). The outer term tends to zero: each field is exp(ikr)a(hat x)/r+O(r^-2), with differentiated remainder, so the leading ik products cancel and the remaining integrated difference is O(1/r). Letting the small radii tend to zero proves symmetry. This argument uses no interior of the obstacle.

For y=R omega tending to infinity, the source expansion on any fixed compact set and on the whole fixed boundary is

 Phi_k(x-y)=exp(ikR)/(4pi R)[exp(-ik omega dot x)+O(R^-1)],

with every fixed derivative. Apply the fixed outgoing map to the boundary remainder. It follows locally that

 G_D(x,R omega)=exp(ikR)/(4pi R)[U_D(x;-omega)+O(R^-1)].

Symmetry therefore gives the complete mixed relation

 G_D^infinity(omega,z)=U_D(z;-omega)/(4pi).                 (1)

This is an operator identity, not recovery of its right side from the one original incident direction. All angular derivatives needed below follow from the smooth far-field map in F. No directional Rellich inference is made.

## 2. Exact all-mode small-ball equation

Fix z in a compact set strictly separated from D. Small balls have a surrounding annulus in the exterior. Removing such a closed ball leaves that exterior connected: any path segment entering it can be detoured in its surrounding connected spherical annulus. Thus the augmented obstacle is admissible, including if D was empty or had several components.

Use a layer on the added sphere with the ACTUAL background kernel:

 w_epsilon(x)=integral_(partial B_epsilon(z)) G_D(x,y) rho_epsilon(y)dS_y.

It is outgoing and has zero trace on the whole old wall. Set mu(t)=epsilon rho_epsilon(z+epsilon t), t in S2. The exact new-wall equation for U_D+w_epsilon is

 S_epsilon mu(s)=-U_D(z+epsilon s;d),
 S_epsilon mu(s)=integral_S2 epsilon G_D(z+epsilon s,z+epsilon t)mu(t)dS_t.       (2)

Work with S_epsilon:L2(S2)->H1(S2), using the full Sobolev spaces, not a cutoff. The Laplace operator S_0 with kernel1/(4pi|s-t|) has eigenvalues1/(2l+1) on ALL degree-l spherical harmonics. To see this directly, expand the Newton kernel for |x|<1 as sum r^l P_l(hat x dot t)/(4pi), use the addition theorem, and take its continuous layer trace at r=1. Thus the H1 norm, whose squared harmonic weights are1+l(l+1), makes S_0 an isomorphism; S_0(1)=1 and S_0(s_i)=s_i/3.

Put c_D(z)=ik/(4pi)+H_D(z,z), and J mu=integral_S2 mu, interpreted as a constant function. Taylor expansion gives the OPERATOR estimate

 S_epsilon=S_0+epsilon c_D(z)J+O_(L2->H1)(epsilon^2).       (3)

Here is an all-mode bound for that remainder. In the free kernel subtract1/(4pi r)+ik epsilon/(4pi), where r=|s-t|. The remainder is epsilon^2 r times a smooth bounded function of epsilon r. It and its first tangential s derivatives are O(epsilon^2), including their bounded weak derivatives at s=t. In the background part subtract epsilon H_D(z,z); the remainder is O(epsilon^2), as are its first tangential derivatives, since H_D is smooth on a fixed neighborhood of the diagonal in the physical exterior. Cauchy-Schwarz in t and integration in s bound both the L2 norm and the tangential gradient by C epsilon^2 ||mu||_L2. Constants are locally uniform in z. This proves(3) as an operator estimate, not just on finitely many harmonics.

S_0^-1 S_epsilon is within O(epsilon) of identity on L2. Its Neumann inverse is therefore bounded for small epsilon. Let U0=U_D(z;d) and a=grad U_D(z;d). Expansion of the complete right side in H1 gives

 mu=mu0+epsilon mu1+O_L2(epsilon^2),
 mu0=-U0,
 mu1=-3 a dot s+4pi c_D(z)U0.                            (4)

Indeed S_0 mu0=-U0; S_0 mu1+c_D Jmu0=-a dot s. The uniform inverse bounds the residual error in(4). In particular integral mu0=-4pi U0, integral mu1=16pi^2 c_D U0, and integral s mu0=0. The exact layer with this solved density supplies a physical solution of the WHOLE new and old Dirichlet problem. Exterior uniqueness in F identifies it with U_(D_epsilon)-U_D. There is no prescribed source substituted for an obstacle; rho is obtained from the exact sphere equation.

Taking the far field of the exact layer yields

 w_epsilon^infinity(hat x)=epsilon integral_S2 G_D^infinity(hat x,z+epsilon t)mu(t)dS_t
 =-4pi epsilon U0 G_D^infinity(hat x,z)
   +16pi^2 epsilon^2 c_D(z)U0 G_D^infinity(hat x,z)+O_C^m(epsilon^3).             (5)

The term from the first derivative of G_D^infinity and mu0 vanishes by integral t=0. The O(epsilon^2) density remainder and second Taylor remainders give O(epsilon^3) after the outer epsilon. They are uniform in every fixed angular C^m norm on compact center sets. Substitute(1) into(5) to prove(A), including beta=4pi c_D. All multiple scattering between D and the new ball is in G_D and the inverse(2).

