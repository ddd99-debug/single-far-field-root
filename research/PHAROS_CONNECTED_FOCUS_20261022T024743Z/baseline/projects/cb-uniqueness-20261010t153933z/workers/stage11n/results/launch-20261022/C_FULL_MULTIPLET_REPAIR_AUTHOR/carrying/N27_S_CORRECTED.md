# The actual tuned unequal-port original-source model

Corrected complete carrying N27 module, stage11n. **AUTHOR_UNVERIFIED.**
The historical source is archived unchanged. This revised module is internal
to the new full multiplet proof; it is not an accepted predecessor. The
paired proof is carrying/N27_P_CORRECTED.md. No original equal-FF4 pair
is established.

Norms in this module: coefficient vectors have Euclidean norm; B, its
increments and geometric targets M_h use Frobenius norm. Schur matrices
Z use Frobenius norm. A is bounded in Frobenius norm when a bounded set
is quantified. An inverse acting on coefficient vectors uses the explicitly
marked operator norm. Linear maps of geometric controls use the induced
Frobenius-to-Frobenius or Frobenius-to-stated-function-space norm. Column
operators use the Euclidean domain norm; HS denotes Hilbert--Schmidt norm.
For a 3-by-3 matrix C, ||C||_op<=||C||_F<=sqrt(3)||C||_op.

## Fixed physical data and actual geometry

Fix the original k>0, d in S² and p_d(x)=exp(ik d·x), with coefficient one.
Let R0 be the first positive zero of j1, L0=R0+1, R=R0/k and L=L0/k.
Fix a compact box K_beta in R^6. Write its parameters as beta_{j,sigma},
j=1,2,3 and sigma=+1,-1. Select a fixed beta with at least one unequal
opposite pair. For 0<h<h_* set a_{j,sigma}=h exp(h beta_{j,sigma}) and
delta=h²/100. If a parameter for every epsilon>0 is needed, use
h=h_* epsilon/(h_*+epsilon).

Fix an even nonnegative smooth density rho supported in (-1,1), of integral
one. For eight arguments let
m_delta(t)=integral min_i(t_i-delta u_i) product_i rho(u_i) du.
Fix a smooth nondecreasing zeta, zero below R0/4 and one above R0/2. Put

    g_in=(|z|²-R0²)/(2R0),       g_out=(L0²-|z|²)/(2L0),
    g_{j,sigma}=(|z|²-z_j²-a_{j,sigma}²)/(2a_{j,sigma})
                  +2L0(1-zeta(sigma z_j)),
    Dhat_{h,beta}={m_delta(g_in,g_out,g_{1,+},g_{1,-},
                         g_{2,+},g_{2,-},g_{3,+},g_{3,-})>0}.

Fix a smooth chi, one for s<=R0+1/4 and zero for s>=R0+1/2. For a small
real symmetric 3-by-3 matrix B and O in SO(3) define

    T_B(x)=x+chi(k|x|)Bx,
    D_{h,beta,B,O}=O T_B(k^{-1} Dhat_{h,beta}).

This map moves the entire inner tube portions and their mouths, as well as
the cavity. It is identity on the outer half of the shell and for |x|>=L.
No closed-eigenvalue=k² constraint is imposed on (I+B)B_R.

A complete geometric outer candidate is the radial wall
Sigma_eta={r=rho0+eta Q(omega)}, rho0=L+pi/(2k),
Q=(5/2)sum_j omega_j^4-3/2, with 0<|eta|<pi/(16k). Its interior is the
outer body. This candidate will not be assumed to be a zero wall.

## Full source objects and the determined limit columns

Let phi_j=c j1(kr)omega_j, c>0, be real L²(B_R)-orthonormal functions,
extended by zero. Set q=c k j1'(kR), so partial_nu phi_j=q omega_j on S_R.
For a fixed T>L, before rotation, set

    V_h={u in H¹(B_T):u=0 a.e. on k^{-1}Dhat_{h,beta}},
    ell_j(u)=integral_{B_R}phi_j u,       W_h=V_h intersect ker ell,
    J_B=det DT_B,       A_B=J_B DT_B^{-1}DT_B^{-T},
    B_B(u,v)=integral(A_B grad u·grad v-k²J_B uv)
                           -<Lambda_k Tr_{S_T}u,Tr_{S_T}v>.

