# R002/L — independent first source/domain report on M004

RH_MODE=RETHLAS_ONLY. Role L is a fresh, focused nonauthor source/domain checker, not a full-target reviewer. Model policy: gpt-6-astra, ultra. Parent RUN_ID: 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf. This report is frozen before reading any concurrent review.

## Audit object and conclusion

The starting bytes are M_GLOBAL_LOG_LIFT_004_START.md, SHA-256 780edeb09f6c76a107cc8198fedcbe8857633cd24c04445bf3806caab5e0e1ea. The exact dispatch, its hash and UTC are recorded in DISPATCH_PROMPT.txt, DISPATCH_RECEIPT.json and runtime/DISPATCH_LEDGER.jsonl.

No false implication was found in M004's stated logarithmic lifting theorem. Its source representation, four-frequency determinant proof, pairing, irreducible-component choice, normalized quotient, pole removal and both-phase conclusion are valid with the exact hypotheses stated below. It makes a substantive legal-continuation advance: an actual wall germ determines a full irreducible determinant component whose normalization has a canonical actual logarithm and both zero equations. Interior determinant singularities and zeros of H no longer stop that continuation.

This is a scoped audit finding, not promotion of CB2D, N2 or X2. No whole-problem verifier was called. No claim is made that C138/C139/C142's physical uniqueness theorems are planar results.

Two precision improvements concern the endpoint discussion, not a failure of the theorem:
1. The full finite boundary of G x G* also includes the corner Gamma_- x Gamma_-*. Both coordinates may approach their respective source boundaries simultaneously.
2. For a full punctured-disk parameter domain mapping to G x G*, meromorphicity of both coordinates is automatic, by bounded reciprocal coordinates. Thus isolated essential punctures are not an additional escape class here. General annular boundary ends, non-isolated boundary, and uncontrolled infinity approaches remain unexcluded. A separate proof is provided in ISOLATED_END_ADDENDUM.md.

## Exact theorem and hypotheses audited

Fix the original k>0, d in S1 and coefficient-one p(x)=exp(ik d.x). Assume a hypothetical strict nested original pair cl(D_-) subset D_+, with equal complete complex far fields at that same input. Each material has the original smooth one-sided connected Jordan boundary and connected exterior. Let U=U_- be the actual inner total field, q_-=partial_nu U its actual source, and F the common far field. Then U vanishes on the whole Gamma_+, which is strictly inside the actual inner exterior.

Choose a0 in D_-, set G=C minus cl(D_-), G* its conjugate, Omega=G x G*, and use independent variables z=x+iy, w=x-iy. Put P=(z-a0)(w-conjugate(a0)). Let V,H be the actual-source functions reconstructed below, and D=VH#-V#H. Choose a common-zero germ from an outer-wall arc where H is nonzero, a global irreducible reduced component C of {D=0} containing it, and the connected normalization nu:S->C.

The conclusion is precisely: R=4pi(V/H) pulled back to S extends holomorphically to all S, exp R=P o nu, V o nu=(H o nu)R/(4pi), and V# o nu=(H# o nu)R/(4pi). The map (nu,R) is the actual two-phase zero lift to the logarithm cover of P, agreeing with the physical branch on the initial wall arc. Nothing in the statement provides an extension of V across the source boundary.

## Independent reconstruction

### A. Actual-source formula, signs and domain

For every source point a on Gamma_-, the ratio (z-a)/(z-a0) is nowhere zero on G. The index of a closed exterior curve about a and about a0 is equal: index is locally constant off the curve, and the connected closed material joins these two points without meeting the exterior curve. Thus the ratio has zero winding on every exterior loop and a holomorphic logarithm l_a, normalized to zero at infinity. Its derivative is 1/(z-a)-1/(z-a0). Local path constructions and the fixed normalization show smooth dependence on a and uniform derivative bounds on compact subsets of G. The conjugated construction supplies l_a*(w). This uses no analytic inner wall and does not call physical U a holomorphic function of one variable.

For t=(z-a)(w-conjugate(a)), define
    J(t)=sum_{j>=0}(-k^2 t/4)^j/(j!)^2.
The exact order-zero expansion gives
    Phi_k(t)=E_k(t)-J(t)log(t)/(4pi),
    E_k(t)=[i/4-(log(k/2)+gamma)/(2pi)]J(t)
       -(1/(2pi))sum_{j>=1}(-1)^(j+1)H_j(k^2t/4)^j/(j!)^2.
