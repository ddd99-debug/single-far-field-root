# R016 MAIN002 — source winding, a conditional real crossing, and the unpaid reach

Date: 2026-10-21 UTC. Original main 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf; original problem cb2d/CB2D-R001-20261016. RH_MODE=RETHLAS_ONLY; TERMINAL_DUAL_TRACK. Requested Astra/ultra; backend weights UNKNOWN. Original hard end 07:27:25Z remains fixed.

**Verdict: CHECKPOINT. All new arguments here are AUTHOR_RESEARCH.** This is a second-stage mathematical packet, not a round closure. No original pair, general uniqueness theorem, near-root, or independently accepted new result is claimed.

## 1. Exact input and object boundary

The complete frozen proofs personally read are P001 (SHA256 70cb9be1ea1a289cf8a9d365567f185c289c27d853f30132e608ad65c9be3289), C001 (d1ec2e52d5e1f082627036cd6bca609413b63101893660d5809f7513bc2c626f), and R001 (6637e4507fa5d0fa217d5f465bf111b71910159d7ebd7a4d71243781bd96ea3d). MAIN001 is reused by its exact hash a651b3ffbfc7e4250be9a8730107f63a8afa397a0f7b930ebcdc4591f1b4c49f. All 65 supplied manifest entries for P/C/R match their current bytes. That check is not proof acceptance.

Normalize y=k O^T x, Oe1=d, so the equation is Delta+1 and p=e^{iy1}. Physical lengths divide by the ORIGINAL k; physical normal sources acquire the factor k. No incident amplitude is changed. Sections 4–7 are written with general k to expose the PDE terms. Let D compactly lie inside Omega, with both original smooth Jordan walls, A=Omega\overline D, Gamma=partial D, Sigma=partial Omega. Normals nu_D and nu_Omega point out of the materials; the annular normal on Gamma is -nu_D. The actual outer field is U_Omega=p+s_Omega and q=partial_nuOmega U_Omega. Its density is never a control.

For this construction chart only, the COMPLETE real Dirichlet kernel K(A,k) has dimension two and is isolated from its full complement. Write a real L2(A)-orthonormal basis phi_1,phi_2, outer conormal vector Psi=(partial_nuOmega phi_1,partial_nuOmega phi_2), inner conormals j_i=partial_nuD phi_i. General N2 is not assumed to have rank two. The zero criterion is the complete source condition

    q = c_1 Psi_1 + c_2 Psi_2 on the WHOLE Sigma.                 (1.1)

With exact spectral locking, (1.1) and full Cauchy gluing give the original second-zero-wall certificate. It is not implied by locking. The actual coefficient vector is determined by the full Gram projection; changing it at fixed geometry does not change either scattering field.

## 2. What the three first drafts actually add

### 2.1 P: a half-plane obstruction, not general phase positivity

For a complete Dirichlet comparison cell and a nonzero Helmholtz field w, put e^{-i alpha} bar(p)w=a+ib. Then

    Delta a=2k partial_d b,   Delta b=-2k partial_d a,   a=b=0 on the wall. (2.1)

P's lemma assumes the stated bounded-gradient/piecewise-smooth boundary regularity. If a>=0, its outward derivative is nonpositive. Integrating its equation, including vanishing corner-cut contributions, gives zero total normal flux; hence partial_n a=0 on the regular sides. Zero extension then has no boundary measure in Delta a_0=2k partial_d b_0. Testing with (e dot x)^2 times a cutoff equal to one on the bounded cell, e perpendicular d, gives 2 integral a=0. Thus a=0, b is harmonic with zero trace, and w=0, a contradiction. Every real rotated part therefore changes sign. This is an actual limited lemma; it does not say the original exterior scattered field is small enough to contradict it. Applying it to a general X2 cell still needs the exact complete-cell entry and regularity.

P's disk amplitude calculation is not new relative to the supplied R002_PLANE_GAUGE_COUNTEREXAMPLE: that original-plane disk already disproved Re(U/p)>=0. The old body was delivered after P's first draft, and P's historical visibility is not rewritten. P's reciprocal/unitary infinite-rank operator diagnostic is not an obstacle realization or an additional measured column. It cannot establish an original counterpair.

