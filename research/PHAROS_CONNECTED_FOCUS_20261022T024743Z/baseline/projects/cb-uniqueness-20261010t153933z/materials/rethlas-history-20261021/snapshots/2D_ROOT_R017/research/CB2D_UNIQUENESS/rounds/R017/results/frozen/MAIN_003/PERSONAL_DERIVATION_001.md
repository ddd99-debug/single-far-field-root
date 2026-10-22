# R017 MAIN001 — full real-source continuation and a finite physical-dilation test

Date: 2026-10-21. Original main `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`; problem `cb2d/CB2D-R001-20261016`. Activation `CB2D-R017-20261021T073820Z-74452e8e`. RH_MODE=RETHLAS_ONLY; TERMINAL_DUAL_TRACK. Requested model/effort: gpt-6-astra/ultra; backend weights UNKNOWN.

**Stage verdict: CHECKPOINT. All arguments newly written here are AUTHOR_RESEARCH. No original pair is excluded or constructed by this draft.** The standard GL(2,R) entry is reconstructed, not counted as a new result. Two attempts are actually computed below. The first pays the full regular source term which blocks an atomic-input contradiction. The second gives an exact finite two-wall identity and a strict *conditional crossing of a hypothetical root under common physical dilation*. A crossing is compatible with an isolated root and is not uniqueness. The infinitesimal dilation balance is already an executed historical mechanism; its reconstruction is not a new source exclusion.

## 1. Objects, hypotheses, and dependency boundary

Fix the original \(k>0,d\in S^1\) and \(p(x)=e^{ikd\cdot x}\), with coefficient one. Let \(D,\Omega\) be original legal \(C^\infty\) Jordan materials with \(\overline D\subset\Omega\), and write

\[
 A=\Omega\setminus\overline D,\qquad \Gamma=\partial D,\quad\Sigma=\partial\Omega.
 \tag{1.1}
\]

Material normals \(\nu_D,\nu_\Omega\) point into each material's fluid. The outward normal of \(A\) is \(\nu_\Omega\) on \(\Sigma\), and **minus** \(\nu_D\) on \(\Gamma\). Let \(U_j=p+s_j\), \(q_j=\partial_{\nu_j}U_j\), and \(F_j\) be the original actual forward solutions and sources. Only \(s_j\) is outgoing. No source is chosen independently of its geometry.

For the rank-two gate,

\[
 K_A=\ker_{\mathbb R}(-\Delta_A-k^2),\quad \dim K_A=2,
 \quad (\phi_1,\phi_2)\text{ an }L^2(A)\text{-orthonormal real basis},
 \tag{1.2}
\]

with zero trace on both complete walls. Put

\[
 \alpha_j=\partial_{\nu_D}\phi_j|_\Gamma,
 \qquad\beta_j=\partial_{\nu_\Omega}\phi_j|_\Sigma.
 \tag{1.3}
\]

All zero sets and all orders of normal vanishing are allowed. The basis in (1.2) is the **complete** kernel, not two chosen modes. No bound on the spectral index is used. Sections 4–6 in fact apply to an arbitrary-multiplicity hypothetical strictly nested equal-data pair; only their last two-by-two interpretation uses (1.2).

Carrying fixed sources read in full this stage:

* Original PROBLEM, current TASK and MATH_TARGETS: exact geometry, normal, plane and far-field normalization; current dual-track authorization supersedes only the old research-direction restriction.
* R016 REPORT, PROOF_INVENTORY and REVIEW_SCOPE: scope control only. They do not certify this draft.
* R016_C001: full-wall source/physical-response distinction, full kernel, pullback/normal terms and the conditional winding barrier. No circle certificate is replayed or transferred to arbitrary geometry.
* R016_MAIN003: its complete missing-character argument on the specified cyclic family. That family stays frozen; its qualitative neighborhood supplies no numerical radius here.
* R015_MAIN004: full body/source residual and off-root transport. Its statements remain author-level; the relevant cancellation is reconstructed in §7 rather than promoted by its label.
* R001_FULL_SOURCE, especially its complete Green normalization: the boundary pairing in (4.3). The exact Green calculation is repeated below. R001_ERRATA prevents using physical-diagonal positivity at other complex points; no such use occurs here.

