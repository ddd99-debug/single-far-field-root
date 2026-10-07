# C082 A1: full normal data, resonance, and the remaining physical constraint

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Configured gpt-6-astra/ultra; hidden backend identity unverified. Author research only; no verifier was called. Original alternatives A/B remain unresolved. All walls below mean their complete union, including every original obstacle component. No artificial boundary is silently assumed regular.

## 1. Exact statements and dependency boundary

Fix the original k>0, d in S² and p(x)=exp(ik x·d), with coefficient one. Let D be any original admissible smooth obstacle, with connected exterior G, Γ=∂D, and outward normal ν pointing into G. Let U=p+s be its actual sound-soft field, h=∂νU its actual normal trace, and W its zero extension into D. Write L=Δ+k² and Φ(x)=exp(ik|x|)/(4π|x|), so LΦ=−δ. For a compact source m put S m=Φ*m. For a boundary density g in H^(−1/2)(Γ), SΓg means S(gδΓ).

**Statement A (complete normal-density filter, including resonance).** Put

    A_D={g in H^(−1/2)(Γ): trace(SΓg)=trace(p) on ALL Γ},
    E_D={φ in H¹_0(D): Lφ=0 in D}.

Then

    A_D = h + {∂νφ: φ in E_D}.                                  (A1)

For every g∈A_D the potential p−SΓg agrees with the ACTUAL U in G. If

    C_D(g)=∂ν^−(SΓg)−∂νp,

where the minus derivative is taken from inside D with the same ν, then

    C_D(g)=g−h.                                                 (A2)

Consequently C_D(g)=0 is necessary and sufficient for g itself to be the physical normal density. It is not an additional shape obstruction when g is merely a representation density: g−C_D(g)=h, and this correction changes no exterior field or far field.

**Statement B (exact two-wall sufficiency).** Let D1,D2 be two already admissible original obstacles. Suppose arbitrary g_j∈H^(−1/2)(∂D_j) satisfy the complete equations S_jg_j=p on ∂D_j and their outgoing potentials −S_jg_j have identical full far fields. Then the ACTUAL unit-plane fields of D1,D2 have identical full far fields. No nonresonance assumption and no separate physical-density assumption are needed. If the obstacles are distinct, these hypotheses already give original alternative B.

**Statement C (rough compact subtraction preserves full old-solid plane reproduction).** Let V be a bounded global nonzero component of the actual U, and let w=1_VU, extended by zero to R³. The exact C081 rough argument supplies w∈H¹_comp(R³). Set

    μ=hδΓ,  ζ=Lw,  μ'=μ−ζ,  T=p−Sμ'.                           (C1)

Then, as distributions and H¹_loc functions,

    Sζ=−w,  W=p−Sμ,  T=W−w.                                   (C2)

In particular Sμ'=p in the ENTIRE original solid D, to all derivative orders at its interior points; T has the same coefficient-one incoming plane and the same complete outgoing far field as U; T also vanishes in V. These complete plane-reproduction conditions do not add a restriction once w is an actual component. If additionally D'=int closure(D∪V) is an admissible smooth obstacle with connected exterior, T restricted to its exterior is its actual field, and D,D' are an exact distinct original same-data pair. Admissibility is an explicit extra premise, not a consequence here.

Dependencies actually read: phase_075/tasks/B4/PROOF.md and CARRYING_FOUNDATIONS.md, specifically the original-wall regularity, rough H¹_0 cutoff, outgoing uniqueness, and Helmholtz continuation proofs; phase_075/tasks/B2/global_followthrough/PROOF_REPAIRED.md and REPAIR.md, including every old-wall source. Their historical verdicts are not proof premises. Section 2 below gives the layer and source argument used here. Public arXiv:1610.05836 was downloaded and its Section 2 and proof of Theorem 3.2 read as a convention/technique cross-check; no inverse theorem or uniqueness-from-one-wave theorem from that paper is imported.

## 2. General boundary densities and the distributional identities

