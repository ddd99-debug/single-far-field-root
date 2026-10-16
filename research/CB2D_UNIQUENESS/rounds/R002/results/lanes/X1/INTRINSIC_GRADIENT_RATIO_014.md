# Intrinsic nonlinear straightening by the ratio of actual complex gradients

Round R002, role X1, RH_MODE=RETHLAS_ONLY. Actual UTC tool reading during this calculation: 2026-10-16T07:53:32Z. A new exact local system for the actual two-phase switch, not an endpoint-continuation theorem.

## Hypotheses and normalization

Use the actual glued real phases u,v on the true fluid union near an exposed transverse switch. Normalize their leading jets to

    u=Im z^m+O(|z|^(m+1)),
    v=Im z^n+O(|z|^(n+1)),  m<n.

The R001 two-phase contact proof supplies finite m,n and m alpha,n alpha in pi Z. Put h=n-m, b_0=n/m, c=k^2/4. All derivatives below are actual derivatives on the true union or their one-sided smooth wall limits. No analytic reference pair or Schwarz germ is assumed.

## Lemma: the complex-gradient ratio is a valid coordinate

Let a=u_z and

    D=v_z/u_z.

For small nonzero z in the union, a is nonzero because

    a=(m/(2i))z^(m-1)+O(|z|^m).

Consequently

    D=b_0 z^h+O(|z|^(h+1)),
    D_z=b_0 h z^(h-1)+O(|z|^h).

The Helmholtz equations give the EXACT identity

    D_bar_z = c(Du-v)/a.                                  (14.1)

In particular D_bar_z=O(|z|^(h+1)), two orders below D_z. Define

    zeta(z)=z [D/(b_0 z^h)]^(1/h),                         (14.2)

using the smooth branch near 1. Then

    zeta=z+O(|z|^2),
    zeta_z=1+O(|z|),
    zeta_bar_z=O(|z|^2),
    mu:=zeta_bar_z/zeta_z=D_bar_z/D_z=O(|z|^2).             (14.3)

The map is an orientation-preserving local diffeomorphism on the punctured union and is C^1 at the vertex with derivative identity. After shrinking it is injective on a local union: that union is uniformly quasiconvex, being a C^1 perturbation of its fixed reentrant tangent sector; integrate the O(R) bound on the derivative of zeta-z along paths of length at most C_alpha times the endpoint distance. Taking C_alpha O(R)<1 proves injectivity. Thus (14.2) supplies a single coordinate for both actual wall germs, for every allowed transverse angle.

### Both complete walls become straight

At every nonvertex point of either actual wall, both real gradients are normal to that wall. Therefore D=q_v/q_u is real. The first normal trace is nonzero there after shrinking, by its finite leading order. Since D=b_0 zeta^h, each connected wall half-arc maps to one of the rays arg zeta in (pi/h)Z. The near-identity property selects its original tangent ray. Opposite halves map to opposite rays. Hence BOTH COMPLETE actual smooth wall germs become exactly straight lines in the same zeta coordinate.

This is a quasiconformal coordinate, not an asserted holomorphic change of physical coordinates.

## Second-order vanishing of the Beltrami coefficient on both walls

On a common zero wall, (14.1) gives D_bar_z=0. Differentiating (14.1) with respect to z gives

    D_zbar_z
      = c D_z u/a -D_bar_z a_z/a,

so D_zbar_z=0 there. Differentiating with respect to bar z and using
v_bar_z=bar D u_bar_z, with D real on the wall, gives D_bar_zbar_z=0 there as well. Therefore

    mu=0,  grad mu=0

at every regular point on either complete wall. The same is true of zeta_bar_z and its first derivatives. The coordinate is conformal to this order on both walls, while remaining nonconformal in the adjacent fluid.

## Universal leading nonconformal term

Substituting the two leading harmonic jets into (14.1) and dividing by D_z gives

    mu(z)= c/[m n h] [
        h z^2
        -n z^(2-m) bar z^m
        +m z^(2-n) bar z^n ] + O(|z|^3).                 (14.4)

This is a homogeneous order-two angular expression. Negative powers of z in this formula are harmless on the punctured union but show why smooth Cartesian extension of the coordinate to arbitrarily high order must NOT be assumed. Even for an analytic reference pair, this canonical coordinate need only have finite Cartesian regularity at the critical vertex.

For m=2,n=4, (14.4) reduces to

    mu(z)=c(z^2-bar z^2)^2/(8z^2)+O(|z|^3)
         =-2c x^2 y^2/z^2+O(|z|^3).

Thus the nonconformal term vanishes quadratically on each common axis, but is not identically zero for k>0. At k=0, (14.1) makes D holomorphic; the known conformal flat freedom returns. Formula (14.4) isolates a genuinely positive-k nonlinear geometric term.

## Exact closed equations retained by this coordinate

The construction retains the following physical-coordinate system:

    u_z=a,                    a_bar_z=-c u,
    v_z=D a,                  v_bar_z=bar D bar a,
    D=b_0 zeta^h,
    D_bar_z a=c(Du-v).                                  (14.5)

Eliminating v gives

    v=D u-(D_bar_z a)/c is real,
    (D_bar_z a)_z=c D_z u.                              (14.6)

These equations are exact; they do not use independently assigned cell modes. They are valid on the same true fluid union for both complete wall germs, so the disjoint sector obstruction in draft 012 does not apply to their formulation.

Equivalently, since a=u_z and v_z both solve Helmholtz, their quotient satisfies

    div(a^2 grad D)=0,

with a complex, nonvanishing coefficient away from the vertex. This is not a positive weighted energy identity.

If Z denotes the inverse coordinate, U=u composed with Z and V=v composed with Z satisfy the same transformed divergence-form equation

    div_zeta(A grad U)+k^2 rho U=0,
    div_zeta(A grad V)+k^2 rho V=0,

where

    A=det(DZ) (DZ)^(-1)(DZ)^(-T),  rho=det(DZ)>0.

Here A is symmetric positive definite, det A=1, and A=I+O(|zeta|^2). Both U,V vanish on the two complete straight lines. The complex-gradient relation in (14.5), and hence the actual relation between A,rho and the two phases, must be retained; replacing them by arbitrary coefficient fields would enlarge the problem.

## First unpaid nonlinear step

The coordinate achieves simultaneous exact straightening for the actual pair without an analytic reference and without evaluating outside the true fluid. The remaining step is to obtain endpoint analyticity or a suitable uniqueness estimate for the coupled singular system (14.5)--(14.6), including its metric relation. The facts mu=O(r^2) and mu=grad mu=0 on the walls do not alone imply mu is analytic or zero. Nor does odd reflection of U,V automatically preserve the original constant-coefficient physical equation.

In particular this draft does not infer physical continuation from a general quasiconformal straightening. Its purpose is to replace an unavailable Schwarz germ by an explicit, legal nonlinear system using both actual phases.

## Dependencies and reproducibility

Use the R001 finite-order and two-phase contact lemmas, elementary complex differentiation, and the inverse function argument stated above. All formulas can be checked from u_zbar_z=-c u and v_zbar_z=-c v. Native search 013 was diagnostic and supplied no theorem imported here. No numerical computation, black-box quasiconformal representation theorem, or verifier is used.

