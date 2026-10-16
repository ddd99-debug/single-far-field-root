# Actual characteristic branch transitions and the hidden-component cocycle

R002 X2 author calculation. RH_MODE=RETHLAS_ONLY. This is a complete diagnostic of the proposed cocycle route, not a complete switching-graph exclusion. Terminal verdict: CHECKPOINT.

## 1. Exact setting, dependencies, and statement

Keep the original coefficient-one plane p=exp(ik d dot x), k>0, and both original actual sources q_j ds on their entire smooth Jordan walls. Use precisely the characteristic split A_j,B_j of ACTUAL_SOURCE_HARDY_SPLIT_001.md, with Phi=(i/4)H_0^(1) and the material-to-fluid q_j. Every source integral below uses these actual densities.

Let Hcal denote the vector space of entire Helmholtz waves represented against exp(ik omega(beta) dot x) by periodic entire angular densities whose Fourier coefficients obey C B^|m|/|m|! for some C,B. Its constants may depend on the wave. The full proof of M_INTRINSIC_HARDY_SOURCE_CLASS_011.md was read: it proves that this class is unchanged by physical center shifts, that [P_+] is a nonzero center-independent class, and that a finite sum of individual interior A branches is in Hcal exactly when the sum of their coefficients is zero. The parent theorem does not identify any interior and exterior branches.

The results proved here are:

1. A fixed compact source arc, including any bounded integer source-branch weighting, gives an Hcal wave through its R=J_0 kernel. But crossing an analytic source arc gives an additional MOVING-ENDPOINT R integral. Being an R integral does not make that term an Hcal wave.

2. For EVERY one of the actual obstacles, its exterior A branch minus its entire interior A extension cannot agree with an Hcal wave on any open exterior chart. This follows directly from the unit plane wave and characteristic-axis growth. It needs no extra wall analyticity, no auxiliary illumination, and no free density.

3. On each actual hidden common-fluid component C, the exact defect from the known E transition is
       T_C^A = J_1^C-J_2^C+(H_in-H_out),
where J_j^C=A_j^{out,C}-A_j^{in}. Its B counterpart is retained and
       T_C^A+T_C^B=U_2-U_1
on the physical diagonal in C. No argument here makes either defect an Hcal wave.

4. The available continuation across an exposed wall identifies an exterior branch of one source with an exterior branch of the other source plus H_out. It does not identify the continued branch with that source's interior extension. Thus the currently justified relations remain balanced in the intrinsic Hardy class.

The complete global exclusion is NOT_COVERED. The first missing step for this route is a legally established relation on the actual full graph that either controls the hidden defects or retains an unbalanced individual Hardy class.

## 2. Fixed-source R terms really are regular

Use z=x_1+i x_2,w=x_1-i x_2 and u=y_1+i y_2,v=y_1-i y_2. Then
    R(z,w;u,v)=J_0(k sqrt((z-u)(w-v)))
is defined by its entire series, not by a square-root branch.

For any fixed finite measure mu supported on a compact physical source subset,
\[
 {\cal R}_\mu(x)=\int R(x;y)\,d\mu(y)
 =\int_0^{2\pi}g_\mu(\beta)e^{ik\omega(\beta)\cdot x}\,d\beta,
 \qquad
 g_\mu(\beta)=\frac1{2\pi}\int e^{-ik\omega(\beta)\cdot y}\,d\mu(y).
 \tag{2.1}
\]
This follows by expanding the angular plane wave and integrating its constant Fourier coefficient; the resulting Bessel series is exactly R. Compactness permits all exchanges of integrals and the entire continuation.

For |Im beta|=Y,
    |g_mu(beta)| <= C exp(C_0 exp Y).
Shift the Fourier contour toward the sign giving exp(-|m|Y), and choose exp Y proportional to |m| when m is large. It follows that
    |hat g_mu(m)| <= C (B/|m|)^|m| <= C B^|m|/|m|!.
The last inequality uses |m|! <= |m|^|m|. Thus R_mu belongs to Hcal.

In particular this applies to q_j restricted to ANY fixed source arc, and to n(y)q_j(y) ds with bounded measurable integer n. Allowed changes of fixed logarithm branches, or full-source logarithmic monodromy, have precisely this form. This proves their regularity; it does not apply to an integral whose upper endpoint is the observation coordinate z.

## 3. The exact moving-endpoint term at an analytic arc

This section is a local calculation under the stated additional local analyticity. It is not an assertion that an arbitrary smooth hidden wall has a complexification.

