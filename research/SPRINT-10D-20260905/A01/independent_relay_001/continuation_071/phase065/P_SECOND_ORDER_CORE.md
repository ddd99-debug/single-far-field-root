# Complete proof of the balanced-radius second-order correction

The exact complete preceding C071 proof and its full old foundations are appended to make the request standalone. Only the full exterior Green inverse/regularity, exact scaled sphere layer construction, and standard field trace definitions are used. The new quadratic expansion, signs, phase choice, actual second derivative, legal finite step and its limitation are proved here. No prior verdict is a premise.

## 1. Symmetric ACTUAL background and adjoint amplitude

Use L_k=−Delta−k² and Phi=e^(ik|x−y|)/(4pi|x−y|). The full G_D=Phi+H_D solves L_k G_D=delta_y, zero on EVERY old D wall, outgoing in x. The appended exterior variational proof applies to a bounded smooth obstacle with any permitted components and connected exterior. It gives the fixed Dirichlet inverse and all required local boundary estimates. H_D is its actual response to −Phi on D; it is not discarded.

Bilinear reciprocity follows by applying Green's identity outside D, punctured at the two source points, and canceling the two outgoing far expansions at infinity. It gives G_D(x,y)=G_D(y,x). The mixed far identity, including its coefficient, can be obtained directly as follows. When y=t omega and x lies on a fixed compact fluid set,

 Phi(x,t omega)=e^(ikt)[e^(−ik omega·x)/(4pi t)+O(t^−2)]

in every fixed smooth norm up to the old wall. Applying the fixed exterior Dirichlet inverse to its negative wall trace shows

 G_D(x,t omega)=e^(ikt)[U_D(x,−omega)/(4pi t)+O(t^−2)].     (1.1)

Here U_D(.,−omega) is only a test response used to derive the kernel coefficient. The actual field in the theorem always has the original d. By reciprocity(1.1) identifies G_D^infinity(omega,x)=U_D(x,−omega)/(4pi). For the outgoing layer V with its complete conjugate T density,

 V^infinity(−d)=int_Gamma U_D(x,d)conjugate(T(x))dS/(4pi)
               =N²/(4pi)>0.                              (1.2)

The old D boundary trace of V is zero. On Gamma it has its displayed source distribution; it is not asserted homogeneous through that surface. Its use at remote points and infinity retains that source. This is the old full-residual adjoint identity rederived for its exact signs, not counted as the new result.

The half-turn leaves the original plane and D invariant, so physical exterior uniqueness gives u(Rx)=u(x), and G_D(Rx,Ry)=G_D(x,y). Because Gamma is also invariant, V(Ry)=V(y). These equalities hold only on the actual domains; no field is continued into a solid.

Choose a fixed omega in a small angular neighborhood of−d, different from the axis. By(1.2) and continuity V^infinity(omega)!=0. Write mu=d·omega>−1 and v_omega=V^infinity(omega). Let

 t_n=[pi/2−arg(v_omega)+2pi n]/[k(1+mu)].                 (1.3)

For all sufficiently large integers n this is positive, tends to infinity and places both p=t_n omega and q=Rp outside any fixed old enclosing ball. Their distance is t_n|omega−R omega|, a positive fixed multiple of t_n. They therefore admit disjoint positive balls with a uniform small radius bound, and the usual disjoint-collar path detours preserve every required connected exterior.

## 2. The COMPLETE quadratic several-ball expansion

This step includes the term that would be lost by treating the balls as freely chosen point loads. For two small positive radii b1,b2 at fixed separated p1,p2, use the exact representation

 u_b(x)=u(x)+sum_i b_i int_S² G_D(x,p_i+b_i eta)sigma_i(eta)dS.

The full two-sphere scaled boundary operator is the same diagonal S0 plus all diagonal Helmholtz/old-wall and off-diagonal blocks as in the preceding complete proof. Its Neumann inverse exists on the ENTIRE H^(−1/2)->H^(1/2) trace product space for small radii. Expanding through first order in the boundary operator gives

 K_ii=S0+b_i D_i (1 tensor integral)+O(b_i²),
 K_ij=b_j G_D(p_i,p_j)(1 tensor integral)+O((max b_i)²), i!=j,
 D_i=ik/(4pi)+H_D(p_i,p_i).                               (2.1)

The ik/(4pi) is the CONSTANT first derivative of e^(ik b_i|xi−eta|)/(4pi|xi−eta|). In particular it is present even when the old obstacle is empty. The right side is−u(p_i)−b_i grad u(p_i)·xi+O(b_i²). Its linear angular part has mean0; S0^−1 preserves that property, since it is diagonal in all spherical harmonics. The mean of sigma_i is consequently

 int sigma_i=−4pi u_i+(4pi)²sum_j b_j R_ij u_j+O((max b_i)²),
 R_ii=D_i, R_ij=G_D(p_i,p_j) (i!=j).                      (2.2)

