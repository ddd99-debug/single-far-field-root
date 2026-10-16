# R003/R1 — independent frozen arrival-measure audit

RH_MODE=RETHLAS_ONLY. Role: fresh nonauthor reviewer R1, depth one, no children. Model policy: gpt-6-astra / ultra. Parent RUN_ID: 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf. This is a bounded audit of two necessary-condition theorems, not an audit of a whole-target proof. The first report is frozen and hashed before any findings are sent to the root. No other R003 review report was read.

## 1. Result and exact scope

I find no material mathematical error in A's exhaustion-measure conclusion or M's angular-arrival conclusion under their stated conditional hypotheses. The source equations survive the limiting operations, including at zeros of the actual entire coefficient H. The local continuity argument really applies to the actual source integrals; it is not an appeal to an inherited approval label. The two-phase equations, canonical logarithmic sheet, fixed k,d, and coefficient-one incident wave are retained.

These are two separate conclusions. A controls every subsequential weak limit constructed from its chosen exhaustion; reflection requires its invariant exhaustion. M constructs a particular probability measure by angular limits of a disk cover. M proves entire-Q genericity for this angular measure. The frozen text does not identify that measure with an arbitrarily chosen A weak limit. In particular, this report does not transfer M's H/H# avoidance to every A measure. A's word “arrival” denotes finite accumulation support; a path realization of every A support point is not supplied. M supplies an almost-everywhere angular path realization of its own measure.

Neither conclusion excludes the hypothetical strict nested configuration. Both are conditional on that configuration and M004's actual component. They do not reduce arbitrary pairs of original obstacles to strict nesting. No assertion about the original general uniqueness problem is promoted.

The source literature has genuine typographical defects, and M compresses one Green-function comparison. Section 6 below gives the exact corrections and identifies reviewer-authored explanatory expansions. Those expansions are not being passed off as a separately independently approved new lemma.

## 2. Frozen bytes and reading record

The MANIFEST was read before the candidates. Both candidate SHA-256 values were recomputed and matched before candidate contents were read.

| Object | SHA-256 | Actual reading |
| --- | --- | --- |
| Frozen A_BOUNDARY_MEASURE_001.md | `8d1b0caa1b2babee5718bf20466f82c22933fb7d5280142c2a3452ddf2e00208` | Full, 217 lines, 19,667 bytes |
| Frozen M_ANGULAR_ARRIVALS_001.md | `5af2132d1a9fe2d31d9995a744b34f2e4fa7e910b13ff5c48ea9d8063f3c3ffe` | Full, 103 lines, 13,880 bytes |
| Frozen MANIFEST.json | `c5364fe5a5dfb908aea06fd7f61df062b173d1c017dab10763109882c157b043` | Full |
| Original data/cb2d/CB2D-R001-20261016.md | `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876` | Full, 60 lines |
| Workspace AGENTS.md | `8c1464eb610729e451b0aefedfbba126b30d1c48ec0fd943f9ca9cdbd53b38d8` | Full, 238 lines |
| R002 math/M_GLOBAL_LOG_LIFT_004.md | `780edeb09f6c76a107cc8198fedcbe8857633cd24c04445bf3806caab5e0e1ea` | Full, 143 lines |
| R002 lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md | `e6f55def0a64e49d7b0180d9492a5f66aed21187eb769c8b5eb896824da801dc` | Full, 134 lines |
| R002 lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md | `f2f9683713a76ecf89fe7ea2d066152b1ed5b9d6e0161aa29a50f127988890e3` | Full, 327 lines |
| R002 math/M_DIAGONAL_CORNER_BARRIER_008.md | `1bda437630ff3671790a918fe82fb9d48010cbab29efc9c1dc4c75798f790e6f` | Full, 98 lines |
| R002 lanes/L/FIRST_REPORT.md | `98f6bc5bde69e222353f0a4ad2fa4a9aa8bfae33909a67fac7ddf9a7f410e96c` | Full, 157 lines; expressly assigned bearing evidence |
| runtime/A/downloads/Sunder_Riesz_representation.txt | `26df86cccc405b0b0886e985a0d255c35eefdeebe3f427127a6cc76d755d837c` | Lines 1–276; compact-metric proof ends at 260 |
| literature/M/rutgers_complex_variables.txt | `143f482f8eecac614675eb838a1d67f9e717bcd29c68219086783e6732ceb40c` | Lines 1–65 and 2681–3030 |
| literature/M/krantz_1608.08685.txt | `e74a0bc983201b51c27af8f33f964a2679a2bbd530d649d6fa64fc9e6b75670f` | Lines 476–620, including full Proposition 5.3 proof |
| runtime/A/downloads/Rainer_Riemann_surfaces.txt | `42a0838d3a88f0ea4dfe18a9727e4dcea15fed165d558121be86195c40379cfd` | Lines 471–922 and 5260–5440 |