No R016 source-zero certificate, H0 bound, finite-geometry sample or failed evaluator is a dependency. No external theorem has been imported from a search result. Exact file hashes and true reading scopes are in READ_LEDGER_001.json.

## 2. Reconstructed entry: GL(2,R) is an endpoint equivalence

### Statement

Under (1.1)–(1.2), equal original complete far fields are equivalent to

\[
 \binom{\Re q_\Omega}{\Im q_\Omega}
   =C\binom{\beta_1}{\beta_2}\quad\hbox{on all of }\Sigma,
 \qquad C\in GL(2,\mathbb R).
 \tag{2.1}
\]

### Proof, including the two delicate points

Necessity: Rellich and exterior unique continuation identify \(U_D=U_\Omega\) in \(G_\Omega\). Thus \(w=U_D|_A\) has zero trace on **both** walls and lies in \(K_A\otimes\mathbb C\). Its real and imaginary parts are independent. Indeed, a nonzero real combination vanishing in \(A\) would vanish throughout the connected \(G_D\). Outside a large disk it would be

\[
 a\cos(kd\cdot x)+b\sin(kd\cdot x)+O(|x|^{-1/2})=0.
 \tag{2.2}
\]

Along \(x=td\), the nonzero sinusoid cannot decay. This uses **decay** of the original scattered field's real and imaginary parts, not an assertion that its conjugate is outgoing. Expansion in the complete basis gives (2.1), with \(C\) invertible and the actual normal matching.

Sufficiency: form \(w=\sum_j(C_{1j}+iC_{2j})\phi_j\), and glue \(w\) in \(A\) to the actual \(U_\Omega\) in \(G_\Omega\). Zero values agree on \(\Sigma\). Their derivatives in the common material-normal direction agree by (2.1). Integration against a compact smooth test function, with annular/exterior outward normals opposite on \(\Sigma\), cancels the interface term. The glued field is \(H^1_{loc}(G_D)\), weakly solves the original homogeneous Helmholtz equation, has zero trace on \(\Gamma\), and equals \(p+s_\Omega\) near infinity. Exterior forward uniqueness identifies it with \(U_D\). Its inner source is consequently the actual \(q_D\), not free loading.

There is no division by a normal trace and no removal of a common zero. Neither direction assumes analyticity of either original wall. This proves only the standard endpoint equivalence. In particular, changing \(C\) at a fixed unmatched geometry does not change either actual far field.

## 3. First attack: real phases, the original atom, and the complete regular source

### 3.1 Proposed implication being tested

A tempting argument is: the two real annular modes give only smooth angular radiation, whereas the original input has the atom \(\delta_d\); therefore the full real normal pair cannot reproduce the original source. This must be tested against the actual layer formula, including its real singular part and its entire regular part. It is not enough to assign an incoming density to a formal real basis.

Write the outgoing single layer on a complete physical wall as

\[
 S=\mathcal Y+i\mathcal J,\qquad
 \mathcal Y f=-\frac14\int Y_0(k|x-y|)f(y)\,ds_y,
 \quad\mathcal Jf=\frac14\int J_0(k|x-y|)f(y)\,ds_y.
 \tag{3.1}
\]

The full \(Y_0\) term in (3.1) includes both its logarithmic part and its regular real remainder. Neither is discarded. The \(J_0\) term is entire in the observation point. For \(q_\Omega=a+ib\), (a,b) the actual real sources, the original zero extension gives \(S_\Sigma q_\Omega=p\) throughout \(\Omega\) and in the complete boundary trace. Therefore

\[
 \mathcal Y_\Sigma a-\mathcal J_\Sigma b=\cos(kd\cdot x),
 \qquad
 \mathcal Y_\Sigma b+\mathcal J_\Sigma a=\sin(kd\cdot x).
 \tag{3.2}
\]

In particular, the **actual** real-source potentials satisfy

\[
 S_\Sigma a=\cos(kd\cdot x)+\mathcal J_\Sigma b+i\mathcal J_\Sigma a,
 \quad
 S_\Sigma b=\sin(kd\cdot x)-\mathcal J_\Sigma a+i\mathcal J_\Sigma b
 \quad(x\in\Omega).
 \tag{3.3}
\]

