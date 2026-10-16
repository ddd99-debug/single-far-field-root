# R003 / R2_final / independent first report

Terminal verdict: CHECKPOINT.

Audit scope: AUDIT_FINDING_ONLY. Original CB2D uniqueness and complete N2/X2 exclusion: UNRESOLVED. Whole-target proof verification, formalization, and proof-assistant axiom checks: NOT_COVERED.

Reviewer: R2, nonauthor, gpt-6-astra / ultra, RH_MODE=RETHLAS_ONLY, depth one with no children. Parent RUN_ID: 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf. Problem: cb2d/CB2D-R001-20261016. Fixed T0: 2026-10-16T11:20:10Z. HARD_END: 2026-10-16T15:20:10Z. All access and outputs stayed in the R003 generation workspace. No R3 defect/final-source report or findings were read or received before this report's freeze. Earlier R2 joined-scope and corner-scope first reports remain unchanged.

## 1. Result and exact first open arrow

I find no blocking unsupported implication in the three frozen, scoped propositions as reconstructed below. The v2 corner proposition deliberately retains only a fixed C2 real extension and C2 graph, which suffices for its sign, countability, Lipschitz-domain, and branch assertions. It does not need the previous reviewer-authored smooth-extension supplement. The bounded-resolvent argument correctly identifies the positive harmonic defect with an actual integer-tail limit; it does not infer uniform integrability from almost-everywhere finite arrivals. The isolation barrier correctly uses connectedness of the same actual normalized component and a positive bound on a full surrounding sphere. Its bound does not require either coordinate to be proper.

This is a scoped audit finding, not a proof that the surviving configurations are impossible. The exact additional isolated-zero hypothesis in M007 has not been proved for the original actual source and cannot be inserted into the target.

Exactly one first open arrow toward exclusion remains:

> The complete fixed coefficient-one plane-wave source relations, outgoing condition, and common action exclude the surviving positive mixed-collar / corner-tail-at-nonisolated-joint-source-zero alternative for the actual general N2 component.

No earlier blocking error was found in the audited restriction chain. That open implication is missing evidence, not a demonstrated false assertion. Nonisolated joint zeros of arbitrary entire Helmholtz functions are not counterexamples to the original scattering theorem. Conversely, this audit does not show that actual scattering transforms can exhibit the surviving alternative.

There is one nonblocking editorial residue: v2's dependency paragraph says “Only local C-infinity implicit functions” although its statement and proof expressly choose and use a fixed C2 extension. The relevant result is the real C2 implicit-function theorem. This wording does not repair or reintroduce a C-infinity conclusion; no such conclusion is used below. M006 names the unversioned corner proposition; for this frozen package its geometric dependency is the checked C2 v2 proposition, and none of M006's uses requires higher auxiliary regularity.

## 2. Frozen inputs, original quantifiers, and independence

The full original 60-line problem was reread for this audit. Its SHA256 is `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`. The actual 238-line AGENTS.md was fully read earlier and its unchanged hash was reverified: `8c1464eb610729e451b0aefedfbba126b30d1c48ec0fd943f9ca9cdbd53b38d8`.

The original target fixes each k>0 and d in S1 before selecting obstacles, with exactly p(x)=exp(i k d dot x), coefficient one. Each material is nonempty, bounded, connected, with a compact embedded one-sided C-infinity connected boundary and connected own exterior. The boundary is a smooth Jordan curve. Equality of the entire complex single-column far field for all observation directions is to imply equality of arbitrary two materials. No new incidence, frequency choice, variable density, missing wall, nonresonance condition, analytic-wall condition, or finite-intersection condition is authorized. The actual total field is U=p+s, only s is outgoing, q is the actual outward-to-fluid normal derivative, and U=p-Sq retains the complete source. The full common-circle outgoing relation remains required. Ordinary plane exteriors need not be simply connected; adjoining infinity changes that topology. Strict nesting is a conditional subcase, and ruling out its N2 component alone would not prove the arbitrary-pair target.

All three manifest byte counts and SHA256 values matched the actual frozen files:

