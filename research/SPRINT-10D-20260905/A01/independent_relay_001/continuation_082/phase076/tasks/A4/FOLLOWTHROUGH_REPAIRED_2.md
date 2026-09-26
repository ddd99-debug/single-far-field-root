# Complete-component switches and hidden-pocket Cauchy matching

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Repaired bounded follow-through after the A4 theorem. This second repaired version adds the independently requested E-preservation qualifier after Section 2 and corrects the Section 3 phrase to "not automatically zero"; the frozen FOLLOWTHROUGH.md and first repair are preserved. Author-side complete scoped arguments, no verifier call. Original alternatives A/B remain unresolved.

## 1. Exact setting and dependencies

Keep the original fixed k,d, unit plane, two distinct actual same-data admissible obstacles D1,D2, their fields Uj, connected exteriors Gj, and unbounded common exterior E. Let Wj denote the actual total field extended by zero into Dj. All statements about a candidate field below mean equality with the **whole zero extension** of an actual physical field of an admissible candidate A; they are stronger hypotheses than agreement only near infinity.

Use exactly phase075 B4 PROOF plus CARRYING_FOUNDATIONS for bounded global components, their zero extensions, finiteness, true-domain continuation, and original-wall regularity. Use phase033 P, exposed-contact proof and new-topology Sections 3-4, only for the already-proved exposed-component/recombination structure. The original phase033 cluster construction is not reproved or counted as new. PROOF_REPAIRED.md gives exposed-wall preservation under nested filling; its independent R_GEOMETRY finding is not a service verdict.

## 2. Signed reweighting of one field reduces exactly to erasure

**Theorem.** Let V1,...,Vm be finitely many distinct bounded global components of {U2!=0} in G2, and wi=1_Vi U2, extended by zero. For complex constants ci put

    F=W2+sum_i (ci-1) wi.

Suppose F is the zero extension of the physical unit-plane field of an admissible obstacle A. Then every ci belongs to {0,1}, D2 subset A, and

    A=int K0,  closure(A)=K0,
    K0=closure(D2) union union_{ci=0} closure(Vi).

Consequently R3 minus K0 must be connected. An unselected nonzero pocket cannot simply be swallowed without changing this ansatz. No negative or genuinely complex coefficient survives this physical whole-field ansatz. Applying the earlier exposed-collar obstruction additionally requires preservation of E, as specified below.

**Proof.** All fields have continuous representatives, so equality almost everywhere would give pointwise equality. F vanishes on the open old solid D2. If D2 met G_A, U_A would vanish on a nonempty exterior open set and hence on its connected exterior, contradicting its unit-plane behavior. Thus D2 subset closure(A), and regular openness gives D2 subset A. Therefore G_A subset G2. F=W2 near infinity. True-domain analytic continuation on connected G_A gives U_A=U2 everywhere on G_A.

On Vi, F=ci U2 and U2 never vanishes. If ci is nonzero, F is nonzero at every point of Vi, so Vi lies in G_A; the preceding identity forces ci=1. If ci=0, the same open-zero argument gives Vi subset A. This proves the Boolean coefficient claim and K0 subset closure(A), hence int K0 subset A.

If an open ball lay in A outside K0, F would equal U2 throughout that ball (all surviving coefficients are one and the ball is outside closure(D2)). It would also be zero there, contradicting continuation of U2. Thus A subset K0, and openness gives A subset int K0. Therefore A=int K0. Since K0 is the closure of the open union D2 union the erased components, it is regular closed, so closure(A)=K0. Its exterior must be connected by admissibility. QED.

This is stronger than a regular-interface jump test: it allows rough component boundaries and no interface partition. The surviving operation is precisely material erasure.

