# C093 independent nonauthor analysis review

Terminal verdict: **CHECKPOINT**.

Review finding: **NO_ERROR_FOUND_IN_FROZEN_DIAGNOSTIC**. This is an independent mathematical reconstruction, not a proof-service acceptance, formal proof, numerical scattering certificate, novelty determination, or resolution of the original problem.

## Identity, exposure, and binding

Role: C093 nonauthor ANALYSIS reviewer. RH_MODE=RETHLAS_ONLY. Requested model/effort: gpt-6-astra/ultra, inherited as instructed; effective backend identity UNKNOWN. No author work, repair, model subcall, subagent, verifier request, Git operation, Goal operation, installation, service change, or outside-workspace research was performed. Only this review directory was written. The installed authorized interpreter was executed without inspecting its installation.

Read completely: USER_ATTACHMENT.md, BOUNDARY.json, the exact original input data/c018_original/C018_NATIVE_LEAD_001.md, FINAL_STATEMENT.md, FINAL_PROOF.md, and FINAL_BINDING.json. The proof was additionally reread with line numbers. Read the two exact algebra scripts and their author outputs, then copied those scripts unchanged into this directory and reran them here. No other reviewer report was read. This is independent nonauthor review after exposure to the candidate, not pristine blind research.

Frozen statement SHA256: `f7e519a752536ac26487b118bbdda77762661f7c539e28e7ddb2168bfcc63805`.

Frozen proof SHA256: `ee168f9d8271a82761c1d638dbc767f77f6a02f53dfc1891005801c6da154d4a`.

Both match the supplied FINAL_BINDING.json. REVIEW_BINDING.json records the complete read-set hashes and the final recheck. This review applies only to these exact candidate bytes.

## Statement and exact scope audited

For the original fixed positive k, direction d, and coefficient-one incident plane, the candidate constructs a background ball C and a separated smooth connected ball-like addition A. For the actual total field of C union A, the complete quadratic derivative-flux tensor integrated on boundary A vanishes, while its full complex far field differs from that of C. A fixed smooth enclosure of A disjoint from C has zero integrated flux for every plane-annihilating derivative in both physical problems. C remains a full physical component in both geometries, including all its feedback.

This is a counterexample to sufficiency of six local flux equations for complete Cauchy matching. It is not an equal-data counterpair, a uniqueness theorem, or a restriction excluding any otherwise-possible actual same-data pair. The terminal contribution is DIAGNOSTIC. The original alternatives A/B remain UNRESOLVED.

## Full-chain reconstruction

### 1. Exact outgoing operators and local identities

F1's terminating Hankel formula has the correct phases and normalization. Its amplitude recurrence gives the stated positive coefficients; in particular the real part of the logarithmic derivative lies between -(l+1)/t and -1/t, and its imaginary part is 1/W_l(t). The resulting complete spherical DtN operator is bounded between the asserted trace spaces and has the required real sign. Positivity is degreewise; no positive uniform lower bound for its imaginary part is claimed or needed.

The outgoing representation in F2 has the correct sign for the radial normal of the enclosing ball. It supplies the complete far field and the spatial differentiated asymptotics. Rellich uniqueness follows by projecting onto each fixed spherical harmonic, and connected-domain continuation is used only in actual fluid. For zero material trace the Green argument applies to scattered or plane-annihilated fields, not to a supposedly outgoing incident plane.

The truncated variational problem includes the exact forcing (partial_r-Lambda)p. Its zero extensions belong to H1 because the complete physical Dirichlet trace is zero. No second-order homogeneous extension through material is asserted. The displayed coercivity after adding (k^2+1) times the L2 norm follows from the full real sign of Lambda. Fredholm existence and outgoing uniqueness do not require absence of interior material resonances.

The boundary derivative identity has no omitted curvature term: for a tangent vector tau, Hess U(nu,tau)=partial_tau q because (partial_tau nu) is tangent and grad U=q nu. The remaining normal-normal term is -Hq. The curvature contribution is real in the flux and drops out. The normal orientations in P2 and F6 give outer flux equal to the complete material-wall flux, with the stated k^3/(16 pi^2) normalization.

### 2. Complete small-ball operator and tail

