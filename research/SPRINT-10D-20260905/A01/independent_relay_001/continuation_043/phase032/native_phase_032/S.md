# Actual two-source capture at a positive-capacity zero-volume inner limit

Fix the original k>0,d in S2 and coefficient-one p(x)=exp(ik d dot x). Admissible obstacles are bounded open one-sided C-infinity sets in R3 with connected exteriors; arbitrary permitted components are allowed. Their actual sound-soft fields have outgoing scattered parts and zero TOTAL trace on the whole boundary. Extend each total field by zero into its obstacle, denoting this H1_loc function by u_D. For an obstacle normal nu_D pointing into its exterior, put T_D=(Delta+k^2)u_D=partial_nu_D U_D times surface measure, as a distribution. Thus signed normal sources are retained.

Let A_n be admissible obstacles with closure(A_(n+1)) compactly contained in A_n, all inside one fixed ball, and let K=intersection_n closure(A_n). Assume K has Lebesgue measure zero, positive Newtonian capacity, and connected complement. Capacity is inf integral_R3|grad eta|^2 over real smooth compact eta>=1 near K. For a ball B_L containing K, define V_K^L as the H1(B_L) closure of smooth functions on a neighborhood of closure(B_L) that vanish on a neighborhood of K. This is the capacitary Dirichlet space, not the free H1 space.

(A) There is a unique actual outgoing Dirichlet scattering field U_K in this variational sense for incidence p. Its representatives on different balls agree, giving u=U_K in H1_loc(R3), analytic on G_K=R3 minus K. The actual u_An converge to u strongly in H1 on every fixed ball. Their scattered fields converge in C^m on every fixed compact subset of G_K, and their far fields converge in C^m(S2), for every nonnegative integer m. The far field F_K and the compact source T=(Delta+k^2)u supported on K are nonzero.

Now suppose, as an ACTUAL physical hypothesis, that each A_n has a distinct admissible outer competitor B_n with closure(A_n) compactly contained in B_n and identical FULL complex far field for the SAME p. No B_n sequence, continuation or equality is asserted to exist. No uniform outer radius, curvature, boundary parametrization, topology, component count or collar is assumed.

(B) The B_n are contained in one fixed ball for all sufficiently large n. Put Omega_n=B_n minus closure(A_n) and w_n=u_An-u_Bn; this is exactly 1_Omega_n u_An, belongs to H_0^1 of a fixed ball, and satisfies ||grad w_n||_2^2=k^2||w_n||_2^2. Its ACTUAL L2 norm is bounded above and bounded away from zero for large n. After a subsequence there is a nonempty bounded open M which is a union of connected components of {x in G_K:U_K(x)!=0} such that

 1_Omega_n -> 1_M in L1(R3),  1_Bn -> 1_M in L1(R3),
 w_n -> w=1_M u strongly in H1(R3),
 u_Bn -> v=u-w strongly in H1 on every fixed ball.

One has |M|>=3pi^2/(16k^3), w!=0, w in H_0^1 of a fixed ball, w and v in V_K^L on every larger ball, and ||grad w||_2^2=k^2||w||_2^2. In particular no normalized substitute or fractional limiting mask replaces the actual shell field. No H1 regularity of 1_M itself is asserted.

(C) All three actual source distributions converge strongly in H^-1(R3):
 T_An -> T, T_Bn -> T_out=(Delta+k^2)v,
 T_An-T_Bn -> (Delta+k^2)w=T-T_out.
Both limiting sources are nonzero and distinct. Outside K, T_out is supported on the actual zero set of U_K. There are a fixed phi in C_c^infinity(R3 minus K) and c>0 such that, along the subsequence for all large n,

 | integral_boundary(B_n) phi partial_nu_Bn U_Bn dS | >= c.

Thus a nonzero actual outer source survives a fixed distance away from the inner limit. For every entire Helmholtz test q, the exact compact-source moment identity <T-T_out,q>=0 holds. The exterior field of v equals U_K outside a fixed ball and has the same nonzero scattered far field F_K and the SAME coefficient-one incoming plane.

Consequently, if the ACTUAL limiting U_K has no bounded nonzero component in G_K, no such nested pair sequence is possible. This criterion is not asserted to hold for every screen or every k.

Scope: this is a conditional physical limit theorem with an actual-pair hypothesis. It closes mass/source loss in that limit mechanism. It does not construct any B_n, prove nonexistence of all such sequences, establish a smooth admissible outer limit, erase the positive-capacity inner source, or resolve the original full-class uniqueness/counterpair alternative. K has zero volume and is not itself an admissible nonempty open obstacle. No auxiliary incidence replaces p.