**Additional hypothesis for the A4 collar application.** Assume E subset G_A. A sufficient condition is that EVERY erased component (each Vi with ci=0) is contained in Omega2=G2 minus closure(E). Indeed its closure is then disjoint from the open set E, as is closure(D2), so E is disjoint from K0. Since G_A=R3 minus K0 by the theorem, E remains in G_A. Under this explicit additional hypothesis, if the erased set contains the exposed-wall collar from A4, the repaired preservation theorem forbids its smooth legality. The unrestricted Boolean theorem above remains valid for arbitrary bounded global components; it does not by itself ensure E preservation. If another erased component lies in E, this particular collar application is not justified and no such exclusion is claimed.

## 3. The full two-field switch succeeds exactly at the original endpoints

Put Omega_j=Gj minus closure(E), and let V_{j,r} run over ALL its nonzero components. B4 gives a finite list for each j, possibly empty. Set w_{j,r}=1_Vjr Uj and Sj=sum_r w_{j,r}.

Let W_E equal the common actual field on E and zero elsewhere. All original and comparison-boundary zero traces are retained. Pointwise, or equivalently as locally H1 fields,

    Wj=W_E+Sj,
    W1-W2=S1-S2,
    W1=W2+sum_r w_{1,r}-sum_r w_{2,r}.                 (1)

**Proof.** In Omega_j the sum is exactly Uj because the global components cover its nonzero set. On E the actual fields agree. Any remaining point of Gj lies on boundary(E), where the continuous comparison trace is zero; inside Dj every term is zero. These cases prove the identity. H1 membership follows from the component extensions and finite sum, or from W_E=Wj-Sj. QED.

Equation (1) is an executed exact repair: switching the TWO complete component families recovers the original D1 field, including every hidden common-fluid pocket. On such a pocket H the compact difference is **U1-U2**, not automatically zero. It may be zero if the actual branches agree there; no such equality or nonvanishing is inferred from the far-field data. No new physical pair is constructed: the identity assumes the original pair and explains why a blanket signed-switch impossibility would be wrong.

The complete distributional source is

    (Delta+k^2)(S1-S2)=h1 delta_Gamma1-h2 delta_Gamma2, (2)

with each whole original wall and actual outward derivative retained. Coincident pieces cancel only where their full signed densities actually cancel. Formula (2) does not delete a buried wall.

## 4. Nontrivial constant mixing of the two full fields is impossible

**Theorem.** Under the distinct original-pair hypotheses, let a,b be complex constants with a+b=1. If

    F=a W1+b W2

is the whole zero extension of the physical field of any original-admissible obstacle A, then a=0 or b=0. Thus this family contains only the two original physical endpoints.

**Exposed exclusive patch.** The exact phase033 structure supplies a relatively open patch P of one original wall, say Gamma1, which lies in G2 and is incident to E. Indeed if the exposed transverse set T is nonempty, its local positive-quadrant chart supplies an exclusive exposed patch arbitrarily near a seam. If T is empty, phase033 decomposes the union into complete outer clusters, with each noncommon cluster's inner obstacles at positive distance from its outer wall. Distinctness forces a noncommon cluster; its outer wall is such a P. If all clusters were common, D1=D2. This uses neither hidden-pocket field equality nor any restriction on the number of original components.

**Proof.** Assume a and b are both nonzero. On the exterior half-collar of P, U1=U2 and F=U2. U2 is a true analytic field on a whole neighborhood of P because P is separated from D2. Its zero trace on P follows by approaching from E. There is some point of P where h=partial_nu1 U2=partial_nu1 U1 is nonzero: otherwise U1 would have zero whole Cauchy data on an open physical-wall patch and vanish identically by local zero extension and continuation.

Shrink to a tubular patch with h bounded away from zero. On both sides U2=t h+O(t²), using signed distance t with t>0 outside D1, so U2 is nonzero in both punctured collars. For t>0, F=U2; for t<0, W1=0 and F=b U2. Because b is nonzero, F is nonzero in both collars.