### 2.2 R: the angle budget is independent of pointwise winding

At the exact circular prototype the full normal projection P_0 has P_0 Re q=0. For a real normal-space projection P and eta=||P-P_0||<1,

    ||(I-P)Re q|| >= sqrt(1-eta^2)||Re q||.                     (2.2)

With the unitary moving-wall pullback and delta_R=||Re q_tilde-Re q_0||, the right side becomes sqrt(1-eta^2)||Re q_0||-delta_R. This follows by orthogonal projection and the triangle inequality, retaining the complete source. It is R-authored mathematics, not an independently accepted addition. A pointwise common conormal zero need not make eta=1: a smooth finite-dimensional subspace projection can vary continuously through a pointwise zero event. Escaping C's degree obstruction therefore does not pay R's matching budget.

### 2.3 C: the local descent is contained in a root-free component

Suppose q and Psi never vanish, deg q=0 and deg(Psi_1+i Psi_2) is nonzero. A complex coefficient vector c defines a real 2x2 matrix L_c. If det L_c is nonzero, deg(L_c Psi)=sign(det L_c)deg Psi. If L_c is singular, its kernel direction is met because nonzero degree makes the direction of Psi surjective; L_c Psi has a zero. Consequently

    inf_c ||q-c dot Psi||_infinity >= min_Sigma |q|.             (2.3)

Indeed a strict smaller error would homotope q to L_c Psi without a zero, contradicting either case. At the prototype Psi has degree one. The circular q is reflection-even, so its degree is zero if it is nonzero. C's all-circle nonvanishing certificate, with claimed minimum >0.0008014, is AUTHOR_RESEARCH pending the actual R002 report. I reconstructed (2.3); I did not replay C's interval code or transfer its numerical claim into independent acceptance.

Thus symmetry breaking and a smaller residual, even with a smaller physical far field, do not leave this protected component. The possible exits are actual q zero, actual common Psi zero, or a change of the COMPLETE spectral cluster. They are alternatives, not proved reachable events.

## 3. Source decrease and actual output: exact agreement and remaining arithmetic

For the circular a=j_(1,1), b=j_(1,2), put H_m=H_m^(1). In the original Fourier normalization,

    q_{r,n}=-2i i^{|n|}/(pi r H_|n|(r)),
    R_n=4i[J_|n|(a)/H_|n|(a)-J_|n|(b)/H_|n|(b)].               (3.1)

For an inner real cosine velocity h=cos(ell theta), with the outer first velocity zero,

    dot R_n=4i i^{-|n|}[q_{a,n-ell}+q_{a,n+ell}]/[2H_|n|(a)],
    d||R||^2/dt=4pi Re sum_(n in Z) conjugate(R_n) dot R_n.     (3.2)

For an outer velocity use its actual q_b, H(b), and the opposite difference sign. Formula (3.2) is obtained by the outgoing solution with Dirichlet data -h q_a, not by assigning a free density. It contains both phases and every mode. A sine velocity contributes zero at first order at this reflection-symmetric seed, by parity of the complete summand. MAIN001 already proved the exact source residual decrease for inner cos3. It did not prove a physical far-field sign.

The supplied numerical record evaluates (3.2) as about -136.157016 for inner cos3 and -197.779984 for outer cos3. These are derivatives of the **squared norm**. The number 24.178985 is the norm itself. C's outer -cos3 source decrease is consistent with its *positive* physical norm derivative. Appendix A and the exact rational script pay the |n|>32 tail for ell=3; the finite-mode floating-point/root rounding in the coordinator script is not enclosed here. I therefore retain those signs as discovery evidence, not a newly certified complete sign. No changed geometry was evaluated in this stage.

The coordinator's complete source gradient retains the annular solution w with trace e and full orthogonality to K. Its inner term is -2 Re(j partial_nuD conjugate(w)); its outer terms include the actual incoming adjoint DtN contribution, the annular conormal contribution and -kappa|e|^2. The incoming adjoint here is a mathematical test, not an extra physical illumination. Neither that formula nor spectral stationarity removes (2.3).

## 4. Can a double second eigenvalue forbid the common conormal event?