F4 controls an infinite-dimensional operator, not a finite matrix surrogate. In the reversed Hankel polynomial, the coefficient bound follows from the product factors 2(l-j)/(2l-j)<=1; the uniform complex-disk bound therefore controls all degrees. Together with the regular Bessel series it yields an operator-norm analytic, uniformly invertible S_t from H^s to H^(s+1). Separated inter-ball and background kernels are smoothing and carry their actual radius factors. Their complete block equation is consequently invertible by a norm-convergent Neumann series after the finite centers are fixed.

The background Green function is constructed by a well-posed outgoing Dirichlet problem. Its regular part is smooth and analytic in the separated neighborhoods actually used. Thus the representation enforces all background and satellite walls and includes every reflection. Exterior uniqueness identifies the representation with the original physical solution.

The exact radial normal multiplier is -i/(k a^2 h_l(ka)), with the stated sign from the Wronskian. The l=0,1,2 expansions yield

`q=A/a-ikA+3 g.omega+a[(5/2)T[omega,omega]+k^2 A/3]+O_C1(a^2)`.

In particular the constant k^2 A/3 coefficient correctly combines the l=0 second-order term with the trace correction in l=2. Comparing all regular coefficients on the fixed small sphere of radius rho produces the factor (2l+1)a^(l-1)rho^(-l); every required polynomial degree weight is dominated by the geometric tail for a<rho/2. No omitted harmonic is set to zero.

The possible singular integrated terms cancel as stated. The degree-zero/degree-one phase term is odd. The degree-one self-term has a real symmetric coefficient matrix. With sphere measure divided by 4 pi, that matrix is e_l e_m/5-|e|^2 delta_lm/15, hence its imaginary contraction with conjugate(g_l)g_m vanishes. The degree-zero/degree-two term is T[e,e]-|e|^2 tr(T)/3. The pressure cross-term is -2k(e.d)Re(conjugate(A)g.e). These reproduce the claimed leading tensor. The analytic block solution and the all-degree radial formulas also justify the removable analytic extension at radius zero needed for IFT, beyond a pointwise O(a^2) estimate.

### 3. Full rank, positive radii, and unequal full far fields

The six rank-one tensors have determinant 64/9 in the stated symmetric-coordinate order. Independently, expanding along the only nonzero 12-coordinate in column five leaves two 2-by-2 blocks with determinants 2 and 2, with the relevant row-swap sign, giving 64/9. The unchanged exact script rerun agrees.

The small background ball's uniform monopole expansion makes all six angular far fields nonzero. The six directions differ from d, so their radial interference phases can achieve both signs. Once finite centers are chosen, the normalized physical tensors approach the positive and negative basis tensors, giving an invertible positive block and six strictly positive balancing weights by continuity. Although these normalizing constants become small at large centers, the construction fixes the centers before taking the satellite size small; there is no incompatible simultaneous-limit requirement.

The exact tensor divided by the common scale is genuinely C1 in the real parameters at zero. The IFT therefore gives positive finite satellite radii solving all six tensor equations exactly. These are equations for the true flux tensor, not the far field.

The nonzero far-field leading coefficient is independently justified by its point-source poles. If its entire far field vanished, outgoing uniqueness and continuation in the background exterior punctured at finitely many centers would force it to vanish there. At each center its nonzero individual pole cannot cancel against the smooth contributions from other centers. This proves a nonzero full far-field difference for sufficiently small positive scale and a positive margin on a compact parameter neighborhood. No finite angular truncation is used to claim that margin.

### 4. Positive-thickness connected geometry and Mosco recovery

In three dimensions the finite prescribed straight segments through the balls can be joined by a smooth embedded nonbranching arc avoiding the other balls and C. The balls and arc are fixed before the tube radius is chosen. The smooth-maximum neck construction retains every ball and confines every added portion to a constant-times-epsilon tube of the arc. Endpoint spherical caps close the solid. A chain of balls with these tree-like attachments is ball-like and has no enclosed fluid cavity. Its closure stays separated from C, and their union has connected exterior. The construction is a smooth family for each fixed positive epsilon.

The logarithmic cutoff estimate is the correct borderline capacity calculation for a finite smooth curve in three dimensions: integrating the gradient squared against its O(length times r) shell measure yields O(length/log(rho_epsilon/(C epsilon))), which tends to zero. Vanishing volume alone is not used. The proof correctly avoids assuming a bounded H1 multiplication norm for the cutoff.

