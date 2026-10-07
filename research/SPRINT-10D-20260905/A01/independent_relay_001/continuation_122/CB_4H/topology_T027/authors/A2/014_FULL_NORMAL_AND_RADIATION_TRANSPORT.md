# A2 finite correlated normal transport and complete radiation feedback

This is the substantial finite calculation for the endpoint (F7), in the SAME object and same author continuation. It does not assert a paid matching gain. The exact correlations below identify both a geometric reduction and why that reduction does not automatically survive radiation/response feedback.

## Actual normal relation, including area and finite phase

Keep q0=(1/k,4/(3k)) and q_*=(7/(2k),2/(3k)), z0=tau=0. Put lambda=7/2 and use the same wall labels chi,phi. Then

    rho0=(4+cos chi)/k,      rho_*=(4+(7/2)cos chi)/k,
    N0^2=1+[4 sin chi sin(3phi)/(4+cos chi)]^2,
    N_*^2=1+[2 sin chi sin(3phi)/(4+(7/2)cos chi)]^2.

The exact compact flow has radial derivative lambda on the original wall: the entire radial trajectory lies in the cutoff-one region, and the cutoff is smooth/flat at its endpoint. The vertical flow is in its own cutoff-one region there. Hence the wall map is exactly X0(chi,phi)->X_*(chi,phi), with

    M|Gamma0=exp(i[(5/2)sin chi-(2/3)cos(3phi)]).

Let zeta0=partial_nu0 U_q0, let w be the COMPLETE gauged finite correction in (F8), and set E=partial_nu0 w on Gamma0. These are the actual fields and true base normal; E is determined by the full PDE, not an adjustable density. Since W=U_q0+w has zero trace on the entire old wall, its tangential derivatives vanish. Radial differentiation of W=M^-1 U_q* composed with Psi_* therefore gives the exact actual-new normal:

    zeta_*(X_*)=M [N_*/(lambda N0)] (zeta0+E)(X0).       (F11)

No division by zeta0 occurs, so all its zeros are retained. The full surface change is

    dS_* = lambda (rho_*/rho0)(N_*/N0) dS0.              (F12)

Both the material normal and area are therefore included.

## A finite correlated geometric reduction, with its unpaid feedback made explicit

The physical L2 normal norm obeys the EXACT identity

    ||zeta_*||_L2(Gamma_*)^2
      =integral_Gamma0 omega(chi,phi)|zeta0+E|^2 dS0,

    omega=[rho_*/(lambda rho0)](N_*/N0)^3.               (F13)

For this endpoint one can prove, using the correlated factors rather than separate worst-case area bounds,

    omega<=3/7.                                        (F14)

Here is the full elementary check. Write c=cos chi, t=sin chi sin(3phi). If c>=-2/3, then 2/(4+(7/2)c)<=4/(4+c), so N_*<=N0. Also rho_*/rho0=(4+(7/2)c)/(4+c) is increasing in c and has maximum 3/2. Thus omega<= (3/2)/(7/2)=3/7.

If c<-2/3, then rho_*/rho0<1/2. The exact maximum sin^2 chi/(4+(7/2)cos chi)^2 is 1/(16-49/4)=4/15: differentiate (1-c^2)/(4+(7/2)c)^2, whose maximum occurs at c=-7/8. Consequently N_*^2<=1+16/15=31/15, while N0>=1. Thus

    omega < (1/7)(31/15)^(3/2) < 3/7,

the last inequality being exactly 31^3=29791 < 9*15^3=30375. This proves (F14) with no floating calculation or mode truncation.

It follows that the ACTUAL full normal response satisfies the conditional bound

    ||zeta_*||_L2(Gamma_*)
       <=sqrt(3/7)[||zeta0||_L2(Gamma0)+||E||_L2(Gamma0)]. (F15)

For example, a PAID estimate ||E||<=||zeta0||/2 would give an actual squared-normal reduction by the exact factor 27/28. That estimate has NOT been proved. Setting E=0 would mean dropping the true finite outgoing feedback and is not permitted. The geometric factor alone is not an actual response contraction or a matched pair.

## Complete radiation identity shows why normal reduction is insufficient

For an actual sound-soft field, with material-outward normal, the scattered far field is

    f(hat x)=-(1/(4pi)) integral_Gamma exp(-ik hat x.y) zeta(y)dS_y.

This follows directly by extending the zero total field into the material and applying the outgoing fundamental solution to its surface normal jump; equivalently use exterior Green representation and the fact that p is entire. No arbitrary physical single-layer density is chosen: zeta is the actual total-field derivative. The sign is consistent with s=-S_Gamma zeta.

Substitution of (F11)-(F12) gives the FULL finite response, for EVERY observation direction,

    f_*(hat x)=-(1/(4pi)) integral_Gamma0 exp(-ik hat x.x)
       G(x) exp(ik(d-hat x).(Psi_*(x)-x)) [zeta0(x)+E(x)] dS0,

    G=(rho_*/rho0)(N_*/N0)^2.                           (F16)

Consequently

    f_*-f0=-(1/(4pi)) integral_Gamma0 exp(-ik hat x.x)
       { [G exp(ik(d-hat x).(Psi_*-x))-1]zeta0
          +G exp(ik(d-hat x).(Psi_*-x))E } dS0.          (F17)

This retains the exact physical displacement phase, complete area, all true normals, actual original p and all angular tails. The geometry phase is fixed by the REAL map; it is not a free complex loading.

The same two-case calculation only gives G<=3/2, and equality occurs at the outer meridian equator c=1, where N_*=N0=1. Thus the finite reduction of the L2 NORMAL transport does NOT give a pointwise reduction of the radiation density. At hat x=d the geometric phase in (F17) is exactly one, but the weighted source term (G-1)zeta0 and the ACTUAL feedback GE remain. At other directions the full displacement phase is present. Neither their sign nor their cancellation follows from (F14). One cannot replace this all-direction identity by the normal norm alone.

## Concrete failure and first unpaid arrow

This calculation produces a correlated finite geometric factor for the ACTUAL normal identity, and exposes the exact radiation/feedback terms that defeat an automatic gain claim. The endpoint is a legal finite radius/corrugation compensation on the original family, not an easy contact variant or a free spectral block.

The first unpaid arrow is a full estimate of the actual E=partial_nu0[B_*^-1(B0-B_*)s0] in (F17), together with its coherent interaction with the displayed geometric source term, that yields a protected complete-response gain or nonzero separation. The bound ||E||<=||zeta0||/2 is a concrete sufficient target for normal reduction only; it neither follows from the gauge cancellation nor suffices by itself for far-field matching. No such full estimate, actual root or near-root has been obtained.

All equations are exact analytic calculations. No floating scattering, parameter scan, optimization, interval sweep, hidden inverse, source-through-solid evaluation, or missing tail was used. This is an author finite-response checkpoint, not C122 completion.
