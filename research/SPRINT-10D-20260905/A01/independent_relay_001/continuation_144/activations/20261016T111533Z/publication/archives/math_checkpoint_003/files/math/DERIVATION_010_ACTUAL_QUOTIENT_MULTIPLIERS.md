# The actual quotient, its inner source, and two higher multiplier identities

AUTHOR_RESEARCH. This is a direct calculation under the same hypothetical T_QN pair, not a proof of that pair's exclusion. It imports no new incident field, arbitrary density, or geometric condition on D. Coordinator NOTE004 is a preliminary cross-check, not an accepted premise.

## Statement and actual domain

Write G=R^3 minus closure(D), L=Delta+kappa^2, and let V_D be the actual total field u_D on G and zero on D. Define f=V_D/P. Because the same actual u_D is analytic across the real Gamma_K and vanishes there, division by the regular real-analytic defining function P extends f smoothly across Gamma_K. This follows locally by using P as one analytic coordinate and integrating the derivative of u_D in that coordinate; it is not a division of an arbitrary exterior solution. On Gamma_D, strict nesting makes P nonzero, and

    f=0,       partial_nu f=q_D/P.                         (Q1)

The zero extension is H^1, generally NOT globally H^2. In particular, as distributions,

    L(P f)=q_D delta_GammaD,
    Lf=1_G (Lf)_fluid+(q_D/P) delta_GammaD,
    P Lf+2 grad P.grad f+(Delta P)f=q_D delta_GammaD.    (Q2)

All integrals below are fluid integrals. The notation |Lf|^2 means |(Lf)_fluid|^2; no square of a wall distribution is used. On G the equation is

    P Lf+C_P f=0,  C_P=2 grad P.grad+Delta P.            (Q3)

At infinity P is comparable to r^4, f=O(r^-4), grad f=O(r^-4), and (Lf)_fluid=O(r^-5). These estimates follow from the original coefficient-one plane plus the actual outgoing scattered field, followed by division by P. They are used only for real integrations, not as complex endpoint estimates.

## Ordinary energy and why it is not an additional sign

Integration of (Q3) against bar(f), taking the real part, gives

    integral_G P (|grad f|^2-kappa^2|f|^2)
        = (1/2) integral_G Delta P |f|^2.               (Q4)

The D boundary vanishes here because f=0. P changes sign across K. There is no positive-energy conclusion from (Q4). Its imaginary part is the actual conserved-current identity described in NOTE004, not an independent source incompatibility. In a split integration at Gamma_K the two opposite normal-derivative terms must be retained before summing.

## A full radial multiplier, including the D source

Put b=grad P and d=Delta P. Multiply (Q3) by x.grad bar(f) and take real parts. Direct integration by parts yields

    integral_GammaD (x.nu) |q_D|^2/P
      = integral_G [ (P+x.b)|grad f|^2
          +2 Re((b.grad f)(x.grad bar(f)))
          -(3d+x.grad d+kappa^2(3P+x.b))|f|^2 ].       (Q5)

For clarity, the three contributions before multiplication by two are

    Re integral P Delta f (x.grad bar(f))
      = -(1/2) integral_GammaD P(x.nu)|partial_nu f|^2
        +(1/2) integral_G (P+x.b)|grad f|^2
        -Re integral_G (b.grad f)(x.grad bar(f)),

    Re integral 2(b.grad f)(x.grad bar(f))
      = 2 Re integral_G (b.grad f)(x.grad bar(f)),

    Re integral (d+kappa^2 P)f(x.grad bar(f))
      = -(1/2) integral_G (3d+x.grad d
                             +kappa^2(3P+x.b))|f|^2.

The exterior domain normal on the inner wall is -nu. At that wall grad f is purely normal, giving exactly the displayed sign. There is no Gamma_K boundary: f is smooth there and the calculation is made on the whole G.

## A higher multiplier with the complete commutator boundary

