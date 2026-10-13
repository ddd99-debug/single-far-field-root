# B1.003 — actual cut domains, complete hidden correlation, and a finite component bound

Author derivation on J-U001. RH_MODE=RETHLAS_ONLY, HISTORY_AWARE, FRESH_NOT_SUBMITTED, NOT_FORMALIZED. No general uniqueness assertion. The source derivative and radiation identities in records 001–002 are now identified as reused machinery of B29, not a new uniqueness restriction. This record attempts an additional pair-specific deduction using the same actual fields.

## 1. Precise domains, including infinitely many possible cells

Let E be the unbounded component of G1∩G2. Define

    Ωj = Gj \ closure(E),
    Aj = Gj ∩ D_(3-j),
    K = (G1∩G2) \ closure(E).

Each Ωj is a bounded open set. It may be empty or initially have infinitely many connected components. Up to the original walls (volume zero), Ωj is the disjoint union of Aj and K. K is the union of ALL bounded common-fluid components; no equality U1=U2 is assumed there. The separate cells in Aj or K may remain infinite even after the component bound below.

Define the common exterior zero extension

    U_E=U on E, and 0 off E,

and the two compact cut fields

    uj=zeroext(Uj)-U_E.

Thus uj=Uj on Ωj and zero elsewhere, while

    V=u1-u2.

These are mathematical zero extensions, not fields continued through solid. Every nonzero value of uj is its OWN actual physical field.

## 2. Nonautomatic step: both cut fields have the complete zero Dirichlet condition

Claim: uj belongs to H0¹(Ωj), solves (Δ+k²)uj=0 weakly in Ωj, and its restriction to every nonempty connected component of Ωj is nonzero.

Proof. The geometric boundary of E is contained in Γ1∪Γ2. Indeed a point off both walls lies in an open region with fixed membership in G1,G2; if in their intersection, a small ball is connected and belongs to a single common-fluid component. It cannot be a boundary point of E.

At every x∈∂E, the common exterior limit U is zero: at least one original wall passes through x, the associated actual field has zero trace there, and equality in E identifies the limiting values. This uses only continuity up to each own wall. If x belongs to only the opponent's wall, Uj is smooth in a whole neighborhood of x and its value is zero by this E-side limit. If x also belongs to its own wall, its own trace is zero.

The boundary of Ωj is contained in Γj∪∂E. Therefore Uj vanishes continuously on ALL of ∂Ωj, including contacts and every limit of infinitely many cells. On a bounded neighborhood of these walls it has a smooth extension from closure(Gj), with bounded first derivatives; smooth boundary regularity is exactly the own-exterior regularity justified in B29 proof §0. Consequently

    |Uj(x)| <= C dist(x,∂Ωj),  x∈Ωj,

with a fixed finite C after choosing a containing compact set. The boundary of Ωj lies in two smooth compact surfaces and has zero three-dimensional measure. Cutting Uj off where dist(x,∂Ωj)<ε therefore changes its H¹ norm by a quantity tending to zero: the cutoff-gradient term is bounded by C on a boundary layer of volume tending to zero. Mollifying each compactly supported cutoff inside Ωj proves uj∈H0¹(Ωj). The same argument applies to each connected component because its boundary is contained in ∂Ωj. There is no Lipschitz or finite-component assumption on Ωj in this argument.

Its Helmholtz equation in Ωj is inherited from Uj in Gj. If Uj vanished on a nonempty component, interior unique continuation on the connected OWN exterior Gj would force Uj=0 throughout Gj. This contradicts Uj=p+sj with sj outgoing and the nonzero plane at infinity. Thus every component carries a nonzero eigenfield. This concludes the claim.

In particular, testing the weak equation by its own complex conjugate gives

    a(uj,uj)=0,
    a(v,w):=∫R³ [∇v·∇conjugate(w)-k² v conjugate(w)].        (3.1)

No simplicity, positivity, nodal sign, absence of resonance, or chosen real phase was used.

## 3. Finite physical compartment count without deleting infinite geometric cells

Choose an open cube Q of side length L containing closure(Ω1∪Ω2) strictly in its interior. Define the finite integer

    N_Q(k²)=#{n∈{1,2,...}³ : π²(n1²+n2²+n3²)/L² <= k²}.