The R002 paths in the table are under `data/cb2d/CB2D-R001-20261016.refs/R002/results/`. The literature/M paths are under `results/cb2d/CB2D-R001-20261016/`. Exact UTC read records, byte lengths and ranges are in `runtime/R1/READ_LEDGER.jsonl`.

The isolated-end addendum is not needed by either argument and was not read or imported. Reading L's description of that addendum does not independently approve it. The alternative Rainer uniformization chain was inspected but is not imported; the used Rainer material is the explicit covering construction and elementary square-root calculation.

## 3. Preserved hypotheses and bearing source reconstruction

The original target quantifies over arbitrary preselected k>0 and d in S1, with p(x)=exp(ik d.x) of coefficient exactly one, all original smooth Jordan materials, their connected exteriors, actual q=partial_nu U, full complex angular far-field data, and only the scattered field outgoing. No analytic inner wall, smallness, nonresonance, star-shapedness, changed density, extra illumination, or finite-output replacement is introduced here.

The audited conditional setting additionally assumes an original strict nested equal-data pair, cl(D_-) contained in D_+. Let G=C minus cl(D_-), Gamma=partial D_-, G* its conjugate, and Omega=G x G*. This is an explicitly scoped hypothesis, not a new restriction on the frozen general target. Equal data identify the exterior fields outside D_+, so the actual inner field vanishes on Gamma_+. Its source remains the actual inner q.

For a0 in D_- and source a on Gamma, the ratio (z-a)/(z-a0) has zero index on every exterior loop: index is constant on the connected closed material, which does not meet that loop. Thus l_a(z)=log((z-a)/(z-a0)), normalized to zero at infinity, is a single-valued exterior holomorphic function. Its reflected analogue is defined on G*. Let

    J(t)=sum_{j>=0}(-k^2 t/4)^j/(j!)^2,
    t_a=(z-a)(w-conj(a)),
    H=-integral_Gamma J(t_a)q(a)ds,
    V=p-integral_Gamma E_k(t_a)q(a)ds
        +(1/(4pi))integral_Gamma J(t_a)[l_a(z)+l_a*(w)]q(a)ds.

Here E_k is the entire Hankel regular part displayed in I, including iJ/4 and the harmonic-number series. The actual kernel is E_k-J log(t)/(4pi); the characteristic incident exponential is exactly exp[(ik/2)(e^(-i alpha)z+e^(i alpha)w)]. On the physical branch,

    U=V-H L/(4pi),  exp L=(z-a0)(w-conj(a0)).

The reflected phase uses E_k^c, conjugate(q), and p#=p^(-1); it is not asserted outgoing. Compact-source separation proves H,H# entire and V,V# holomorphic on Omega.

I checked the bearing M004 mechanism, rather than inferring correctness from L's verdict. F is nonzero because otherwise Rellich gives s=0 and the whole zero wall trace would require p=0. The actual Bessel source expansion gives

    H(r theta)=(e^(-i pi/4)F(theta)e^(ikr)
                 +e^(i pi/4)F(-theta)e^(-ikr))/sqrt(2pi kr)
                +O(r^(-3/2)).

If D=VH#-V#H vanished identically, the physical skew product U conjugate(H)-conjugate(U)H would vanish. For c=d.theta outside {-1,0,1}, its four frequencies c-1,c+1,1-c,-1-c are distinct. Averaging against each inverse exponential on [T,2T] gives all coefficients zero; continuity then contradicts F nonzero. This uses the fixed unit plane wave and the correct two-dimensional normalization.

