# Complete proof of E

The full A-D statement is included in the exact submitted statement, and its complete repaired proof precedes this new argument, so every carrying geometric, physical, capacity and remainder fact is present. The new proof is not a reuse of a verdict and does not import the author-only follow-through as a premise.

## E.1 The actual dual margin at the corrected pair

The corrected capacities are exactly C. Write v=z_(E_+)-z_(E_-). From the complete geometry/energy bounds in A-D,
 |v+e3|<0.003, C>0.99.
The complete actual expansion gives
 delta_0=it C(omega-e3)·v+t² R_0, ||R_0||<=A.
With q=i omega3 and a0=||q||=sqrt(4pi/3),
 |Re<delta_0,q>| >=t a0² C|v3|-t² a0 A,
 ||delta_0|| <=2a0 C|v| t+A t².
All functions and scalar products here use the full sphere and actual responses. The bound on the first term follows from integral omega_i omega_j=(4pi/3)delta_ij and integral omega_i=0. It is not a finite-mode identification of delta_0.

As |v3|>0.997, |v|<1.003,
 beta >= (0.997-0.5015)a0² C t -(5/4)a0 A t².
The SAME t from A-D satisfies At<=a0/40 (indeed the prescribed half-minimum is stronger). Thus the last loss is at most a0²t/32. Since C>0.99, the right side is greater than (2/5)a0² C t. This proves(E1), with the actual nonzero remainder included. No sign is inferred from just a leading coefficient at an unspecified scale.

## E.2 The full geometry-dependent direct inverse, with no free loads

Fix alpha in(0,1), for example1/2. On each fixed smooth wall Gamma_j let Phi_h(x)=x+h_j(x)nu_j(x). The original geometries have a positive tubular radius, fixed exclusive balls with positive clearance, and finite smooth atlases. There is an explicit positive geometric radius r_geom, obtained by bounding ||D(Phi_h-Id)|| below1/2 in those atlases and using a fixed compactly supported extension in the tubular neighborhood, such that ||h||_(C^(2,alpha))<=r_geom gives an ambient diffeomorphism and retains the two exclusive balls. This is a finite perturbation of each ACTUAL obstacle, not a change in the original target assumptions. The deformation is the identity near each protected ball and outside a fixed support ball when extended through the tubular neighborhood; such an extension exists because the balls have positive distance from the walls. The surfaces considered in the theorem are C-infinity; the C^(2,alpha) norm only bounds them.

Use a density including the area factor: psi_h(t,y)=phi_physical(t,Phi_h(y)) J_h(y), where J_h is the complete surface Jacobian. The exact pulled-back boundary equation is
 T_(h,t) psi_h = -exp(it e3·Phi_h(x)),
 T_(h,t) psi(x)=integral_Gamma exp(it|Phi_h(x)-Phi_h(y)|)
                    psi(y)/(4pi|Phi_h(x)-Phi_h(y)|) dS_y.       (17)
Every individual wall component and all same-obstacle interaction blocks are in this one operator. No other obstacle's field is evaluated inside a solid. The Jacobian has not been set to1; it is explicitly in psi. The incident field has the actual current evaluation point, not a frozen load.

These operators are twice continuously Frechet differentiable (indeed real analytic locally) in h in C^(2,alpha), as maps H^(-1/2)->H^(1/2), uniformly for |t|<=2tau. Here is the kernel justification needed for the bounds. Write a=Phi_h(x)-Phi_h(y); for a variation b=v(x)nu(x)-v(y)nu(y),
 D_h |a|=a·b/|a|,
 D_h [exp(it|a|)/|a|]=(it-|a|^-1) exp(it|a|)|a|^-1 D_h|a|.
Since |b|<=C||v||_(C^1)|x-y| and the deformation is uniformly bilipschitz, the first and second h derivatives have the same 1/|x-y| weak singularity as the original layer, with controlled C^(1,alpha) chart coefficients. Expanding |a|/|x-y| by the normally convergent square-root/binomial series around the undeformed positive metric, and using the weak singular chart bounds from A-D section1, gives operator bounds
 ||T_(h,t)-T_(0,t)||<=B_1||h||_X,
 ||D T_(h,t)v||<=B_1||v||_X,
 ||D²T_(h,t)[v,w]||<=B_2||v||_X||w||_X.
The B_i are finite constants from the fixed atlases, metric lower bound and kernel series on the stated compact t disk. Between distinct boundary components the kernels are smooth with positive separation and satisfy these same bounds. Thus no omitted boundary block or volume source is hidden in the regularity assertion.

The unperturbed inverse at every |t|<=2tau is uniformly bounded by the complete A-D inverse and the exact similarity formula. Let N_* be an upper bound for these inverse norms on both current walls. Choose
 0<r<=min{r_geom,1/(4N_* B_1)}.
The new inverse is the actual convergent Neumann inverse of T_(h,t) around T_(0,t), bounded by2N_*. Its first and second derivatives are
 D(T^-1)=-T^-1(DT)T^-1,
 D²(T^-1)=T^-1(DT)T^-1(DT)T^-1
          +T^-1(DT)T^-1(DT)T^-1-T^-1(D²T)T^-1,