Then EACH Ωj has at most N_Q(k²) connected components.

Proof. Suppose m components have been chosen, with uj restricted to each and extended by zero. Section 2 puts these m nonzero functions in H0¹(Q). Their disjoint supports make them orthogonal both in L² and in gradient energy. Thus every vector in their m-dimensional span has Rayleigh quotient exactly k².

The full tensor-product sine basis of Q has eigenvalues λ_n=π²|n|²/L². For v∈H0¹(Q), Parseval and the derivative Parseval identities give

    ||v||²=Σ|c_n|²,     ||∇v||²=Σλ_n|c_n|².

These formulas follow first for finite sine sums and then by H0¹ density. If m>N_Q(k²), elementary finite-dimensional linear algebra gives a nonzero member of the span orthogonal to every mode with λ_n<=k². Its energy is then at least λ_next||v||²>k²||v||², a contradiction. Since one could choose any finite m from an infinite collection, the claimed bound follows.

This is an exact full-spectrum counting argument. It neither truncates a physical field to low modes nor supplies a numerical estimate for q. It does not assume the materials are small; for large kL the bound is simply larger. It does NOT prove that Aj, K, Γ1∩Γ2, or their interface stratification have finitely many components. Intersections of these finitely many Ωj compartments may still have infinitely many cells.

Nearest-prior delta: B29 supplies smoothness, source representations and current identities; no component-count conclusion is invoked from it. The present bound is a pair-specific consequence of the actual zero-wall cut fields. It is not claimed as a literature-first theorem or as new coverage of general X uniqueness.

## 4. Complete Cauchy bookkeeping on ordinary faces

All normals in this paragraph are specified; contact points are handled by the global weak identities in §5, not erased.

On a noncontact Γ2 face bounding A1, the outward normal of A1 is ν2. Write h=U1|Γ2 and t=∂ν2 U1, both evaluated in G1. If its other side is E, then

    h=0, t=q2.

If its other side is a hidden common-fluid cell Kα, put w=U1-U2 on that cell. Then

    h=w|Γ2, t=q2+∂ν2 w|Kα.                                 (3.2)

On a Γ1 face bounding A1 inside D2, the outward normal is -ν1 and the full Cauchy pair is

    (U1, ∂n_A1 U1)=(0,-q1).                                (3.3)

For A2, exchange the labels: on its Γ1 boundary, n_A2=ν1, its U2 data are (0,q1) if E is adjacent and (-w,q1-∂ν1w) if Kα is adjacent. On its own Γ2 boundary inside D1 the pair is (0,-q2).

On a hidden Kα, at its Γ1 face the normal is -ν1 and w has pair

    (w,∂n_K w)=(-U2,-q1+∂ν1U2).                            (3.4)

At its Γ2 face, with n_K=-ν2, it has pair

    (w,∂n_K w)=(U1,-∂ν2U1+q2).                             (3.5)

Thus both physical traces survive. The h in (3.2) is not an independently selected Dirichlet input; its normal companion contains the SAME hidden w and the actual q2. The analogous statements for Wj=(∇-ikd)Uj follow by applying this differential operator to the physical solutions on their OWN fluid sides; an outgoing DtN graph is never imposed on a bounded hidden cell.

For a bounded regular subcell C and its actual solution v, the full weak Cauchy relation is

    ∫C v(Δ+k²)ψ = ∫∂C [f ∂nψ-g ψ]                       (3.6)

for every smooth test ψ, where f=v|∂C and g=∂nv. At resonance this is a relation with its entire kernel, not an invertible Dirichlet graph. For arbitrary rough contacts use (3.7) below, which is defined before any division into faces. No unsupported bounded inverse is asserted.

## 5. Global identity retaining contacts and all components

With Hj=Sj qj, J-U001 gives V=H2-H1 and, for every compactly supported smooth ψ,

    ∫R³ V(Δ+k²)ψ = ∫Γ1 q1 ψ-∫Γ2 q2 ψ.                    (3.7)

This records all original wall sources, including coincident sets of positive surface measure and either relative material orientation. It generates the value and normal jumps in §4. There is no artificial edge charge at a transverse intersection: the distributions on the right are exactly the two whole smooth-wall measures.

