# R2 FIRST REPORT — independent review of submission02

Terminal verdict: **PROVED**

This verdict concerns the exact local theorem bound below, at the ordinary rigorous PDE/functional-analysis level used by its proof. It is an independent reviewer judgment, not a verification-service result, formal certificate, root acceptance, archive completion, or solution of CB/SC. The old-section application is conditional on its expressly retained premises. No such premise is needed for the standalone estimates.

Report status: FIRST REPORT frozen on creation. No carrying repair is requested. Subsequent observations must be separate addenda. R2 has returned its review but remains awaiting lead-owned close_agent; this report does not claim that context closure has occurred.

## 1. Object, authority, and exposure

The requested role was fresh NONAUTHOR R2, requested model gpt-6-astra and reasoning effort ultra, backend UNKNOWN, fork_context=false, no descendants. I cannot independently attest backend routing; no alternate model or helper was requested.

Only these four submission files were read as mathematical/binding inputs, all inside the authorized native workspace:

| File in results/c018_topology/T009/submission02 | Observed SHA256 |
| --- | --- |
| STATEMENT.md | a27e3528d325339dc9671cb58efd71a44b72cdc37b22bca818638c4b956cc20c |
| SERVICE_PROOF.md | 22c14ab78d639aa648f21dd9262e32cf568dafafce176cb3954fde6a3919e3f5 |
| BINDING.json | fd8e453ef69097a3a431f5ef42b38515cb049162520cf2c4587c9f26437f1a12 |
| CHECKSUMS.sha256 | 32c2b11d4b7a1e0b67990b902d53f84e9f1b42548a8e9339cee028f7c22e3059 |

The statement/proof hashes match the task, BINDING, and checksum manifest. They were checked again after reconstruction and before this report. SERVICE_PROOF has 343 lines; STATEMENT has 80 lines in the numbered reads. The initial combined read was truncated in its displayed orchestration output; subsequent numbered reads covered every line. I did not infer any missing text from the truncated output.

I did not open PROOF.md, any other submission component separately, any author directory, other reviewer directory, top-level result, source note, prior-stage report, old verdict, service report, public paper, or model stream. Names/provenance appearing inside the permitted SERVICE_PROOF and BINDING were necessarily visible; they were not used as evidence of truth. I did not search shared memory or read its existing history. Memory calls only appended R2-tagged records to c018_topology/T009.

No frozen input was changed. Ordinary artifacts were written only in reviews/R2. The specifically authorized append-only memory tool is the sole write outside that output directory.

## 2. Quantified theorem actually reviewed

The independent theorem is over actual smooth real axial radial walls with fixed K and
\[
 \|\rho_A\|_{C^3}+\|\rho_B\|_{C^3}+|z|\le Kt,
 \qquad 0<t<1,
\]
true volume barycenter of A equal to zero, u in [2/25,9/100], fixed v=1/10, arbitrary phase chi, and the exact entire incident
\[
 (1-t)e^{i\chi}(h_{0,z}+\zeta h_{3,z})+tp,\quad p=e^{iy_3}.
\]
The complete physical outer zero is a hypothesis. There is no existence assertion over arbitrary wall data, finite harmonic restriction, differentiable selected family, or smallness assumption on real source rates.

The response hypotheses are also actual whole-function equalities: real recovery of the outer speed and a residual in the real span of the three specified profiles, with their stated C2 O(t) closeness. For small t those profiles are linearly independent by perturbation of {1,P1,P2}, so the residue coordinates are well defined. Speeds need not be artificially projected onto finitely many modes. The forward-operator bounds used below are valid on the full wall L2 spaces.

The conclusions checked are the monopole trace lower bound of order t, the centered wall lower bound of order t for every such monopole response even with nonzero core, and estimate (R) for all real rates, including unbounded scaled rates and recovered center rate s. I did not replace the wall/core norm by a core-only norm, or assume the two core equations are solvable.

## 3. Seed, endpoints, and the complete spectrum

I independently checked the recurrence algebra through degree 6 with exact rational arithmetic; its source and raw output are attached. All Q0,...,Q6 match the displayed polynomials, not just their evaluated numerical values. This finite check is only the finite part of the complete analytic spectrum argument.

