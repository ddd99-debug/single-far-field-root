# R008 C — two-phase comparison components and full pressure moments

Terminal verdict: CHECKPOINT.
RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH_PENDING_NONAUTHOR_REVIEW.
Problem: cb2d/CB2D-R001-20261016. Requested gpt-6-astra/ultra; independently exposed backend identity UNKNOWN.

This author record is written after FIRST_REPORT_001 was frozen. It is not accepted by that report. All propositions below are submitted to the original main for mathematical adjudication; they do not promote M, N2, X2 or the original target.

## 1. Mechanism, invariants, and comparison with the exact previous failures

The first mechanism here uses both real phases of the same physical field on bounded comparison components. It gives a multiplicity and area obstruction, including an elementary finite-component consequence. It does not differentiate the incident direction or introduce a second experiment. After the size obstruction fails to close arbitrary geometries, a different mechanism tests the complete distributional stress tensor. Its linear moments give a strict positive-definite pressure difference for a nested pair and an exact signed difference for a nonnested pair.

R007 C002 was read in full: its coalescing-mode moment is already an observed angular derivative, while its retained off-shell quotient is the actual compact field. R007 MAIN002 was read in full: its complete resonant projection retains a cross term that cancels exactly under the hypothetical pair. Neither of those calculations is repeated as the proposed new exclusion. The present tests instead concern real phase rank, rough physical comparison domains, and quadratic full-wall pressure moments. No claim of novelty over all prior literature or unread historical files is made.

Throughout, k>0 and d are the original preselected values, p=exp(ik d.x) has coefficient one, U_j=p+s_j is the actual solution for the original D_j, and only s_j is outgoing. The full original normals q_j=partial_nu_j U_j are not free densities. Both complete walls and every resonance are retained. Let E be the unbounded component of G_1 intersect G_2. Equal original far fields imply U_1=U_2 on E. No equality is imposed on a bounded common-fluid component.

The only physical zero extensions used are W_j=U_j in G_j, W_j=0 in D_j. Thus

    (Delta+k²)W_j=q_j delta_Gamma_j,
    W_j=p-S_j q_j,
    h=W_1-W_2=S_2q_2-S_1q_1.                                      (1.1)

The full Hankel kernel is used in (1.1), with all its regular and logarithmic terms. The actual companion is the conjugate physical phase and its prescribed complexification. This note operates on the physical plane and does not reset any complex-source cut, layer or endpoint. In particular, p-S_+q_+=0 in D_+ is never substituted for U_- on a nested annulus. Neither ph nor a forced source remainder is treated as homogeneous.

## 2. Lemma: bounded comparison domains retain hidden fluid

### Statement and hypotheses

Under the original equal-data hypothesis define

    Omega_j=G_j \ closure(E).                                       (2.1)

This is a bounded open set. For each nonempty connected component C of Omega_j, the restriction U_j|C, extended by zero outside C, belongs to H0^1(C) and is a weak Dirichlet eigenfunction at k². No Lipschitz or finite-intersection assumption on partial C is required. If v_j is U_j on Omega_j and zero elsewhere, then

    v_j in H0^1(Omega_j),     h=v_1-v_2  almost everywhere.           (2.2)

### Proof

Choose a ball containing both original materials. All of its exterior belongs to E, so Omega_j is bounded. Components of an open subset of the plane are open; their boundaries lie in the boundary of that open set.

Every boundary point of E belongs to Gamma_1 union Gamma_2. Indeed a point inside the common open fluid has a connected ball contained there; if this ball meets E it is contained in E, so it cannot contain a boundary point of E. Points inside either material cannot be limits of E. Hence, relative to G_j, partial E lies on the other wall Gamma_l. At such a point the genuine E-side equality U_j=U_l and the actual zero trace of U_l imply U_j=0 by continuity. At a point on Gamma_j the original U_j already has zero trace. Consequently the physical zero extension W_j vanishes on partial Omega_j and on partial C.

The original smooth-wall solution is smooth from its fluid side up to every compact portion of Gamma_j; its physical first derivative traces are the actual normal data, as in the read N2b source proof. Thus W_j is locally Lipschitz across its own smooth zero wall. To see the last assertion directly, use a smooth tubular chart: the exterior solution is O(distance) because its boundary value is zero and its first derivatives are bounded; extending it by zero gives a bounded weak gradient. A finite cover and an outer cutoff give a globally Lipschitz function equal to W_j on a neighborhood of the bounded comparison set.

