# C2 — signed finite-interaction boundary realization

AUTHOR CANDIDATE ONLY. No native submission. Absolute stop 2026-10-13T03:33:50.871359Z.

## First saved formula (2026-10-13T03:12 UTC)

Let the actual complete original sources be mu_j=q_j delta_Gamma_j,
q_j=partial_nu_j U_j, and let w_j be U_j extended by zero through D_j.
Then h=w_1-w_2 has compact support, Lh=mu_1-mu_2, and, with
Phi_k(x)=exp(ik|x|)/(4 pi |x|),

    Q(h):=integral (|grad h|^2-k^2|h|^2)
         =<mu_1-mu_2, Re(Phi_k)*(mu_1-mu_2)>
         =2 Re integral_Gamma_1 conjugate(q_1)w_2.       (C2.1)

The exact actual radiation matrix is

    H_ij=k^2/(16 pi^2) integral_S2(1-d.omega)
                 conjugate(A_i(omega)) A_j(omega)
        =(Fwd/2) [[1,1],[1,1]]_ij, A_1=A_2=-F.          (C2.2)

Thus the relative source has no positive radiation reserve. Formula
(C2.1) retains the real cross term on all hidden common-fluid interfaces;
it is a Helmholtz energy, not a positive norm. These are checked starting
identities from A29 Sections 2,3,7, not new facts.

The calculation to follow concerns the actual compatible finite-region
solution relation, with its entire Dirichlet eigenspace retained. The
unpaid arrow is a signed upper estimate for the complete multiplier load
or negative budget against E_s/2+E_D/k. No such estimate is claimed yet.

## 1. Explicit complementary tests on the actual filled region

In this section O is the actual bounded filled region G_j\closure(E),
including every bounded common-fluid component on this side. Suppose it
is nonempty. The actual restriction u belongs to H_0^1(O) and satisfies
Au=k^2u for the variational Dirichlet Laplacian A. These assertions and
the full spectral construction are supplied at the exact local scope by
accepted cebbd3205314890e, proof Section 4; A29 Section 13 gives the
same direct filled-region argument for distinct general CB pairs. The
following algebra requires only bounded O and this eigenfield property.

Let Pi project onto the ENTIRE E=ker(A-k^2), Q=I-Pi, and
R=(k^2-A)^(-1)Q. Inner products are conjugate-linear in the first entry.
Take a real C^2 multiplier phi on a neighborhood of closure(O), with
bounded derivatives. Multiplication preserves H_0^1(O), and

    f_phi=L(phi u)=(Delta phi)u+2 grad phi.grad u in L^2(O).

Thus phi u belongs to D(A), and self-adjointness gives Pi f_phi=0,
including every resonant mode. There is an explicit normalized solution:

    z_phi=R f_phi=Q(phi u),   Lz_phi=f_phi, Pi z_phi=0.  (C2.3)

This proves existence without an infimum or an inverse at resonance.
It retains Pi(phi u); deleting that projection would change the normal
response and normalization. The field-dependent source is admissible as
a mathematical test, not a new illumination or a modified original field.

## 2. Exact signed Green cross term

For two REAL multipliers phi,psi, put J=Im(conjugate(u)grad u). The weak
equation for u and the fact that phi u,psi u belong to H_0^1 give

    <f_phi,R f_psi>=<L(phi u),psi u>
       =-integral |u|^2 grad phi.grad psi
        -2i integral psi grad phi.J.                    (C2.4)

Proof: expand a(phi u,psi u), where
a(v,w)=integral(grad conjugate(v).grad w-k^2 conjugate(v)w).
Subtract a(u,phi psi u)=0. What remains is
integral |u|^2 grad phi.grad psi
+integral psi grad phi.(conjugate(u)grad u-u grad conjugate(u)),
which is the negative of (C2.4). Since div J=0 weakly and u has zero
trace, integral grad(phi psi).J=0; hence the off-diagonal imaginary
term is antisymmetric, as required for a Hermitian resolvent.

For a finite REAL family phi_a, define real matrices

    D_ab=integral |u|^2 grad phi_a.grad phi_b,
    C_ab=integral phi_b grad phi_a.J,   C_ab=-C_ba.