The actual outer pairing integral_Gamma+ q_+ conjugate(H) ds=-||F||_2^2/(2pi) gives a physical arc with H nonzero. The smooth outer zero wall is analytic locally, including critical points: for a nontrivial real projection of U the lowest homogeneous Taylor term is a harmonic polynomial with simple angular roots; signed radius and the analytic implicit-function theorem identify the smooth wall germ with the analytic root. This imposes no analytic assumption on Gamma.

Normalize the closed irreducible determinant curve C containing that germ. Its finite local branch disks give a connected Riemann surface S and a finite proper normalization nu:S->C->Omega. This is ambient properness over compact subsets, not properness of either coordinate projection. The R002 local-branch construction and its properness argument are explicitly reconstructed in the supplied M004/L chain; I do not import any three-dimensional physical theorem from their source names.

On S, 4pi V/H is meromorphic. On the starting complex germ it equals L. The complement of the discrete zeros of H is connected, so exp(4pi V/H)=P there. Differentiation gives R'=P'/P; P has no zero in Omega, so R has no pole at any zero of H. Holomorphic extension gives everywhere

    exp R=P,  4pi V=HR,  4pi V#=H#R.

The last identity follows first where H is nonzero from D=0 and then by continuation. This pays the actual lift and both phases. It does not continue V through Gamma. This review is not a new full audit of the general scattering foundation or of all remote R002 literature dependencies.

## 4. Actual finite source continuity and branch-qualified equations

This is an essential bearing step for both new theorems. Near any finite point of cl(G) x cl(G*), choose a local logarithm L0 of P; a0 stays strictly inside the material. The source integrand splits into an entire part and the sum of two single logarithms,

    J((z-gamma(s))(w-conj(gamma(s))))q(s) log(z-gamma(s)),
    J((z-gamma(s))(w-conj(gamma(s))))q(s) log(w-conj(gamma(s))).

The normalized logarithms differ from these by locally smooth terms and the already fixed branch constants. The actual smooth-wall source q is smooth by the original boundary regularity. For the continuity conclusion even bounded smooth local amplitudes suffice.

In a short tubular chart, if gamma(s0) is the nearest wall point and t the signed normal distance, smooth embeddedness gives

    |gamma(s)-z| >= c sqrt((s-s0)^2+t^2).

The imaginary part of the chosen local one-sided logarithm is bounded. Its absolute integral over a source interval of length delta is bounded by C delta(1+|log delta|), uniformly for exterior approaches near that interval, including tangential approaches. The entire coefficient J and q are uniformly bounded for the other characteristic coordinate in a fixed finite compact neighborhood. On the complementary source arc the integral converges uniformly. First remove the local arc, pass to the limit on the complement, and then let delta decrease to zero. This proves one-sided continuity. At a corner there are still two single-log integrals, not a product of logs; the same estimate applies to each, even when the singular source locations coincide. Thus V,V# have continuous actual exterior-product traces at every finite closure point.

For context I also checked M008's stronger derivative mechanism: subtract the value of the smooth Cauchy density at the nearest source point; the quotient is uniformly bounded locally by the displayed distance estimate. The constant-density term is a winding term plus a smooth cutoff remainder. Integration by parts using partial_z(1/(z-gamma))=-(1/gamma')partial_s(1/(z-gamma)) transfers further derivatives to smooth densities. The same estimates are uniform in the other variable. Only continuity, not the diagonal corner exclusion or this stronger C2 conclusion, is required for A/M.

N2b's source-parameter logarithms have exterior-minus-interior jumps -2pi i 1_{s>t} in z and +2pi i 1_{s>u} in w, for the counterclockwise source orientation. Integrating those jumps in the full source formula yields the mixed relation

    U^ee(gamma(t),w)=U^ie(gamma(t),w)-(i/2)A_t[q](gamma(t),w),

and its conjugate-density companion. The interior identity p=Sq and real-slice holomorphic uniqueness give U^ii=U#^ii=0 on D x D*. Combining the two jumps at a corner gives

    U^ee(gamma(t),conj(gamma(u)))
      =(i/2)integral_u^t J((gamma(t)-gamma(s))
                         (conj(gamma(u))-conj(gamma(s))))q(s)ds,