Both functions are entire in t. Source: DLMF 10.8.E2, paper_id=DLMF10, theorem_id=10.8.E2, arXiv_id=not applicable; the complete formula and its use are displayed here. The sign follows from Phi=(i/4)(J0+iY0).

On the logarithm cover choose exp L=P and the physical initial value L=log|z-a0|^2. Then
    log t=L+l_a(z)+l_a*(w)
is the actual physical kernel branch. Substitution into the original U=p-integral Phi q_- gives
    H=-integral J(t)q_-,
    V=p-integral E_k(t)q_-+
            (1/(4pi))integral J(t)[l_a(z)+l_a*(w)]q_-,
    U=V-HL/(4pi).
Compact-source integration proves H entire on C2 and V single-valued holomorphic on Omega. In particular the whole original plane remains inside V. Reflection f#(z,w)=conjugate(f(conjugate(w),conjugate(z))) preserves this domain, and the physical choice gives U#=V#-H#L/(4pi). It is a full reflected field, not a new outgoing experiment.

The all-mode physical-circle source condition from I/INTERFACE_CHECK.md is retained unchanged:
    b_m=-2i exp(ik d.o)i^m exp(-im alpha)/(pi R H_m^(1)(kR)),
    H_(m+1)b_(m+1)=i exp(-i alpha)H_m b_m, every m in Z,
    H_0 b_0=-2i exp(ik d.o)/(pi R).
The scalar anchor matters; recurrence alone would leave a complex amplitude free.

### B. Nonzero field and actual analytic wall germ

F cannot be zero: Rellich would give s=0 in connected G, and the original whole zero trace would demand p=0 on Gamma_-, contrary to |p|=1.

U is analytic in the true open exterior and nonzero. To check that the entire smooth Gamma_+ is analytic, including critical points, choose at each point a nontrivial real projection h of U. Its lowest Taylor homogeneous part P_m is harmonic, hence in two variables r^m(A cos mtheta+B sin mtheta), with every angular zero simple. A smooth regular wall parametrization admits signed radius t=s|[gamma(s)-gamma(0)]/s|, with a smooth angle through both signs of t. Divide the convergent Taylor series of h by t^m; its angular derivative at the tangent angle is nonzero. The analytic implicit-function theorem forces the smooth wall angle to agree with an analytic angle on both sides. This supplies an analytic regular wall germ, whose complexification is a genuine common zero germ of U and U# inside Omega. It does not prove inner-wall analyticity.

### C. The determinant is a proper equation

On the physical slice L is real. If D vanished identically on connected Omega, then U conjugate(H)-conjugate(U)H=0 there.

The actual compact source and the fixed-order positive-real asymptotic
    J0(t)=sqrt(2/(pi t))cos(t-pi/4)+O(t^(-3/2))
give, uniformly in physical direction,
    H(rtheta)=[A(theta)e^(ikr)+B(theta)e^(-ikr)]/sqrt(2pi kr)
                 +O(r^(-3/2)),
    A=e^(-i pi/4)F(theta), B=e^(i pi/4)F(-theta).
The complete import is the displayed asymptotic for real t->+infinity, fixed order zero; paper_id=DLMF10, theorem_id=10.17.E3 and 10.17(iii), arXiv_id=not applicable. These precise real-positive remainder hypotheses were read from the primary page. Compact source distance satisfies |rtheta-a|=r-theta.a+O(1/r), paying uniformity.

Write c=d.theta and t=kr. Since U=e^(ict)+O(t^(-1/2)), the vanishing skew product yields
    conjugate(A)e^(i(c-1)t)+conjugate(B)e^(i(c+1)t)
       -A e^(i(1-c)t)-B e^(-i(1+c)t)=O(t^(-1/2)).
For c outside {-1,0,1} these four real frequencies are pairwise distinct. Multiply by the inverse frequency and average over [T,2T]. The matched coefficient remains unchanged, each mismatched average tends to zero, and the error is O(T^(-1/2)). Hence A=B=0. The excluded c values describe only four directions, and continuity then forces F=0 everywhere, contradiction. All phases and signs in this calculation check.

### D. H cannot vanish on the actual wall

The entire power series/angular integral identity gives
    H(x)=(1/(2pi))integral_S1 exp(ik omega.x)F(omega)domega.