Then its full, signed Schur/Green block is exactly

    S_ab=<f_phi_a,R f_phi_b>=-D_ab-2i C_ab.              (C2.5)

For complex coefficients c the value is c^*S c. The term -2iC is
retained: positivity of D alone gives no sign for all complex c.
For a single real multiplier the imaginary integral is zero and
<f_phi,R f_phi>=-integral |u|^2|grad phi|^2. This diagonal statement
does not justify deleting mixed actual phases.

## 3. Paid, gap-free estimates and the whole conormal response

Set o_phi=(sup_O phi-inf_O phi)/2 and
g_phi=||grad phi||_infinity. Since Q(cu)=0 for every constant c,

    ||z_phi|| <= o_phi ||u||,
    ||grad z_phi||^2 = k^2||z_phi||^2
                           +integral |u|^2|grad phi|^2
                    <=(k^2 o_phi^2+g_phi^2)||u||^2.    (C2.6)

To obtain the equality, the E and Q parts of phi u are orthogonal in
both L^2 and the Dirichlet gradient form, and
||grad(phi u)||^2-k^2||phi u||^2=integral |u|^2|grad phi|^2.
Also

    ||f_phi|| <= (||Delta phi||_infinity+2k g_phi)||u||. (C2.7)

These bounds have no reduced spectral-gap denominator. They concern
this explicit commutator-source class; they do not improve the generic
resolvent estimate for arbitrary forcing.

The ENTIRE outward conormal functional is

    N_phi(eta)=integral [f_phi eta+grad z_phi.grad eta
                                      -k^2 z_phi eta], (C2.8)

on H^1(O)/H_0^1(O). It is bounded by C_phi ||u|| ||eta||_H1, with

    C_phi=||Delta phi||_infinity+2k g_phi
              +(k^2 o_phi^2+g_phi^2)^(1/2)+k^2 o_phi.  (C2.9)

No smoothness of the entire filled boundary is assumed. On a smooth
patch where the normal derivatives exist,

    partial_n z_phi=phi partial_n u
                              -partial_n Pi(phi u).    (C2.10)

Thus even this explicit zero-Dirichlet correction has a complete wall
source. In distributions on ambient space,

    L(z_phi extended by zero)=1_O f_phi-N_phi.          (C2.11)

All singular/full-boundary response is carried by (C2.8); it is not
restricted to the support of grad phi.

## 4. Complete finite interaction as an actual boundary Schur form

Fix one sphere S_R enclosing both original obstacles, the entire collar,
and the support of all derivatives of a legal real multiplier (V,a).
Near S_R and beyond it V=d,a=0. Put Omega_j=B_R\closure(D_j),
g=U_j|S_R and t=partial_R U_j|S_R. The actual pair has the SAME g,t.
Write delta_R=d.nu_R, C_R=d_T.grad_S, and

    M=2sym DV+(a-div V)I,
    W=k^2(div V-a)-Delta a/2.

The whole finite interaction, including every original wall and the
collar, is the sesquilinear form

    B_j(U,Vtest)=integral_Omega_j
       [grad conjugate(U).M grad Vtest+W conjugate(U)Vtest]
       +integral_Gamma_j(V.nu_j)conjugate(q_U)q_Vtest.

For its diagonal the divergence identity of the complete stress current
gives the following explicit boundary realization:

    B_j(U_j,U_j)=Q_d(g,t),
    Q_d(g,t)=integral_S_R delta_R
                   [|t|^2+k^2|g|^2-|grad_S g|^2]
                    +2 Re integral_S_R conjugate(t) C_R g.
                                                               (C2.12)

Proof: on the own inner wall, the fluid normal is -nu_j, so its current
flux is -(V.nu_j)|q_j|^2. Moving this term to the left yields B_j.
On S_R the flux is
2 Re[conjugate(t)(delta_R t+C_R g)]
+delta_R(k^2|g|^2-|t|^2-|grad_S g|^2), proving (C2.12).
No union-domain boundary or equality in hidden fluid was used. Polarizing
this calculation proves the sesquilinear identity as well.

