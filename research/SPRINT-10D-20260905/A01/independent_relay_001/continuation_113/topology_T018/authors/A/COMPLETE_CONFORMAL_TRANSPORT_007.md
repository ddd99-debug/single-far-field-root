# Full frozen physical joint operator with exact conformal transport

AUTHOR_RESEARCH. Same U002, actual source, original t and all finite
coordinates. This is the main follow-through after the lead's request.
It positively tests the lawful frozen-row correction, retaining the
linear conformal transport and its effect on the principal operator.

## 1. Exact transport, inner propagation and BOTH means

Use current real common-meridian coordinates and phase-normalized
physical F,a,b. Let ell_B=sqrt(J_1), ell_A=sqrt(J_Q),
gB=H_B/ell_B, gA=H_A/(Q ell_A). Write their even Fourier series
as gA=sum A_n exp(in theta), gB=sum B_n exp(in theta), with
opposite coefficients equal. The complete Laurent formula gives

    Qdot=Q(A0-B0), f0=B0,
    Im f=sum_(n>=1) [2(1+Q^(2n))B_n-4Q^n A_n]
                                    sin(n theta)/(1-Q^(2n)). (57)

Both means survive in Qdot,f0; only the angular Hilbert transform
kills their direct tangential contribution. The actual coefficients
gA,gB and multipliers mix physical modes, so this is not permission
to discard a physical constant or a low row.

Let Hper cos(n theta)=sin(n theta), Hper 1=0. On n>=1 define
C_D(n)=(1+Q^(2n))/(1-Q^(2n)), S_D(n)=2Q^n/(1-Q^(2n)),
and set both multipliers zero on n=0. Then exactly

    Im f=Hper C_D gB-Hper S_D gA.

Put D_B=sin(theta) Hper C_D M_(1/ell_B),
D_A=sin(theta) Hper S_D M_(1/(Q ell_A)). These map real EVEN
functions to real even functions. With F_mu=partial_mu F,

    (Im f)partial_theta F=-F_mu [D_B H_B-D_A H_A]. (58)

This formula includes the exact inner Q^n propagation and both
outer Hilbert-transform directions. Both sine factors make (58)
regular at the two poles. There is no derivative of the new
unknown H_A,H_B in (58); the derivative is on the actual STATE
residual. Thus it is order zero when its actual multiplier is paid.

## 2. Explicit same-width bounds in the ACTUAL Legendre norms

We supply the norm conversion rather than assume circular and
spherical Hilbert norms coincide. Let p>=0 (use p=1/4 or p+1),
and tau>0. Write even functions in Chebyshev coordinates
sum a_n T_n(mu), with norm sum exp(2tau n)(n+1)^(2p)|a_n|^2.
Let B map normalized spherical Legendre coefficients to a_n and
C map back. The generating identity gives, with
c_j=binom(2j,j)/4^j,

 P_n((z+z^-1)/2)=sum_(j=0)^n c_j c_(n-j) z^(n-2j).

The inequality c_j<=1/sqrt(j+1) follows by induction from
c_(j+1)/c_j=(2j+1)/(2j+2). Hence every Legendre-to-Chebyshev
coefficient is bounded by 2/sqrt(pi), uniformly in its two indices;
it vanishes above degree n. Conversely every coefficient of T_n
in normalized Y_l0 has modulus <=sqrt(4pi), by its real sup bound
one, spherical orthogonality and Cauchy--Schwarz; it too vanishes
above degree n. Conjugating the exponential/polynomial weights
therefore gives, by both Schur sums,

    ||B||_(tau,p)<=B_tau=(2/sqrt(pi))/(1-exp(-tau)),
    ||C||_(tau,p)<=C_tau=sqrt(4pi)/(1-exp(-tau)).    (59)

The polynomial weight ratio is <=1 because output degree<=input
degree and p>=0. B and C are inverses first on polynomials, then
on the complete weighted spaces by density and their bounds.
These are same-width estimates, with no unrecorded angular loss.

