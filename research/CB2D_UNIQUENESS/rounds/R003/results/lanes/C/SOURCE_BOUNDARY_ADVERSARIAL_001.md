# R003/C: actual involution, source sheets, and the boundary quantifier

RH_MODE=RETHLAS_ONLY. History visibility: the task packet and explicitly allowed R001/R002 references. This is an author-side adversarial reconstruction, not a fresh nonauthor final audit. The original complete uniqueness target is not proved here.

## Hypotheses and dependencies

Retain the original preselected k>0, d in S1, coefficient-one p, smooth Jordan material D, actual outgoing scattered field, and actual material-to-fluid q. Conditionally use the actual two-phase component constructed in R002 M004 (strict nesting) or M012 (the full remaining comparison geometry). In the latter case retain the complete R001 geometry/contact/cell/errata chain and keep hidden fields distinct.

Write G=C\cl(D), Omega=G x G*, P=(z-a0)(w-conjugate(a0)), and

    U=V-H L/(4pi), U#=V#-H# L/(4pi), exp L=P.

The actual component C is a closed irreducible component of

    Delta=V H#-V# H=0

carrying an actual physical common-zero germ with H not identically zero. Its connected normalization nu:S->C carries the paid holomorphic lift R with exp R=P o nu and both zero equations. These are the exact scoped M004 conclusions, not an assumption that every determinant component is an actual zero component.

## 1. Exact real involution on the actual component

Let rho(z,w)=(conjugate(w),conjugate(z)). Because Delta#=-Delta, rho preserves its zero set. The chosen physical arc is fixed pointwise. At a regular point of its analytic complexification, rho sends its germ to itself; hence the global irreducible component containing that germ is rho invariant. This uses the actual arc to choose the component and does not permit switching branches at a singularity.

On regular points define tau by nu(tau s)=rho(nu(s)). The local normalization disks distinguish the analytic branches at each singularity. The anti-holomorphic map rho permutes these local branches and lifts to their disks, with tau squared equal to the identity because this holds off the discrete singular fibers. Thus tau is an anti-holomorphic involution of S.

The function R^tau(s)=conjugate(R(tau s)) is holomorphic. On the starting physical arc R is the physical real logarithm log|z-a0|^2, so R^tau=R there. The identity theorem on connected S gives

    R(tau s)=conjugate(R(s)).                         (C.1)

This proof does not require dividing topology or a compactification. In the nonnested case it does not supply a complete physical oval: M012 starts from an exposed arc only.

## 2. The reflected arriving integer is the opposite integer

Use N2b's fixed source cut and counterclockwise arclength gamma:[0,T]->Gamma. At a controlled corner P_tu=(gamma(t),conjugate(gamma(u))) put

    J_s(P)=sum_{j>=0}[-k^2(z-gamma(s))(w-conjugate(gamma(s)))/4]^j/(j!)^2,
    A_q(t,u;P)=integral_u^t J_s(P)q(s)ds,
    B_q(P)=integral_0^T J_s(P)q(s)ds.

With N2b's sign convention, the branch indexed by its actual integer n has

    U_n(P_tu)=i[A_q(t,u;P_tu)+n B_q(P_tu)]/2,
    U_n#(P_tu)=i[A_barq(t,u;P_tu)+n B_barq(P_tu)]/2.   (C.2)

The integer is determined by arrival on S; it is not chosen after testing the moments. The kernel satisfies

    J_s(P_ut)=conjugate(J_s(P_tu)).

Conjugation and reversal of the unwrapped arc now give directly

    conjugate(U_m(P_ut))
       =i[A_barq(t,u;P_tu)-m B_barq(P_tu)]/2.

Consequently the involution-compatible identity is

    U_n#(P_tu)=conjugate(U_{-n}(P_ut)),
    n(tau s)=-n(s).                                  (C.3)

Here the second equality is relative to conjugate local reference logarithms and the displayed unwrapped arc convention. Recutting or changing the reference adds fixed integers; the invariant assertion is (C.1), and the paired reference changes must also be conjugate. At points where both H and H# vanish, field values alone do not identify the sheet, but the actual R still does.

For an arriving common zero, write

    M_q=A_q+nB_q=0, M_barq=A_barq+nB_barq=0.            (C.4)

At the reflected endpoint the two moments are -conjugate(M_barq) and -conjugate(M_q). Thus they repeat the two original equations. No nonnegative quantity is produced. In particular the off-diagonal point is not replaced by a physical point, and the restricted arc kernel is not replaced by a full-wall kernel.

## 3. What the negative physical pairing does and does not quantify

The exact identity is

    integral_Gamma q conjugate(H) ds=-||F||_2^2/(2pi)<0. (C.5)

Its quantifiers are one complete physical wall, its actual density, and the physical entire H at that wall. In (C.4), the coordinates are two possibly different wall points, the integration path is restricted and sheet dependent, and J is generally complex. The hypotheses of (C.5) do not identify either expression in (C.4) with its left-hand side.

The real involution preserves simultaneous vanishing; it does not change restricted correlations into norms. Even if an exhaustion of S could be justified, a pairing of boundary terms would still require their exact orientation, mixed-domain corrections and sheet integers. Deleting the N2b U^{ie} or U^{ei} terms would be an additional false interface replacement, not a consequence of C.1.

## 4. Compactification and winding audit

M004 proves properness of the normalization over compact subsets of the ambient Omega. This is not properness of either coordinate projection. Its logarithm gives only

    wind(z-a0)+wind(w-conjugate(a0))=0

on loops actually lying in S. Physical winding (1,-1) is consistent with it. A selected radial deck loop need not lie in S.

The R002 annulus model is retained only as a previously known diagnostic: for G={|z|>a} and a<R, C={zw=R^2} inside G x G* has normalization a<|z|<R^2/a, R_lift=log R^2, and tau(z)=R^2/conjugate(z). Its fixed oval is |z|=R. Both boundary circles are paired mixed source boundaries; neither is a physical diagonal corner and neither is a full punctured end. Even perfect regularity of those boundaries would not force the qH diagonal barrier to apply. This is a geometric diagnostic, not an actual scattering pair and not new R003 progress.

No theorem read here implies that an arbitrary S has a compact bordered normalization, that all ends are regular arcs, or that it is a double of one chosen side. Those conclusions remain missing evidence, rather than statements declared false for the actual source object. The annulus example specifically defeats only the stronger claim that these geometric/logarithmic facts force a diagonal corner or infinity.

## First unsupported implication

The original source restrictions, together with the global actual S, force a boundary arrival configuration incompatible with the full two-phase mixed/corner equations and their actual sheet integers.

The involution supplies C.1-C.3 but does not establish that implication. No failure of the original uniqueness statement is claimed.

## Reproduction and evidence

Read the complete M004 source definitions, N2b jump derivation, and M012 plus the R001 chain if the full-class entry is used. Check Delta#=-Delta on the selected germ, lift through its local branch disks, and apply the identity theorem to R^tau. For C.3 conjugate C.2, reverse only the endpoint arc, and keep the full-wall period unchanged before transforming n. Native retrieval and a narrowly targeted web fallback are preserved in logs; no result returned by those searches is imported as a theorem.

Terminal verdict: CHECKPOINT