Let Lambda be the outgoing exterior sphere DtN operator and retain the
COMPLETE coefficient-one plane source b_p=(partial_R-Lambda)p. Thus
t=Lambda g+b_p. In boundary duality put

    A_R=k^2 delta_R+div_S(delta_R grad_S),
    H_R=A_R+Lambda^* delta_R Lambda
                         +Lambda^* C_R+C_R^* Lambda.

Substituting t, without discarding mixed terms, yields

    Q_d(g,Lambda g+b_p)
      =<g,H_R g>
         +2 Re<b_p,(delta_R Lambda+C_R)g>
         +<b_p,delta_R b_p>.                           (C2.13)

This is an evaluated Schur form, not the definition of a desired
infimum. All traces here are the actual smooth traces. The multiplier
delta_R changes sign and vanishes on a great circle; no inverse of
delta_R or positive-boundary-block assertion is made.

For the actual accepted collar,

    C(s)=P_s+integral_Omega_s B(U),
    L_j(s)=Q_d(g,Lambda g+b_p)-C(s).                    (C2.14)

Consequently the strict-loss target is exactly Q_d(g,Lambda g+b_p)
>=-E_D/k on the ACTUAL common Cauchy relation. Source conservation
gives Q_d=-Fwd instead. The boundary calculation makes the new signed
estimate to be paid explicit; it does not derive that estimate from
the same conservation identity.

## 5. Every resonance and its mixed boundary contribution

The admissible (g,t) in (C2.12)--(C2.14) are restricted to both actual
own-domain Cauchy relations, not arbitrary densities. The following
reconstruction makes that restriction explicit at real Dirichlet
resonances. On each smooth Omega_j let A_j be its Dirichlet Laplacian,
E_j=ker(A_j-k^2), Pi_j its full projector, and let R_j^plus denote
(A_j-k^2)^(-1) on E_j^perp. This sign convention differs from R in
Sections 1--3. Let H_j g be the Laplace-harmonic lift with inner value
zero and outer value g. Exact compatibility is Pi_j H_j g=0. Then

    P_j g=H_j g+k^2 R_j^plus H_j g,
    U_j=P_j g+sum_r a_(j,r)e_(j,r),
    t=T_j g+C_j a_j,   T_j g=partial_R P_j g,            (C2.15)

where {e_(j,r)} is a basis of the ENTIRE E_j and C_j maps its coefficients
to their outer normal traces. C_j is injective by zero-Cauchy extension
and unique continuation on the connected own domain. Thus G_j=C_j^*C_j
is positive definite and the actual coefficients are

    a_j=G_j^(-1)C_j^*(Lambda g+b_p-T_j g),
    (I-C_jG_j^(-1)C_j^*)(Lambda g+b_p-T_jg)=0.          (C2.16)

When E_j is zero the formulas have empty blocks. This construction does
not assume that E_j is zero, and every source-dependent resonant
coefficient in (C2.16) is retained.

There is a concrete cross-term computation for the COMPLETE anisotropic
finite interaction, beyond merely writing an inverse Gram matrix.
Since e_(j,r) has outer Dirichlet trace zero, polarizing (C2.12) gives

    B_j(P_jg,E_j a)=<delta_R T_jg+C_Rg,C_j a>,
    B_j(E_j a,E_j a)=<C_j a,delta_R C_j a>.             (C2.17)

Here E_j a denotes the eigenfunction combination, not a projector. Hence

    B_j(U_j,U_j)=Q_d(g,T_j g)
       +2 Re<delta_R T_jg+C_Rg,C_jG_j^(-1)C_j^*
                                      (Lambda g+b_p-T_jg)>
       +<C_jG_j^(-1)C_j^*(Lambda g+b_p-T_jg),
          delta_R C_jG_j^(-1)C_j^*(Lambda g+b_p-T_jg)>.
                                                               (C2.18)

On the actual compatibility relation (C2.16), (C2.18) equals (C2.13).
In particular its resonance block is C_j^* delta_R C_j, which is
SIGNED, and its mixed term carries the ORIGINAL b_p explicitly. Neither
block can be dropped because a real Dirichlet energy vanishes on E_j.
The remaining finite load follows by subtracting the actual full C(s),
not by deleting a common positive collar and counting it again.