While the complete isolated cluster remains lambda_2=lambda_3=k^2 with one lower eigenvalue, every real kernel function has at most two nodal domains. Here is the relevant variational argument rather than an incorrect use of the upper label 3. If u has at least three domains, choose a nonzero combination of restrictions to two domains orthogonal to the positive first eigenfunction. Its Rayleigh quotient is lambda_2. Equality in the variational characterization on the orthogonal complement of the first eigenfunction makes this combination a lambda_2 eigenfunction. It vanishes on the third open domain, contradicting interior unique continuation.

This does NOT by itself forbid a boundary zero shared by both conormals. Let s be positively oriented outer arclength and r>=0 inward distance. Write

    a(s)=partial_r (phi_1,phi_2)(s,0)=-Psi(s),
    a(0)=0,   A=a'(0) !=0,   D=det(A,a''(0)) !=0.              (4.1)

The exceptional real combination u_*=(-A_2,A_1) dot phi has a double zero in its normal derivative, hence leading boundary order three and two interior nodal rays. In an annulus those rays may connect the outer point P to two different inner-wall points Q_1,Q_2. Including both boundary cycles, the resulting embedded graph has V=3, E=5, one component, and two annular fluid faces (Euler gives E-V+1-1=2). It does not force three nodal domains. This is a topological diagnostic, not the existence of such an eigenfunction or material pair.

The local Helmholtz pair J_2(k rho)sin(2theta), J_3(k rho)sin(3theta) on the upper half-plane makes the same warning explicit: both vanish on its flat boundary, both conormals vanish at the origin, and D=k^5/32 is nonzero. It is only a local PDE example, without a closed second wall, global lambda_2 condition or original plane source. It does not refute a stronger global nodal theorem. The proposed inference 'Courant alone rules out (4.1)' remains unsupported.

## 5. New conditional crossing proposition: complete real spectral compensation

### Statement and hypotheses

Assume a PARTICULAR smooth legal nested geometry, not yet constructed from the initial annulus, has an isolated complete real rank-two Dirichlet kernel at k^2 and satisfies (4.1) at P. Then there is a C-infinity real outer-wall velocity, supported in arbitrarily small neighborhoods of P but zero in a neighborhood of P itself, whose full Hadamard matrix is zero and for which

    E_epsilon := det(A, dot a(0)) !=0.                          (5.1)

It is the tangent to an exact locally spectrum-locked smooth shape curve. The inner original material is fixed. If the actual outer source q is nowhere zero, this curve can locally be restricted to keep q nowhere zero and keep the original positive wall separation and regularity. This is conditional local transversality, not reachability of its hypotheses, not a matched pair and not a uniform continuation estimate.

### Complete matrix and actual solution derivative

For real outward material velocities h on Gamma and g on Sigma, the complete spectral derivative is the symmetric matrix

    H_ij=integral_Gamma h j_i j_j - integral_Sigma g Psi_i Psi_j. (5.2)

The Euler derivatives satisfy L dot phi_i=0 and the complete boundary conditions dot phi_i=-h j_i on Gamma, dot phi_i=-g Psi_i on Sigma. Fredholm compatibility is exactly all entries of H=0. Take the solution orthogonal to the whole K; this fixes its gauge. No complementary modes are discarded.

The generic condition D!=0 itself pays rank of (5.2): for three distinct sufficiently small positive s values the vectors a(s) have three distinct projective directions, since a(s)/s=A+s a''(0)/2+O(s^2). Their rank-one matrices span Sym_2. Three fixed smooth outer bumps supported away from P approximate those matrices and still span Sym_2. Fix these compensating controls, independent of epsilon. The full Schur reduction uses the inverse on K-perpendicular and the three real controls. Its derivative is onto, so the ordinary finite-dimensional implicit function theorem gives an EXACT local zero of the full reduced matrix. This is not a truncated spectral equation.

Choose chi>=0, nonzero, smooth with support in (1,2), and initially g_epsilon(s)=chi(s/epsilon), h=0. Since Psi(s)=O(s), its matrix (5.2) is O(epsilon^3). Compensate it by the three fixed controls with coefficients O(epsilon^3). The resulting velocity V_epsilon has H=0. These fixed controls lie outside a sufficiently small fixed cap about P.

