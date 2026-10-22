# Complete author audit of the R16 revision

stage11a round44; PHAROS; AUTHOR_UNVERIFIED.
This is an author check, not an independent review or native verdict.
No original or revised fragment is treated as accepted.

1. Read the full original S/P and native diagnostic. The counterexample
   v=((1+x)/2,(1-x)/2) has induced pair (1,1): pointwise l1 value
   one, first derivative l1 norm one, higher derivatives zero. Its
   component-summed norm is 2+r. Thus the rejection cannot be fixed
   merely by rewording a norm description. Revised (14) keeps that
   norm and proves the missing m factor.

2. Checked the reverse conversion directly: each coordinate derivative's
   output l1 norm is bounded by the original sum of component suprema;
   the induced l1 multilinear norm is the maximum over coordinate
   input tuples. Thus (A,1/r) really follows from a summed norm A.
   The proof never uses the false forward conversion in reverse.

3. Checked the tensor-to-entry transition separately. A fixed ∂a has
   the original shifted pair. Listing every column of Dv requires
   d times its amplitude. As a local diagnostic, v(x)=x on a
   two-dimensional l1 unit ball has first derivative operator norm
   one but the Jacobian entry-sum norm is two. The revised Der_d
   distinguishes these quantities. This is an internal check, not
   a physical counterexample or separate result.

4. Traced every original formula (11)–(75). REVISION_MAP records all
   of them, including unchanged scalar uses and the precise revised
   budgets. S.diff/P.diff preserve exact differences. Original norm
   S(1), independent input ball S(2), complete body and all output
   quantifiers remain; no scalar-only or fixed-output weakening.

5. P(20)–(23) use genuine entry-summed algebra from the start.
   Mν counts all three components and both z derivatives, the graph
   perturbation counts both columns, and transpose preserves the
   entry-sum matrix norm. All nine entries of J, inverse J and a,
   and all three b components are included. Their direct bounds
   remain sufficient without the false old P(14). In the inverse
   series the n=0 term is J0^-1 itself, with norm M0; the proof
   does not give the identity matrix entry-sum norm one. The direct
   two-column perturbation estimate proves the forward J bound.

6. The divided coefficients and conormal coefficients now have
   explicit scalar Rec/Root pairs (24a). The full normal is separately
   counted as a three-vector. No unknown field amplitude enters
   these geometric coefficient bounds. Derivative growth of every
   t-dependent coefficient remains in the normal recursion.

7. The complete finite Dirichlet argument and both recursions are
   retained, including the -2,-1,0 indices and E+J. Their output
   is a complex scalar, so their summed conversions have m=1.
   The three-coordinate factor is 8 and the boundary factor is 4.
   Formula (46a) records the exact linear amplitude majorant. The
   actual original-plane starting norm retains full K*||ℓp||.
   The common pair used by Q and its inverse is explicitly fixed as
   Aq=Qlin(1)Ep, Ep=Cst Cpull 2K*||ℓp||, before those budgets.

8. The complete nonhomogeneous outgoing solver still pays the remote
   H1/2 trace through CE=CL(1+2K*MB). The local lift pays both
   derivative losses, and the physical conormal contains both
   tangential b terms. Their finite two-term sum is explicit in
   (53a). The argument never assumes a global Gevrey trace.

9. Complete Green and FF4 loads, not only local source traces, are
   bounded on the entire prescribed enlarged complex observer
   compacts. Original normal/FF4 signs and all modes are retained.
   Source derivative order and observer derivative order are paid
   separately. Scalar Cauchy factors do not create vector output
   components. The new transport formulas retain the entire compact.

10. Q=(Re q,Im q) has induced pair (2Aq,Bq). It is distinct from
    its summed norm. The real inverse proof remains the full
    normalized Faà di Bruno majorant. Z0 now explicitly bounds the
    zeroth derivative in l1, and (70) has CZ=8AZ. Only the scalar
    majorant is holomorphic; no s>1 source continuation is asserted.

11. The table (71a) includes Der_2 for both DX and DZ. Metric
    products use the exact l1 bilinear bound, determinant has two
    scalar products and adjugate is an entry permutation. Positive
    scalar lower bounds precede each root or reciprocal. All
    resulting amplitude increases propagate into composition and
    reciprocal growth, hence into the named widths. No output
    Ci=4mi Ai is silently substituted as an old pair amplitude.

12. Both entrywise metric compositions and the actual tensor metric
    h=DZ^T(g∘Z)DZ are included. Its determinant is μ². The physical
    area density remains sqrt(det g(Z))|det DZ|; neither a fixed
    reference area nor a missing Jacobian replaces it. Every
    two-by-two matrix has four entries in the final norm conversion.

13. For observer derivatives, the outer kernel amplitude carries
    β!η^-|β|, while Comp's growth depends on BH and pZ, not that
    amplitude. (73a) therefore has one β-independent source width
    for every observer derivative. The actual-area multiplier
    contributes Aμ,Bμ exactly.

14. Density transport uses the proved scalar norms Cμ,Cμinv and
    gives Cμ Cμinv Rr at the displayed minimum width. The exact
    area change yields (74), including zero mean. Supported zero
    extension and reference composition are described explicitly;
    the reference growth is independent of Rr. Annular division
    never crosses q=0 and all reciprocal factors are displayed.

15. Final δ in (76) uses finite native C6→C1 continuity, input norm
    bounds and fixed geometric margins, plus the full weak-inverse
    radius. It contains no Gevrey output condition. The added cap
    δ≤1 is explicit. Corrected output component factors need no
    further finite-ball shrink; Der_2 costs affect the downstream
    transport widths through the table. The actual q-coordinate
    preassigned annuli are preserved, with their margins retained.

16. All three native dependencies are cited at their mathematical
    uses inside P, not merely listed in metadata. The Murthy source
    is personally read at its carrying theorem and proof pages;
    its qualitative theorem is not imported as a uniform-family
    estimate. No unverified R16/R17/R18/N41 result is a premise.

17. The full physical and geometric dependency scope remains:
    fixed original k,d,p; one finite actual body; entire wall and
    connected own fluid; complete resonant inverse; finite trace
    and source loads; analytic reference patch; fixed real and
    complex gaps; σ,LQ,ηw; and nonzero-annulus margins. No h-uniform,
    target-price, self-map, iteration or second-wall claim follows.

Author outcome: the identified false conversion and its dependent
budgets have been replaced by complete derivations within this
integrated proof. No additional unresolved substantive issue was
identified in this audit. This is not native acceptance and cannot
be cited downstream as a fact. A future whole assessment, if main
authorizes it, must read the full revised S/P and its dependencies.