The equivalent conjugate relation is

\[
 S_\Sigma\overline q_\Omega
      =\overline p+2i\mathcal J_\Sigma\overline q_\Omega.
 \tag{3.4}
\]

This is a calculation with the same two phases of the original solution, **not** a second physical illumination. In particular, conjugating the source does not give a new original outgoing solution with trace \(\overline p\); (3.4)'s last term is essential.

For the full source transform \(\widehat f(\theta)=\int_\Sigma e^{-ik\theta\cdot y}f(y)ds_y\), the elementary full-circle identity for \(J_0\) gives

\[
 \mathcal J_\Sigma f(x)=\frac1{8\pi}\int_{S^1}e^{ik\theta\cdot x}\widehat f(\theta)\,d\theta.
 \tag{3.5}
\]

Thus the regular term has an actual smooth angular density, while the cosine/sine terms in (3.3) retain the original atomic part. A local interior representation in (3.3) does not turn the globally outgoing (S a,S b) into entire smooth-density incoming solutions: crossing their source wall retains its normal jump. No global continuation through that source is proved or assumed.

### 3.2 The retained term exactly pays the positive radiation

Use (3.2) on the whole \(\Sigma\), multiply the second equality by \(a\), subtract \(b\) times the first, and integrate. The real symmetric \(Y_0\) kernel cancels by the logarithmically integrable bilinear pairing. Hence

\[
 \int_\Sigma(a\sin(kd\cdot y)-b\cos(kd\cdot y))ds
 =\int_\Sigma(a\mathcal J a+b\mathcal J b)ds
 =\frac{\|\widehat a\|_2^2+\|\widehat b\|_2^2}{8\pi}.
 \tag{3.6}
\]

The mixed integral \(\int\widehat a\overline{\widehat b}\,d\theta\) is real, since its physical kernel is the real \(J_0\). Consequently \(\|\widehat a+i\widehat b\|_2^2=\|\widehat a\|_2^2+\|\widehat b\|_2^2\). With \(F=-\widehat q\), (3.6) is exactly

\[
 \Im F(d)=\frac{\|F\|_2^2}{8\pi}>0.
 \tag{3.7}
\]

The strict inequality uses the original source: \(F=0\) would give \(s=0\) by Rellich, contradicting \(p=0\) on the nonempty wall. This is the ordinary optical theorem, not a new positive defect. The positivity in (3.6) is explicitly that of the \(J_0\) full-circle form at physical source points; it is **not** positivity of the full Hankel kernel, a mixed complex source point, or a signed reflection pair. Individual real-source forms can have resonant null directions; none is removed.

This supplies a direct failure test for deleting the regular term: its complete two-phase quadratic contribution is strictly positive for the actual single-plane source. Its deletion would falsely force the nonzero original scattered field to have zero radiation.

### 3.3 What the second complete wall adds, and what cancels

For any real \(\phi_j\in K_A\), extend it by zero both in \(D\) and outside \(\Omega\). Its distributional equation and representation are

\[
 (\Delta+k^2)\widetilde\phi_j
      =\alpha_j\delta_\Gamma-\beta_j\delta_\Sigma,
 \qquad
 \widetilde\phi_j=S_\Sigma\beta_j-S_\Gamma\alpha_j.
 \tag{3.8}
\]

The source signs follow either by the two material normals in §1 or direct Green integration. Since the compact extension is real, taking imaginary parts gives

\[
 \mathcal J_\Sigma\beta_j=\mathcal J_\Gamma\alpha_j
 \quad\text{on all of }\mathbb R^2.
 \tag{3.9}
\]

Equivalently the complete Fourier source transforms agree on \(S^1\). No finite-mode truncation or zero-extension-as-physical-field assertion is used.

If (2.1) holds, the same constant coefficients recover the actual inner \(q_D\) by the gluing proof. Applying them to (3.8)–(3.9) yields

\[
 \widetilde w=S_\Sigma q_\Omega-S_\Gamma q_D,
 \qquad
 \mathcal J_\Sigma(\Re q_\Omega)=\mathcal J_\Gamma(\Re q_D),\quad
 \mathcal J_\Sigma(\Im q_\Omega)=\mathcal J_\Gamma(\Im q_D).
 \tag{3.10}
\]

