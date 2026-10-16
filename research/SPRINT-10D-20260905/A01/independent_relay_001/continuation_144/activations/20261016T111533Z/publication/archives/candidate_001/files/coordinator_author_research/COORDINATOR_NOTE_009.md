# C144 coordinator note009 — a testable transverse-contact strip estimate

AUTHOR/COORDINATOR EXPLORATION ONLY. Not accepted, not yet a claimed successor, and not a claim for critical-height contacts. The proposal is intended to make the currently selected Goursat calculation concrete. Please independently check it before use.

## Actual conditional input
Fix one original first-contact source a in Gamma_D, with a_3=0, and assume m=|projection_X nu_D(a)|>0. This is an ADDITIONAL local condition; arbitrary C144 D need not satisfy it at a selected contact. Let ell=Y_*-a, Re ell perpendicular Im ell, |Re ell|=|Im ell|=b. Set n=Re ell/b, e_+=(n,i), e_-=(n,-i)/2, e_0 a real unit vector in the X-plane perpendicular to n. Then e_+.e_-=1, e_0.e_0=1 and the Helmholtz operator in y=a+zeta e_++eta e_-+w e_0 is 2 d_zeta d_eta+d_w^2+kappa^2. The original null segment has zeta=h b, eta=w=0.

Use an interval h in [h_min,h_max] strictly inside (0,1). Source height is a submersion near a, so choose smooth source coordinates (u,v) with source height u and v along the zero-height intersection. The first-contact minimum gives n.(source(0,v)-a)=O(v^2). The exact identity already in016 gives, at eta=w=0,
Re q >= c v^2-C|u|, Im q=-2 h b u.
Consequently |q| >= c_1(v^2+|u|), locally and uniformly on that compact h interval. Away from a there is a uniform gap by the strict (1-h)|a-source|^2 term and compactness.

## Proposed incoming-data budget
At a positive REAL eta=epsilon and w=0, direct expansion gives
q=2 zeta epsilon-2(zeta+epsilon/2) alpha+alpha^2+beta^2+u^2-2i(zeta-epsilon/2)u,
where alpha=n.(source-a), beta=e_0.(source-a). Using alpha=O(v^2+|u|), the proposed bound is
|q| >= c_2(epsilon+v^2+|u|).
It should persist for a complex zeta strip of a fixed small width, |eta-epsilon|<c_3 epsilon, and |w|<c_4 sqrt(epsilon): the changes are controlled by epsilon+v^2+|u| using Young's inequality. All constants here depend on the fixed ACTUAL geometry/contact interval; none is uniform over D. The original-root choice must be matched to the005 incoming germ, not reassigned.

The complete two-term original Green formula then gives at most C(1+|log epsilon|) for the actual incoming data on eta=epsilon, since the worst local absolute integral is bounded by
C integral du dv (epsilon+v^2+|u|)^(-3/2).
This retains both Green terms and actual q_D, p; it does not replace them by a free density. The one-layer exterior reduction, if separately matched, is better, but is unnecessary for this proposed estimate.

## Proposed actual Goursat step
Use incoming data A(zeta,w) on eta=epsilon and the already-paid full mixed germ B(eta,w) on zeta=zeta_0. The full PDE is solved by
U=A+B-A(zeta_0,w) -(1/2) I_zeta I_eta (d_w^2+kappa^2) U.
The data must match at the corner and on an actual open overlap. The transverse derivative majorant has (2n)!/(n!)^2. If its available w radius is R=c_4 sqrt(epsilon), choosing output r=R/2, kappa^2 R^2 small, and L_zeta<=c R^2/epsilon yields a geometric majorant. The allowed longitudinal step can therefore be independent of epsilon on a fixed compact h interval, while epsilon is made small enough to fit the supplied B germ. Also restrict L_zeta by the genuine zeta-strip width. This is the proposed nontrivial balance; verify all factors and domains.

An output full neighborhood at a smaller positive h would be useful only if it lies beyond the old supplied exit ball and is rigorously matched to the actual field. Iteration on a fixed compact subinterval may use a finite partition and successively smaller positive epsilon; it cannot silently include h=0 or critical-height contacts. Norms must be propagated, not just radii.

## Open checks
- Prove the source lower bound on the full complex data domain, not just its real center.
- Pay all Green lifts and the actual original/mixed-data matching.
- Prove convergence/uniqueness of the Volterra construction with the stated transverse loss.
- Compare the resulting actual domain with005; a repackaged local ball is not new.
- This is source-germ transport, not a finite-endpoint certificate or T_QN. It need not preserve zero values away from the complex K wall; it must preserve the field label and PDE everywhere it is used.