## 6. C1's COMPACT residual: exact signed reduction, no convexity assumption

This section responds to main's 03:16 concentration instruction. It uses
C1's explicit joined cylinder, whose Sections 1--4 have been exposed and
checked in C2/REVIEW.md. That check is not native verification. Write

    X_0=d+V(y), X_infty=X_0+C(x), a=a(x),
    B=2sym D_yV, H=2sym DC+(a-div C)I,
    A=B+H, w=k^2(div C-a)-Delta a/2,
    h_0=X_0.nu_j, c=C.nu_j, Z_j=G_j\closure(Omega_s).

C and a have fixed compact support. B has a zero d row/column and
transverse eigenvalues +/-2r_V. C1's exact compact remainder is

    K_j=int_Zj grad bar U_j (A_--B_-)grad U_j+w_-|U_j|^2
        -int_Omega_s grad_y bar s (B_-)grad_y s
        +int_Gamma_j [(h_0+c)_--(h_0)_-]|q_j|^2.       (C2.19)

For a scalar, x_-=max(-x,0); for a matrix it is the spectral negative
part. No assertion that v^*A_-v is convex in A is used.

Use A_-=(|A|-A)/2, B_-=(|B|-B)/2, and their scalar counterparts.
The compact stress identity for the SAME C,a and actual U_j is

    int_Gj [grad bar U_j H grad U_j+w|U_j|^2]
                       +int_Gamma_j c|q_j|^2=0.       (C2.20)

It holds because the complete current is compactly supported. Separating
the collar in (C2.20) and substituting in (C2.19) gives the evaluated
signed residual

    2K_j = C(s)-P_s-2 int_Omega_s r_V|grad_y s|^2
         +int_Zj [grad bar U_j (|A|-|B|)grad U_j
                                                  +|w||U_j|^2]
         +int_Gamma_j (|h_0+c|-|h_0|)|q_j|^2.          (C2.21)

Every collar, plane and full-wall term is retained. This is an exact
identity, not an upper bound. It makes explicit which compact ABSOLUTE
strain and wall change must pay for the connection. Combining it with
C1.9 cancels only the terms that actually cancel and yields

    2N_infty,j = Fwd+C(s)-P_s
         +int_Zj [grad bar U_j |A|grad U_j+|w||U_j|^2]
         +int_Gamma_j |X_infty.nu_j| |q_j|^2.           (C2.22)

This independently checks C1's Fwd/2 and the removed-collar sign.
Equation (C2.22) still requires a NEW upper bound for its actual absolute
form; using its signed conservation counterpart again would be circular.

There is a precise noncommuting expansion for the only matrix difference
in (C2.21). For epsilon>0 one may start with the integrals over
[epsilon,epsilon^(-1)] and then take limits. The spectral identity
|A|=(2/pi)int_0^infty A^2(A^2+t^2I)^(-1)dt gives

    |A|-|B|=(2/pi)int_0^infty t^2
       (B^2+t^2I)^(-1)(BH+HB+H^2)(A^2+t^2I)^(-1)dt.  (C2.23)

The integral converges in finite-dimensional operator norm, including
zero strain modes. It follows by subtracting the two integrals and using
the resolvent identity; the factor order is fixed as displayed. Although
the integrand is not manifestly Hermitian, the resolvent identity makes
it the difference of two Hermitian matrices. BH+HB is a retained signed
cross term. Replacing BH+HB+H^2 by H^2 would be an unsupported operation.

For completeness, an elementary PAID estimate is

    ||A_--B_-||_F <= ||H||_F,
    |||A|-|B|||_F <= ||H||_F.                           (C2.24)

To prove it, use orthonormal eigenbases v_r,w_s of A,B. For either scalar
1-Lipschitz function f(lambda)=lambda_- or |lambda|,
||f(A)-f(B)||_F^2=sum_rs |f(alpha_r)-f(beta_s)|^2
|<v_r,w_s>|^2 <=sum_rs |alpha_r-beta_s|^2|<v_r,w_s>|^2
=||A-B||_F^2. This is a finite-dimensional Hilbert--Schmidt estimate,
not operator convexity. In particular a genuine finite upper bound is

    K_j <=int_Zj [||H||_F |grad U_j|^2+w_-|U_j|^2]
       +int_Gamma_j |C.nu_j||q_j|^2
       -int_Omega_s grad_y bar s B_- grad_y s.          (C2.25)