When substituted in the potential, its first kernel derivative against the leading constant density also has mean0. Thus on the WHOLE target, and with every fixed derivative on any fixed separated collar,

 u_b=u−4pi sum_i b_i u_i G_i
       +(4pi)² sum_(i,j) b_i b_j G_i R_ij u_j
       +O((max b_i)³),                                   (2.3)

where u_i=u(p_i), G_i(x)=G_D(x,p_i). This is the expansion of the exact full inverse and physical field, not a two-charge model substituted for it. Every old boundary remains zero in the exact representation, and the two exact sphere equations impose both whole new zero boundaries.

For precision about differentiated remainders, the scaled kernels extend smoothly in the real parameters b_i near0 by their displayed formulas. The diagonal free term uses exp(ik b_i|xi−eta|); this extension need not represent a negative-radius obstacle, and no such obstacle is asserted. On positive radii it is exactly the physical kernel. Invertibility near0 and differentiation of K^−1 K=I give bounded derivatives of every fixed finite order. Taylor's formula therefore justifies the differentiated second-order remainder as O(max b_i), rather than formally differentiating an unknown O term.

Uniformity needed at large t is also available here. For p_i=t omega or t R omega, the old boundary data Phi(.,p_i) and all their fixed derivatives on the bounded D walls are O(1/t). The fixed Dirichlet inverse gives the same order for its response in a fixed enclosing collar. Outgoing Green representation of that response evaluated at p_j gives

 H_D(p_i,p_j)=O(t^−2),                                   (2.4)

including i=j, and fixed local derivatives in either far variable obey the same estimates up to changed constants. The free off-diagonal kernel is O(1/t), because |p1−p2| is a fixed multiple of t. The incident plane and its fixed local derivatives at p_i are uniformly bounded. Therefore all scaled inverse and density derivatives through order4 are bounded uniformly for t>=t0 and 0<=b_i<=b0, after a fixed small b0 is chosen. At x on the fixed Gamma or any fixed shell collar, G_D(x,p_i+b_i eta) and its local source derivatives are O(1/t). It follows that every radius derivative through order4 of u_b−u is O(1/t); its value is O((b1+b2)/t). The third-order remainder in(2.3) is O((max b_i)³/t), and its second derivative remainder is O(max b_i/t). These bounds follow directly by Taylor's formula applied to the uniformly differentiated exact inverse. The corresponding F derivatives of positive order through4 are bounded by C/t, since products of response derivatives contribute only O(t^−2).

One can justify the diagonal trace-space estimate without an unproved kernel regularity claim: the Helmholtz single layer on the unit sphere at frequency z has eigenvalue i z j_l(z)h_l(z). Match regular inside and outgoing outside spherical waves and use the Wronskian to obtain continuity and a derivative jump−1. The normalized j_l power series and the finite factored h_l polynomial in the supplied foundation give |i z j_l(z)h_l(z)−1/(2l+1)|<=C|z|/(2l+1), uniformly for small z and all l. The same convergent series give fixed parameter derivative bounds. This proves the O(b_i) operator perturbation on the whole trace space. Off-diagonal and H_D kernels are smooth by separation and the fixed exterior inverse. No finite-mode assumption occurs in(2.1)-(2.4).

## 3. Exact zero first derivative and the full signed second derivative

Put p1=p,p2=Rp, b1=b+a,b2=b−a. By background symmetry u1=u2=U and D1=D2=D_p, while the off-diagonal value is O_p=G_D(p,Rp). Swapping a to−a and applying R leaves the actual geometry and original incidence related by that isometry. Physical uniqueness gives T_b(−a)(Rx)=T_b(a)(x). Hence F_b is EXACTLY even at positive b, not merely to a formal order. In particular F_b'(0)=F_b'''(0)=0. The first actual response on the symmetric base is odd under R, so it is orthogonal to the even T_b(0); this is a genuine obstruction to first-order contraction in this balanced subspace only.

At zero radius the first a derivative of(2.3) on Gamma is−4pi U(G_p−G_Rp). The second is

 2(4pi)² U(D_p−O_p)(G_p+G_Rp).

Since int_Gamma conjugate(T)(G_p+G_Rp)=2V(p), the exact limiting full objective curvature is

 H0(t)=(4pi)² |U|² ||G_p−G_Rp||²
          +4(4pi)² Re[U(D_p−O_p)V(p)].                   (3.1)