For u_*=(-A_2,A_1) dot phi,

    partial_r u_*(s,0)=D s^2/2+O(s^3),
    dot u_*|Sigma = -g_epsilon partial_nuOmega u_*
                  = D s^2 chi(s/epsilon)/2+O(s^3 chi(s/epsilon)), (5.3)

plus the O(epsilon^3) compensating boundary data away from P. The boundary trace has H^{1/2} norm O(epsilon^2): under s=epsilon sigma, the homogeneous H^{1/2} norm of epsilon^2 F(s/epsilon) is O(epsilon^2). Compatibility and the bounded full complementary inverse give ||dot u_*||H1(A)<=C epsilon^2. Constants are for this fixed geometry and its full spectral gap, not universal.

### Paying the sign of the local effect, including the global remainder

Take a fixed small smooth boundary cap O_rho at P whose first Dirichlet eigenvalue exceeds k^2. This is paid by scaling a bounded Lipschitz cap and the elementary Poincare inequality as rho tends to zero. Put on its real boundary arc the local trace (5.3), and zero on its artificial boundary, obtaining w_epsilon. For D>0 the trace is nonnegative for small epsilon and the local maximum principle applies because lambda_1(O_rho)>k^2. For D<0 use -w_epsilon.

The difference dot u_*-w_epsilon has zero real-wall trace in the cap. Its artificial-boundary data and smooth norms away from the shrinking source support are O(epsilon^2), by the global H1 estimate and boundary/interior elliptic regularity on fixed source-free neighborhoods. Thus its inward derivative at P is O(epsilon^2). This is the retained global/compensating remainder; it is not erased by calling the local field positive.

For the main term compare w_epsilon with the solution on a cap of size 4epsilon, same real-boundary data, and zero artificial trace. Positivity on the artificial interface gives the comparison. Rescale lengths by epsilon and the field by epsilon^2. The rescaled smooth wall tends to a straight wall; the equation becomes Delta+epsilon^2 k^2; the trace tends to D sigma^2 chi(sigma)/2. Coercivity and local regularity give convergence of the normal derivative at the origin, away from the trace support. The limiting harmonic solution is positive and has strictly positive inward derivative there (a tangent-ball harmonic barrier proves the strict boundary derivative). Consequently, for some c>0 independent of sufficiently small epsilon,

    sign(D) partial_r w_epsilon(P) >= c |D| epsilon.

The deformation and its compensators vanish near P, so there is no normal-rotation or evaluation-displacement term at P. A change of kernel basis adds a matrix times a(0)=0 and cannot change (5.1). Combining the two pieces gives

    sign(D) E_epsilon >= c |D| epsilon - C epsilon^2 >0.       (5.4)

This proves the conditional crossing proposition. It uses real shapes and the full compatible Helmholtz derivative, not formal root multiplicity, a free source, a truncated inverse, or a presumed positive GLOBAL Green operator. The positivity used is confined to a small nonresonant cap; the annular resolvent may be indefinite and was retained in the O(epsilon^2) term.

The hypothesis D!=0 is essential to this calculation. Higher-order common normal zeros, D=0, simultaneous multiple boundary events and cluster changes are not excluded from the original problem; they are simply outside this local proposition. No genericity assumption has been added to general N2. The fixed bump and compensating controls vanish on one common neighborhood of P, so the actual wall and Fermi coordinates there remain fixed along the constructed local curve, not just to first order.

## 6. What the crossing changes: degree and an actual local interior zero

Fix epsilon and the exact locked curve, parameter tau. In inward Fermi coordinates the Laplacian is

    partial_rr - kappa/(1-kappa r) partial_r
    +(1-kappa r)^(-2) partial_ss
    +r kappa_s/(1-kappa r)^3 partial_s.

The Dirichlet condition and Lphi=0 imply the vector expansion

    phi = r a + (kappa/2) r^2 a
          +r^3[(2kappa^2-k^2)a-a_ss]/6+O(r^4).               (6.1)