The dual trace defines gδΓ by ⟨gδΓ,ψ⟩=⟨g,trace ψ⟩. The H¹ trace bound on a smooth compact surface makes this a compact H^(−1) distribution. Its outgoing Helmholtz potential belongs to H¹_loc(R³), is homogeneous on both sides of Γ, and satisfies L(SΓg)=−gδΓ. One way to check the stated regularity without presupposing pointwise densities is to split the Fourier multiplier of the outgoing fundamental solution into a high-frequency symbol of order −2 and a compact-frequency distribution. The first maps H^(−1) to H¹. For compactly supported source its Fourier transform is smooth; the second product is a compactly supported distribution in frequency, whose inverse transform is smooth in x. Thus the potential is globally H¹_loc and has the same trace from both sides. Away from the source its far-field expansion follows by Taylor expansion of the separated kernel, valid also against a compact finite-order distribution.

For an H¹_loc function v which is Helmholtz on both sides of Γ and whose trace is continuous, weak integration by parts gives

    Lv=(∂ν^+v−∂ν^−v)δΓ.                                      (2.1)

Here weak normal derivatives are defined by Green's identity on each smooth side; (2.1) is a distribution identity, not a claim of extra pointwise regularity. It implies the full normal jump

    ∂ν^−SΓg−∂ν^+SΓg=g.                                      (2.2)

For the physical zero extension W, its zero trace and the same integration by parts give LW=hδΓ. Therefore W−p+SΓh is a global homogeneous Helmholtz solution and is outgoing outside a ball. Such a solution is zero: its imaginary Green flux on a large sphere gives zero far-field norm, the outgoing harmonic expansion gives vanishing outside the sphere, and analytic continuation gives vanishing everywhere. This is the direct proof recorded in the read B4 foundations. Hence

    W=p−SΓh,                                                  (2.3)

including SΓh=p throughout D. No physical field is evaluated across a solid; W is explicitly a sourced zero extension.

If φ∈E_D, original smooth-wall elliptic regularity gives a smooth normal q=∂νφ on Γ. Its zero extension φ0 satisfies Lφ0=−qδΓ. Since LΦ=−δ, the convolution identity gives

    SΓq=φ0.                                                   (2.4)

For completeness, convolution by Φ followed by L is legitimate here because φ0 is compactly supported; distributional derivatives commute with convolution and Φ*(Lφ0)=(LΦ)*φ0=−φ0. Thus there is no radiation or spectral exception in (2.4).

## 3. Proof of Statements A and B

Let g∈A_D. The field p−SΓg has zero whole-wall trace, homogeneous Helmholtz equation in G, and outgoing scattered part. Direct exterior uniqueness therefore identifies it with U. Consequently SΓ(g−h)=0 in G and has zero trace on Γ. Let φ=SΓ(g−h)|D. It belongs to E_D, is smooth up to Γ, and (2.2) gives

    g−h=∂νφ.

Conversely, for any φ∈E_D, (2.4) shows that h+∂νφ lies in A_D and has exactly the same exterior potential as h. This proves (A1), including arbitrary initially rough normal densities. Applying the interior normal trace to SΓg=p+φ proves (A2). In fact membership in A_D forces such a density g to be smooth; no rough kernel is discarded.

For two walls, apply the preceding exterior identification separately. Equality of the complete far fields of −S_jg_j is exactly equality of the actual scattered far fields. This proves B. Moreover, replacing g_j by g_j−C_Dj(g_j)=h_j preserves the exterior potentials individually. Thus a normal-data correction cannot destroy a counterpair that already meets both complete Dirichlet equations on two legal walls. Treating the representation-density ambiguity as a further shape obstruction would be incorrect.

This distinction does not license an interior Dirichlet-to-Neumann map at resonance. To reconstruct the interior from Dirichlet values one still needs its full Cauchy relation. The point is different: exterior scattering is uniquely fixed by the complete Dirichlet boundary equation even if a chosen SINGLE-LAYER DENSITY is nonunique.

### 3.1 A usable gluing test on an actual physical patch

Here is the precise physical matching implication for a freely proposed cavity eigenfield, without a DtN operator. Let V be a connected open subset of G, and let f solve Lf=0 in V. Suppose there is a ball B centered on Γ such that B∩V=B∩G is the exterior side of the original smooth wall. Assume f is H¹ and smooth up to this patch, with f=0 and ∂νf=h on B∩Γ. Then f=U on ALL V. Indeed v=f−U has zero Dirichlet and Neumann data on the patch. Extend v by zero to B∩D. The value and derivative jumps both vanish in (2.1), so its extension is a homogeneous distributional Helmholtz solution in B. Elliptic regularity and analyticity make it zero throughout B because it is zero on the interior open side. Unique continuation through connected V gives f=U there.