with conjugate(q) for the other phase. A deck change contributes the full-wall period -(i/2)H per turn. Therefore the actual arriving R fixes the oriented path and integer; neither is selected after observing a zero. The mixed potential cannot be dropped, and an off-diagonal corner cannot be replaced by the physical diagonal. The signs also reproduce U_z gamma'=iq/2 at t=u.

Consequently, whenever finite z,w,R converge along S, both identities 4pi V=HR and 4pi V#=H#R pass to exactly those finite traces, even when H=0. There is no division by H in this limiting step. No continuation across a smooth source wall has been proved or used.

## 5. Independent reconstruction of A

### Exhaustion and harmonic measure

S is noncompact, since a compact Riemann surface has only constant holomorphic functions and z is nonconstant on the physical wall germ. Choose a nonnegative smooth proper exhaustion; an ambient proper exhaustion pulled back through nu also suffices. Averaging with its tau-pullback preserves properness. Increasing regular values and the connected sublevel components containing s0 give smooth relatively compact domains S_n with nested closures and union S. Compact paths from s0 establish that the components exhaust all of S. Their boundaries escape every fixed compact subset.

For continuous data on a compact smooth exhaustion boundary, the Perron family of continuous subharmonic minorants is nonempty and bounded above. Finite maxima and Poisson replacement on an interior coordinate disk produce an increasing bounded harmonic sequence. Harnack convergence and insertion of any competing minorant identify its limit with the envelope on that disk. Smooth boundary points have exterior tangent disks. If B(a,r) is tangent at b0 and b1=(a+b0)/2, then log(r/2)-log|z-b1| is negative on the domain and vanishes only at b0 locally. Its negative, clipped against a positive constant and extended, is a positive superharmonic barrier. This establishes attainment of the continuous boundary values. Maximum principle gives uniqueness, positivity, linearity and preservation of constants.

Compact-metric Riesz representation therefore gives a probability omega_n with u(s0)=integral u d omega_n for every harmonic u defined near cl(S_n). Involution invariance follows from uniqueness after composition with tau. No boundary regularity or finite topology of the ends of S was used.

### Tightness, nonzero reciprocal coordinates, and moments

Set c=2log rho and

    f=rho/(z-a0), g=rho/(w-conj(a0)), h=1/(1+R-c).

Since Re R=log|(z-a0)(w-conj(a0))|>c, these three functions are holomorphic, nonzero and strictly bounded by one. Thus eta=(f,g,h) takes values in the open unit polydisk. For each j in {f,g,h}, u_j=-log|j| is nonnegative harmonic and has exactly constant omega_n-integral u_j(s0). Markov's bound is

    (eta_*omega_n){|j_coordinate|<epsilon}
        <= u_j(s0)/log(1/epsilon).

Compactness of K=closed unit polydisk gives weakly convergent subsequences: diagonal extraction on a countable uniformly dense set of continuous functions yields a positive normalized limiting functional and Riesz supplies its measure. The open-set direction of weak convergence is correctly used: mu(O)<=liminf mu_n(O). Hence the same estimate holds for the limit, and decreasing epsilon to zero shows mu{FG0H0=0}=0. This excludes logarithmic-sheet infinity as a carrier of limiting measure, not as a possible exceptional escape sequence.

Every holomorphic polynomial Q composed with eta is bounded and harmonic componentwise. Its boundary expectation is its value at s0, and continuity on K passes that equality to the limit. For continuous plurisubharmonic psi on a neighborhood of K, psi composed with eta is subharmonic; its Dirichlet harmonic majorant on S_n gives the Jensen inequality, which also passes by continuity. No unbounded test function is passed through weak convergence.

### Ambient properness and actual finite support

Away from FG0H0=0, the inverse formulas

    z=a0+rho/F, w=conj(a0)+rho/G0, ell=c-1+1/H0

are continuous. Every surviving support point can be approximated by points on eta(partial S_n) with n tending to infinity; otherwise a neighborhood with eventually zero measure would contradict weak convergence. If its limiting base were in Omega, a small compact ambient neighborhood would contain the late bases, and properness of nu would trap those boundary points in a fixed compact subset of S. That contradicts exhaustion escape. Thus at least one finite coordinate lies on its source wall. This proof neither requires nor implies a proper coordinate projection.

