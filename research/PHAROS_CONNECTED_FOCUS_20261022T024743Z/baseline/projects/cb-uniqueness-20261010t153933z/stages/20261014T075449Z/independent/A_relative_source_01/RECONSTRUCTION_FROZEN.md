# A08 pre-proof reconstruction — frozen

Actual clock immediately before writing: 2026-10-14 15:36:45 UTC. This document is to be hashed before opening any A08 PROOF, SOURCE_COMPARISON, WHOLE, RESULT, natural report, old A05 comparison, MAIN28/29, or other A08 review. It will not be revised after that exposure. This is statement-exposed reconstruction, not blind discovery. The bounded assignment and A08 STATEMENT.md were read in full; the carried ACCEPTED_SOURCE_INTERFACE.md was read in full. Those statements already announce the proposed conclusions and important mechanisms.

The native fact_get(edce, with_proof) and fact_search each failed once with `Error executing tool`; neither was retried. The permitted fallback is the current stage's baseline/native records and MAIN_FACT_BINDING_19B530.json, plus A07/NATIVE_FACT_GET.json for the accepted successor. Extracted complete records are acquisition, not a claim to have read every coefficient. Actual carrying reads before this freeze: edce full statement and proof §§0–2; 4cd full statement and proof §7; e134 full statement and proof §1, §§4–5; ca96 full statement and its actual two-phase/conormal source companion (some raw certificate output was incidentally returned but is not credited as a full raw audit); a47 full statement and proof §2, §9 through the full-source formula; 19b full carried statement and proof §6 plus the full Appendix B source consumer. The large finite algebra of 19b is an accepted interface, not reconstructed here. The accepted nested a47 theorem is method guidance only: its nested hypotheses are not asserted for W.

## 1. Physical object and compact source

Take exactly the fixed unit incident plane p, original smooth walls, connected own exteriors, and equality of the complete complex far fields. In each own exterior, U_i=p-Q_i, Q_i=Phi_k*(q_i dS_i), and the same actual layer equals p in its own material. Hence the mathematical zero extensions satisfy U_i^0=p-Q_i globally, and

    W=U_1^0-U_2^0=Q_2-Q_1, LW=S=q_1 dS_1-q_2 dS_2.

The zero Dirichlet traces remove derivative-of-delta terms. Own-wall regularity and zero trace make U_i^0 locally Lipschitz; equality only on the unbounded common fluid makes their difference compact. The values are W=0 on E and on D_1∩D_2, W=U_1 on D_2∩G_1, W=-U_2 on D_1∩G_2, and W=U_1-U_2 on every hidden common fluid component. No continuation through material or identification on hidden fluid is needed.

Write r_e=(|W|²+e²)^(1/2). The distributional chain rule, initially away from sheets and then by their continuous traces, must give

    L(r_e-e)=Re(bar W S/r_e)+A_e+k²(e²/r_e-e)dx,
    A_e=(|J|²+e²|grad W|²)/r_e³ >=0.

All functions vanish outside one fixed compact set, including the final correction. A test equal to one there gives a uniform bound on ∫A_e from the bounded wall source and k²∫|W|. The correction tends to zero in L¹. Thus the full distributional limit is Lambda=Lrho-B, with B=1_{rho>0}Re(bar W S/rho), and Lambda is a finite positive measure. No monotonicity of A_e is needed; distributional uniqueness plus the uniform mass bound gives the whole weak limit. Its mass is k²∫rho-∫B. In the open nonzero fluid it is |J|²/rho³ dx.

## 2. Real positive parts and all walls