If, in addition, V is bounded, f never vanishes in V, and f has continuous zero extension at EVERY point of ∂V∩G, this identifies V as a bounded GLOBAL nonzero component of U. At a boundary point in G, continuity of U and equality inside V imply U=0; a path in the global nonzero set cannot exit V there. This last boundary hypothesis is explicit: H¹_0(V) by itself is not substituted for pointwise control at arbitrary irregular boundary points.

Thus for candidates which genuinely abut an original physical wall in a collar, exact complex normal matching on one open patch suffices for analytic identification; a nonzero rigorously evaluated dual projection of the mismatch already rejects that candidate. It does not supply existence of such matching. Components separated from all original walls, or touching only without such a patch, are outside this additional conditional test. Section 5 executes the rejection on the whole inner spherical wall using one exact projection of the FULL field.

Primary-source grounding, located after this derivation: Emilia Blåsten and Hongyu Liu, *Recovering piecewise constant refractive indices by a single far-field pattern*, paper_id/arXiv id `1705.00815`, theorem_id `Lemma 3.8`. Its complete statement is: if O⊂Rⁿ is a connected Lipschitz domain, Γ₀⊂∂O is a nonempty relatively open subset, w∈H²(O) satisfies (Δ+c)w=0 for constant c∈C, and both Dirichlet and Neumann data vanish on Γ₀, then w=0 in O. The downloaded proof explicitly extends by zero across the patch and propagates by analyticity. The terminology is ordinary scalar Cauchy data, not scattering data. Its global Lipschitz premise is not asserted for our rough V: our argument uses a smooth physical half-ball only, then interior continuation in V. Thus the local proof technique applies, while the lemma is not blindly applied to the whole rough component. No result for the paper's piecewise-constant media is imported.

## 4. Exact actual-unit-plane resonance test

Take the admissible ball D=B_a(0), a=π/k. Put φ(r)=sin(kr)/(kr), continuously extended at zero. It solves Lφ=0, φ(a)=0, and

    q=φ'(a)=−k/π.

The constant sphere layer can be integrated directly. For r<a,

    S_Γ1(r)=a exp(ika) sin(kr)/(kr),

and for r>a,

    S_Γ1(r)=a sin(ka) exp(ikr)/(kr).

At ka=π this gives SΓq=φ inside and zero outside, exactly. Let h be the ACTUAL full normal density for the coefficient-one plane at the original direction d. For every complex c,

    g_c=h+cq

satisfies the complete Dirichlet layer equation and has exactly the same full exterior field/far field as h, while

    C_D(g_c)=cq.

Thus even the actual incident plane, an actual admissible ball, the entire angular field and exact outgoingness do not identify an arbitrary layer density with the actual normal trace. The missing datum is not a small numerical residual: it is the exact nonzero constant −ck/π. No finite-mode replacement of the physical field has been made; only an invisible exact kernel direction was added to the FULL actual density.

## 5. A complete two-wall source which fails actual unit-plane normal matching

This is an auxiliary cavity source attached to an ACTUAL admissible inner-ball geometry, not an original counterpair. Let

    a=π/(2k), b=3π/(2k), V={a<|x|<b},
    f(r)=a sin(k(r−a))/r.

Then Lf=0 in V and f vanishes on both complete spherical walls. With q_b=f'(b)=−k/3 and h_a=f'(a)=k, the exact extension source is

    L(1_Vf)=−q_b δ_(r=b)+h_a δ_(r=a).                         (5.1)

Both original and outer walls are retained. For EVERY observation direction, their source moments are respectively

    −4πa and +4πa,

because the moment of a constant density c on radius R is 4πR²c j0(kR). Hence the whole source is exactly nonradiating, while neither summand is nonradiating.

