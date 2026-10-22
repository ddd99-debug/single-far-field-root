# Complete independent reconstruction of a30 finite-j source theorem

execution_backend: PHAROS. stage11r2b, 2026-10-22 UTC. ADVICE_ONLY / AUTHOR_UNVERIFIED. Outcome (i): no carrying gap found after independently reconstructing the entire frozen theorem, including all spatial source identities and both diagnostics. This is not verifier acceptance. No fact_submit or verifier was called. Frozen source GM 406a122bd52a9ad9 and its complete native binding are retained. S.md is unchanged; P.md is the new full independent proof. No actual counterpair, inner-response bound, or general-CB theorem is claimed.

---

## Complete file: S.md

# Finite-j source, radiation and background coupling on the actual domain

execution_backend: PHAROS. Worker stage11a, continuation round30.
Status: AUTHOR_UNVERIFIED. One bounded U1 proof probe. No fact_submit is
authorized by the current TASK.md. The results below are one integrated
author argument, not accepted facts or a general uniqueness theorem.

## Setting

Fix k>0 and d in S^2 before choosing obstacles, and p(x)=exp(ik d.x)
with coefficient one. A legal CB obstacle is a nonempty bounded open
material with path-connected material, connected complete smooth embedded
one-sided boundary, and connected own exterior. U_C=p+s_C is its actual
sound-soft total field; u_C is its material-zero extension. The FF4
normalization is s_C(r theta)=exp(ikr)F_C(theta)/(4 pi r)+O(r^-2).

Let Q=B_L and Q^+=B_(2L). Consider actual distinct legal pairs satisfying

    closure(B_j) compactly contained in D_j compactly contained in B_R,
    R<L,   F_Bj=F_Dj on all S^2,
    D_j=Psi_j(A),  Psi_j -> Id in C^infinity,
    u_Dj -> u_0=u_A strongly in H^1(Q).                       (S1)

Here A is a fixed smooth legal reference and Psi_j is the identity near
partial Q. No uniform geometry, topology type, separation, capacity or
response bound is assumed for B_j. In the original oblate application,
accepted fact f0504a2b98a31670 parts 0/2/4 supplies the known-side and
strict-nesting entrance at its exact reference hypotheses. This packet
assumes (S1); it does not extend that accepted fact's hypotheses.

Write L_k=Delta+k^2, T_Dj=L_k u_Dj, w_j=u_Bj-u_Dj, and t_j=||w_j||_L2(Q).
Under exact matching w_j is the zero extension of an element of
H_0^1(D_j\closure(B_j)), and t_j>0. All hidden fluid is retained. The
full nested-field identification is also present in accepted fact
ccec61f8b1a236b2. The elementary entrance is explained again in P.md.
Moreover ||grad w_j||_2^2=k^2 t_j^2, and its real and imaginary parts
are independent real shell eigenfunctions. No lower bound on their
relative sizes is assumed.

Let T_k be the full outgoing sphere DtN, with radial outward normal.
Let R_k=(T_k+T_k^*)/2 and I_k=(T_k-T_k^*)/(2i), where the adjoint uses
surface L2 duality. On a sphere R_k and I_k are real self-adjoint
operators, and T_k is symmetric for bilinear duality. All integrals
below without conjugates are complex bilinear. Define

    V_j={v in H^1(Q;C): v=0 a.e. on B_j},
    a(u,v)=int_Q(grad u.grad v-k^2 uv)-<T_k gamma u,gamma v>,
    L_e(v)=<(partial_r-T_k)exp(ik e.x),gamma v>,
    q(u,v)=int_Q(grad u.grad conjugate(v)+u conjugate(v))
                         -<R_k gamma u,gamma v>.             (S2)

q is Hermitian and is the complexification of one real form. In (S2)
the boundary pairings for a and L_e are bilinear, whereas that for q
is sesquilinear. Put K=k^2+1. Source pairings <T,v> below are bilinear.
For sources supported near the material, a fixed cutoff inside Q
defines their action on H^1(Q). Complete ambient source norms are
H^-1(Q^+), tested on H_0^1(Q^+), after outgoing extension past Q.

## Candidate proposition

**1. An entire, uniformly finite real spectral window.** q is equivalent
to the H^1(Q) norm, with q(v,v)>=||v||_H1(Q)^2. On the real space V_j
take the complete L2 eigenbasis of q. Retain EVERY eigenfunction whose
eigenvalue lambda satisfies lambda<=2K, including all multiplicities:

    q(phi_ja,v)=lambda_ja int_Q phi_ja conjugate(v),
    int_Q phi_ja phi_jb=delta_ab,      a=1,...,m_j.

Let E_j be their span, M_j(v)_a=int_Q phi_ja v, and
W_j=V_j intersect ker M_j. There is a fixed M with m_j<=M. On W_j,

    Re a(v,conjugate(v)) >= q(v,v)/2.                         (S3)

Thus the FULL complementary operator has an inverse of norm at most 2
in the q-energy norm. This does not assert a uniform inverse on V_j.
The window contains every real reference direction near lambda=K;
it also retains lower negative-shift directions needed for (S3).
No spectral-continuity or simplicity assumption is made.

**2. Actual lifts and the original-load background.** For each finite j
define z_ja in phi_ja+W_j and v_je in W_j by

    a(z_ja,h)=0,                 h in W_j,
    a(v_je,h)=L_e(h),            h in W_j.                    (S4)

Let Z_j, the column field map z_j, and the vector b_j(e) be

    (Z_j)_ab=a(z_jb,z_ja),   z_j c=sum_a c_a z_ja,
    b_ja(e)=L_e(z_ja).

Then Z_j is complex symmetric and invertible, and the actual response is

    u_Bj[e]=v_je+z_j alpha_j(e),   Z_j alpha_j(e)=b_j(e).      (S5)

All the lifts and v_je have uniform H1 bounds, in operator norm for the
lifts and uniformly in e. These bounds depend on k,L (and the fixed
incident amplitude), not on an unknown response or inverse leakage.
The physical field in (S5) is identified by its full weak equation and
outgoing condition; the matrix is not assumed to represent an obstacle.

More precisely, writing Phi_j c=sum_a c_a phi_ja on Q and zero outside,
the outgoing extensions satisfy in their actual fluid

    -L_k z_j c=Phi_j Z_j c,       L_k v_je=Phi_j b_j(e),      (S6)

with zero trace on the complete original B_j wall. At partial Q the
lifts satisfy the outgoing DtN condition, and v_je satisfies the
original affine plane condition. There is no artificial sphere source.
Their COMPLETE material-zero-extension sources are

    L_k z_j c=R_j c-Phi_j Z_j c,
    L_k v_je=R_j^bg(e)+Phi_j b_j(e),                         (S7)

where R_ja=(partial_nu_Bj z_ja)dS_(partial B_j) and
R_j^bg(e)=(partial_nu_Bj v_je)dS_(partial B_j), interpreted as weak
conormal distributions. Both are uniformly bounded in H^-1(Q^+).
Thus the volume terms cancel at precisely the solution of (S5).

**3. Radiation, the linked plane load, and mixed background reciprocity.**
Let C_j:C^m_j -> L2(S^2) have as columns the complete FF4 far fields of
the outgoing z_ja. Put eta=k/(16 pi^2) and G_j=C_j^*C_j. Then

    b_ja(e)=(C_j e_a)(-e),
    Z_j=A_j-i eta G_j,    A_j=Re Z_j real symmetric,
    G_j real symmetric positive semidefinite.               (S8)

All cross terms are retained. No positive lower bound on G_j is claimed,
and it need not be invertible. Point evaluation in (S8) is of the actual
smooth far field, not of an arbitrary L2 representative.

The background v_je defines a smooth far-field kernel F_j^bg(theta;e)
for v_je-exp(ik e.x), and its integral operator on angular L2. Write

    S_j^bg=I+2i eta F_j^bg,
    (Jg)(theta)=g(-theta),   (Rev g)(theta)=conjugate(g(-theta)).

S_j^bg is unitary and its kernel is reciprocal:
F_j^bg(theta;e)=F_j^bg(-e;-theta). Its exact mixed identity is

    (S_j^bg)^* C_j=Rev C_j,                                  (S9)
    (C_j e_a)(e)-2i eta int_S2 (C_j e_a)(theta)
                      conjugate(F_j^bg(theta;e)) dtheta
                     =conjugate((C_j e_a)(-e)).

Here Rev C_j means columnwise application of the antiunitary Rev. These
all-direction mathematical tests prove reciprocity; the matched data
used in this packet remain only the originally fixed direction d.
For completeness the full scattering operator identity is

    S_Bj=S_j^bg+2i eta C_j Z_j^-1 C_j^t J.                  (S10)

C_j^t is the bilinear transpose: C_j^t g has components int C_ja g.

**4. Matching keeps the full background and the actual known source.**
In the following formulas e=d, v_j=v_jd, b_j=b_j(d). Define

    beta_j=M_j(u_Dj),
    g_j=v_j-u_Dj+z_j beta_j in W_j,
    f_j=b_j-Z_j beta_j,    c_j=alpha_j(d)-beta_j.

g_j is a uniformly bounded H1 field and extends as an outgoing field
outside Q. It retains the complete background difference from u_Dj.
Let H_j be its full FF4 far field. Then, on this SAME geometry,

    f_ja=<T_Dj,z_ja>,       Z_j c_j=f_j,
    w_j=g_j+z_j c_j,        C_j c_j=-H_j,                    (S11)
    H_j=F_j^bg(.;d)-F_Dj(.;d)+C_j beta_j.

The last equality in (S11) is equality of complete angular functions.
The finite-dimensional reduction retains both actual phases:

    m_j>=2,   rank_R[Re c_j,Im c_j]=2.                      (S11a)