For the actual outer source q_+, the same far-field formula and Fubini imply
    integral_Gamma+ q_+ conjugate(H)ds
      =(1/(2pi))integral conjugate(F(omega))
           [integral_Gamma+ q_+(x)e^(-ik omega.x)ds]domega
      =-||F||_2^2/(2pi)<0.
No reality or positivity of q_+ is assumed. Therefore there is an open actual wall arc with H nonzero. This is the germ used to choose C; an arbitrary determinant component would not suffice.

### E. Global irreducible component and normalization

The local construction in C138 section 4 and C139 section 2.2 is dimension independent and applicable to the complex surface Omega. In transverse coordinates (u,v), root-counting integrals on a small v-circle give a monic polynomial with holomorphic coefficients for the zeros of a nonzero defining function. Removing repeated factors and shrinking leaves distinct roots on a punctured u-disk. Each finite permutation cycle is trivialized by u=t^m. Its bounded root v(t) extends to t=0. These finite branch disks exhaust the reduced local curve. A minimal monodromy cycle gives a primitive parameter, one-to-one away from its center.

Continue those local irreducible germs, grouping germs which belong to the same continued branch. Local finiteness implies each resulting global component is closed analytic: in a sufficiently small neighborhood it is a union of some of the finitely many local branch germs. The component carrying the selected germ exists. Irreducibility, rather than merely connectedness of a possibly reducible curve, is what gives connected normalization.

Construct S by taking the smooth part of C and attaching one parameter disk for each local irreducible branch at each singularity, with the indicated identifications on punctured disks. The local maps are finite and proper on smaller neighborhoods. For any compact K subset Omega, a finite cover by such smaller neighborhoods shows nu^(-1)(K intersection C) is compact. Thus nu is proper to C, and the composed map to Omega is proper because C is closed. This says nothing about properness of either coordinate projection to C and imposes no global finite sheet count.

The original analytic wall collar continues on this same irreducible component. Local branch choices are fixed by the analytic wall germ, including when another determinant branch crosses it; arbitrary switching is unnecessary. Its physical loop, when lifted this way, has coordinate windings (1,-1).

### F. Quotient, discrete zeros and both phases

Let Z be the zeros of H o nu. They form a closed discrete set because H is not identically zero on C. A connected Riemann surface is path-connected, and every compact path meets only finitely many points of Z; local disk detours therefore prove S minus Z is connected.

On S minus Z, R=4pi V/H is holomorphic. It equals the actual L on the initial open complex wall germ, so exp R=P o nu there. The identity theorem gives exp R=P o nu throughout S minus Z.

At t0 in Z, R is meromorphic in a local parameter. On the punctured disk,
    R'=(P o nu)'/(P o nu).
The right-hand side is holomorphic through t0 because P never vanishes on Omega. A pole of order m>=1 in R would produce a nonzero pole of order m+1 in R', impossible. Hence R extends holomorphically. Both exp R=P and V=HR/(4pi) extend. The determinant gives V#=H#R/(4pi) wherever H is nonzero; this identity extends across Z as well. There is no division by H# and no need to exclude its zeros.

Thus both original phase fields vanish on the lift (nu,R), with the actual initial branch. A path reaching an interior determinant singularity or a zero of H therefore does not terminate the lift.

### G. Precisely paid and unpaid ends

For every loop gamma in S,
    wind((z-a0) o nu o gamma)+
      wind((w-conjugate(a0)) o nu o gamma)=0,
since the product has the global logarithm R. The physical (1,-1) loop is allowed; it is not the radial (1,1) deck.

Properness to Omega and holomorphy of R imply that base points in a fixed compact subset cannot escape in S or through infinitely many logarithmic decks. Properness to either coordinate plane, global finite degree, algebraicity and compactification by finitely many punctures do not follow.

For a full punctured-disk end with meromorphic coordinates, a pole contributes negative order to the appropriate winding. A finite removable coordinate cannot approach the material by continuity or the source boundary by the open mapping theorem; a constant boundary value also violates the map into G. Thus a removable coordinate contributes zero winding. Any pole therefore contradicts the global zero sum. The addendum proves the meromorphic qualification is automatic on such a full punctured disk.

The full finite ambient boundary is
    (Gamma_- x closure(G*)) union (closure(G) x Gamma_-*).
The corner Gamma_- x Gamma_-* must be included. V is only established on Omega. Its boundary values, where available, are not an analytic continuation theorem through a smooth original source wall. P remaining nonzero at such a boundary does not help extend V.

