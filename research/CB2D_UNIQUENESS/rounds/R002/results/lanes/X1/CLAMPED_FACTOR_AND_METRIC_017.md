# Clamped common factor and the actual metric wall constraint

Round R002, role X1, RH_MODE=RETHLAS_ONLY. This calculation continues the actual nonlinear fixed-sector system of draft 016. It is not a reference-pair linearization. All identities below are on the true fluid image; no Schwarz continuation is assumed.

## Hypotheses and scope

For the common-factor reduction assume the particular allowed case m=2, n=4, alpha=pi/2. Keep the full actual pair and its intrinsic coordinate from draft 014. The general fixed-sector system 016 remains necessary for arbitrary orders and angles. The metric wall identity in the last section holds for all orders and all allowed transverse angles.

Write z for the intrinsic coordinate in this draft only, and retain

    D=2z^2,  D'=4z,  K=bar D-D,
    E=V-DU,  c=k^2/4,
    P=(u_z_physical composed with Z) Z_z,
    w=Z_z,  eta=Z_bar_z/Z_z,
    rho=(1-|eta|^2)|w|^2.

The complete common walls are the two axes, and the domain is the straight reentrant sector obtained from the actual fluid union. Derivatives and quotients at its outer rays mean one-sided traces.

## Exact clamped factor

Draft 016 gives E=grad E=0 on both complete axes. On every punctured neighborhood, division twice in the transverse direction therefore gives

    E=K^2 C.                                             (17.1)

Here C is smooth away from the vertex up to all legal wall sides. The leading homogeneous terms give

    C=i/8+O(r).

The estimate is uniform up to the walls. To see this near one ray, divide by its squared transverse coordinate using the integral Taylor formula; the other axis has distance comparable to r. The scaled derivative estimates of the actual fields control the remainder. Away from rays ordinary division applies. This argument gives conormal estimates at the vertex; it does NOT claim that C has a convergent Cartesian Taylor series, or even a smooth Cartesian extension there.

Because U and V are real,

    U=K(C-bar C),
    V=K(bar D C-D bar C).                                (17.2)

The identity E_bar_z=K bar P then gives

    bar P=2 overline(D') C+K C_bar_z,
    P=2D' bar C-K (bar C)_z.                             (17.3)

Substitute these into U_z=P+bar eta bar P and use eta P=c rho E/D'. The exact first-order constraint is

    K C_z-D'(C+bar C)
         =c rho K^2 bar C/overline(D').                   (17.4)

Its conjugate is also imposed. The remaining equations must be retained:

    P_bar_z-partial_z[c rho K^2 C/D']
         =-c rho K(C-bar C),                             (17.5)
    eta P=c rho K^2 C/D',                               (17.6)
    w_bar_z=(eta w)_z,
    rho=(1-|eta|^2)|w|^2.                               (17.7)

Equations (17.3)--(17.7), with the actual leading orders and the real-field constraints, are a concrete nonlinear reduction. In particular (17.5), the transformed Helmholtz equation, cannot be omitted merely because (17.4) has been derived.

On each punctured wall, K=0 and D' is nonzero. Equation (17.4) yields

    Re C=0 on BOTH COMPLETE walls.                       (17.8)

Thus the two-phase system supplies a direct phase condition for C. It supplies no direct real or imaginary trace condition for w.

## Where a simple reflection attempt fails

Solving (17.4) for C_z introduces

    (D'/K)(C+bar C),

which has an inverse-distance singularity along each wall. Its numerator vanishes there, but an ordinary uniformly elliptic analytic system does not result without using that cancellation in an actual estimate. Moreover w is unconstrained by (17.8), so it cannot be reflected independently as a real-boundary holomorphic function.

At c=0, eta=0 and w can be any nonvanishing holomorphic coordinate derivative on the sector. Positive c couples this geometric freedom to C through (17.4)--(17.7). Replacing rho by a freely prescribed smooth density would remove precisely that compatibility and is not allowed.

## A metric constraint on each actual wall, for arbitrary m,n,alpha

Rotate the intrinsic coordinate so that a selected complete wall is t=0, with coordinate xi=s+it. Let eta_xi=Z_bar_xi/Z_xi, w_xi=Z_xi; rho is unchanged. At any point of this wall away from the vertex, let q(s)=U_t(s,0), which is nonzero after shrinking the original neighborhood. D is real on the wall and its derivative D'_xi is nonzero there.

The complete zero traces and eta_xi=grad eta_xi=0 imply

    U=q t+O(t^3),
    V=D(s)q t+O(t^3).

The absence of t^2 terms follows directly from (16.3) and the first derivative identities at the wall: the coefficients there are Euclidean and their first derivatives vanish. Since

    D(s+it)=D(s)+iD'_xi(s)t+O(t^2),

we have

    E=V-DU=-iD'_xi q t^2+O(t^3),
    P=-iq/2+O(t).

The exact equation eta_xi P=c rho E/D'_xi therefore yields the universal second normal jet

    eta_xi=2c rho(s,0)t^2+O(t^3).                        (17.9)

This statement is pointwise along the punctured wall; the constants may have the expected finite-order behavior as s tends to zero.

Now w_bar_xi=(eta_xi w)_xi, and w is nonzero. A local logarithm gives

    (log w)_bar_xi=(eta_xi)_xi+eta_xi(log w)_xi.

On the wall eta_xi and its first derivatives vanish. Differentiating once more gives

    (log w)_xi_bar_xi=(eta_xi)_xi_xi=-c rho.

The conjugate identity also holds. Since

    log rho=log w+log bar w+log(1-|eta_xi|^2),

and the last summand has vanishing second derivatives on the wall, the result is

    Delta log rho+8c rho=0
    on BOTH COMPLETE punctured walls.                   (17.10)

Thus the actual coordinate metric has an additional Liouville-type trace identity; it is not a freely chosen density. This does not assert that the left side vanishes in the sector, nor does it specify rho or its normal derivative on the walls.

## First unpaid line

The system now contains a clamped factor, two real-phase line conditions, metric integrability, and the exact second metric trace (17.10). An estimate that controls the remaining coordinate freedom, with the inverse-distance cancellation in (17.4) and the actual angular leading terms retained, is still missing. No analytic endpoint continuation or X2 exclusion is claimed.

## Dependencies and reproducibility

Dependencies: drafts 014 and 016, the actual finite-order R001 boundary jets, and differentiation of the original Helmholtz equation. All algebra is displayed above. Native search 015 supplied no applicable theorem and is not used as a proof dependency. The hypotheses of standard smooth-boundary nodal-structure results returned there do not supply the critical two-wall metric estimate.
