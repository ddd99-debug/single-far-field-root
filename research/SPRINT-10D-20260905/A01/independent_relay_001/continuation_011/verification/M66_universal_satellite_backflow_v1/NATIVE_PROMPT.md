Run_id: 20260909T040533Z_bc8e7db5e963. Statement: # Normalized candidate: universal satellite-induced physical backflow

Fix the original k>0 and d in S^2, with coefficient-one incident p_d(x)=exp(ikx·d). Let D be any nonempty bounded open C-infinity one-sided sound-soft obstacle with connected exterior G_D. No connectivity of D or its boundary, geometric shape restriction or interior spectral exclusion is assumed.

Let U_D=p_d+u_D^s be the exact outgoing physical solution and J_D=Im(conj(U_D)grad U_D).

1. The set {x in G_D:(I-d tensor d)J_D(x)!=0} is open dense in G_D.
2. In every nonempty exterior open set one can choose a center x0 such that adding any sufficiently small disjoint ball B_epsilon(x0) creates an exact physical total field with
   J_(D union B_epsilon(x0))(x0+epsilon r*omega*)·d <= -c*
   for fixed r*>1, omega* in S^2 and c*>0 independent of epsilon. The obstacle remains admissible. Its full complex far-field change satisfies, for every fixed m,
   f_(D union B_epsilon(x0))-f_D
   =-4pi epsilon U_D(x0)G_D^infinity(.,x0)+O_(C^m(S^2))(epsilon^2),
   where G_D is the outgoing Dirichlet Green function and G_D^infinity(.,x0)!=0. Consequently the data change is nonzero and has L^2 norm bounded above and below by positive constants times epsilon.
3. There is a sequence D_n, each obtained by adding one disjoint ball to D, with closure(D_n)→closure(D) in Hausdorff distance and f_(D_n)→f_D in every C^m(S^2), such that every D_n has backward longitudinal physical current on a nonempty exterior open set and f_(D_n)!=f_D.

Far fields are expressed by u^s(r theta)=e^(ikr)f(theta)/r+O(r^-2); any other common fixed nonzero prefactor preserves all equality/convergence assertions.

These are scoped analytic author claims, with the complete general-background Green construction and exact operator estimates in PROOF.md. No pending earlier verification is a premise. The result does not establish a topology-preserving C-infinity boundary perturbation theorem, a uniform bound over backgrounds/centers, an equal-data pair, or original alternative A. Original A and B remain unresolved.
. Proof:
# General physical backgrounds: transverse current, shrinking-ball backflow, and exact data change

RH_MODE=RETHLAS_ONLY. Required model/effort: gpt-6-astra / ultra; effective backend UNVERIFIED. This is a post-comparison author candidate, not a blind experiment, native-verifier output, or final nonauthor certification.

The original k>0, d in S^2 and coefficient-one incident p_d(x)=exp(ikx·d) are fixed throughout. No pending verification, including M63, M64 or M65, is a premise. The earlier two-ball calculation motivates the present construction; the estimates needed here are reproduced, and the general-background Green function is constructed below.

## Scope and notation

D is a nonempty bounded open set with C-infinity one-sided boundary Gamma and connected exterior G=R^3\closure(D). Neither D nor Gamma is required to be connected. Let U=p_d+u^s be its physical sound-soft field and J=Im(conj(U)grad U). For any unit omega write P_omega=I-omega tensor omega.

Use the common calculational normalization
u^s(r theta)=e^(ikr)f_D(theta)/r+O(r^-2).
Any other fixed common nonzero far-field prefactor changes both sides of our data comparisons by that prefactor. It changes neither equality nor convergence. Define
Phi_k(x,y)=e^(ik|x-y|)/(4pi|x-y|).

The proposed result is a universal obstruction to stability of pointwise forward-current coercivity under the specifically stated addition of a tiny disjoint component. It does not establish a topology-preserving C-infinity deformation result, nor a uniform bound over different obstacles or centers.

## Standard dependencies with exact scope

We use the following classical local and scattering facts.

