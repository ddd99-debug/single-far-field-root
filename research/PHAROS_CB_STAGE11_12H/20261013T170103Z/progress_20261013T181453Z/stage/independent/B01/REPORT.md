# B01 targeted nonauthor audit

**Advice verdict: the frozen candidate's local simple-twist-zero exclusion follows at its printed original-pair scope. No mathematical gap was found.** In particular, the full forced row gives the same two geometric residues for every actual local origin, and two actual independent real phases force both residues to vanish. This is a mathematical review opinion, not a native acceptance, a new fact, or authorization to submit.

Reviewer: native Pharos helper `sub39`; execution backend PHAROS. The author and all four frozen author files were exposed. This is targeted NONAUTHOR review, not blind reconstruction. Launch was `2026-10-13T17:42:33.998082Z` according to `control/B01_HELPER_LAUNCH.json`; the 40-minute audit limit is `18:22:33.998082Z`. Stage11 ALLSTOP remains `2026-10-14T05:01:03.796838Z`. Substantive findings were saved in this report during the audit, first at approximately 17:44 UTC, then supplemented after the complete source and algebra checks at 17:51 UTC.

All line references below refer to the frozen files in `independent/B01/input/`, unless an accepted-source file is named explicitly.

## 1. Exact scope of the verdict

The implication checked is STATEMENT.md 95–119, under all hypotheses in 6–93: two original coefficient-one, fixed-k,d sound-soft scattering fields, their own connected exteriors, an exposed smooth orthogonal closed intersection curve, and one simple zero satisfying

    tau(s0)=0, tau'(s0)!=0, delta(s0)/tau'(s0)=-p_odd/2,

with p_odd a positive odd integer. Equality of the complete complex far fields then requires

    Jloc=Rloc=0.

Consequently a nonzero pair of these residues excludes equality for that original pair. The proof needs only a small arc around this one zero. It imposes no condition on other twist zeros or zero arcs elsewhere. The finite/all-simple global zero-set hypothesis of FIRST_FORMULA.md 10–11 and PROOF.md Section 9 is confined to that separate whole-loop extension.

This does not cover the odd/odd ratios with reduced denominator greater than one, the simultaneous-zero residue case, nonorthogonal intersections, general N, or general X/CB/SC. Nor does it establish that prescribed local geometric coefficients have a global physical realization. These limitations are correctly printed in STATEMENT.md 121–127.

## 2. Complete read and byte-binding ledger

Each item marked FULL was personally read in full, with no truncated portion credited as read. Longer bodies were read in consecutive line ranges. The four frozen SHA-256 values were freshly checked and agree with FROZEN_MANIFEST.json.

| Frozen input | Read extent | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| STATEMENT.md | FULL, 1–127 | 5529 | `b9a41fc67cd0b041b8a831322fc8f7b8e98d809c1c679d1bf7500e17869dac09` |
| PROOF.md | FULL, 1–548 | 24335 | `97a510a2e8f4520b9f7a89493d9f3f6d2323d100411dd86918b7becf39125dc9` |
| DEPENDENCIES.md | FULL, 1–37 | 2053 | `a96117be87de759b74843dedda7121068425c5a556a254e04f8ff0a0b6411b43` |
| FIRST_FORMULA.md | FULL, 1–61 | 2823 | `b9584d3af40f2c5d15a624f73cea8556b6b3cb1f2d794eac8abfca34bb4b3a2c` |

The following complete statement/proof copies were read, including their scope qualifications and appended source notes. For each, `cmp` confirmed that the entire Markdown copy is exactly the header plus the statement/proof strings in its corresponding `baseline/native/<id>.json`, with the displayed separators and terminal LF. This is full-body comparison, not a statement-only check.

| Accepted source under stage materials/ | Read extent | Bytes | Copy SHA-256 |
| --- | --- | ---: | --- |
| ACCEPTED_e134fee5ad2d6fa8_S_P.md | FULL, 1–651 | 31451 | `37687c5d8af32eedf7f6d68806be5f973d319743df2a6aad58b35e290788ea89` |
| ACCEPTED_2c98210dc59fde04_S_P.md | FULL, 1–868 | 44664 | `caccc2333e7f40f599199a8b8c8226f7d1b96ebac995a5d142f4d4950926d4a2` |
| ACCEPTED_5c672a0e2a039ba2_S_P.md | FULL, 1–874 | 37522 | `5e86eaf49f5aebe3faa89dcf1b836ba8791ecfe5d60c43f7bab76b517932ff1b` |

