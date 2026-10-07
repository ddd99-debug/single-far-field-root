# Exact first-radiation reduction of the actual even load

Fix the complete M33 solution at k=1, d=e_z, with a<b the first two
positive j_1 zeros, xi=a/b, beta=b^2/a, tau_l=h_l(b)/h_l(a), and the
unchanged M35 real standing sequence nu_l. Write p_l=(-i)^l,
S_l=p_l s_l, S_l^0=p_l s_l^0. In the sufficiently large tail set

    e_l^0=nu_l-nu_(l-2),
    Delta_l=j_l(b)-nu_l j_l(a),
    v_l=-Delta_l/y_l(a),
    d_l=l(l-1)/(2(2l+1)),
    (Q_w z)_l=[(1+2d_l)w_l+(1+2d_(l-2))w_(l-2)]z_l
             +2d_(l-2)w_(l-2)z_(l-2)+2(1+d_l)w_lz_(l+2),
    I_l=-[(Q_v s^0)_l
                   +(v_(l-2)j_(l-2)(a)+v_lj_l(a))/2]/e_l^0.

Every newly defined comparison sequence receives fixed finite real
values at its remaining indices; these finite terms stay in the errors.
The actual S,Y,nu and physical fields are not changed. Ar denotes the
all-index bound C A^l/(l!)^r and Er the entire bound
C exp(A(1+|t|)^(1/r)).

The following are proved for the exact infinite solution.

1. Re s-s^0 belongs to A5, while Im s-I belongs to A7. Put

       f_l^0=s_l^0+s_(l+2)^0,
       w_(a,l)^0=I_l+I_(l+2),
       w_(b,l)^0=nu_l w_(a,l)^0+v_l f_l^0.

   If alpha_(R,l)=p_l(f_(R,l)+i w_(R,l)) with real f,w, then
   f_a-f^0 and f_b-nu f^0 are A5, and w_R-w_R^0 is A7.
   In particular w_b-nu w_a=v f^0+an A7 sequence.

2. With C=xi/[2b^2(1-xi^2)], gamma_a=2bC/(1-xi^2), and chi_a^3=b^4/a,

       I_l=gamma_a d_(l-2)chi_a^(3(l-2))
              /[(2l-7)!!(2l-5)!!(2l-3)!!] [1+O(1/l)],
       w_(a,l)=I_l[1+O(1/l)],
       w_(b,l)=nu_l I_l[1+O(1/l)].

   Define Jf(t)=conj(f(-conj(t))) and decompose the actual
   K_R=F_R+iW_R with JF_R=F_R and JW_R=W_R. Then F_R-K_R^0 is E5,
   W_R-W_R^0 is E7, where W_R^0=sum p_l w_(R,l)^0P_l'', and

       lim T^(-1/3)log|W_a(iT)|=3(b^4/(4a))^(1/3),
       lim T^(-1/3)log|W_b(iT)|=3(b^3/4)^(1/3).

   These are forward-ray assertions. No actual reflected-ray asymptotic
   is inferred from the coefficient error O(1/l).

3. Set mu_(R,l)=y_l'(R)/y_l(R), J_(R,l)^0=1/[R^2 y_l(R)^2] in the
   large tail, with fixed finite real extensions, and define

       D_R^0f=mu_R^(0)((1-t^2)f)-(1-t^2)mu_R^(2)f,
       Q_R^0f=(J_R^0)^(0)((1-t^2)f)+(1-t^2)(J_R^0)^(2)f,
       W_R^{p,0}=-sum (2l+1)i^l j_l(R)P_l/[R^2 y_l(R)^2].

   Superscripts 0 and 2 on an operator indicate its P_l and P_l''
   diagonal bases. Let G_R^0 be the exact M35 plane-residual comparison.
   The explicit first-radiation even load is

       q_R^B=-Ev[-K_R^0 D_R^0(W_R^0)#
                 +W_R^0 D_R^0(K_R^0)#
                 +K_R^0 Q_R^0(K_R^0)#
                 +K_R^0 W_R^{p,0}+W_R^0 G_R^0]/kappa_R,
       kappa_R=j_1'(R), f#(t)=conj(f(conj(t))).

   The exact Ev q_R-q_R^B is a sum of an E3 function and finitely many
   products U_jV_j, with U_j an explicit standing exponential-type
   function or its real radial transform, and V_j in E7. All factors
   and the errors before multiplication are derived from the actual
   infinite equations. For N=Pi(Tq_a-q_b), T(P_l')=Re(tau_l)P_l',

       Ev N=Pi(V q_a^B-q_b^B)+E3
                   +finite sums of Pi V(U_jV_j) and Pi(U_jV_j).

   The error (T-V)q_a is included in E3. V stays on each completed
   product. These products are not asserted E3 or E7. The frozen
   localized Mellin--Gegenbauer formula applies to each complete term.
   Independently, (G_R^0)#(iT)=2T exp(RT)[1+O(1/T)].

4. The insufficiency of a reflected inference from the leading
   coefficients is witnessed by the exact shifted angular kernels

       a_l=gamma d_(l-2)chi^(3(l-2))
                       /[(2l-7)!!(2l-5)!!(2l-3)!!], l>=4,
       W_0=sum p_l a_lP_l'',
       W_1=sum p_l a_l[1+(-1)^l/l]P_l'',
       gamma>0, chi>0.

   They have the same leading coefficient with relative O(1/l) error
   and the same forward logarithmic constant c=3(chi^3/4)^(1/3), but

       limsup T^(-1/3)log|W_0(-iT)|<=c/2,
       lim T^(-1/3)log|W_1(-iT)|=c.

   The proof uses exact compact beta integrals and a three-root
   exponential identity, with every angular term retained. This is a
   countertest to an error inference, not a modification of the actual
   first-radiation formula I or a physical obstacle construction.

All conclusions are proved in FIRST_BORN_ACTUAL_REDUCTION.md, with the
complete named M33/M35/M37/M40/localized-transfer texts as mathematical
dependencies. No prior verdict is a proof premise.

The actual reflected-sector expansion of I and its D-transforms, its
uniform behavior under completed-product output transfer, and the final
two-radius/# contrast are still unproved. The suggested outer-plane
dominance is explicitly not a theorem. There is no actual N nonrange,
nonlinear continuation, exact distinct obstacle pair, or unrestricted
fixed-plane uniqueness claim.
