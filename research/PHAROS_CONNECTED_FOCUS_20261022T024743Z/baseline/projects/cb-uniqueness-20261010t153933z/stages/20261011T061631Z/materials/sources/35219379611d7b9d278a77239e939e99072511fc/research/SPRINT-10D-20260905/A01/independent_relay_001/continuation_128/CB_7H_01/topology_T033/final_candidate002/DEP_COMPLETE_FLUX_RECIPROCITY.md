# D2/004 — reconstructed full radiation bound and actual pair transfer

AUTHOR continuation after M's D008. D008 is a proposal, not a premise or acceptance. D2_001–003 and their first checksum file remain unchanged. This file reconstructs the new assertions. Same fixed k,d,p, two complete fixed backgrounds, all sphere harmonics, actual Green kernels, and finite disconnected arrays.

## 1. Full notation and the scalar quantity being estimated

Use precisely X,Y,[f,v], h=pi/k, r_i=R+ih, y_i=-r_i d-b_i eta, a_i=kb_i, and A_j from D2_001. Let b_i<=b_*, a_*<=1/2 and the common coercivity constant c>=1/2. For each finite N the physical solved density is

    A_j v_j=g_j,
    g_j,i=(-1)^i sqrt(b_i) U_j(y_i(.)),
    tau_j,i=(-1)^i v_j,i/sqrt(b_i).

Define the FULL far-field output operator

    (Q_jv)(theta)=sum_i (-1)^i sqrt(b_i)
            integral U_j(y_i(eta);-theta)v_i(eta)dS_eta.       (1.1)

It is the far-field coefficient of the mathematical outgoing layer potential

    w_j,v(y)=sum_i (-1)^i sqrt(b_i)
                    integral G_j(y,y_i(eta))v_i(eta)dS_eta.    (1.2)

Normalization is w=exp(ikr)Q_jv/(4pi r)+O(r^-2). Bilinear mixed reciprocity gives the kernel U_j(z;-theta). The physical total field for solved v_j is U_j-w_j,v_j; the arbitrary density in an operator estimate is only a mathematical test source, not a new physical control.

## 2. Discrete Hilbert bound for every finite compression

For 0<rho<1 consider the convolution sequence on Z given by h_n=rho^|n|/n for n!=0 and h_0=0. Its Fourier multiplier, up to the harmless Fourier-sign convention, is

    2i sum_(n>=1) rho^n sin(nt)/n
        =-2i Arg(1-rho exp(it)).                           (2.1)

The real part of 1-rho exp(it) is positive. Hence the absolute value of its argument is strictly less than pi/2, and the multiplier has magnitude at most pi. Parseval gives an l²(Z) operator norm at most pi. Extend a finite vector by zero and compress the output to indices 1,...,N; the norm is still at most pi. Let rho increase to 1. Every entry of this finite compression converges, so

    H_il=1/(i-l) for i!=l, H_ii=0,
    ||H||_(l²_N->l²_N)<=pi, H^*=-H.                       (2.2)

This is a proof for every finite N, without sampling or a claim about absolutely summable infinite kernels.

## 3. The HERMITIAN imaginary block and its complete norm

The leading complex kernel in D2_001 is reciprocal without conjugation. Thus its Hermitian imaginary part, (L-L^dagger)/(2i) in the X,Y dual pairing, has the entrywise imaginary kernel

    sqrt(b_i b_l)/(4pi h(i-l))
       [s_i(xi)c_l(eta)-c_i(xi)s_l(eta)],                (3.1)

where c_i=cos(a_i xi·d), s_i=sin(a_i xi·d). The sign i-l is essential. The real Toeplitz kernel 1/|i-l| must NOT be used to estimate this part.

Define C,S:l²X->l² by

    (Cv)_i=sqrt(b_i) integral c_i v_i,
    (Sv)_i=sqrt(b_i) integral s_i v_i.

Their dual adjoints have kernels sqrt(b_i)c_i and sqrt(b_i)s_i. Equation (3.1) is exactly

    Im_H L=(S^dagger H C-C^dagger H S)/(4pi h).          (3.2)

The expression is self-adjoint in the dual pairing because H^*=-H. This is a Hermitian identity, not an assertion of bilinear positivity. As 2l+1<=1+l(l+1),

    ||C||<=sqrt(4pi b_*)sqrt(1+2a_*²/3),
    ||S||<=sqrt(4pi b_*)a_*.

For the second bound use sin²(a t)<=a²t² and |grad sin(a t)|²<=a²|grad t|²; their sphere integrals sum to 4pi a². Consequently (2.2) proves

    ||Im_H L||_(l²X->l²Y)
       <=2pi beta_* a_*sqrt(1+2a_*²/3).                (3.3)

The COMPLETE diagonal imaginary kernel is sin(a r)/(4pi r), r=|xi-eta|. The identity

    sin(a r)/r=a integral_0^1 cos(tar)dt