Lambda_k is the complete outgoing sphere Dirichlet-to-Neumann operator;
B_B is bilinear. Define w_j-phi_j in W_h by B_B(w_j,t)=0 for every t in W_h,
and Z_ij=B_B(w_i,w_j). Write w_j^phys=w_j composed with T_B^{-1} and let
f_j be its ordinary far field, with outgoing term exp(ikr) f_j/r.
The FF4 far field is 4pi f_j. Let F_h a=sum_j a_j f_j and G_h=F_h^*F_h.

Let D be the unit disk, with its complete Dirichlet eigenbasis psi_n,
first positive normalized eigenfunction psi_1, and mu=sqrt(lambda_1).
On X=H^{1/2}_{00}(D), let D0=sqrt(-Delta_D) and let Lambda be the positive
half-space Dirichlet-to-Neumann form for disk traces extended by zero to
the plane. Define the full cell data

    f_in=(D0+Lambda)^{-1}1,          A_in=<f_in,psi_1> >0,
    f_out=(D0+Lambda)^{-1}(2mu psi_1),
    M_out=<1,f_out>=2mu A_in,
    gamma=-(q/k³)A_in M_out=-(2mu q/k³)A_in² !=0.              (S3)

These are full energy operators, including every transverse and planar
mode. Let P_y(x) be the outgoing Dirichlet Poisson kernel of the exterior
of B_L, normalized with surface measure dS_y, and let p_y^infinity be its
ordinary far field. With y_{j,sigma}=sigma L e_j and
c_{j,sigma}=exp(mu beta_{j,sigma}), put

    t_h=h³ exp(-mu/h),
    H_j=gamma(c_{j,+}P_{y_{j,+}}-c_{j,-}P_{y_{j,-}}),
    h_j^infinity=gamma(c_{j,+}p_{y_{j,+}}^infinity
                                -c_{j,-}p_{y_{j,-}}^infinity),
    G_ij=integral_{S²}conjugate(h_i^infinity)h_j^infinity,
    Bload_j(e)=4pi h_j^infinity(-e).

H denotes the operator with columns H_j. No column is a finite multipole
truncation. V_e denotes the filled-ball total field for the original
unit plane of direction e, extended by zero inside B_L.

## Supporting author conclusions

1. For every sufficiently small positive h, the material is connected, its
entire boundary is a connected compact embedded one-sided smooth surface
of genus five, and its own fluid is connected. All six positive passages
remain. The actual T_B is a global diffeomorphism for a fixed small B ball
and preserves containment in B_L. The radial outer body is legal and has
distance at least 7pi/(16k) from B_L.

2. The full cavity eigenspace at k² is exactly the three phi_j. The entire
complementary form on W_h has a uniform inverse in a fixed small B ball.
At B=0,

    ||w_j-phi_j||_{H¹}<=C h^{3/2},       ||Z(h,beta,0)||_F<=C h³,
    D_B Re Z[H]=-(2k²/5)(2H+tr(H)I)+O(h^{3/2})||H||_F.

The second B derivative is bounded uniformly. For any real symmetric M_h
with ||M_h||_F<=C0 h³, a real contraction produces an actual B_h(M_h) with
||B_h||_F<=C1 h³ and Re Z(B_h)=M_h exactly. Moreover
||B_h(M)-B_h(N)||_F<=C||M-N||_F. All orders of the real Schur shift are paid.

3. At these geometries the actual total field obeys the full decomposition

    U_{h,e} composed with T_B=w alpha+v_{h,e},
    Z alpha=b_h(e),       b_{h,j}(e)=4pi f_j(-e),
    -Im_H Z=kG_h,
    -(Delta+k²)w_i^phys=sum_j Z_ij rho_j,
    rho_j=(phi_j/J_B) composed with T_B^{-1}.

All cross terms and the actual volume forcing are retained. The complete
complement has ||v_{h,e}-V_e||_{H¹(B_T)}<=C h^{3/2}; the same order holds
in every fixed exterior collar H^m and in C^m scattered far field.