The continuity proved in section 4 and continuity of H,H# now pass the two full equations and exp ell=P to this support. The limiting ell is the canonical R limit. It may be recovered even at H=0 because the bounded coordinate h, not V/H at the endpoint, was used.

### Reflection and domination

The ambient involution j(z,w)=(conj(w),conj(z)) preserves D=0 and fixes the initial real wall germ. It therefore preserves its global irreducible component and lifts to an antiholomorphic involution tau of the normalization, by reflecting the local primitive branch disks. The physical oval lift is fixed. Since R is real on the starting physical arc, the identity theorem gives R(tau s)=conj(R(s)). Hence eta intertwines tau with iota(F,G0,H0)=(conj(G0),conj(F),conj(H0)). An invariant exhaustion makes mu invariant.

Let B_z and B_w be the two source-face events, and B_c their intersection. Their union has full mass and reflection exchanges them. Inclusion-exclusion gives mu(B_z)=mu(B_w)=(1+mu(B_c))/2>=1/2.

For nonnegative continuous b on Gamma, inversion rho/(z-a0) identifies the exterior plus infinity with a bounded smooth Jordan domain. The compact bordered Dirichlet construction gives a nonnegative bounded harmonic extension u_b, continuous on its compactified closure. Bounded harmonic functions have a removable isolated point at infinity, so this is also the unique bounded exterior solution. The function u_b composed with z is harmonic on S and a continuous function of F on the compact inverted-exterior closure, including F=0. Since all measures are supported on that closed set, ordinary continuous-function weak convergence applies (or extend the function continuously to K). Thus

    integral u_b(z) dmu = u_b(z0).

Restricting the left side to B_z only decreases it, giving integral b dnu_z <= integral b d omega_G^{z0}. Positivity/order of regular Borel measures on compact Gamma gives nu_z<=omega_G^{z0}. There is no sign assumption on q. Arclength absolute continuity is not used.

These arguments establish the exact A monomial identities, Jensen inequality, finite full-source support, reflection and harmonic-measure domination within the conditional scope.

## 6. Independent reconstruction of M and classical sources

### Exact imported statements and provenance

1. **Compact-metric Riesz representation.** For compact metric X and a complex-linear positive functional T on C(X,C), there is a unique finite positive Borel measure m representing T, with m(X)=T(1). Source: V. S. Sunder, *The Riesz representation theorem*, September 12, 2007; paper_id=Sunder-Riesz-2007; theorem_id=2.1; arXiv_id=not applicable. The full compact-metric argument, including positivity/norm equivalence, reduction through the Cantor product, and uniqueness, was read at lines 1–260; reading continued to 276. Its scope matches compact exhaustion boundaries and K exactly.

2. **Universal cover and lifted complex structure.** Every connected manifold has a connected simply connected covering manifold. A local homeomorphism to a Riemann surface has the unique pulled-back complex structure making it locally biholomorphic. A continuous map from a simply connected, path-connected, locally path-connected space lifts uniquely after a lift of one base point is fixed. Source: Armin Rainer, *Riemann Surfaces*; paper_id=Rainer-Riemann-Surfaces; theorem_id=4.2/4.3, 3.5 and 3.14; arXiv_id=not applicable. The path-class construction, topology, Hausdorff separation, path/homotopy lifting and proofs were read at lines 471–922. In the proof of 3.14, line 690's “Y is simply connected” must be “Z”; the hypothesis and immediately preceding path choice justify this variable correction. For 3.5 one uses an individual local inverse sheet, not the entire inverse image of a multiply covered chart.

3. **Hyperbolic uniformization.** A simply connected Riemann surface admitting a nonconstant bounded subharmonic function is biholomorphic to the disk. Source: Xiaojun Huang, *Lectures Notes on Complex Variables II*; paper_id=Huang-Complex-Variables-II; theorem_id=3.3.4, with Perron/Green dependencies 3.2.3, 3.2.6, 3.2.7(2), 3.3.3; arXiv_id=not applicable. Definitions and the entire bearing proof were read at lines 2681–3030. I do not import 3.2.7(1), the unsupported claim about a bounded nonconstant harmonic function on every surface of the stated type.

