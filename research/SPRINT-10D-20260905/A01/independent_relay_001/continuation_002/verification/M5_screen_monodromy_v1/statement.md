# Entire-wave increments from an outgoing Helmholtz branch

Fix k>0. Let H be a nonzero entire complex Helmholtz solution on R^3, so (Delta+k^2)H=0. Choose a unit vector nu, a>0, the closed oriented disk Sigma={y: y·nu=0, |y|<=a}, and its edge circle C={y: y·nu=0, |y|=a}. Set
    Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|),
    v_H(x)=integral_Sigma [H(y) partial_(nu_y)Phi_k(x,y)
                           -Phi_k(x,y) partial_nu H(y)] dS_y,
for x in R^3\Sigma.

Then v_H is a single-valued analytic Helmholtz solution on R^3\Sigma and is outgoing outside a ball containing Sigma. Its far field is
    F_H(theta)=(1/(4pi)) integral_Sigma
       [-ik(theta·nu)H(y)-partial_nu H(y)]exp(-ik theta·y)dS_y.
Its germs admit analytic continuation across every interior point of Sigma, with the continuation from the plus side to the minus side equal to v_H+H on the minus side.

For a unit vector e perpendicular to nu and 0<epsilon<a, take the closed meridian
    gamma(t)=(a+epsilon cos t)e+epsilon sin t nu, 0<=t<=2pi.
It avoids C, begins outside the disk, and crosses the disk once, from plus to minus. Analytic continuation of the initial germ of v_H along gamma returns the germ v_H+H at the same base point. Repetition or reversal gives the germs v_H+mH for every integer m. They are distinct since H is nonzero.

In particular take the unchanged original plane wave H=p_d=exp(ikx·d), for the original fixed k>0 and d in S^2. Only the m=0 returned branch is outgoing at infinity. Thus the coefficient of an entire incident plane wave is not invariant under analytic continuation around a compact singular edge: an outgoing branch can acquire exactly p_d. Likewise the initial total field p_d+v_(p_d) returns as (m+1)p_d+v_(p_d).

This is an exact auxiliary statement about analytic continuation of a compact-screen potential. Sigma is not an admissible bounded open smooth obstacle, no complete sound-soft obstacle boundary is imposed, and the nonzero-m branches do not preserve the original coefficient-one incident-plus-outgoing condition. No original physical equal-data pair or global uniqueness theorem is claimed.