| Frozen file | Bytes | SHA256 |
|---|---:|---|
| M_CORNER_ORIENTATION_005_v2.md | 10341 | `982ee4eafe7f73d375e1f636595bef9350bcf77bf41eb7a688d4ba7e939b4cb9` |
| M_HARMONIC_DEFECT_006.md | 11857 | `1aa95dd9133b328b8a27834d3b291e3ccaa7629bbadd6001eea87d754149b964` |
| M_ISOLATED_SOURCE_BARRIER_007.md | 10118 | `72f2168525ad066743a4ad6eec54f822f0cedaca2d70621d5dc36d5d0aa7f341` |

The frozen manifest has SHA256 `ad6a700a92a1f1ccb28bce4d3ff0b734607fe3fd73a5389fb5def5ff255a9825`. All three proofs were read completely, respectively 90, 125, and 104 lines. The exact reading ledger includes fresh reads and reuse of actual earlier full/ranged reads, with current hashes verified. It never treats another review's label as mathematical evidence. The stopped auxiliary-incident calculation, unread Hardy/M012/M013 chains, and R3 findings are excluded.

## 3. Reconstructed bearing chain and boundary discipline

### 3.1 Actual source, component, and logarithm

Write Omega=G x G*, Z=z-a0, W=w-conjugate(a0), and P=ZW, with a0 strictly inside the original inner material. The read R002 global source construction gives the holomorphic regular part V and the entire actual transform H, together with the reflected pair V#,H#, on the same original q and conjugate(q). On the logarithmic cover the two total phases are U=V-H ell/(4pi) and U#=V#-H# ell/(4pi), exp ell=P. The deck rule is T_n U=U-i n H/2, and the reflected phase has the same logarithmic coefficient convention. Neither the coefficient-one plane nor the regular E remainders are discarded.

The elimination function D=V H#-V# H is not identically zero; the previously read proof uses the actual four-frequency large-distance asymptotics and the nonzero actual far field, rather than a freely chosen source. Its actual outer-wall germ lies on a single analytic component C. Normalization nu:S->C is proper over the analytic component in Omega, and S is connected. No statement here says z:S->G or w:S->G* is proper. The actual quotient R=4pi V/H extends holomorphically through its apparent zeros on this normalized component. The previously checked continuation has dR=dP/P and exp R=P, with the physical real logarithm fixed at an outer anchor s0. Consequently BOTH 4pi V=H R and 4pi V#=H# R hold on the same S. These identities are not chosen independently at successive arrivals.

The topology behind this construction retains the kernel of the total winding m+n on the product of two ordinary plane exteriors. The log-cover source period is checked on its generator; one does not declare the planar exterior simply connected. The full physical source loop and its reflected orientation pay the required period. The same discipline applies to the action below and is not replaced by coordinate properness.

### 3.2 Actual one-sided source regularity

The read R002 integral formulas have separate z-source and w-source logarithms with smooth amplitudes and the full regular remainder. Local subtraction of the smooth density at the singular point, followed by integration by parts for fixed derivatives, gives finite smooth one-sided traces on each source face and their product corner. A joint logarithmic singularity is not silently introduced or cancelled. The resulting V,V# and every fixed derivative used here are continuous on finite actual product-closure charts; their first derivatives have finite bounds there. This proves the boundedness inputs in M006 and M007 on the true domain. It supplies no holomorphic continuation of the physical PDE through an arbitrary smooth wall.

### 3.3 Angular measure and genericity

For 0<rho<dist(a0,Gamma), the actual component carries bounded holomorphic functions rho/Z, rho/W, and 1/(1+R-2log rho). The disk universal cover is available from the checked hyperbolic-cover argument. At the disk center choose a lift of s0. Direct Fatou and Privalov proofs in the frozen angular file give finite almost-everywhere angular limits and prevent a nonzero holomorphic function with the relevant finite angular traces from vanishing on a positive-measure set. The bounded coordinate functions and logarithmic resolvent yield finite coordinates and finite actual R for almost every angular direction. Properness of the normalization, used only for the joint base map, excludes a surviving interior escape and locates arrivals on the union of the two complete source faces.

The measure mu in the new files is specifically the pushforward of disk angular probability. It has not been identified with A's separately constructed exhaustion measure. The angular construction independently proves source marginal domination by exterior harmonic measure. The direct logarithmic-capacity argument makes each individual source point null; hence every countable source set is null. This is sufficient for M005 and does not require a smooth Poisson density or arclength absolute continuity of the arrival correspondence.