The bound is on the original field and entire original wall. No estimate
yet makes its positive compact costs small compared with E_s/2+E_D/k.

## 7. Explicit compact Green kernel with the original plane mixed term

Equation (C2.19) can also be evaluated directly as a boundary source
quadratic. This is useful because it displays all plane/source mixed
terms before any estimate. Keep the actual complete q_j, for which
U_j=p-S_jq_j. Put

    P(z)=(grad p(z),p(z)),
    T(z,x)=(grad_z Phi_k(z-x),Phi_k(z-x)),
    D_C(z)=diag(A_-(z)-B_-(z),w_-(z)), z in Z_j.

D_C has fixed compact support. Define its explicit Green quantities

    c_C,j=int_Zj P(z)^*D_C(z)P(z) dz,
    ell_C,j(x)=int_Zj T(z,x)^*D_C(z)P(z) dz,
    K_C,j(x,y)=int_Zj T(z,x)^*D_C(z)T(z,y) dz.          (C2.26)

The kernels are understood in the weak quadratic-form sense at coincident
sheet points, not as bounded pointwise kernels. For smooth physical q_j,
their integrals are finite: single-layer gradients have the usual locally
integrable 1/|z-x|^2 kernel, whose surface integral is at most logarithmic
in distance to a smooth sheet, and a compact volume integral of its
square is finite. Away from sheets everything is smooth. This also
justifies the expansion by integrable regularization and passage to the
limit, retaining own-side traces.

The removed-collar term contributes the explicitly negative kernel

    K_col,j(x,y)=int_Omega_s
       grad_y conjugate(Phi_k(z-x)) B_-(z)
                                  grad_y Phi_k(z-y) dz,

where B_- acts on the transverse plane. Its original plane derivative
is zero since grad_y p=0. Write
m_j(x)=(h_0(x)+c(x))_--(h_0(x))_- and let M_m be multiplication by m_j
on the COMPLETE Gamma_j. Then (C2.19) becomes

    K_j=c_C,j-2 Re<q_j,ell_C,j>
              +<q_j,(K_C,j-K_col,j+M_m)q_j>.          (C2.27)

The scalar coefficient is concretely
c_C,j=int_Zj [k^2 d.(A_--B_-).d+w_-], because |p|=1.
The linear term ell_C,j in (C2.27) is the original coefficient-one plane
interaction. It has NOT been replaced by zero using equal far fields.
The matrix difference and K_C,j are signed; all mixed terms are kept.

Equations (C2.15)--(C2.16), or the full actual zero-extension layer
relations S_jq_j=p THROUGHOUT D_j and on Gamma_j, U_j=p-S_jq_j on G_j,
q_j=partial_nu_j U_j, together with the equal complete far fields and
actual cross traces, are retained before evaluating (C2.27). The mere
Dirichlet layer equation on Gamma_j alone is not substituted at an
interior resonance.
No boundary density here is a free optimizer. On the actual finite joint
field space of accepted cebb Section 9, choose its real basis Psi_a and
the source coefficient c_p=Gsrc^(-1)g_p from that section. Substitution
q_j=sum_a(c_p)_a partial_nu_j Psi_(j,a) evaluates every term of (C2.27)
at that same original source. This does not replace the full filled
eigenspace by the smaller joint space or delete any resonant response.

Thus C1's remaining inequality is now an explicit signed boundary Green
comparison with its source cross term (C2.27), not an unspecified infimum.
The first unpaid arrow is a quantitative bound for this ACTUAL source
quadratic (equivalently the absolute form in C2.21), sufficient to pay
the right side of C1.10. No such bound has been proved in this draft.

## 8. Source-specific evaluation of the explicit field-dependent test

The tests of Sections 1--3 can be evaluated further against the actual
outgoing derivative v=(d.grad-ik)u. Retaining the entire Pi gives

    Im N_phi(conjugate(v))=Im<v,f_phi>=0
                               for every REAL phi.    (C2.28)