This rank assertion has no uniform quantitative lower bound.
Equivalently C_j alpha_j=F_Dj-F_j^bg. There is no reason for the
resonant correction itself to have zero radiation.
In addition to the vector original-load identity, its mixed tests give

    f_j^t x=(C_j x)(-d)-beta_j^t Z_j x,
    b_j^t alpha_j=(F_Dj-F_j^bg)(-d),
    Im(c_j^* f_j)=-eta ||H_j||_2^2.                         (S12)

Every quantity beta_j,g_j,f_j,H_j is bounded by fixed data from (S1)
and the construction above. Such a bound is not claimed for c_j.

**5. The complete amplified residual and barrier reaction.** For every
psi in V_j, without any recovery-rate assumption,

    t_j a(w_j/t_j,psi)
          =a(g_j,psi)+f_j^t M_j(psi)=<T_Dj,psi>.             (S13)

For any H1-bounded admissible tests psi_j weakly converging to psi,
the right side tends to <T_0,psi>, T_0=L_k u_0. This is a finite-j
resolution of the amplified residual, with its original source retained.

Define the COMPLETE residual wall source

    R_j^g=R_j^bg(d)+R_j beta_j-T_Dj
         =L_k g_j-Phi_j f_j.

It is supported on the actual walls partial B_j union partial D_j and
has a uniform H^-1(Q^+) bound. The exact unweighted source identity is

    L_k(w_j/t_j)=R_j^g/t_j+R_j(c_j/t_j).                    (S14)

It applies to all H_0^1(Q^+) tests, including tests outside a limiting
capacitary energy domain. It keeps the possible complete barrier reaction.
Radiation C_j monitors R_j-Phi_j Z_j, not R_j alone; the volume term
cannot be deleted before using Z_j c_j=f_j.

If t_j -> infinity and y_j=c_j/t_j, then constants independent of j give

    |c_j|<=t_j<=C|c_j|+C,       liminf |y_j|>0,
    Z_j y_j=f_j/t_j,           C_j y_j=-H_j/t_j,
    ||C_j y_j||_2<=C/t_j,
    -Im(y_j^* Z_j y_j)=eta ||H_j||_2^2/t_j^2,
    ||A_j y_j||<=C/t_j.                                     (S15)

Thus a diverging response must inhabit a uniformly finite, genuinely
weakly radiating space, with the precise affine cancellation (S11),
mixed source law (S12), and complete wall reaction (S14). This is
stronger than the leading trapped-mode equation alone. It is not an
independent upper bound for t_j or an exclusion of the a29 barrier model.

**6. Limitation of standard reciprocal/passive closure.** There is an
explicit two-mode model on the FULL angular Hilbert space L2(S^2) with
an everywhere positive complementary block, linked load (S8), exact
mixed background reciprocity (S9), real symmetric tuning, complete
unitary target data, and full background cancellation for the same
fixed unit-plane input, while its internal coefficients grow as 1/eps.
It even has two independent real phase directions. Its formula and all
identities are proved in P.md, Section 8.

This is an ABSTRACT PASSIVE-MATRIX diagnostic. Its angular fields have
actual outgoing Helmholtz extensions outside Q, so their complete
exterior Cauchy data agree. No legal obstacles, Dirichlet walls,
common finite-j domain or actual wall-supported T_D are constructed
by that diagnostic. It refutes an inference from the specified channel
identities to a response bound. It does not refute an estimate using
additional original nested-geometry information, or the CB target.
Section 8B also gives the same channel diagnostic with any prescribed
actual known-side scattering operator as its exact target, including
two independent real phase directions. Its background remains abstract.

## First unpaid arrow and consumer

The exact remaining actual-pair equation is (S11), together with the
wall-supported, common-domain origin of f_j,g_j in (S6),(S7),(S13),(S14).
To rule out the unbounded alternative, one needs an independent
geometric/source estimate forbidding the simultaneous realization of
these objects with |c_j| -> infinity, or controlling R_j y_j on the
fixed off-core tests needed by the original source consumer. A lower
radiation bound divided by its own unknown minimum leakage is not such
an estimate. Neither scalar positivity nor (S8),(S9) supplies it.

For example, a separately proved uniform bound on the solution c_j of
the actual joint equations Z_j c_j=f_j and C_j c_j=-H_j would give an
H1 response bound through (S11). This is only the precise consumer,
not a proposed theorem: its missing input is exposed by the diagnostic.
Further bounded-response source exclusion would still be needed to
close general N. No automatic next direction is begun after this packet.

---

## Complete file: P.md

# Independent reconstruction of the complete a30 finite-j theorem

execution_backend: PHAROS. Reader/author of this reconstruction: stage11r2b.
Date: 2026-10-22 UTC. Status: INDEPENDENT_RECONSTRUCTION / AUTHOR_UNVERIFIED.
No fact_submit or verifier call is authorized or made.

The statement in S.md is a byte-identical copy of a30's frozen statement.
This proof is a new, complete reconstruction of that statement, including
both diagnostics. Its purpose is to check the entire argument and its scope.
It does not adopt the author's self-audit, a29, or n27 as a mathematical
predecessor. The audit conclusion remains advice, not a fact-graph verdict.

All notation below has the meaning defined in S.md. We use \(\nu_B\)
pointing out of material into fluid; \(\partial_r\) on the enclosing sphere
points away from the center. Boundary pairings are bilinear unless a
conjugate is displayed. Norms on angular space use ordinary area.

**1. Fixed-sphere estimates and the complete nested entrance.**

Put \(Q=B_L\), \(Q^+=B_{2L}\), \(K=k^2+1\), and
\(\eta=k/(16\pi^2)\). For a real orthonormal spherical harmonic \(Y_{\ell m}\),
the outgoing radial multiplier is
\[
 \tau_\ell=k\frac{h_\ell^{(1)\prime}(kL)}{h_\ell^{(1)}(kL)}.
 \tag{R1}
\]
The denominator is nonzero on the positive real axis. Indeed the real
solutions \(j_\ell,y_\ell\) have Wronskian \(1/z^2\), so cannot vanish
simultaneously. Their outgoing combination has the finite expression
\[
 h_\ell^{(1)}(z)=(-i)^{\ell+1}\frac{e^{iz}}z
 \sum_{r=0}^{\ell}\frac{(\ell+r)!}{r!(\ell-r)!}
                         \left(\frac{i}{2z}\right)^r.
 \tag{R2}
\]
This expression can also be checked by substitution in the spherical
radial equation and its leading outgoing asymptotic. Thus it is not a
truncated approximation to the DtN map.