The two positive complete radiation quantities (3.6) on the two walls are equal, not opposite. Their difference is zero because the actual full source transforms agree. Rank two supplies a basis for (3.10) but does not set either side of (3.9) to zero.

**First failed line of attack 1:** replacing (3.3) by a smooth-incoming-only representation, or replacing (3.9) by zero, is unsupported. In fact deletion of the complete regular term conflicts with (3.6)–(3.7). The exact source atom has been used, but its resulting constraint is a paid source identity, not an incompatibility with an annular doublet. This attack is D diagnostic. It neither refutes nor constructs an original equal-data pair.

## 4. A different attack: finite common dilation with the original input fixed

The next calculation uses the full actual field away from the spectral point and an annular volume pairing. It is not a phase/winding argument and does not vary representation coefficients or prescribe a free density.

### 4.1 Same original physical input and exact scaling bookkeeping

Temporarily denote by \(U_j(\lambda),q_j(\lambda),F_j(\lambda)\) the actual forward solution for the *unscaled* \(D,\Omega\) at the bookkeeping parameter \(\lambda>0\), with plane \(e^{i\lambda d\cdot x}\). This notation is used only through the exact identity

\[
 U_{\rho D}(\rho x;k,d)=U_D(x;\lambda,d),\quad
 q_{\rho D}(\rho y;k,d)=\rho^{-1}q_D(y;\lambda,d),\quad
 F_{\rho D}(\theta;k,d)=F_D(\theta;\lambda,d),\quad\lambda=\rho k,
 \tag{4.1}
\]

and the corresponding identities for \(\Omega\). The \(ds\) Jacobian \(\rho\) cancels the normal factor \(\rho^{-1}\) in the full source formula. The far-field identity has **no extra square-root factor** in the project's normalization: both denominators after \(r=\rho|x|\) are \(\sqrt{8\pi\rho k|x|}\).

Accordingly every physical point of this trial is the pair \((\rho D,\rho\Omega)\) with the **same original fixed \(k,d,p\)**. The notation \(\lambda\) does not authorize or assume extra measured frequencies. Strict separation and smooth legal geometry persist under positive scaling. The common far field is allowed to move; no fixed-F assumption is imposed.

Assume, conditionally for this attack, that the pair matches at \(\lambda=k\). Set

\[
 w=U_D(k)|_A,quad w_\lambda=U_D(\lambda)|_A,quad
 T_\lambda=U_D(\lambda)|_\Sigma,quad
 R_\lambda=F_D(\lambda)-F_\Omega(\lambda),\quad
 M_0=\int_A|w|^2>0.
 \tag{4.2}
\]

Here \(T_k=R_k=0\), and \(w_\lambda\) is the actual complete field. Away from \(k\), it is not forced into \(K_A\), and all complementary modes are retained. Its inner trace remains zero. It can cross any interior eigenvalue without an artificial annular resolvent pole because it is obtained from the unique exterior problem for \(D\).

### 4.2 Exact outgoing boundary functional, including the original plane

For an outgoing \(v\) in \(G_\Omega\), trace \(f\) and far field \(F_v\) at the same \(\lambda\), Green's identity with \(\overline{U_\Omega(\lambda)}\) gives

\[
 \int_\Sigma f\,\overline{q_\Omega(\lambda)}ds
   =F_v(d)-\frac{i}{4\pi}\int_{S^1}F_v\overline{F_\Omega(\lambda)}d\theta
   =:\mathcal B_\lambda(F_v).
 \tag{4.3}
\]

For clarity about signs and constants: on the exterior truncated domain the inner normal is \(-\nu_\Omega\), and \(U_\Omega=0\), so the inner contribution of \(\overline U\partial_n v-v\partial_n\overline U\) is \(+f\overline q\). On the large circle, the plane part is \(-F_v(d)\) by its full Green representation, and the scattered part is \(i(4\pi)^{-1}\int F_v\overline F\). The circle sum plus the inner term vanishes. The coefficient-one plane is exactly responsible for the coefficient-one \(F_v(d)\) in (4.3). Dropping it would change the equation.