Nonzero H,H# and the fixed derivatives used below are nonzero at almost every finite arrival by the angular Privalov argument. The generic-source addendum uses the read R001 fixed-real-phase finite-zero boundary-jet result, together with its two-phase and errata files, for the ACTUAL q. It does not claim a new boundary-jet theorem or vary the phase pointwise. The diagonal exclusion uses the read R002 diagonal barrier at qH!=0. Neither genericity nor diagonal nullness removes off-diagonal corners or proves quantitative decay of neighborhoods of a null set.

### 3.4 Common action and integer preservation

For two Helmholtz solutions the read one-form alpha(f,g)=g(f_z dz-f_w dw)-f(g_z dz-g_w dw) is closed. The complete physical boundary period of alpha(U,U#) vanishes, so its primitive Psi exists on the appropriate logarithmic cover, with Psi=0 on the actual S after fixing its additive constant. Actual C1 source traces and local product paths give finite-sheet source traces, including mixed terms and integer turns. No unsigned square replaces the off-diagonal pairing. The read deck-cocycle computation retains the two real constants A,B as unevaluated, with no assertion they are nonzero. Neither common action nor an unevaluated cocycle supplies a positivity contradiction. The new M006 defect positivity is a different, explicitly derived conditional fact.

These dependencies were reconstructed in the earlier R2 full reads and rechecked at their present hashes. The new claims below use only their stated actual-domain conclusions. The earlier reviewer-authored smooth-extension supplement is not a dependency of this audit.

## 4. Complete v2 corner audit

### 4.1 The one fixed multiplicity-reducing derivative

On a regular outer germ write w=s(z), with s' nonzero. If D=a(z,w)(w-s(z))^m and a is nonzero, the single fixed function F=partial_z^(m-1) D has expansion

F=m! a(-s')^(m-1)(w-s(z))+O((w-s(z))^2).

It vanishes on that germ, and hence on the same irreducible component by analytic continuation. Its F_w and F_z are nonzero on a smaller outer germ, so neither pullback is identically zero on S. This is one globally fixed derivative order, not a derivative selected anew at each corner. Its fixed-order one-sided traces exist by the actual source regularity. Applying the checked angular uniqueness theorem to these two pullbacks gives F_z F_w!=0 at almost every arrival.

The mixed-collar result uses only one source coordinate at a time, preserving holomorphy in the strictly exterior other coordinate. Its actual one-sided roots for different finite reflection orders agree on the actual half-patch, giving the claimed smooth one-sided mixed collar. That argument does not license agreement of different auxiliary extensions outside a two-sided product corner. v2 correctly avoids that inference.

### 4.2 Fixed C2 real graph, signs, and transverse nullness

Apply finite-order normal reflection in the two normal coordinates, choosing r=2 once. The resulting fixed C2 real extension agrees with the actual function and its jets on the actual closure. At a good corner the real w differential is complex multiplication by F_w: the conjugate derivatives are zero as limits of the interior Cauchy-Riemann equations. The C2 real implicit-function theorem gives a single C2 graph w=phi(z,conjugate(z)), with

D phi(delta z)=-(F_z/F_w) delta z

at that corner. In the open region where z is in G and phi(z) in G*, this is a graph of the original holomorphic F with invertible w derivative, hence is holomorphic there. No physical equation is attributed to the extension outside Omega.

For K(t,u)=F(gamma(t),conjugate(gamma(u))), the two real derivative columns are F_z tau(t) and F_w conjugate(tau(u)). A transverse zero is isolated among all zeros by the real inverse-function theorem. A discrete subset so obtained is countable in the second-countable parameter torus, even if nontransverse zeros accumulate elsewhere. Its z projection is countable and therefore mu-null. Away from this null set and the derivative-zero null set,

lambda=-F_z tau(t)/(F_w conjugate(tau(u)))

is real and nonzero. Reflection of the outward normal must be retained: nu=-i tau but conjugate(nu)=+i conjugate(tau). Therefore Dphi(nu)=-lambda conjugate(nu). For signed distance delta_* positive in G*, a(s,t)=delta_*(phi(gamma(s)+t nu(s))) satisfies a_t=-lambda at the corner. The sign in v2 is correct.

### 4.3 Incompatible strips with arbitrarily many tangencies

If lambda>0, shrink the fixed chart until a_t<0, solve a(s,h(s))=0, and identify the actual parameter domain as 0<t<h(s). The open set {h>0} is a countable disjoint union of intervals, with no finite-zero or analytic-wall assumption. Each interval supports one connected open strip.

An angular radial tail converging to the corner eventually stays inside this fixed chart. Its continuous parameter projection is connected and stays in one strip. Since its limit has t=0 and h(s)=0, that limiting s must be an endpoint of that strip's positive interval. There are countably many endpoints in the chart. A countable subcover of the incompatible corner neighborhoods gives a countable union of such source points, hence zero arrival mass. An accumulation point of infinitely many different strips is not automatically accessible to one late connected path. The proof correctly deals with infinite tangencies through this trapping argument.

Thus lambda<0 at almost every corner. This assertion does not presume positive corner mass.

### 4.4 Compatible epigraph and identity of the actual branch

If lambda<0, then a_t>0 and the actual product inequalities are t>max(0,h(s)). At the central tangent contact a_s=0, so h'=0 there. The maximum of 0 and a C2 function is locally Lipschitz. After shrinking the s interval and the height, a common horizontal level lies above this graph; vertical segments and that level show the local epigraph is connected. Arbitrarily many zeros of h do not alter this argument.

The arriving branch supplies an open analytic subset of this regular graph. Fix a local holomorphic logarithm L0 of P and the integer supplied by that actual branch. Both original phase equations, pulled back to this graph using L0+2pi i n, are holomorphic and vanish on the open subset, so vanish on the entire connected epigraph. The resulting graph lies in the same analytic component; local regularity gives its unique normalization lift. Along that connected lift exp(R-L0)=1 fixes the same integer. The common action remains zero there. Neither a different integer nor a different analytic component may be chosen for a neighboring piece.

v2 correctly limits its tangent-correspondence sentence to good tangent contacts. It neither declares every contact in the chart tangent nor creates an arc through an arbitrary closed contact set. A partial orientation-reversing source correspondence is not a global circle map and gives no circle fixed-point theorem. No source-loop closure, physical diagonal contact, or corner-mass contradiction follows from this proposition alone.

## 5. Harmonic defect and actual integer tails

### 5.1 Bounded resolvents, all limits, and constants

Set c=2log rho, A=R-c, a=A(s0)>0 real, and x=Re A_b, y=Im A_b. Since |Z| and |W| are at least dist(a0,Gamma) on the actual product closure, Re A>=delta=2log(dist(a0,Gamma)/rho)>0. At the physical outer anchor P=|Z|^2 and R is the actual real logarithm, so a is indeed real.

For each fixed t>0, |A/(t+A)|<=1 follows from |t+A|^2-|A|^2=t^2+2t Re A>0. Its real and imaginary parts have exact disk means. Dominated convergence in the angular variable, for this fixed t, gives

integral t A_b/(t+A_b) dmu = t a/(t+a).

Fatou applied to the positive harmonic Re A gives integral x dmu<=a. Thus x is integrable and D=a-integral x is finite and nonnegative. Taking real parts splits the integrand into

t x(t+x)/((t+x)^2+y^2) + t y^2/((t+x)^2+y^2).

The first term is between 0 and x and tends to x. Its integral therefore converges by the integrable majorant x. The second integral tends to D. Replacing (t+x)^2 by t^2 changes the second integrand by a nonnegative quantity at most t x/(2t+x)<=x/2. Indeed the maximum of v/((t^2+v)((t+x)^2+v)) is 1/(2t+x)^2, attained at v=t(t+x). The difference tends pointwise to zero, so the integrable majorant x/2 pays this second limit. This proves D=lim integral t y^2/(t^2+y^2).

Define f_t(v)=t v^2/(t^2+v^2). Its derivative is 2t^3 v/(t^2+v^2)^2 and has uniform absolute bound 9/(8sqrt(3))<1. The actual integer is N=(R_b-Log P_b)/(2pi i), with Arg P in (-pi,pi]. Thus |y-2pi N|<=pi. The difference f_t(y)-f_t(2pi N) is bounded by pi and tends to zero at each finite arrival. Probability-measure dominated convergence and t=2pi L give exactly

D=2pi lim_{L->infinity} integral L N^2/(L^2+N^2) dmu.

All these limits use their stated boundedness or integrable majorant. No first moment of N and no uniform integrability of R is inserted.

### 5.2 Quantitative tail lower bound

For X=|N|, Tonelli applied to f_L(X)=integral_0^X 2L^3 s/(L^2+s^2)^2 ds gives the stated layer-cake formula. If b=limsup s mu{X>s} is finite, then for any epsilon>0 the tail beyond some s1 is bounded by (b+epsilon)/s. The initial integral is at most s1^2/L. The remaining bound is (b+epsilon) times

integral_0^infinity 2L^3/(L^2+s^2)^2 ds = pi/2.

Consequently D/(2pi)<=pi b/2, or b>=D/pi^2. The same conclusion is immediate when b is infinite. This is a limsup estimate, not a pointwise tail asymptotic or a converse. An integrable |N| would force s mu{|N|>s}->0, but that integrability is not available in the general problem.

### 5.3 Exterior harmonic subtraction and corner-only positivity

The bounded Dirichlet extension h of log|z-a0| is obtained by inversion at a0 into the bounded smooth Jordan domain, including the image of infinity. Its boundary data are bounded and continuous. The already read Perron/barrier proof gives a continuous harmonic extension, so h is bounded on the compactified exterior. Then g=log|z-a0|-h is harmonic in G, zero continuously on Gamma, and tends to positive infinity at infinity. Apply the minimum principle on a large truncated exterior and then the strong principle to get g>0 in G.

The pullbacks h(z) and h(conjugate(w)) are bounded harmonic functions on the disk and have angular means h(z0) each. On the actual finite boundary x=log|Z_b|+log|W_b|-c. Subtracting these bounded means yields

D=2g(z0)-integral [g(z_b)+g(conjugate(w_b))] dmu.

Integrability follows from that of x and boundedness of h, and the bracket is nonnegative. Under the additional corner-only mass condition both terms vanish at every relevant source pair, giving D=2g(z0)>0. This is conditional positivity of the harmonic defect, not positivity of the common action and not a proof that corner-only mass occurs.

### 5.4 Two-source small-value restriction

On the compact source torus let B=max max(|V_e|,|V#_e|) and C_H=1+4B. Actual source continuity makes B finite. For |N|>=1, |R_b|>=2pi|N|-pi>=pi|N|. BOTH source equations give max(|H|,|H#|)<=4B/|N|<C_H/|N|. Thus {|N|>s} is contained in {max(|H|,|H#|)<C_H/s} for s>=1. Substitution epsilon=C_H/s and the preceding tail bound prove precisely

limsup_{epsilon down to 0} mu{max(|H|,|H#|)<epsilon}/epsilon >= 2g(z0)/(pi^2 C_H)>0

in the corner-only case. The factor 4, the factors pi, and the strict inequality from C_H=1+4B are consistent. Generic nonvanishing almost everywhere does not contradict this sublevel estimate; no decay rate for neighborhoods of the joint zero set follows from nullness alone.

### 5.5 Derivative-degenerate tail accumulation

Discard the fixed angular null set used in the fixed-F and orientation propositions. If a sequence of the remaining good corner arrivals has |N_j|->infinity, compactness gives a base subsequence converging in the source torus. The full source estimate makes both H and H# zero at its limit.

If F_z F_w remained nonzero at the limit, the negative real lambda_j would converge to a finite nonzero negative real lambda. The fixed C2 real-graph construction applies there using the finite source jets; it needs no already known finite R at that limiting base. Its compatible epigraph is connected. For a sufficiently late j, the actual arriving tail enters the same graph and provides an open actual branch. As in section 4, the entire connected epigraph then lifts to the same regular branch of S. A fixed bounded local L0 gives R-L0=2pi i n on that branch, with one integer. The difference between L0 and the principal-band logarithm is bounded on a smaller chart even if the principal cut is crossed. Every sufficiently late j arrival in this smaller graph therefore has bounded |N_j|, a contradiction.

Every base cluster of unbounded good-corner sheets consequently lies in the compact set Sigma={H=H#=0, F_z F_w=0} on the source torus. A compactness contradiction gives the asserted uniform large-|N| concentration outside any fixed neighborhood's compact complement. Positive D makes the essential range unbounded, so Sigma is nonempty. This gives no positive mu-mass on Sigma, no finite set of points, and no holomorphic wall continuation.

## 6. Isolated joint-source barrier and differential bound

### 6.1 Full ball, true-domain bounds, and anchor

Let b in the finite closure of Omega be an isolated simultaneous zero of the two ENTIRE functions H,H# in a full C2 neighborhood. Since neither coordinate of b equals its strictly interior reference point, shrink a closed Euclidean ball K until P is nonzero on a neighborhood of K. A local holomorphic logarithm L0 exists there; it can also be constructed as the sum of coordinate logarithms on small discs avoiding the two reference points. Shrink further so b is the only joint zero in K.

For a source-boundary b the physical outer anchor lies at a distinct point in Omega, so K can avoid it. If b is interior and equals that anchor, choose another fixed point of the same nonconstant actual component and then shrink K to exclude the new anchor. The proof requires only one fixed outside anchor, not its physical normalization at this stage. The original R is not renormalized by this choice.

Because H,H# are entire, their joint norm has a positive minimum m on the FULL sphere partial K. This step requires full-complex isolation, not merely an isolated zero on the source torus or in the relative exterior closure. Only V,V# are restricted to the actual domain: their one-sided continuity bounds their joint norm by M on K intersect closure(Omega). Compactness and the finite source charts suffice. No value of V in material is taken. Set B0=max_K |L0|.

### 6.2 Path exit carries the actual integer

Take any actual s in S with nu(s) inside K. The connected Riemann surface S is path connected, so there is a continuous path from s to the chosen outside anchor. Its base projection stays in Omega and has a first exit from the open ball; that exit belongs to the full sphere AND to Omega. No source-wall exit is possible for this path in S.

On the initial path segment, including its first exit, exp(R-L0 composed with nu)=1. Continuity into the discrete set 2pi i Z makes R-L0 one constant 2pi i n along that segment. At the exit the two actual source equations give

|R(exit)| sqrt(|H|^2+|H#|^2)=4pi sqrt(|V|^2+|V#|^2)<=4pi M.

Hence |R(exit)|<=4pi M/m and 2pi|n|<=4pi M/m+B0. Returning to the initial point gives

|R(s)|<=4pi M/m+2B0.

The bound is independent of the point, path, and number of local component pieces. The integer is the actual integer continued from that point until the first exit; it is not minimized or reset at the sphere. Connectedness, the full-sphere joint bound, and a fixed local logarithm are all essential to this argument. No coordinate properness or finite-sheet degree occurs.

For a finite angular arrival based in a smaller concentric ball, its actual tail eventually lies inside K, so the same uniform bound passes to its finite R limit. This is stronger than merely bounding one chosen local graph.

### 6.3 Compact accumulation and exact conditional conclusion

For actual points or finite arrivals whose bases approach a finite b and whose |R| tends to infinity, the source equations and the true-domain V bounds force H(b)=H#(b)=0. The preceding uniform neighborhood bound rules out an isolated joint zero. Thus such a b is a NONISOLATED joint zero in full C2. On the compact source torus Re R=log|P| and Arg P are bounded, so sequences with |R|->infinity and |N|->infinity are equivalent up to uniform constants.

Under corner-only angular mass, positive defect gives essential unboundedness of N. Select good finite arrivals with increasing |N| and take a compact base subsequence. Its limit is a nonisolated joint zero. Every such tail cluster has this property; together with M006 it also lies in Sigma. The full-complex nonisolated zero set need not produce a curve of source contacts, positive corner mass on the zero set, a closed source circuit, or any actual branch through a prescribed zero component.

If ALL joint zeros near the source torus are isolated, this corner-only alternative is impossible. Equivalently, compactness plus the local bounds near its zeros and the positive joint norm away from the zeros bound every actual corner sheet. The remaining measure alternative is positive mixed-face mass, whose almost-everywhere collars retain the complete source equations. This is precisely a conditional restriction. The required isolated-zero property is not known for the arbitrary original actual q.

### 6.4 Differential Jacobian estimate and constants

At a regular point of C choose a Hermitian unit complex tangent v. Differentiating the actual source equations along it and using dR=dP/P yields

R dH(v)=4pi dV(v)-H dP(v)/P,

R dH#(v)=4pi dV#(v)-H# dP(v)/P.

To make the unspecified constants explicit on a compact finite closure chart, let J_V and J_H be the two-by-two complex matrices with the two phase gradients as rows, let L=sup ||dP/P||, H0=sup sqrt(|H|^2+|H#|^2), and set

C=4pi sup ||J_V||_op + H0 L,

C'=C sup ||J_H||_op.

The entire functions and actual one-sided C1 bounds make these finite. The two differentiated equations give |R| ||J_H v||<=C. Choose a Hermitian unit orthogonal vector v_perp. The matrix with columns v,v_perp is unitary, so its determinant has modulus one, and

|R| |det J_H|=|R| |det(J_H v,J_H v_perp)|<=C'.

There is no omitted square-root-of-two factor when the joint Euclidean norm and operator norm are used as above. Regular points are dense on the reduced analytic component. The scalar inequality, which no longer mentions a tangent, extends by continuity to all normalized points and then to each finite angular arrival via the actual one-sided traces. High-sheet finite base accumulation forces H=H#=det J_H=0. The isolation argument is strictly stronger than just this determinant condition because it also rules out isolated multiple joint zeros.

This norm specification is reviewer reconstruction of the author's inequality, not an additional independently approved theorem or a new premise.

## 7. Missing evidence, exclusions, and source audit

The proof does not support setting D=0 solely because angular limits are finite. Its resolvent identity quantifies the missing mean term. It does not support deriving a small-value contradiction solely from H,H# nonzero almost everywhere. It does not prove isolation of all joint zeros, global completion of partial source correspondences, a closed corner circuit, a sign for the common action, or incompatibility of positive mixed-face mass with the actual unit plane.

M007's explicitly labeled entire-Helmholtz sine diagnostic is not used as a source dependency or physical example. Its two summands solve the Helmholtz equation when a^2+b^2=k^2, and their common coordinate zero lines show only that the entire-PDE property alone cannot supply an isolation inference. It supplies neither an actual density q nor an obstacle, and no auxiliary illumination is introduced here. The separate stopped B side calculation was not read or used.

The relevant primary-source reading remains the actual earlier reading, with unchanged hashes: Sunder lines 1-276 for positive-functional Riesz representation on a compact space; Rutgers complete sections 3.2-3.3 at lines 2681-3030 for the Green-function/uniformization argument; Krantz arXiv:1608.08685 lines 476-620 for the radial-versus-angular uniqueness boundary; Rainer lines 1-38 and 481-940 for the covering and complex-structure background actually used. Their definitions and proofs were read before use. The frozen angular file supplies the direct Fatou/Privalov proof rather than importing a radial uniqueness assertion from an inappropriate hypothesis. The Rutgers Green conjugate period sign and comparison with additional positive poles were explicitly checked in the prior R2 reconstruction, not copied from a typographical display. No fresh broad literature search or unread external theorem is used.

## 8. Reproduction and evidence boundary

1. Hash the three exact frozen files and compare their byte counts and hashes with the frozen manifest and MANIFEST_CHECK.json.
2. Read the original problem and all three files in full. Use READING_LEDGER.jsonl to distinguish new full reads from actual prior full/ranged reads, and rehash every reused source.
3. Reconstruct the actual component, global canonical logarithm, both source equations, one-sided traces, angular probability, fixed derivative, and nonatomic marginal before the corner graph.
4. Check the reflection normal sign, transverse countability, connected-tail strip trapping, and connected compatible epigraph with one fixed C2 extension and actual integer.
5. Check every bounded-resolvent limit, the integrable difference majorant, the uniform f_t derivative bound, the layer-cake integral pi/2, and the two-phase sublevel constants.
6. For the isolation barrier, choose a full ball before choosing any path, verify its full-sphere positive joint norm, use V only on the true-domain closure, fix an outside anchor, and retain the actual integer to the first sphere exit.
7. Differentiate only along actual regular C, use dR=dP/P, and apply the two-column determinant bound with the displayed norms. Extend only the resulting scalar inequality by continuity.

The immutable FIRST_REPORT hash and real freeze UTC are in FIRST_REPORT_FREEZE.json. The output checksum file covers the report and the associated result, state delta, dependency graph, manifest check, and reading ledger. Complete public reconstruction is appended to native memory under R003/R2_final. All substantive dispatch texts are saved and hashed before transmission, with their actual returns retained separately. No control authority file was edited. No service verifier, Horizon, Goal, Git, or formal build was invoked. No model consensus is used as proof evidence.

Terminal verdict: CHECKPOINT.
