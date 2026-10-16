# M / R002 / physical diagonal corner barrier for the actual lifted component

RH_MODE=RETHLAS_ONLY. Author scoped theorem, not independently reviewed. This is a further boundary restriction on M004, not COMPLETE N2 and not the original target.

## Statement and hypotheses

Assume the original strict nested equal-data configuration, with actual inner exterior G, smooth Jordan wall Gamma, original unit plane wave p, actual field U=p+s and q=partial_nu U. Use M004's source functions V,H, the source point a0 in the material, the proper analytic component C carrying an actual outer-wall arc, and its global logarithmic lift R on the normalization S. Thus exp R=P=(z-a0)(w-conjugate(a0)) and V=HR/(4pi), with both actual phases zero on this lift.

If a is a point of Gamma for which q(a) and H(a,conjugate(a)) are both nonzero, then (a,conjugate(a)) is not in the closure of C from G x G*. More strongly, a product neighborhood of this corner contains no points of C.

This assertion makes no analyticity assumption on Gamma. It does not exclude mixed endpoints (a,w) with w different from conjugate(a), off-diagonal corners, points with q=0 or H=0, or nonisolated ends at infinity.

## Dependencies

1. The exact actual-source representation and M004 logarithmic lift. No arbitrary zero component is substituted for C.
2. Smooth boundary regularity of the actual Dirichlet scattering field, so q is C-infinity. This is an unchanged original smooth-wall elliptic consequence.
3. The elementary one-sided regularity argument below for the characteristic source integral. The proof is given rather than relying on an unexamined tangential-limit theorem.
4. No Schwarz function for the smooth inner wall, no analytic continuation through that wall, and no finiteness of the zeros of H on the wall.

The R001 boundary-jet proof gives finitely many zeros of q if desired, but that stronger fact is not needed for this theorem.

## One-sided source regularity at a characteristic corner

Choose a local branch L0 of log P near (a,conjugate(a)), real on the physical diagonal. Let U0=V-H L0/(4pi) on the local exterior product. It agrees with U on the physical exterior diagonal. The actual source construction expresses U0 as the entire kernel contribution plus a sum of single logarithmic integrals

    integral J((z-gamma(s))(w-conjugate(gamma(s)))) q(s) log(z-gamma(s)) ds,
    integral J((z-gamma(s))(w-conjugate(gamma(s)))) q(s) log(w-conjugate(gamma(s))) ds,

with the continued branches and smooth terms fixed by the actual physical sheet. There is no product of the two logarithms. A smooth partition localizes the singular integrals to a wall arc; the rest is holomorphic across the corner.

These integrals are C2 up to the one-sided product closure, in fact C-infinity. Here are the needed estimates. For a C-infinity contour gamma and smooth density f, the Cauchy integral with kernel 1/(gamma(s)-z) has continuous one-sided limits. Choose the nearest contour point gamma(s0) to z and subtract f(s0) from the density written against dgamma. In a fixed tubular neighborhood,

    |gamma(s)-z| >= c sqrt((s-s0)^2+t^2),
    |f(s)-f(s0)| <= C |s-s0|,

where t is signed normal distance. Thus the subtracted integrand is uniformly bounded locally, its integral over an arc of length delta is O(delta), and on the complementary arc ordinary dominated convergence applies. The constant density part is the Cauchy index plus a locally smooth cutoff remainder. This proves the full one-sided limit, including tangential approach, uniformly for smooth parameters.