The cached source IDs, predecessor lists, and the stage's ENTRY_FACT_BINDINGS.json were checked. That binding records full native retrieval and exact unrevoked graph binding at `2026-10-13T17:11:18.646847Z`. No fresh live fact API request or new verification was performed in this audit. Historical AUTHOR_UNVERIFIED prose retained inside an accepted source's stored proof does not alter its cached native identity; conversely, reading these accepted sources does not make B01 accepted.

Control reading included PROBLEM.md, LIVE_STAGE.json, the full current STAGE11_MAIN_INSTRUCTIONS.md, the targeted audit assignment, and the current task packet's TASK.md, MATH_TARGETS.md, SOURCES.md, USER_START_INSTRUCTION.md, checksum list and fixed-input receipt. OPERATOR.md was consulted for language and local context; superseded historical scheduling was not applied.

## 3. Source scope and method overlap

| Source | Actual use | Scope boundary checked |
| --- | --- | --- |
| e134fee5ad2d6fa8 | Common full one-sided jets on an exposed orthogonal arc; un-divided leading transport; simple-zero indicial mechanism | Part A and the undivided proof apply on an arc. Its nowhere-zero part B is not applied at s0. |
| 2c98210dc59fde04 | Part 1: finite full boundary order of every nonzero constant real projection; part 4: exposed common-jet entrance; plane-at-infinity independence | These statements do not assume nonzero twist. Its specialized nowhere-zero part 5 is not used to obtain the two origins here. |
| 5c672a0e2a039ba2 | Swapped-frame conventions, exact gauged finite-row algebra, complete odd response, all-degree rational identity | Its theorem excludes twist zeros. Only its locally valid algebra is reused, and the candidate explicitly reconstructs the smooth undivided row and the new zero-crossing argument. |

The candidate's Sections 2–5 substantially overlap the accepted 5c proof, after replacing normalized expressions by their A-multiplied smooth versions. This overlap is explicit and is not a second independent discovery of the finite-row formula. The new part is the signed regular-singular weight, the smooth Laurent-residue solvability functional, and its two-origin physical consumer at a simple zero. This audit independently checked the operator/projections, grouped the full rational reduction, and derived that residue/consumer chain below; it did not merely compare the final denominators.

The accepted 2c source records edce6d1507222d53 as a transitive regularity/source predecessor. No additional conclusion from edce is imported separately here: the needed physical finite-order and common-jet statements are themselves in the fully read accepted 2c body. The complete e134 body also includes its finite-order argument and its standard PDE input scopes. This is not a claim to have reopened the entire transitive fact graph or all external papers.

C044 is unnecessary for this conditional theorem because the exposed orthogonal curve is already a hypothesis; no general N/X dichotomy is asserted here. Source11/12 are navigation in the author's ledger, not premises of the argument. B1, N37, Rethlas source15/16, the Stage10 higher obstruction, and the local diagnostic in 2c are not mathematical premises for this exclusion. No additional external theorem or unverified source is needed.

## 4. Physical entrance, frame and source signs

PROOF.md 11–20 uses a genuine open common-fluid sector. At an exposed transverse point the two own-fluid defining functions, together with a curve coordinate, give a small coordinate box whose positive quadrant is connected. Exposure makes it intersect E. Since it is a connected subset of G1 intersect G2, it belongs to E. Equality of the fields and their interior derivatives there, followed by smooth own-wall limits, gives their common full jet. Both zero wall substitutions are therefore lawful. A smooth extension only names a jet; its PDE is not used in material or hidden common fluid.

The conversion in PROOF.md 40–44 is correct:

    u_old=Y, v_old=X, tau_old=-tau,
    beta1=6b, beta2=-6f, Im(u_old+i v_old)^n=-sigma H_n,
    sigma=(-1)^(n/2).

It converts the old equation into T_n A=0 with the printed plus sign before (n+1)delta. The swapped frame has negative orientation; the displayed metric and Laplacian do not require a positive frame. The wall2 graph shift is in w2=-e1, whereas its physical outward material normal is nu2=+e1. Thus the physical source sections have coefficients nA on wall1 and -sigma nA on wall2, agreeing with PROOF.md 492–495. These are transverse coefficient sections along the arc; n need not be the pointwise transverse order at s0 itself.

For every nonzero real combination of Re U1 and Im U1, the incident term on R d is a nonzero oscillatory sine/cosine combination and the scattered term is O(R^-1). It cannot vanish identically in its own connected exterior. Nor can such a combination vanish in the open exposed sector: continuation would then be entirely within that own exterior. The accepted finite-boundary-order assertion therefore has precisely the physical hypothesis needed in PROOF.md 22–38 and 471–480.

