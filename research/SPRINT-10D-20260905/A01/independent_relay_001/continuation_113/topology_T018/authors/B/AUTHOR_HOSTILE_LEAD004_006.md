# Author hostile check of lead rotated conormal004

AUTHOR-LEVEL CHECK ONLY. Requested after the preceding bounded closeout. This is not independent review, self-acceptance or a verifier submission. The entire LEAD_ROTATED_CONORMAL_DIFFERENCE_004.md was read; tested bytes have SHA256 b0994d45df45f93f3b534e3f74c035f58b36f7cdf35acdb992b7ca48b7447da1. Later edits do not inherit this check. Same U002 and actual positive-t anchor throughout.

## 1. Bilinear outgoing identity and sign

The V5 identity has the correct sign and outgoing branch. For real geometry Green's formula in the truncated exterior has the inner domain normal OPPOSITE to the material-outward normal. Cancellation of the complete outer-sphere term therefore gives

    a(Sf,Eh)=-<j_X T_X f,h>.

This verifies the minus sign in the reference-measure conormal definition. In the bilinear formulation the matrix A=d F^-1 F^-T is symmetric. The complete outgoing T_R is diagonal on REAL orthonormal spherical harmonics, so its bilinear pairing is symmetric even though its eigenvalues are complex. This is transpose symmetry, not Hermitian self-adjointness.

For fixed f,h the following calculation reconstructs V5 without replacing any outgoing solution by an incoming/conjugate one:

    <(Lambda-Lambda*)f,h>
       =-a(Sf,S*h)+a*(S*f,S*h)
       =-(a-a*)(Sf,S*h)-a*(Sf-S*f,S*h)
       =-(a-a*)(Sf,S*h).

The first replacement is legal because S*h-Eh has zero inner trace; the last term vanishes by symmetry and the zero-boundary equation for S*h. Conjugation of the second argument identifies bilinear and sesquilinear dual norms on the fixed real reference domain, but is not a physical conjugation of the outgoing field. I found no bilinear/outgoing sign error.

## 2. Matrix estimate and physical pullback qualification

With F=(I+H)F*, the exact ordered matrix is

    A=det(F*) det(I+H) F*^-1 (I+H)^-1 (I+H)^-T F*^-T.

For ||H||<=q<1, expand the inverse and use

    |det(I+H)-1|<=(1+q)^3-1,
    ||(I+H)^-1(I+H)^-T-I||<=(1-q)^-2-1.

Consequently V2's d_A=Dstar kappa^2[(1+q)^3/(1-q)^2-1] is a valid upper bound. The matrix order is correct. No positivity of complex coefficients was used in this comparison. The perturbed inverse is paid only after Mstar d_form<1, and Mstar is an old rotated-anchor inverse.

For real z, local Jacobian invertibility alone should not be cited as a general global-pullback theorem on a nonconvex annulus. Here the remaining ingredients ARE available from U002 and the chosen representation, but should be stated explicitly: the actual inner boundary is embedded, radial and ball-like; its whole closure is inside the unchanged enclosing sphere; the boundary parameterizations have the retained orientation; and Psi* is the old diffeomorphism. V2 keeps the real determinant's sign positive. The boundary degree of Psi is then one in the region between the actual inner wall and the outer sphere, and zero elsewhere. The ordinary degree/counting argument, with every local preimage positive, gives exactly one preimage inside and none outside. It proves the required real global pullback. Equivalently one can pay a global bi-Lipschitz collar extension directly. This sentence-level domain justification should accompany V4's identification with the physical field; q<1 should not be presented as sufficient for arbitrary unrelated boundary maps.

For nonreal z the intended object is correctly an analytic coefficient family on the FIXED real domain. It is not a complex solid with a newly asserted physical uniqueness theorem. The full DtN remains unchanged because the cutoff vanishes near the sphere. Real covariance plus analytic continuation of finite coefficient pairings identifies the required complex rotation. This does not use the invalid one-complex-target pointwise kernel estimate of forward002(F8).

## 3. Both critical derivative input orders check

Write a=(1-exp(-4tau))/2. The exact Laplace formula is

    exp(-2tau l) P_l(cosh(2tau))
       =(1/pi) integral_0^pi [1-a(1-cos theta)]^l dtheta.

On theta<=1/sqrt(l+1), a(1-cos theta)<=1/[4(l+1)], so Bernoulli gives the lower constant 3/(4pi). The Gaussian upper bound gives sqrt(pi)/(2sqrt(2a l)); replacing sqrt(l) by sqrt(l+1) costs at most sqrt(2), so the displayed C_tau and its separate l=0 value suffice. Thus V7 is consistent with the normalized full-spherical norms and V8 has the correct 1/4 to -3/4 signature.

