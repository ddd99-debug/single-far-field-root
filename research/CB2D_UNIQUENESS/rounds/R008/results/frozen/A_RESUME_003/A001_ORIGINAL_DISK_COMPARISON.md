# R008 A001: a lower comparison on the ORIGINAL disk for a continued mixed collar

RH_MODE = RETHLAS_ONLY. Role A: independent author, not final auditor or root adjudicator.
History visibility: the task packet and specifically supplied mathematical references inside this workspace.
Requested model/effort: gpt-6-astra/ultra. Independently exposed backend identity: UNKNOWN.
This is new author mathematics. No new model, subagent, verifier, Goal, or Git operation was used.

## 1. Frozen hypotheses and exact dependency boundary

Fix the original k>0 and d in S^1 before the obstacles, with p(x)=exp(ik d.x) of coefficient one. Assume conditionally the original strictly nested equal-data pair D_- compactly contained in D_+. All walls, both original phases, actual densities q_-,q_+, the complete source remainders, resonant eigenspaces, and the actual logarithmic lift remain present. This assumption is a conditional N2 setting, not a reduction of every original pair to nesting.

Use the SAME inner-source component S, its normalization, its canonical logarithm R, and its original disk covering pi:Delta_disk -> S with pi(0)=s0 on the physical outer-wall oval. The angular probability mu is normalized Lebesgue measure on this disk, pushed to its finite actual lifted arrivals. We never replace mu by a cap measure. Let z0=z(s0), G=C\cl(D_-), and G* its conjugate.

The exact bearing sources read in full are:

- R002 M_GLOBAL_LOG_LIFT_004 and GLOBAL_PRODUCT_SOURCE_GROWTH_002: the actual S, two complete zero equations, properness over ambient-fluid compacts only, and the actual logarithm.
- R003 M_ANGULAR_ARRIVALS_001 and M_MIXED_COLLAR_004: finite angular limits, at least one source coordinate, and the unique same-component regular mixed graph.
- R007 B_002/B002_SOURCE_REGULARITY_ATTACK.md, SHA256 8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb, and its actual R1_B_CONTINUATION_003/FIRST_REPORT_003.md, SHA256 5212ac0afebc8c29d07b9691478529676409fb36e4458d7863d34e5ded11bc4b: full-history continuation at Delta_det !=0, with its exact local scope.

At a z-source collar write b(s)=gamma(s), tau=b'(s), w=phi(z), and

    A_w=(U_q)_w, B_w=(U_barq)_w,
    Delta_det=q B_w-bar(q) A_w.

These derivatives belong to the full arriving fields on their actual sheet. B002 establishes that a point where Delta_det !=0 has an analytic original wall arc and an analytic continuation of this same graph. It also retains the continued endpoint integral and every actual period. Its R1 report does not assert a zero-mass conclusion. We use only its exact local theorem, not its acceptance label as a substitute for its proof.

R005 C remains the old statement mu(Mixed)>0 for this same source/S/mu, at its original AUDIT_FINDING_ONLY scope. It does not say all corners have zero mass. The comparison below does not need the C conclusion as a premise.

## 2. Proposition: an actual collar has a positive original-mu lower bound

### Statement

Choose a sufficiently small continued regular z-source collar with Delta_det !=0 throughout its source edge. Use the analytic wall coordinate supplied by B002, scaled and oriented so its genuine exterior cap is

    H={u: |u|<1, Im u>0},

with the source edge (-1,1). Let j:H -> S be the corresponding original graph embedding. Thus its other characteristic coordinate stays in a compact subset of G*, and its actual R is fixed by this graph. Choose 0<h<1, x=j(ih), and any disk lift a with pi(a)=x. Set

    c_a=(1-|a|)/(1+|a|)>0,
    k_h(t)=(h/pi)[1/(t^2+h^2)-1/(1+h^2 t^2)],  -1<t<1.       (2.1)

Let E_C be the original angular arrivals into this source edge with this local normalized branch and actual sheet. Let nu_C be their pushforward under t=chi(z_b). Then, as measures on every compact subinterval of (-1,1),

    d nu_C(t) >= c_a k_h(t) dt.                               (2.2)

In particular every nonempty open subarc of this source edge has strictly positive ORIGINAL mu mass. The reflected w-source statement follows with coordinates exchanged.

### Proof of the local kernel

The map v=-(u+1/u) takes H conformally onto the upper half-plane: its imaginary part is Im(u)(|u|^{-2}-1)>0; if two points have equal images, their product is one, impossible inside the unit disk unless they coincide. The quadratic inverse gives surjectivity. The point ih maps to i(h^{-1}-h). Pulling back the elementary upper-half-plane Poisson density gives

    [(h^{-1}-h)/pi] (t^{-2}-1)
       /[(t+t^{-1})^2+(h^{-1}-h)^2]
      = k_h(t).

The apparent singularity at t=0 is removable. Formula (2.1) is strictly positive because

    (1+h^2 t^2)-(t^2+h^2)=(1-h^2)(1-t^2)>0.

The semicircle is the remaining boundary of H. It is an artificial exit and will receive zero test data, not be deleted from a probability law.