4. The relative aperture interface is established in P §10A at the same
real tuned geometry. If g_{h,j}=Tr_{S_L}w_j^phys and E_{p,h} is its p-th
actual aperture cap, then

    ||g_{h,j}||_{L¹(S_L)}<=C t_h,
    t_h^{-1}integral_{E_{(i,sigma),h}}g_{h,j}dS
          ->gamma sigma delta_ij exp(mu beta_{i,sigma}).      (AP)

The proof uses positivity of the real exterior energy on its actual
receiving solutions, an exponential tube weight with rate mu/h-C, full
entrance/exit energy limits and all-mode spectral separation. It retains
the actual curved smoothed junctions and all exterior port interactions.
An auxiliary holomorphic complex B ball of radius c h² gives
||D_B(column)||<=C t_h/h², both in full collar/far-field norms and in
the aperture L¹ trace norm (domain Sym_3 with Frobenius norm).
The Cauchy constant includes the factor sqrt(6) from an orthonormal
coordinate basis of Sym_3. Thus the actual O(h³) real tuning changes
these columns by O(h t_h). Complex B is only an analytic auxiliary device;
every asserted physical body uses real B.

5. For any bounded real symmetric A, at B_h(t_h²A) the complete columns satisfy

    t_h^{-1}w_j^phys -> H_j in every fixed exterior collar H^m,
    t_h^{-1}f_j -> h_j^infinity in C^m(S²) and L²(S²),
    t_h^{-2}G_h -> G>0.

G is real symmetric. The further t_h²A tuning changes B from the zero root
by O(t_h²) and columns by O(t_h²), hence only O(t_h) after normalization.
All these convergence statements are uniform on the compact beta box and
bounded A sets. In particular the smallest radiation eigenvalue is at
least (lambda_min G)t_h²/2 for sufficiently small h.

6. Independently of the asymptotic expansion, the zero-real-part root has
G_h>0 and the exact original-source identities

    integral_{S²}||F_h alpha(e)||² de=48pi²/k²,               (S1)
    integral_{S²}||Pi_ev F_h alpha(e)||² de
        =16pi² tr(G_h^{-1}F_h^*Pi_ev F_h)/k².                (S2)

Here Pi_ev f(theta)=(f(theta)+f(-theta))/2. These identities use unit-plane
loads, never freely selected modal amplitudes.

## Main author source conclusion and outer-wall interface

For every fixed selected beta with an opposite imbalance, and every fixed
bounded real symmetric A, the original unit-plane total field at the actual
geometry B_h(t_h²A) satisfies, before rotation,

    U_{h,e} -> V_e+H(A-ikG)^{-1}Bload(e)                     (S4)

in every full fixed exterior collar H^m, uniformly in e. If eta_W and eta_F
are the relative column errors just established, the error is bounded by
C[h^{3/2}+eta_W+eta_F+t_h], with eta_W,eta_F->0. Thus no absolute error
is multiplied by an uncontrolled resonant coefficient.

For a centrally symmetric full collar let E=Pi_ev H. Its j-th column is
gamma(c_{j,+}-c_{j,-})(P_{y_{j,+}}+P_{y_{j,-}})/2. Hence E!=0.
Writing M=A-ikG and g_*=lambda_min G, the linked source obeys

    integral_{S²}||E M^{-1}Bload(e)||² de
       =16pi² tr(E M^{-1}G M^{-*}E^*)
       >=16pi² g_* ||E||_{HS}²/||M||_op² >0.                  (S5)

There is a fixed physical direction e with limiting even-correction norm
at least sqrt(4pi g_*)||E||_{HS}/||M||_op. A fixed proper rotation Oe=d
then preserves the original k,d, unit amplitude and complete FF4 data.
The actual even full-collar correction has a positive lower bound and a
finite upper bound for all small h. The positive lower bound depends on
the selected imbalance; it is not uniform as the imbalance tends to zero.

For a complete legal wall Sigma in this collar the remaining residual is
the entire complex trace

    R_0=Tr_Sigma[V_e+H(A-ikG)^{-1}Bload(e)].

The actual trace differs from R_0 by the proved error in (S4). No wall has
been shown to make R_0 zero or small enough for a complete nonlinear
repair. P §11 gives the full real wall derivative and a quantitative
inverse/radius margin such a repair would require. This is a source-level
construction input, author-unverified, with the outer-root problem open.