Pair (Q3) with L bar(f). Let H_P be the Hessian of P. The exact integration-by-parts identity is

    Re integral_G (Lf) overline(C_P f)
      = - integral_GammaD (partial_nu P)|q_D|^2/P^2
        -2 integral_G sum_ij P_ij (partial_i f)(partial_j bar(f))
        +(1/2) integral_G Delta^2 P |f|^2.             (Q6)

The Hessian quadratic form in this formula is real. To verify the boundary rather than hide it in a formal commutator, let n denote the exterior-domain normal and use f=0 at the boundary. Then

    Re integral Delta f (2 b.grad bar(f))
      = integral_boundary b.n |partial_n f|^2
        -2 integral H_P[grad f,grad bar(f)]
        +integral d|grad f|^2,

while Re integral Delta f d bar(f) cancels the last term and leaves (1/2) integral Delta d |f|^2. The kappa^2 contribution to Re integral Lf overline(C_P f) is a boundary term kappa^2 integral b.n |f|^2, hence zero. Finally n=-nu on Gamma_D gives (Q6).

For the specified quartic,

    P_ij=(2+12 x_i^2) delta_ij,
    Delta P=6+12|x|^2,   Delta^2 P=72.

Consequently the actual higher identity is

    integral_GammaD (partial_nu P)|q_D|^2/P^2
      = integral_G P |(Lf)_fluid|^2
        -4 integral_G |grad f|^2
        -24 integral_G sum_i x_i^2 |partial_i f|^2
        +36 integral_G |f|^2.                         (Q7)

This is the commutator [L,[L,P]] calculation with its actual inner source retained. It is not the source-free whole-space commutator identity.

## Justification of limits and full sharp

Integrate first on G intersect B_R. Smoothness up to Gamma_D follows from the original smooth sound-soft problem; division is harmless there because P is bounded away from zero. Near Gamma_K analytic division has already removed the apparent pole. The estimates above make every displayed volume integral absolutely convergent. In (Q5) the largest outer boundary term is O(R^-1). In (Q6) boundary terms from grad P and two gradients of f are O(R^-3), and the other outer terms also tend to zero. Thus no incident-plane cap is silently set to zero before division; the decay here belongs to the actual quotient on REAL space.

All formulas apply separately to the full sharp field obtained from the original real conjugate total field before any complex restriction. Its real quotient is bar(f), its inner source is bar(q_D)/P, and the real quadratic formulas are the same. This coincidence does not estimate the two complex phases at Y(Z).

## What the calculation does and does not pay

The strict negative P on Gamma_D is used in defining (Q1)-(Q2). It does not fix the signs of x.nu or partial_nu P, and the bulk term P |Lf|^2 also changes sign. Even the geometry of a legitimate off-center ball inside K makes both normal factors change sign: for D=B((c,0,0),epsilon) with 0<epsilon<c and c+epsilon small enough, the near and far axial normals give opposite signs. This is a test of a proposed pointwise geometric sign only, not a same-data obstacle example or a counterexample to a possible weighted inequality for the actual q_D.

First unproved arrow for this branch: the exact actual-source identities (Q5)-(Q7) imply a coercive sign or quantitative estimate that controls the common smooth correction. No such inequality has been proved. The identities alone neither pay a new complex source face nor bound that correction. A claimed positivity obtained by deleting the inner wall, replacing P by |P|, squaring the distributional Lf, or treating f as a source-free entire field would be false reasoning.

## Dependencies and reproduction

Use the actual equal-data shell binding in DERIVATION_001, the original exterior plane/outgoing solution and smooth boundary regularity already used by packet002/005, and elementary real integration by parts. No compactness-to-arrival argument, new entire-field theorem, spectral simplicity, or external result is used. Reproduce (Q5) with the multiplier x.grad bar(f), and (Q6) directly with 2 grad P.grad bar(f)+(Delta P)bar(f); keep the normal -nu on the inner boundary throughout.