## 5. Check of the complete undivided first forced row

The metric in PROOF.md 55–62 gives the printed operator. Conjugation by the real smooth unit h^(1/2) gives (2.1), including the potential 5 beta^2/(4h^4). Expanding its nontransverse part through degree two gives exactly L0,L1,L2. Consequently the complete source at degree n+2 is

    -L0 W_(n+2) - L1 W_(n+1) - L2 W_n.

There is no missing W_(n+3) PDE term: the gauged operator has no term that lowers transverse degree by one. Its boundary contribution is present in a Z1-e Z2.

The four lower wall contributions in PROOF.md 193–198 were checked. In particular:

- W_n contributes the fifth-wall term and its full cubic shift, including -n(n-1)(n-2)(a^2 b-e^2 f)A/2.
- W_(n+1) contributes both fourth-wall shifts, the quadratic compositions and the cubic ae products.
- W_(n+2)^0 contributes nP(b-f) and both displayed Q and Bn second-normal-derivative terms. The factor -(n+1)(n-2) in the radial Q term comes from differentiating r_perp^2 C_n twice.
- W_(n+3)^0 contributes both derivatives in (3.9). Their signs follow from the ray values sigma,-sigma,-sigma at frequencies n+1,n-1,n+3.

The product-to-sum projections in PROOF.md 215–237 account for every L1 and L2 term. The radial P,Q terms under L0 retain frequency n; both their sine and cosine projections are zero. Their s derivatives are therefore annihilated by this particular angular functional, rather than omitted from the source. The full k^2 contribution is

    k^2[(n-1)ae+v]/[2(n+1)]
      - k^2[v+(n+1)ae]/[2(n+3)]
    = k^2(v-2ae)/[(n+1)(n+3)].

It agrees with the potential part of 2R/[(n+1)(n+3)]. In particular the nV0 Aa and nV0 Ae terms of (3.5) are necessary and retained.

For j=n+2 the free z H_j has the entire odd response

    -j z(a C_(j+1)+e H_(j+1)).

Its projected PDE coefficient is j(j+2)(2tau z'+tau' z)/[2(j+1)]; its two wall shifts add j(j+2)delta z. Hence the total is K_j T_j z, with K_j=j(j+2)/(j+1). The resulting equation is exactly

    K_(n+2) T_(n+2) z = -Rraw_n[A].

Rraw_n[A] in (4.5) is smooth and linear in A,A',A'', with no division by tau or A. This pays for its use at the zero. The higher H_(n+4) coefficient remains free at this row and cannot change this compatibility. The real gauge neither deletes an actual phase nor modifies wall trace zero; the source residual identity under a unit also follows from P_r Delta Q=r[Q(v1)-sigma Q(v2)], cancelling the corresponding two wall changes.

### All-degree reduction, checked by groups

Here all division is on the punctured arc. Put M=n+1, N=M(M+2), u=delta/tau, ell=A'/A, Q_A=A''/A and D5=d1-d2. Direct substitution into the preceding complete row gives

    F_n=Rraw_n[A]/[n(n+4)A]
       =D5+n Lcal+B+2R/N+Sder/(n+3).                 (A)

This is equivalent to the candidate's (5.2). An independent algebraic grouping verifies the entire expression as follows. Put

    H=ae-v/2, X_*=ax-ey, Y_*=ay+ex,
    A1=xa'-ye', C_*=x^2-y^2, S(V)=tau V'+2delta V.

The auxiliary function splits exactly into

    Vaux=V_H+V_X+V_K,
    V_H=H'/tau+2uH/tau,
    V_X=A1/(2tau)+u X_*/tau+3Y_*/2,
    V_K=-u xy/(2tau)+C_*/2.

