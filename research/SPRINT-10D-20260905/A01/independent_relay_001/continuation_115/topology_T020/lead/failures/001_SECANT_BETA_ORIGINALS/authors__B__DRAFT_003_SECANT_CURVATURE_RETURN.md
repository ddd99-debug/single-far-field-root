# B draft 003: the finite source secant changes the complete quadratic return

This preserves drafts001–002. It is an independent actual-graph test of the source secant, not an assumption that the secant produces a useful physical step. All signs and the normalization are the shared raw ones.

Use draft002's z parameter (NOT the barycenter), U=u'(t0), C=chi'(t0), and let A2=lambda''(t0) for the actual old graph. All are actual, unevaluated old-graph derivatives; none is assigned a numerical value or asserted nonzero. Set c0=1-t0 in this file only (it is NOT the historical projection constant).

The source secant has exact derivatives

    q'(0)=1/c0, q''(0)=t0 C^2,
    t'(0)=1, T2:=t''(0)=t0 c0 C^2-2/c0,
    u_z''(0)=0,
    chi_z''(0)=-2 C/(t0 c0).                         (B3.1)

For example q^2=(t0+z/c0)^2+t0^2 C^2 z^2 and phi=atan[t0 C z/(t0+z/c0)] prove every derivative directly. This uses no numerical anchor, truncation or model.

For the actual affine-geometry secant predictor xi=xi*+z v_xi, define

    Qsec=Z''(0)/2+L'(0),

with Z,L the complete current-geometry fields of draft002. Because Z(0)=0 and Z'(0)+L(0)=0, beta's derivatives do not enter the quadratic coefficient of the RAW residual. Compare with the true graph X(t(z)). Its geometric acceleration is xi''+T2 v_xi and its source acceleration is A2+T2 lambda'. The secant predictor instead has geometric acceleration zero and source acceleration (0,-2 C/(t0 c0)). Both paths have the SAME full first jet. Their full chain-rule difference and K D_xi R=0, K D_lambda R=-t0 G give

    K Qsec=(t0/2)G[A2+T2 lambda'+2 C/(t0 c0)e_chi]. (B3.2)

This identity involves the WHOLE actual second residual coefficient. Expanding T2 yields the especially useful exact comparison with the original affine-t predictor Q2:

    K Qsec=K Q2+G[-t0 U/c0 e_u+C e_chi
                       +(t0^2 c0 C^2/2)lambda'],
    K Q2=(t0/2)G A2.                                (B3.3)

Thus the scalar phase component of the old inverse's cancelling source input is

    e_chi^T G^-1 K Qsec/t0
       =chi''(t0)/2+C/t0+(t0 c0/2)C^3.              (B3.4)

The u component is u''(t0)/2-U/c0+(t0 c0 C^2/2)U. All high/low returns are already inside K and the actual G. B3.4 is not a separately bounded K0 contribution.

The source secant's exact K R_frozen=0 therefore DOES NOT inherit the original affine predictor's paired O(t0) calibration on changed geometry. The new phase curvature contributes C/t0 to the complete normalized quadratic return. This is a precise sourced failure of the proposed automatic cancellation, not a proof that its actual value is large: C, chi'' and their signed relation have not been evaluated. If C=0 the displayed extra term vanishes. Cancellation with chi'' or the cubic source term is not ruled out.

One lawful conditional lower test is

    |e_chi^T G^-1 K Qsec/t0|
       >= |C|/t0-|chi''|/2-(t0 c0/2)|C|^3.

No positive right side is claimed for the actual anchor. Likewise no uniform-in-t0 divergence is claimed for a SINGLE fixed anchor. A useful finite step still needs the complete integral in draft002(S4), its full high-order physical remainder and geometry margins. The local comparison identifies a nonautomatic finite-return obligation earlier than any generic inverse test.