Use (4.3) with \(v=U_D(\lambda)-U_\Omega(\lambda)\) on the genuine common exterior. Its trace is \(T_\lambda\), its far field is \(R_\lambda\), and it is outgoing because the two original incident planes at that same bookkeeping parameter cancel. This is a mathematical comparison of the same original-input physical pair through (4.1), not another incident experiment.

### 4.3 Finite annular Green identity and the retained outer-source change

In \(A\),

\[
 (\Delta+k^2)w_\lambda=(k^2-\lambda^2)w_\lambda,
 \qquad(\Delta+k^2)\overline w=0.
 \tag{4.4}
\]

Green's identity has no inner-wall term: both traces vanish there. On \(\Sigma\), \(w=0\) and \(\partial_{\nu_\Omega}w=q_\Omega(k)\). Thus

\[
 \int_\Sigma T_\lambda\overline{q_\Omega(k)}ds
     =(\lambda^2-k^2)\int_A w_\lambda\overline w\,dx.
 \tag{4.5}
\]

The forcing in (4.4) is retained, rather than declaring \(w_\lambda\) an eigenfunction at \(k\). Combining (4.3) and (4.5) gives the exact finite relation

\[
 \boxed{\mathcal B_\lambda(R_\lambda)
  =(\lambda^2-k^2)\int_Aw_\lambda\overline w\,dx
   +\int_\Sigma T_\lambda
       \big(\overline{q_\Omega(\lambda)}-\overline{q_\Omega(k)}\big)ds.}
 \tag{4.6}
\]

Both complete actual sources enter: \(w_\lambda\) is the field of the inner material, and the second term is the actual moving outer forward source. Neither that term nor the annular volume is inferred from equality at the single original endpoint. This is not a source-free open-path identity or an arbitrary norm comparison. The whole regular Hankel tails are contained in the actual fields and in (4.3).

For instance, with \(\delta=\lambda-k\) and \(\delta>0\), its real part satisfies the **exact error bookkeeping**

\[
 \Re\mathcal B_\lambda(R_\lambda)\ge
 (\lambda^2-k^2)M_0
 -|\lambda^2-k^2|\,\|w_\lambda-w\|_{L^2(A)}\sqrt{M_0}
 -\|T_\lambda\|_{H^{1/2}(\Sigma)}
       \|q_\Omega(\lambda)-q_\Omega(k)\|_{H^{-1/2}(\Sigma)}.
 \tag{4.7}
\]

There is no uniform geometric bound claimed for either continuity constant. A narrow collar, high index, or source concentration is not suppressed. Equation (4.7) does not allow replacing the last product by zero on a finite step.

## 5. What the finite relation proves locally, and why that is not exclusion

For each fixed smooth material, the actual exterior solution and its trace/conormal depend \(C^1\) on positive \(\lambda\) near \(k\), in the indicated local Sobolev spaces, and the far field does so as a smooth angular function. A convenient justification retaining all resonances is the outgoing combined-layer formulation on the original wall. With a nonzero real coupling fixed independently of \(\lambda\), its kernel is \(C^1\) in \(\lambda\) as a Sobolev boundary operator: the logarithmic singular part and its differentiable smooth remainder are retained. The homogeneous exterior problem is unique; the interior impedance uniqueness used in the combined-layer jump argument follows by taking the imaginary part of its Green identity and then using zero Cauchy data. Consequently the Fredholm inverse remains bounded locally and the resolvent identity differentiates it. This argument uses the exterior problem, not inversion of the interior Dirichlet problem, so interior resonances are not excluded. It gives geometry-dependent local continuity, not a uniform inverse estimate or nonlinear construction radius.

It follows that the last product in (4.7) is \(O(\delta^2)\), and the changed mass term differs from \(M_0\) by \(O(\delta)\). Differentiating the exact (4.6), with \(R_k=T_k=0\), yields

\[
 \mathcal B_k(\partial_\lambda R_k)=2kM_0>0.
 \tag{5.1}
\]

In the original fixed-\(k\) physical scaling parameter of (4.1), this is