The first term is the positive SQUARED first response; the second is the second physical response. Omitting either is invalid. The zero-radius calculation is used only as a continuous extension selecting small positive parameters. No zero-radius obstacle is an endpoint or a physical solution here. Uniform differentiated bounds in section2 give

 F_b''(0)=H0(t)+O(b/t).                                  (3.2)

Use the actual far expansions and(2.4):

 U=e^(ikt mu)+O(t^−1),
 V(p)=e^(ikt)v_omega/t+O(t^−2),
 D_p−O_p=ik/(4pi)+O(t^−1),
 ||G_p−G_Rp||=O(t^−1).

At the distances(1.3), U V(p)=i|v_omega|/t+O(t^−2), so

 H0(t_n)=−16pi k |v_omega|/t_n+O(t_n^−2).                (3.3)

The sign of the imaginary diagonal term is decisive. For large n the leading negative term dominates the positive square and every old-background interaction. By(3.2), choosing a sufficiently small b0 independent of large n gives, for0<b<b0,

 c1/t_n<=−F_b''(0)<=C1/t_n,
 sup|F_b''''|<=C4/t_n,

for example c1 can be8pi k|v_omega| after suitable choices. This proves(1) for ACTUAL positive-radius physical configurations. Nothing here asserts full stationarity of F under all directions; in particular the common radius-sum direction may already have a nonzero first derivative.

## 4. A definite nonlinear fraction, legality, and actual cost

Set kappa_b=−F_b''(0)>0. Evenness and the fourth-derivative bound give the TRUE Taylor estimate

 F_b(a)<=F_b(0)−kappa_b a²/2+C4 a⁴/(24t_n).

Take a=±b/4 and reduce b0 so C4 b0²<=96c1. Then

 F_b(a)<=F_b(0)−kappa_b b²/64.

Since2F_b(0)=||T_b(0)||², taking the square root gives(2). The bracket is nonnegative because F_b(a)>=0 and the preceding inequality; choosing b0 still smaller also makes it bounded away from0 if desired. This is a fixed fractional radius step, not an arbitrarily unspecified perturbation after a negative derivative.

The actual balls have radii between3b/4 and5b/4. Centers are fixed and separated by a multiple of t_n; all old components are fixed. Smooth radial ambient motions in their disjoint collars realize the control and preserve connected exteriors. The sum of the radii is exactly2b. It is not asserted that the interacting union's Newtonian capacity is fixed. Its total Euclidean volume increases by8pi b a²; this is allowed, and no exact-M claim is made. The two-sided sum of absolute normal radius displacements is2|a|=b/2; at each fixed b the boundaries remain C-infinity with finite positive reach. There is no claim of uniform reach as b->0.

The gain is also bounded above by a constant times b²/t_n using the complete second/fourth derivative bounds. Thus it is comparable to b²/t_n while this physical radius cost is b/2. Taking t_n larger decreases the efficiency; it does not produce a uniform full-residual contraction. For each actual fixed pair the constants supply a finite legal step. Repeated use on changing backgrounds would require re-establishing all full inverse and geometry constants, so the one-background calculation is not an infinite controller theorem.

Finally section2 gives ||T_b(a)−T||<=C b/t_n for all |a|<=b/4. Choose the already small b0/t0 so this is at most N/2. Then the FULL actual residual is at least N/2 on this family, proving(3). On any fixed shell subregion the actual field likewise stays close to u, so its positive mass stays bounded away from0; this does not supply a second zero boundary. In the annular application, the preceding complete-cluster inequality gives a more structural version of the same obstruction, since the new odd inner moments are small and the phase margin remains positive. Neither proof uses a changed incoming wave or fields through the balls.

## 5. Contributions and precise remaining arrow

The old first-order insertion identity and small-body inverse are antecedents; the new use is an ACTUAL balanced-radius direction whose full first derivative is exactly zero, while its full second derivative has a rigorously selected negative sign and a legal b/4 nonlinear contraction. All old walls, the positive response-square term, the diagonal ik/(4pi), cross-ball scattering and the source on Gamma are present. This is a second-order physical repair, not a generic scalar-order conjecture, finite matrix fit or a stationary Hessian classification.

It changes the local executable correction: a first-order-invisible common control can still improve the complete physical T at finite admissible geometry. It does not close accumulated elimination: the proven gain/cost tends to0 with remoteness/small radius, and the entire controlled family retains a positive T floor. No required-divergent contraction sum and summable smooth geometry budget are proved. A finite-amplitude full-wall response correction beyond this small-body image is still the first unsupported terminal arrow. The original full-class alternative remains UNRESOLVED.