The endpoint inequalities are sound. In particular, pi^2<10 gives T<5, while 3<pi gives T>0. Then b>6 and a=T/b<5/6. For the strict upper endpoint use
\[
 \pi^2+T<(22/7)^2+5=(27/7)^2;
\]
thus b<7. This is the precise rational estimate underlying the proof's short endpoint sentence. The lower partial sum for the integral defining pi is exactly 135904/45045>3. The positive integral for 22/7-pi proves the other endpoint.

Writing p_*=ab and s_*=a+b gives
\[
s_*^2=(2p_*^2+35p_*+75)/5.
\]
The determinant of the two reduced polynomial coefficient pairs has the sign used in the proof: equal sine/cosine phases at a and b yield
\[
 \phi_l(b)=(b-a)(A_{l,1}B_{l,0}-B_{l,1}A_{l,0})/(ab)^{l+1}.
\]
The positive terms of Q6 are bounded by 1912470 p_*^2, less than its 3206385 p_*^2 negative term; all other stated signs follow. Q0 and Q3 vanish exactly. For every l>=7, multiplying the radial equation by the conjugate radial solution and integrating gives
\[
 \int_a^b\{r^2|w'|^2+[l(l+1)-r^2]|w|^2\}\,dr=0.
\]
The integrand is coercive since b^2<49<56<=l(l+1), excluding every remaining radial Dirichlet mode. No tail is inferred from a finite sample.

The Wronskian yields gamma=-a^-2 and, at resonant degrees, phi_l'(b)=-1/(b^2 E_l). H_l has no real positive zero. Direct complex division gives Im E_l=-phi_l(b)/|H_l(a)|^2. The E0 and E3 formulas agree with the polynomial proportionality at the two radii. Hence the axial seed eigenspace is precisely two-dimensional and the spatial eigenspace is eight-dimensional. These are distinct statements.

Finally,
\[
 M_0(j_lP_l)=i\phi_l(b)P_l/H_l(a),
 \qquad (M_0p)_l=(2l+1)i^{l+1}\phi_l(b)/H_l(a)
\]
has the displayed phase and sign. Both degrees 7 and 8 are nonzero. The complete regular plane expansion converges on compact sets; using one of its nonzero coefficients later is not truncating the governing equation.

## 4. Exterior continuity and regularity

The exterior combined-field construction is appropriate to outgoing scattered fields with arbitrary full L2 boundary data. With material-outward normal, its exterior trace is 1/2+K-iV. The normal numerator of the pulled double-layer kernel vanishes to second order on the diagonal. C2 perturbations of the embedding therefore change the kernels by O(||rho||C2)/distance in sphere charts. That singularity is integrable on a two-dimensional surface. Schur's bound yields operator norm convergence on the complete L2 space.

At the round wall the multiplier
\[
 i a^2H_l(a)(j_l'(a)-i j_l(a))
\]
is nonzero for each l: real j_l and j_l' cannot vanish together, and H_l is nonzero. The large-order series makes this multiplier tend to 1/2. Nonvanishing finitely many remaining multipliers then gives a bounded L2 inverse. Neumann perturbation preserves this bound for small walls. The separated observation wall has smooth evaluation kernels, so E_S converges in full L2 operator norm. In particular this controls already-normalized boundary sequences; there is no invalid division of a mere unnormalized o(1) error by t.

I checked the normal-data step using the local Dirichlet Schauder alternative explicitly allowed in section 2. Uniform C3 graphs give uniformly C^{2,alpha} boundary charts, for fixed alpha<1, and the smooth comparison boundary discrepancy is O(t) in that norm. The combined potential controls the correction on an artificial separated surface. A sufficiently narrow collar gives the usual coercive Dirichlet energy bound after subtracting the boundary extension; local Dirichlet regularity then gives the C1 normal bound O(t), with uniform constants. Equivalently, the C3 chart bounds supply the coefficient derivatives needed for the quoted Sobolev estimates. No shell inverse at eigenvalue 1 is used by this exterior/collar argument.

The standard estimates invoked here have their usual hypotheses: uniform ellipticity; uniformly regular boundary charts; controlled coefficient norms; prescribed Dirichlet trace and an interior norm for the local estimate. A thin collar or the exterior representation supplies that interior bound. These are the standard elliptic estimates within the submission's declared dependency boundary, not a new inverse hypothesis for its high-row solver.

It follows that
\[
 a_S\longrightarrow\gamma(1+\zeta P_3),\qquad
 b_S\longrightarrow\alpha+\zeta\beta P_3
\]
uniformly on the real walls and compact source cylinder. Since R_zeta and S_zeta have uniformly bounded real coefficients and v is fixed nonzero, b_R tends uniformly to alpha<0. Both its pointwise reciprocal and its weighted-integral denominator are therefore uniformly legitimate. True area and normal factors are retained. This proves the full forward bound on L_S used later.

## 5. Actual-state limit and first lower bound

C3 control divided by t gives C2 sequential compactness, and the source cylinder is compact. Write the real limits as H_A,H_B,Z and set k_i=H_i+Z mu. The actual barycenter condition expands to integral mu H_A=0. No O(t) rate of convergence for u or chi is assumed or needed.

The explicit shifted fields V_l,z have only their central singularity at -ze3, which remains strictly inside A. The identity
\[
 \phi_l=-iH_l(a)j_l+i j_l(a)H_l
\]
shows that V_l,z-h_l,z is outgoing on the entire actual exterior. Thus uniqueness gives the physical comparison formula without evaluating a field in an opponent's solid.

The normal radial first-order value on each wall is its seed derivative times H_i+Z mu. Angular differentiation and differentiation of exp(-iz) multiply a zero seed boundary value. This verifies the PLUS sign of Z mu, and full outgoing continuity applied to the normalized discrepancies gives exactly
\[
 M_Sh_{0,z}/t\to L_0k=-\gamma E_0k_A+\alpha k_B,
\quad
 M_Sh_{3,z}/t\to L_3k=-\gamma E_0(P_3k_A)+\beta P_3k_B.
\]
The complete affine zero gives
\[
 L_0k+\zeta_*L_3k+e^{-i\chi_*}F=0,\qquad F=M_0p. \tag{A}
\]

If the monopole trace were o(t), L0k=0. Reality and Im E_l!=0 force both real wall coefficients to vanish outside degrees 0 and 3. The degree-zero matching factor is one and the degree-three factor is bE3/a, as in (7). Centering then forces Z=0. The non-plane part of (A) has degree at most 6, whereas F has a nonzero degree 7 coefficient. This contradiction is valid in the full function space. The usual contrary sequence proves uniform existential c_K,t_K.

## 6. True shell eigenspace and all Green rows

At an actual state, Re U and Im U are independent real axial Dirichlet eigenfunctions on the shell. If they were dependent, a phase rotation would make U real on that open shell and analyticity would propagate that property throughout the connected exterior. For a fixed positive t,
\[
 U=t e^{iy_3}+O(1/|y|).
\]
The regular shifted finite incidents and outgoing scatter both have the decaying remainder. Taking the two distant paths with y3=0 and y3=pi/2 contradicts a common real phase. This argument uses t>0, not a uniform lower bound on t.

Pullback of the actual shell yields the displayed mass J_n and energy A_n. If three normalized axial eigenfunctions at 1 persisted in arbitrarily small graphs, H1 boundedness and strong L2 compactness would produce three orthonormal seed axial eigenfunctions. Thus the actual axial space is exactly two-dimensional. There is no assumption that the other six spatial directions remain at the eigenvalue.

For a real mass-orthonormal actual basis, the converging equation and energy identity give strong H1 convergence after subselection. Uniform fixed-domain H2 estimates apply to the pulled uniformly C1 elliptic coefficients. In the difference equation, C1 convergence of A_n and the uniform H2 bound make div((A_n-I)grad u_n) tend to zero in L2. The fixed Dirichlet estimate gives strong H2 convergence. The H2 gradient trace and actual normal/Jacobian transformations then give the needed L2 normal convergence. The limiting basis is mass normalized; passing to the unnormalized explicit seed basis is nonsingular and retains all entries.

Green's identity has a minus sign at the inner material wall because the shell normal there is the negative material normal. Applying it to each explicit seed function and each actual eigenfunction, then dividing the boundary Taylor values by t, gives every D_ij(H)=0, including the mixed row. No differentiable eigenframe or selected family is assumed.

For the special limit (7), integration gives D00=D03=0 and
\[
 D_{33}=(4\pi/7)[a^{-2}-(b^2E_3^2)^{-1}]x_0.
\]
The strict bound |E3|/(a/b)<775/11232<1 follows from the stated endpoints and was checked exactly. Hence x0=0. This supplemental spectral argument is consistent, including the mixed-row cancellation; it is not required to rescue the prior degree-seven contradiction.

## 7. Real reconstruction, constant, and center

For F=x+iy one has
\[
 S_\zeta F=y/v,\qquad R_\zeta F=x-u y/v,\qquad
 F=R_\zeta F+\zeta S_\zeta F.
\]
These maps are real linear, not complex linear.

Applying Green to either real zero-shell component and an inner-zero incident solution yields both complex equalities integral_B b_R M_Sf=0 and integral_B b_I M_Sf=0. For P_A[a_S y], the corresponding equalities are integral_B b_R E_S(a_Sy)=integral_A a_R a_Sy and the version with I. Taking S of the first and R of the second cancels a_R a_I y. Thus the full weighted means of e_S(f) and A_S y vanish.

Consequently C0=-omega1 C1-omega2 C2, with the actual b_R weight and area. It is not legitimate to discard the constant in advance; the proof does not do so. Since profiles approach Legendre profiles, omega_j tends to zero.

Let T=M_S(e^{-i chi}f)-E_S(a_S y). The real recovery sets k=-R T/b_R. Then R(T+b_Sk)=0 and S(T+b_Sk)=J_b T=(e_S-A_Sy)/c0. Multiplication by the actual phase gives exactly
\[
 M_Sf+L_S(y,k)=\sum_{j=1}^2C_j\psi_{j,S},\qquad
 \psi_{j,S}=-e^{i\chi}\zeta(P_{j,S}-\omega_j)/c_0.
\]
This directly verifies the minus sign, the phase, zeta, c0, and weighted constant. There is no assumed inverse or complex-linear wall solve.

At barycenter zero the material barycenter derivative is the stated ell_S. The divergence theorem gives ell_S(tau_A)=1. For D=partial_3-i, Dp=0 and Dq_z=partial_z q_z. On either zero wall, DU=partial_nu U times tau. Exterior uniqueness therefore gives
\[
 L_S(\tau_A,\tau_B)=\epsilon M_SDq_z=W_S
\]
with positive sign. Subtracting the recovered translation gives
\[
 M_Sf+L_SX=J_SC-sW_S. \tag{B}
\]
The translation example in section 6 is valid and correctly warns against deleting s merely because X is small.

## 8. Centered monopole wall estimate

The regular-wave derivative formula gives W0 degrees 1,2,4, with
\[
 (W_0)_4=-\frac47 e^{i\chi}\zeta H_3(a)\phi_4(b)/H_4(a)\ne0.
\]
In particular the two residual columns and this center column are uniformly independent: degree 4 controls s, then degrees 1 and 2 control C. Their actual columns converge, so a small perturbation preserves that finite real-column lower bound. Boundedness of the complete physical L_S then gives (15). This is a forward column estimate, not a high inverse estimate.

For the monopole load, M_Sf=O(t). If ||X||/t tended to zero, (15) gives C,s=O(t), not o(t). Retaining their scaled limits in (B) gives (16) with the stated zeta and zeta-squared factors. Since omega_j->0 and C/t is bounded, only at this step does the weighted constant vanish from the limit.

All non-L0 terms now have degree at most 4. For every l>=5, the same reality/Im E_l argument forces both geometric coefficients to vanish. The limiting k has degree at most 4. In (A), its L3 term consequently has degree at most 7, contradicting the nonzero degree 8 of F. This proves a centered-wall lower bound even with nonzero core; it does not produce a core-only bound.

## 9. All-order separation and unbounded real-rate cost

This is the essential infinite-order ingredient, and I checked it independently rather than extrapolating finite coefficients.

For real bounded axial k_A,k_B, suppose L0k=cF+Q with Q of degree at most 4. Taking the l>=5 coefficient and its imaginary part cancels the nonzero real factor phi_l(b) exactly:
\[
 \gamma k_{A,l}=(2l+1)\operatorname{Im}
       [c\,i^{l+1}\overline{H_l(a)}]. \tag{C}
\]
No quantitative lower bound on phi_l(b), however small, is required. The sign in (C) follows from L0=-gamma E0+alpha and Im E_l=-phi_l(b)/|H_l(a)|^2.

If c i^{l+1}=A_l+iB_l, the expression on the right divided by 2l+1 is B_l j_l(a)-A_l y_l(a). The Legendre coefficient formula and |P_l|<=1 give |k_A,l|/(2l+1)<=||k_A||infinity.

The all-order radial asymptotics in the packet have an adequate remainder argument. After removal of the irregular leading term the absolute ratio is
\[
 a^2/[2m|2l-2m+1|].
\]
For 1<=m<=l the denominator's product m(2l-2m+1) is concave in m, with endpoint values 2l-1 and l; for m>=l+1, m(2m-2l-1)>=l+1. Thus the product is always >=l. The entire infinite remainder is bounded by a geometric sum O(1/l), including the terms after the sign change; it is not a truncation before m=l. The regular series has the stated still smaller ratios. The previously fixed j0,y0 and recurrence determine the standard normalizations. Therefore j_l(a) tends to zero while |y_l(a)| grows faster than every polynomial.

On the odd-degree subsequence A_l=+/-Re c; on the even-degree subsequence A_l=+/-Im c. If either part were nonzero, the diverging irregular term could not be canceled by B_l j_l(a), and would violate the bounded coefficient inequality. Both parity subsequences are indispensable and both are present. Hence c=0.

The exact actual-zero relation gives M_SH=-tF_S. Since H=H0+zeta H3,
\[
 M_S(p-H)=F_S,\quad
 M_SH3=-tF_S/\zeta-tB_S,\quad
 M_S(iH)=-itF_S.
\]
Substituting real dotu,dotchi gives
\[
 M_Sf_{\rm all}
 =F_S+A_{\rm rate}(-F_S-\kappa B_S)+B_{\rm rate}iF_S,
 \qquad\kappa=(u^2+v^2)/u.
\]
The sign of the phase rate in B_rate is negative, and 1/zeta=(u-iv)/(u^2+v^2) yields its positive dotu contribution. This derivation uses complex linearity of M only.

The normalized actual-state columns converge as in (22), because the monopole normalized trace already converges by full outgoing continuity. To check real independence of F,G_*,iF,W_*, suppose their real coefficients are a0,a1,a2,a3. If a1!=0, solving for L0k gives precisely the c and finite-degree Q in (19). The all-order result forces c=0, hence a0=a1,a2=0. Then L0k has degree <=4; reality and the spectrum force k itself to have degree <=4; (A) again contradicts degree 8. If a1=0, degree 8 first gives a0=a2=0, and W_*'s nonzero degree 4 gives a3=0. This establishes independence for every allowed actual-state limit, not merely nonzero separate columns.

For a failure of uniform lower singular value, normalize a real coefficient vector to unit length and pass to the compact actual-state and unit-sphere subsequences. The limit contradicts that independence. Homogeneity of this bound applies to (1,A_rate,B_rate,s) regardless of its size. Thus it covers unbounded scaled-rate sequences; no rate bound is concealed in compactness.

Finally (B), the full forward bound, and bounded residual profiles give (24), exactly (R). If both cores vanish, their weighted constant vanishes too, and the wall norm is at least delta_K. This neither proves nor disproves feasibility of those two core equations and makes no integration or nonlinear continuation claim.

## 10. Geometry, restoration, and conditional application

For sufficiently small t both radii are positive and separated by a fixed positive gap. The cutoff radial maps are diffeomorphisms of the closed balls, so both materials are genuinely ball-like with spherical boundaries; simple connectivity and connected exterior follow directly. This verifies the claimed selected SC/CB geometry without substituting a homology condition or changing the original targets. The exterior of B is contained in the actual exterior of A; the same incident and its true outer zero identify the scattered field for B by exterior uniqueness.

Actual area Jacobians are uniformly comparable to a^2 and b^2. Thus physical and pulled L2 norms are uniformly equivalent. A stronger norm yields the lower bound only with its stated fixed continuous embedding. There is no estimate for a separate normal residual or analytic inverse upper bound.

The particular response scaling by -(u^2+v^2)/(tu) has positive magnitude uniformly comparable to 1/t, so the order-t wall lower bound gives an order-one cost. General (R) remains a local cost statement and permits positive-cost tangents.

Original coordinates are restored by y=k O^T x for the usual k>0 and unit d with Oe3=d. Then Delta_x+k^2 corresponds to k^2(Delta_y+1), the plane is e^{ikd.x}, zeros and radiation are preserved, and all geometric norms acquire fixed k factors. No uniformity as k tends to zero or infinity is asserted.

For the old application, I checked the displayed conditional implication, not the existence of its premises. From the supplied recurrence estimates,
e_n<=e0 2^{-40n}; multiplying by delta_n^{-15} gives the summable factor 2^{-25n}. The two displayed sums and fixed retained width follow. On a common annulus, the symmetric Laurent sums and divided differences extend through the poles and control fixed C^m norms by Cauchy estimates. Near-identity radial reparameterization then preserves O(t) bounds. The volume/third-moment formulas give z=O(t), and translation by -ze3 combined with multiplication by exp(-iz) fixes the plane and produces exactly q_z. Transport of the profiles by those near-identity regular maps gives the requisite local closeness when the claimed old transported profiles are supplied.

The inverse discussion in the conditional application is naturally the contraction construction for solving the near-identity inverse equation; the inverse map itself need not have Lipschitz constant below one. This wording is not used as a stronger mathematical assertion in this review.

The existence of zeros of the old controls, the complete old inverse/certificate/tail premises, and the identification of its exact transported solver profiles remain assumed in that application. No historical acceptance verifies them here. The standalone theorem does not require opening those sources. To assert unconditional applicability to an actual old family, the lead would separately need the genuine construction and those stated estimates/equations, not a verdict about them.

## 11. Errors, first unsupported arrow, and scope limits

No critical error, gap requiring a carrying patch, or false implication in the standalone theorem was found.

First unsupported arrow in the standalone proof: **none identified** within the declared standard PDE dependency boundary.

First unestablished external input of the conditional application: existence and validity of the complete corrected old construction and its exact solver/iteration premises. It is explicitly assumed, not proved by this packet, and is not imported into the standalone theorem.

No indispensable external mathematical source is missing for the independent estimates. The auxiliary geometry class may be empty at some small t; the theorem is explicitly conditional on actual states and remains valid in that case. This review supplies no new state, interval, original-plane pair, endpoint, global exclusion, or CB/SC result.

No edit to a frozen carrying file was made or proposed as an accepted patch. Any later change to statement or proof requires a new binding and new review; this report cannot be inherited by changed bytes.

## 12. Actual execution account and reproducibility

Execution used local shell reads/hashes, file creation in R2, the existing functions.exec JavaScript runtime for exact algebra, and append-only native memory calls. There were no descendants, external retrieval, numerical scattering, scans, optimization, continuation, verification-service calls, installs, Goal/Git/GitHub/account/config/service/database/archive actions.

Shell requests before this freeze:

1. Read BINDING and CHECKSUMS, hash STATEMENT and SERVICE_PROOF, and read both whole texts; successful, displayed combined output truncated.
2. Create the previously absent R2 directory and read SERVICE_PROOF lines 1–180; successful.
3. Read SERVICE_PROOF lines 181–343 and all numbered STATEMENT lines; successful.
4. Discover the python command and request binding/manifest hashes; successful shell return, but mixed PowerShell formatting did not display hash fields. Hashes were later reissued explicitly as JSON.
5. Run exact_seed_check.py with python -B; exit code 1, empty output. No mathematical conclusion was drawn from this failed attempt.
6. Rehash all four authorized inputs and return JSON; successful, unchanged statement/proof binding.

The initial whole-file read's raw response exists in the conversation; no local raw capture was made in that first invocation. Subsequent complete numbered outputs and tool responses are preserved in TOOL_LOG_01.json and TOOL_LOG_02.json. This limitation is recorded rather than inventing an earlier raw capture.

Exact computation artifacts:

- exact_seed_check.py and EXACT_ALGEBRA_RUN.json retain the failed Python attempt, including its actual command, exit code and empty output.
- exact_seed_check.js and EXACT_ALGEBRA_JS_RUN.json retain the actual successful independent BigInt rational recurrence computation and output. All Q0–Q6 assertions, the Q6 bound, E3 ratio and rational pi lower partial sum passed. It does not check or replace the infinite-order proof.
- To reproduce in a modern JavaScript runtime, evaluate the saved source and inspect its exactResult value. The actual invocation was Function(source + "\nreturn exactResult;")() in functions.exec's V8 runtime. It uses no package or external file.
- The hash-read commands and normalized read outputs are in the tool logs. No other computed evidence is claimed.

Three native memory appends were acknowledged before this report: one events record and two verification_reports records, all tagged R2. No memory initialization/reset, meta rewrite, search, branch takeover or history read occurred. A later publication append may record this report's hash; that append will have its own log and will not change this report.

All mathematical/computation requests issued by R2 before this report have returned. Pending owned requests: **none**. R2 has no owned author/reviewer contexts. Lead-owned close_agent remains outstanding; it was neither requested through an unavailable tool nor falsely claimed completed.