\[
 \boxed{\mathcal B_k\left(\left.\partial_\rho
   [F_{\rho D}(k)-F_{\rho\Omega}(k)]\right|_{\rho=1}\right)
       =2k^2\int_A|U_D(k)|^2dx>0.}
 \tag{5.2}
\]

The derivative of \(\mathcal B_\lambda\) contributes no extra term at the root because it is applied to \(R_k=0\). This does **not** justify dropping its change at finite \(\lambda\); that change is still in the exact left side of (4.6).

### Conditional conclusion and limitation

A hypothetical match is transverse to common dilation in this tested scalar direction. There is an object-dependent \(\epsilon>0\) for which the **same dilated pair** cannot match for \(0<|\rho-1|<\epsilon\). Also the nonzero full angular derivative gives a qualitative object-dependent local lower bound \(\|F_{\rho D}-F_{\rho\Omega}\|_2\ge c|\rho-1|\), after reducing \(\epsilon\). This last conclusion uses \(C^1\) convergence of the full far field in \(L^2\), not an unproved uniform bound of point evaluation by the \(L^2\) norm.

This is conditional behavior **at** a hypothetical equal-data pair. It neither rules out that pair nor produces a nearby physical root. There is no numerical value of \(c\) or \(\epsilon\), and none is used for continuation. The infinitesimal positive dilation balance is historically known here; it is not registered as a new configuration exclusion or as a new universal source estimate. The finite changed-source term in (4.6) is the point of the current accounting.

**First failed line of attack 2:** equality at \(\rho=1\) does not imply the left side of (5.2) is zero. A simple crossing of zero is consistent with (5.2). Nor does (4.6) give a finite-distance sign without controlling its complete changed-source term and complex mass. Finite fibres do not strengthen an isolated zero into absence of zeros. There is no original physical counterexample produced by this diagnosis.

### 5.3 Closing the finite identity with BOTH actual optical rows

There is an additional exact check on the proposed sign argument, using both original forward responses rather than a freely prescribed outgoing trace. Apply (3.7) separately to \(F_D(\lambda)=F_\Omega(\lambda)+R_\lambda\) and \(F_\Omega(\lambda)\). Subtraction, with the complete angular inner product linear in its first slot, gives

\[
 \Im R_\lambda(d)=\frac{2\Re(R_\lambda,F_\Omega(\lambda))
                                  +\|R_\lambda\|_2^2}{8\pi}.
 \tag{5.3}
\]

Thus (4.6) satisfies the **finite, exact physical-response closure**

\[
 \boxed{\frac{\|F_D(\lambda)-F_\Omega(\lambda)\|_2^2}{8\pi}
  =(\lambda^2-k^2)\Im\int_Aw_\lambda\overline w\,dx
    +\Im\int_\Sigma T_\lambda
          [\overline{q_\Omega(\lambda)}-\overline{q_\Omega(k)}]ds.}
 \tag{5.4}
\]

Both terms on the right belong to the same actual physical trial (4.1). This is not the replacement of a signed reflection pairing by a squared modulus: the squared modulus follows from subtracting the **two full actual optical identities**, with their full cross term in (5.3). The coefficient-one incoming term in (4.3) is needed for the cancellation. No cell source, one-wall datum or sampled Fourier coefficient can replace it.

One can independently check (5.4)'s sign directly in the annulus: the imaginary part of \(\int_\Sigma T_\lambda\overline{\partial_\nu w_\lambda}\) is zero by its real-\(\lambda\) energy identity and the zero inner trace. In the common exterior,
\(\partial_\nu w_\lambda=q_\Omega(\lambda)+\partial_\nu v_\lambda\), where \(v_\lambda=U_D(\lambda)-U_\Omega(\lambda)\). The outgoing normalization gives
\(\Im\int_\Sigma T_\lambda\overline{\partial_\nu v_\lambda}=-\|R_\lambda\|_2^2/(8\pi)\).
This recovers \(\Im\int T_\lambda\overline{q_\Omega(\lambda)}=\|R_\lambda\|_2^2/(8\pi)\), hence (5.4) through (4.5). It also checks that no hidden positive/negative wall sign was chosen to force a contradiction.