gives a kernel bound a/(4pi) and separate first surface derivative bound a³/(6pi) for r<=2. Applying D2_001 (2.1) gives its X->Y norm at most

    2a sqrt(1+4a^4/9)<=3a, 0<=a<=1/2.                 (3.4)

No imaginary diagonal mode is discarded. The full complex summable remainder and background bounds give

    ||Im_H E||<=C_sum beta_*²(1+a_*),
    ||Im_H B_j||<=C_j S_N,
    S_N=sum_i b_i/r_i²<=b_*/(hR).

Here ||T^dagger||=||T|| on the dual Hilbert scales, so taking a Hermitian part costs no extra factor. Define

    M_I=3a_*+2pi beta_*a_*sqrt(1+2a_*²/3)
                   +C_sum beta_*²(1+a_*)+C_D b_*/(hR). (3.5)

For both j and all finite N, ||Im_H A_j||<=M_I. The logarithmically large positive REAL part is still present in A_j; it has not been bounded or deleted by this step.

## 4. Radiation identity: signs, constants, sources and old walls

First take smooth densities. The potential (1.2) is defined as a mathematical layer on the old exterior G_j, including the insides of the added balls. This is not an extension of the physical new total field through its solids. It has zero trace on EVERY old wall, is continuous across each sphere, and its solid-outward normal derivative jump is

    partial_nu w|outside-partial_nu w|inside=-sigma_i,
    sigma_i=(-1)^i b_i^(-3/2) v_i.                    (4.1)

This is also (Delta+k²)w=-sum sigma_i delta_(sphere_i). Apply the sesquilinear Green identity to the exterior of all added balls truncated by a large sphere, and separately to the insides of the added balls. Adding gives a real volume integral equal to

    integral_outer (partial_r w) conjugate(w)
                   +sum_i integral_sphere_i sigma_i conjugate(w).

There is no old-wall term because w=0 there. Taking imaginary parts and using (4.1) therefore gives

    Im sum_i integral_sphere_i w conjugate(sigma_i)
        =lim_outer Im integral_outer (partial_r w) conjugate(w)
        =k/(16pi²)||Q_jv||²_L²(S²).                   (4.2)

The surface pairing on the left is exactly

    sum_i b_i integral (K_j tau)_i conjugate(tau_i)
       =sum_i [(A_jv)_i,v_i].                         (4.3)

Thus the sign and the 4pi normalization are

    Im[A_jv,v]=c_rad||Q_jv||²,
    c_rad=k/(16pi²)>0.                                (4.4)

No outgoing/outgoing bilinear cancellation is substituted for this sesquilinear flux. All old-wall induced sources remain inside G_j. For a fixed finite N, the maps A_j and Q_j are bounded on the complete trace spaces; Q_j's elementary finite-N bound was already established in D2_002. Approximate arbitrary X densities by smooth densities and pass to the limit in both sides of (4.4). The identity consequently holds on l²X without restricting the solved harmonics.

Combining (3.5) and (4.4) proves

    ||Q_jv||_L²<=C_Q||v||_l²X,
    C_Q=4pi sqrt(M_I/k),                              (4.5)

simultaneously for both fixed backgrounds and EVERY finite N. This is a full angular L² bound. Nothing here estimates positive angular derivatives uniformly in the array length.

## 5. The first exact paired output term now tends to zero

Retain B_N=sum b_i and C_p=sqrt(4pi(1+2a_*²/3)). D2_002's actual solved-density bound, with its actual Green-return term, is

    ||v_1-v_2||<=c^(-1) C_W sqrt(S_N)
         +c^(-2) C_12 S_N(C_p sqrt(B_N)+C_2,src sqrt(S_N)). (5.1)

Equations (4.5) and (5.1) imply the COMPLETE output bound

    ||Q_1(v_1-v_2)||_L²
       <=C_Q{c^(-1) C_W sqrt(S_N)
         +c^(-2) C_12 S_N(C_p sqrt(B_N)+C_2,src sqrt(S_N))}. (5.2)

For D007 radii b_i=m r_i/N, fixed 0<m<beta_*, fixed R>=R_*, and the indicated sufficiently large finite N, B_N=O(N) and S_N=O(log N/N). Therefore (5.2) tends to zero. Unlike the earlier crude sqrt(B_N) output estimate, this closes this particular complete-output arrow. It still says nothing by itself about the SECOND term (Q_1-Q_2)v_2.

## 6. Reconstructing the exact scalar return from the actual source family

Let F_j(omega;alpha) denote the physical far field of D_j under the coefficient-one plane of direction alpha. The original residual is F(theta)=F_1(theta;d)-F_2(theta;d). Reciprocity in this normalization is

    F_j(omega;alpha)=F_j(-alpha;-omega).               (6.1)