4. **Angular uniqueness with no growth hypothesis.** If F is holomorphic on the unit disk and has nontangential limit zero on a subset of its circle of positive Lebesgue length, then F is identically zero. Source: Steven G. Krantz, arXiv:1608.08685; paper_id=arXiv:1608.08685; theorem_id=Proposition 5.3 and Remark 5.4; arXiv_id=1608.08685. The statement, complete printed proof, neighboring Hardy-space context and the explicit radial-limit warning were read at lines 476–620. M supplies a direct proof, checked below, so it does not rely on the printed proof's abbreviated Lipschitz conformal-boundary transfer. No several-variable theorem is imported.

The routine disk Poisson formula, maximum principle, elementary measure convergence and holomorphic identity principles are applied in their explicitly displayed elementary forms. No literature statement about arbitrary smooth-wall analytic continuation is imported.

### Disk cover and the corrected Green-function proof

The path-class cover of S inherits complex charts. Its pullback of f is bounded and nonconstant, because f is nonconstant on the actual physical germ and the cover is onto. Thus |f|^2-1 is a bounded nonconstant subharmonic function. This supplies the exact hyperbolic hypothesis on the simply connected cover; no classification of ends or global coordinate degree is involved.

I checked the Green-function route in the supplied notes, with the following corrections forced by its proof. The continuous Dirichlet Perron family must use boundary inequality, not equality; otherwise the displayed constant subsolution is not in the family. In the Green bound, let C_r=max_{|phi|=r}v, C_1=max_{|phi|=1}v and lambda_r=max_{|phi|=1}omega_r<1. The two maximum-principle comparisons are

    C_r+log r <= C_1,  v <= C_r omega_r outside U_r,
    C_1 <= lambda_r C_r,

and therefore C_r<=-log r/(1-lambda_r). The coefficient in the second comparison is C_r, not the printed C_1. The envelope g, rather than every subsolution v, is harmonic. Also g is nonnegative, and strictly positive away from its pole; the printed “g<=0” cannot be retained. The elementary compactly supported -log|phi| competitor and the upper bound show g+log|phi| is bounded on a punctured coordinate disk, so it extends harmonically. These are dictated sign/name corrections, not new assumptions.

For clarity, the exterior barrier used there is obtained by clipping a bounded negative nonconstant subharmonic function to equal -1 on a chosen compact disk, solving zero/one compact annular Dirichlet problems, and taking their Perron limit omega. One has 0<omega<1 outside the disk and omega=1 on its boundary. The strict inequality follows because the original subharmonic bound is strictly above -1 somewhere outside. This supplies the bound used in the preceding display.

On a simply connected surface the conjugate period of the unit logarithmic Green pole is an integer multiple of 2pi; exponentiation gives a holomorphic disk map Psi_p with |Psi_p|=e^(-G_p), whose only zero is a simple zero at p. Correct disk automorphisms use denominator 1-conj(a)z, and the primitive is normalized to agree with the initial local map. These fix the source's dropped conjugate and additive-constant/sign typos.

There is one compressed detail in M's phrase “minimality gives.” For B_q(Psi_p), the comparison function -(1/n)log|B_q(Psi_p)| can have extra logarithmic poles if another preimage of Psi_p(q) exists. It need not be harmonic away only from q before injectivity has been proved. The needed comparison nevertheless follows directly from the same maximum principle: for every compactly supported Green subsolution v at q, v+(1/n)log|B_q(Psi_p)| extends subharmonically across q and with value -infinity at any additional zeros, is nonpositive outside a compact set, and hence is nonpositive everywhere. Taking the envelope proves

    G_q <= -(1/n)log|B_q(Psi_p)|.

**Reviewer-authored explanatory expansion:** the preceding extra-zero argument makes the compressed comparison explicit. It is not an independently approved new repair theorem and should be included if a standalone elementary uniformization proof is promoted. It establishes that the candidate did not silently assume injectivity while proving it.

Exponentiating the inequality gives |Psi_q|>=|B_q(Psi_p)|^(1/n)>=|B_q(Psi_p)|. Evaluate at p and interchange p,q to obtain equality of |Psi_q(p)| and |Psi_p(q)|. The quotient B_q(Psi_p)/Psi_q is holomorphic, bounded by one, and attains modulus one at p. It is constant of modulus one. Since Psi_q has only the zero q, Psi_p is injective.