After removing D5+nLcal, the complete reduction is the sum, over these three groups, of B_i+2R_i/N+S(V_i)/(n+3), where

    B_H=2(ag+ec)+(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2
        +tau(aa'-ee')+(-ae+v)tau^2-a'e'
        +(v-2ae)u^2+u[-2(ae)'+v'],
    R_H=(v/2-ae)Vstar,

    B_X=-tau(ya'+xe')-3delta Y_*-u^2 X_*-u A1,
    R_X=(-a Jop x+e Jop y)/8
        +3tau(ay'+ex')/4-tau'Y_*/8,

    B_K=-delta C_*-tau^2 xy/2+u^2 xy/2,
    R_K=Gminus/4.

Their sums are exactly the printed B,R. To check the cancellations carrying this grouping: the pure wall products initially give the coefficient (n^2+3n+1/2)delta(a^2-e^2); the Ua,Ue terms subtract M^2 times that delta expression, leaving (n-1/2). The P and VB potential terms combine into

    (v-2ae)(Q_A+V0-tau^2)/N+(-ae+v)tau^2.

Insert ell=ell0-Mu and Q_A=ell0'+ell0^2-M(u'+2ell0u)+M^2u^2. The derivative terms produce S(V_H); the mixed curvature terms use

    a xi1-e xi2=X_*'-A1-tau Y_*,
    a xi2+e xi1=ay'+ex'+tau X_*;

they give B_X,R_X,S(V_X). Finally S=(xy)'+tau C_* and E0=C_*'/2-2tau xy give B_K,R_K,S(V_K). This accounts for the complete source and all n-dependent coefficients, without sampling n or checking only the top wall term.

At n=2, H0=0 while P_6 C0=integral_0^(pi/2) sin(6theta)dtheta=1/3. This is precisely the value in (4.3). No step divides by n-2. K4=24/5, the forcing prefactor after normalization is -5c0/2, and the residue coefficient is 2/15. The lowest origin is included directly.

## 6. Independent derivation of the carrying residue

Write t=s-s0 and tau=t b0(t), with b0 a nonzero smooth unit. The numerator delta+(p_odd/2)tau' vanishes at zero, so Hadamard division by t makes mu smooth. Let M0'=mu and M0(s0)=0. The leading equation is regular singular with

    alpha_n=[p_odd(n+1)-1]/2,
    h_n=tau^alpha_n exp(-(n+1)M0).

For every positive even n, alpha_n is a positive integer. On each half-arc a solution is a constant times |t|^alpha_n times the same nonzero smooth factor. The alpha_n-th derivative at zero forces the constants to match with sign (-1)^alpha_n. Thus the whole smooth real kernel on the arc is exactly span_R{h_n}. In particular no nonzero leading section can be flat at s0 or start independently on just one side. Higher finite vanishing order is handled explicitly by alpha_n, not assumed absent.

The quotient of consecutive generators is the same for every n:

    h_n/h_(n+2)=w0=tau^(-p_odd)exp(2M0),
    w0'=2delta w0/tau.

For A=c0 h_n with c0 nonzero real, the full smooth row from Section 5 becomes, on the punctured arc,

    (z/h_(n+2))'=-c0 n(n+3)/(n+2) * (w0/tau) F_n.     (B)

Here is the smooth, nonanalytic solvability argument. If h_j=t^ell g(t), with g a smooth unit and ell a nonnegative integer, then f/(tau h_j)=t^(-ell-1)a(t), where a is smooth. Taylor-expand only through ell:

    a(t)=sum_(r=0)^ell a_r t^r+t^(ell+1)b(t).

The obstruction is a_ell, the coefficient of t^-1. If it is zero, integrate each of the finitely many powers with r<ell and the smooth remainder b; multiplication by t^ell g makes the result smooth across zero. One arbitrary constant times h_j remains. Conversely z/h_j is a finite Laurent-smooth function whenever z is smooth, and its derivative has zero t^-1 coefficient. This proves the necessary-and-sufficient smooth scalar-row criterion. It does not assert realization of higher jets or a physical solution.

B and R have poles of order at most two; w0/tau has pole order p_odd+1. Thus q=p_odd+3 is admissible in both printed residue definitions, uniformly in n. A finite smooth Taylor expansion shows independence of a larger admissible q. It also proves Res(dH/dt)=0 for every finite Laurent-smooth H. No complex extension is involved. Small-origin cancellations may lower the actual pole order; the theorem states an upper bound, not an equality.

Equation (A) and w0' give the exact identities

    (w0/tau)Lcal=[w0(a^2-e^2)/2]',
    (w0/tau)Sder=(w0 Vaux)'.

Both primitives have finite Laurent-smooth poles, so their derivative residues vanish. Consequently (B) requires

    0=Res[(w0/tau)F_n]
     =Jloc+2Rloc/[(n+1)(n+3)].                       (C)

The coefficient in (B) is nonzero. A different smooth particular section changes the divided forcing only by a constant multiple of (chi/h_(n+2))', also of zero residue. The arbitrary homogeneous constant in z cannot change (C), and is not set to zero. A primitive shift M0 -> M0+C multiplies both residues by exp(2C), preserving their vanishing tests. The definition is made in the fixed arclength coordinate; no unsupported scalar-residue invariance under reparametrization is being assumed.