For the differentiated relative field Z_a=(a·∇-ik a·d)V, let

    f_j,a=(a·νj)qj,
    g_j,a=a_T,j·∇Γj qj-[Hj^geom(a·νj)+ik(a·d)]qj.

Direct distributional differentiation of (3.7), with surface integration by parts on each COMPLETE closed wall, gives

    <(Δ+k²)Z_a,ψ>
      = ∫Γ1(g_1,a ψ-f_1,a ∂ν1ψ)
        -∫Γ2(g_2,a ψ-f_2,a ∂ν2ψ).                         (3.8)

Here divΓ a_T=-H^geom(a·ν). This is the complete correlated double/single-layer source relation; no physical field is evaluated in its opponent's solid. It also avoids any assumption that the contact set has finitely many strata.

To recover the actual source at an interior resonance, retain BOTH interior layer traces

    Sj qj|Γj=p,
    ∂νj^-Sj qj=∂νj p=ik(d·νj)p.                            (3.9)

They express the already supplied complete identity Sj qj=p in Dj. Merely retaining the first trace and silently inverting S would lose the physical selection of qj and its resonant kernel.

## 6. Hidden-field energy defect: the attempted pair-specific implication

By (3.1) and V=u1-u2,

    a(V,V) = -2 Re a(u1,u2)
            = -2 Re ∫K [∇U1·∇conjugate(U2)-k²U1conjugate(U2)].   (3.10)

The second equality is exact: the cut fields' supports overlap only in K, up to volume-zero walls. The integral is absolutely defined over all of K, with no summation order or finite-cell assumption. The physical fields remain distinct there.

Equation (3.10) is the precise correction to treating V as an automatically homogeneous Dirichlet eigenfield. Its source (3.7) can lie on INTERNAL hidden/discrepancy interfaces where V is nonzero. Only if K is empty (or a separately established cross-energy cancellation holds) does a(V,V)=0 follow. Even then, a zero Helmholtz quadratic form is not a vanishing theorem at a real resonant frequency.

On an ordinary hidden component, Green's formula gives the further correlated relation

    ∫(Γ1∩∂Kα) q1 conjugate(U2)
       = ∫(Γ2∩∂Kα) U1 conjugate(q2).                       (3.11)

Co-oriented coincident faces have U1=U2=0 and zero contribution. The integrals are the mixed energy of the SAME U1,U2, not squares. For nonregular components, (3.10) is the unconditional replacement; (3.11) is not used to assume regularity or hidden equality.

## 7. Smallest spectral stress test of the attempted sign

The inference “both cut fields have the same real Dirichlet eigenvalue, so their hidden cross energy has a fixed sign” is false at the abstract spectral level. In one dimension let

    I1=(0,π/k), I2=(h,h+π/k), 0<h<π/k,
    v1=sin(kx) on I1, v2=sin(k(x-h)) on I2,

both extended by zero. Each is a complete Dirichlet eigenfunction at k². Direct integration on their overlap gives

    a(v1,v2)=k²∫_h^(π/k) cos(2kx-kh)dx=-k sin(kh).

Replacing v2 by -v2 reverses this sign while preserving the two spectral conditions. This is a minimal logical countertest ONLY: it is not a three-dimensional CB pair, not an original-p source, and not a physical counterexample search. Its role is to show exactly why a missing original-source correlation cannot be supplied by resonance bookkeeping alone.

## 8. First open arrow and next executable deduction

FIRST OPEN ARROW: the two complete source conditions (3.9), correlated through the actual hidden fields and (3.2)-(3.8), must force a restriction inconsistent with a nonzero pair of cut fields. Neither common eigenvalue, finite compartment count, nor the strictly positive reused radiation matrix supplies that restriction.

Next executable deduction: use the complete common-E flux to split the reused matrix into exposed and unexposed contributions, preserving contacts through multiplicities; compare the resulting exact equality against the mixed hidden term (3.10). Any proposed opposite sign must use (3.9) quantitatively or structurally, and must survive the local stress test in record 002 and the spectral sign test here. No inverse or near-root is assumed available.

All N/X/CB/SC remain OPEN. This record supplies exact constraints and a limited finite-compartment consequence, not a completed X exclusion. No theorem is promoted on an author calculation alone.