Multiplication of sine coefficients by sin(theta) has norm at most

    Z_(tau,p)=[2^p exp(tau)+exp(-tau)]/2,            (60)

since sin(theta)sin(n theta)=(cos((n-1)theta)-cos((n+1)theta))/2.
The Hilbert transform itself is coefficient-isometric apart from
its zero constant. Since H=sigma+D, the EXACT Fourier multiplier
S_D maps width sigma to width H with bound 2/(1-Q^2); the inner
factor Q^n cancels exp((H-sigma)n) exactly. Thus

    dB:=||D_B||_(A_H^p->A_H^p)
      <=C_H Z_(H,p) B_H (1+Q^2)/(1-Q^2)
                                      ||M_(1/ell_B)||_(H,p),
    dA:=||D_A||_(A_sigma^p->A_H^p)
      <=C_H Z_(H,p) B_sigma 2/(1-Q^2)
                                      ||M_(1/(Q ell_A))||_(sigma,p). (61)

Take the maximum of (61) at p and p+1 if an H0-to-H1 remainder is
to be composed through these operators. All constants are written
explicitly and use actual geometric multipliers. No input-tail
smoothing is used. The outer C_D-I and inner normalized S_D-2Q^N
are exponentially smoothing, but their leading Hilbert pieces are
NOT smoothing and must remain in the actual principal.

## 3. Exact outer recovery INCLUDING its transport feedback

At the current state freeze R,S,J as physical row operations.
Let L denote the whole explicit source/control diagnostic load:

    L=sum dc_j F_j+e^(-i chi)M f_lambda-i dchi F.

It includes c_j DQ_j before any actual cancellation. The homogeneous
physical derivative in common meridian coordinates is

    DF=-E(a H_A)+b H_B+L-F_mu(D_B H_B-D_A H_A).     (62)

For a correction equation its actual inhomogeneous residual F is
added to L in the same linear formulas; it is not changed to a
two-source span. Set r_mu=R F_mu, j_mu=J F_mu,
w=D_B H_B-D_A H_A and B0=||M_(bR^-1)||. The R equation gives

    H_B=H_B^0+(r_mu/bR)w,
    H_B^0=bR^-1[R E(a H_A)-R L].                  (63)

Thus the exact feedback, NOT merely normal-only outer recovery, is

    w=O^-1{[D_B M_(bR^-1)R E M_a-D_A]H_A
                                  -D_B M_(bR^-1)R L},
    O=I-D_B M_(r_mu/bR).                           (64)

One sufficient ACTUAL bound is

    kappa= dB ||M_(r_mu/bR)|| <1,
    ||O^-1|| <=1/(1-kappa).                       (65)

If (65) is not paid, O must be treated as another actual order-zero
operator with its kernel/cokernel and feedback; it is not inverted
by decree. Applying J to (62), multiplying by the old sign c0,
and retaining all nonconstant high/low rows gives the exact upper
joint expression

 calN c0 {J E(a H_A)-J L
    + j_mu O^-1([D_B M_(bR^-1)R E M_a-D_A]H_A
                                      -D_B M_(bR^-1)R L)}. (66)

Append the two ORIGINAL dc/t rows. This is the frozen physical
joint operator with all conformal transport. It does not contain
D(J_b F), yet it is also NOT just the zero-state (26). The actual
outer H_B is (63), not H_B^0 alone.

## 4. A full normalized defect bound, including finite columns

Let N0 be the full high/low normalization norm, r=1+|u|/v,
A0=||M_a||_(sigma,p), E0=||E||_(sigma,p->H,p), and C_L the
operator norm of the FOUR actual source/control columns in L,
with the chosen explicit finite-coordinate scaling. Define
G=||M_(F_mu)||_(H,p), J0=v^-1+r||M_m||_(H,p). Then

    kappa<=dB B0 r G,
    ||Delta L_transport|| <=
       N0 |c0| J0 G/(1-kappa)
          {dB B0 r(E0 A0+C_L)+dA}.                (67)

