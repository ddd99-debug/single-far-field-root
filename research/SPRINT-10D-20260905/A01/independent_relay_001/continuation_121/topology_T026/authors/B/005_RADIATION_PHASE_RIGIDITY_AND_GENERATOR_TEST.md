# B005 — nonlocal radiation-phase rigidity, including complex zeros

AUTHOR_RESEARCH candidate. This is a concrete screen on the SAME complete Cauchy matching object, not an obstacle-uniqueness theorem or a new matched geometry. No service/review acceptance is asserted.

## 1. Precise field statement

Let G be a connected open subset of R3 containing the exterior of a ball. Fix the SAME original coefficient-one plane p(x)=exp(ik d.x), k>0, |d|=1. Suppose U=p+s and V=p+t solve Helmholtz on G, and BOTH s,t are outgoing outside a ball. No zero-free assumption, obstacle shape, nonresonance, finite angular expansion, or spectral dimension is imposed.

If Im(U conjugate(V))=0 on any nonempty open subset of G, then U=V throughout G. The hypothesis permits opposite phase (a signed real ratio), critical zeros and vortex curves. It is expressed as a product, not division by either field.

## 2. Full proof

The product's imaginary part is a real-analytic function on G, so its zero identity extends through every zero and throughout connected G. Products need not solve Helmholtz; real-analytic identity continuation is the exact reason this step works.

In the containing-sphere exterior write the COMPLETE outgoing expansions

    s(r omega)=r^(-1)exp(ikr) f(omega)+O(r^(-2)),
    t(r omega)=r^(-1)exp(ikr) g(omega)+O(r^(-2)).

The full f,g are continuous (indeed analytic) farfields; these are not truncated multipoles. The product identity gives

    0=r^(-1) Im(exp(i a(omega)r)[f(omega)-g(omega)])
        +O(r^(-2)),
    a(omega)=k(1-d.omega).                              (5.1)

The term s conjugate(t) is O(r^(-2)); the two interference terms with p have exactly the displayed difference and sign. Fix omega!=d, so a>0. For r_n=(2pi n+t0)/a and t0=0,pi/2, taking r_n times (5.1) and limits gives respectively Im(f-g)=0 and Re(f-g)=0. Thus f=g in every such direction. Continuity covers the forward direction too.

The difference U-V=s-t is outgoing and has zero farfield. Rellich gives zero outside the containing sphere; Helmholtz continuation gives U=V on G. This concludes the proof without any boundary integration or phase lift.

All remainders follow from the exact fixed-sphere Green representation, stated and derived in C081 foundations F3 (OID 410a80c53423ad8ed4c5d318f5c8fcfefba83ac3). It expands the separated kernel on a fixed containing sphere; no high-degree/large-radius exchange is hidden.

## 3. Concrete substitution into the complete C/P shell problem

Let A compactly in B be the actual radial pair, with gap inf(b-a)>0; let v belong to the FULL E_k(Omega), Omega=B\cl A, and q=partial_nuB v. Let K be a compact set strictly inside A and let

    V=p+t

be an independently specified exact Helmholtz field on R3\K, with t outgoing. Its representation is valid only if the stated source/domain hypothesis has actually been proved. No C120 source support or auxiliary inner-sphere representation is presumed. It suffices instead to assume V is defined and solves Helmholtz on all of G_A, with the same outgoing decomposition.

Suppose a joint construction uses v=R V on a nonempty shell open patch with R REAL, while maintaining the actual complete shell PDE and both zero walls. Assume for contradiction that C_B(q)=0 in BOTH components (equivalently ALL complex phase moments, not merely finite projections). Exact Cauchy gluing gives v=U_A[p] on Omega. Thus Im(U_A[p] conjugate(V))=0 on that patch, and sections 1–2 give U_A[p]=V throughout G_A. On the patch,

    (R-1)V=0.                                           (5.2)

Because V has nonzero incident plane it is not identically zero on any fluid open set. Its nonzero set is dense. If R is continuous, (5.2) therefore forces R=1 throughout that patch. If the construction holds throughout Omega, R=1 throughout Omega, including every zero of V by continuity.

Hence a nontrivial REAL envelope cannot turn an independently defined exact SAME-plane outgoing generator into a new physical full-shell field, even when the generator has complicated complex zeros and all angular modes. If the envelope vanishes on the two walls and is continuous on their closure, the contradiction R=1 in Omega rules it out. Merely multiplying by H=(r-a)(b-r), or a real correction of H, cannot impose the two complete walls while retaining both Helmholtz and the original radiation data.

This is a calculation on the actual complete C/P condition: assuming it forces exact equality of full fields and the explicit equation (5.2). It is not a generic sequence-rank or flux-positivity condition. Unknown eigenspace coefficients remain in the whole v. If a hidden mode changes v's local phase relative to V, the hypothesis ceases to hold and no exclusion is asserted.

## 4. Direct A comparison and boundary

A001's first generator has a completely unrestricted local phase theta but a nonzero smooth factor, and fails already by its own current identity. Section 3 is a different screen for A's proposed NEXT complex-zero generator if its core is an exact p+outgoing field on G_A and its envelope remains real. It allows all complex zeros; it does not require theta to lift or remain bounded.

At the time of this record A had posted only A001/A002, not a concrete new complex-zero core. Therefore this is a conditional generator test, not a claim that an unseen A construction has been disproved. A core specified only on the shell cannot be substituted into section 3 without its outward domain and incident/radiation decomposition. A general complex envelope also escapes this argument. Those distinctions are the exact applicability boundary.

The statement does not imply that equal phase on a WALL suffices: the analytic identity needs a three-dimensional open fluid patch. Nor does it conclude U_A=U_B from zero wall traces, which provide no such phase identity. It cannot settle general radial or CB/SC uniqueness by itself.

## 5. Dependencies, nearest inspected proofs and status

C081 foundations F2–F3 supply the exact analytic/outgoing facts and are reconstructed in section 2. C081 B4's winding argument and C082 A2's full normal-selection/time-reversal proof were read for scope; neither states this two-field radial interference test in the inspected text. This is a limited comparison, NOT whole-corpus or worldwide novelty.

The contemplated finite-E/time-reversal route is expressly abandoned: C082 A2 section 3 retains the specific smooth farfield correction, and section 5 disproves the proposed abstract smoothing shortcut. No extra incident plane was inferred here.

First open arrow: find or exclude a genuinely complex, phase-changing joint generator with legal global source representation that realizes BOTH full Cauchy components for the fixed original plane. No actual pair, nearroot, or new geometry range follows from this note. Evidence grade is author analytic screen only.

Reproduction: expand the exact product in section 2 and take its two prescribed radial subsequences; all full angular farfields remain. No numerical computation or spectral truncation.