Let L be a Lipschitz constant for that function. If x is in C and y is outside C, the segment from x to y first meets partial C at a point z; W_j(z)=0, so

    |U_j(x)| <= L |x-z| <= L |x-y|.

The zero extension w_C is therefore globally Lipschitz and compactly supported. In particular

    |w_C(x)| <= L dist(x,C^c).                                    (2.3)

Let chi_epsilon be zero where dist(x,C^c)<=epsilon, one where it is >=2epsilon, and linear in between. Then chi_epsilon w_C has compact support in C. The H1 norm of w_C-chi_epsilon w_C tends to zero: the term from grad w_C is supported in the interior boundary strip and tends to zero by absolute continuity of its integral; by (2.3) the derivative-of-cutoff term is bounded by 2L on that strip, whose area tends to zero. Mollification inside C now approximates chi_epsilon w_C by C_c^infinity(C). This proves w_C in H0^1(C), including cusps, contacts and an infinite collection of boundary intersections. The identical proof works for the whole Omega_j without first counting its components.

Inside C, U_j is the original homogeneous Helmholtz solution, since C is contained in its own true fluid G_j. Testing with compact smooth functions and passing by H0^1 density gives

    integral_C grad U_j.grad bar psi = k² integral_C U_j bar psi,
    psi in H0^1(C).                                               (2.4)

The same is true on Omega_j. Neither the geometry nor the eigenvalue kernel has been inverted.

On E the original difference W_1-W_2 is zero. Off closure(E), each W_j equals v_j or its zero material value. The remaining boundary is contained in two smooth curves and has area zero. This proves (2.2).

If H is a hidden bounded common-fluid component, H is contained in both Omega_1 and Omega_2, and v_1=U_1, v_2=U_2 on H. They remain two separate fields. A comparison component can also pass through the other material where it is still in G_j. It is not asserted that a hidden component, by itself, is a zero-wall Dirichlet domain.

Finally, if D_1 and D_2 are distinct regular Jordan interiors, at least one D_l\closure(D_j) contains an open ball. Otherwise their closures, and hence their regular interiors, coincide. That ball lies in Omega_j. Thus a distinct equal-data pair has at least one nonempty comparison domain. QED.

### Scope and reproducibility

This is an auxiliary domain for the same physical field, not a replacement obstacle or a changed source surface S. Reproduce it using the boundary of E, the actual physical traces, and the distance cutoff. Omitting hidden fluid or presuming smoothness of partial Omega_j would change the proof.

## 3. Lemma: both original phases force rank at least two

### Statement

For each nonempty C in §2, Re U_j and Im U_j are linearly independent over R on C. Consequently the FULL Dirichlet kernel at k² on C has real dimension at least two. There exists a real linear combination u of these same two phases which is nonzero and changes sign on C.

### Proof

Suppose a Re U_j+b Im U_j=0 on C for real (a,b)!=(0,0). This combination solves the real Helmholtz equation. Interior real analyticity and connectedness of the original G_j propagate the identity to G_j. At infinity it has the form

    a cos(k d.x)+b sin(k d.x)+O(|x|^(-1/2)).                       (3.1)

Choose a sequence x_n=t_n d tending to infinity for which the sinusoid has its fixed positive maximum sqrt(a²+b²). Equation (3.1) cannot be zero. Thus the real phases are independent. This argument uses the actual coefficient-one plane and the actual decaying scattered remainder; it makes no assertion that either real phase is outgoing.

Both phases belong to the full Dirichlet kernel by §2. The real linear functional u -> integral_C u on their two-dimensional real span has a nontrivial kernel. Choose a nonzero u in that kernel. It is continuous, not identically zero, and its integral vanishes. Therefore it takes both signs. This is a choice of a mathematical real component of one fixed complex field, not a new physical illumination. QED.

## 4. Elementary planar area estimate, with its analytic proof

### Statement

Let O be any bounded open subset of R² and 0!=f in H0^1(O). If j=j_(0,1) is the first positive zero of

    J_0(t)=sum_{m>=0} (-t²/4)^m/(m!)²,

then

    integral_O |grad f|² >= (pi j²/|O|) integral_O |f|².             (4.1)

No regularity of partial O is assumed. The following reconstruction is included so that a failed public-reference download is not treated as an imported proof.