This model nevertheless cannot be the restriction of the actual unit-plane field of D=B_a. Its inner normal density is the constant k. The actual field has the full convergent spherical expansion

    U(r,t)=sum_(l≥0) (2l+1)i^l [j_l(kr)
             −j_l(ka) h_l^(1)(kr)/h_l^(1)(ka)] P_l(t),
    t=x·d/|x|.

This follows by the Legendre expansion of the coefficient-one plane and separation of the exterior radial equation, retaining all l. The real-axis Hankel denominator is nonzero: the Wronskian of j_l,y_l equals 1/z², so they cannot both vanish. The normal coefficient of P_l is

    k(2l+1)i^l [j_l'(ka)−j_l(ka)h_l'(ka)/h_l(ka)]
      =−ik(2l+1)i^l /[(ka)²h_l(ka)].                           (5.2)

Only the l=1 coefficient is needed to disprove equality to a constant; this is a projection of the full physical solution, not a truncated solution. At ka=π/2 it equals

    3k/(1−iπ/2) ≠ 0.                                         (5.3)

Thus the completely repaired whole source passes every on-shell moment test yet fails the actual unit-plane old-wall normal matching EXACTLY. No scalar amplitude multiplying f repairs its missing l=1 trace. This gives a concrete physical compatibility screen beyond source cancellation, but only a diagnostic exclusion of this shell construction. It does not exclude arbitrary actual components or arbitrary walls.

There is no summation or truncation issue in the decisive projection (5.3). Project the actual smooth field onto P1 at each radius. The incident coefficient is (3/2) integral_(−1)^1 exp(izt)t dt=3i j1(z). The projected scattered coefficient solves the radial l=1 equation and is outgoing, hence is a multiple of h1. Its value at r=a fixes that multiple. Differentiation gives (5.3) directly for the actual complete field.

The l=0,1 Wronskians, the radial PDE, both wall values, both source signs, their exact moments, and (5.3) are checked by exact symbolic arithmetic in exact_tests_stdlib.py. Their proofs above are independent of a floating-point experiment.

### 5.1 A stronger hostile source with phase winding and two real eigenfields

The preceding radial shell is real and already fails the known independent-phase condition. The following exact auxiliary model removes that easy defect. Let α and β be the unique roots of tan z=z in (π,3π/2) and (2π,5π/2), respectively. Existence and uniqueness follow because tan z−z rises strictly from a negative value to +infinity on each interval; its derivative is tan²z. There are no intervening positive roots where tan z is negative. Thus these are consecutive positive zeros of j1.

Choose an orthonormal frame e1,e2,e3 with e3 perpendicular to the FIXED original d. Put r=|x|, Y(x)=(x·e1+i x·e2)/r, and

    f(x)=j1(kr)Y(x),
    V={α/k<r<β/k} minus the e3 axis.

This is an exact complex Helmholtz eigenfield, nonzero throughout the connected V, zero on its whole boundary, and with two independent real parts. It is a global bounded nonzero component of the auxiliary entire l=1 Helmholtz field; that field is NOT a physical incident-plane scattering solution. The axis is a zero set, not an extra material wall. Around any axis-linking circle its phase winding is one. Writing x1=x·e1, x2=x·e2 and f=a(r)(x1+i x2) with real a(r)=j1(kr)/r gives

    J=Im(conjugate(f)∇f)=a(r)²(−x2 e1+x1 e2).

Hence integral_V J=0 by angular symmetry, and J·d takes both signs because d is perpendicular to e3. The extension is compact H¹ and has the whole two-sphere source −q_outer δ_outer+q_inner δ_inner; no line source occurs on the axis because f is smooth there and vanishes linearly. Its full on-shell moments vanish by compact support, retaining both spheres.

It nevertheless fails the actual unit-plane normal matching on the old admissible ball B_(α/k). Its inner normal q_inner=k j1'(α)Y has spherical mean zero. For the ACTUAL unit-plane ball, projecting onto l=0 alone gives the mean physical normal

    h_mean=k[j0'(α)−j0(α)h0'(α)/h0(α)]
          =−ik/[α²h0(α)]=k exp(−iα)/α ≠0.

The last equality uses h0(z)=−i exp(iz)/z and the checked l=0 Wronskian. Thus this stronger candidate already has two real phases, a nonzero phase period, zero mean current, and both longitudinal current signs, yet one exact mean-normal projection rejects physical matching. Its phase topology cannot replace the actual incoming datum. This remains a diagnostic source test, not an original counterexample and not a general exclusion theorem.