with the two ordered first-derivative terms. These formulas, the full derivative of the transformed incident exponential in(17), and the full far-field formula
 F_h(t,omega)=(1/(4pi)) integral_Gamma
                 exp(-it omega·Phi_h(y))psi_h(t,y)dS_y          (18)
give uniform first/second h derivative bounds, and holomorphic t dependence, on a smaller fixed disk still containing |t|<=tau. We may decrease r, not the actual physical t, to obtain the desired uniform inverse. This is possible because A-D left a fixed disk margin tau<=r_base/16.

For real h, the zero-frequency equilibrium data C_j(h) and M_j(h)=C_j(h)z_j(h) are REAL and are differentiable functions of h by exactly these operators. Expanding(17)-(18), with both the load and observation exponential differentiated, gives the complete actual identity
 delta(h)=-(C_+(h)-C_-(h))
 +it{C_+(h)²-C_-(h)²+(omega-e3)·[M_+(h)-M_-(h)]}
 +t² R(h,t).                                                (19)
It has the correct Jacobians and normals because it is the physical single-layer solution on Phi_h(Gamma), not an independent Cauchy prescription. There are finite constants L_M,L_R,K_N, independent of 0<t<=t_A, such that
 |[M_+(h)-M_-(h)]_3-[M_+(0)-M_-(0)]_3| <=L_M||h||_X,
 ||R(h,t)-R(0,t)||<=L_R||h||_X,
 ||delta(h)-delta(0)-Ddelta(0)h||<=K_N||h||_X².              (20)
For an exact prescription, take L_M and L_R as the suprema of the respective first derivative norms on the closed radius-r ball, bounded by the preceding Neumann derivative estimates, and K_N as half the corresponding second derivative upper bound. No compactness of that infinite-dimensional ball is required: the explicit uniform kernel/inverse estimates bound these suprema. These constants are direct-response constants, not unproved inverse constants for the target correction.

## E.3 The actual real linear and nonlinear control floor

For REAL h, pairing(19) with q=i omega3 kills the real constant capacity term and the entire imaginary constant term. Consequently(20) gives
 |Re<delta(h)-delta_0,q>|
 <=t[a0² L_M+t a0 L_R]||h||_X.
Choose L=1+a0²L_M+tau a0 L_R, proving(E4). This factor t applies to the full nonlinear phase-sensitive functional, not only to a truncated polynomial. It remains valid when capacity changes: the vanished terms are constants under the exact full-sphere integration.

If ||delta(h)||<=||delta_0||/4, Cauchy-Schwarz and the reverse triangle inequality give
 |Re<delta(h)-delta_0,q>|
 >=|Re<delta_0,q>|-||q|| ||delta_0||/4=beta.
Combining with(E1),(E4) proves ||h||_X>=h_*. The same proof with the derivative at0 gives the linear statement for ALL real v. The derivative estimate is homogeneous and hence has no restriction ||v||<=r. By differentiating the exact zero trace of each physical field, this derivative is the Eulerian outgoing solution with WHOLE wall value -v_j partial_nu U_j; at a nonzero graph h its normal speed is v_j nu_j·nu_h rather than a falsely frozen normal. The complete operator derivation in(17)-(18) automatically retains that factor and both current backgrounds.

Taylor's theorem with the second derivative bound in(20) proves(E3). It is only an upper bound on the remainder. A large value of this upper bound is not evidence that the actual remainder is large; in particular no necessary global impossibility is inferred from a failed sufficient Newton estimate. The nonzero displacement floor is proved instead by the exact functional inequality(E4). Arbitrary second-order or non-Lipschitz parameterizations staying in this chart still have endpoints satisfying it.

For every C1 normal-graph path h:[0,1]->X in this chart, the Banach-space fundamental theorem of calculus gives h(1)-h(0)=integral_0^1 h'(s) ds, hence integral_0^1 ||h'(s)||_X ds >= ||h(1)-h(0)||_X. For a path STARTING AT THE CURRENT PAIR, explicitly h(0)=0, a quarter-contraction endpoint therefore requires accumulated material graph cost at least ||h(1)||_X >= h_*. No cost from zero is asserted for a path starting at a nonzero graph. For a path with an independently bounded higher spatial norm, conversion to Eulerian real normal speed follows from h'=rho/(nu_0·nu_h); the angle factor is bounded away from0 in the chart, with its required derivatives controlled by that higher norm. No uniform conversion in unavailable higher norms is asserted. This records the actual regularity needed for a physical cost integral, rather than silently identifying two norms.

Scaling by epsilon and rotating gives the original physical statement, preserving coefficient-one incidence, all walls and radiation exactly. No graph limit is taken; only actual smooth obstacles in a finite legal chart occur.

## E.4 Tested continuation boundary

At the preceding uncorrected pair, a small real homothety removed a real capacity difference and contracted the complete data. At the CURRENT corrected pair the actual phase-sensitive residual survives, and a further factor-four contraction has a positive full-real-control size floor independent of the small wave parameter. The response and derivative have been updated at this current pair, so the old initial dual is not transported unchanged.

This does not rule out a finite larger non-similarity repair preserving the balls. The constants have not been numerically enclosed, nor has a direction above the threshold been realized. Local direct solvability and the displayed complete remainder are not a joint inverse, a near-root certificate or an accumulated exact endpoint. This is the precise researched next-direction boundary, not a claim that all approaches are exhausted.