F5 supplies smooth approximants zero on a neighborhood of the limiting balls by small enlarging diffeomorphisms followed by mollification. For each such approximant, the varying balls eventually lie in that zero neighborhood. Multiplication by the logarithmic cutoff then removes the remaining tubes. Diagonal selection gives strong H1 recovery with unrestricted outer trace. Conversely, any weak H1 limit is zero in all limiting material interiors. These are the two Mosco properties needed for this Dirichlet problem.

### 5. Uniform outgoing control and exact root after connecting

The uniform estimate in Section 7 is valid. If total-field H1 norms diverged, normalized solutions would have a weak H1 and strong L2 subsequential limit in the limiting Dirichlet space. Strong recovery tests pass the equation to the limit. Outgoing uniqueness forces the limit to zero; the fixed Garding bound then contradicts normalized H1 norm one. This argument retains the original affine incident forcing and permits every interior material resonance.

For strong convergence, z_n=u_n-v_n is weakly zero in H1 and strongly zero in L2, with v_n a strong recovery of the limiting solution. The identity a(z_n,z_n)=ell(z_n)-a(v_n,z_n) tends to zero by boundedness of the fixed form and weak convergence. Garding gives strong H1 convergence. No symmetry or unjustified coercivity of the unshifted Helmholtz form is needed.

A fixed neighborhood of the enclosure is separated from every material set, so interior estimates give all finite derivatives required for the flux. The full far field is a continuous map of the outer spherical trace. Compactness of the finite parameter set and continuity of the limiting ball family make both convergence statements uniform. Continuity for fixed positive tube radius follows from the stated smooth geometric family. Thus Brouwer applies to the continuous tensor map on a closed six-dimensional ball. The Jacobian at the disconnected root gives the required small residual of x-J^{-1}Q_0(x); uniform convergence then makes x-J^{-1}Q_epsilon(x) a self-map. Epsilon may simultaneously be chosen to preserve the positive full-far-field margin. The root obtained at that epsilon has positive thickness and all radii remain positive.

The flux on the enclosure for U_C is zero because P_e U_C solves Helmholtz throughout it; the constructed connected addition has the same zero flux by the complete-wall identity. Equal complete Cauchy data on a separating smooth surface would instead imply equality by local continuation into the connected common exterior, contradicting the proved far-field difference. The proof does not assume the background's actual normal density stays unchanged.

## Errors, gaps, and first unsupported implication

No mathematical error or carrying proof gap was found in the exact frozen diagnostic. The first unsupported candidate line is therefore **NONE FOUND**, not a claim of formal completeness.

There are two harmless stale navigational labels: the concluding text refers to ZERO_TENSOR_STATEMENT.md, and the algebra output refers to PROOF_OR_ATTEMPT.md. Neither is a carrying dependency: the frozen final proof includes the full statement, all needed analytic arguments, and the exact algebra. These labels do not require importing any unseen historical result.

No Menegatti–Rondi theorem is imported as a premise. The Neumann paper is disclosed as methodological inspiration; the sound-soft zero-extension/Mosco/inverse argument is reproduced and independently checked here. Consequently no paper hypothesis is silently transferred to the current geometry. Standard Sobolev compactness, elliptic regularity, unique continuation, finite-dimensional IFT, and Brouwer are used in their ordinary stated settings.

The unsupported promotion would be **zero of these six integrated fluxes implies equality of complete Cauchy data or full far fields**. This candidate actually disproves that promotion for legal original-plane geometries. For the original goal, the first remaining physical arrow is a nonautomatic rigidity or existence implication for the complete coupled Cauchy data under the actual exact same-data hypothesis. The diagnostic does not establish such an implication.

## Reproducibility and evidentiary limits

From this workspace, run the copied scripts in this review directory with the already installed authorized interpreter. The reruns returned determinant 64/9 and 126 passed exact rational coefficient checks; RANK_RERUN.log, MOMENT_RERUN.log, and their JSON outputs are retained. The scripts are byte-identical to the author versions, and this is a rerun of those checks, not an independent numerical scattering implementation. The analytic audit above, rather than those finite checks, addresses the full operator, tails, geometry, and continuity.

No explicit parameter tuple or scattering numerical output is asserted. The theorem is an analytic existence construction using successively fixed finite choices and then strictly positive radii. This review supplies nonauthor reconstruction evidence only. Any native proof-service request, acceptance, final root adjudication, publication, or original-theorem promotion remains outside this review.