## 6. Proof of Statement C and the limit of the new filter

The B4 cutoff argument proves that the extension w=1_VU is compact H¹, even if ∂V has partial physical-wall contacts or irregular zeros. Convolution gives Sζ=S(Lw)=−w with no decomposition of its possibly rough source. Equation (2.3) then yields

    p−S(μ−ζ)=p−Sμ+Sζ=W−w.

This proves C2. Since w=0 in D, Sμ'=p in D. Since w is compact, T equals U outside a ball, so the exact incoming plane and all outgoing modes are unchanged. On V one has w=U, so T=0 there as well. No old-wall source has disappeared by fiat: it is μ−ζ. On a smooth split ∂V=Σ∪Γ_V, it is precisely

    μ'=hδ_(Γ\Γ_V)+qδ_Σ,

using ζ=−qδΣ+hδΓ_V. Partial contacts and rough pieces must continue to be treated by μ−ζ itself.

If D'=int closure(D∪V) is admissible, continuity of W,w makes T zero on closure(D∪V), and hence on ∂D'. Outside D' it equals U on its domain of definition and solves Helmholtz. Its scattered part is outgoing and its boundary trace is zero. Exterior uniqueness identifies T with the actual field of D'. Distinctness holds because V is a nonempty exterior open set. This proves the conditional last part of C.

The precise lesson is that the fixed-plane interior reproduction is a meaningful test for a freely proposed eigen-source (Section 5), but it is automatic for the source formed from an ACTUAL component. The density filter in A cannot turn that automatic property into an exclusion. It also cannot be used to claim a new obstacle exists before its whole boundary and connected exterior are proved.

## 7. Failed attempts retained and the first genuine open arrow

1. **Plane-gauge energy attempt.** For v=exp(−ikd·x)U one has Δv+2ik∂dv=0. Multiplication by conjugate v on a bounded zero component produces the conjugated Dirichlet energy identity. The drift term is exactly the phase/current term already present; its sign is not positive. The gauge is unitary in L² and an invertible multiplier on H¹_0(V), and cannot rule out the same eigenfunction it merely rewrites. No amplitude or normal matching to the physical field follows.
2. **Nonradiating source plus full normal equation as a new shape obstruction.** Statement A at first appears to supply an extra restriction. Section 3 proves that, once a complete legal-wall Dirichlet equation is met, the normal defect is exactly removable by an invisible eigen-density. Thus this is a representation filter, not a new independent shape exclusion. The resonant actual-ball example is an exact hostile test.
3. **Whole source cancellation supplies the correct old-wall density.** Refuted by the annular model: the moments cancel on all directions with both walls retained, but its constant old-wall derivative disagrees with the actual unit-plane l=1 derivative.
4. **Add all interior plane-reproduction tests to an actual component.** They are automatically met by the rough subtraction identity C2. This supplies no contradiction and no boundary regularization.

Exactly one first open arrow for this lane is:

    Show that the complete zero-wall/Cauchy matching to the ACTUAL unit-plane field
    cannot occur for any bounded global component, or realize one with an
    admissible whole replacement wall.

The finite-dimensional eigenspace, invisible source identities, fixed-wall density filter, and an auxiliary annulus do not close this arrow. No theorem above states that such a component is impossible. No admissible second wall has been produced.

## 8. Reproducibility and scope

Run the installed interpreter on exact_tests_stdlib.py; see exact_tests_stdlib.stdout.log and exact_tests_output.json. The carrying script uses only standard-library Fraction arithmetic and a fully included symbolic polynomial ring. The initial SymPy script failed because SymPy is not installed; its full source and real failure log are preserved as exact_tests.py and exact_tests.stdout.log, with additional rejected_sympy copies. No runtime or package was installed or replaced. No external model, verifier, Git/Goal action, or child agent was used. The proof and tests concern exact analytic identities; no floating computation is promoted. Search payloads, the downloaded primary paper/extracted text, failed attempts, memory records, dependency graph and checksums are retained in this assigned directory or the mandated native memory channel.

Terminal verdict: CHECKPOINT.