### Proof on the original S and original disk

Take a smooth nonnegative beta compactly supported in (-1,1). Let v_beta be the bounded harmonic function on H equal to beta on its diameter and zero on its semicircle, constructed by the displayed conformal map and Poisson formula. Extend v_beta through j to this collar of S, and set it to zero on the rest of S. Denote the result by V_beta.

V_beta is bounded, nonnegative, and subharmonic on S. In the cap it is harmonic. At a smooth artificial boundary it has zero value and outward derivative <=0, since its interior values are nonnegative. Distributional integration by parts gives the interface contribution -partial_n v_beta >=0 to its Laplacian. The endpoints where the semicircle meets the source are outside S; beta vanishes near them. Thus there is no omitted interior junction term. This verifies the sign needed for the zero extension.

At almost every original disk angle, all z,w,R limits are finite. On E_C, the boundary limit of V_beta composed with pi is beta(t). Elsewhere it is zero, apart from harmless edge endpoints where beta is already zero. Here is why this does not assume a new prime-end parametrization. On a smaller source graph chart the fixed R003 detector has nonzero w derivative. Every nearby actual S point lies on that unique graph; the finite R limit fixes the same integer on a late connected tail. Hence a tail with this lifted endpoint eventually lies in the chosen collar. If the endpoint lies away from its closed support, V_beta tends to zero. At the artificial edge V_beta is continuously zero. No path is allowed to switch normalization branches or reset its sheet.

For r>|a| the disk subharmonic comparison gives

    V_beta(x) <= integral P_(a/r)(theta) V_beta(pi(r e^{i theta})) dm(theta).

The function is bounded and has the just described angular trace. Dominated convergence as r increases to one yields

    integral k_h(t) beta(t)dt
      <= integral_(E_C) P_a(theta) beta(t(theta)) dm(theta)
      <= c_a^{-1} integral beta(t)d nu_C(t),                (2.3)

because P_a <=(1+|a|)/(1-|a|). Approximation of nonnegative continuous compactly supported tests gives (2.2), then the Borel-measure inequality. This proof used the original disk at every step; no optional stopping, exhausted-cover identification, or extended-surface probability is assumed.

## 3. Upper comparison and the exact failed first attack

For nonnegative continuous beta_0 on the full original inner wall, let H_beta0 be its bounded exterior harmonic extension. The old bounded-Dirichlet construction is reproduced in R003 A_BOUNDARY_MEASURE_001; on the ORIGINAL angular disk its pullback has the exact bounded harmonic mean. Thus

    integral_(z_b in Gamma_-) beta_0(z_b)dmu
       <= H_beta0(z0)=integral beta_0 d omega_G^{z0}.        (3.1)

In fact the retained complementary term is exactly

    omega_G^{z0}(beta_0)
      -integral_(z_b in Gamma_-) beta_0(z_b)dmu
       = integral_(z_b in G) H_beta0(z_b)dmu.               (3.2)

The right side consists of the w-source mixed arrivals; corners are already counted on the left. No statement about the conditional law on E_C replaces this identity.

The attempted implication was

    local analytic continuation at Delta_det !=0
          ==> mu(E_C)=0.                                 (FAIL-1)

Under the stated collar hypotheses (2.2) gives the opposite conditional consequence: an existing collar has positive mass. This is an exact obstruction to that implication, not a constructed equal-data obstacle counterexample. We have not established existence of any hypothetical pair. What the calculation proves is that a global exclusion of this arrival class must exclude the actual collars themselves, or produce an additional contradiction with their source data. Merely attaching their analytic continuations cannot do it.

Conversely if positive original mass lies in this regular Delta_det !=0 class, at least one such collar exists. The available graph charts admit a countable subcover. Consequently, within the stated regular class, absence of all these collars and zero original-mu mass are equivalent. This says nothing about singular Delta_det=0 contacts or nonregular ends.

## 4. Returns, cuts, layers, and scope

The comparison counts all original disk lifts which arrive at the specified normalized collar; it is not a first-visit distribution. Returns elsewhere on S are included in the original disk Poisson integral. Artificial cap exits remain in the zero-extension comparison with their correct sign. Changing a cap or lift changes c_a; no uniform lower bound across infinitely many collars, sheets, or shrinking Delta_det is asserted.

The proof does not continue the zero interior source integral as the physical field. On the arriving source chart the full histories remain

    F_s=Xcal_0-i A_s/2+i n B_wall/2,
    A_s=int_s^T J((z-b(r))(w-bar b(r))) (q,bar q)(r)dr.

All original regular terms are in Xcal_0. Delta_det !=0 applies to these full histories, with det D_field F=-i Delta_det/(2tau), not to a truncated source symbol. Cut changes require their actual reference/arc/integer transition; (2.2) never changes any of them.

First open arrow toward the selected target class: the complete original two-wall source equations contradict existence of these actual regular Delta_det !=0 collars, while retaining every other source/end contribution. No line above proves that arrow.

Reproduction: check the explicit half-disk kernel, the outward-derivative sign of the zero extension, the same-graph/same-sheet angular limit, and the original-disk Poisson bound (2.3). There is no numerical claim and no independent audit of this new note.
