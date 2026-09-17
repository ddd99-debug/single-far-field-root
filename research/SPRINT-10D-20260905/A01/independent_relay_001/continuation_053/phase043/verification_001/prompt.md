Run_id: 20260917T230807Z_ccad71fc85af. Statement: # Complete common-ball test for an arbitrary physical same-plane pair

Fix the ORIGINAL k>0,d in S2 and coefficient-one incident plane p_d=exp(ik d dot x). Every obstacle below is a bounded open one-sided C-infinity subset of R3 with connected exterior, with arbitrary permitted components (the empty obstacle is also allowed). Use Phi_k(x)=exp(ik|x|)/(4pi|x|) and far-field normalization s(x)=exp(ik|x|)F(hat x)/|x|+O(|x|^-2). Write U_D(x;alpha) for the physical total field for the coefficient-one plane of direction alpha. Define G_D(x,z)=Phi_k(x-z)+H_D(x,z), the full outgoing Dirichlet Green function, and beta_D(z)=ik+4pi H_D(z,z). These auxiliary directions define the operator and are NOT additional data assumed in the original problem.

(A) For fixed D and a center z separated from its closure, the ACTUAL obstacle D_epsilon=D union B_epsilon(z) is admissible for all sufficiently small epsilon>0. Its original-plane far field obeys

 F_(D_epsilon)(hat x;d)=F_D(hat x;d)-epsilon P_D(hat x,z)+epsilon^2 beta_D(z)P_D(hat x,z)+O(epsilon^3),
 P_D(hat x,z)=U_D(z;d)U_D(z;-hat x).

The remainder is in the complete C(S2) norm (and any fixed angular C^m norm), locally uniformly for z in compact subsets of the exterior. This is an actual finite-radius, all-mode, full-background expansion; neither factor is replaced by its free-space value.

(B) Suppose D1,D2 are DISTINCT original-admissible obstacles whose original full complex far fields agree. Let Omega be their unbounded common exterior, U their common original total field there, and V ANY nonempty open ball with compact closure outside a ball containing both obstacles. Then

 C_z(hat x)=U(z)[U_D1(z;-hat x)-U_D2(z;-hat x)]

is nonzero in L2(S2) for an OPEN DENSE set of centers z in V. For every such fixed z and every sufficiently small positive epsilon,

 ||F_(D1 union B_epsilon(z))-F_(D2 union B_epsilon(z))||_L2 >= (epsilon/2)||C_z||_L2 >0.

Both augmented obstacles remain distinct and admissible and use exactly the original plane. Thus any hypothetical distinct original pair is separated by a generic common small ball in EVERY remote probe region. No distinct original pair is asserted to exist.

(C) For every center z as above, the first-order contrast at EXACT backscatter hat x=-d vanishes automatically. Its next term is

 F_(D1 union B_epsilon(z))(-d;d)-F_(D2 union B_epsilon(z))(-d;d)
 =4pi epsilon^2 U(z)^2[H_D1(z,z)-H_D2(z,z)]+O(epsilon^3).

No nonvanishing of this diagonal coefficient at every center is asserted. In particular a first-order backscatter check is insufficient for the complete contrast in(B). If, in addition to original equality, the augmented full far fields agree along radii epsilon_n(z)->0 for EVERY z in a nonempty remote open ball, then D1=D2. This extra perturbation-data hypothesis is NOT a consequence assumed from the original measurement.

Scope: these results test physical transport of an ambiguity through common additions, with both old walls and all interactions retained. They do NOT prove original full uniqueness, construct an original counterpair, or derive extra measurements from a single column. No boundary, component, convexity, nesting or symmetry restriction on the original D1,D2 is used.
. Proof:
# Complete proof and carrying boundary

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

## 3. Full Green equality in a remote set forces equality of arbitrary obstacles

Let Omega be the unbounded component of the intersection of the two exteriors. Suppose G_D1^infinity(hat x,z)=G_D2^infinity(hat x,z) for all directions and z in a nonempty open subset W of Omega. For each fixed z in W, the difference of the two Green functions is homogeneous throughout Omega (their identical point singularities cancel), outgoing, and has zero far field. Rellich and unique continuation in F give equality for x throughout Omega. For fixed x in Omega, symmetry and the cancellation of the common singularity make the difference homogeneous in z throughout Omega. It vanishes on W, so it vanishes on all Omega. Thus G_D1=G_D2 on Omega times Omega, away from the canceled diagonal. No equality in other common-exterior components is used.

For completeness there is an accessible boundary patch of one obstacle strictly exterior to the other whenever the obstacles differ. Smooth one-sided obstacles are regular open sets: int(closure D)=D, by the local boundary graph. Consequently, after interchanging indices, there is q in D1 outside closure(D2). In the connected open exterior of D2 join q to a point outside a containing ball by a path gamma:[0,1]->G_D2, then to infinity in the obstacle-free region. The set of t for which gamma(t) lies in closure(D1) is nonempty compact and has a largest member t0<1. Its last point y=gamma(t0) is on boundary(D1) and outside closure(D2). The path after t0 is in the common exterior and joins infinity, hence lies in Omega. Choose a boundary chart at y disjoint from closure(D2); its exterior side is connected and meets that final path arbitrarily close to y. It therefore belongs entirely to Omega. This supplies a whole patch and an outward-normal approach y+t nu1(y) in Omega. Neither finitely many crossings nor a transversality theorem is needed.