The bottom control rows are unchanged. Equation (67) follows by
submultiplicativity in (64)--(66) and includes both low rows, all
high-to-low returns, both control columns and both parameter
columns. It does not require or assert small F. Rather, G and
(65) are precisely quantified tests that must hold before using
this sufficient bound. If their bounds are large, (67) supplies
no contraction. A small residual only in a weaker norm does not
pay G in the actual multiplier norm.

For a concrete conversion, if F is bounded by B_F on ellipse
H+2epsilon, then its Chebyshev series and
|T_n'(mu)|<=n^2 exp((H+epsilon)(n-1)) imply

 sup_(E_(H+epsilon))|F_mu|
    <=2 B_F exp(-H-epsilon)
                 q(1+q)/(1-q)^3, q=exp(-epsilon). (68)

Combine (68) with the complete multiplier sum (19) in file002 to
bound G. This pays an explicit spare ellipse, not a silent
identification of wall sup, analytic Hilbert and physical L2 norms.

On the ACTUAL phase slice of file005, F=t0 w f_p*, so
G<=s G_p with G_p=||M_(partial_mu f_p*)||, an actual anchor plane
response bound on that same spare ellipse. Equations (44),(61),
(67) give a full transport defect of order s, with every factor
specified. Adding it to (46) gives a legitimate complete anchored
defect bound on that slice. In particular (65) holds if
2s dB B0 r G_p<1, and then the transport-inclusive frozen joint
operator is a small perturbation of L_* whenever the sum of
(46) and (67), multiplied by M_*, is <1. This is a genuine
positive same-object test, not a universal loss obstruction.
It still does not enlarge the known t range or instantiate a
new nonlinear step; the full-U geometry/source estimates remain.

## 5. The corrected actual ordered principal

Here is the symbol contribution, with its coordinate conversion
made explicit. Put

    d_tau(z)=[exp(-tau)z^-1-exp(tau)z]/2,
    R_(H,sigma)(z)=sqrt[(1-exp(-2H)z^-2)/
                                      (1-exp(-2sigma)z^-2)],
    e(z)=Q M_1(mu_H)^(-1/2) M_Q(mu_sigma)^(1/2).

The square root in R_(H,sigma) is its analytic power series
branch on the unit circle. All exponentials have positive widths.
In weighted Legendre coordinates the exact D_B,D_A of (58) have
principal symbols

    d_B(z)=d_H(z)/ell_B(mu_H(z)),
    d_A(z)=2 d_H(z) R_(H,sigma)(z)
                                      /[Q ell_A(mu_sigma(z))]. (69)

These are coefficient statements for the full inner-to-outer
operators, not physical modal truncations. The factor R_(H,sigma)
must NOT be set to one: it is the Legendre/Chebyshev conversion
at two different widths.

To verify (69), the weighted Legendre-to-Chebyshev matrix in
(59) has principal coanalytic symbol
B_tau(z)=L(1-exp(-2tau)z^-2)^(-1/2), with L>0 its limiting
leading coefficient. The limit and O(1/n) error follow from the
ratio formula for sqrt(n+1)c_n: its logarithmic increment is
O((n+1)^-2), whose convergent tail is O((n+1)^-1).
For a fixed offset 2j, the remaining weight factor differs from
one by O((j+1)/(n+1)). For n<4j use its uniform coefficient
bound instead. Both ranges, after multiplication by output n+1,
are summable against exp(-2tau j), proving an H0-to-H1 remainder
by the same two Schur sums. Its inverse C has principal 1/B_tau
and the same gain, by the inverse identity and (59) at p+1.
Consequently B_H^-1 B_sigma gives exactly R_(H,sigma).
The constant L cancels. Multiplication by sin(theta) supplies
d_H; C_D contributes 1 and normalized S_D contributes 2, all
their other coefficients being exponentially smoothing. This
proves (69) including the full boundary/head remainders.

