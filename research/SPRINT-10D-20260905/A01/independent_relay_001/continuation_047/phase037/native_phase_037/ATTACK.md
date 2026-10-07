# Downstream endpoint repair tests

Status: AUTHOR_ONLY, outside actual req1 S/P(A)-(E). These derivations are not covered by that verdict and are not accepted original-goal results. They preserve the same coefficient-one plane and actual outgoing problem. No separate theorem count is claimed.

## 1. The actual question after zero infimum

The candidate constructs actual admissible D_epsilon^A,D_epsilon^O in one fixed ball whose complete data converge, with a fixed positive volume difference. Its nonresonant cavity field tends to zero, and the aperture closes. A repair must produce an actual second whole zero wall at a positive admissible geometry or control a limit without these losses. Neither field normalization nor compact support supplies that.

We test two concrete repairs on the actual construction: retaining a positive aperture, and allowing cavity resonance to evade the amplitude collapse. The concentric nonattainment argument is an antecedent reproduced in P section7, not a new exclusion here.

## 2. Retaining a positive aperture in the fixed design

Fix 0<eta_0<eta_1<(L-R)/4. On the compact set of positive level surfaces F(x)=epsilon^2 for epsilon in[eta_0,eta_1], the full gradient of F is nonzero by the explicit axis-inclusive calculation in P section2. All surfaces remain a positive distance from both r=R and r=L and from X.

For any parameter epsilon_* in this interval, the smooth vector field
  V_epsilon(x)=2 epsilon grad F(x)/|grad F(x)|^2
near the corresponding compact level, extended with a smooth cutoff and zero near X and S_T, generates a local diffeomorphism taking F=epsilon_*^2 to F=epsilon^2. Indeed along its flow dF/depsilon=2epsilon. The regular gradient and compactness provide a fixed local time neighborhood. The flow is the identity near the fixed inner obstacle and outer truncation sphere. Its Jacobian is nonsingular for close parameters and all needed finite derivatives depend continuously on epsilon.

Pull back the ACTUAL volume variational form and solution by this flow to the fixed zero-trace space at epsilon_*. The volume Jacobian and inverse metric converge in L-infinity, so these forms converge in bounded-operator norm on H1 and its dual. The outer outgoing DtN and plane load are unchanged because the flow is the identity near S_T. The operator at epsilon_* is invertible by connected-exterior uniqueness. An operator-norm Neumann series then proves local H1 continuity of the full physical solution in epsilon. On a fixed collar of boundary(O), also disjoint from the flow support, interior estimates give continuity of its complete trace. Thus J_epsilon is continuous at every positive parameter, with no statement uniform as epsilon->0.

For A=B_a,O=B_b, P section7 proves J_epsilon>0 for every positive epsilon. Compactness of[eta_0,eta_1] therefore gives min J_epsilon>0 there. This is an actual test of the fixed physical family: its vanishing residual sequence cannot retain a positive aperture within such a compact parameter interval. It is not a general theorem about all positive-width or nonround geometries. No value of the minimum, global geometry bound, or new pair is produced.

The first unsupported transfer would be replacing this one explicit family by an arbitrary admissible minimizing family with uniform charts. Such chart control has not been established.

## 3. Resonant cavity: the actual operator test

Now deliberately drop ONLY the nonresonance choice of P section1, keeping the actual analytic C_epsilon, fixed k,d,p and connected positive-epsilon exteriors. Suppose k^2 is a Dirichlet eigenvalue of Omega_X=B_R minus closure(X). Let phi be a nonzero corresponding eigenfunction, extended by zero to H=H1(B_T). It belongs to V_0^X and every V_epsilon^X. The actual form a and all these spaces are exactly those of P sections3--4.

This setup is nonempty as an actual domain test: X empty, R=pi/k, and phi=j_0(k|x|), zero extended from B_R, give a smooth Dirichlet cavity eigenfunction; choose any O compactly inside B_R and any L>R. This example asserts no second zero wall for the physical field.

Let
 delta_epsilon=sup{|a(phi,w)|: w in V_epsilon^X, ||w||_H<=1}.