Use smooth one-sided convex beta_e with beta_e(0)=beta_e'(0)=0 and beta_e→t_+. For u=Re(e^-iφ W), s=Re(e^-iφ S),

    L beta_e(u)=beta_e'(u)s+beta_e''(u)|grad u|²dx
                              +k²[beta_e(u)-u beta_e'(u)]dx.

The last term tends to zero, and the positive defect has a mass bound uniform in φ. The limit is LT_phi=1_{u>0}s+mu_phi. At an interior regular zero, ordinary integration by parts gives |grad u|H². Critical mass can be eliminated by the cutoff chi(|grad u|²/delta²), as in the read a47 argument: the gradient-cutoff term is controlled by ∫_{delta≤|grad u|≤2delta}|D²u|, and D²u=0 a.e. on {grad u=0}. This is local in each fluid piece and requires no finite-perimeter hypothesis. For exceptional wall intersections a ball estimate for the positive measure, using bounded grad T and the bounded surface source, gives mu_phi(B_r)≤Cr², hence no H²-null mass.

At a single sheet use a positive signed normal coordinate and SAME-coordinate slopes c_+,c_-. If the trace is zero, (u)_+ has normal derivative jump (c_+)_++(-c_-)_+. If the trace is nonzero, the jump is 1_{u>0}(c_+-c_-), already in the signed source. On a positive-area trace-zero set, tangential derivatives vanish almost everywhere; the same formula is expected from sheet-local blowup/normal traces, but the exact measure differentiation argument is not yet written here. At tangential coincident sheets one must combine the actual slopes and count the sheet once, including nonopen contact sets. This point requires a detailed author-proof check; it cannot be dismissed as a transverse intersection.

The circle mean pi average T_phi=rho implies Lambda=pi average mu_phi. At a complex zero trace, circle averaging gives |a_+|+|a_-|. For Gamma_1∩G_2, W trace is -v and slopes a_+=q_1-t, a_-=-t, so zero-trace density is |q_1-t|+|t|; at v≠0 the full Lrho surface density is -Re(bar v q_1)/|v|. The Gamma_2 formula follows with slopes t-q_2,t. On an inside-material wall the density is |q_i|. Common aligned normals give |q_1-q_2|; opposite normals give |q_1|+|q_2|.

## 3. Phase harmonics and nonlinear source

For W=rho e^{iθ}, elementary half-circle integration gives

    4 average e^{iφ}T_phi=W,
    3pi average e^{2iφ}T_phi=W²/rho=:H2(W).

The first Fourier coefficient of 1_{u_phi>0}s_phi is S/4 whenever W≠0 and zero at W=0. Therefore 4 average e^{iφ}mu_phi=1_{W=0}S. This is a source reconstruction, not a positivity conclusion.

On rho>0, differentiating rho e^{2iθ} gives

    L H2(W)=DF_W(S)-3e^{2iθ}|J|²/rho³ dx,
    DF_W(z)=e^{2iθ}[Re(e^-iθ z)+2i Im(e^-iθ z)].

The remaining zero-set measure is K2=3pi average e^{2iφ}(mu_phi restricted to {W=0}). Its total variation is bounded by 3 Lambda on that set. Along a real normal zero W=t a+O(t²), H2(W)=|t|a²/|a|+O(t²), so the two-sided sheet density is 2a²/|a|, and a wall gives a_+²/|a_+|+a_-²/|a_-|. This is invariant under reversing the chosen normal. No imaginary sign follows. The exact bookkeeping for unusual complex zero sets still needs the author's full local measure argument, although the averaged formula defines their full contribution.

For smooth h near the compact support, <Lrho,h>=∫rho Lh and likewise H2. With h=chi bar p, Lh=bar p(Delta chi-2ik d·grad chi). Only constant chi removes the defect. A nonlinear weight or a cutoff is not an entire Helmholtz test.

Demodulation Z=W/p gives Delta Z+2ik DZ=S/p. Thus Delta f_phi=Re(e^-iφ S/p)+2k Dg_phi and the positive-part equation retains 2k1_{f_phi>0}Dg_phi. Circle averaging gives Delta rho=B+2k(d·j0)/rho+pi average eta_phi. Since J=j0+kd rho², the displayed drift identity follows exactly, with no sign.

The real kernel C_k has LC_k=-delta. For compact W and rho, convolution of distributions already gives W=-C_k*S and rho=-C_k*(B+Lambda), without appealing to an outgoing property of rho. At rho(x)>0 compare these after multiplying the W equation by bar omega(x) and taking real parts. This yields precisely statement (10), including the signed nonzero-trace B. A Cr² ball bound for Lambda and bounded-density smooth surface bounds for S,B suffice to make the 1/|x-y| pairings absolutely defined and continuous: the near ball contribution is O(r), uniformly in the center. This continuity payment must actually appear in the proof.

## 4. Exact orthogonal geometry and actual two phases

Use only the exact 19b hypotheses and its complete fixed arrays. The e134 entrance gives lawful common jets and, after one constant phase rotation, actual real/imaginary origins n<m, positive even, with alpha>0 and beta≠0. Nothing deletes later real origins or forced descendants. The leading own-normal sources in the carried frame are

    a1=alpha n h_n t^{n-1}+O(t^n),
    a2=-sigma_n alpha n h_n t^{n-1}+O(t^n),
    b1=beta m h_m t^{m-1}+O(t^m),
    b2=-sigma_m beta m h_m t^{m-1}+O(t^m).

The local E quadrant is X>0,Y>0. On its two exposed wall halves the other smooth field is zero by equality in E; the other wall halves lie in the other material. Consequently Tr W=0 on the entire sufficiently small signed collars, not only one half. The kink is (Re e^-iφ q_1)_+ on wall1 and (-Re e^-iφ q_2)_+ on wall2. The amplitude expansion b²/(sqrt(a²+b²)+|a|) gives statement (12), which is even in beta; the imaginary H2 source is 2ab/sqrt(a²+b²), yielding statement (13), including sigma_n sigma_m.

For the full transverse blowup, the active quadrants for W are II and IV. In either, H2 is unaffected by the sign distinguishing U_1 from -U_2. Set A=alpha h_n r^n sin(nθ), B=beta h_m r^m sin(mθ). After scaling by epsilon^-m, Im H2(W(s,epsilon X,epsilon Y)) should tend in L¹_loc to

    F=2 B sign(A) 1_{II union IV}.

This follows from |Im H2(a+ib)|≤2|b| and the a.e. sign limit away from the finitely many leading real nodal rays; tails enter only the dominated-convergence error. Applying the transverse Laplacian distributionally produces the boundary wall rays and internal rays θ_j=jpi/n. At an internal ray the angular delta and delta-prime coefficients are respectively

    4 beta h_m r^{m-2}(-1)^j m cos(mθ_j),
    4 beta h_m r^{m-2}(-1)^j sin(mθ_j).

These are limits of rescaled full sources, not delta-prime measures in the original geometry. At the external quadrant boundaries sin(mθ)=0, so only wall deltas survive, matching (13). For n=2 there are no internal active-quadrant rays. At m=4 the two wall parities oppose and the angular integral of F is zero; at m=6 they agree and the angular integral of F is 4 beta h_6/3. Its angular Laplacian pairing gives m² times this, 48 beta h_6, equal to the four wall-ray coefficients. A constant spatial plane still requires the full radial/cutoff payment, so this is not a source sign contradiction. General finite angular sums and all actual metric/cutoff remainders need comparison with the author's full formulas.

## 5. Polarized kernel: principal logarithm reconstructed, uniform remainder not yet

Set lambda=-sigma_n sigma_m. The imaginary source is b1-lambda b2; it is the SUM when lambda=-1. Use two scalar weights A(s),Btest(s) and the antisymmetric factor A(s)Btest(s')-Btest(s)A(s'). With h=s'-s this equals h(A Btest'-Btest A')+O(h²).

For cross-wall points, e1(s)·e2(s+h)=-tau h+O(h²), so the leading odd kernel term for wall1→wall2 is -tau h t t'/(4pi(h²+t²+t'²)^(3/2)); the reversed cross block has the opposite kernel sign and its source sign also reverses. Their contributions add. Integrating t,t' against an even cutoff supplies epsilon^(n+m+2) M_n M_m. Integrating h²/(h²+epsilon²(...))^(3/2) supplies 2log(1/epsilon). The combined coefficient is

    [alpha beta nm sigma_n M_n M_m/pi]
       ∫ tau h_n h_m (A Btest'-Btest A') ds.