### Isoperimetry on regular level sets

For a smooth simple closed curve of length P, use arclength s, translate its coordinate means to zero, and write gamma(s)=(x(s),y(s)). Fourier series of each P-periodic mean-zero coordinate give

    integral_0^P |gamma|² <= (P/(2pi))² integral_0^P |gamma'|²
                          =P³/(4pi²).

Green's area formula and Cauchy-Schwarz then give

    enclosed area = (1/2)|integral (x y'-y x')ds| <= P²/(4pi).

For a finite union of smooth bounded regions, apply this to the outer boundary components; holes reduce area. Summing the squared lengths and bounding by the square of their sum proves perimeter² >= 4pi area. Thus this inequality applies to the regular positive level sets of a compactly supported smooth nonnegative function.

### Rearrangement energy calculation

For such an f let V(t)=|{f>t}| and P(t) be the level perimeter. On a regular positive level, ordinary change of variables in local level charts gives

    -V'(t)=integral_{f=t} 1/|grad f| ds,
    integral |grad f|² = integral_0^infinity
                          [integral_{f=t}|grad f| ds] dt.

These are the coarea identities being used; they follow by using t=f as one coordinate wherever grad f!=0, followed by a partition into such charts. Cauchy-Schwarz on each level and the preceding geometric inequality imply

    integral |grad f|² >= integral_0^infinity 4pi V(t)/(-V'(t)) dt. (4.2)

The radial decreasing function f* whose superlevel disk has area V(t) has exactly the right-hand energy in (4.2), and the layer-cake identity gives integral (f*)²=integral f². This proves that radial rearrangement does not increase energy. At critical levels use decreasing regular-level approximations and the lower semicontinuity of the Dirichlet integral. More explicitly, first take smooth functions with only nondegenerate critical points on compact positive-level bands, for which the preceding change of variables holds between the finitely many critical values; approximate a smooth f on each such band by small generic smooth perturbations and let the excluded top and bottom bands tend to their endpoints. Uniform L2 convergence and the energy bound give the same rearranged inequality. Flat level intervals are represented by radial constant annuli and add zero radial energy. No assumption about the boundary of O enters this approximation.

The support disk of f* has area at most |O|. It can be embedded in the disk B_R with pi R²=|O| by zero extension.

### Disk constant and general H0^1 functions

The series above solves J_0''+J_0'/t+J_0=0, is one at zero, and is positive before j. The first positive zero exists: for v(t)=sqrt(t)J_0(t), v''+(1+1/(4t²))v=0. If v were positive on a whole interval [a,a+pi] with a>0, multiplying v''+v=-v/(4t²) by sin(t-a) and integrating would give the positive boundary sum v(a)+v(a+pi) equal to a negative integral. Thus a zero occurs in finite time. The same argument after a sign change, and ordinary ODE uniqueness at a zero, supply the usual separated nonzero zeros when needed.

Set phi(x)=J_0(j|x|/R), positive in B_R and zero on its boundary. It solves -Delta phi=(j²/R²)phi. For g compactly supported in B_R, integration by parts gives the exact ground-state identity

    integral (|grad g|²-(j²/R²)|g|²)
       = integral phi² |grad(g/phi)|² >=0.                       (4.3)

By H0^1 density this holds for f*. Combining (4.2)–(4.3) proves (4.1) for smooth compact f. Absolute values do not increase weak gradient energy. Finally approximate an arbitrary H0^1(O) function by C_c^infinity(O), apply the bound with the SAME |O| to every approximant, and pass in H1. This proves (4.1) in the stated arbitrary-open-set form. QED.

This is a classical inequality reconstructed here, not a new theorem of spectral geometry. No equality classification or strict inequality is used in the conclusions below.

## 5. Actual new restriction and the first mechanism's failure

Let C be a comparison component and choose the sign-changing real phase u from §3. Put C_+={u>0} and C_-={u<0}. The same distance-cutoff proof as §2, applied to its zero extension, shows u_+ in H0^1(C_+) and u_- in H0^1(C_-). Equivalently this follows by truncating u at small positive levels and passing in H1; its gradient is bounded on the enclosing compact set and it vanishes on the relevant boundaries.

Testing (2.4) with these positive and negative parts yields

    integral |grad u_+|²=k² integral u_+²,
    integral |grad u_-|²=k² integral u_-².

Both are nonzero. Apply (4.1) separately and add the areas of the disjoint sign regions:

    k²|C_+| >= pi j²,   k²|C_-| >= pi j²,
    k²|C| >= 2pi j².                                             (5.1)

Thus every nonempty actual comparison component has a fixed positive area lower bound. Since the disjoint components of Omega_j lie in one bounded set,

    number of components of Omega_j
       <= floor(k²|Omega_j|/(2pi j²)) < infinity.                 (5.2)

This count concerns THESE comparison components. It does not bound the number of original wall intersections, holes inside a comparison component, hidden common-fluid components, mixed source ends, or complex sheets. In particular no finite hidden-fluid incidence graph is assumed or produced.

For strict nesting Omega_- is exactly the genuine annulus D_+\closure(D_-), and Omega_+ is empty. The actual annular field has at least a two-dimensional real Dirichlet eigenspace and satisfies (5.1). This excludes an annulus with k² below its second variational eigenvalue, and excludes areas smaller than 2pi j²/k². These are conditional restrictions; the original theorem has no such extra hypothesis.

**First unpaid inference of this mechanism:** conclude that all original comparison components are impossible from their rank and area restrictions. The original quantifiers allow arbitrarily large materials and arbitrary multiple Dirichlet eigenvalues. Nothing proved here gives the missing upper area bound or excludes the retained higher-dimensional kernel. This is a precisely limited obstruction, not a universal proof and not a claim that a same-source stronger restriction is impossible.

## 6. Different mechanism: the complete distributional stress

### Statement and hypotheses

For the SAME physical W_j define the real symmetric matrix field

    T_j,ab=Re(partial_a W_j overline(partial_b W_j))
           -(1/2)delta_ab (|grad W_j|²-k²|W_j|²),
    DeltaT=T_1-T_2.                                               (6.1)

All indices are the two real physical coordinates. DeltaT has compact support, and in distributions

    div DeltaT=(1/2)(nu_1|q_1|² delta_Gamma_1
                         -nu_2|q_2|² delta_Gamma_2).              (6.2)

### Proof and exact signs

Inside the true fluid, differentiation and Delta U=-k²U give div T=0: the derivatives of |grad U|² cancel the Hessian terms and the k² terms cancel each other. On an original zero wall, grad U=q nu, so T nu=(1/2)nu|q|². The zero extension of T has derivative jump with positive material normal, since grad 1_G=nu delta_Gamma. This proves (6.2) by testing on each original smooth fluid domain. On E the original fields and their gradients agree, so DeltaT vanishes there, in particular outside a large ball. No boundary integration over a rough Omega_j has been performed.

For any real C1 vector field X, insert a compact cutoff equal to one near this support. Testing (6.2) gives

    integral_Gamma1 X.nu_1 |q_1|²
     -integral_Gamma2 X.nu_2 |q_2|²
       =-2 integral_R² DeltaT:DX.                              (6.3)

All full wall portions occur in (6.3), including those adjacent to hidden fluid. This formula has not replaced q_j by eigenfunction loading: (6.1) uses the full p-S_jq_j of the same original experiment. QED.

### Translation, rotation, dilation

For constant X, (6.3) gives equality of the two total pressure forces. For X=J(x-a), the symmetric DeltaT contracts to zero against the antisymmetric matrix J, giving equality of torques. These are genuine conservation laws.

For X=x-a, however, trace T_j=k²|W_j|² in two dimensions. Thus, with D_j(a)=integral_Gammaj (x-a).nu_j |q_j|²,

    D_2(a)-D_1(a)
       =2k² integral_R² (|W_1|²-|W_2|²)
       =2k² (integral_Omega1 |U_1|²
                         -integral_Omega2 |U_2|²).               (6.4)

The integrand difference is compactly supported; separate divergent integrals of W_j over the whole plane are not taken. On hidden common fluid the retained contribution is |U_1|²-|U_2|², with no sign asserted.

Under strict nesting the right side is exactly 2k² integral_A |U_-|²>0. No source continuation has set this annular field to the outer-wall interior zero branch.

**First false conservation line:** div(T(x-a))=0. In fact it equals k²|U|². Equal far fields therefore do not justify copying the translation/rotation cancellation to dilation. The statement that a genuine original equal-data pair exists is not being inferred; this diagnoses an attempted derivation under its conditional hypothesis.

## 7. Full pressure matrix and strict nested positivity

Define the actual source moment matrix and volume gradient matrix by

    P_j(a)=integral_Gammaj nu_j tensor (x-a) |q_j|² ds,
    G_j=integral_Omega_j Re(grad U_j tensor overline(grad U_j)) dx. (7.1)

These P_j are pressure matrices and are unrelated to the incident plane p or to the old obligation M. The complete comparison-domain energy identities from (2.4) give

    integral_Omega_j (|grad U_j|²-k²|U_j|²)=0.

Apply (6.3) to X=e_a(x_b-a_b), one matrix entry at a time. Only the INTEGRATED scalar energy difference cancels, leaving

    P_2(a)-P_1(a)=2(G_1-G_2).                                   (7.2)

The difference is symmetric and independent of the center a, because the translation pressure forces agree. This is not a pointwise cancellation of the stress scalar term.

If Omega_j is nonempty, G_j is positive definite. For a nonzero real vector e,

    e^T G_j e=integral_Omega_j |partial_e U_j|²
             =integral_R² |partial_e v_j|².

If it vanished, the H1 zero extension v_j would be constant along almost every line parallel to e. This follows by the one-dimensional fundamental theorem for Sobolev functions on almost every such line, or by testing its zero weak directional derivative. Its compact support would force those constants, and hence v_j, to be zero. That contradicts §3 on any nonempty component. This proof uses no star-shapedness or sign of x.nu.

For strict nesting, with labels 1=- and 2=+,

    P_+(a)-P_-(a)=2 integral_A Re(grad U_- tensor overline(grad U_-))
                    is positive definite,
    trace(P_+-P_-)=2k² integral_A |U_-|².                        (7.3)

For X2 the right side of (7.2) is a difference of positive matrices, with all hidden-field gradients retained; it need not have a sign. An artificial declaration G_2=0 would remove precisely the unresolved nonnested part.

This is an exact additional static source restriction. It is not the old resonant projection residual or its cross term. Its remaining debt is also explicit: the data supplied so far do not determine a contradiction with this positive matrix increment. A derivative in k or incident direction, or a measured full DtN map, has not been supplied and is not used to identify these weighted quadratic source moments.

## 8. Exact countertest of a weakened static sufficiency claim

This is NOT an original scattering pair and does not use adjustable physical illumination. It tests only the inference that the homogeneous annular PDE, two independent phases and the pressure identities already forbid any nonzero two-wall field.

Fix the SAME positive k. Let a_1<a_2 be the first two positive zeros of the explicitly defined entire Bessel series

    J_1(t)=sum_{m>=0} (-1)^m (t/2)^(2m+1)/(m!(m+1)!).

Its radial ODE is t²J_1''+tJ_1'+(t²-1)J_1=0. The transformation sqrt(t)J_1(t) has oscillatory coefficient 1-3/(4t²), bounded below by a positive constant for large t; the interval sine-test used in §4 then yields successive zeros. ODE uniqueness makes a positive zero simple. Define

    r_i=a_i/k,    f(r)=J_1(kr),
    u(r,theta)=f(r)exp(i theta),     r_1<r<r_2.                    (8.1)

The full annulus has two smooth zero walls and u solves (Delta+k²)u=0. Its real phases f cos theta and f sin theta are independent Dirichlet eigenfunctions. Every identity in §§6–7 for this annular homogeneous field holds by the same direct calculation.

For an explicit pressure check the material radial derivatives on either circle are q_i=f'(r_i)exp(i theta), and

    P_i(0)=pi r_i² f'(r_i)² I.

The radial equation f''+f'/r+(k²-1/r²)f=0 gives

    d/dr [r² f'²+(k²r²-1)f²]=2k² r f².

At its two zeros this proves

    P_2-P_1=2pi k² [integral_r1^r2 r f(r)²dr] I >0,
    D_2-D_1=2k² integral_A |u|²>0.                              (8.2)

Thus the rank and strict pressure conditions are consistent with nonzero full resonance. No eigenmode was removed.

The missing ORIGINAL hypothesis is decisive. Outside the annulus the function (8.1) has only the angular modes +1 (or +/-1 in its real components). If u=p+s with the original s=O(r^-1/2), evaluate at the two angles theta_0 and theta_0+pi where d.(cos theta_0,sin theta_0)=0. The original plane equals 1 at both points, whereas the two u values are opposite. Their sums would have to be both 0 and 2+O(r^-1/2), a contradiction. Hence (8.1) does NOT satisfy the prescribed plane-plus-outgoing realization. Also its pressure forces are zero by angular integration, whereas the original single-plane source has the nonzero incident-direction pressure component in the fully read R001 source identity. It cannot be mistaken for an original counterexample.

The weakened sufficiency claim is disproved; whether the additional complete original source constraints rule out the surviving resonance is still unknown here. No original obstacle matching, parameter optimization, root search for equal far fields, or numerical certificate was attempted.

## 9. Scoped author proposition collecting the actual conclusion

### Statement

For any original legal pair with the same fixed coefficient-one p and equal complete complex far fields, form the genuine E and Omega_j in (2.1). Every nonempty component C of Omega_j supports two linearly independent real phases of its SAME actual U_j in H0^1(C), and

    dim_R ker(-Delta_C^D-k²)>=2,
    k²|C|>=2pi j_(0,1)².

There are finitely many such comparison components. If the pair is distinct at least one Omega_j is nonempty. The complete original pressure matrices obey (7.2). For strict nesting, (7.3) is positive definite. Hidden common fluid remains in both Omega_j with its own actual field, and no statement about its separate component count or equality of its two fields is made.

### Proof

The domain and weak boundary statements are §2; original-source phase independence is §3; the area estimate and its application are §§4–5; the original full-wall stress and moment identities are §§6–7. The last example only tests a weaker inference and is not used to prove this proposition. No external theorem from an unread paper is a dependency. QED at author level, pending a different reviewer.

### Four-layer status and exact first open arrow

| Layer | What this record gives | What it does not give |
|---|---|---|
| M | No change to original S or mu; audit/jet information remains separate | No mixed-arrival mass exclusion or global source-end comparison |
| N2 | Actual annular rank>=2, area bound, and strictly positive pressure matrix difference | No exclusion of arbitrary large, multiply resonant annuli with the original source |
| X2 | Actual rough-comparison H0^1 construction, rank/area/finiteness, full signed pressure difference | No hidden-field identification, no forced ordering of G_1,G_2, no general pair exclusion |
| Original CB2D | Necessary restrictions on any hypothetical distinct equal-data pair | No complete original-target proof or counterexample |

The single first open arrow toward the target is unchanged: the complete original fixed-source realization rules out the nonzero actual comparison field difference, equivalently for the M route excludes the same-S positive-original-mu mixed witness with all source and end terms retained. The phase-rank/size and stress calculations above do not pay that arrow. Their two distinct failed closure steps have been recorded, rather than stopping at an audit or a plan.

## 10. Dependencies, retrieval and reproduction

Full local inputs: original problem; N2b complete fixed-cut source; R007 C002 and MAIN002 exact failed mechanisms; R001 ROOT_FULL_SOURCE_RADIATION_001 for the original physical source and its stated regularity/radiation conventions. R005 C is retained only at its exact inherited source/S/mu scope and is not a proof premise for the physical comparison proposition. Read hashes and role scopes are in READ_LEDGER_001.json.

Native theorem search was used only for general mathematical statements. Returned magnetic/Maxwell/eigenvalue-gap results do not apply and were not imported. Public search found the standard Faber–Krahn/Krahn–Szego background. The single attempted primary-author book download failed with authentication error; no file or extracted proof was obtained, no retry was made, and no theorem from that search was used as a black box. The elementary area derivation is given in §4. Search records and the failure are preserved separately.

Reproduce without computation: verify partial E is on the two original walls; carry out the distance cutoffs before invoking Dirichlet spectral language; use the sinusoidal term in (3.1), not outgoingness of a real phase; choose a zero-integral real combination; apply the derived area inequality to BOTH sign parts; compute the material-normal sign in (6.2); test each linear vector field; use the proved H0^1 energy identity only after retaining the entire compact difference. Finally check the radial ODE identity (8.2) and the exact reason that example fails the original incident condition.

All calculations are analytic. There is no executable mathematical certificate or numerical experiment to reproduce. Artifact hashes certify byte identity only. FIRST_REPORT_001 predates and does not independently accept any result of this file. No new model, agent, verifier, Goal, service, permission, account or Git operation was performed. This role's checkpoint does not end R008.
