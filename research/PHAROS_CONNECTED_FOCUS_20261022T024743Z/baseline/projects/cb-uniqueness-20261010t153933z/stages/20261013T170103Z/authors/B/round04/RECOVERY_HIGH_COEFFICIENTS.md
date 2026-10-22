# Recovery continuation: complete high-coefficient identities

Same Stage11 and same arbitrary-Q3 task. 2026-10-14. PHAROS.
AUTHOR_UNVERIFIED. No native submission authority. This supplements,
without replacing, the interrupted WHOLE_Q3_DEVELOPING.md.

Use all of that body's complete wall/bulk columns and both unique
Laurent-smooth inverse states. In its notation put

    a=f_(1,2), e=f_(2,2), b=f_(1,3), f=f_(2,3),
    c=f_(1,4), g=f_(2,4), d1=f_(1,5), d2=f_(2,5),
    u=delta/tau, Lambda=(a^2-e^2)/2, v=(f-b)/2,
    Q=d1-d2+B, I=A1^(-1)Q, J=A1^(-1)R,
    A_l=tau partial_t+2l delta,
    H4=a^4-6a^2 e^2+e^4,
    H6=a^6-15a^4 e^2+15a^2 e^4-e^6.

Here B,R,V are the complete geometric functions in Part II, including
curvature, potential, and all mixed terms. The symbols A_l in this
note are transport operators, never the parameter factors n+l.

Let e_j be the coefficient of n^j in the expansion at infinity of the
complete E3/h_n after both forced states have been inserted. The first
four coefficients are

    e8=e7=0,
    e6=A3(H6/720),
    e5=A3(7H6/360+I H4/24-ae(a^2-e^2)v/6).       (H1)

The finite coefficient calculation before imposing the equation for I
has the more informative exact form

    e5=A3(7H6/360+I H4/24-ae(a^2-e^2)v/6)
                           -(5a^4/24)(A1 I-Q).   (H2)

Thus the entire first inverse, and its complete forcing Q, are used;
I is not set to zero. The second inverse enters this calculation as

    Z2=n^4 H4/24+n^3(I Lambda+H4/4-aev)
                                      +n^2 K2+n K1+O(1),      (H3)

where K2,K1 are the actual lower coefficients of that inverse. Their
terms cancel in e6,e5. This does not remove them from lower coefficients.

For (H3), expand the full second source as n^4 g4+n^3 g3+O(n^2).
The same finite recurrence, with no period integration, gives

    g4=-A2(H4/24),
    g3=A2(-I Lambda-5H4/24+aev).

Multiplication by -(n+5)/(n+4) and the unique A2 inverse proves (H3).
No homogeneous constant is available on the Laurent-smooth class.

To reproduce (H1)--(H2), expand the finite wall factors (2.2)--(2.3)
and bulk operators (2.1) of WHOLE_Q3_DEVELOPING.md, retaining for a
degree-r section its coefficients n^r down through n^(r-3). Apply the
complete recursion (3.1)--(3.5), with the exact first state (2) and (H3).
The wall and projected bulk coefficients at n^8 are both zero. At n^7
they are respectively

    ae(a^2-3e^2)(3a^2-e^2)(u^2-tau^2)/720

and its negative. At n^6 their sum is

    tau*(u H6+H6'/6)/120.

At n^5 their sum is (H2), after grouping the complete fifth-wall
combination d1-d2+B. The exact expanded wall/bulk certificate is saved
as stage11b_round04_highcoeff_optimized_d3_certificate.txt; it includes
every curvature and mixed term before cancellation. Differentiating H6
and substituting A1 I=Q gives (H1). The certificate is an arithmetic
aid to this finite polynomial identity, not an accepted premise.

For W=t^(-P)exp(6M), R(A3 Z)=Res_t (WZ)'=0. Hence e6,e5 have zero
complete local residues. Together with the developing full Green
reflection, the candidate polynomial part of C(n) has degree at most
ONE in lambda=(n+4)^2. Only Res_t[(W/tau)e3] can still supply a growing
coefficient. Its cancellation remains UNPROVED in this checkpoint.

The computation retains arbitrary differential symbols, not sampled
origins or a new reference geometry. Both default-tier checks are
supplementary evidence only. No original-pair exclusion is claimed
from these highest-coefficient identities alone.
