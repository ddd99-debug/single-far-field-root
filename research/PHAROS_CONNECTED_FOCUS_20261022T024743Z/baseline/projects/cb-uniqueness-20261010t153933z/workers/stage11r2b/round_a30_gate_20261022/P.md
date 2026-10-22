# Complete proof of the actual-domain finite-window theorem and both diagnostics

This proof includes all carrying arguments internally. The only accepted
predecessor used is ccec61f8b1a236b2 for the original strictly nested
field identification in Section 1. Its complete native statement was read;
no boundary-control or adjoint conclusions of that fact are invoked.
All of (S1) is assumed. In particular no additional reference-neighborhood
claim is imported from f0504a2b98a31670.

The statement specifies Euclidean coefficient norms and induced operator
norms throughout. The form inverse in Section 2 maps the continuous
bilinear q-dual into the q-energy space. The finite dimension may vary
with j; all bounds below either act on coefficient columns directly or
use the fixed ambient upper bound M. No estimate silently changes from
operator norm to Frobenius norm.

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

Apply the strict-nesting identification in accepted fact
\(\texttt{ccec61f8b1a236b2}\) to \(D_-=B_j,D_+=D_j\).
Its fixed \(k,d\), coefficient-one plane, full FF4 equality,
smooth complete walls and connected own exteriors are exactly (S1).
It gives equality on \(G_{D_j}\) and zero trace of the inner
field on the entire outer wall. Here is also its direct entrance
argument, retained to make all subsequent source restrictions explicit.
Equal far fields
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
This asymptotic follows directly by writing the sphere integral
as \(\int_{-1}^1 e^{ikr t}A_\theta(t)\,dt\), where
\(A_\theta(t)\) is the azimuthal average of the smooth density
on the circle with \(e\cdot\theta=t\), using its angular measure.
The average extends smoothly to both endpoints, with
\(A_\theta(1)=2\pi h(\theta)\) and
\(A_\theta(-1)=2\pi h(-\theta)\). Two integrations by parts
give (R22) uniformly in \(\theta\). Apply the same procedure
to the differentiated integral with density \(ik t A_\theta(t)\)
to control its radial derivative, as required for the flux.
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

For completeness, the explicit statement of the diagnostic's
sequence-space block uses the form domain
\(\{(x,v)\in\mathbb C^2\oplus\ell^2(\mathbb N):
\sum_n(2K+n)|v_n|^2<\infty\}\).
On its complementary summand,
\[
 \operatorname{Re}a_{\rm comp}(v,\bar v)
   =\sum_n(K+n)|v_n|^2
   \ge\tfrac12\sum_n(2K+n)|v_n|^2.
\]
The bounded inverse from the reference-energy dual to that space
has norm at most two by exactly this inequality. This is the full
infinite block, not a finite truncation. The positive retained
reference values are \(K+\varepsilon^2 a_a\); for each fixed pair
of real \(a_a\), take \(\varepsilon\) small enough that they lie
in \((0,2K]\). No physical Dirichlet geometry is assigned to this
abstract reference form.

The observation class \(Y_L\) in the statement is paid by (R44),
(R47), and their finite linear combinations. Finite harmonic fields
are smooth near the closed exterior of \(Q\). The scattered
Herglotz responses of \(D_*\), whose closure lies strictly inside
\(Q\), are smooth in a full neighborhood of \(S_L\) and have
finite \(H^1\) norm in \(B_{2L}\setminus\overline Q\).
The coefficient-magnitude argument after (R47) preserves this
annular \(H^1\) class under \(\operatorname{Rev}\).
For a solution with \(L_kz=0\) in that annulus, its Dirichlet
trace is in \(H^{1/2}(S_L)\), and its weak radial conormal trace
is in \(H^{-1/2}(S_L)\): integration by parts against an
\(H^1\) extension of a sphere trace defines the latter functional,
bounded by \(\|z\|_{H^1}\). A cutoff near the other annular
boundary makes this definition independent of the chosen extension.
These same arguments apply on every larger fixed sphere. Equal
FF4 fields in (R53) are equal outgoing solutions by their complete
sphere expansions, so both weak Cauchy traces agree exactly.
There is no claimed analytic-wall norm or positive complex-width
estimate requiring a further propagation margin.