Then delta_epsilon->0. If not, take epsilon_n->0 and unit w_n with |a(phi,w_n)| bounded below. A weak subsequence in H converges to w_0 in V_0^X by the ACTUAL volume-space membership proof. Since phi is a cavity eigenfunction, a(phi,w_0)=0 on the limiting direct sum. Boundedness of the form gives a(phi,w_n)->a(phi,w_0)=0, a contradiction. This argument keeps the surface distribution of phi; it does not claim that phi solves Helmholtz across S_R.

At every positive epsilon the restricted operator A_epsilon:V_epsilon^X->(V_epsilon^X)^* is invertible by the actual physical uniqueness proof. Since phi is fixed nonzero,
 ||A_epsilon^{-1}|| >= ||phi||_H / delta_epsilon -> infinity.
Here delta_epsilon>0 at positive epsilon by that invertibility. Thus the earlier uniform-inverse argument really fails at a resonant limiting cavity, for these actual spaces, not merely for a freely prescribed replacement operator.

## 4. The fixed plane cannot be replaced by the norm-maximizing load

The preceding inverse statement is not a conclusion about the response to the specified plane. The actual forcing is
 f_p(w)=<partial_r p-T_k p,gamma_(S_T)w>.
Because phi has zero outer trace, f_p(phi)=0 exactly. It lies in both left and right kernels of the limiting cavity block (the block is the real Dirichlet Helmholtz form), and the corresponding limiting solvability condition is satisfied.

For the actual finite-epsilon total field u_epsilon, phi is a legitimate test. Thus
 a(u_epsilon,phi)=f_p(phi)=0.
Since phi is supported in the cavity and has zero trace on S_T, Green's identity in the fixed cavity yields the exact trace condition
 integral_(S_R) U_epsilon partial_r conjugate(phi) dS=0.
The inner X-boundary term vanishes because the actual U_epsilon is zero there; it is absent when X is empty. This is full Cauchy-data coupling on the fixed sphere, not an arbitrary imposed incident density. Equivalently a(phi,u_epsilon)=0 by conjugating the real volume form in this expression.

The Dirichlet eigenfunction's zero extension has the retained distribution
 (Delta+k^2)phi_ext = -partial_r phi delta_(S_R)
                         + partial_(nu_X)phi delta_(boundary X),
with the X term omitted for empty X. This sign follows by integrating over Omega_X: the domain normal is +e_r at S_R and -nu_X at boundary X, and the zero-trace extension source is minus the domain outward derivative. No term can be deleted from the full space merely because the restricted form annihilates V_0.

Consequently the attempted line
  'inverse norm diverges, hence the ACTUAL plane excites a nonzero limiting cavity amplitude'
is unsupported. The plane annihilates the limiting eigenmode; the small but actual aperture coupling and detuning determine its amplitude. Neither divergence, boundedness, a nonzero limit, nor absence of that amplitude follows from the inverse norm test alone. This is a failed inference in the proposed repair, not a constructed nonradiating original-plane solution or a proof that resonant tuning cannot work.

The concrete further calculation would have to estimate the plane-to-cavity coupling and spectral displacement for the ACTUAL tapered aperture, retaining the displayed Cauchy constraint and all normal sources. No such uniform estimate is proved here. Even a controlled nonzero cavity amplitude would leave the full second-boundary equation at a positive aperture; it would not itself be an exact pair.

## 5. Relation to the original objective

The new candidate really reaches zero infimum by original physical fields, and bounded spatial support is no longer an unproved step for that optimization. It also proves the actual loss causing the current endpoint to fail. The positive-aperture and resonance tests do not provide a new attained zero or exclude all repairs.

Exactly one first open original physical arrow for this route:
Construct a positive-aperture admissible configuration whose actual fixed-plane field has a second complete zero boundary and a nonzero shell field; the constructed zero-infimum sequence instead closes the exterior passage.

No original same-data pair, general uniqueness theorem, final nonauthor audit or formalization is supplied. Other physical mechanisms remain possible.
