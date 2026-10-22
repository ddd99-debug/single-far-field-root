# Exact physical phase-tube test on the shared affine geometry

Author research; same raw fixed-denominator residual and same actual Xpred(s).
All identities below are finite, with no angular truncation and no t output
rescaling. They test a correction tube around the predictor, and do not replace
the assigned predictor by a guessed solution.

## Hypotheses and fixed old maps

Assume exactly the OLD real reduction, full T inverse, C1 section and invertible
G of C114 packet002/DEFINITIONS, at the actual C111 Xstar. K=pi_c T^-1 F.
All traces used below belong to its declared trace domain, at a common paid
positive width. This assumption is not extended to a new geometry inverse.
At any particular s, assume Xpred(s) is a lawful current geometry/source, so its
own exterior solution exists in these trace spaces. Define

    t=t0+s, beta=(1-t)/(1-t0),
    f_s=exp(-i chi_pred) M_xi_pred[p]/zeta_star,
    H_s=M_xi_pred[h]/zeta_star,
    V_s=G^-1 K(i f_s)=(V_u(s),V_chi(s)),
    W_s=G^-1 K(f_s).

K is REAL-linear. Complex scalars stay inside its argument. In particular V_s
cannot be replaced by i W_s. No current nonzero normal is divided by here.

The exact old geometric/source identities in draft001 and Jstar v+R_t=0 give

    G^-1 K(i f_0)=e_chi,
    G^-1 K(f_0)=t0(1-t0)lambda',
    G^-1 K(H_0)=-t0 e_u/(1-t0).                    (P1)

For the second identity, R_t=f_0/(1-t0) at the zero anchor and
K Jstar v=-t0 G lambda'. These identities use the complete actual fields.

## Finite phase stress, with no derivative remainder

Change ONLY the actual real phase from chi_pred to chi_pred +/- theta, keeping
the predictor's current two walls, u, t, c=0 and true inner barycenter fixed.
Call the complete residuals r_+,r_-, with r_0=Rpred. Then source linearity gives

    r_+ - r_- = -2 i t sin(theta) f_s,
    r_+ + r_- - 2 r_0 = 2t(cos(theta)-1)f_s.         (P2)

The auxiliary incident and its outgoing solution are re-solved exactly. These
identities already include every high/low/constant trace. Phase normalization
causes the t factor; it is not a smallness statement for the physical incident.
Centering afterward commutes with this calculation: the geometry and therefore
its true center are identical for the two phase choices.

An OLD reduced cancelling solve has source extraction
L0(r)=G^-1 K(r)/t0. Therefore

    L0(r_+)-L0(r_-)=-2(t/t0)sin(theta)V_s.           (P3)

In any Euclidean source norm, at least one of the two extractions has norm at
least (t/t0)|sin(theta)| |V_s|. If |V_s-e_chi|<=epsilon<1, this is at least
(t/t0)|sin(theta)|(1-epsilon). This is an exact actual-field lower test for an
UNSCALED old-anchor algorithm, not a lower bound for every possible correction.

## Lawful input scaling, and the actual surviving cross return

The C113/C114 physical restoration on source inputs is

    D_lambda,t^-1=diag(beta^-1,t0/t).

This is defined for 0<t<1. Define the restored old-anchor extraction
Lt(r)=D_lambda,t^-1 L0(r). This operation is on correction inputs only; the
residual remains raw. Applying it to (P2) yields EXACTLY

    Lt(r_+)-Lt(r_-)
      =-2 sin(theta) (t V_u(s)/(beta t0), V_chi(s)). (P4)

Hence the direct phase factor has disappeared, as it must. A uniform component
u budget d_u for this particular old-anchor correction on BOTH phase sides
necessarily requires

    (t/(beta t0)) |sin(theta)| |V_u(s)| <= d_u.      (P5)

The mean of the two u corrections may make the actual test stricter; (P5) is
only necessary. Their exact values are

    [Lt(r_+/-)]_u = [Lt(r_0)]_u
          +t/(beta t0)[(cos(theta)-1)W_u(s)
                                      -/+ sin(theta)V_u(s)]. (P6)

This is neither a theorem that an actual new inverse is bad nor a proof of a
physical obstruction. A different current solver may correct these directions
cheaply. It is a necessary, source-specific stress test of the OLD restored
preconditioner proposed for this SAME predictor neighborhood.

The fixed-geometry phase rotation part is completely known. Put

    theta_p=s chi',
    dF_geo(s)=exp(-i chi_star)[M_xi_pred(s)-M_xi_star]p/zeta_star.

Then f_s=exp(-i theta_p)[f_0+dF_geo(s)]. By real-linearity and (P1),

    V_u(s)=t0(1-t0)u' sin(theta_p)
       +e_u^T G^-1 K(i exp(-i theta_p)dF_geo(s)).     (P7)

The first term has its genuine t0 factor and causes no artificial 1/t0 loss.
The second is a SAME-FIELD geometrical return. It contains the changed inner
scatterer, the current outer evaluation and complete transport; it is not an
independently chosen load. No old C1/C2 identity bounds it favorably at finite s.

At s=0 its derivative, with actual normal speeds v_A,v_B and common-meridian
transport w=D_B v_B-D_A v_A, is

    dF_geo'(0)=-E(aP v_A)+bP v_B-(f_0)_mu w,
    V_u'(0)=t0(1-t0)chi' u'
                         +e_u^T G^-1 K(i dF_geo'(0)). (P8)

This retains both walls and all modes. K(i dF_geo') is a different REAL-linear
pairing from K Q2 or K dF_geo'. No commutation with i is permitted. Formula P8
is a calibration, not a finite-s bound.

## Two elementary inverse-perturbation tests on these same source columns

For the RAW current derivative, R_chi=-i t f_s. The lambda row of an old
projected inverse is -G^-1 K/t0. Relative to its anchor phase column, the
preconditioned change is (t/t0)V_s-e_chi. Thus an unscaled old-anchor Neumann
test with defect q<1 requires

    |(t/t0)V_s-e_chi| <= q.                         (P9)

If |V_s-e_chi|<=epsilon, the left side is at least
t(1-epsilon)/t0-1. For t>tau_old=4t0 and epsilon<=1/2 it exceeds1. This rejects
only this particular unscaled sufficient test under its stated epsilon bound.
The current region itself has not been shown to satisfy that bound.

After the lawful D_t input identification, the normalized source-column
defects become

    E_u=-(1-t0)/t0 G^-1 K(H_s-H_0),
    E_chi=V_s-e_chi.                                (P10)

They are necessary subtests of the WHOLE old-anchor Neumann defect. Geometry,
transport, low/core/gauge rows and full tail return remain additional columns.
They cannot be inferred from a 2x2 seed test. Equation P10 removes the trivial
t scaling while exposing the actual source-geometry return that needs payment.

## No new-region or whole-correction conclusion

The actual finite quantities dF_geo(s), H_s-H_0 and Rpred(s), in the critical
trace width with the full K, are not bounded here at s>3t0. P5/P7/P10 identify
specific inequalities, not fulfilled hypotheses. The exact finite phase test
is useful even when an entire U002 cylinder inverse is unnecessary: it applies
to whatever local correction tube is actually chosen around Xpred(s).

Raw residuals in P2 are actual inner-soft responses and obey the physical shell
flux. This does not make them two-Gamma-column residuals. A complete correction
must retain c/t=0, both Laurent means/modulus, real wall motions, pole/area/normal
branches, the actual weighted constant reserve and once-only center recovery.
