# B003 — Complete paired high symbol without eliminating the outer wall

This file separates an exact actual operator identity from a conditional principal representation. No ellipticity or complete inverse at ell=1 is asserted.

## Exact operator and four source columns

At the fixed actual anchor write a=a0+ell aP, b=b0+ell bP, f=partial_mu fP. On real wall inputs the upper derivative is

    A_ell hA+B_ell hB+C_*eta,
    A_ell=-E M_a+ell M_f D_A,
    B_ell=M_b-ell M_f D_B.                            (B3.1)

These are ordered actual operators. In the uncentered fixed geometry, with Msrc g=Tr_B(g+P_A[-g|A]), the four actual real columns for the fixed denominator are

    C_cj=Msrc r_j, j=1,2,
    C_u=(1-t0) Msrc h/zeta*,
    C_chi=-i t0 fP.                                  (B3.2)

Indeed the net phase derivative is -it exp(-i chi)Msrc p/zeta* after differentiating the diagnostic phase and the source together. The u derivative differentiates only the source, since zeta* is fixed. The real identifications eta_u=beta du and eta_chi=(t/t0)dchi give (B3.2). There is no extra -Fbar/zeta* u term; that belongs to a different nonlinear residual with variable denominator. The four columns have their entire actual tails. Lower rows are dc/t0 only after the original output identification R_t; original recovery still pays R_t and D_t separately.

Both physical low rows, the omitted-real-constant obligation under P0, meridian means/modulus, gauge and correct once-only barycenter/source motion remain in the completed system. A finite-dimensional or finite-rank center coordinate conversion cannot be discarded from its core; it does not change the infinite high principal below. This calculation does not assert the complete uneliminated range equivalence or an inverse inherited solely from projection algebra.

## Explicit conditions for a principal representation

Let p=1/4, H=Hc, sigma=H-log(1/Q), and W_tau f=(exp(tau n)(n+1)^p f_n)_n. Assume the actual complete transfer has the two reflected factorizations

    K^+-=Q^-N M_1^(1/2) E^+- Q^(-1/2) M_Q^(-1/2)
         =sqrt(Q) I+R^+-,
    R^+-:A_sigma^p -> A_sigma^(p+1),                  (B3.3)

with the actual nonzero geometry branches and multipliers at the needed orders. This is a stronger input than mere bounded outgoing uniqueness. The C109 proof supplies it under its full far-fluid foliation and ordinary forward hypotheses, not from two walls alone. C113's optional principal formula (70) is outside packet002's declared conclusion. We explicitly DO NOT treat that formula's presence as payment of (B3.3) at the actual anchor and paid widths.

Under (B3.3), all following leading symbols can be derived by complete coefficient products; discarded pieces have one-order output gain only. Define, on |z|=1,

    mu_tau(z)=(exp(tau)z+exp(-tau)z^-1)/2,
    d_tau(z)=(exp(-tau)z^-1-exp(tau)z)/2,
    R_Hsigma(z)=sqrt((1-exp(-2H)z^-2)/(1-exp(-2sigma)z^-2)),
    e(z)=Q M_1(mu_H)^(-1/2) M_Q(mu_sigma)^(1/2),
    dB(z)=d_H(z)/sqrt(J_1)(mu_H),
    dA(z)=2d_H(z)R_Hsigma(z)/(Q sqrt(J_Q)(mu_sigma)).

The square root R_Hsigma is its convergent power-series branch. In particular the inner csch term, exact Q^n gain, and differing Legendre/Chebyshev widths are all retained.

For a field coefficient c, c_R,c_I denote its coefficient-reflected real and imaginary components. Evaluate a_R,a_I at mu_sigma; b_R,b_I and f_R,f_I at mu_H. Here b_R means Re b for this file's two real rows, NOT the older oblique row Rb. Then the two-wall principal matrix is

    S_ell(z) = [ -e a_R+ell f_R dA,  b_R-ell f_R dB ;
                 -e a_I+ell f_I dA,  b_I-ell f_I dB ]. (B3.4)

Reordering the two real output rows to match P0 changes only the determinant sign. Deleting one real constant changes the finite completion, not this high symbol. No b reciprocal or transport inverse occurs in (B3.4).

## Derivation and ordered products

