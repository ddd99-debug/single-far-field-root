# N07 first complete-source cross-work formula

2026-10-14. Execution backend PHAROS. AUTHOR_UNVERIFIED.
No verifier call or helper is authorized in this round.

Keep the entire setting and canonical source of accepted
ddd197d425ff2446. All pairings are linear first. Write
f0=a psi_a, f_s=a vartheta^s for s=+1,-1, and
g_s=R_out f_s, z_s=R_in f_s, v_out=R_out f0,
v_in=R_in f0. The complete inner trace of every response is zero.
The outgoing Dirichlet kernel is G_out; G_in=conjugate(G_out).
Put F0(w)=integral f0 conjugate(w), and H_jl=F_j(g_l).

Bilinear Green reciprocity and conjugation give, before estimates,

    H_0s = integral f_-s v_in
         = integral f0(x) G_in(x,y) f_-s(y) dx dy,
    conjugate(H_s0) = integral f_-s v_out
         = integral f0(x) G_out(x,y) f_-s(y) dx dy.       (F1)

Thus replacing incoming by outgoing changes exactly the work under
investigation. In particular

    H_0s-conjugate(H_s0)
       = -2i integral f0(x) Im G_out(x,y) f_-s(y) dx dy. (F2)

Every source in these formulas is tied to the same original
U=p-S_-q and r=partial_nu+ U. The singular integrals have their literal
meaning by the accepted a-measure ball bounds, not by pairing an
H^-1 source with an unadmitted pole test.

For a smooth real pi-periodic cut h_delta with
h_delta'=1-pi eta_delta, and U_s=rho vartheta^s, set

    V_sdelta=U_s h_delta(arg U),
    D_sdelta=pi f_s(eta_delta'+2is eta_delta),
    B_sdelta=r_s h_delta(arg r) delta_Gamma+,
    r_+=r, r_-=conjugate(r).

The whole identity on G_- is

    2is R_tau f_s=R_tau(D_sdelta+B_sdelta)-V_sdelta,
                       tau=in,out.                   (F3)

The inner wall remains the complete zero Dirichlet boundary; its
conormal is not set to zero. Because F0 is conjugate-linear in its
argument, its canonical pairing reads

    -2is F0(R_tau f_s)
       =F0(R_tau(D_sdelta+B_sdelta))-F0(V_sdelta).       (F4)

The minus sign in F4 is essential. The full proof will justify F3
at all nodal and wall-critical strata, calculate the finite cut limit,
and compare F1 independently before applying Schwarz. No statement
here is an accepted fact or a nonradiation conclusion.
