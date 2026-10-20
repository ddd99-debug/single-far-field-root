# C155 scoped author theorem: actual-density rotation bound and new exclusion

AUTHOR_RESEARCH. Independent acceptance: NONE. Formal proof/Lean: NONE.
This statement is unconditional within its stated hypotheses; W and DC
are conclusions in the declared interval, not additional assumptions.
It does not assert the full C155 homothetic target.

Fix K={x in R3:sum_j(x_j^4+x_j^2)<1}, D_rho=rho K, 0<rho<1,
the original k>0, d in S2, and coefficient-one p(x)=exp(ik d.x).
Let U_B=p+u_B^s be the actual exterior sound-soft total field for B=K,D_rho,
with u_B^s(r theta)=exp(ikr)F_B(theta)/r+O(r^-2), and let
gamma=partial_(nu_D)U_D on Gamma=partial D. Normals point out of obstacles.
Every observation direction, frequency, harmonic phase and multiplicity
is retained.

Define

    r_*^2=(sqrt(5)-1)/2, Rmax^2=(sqrt(21)-3)/2,
    q^2=(sqrt(3)-1)/2,
    G(s)=2s^3-15s^2+24s+1,
    s_* is the unique root >3, with 5<s_*<129/25,
    c_*=[sqrt(s_*)(s_*-3)]^(-1/2), r_c=sqrt(2)c_*, rho_*=c_*/q,
    sigma=1/20,
    D0=[7/3-(8/5)(cosh(1/5)-1)]^(1/2),
    Rb=[2/(1+D0)]^(1/2), b0=Rb exp(-1/20),
    rho_new=(147/125)r_c,
    k_new=Rmax^-1 sqrt(pi^2/(1-rho_new)^2+6).

For every l>=0 and -l<=m<=l, using the full usual orthonormal harmonic
basis and exact spherical Bessel function, put

    J_l(t)=(2l+1)!! t^(-l)j_l(t),
    M_lm=int_Gamma gamma(xi)|xi|^l J_l(k|xi|)
                                      conjugate(Y_lm(xihat))dS_xi.

For Claim 3 the exact bilinear test convention is, with s=|xi|,

    H_n(t)=i t^(n+1) h_n^(1)(t)/(2n-1)!!, (-1)!!=1,
    t^+_lm(xi)=s^l J_l(ks) conjugate(Y_lm(xihat)),
    t^-_nnu(xi)=s^(-n-1) H_n(ks) conjugate(Y_nnu(xihat)),
    c_n=4 pi i^n k^n/(2n-1)!!.

Thus M_lm=int_Gamma gamma t^+_lm and
int_Gamma gamma t^-_nnu=c_n conjugate(Y_nnu(d)).
Every residual pairing in Claim 3 is bilinear int gamma e; with the
linear-first Hilbert convention it is <gamma,conjugate(e)>.

Claim 1 (new all-order actual-response bound).
For every fixed rho,k,d there is a finite C(rho,k,d), independent of l,m,
such that

    ||M_l||_(ell2_m)<=C(rho,k,d) sqrt(2l+1)(rho b0)^l, all l>=0.

The same bound holds for rho=1 as a calibration. The constants satisfy

    r_c<b0<125/147<sqrt(2)q,
    rho_*<rho_new<1.

Claim 2 (new proper physical exclusion and a corollary).
For every original k,d, F_(D_rho)!=F_K whenever 0<rho<=rho_new.
In particular the previously unexcluded closed band [rho_*,rho_new]
is included. The stated endpoint is paid by b0<125/147.
Combining this new statement with the unchanged C154 collision energy
inequality gives F_(D_rho)!=F_K for every 0<rho<1 whenever 0<k<=k_new.
The frequency endpoint is included and k_new>k_dagger.
No maximality of the convenient algebraic rho cutoff is claimed;
the proof also works wherever rho b0<r_c.

Claim 3 (complete original dual certificate in the new ratio interval).
For 0<rho<=rho_new, the explicit full operator T and polynomial tests
in PROOF part C give, under the original collision equations,

    t^+_(lm)=sum_(n<=N_l,nu) a_(lm,nnu)t^-_(nnu)
               +int_Sigma beta_(lm)(x)Phi_k(x-xi)dS_x+e_(lm)(xi),

and, for a chosen rho b0<r1<r_c, the combined actual known contribution
and residual satisfy

    ||A_l||_(ell2_m)+(sum_m||e_(lm)||_(L2Gamma)^2)^(1/2)
                                  <=C'(1+l)^(1/2)r1^l.

Every discarded inner degree is covered by an explicit geometric tail.
No quantitative complexity bound on the selected polynomial degree L_l
is asserted. The estimate is for the sum of both known contributions.

Claim 4 (full-space strict actual pairing in either exclusion range).
Let E=ker(-Delta^D_(K\D)-k^2), T_rho w=partial_(nu_K)w|Sigma,
f=U_D|Sigma, and g_K=partial_(nu_K)U_K. Then f!=0,

    int_Sigma conjugate(f)T_rho w=0 for every w in E,
    Im int_Sigma conjugate(f)g_K=-k||F_D-F_K||_2^2<0,
    dist_(L2Sigma)(g_K,T_rho E)>=k||F_D-F_K||_2^2/||f||_2>0.

All eigenspace multiplicities and low modes are included. The bound is
for each actual fixed experiment, not uniform over k,rho,d.

Scope boundary.
The full target remains open. A conservative remaining set is

    rho_new<rho<1, k>k_new,
    k^2 Rmax^2>pi^2/(1-rho)^2+6,

inside the original curved region R. This is not replaced by a rectangle.
At rho=1 the actual diagonal collision is not excluded. No general
atomic-incidence theorem, frequency-independent exact radius theorem,
global W/DC beyond the declared range, C153 high-frequency theorem,
or broader CB/T_QN conclusion is asserted.