Solving the definition of K gives E=M_1^-1/2 Q^N K Q^(1/2)M_Q^(1/2). Conjugate the complete product E M_a from A_sigma^p to A_H^p, in that order. Since W_H Q^N=W_sigma, (B3.3) gives principal e times the corresponding a quadrature. Reflection uses incoming E^- with the same leading e, rather than replacing the outgoing field by a freely chosen second phase.

For meridian transport, the normalized Legendre-to-Chebyshev matrix has high coefficient symbol L(1-exp(-2tau)z^-2)^(-1/2). This follows from

    P_n((w+w^-1)/2)=sum_(j=0)^n c_j c_(n-j) w^(n-2j),
    c_j=binom(2j,j)/4^j.

For fixed offset 2j, sqrt(n)c_(n-j) has a positive limiting constant and O((j+1)/n) remainder; the ratio c_(n+1)/c_n=(2n+1)/(2n+2) proves this by summing logarithmic increments. Splitting n>=4j and n<4j and summing against exp(-2tau j) bounds the whole matrix error with one output power of n. The inverse conversion has reciprocal principal and the same gain by the exact inverse identity and the two order bounds. Its constant L cancels between the widths. C_D contributes 1 at high degree and S_D after width identification contributes 2, with exponentially decreasing remainder. The identity sin(theta)sin(n theta)=(cos((n-1)theta)-cos((n+1)theta))/2 gives d_H. This establishes dB,dA including R_Hsigma.

Multipliers have high Toeplitz symbols given by evaluation at mu_tau. Their coefficients have the existing paid spare width; finite products preserve the stated output-gain remainders with the full Toeplitz boundary defects. This derivation neither asserts a new spare width nor deletes any input column of those remainders.

## Signed paired determinant

For two quadrature vectors write [x,y]=x_R y_I-x_I y_R, with the evaluations just specified. Direct expansion gives

    Delta_ell=-e[a,b]+ell e dB[a,f]+ell dA[f,b].       (B3.5)

The apparent ell^2 dA dB[f,f] transport-transport term cancels exactly. This is the useful paired cancellation: the residual gradient in BOTH columns belongs to the same actual field. Treating independent gradients would lose it.

Since a=a0+ell aP and b=b0+ell bP, the remaining polynomial is

    Delta_0=-e[a0,b0],
    Delta_1=-e([aP,b0]+[a0,bP])+e dB[a0,f]+dA[f,b0],
    Delta_2=-e[aP,bP]+e dB[aP,f]+dA[f,bP],
    Delta_ell=Delta_0+ell Delta_1+ell^2 Delta_2.       (B3.6)

There is no demonstrated source identity making Delta_2 zero or fixing its sign. This is NOT the previously withdrawn VP nonvanishing claim; that claim remains WITHDRAWN/UNKNOWN. Neither zero nor nonzero of its particular operator is used here.

## Test at ell=1 and exact unsupported inference

The actual required high test is a lower singular-value separation for S_1 on the weighted coefficient contour, together with its index and the full finite completion. Even assuming (B3.3), this lane has no positive bound for inf_(|z|=1)|Delta_0+Delta_1+Delta_2|. The entries are complex values of reflected components on DIFFERENT ellipses. A sign on the real physical meridian, or the scalar constant flux integral, cannot be substituted for this contour test.

Nor does a separated symbol certify the finite head. Every finite coordinate eta_c1,eta_c2,eta_u,eta_chi, both actual low rows, the weighted constant compatibility and gauge/center completion remain. The whole one-order remainder need not be selfadjoint, and an output-tail estimate leaves Pi_N Erem Q_N present. The symbol's winding/index and possible finite kernel/cokernel require actual checks. A determinant formula alone is not a paid lower bound or a claimed state increment.

This is the precise mechanism boundary: the ordered principal has a concrete actual paired cancellation, but no actual-anchor contour separation or full finite-head lower bound at ell=1 follows from the read old hypotheses.

## Nearest prior and scope

C113 packet002 (85)–(88) retained paired normals and transport AFTER reciprocal elimination; optional A007(69)–(70) supplied the conditional scalar principal. B3.4–B3.6 keep the two walls uneliminated and expose the transport-transport determinant cancellation before any reciprocal. The Fourier conversion and ordinary block algebra are reused methods. This is a conditional diagnostic extension, not a novelty or complete carrying theorem claim.