## 7. Independent two-origin physical consumer

Let V=span_R{Re U1,Im U1}; its real dimension is two by the original plane-at-infinity argument. For any nonzero w in V, if every transverse section vanished identically on the small arc, all its s derivatives would vanish there too. Its full one-sided jet at s0 would be zero, contrary to accepted 2c part 1. It therefore has a finite least transverse section degree. The lowest PDE and both tangent-wall substitutions make that degree a positive even integer n with leading section A H_n.

The preceding regular-singular classification makes A=c h_n with c a nonzero real constant on the entire arc. This is stronger than knowing A(s0)=0 and stronger than knowing a one-dimensional kernel on only one regular half-arc.

Take independent w1,w2 in V. If their arc-section origins differ, there are already two origins n<m. If they agree, their amplitudes are c1 h_n,c2 h_n. The constant real combination w2-(c2/c1)w1 is nonzero as an original field but has every section through n identically zero on the arc. Finite boundary order again forces a finite next origin m>n. Its leading section is a nonzero real multiple of h_m. This excludes the proposed flat-leading loophole after elimination: flatness of the entire remaining tower, rather than vanishing of its value at s0, is what the physical injectivity result forbids.

Apply the full forced-row condition (C) to these two actual projections. The function 2/[(n+1)(n+3)] is strictly decreasing for positive even n. Hence the two equations imply Rloc=0 and then Jloc=0. No homogeneous approximation to a later forced row is used. No actual source is freely specified, and both real phases remain components of the one original incident plane.

## 8. Gaps, optional clarifications, and whole-loop extension

**Mathematical gaps found: none. No proof repair is required for the printed scoped implication.** The points specifically put under pressure were resolved at the following places:

| Concern | Frozen location | Audit conclusion |
| --- | --- | --- |
| Legal open physical entrance / own exterior | PROOF 11–38 | Paid by an open exposed quadrant and the exact finite-order source scope. |
| Undivided load and every lower/source term | PROOF (2.3), (3.1)–(4.7), lines 85–271 | Complete; smooth at s0. |
| All-degree identity and n=2 | PROOF (5.2)–(5.3), lines 275–341 | Confirmed by full grouping and explicit C0 projection. |
| Leading matching despite zero / flat concern | PROOF (6.1)–(6.3), lines 350–383 | One whole-arc real kernel, finite exact vanishing order, no one-sided or flat nonzero homogeneous mode. |
| Smooth residue, pole bound and free constants | PROOF (6.4), (7.1)–(7.3), lines 385–458 | Valid in C-infinity; p_odd+3 is an upper bound; constants retained. |
| Two distinct actual origins | PROOF 471–488 | Constant elimination plus original-field finite-order injectivity proves the consumer. |

A nonblocking presentation clarification is available: FIRST_FORMULA.md 55–61 calls the successor restriction unpaid and describes it as next work. This is a historical first-formula record; PROOF.md Sections 4–8 subsequently supply it. Marking that paragraph “status at the first-formula stage; superseded by the frozen full proof” would prevent a reader from mistaking it for the current proof status. Similarly, “source sections of degree n-1” at PROOF 492–495 would emphasize that the amplitude can vanish at s0. Neither point changes the mathematics or requires changing the frozen object for this advice verdict.

The optional whole-loop argument in PROOF.md 499–548 and FIRST_FORMULA.md was also checked. Under its explicit finite, all-simple zero-set hypothesis, smooth matching gives the sign product (-1)^(sum alpha), symmetric arclength principal values give PV integral tau'/tau=0, and the return multiplier is (-1)^(sum alpha)exp(-(n+1)Ipv). Its periodic criterion is correct. If one even origin passes, N0=(4h+1)(n+1)-1 also passes because alpha_N0=(4h+1)alpha_n+2h. Thus the leading scalar criterion permits zero or infinitely many origins and cannot itself supply the claimed exclusion. The candidate correctly uses the complete residue row to obtain the additional restriction.

No mathematical computation, root/radius search, physical counterpair search, fact submission, descendant, actor allocation, model/account change, other-project access, or outward publication was performed. File reading, hashing and native-body comparison were the only non-prose checks. Main retains all allocation and acceptance decisions; this report creates no fact or submission authority.

Audit completed and final report read back at `2026-10-13T17:58:32Z`, within the launch-bound 40 minutes. Only this advice report was written; the frozen candidate and source bodies were not modified.