The last planar Riemann-mapping step has exact hypothesis: a nonempty simply connected proper open subset of C is biholomorphic to the disk. As an additional reviewer-authored background expansion, its needed bounded-image case can be checked by the elementary square-root argument in Rainer Lemma 27.3, lines 5334–5354. If the injective image Y of Psi_p is a proper subset of the disk containing zero, choose an omitted point a. A holomorphic square root of (z-a)/(1-conj(a)z) exists on Y. Postcompose it with the disk automorphism sending its value at zero to zero. The resulting map h has |h'(0)|=(1+|a|)/(2sqrt(|a|))>1 and its only zero is zero. But the least Green comparison for h composed with Psi_p gives |h(Psi_p)|<=|Psi_p|, forcing |h'(0)|<=1. Contradiction. This is a standard-background expansion, not a new result independently approved by this reviewer. No unread alternative Rainer uniformization chain is invoked.

Thus the cover is conformally a disk and can be normalized by pi(0)=s0.

### Direct Fatou and Privalov arguments

For bounded holomorphic F=sum a_n zeta^n, Parseval on circles gives sum |a_n|^2<=||F||_infinity^2. The L2 boundary function with these nonnegative Fourier coefficients has Poisson integral exactly F. At every Lebesgue point xi the Poisson kernel on a fixed Stolz cone is bounded by C delta/(delta^2+t^2), delta=1-|zeta|. Splitting into the central interval, dyadic intervals and the distant complement yields convergence: the small-interval integral of the boundary oscillation is o(length), the dyadic weights sum geometrically, and the distant contribution tends to zero. This proves the full nontangential Fatou conclusion used for f,g,h.

I separately checked M's no-growth uniqueness proof. Fix a positive aperture. The suprema over the truncated cones are measurable (open strict-superlevel sets, or a countable interior approximation) and decrease to zero at every angle in the zero-limit set. Egorov and inner regularity supply compact E0 of positive length with uniform decay. The union U of those cone tails and an overlapping inner disk is connected, F is bounded there, and F tends uniformly to zero through U at E0. Compactness of E0 ensures partial U on the unit circle is contained in E0.

Let v be the disk Poisson integral of 1_E0. At any boundary point of U inside the disk, an arc centered at its angle, of length a fixed positive multiple of its boundary distance, misses E0; otherwise that point is interior to one of the cones. The Poisson mass of this arc has a uniform positive lower bound c. Hence v<=1-c there. For M>=max(1,sup_U|F|) and each integer N>0,

    log(|F|/M)+N(v-(1-c))

is subharmonic, bounded above, and has nonpositive boundary limsup everywhere on the bounded domain U. At E0 the logarithmic term tends to -infinity. The maximum principle applies without a smooth boundary theorem for U. At a radial point near a density point of E0, v>1-c, and this strict inequality holds on an open neighborhood. Letting N increase shows F=0 on that neighborhood and then identically. This proof has no hidden Hardy, Nevanlinna or other growth hypothesis. Radial convergence alone would not justify it.

Apply uniqueness to f,g,h. None is identically zero, so their Fatou limits are nonzero almost everywhere. The reciprocal formulas then give finite angular limits b,c,r of z,w,R. This is the finite-sheet assertion; h did not choose a new sheet.

### Interior-limit exclusion and actual-sheet equations

Suppose a good angle had limiting base P in Omega. The closed curve C contains P. Properness and finiteness of nu give a finite fiber above P, and all sufficiently small inverse neighborhoods lie in any prescribed disjoint neighborhoods of that fiber. Otherwise a sequence outside those neighborhoods would, by properness, have a convergent subsequence over P, a contradiction. The connected radial tail lies in one branch neighborhood; shrinking neighborhoods forces convergence to a single s in S.

An evenly covered coordinate disk about s then contains the entire late radial tail. That connected tail is in one inverse sheet, whose inverse map is continuous at s. The parameter r xi would consequently tend to an interior disk point, contradicting r xi->xi on the unit circle. This argument uses neither properness of pi nor a finite number of its sheets. Thus at least one finite base coordinate lies on Gamma or Gamma*.

