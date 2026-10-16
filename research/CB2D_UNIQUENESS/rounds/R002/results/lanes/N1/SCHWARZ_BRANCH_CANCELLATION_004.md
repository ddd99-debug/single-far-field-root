# N1: an exact cancellation at a Schwarz square-root endpoint

RH_MODE=RETHLAS_ONLY. This calculation tests an intermediate singularity-transfer claim. It is not a physical obstacle counterexample and introduces no new illumination into N2.

## The tempting claim and its scope

The nonlocal Cauchy integral in CAUCHY_VOLTERRA_003.md involves the Schwarz function. A tempting route is to argue that a finite Schwarz branch point, together with a nonzero continued normal-source coefficient, forces a branch singularity of U. That implication is false for general Helmholtz germs: the source itself can carry the precise fractional coefficient cancelling the kernel's geometric singularity. The fixed plane-wave source would need to exclude this cancellation; it has not yet done so.

## Exact local hypotheses

Set C=k^2/4. Let u be a holomorphic solution of u_zw+C u=0 near (0,0), with

    u(0,0)=0, u_w(0,0)=0, u_z(0,0)=A != 0,
    u_ww(0,0)=B != 0.

The zero curve has a branch w=S(z)=s z^(1/2)+O(z), where s^2=-2A/B. Let g(z)=u_z(z,S(z)). All fractional expansions are on one chosen local branch. Here nonzero A is a complex characteristic derivative, not a claim of a nonzero physical normal at an arbitrary Schwarz singularity.

## Computation of the actual source coefficient

Differentiating the PDE gives

    u_zw(0)=0,
    u_zww(0)=0,
    u_zzw(0)=-C A,
    u_zwww(0)=-C B.

Therefore the z^(3/2) coefficient of g is

    -C A s - (C B/6)s^3 = -(2/3) C A s.

Terms of g of degree zero and one are ordinary analytic terms; no z^(1/2) term occurs. The displayed coefficient follows from the differential equation and the zero curve, not from selecting an auxiliary source.

## The cancellation in the Cauchy integral

In the Riemann-series integral, the contribution from integrating that fractional term of g is

    -(2/3)C A s integral_0^z zeta^(3/2)d zeta
       =-(4/15)C A s z^(5/2).

The first kernel correction contains +C(z-zeta)S(zeta), and its leading geometric fractional term contributes

    C A s integral_0^z (z-zeta)zeta^(1/2)d zeta
       =+(4/15)C A s z^(5/2).

These terms cancel exactly. Contributions from the fixed part of the contour and from analytic terms in g are analytic in z. Higher Puiseux terms are constrained in the same way when u is regular; no conclusion about a singularity follows merely from the existence of the square-root Schwarz branch and A != 0.

## An explicit nonzero regular Helmholtz germ realizing the hypotheses

Use k=1 only for this exact intermediate test, choose any eta>0, and put c=(cosh(2 eta))^(-1/2). The entire function

    U(x,y)=cos x+c cos y

satisfies Delta U+U=0. At the complex point y0=i eta, choose the real x0 in quadrant II with

    sin x0=c sinh eta,  cos x0=-c cosh eta.

These two equations are compatible because c^2(cosh^2 eta+sinh^2 eta)=1. In characteristic coordinates centered at this complex point,

    u=0, u_w=0,
    A=u_z=-c sinh eta != 0,
    B=u_ww=(c/2)cosh eta != 0.

Thus the curve has the square-root form above while U is entire. This is an exact counterexample to the proposed intermediate noncancellation implication. It is not a unit plane wave plus outgoing field and is not offered as a CB2D counterexample.

## Consequence for the actual N2 route

To use the outer-wall Schwarz singularities, the full physical source must determine a continued g whose Puiseux coefficients violate the cancellation relations. Nonzero q, nonzero modes, the phase count, and the presence of a geometric branch point do not do that. Moreover a local analytic wall need not have a global algebraic Schwarz continuation; its domains and paths must be proved first.

The next exact calculation is to derive the continuation of the actual g from the signed full b sequence to the first accessible outer Schwarz singularity and compute the coefficient of z^(3/2). At a square-root point the relevant cancellation value is -(2/3)(k^2/4)A s. An exclusion would require a source-specific failure of this equality at a singularity that the hypothesized second wall forces to remain in true fluid. No such universal failure is currently proved.

## Dependencies and reproducibility

Only the exact local Cauchy formula, holomorphic Taylor expansion, and elementary trigonometric identities are used. The explicit example is a local complex-geometry test, with no shape optimization. Recompute the four differentiated PDE identities and the two rational integrals. No numerical certificate is used.

Verdict: CHECKPOINT.
