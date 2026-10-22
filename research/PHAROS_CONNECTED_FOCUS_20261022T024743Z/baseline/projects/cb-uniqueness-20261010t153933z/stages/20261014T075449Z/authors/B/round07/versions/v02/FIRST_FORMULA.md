# B07 first complete source/own-response formula

Author stage11r2b, activation 20261014T075449Z, round07. PHAROS.
AUTHOR_UNVERIFIED. Zero native submissions; this is an internal part of
the whole comparison, not an accepted predecessor.

Keep the original coefficient-one plane p(x)=exp(ik d.x), both complete
walls Gamma_i, material-outward normals nu_i, connected own exteriors
G_i, actual U_i=p+s_i and q_i=partial_nu_i U_i. Their FF4 fields agree.
Let E be the unbounded common exterior, o the specified endpoint,
c=exp(ik d.o), gamma_k=k/(16 pi^2). Center all far fields at o.
The outgoing Dirichlet map K_i and material-normal DtN Lambda_i are
the actual exterior maps, with no single-layer inverse. Let

  g_b=chi_R psi_b, f_i,b=g_b|Gamma_i,
  Z_i,b=K_i f_i,b, B_i,b=FF4_o(Z_i,b), D_b=B_1,b-B_2,b.

Here psi_0,psi_1 are precisely the real entire tests of B06: their
Herglotz densities are 3 theta_1/(4 pi i k) and
-15 theta_1 theta_z/(4 pi k^2). Thus psi_0=xi_1+O(|x-o|^3),
psi_1=z xi_1+O(|x-o|^4). Every g_b and f_i,b is real.

## Exact signed two-test identity

Bilinear outgoing Green symmetry gives integral f Lambda_i h =
integral h Lambda_i f. Since q_i=partial_nu_i p-Lambda_i(p|Gamma_i),

  P_i,b := integral_Gamma_i f_i,b q_i
    = integral_Gamma_i [f_i,b partial_nu_i p-p Lambda_i f_i,b]
    = c B_i,b(-d).                                      (1)

Subtract the TWO obstacles before taking norms. With
P_b=P_1,b-P_2,b and F the common centered scattered far field,

  P_b=c D_b(-d),
  conjugate(P_b)=conjugate(c) D_b(d)
                       -2 i gamma_k integral_S2 conjugate(F)D_b. (2)

The second line is the complete sesquilinear Green pairing of Z_i,b
with U_i on its own exterior, subtracted afterwards. In particular

  conjugate(c)D_b(d)-c conjugate(D_b(-d))
                       =2 i gamma_k <F,D_b>.             (3)

The real two-test/two-physical-phase matrix is therefore exactly

 M_(b,R)=1/2{cD_b(-d)+conjugate(c)D_b(d)-2i gamma_k<F,D_b>},
 M_(b,I)=1/(2i){cD_b(-d)-conjugate(c)D_b(d)+2i gamma_k<F,D_b>}.

It equals (Re P_b,Im P_b), not four independent endpoint rows. Its
determinant is Im(conjugate(P_0)P_1). No real part of a physical field
has been declared outgoing.

To display the complementary own-wall response, put
Z_i,b^c=K_i((1-chi_R)psi_b|Gamma_i) and D_b^c=FF4_o(Z_1,b^c-Z_2,b^c).
The complete original-source difference annihilates every entire psi_b,
so (2) for the complementary data gives exactly

  cD_b^c(-d)=-P_b,
  conjugate(c)D_b^c(d)-2i gamma_k<F,D_b^c>=-conjugate(P_b). (4)

Neither D_b^c=-D_b as whole angular functions nor equality of the two
full exterior Green kernels is asserted. Only the stated two linear
functionals are canceled by (4).

## Full radiation matrix, including the unchanged incident column

For all four columns indexed (i,b), keep

  Q_(ib,jc)=gamma_k <B_i,b,B_j,c>_(S2).

It is a full Hermitian Gram matrix; both cross-wall blocks remain.
Its diagonal own-wall blocks are integral f_i,b J_i f_i,c, where
Lambda_i=H_i+iJ_i, H_i,J_i real symmetric and J_i>=0. Adjoin the
unchanged outgoing column K_i(p|Gamma_i)=-s_i. Its common far field
is -F, so its whole joint block is

 gamma_k [[ ||F||^2, -<F,B_j,c> ],
          [ -<B_i,b,F>, <B_i,b,B_j,c> ]].                 (5)

The common column is duplicated identically if both obstacles are
listed. Its difference is zero; this does not make any D_b zero.
The difference-first two-test Gram is
gamma_k (<D_b,D_c>)_(b,c), with every cross-wall term paid. Its
pairing with the plane column is exactly the last term of (2).

## A distinct mixed pairing that is globally legitimate

Let h_b=L g_b, L=Delta+k^2, and put

  Y_i,b=1_Gi (Z_i,b-g_b),
  t_i,b=Lambda_i f_i,b-partial_nu_i g_b,
  T_i,b=t_i,b delta_Gamma_i-1_Gi h_b.

The trace of Z_i,b-g_b is zero on the WHOLE own wall. Thus Y_i,b is
globally H1 locally, is outgoing, and L Y_i,b=T_i,b distributionally.
This avoids multiplying discontinuous zero extensions on crossing
walls. The complete compact source work, for any indices, is

 C_(ib,jc)=integral_Gamma_j conjugate(Y_i,b) t_j,c
                      -integral_Gj conjugate(Y_i,b) h_c. (6)

All traces are ordinary H1 traces and the volume load is compact.
Global Green on a large ball gives

 C_(ib,jc)-conjugate(C_(jc,ib))
                         =2i gamma_k <B_i,b,B_j,c>.      (7)

For i=j the surface term in (6) vanishes by its own zero trace.
For i!=j it is the ACTUAL cross-wall value, not zero. On the common
fluid it uses Z_i,b-g_b; inside the i-th material its zero value is
only the defined mathematical extension. In particular the volume
term includes E and every bounded common-fluid component H. Formula
(7) is an exact different mixed-response relation, to be evaluated
further in the whole proof. It supplies no sign for the Hermitian part.

Original-source testing remains exact: for w=U_1^0-U_2^0 and
S=q_1 delta_Gamma_1-q_2 delta_Gamma_2, Lw=S with compact w, and

  <S,Y_1,b-Y_2,b>_bilinear
                =<T_1,b-T_2,b,w>_bilinear.              (8)

Every real phase of w has the same formula. This retains the actual
hidden-fluid values. The next calculation must decide whether (8),
(7), and the complete p column constrain the two B06 compensating
radiation channels independently of their existing cancellation.

Signs checked from L Phi_k=-delta and the own-fluid inner normal -nu.
Analytic map/regularity inputs are the single-obstacle clauses proved
in accepted edce6d1507222d53; hidden-fluid accounting uses accepted
4cd51a75ed22d09d only at its general compact-relative-field scope.