Higher derivatives are handled before taking limits. In the localized integral the identity

    partial_z [1/(z-gamma(s))]
       = -(1/gamma'(s)) partial_s [1/(z-gamma(s))]

and integration by parts transfer each additional Cauchy-kernel derivative to a smooth density; cutoff derivatives are nonsingular. Derivatives falling on J are smooth, uniformly in the other characteristic variable up to its boundary. The same argument applies separately in w. The original logarithmic kernel itself is locally integrable with a uniform O(delta |log delta|) bound. These facts yield the claimed joint C2 one-sided extension of U0. Differentiation along the physical diagonal agrees with the original physical C2 derivatives.

For literature orientation only, Young arXiv:2301.12287, Theorem 1.4.3, states the Holder-density jump formula on a smooth contour away from its endpoints. Its proof and Basic Lemma were read in extracted lines 1155-1422. The text refers the tangential geometric step to another source; the nearest-point estimate above pays that step directly for the stronger smooth data used here. No uninspected theorem from that referenced source is imported.

## Corner calculation

Orient Gamma counterclockwise by arclength gamma(s), write tau=gamma'(s), and nu=-i tau, the material-to-fluid normal. In Wirtinger coordinates the wall identities are

    U0_z tau + U0_w conjugate(tau)=0,
    -i U0_z tau + i U0_w conjugate(tau)=q.

Consequently, on the physical diagonal,

    U0_z tau= i q/2,       U0_w conjugate(tau)= -i q/2,
    U0_z nu=q/2,          U0_w conjugate(nu)=q/2.          (1)

Use product tubular coordinates

    z=gamma(s+delta)+t_z nu(s+delta),
    w=conjugate(gamma(s-delta))+t_w conjugate(nu(s-delta)),

where t_z,t_w are nonnegative and strictly positive in G x G*. Taylor expansion of the one-sided C2 extension about (gamma(s),conjugate(gamma(s))) and (1) give

    U0(z,w)=q(s)/2 [t_z+t_w+2i delta]
                 + O((t_z+t_w+|delta|)^2).                (2)

The constant is uniform on a sufficiently short closed wall arc. If |q(s)|>=c0>0 there, the modulus of the linear term is bounded below by

    c0/(2 sqrt(2)) [t_z+t_w+2|delta|].

After shrinking the neighborhood, the quadratic remainder is strictly smaller whenever t_z+t_w+|delta|>0. Thus U0 has no zero in this local exterior product. Its only zeros in the corresponding small product closure lie on the physical diagonal wall. This is a one-sided barrier, not an assertion of analytic continuation across Gamma.

## Why the arriving component is on this sheet

Since H(a,conjugate(a)) is nonzero, it remains nonzero in a product neighborhood. On C in that neighborhood M004 gives

    R=4pi V/H,       exp R=P.

The one-sided trace U0(a,conjugate(a))=0 implies
4pi V/H tends to L0(a,conjugate(a)) at the corner. Hence on C sufficiently near the corner, R-L0 lies in 2pi i Z and has modulus less than pi. It must equal zero. Therefore U0=0 at every such point of C, contradicting the local barrier (2). The neighborhood contains no points of C. QED.

## Consequence and exact unpaid step

The same physical source pairing used on the outer wall gives on the inner wall

    integral_Gamma q conjugate(H) ds
        = -(1/(2pi)) integral_S1 |F|^2 dtheta <0.

Therefore qH is not identically zero on Gamma, and there is a nonempty open wall arc on which the theorem excludes physical diagonal corner accumulation. This pairing is reuse of the actual-source identity, not a new positivity law for off-diagonal endpoints.

The first unpaid implication for this route is: the actual component must encounter a prohibited regular diagonal corner, or another endpoint with an incompatible exact source constraint. Nothing here forces that implication. Nonlocal mixed traces in N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md remain present. In particular an arriving logarithmic sheet at H=0 cannot be replaced by the physical sheet by this argument.

## Reproduction and scope

Read M004 and its actual-source definitions, apply the displayed tubular-coordinate derivatives, and retain the H-nonzero sheet identification. The theorem remains valid with a general smooth Dirichlet field admitting the same source lift; it alone does not exploit enough of the single incoming atom to close N2. Status: author proof / AUDIT_FINDING_ONLY pending independent checking; original target UNRESOLVED, whole-problem verifier NOT_COVERED.