At such a limit exp r=P(b,c). Choose a local branch L0 of log P near the finite base. On a connected late radial tail R-L0 is a single integer multiple of 2pi i. The integer is fixed by the original lift. Section 4's actual source continuity passes both phase equations to this r, with no endpoint division by H and no source term discarded.

### Entire-Q genericity and the real involution

If Q is entire on C2 and Q composed with nu is not identically zero, Q composed with nu composed with pi is holomorphic and not identically zero on the disk. At good angles its nontangential limit is Q(b,c), by finite coordinate convergence and continuity. If that value vanished on a positive-length set, the just-checked no-growth uniqueness theorem would force the pullback to vanish identically. Thus the zero-arrival set has measure zero. A countable union preserves this conclusion; an uncountable simultaneous assertion is not made. H,H# satisfy the hypothesis because on the starting physical arc H is nonzero and H# is its conjugate.

The real involution tau lifts uniquely to the disk fixing zero. The lift is antiholomorphic in local inverse charts; its square is a deck transformation fixing zero and is therefore the identity. An antiholomorphic disk automorphism fixing zero has the form e^(i theta)conj(zeta), and after a rotation is conjugation. It preserves normalized Lebesgue measure. The finite limit map is measurable and equivariant on an invariant full-measure set, so its pushforward probability mu_ang has the required swap/conjugation symmetry. Its two face events cover a full-measure set, giving the same inclusion-exclusion mass identity as for A.

Bounded polynomials in f,g,h obey the disk mean-value identity. Dominated convergence passes their expectations to mu_ang. This proves the stated moments for this particular measure; it does not justify integrating an unbounded source kernel or identifying mu_ang with an arbitrary A subsequential limit.

## 7. Errors, missing evidence, and limitations

No false implication was found inside the two scoped necessary-condition statements. In particular:

- The tightness estimate uses the correct weak-convergence direction and controls all three reciprocal zeros.
- Normalization properness is used only above compact subsets of Omega.
- The source trace is continuous for the actual smooth density at all finite mixed and corner points; no analytic inner wall is smuggled in.
- M's direct angular uniqueness proof supplies the no-growth result needed for arbitrary entire Q.
- Reflection gives equal face mass and conjugate equations, not a positive off-diagonal norm.

The actual source typos and the extra-zero Green comparison are recorded in section 6. They do not produce a counterexample to either necessary condition. The reviewer-authored expansions are labeled; a subsequent author revision incorporating them must still receive review by another nonauthor for that new text.

The following are missing conclusions, not false results established here: uniqueness of the A measure; equality between an arbitrary A measure and mu_ang; generic H/H# avoidance for every A measure; positive corner mass; forced physical diagonal arrival; a positive arc-correlation identity; uniform integrability for unbounded V,H or a source kernel; exhaustion of every topological end; and an obstruction to all original nonnested pairs. None is used to validate the scoped statements. In particular the M008 diagonal exclusion alone does not force the measure onto a forbidden diagonal.

No verifier service, Horizon, Lean build, Git, Goal tool or numerical computation was used. The terminal status is not a whole-target verification. Public review artifacts are stored in append-only native memory under the label R003/R1. Only local workspace files were read. The reading of Rainer supplied basic cover proof details, not an additional high-cost model role.

## 8. First open arrow and reproducibility

The one first open mathematical arrow toward the nested exclusion is:

**The original actual unit-plane-wave source and its complete two-phase boundary equations are incompatible with the finite, reflected, canonically sheeted arrival measures just constructed.**

Neither candidate proves that implication. The existence of these necessary measures is not itself a contradiction.

To reproduce: verify the frozen manifest hashes; read the original statement and the five named R002 files; reconstruct the canonical M004 lift; check the local single-log source estimate and the retained jump terms; repeat A's compact exhaustion/negative-log estimate and harmonic tests; read the exact classical proof ranges and corrections above; repeat M's Poisson/Fatou, direct Privalov and covering-tail arguments; keep mu_A and mu_ang distinct; finally verify that no unbounded source test has been passed through a weak limit. The report freeze manifest and SHA-256 checksums accompany this report. No mathematical or canonical control file is modified by this audit.

Terminal verdict: CHECKPOINT