Fix z in Omega away from y. Equality of the kernels and their boundary continuity imply G_D2(y,z)=G_D1(y,z)=0 by approaching y from that exterior side. Now take z=y+t nu1(y), t down to0. Because y is separated from D2,

 G_D2(y,z)=exp(ikt)/(4pi t)+H_D2(y,z),

and H_D2 is bounded near(y,y). This cannot be zero for all such t. The contradiction proves D1=D2. Common solid components have neither been removed nor continued through.

## 4. Generic physical separation and the blind first-order observation

Assume the original full far fields agree. Their scattered-field difference is outgoing and has zero far field; thus U1=U2=U on Omega. U is not identically zero on any open subset of Omega, since unique continuation to infinity would contradict U=p_d+O(1/r). Formula(A) gives, in the complete angular norm,

 Delta F_epsilon=-epsilon C_z+O(epsilon^2).                (6)

If C_z vanished for every z in some nonempty open subset of V, restrict to a smaller open subset where U(z) is nonzero. Then(1) gives full Green far-field equality there. Section3 would force D1=D2, contrary to the hypothesis. The map z->C_z is continuous in L2 by the analytic dependence already proved. Its zero set is therefore closed in V and has empty interior; its complement is open dense. For each center in that complement, divide(6) by epsilon and use the triangle inequality to obtain the bound in(B) for all sufficiently small positive epsilon. These bounds are fixed-pair and fixed-center; no uniform lower bound near exceptional centers is asserted. Distinctness of augmented obstacles follows because the common ball is disjoint from both old closures, so every original difference remains outside it.

At hat x=-d, both factors P_D are exactly U(z)^2. The order-epsilon terms and the ik part of the order-epsilon^2 terms cancel between the two obstacles, giving(C). This does not assert that a first-order angular contrast has a nonzero value at that particular direction. If augmented full equality holds along a positive radius sequence tending0 at every center in an open V, (6) forces C_z=0 throughout V. The preceding Green argument forces equality of the obstacles. Notice the extra perturbation hypothesis: original data do not include it.

## 5. Actual source accounting and scope boundary

The correction w_epsilon has zero trace on the OLD wall but generally has nonzero old-wall normal derivative. On that wall its derivative is the layer of partial_nu_x G_D(x,y) with the solved rho. That reaction source is exactly why the free-space monopole is insufficient. Equivalently the zero-extended original total field has (Delta+k^2)U_ext=h_D^d delta_(boundary D), with h_D^d=partial_nu U_D. The full Green function zero extension obeys (Delta+k^2)G_ext=-delta_z+h_D^z delta_(boundary D). The densities h_D^d and h_D^z are different loads, both retained. Equality for the plane constrains the first radiated density difference, not the second. Nothing in this proof identifies fields in inaccessible components or deletes a common source.

The theorem therefore tests, rather than assumes, preservation of a same-data pair under a physical perturbation. It is conditional on a pair for its separation assertion, and gives no example of such a pair. It supplies no first-order no-go statement for deforming both old walls simultaneously. The original target has not been proved or refuted.

## 6. Dependencies, literature and reproducibility

All load-bearing arguments are Sections1-5 and complete Appendix F below. The standard harmonic expansion, surface addition theorem, finite-chart Sobolev estimates and elementary Green identities have been made explicit where used. No primary-paper inverse theorem is imported as a black box.

Context only: A.G. Ramm, Wave scattering by small bodies of arbitrary shapes, arXiv:math-ph/0011034v1, Section2 equations(3)-(7),(14)-(15), gives the classical leading capacity term -C u0/(4pi) for a small sound-soft body. This term and phase036's fixed-background first-order formula are antecedents. Sections1-2 here prove the actual background second coefficient and the complete norm remainder required for this application. D. Zhang and Y. Guo, Uniqueness results on phaseless inverse scattering with a reference ball, arXiv:1802.03592v2, Theorem3.1, assumes the reference configuration PLUS point-source and superposed measurements. Its proof was read for its use of mixed reciprocity and the extra measurement input. Its uniqueness theorem is not applied to the original one-plane problem here. Neither an inaccessible external theorem nor a certificate is a premise.

Reproduction: run build.py with the installed interpreter. It materializes exact statement/proof/request with write_bytes and copies only the needed complete F. No numerical truncation enters the theorem. A separate coefficient check is only an arithmetic sanity check, not the all-mode proof. The exact complete request must undergo fresh independent review before author acceptance.

# Appendix F: complete fixed-domain carrying proof

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.




Use AGENTS.md to verify the above proof for the statement.