At (s,tau)=(0,0), a=0. Project phi/r first along A and solve its longitudinal component for s=s(r,tau)=O(|tau|+r^2). Project the remaining component using det(A, .). It is

    E_epsilon tau - D r^2/6 + O(tau^2+|tau|r+r^3).           (6.2)

Since E_epsilon!=0, ordinary IFT in tau, with r as parameter, gives

    tau(r)=D r^2/(6 E_epsilon)+O(r^3),
    det D_(s,r) phi = -D r^3/3+o(r^3) at the resulting zero. (6.3)

Thus the event has a locally paid interior common-zero branch on one side, a simple two-field vortex for r>0. It is not an interior critical zero of each real combination. No global nodal-domain count is silently inferred from this local calculation.

If P is the only common conormal zero at tau=0 and the rest of Sigma stays nonzero, the degree jump is

    deg Psi_(tau>0) - deg Psi_(tau<0) = -sign(E_epsilon),      (6.4)

using increasing outer arclength and increasing tau. Indeed the local map (s,tau)->a has determinant E_epsilon and the positively oriented parameter rectangle has its top edge oppositely oriented to its bottom edge. Multiplication by -I from a to Psi does not change degree. This fixes the sign convention. The degree before the event is not supplied by the local theorem; it need not be the favorable 1-to-0 transition. No other boundary zeros, hidden winding, or other spectral cluster is removed by this statement.

## 7. Original-source cost and the decisive remaining gap

All geometry changes above alter the ACTUAL original outer scattering solution. For the material normal derivative under a normal velocity g,

    dot q = -Lambda_out(g q)-kappa g q.                       (7.1)

For unitary L2 pullback the curvature coefficient is instead -kappa gq/2. Tangential reparametrization, if used, adds its actual transport term. At P the chosen velocity vanishes locally, but the nonlocal Lambda_out term does not vanish.

For the bump of Section 5, ||g_epsilon q||H2(Sigma)<=C epsilon^(-3/2), and the actual outgoing DtN maps H2 to H1, hence into C0 on this one-dimensional smooth wall. Thus ||dot q||C0<=C epsilon^(-3/2). The shape C2 norm is O(epsilon^(-2)). With epsilon fixed, smooth dependence of the uniquely solvable ORIGINAL exterior Dirichlet problem and the exact locking chart gives finite, geometry-dependent constants B_epsilon,D_epsilon with

    ||q_tau-q_0||infinity <= C epsilon^(-3/2)|tau|+B_epsilon tau^2,
    ||Theta_tau-Id||C2 <= C epsilon^(-2)|tau|+D_epsilon tau^2.  (7.2)

Consequently a strictly positive initial min|q| and wall separation/reach survive for a sufficiently small tau. This is an existential local estimate, not a computed global safe step. Every chosen bump is C-infinity; no finite-smoothness completion is substituted for a legal material. No physical response at a new geometry has been numerically enclosed here. The actual field still has its full Hankel/regular contributions and original incoming plane. The small cap is a mathematical PDE test, not a new physical illumination.

At a true original matching, the two real phases of the actual total field are independent: a constant real phase would force a nonzero linear combination of the original plane and its conjugate to be outgoing, contradicting its nondecaying incoming part. Thus in the rank-two chart the coefficient matrix in (1.1) must be invertible. In particular q and Psi have the SAME zero set at a root. Our common-Psi-zero event with q!=0 is itself NOT a root. It only offers a conditional way to leave the protected degree component. Afterwards the entire function (1.1), including every complementary mode, remains unpaid.

**First open arrow for the selected route:** reach from the actual a=j_(1,1), b=j_(1,2) source/geometry a legal exact-locking geometry with an actual generic common conormal zero satisfying (4.1), or a different actual source-zero/cluster event, while paying cumulative full-source and geometry costs. The local theorem begins at such an event; it does not produce it. No supplied computation currently reaches one. A global theorem ruling out all such events would be a different result and is not obtained from Courant or this local example.

If that first arrow is paid, the next terminal debt is still the complete original-source equality (1.1); a changed winding, smaller residual or larger principal angle is not sufficient. This prevents misreporting the present conditional crossing as original feasibility.