For A=c I_R, Btest=c J_nm, c=(h_n h_m|tau|)^-1/2, this integral is sign(tau)∫(I_R J_nm'-J_nm I_R')=-2 sign(tau) p_nm. This reproduces the coefficient in (14). The same-wall leading log cancels between the two walls because lambda sigma_n sigma_m=-1. This does not by itself prove that all same-wall terms vanish, nor that every higher actual conormal coefficient is negligible.

UNPAID IN THIS RECONSTRUCTION: a uniform near/middle/far estimate for the entire kernel, all higher conormal Taylor sections, exact same-wall cancellation at the necessary order, parity-sensitive remainders, and absence of an additional epsilon^(n+m+2)log term. These are the principal proof-review burden, not something certified by matching the leading coefficient. The sign and definition of the author's precise skew must also be checked.

## 6. Accepted source endpoint and intended progress grade

The accepted 19b full interface retains R_nm+p_nm=0 and D9 C0-8C9=0, every based primitive, and all earlier homogeneous constants with their forced descendants. The proof read explains why multiplying a zero period by I_R pays the signed primitive pairing. Neither scalar positivity of mu_phi nor the linear first harmonic changes that. A08, if correct, gives a complete evaluation of this particular implementation; it proves no opposite-sign estimate, no exclusion of the all-zero or discrete two-root cases, and no general uniqueness result.

No novelty is expected for the older A05 mixed logarithm or the older nested cosine remainder. Potential new understanding is the whole nonnested relative-field extension and the explicit complete second-harmonic nodal compensation. This must be graded against the compensating-source obstacle, not by acceptance count. The progress skill was read; its helper recommendation is overridden by this assignment's explicit zero-helper rule.

## 7. Checks still required after the freeze

Read the entire A08 mathematical object and all its source/exposure/failed-test components; verify its advertised hashes. Check all wall/contact classification arguments, uniform measures, critical sets, first/second harmonics, source-potential continuity, full demodulation and actual p,q terms, every positive even n<m blowup, finite angular formulas and 2,4/2,6 tests, the entire log estimate and signed bulk identity. Inspect each load-bearing external source at the exact theorem/page/version, especially Tao compact Riesz and inherited PDE representations/regularity. Retain the withdrawn Liu warning. Report concrete gaps without extending to a new physical counterpair or a new research task.