Let betaR(z)=bR(mu_H(z)), r(z)=r_mu(mu_H(z)),
j(z)=j_mu(mu_H(z)), aR(z)=aR(mu_sigma(z)), and

    o(z)=1-d_B(z)r(z)/betaR(z),
    r_inf=Q^2 exp(-3sigma)/d_inf.

When (65) holds also at p+1, the complete O inverse is bounded
in both coefficient orders; its principal is 1/o and its
remainder gains one order. This follows by comparing O with its
Toeplitz principal and applying the resolvent identity; the
small operator bound in (65) also separates the principal from
zero. Products keep the complete Toeplitz boundary defects as
in C112. Under the SAME paid critical-forward/collar/multiplier
hypotheses, the high symbol of the transport-INCLUSIVE operator
is therefore

 Lambda_full(z)=Lambda_frozen(z)
    +r_inf z^-3 c0 j(z)/o(z)
         [d_B(z)e(z)aR(z)/betaR(z)-d_A(z)].        (70)

This is the actual extra ordered principal. It can be nonzero
off zero; it has not been relabeled as an H0-to-H1 remainder.
Its derivation assumes only the explicitly paid O inverse and
the same critical forward prerequisites as (26)--(28). If those
are unpaid on U, (70) is an exact conditional principal formula,
not an instantiated finite-feedback certificate.

Use (55) for the finite original-t completion and (70) for the
high principal once its inverse is established. THEN the same
right-normalized E=K P^-1 and one-sided output-tail criterion
applies, with all FOUR finite coordinates and Pi_N E Q_N intact.
No full finite head or theta<1 has been bounded on U002 here.

## 6. Precise first quantitative gap and final scope

The main definite new estimate is (61)--(67), not the earlier
moving-projection diagnostic: the actual conformal transport is
bounded of order zero on the exact positive-width coefficient
spaces, both inner Q^n and outer Hilbert parts retained, and its
complete feedback modifies the principal by (70). The source-
specific phase slice supplies G<=s G_p and a positive test of
the full frozen route. Neither same-width order loss nor physical
nonexistence is unavoidable.

The first unpaid SAME-U quantitative bound is a favorable uniform
critical-ellipse bound for F_mu and the actual normal/forward
factors that makes (65) and the COMPLETE defect (67), together
with the remaining upper-block variation, small enough for a
full joint certificate after the original-t row repair. In
particular (68) needs actual F on E_(H+2epsilon); real CFIE or
small-collar bounds do not supply it. The exact null-distance
test (37) explains that failure for an unrotated absolute-kernel
majorant. S1/source coefficient bounds, radial eta/t bounds and
ordinary forward uniqueness alone do not close this arrow.

The full candidate includes t far from t0: at frozen geometry
F(t1)=f_p*/2 by (56), so shrinking rho_Phi,rho_Q,rho_u,rho_chi,
rho_c does not by itself supply small F_mu. This is not a proof
that (65) or a stronger inversion mechanism fails; it identifies
why the required size estimate has not been obtained.

Read lead SOURCE_RELATIVE_FOLLOWTHROUGH_003 in full. Its positive
implication is retained: on the DIRECT geometric tests
D_i<=k_i t0, BOTH eta_i/t are bounded, and if their critical
response bounds are paid, the actual Fbar source columns can
be O(t). A full scaled solve could then give geometry O(E).
The possible mixed O(E^2/t) remainder does NOT disprove that
gain; it is a separate fixed-t iteration cost. We assert neither
a uniform O(E^2) bound nor an impossibility from that mixed term.

No new exact state, protected t interval, strict old-coverage
enlargement or disappearance of the auxiliary source is proved.
The complete meridian delta^-15 and nonlinear delta^-40/width,
flux beta, geometry and source costs remain to be combined with
any future full solve. No service or numerical claim is made.