The central patch cannot lie inside A, and cannot be its boundary: a one-sided smooth boundary would put an open material half-neighborhood on one side, where the whole zero extension must vanish. Hence the central point lies in G_A, where F must be smooth and solve Helmholtz. But its same-oriented normal derivatives are h on the positive side and b h on the negative side. Their jump is (1-b)h=a h, nonzero. This contradicts smoothness (equivalently it produces a genuine monopole layer in the fluid). QED.

The argument uses one EXPOSED exclusive patch. It therefore survives arbitrary cancellations on coincident buried walls. It does not exclude the original endpoints, and it does not exclude the spatially different cluster choices already constructed by phase033. In component form, this only excludes the constant choice W_E+aS1+bS2 when a,b are both nonzero.

## 5. The exact first hidden-pocket matching equation

Let H be a bounded connected component of G1 intersect G2. No equality or proportionality of U1 and U2 on H is assumed. Write

    delta_H=U1-U2 on H.

Both terms solve Helmholtz there. On any open boundary patch P1 subset Gamma1 intersect G2 of H, using the outward obstacle normal nu1,

    delta_H|P1=-U2|P1,
    partial_nu1 delta_H=h1-partial_nu1 U2.             (3)

Similarly on P2 subset Gamma2 intersect G1,

    delta_H|P2=U1|P2,
    partial_nu2 delta_H=partial_nu2 U1-h2.             (4)

These are genuine actual-field identities, and the displayed Dirichlet traces need not be zero. Delta_H is not granted H01(H), an eigenfunction interpretation, or outgoing behavior in this bounded pocket.

Suppose a smooth interior interface S in H carries a proposed switch F_minus=a_minus U1+b_minus U2 to F_plus=a_plus U1+b_plus U2, with the same chosen normal n from minus to plus. Put v=(a_plus-a_minus)U1+(b_plus-b_minus)U2. Exact integration by parts gives the seam distribution, for compactly supported tests phi,

    <(Delta+k²)F,phi>_seam
      = integral_S (partial_n v) phi - v partial_n phi. (5)

Here partial_n v is the ordinary derivative of the globally defined analytic combination v, not another jump. Vanishing of this distribution is equivalent to BOTH

    v|S=0,               partial_n v|S=0.             (6)

The two trace tests are independent by prescribing a smooth test function's value and normal derivative on S. Cauchy uniqueness makes (6) equivalent to v=0 throughout H. In particular a pure unit-branch switch U2 to U1 has the first exact matching condition

    delta_H|S=0 and partial_n delta_H|S=0
    <=> delta_H=0 on H.                              (7)

Equal far fields establish (7) on E only, not on H.

## 6. Complete-component coefficient rigidity, with no regular seam assumption

Define the constant relation space

    R_H={(alpha,beta) in C² : alpha U1+beta U2=0 on H}.

Its dimension is zero or one: neither actual Uj can vanish on an open subset of its connected Gj. Consider any admissible candidate A and one connected component C of H intersect G_A. Suppose its actual field is represented on nonempty open subregions of C by constant coefficient combinations aU1+bU2. Then the coefficient class (a,b) modulo R_H is the SAME on every such subregion.

**Proof.** Choose one subregion and its combination v. Both U_A and v solve Helmholtz throughout C, so their equality propagates on connected C. Equality with another combination on another nonempty open subset implies their difference vanishes on an open subset of H and hence throughout H. This is exactly membership of the coefficient difference in R_H. QED.

Thus splitting H by rough zero sets or relabelling complete nonzero components does not bypass full matching as long as the retained fluid remains connected across those pieces. If R_H=0, the coefficient vector itself is fixed. If U2=lambda U1, the invariant is a+lambda b. The argument does not assume the pocket is smooth, or that the zero set consists of regular surfaces.