One direct reconstruction is as follows. For solid-outward normal q_alpha=partial_nu U_alpha, the full far field is -integral_boundaryD p_(-omega) q_alpha. The incident-incident boundary Wronskian integrates to zero since both planes are entire Helmholtz fields. Write q_alpha=partial_nu p_alpha-Lambda_j p_alpha, where Lambda_j is the full outgoing Dirichlet-to-Neumann map with the solid-outward normal. Bilinear exterior Green's identity makes Lambda_j symmetric: its outer outgoing/outgoing Wronskian cancels, whereas its WHOLE old boundary remains. Symmetry of both terms in the displayed far-field representation proves (6.1). This argument neither changes the physical incident control nor identifies the two backgrounds.

At y_i=-r_i d-b_i eta the COMPLETE outgoing expansion of the auxiliary scattered fields gives

    U_1(y_i;-theta)-U_2(y_i;-theta)
       =exp(ikr_i)exp(ia_i eta·d) F(theta)/(4pi r_i)
                   +e_i(theta,eta),
    ||e_i||_(L²_theta Y_eta)<=C_ret/r_i².              (6.2)

Indeed the incident planes cancel EXACTLY. The observation direction is -d+O(b_i/r_i), the radial phase is exp(ikr_i)exp(ia_i eta·d) times (1+O(kb_i²/r_i)), and the far-field coefficient at -d for incident -theta equals F_j(theta;d) by (6.1). Smooth dependence on the compact family of incident directions follows by differentiating the plane data on the fixed old wall and applying the SAME fixed forward inverse. The fixed outgoing representation controls its radial remainder and one eta derivative; the latter pays only kb_i and b_i/r_i. A smooth H¹_eta estimate implies Y_eta control. This establishes (6.2) for all theta in L² and all sphere modes, not just its pointwise centre value. Its constant is a genuine two-background family bound, not automatically a multiple of ||F||_L².

Define, from the FULL solved density v_2,

    t_N=exp(ikR)/(4pi) sum_i sqrt(b_i)/r_i
                      integral exp(ia_i eta·d)v_2,i(eta)dS_eta,
    T_N=sum_i b_i/r_i^4.                              (6.3)

There is no conjugate in (6.3); it is the bilinear potential evaluation, unlike the coercivity and flux pairings. Since (-1)^i exp(ikr_i)=exp(ikR), inserting (6.2) into (1.1) gives the exact identity

    (Q_1-Q_2)v_2=t_N F+E_N,
    ||E_N||_L²<=C_ret sqrt(T_N)||v_2||.                (6.4)

The error follows by duality in eta and sequence Cauchy-Schwarz. It is a bounded operator remainder, so no pointwise assertion about v_2 is required.

## 7. Complete finite response and its actual remaining scalar question

The exact new pair residual is therefore

    F_N=(1-t_N)F-Q_1(v_1-v_2)-E_N.                    (7.1)

Combining the bounds gives a fully paid finite-N remainder eta_N in

    ||F_N-(1-t_N)F||_L²<=eta_N,

    eta_N=C_Q{c^(-1)C_W sqrt(S_N)
             +c^(-2)C_12 S_N(C_p sqrt(B_N)+C_2,src sqrt(S_N))}
           +C_ret c^(-1)sqrt(T_N)(C_p sqrt(B_N)+C_2,src sqrt(S_N)). (7.2)

For D007, T_N=(m/N)sum r_i^(-3)<=m/(2NhR²). In particular

    B_N T_N<=m²[R+h(N+1)/2]/(2NhR²).

For fixed m,R,h and N->infinity the first braces in (7.2) tend to zero and

    limsup eta_N<=C_ret c^(-1) C_p m/(2R).             (7.3)

One may use uniform majorants c>=1/2 and the fixed-background constants when varying R above its allowed minimum. Formula (7.3) is an absolute L² error. It is not automatically small relative to ||F||, and it does not identify t_N with m, 1, or any freely chosen complex number.

A useful finite contraction would require the actual inequality

    |1-t_N|+eta_N/||F||<1,                            (7.4)

when F!=0. The complete identity and all remainders above are now established at author level; (7.4) is not. For F=0 there is no positive residual to contract, and no endpoint claim follows from this test.

## 8. Theorem statement and limitations

In the precise finite-array regime of D2_001, the full far-field maps Q_j:l²X->L²(S²) have a common N-independent bound (4.5). For the same two fixed physical backgrounds and the exact original-plane solved densities, the pair response satisfies (7.1)-(7.2) with the actual scalar (6.3). For D007's variable radii, the density-difference output tends to zero and the remaining absolute output error satisfies (7.3). Proof: sections 2–7.

This strengthens the earlier author checkpoint beyond coercivity. It does not prove useful attenuation of t_N, connected realization, a bounded-support limit, a matched state or a CB/SC result. Every finite array is disconnected from its old material; common exposed array walls remain incompatible with using this construction as a distinct exact whole-CB same-data endpoint while keeping those walls. D006_ERRATUM001 remains in force. Independent review NOT_RUN; fresh NOT_SUBMITTED; no acceptance is inherited from M or the first D2 checkpoint.