This supplies a precise obstruction to a further attempted simplification. For a sufficiently small nonzero physical dilation, (5.2) implies \(R_\lambda\ne0\), so the sum on the right of (5.4) is strictly positive. It is impossible to declare **both** its complex mass and its changed-source integral real. An appeal to selfadjointness of the annular Dirichlet operator does not justify that declaration: \(w_\lambda\) has the nonzero outer trace \(T_\lambda\), and is not in its homogeneous Dirichlet domain. The body forcing and boundary change carry the required phase.

Equation (5.4) is a personally recombined finite identity, not a new independent optical theorem or a class exclusion. It quantifies exactly where an attempted positive-mass contradiction is compensated. Without independent bounds on the two complete actual terms, it gives neither a contracting construction nor a nonzero residual at the hypothetical base root. The original spectral detuning, source transport and whole physical response have all survived.

## 6. Full rank-two interpretation without an off-root two-mode truncation

For each real basis function in (1.2), the same annular Green calculation, now bilinear, gives

\[
 \int_\Sigma T_\lambda\beta_jds
     =(\lambda^2-k^2)\int_Aw_\lambda\phi_jdx,\qquad j=1,2.
 \tag{6.1}
\]

At the matched point let \(w=\sum_j c_j\phi_j\), where \(c_j=C_{1j}+iC_{2j}\). Then

\[
 \int_\Sigma(\partial_\lambda T_k)\beta_jds=2kc_j,
 \quad
 \left[\int_\Sigma
 \binom{\Re\partial_\lambda T_k}{\Im\partial_\lambda T_k}
       (\beta_1,\beta_2)ds\right]=2kC.
 \tag{6.2}
\]

This two-by-two moment matrix is invertible because the original two phases are independent. Summing (6.2) against \(\overline c_j\) recovers (5.1), since \(q_\Omega(k)=\sum c_j\beta_j\) and \(M_0=\sum|c_j|^2\).

Importantly, (6.1) uses the actual \(w_\lambda\) and **does not assert** that it belongs to the two-dimensional old kernel off root. If one forces \(w_\lambda=\sum c_j(\lambda)\phi_j\) with zero outer trace, (6.1) would instead force every coefficient to vanish when \(\lambda^2\ne k^2\). That is the failure of that particular constrained representation, not a statement about the actual exterior solution. No extra incoming column, finite-dimensional physical control or universal source inverse has been obtained.

At higher multiplicity, (6.1) holds for all basis elements and the real coefficient matrix is \(2\times m\); (6.2)'s invertibility is not asserted. Thus nothing here reduces general N2 to N2[2].

## 7. Compatibility with the retained off-root body/source interface

For comparison with R015_MAIN004, let an arbitrary augmented annular field \(w_a\) have zero trace on both walls and agree with \(U_\Omega\) in value on the outer wall, but allow

\[
 f=(\Delta+k^2)w_a\text{ in }A,\qquad
 e=\partial_{\nu_\Omega}w_a-q_\Omega\text{ on }\Sigma.
 \tag{7.1}
\]

Glue it to the actual \(U_\Omega\) outside. Its distributional source in \(G_D\) is \(f-e\delta_\Sigma\), since the derivative jump is outer minus inner. Subtract the actual \(U_D\). If \(\mathcal R_D^{vol}\) and \(\mathcal R_D^{surf}\) solve the outgoing zero-\(\Gamma\) problems with the indicated **positive** distributional sources under \(\Delta+k^2\), the exact far-field difference is

\[
 F_D-F_\Omega=-\mathcal R_D^{vol,\infty}f
                      +\mathcal R_D^{surf,\infty}e.
 \tag{7.2}
\]

Changing the annular representation while leaving the two geometries fixed redistributes these two terms and leaves their sum unchanged. In (4.4) the actual spectral detuning has a body term; forcing it into a homogeneous old kernel would erase exactly this contribution. Products \(ph\), if introduced in a later calculation, likewise retain their full \(\Delta+k^2\) product forcing; none is set to zero here. The sign convention in this draft is always the positive physical operator, with \((\Delta+k^2)\Phi=-\delta\).

