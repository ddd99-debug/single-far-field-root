# Proof and scope of the finite-j coupling probe

execution_backend: PHAROS. AUTHOR_UNVERIFIED. This is the complete
internal argument for S.md. No result here is promoted to the fact graph.
All intermediate calculations belong to this one candidate proposition.

## 1. Fixed sphere, real coercivity and the original matching entrance

Use a real orthonormal spherical-harmonic basis Y_lm on S^2. The outgoing
DtN eigenvalue on partial B_L is

    tau_l=k h_l^(1)'(kL)/h_l^(1)(kL).

It is finite for every real kL>0: the real spherical solutions j_l,y_l
have Wronskian j_l y_l'-j_l' y_l=1/z^2 and cannot vanish together.
The finite outgoing formula is

    h_l^(1)(z)=(-i)^(l+1) e^(iz)/z
           sum_(r=0)^l [(l+r)!/(r!(l-r)!)] (i/(2z))^r.       (1.1)

Here is a direct sign and operator-bound check, avoiding an assumption
of positivity for a physical Helmholtz inverse. Set W_l=z^2|h_l|^2.
The formula shows that W_l is an even real polynomial in 1/z with
constant term one and degree 2l. If f=z h_l, then
f''+[1-l(l+1)/z^2]f=0. Differentiating f conjugate(f) gives

    W_l'''+4[1-l(l+1)/z^2]W_l'+4l(l+1)W_l/z^3=0.

Substitution of sum A_m z^(-2m) determines all coefficients:

    A_0=1,
    A_m=[(2m-1)(l+m)(l-m+1)/(2m)] A_(m-1),  1<=m<=l.

Every coefficient is positive. Thus

    Re tau_l=-(1+sum m A_m(kL)^(-2m)/W_l(kL))/L,
    -(l+1)/L<=Re tau_l<=-1/L,
    Im tau_l=k/W_l(kL)>0,          Im tau_l<=k.              (1.2)

The second formula follows from the same Wronskian. Consequently T_k
is bounded H^(1/2)->H^(-1/2), its real part is real self-adjoint and
nonpositive, its imaginary part is real self-adjoint and positive, and
its bilinear transpose equals itself. The trace theorem and (1.2) give

    ||u||_H1^2<=q(u,u)<=C(k,L)||u||_H1^2.                   (1.3)

These statements apply on the fixed ambient H^1(Q) before restriction
to any V_j. In particular the constants know nothing about the unknown
wall. For an outgoing extension of a sphere trace, Green's identity
on the annulus to radius r followed by r->infinity gives

    Im<T_k gamma z,conjugate(gamma z)>
                  =eta ||F_z||_L2(S^2)^2,
    eta=k/(16 pi^2).                                       (1.4)

In (1.4) the displayed pairing is bilinear with the conjugate written
explicitly. Polarization gives the complete cross-Gram identity.
No angular mode is removed. The outgoing extension and its restriction
to Q^+\Q depend continuously on the H^(1/2) sphere trace. Its FF4 far
field is smooth, and each fixed C^s angular norm is bounded by that
trace norm. One way to see the last assertion without a high-mode
truncation is to use the exterior Green formula on a slightly larger
fixed sphere: its kernel exp(-ik theta.x) and every theta derivative
are bounded there, while both traces are controlled by the fixed
annulus solution operator. All constants depend only on the fixed
spheres and k.

For the actual matched pair, equality of far fields first gives equality
of the two scattered fields outside a ball. In a sphere expansion the
outgoing coefficients are constant multiples of the far-field
coefficients, so zero far field makes the solution zero there. Local
analyticity of constant-coefficient Helmholtz solutions continues this
equality over connected G_Dj. Since closure(B_j) is inside D_j, this
is a common fluid domain. Its full outer-wall trace for U_Bj is zero.
The difference of the material-zero extensions is consequently in
H_0^1(D_j\closure(B_j)), extended by zero. All components of this open
shell are kept. This also agrees with accepted ccec61f8b1a236b2's
full nested-field setting. If the difference were zero, U_Bj would
vanish on a nonempty open part of its connected fluid and hence
everywhere, inconsistent with p plus an outgoing field. Thus t_j>0.

In the complete shell w_j=U_Bj and L_k w_j=0. Testing the weak
Dirichlet equation by its conjugate gives
||grad w_j||_2^2=k^2||w_j||_2^2. Its real and imaginary parts are
independent. Otherwise a nonzero real linear combination would vanish
on the shell, making a constant phase multiple of U_Bj real on an
open fluid set. Unique continuation of its imaginary part would make
that true on the entire connected own exterior. But the imaginary
part of that multiple of exp(ik d.x) does not tend to zero along
sequences of exterior points tending to infinity, whereas the
scattered correction is O(1/|x|). This is a contradiction. Every real
linear combination h of these two shell eigenfunctions satisfies
q(h,h)=K||h||_2^2, since its outer-sphere trace is zero.

Zero extension and Green's formula, with the normal out of material,
give T_Dj=(partial_nu_Dj U_Dj)dS on the actual known wall and

    a(u_Dj,psi)=L_d(psi)-<T_Dj,psi>,      psi in H^1(Q).      (1.5)

The field u_Dj is in V_j. Formula (1.5) does not require psi to vanish
on D_j. Choose a fixed cutoff equal to one near B_R and zero near
partial Q when pairing the supported T_Dj with H^1(Q). Strong H1
convergence in (S1) then gives strong convergence of these source
functionals to T_0 and a uniform source norm. This uses continuity
H1->H^-1 of L_k, not convergence of pointwise conormal derivatives.

## 2. Full spectral window and complementary inverse

Work first with one j and suppress it. V is a closed subspace of H^1(Q):
it consists of zero extensions from the complete smooth fluid Q\B.
It is invariant under conjugation. On real V, q is a real positive
form with compact embedding into L2(Q). Applying the compact positive
operator defined by q(K_V u,v)=(u,v)_L2 yields the real q-eigenbasis
relative to L2. Equivalently, successive minimization of q on L2-unit
vectors orthogonal to earlier minimizers gives the same eigenvectors;
weak H1 and strong L2 compactness gives the minimizers, and variation
gives their weak eigen-equations. Compactness implies eigenvalues tend
to infinity and gives completeness by the spectral theorem for that
compact self-adjoint operator. The underlying L2 space is functions
zero in B; no density in all L2(Q) is presumed.

Let lambda_n^amb be the eigenvalues of the identical q form on full
H^1(Q). The min-max characterization compares subspaces and gives
lambda_n(V)>=lambda_n^amb. Hence

    m_j<=M=#{n:lambda_n^amb<=2K}<infinity,
    K=k^2+1.                                               (2.1)

All eigenvectors at the endpoint are included. The real eigenfunctions
phi_a for lambda_a<=2K are L2-orthonormal, and their q norms squared
equal lambda_a. Their span E and W=V intersect ker M are orthogonal
for both L2 and q. For h in W, expansion in the remaining COMPLETE
basis gives

    q(h,h)>=2K ||h||_2^2,
    Re a(h,conjugate(h))=q(h,h)-K||h||_2^2>=q(h,h)/2.        (2.2)

If the endpoint is absent the first inequality can be strict for
nonzero h; only the displayed non-strict estimate is used. Thus the
sesquilinear form a(h,conjugate(t)) on W is bounded and coercive.
The complex coercive-form theorem gives an inverse of q-norm at most
2. It acts on the ENTIRE W, including all higher angular, radial and
geometric modes. In particular there is no need to assume the full
Helmholtz inverse is uniformly bounded or that the varying domains
have a limiting inverse. Endpoint crossings can change m_j; (2.1),
(2.2) remain valid and do not require a continuous eigenbasis.

For clarity, the spectral equation is the real problem

    -Delta phi_a+phi_a=lambda_a phi_a in Q\closure(B),
    phi_a=0 on partial B,    partial_r phi_a=R_k gamma phi_a
                                            on partial Q. (2.3)

The statement concerns the weak formulation of (2.3), so no uniform
boundary regularity theorem on partial B is needed. The spectral
shift of physical relevance is lambda_a-K. Every zero or sufficiently
near-zero real reference direction, and all lower ones, lies in E.
More intrinsically any vector with small full weak residual and large
H1 norm must have a large E moment: solve its W equation using (2.2).
Thus the cutoff cannot silently discard a physical near-resonant
direction into an uncontrolled complementary inverse.

## 3. Lift construction, physical identification and full source terms

Use (2.2) to solve chi_a in W with
a(chi_a,h)=-a(phi_a,h) for all h in W, and set z_a=phi_a+chi_a.
For a coefficient vector x the q norm of sum x_a phi_a is at most
sqrt(2K)|x|. The boundedness of a and the complementary inverse give

    ||z x||_H1(Q)<=C|x|,       M(z x)=x.                    (3.1)

Likewise v_e in W solving a(v_e,h)=L_e(h) obeys
||v_e||_H1<=C, uniformly for e in S^2. The incident amplitude is one.
These constants precede any use of the actual physical response.

Because a is bilinearly symmetric and annihilates W against each
lift, defining Z_ab=a(z_b,z_a) gives Z=Z^t and

    a(z x,psi)=(Zx)^t M(psi),
    a(v_e,psi)=L_e(psi)-b(e)^t M(psi),
    b_a(e)=L_e(z_a),                      psi in V.         (3.2)

For the second equality decompose psi into its real-basis moment part
and W. Since a(v_e,z_a)=a(z_a,v_e)=0 and z_a-phi_a lies in W,

    a(v_e,phi_a)=-a(v_e,chi_a)=-L_e(chi_a),

which gives precisely b_a=L_e(phi_a)+L_e(chi_a). This pays the
background contribution to the modal load.

Testing (3.2) with compact fluid tests gives the volume equations (S6).
Testing with arbitrary traces near the outer sphere gives respectively
partial_r z=T_k gamma z and
partial_r v_e-T_k gamma v_e=(partial_r-T_k)p_e. Trace continuity
allows outgoing extension of z and extension of v_e as p_e plus its
outgoing scattered trace. The weak normal derivatives match at Q;
there is no delta source on its artificial boundary. The volume source
Phi Zx is deliberately retained all the way to Q. The lifted fields
need not be homogeneous on an interior collar of that sphere.

At the material wall they have zero trace. Green's formula across that
wall gives the complete identities

    L_k z x=R x-Phi Zx,
    L_k v_e=R^bg(e)+Phi b(e).                               (3.3)

Even if one does not invoke smooth conormal regularity, these formulas
define the weak conormal distributions. They are supported on the
original wall, as follows by testing separately away from it. They
equal the usual derivatives on smooth wall pieces. The fixed exterior
extension estimates and (3.1) give uniform local H1 bounds on Q^+.
Since ||Phi x||_L2(Q)=|x|, (3.3) gives uniform H^-1(Q^+) bounds on
R and R^bg. This estimate does not use uniform smoothness of B.

If Zx=0, then z x is a homogeneous outgoing Helmholtz field on the
complete connected exterior of B, with zero complete wall trace.
Its flux identity forces zero far field, sphere expansion forces zero
outside Q, and unique continuation forces zero throughout that
connected exterior. Its moments x are zero. Thus Z is invertible for
each j, including the empty-matrix convention when m_j=0. No bound
on this inverse has been deduced. The field v_e+z Z^-1 b(e) now solves
the full weak problem with the actual unit-plane boundary load by
(3.2). Its volume sources in (3.3) cancel. The same uniqueness
argument identifies it with U_B[e], including every fluid region.
This establishes (S5) as an actual-domain identity.

## 4. Same-column load, full Gram and mixed reciprocity

For any outgoing Helmholtz field z outside Q, the exterior Green
representation in FF4 convention is

    F_z(theta)=int_(partial Q)
       [z partial_r exp(-ik theta.x)-exp(-ik theta.x)partial_r z].
                                                               (4.1)

For our lift, partial_r z=T_k gamma z. Bilinear symmetry of T_k gives
F_za(-e)=L_e(z_a)=b_a(e). Its interior volume source was not discarded
in deriving this: (4.1) uses only the homogeneous exterior of Q.

Since bar(z_a)-phi_a lies in W, (3.2) gives
a(z x,conjugate(z x))=x^*Zx. The volume part of the left side is real,
so (1.4) gives, for every complex x,

    -Im(x^*Zx)=eta ||C x||_2^2.                             (4.2)

Polarization yields -(Z-Z^*)/(2i)=eta C^*C. As Z is symmetric,
its anti-Hermitian part has real entries, so G=C^*C is REAL symmetric.
This conclusion does not replace G by its diagonal. Nor does it prove
that C is injective: forced lifts can be nonradiating. Z's injectivity
was proved using its zero-source equation, not by assuming G>0.

It remains to keep the background in this calculation. For a smooth
angular density h let p_h=int exp(ik e.x)h(e)de and let v_h be its
constrained background solution in W. It has volume source Phi b(h),
but M(v_h)=0. The Hermitian flux of this source is zero:
Im int Phi b(h) conjugate(v_h)=0. The inner material boundary also
has zero flux. The large-radius incoming/outgoing expansion of p_h is

    p_h(r theta)=2pi/(ikr)
       [e^(ikr)h(theta)-e^(-ikr)h(-theta)]+O(r^-2).

It follows by stationary phase at e=theta and e=-theta; smooth h
suffices first, then density extends the resulting operator identity.
The full outgoing coefficient of v_h is
(2pi/(ik))[h+2i eta F^bg h]=(2pi/(ik))S^bg h.
Zero net flux therefore gives ||S^bg h||_2=||h||_2.
The kernel of F^bg is smooth: arbitrary direction derivatives of the
plane load are bounded on Q and the full complementary inverse is
bounded, followed by the fixed-sphere far-field map. Hence F^bg is
compact on angular L2. I+2i eta F^bg has Fredholm index zero; its
isometry and index imply surjectivity. S^bg is unitary.

For reciprocity, v_e,v_f both lie in W, so
L_e(v_f)=a(v_e,v_f)=L_f(v_e). Also L_e(p_f)=L_f(p_e): the T_k terms
cancel by symmetry and the remaining sphere Wronskian vanishes by
Green's identity for the two entire planes inside Q. Subtracting these
identities and using (4.1) for v_f-p_f proves
F^bg(-e;f)=F^bg(-f;e), which is the stated reciprocity.

The mixed identity is more informative than either positivity alone
or symmetry alone. Apply Green's second identity on B_r\closure(B)
to z_a and conjugate(v_e), with r>L. The complete inner wall has zero
traces. The volume terms from (S6) give

    int_(S_r) [partial_r z_a conjugate(v_e)
                        -z_a partial_r conjugate(v_e)]
     =-sum_b Z_ba int_Q phi_b conjugate(v_e)
                    -sum_b conjugate(b_b(e))int_Q z_a phi_b
     =-conjugate(b_a(e)).                                  (4.3)

All integrals include the entire fluid in Q. The first sum vanishes
by the REAL moment constraints; the second is the actual plane load.
For v_e=p_e+s_e^bg, the plane contribution on the left is -F_za(e)
by (4.1), and the outgoing/outgoing contribution tends to
2i eta int F_za conjugate(F^bg(.;e)). Thus (4.3) is exactly (S9).
It retains the full background interference and has the FF4 factor.

Integrating (S5)'s far fields against an angular incident density gives
(S10), because the modal load operator is C^t J. Writing D=Rev C
columnwise, one has D^*=C^t J and S^bg D=C by (S9). Thus the full
identity can also be written

    S_B=S^bg[I+2i eta D Z^-1 D^*],     D^*D=G.              (4.4)

The last equality uses the reality of G. Unitarity of the bracket
follows directly from Z=A-i eta G and the inverse identity
Z^-1-Z^(-*)=2i eta Z^-1 G Z^(-*) (or its equivalent reversed form).
This check shows why a passive model must retain BOTH the original
load and the mixed background relation. An independently chosen
complex vector b would not establish (4.4).

## 5. The actual known field and complete matching

Restore j, set e=d, and use the definitions in S.md. beta_j=M_j(u_Dj)
is bounded by ||u_Dj||_2. Since u_Dj lies in V_j, (1.5) and (3.2) give

    <T_Dj,z_ja>=L_d(z_ja)-a(u_Dj,z_ja)
               =b_ja-(Z_j beta_j)_a=f_ja.                 (5.1)

This is a mixed evaluation against the actual outer-wall source, not
an independent choice of modal load. All f_j are uniformly bounded
because T_Dj is bounded as an H1 functional and z_j is bounded.

The field g_j=v_j-u_Dj+z_j beta_j has zero moments. Its H1 norm is
bounded by the previously paid constants and (S1). Equations (1.5)
and (3.2) give the complete weak identity

    a(g_j,psi)=<T_Dj,psi>-f_j^t M_j(psi),    psi in V_j.     (5.2)

In particular g_j is the FULL complementary solution to the source
T_Dj restricted to W_j; it is not obtained by deleting a background
component along a radiating column. Subtracting (S5) and u_Dj yields

    w_j=g_j+z_j c_j,       c_j=alpha_j-beta_j,
    Z_j c_j=b_j-Z_j beta_j=f_j.                            (5.3)

Both g_j and z_j c_j are outgoing outside Q. w_j is zero on the full
exterior of D_j under exact matching. Hence their complete far fields
satisfy C_j c_j=-H_j, where H_j is exactly the expression in (S11).
Conversely if a coefficient c solves both equations in (S11), the
field v_j+z_j(c+beta_j) is the actual inner response by (3.2), and its
far field equals that of the actual D_j. Thus the two equations really
encode the actual matching condition after a uniformly controlled
elimination; they are not a claim that arbitrary matrices realize it.

The two shell phases from Section 1 also survive this compression at
each finite j. If a real linear combination h of Re w_j and Im w_j
has M_j(h)=0, it lies in W_j. Equations (2.2) and
q(h,h)=K||h||_2^2 then force h=0. Independence of the original phases
shows that M_j is injective on their two-dimensional real span.
Consequently m_j>=2 and Re c_j,Im c_j are independent. This proves
(S11a), while allowing their relative sizes to degenerate in a limit.

Since b_j^t x=(C_j x)(-d) and Z_j is symmetric, (5.1) gives the first
formula of (S12). Evaluating the complete unshifted matching field at
-d gives its second formula. Applying (4.2) to c_j and using (5.3)
and C_j c_j=-H_j gives its third. Replacing that matching equation by
C_j c_j=0 would throw away a uniformly bounded field that can be
order one and can lie precisely in range C_j. No such step is valid.

## 6. Residual at order 1/t_j and all ambient reaction tests

Combining (5.2),(5.3) proves (S13) for every psi in V_j. If psi_j is
H1-bounded and weakly convergent, strong convergence of the source
functionals in Section 1 and weak convergence of the tests give

    <T_Dj,psi_j> -> <T_0,psi>.

No rate is claimed for either term a(g_j,psi_j) or
f_j^t M_j(psi_j) separately. The individual bases may vary, and even
the dimension may change. This proves the a29 residual identity anew
from finite-j equations without using a29's unverified relaxation
theorem as a predecessor.

Apply L_k to the EXACT fields, keeping all terms in (3.3):

    L_k g_j=R_j^bg+R_j beta_j-T_Dj+Phi_j(b_j-Z_j beta_j)
           =R_j^g+Phi_j f_j,
    L_k w_j=R_j^g+Phi_j f_j+R_j c_j-Phi_j Z_j c_j
           =R_j^g+R_j c_j.                                (6.1)

All sources in (6.1) are ambient distributions. In particular R_j^g
is uniformly bounded in H^-1(Q^+) because g_j has the uniform local
H1 bound and f_j has the uniform Euclidean bound. Its support lies
on the two actual walls. Formula (S14) follows, with no restriction
to a limiting energy domain and no assertion that the reaction is
only a capacitary measure times the field.

One further sign check locates what radiation measures. If S is a
compactly supported source for L_k z=S and z is outgoing, then
z=-Phi_k*S, since L_k Phi_k=-delta. Its FF4 far field is
-<S,exp(-ik theta.x)>. Therefore

    C_ja(theta)=-<R_ja,exp(-ik theta.x)>
                 +sum_b (Z_j)_ba int_Q phi_jb exp(-ik theta.x).
                                                               (6.2)

Formula (6.2) shows explicitly why the imaginary Gram of the lifts
does not by itself estimate an unweighted material-wall reaction.
At the actual coefficient c_j the added volume term is Phi_j f_j;
it cancels the background's volume term in (6.1). It is not discarded.
On admissible psi in V_j the B_j reactions annihilate the test and
<L_k w_j,psi>=-<T_Dj,psi>, in agreement with the sign in (S13).
On fixed ambient tests crossing an effective barrier these reactions
need not vanish. Thus the same finite-j construction links the
amplified admissible residual and the complete barrier reaction, while
preserving the distinction between their test spaces.

## 7. Quantitative consequences in an unbounded branch

Because M_j(w_j)=c_j and the phi_ja are L2-orthonormal, |c_j|<=t_j.
Conversely (3.1),(5.3) give t_j<=C|c_j|+C, with constants determined
only by the fixed data and the known-side bound. If t_j->infinity,
y_j=c_j/t_j has liminf|y_j|>=1/C>0 and |y_j|<=1.
All f_j,H_j are uniformly bounded, and (S11) yields

    Z_j y_j=f_j/t_j,
    C_j y_j=-H_j/t_j.                                      (7.1)

The exact Gram identity gives the t_j^-2 imaginary energy in (S15).
Also ||G_j y_j||<=||C_j|| ||C_j y_j||<=C/t_j, hence

    ||A_j y_j||=||Z_j y_j+i eta G_j y_j||<=C/t_j.

No minimum singular value of C_j, G_j or Z_j occurs in these bounds.
The number of potentially relevant directions is uniformly bounded
by M, even when the B_j geometry degenerates. The norms of the
normalized wall sources R_j y_j are uniformly bounded as well, but
(7.1) gives no small bound on their fixed ambient tests. That would
be an additional geometric/source assertion.

These are necessary conditions for an unbounded actual matched
branch. They do not assert that such a branch exists. They also do
not yield an o(1/t_j) bound for the amplified residual in (S13): its
right side can tend to the nonzero original known-side source.

## 8. Exact reciprocal/passive diagnostics, with the background retained

### 8A. An explicit two-phase example on the full channel space

Let H:L2-coordinates C^2 -> L2(S^2) have the real even orthonormal columns

    h_1(theta)=1/sqrt(4pi),
    h_2(theta)=sqrt(5/(4pi)) P_2(d.theta),
    P_2(t)=(3t^2-1)/2.

They are fixed after the original d is specified, and both h_a(-d)
are nonzero. Define, for each eps>0,

    C_eps=eps H,       A_0=diag(0,eta),
    M_0=A_0-i eta I,  Z_eps=eps^2 M_0,
    b_eps(e)=eps (h_1(-e),h_2(-e))^t,
    S^bg=I,           F^bg=0.                              (8.1)

Every loss is determined by the same columns:
-Im_H Z_eps=eta C_eps^* C_eps=eta eps^2 I.
The matrix tuning is real symmetric; the load is exactly column
evaluation at the original plane direction, not a free complex vector.
Because the columns are real and even, (S^bg)^*C_eps=Rev C_eps.
All other angular channels remain present and unchanged. Attach, if
desired, a real infinite complementary block with eigenvalues 2K+n
(n>=1); its shifted Helmholtz real part is K+n>0. The two modal
reference eigenvalues K+eps^2(A_0)_aa are below 2K for small eps.
Thus a positive full complement and a complete finite spectral window
do not obstruct this model. This is an abstract block form, not H1 of
an obstacle domain.

At the SAME fixed unit plane d,

    alpha_eps=eps^-1 M_0^-1 h(-d),
    C_eps alpha_eps=H M_0^-1 h(-d)=:f_*(.;d).               (8.2)

Its internal norm diverges exactly as 1/eps. The first modal coefficient
is i h_1(-d)/(eta eps), and the second is
(1+i)h_2(-d)/(2eta eps). Their real and imaginary vectors are independent.
The full target scattering operator

    S_*=I+2i eta H M_0^-1 H^*

is unitary: on the two modes its eigenvalues are respectively -1 and i,
and on the infinite orthogonal complement it is the identity. Its
far-field kernel H M_0^-1 H^* is reciprocal because both h_a are even.
For every eps the full outgoing operator from (S10) is exactly S_*.
The background difference at the specified plane is -f_*, so the
modal correction cancels that COMPLETE difference, not zero.

Each of these finite-harmonic far fields has an actual outgoing
Helmholtz extension outside Q. For a harmonic coefficient f_lm, use
(k i^(l+1)/(4pi)) f_lm h_l^(1)(kr)Y_lm(theta). Its asymptotic
coefficient is precisely f_lm/(4pi). Thus p plus the scattered fields
in (8.2) agree on the entire exterior of Q, with both Cauchy traces,
for every eps. This is exact equality, but only for this abstract
source/channel model. No complete second Dirichlet wall is supplied.

### 8B. The target can even be a prescribed actual known-side operator

The limitation is not tied to choosing the finite-rank target in 8A.
Let S_*=I+2i eta F_* be the full scattering operator of ANY fixed
legal known obstacle contained in Q. Its far-field kernel F_* is
smooth; its unitarity and reciprocity follow by the same Green
arguments as Section 4 with no moment constraints. Its one measured
column is still only
the original p_d column; other columns are mathematical auxiliary
objects in this diagnostic. Reciprocity is equivalent to

    Rev S_* Rev=S_*^*,

so C_*=S_* Rev is an antiunitary involution. Its fixed space is a real
Hilbert space whose complexification is all angular L2. Choose two
smooth orthonormal vectors h_a fixed by C_*; equivalently

    S_* Rev h_a=h_a.                                        (8.3)

They can be chosen with h_1(-d),h_2(-d) real-linearly independent.
Here is an explicit
existence argument respecting outgoing realizability of their far
fields. Start with finite spherical-harmonic vectors f. The real and
imaginary fixed parts (f+C_*f)/2 and (f-C_*f)/(2i) lie in the fixed
space, and their complex span is dense. These parts are smooth and
have outgoing extensions outside Q: Rev f is finite harmonic and
(S_*-I)Rev f is the far field of a physical Herglotz response. Conjugate
antipodal reflection also preserves fixed-sphere outgoing realizability
by the sphere harmonic formula. To check real evaluation rank two,
suppose instead that all these fixed parts at s=-d lie in one real
line exp(i theta)R (including the possible zero range). Decomposing
every finite harmonic f into its two fixed parts would give

    (C_* f)(s)=exp(2i theta) conjugate(f(s)).

Finite harmonic approximation in C^infinity extends this to every
smooth f, since S_*-I has a smooth kernel. Choose smooth f_n supported
near -s, with f_n(-s)=1, f_n(s)=0 and ||f_n||_2->0. Then
(C_*f_n)(s)=conjugate(f_n(-s))+((S_*-I)Rev f_n)(s)->1, while the
displayed right side is zero. This is impossible. Choose two fixed
parts with independent evaluations; real Gram-Schmidt preserves
that independence because inner products of fixed vectors are real.
These operations preserve outgoing realizability and smoothness.

Let H have these columns, choose real numbers a_1,a_2, and define

    rho_a=sqrt(a_a^2+eta^2),
    tau_a=(a_a-i eta)/rho_a,       |tau_a|=1,
    Tau=diag(tau_a),   M=diag(a_a-i eta),
    C_eps=eps H Tau,             Z_eps=eps^2 M,
    S^bg=S_*+H(Tau^2-I)(Rev H)^*.                            (8.4)

The incoming vectors Rev h_a are orthonormal, and S_* sends them to h_a.
Thus S^bg changes only these two unitary channel phases and is itself
unitary. Its added kernel is a sum of multiples of
h_a(theta)h_a(-e), so it is reciprocal. Directly on the two channels,

    (S^bg)^* C_eps=eps (Rev H) conjugate(Tau)=Rev C_eps,
    -Im_H Z_eps=eta eps^2 I=eta C_eps^*C_eps.               (8.5)

The actual linked model input is still
b_eps(e)_a=eps tau_a h_a(-e). At the fixed original d,

    alpha_eps,a=eps^-1 h_a(-d)/rho_a.                      (8.6)

It diverges, with no independent complex load or damping chosen.
Its real and imaginary vectors are independent by the evaluation
choice, since division by the positive real rho_a preserves rank.
Moreover tau_a^2/(a_a-i eta)=1/(a_a+i eta), while
tau_a^2-1=-2i eta/(a_a+i eta). These two identities prove exactly

    S^bg+2i eta C_eps Z_eps^-1 C_eps^t J=S_*              (8.7)

on the ENTIRE angular space, for every eps. The background is fixed
as eps varies and has the full, nonzero interference required by the
mixed identity. The exterior field for the single original plane is
therefore precisely the chosen known-side exterior field; all of its
outgoing Cauchy data are retained. Background exterior fields are
realized as p plus the corresponding outgoing traces, using the
realizability of h_a just proved.

Even fixing the complete physical target column therefore does not
let these channel identities alone force bounded internal response.
The background in (8.4) has NOT been proved to be the actual constrained
background on any legal B_eps. The moments, the source supports and
the two complete zero walls of Sections 2-6 are not realized by this
model. In particular (8.7) is not an original equal-data obstacle pair.
This is precisely the additional equality-of-data interface left open,
not an assertion that the physical target can be attached to an
arbitrary reciprocal matrix by geometric synthesis.

## 9. What was gained and what remains unpaid

There are two distinct direct attempts at closure in this probe.

First, a uniform inverse on the full physical Helmholtz space cannot
be inferred from finite-j uniqueness. Sections 1-3 instead obtain a
uniform FULL complementary inverse, an entire uniformly finite window,
and actual source identities. This attempt succeeds as a reduction;
it leaves Z_j^-1, without assuming its desired bound.

Second, the additional identities b=C(-d), -Im Z=eta C^*C and
(S^bg)^*C=Rev C might conceivably bound the physical matched response.
Sections 5-7 add the complete target difference, exact outer-wall load,
and amplified residual. Sections 8A-8B show that the channel identities,
including exact equality to a prescribed physical target at infinity,
remain compatible with inverse-leakage response in an abstract model.
This rules out that purely passive/reciprocal inference. It does not
test away the actual common-domain and wall-supported-source
conditions: those are the first remaining physical input.

For an original pair those conditions are all on the same B_j,D_j:
u_Dj is zero in D_j and belongs to V_j, f_j=<T_Dj,z_j>, g_j is the
uniform complementary solution of the actual T_Dj, and the complete
source is (6.1). An abstract prescribed target exterior is insufficient
to establish these. An independent bound or incompatibility must use
that information, rather than introduce a free load, a free loss,
zero radiation for the correction, or a prescribed limit barrier
without its finite-j realization.

The exact downstream consumer of a bounded joint coefficient estimate
would be ||w_j||_H1<=C(1+|c_j|) from (5.3), excluding the divergent
a29 alternative. A fixed off-core source estimate could instead be
consumed through (6.1). Neither estimate is proved here. The bounded
alternative and the general original-CB uniqueness question remain
open. This one bounded probe ends after publication and its round
report, as the current TASK.md requires.