Here is a weak calculation which does not silently delete an irregular
filled boundary. Extend u by zero to R^3. It belongs to H^1, and its
current J=Im(bar u grad u) extended by zero is distributionally divergence
free: test the weak eigen-equation with rho u for real smooth rho.
The distributional curl identity is

    partial_d J_i-partial_i J_d
                         =2 Im(partial_d bar u partial_i u).

It follows by H^1 approximation; the products of first derivatives are
locally L^1. Therefore

    Im<d.grad u,f_phi>
       =-int Delta phi J_d
          +int partial_i phi(partial_d J_i-partial_i J_d)
       =-int grad(partial_d phi).J=0.

The gauge term has zero pairing because <u,f_phi>=0. This proves
(C2.28) with all boundary response encoded in the conormal functional.
On smooth boundary pieces the same statement is the reality of
int phi(d.n)|partial_n u|^2; that expression is not used to discard
any remaining boundary distribution.

Thus the negative diagonal Green value (C2.4) is a REAL complementary
cost and cannot be counted as a negative imaginary source payment.
A complex multiplier i phi changes the imaginary pairing, but its entire
conormal source changes by iN_phi at the same time. No free repair results.

For the particular local transfer in accepted cebb, add phi u to its
field correction w. The added forcing f_phi has zero full resonant
projection; f_0 is unchanged and the normalized nonzero-trace lift ell
is unchanged. On the selected smooth patch w=hq, with h real, and
partial_n(phi u)=phi q. Green's identity then gives

    Im<v+w+phi u, f+f_phi>=Im<v+w,f>.                    (C2.29)

Indeed the change is Im<v,f_phi> plus the imaginary boundary term
int conjugate(w)partial_n(phi u), and the self term
<phi u,L(phi u)> is real. The first vanishes by (C2.28); the boundary
term is real because h and phi are real and w is zero on the other
boundary portions. This retains the complete resonant source and all
boundary output. Formula (C2.29) is a limitation of this explicit
commutator correction class, not a statement that every field-dependent
boundary test or every compact connection fails.

## 9. An explicitly diagonalized mixed block and final remaining estimate

There is a concrete all-three-direction specialization of (C2.4), useful
for detecting a sign error in any subsequent complex test. Let

    m_u=int_O |u|^2,
    ell_u=int_O (x-o) cross J,
    Omega_ab=int_O [(x_a-o_a)J_b-(x_b-o_b)J_a].

The coordinate commutator gives Pi(partial_a u)=0 for every a, and

    <partial_a u,R partial_b u>
                      =(-m_u delta_ab+i Omega_ab)/4.   (C2.30)

Indeed use phi=x_a-o_a,psi=x_b-o_b in (C2.4), f_phi=2partial_a u,
and int[(x_b-o_b)J_a+(x_a-o_a)J_b]=0 from div J=0. The three eigenvalues
of the Hermitian matrix in (C2.30) are exactly

    -(m_u+|ell_u|)/4,  -m_u/4,  (|ell_u|-m_u)/4.       (C2.31)

The angular vector is independent of o because int J=0, itself a
consequence of <u,partial_a u>=0. Its paid elementary bound is
|ell_u|<=k R_O m_u if |x-o|<=R_O on O. This is not a uniform comparison
with the original radiative E_D. Choosing a complex eigenvector of this
3-by-3 Hermitian matrix gives an explicit field-dependent test and the
displayed exact value; it changes neither the actual u nor the incident
wave. All diagonal directional values are negative, while their mixed
complex form need not be. This is why (C2.30) retains the angular current.

The complete candidate comprises (C2.3)--(C2.31) and the targeted C1
check. The actual compact residual has been evaluated into the signed
matrix integral (C2.23) and full Green source form (C2.27); existence and
bounds for a distinct explicit test class are paid in (C2.3),(C2.6)--(C2.9).
Its original-source imaginary consumer is evaluated in (C2.28)--(C2.29).
No step proves the needed compact source upper estimate. In particular,
neither finite boundary norms nor the small axial truncation term of C1
controls (C2.27) by the strict loss E_s/2+E_D/k. General N, X, CB and SC
uniqueness remain unproved by this candidate. No native fact was submitted.