Equations (7.1)–(7.2) are a reconstructed warning, not a fresh nonlinear realization scheme. They retain all annular resonances and the full physical response; they do not equate a probe norm, coefficient change or source-distance derivative with far-field improvement.

## 8. What is new in this stage, and the first open arrow

| Item | Actual content | Evidence / effect on target |
|---|---|---|
| (2.1) | Full weak-space GL2 endpoint equivalence; actual inner source recovered | Standard entry, reconstructed; no new exclusion |
| (3.2)–(3.10) | Exact real-source/atom calculation on the two complete walls; the entire \(J_0\) term carries the optical radiation and agrees across the annulus | Author diagnostic; no atomic-input nonmembership follows |
| (4.6)–(4.7) | Exact finite common-dilation response with both actual fields and the changed outer-source term | Author full-source accounting; no paid finite-step nonlinear realization |
| (5.4) | Full physical far-field norm equals the retained imaginary mass/source budget on that finite trial | Author cross-connection of two actual optical rows and annular Green; no independent mismatch estimate |
| (5.2), (6.2) | Conditional strictly nonzero dilation derivative, with the complete rank-two phase moments | Reconstructed known-type dilation obstruction to a persistent matched path, not an individual matched pair |
| (7.2) | Exact retained body/normal source cancellation | Reconstructed R015 author interface, not a new inverse |

**One first open terminal arrow:** the original whole-wall source relation (2.1), with its complete regular continuation (3.3) and actual inner source (3.10), has not been shown impossible or realized at a legal distinct endpoint. The two attempted routes reach specific paid balances rather than such an implication: the regular term is nonzero and required, and an isolated zero is consistent with the dilation derivative. No sign, degree, finite-rank assertion or local continuity in this draft bridges that arrow.

This is more precise than assuming that a new source theorem is automatically available: the actual false substitutions are recorded in §§3.3 and 5, and the finite unestimated term is explicitly the last integral in (4.6). It would be circular to estimate that term by assuming matching persists, or to prescribe the two \(q\)'s independently.

## 9. Single next decision and branch coverage

**Next decision: freeze this first draft for the scheduled independent-draft exchange; drop these two calculations as standalone exclusion/construction mechanisms.** At the next personally executed confluence, test any proposed P/C source or geometry input against the exact retained terms (3.3), (3.10), (4.6), (5.4), and (7.2). In particular, a purported pure-atom obstruction must account for the nonzero regular \(J_0\) contribution, and a proposed finite physical dilation/correction must recompute the changed actual outer source and the entire inner field. No current P/C/R draft has been supplied or assessed here. This decision returns a stage checkpoint; it neither closes R017 nor prescribes a new seed or an unsupported inverse task.

* N2[2]: UNPROVED; no matched rank-two pair excluded and no matching geometry constructed.
* U / original CB2D: UNPROVED.
* B: NOT CONSTRUCTED.
* Certified near-root: NONE; no finite nonlinear physical step is certified.
* General N2, X2, X0 and M: UNPROVED, no extension from the strict nested calculation. Hidden X2 fields are not identified.
* New classification: D (diagnostics and conditional exact identities). U, B, N and P are not claimed; neither a complete branch nor a certified near-root is obtained.
* Historical scopes: R005 C remains its earlier same-source/same-S/original-mu audited witness; R007/R008/R010/R011/R013 conclusions retain exactly their old scopes. No old source-event execution gap is repaired. R009/R012 default routes and R016 cyclic construction family stay frozen.

## 10. Reproducibility and evidence limits

All computations in this file are analytic. They can be checked from the normal signs in §1, \((\Delta+k^2)\Phi=-\delta\), the full \(J_0\) circle integral, and Green's identity on the actual annulus and exterior. There is no numerical cutoff, residual certificate, sampled wall, manufactured density, new physical incidence or raw computation run. The original complete statement remains the immutable input file; this partial draft is not a shortened replacement blueprint.

READ_LEDGER_001.json records actual full/partial reads and their byte hashes; the manifest binds this new packet only. Hash equality is not proof acceptance. No memory/search tool, evaluator, verifier, Lean process, role, control operation or publication was invoked for this stage. Missing historical native persistence and the R016 EPERM replay gap remain missing. No independent mathematical review of this draft has yet occurred.