Suppose an actual wall segment admits u as a holomorphic parameter and v=T(u), with T and the actual measure density rho(u)=q ds/du analytic near a subarc from u_0 to u_1. Freeze w in a complex neighborhood, and write
    f(z,w;u)=rho(u) R(z,w;u,T(u)).
This is holomorphic in all its variables. The only branch-changing part of A on this arc is
\[
 -\frac1{4\pi}I(z,w),\qquad
 I(z,w)=\int_{u_0}^{u_1} f(z,w;u)\log(z-u)\,du.
 \tag{3.1}
\]
The harmonic-number part of K_z and the c_k R term are entire and have no crossing jump.

Define
\[
 F(z,w;\xi)=\int_{u_0}^{\xi} f(z,w;u)\,du.
\]
Integration by parts gives
\[
 I(z,w)=F(z,w;u_1)\log(z-u_1)
       +\int_{u_0}^{u_1}\frac{F(z,w;u)}{z-u}\,du.
 \tag{3.2}
\]
The endpoint u_0 term vanishes. For a crossing away from u_0,u_1, keep the same endpoint logarithm. Fix the orientation convention that the deformed Cauchy contour in the second term acquires a positive small circuit about u=z. Its residue is -F(z,w;z). Therefore the continuation difference of I is
\[
 -2\pi i F(z,w;z).
\]
With this convention the continuation difference of A is
\[
 \frac i2\,{\cal V}_{u_0}(z,w),\qquad
 {\cal V}_{u_0}(z,w)=
 \int_{u_0}^{z}\rho(u)R(z,w;u,T(u))\,du.
 \tag{3.3}
\]
The reverse crossing changes the sign. Changing the choice of local starting point or the bookkeeping of a fixed logarithm cut adds a FIXED-source R integral, covered by section 2.

This proves the signed local formula directly. The source segment traversed between two fixed starting points must be one on which the indicated continuation is defined; there is no assumption that a whole smooth wall has a Schwarz function.

The moving-endpoint expression is a local Helmholtz solution. Indeed its z derivative contains the endpoint term rho(z), since R(z,w;z,T(z))=1. That term has zero w derivative. Differentiating the remaining integral gives
    (partial_z partial_w+k^2/4) V=0.
The identity is local and gives no entire continuation or growth estimate.

At an exposed regular wall arc, the common exterior field has an analytic continuation across the arc through the other obstacle's fluid. The original field vanishes on that arc, so the actual zero arc and conormal density are analytic at a point where the gradient is nonzero. On such a segment, the closed characteristic Green form from ENDPOINT_LOG_CANCELLATION_001.md applies and gives, with its stated orientation epsilon,
\[
 {\cal V}_{u_0}(z,w)=\epsilon i\,{\cal P}_U(z,w),\qquad
 {\cal P}_U(z,b_0)
       =2U(z,b_0),\quad b_0=\overline{u_0}.
 \tag{3.4}
\]
The full formula is
\[
 {\cal P}_U(z,w)=2U(z,b_0)
   -2\int_{u_0}^{z}U(u,b_0)\,\partial_u R(z,w;u,b_0)\,du,
\]
using U(u_0,b_0)=0. This shows that the moving primitive contains characteristic Cauchy data of the ACTUAL field. It is not merely a fixed-source moment. If it inherits singularities or nonregular growth from those Cauchy data, the entire nature of R does not remove them.

All-jet endpoint cancellation proved in the earlier draft cancels the formal germs of such primitives at a switch. It does not turn a flat remainder into an analytic continuation and does not establish (3.3) on a nonanalytic hidden arc.

## 4. An actual-source obstruction to regularizing individual wall transitions

Let D be ANY one original obstacle. Choose o in D, a=z(o), b=bar a, and an exterior logarithm chart for A_q^out. Let A_q^in denote the entire extension proved in ACTUAL_SOURCE_HARDY_SPLIT_001.md. On the available exterior chart define
\[
 J_D=A_q^{out}-A_q^{in}.
 \tag{4.1}
\]
This is an existing difference of two holomorphic functions on that chart; its definition assumes no analytic passage of A_q^out across the wall.

Claim: J_D cannot agree there with an Hcal wave on any nonempty open chart.

First, on the characteristic axis w=b, the full interior identity gives
\[
 A_q^{in}(z,b)=p_0 e^{c(z-a)}-B_q^{in}(z,b),\quad
 c=(ik/2)e^{-i\alpha},\quad |p_0|=1.
 \tag{4.2}
\]
The actual compact-source formula for B at the interior base point b proves
\[
 |B_q^{in}(z,b)|\le C(1+|z-a|)^M e^{C\sqrt{|z-a|}}.
 \tag{4.3}
\]