For r=4, the extremal rotation-generator coefficient q_l=binom(2l,l)/4^l really is the highest exponential coefficient of P_l(cosh(2tau)). Its ratio proves q_l>=1/(2sqrt(l)), l>=1. Hence

    l^8 q_l >= (1/2)l^(15/2)
               >=2^-9(l+1)^(15/2), l>=1.

After multiplying by the H^(-1/2) weight (l+1)^-1, this is precisely the squared A_tau^(13/4) output weight. The constant mode uses the undifferentiated bound. Each Leibniz input derivative of order 4-j is controlled by A_tau^(17/4), not by bare H^(1/2). The constant sqrt(C_tau)[1+sqrt(512)S4] follows by separating degree zero from the positive-degree derivative norm. I found no missing differentiated input or omitted extremal/low mode in V9.

Cauchy derivatives require Ldiff to be uniform on the entire stated enlarged strip. The lead explicitly defines its old kappa,Dstar,Mstar,Lstar there, not only on the real axis. This is the indispensable hypothesis. If only the real-anchor inverse were known, V9 would not follow. The strict Hg reserve permits the declared disks; using a smaller radius consistently in S4 resolves a closed-disk boundary concern. Finite output projections before Fatou make the argument noncircular in the unknown analytic output.

## 4. V10 gauge check and an explicit multiplier clarification

At r=1 the exact formulas are

    Lambda=j_X T_X, j_X=M sqrt(J),
    B=alpha_g+M^-1/2 Lambda M^-1/2,
    alpha_g=1/2+M_s/(2M).

Expanding V10 in its displayed order gives exactly U Lambda U-U* Lambda* U*; none of its three terms is missing. Delta Lambda maps A_tau^p to A_tau^(p-1), for p=1/4 and17/4. Thus right multipliers must act at p and left multipliers at p-1, as the lead says. In particular the p=1/4 left multiplier uses polynomial exponent -3/4; its complete multiplier sum must use the absolute exponent. The Delta alpha_g term is a multiplier followed by the norm-one embedding A^p into A^(p-1).

For unambiguous numerical use, write the inverse-root prefactor as ||(M*)^-1/2||_infinity, or m_*^-1/2 with m_*=inf|M*|. The string 'sup|M*|^-1/2' must NOT be parsed as (sup|M*|)^-1/2. With q_M=sup|Delta M/M*|<1 the binomial-series estimate is

    ||Delta(M^-1/2)||_infinity
       <=m_*^-1/2[(1-q_M)^-1/2-1].

To expose the other gauge derivative explicitly, exact subtraction gives

    Delta alpha_g=Delta M_s/(2M)-M_s* Delta M/(2 M M*).

Thus on the SAME spare ellipse a sufficient supremum bound is

    ||Delta alpha_g|| <= ||Delta M_s||/[2m_*(1-q_M)]
                  +||M_s*|| q_M/[2m_*(1-q_M)].

Complete multiplier sums then convert these suprema to both actual polynomial orders; the spare ellipse and the nonzero branch must be retained. The pole-symmetric Laurent formula pays M_s with coefficients n(n-1), including negative n. These are physical area/gauge terms, not source parameter derivatives. No additional exp(-s) occurs at the outer s=0, but it is required if this formula is reused at inner levels.

## 5. Author finding and remaining boundary

I found no contradiction in V5, V2, V8/V9 or the ordered V10. The two explicit presentation qualifications above are the global real-pullback degree justification and the inverse-root supremum notation. This is not a nonauthor acceptance. Conditional on the stated OLD rotated-anchor data and small independent coefficient tests, the lead's route supplies the symbolic critical conormal difference sought in B003(K7). It does not assume a new U inverse.

The numerical/range limitation remains exactly the lead's: no favorable common bound for all of U002, no full signed source-coupled finite feedback, and no enlargement beyond the whole frozen old sufficient coverage have been established by that conormal term alone. The t/t0 row repair removes the elementary lower-row artifact in 004; it does not remove eta_A/t, eta_B/t or mixed geometry/t. No further calibration branch is opened.

First open arrow remains the paid complete physical joint defect beyond whole old coverage, with actual coefficient/source normalizers, modulus/frame transports and all finite feedback. This author ends the requested hostile check with no owned pending request or descendant and no service submission.