- An outgoing Helmholtz solution outside a ball has a smooth far-field expansion with spatial first derivatives O(1/r), and radial differentiated remainder O(r^-2). A zero far field implies zero solution outside that ball (Rellich).
- Helmholtz solutions are real analytic inside their domains and satisfy unique continuation on a connected open domain.
- Smooth homogeneous Dirichlet data on a smooth boundary give a solution smooth up to that original boundary locally. This says nothing about continuation through the obstacle.
- For a smooth compact surface Gamma with normal nu pointing from D into its exterior, the single and double potentials S_k,D_k have traces
  gamma^+ S_k phi=gamma^- S_k phi=S_k phi,
  gamma^± D_k phi=(±I/2+K_k)phi;
  the double-layer normal derivative has no jump, and
  partial_nu^± S_k phi=(∓I/2+K'_k)phi.
  On a C-infinity Gamma, the boundary operators S_k,K_k map H^s to H^(s+1) for each nonnegative integer s, and are compact on C(Gamma). Potentials and their kernels are smooth away from Gamma.
- Green's identity applies to the smooth interior/exterior pieces; in particular div Im(conj(V)grad V)=0 for a Helmholtz solution.

A public source checked for the layer statements and direct construction is Pedro Serranho, *A Hybrid Method for Inverse Obstacle Scattering Problems*, Göttingen dissertation (2007), paper_id=Serranho-2007-dissertation, theorem_id=Theorems 2.9--2.13 and Remark 2.14, arXiv id=not identified, https://d-nb.info/988952734/34. The definitions and relevant proofs on printed pp.16 and 21--25 were downloaded, extracted and read. The source introduces a connected boundary. We use its local jump/mapping statements componentwise and prove the needed general-boundary solvability below. Off-diagonal kernels between distinct compact components are smooth. Thus connected boundary and interior nonresonance are not silently added.

# Lemma 1. Every exterior open set contains transverse physical current

## statement

For every nonempty D as above,
{ x in G : P_d J(x) != 0 }
is an open dense subset of G.

## proof

The components of U, their derivatives, and therefore J are real analytic in G. If P_d J vanished on a nonempty open set, analyticity and connectedness would make it vanish throughout G. Then J=q d for a real analytic scalar q, and div J=0 gives d·grad q=0.

Choose R with closure(D) contained in B_R. If x·d>R, the entire forward ray x+td, t>=0, lies in G. The physical asymptotics give
U=p_d+O(|x|^-1), grad U=ikd p_d+O(|x|^-1),
hence J=kd+O(|x|^-1). Constancy of q on the forward ray implies q(x)=k. Thus J=kd on an exterior half-space. Analyticity then gives J=kd everywhere in G.

But D is nonempty and bounded, so it has a boundary point. Smoothness up to Gamma and U|Gamma=0 imply J tends to zero there, contradicting J=kd with k>0. Hence the transverse zero set has no interior. Its complement is open by continuity and dense by the preceding contradiction.

Nonemptiness is necessary: D empty gives U=p_d and J=kd.

# Lemma 2. General-background outgoing Green function, with controlled regular part

## statement

For every y in G there is an outgoing Dirichlet Green function
G_D(x,y)=Phi_k(x,y)+H_D(x,y),
zero on Gamma, with H_D smooth in x throughout G. If a closed ball N lies in G, H_D is jointly C-infinity on N×N. Its far field G_D^infinity(theta,y) is jointly smooth on S^2×N and is not the zero function of theta for any y in N.

No interior spectral exclusion and no connectivity of D or Gamma is required.

## proof

Fix a real coupling parameter eta>0 and let
B=I/2+K_k-i eta S_k
on C(Gamma). The standard compact mapping statements make B Fredholm of index zero. We give the injectivity argument because it removes the otherwise dangerous interior-resonance hypothesis.

If B phi=0, first bootstrap the homogeneous density: phi belongs to C(Gamma), hence L^2(Gamma), and phi=-2(K_k-i eta S_k)phi successively belongs to every H^s(Gamma) by the smoothing mapping properties, hence is C-infinity. The outgoing combined potential v=(D_k-i eta S_k)phi is therefore smooth up to each side of Gamma and has zero exterior Dirichlet trace. Green's imaginary flux identity, outgoing asymptotics and Rellich make v zero outside a ball, and unique continuation on connected G makes it zero throughout G. The jump relations give
v^-=-phi, partial_nu v^-=-i eta phi.
Sum Green's first identity over the components of D:
i eta integral_Gamma |phi|^2
= integral_D (|grad v^-|^2-k^2|v^-|^2).
The right side is real, so phi=0. Compactness of Gamma as a smooth manifold ensures finitely many components: a finite cover by connected coordinate neighborhoods meets every component. The argument is valid componentwise without assuming any one component.

Thus B is invertible, with a bounded inverse on C(Gamma). For smooth boundary data its solution density is smooth, again by the smoothing identity. Define
phi_y=B^(-1)[-Phi_k(.,y)|Gamma],
H_D(x,y)=(D_k-i eta S_k)phi_y(x).
These formulas solve the boundary condition exactly and make H_D outgoing and homogeneous in x on G.

Choose a slightly larger closed exterior neighborhood N' containing N, still separated from Gamma. The map y↦-Phi_k(.,y)|Gamma is C-infinity from N' to C(Gamma), with bounded derivatives of each fixed order. Applying the fixed bounded inverse shows the same for y↦phi_y. The observation kernels for the combined potential and all their x derivatives are uniformly smooth on N'×Gamma. Differentiating under the integral therefore proves joint smoothness of H_D on N×N, with finite bounds for every prescribed finite derivative order.

The far field is given directly by the combined-potential kernel:
H_D^infinity(theta,y)
=(1/(4pi)) integral_Gamma [-ik theta·nu(z)-i eta]e^(-ik theta·z)phi_y(z)dS_z.
Adding e^(-ik theta·y)/(4pi) gives G_D^infinity. The same derivative bounds prove the stated joint smoothness.

If G_D^infinity(.,y)=0, Rellich makes G_D(.,y) zero outside a ball. The domain G\{y} is connected: any polygonal path in connected open G can be detoured around a sufficiently small ball about y contained in G. Unique continuation gives zero throughout G\{y}. This contradicts
G_D(x,y)=1/(4pi|x-y|)+O(1)
near y, since H_D is smooth there. Therefore its far field is nonzero.

# Lemma 3. Exact unit-sphere operators for a small ball

## statement

For small real t define the outgoing unit-sphere potential
mathcal S_t mu(y)=integral_(S^2) e^(it|y-omega|)mu(omega)/(4pi|y-omega|)dS_omega,
|y|>1,
and let S_t be its boundary trace. Let M mu=(1/(4pi))integral mu be the constant average. For any fixed nonnegative integer s,
S_t=S_0+itM+O_(H^s→H^(s+1))(t^2).
On every degree-l spherical harmonic Y,
S_0Y=Y/(2l+1),
mathcal S_0Y(r omega)=r^(-l-1)Y(omega)/(2l+1).
Thus S_0:H^s→H^(s+1) is an isomorphism.

## proof

For r>1 the generating expansion of the Newton kernel and the spherical-harmonic addition formula give the displayed multipliers. Their decay 1/(2l+1), with the spectral Sobolev norms on S^2, proves the isomorphism.

For q=|omega-eta|, Taylor's formula gives
e^(itq)/(4pi q)=1/(4pi q)+it/(4pi)+t^2 q F(tq),
where F is entire with bounded derivatives on the fixed compact interval under consideration. The remainder and its first weak tangential derivative are bounded by Ct^2: |grad_omega q|<=1 almost everywhere. Integration on the compact sphere bounds the remainder from L^2 to H^1.

Its kernel is zonal and so commutes with every rotation. Differentiating along rotation vector fields and commuting these derivatives onto the input upgrades the bound to H^s→H^(s+1). Products of rotation fields give equivalent integer Sobolev norms. Density extends the calculation from smooth functions. No truncated Helmholtz solution or unproved large-order asymptotic is used.

# Lemma 4. Exact small-ball solution and scaled current transfer

## statement

Fix x0 in G, a closed neighborhood N of x0 contained in G, and put
U0=U(x0), g=grad U(x0), J0=Im(conj(U0)g),
beta=ik+4pi H_D(x0,x0).

For sufficiently small epsilon>0, D_epsilon=D union B_epsilon(x0) is admissible and its exact physical total field has, on every fixed compact K contained in {y:|y|>1},
U_epsilon(x0+epsilon y)
=U0 A(y)+epsilon[(g·y)C(y)-beta U0 A(y)]
+O_(C^1(K))(epsilon^2),
where A(y)=1-|y|^-1 and C(y)=1-|y|^-3.

For y=r omega, this implies
J_(U_epsilon)(x0+epsilon r omega)
=T(r)P_omega J0+N(r)(J0·omega)omega+O(epsilon),
where
T(r)=(r-1)^2(r^2+r+1)/r^4,
N(r)=(r-1)^3(r+1)/r^4.
The error is uniform on each such fixed compact K. All constants are allowed to depend on D,k,x0,N,K.

## proof

A closed ball sufficiently small about x0 lies strictly inside G. Removing it leaves G connected: take paths in G and, whenever they enter the ball, replace that part by a path on a slightly larger concentric sphere still contained in G. Such a sphere is connected in three dimensions. The new obstacle is bounded, open and smooth, with separated boundary components.

Seek the exact field in the form
U_epsilon(x)=U(x)-epsilon integral_(S^2)
G_D(x,x0+epsilon eta)mu_epsilon(eta)dS_eta.
It already has zero trace on the original Gamma, solves Helmholtz outside both obstacles, and differs from p_d by an outgoing field. On the new sphere its exact zero-trace equation is
T_epsilon mu_epsilon=f_epsilon,
T_epsilon=S_(k epsilon)+epsilon R_epsilon,
R_epsilon mu(omega)=integral_(S^2)
H_D(x0+epsilon omega,x0+epsilon eta)mu(eta)dS_eta,
f_epsilon(omega)=U(x0+epsilon omega).

For a fixed integer s>=6, Lemmas 2--3 and Taylor expansion give
T_epsilon=S_0+epsilon beta M+O_(H^s→H^(s+1))(epsilon^2),
f_epsilon=U0+epsilon g·omega+O_(H^(s+1))(epsilon^2).
Indeed the smooth regular-part kernel contributes
4pi epsilon H_D(x0,x0)M
at first order; the next term is O(epsilon^2) in every fixed finite kernel derivative norm. A norm-convergent Neumann series for
I+S_0^(-1)(T_epsilon-S_0)
therefore gives an exact inverse for all sufficiently small epsilon, and
mu_epsilon=U0+epsilon(3g·omega-beta U0)
+O_(H^s)(epsilon^2).
This uses S_0(1)=1 and S_0(g·omega)=(g·omega)/3. Substitution and the uniformly bounded inverse justify the remainder. The representation with this exact density is the unique physical solution by exterior Dirichlet uniqueness. The density expansion is used only to estimate that exact solution.

For x=x0+epsilon y with y in K, the free part of the layer is mathcal S_(k epsilon)mu_epsilon(y). On K, all free kernels and their first y derivatives are uniformly smooth. Lemma 3 gives its zero-frequency constant and linear terms:
U0/r+epsilon(g·y)/r^3-epsilon beta U0/r+ik epsilon U0
+O_(C^1(K))(epsilon^2).
The regular Green part contributes
4pi epsilon H_D(x0,x0)U0+O_(C^1(K))(epsilon^2).
Subtracting both from U(x0+epsilon y)=U0+epsilon g·y+O_(C^1(K))(epsilon^2) proves the displayed scaled field expansion.

The physical gradient is epsilon^-1 grad_y. On multiplying the field and conjugate gradient expansions, the leading epsilon^-1 term is real and contributes no current. The terms containing beta combine as -(beta+conj(beta))|U0|^2 A grad A, also real. The remaining current is
A grad_y[(J0·y)C]-(J0·y)C grad_y A+O(epsilon).
The differentiated O(epsilon^2) field remainder becomes O(epsilon) in this current, including its product with the leading scaled gradient.

Since
grad A=y/r^3, grad C=3y/r^5,
the tangential eigenvalue of this real linear map on J0 is
AC=T(r).
Its radial eigenvalue is
AC-r^2(r^-3-3r^-5+2r^-6)=N(r).
This yields the stated formula. In particular N(r)/T(r)=(r^2-1)/(r^2+r+1) tends to zero as r decreases to 1. No boundary Taylor expansion with epsilon-dependent curvature is required.

# Lemma 5. Exact leading far-field change

## statement

For the fixed x0 of Lemma 4 and every nonnegative integer m,
f_(D_epsilon)-f_D
=-4pi epsilon U0 G_D^infinity(.,x0)+O_(C^m(S^2))(epsilon^2).
If J0 has a nonzero transverse component, there are c,C>0 such that
c epsilon <= ||f_(D_epsilon)-f_D||_(L^2(S^2)) <= C epsilon
for all sufficiently small epsilon.

## proof

Take the far field of the exact representation in Lemma 4:
f_(D_epsilon)(theta)-f_D(theta)
=-epsilon integral_(S^2)
G_D^infinity(theta,x0+epsilon eta)mu_epsilon(eta)dS_eta.
Lemma 2 gives uniform C^m angular bounds and smooth source dependence. Taylor expansion and mu_epsilon=U0+O_(H^s)(epsilon) give the first formula, with sphere area 4pi.

Nonzero transverse J0 implies U0!=0. Lemma 2 says the smooth function G_D^infinity(.,x0) is nonzero. The leading coefficient therefore has strictly positive L^2 norm. The triangle and reverse-triangle inequalities give the asserted two-sided estimate after reducing epsilon. In particular the construction never has exactly equal original far fields.

## Countertests, comparison and first remaining original-problem implication

The root-supplied statements establish that the earlier time-reversal closure and finite-source exclusions are covered by retained N2/N3/M1/M31. They are not new results in this packet, and their complete proofs are not used here. General physical backflow already existed in a retained construction; the theorem below concerns every nonempty physical background and arbitrarily small additions, with controlled exact data change.

The nonempty hypothesis in Lemma 1 cannot be dropped: the empty obstacle has J=kd. The outgoing physical hypothesis cannot be replaced by an arbitrary local Helmholtz field: a real standing field has zero current. Neither example satisfies the corrected antecedent.

A transverse point x0 is fixed before the small-radius constants are chosen. No uniform estimate as x0 approaches Gamma is claimed. The final approximation result below uses a diagonal choice of epsilon after each center, explicitly accommodating deterioration of those constants. The negative-current bound is independent of epsilon for a fixed center, but may tend to zero along the sequence of centers.

These results do not provide an original equal-data pair. The separate helper packet tests a closer possibility and excludes exact invisibility of adding any disjoint ball, including resonant radii and nodal centers. Its attempted extension to arbitrary added smooth components fails at a specific implication, countertested there by an entire eigenfunction with a nonspherical analytic zero boundary and nondecaying behavior.

The one first open implication of the selected original-pair subroute is:

For an admissible D and a nonempty bounded smooth E with closure(E) contained in G_D and D union E admissible, does U_D|boundary(E)=0 lead to a contradiction?

This is exactly the issue of invisibility of adding an arbitrary disjoint component: if the zero trace held, the same original U_D would be the unique physical total field for D union E and their far fields would coincide; conversely equal fields outside the union and continuation give that trace. The disjoint-component problem is only a subcase of the original alternatives. No reduction of all unequal obstacle pairs to this case is claimed.

# Theorem. Universal shrinking-ball backflow with small, strictly unequal physical data

## statement

Fix the original k>0 and d in S^2, with coefficient-one incident p_d. Let D be any nonempty original admissible obstacle.

1. Every nonempty open subset O of G_D contains a point x0 with nonzero transverse physical current.
2. Such an x0 can be chosen with a closed neighborhood inside O. There exist r*>1, omega* in S^2, c*>0 and epsilon*>0 such that for every 0<epsilon<epsilon*, the obstacle D_epsilon=D union B_epsilon(x0) is admissible and
   J_(U_epsilon)(x0+epsilon r*omega*)·d <= -c*.
   The strict inequality persists on a nonempty exterior open set. Simultaneously, for every fixed m,
   f_(D_epsilon)-f_D=-4pi epsilon U_D(x0)G_D^infinity(.,x0)+O_(C^m)(epsilon^2),
   and the far-field difference is nonzero.
3. There exists a sequence D_n, each obtained by adding one disjoint ball to D, such that closure(D_n) tends to closure(D) in Hausdorff distance and f_(D_n) tends to f_D in C^m(S^2) for every fixed m. Every D_n has physical backward longitudinal current on an exterior open set and f_(D_n)!=f_D.

The constants in item 2 are local to the fixed background and center. The theorem asserts no globally uniform constants and no convergence in a boundary topology that fixes the number of components. It establishes neither original A nor B.

## proof

Item 1 is Lemma 1. Since the transverse-current set is open, choose x0 inside O and a sufficiently small closed neighborhood contained in O.

Write J0=J_U(x0), L=J0·d, J_T=P_d J0, b=|J_T|>0 and e_T=J_T/b. Choose
t=min{1/2, b/[2(|L|+b)]}>0,
omega*=(d+t e_T)/sqrt(1+t^2).
Then
d·P_(omega*)J0=(t^2 L-tb)/(1+t^2)<0.
Let m0 be its negative.

The current limit in Lemma 4 at r omega* has longitudinal component
-T(r)m0+N(r)(J0·omega*)(d·omega*).
Since N(r)/T(r) tends to zero as r decreases to 1, choose and fix r*>1 such that the absolute value of the second term is at most T(r*)m0/2. This gives a fixed strictly negative limiting value at r*omega*. Fix a compact exterior scaled neighborhood K of that point. Lemma 4's O(epsilon) current remainder is uniformly smaller than T(r*)m0/4 for all sufficiently small epsilon. Thus the bound holds with c*=T(r*)m0/4. Reduce epsilon* further to keep the ball and the chosen evaluation neighborhood inside the fixed exterior neighborhood, disjoint from D. Lemma 4 proves all geometric admissibility and physical boundary conditions. Continuity of the exact current gives the stated open set. Lemma 5 proves the exact far-field statement and its nonvanishing, completing item 2.

For item 3 fix any boundary point b0 of D. For each n choose a transverse-current point x_n in G_D∩B_(1/n)(b0), possible by Lemma 1 and the local exterior side. Apply item 2 at this fixed x_n. Only afterwards choose a radius epsilon_n small enough that its backflow conclusion holds and
epsilon_n < min{dist(x_n,closure(D))/4, 1/n},
||f_(D union B_epsilon_n(x_n))-f_D||_(C^n(S^2))<1/n.
The estimate in Lemma 5 guarantees the latter choice for each fixed n; no uniformity in x_n is required. Choose standard increasing derivative norms, so control of C^n controls each fixed lower-order norm. The far-field difference remains nonzero after making the radius smaller.

Since D is a subset of D_n, and every satellite point is within |x_n-b0|+epsilon_n<2/n of closure(D), the Hausdorff distance is at most 2/n. The diagonal far-field inequalities give convergence in every C^m. Every D_n retains the exact original p_d and outgoingness because the added layer is outgoing and its boundary equation is solved exactly. Each has a smooth separated extra component and connected exterior. The proof is complete.

## Reproduction and verification status

All estimates above are analytic operator estimates for exact solutions. There is no finite-mode matching, floating certificate, or formalization claim. Reproduce the argument by checking the summed interior Green identity in Lemma 2, the rotation-commuted kernel remainder in Lemma 3, the exact boundary equation and scaled physical-gradient factor in Lemma 4, and the nonzero Green far field in Lemma 5.

No native verifier was invoked by this continuation; the current input reserves root-owned fresh submissions and prohibits duplicating the three running ones. This complete normalized candidate may be reviewed independently by that stage. Its original-goal coverage is explicitly scoped.


# Fresh complete verification boundary

Verify the complete normalized theorem and all five carrying lemmas in the full supplied proof. Independently check open dense transverse current under exactly the original coefficient-one fixed k,d physical assumptions; general background combined-layer invertibility with arbitrary disconnected boundary and interior resonances; joint Green regular part smoothness and nonzero full Green far field; exact small-ball inverse and operator Taylor remainder H^s to H^(s+1); physical gradient factor epsilon^-1, beta cancellation, radial/tangential current eigenvalues and uniform C1 scaled errors; negative lower bound at one fixed scaled point for every sufficiently small radius; exact far-field first term and two-sided nonzero norm; diagonal Hausdorff/C^m convergence with center-dependent constants. Check the actual public primary layer theorem and any required regularity rather than presuming a pending verdict. General physical backflow was already known; this claimed additional scope is every nonempty original background and arbitrarily small disjoint additions with explicitly unequal data. It does not give an equal-data pair, topology-preserving boundary convergence, a bounded nodal cell, a global uniform constant, or original uniqueness. The separate all-radii ball diagnostic is disclosed research context, not a carrying premise of this normalized theorem and has no new verdict in this request.


Use AGENTS.md to verify the above proof for the statement.