Second, continue the exterior A branch within the connected physical exterior to a sector at large |z|. There each source logarithm has the form
    log(z-u)=log z+log(1-u/z)+2pi i n(u),
with a bounded measurable integer branch correction n on the compact source. Along any fixed ray in that sector its modulus is bounded by C+log(2+|z|). The same series estimate used for the actual Hardy split then gives
\[
 |A_q^{out}(z,b)|
 \le C(1+|z-a|)^M[1+\log(2+|z-a|)]e^{C\sqrt{|z-a|}}.
 \tag{4.4}
\]
A finite continuation path to a selected exterior ray changes the branch only by a fixed-source R term. Such a change satisfies the same growth estimate.

Choose the ray z=a+R e^{i\vartheta} with c e^{i\vartheta}=k/2. All sufficiently large points lie outside the bounded obstacle. Equations (4.2)-(4.4) imply
\[
 J_D(a+R e^{i\vartheta},b)
 =-p_0 e^{kR/2}
  +O\!\left((1+R)^M[1+\log(2+R)]e^{C\sqrt R}\right).
 \tag{4.5}
\]
This retains the exact nonzero coefficient p_0.

Every Hcal wave, in contrast, has order-at-most-one-half finite-type growth on this characteristic axis. To check this without a growth theorem, write its entire angular density at the center o as coefficients bounded by C B^|m|/|m|!. The plane-wave Taylor series on w=b gives coefficients bounded by
    C (kB/2)^m/(m!)^2
for powers (z-a)^m. Their sum is bounded by C exp(C sqrt(|z-a|)). Center changes preserve this class, as independently proved in the parent theorem.

If J_D agreed with an Hcal wave on an open exterior chart, the identity theorem would preserve that equality along every chosen continuation path in the connected exterior, with w entire. Evaluating at w=b and along the selected far ray contradicts (4.5). This proves the claim.

The proof does not say that an arbitrary smooth wall has analytic crossing maps. When such crossing maps do exist, for example on a regular analytic exposed arc, their relation to the physical interior branch must retain a nonregular term of the type (3.3); one cannot replace every wall transition by a fixed-source R monodromy.

This is an exact obstruction inside each actual coefficient-one scattering problem. It is not a same-data counterexample and does not prove that J_1-J_2 is nonregular for an actual same-data pair.

## 5. Actual chart domains and the hidden transition formula

Let E be the actual common unbounded fluid. Let C be any connected component of the hidden common fluid
    H=(G_1 intersection G_2) minus E.
Choose actual exterior logarithm sheets on each G_j and their continuations to C; keep those choices fixed. For each j couple the w logarithms to the conjugate z paths, so that their sum on the physical diagonal remains 2 log|x-y| and A_j+B_j is the actual single layer. Different compatible source branch choices add opposite Hcal terms to A_j and B_j and do not change the regularity question.

The source-split theorem gives on E
\[
 A_1^{out,E}-A_2^{out,E}=H_{out},\qquad
 B_1^{out,E}-B_2^{out,E}=-H_{out},
 \tag{5.1}
\]
where H_out is an entire Hcal wave. The proof uses the connected filled envelope: each loop in E has constant winding on all original source points. Vanishing of the TOTAL R-source then cancels that winding. No componentwise-winding assertion on an arbitrary multiply connected domain is being made.

The intrinsic interior theorem gives an entire Hcal wave
\[
 H_{in}=A_1^{in}-A_2^{in}
       =-(B_1^{in}-B_2^{in}).
 \tag{5.2}
\]
This is valid independently of local expansion centers. H_in and H_out are separate continuations; they have not been identified.

On the chosen hidden chart define
\[
 T_C^A=A_1^{out,C}-A_2^{out,C}-H_{out},\qquad
 T_C^B=B_1^{out,C}-B_2^{out,C}+H_{out}.
 \tag{5.3}
\]
Write J_j^C=A_j^{out,C}-A_j^{in}. Direct subtraction gives the exact cocycle identity
\[
 T_C^A=J_1^C-J_2^C+(H_{in}-H_{out}).
 \tag{5.4}
\]
Thus modulo Hcal the hidden defect is the difference of the TWO actual individual wall mismatches. Neither mismatch may be deleted: section 4 proves each one is nonregular on every actual exterior chart.

On the physical diagonal, using S_j=p-U_j in G_j, all splits sum exactly and
\[
 T_C^A(x)+T_C^B(x)
   =S_1q_1(x)-S_2q_2(x)=U_2(x)-U_1(x).
 \tag{5.5}
\]
This is the actual hidden-fluid difference, not an auxiliary unknown free to choose. Its full Cauchy traces remain in JOINT_CAUCHY_RANGE_001.md and in the compactly supported field h=W_1-W_2.