The inner D and its actual original response remain fixed in this local test; the outer actual response is recomputed conceptually by its unique forward problem. The shell eigenfunctions are not asserted to equal the actual inner total field before (1.1) holds. Exact locking makes their shell body source zero, but does not remove the conormal defect. In the MAIN001 convention, the physical discrepancy remains -R_D^{surf,infinity} e_red. Its derivative includes both -R_D^{surf,infinity} dot e_red and the differentiated surface-response/transport operator applied to e_red. No estimate in (7.2) drops this latter term or certifies a finite physical improvement. If locking were only approximate, the full volume response to f would also remain; no approximate lock is used in the conditional theorem.

## 8. Dependency, scope, and decision

MAIN001 supplies the reconstructed exact prototype/full Schur/source framework, not independent acceptance. P/C/R supplied first drafts remain at their actual author or scoped-review boundaries. The C numerical nonvanishing/sign certificate and MAIN001 source-derivative/symmetry objects are under a pending R002 check; no result of it is assumed. The present Sections 4–7 are new main-author calculations, not covered by that pending review. The coercive local-cap proof is written above; no uninspected external theorem is imported as a global obstruction. Basic variational, local elliptic, and shape-calculus uses have their domains, compatibility, and gap assumptions stated.

Strongest added relation: the conditional REAL, exactly spectrum-lockable crossing estimate (5.4), its full-source cost (7.2), and the resulting local zero/degree formulas (6.2)–(6.4). It removes the unsupported inference that a generic conormal event can only be discussed through formal jets or must be blocked by Courant alone. It does not show such an event occurs on the original component. The degree obstruction itself is C's author result, not claimed as mine or newly independent acceptance.

Single next decision: **KEEP only a concentrated actual escape-event reachability test for this rank-two construction chart, in confluence with C002; DROP further optimization/certification of local descent inside the protected nonvanishing component.** This is not a request to enlarge the radius search or to certify a new scalar row. P's arbitrary-kernel/general-source attack remains independent. The whole round is not closed.

U unresolved; B not constructed; certified near-root absent; no new complete N2/X2/X0/M branch. No new individual physical pair is excluded by this MAIN002 conditional result. Old R005 same-S/original-mu and all old restricted conclusions retain their scopes. Hidden fields of general X2 are not identified. No whole verifier, Lean, memory success, publication, Goal or stop action is claimed.

## Appendix A. Complete physical-gradient tail, without a false finite-mode certificate

For 3<=x<=8, z=x/2<=4 and integer m>=27, the full convergent Bessel series gives |J_m(x)|<=2*4^m/m!. In Y_m the finite negative-power sum has one sign and contains (m-1)!/(pi z^m). The remaining logarithmic/harmonic-number series is bounded in relative size by

    8(m+10)4^(2m)/(m!(m-1)!) < 1/2.

For example use |log z|<2, H_j<=j, H_(m+j)<=m+j, sum |t_j|<=z^m exp(16/(m+1))/m!, and its first j-moment. The displayed loose bound includes the log term. Its ratio decreases after m=27. Therefore

    |H_m(x)| >= (m-1)!/(2pi 4^m),
    |q_{x,m}| <= (4/3)4^m/(m-1)!.

For ell=3, m>=33, (3.1)–(3.2) imply

    |R_m| <= A_m =32pi 4^(2m)/(m!(m-1)!),
    |dot R_m| <= B_m =(16pi/3)4^m/(m-1)!
                       *[4^(m-3)/(m-4)!+4^(m+3)/(m+2)!].

Both inner and outer bounds use actual sources. The product ratio is at most 256/[m^2(m+1)(m-3)]<1/2. Counting both signs of n gives

    |4pi Re sum_(|n|>32) conjugate(R_n)dot R_n|
        <=16pi A_33 B_33 <10^(-50).                           (A.1)

PHYSICAL_GRADIENT_TAIL_002.js checks the final rational inequalities with pi<=22/7 using BigInt; its actual exec return is saved separately. No input script was run that would overwrite its sibling JSON. Finite-mode interval evaluation and exact root-error propagation are NOT supplied by this tail calculation. Hence (A.1) alone is not a sign certificate or a nonlinear physical step. Reproduction: run the saved Node script; inspect (3.1), (3.2) and the series estimates above for the mathematical derivation.