Here is a direct check of the sign needed in the proof. With
\(f=zh_\ell^{(1)}(z)\), \(W_\ell=f\bar f\) on the real axis, and
\(n=\ell(\ell+1)\), the equation \(f''+(1-n/z^2)f=0\) gives
\[
 W_\ell'''+4(1-n/z^2)W_\ell'+4nW_\ell/z^3=0.
\]
Expression (R2) makes \(W_\ell\) an even polynomial in \(z^{-1}\)
with constant coefficient one and degree \(2\ell\). Substitution gives
\[
 W_\ell(z)=\sum_{r=0}^{\ell}A_r z^{-2r},\quad A_0=1,\qquad
 A_r=\frac{(2r-1)(\ell+r)(\ell-r+1)}{2r}A_{r-1}>0.
 \tag{R3}
\]
The logarithmic derivative of \(|h_\ell|\), and then the Wronskian,
give respectively
\[
 \operatorname{Re}\tau_\ell
 =-\frac1L\left(1+
    \frac{\sum_r r A_r(kL)^{-2r}}{W_\ell(kL)}\right),\qquad
 \operatorname{Im}\tau_\ell=\frac{k}{W_\ell(kL)}.
 \tag{R4}
\]
Hence
\[
 -(\ell+1)/L\le\operatorname{Re}\tau_\ell\le-1/L,\qquad
 0<\operatorname{Im}\tau_\ell\le k.
\]
These bounds show that the full \(T_k\) maps \(H^{1/2}(\partial Q)\)
to \(H^{-1/2}(\partial Q)\). In this real harmonic basis its real
and imaginary parts are real self-adjoint diagonal operators; its
bilinear transpose is itself. In particular, on the fixed ambient
space \(H^1(Q)\),
\[
 \|v\|_{H^1}^2\le q(v,v)\le C\|v\|_{H^1}^2,\qquad
 |a(u,v)|\le C_a\|u\|_q\|v\|_q.
 \tag{R5}
\]
The constants here depend only on \(k,L\).

The outgoing extension of a sphere trace has a uniform \(H^1\) bound
on \(Q^+\setminus Q\). For completeness this need not use an inverse
on the unknown obstacle. For each radial mode and \(r\ge L\), (R3) gives
\[
 \left|\frac{h_\ell^{(1)}(kr)}{h_\ell^{(1)}(kL)}\right|
 \le L/r.
\]
Thus its annular \(L^2\) norm is controlled by the \(L^2\) norm of its
trace on \(\partial Q\). On finite harmonic sums Green's identity on
the annulus gives
\[
 \int|\nabla v|^2
 =k^2\int|v|^2+
   \operatorname{Re}\int_{\partial B_{2L}}\partial_rv\,\bar v
   -\operatorname{Re}\int_{\partial B_L}T_k\gamma v\,\overline{\gamma v}.
\]
The first boundary term is nonpositive by (R4) at radius \(2L\).
The last is bounded by the squared \(H^{1/2}\) trace norm. Apply the
same bound to differences of finite sums to obtain the complete
extension by convergence in \(H^1\). This proves the required
fixed-sphere bound with no angular truncation.

For an outgoing field with this trace, exterior Green representation
gives its FF4 far field as
\[
 F_z(\theta)=\int_{\partial Q}
 \{z\,\partial_r e^{-ik\theta\cdot x}
                   -e^{-ik\theta\cdot x}\partial_rz\}.
 \tag{R6}
\]
The expression is interpreted in trace duality. Its angular derivatives
of every fixed order are bounded by the \(H^{1/2}\) trace norm, since
the plane kernels are smooth on this fixed sphere and
\(\partial_rz=T_k\gamma z\). No evaluation functional on arbitrary
angular \(L^2\) is being used. The outgoing asymptotic in the flux
identity gives
\[
 \operatorname{Im}\langle T_k\gamma z,\overline{\gamma z}\rangle
       =\eta\|F_z\|_2^2.
 \tag{R7}
\]
Indeed \(\partial_r z\,\bar z\), integrated over a large sphere, has
imaginary limit \(k\|F_z\|_2^2/(16\pi^2)\). Polarization retains every
mixed term.

Now use the actual matched nested pair of (S1). Equal far fields
make the outgoing difference zero outside a ball: its full outgoing
sphere expansion has every coefficient zero. Unique continuation for
the constant-coefficient Helmholtz equation extends equality over the
connected \(G_{D_j}\). Nesting makes that a common fluid region.
The inner total field is therefore zero on the entire outer wall.
Its difference from the outer material-zero field is the zero
extension of an element of
\(H_0^1(D_j\setminus\overline B_j)\), on every shell component.
This is also the exact nested entrance stated in accepted fact
\(\texttt{ccec61f8b1a236b2}\); no later boundary-control conclusion
of that fact is needed here.

The shell is nonempty. If \(w_j=0\), the inner total field vanishes
on a nonempty open subset of its connected exterior and hence on the
whole exterior, contradicting its plane-plus-outgoing behavior.
Thus \(t_j>0\). Testing its shell equation gives
\[
 \|\nabla w_j\|_2^2=k^2t_j^2.
 \tag{R8}
\]
If its two real phases were dependent, a constant phase rotation of
\(U_{B_j}\) would have imaginary part zero on this open shell.
That real Helmholtz solution would vanish throughout \(G_{B_j}\).
Along sequences \(x=rd\) with \(r\to\infty\), the imaginary part of
the rotated unit plane takes a fixed nonzero value, while the outgoing
scattered part tends to zero. This contradiction proves independence.
Every real linear combination \(h\) of these shell phases has zero
sphere trace and \(q(h,h)=K\|h\|_2^2\).

For a material-zero extension the distributional sign is
\[
 L_ku_D=(\partial_{\nu_D}U_D)\,dS_{\partial D}=T_D.
 \tag{R9}
\]
It follows by integrating twice on the fluid, whose inner normal is
\(-\nu_D\); the zero wall trace deletes the term containing the
test's normal derivative. The full weak identity on \(Q\) is
\[
 a(u_{D_j},\psi)=L_d(\psi)-\langle T_{D_j},\psi\rangle
                    \quad(\psi\in H^1(Q)).
 \tag{R10}
\]
All these sources are supported in \(B_R\). Choose a fixed cutoff
equal to one near \(\overline B_R\) and zero near \(\partial Q\).
Applied to \(\psi\), it defines their actions on \(H^1(Q)\).
The continuity \(L_k:H^1\to H^{-1}\) and (S1) prove strong
convergence of these functionals to \(T_0\), as well as a uniform
bound. Their ambient \(H^{-1}(Q^+)\) norms are bounded too, by the
fixed outgoing extension estimate and the fixed incident plane.
No pointwise convergence of wall derivatives is needed.

**2. The entire real window and its full complement.**

For one \(j\), write \(V=V_j\). It is a closed, conjugation-invariant
subspace of \(H^1(Q)\). Its \(L^2\) closure is the functions zero
in \(B_j\), since compactly supported smooth functions in the
fluid are dense in that \(L^2\) space. Define on real \(V\) the
compact self-adjoint positive operator \(K_V\) by
\[
 q(K_Vu,v)=\int_Q uv.
\]
Compactness follows from the compact \(H^1(Q)\to L^2(Q)\)
embedding and bounded Riesz inverse for \(q\). Its kernel is zero.
The compact self-adjoint spectral theorem therefore supplies a
complete real \(L^2\)-orthonormal \(q\)-eigenbasis with positive
eigenvalues increasing to infinity. This concerns the full \(V\);
it does not require density of \(V\) in all \(L^2(Q)\).

By min-max, each \(n\)-dimensional trial subspace of \(V\) is a
trial subspace of ambient \(H^1(Q)\), so
\(\lambda_n(V)\ge\lambda_n(H^1(Q),q)\).
Consequently the number of all eigenvalues at most \(2K\), counting
multiplicity and the endpoint, is at most the fixed finite ambient
count \(M\). Let \(E\) consist of all these eigenvectors and let
\(W=V\cap\ker M_j\). Realness of the basis makes \(W\) invariant under
conjugation. The complete complementary expansion gives
\[
 q(h,h)\ge2K\|h\|_2^2,\qquad
 \operatorname{Re}a(h,\bar h)=q(h,h)-K\|h\|_2^2
                                      \ge\tfrac12q(h,h)
                  \quad(h\in W).
 \tag{R11}
\]
The sesquilinear form \(a(h,\bar v)\) on \(W\) is bounded and
coercive. The coercive-form inverse has norm at most two with
the \(q\) norm and its dual. This inverts the whole \(W\). There
is no inverse estimate for the entire physical space \(V\).

No eigenvalue continuity in \(j\), simplicity, or fixed dimension
is used. In particular it would be invalid to replace \(E\) by
only eigenvectors very close to \(K\); all the lower eigenvalues
are needed to retain (R11). The physical sphere condition of a
real reference eigenfunction is
\(\partial_r\phi=R_k\gamma\phi\), with
\(-\Delta\phi+\phi=\lambda\phi\) in fluid and complete zero trace
on \(\partial B_j\). This is the eigenproblem of the actual
geometry, not a closed cavity approximation.

**3. Moment lifts, the physical field, and every spatial source.**

Solve \(\chi_a\in W\) by
\[
 a(\chi_a,h)=-a(\phi_a,h)\quad(h\in W),\qquad z_a=\phi_a+\chi_a.
\]
Solve \(v_e\in W\) by \(a(v_e,h)=L_e(h)\). These equations use
(R11), after conjugating the second argument. For
\(\Phi_E x=\sum x_a\phi_a\) one has
\(\|\Phi_E x\|_q\le\sqrt{2K}|x|\). Thus, for example,
\[
 \|zx\|_q\le\sqrt{2K}(1+2C_a)|x|,\qquad
 \|v_e\|_q\le2\|L_e\|_{W'},
 \qquad M_j(zx)=x.
 \tag{R12}
\]
The plane loads and every fixed angular derivative of them are
bounded uniformly in \(e\). None of these estimates uses a
physical-response norm or \(Z^{-1}\).

Set \(Z_{ab}=a(z_b,z_a)\), \(b_a(e)=L_e(z_a)\). Bilinear
symmetry gives \(Z^t=Z\). Decompose any \(\psi\in V\) as
\(\psi=zM_j(\psi)+h\), \(h\in W\). Because
\(a(zx,h)=0\) and \(a(v_e,z_a)=a(z_a,v_e)=0\), this yields
\[
 a(zx,\psi)=(Zx)^tM_j(\psi),\qquad
 a(v_e,\psi)=L_e(\psi)-b(e)^tM_j(\psi).
 \tag{R13}
\]
This also proves uniform operator bounds for \(Z,b(e)\).
In particular the modal load includes the complementary correction
to each \(\phi_a\).

Compact fluid tests in (R13) give
\[
 -L_kzx=\Phi_jZx,\qquad L_kv_e=\Phi_j b(e)
                 \quad\hbox{in }Q\setminus\overline B_j.
 \tag{R14}
\]
Tests in a fixed fluid collar of \(\partial Q\), with arbitrary
outer trace, give
\[
 \partial_rzx=T_k\gamma zx,\qquad
 (\partial_r-T_k)v_e=(\partial_r-T_k)p_e .
 \tag{R15}
\]
Extend \(zx\) outward by its outgoing solution and \(v_e\) by
\(p_e\) plus the outgoing extension of \(\gamma(v_e-p_e)\).
The value and weak normal traces agree across \(\partial Q\).
Consequently this sphere carries neither a single layer nor a
double layer source. The volume source in (R14) is extended by
zero past the sphere; it may jump there as an \(L^2\) function.
That jump does not introduce a surface distribution, because
the field and its normal derivative match. No homogeneous
interior collar for \(z_a\) has been assumed.

Extend by zero in the material as well. The complete distributional
identities on \(Q^+\), and equally on all of space, are
\[
 L_kzx=R_jx-\Phi_jZx,\qquad
 L_kv_e=R_j^{\rm bg}(e)+\Phi_jb(e).
 \tag{R16}
\]
Here \(R_jx\) and \(R_j^{\rm bg}\) are the weak conormal
distributions on the complete actual inner wall. Equivalently
define them by (R16): the fluid equation and (R15) show that
their support is precisely restricted to \(\partial B_j\),
and Green's formula identifies the sign as
\(+\partial_{\nu_B}zx\) and \(+\partial_{\nu_B}v_e\).
This definition handles weak conormals without a uniform
boundary-chart estimate.

The map \(\Phi_j:\mathbb C^{m_j}\to L^2(Q^+)\), zero off \(Q\),
is an isometry. Equations (R12), the fixed-sphere extension bound,
and the uniform bounds for \(Z,b\) imply
\[
 \|R_jx\|_{H^{-1}(Q^+)}\le C|x|,\qquad
 \|R_j^{\rm bg}(e)\|_{H^{-1}(Q^+)}\le C.
 \tag{R17}
\]
These are ambient bounds on all \(H_0^1(Q^+)\) tests. They do
not contain the trace constant of the moving inner wall.

If \(Zx=0\), (R13)--(R16) say that \(zx\) is an outgoing
homogeneous solution on \(G_{B_j}\) with zero complete wall
trace. Its energy flux and (R7) give zero far field; its full
sphere expansion then vanishes outside \(Q\), and unique
continuation in connected \(G_{B_j}\) gives \(zx=0\).
The moment condition gives \(x=0\). Thus the finite matrix is
invertible, with no asserted uniform inverse bound.

Now \(v_e+zZ^{-1}b(e)\) satisfies the entire weak problem
with the original plane load. In (R16) its volume sources
cancel exactly. Its own-wall trace is zero and its exterior
is \(p_e\) plus an outgoing field. Homogeneous uniqueness
therefore identifies it with the actual material-zero
response \(u_{B_j}[e]\). All fluid regions are retained.

**4. The original plane, all radiation cross terms, and the background.**

Apply (R6) at \(\theta=-e\) to \(z_a\). The bilinear symmetry
of \(T_k\) and (R15) give
\[
 (C_je_a)(-e)=
 \langle\partial_rp_e,\gamma z_a\rangle
       -\langle p_e,T_k\gamma z_a\rangle=L_e(z_a)=b_a(e).
 \tag{R18}
\]
Only the homogeneous exterior of \(Q\) was used; the interior
volume source has not been removed.

Because \(M_j(\overline{zx})=\bar x\), (R13) and (R7) imply
\[
 a(zx,\overline{zx})=x^*Zx,\qquad
 -\operatorname{Im}(x^*Zx)=\eta\|Cx\|_2^2
                       \quad(x\in\mathbb C^{m_j}).
 \tag{R19}
\]
Polarization yields \(-(Z-Z^*)/(2i)=\eta C^*C\).
Since \(Z^t=Z\), its Hermitian imaginary part is its entrywise
imaginary part, a real symmetric matrix. Therefore
\[
 Z=A-i\eta G,\qquad A=\operatorname{Re}Z,\qquad
 G=C^*C\ \hbox{real symmetric and nonnegative}.
 \tag{R20}
\]
This proves reality of the full cross-Gram. It does not diagonalize
it, prove strict positivity, or replace invertibility of \(Z\).

For the background, superpose smooth angular densities:
\(p_h(x)=\int p_e(x)h(e)\,de\), and let \(v_h\in W\) be the
corresponding constrained solution. Its volume equation is
\(L_kv_h=\Phi_j b(h)\), but
\[
 \int_Q\Phi_jb(h)\overline{v_h}
      =\sum_a b_a(h)\overline{M_j(v_h)_a}=0.
 \tag{R21}
\]
Its complete material boundary has zero trace. Thus its net
Hermitian flux is zero. Stationary phase for smooth \(h\) gives
\[
 p_h(r\theta)=\frac{2\pi}{ikr}
       \{e^{ikr}h(\theta)-e^{-ikr}h(-\theta)\}+O(r^{-2}).
 \tag{R22}
\]
The outgoing angular coefficient of \(v_h\), in units \(2\pi/(ik)\),
is \([I+2i\eta F^{\rm bg}]h\); the incoming coefficient has norm
\(\|h\|_2\). The imaginary flux of the incoming/outgoing cross
terms is zero. Hence \(S^{\rm bg}=I+2i\eta F^{\rm bg}\) is
isometric. Angular differentiability of the load, (R11), and
(R6) give a smooth kernel for \(F^{\rm bg}\). It is compact on
angular \(L^2\). An identity plus a compact operator is Fredholm
of index zero; isometry then implies surjectivity and unitarity.
Density extends the identity from smooth densities to all \(L^2\).

For reciprocity, \(v_e,v_f\in W\) give
\(L_e(v_f)=a(v_e,v_f)=L_f(v_e)\).
Also \(L_e(p_f)=L_f(p_e)\): the \(T_k\) terms cancel by
bilinear symmetry and the remaining Wronskian is zero for
the two entire planes. Formula (R6) for \(v_f-p_f\) now yields
\[
 F^{\rm bg}(-e;f)=L_e(v_f-p_f)=F^{\rm bg}(-f;e).
 \tag{R23}
\]
This is exactly the reciprocal kernel, with no measured second
incidence assumed.

Finally integrate the second Green identity for \(z_a,\bar v_e\)
over \(B_r\setminus\overline B_j\), \(r>L\). Inner boundary
terms vanish by both zero traces. Equations (R14) and the real
moment conditions give
\[
 \int_{\partial B_r}
       (\partial_rz_a\,\bar v_e-z_a\partial_r\bar v_e)
 =-\sum_b Z_{ba}\int\phi_b\bar v_e
       -\sum_b\bar b_b(e)\int z_a\phi_b
 =-\bar b_a(e).
 \tag{R24}
\]
The plane contribution is \(-F_{z_a}(e)\) by (R6).
The outgoing/outgoing contribution is
\(2i\eta\int F_{z_a}\overline{F^{\rm bg}(\,\cdot\,;e)}\).
Therefore
\[
 (S^{\rm bg})^*C=\operatorname{Rev}C.
 \tag{R25}
\]
Every volume term in this identity was included before the moment
cancellations. This supplies the mixed background relation, not
just the diagonal energy law.

The modal load operator for a Herglotz density is \(C^tJ\), by
(R18). Taking far fields of the full physical solution proves
\[
 S_{B_j}=S^{\rm bg}+2i\eta CZ^{-1}C^tJ.
 \tag{R26}
\]
If \(D_c=\operatorname{Rev}C\), then
\(D_c^*=C^tJ\), \(S^{\rm bg}D_c=C\), and
\(D_c^*D_c=G\), the last equality using the reality of \(G\).
The bracket \(I+2i\eta D_cZ^{-1}D_c^*\) is unitary: use
\[
 Z^{-1}-Z^{-*}=2i\eta Z^{-1}GZ^{-*}
\]
in its product with its adjoint. Thus (R26) also passes the
complete operator normalization check.

**5. The actual outer source, finite-j phase rank, and exact matching.**

Return to the original direction \(d\). The known material-zero
field belongs to the same \(V_j\), by strict nesting. Let
\[
 \beta=M_j(u_D),\quad g=v_d-u_D+z\beta,\quad
 f=b(d)-Z\beta,\quad c=\alpha(d)-\beta .
 \tag{R27}
\]
Then \(M_j(g)=0\), so \(g\in W_j\). Its norm, and \(|\beta|\),
are bounded by the known-side \(H^1\) bound and (R12).
Testing (R10) with \(z_a\) and using (R13) and symmetry gives
\[
 \langle T_D,z_a\rangle
 =L_d(z_a)-a(u_D,z_a)=b_a(d)-(Z\beta)_a=f_a.
 \tag{R28}
\]
Thus \(f\) is this actual outer-wall source tested on these
actual lifts. It is not a freely chosen bounded vector.

For every \(\psi\in V_j\), subtract (R10) from the second
identity in (R13) and add the first with coefficient \(\beta\).
The result is
\[
 a(g,\psi)=\langle T_D,\psi\rangle-f^tM_j(\psi).
 \tag{R29}
\]
In particular \(g\) is precisely the full \(W_j\) solution
to \(T_D|_{W_j}\). The physical inner solution from Section 3
and exact matching yield
\[
 w=g+zc,\qquad Zc=f,\qquad Cc=-H,\qquad
 H=F^{\rm bg}(\,\cdot\,;d)-F_D(\,\cdot\,;d)+C\beta.
 \tag{R30}
\]
Here \(g\) is outgoing outside \(Q\), because the two incident
planes in \(v_d-u_D\) cancel. The far-field identity is an
identity of complete angular functions. Its right side is
bounded, but need not vanish.

There is an exact converse on this same geometry. If a vector
\(c\) satisfies the two equations in (R30), then
\(\alpha=c+\beta\) satisfies \(Z\alpha=b(d)\). Section 3
identifies \(v_d+z\alpha\) as the actual inner field. Its
scattered far field equals \(F_D\) by the second equation.
Thus this elimination is equivalent to matching once all the
actual definitions are imposed; it is not a geometric realization
theorem for abstract arrays.

The constants for \(\beta,f,g,H\) use only the known-side bound,
the fixed sphere, and (R12)--(R17). For example \(f\) is bounded
by (R28) in the ambient \(H^1\) dual, and \(H\) by the outgoing
trace of \(g\). This tracks both uniformity and the common domain.

We check that moment compression has not lost one physical
phase. Since \(M_j(w)=c\) and the basis is real, a relation
between \(\operatorname{Re}c,\operatorname{Im}c\) would give
a nontrivial real combination \(h\) of the two shell phases
with \(M_j(h)=0\). It would belong to \(W_j\). But Section 1
gives \(q(h,h)=K\|h\|_2^2\), while (R11) gives
\(q(h,h)\ge2K\|h\|_2^2\). Since \(K>0\), \(h=0\),
contrary to phase independence. Hence
\[
 m_j\ge2,\qquad
 \operatorname{rank}_{\mathbb R}
           [\operatorname{Re}c_j,\operatorname{Im}c_j]=2.
 \tag{R31}
\]
This uses an injectivity argument on the actual two-dimensional
real shell span; it does not provide a uniform phase angle,
uniform lower singular value, or independent limiting phases.

The three asserted mixed scalar identities also follow without
changing conjugation conventions:
\[
 f^tx=(Cx)(-d)-\beta^tZx,\qquad
 b^t\alpha=(F_D-F^{\rm bg})(-d),\qquad
 \operatorname{Im}(c^*f)=-\eta\|H\|_2^2.
 \tag{R32}
\]
For the first use (R18) and \(Z^t=Z\); for the second evaluate
the entire correction \(C\alpha=F_D-F^{\rm bg}\); for the
third apply (R19) to \(c\) and then \(Cc=-H\).

**6. The amplified residual and all ambient wall reactions.**

Combining (R29) with \(Zc=f\) gives, exactly for every finite \(j\),
\[
 t_j a(w_j/t_j,\psi)
 =a(g_j,\psi)+f_j^tM_j(\psi)=\langle T_{D_j},\psi\rangle
                      \quad(\psi\in V_j).
 \tag{R33}
\]
Let \(\psi_j\in V_j\) be bounded and weakly convergent in the
fixed \(H^1(Q)\) to \(\psi\). Strong convergence of the
cutoff source functionals proved in Section 1 gives
\[
 \langle T_{D_j},\psi_j\rangle-\langle T_0,\psi\rangle
 =\langle T_{D_j}-T_0,\psi_j\rangle
       +\langle T_0,\psi_j-\psi\rangle\longrightarrow0 .
 \tag{R34}
\]
There is no multiplication of an unspecified error by \(t_j\):
the left side of (R33) was first replaced by its exact finite-j
right side. No recovery rate, separate convergence of its two
modal/complementary terms, or nonzero restriction \(T_0|_{V_\mu}\)
is inferred. In particular a future limiting admissible domain
could annihilate the full nonzero ambient source.

Now apply \(L_k\) to the globally defined fields before taking
any limiting domain. Equations (R16), (R27) give
\[
 \begin{split}
 R_j^g&=R_j^{\rm bg}(d)+R_j\beta_j-T_{D_j},\\
 L_kg_j&=R_j^g+\Phi_j f_j,\\
 L_kw_j&=R_j^g+\Phi_j f_j+R_jc_j-\Phi_jZ_jc_j
             =R_j^g+R_jc_j .
 \end{split}
 \tag{R35}
\]
The support of \(R_j^g\) is contained in the two actual walls.
Its \(H^{-1}(Q^+)\) norm is uniformly bounded by (R17) and
the known source norm. In particular the \(-T_{D_j}\)
outer-wall contribution has survived. Dividing the final
identity by \(t_j\) proves
\[
 L_k(w_j/t_j)=R_j^g/t_j+R_j(c_j/t_j)
                              \quad\hbox{in }H^{-1}(Q^+).
 \tag{R36}
\]
This is an identity on every \(H_0^1(Q^+)\) test. It has no
capacitary energy-domain qualification. If \(t_j\to\infty\),
the first term tends to zero in the stated ambient dual norm;
the second term need not do so.

The distinction from radiation is also exact. With
\(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\), \(L_k\Phi_k=-\delta\).
For a compact source \(S\) the outgoing potential is
\(-\Phi_k*S\), so its FF4 far field is
\(-\langle S,e^{-ik\theta\cdot x}\rangle\).
Use this on the complete lift source in (R16) to obtain
\[
 C_{ja}(\theta)
 =-\langle R_{ja},e^{-ik\theta\cdot x}\rangle+
       \sum_b(Z_j)_{ba}\int_Q\phi_{jb}e^{-ik\theta\cdot x}.
 \tag{R37}
\]
The tests here are defined using a compact cutoff equal to
one near the source support. Thus \(C\) measures the wall
reaction minus the modal volume source, not the unweighted
wall reaction alone. The latter volume term is removed in
(R35) only by the actual equation \(Zc=f\).

On admissible tests in \(V_j\), the \(B_j\)-wall conormals
annihilate the zero inner trace; this follows alternatively
by testing (R13) with cutoff admissible functions in (R16).
Consequently \(\langle L_kw_j,\psi\rangle=-\langle T_D,\psi\rangle\)
there, consistent with the plus sign in (R33).
On an arbitrary fixed ambient test those conormals remain.
This proves the complete barrier-reaction assertion with
both test spaces kept distinct.

**7. All quantitative consequences in the diverging branch.**

Orthonormality and \(M_j(w_j)=c_j\) give
\(|c_j|\le t_j\). Equation (R30) and the independently bounded
lift operator and complement give
\[
 t_j\le C|c_j|+C.
 \tag{R38}
\]
For \(t_j\to\infty\), \(y_j=c_j/t_j\) therefore obeys
\(\liminf |y_j|>0\) and \(|y_j|\le1\).
No basis convergence is required, since each inequality is
within its own Euclidean space of dimension at most \(M\).
The exact equations and their bounds are
\[
 Z_jy_j=f_j/t_j,\qquad C_jy_j=-H_j/t_j,\qquad
 \|C_jy_j\|_2\le C/t_j,
\]
\[
 -\operatorname{Im}(y_j^*Z_jy_j)
          =\eta\|H_j\|_2^2/t_j^2.
 \tag{R39}
\]
Because \(\|C_j\|\) is uniformly bounded,
\(\|G_jy_j\|\le\|C_j\|\|C_jy_j\|\le C/t_j\).
From \(A_j=Z_j+i\eta G_j\) it follows that
\[
 \|A_jy_j\|\le C/t_j.
 \tag{R40}
\]
These estimates do not invert \(G_j\), \(C_j\), or \(Z_j\).
They give necessary conditions for a diverging physical
sequence, not the existence or exclusion of that sequence.
The bound for \(R_jy_j\) is only \(O(1)\) on ambient tests.
Neither (R39) nor (R40) controls that complete source by
its radiation alone.

**8. First diagnostic: an explicit two-phase full-channel model.**

This section tests only the channel inference stated in S.md.
It does not impose the spatial realizations in Sections 2--6.
Fix the original \(k,d\), and define two real even orthonormal
angular functions
\[
 h_1=(4\pi)^{-1/2},\qquad
 h_2=(5/(4\pi))^{1/2}P_2(d\cdot\theta),\qquad
 P_2(t)=(3t^2-1)/2.
\]
Let \(H:\mathbb C^2\to L^2(S^2)\) have these columns,
\(A_0=\operatorname{diag}(0,\eta)\),
\(M_0=A_0-i\eta I\), and, for \(\varepsilon>0\), set
\[
 C_\varepsilon=\varepsilon H,\quad
 Z_\varepsilon=\varepsilon^2M_0,\quad
 b_\varepsilon(e)=\varepsilon h(-e),\quad S^{\rm bg}=I.
 \tag{R41}
\]
Both entries of \(h(-d)\) are nonzero real numbers.
Direct substitution gives
\[
 -\operatorname{Im}_{H}Z_\varepsilon
 =\eta C_\varepsilon^*C_\varepsilon=\eta\varepsilon^2 I,
 \qquad (S^{\rm bg})^*C_\varepsilon
                        =\operatorname{Rev}C_\varepsilon.
\]
Here \(\operatorname{Im}_H Z=(Z-Z^*)/(2i)\).
The linked load is the evaluation of these same columns,
with coefficient-one plane input. The background is unitary
and reciprocal on the full angular space.

At the fixed direction \(d\),
\[
 \alpha_\varepsilon=\varepsilon^{-1}M_0^{-1}h(-d),\qquad
 C_\varepsilon\alpha_\varepsilon
                  =HM_0^{-1}h(-d).
 \tag{R42}
\]
The two coefficients are
\(i h_1(-d)/(\eta\varepsilon)\) and
\((1+i)h_2(-d)/(2\eta\varepsilon)\).
Their real and imaginary vectors are independent and their
norm is a positive constant times \(\varepsilon^{-1}\).
Nevertheless the full scattering operator is the fixed
\[
 S_*=I+2i\eta HM_0^{-1}H^*.
 \tag{R43}
\]
Its eigenvalues on these two channels are \(-1,i\), and it
is the identity on their entire infinite-dimensional
orthogonal complement. Thus it is unitary. Its far-field
kernel is reciprocal because the two columns are real and
even and \(M_0\) is diagonal. The complete background
difference from this target at the measured plane is
\(-HM_0^{-1}h(-d)\); the correction in (R42) cancels it.
The correction itself does not have zero radiation.

One can add an infinite real reference block with eigenvalues
\(2K+n\), \(n\ge1\), and shifted physical real part \(K+n\).
On the two displayed modes take reference eigenvalues
\(K+\varepsilon^2(A_0)_{aa}\). For all sufficiently small
\(\varepsilon\) these are positive and at most \(2K\);
all complementary eigenvalues exceed \(2K\), and their
shifted real part is at least half their reference value.
Thus even this full abstract spectral separation and positive
infinite complement are compatible with the example. It is
not the reference form on an actual \(V_B\).

For completeness the finite harmonic radiation fields have
actual outgoing Helmholtz representatives outside \(Q\).
For FF4 coefficient \(f_{\ell m}\), the representative is
\[
 \frac{k\,i^{\ell+1}}{4\pi}
       f_{\ell m}h_\ell^{(1)}(kr)Y_{\ell m}(\theta).
 \tag{R44}
\]
Its leading coefficient is
\(f_{\ell m}e^{ikr}/(4\pi r)\), since
\(h_\ell^{(1)}(kr)\sim(-i)^{\ell+1}e^{ikr}/(kr)\).
Finite sums therefore supply the fields and their entire
exterior Cauchy data. The target equality is exact there
for every \(\varepsilon\). No complete Dirichlet walls,
actual spatial moments, or actual outer-wall loading have
been constructed.

**9. Second diagnostic: any fixed physical known-side target.**

Let \(D_*\) be any fixed legal known obstacle as in S.md,
inside the enclosing sphere, with its actual full angular
scattering operator \(S_*=I+2i\eta F_*\). Smoothness of its
kernel follows by applying Sections 2--3 to this single fixed
obstacle, independently of any matching assumption: its
finite matrix is invertible, and its fixed inverse together
with the complementary inverse controls every angular
derivative of the plane response. Unitarity follows
from the incoming/outgoing flux computation of Section 4
with zero fluid volume source; reciprocity follows from
the bilinear Green identity for the two actual total
fields, whose entire wall traces vanish. These statements
use the full physical operator as an auxiliary mathematical
object, not extra measured incident columns.

Write \(\mathcal R=\operatorname{Rev}=J\circ\)complex conjugation.
Kernel reciprocity gives
\[
 \mathcal R S_*\mathcal R=S_*^* .
 \tag{R45}
\]
The conjugation of \(i\) in this relation matters. For the
far-field term it reads \(J\overline{F_*}J=F_*^*\).
Consequently \(\mathcal K=S_*\mathcal R\) is antiunitary
and \(\mathcal K^2=I\). Its fixed space is a real Hilbert
space: the inner product of two fixed vectors equals its
complex conjugate. Every vector \(f\) splits as
\[
 f=f_++if_-,\quad
 f_+=(f+\mathcal Kf)/2,\qquad
 f_-=(f-\mathcal Kf)/(2i),
 \tag{R46}
\]
where both summands are fixed.

We must choose two smooth fixed vectors with independent
complex values at \(s=-d\), and must preserve outgoing
realizability. Smoothness alone would not suffice for the
latter. We now verify both requirements.

Start with finite spherical harmonic functions \(f\).
Both \(f\) and \(\mathcal Rf\) have the finite outgoing
representatives (R44), while
\[
 \mathcal Kf=\mathcal Rf+(S_*-I)\mathcal Rf
            =\mathcal Rf+2i\eta F_*(\mathcal Rf).
 \tag{R47}
\]
The second term is the far field of \(2i\eta\) times the
actual scattered Herglotz response of the fixed obstacle.
It has an outgoing \(H^1\) representative outside \(Q\).
Thus both fixed parts (R46) are smooth far fields with
such representatives.

Antipodal conjugation also preserves this realizability
class. In a real spherical harmonic basis it replaces a
far-field coefficient \(f_{\ell m}\) by
\((-1)^\ell\bar f_{\ell m}\). The outgoing expansion (R44)
has the same coefficient magnitudes after this replacement.
All annular \(H^1\) sums, radial derivative sums and sphere
Sobolev trace sums are diagonal in these real harmonics.
They therefore remain finite at exactly the same enclosing
radius. Finite real combinations and real orthogonalization
preserve the class as well. This checks the needed operations
without claiming that arbitrary smooth angular functions
have outgoing extensions at a prescribed radius.

Suppose, for contradiction, that values at \(s\) of all fixed
parts obtained from finite harmonic \(f\) lie in a single real
line \(\zeta\mathbb R\), \(|\zeta|=1\); a zero image can also
be placed in such a line. From (R46) we then have
\[
 (\mathcal Kf)(s)=\zeta^2\overline{f(s)}
                    \quad\hbox{for every finite harmonic }f.
 \tag{R48}
\]
Finite harmonic approximation converges in \(C^\infty\) for
any smooth function. The point evaluation of \(\mathcal Rf\)
is continuous in this topology, and evaluation of
\((S_*-I)\mathcal Rf\) is bounded by a constant times
\(\|f\|_2\), since its kernel row is smooth and hence in
\(L^2\). Therefore (R48) extends to every smooth \(f\).

Choose smooth bumps \(f_n\) near \(-s\), with
\(f_n(-s)=1\), \(f_n(s)=0\), and \(\|f_n\|_2\to0\).
This is possible because \(s\ne-s\) on \(S^2\).
The left side of (R48) is
\[
 \overline{f_n(-s)}+((S_*-I)\mathcal Rf_n)(s)\longrightarrow1,
\]
while its right side is zero. This contradiction proves
that two fixed parts have real-linearly independent values
at \(s\). This argument uses actual smooth test functions,
not evaluation of \(L^2\) equivalence classes, and it
requires neither the bump functions nor all smooth
functions to be outgoing-realizable.

Choose two such fixed parts and apply real Gram--Schmidt.
Their Hilbert inner product is real, so the resulting
orthonormal \(h_1,h_2\) remain fixed by \(\mathcal K\).
Their evaluations remain independent: Gram--Schmidt
acts by an invertible real triangular two-by-two matrix.
They retain smoothness and outgoing realizability by
(R47) and finite linear combination. With \(H\) their
column map and \(D_c=\mathcal RH\) columnwise,
\[
 H^*H=D_c^*D_c=I,\qquad S_*D_c=H,\qquad
 D_c^*=H^tJ,\qquad
 \operatorname{Im}(\overline{h_1(s)}h_2(s))\ne0.
 \tag{R49}
\]

Choose any real \(a_1,a_2\) and put
\[
 \rho_a=(a_a^2+\eta^2)^{1/2},\quad
 \tau_a=(a_a-i\eta)/\rho_a,\quad
 \mathcal T=\operatorname{diag}(\tau_1,\tau_2),\quad
 M=\operatorname{diag}(a_1-i\eta,a_2-i\eta).
\]
Define
\[
 C_\varepsilon=\varepsilon H\mathcal T,\qquad
 Z_\varepsilon=\varepsilon^2M,\qquad
 S^{\rm bg}=S_*+H(\mathcal T^2-I)D_c^*.
 \tag{R50}
\]
This background is fixed as \(\varepsilon\) varies.
Using \(S_*D_c=H\), rewrite it as
\[
 S^{\rm bg}=S_*\{I+D_c(\mathcal T^2-I)D_c^*\}.
\]
The bracket multiplies the two orthonormal incoming
channels by unit phases \(\tau_a^2\) and is the identity
on their full orthogonal complement. Hence the background
is unitary on all angular \(L^2\).
The added kernel is
\(\sum_a(\tau_a^2-1)h_a(\theta)h_a(-e)\); it is invariant
under \((\theta,e)\mapsto(-e,-\theta)\), so reciprocity
is preserved.

On these same channels,
\[
 (S^{\rm bg})^*C_\varepsilon
   =\varepsilon D_c\overline{\mathcal T}
   =\mathcal R C_\varepsilon,\qquad
 -\operatorname{Im}_{H}Z_\varepsilon
   =\eta\varepsilon^2I=\eta C_\varepsilon^*C_\varepsilon.
 \tag{R51}
\]
The original-plane load is prescribed by the columns:
\[
 b_{\varepsilon,a}(e)=\varepsilon\tau_a h_a(-e),\qquad
 \alpha_{\varepsilon,a}(d)
       =\varepsilon^{-1}h_a(-d)/\rho_a.
 \tag{R52}
\]
Thus the coefficient norm diverges as \(\varepsilon^{-1}\).
Its two real phase vectors are independent by (R49),
since the real diagonal scaling \(1/\rho_a\) is invertible.
There is no separately selected complex load or damping.

The cancellation of the entire target operator, including
its unchanged infinite-dimensional remainder, follows from
the scalar identities
\[
 \frac{\tau_a^2}{a_a-i\eta}=\frac1{a_a+i\eta},\qquad
 \tau_a^2-1=-\frac{2i\eta}{a_a+i\eta}.
\]
In fact \(C_\varepsilon^tJ=\varepsilon\mathcal T D_c^*\),
and hence
\[
 S^{\rm bg}
   +2i\eta C_\varepsilon Z_\varepsilon^{-1}C_\varepsilon^tJ
 =S_*+H[\mathcal T^2-I+2i\eta\mathcal TM^{-1}\mathcal T]D_c^*
 =S_* .
 \tag{R53}
\]
The added background far fields are finite linear combinations
of the outgoing-realizable \(h_a\); the target term is the
actual physical scattered field. Thus both the background
and the lifted columns have Helmholtz representatives
outside \(Q\). Equation (R53), or its smooth kernel identity
at \(e=d\), proves exact equality of the resulting total
field to the known target outside \(Q\), with both Cauchy
traces. The sum consequently has the known target's
continuation wherever that total field exists. This does
not provide common-domain continuations of the separate
background and columns.

As in Section 8, a positive abstract full complementary
block can be attached. With reference modal values
\(K+\varepsilon^2a_a\), take \(\varepsilon\) sufficiently
small that they are positive and at most \(2K\).
This is a Hilbert-space construction, not a construction
of the original Dirichlet fluid, its real q eigenvectors,
or its two complete zero walls.

**10. What the complete reconstruction proves and leaves open.**

Sections 1--7 establish every actual-domain assertion in
S.md from (S1), including the whole spectral window, all
source terms, the original plane load, mixed background,
finite-j phase rank and every ambient test in (S14).
Sections 8--9 establish exactly the stated abstract
limitation with realizable exterior fields.

The latter diagnostic does not satisfy all the hypotheses
of the actual-domain reduction. It supplies no legal
\(B_\varepsilon\), no actual \(V_{B_\varepsilon}\), no
reference eigenfunctions from its real q form, and no
moment-normalized zero-wall fields solving (R14).
In particular it does not place the actual known
material-zero \(u_D\) into that same space and compute
\(\beta=M(u_D)\), \(f=\langle T_D,z\rangle\), or the
unique complementary \(g\) from its wall source.
Nor does it produce the complete conormals in (R35)
or an actual compactly supported shell field with
both complete zero walls.

It follows that the diagnostic refutes a response estimate
derived only from its displayed channel identities,
even with a prescribed physical target. It does not refute
an estimate using these additional same-domain source
conditions. No absolute response bound, off-core source
budget, exclusion of a matched sequence, or general CB
uniqueness follows here. The true equation for the
correction remains \(Cc=-H\), not \(Cc=0\).

A separately established uniform bound for the actual
joint solution \(c_j\) would give
\(\|w_j\|_{H^1}\le C(1+|c_j|)\) from (R12),(R30) and
exclude the diverging alternative. It would still leave
the bounded-response source issue. The present proof
does not supply that new input, and no inverse leakage
has been renamed as an independent source constant.

For the frozen statement, this complete reconstruction
finds no carrying mathematical gap. This is an independent
reader's conclusion about the author argument, not
verifier acceptance or a new established fact.

---

## Complete file: RESULT.md

# Independent whole audit of a30: result and exact scope

execution_backend: PHAROS. stage11r2b, 2026-10-22 UTC.
Status: ADVICE_ONLY / INDEPENDENT_RECONSTRUCTION / AUTHOR_UNVERIFIED.
No fact_submit, verifier call, new fact, or general-CB conclusion.

**Outcome (i): the complete frozen a30 statement has been independently
reconstructed, with no carrying gap found.** This includes every
actual-domain source identity and both diagnostics. It is a reader's
mathematical judgment, not verifier acceptance.

[S.md](S.md) is byte-identical to the frozen statement. [P.md](P.md)
is the independent full proof, not a copy of the author's P or an
endorsement of SELF_AUDIT. The complete frozen S/P/RESULT/SOURCE_SCOPE/
SELF_AUDIT are preserved under [frozen/](frozen/S.md).
[CHANGE_MAP.md](CHANGE_MAP.md) maps each assertion and proof section.
[SOURCE_SCOPE.md](SOURCE_SCOPE.md) records actual reading and dependence.

The actual reduction keeps the original preassigned k,d and coefficient-one
plane, strict legal nesting, every fluid component, and the complete
complex FF4 equality. It assumes (S1); it does not derive (S1) for
general smooth CB pairs. The accepted reference entrance remains
f0504a2b98a31670 parts 0/2/4 at precisely its stated reference hypotheses.
The complete statement of that fact, and of ccec61f8b1a236b2, was fetched
and read. Neither current strong-analytic uniqueness theorem is widened.

The following were reconstructed in full.

- The whole real spectrum of the fixed-sphere q form at
  lambda <= 2(k^2+1), including every multiplicity and endpoint.
  Ambient min-max bounds its dimension uniformly. The entire outgoing
  complementary form has real part at least q/2. No unknown full inverse
  is assumed.
- Actual moment-normalized lifts and the constrained unit-plane
  background. Their volume sources extend to the enclosing sphere;
  matching value and weak normal traces excludes an artificial sphere
  layer. Their complete material-wall sources have ambient H^-1 bounds.
  Volume cancellation occurs only after Z alpha=b.
- The exact FF4 constant eta=k/(16 pi^2), the linked load b_a(e)=C_a(-e),
  Z=A-i eta C^*C with the full real symmetric cross-Gram, background
  unitarity and reciprocity, and (S_bg)^*C=Rev C. The mixed Green
  identity retains both volume terms until real moments cancel them.
- The same-geometry identities beta=M(u_D), g in W,
  f=<T_D,z>, Zc=f, Cc=-H, and
  H=F_bg-F_D+C beta. The full complementary background stays present.
  The actual two shell phases map injectively into the retained window:
  rank_R[Re c,Im c]=2 at every finite j, with no uniform angle bound.
- The exact amplified residual on admissible tests and the complete
  ambient identity L_k(w/t)=R_g/t+R_B(c/t), including the -T_D part
  of R_g. Source convergence uses strong H1 known-side convergence;
  there is no hidden recovery rate. The estimates Z y=O(1/t),
  C y=O(1/t), A y=O(1/t) and the exact t^-2 imaginary energy use
  no inverse Gram, inverse leakage, or unknown response bound.

The prescribed-target diagnostic in P Section 9 (author P 8B) was
checked from its actual antiunitary construction. Its two fixed vectors
come from finite harmonic functions plus actual Herglotz scattered
far fields. This proves outgoing realizability at the fixed enclosing
sphere. The evaluation-rank argument uses smooth functions and
C-infinity approximation; only the smoothing remainder is bounded
on angular L2. It never evaluates arbitrary L2 representatives.
Real Gram--Schmidt preserves both evaluation rank and realizability.
The two phase identities then give exact equality to the prescribed
physical target operator for every epsilon, while alpha grows as
1/epsilon and retains two independent real phase vectors.

The diagnostic's precise missing geometric requirements are:

| Requirement for the actual theorem | What the diagnostic supplies |
| --- | --- |
| A legal inner B with complete smooth zero wall and connected own exterior, strictly inside the same known D | No inner obstacle or complete inner wall |
| The real q spectrum and full complementary inverse on the actual zero-material space V_B | Only an abstract finite block with an attachable positive infinite complement |
| Moment-normalized fields z in V_B solving the actual volume-forced PDE, and the same constrained background v_p in W | Smooth columns and background with outgoing representatives outside Q |
| The actual material-zero u_D in that same V_B, beta=M(u_D), and f=<T_D,z> | A prescribed physical exterior target; no such spatial moments or wall pairing |
| The full complementary g obtained from T_D on W, with its actual background difference H | Algebraic full-background cancellation, with no actual complementary source problem |
| Complete inner conormals R_B, outer source -T_D in R_g, and the ambient identities on all tests | No realization of those source supports or ambient wall equations |
| A complete shell field g+zc with both zero walls, exact k^2 shell equation, and two real shell eigenfunctions | Two independent real coefficient phases, with no spatial shell realization |

Exact target equality is proved outside Q, with both Cauchy traces.
The summed field has the known target's continuation; this does not
provide separate continuations of the columns and background to a
common inner fluid domain. Fixing the target therefore does not fill
any missing row of this table.

The negative test removes only the inference that the displayed
passive/reciprocal channel laws, even with a fixed physical target,
force a uniform internal coefficient bound. It is not an actual
matched pair, not a counterexample to the actual reduction, and not
a refutation of an estimate exploiting its same-domain wall sources.

**Current route worth continuing: uncertain.** The audit is complete.
The reduction is suitable for a later authorized whole review; no gate
is used here. A new mathematical step would have to use the simultaneous
actual-domain/source conditions to control or exclude the joint
solution Zc=f, Cc=-H, or control the full reaction on fixed off-core
tests. No such inequality is produced or renamed in this packet.
Even a genuine coefficient bound would only exclude the diverging
branch; the bounded-response source issue remains.

Native publication and readback are recorded in NATIVE_GM_READBACK.json.
The timestamped round report is under worker_report/stage11r2b.
This bounded assignment ends without an automatic next direction.

---

## Complete file: SOURCE_SCOPE.md

# Source, reading, and version ledger

execution_backend: PHAROS. Reader: stage11r2b. 2026-10-22 UTC.
This is the ledger for one bounded independent reconstruction of a30.
It records this reader's actual coverage, not the coverage of cited
authors or earlier reviewers.

TASK.md was read first. It transfers the U1/N assignment to this worker,
requires the entire frozen theorem and both diagnostics to be checked,
forbids fact_submit and private memory (including this worker's),
and ends the assignment naturally without an automatic next direction.
PROBLEM.md was read in full; its fixed three-dimensional CB statement,
preassigned k,d, coefficient-one p and full complex FF4 convention
are unchanged. The current 3C+3U allocation is not modified here.

**Frozen source identity and actual reading.**

Source directory: workers/stage11a/round30_finite_j_coupling.
Every listed file was read in full and copied without modification
to this packet's frozen/ directory.

| Source | Actual coverage | SHA256 |
| --- | --- | --- |
| S.md | All 261 lines | 1941137616ac5bfbf7eb96cd4ff1919544ac59e9bf595c8bd2576235340e1089 |
| P.md | Consecutive 1--230, 231--450, 451--621; all sections 1--9, including 8A and 8B | ea1889b46bfdd0a96984b030881f6f1068b2e2cd3627172adebe778b64e1f372 |
| RESULT.md | All 88 lines | 9415233e56a7f7304459e5e91cdef565ada96c702f3a552728da95901ae0d92f |
| SOURCE_SCOPE.md | All 130 lines | c6183830856ac22cfa57b22f209496d504ae57791a0b0e9cfbf5a86d616bb1d2 |
| SELF_AUDIT.md | All 92 lines | 92cb14d1063dd27ae3204d25e337efb678af1dc28db5096c1139b0a743073cf1 |
| SHA256SUMS | Entire manifest; all five source hashes independently recomputed and checked | Manifest retained unchanged |
| NATIVE_GM_EVIDENCE.md | All content bound to native evidence and the six complete-file sections; independent full reading is via their complete file bodies | aa3717ca4c714e93ff672e3086a1db000dfc136bcec90c7235cb0798d7c6b934 |
| worker_report/stage11a/20261022T002944Z.md | Entire report | Used for provenance and requested scope, not as proof |

Native gm_get(406a122bd52a9ad9) returned author stage11a,
kind proof_attempt, status unverified and fact_id null.
Its entire 60,801-character evidence equals the public native body
exactly. Each of the five complete-file bodies and SHA256SUMS was
independently extracted and compared: all six are exactly equal,
without removing or adding a separator newline.
AUTHOR_NATIVE_BINDING.json preserves this receipt. The original
author receipt is not used as evidence that this readback occurred.

Native gm_get(25ba95d1109d063c) supplied the complete 7,933-character
diagnostic; all evidence was read. Native gm_get(0217b33e4c705223)
supplied the entire 1,292-character obstacle evidence; all was read.
The former remains unverified with fact_id null, and the latter is
an open judgment. Their older links point to 3fe2c8b5684df367;
the latest whole packet explicitly supersedes that identifier only
for Psi/Phi/Rev notation. This audit is bound to 406a122bd52a9ad9,
and does not silently promote the standalone diagnostic.

**Verified inputs and their actual dependence.**

Native fact_search was used before proof work, including the query
"finite-j real DtN spectral window moment-normalized lifts common-domain
known source". It found related accepted scattering/reference results,
not an accepted copy of this complete a30 theorem.
Native gm_search also checked relevant findings and verification
records. Broad results returned long unrelated statements; only the
explicitly identified necessary source objects were read in full or
used. No claim of exhaustive review of all search hits is made.

| Native fact | Reading | Use |
| --- | --- | --- |
| ccec61f8b1a236b2 | Complete native statement, no proof requested | Its exact strictly nested original-field entrance agrees with the independently reconstructed shell/source entrance. No boundary-control, adjoint, or rank theorem beyond that entrance is imported. |
| f0504a2b98a31670 | Complete native statement, no proof requested | Parts 0/2/4 delimit the reference continuity/nesting entrance mentioned in S1. S1 remains an explicit hypothesis of the audited theorem; arbitrary references are not inferred to satisfy its condition (W) or C0--C4. |

The author-era AUTHOR_UNVERIFIED headers retained inside accepted
fact statements do not supersede their current native fact-graph
identity. Conversely, the current a30 packet is not in the fact graph
and this independent review does not make it a fact.

The full derivation of the reduction is internal to P.md. Its fixed
sphere estimates are proved from the radial equation, finite Hankel
formula and coefficient recurrence; all PDE, source, matrix and mixed
identities are then derived. Compact self-adjoint spectral theory,
the fixed smooth-ball trace/compact embedding theorem, the bounded
coercive-form theorem, Fredholm index for identity plus compact,
and constant-coefficient analytic unique continuation are the
foundational analytic tools. No new external paper theorem is
used, no external theorem-search credit is claimed, and no unverified
author construction is adopted as a predecessor.

**Context sources actually read, without importing their proofs.**

The following specified public cards were read completely. Initial
combined tool output for several cards was truncated; each affected
card was subsequently read separately or in consecutive portions
covering its full body.

- control/launch-20261021/N_RELAXED_SOURCE_WHOLE_INDEPENDENT_REVIEW.md,
  all 186 lines. It locates the a29 source-domain and recovery-rate
  interface. Its independent a29 judgment remains its own reader's
  credit. This worker did not reread the a29 frozen proof or the
  Dal Maso--Murat paper and does not reconstruct compactness.
- control/launch-20261021/N_OLD_NEW_SOURCE_LEAKAGE_COMPARISON.md,
  all 250 lines, with final coverage 1--130 and 131--250. The old
  relative-angular projection and new geometry-varying q window
  stay distinct. No old spectral theorem is imported into a30.
- literature/notes/N_affine_remainder_architecture_20261021.md,
  complete body. It preserves the complete C137 source-error terms
  and independent original-load budget; this audit does not reread
  C135/C137 historical proofs or use them as a new estimate.
- control/launch-20261021/C137_REMAINDER_AND_INNER_BUDGET_SCOPE.md,
  complete 112-line body, separately reread after truncation. The
  known outer response is not transferred to the unknown inner
  response. No old reference class is extended.
- control/launch-20261021/N_C126_C130_ORIGINAL_SOURCE_REUSE.md,
  complete body, separately reread after truncation. The card's
  original-source restrictions and nonlinear response tools retain
  their stated scope. This worker did not open the five historical
  archives or C128/R1; that personal reading credit remains sub55's.

No original n27 construction, C physical synthesis, previous oblate
consumer, C158 material, other project, or private worker memory
was read or re-proved. The cited historical source restrictions
are contextual comparisons; none carries a step of this proof.

**Methods, writing scope, and delivery.**

The query-memory, direct-proving and construct-counterexamples skill
files were read at their supplied locations. The user's narrower
TASK overrides their default local-memory and verification steps:
the public reconstruction carries the reasoning, and no verifier
is called. One integrated mathematical object is delivered; no
routine algebra is submitted as a separate fact.

The actual backend evidence consists of native Pharos gm_search,
gm_get, fact_search, fact_get, and the eventual gm_add/readback.
No new CLI numeric version is asserted. There was no mathematical
computation or computational evidence; hashes, string comparisons
and line counts are provenance checks.

Writes are limited to this public packet, native GM evidence and
the required worker_report/stage11r2b timestamped report. There is
no edit to author originals, root control/routes, fact or GM backing
files, private memory, or another project. No actor, Goal, model,
account, external message or external publication is created.
The no-fact_submit restriction is preserved throughout.

---

## Complete file: CHANGE_MAP.md

# Exact change map and whole-assertion coverage

execution_backend: PHAROS. stage11r2b. INDEPENDENT_RECONSTRUCTION,
AUTHOR_UNVERIFIED. No author original was edited.

There is no statement repair and no narrower replacement theorem.
S.md is byte-identical to the author's final notation-separated S.md,
SHA256 1941137616ac5bfbf7eb96cd4ff1919544ac59e9bf595c8bd2576235340e1089.
The author's P.md is preserved as frozen/P.md,
SHA256 ea1889b46bfdd0a96984b030881f6f1068b2e2cd3627172adebe778b64e1f372.
The new P.md is a complete independent reconstruction of the same
statement, with explicit detail at the sensitive transitions.

| Frozen statement / author proof | Independent proof | Independent check and change |
| --- | --- | --- |
| S1 setting; P1 matching entrance | P1, R8--R10 | Full exterior identification, zero extension, nonzero shell, two real phases, sign of T_D and strong source convergence reconstructed. No change of hypotheses. |
| S2--S3; P1--P2 | P1--P2, R1--R11 | Full Hankel recurrence, DtN sign, real form, whole window, min-max, endpoint and entire complement. Added an explicit annular extension estimate from the positive polynomial and Green energy, making the uniform fixed-sphere constant transparent. |
| S4--S5; P3 | P3, R12--R13 and following invertibility argument | Decomposition psi=z M(psi)+h directly pays both weak equations. Full physical field identified only after volume cancellation. Empty-window convention is compatible with the argument before the matching-derived m>=2. |
| S6--S7; P3 | P3, R14--R17 | All wall and volume sources, signs, support and ambient norms. Added explicit distinction between an L2 source jump at Q and a surface layer. No homogeneous inner collar is assumed. |
| S8; P4 | P4, R18--R20 | Linked original plane evaluation and complete real cross-Gram. No diagonalization or positive leakage lower bound. |
| S9--S10; P4 | P4, R21--R26 | Full background flux, reciprocal kernel, mixed Green identity including both volume terms, exact FF4 coefficients and full operator factorization. |
| S11--S12; P5 | P5, R27--R32 | Actual beta, f=<T_D,z>, full g, both matching equations and their converse on the same geometry; finite-j phase rank. |
| S13--S14; P6 | P6, R33--R37 | Exact amplified identity before limit, strong-dual/weak-test convergence, complete two-wall reaction, all ambient tests and volume-source correction to radiation. Explicitly no claim that T_0 restricted to a limiting admissible domain is nonzero. |
| S15; P7 | P7, R38--R40 | Euclidean/L2 comparison, nonvanishing normalized size, exact imaginary energy and real-part residual, with constants fixed before response inversion. |
| S6th conclusion; P8A | P8, R41--R44 | Same two explicit harmonics, linked load, diverging two-phase coefficients, all channels, complement and outgoing FF4 fields. |
| S6th conclusion; P8B | P9, R45--R53 | Physical target antiunitary, realizable fixed parts, evaluation rank on smooth functions, real orthogonalization, phase change and exact operator cancellation reconstructed. Added the explicit harmonic-magnitude argument for Rev preserving realizability. |
| First unpaid arrow; P9 | P10 and RESULT table | Exact spatial restrictions missing from the diagnostic are enumerated. Equality outside Q is distinguished from a common-domain realization of individual columns/background. No new source estimate. |

The source's Psi_j/Phi_j/Rev notation separation is preserved.
In the independent proof, temporary D_c denotes the columnwise Rev image
and temporary mathcal K the physical-target antiunitary involution;
neither is an obstacle, source, or new project-wide symbol.

The added proof details do not change any quantifier or mathematical
conclusion. The complete diagnostic concerns abstract coefficient
growth alpha_epsilon. It is not silently identified with the actual
shifted coefficients c_j without an actual known-field moment.
No proof of general CB uniqueness or of an inner-response bound
has been inserted.

---

## Complete file: AUTHOR_NATIVE_BINDING.json

{
  "execution_backend": "PHAROS",
  "reader": "stage11r2b",
  "readback_utc": "2026-10-22 01:00:33 UTC",
  "source_id": "406a122bd52a9ad9",
  "status": "unverified",
  "fact_id": null,
  "evidence_chars": 60801,
  "source_file_chars": 60801,
  "exact_native_file_equality": true,
  "source_body_sha256": "aa3717ca4c714e93ff672e3086a1db000dfc136bcec90c7235cb0798d7c6b934",
  "sections": [
    {
      "file": "S.md",
      "body_chars": 12352,
      "native_segment_chars": 12352,
      "exact": true,
      "exact_after_one_separator_lf": false
    },
    {
      "file": "P.md",
      "body_chars": 30313,
      "native_segment_chars": 30313,
      "exact": true,
      "exact_after_one_separator_lf": false
    },
    {
      "file": "RESULT.md",
      "body_chars": 4344,
      "native_segment_chars": 4344,
      "exact": true,
      "exact_after_one_separator_lf": false
    },
    {
      "file": "SOURCE_SCOPE.md",
      "body_chars": 7173,
      "native_segment_chars": 7173,
      "exact": true,
      "exact_after_one_separator_lf": false
    },
    {
      "file": "SELF_AUDIT.md",
      "body_chars": 5566,
      "native_segment_chars": 5566,
      "exact": true,
      "exact_after_one_separator_lf": false
    },
    {
      "file": "SHA256SUMS",
      "body_chars": 380,
      "native_segment_chars": 380,
      "exact": true,
      "exact_after_one_separator_lf": false
    }
  ],
  "countertest": {
    "id": "25ba95d1109d063c",
    "status": "unverified",
    "fact_id": null,
    "evidence_chars": 7933
  },
  "obstacle": {
    "id": "0217b33e4c705223",
    "status": "open",
    "fact_id": null,
    "evidence_chars": 1292
  },
  "links": {
    "supersedes": "3fe2c8b5684df367",
    "change": "notation_only",
    "plan_id": "2c32e5da071932f5",
    "countertest": "25ba95d1109d063c",
    "obstacle": "0217b33e4c705223",
    "author_packet": "workers/stage11a/round30_finite_j_coupling"
  }
}

---

## Complete file: SHA256SUMS

1941137616ac5bfbf7eb96cd4ff1919544ac59e9bf595c8bd2576235340e1089  S.md
7fa02ac8fc9b98ee5d90179d6688362178635c62cf01557cda2377cd1079f326  P.md
15cebd37dec7558da7196181591e09629ffeb1496de12099364438666783582c  RESULT.md
03164709190aa2138e14d4847dbe55b307ebefb38599c7ad2cbd39d57ab2a96b  SOURCE_SCOPE.md
8ae02f98d0eaddafd9e760136d095ee4bb0cf1f53bf24b4b6cffd136f2108a79  CHANGE_MAP.md
40475bc958af05bf55b50fdccc0b50fcc78a4b7e67380107fb21295d2c88d089  AUTHOR_NATIVE_BINDING.json