Here is the concrete two-mouth attempted repair. Retain a connected fluid C in H and open a P1-type old wall into the region where the installed field is the true unit branch U2. If the H-side field is aU1+bU2, full Cauchy matching across P1 requires

    (b-1)U2|P1=0,
    a h1+(b-1)partial_nu1 U2=0,
    equivalently (a,b-1) in R_H.                      (8)

Opening a P2-type wall into a region carrying the true unit branch U1 similarly requires

    (a-1,b) in R_H.                                  (9)

If both mouths meet the same retained connected C, the coefficient-class theorem and subtraction of (8),(9) give (1,-1) in R_H. Therefore U1=U2 on the WHOLE hidden pocket is necessary. For independent fields (8) forces (a,b)=(0,1), while (9) forces (1,0): the attempted repair is inconsistent. For proportional U2=lambda U1, the equations are a+lambda b=lambda and a+lambda b=1; they are inconsistent unless lambda=1. This treats, rather than suppresses, the proportional exception.

This does not exclude D1: its pocket carries U1 and it keeps the Gamma1-type wall instead of opening BOTH mouth types. D2 is the other endpoint. A new physical zero wall separating the two mouths would also evade the connected-C antecedent, but would require precisely the complete new smooth Cauchy-compatible wall not constructed here.

## 7. Exact executed tests and preserved failed extensions

followthrough_test.py uses exact rational row reduction to execute the two-mouth equations in the independent case, the equal-field exception, and proportional factors -1 and 2. It also checks the local derivative-jump identity for b in {-1,0,1/2,1,2}. The local Helmholtz fixture is sin(x) on one side and b sin(x) on the other: its same-oriented derivative jump is exactly 1-b. Both collars are nonzero for b!=0; the only source-free fluid value is b=1. The value b=0 is an endpoint material wall, not an interior-fluid match. This fixture is a local source test only, not a physical obstacle pair.

The first rejected extension was to treat signed one-field reweighting as a new geometric operation; Section 2 proves it reduces to erasure, including all connectivity costs. The second was to forbid every two-field switch; equation (1) exactly realizes the original endpoint and refutes that proposed blanket prohibition under the pair premise. The third was to use zero boundary values for delta_H; equations (3)-(4) show the missing traces. The fourth was to allow two different constant pocket loadings through one connected fluid piece; the quotient-rigidity proof and exact mouth equations close that attempted repair, with the equal-field exception retained.

No numerical scattering field was guessed, and no finite-mode matching is substituted for the full equations. The finite row reduction checks exact coefficient identities whose function-level justification is analytic continuation, not a truncated approximation.

## 8. Terminal effect and first remaining physical implication

The executed repairs now have exact outcomes: one-field sign changes give no escape from filling; the complete two-field switch gives the original endpoint; nontrivial full constant mixtures are impossible; and a hidden-pocket two-mouth hybrid needs exact whole-pocket equality or a new separating physical wall. Complete old-wall sources and inaccessible pockets remain present.

Exactly one first open arrow remains: realize or exclude a spatial complete-component switch that supplies its entire new smooth zero boundary and satisfies the true hidden-pocket Cauchy equations. The original nonnested pair itself is not excluded. A concrete next executable target is a proposed spatial selection whose retained pocket has two unit-branch mouths: compute/prove delta_H on that actual pocket, or explicitly construct the complete new separator; changing coefficient signs alone is now ruled out.

## Final scoped statement

Under the original actual same-data pair hypothesis: (i) finite constant reweighting of one field's whole bounded global nonzero components can be physical only with coefficients zero or one and a connected complement of the resulting whole material set; (ii) the two complete component families exactly recover the other original endpoint; (iii) a constant full-field combination aW1+bW2 with a+b=1 is physical only at an endpoint; and (iv) any constant-combination repair on a retained connected portion of a hidden common-fluid pocket has a fixed coefficient class modulo the actual global relation space R_H. Opening both unit-branch mouth types requires U1=U2 on that whole pocket. These are scoped construction constraints, not original uniqueness or a constructed original pair.