Equation (5.1) says T_E^A=T_E^B=0. It does not imply (5.3) vanishes, or belongs to Hcal, because C and E are distinct components of G_1 intersection G_2. Continuing each individual source in its own connected exterior does not put both continuations on a common path that avoids both walls.

## 6. Which crossings are actually legal?

Take a regular open portion of Gamma_1 lying in G_2 and exposed to E. The exterior A_2 part is holomorphic in z across this portion and entire in w. Equation (5.1), on the E-side neighborhood, therefore provides an analytic continuation of A_1^out through that arc as
    A_2^out+H_out.
This is a justified edge between two EXTERIOR sheets.

On the inside side of Gamma_1 the actual entire A_1^in is also defined. But no identity just proved says
    A_2^out+H_out=A_1^in.
The discrepancy is a wall-crossing term, locally of the moving-endpoint form (3.3) wherever the arc is analytic. The fact that the full physical single layer is continuous, and equals p on the material side, constrains the SUM A+B. It does not identify its two individual characteristic parts.

An analogous continuation exists across a Gamma_2 exposed arc. At a finite switch, these continuations glue on the common exterior wedge. The remaining material wedge and the possible hidden overlap cannot be added to their domains by the identity theorem. The all-jet equality at the vertex does not pay that missing passage; the flat-remainder example in ENDPOINT_LOG_CANCELLATION_001.md explicitly separates these issues.

For a hidden wall segment there may be no analytic zero arc of the OTHER field and no analytic complexification of the actual source density. Even when a local analytic segment is available, (3.3) retains its moving endpoint. If a path changes source labels through a hidden component, (5.3) is the actual transition which must be inserted.

Consequently a proposed global closed relation must list actual continuation domains and these transition functions. Treating all edges as Hcal terms because full-source logarithmic monodromy lies in Hcal omits the moving-endpoint terms. It would replace the desired geometric theorem with an assumed edge.

## 7. The complete failed implication and what remains possible

The attempted proof was:

(a) full-source logarithmic periods are Hcal;
(b) E-side source differences are Hcal;
(c) therefore all graph transitions are Hcal;
(d) a closed graph relation isolates one interior [P_+];
(e) the intrinsic nonzero class contradicts that relation.

Steps (a) and (b) are proved in their actual domains. Step (c) is unsupported for hidden transitions and is false as a general assertion about individual actual wall transitions, by section 4. Step (d) is also not supplied by topology alone: the currently established relations have coefficient sum zero and automatically cancel the class.

There is no contradiction in both J_1^C and J_2^C being individually nonregular while their difference is regular on a particular component. Indeed this happens on E after inserting (5.2). Conversely no theorem here forces that cancellation on a hidden C. Thus this calculation is a precise boundary of the proposed proof, not a refutation of a still-possible same-data-specific compatibility theorem.

The route is stopped in its blanket form. A new route would have to prove a SAME-PAIR relation involving the actual moving primitives or the exact hidden defects (5.3), with all continuation paths justified, and then derive an unbalanced class or another incompatibility. Simply reusing fixed-source monodromy, formal endpoint cancellation, or center invariance would repeat already paid steps without addressing this one.

First open arrow for complete X2: the original coefficient-one source q_* cannot belong simultaneously to the two complete conormal trace ranges on complementary exposed arcs. All resonant kernels and all hidden-fluid cross traces remain retained.

## 8. Reproduction, search, and limits

Native search_arxiv_theorems for the branch-crossing/cocycle subgoal is saved as raw/search_009.json. Its returned Cauchy jump and unrelated monodromy material was not imported as a theorem. Formula (3.3) is proved directly by integration by parts and the residue of the explicitly displayed Cauchy integral; all growth and Herglotz claims are proved by convergent series and contour estimates.

To reproduce: reconstruct the actual split kernel; verify (2.1); apply the integration by parts in (3.2) with the stated circuit convention; evaluate the actual exterior and interior source expressions at w=b to obtain (4.5); then insert the definitions into (5.3)-(5.5). Finally inspect the actual domains at each crossing before using an identity theorem.

The local analytic-arc calculation is conditional exactly as stated. No Schwarz function for a general smooth original wall is used. No missing hidden field is identified, no measured derivative or new illumination is added, and no source is chosen freely. No finite-mode truncation, physical optimization, or whole-problem verifier call is involved.

Original full target unresolved. Whole-problem verification: NOT_COVERED. Terminal verdict: CHECKPOINT.
