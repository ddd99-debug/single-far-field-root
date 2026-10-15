# Checkpoint 001 — full reference-kernel source error

Evidence: AUTHOR_RESEARCH, not independently verified. No actual-field norm, moving shell gap, or desired separation enters the constants below.

Fix the complete confocal reference shell Omega_0, A_0=-Delta with Dirichlet domain H2 intersect H1_0, E_0=ker(A_0-k^2), and its ordinary L2 orthogonal projection Pi_0. The fixed full-kernel annihilator Q_0 and normalized functional ell_0 are exactly C136 packet001(B), with m=dim_C E_0, order Q_0 at most 4m, and gamma=(2m)!(-k^2)^m. In particular ell_0(p)=1 and ell_0(G_0 z)=0 for EVERY z in E_0. C136 sections 8A–8D are not used.

## 1. Explicit geometric coefficient bounds

Use Euclidean operator norms for multilinear derivatives and set delta=max_{0<=j<=4} sup |D^j(F-id)|. Let D=DF, J=det D, B=D^{-1}D^{-T}, T=JB, and suppose delta<=1/2. Then

    ||D^{-1}||<=2,  1/8<=J<=27/8,
    |J-1|<=5 delta,  ||B-I||op<=6 delta,
    ||partial_i B||op<=16 delta,
    |grad log J|<=6 sqrt(3) delta,
    ||T-I||op<=26 delta.

The determinant estimate follows by integrating det(I+s(D-I)) in s: its derivative is at most 3(1+delta)^2 delta, or directly expanding the three singular-value factors. The sharper polynomial (1+delta)^3-1<=19delta/4 proves the displayed 5. Differentiating D^{-1} gives -D^{-1}(partial_i D)D^{-1}; Jacobi gives partial_i log J=tr(D^{-1}partial_i D). The remaining bounds follow by products. No symmetry of A_F in ordinary L2 is asserted.

With b_j=J^{-1} sum_i partial_i(J B_ij), define the checkable bound

    d_A(F)=||B-I||_(Linf,Frobenius)+||b||_(Linf,Euclidean).

Since |div B|<=48delta and |B grad log J|<=24sqrt(3)delta, we have d_A<=128delta. This bounds ||A_0-A_F||_(H2->L2) for the norm ||u||H2^2=||u||^2+||grad u||^2+||D2u||F^2. The exact pullback is A_F=-J^{-1}div(T grad), and (A_0-A_F)u=(A_0-k^2)u for u=e composed with F.

## 2. Reference-only regularity and reduced inverse

Choose a smooth vector field N on closure Omega_0 agreeing with the SHELL outward normal on its two boundary components; choose it by disjoint tubular collars and cutoffs. Set n=max(1,||N||infty), d_N=max(1,||div N||infty), and h=||H_boundaryOmega0||infty. These are fixed, finite geometric quantities. For zero-Dirichlet smooth u, integration by parts gives

    ||Delta u||^2-||D2u||^2 = integral_boundary H |partial_n u|^2,
    ||grad u||^2 = Re integral (-Delta u) conjugate(u),
    ||grad u||^2_L2(boundary) <= d_N||grad u||^2+2n||grad u||||D2u||.

Consequently, with Cg=2h d_N+4h^2 n^2,

    C_ell=sqrt((5+Cg)/2),
    ||u||H2 <= C_ell (||A_0u||+||u||),
    C_tr=sqrt(d_N+2n),
    ||partial_n u||L2(boundary) <= C_tr||u||H2.

These formulas extend to H2 intersect H1_0 by smooth Dirichlet approximation. The bounded smooth-domain weak Dirichlet H2 regularity and compact spectral construction will be supplied in the full proof; the estimates here require no spectral nonresonance.

Let g0=dist(k^2,spectrum(A_0) minus {k^2})>0; if k^2 is absent the removed set does nothing. Compact resolvent gives g0>0. Define

    R_0=(A_0-k^2)^(-1)(I-Pi_0),
    C_R=C_ell [1+(1+k^2)/g0].

Then ||R_0||L2->H2<=C_R, and the exact decomposition is

    u=Pi_0u+R_0(A_0-A_F)u.

It uses orthogonality of (A_0-k^2)u to the whole E_0. No projection or inverse of a moving eigenspace occurs. If C_ell d_A<=1/2 then

    ||u||H2<=C_reg||u||L2,  C_reg=2C_ell(1+k^2).

## 3. Both complete source errors

For the same actual e, on either original material wall, zero tangential trace of u gives grad u=nu_0 partial_nu0 u. Therefore

    nu_F(Fy)=D^{-T}nu_0/|D^{-T}nu_0|,
    dS_F=J|D^{-T}nu_0|dS_0,
    (partial_nuF e)(Fy) dS_F
       =a_F partial_nu0 u dS_0,
    a_F=J|D^{-T}nu_0|^2=nu_0 dot T nu_0.

This holds on BOTH walls with their material normals. The inner shell outward normal is still -nu_-; no independent density is introduced. In particular |a_F-1|<=26delta and |a_F|<=27/2<14.

For x in the fixed test ball B compactly inside D_-^0, define

    G_Fu(x)=integral_Gamma+0 Phi_k(x-Fy) a_F(y) partial_nu+0 u(y)dS_y.

For actual u=e composed with F this equals g_e^F. Let Psi(z)=ell_0[Phi_k(.-z)]. Then EXACTLY

    ell_0(g_e^F)
      =ell_0((G_F-G_0)u)+ell_0(G_0 R_0(A_0-A_F)u).

Thus

    |ell_0(g_e^F)| <= C_tr [||Psi(F.)a_F-Psi||L2(Gamma+0)
                         +||Psi||L2(Gamma+0) C_R d_A] ||u||H2.

The first term is the full kernel/normal/area change and the second the full equation defect. Neither is omitted. All normal traces are H1/2, hence L2, traces of H2 inputs; the high order 4m is applied only to a smooth separated kernel, never to u's boundary trace.

Put r_test=dist(x0,Gamma+0)>0 and choose 0<delta_geom<=min(1/2,r_test/2). On the closed delta_geom tube about Gamma+0 define M0=sup|Psi| and M1=sup|grad Psi|. These are finite maxima of explicit derivatives up to 4m+1 of exp(ik|x0-z|)/(4pi|x0-z|), with all coefficients of Q_0 retained. For delta<=delta_geom every straight segment [y,Fy] stays in this tube, so

    ||Psi(F.)a_F-Psi||L2 <= sqrt(area Gamma+0)(14M1+26M0)delta.

One valid fixed source constant is

    C_src=C_reg C_tr sqrt(area Gamma+0)
                [14M1+26M0+128M0 C_R].

Then epsilon_src(F)=C_reg C_tr[the two actual displayed kernel norms]
obeys epsilon_src(F)<=C_src delta. This is a symbolic, reference-computable certificate, not an evaluated numerical bound.

## First remaining local arrow at this checkpoint

Establish a finite reference full outgoing DtN inverse with the nonhomogeneous original-plane load and derive its explicit Neumann perturbation threshold. The calibrated at-least-threefold nonconfocal family remains to be written after that step. General N/CB remain open.
