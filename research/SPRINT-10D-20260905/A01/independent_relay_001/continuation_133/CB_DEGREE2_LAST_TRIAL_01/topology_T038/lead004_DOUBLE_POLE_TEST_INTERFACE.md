# M004: low-polynomial tests for the source functional

AUTHOR_RESEARCH auxiliary interface for the quadratic audit; constants below require integration with the full actual response before any decision.

Let ell_a(g)=sum_j (-1)^j t_j g_j, where g_j are Legendre coefficients. This is precisely the sphere's full Wronskian-source pairing after its common exp(-ia)/a factor, not freely chosen loading. Let g have degree<=2J and coefficient l1 norm Zg; let p have degree<=4. All reverse indices j+l then have lambda<=36 at the fixed a.

For c_l=l(l+1)/2<=10, exact Gaunt moments are

    E Delta=c_l/a,
    E Delta²=2c_l lambda/a+c_l²/a²,
    E Delta³=[2c_j*c_l*(3c_l-1)+c_l³]/a³.

They follow from the endpoint angular-operator calculation in M001, now with symbolic c_l. For l<=4, j<=2J, a>=100000, |Delta|²<=2000/a and E Delta²<=721/a, so E Delta4<=1442000/a². Expanding the exponential through the signed cubic moment gives the first-order expansion with error<70000/a².

The common reciprocal expansion P3 at Lambda36 has A(lambda)=lambda/2+i lambda²/6, |A|<=234, |A'|<=25/2, |A''|=1/3. The first two derivatives of exp(-i x)A(x) have magnitudes<=247 and260. Using E Delta and E Delta² bounds the correction's averaged variation by<100000/a. Consequently

    E_l t_s = exp(-i lambda)[1-(A(lambda)+c_l(i+lambda))/a]
                         + error,
    |error| <= (K36+200000)/a²,

where K36=C36+2(234+C36)^2 is the exact old P3 reciprocal constant at Lambda36; verify its threshold against the frozen a before use.

If p(-1)=p'(-1)=0, then sum_l p_l(-1)^l=0 and sum_l p_l(-1)^l c_l=-p'(-1)=0. After Gaunt symmetry, both displayed leading terms cancel and hence

    |ell_a(g p)| <= Zg ||p||coeff (K36+200000)/a².       (M4.1)

This is an exact finite-test estimate of the complete source, not a source truncation. It remains to check constants and each polynomial actually used in B's nonlinear expression.

For the leading angular multiplier C=-Delta_S/2 and real f, the exact product identity is

    f C(f p) = (1/2) C(f²p)+(1/2)f² C p+(1/2)p|grad_S f|².

In axial coordinates |grad_S f|²=(1-mu²)(f')². The leading output test is p0=P2+3P1+2=(3/2)(mu+1)². Therefore the last term has a degree4 fixed factor p0(1-mu²) with a double (in fact triple) backward-pole zero. Its large derivative coefficient norm can be paired with (M4.1), rather than taking an uncorrelated full norm first. The other terms need their own source-multiplier treatment; this identity alone does not finish the quadratic estimate.

An independently useful exact finite-product bound on the actual outgoing S multiplier is

    S_j=scriptH_j'/scriptH_j=-i c_j/a²+R_j,
    |R_j| <=17532 exp(36)/a², lambda<=36.

To prove it, the same product deviation bound used for E36 gives |scriptH-e^(i lambda)|<=234e36/a and |scriptH'+i lambda e^(i lambda)/a|<=9108e36/a². Add i lambda(scriptH-e^(i lambda))/a and divide by |scriptH|>=1. Derivatives are taken in the exact finite polynomial at fixed j; no derivative of an unexplained asymptotic error is used. This source term's remainder can be estimated directly; its leading angular C term cannot be assigned zero.

Scope: preparation toward B's complete quadratic bound only. No new family, state or Pi2 conclusion. Potential constant/threshold issues remain for full audit.
