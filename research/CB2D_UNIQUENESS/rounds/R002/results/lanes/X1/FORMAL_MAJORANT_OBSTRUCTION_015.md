# Nonlinear formal recurrence has infinitely many free wall coefficients

Round R002, role X1, RH_MODE=RETHLAS_ONLY. Actual UTC tool reading at the start of this test: 2026-10-16T08:03:35Z. This is an exact obstruction to a proposed finite-data coefficient-majorant argument, not a counterexample to the physical target or to endpoint continuation for actual smooth fields.

## Question tested

Does the local nonlinear system consisting of two independent real Helmholtz phases, two complete transverse common zero curves, and finite distinct orders have a triangular formal recurrence with only finitely many resonant free coefficients, so that the high-order gap from draft 007 forces convergence of all jets?

The answer is NO for that local formal system. Both infinitely many phase coefficients and infinitely many wall coefficients remain free. The following recurrence exhibits the first obstruction explicitly at fixed positive k.

## A nonlinear formal family with an arbitrary even wall germ

Work in real formal power series. Let

    f(y)=sum_{r>=1} f_(2r) y^(2r)

be ANY even formal series, with no convergence assumption. The two complete formal walls are

    Gamma_1: y=0,
    Gamma_2: x=f(y).

They are transverse at the origin. Put t=x-f(y), and seek u(t,y) satisfying the physical Helmholtz equation. In these coordinates the operator is exactly

    (1+f'^2) u_tt -2 f' u_ty +u_yy -f'' u_t +k^2 u.

Write

    u(t,y)=sum_{j>=0} a_j(y)t^j/j!,
    a_0=0,  a_1=q(y).

Since 1+f'^2 has constant term 1, the following recurrence is well-defined in the formal power-series ring:

    a_(j+2)
       =[2 f' a_(j+1)' +f'' a_(j+1)
            -a_j'' -k^2 a_j]/(1+f'^2),     j>=0.          (15.1)

It is an exact coefficient identity, not a numerical approximation.

If q is odd, every a_j is odd: f' is odd, f'' is even, and the parity assertion follows term by term in (15.1). Hence u(t,-y)=-u(t,y). Because t=x-f(y) is even under y reflection, the physical formal solution is odd in y and vanishes on Gamma_1. It also vanishes on Gamma_2 because a_0=0.

Construct the two phases by choosing

    q_u(y)=2y,
    q_v(y)=-4y^3.

Their leading physical homogeneous terms are respectively

    u=2xy+terms of degree >=3 =Im z^2+...,
    v=4x^3y-4xy^3+terms of degree >=5 =Im z^4+....

For v, the leading t^3 term follows from a_3=-q_v''+higher-degree terms, giving the required harmonic degree-four combination. Terms involving f start at higher physical degree. Thus the formal phases are independent and have precisely m=2,n=4. They vanish on BOTH COMPLETE transverse formal walls, for every k>0.

Every coefficient f_(2r) is free. No later compatibility equation in (15.1) constrains it: the recurrence constructs all normal coefficients once f and q are chosen. This remains true at arbitrarily high orders.

## Divergent formal wall, with all formal equations satisfied

For example choose

    f(y)=sum_{r>=1}(2r)! y^(2r).

This series has zero radius of convergence. Nevertheless (15.1) produces a well-defined two-variable formal solution for each phase, and both exact formal zero-curve conditions hold. Thus the displayed formal PDE and common-zero conditions do not imply a convergent wall germ.

There is NO claim that this divergent formal pair is realized by an actual smooth Helmholtz pair on the true fluid union. In fact, if such a realization retained the complete straight wall y=0, odd reflection across that line would give a full analytic Helmholtz germ at 0, and its transverse zero branch would be analytic. The formal divergent wall therefore diagnoses exactly what formal equations miss: the actual one-sided analytic continuation and growth restrictions.

No Borel extension is used to claim realization.

## Independent free phase coefficients, even with fixed straight walls

Let

    A_l(s)=sum_{j>=0}(-c s)^j l!/[j!(l+j)!],
    P_l(z,w)=(z^l-w^l)A_l(zw)/(2i),  c=k^2/4.

Direct differentiation gives (4 partial_z partial_w+k^2)P_l=0. For every even l, P_l vanishes formally on w=z and w=-z, corresponding to both complete axes. Therefore

    U=P_2+sum_{r>=3} b_(2r) P_(2r),   V=P_4

satisfies the whole formal two-phase/two-wall system for arbitrary real coefficients b_(2r). Choosing b_(2r)=(2r)! gives divergent characteristic data: the coefficient of z^(2r)w^0 is b_(2r)/(2i), with no cancellation from other modes. Thus even when the geometry is fixed and analytic, the formal phase jets have infinitely many free coefficients.

## Why the flat linearized gap does not control these coefficients

The positive number in draft 007,

    h/[(m+1)(n+1)] -h/[(N+1)(N+h+1)],  N>m,

appears after two holomorphic reflection residuals have been shown IDENTICALLY ZERO by their flatness. For general nonflat formal perturbations, reflection only says that each residual is a formal series with the appropriate real symmetry. Its real Taylor coefficients are not zero and provide independent forcing at arbitrarily high orders. Applying the flat homogeneous gap as though those coefficients vanished would discard exactly the free data exhibited above.

A revised majorant argument would have to retain and bound these infinitely many free coefficient functions using ACTUAL analytic data and the original coupled realization. The algebraic recurrence alone cannot supply those bounds.

## Additional intrinsic equation: sign check

The root suggested differentiating (14.1). Starting from

    D_bar_z a=c(Du-v),  a_bar_z=-c u,
    u_bar_z=bar a,  v_bar_z=bar D bar a,

one obtains

    D_bar_zbar_z a+D_bar_z a_bar_z
       =c D_bar_z u+c(D-bar D)bar a
       =-D_bar_z a_bar_z+c(D-bar D)bar a.

Consequently the exact identity is

    D_bar_zbar_z a+2D_bar_z a_bar_z
       =c(D-bar D)bar a.                                (15.2)

The sign and factor two agree with the root's formula. Equation (15.2), together with (D_bar_z a)_z=cD_z u, is retained in the intrinsic system. It does not remove the formal freedoms above, because it follows algebraically from the same Helmholtz equations.

## First unpaid line and next distinct attack

The finite-resonance formal-majorant bridge is refuted by (15.1). The remaining potential bridge is an actual analytic estimate that controls the free jet functions from the two complete walls and the true-fluid solution, followed separately by uniqueness of a flat difference. The legal Green-form representation and the intrinsic metric system remain available for that estimate.

All calculations are symbolic identities stated in full. Native search 014 was diagnostic and yielded no imported theorem. This result is scoped to the intermediate formal-recursion claim; the lane's original verdict remains CHECKPOINT.