Finally, the square-root source-growth bound in I is for a controlled logarithmic branch when the other coordinate stays in a fixed compact source-separated set. The existence of a global R on S does not bound its imaginary part at arbitrary noncompact ends. Such growth cannot be applied uniformly across uncontrolled winding near the source boundary or infinity.

## Source-transfer synthesis

D0 means dimension-independent stepwise reuse; D1 means a new planar coefficient/space/topology proof is required; D2 means method only; D3 means failure/scope warning; UNKNOWN means unread or unpaid evidence. Full paths, ranges and measured hashes are in READING_LEDGER.jsonl.

| Source chain | Transfer class | Exact boundary |
| --- | --- | --- |
| C138 section 4; C139 section 2.2 | D0 | Local finite branches and closed analytic components; normalization is completed explicitly above. No global coordinate projection follows. |
| C138 sections 5-7; C139 sections 2.3-2.5 | D0 as abstract lemmas; D2/D3 as route | Their compact closure adds only t=0, and each comparison function vanishes there. Those are actual hypotheses, absent for a generic source-product boundary. |
| C138/C139 sphere field and physical theorem | D1/D2/D3 | Three-dimensional spherical Hankel coefficients, C_mu x C*_t and punctured real-space continuation are not the planar field. No such theorem is imported. |
| C142 candidate sections 1-5 | D2/D3 | Complete three-dimensional field on (C minus [-1,1]) x Q is established by its specialized angular/radial construction; the radial ODE and kernel are not a 2D construction. |
| C142 Lemma 6.1 | D0 abstract statement, D3 applicability | Its compact radial cut has explicitly paid nonzero endpoint cost, local radial boundedness and a floored envelope. M004 has no corresponding cylindrical domain or paid boundary comparison. |
| C142 Lemmas 6.2 and 7.3 | D2/D3 | Q={omega in C3:omega.omega=1} has complex dimension two and two affine isotropic ruling directions spanning its angular tangent plane. A two-real-parameter wall gives its common complex hypersurface. These are not the planar one-dimensional angular quadric or the two-variable characteristic product. |
| C142 Lemmas 7.1-7.2 | D0 topological/trace pattern; D1 new domain required | Equality is only on the infinity-accessible component; whole-boundary closure uses containment separated from the actual exceptional set. M004 does not compare hidden fluid. |
| C142 extension statement/proof | D3 | A specific 3D quartic original field cannot have the stipulated whole-quadric radial-cut product extension. Its explicit branch reaches bounded-angle infinity; it is no statement about all continuation domains or a 2D nonuniqueness theorem. |
| C142 TRANSFERABLE_CRITERION | D2/D3 | C0-C4 are independent obligations: actual coordinate geometry; complete continuation with Helmholtz; both-phase full angular growth; two legal lines; independent entire-layer exclusion. None may be replaced by a name or accepted label. |
| C142 physical predecessors not used here; candidate sections 8-10 | UNKNOWN for independent theorem audit | They are not needed for M004's local/logarithmic conclusion and are not promoted. Reading their dependency names does not certify them. |

The actual read scope was C138 and C139 proof/dependency files in full, both I interface/source proofs in full, M003 in full, C142 statement/dependencies in full, candidate proof lines 1-924 (sections 1-7, including every earlier definition and lemma used there), and all three named extension files in full. This is not a fresh full audit of T_ell or the quartic physical foundation.

## First open arrow and reproducibility

Exactly one first open mathematical arrow toward N2 is retained:

**The actual fixed-source two-wall geometry forces this normalized common-zero component to meet a source-boundary constraint or an end incompatible with its canonical logarithmic lift.**

Neither a finite annulus model nor a determinant alone pays it. The circle model zw=R0^2 in {|z|>a,|w|>a}, with a<R0, is the annulus a<|z|<R0^2/a. It supports the allowed physical winding and finite characteristic boundary ends. It is only a domain diagnostic, not an actual same-data counterexample.

To reproduce this audit, hash the starting draft; read the listed complete bearing chains; check the compact source expansion and reflection; isolate the four frequencies by averaging; verify the actual q_+ pairing; construct the primitive local branch disks and proper normalization; differentiate exp R=P at zeros of H; and test the full boundary of Omega rather than a radial surrogate. Native theorem-search and DLMF actual returns are preserved. The theorem searches supplied no additional research theorem used in the proof.

Terminal verdict: CHECKPOINT

