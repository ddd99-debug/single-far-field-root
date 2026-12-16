# NTW. What the common right null does and does not force for two physical tests

This note uses the exact three-dimensional sound-soft setting of the strict nested problem. The original plane \(p=e^{ikz}\) is never changed. The additional functions below are test fields. All normals \(\nu_D\) are material-outward, with signed boundary \(B-A\) in shell integrals. We assume coaxial symmetry, as follows for the competitor at a match. Both inner topologies are allowed. No convexity, analyticity, nonresonance or pressure nonvanishing is assumed.

## NTW-01. The family of test fields

Let \(\mathcal X\) be the axial outgoing Helmholtz solutions on \(G_A\) with inner Dirichlet trace in \(H^{1/2}\). Use the trace norm, equivalent to the \(H^1(\Omega)\) norm by the usual exterior Dirichlet estimates and the trace theorem. The trace on \(B\) is \(P\) applied to that on \(A\). Let \(\Lambda_D\) be the outgoing Dirichlet-to-Neumann map. For any smooth axial Helmholtz solution \(b\) on the closed shell define the form
\[
 {\cal F}_b(r,\psi)=
  \int_{\partial\Omega} p\,\bar\psi\,( b\,\partial_n r-r\partial_n b)\,dS
   =\int_\Omega \nabla(p\bar\psi)\cdot(b\nabla r-r\nabla b)\,dx,
          \qquad r,\psi\in\mathcal X .                               \tag{1}
\]
Here all full meridian integrals have weights \(2\pi\rho\,d\ell\) and \(2\pi\rho\,d\rho\,dz\). The form is linear in \(r\), conjugate-linear in \(\psi\). We call the kernel in the \(\psi\)-slot the physical right kernel, and the kernel in \(r\) the adjoint left kernel. These labels refer to the original tests before taking a conjugate if needed. Precisely, the two tests in (1) for \(b=\bar p,p\) are the original and phase-twisted adjoint boundary forms
\[
  \int_{\partial\Omega}\bar\psi\,(\partial_n r+ik n_z r),\qquad
  \int_{\partial\Omega}p^2\bar\psi\,(\partial_n r-ik n_z r).
\]
The right kernels at a physical match contain the actual scattered field \(s\): \(p\bar s=-1\) on both walls, so (1) vanishes by the zero divergence of \(b\nabla r-r\nabla b\). This holds for every \(b\), with no assumption that \(b\) extends across either body. A smooth added incidence does not give this trace for the outgoing part, which explains why the same right-null conclusion does not follow on the mixed walls of R998.

For \(b=\bar p\) write \(K_R,K_L\) for the two kernels. They have finite dimension and smooth traces. For instance the operator in the \(r\)-slot is the signed difference
\[
 P^*(\Lambda_B+ik\nu_{B,z})P-(\Lambda_A+ik\nu_{A,z}).
\]
The exterior Dirichlet-to-Neumann map is Fredholm of index zero from \(H^{1/2}\) to \(H^{-1/2}\) (equivalently use the energy form of N05 and the compact \(L^2\) volume and trace inclusions). Strict separation makes the term through \(B\) smoothing, and elliptic Robin regularity on \(A\) gives smoothness of the nulls of the operator and its adjoint. Thus the finite-dimensional assertions do not require a uniform \(H^m\) estimate on possible domains.

## NTW-02. An elementary local high-frequency calculation

We use that \(\Lambda_D^T=\Lambda_D\) for the *bilinear* surface pairing. This follows by Green's identity on two outgoing solutions, since their mutual Wronskian has zero integral at infinity. For a nonconstant smooth axial multiplier \(v\), the commutator \([\Lambda_D,v]\) on smooth axial data has infinite-dimensional range. For a fixed smooth axial function \(r_D\ne0\), the map
\[
         f\longmapsto p_D(f\Lambda_D r_D-r_D\Lambda_D f)                \tag{2}
\]
also has infinite-dimensional range. Both assertions survive any smooth-kernel perturbation.

Here are local details to avoid a symbol assumption at a pole or turn. Use an open patch away from the axis, with meridian arclength \(\ell\) and outward distance \(t\ge0\). On axial functions in a short smooth collar the physical operator has form
\[
 \partial_t^2+H(\ell,t)\partial_t+a(\ell,t)\partial_\ell^2
             +b_0(\ell,t)\partial_\ell+k^2,\qquad a(\ell,0)=1,
\]
with all coefficients smooth and with the radial weight term included. Take \(f_N=e^{iN\ell}\chi(\ell)\) for smooth compactly supported \(\chi\) there. Then
\[
 \Lambda_D f_N
 =e^{iN\ell}[-N\chi+i\chi'+c_0(\ell)\chi]+O_{L^2(\Gamma_D)}(N^{-1/2}) . \tag{3}
\]
Indeed insert a compactly supported extension equal near the wall to
\[
     e^{iN\ell-Nt}[\chi+N^{-1}F(\ell,Nt)] ,
\]
cut off in \(t\) within the collar. For \(\tau=Nt\), the order \(N\) equation for \(F\) is
\[
 F_{\tau\tau}-2F_\tau=H(\ell,0)\chi+
         a_t(\ell,0)\tau\chi-2i\chi'-i b_0(\ell,0)\chi .
\]
It has a quadratic polynomial solution with \(F(\ell,0)=0\) and \(F_\tau(\ell,0)=i\chi'+c_0\chi\), where \(c_0\) is independent of \(\chi\). The remaining volume residual is bounded by \(C(1+Nt)^M e^{-Nt}\) for fixed constants (allowing an enlarged polynomial for cutoff terms), hence is \(O(N^{-1/2})\) in \(L^2\). Remove it by the outgoing zero-Dirichlet volume solution, with the same bound in local \(H^2\) and thus on the \(L^2\) normal trace. For clarity, these bounds follow by extending the compact residual by zero, taking its free outgoing convolution (the local \(L^2\) bound follows by local integrability of the kernel and the \(H^2\) bound by the equation and interior elliptic estimates), then correcting its \(H^{3/2}\) trace by the continuous outgoing Dirichlet solver. This proves (3).

Apply (3) also to the amplitude \(v\chi\). The commutator gives \(i v'\chi e^{iN\ell}+o_{L^2}(1)\), up to the commutator order. Choose the patch where \(v'\ne0\). In (2), divide by \(N\) to get \(p_D r_D\chi e^{iN\ell}+o_{L^2}(1)\) on a patch where \(r_D\ne0\). Both sequences are weakly null with norms bounded below. Finite-dimensional range would contradict these two properties. A smooth kernel contributes \(o(1)\) by integration by parts. The proof uses neither meridian endpoint nor curvature restrictions.

The transfer \(P\) is smoothing by separation and has dense range on smooth axial outer traces in the \(H^{1/2}\) topology. For density, any \(H^{-1/2}\) axial charge annihilating all transferred traces in the bilinear pairing has outgoing single layer zero inside \(A\), by testing on free poles with sources there and averaging over rotations. It is then zero inside the connected \(B\) by continuation, zero on the exterior by trace and radiation, and the charge is zero by the normal jump. Thus \(P^T\) is injective as well. This argument stays valid at interior eigenfrequencies.

## NTW-03. The two universal intersections and generic simultaneous tests

Take \(b\) now from the vector space \(\mathcal X^\infty\) of smooth outgoing fields on \(G_A\). For fixed nonzero \(r\in K_L\), the map
\[
                  b\longmapsto {\cal F}_b(r,\,\cdot\,)
\]
has infinite-dimensional range. Its inner term in trace variables is (2), with the wall sign, and its outer term is smoothing as a function of \(b_A\) since \(P\) is smoothing and \(r\) is fixed smooth.

For a fixed \(\psi\in K_R\), set \(v_D=p_D\bar\psi_D\). Then
\[
 b\longmapsto {\cal F}_b(\,\cdot\,,\psi)
 \quad\text{is represented by}\quad
     P^T[\Lambda_B,v_B]P-[\Lambda_A,v_A] .                           \tag{4}
\]
Indeed move the normal derivative of \(r\) using bilinear symmetry on each wall separately. If \(v_A\) is nonconstant, NTW-02 proves infinite rank. If only \(v_B\) is nonconstant the same follows from density of \(P\), injectivity of \(P^T\) and continuity of the commutator. If both are constant, denote them by \(c_A,c_B\). Membership in \(K_R\) uses the additional seed \(\bar p\). The two wall integrals of \(\bar p\,\partial_\nu r-r\,\partial_\nu\bar p\) agree by Green in the shell and need not vanish: for an outgoing free point source with pole in \(A\), the integral is a nonzero constant times the plane value there. An axial average preserves the value since \(p\) depends only on height, including in the toroidal case. Thus \(c_A=c_B\).

It follows that the exceptional space in \(K_R\), where (4) is zero instead of infinite rank, is exactly
\[
       K_{\rm phys}=\{\psi\in\mathcal X:
               \psi_A=c\,p_A,\quad \psi_B=c\,p_B,\quad c\in\mathbb C\}.
\]
It is zero unless there is a physical match, in which case it is one-dimensional by exterior Dirichlet uniqueness. The implication to a match is literal: if \(c\ne0\), the total \(p-\psi/c\) has both full zero traces, and its remainder is outgoing. Also \(K_{\rm phys}\) is killed by every seed in (1). In contrast, no nonzero element of \(K_L\) survives every outgoing seed. This conclusion is unconditional on the existence of a match.

One can reduce these assertions to **two** simultaneous forms by arbitrarily small pure-end perturbations of the second test. For each fixed geometry and \(k\) there is a single smooth outgoing axial field \(b_*\) such that for all sufficiently small nonzero real \(\epsilon\), the pair of seeds
\[
                       \bar p,\qquad p+\epsilon b_*
\]
has right intersection exactly \(K_{\rm phys}\) and left intersection exactly zero. The second seed still has the identical coefficient-one plane plus an outgoing remainder. The test is not an extra measurement, and it is not asserted to be the actual total for a hard body.

To prove the assertion use the following finite-domain rank observation. If \(V\) is finite-dimensional and \(T_b:V\to Y\) depends linearly on a vector \(b\), and for each \(v\ne0\) the set \(T_b v\) has infinite-dimensional span, then some \(T_b\) is injective. Otherwise take one of maximal rank \(r<\dim V\), choose \(r\) vectors with independent images there, and take \(v\ne0\) in the kernel. For a direction \(b'\) with \(T_{b'}v\) outside that image, the wedge of the \(r+1\) images for \(b+\delta b'\) has nonzero linear term. This contradicts maximality. Simultaneous injectivity for finitely many such families follows by finite minors on lines, avoiding a finite set of roots.

Apply the observation on \(K_L\) and on the conjugate vector space of \(K_R/K_{\rm phys}\) using the two infinite-rank assertions. Obtain \(b_*\) making both restrictions injective. The corresponding nonzero minors for the perturbed second form are polynomials in \(\epsilon\) with nonzero top coefficients. Therefore all small nonzero \(\epsilon\) work, including when the original second seed had a nontrivial exceptional kernel. The two individual forms remain Fredholm of index zero: the first is as above, and for the second the inner multiplier \(p(p+\epsilon b_*)\) stays nonvanishing, with the remaining terms of lower order or smoothing.

Consequently varying tests while retaining the exact pure right-null identity cannot by itself impose a common adjoint partner. The displayed result does not imply that the **unperturbed** \(b=p\) has trivial left intersection, nor that the actual \(K_{\rm phys}\) is nonzero. A proof requiring a left partner from precisely the original two forms would still have to exploit their extra structure.
## NTW-04. Full two-bank twist of eigenpressures: injectivity at an axial core and rank at most one at a toroidal core

This is a different consequence of the exact **unperturbed** phase. Use both banks and the entire axisymmetric shell Dirichlet eigenspace \(E\), at the fixed \(k^2\). Suppose a pair \((\phi,\chi)\in E\times E\) satisfies
\[
            \partial_n\chi=p^2\partial_n\phi
                \quad\hbox{on the whole boundary of }\Omega,          \tag{5}
\]
where \(n\) is outward from the shell. If the inner material meets the axis, the pair must be zero. If it misses the axis, the space of all pairs has complex dimension at most one. This uses the longitudinal primitive from 58-PV1 but keeps the inner harmonic residue, as required for a shell.

Extend the two fields by zero. Put \(a=\bar p\chi,\ b=p\phi,\ h=(a+b)/2,\ g=(a-b)/(2i)\). Neither \(h\) nor \(g\) is assumed real. For \(H=-\Delta-k^2\), the zero extension has \(H\phi=(\partial_n\phi)\,dS_{\partial\Omega}\), and similarly for \(\chi\). Hence with \(\mu=p\,(\partial_n\phi)\,dS_{\partial\Omega}\),
\[
              -\Delta h+2k\partial_z g=\mu,\qquad
              -\Delta g-2k\partial_z h=0 .
\]
The vertical integral of \(g\) is compactly supported and harmonic on the whole transverse plane by the second identity, so vanishes. It follows that
\[
 G(X_\perp,z)=\int_{-\infty}^z g(X_\perp,t)\,dt
\]
is compactly supported, with \(\partial_zG=g,\ -\Delta G=2kh\); the integration constant in the latter identity is zero by compact support. Since \(h,g\) are compactly supported \(H^1\) functions, \(G\in H^3(\mathbb R^3)\) by the whole-space Laplacian. In particular
\[
                 (\Delta^2+4k^2\partial_z^2)G=2k\mu .                 \tag{6}
\]
In the connected exterior of \(B\), \(G\) is harmonic and vanishes near infinity, so is zero. In \(A\), \(G_z=0\) and \(\Delta G=0\). By axial symmetry and connectedness it equals \(C\log\rho+C_0\) when the material misses the axis. This follows locally by the radial harmonic equation and then throughout by continuation, without a connectedness assumption on individual vertical sections. If \(A\) meets the axis, the logarithm is forbidden by regularity and \(G\) is constant there; write \(C=0\) in that case.

Take the full three-dimensional dilation \(X\cdot\nabla\), with no constant added. Its application to \(G\) has trace zero on \(B\) and the constant \(C\) on \(A\), by the preceding formulas and global \(H^3\). Pairing (6) with this test, taking the real part and integrating by parts gives
\[
 \boxed{\quad
     k^2(\|\phi\|_2^2+\|\chi\|_2^2)
       =\tfrac12\|\Delta G\|_2^2+2k^2\|G_z\|_2^2
       = 2k\,\Re\left(\bar C\int_{\Gamma_A}p\,\partial_n\phi\,dS\right).
       \quad}                                                         \tag{7}
\]
Indeed \(\Delta(X\cdot\nabla G)=X\cdot\nabla\Delta G+2\Delta G\) and \(\partial_z(X\cdot\nabla G)=X\cdot\nabla G_z+G_z\); the real part from \(X\cdot\nabla\) in dimension three is \(-3/2\) times the relevant squared norm. Approximation in \(H^3\) on a common compact support justifies the distributional pairing. The first equality is the parallelogram identity. Thus \(C\) is injective on the vector space of pairs, proving the assertions. The inner integral is also an injective scalar functional there.

A possible real phase defect on the full meridian is included: if \(e\in E\) has \(\bar p\,\partial_n e\) real on both walls, take \(\chi=e,\ \phi=\bar e\). The toroidal log term in (7) cannot simply be suppressed.

### Exact physical application and its one-bank limitation

At a genuine match let \(u\) be the inner total restricted to the shell and let \(s=u-p\). In the adjoint \(r\)-slot of the second form, \(r=s,\ b=p\) gives
\[
       {\cal F}_p(s,\psi)
          =\int_{\partial\Omega}p^2\bar\psi\,\partial_n u .
\]
If this vanishes against **all** Helmholtz fields smooth on the closed shell, then (5) holds with \(\phi=u\): take the outgoing single layer of \(p^2\partial_n u\) on the shell boundary. Testing by conjugates of fundamental kernels with poles in both complementary open sets makes it zero on those sets. The potential is continuous, satisfies the shell equation, and its conormal is the prescribed density by the jump or the distributional equation. Axisymmetry follows by averaging. Conversely (5) implies the vanishing by Green's formula. Therefore such a full adjoint coincidence with the actual scattered field is impossible for an inner body meeting the axis. For a toroidal inner material it would require a nonzero backscattered amplitude: the integral in (7) is exactly \(F_A(-d)\), since \(n=-\nu_A\) there and the physical pressure formula is \(F_A(\theta)=-\int_{\Gamma_A}e^{-ik\theta\cdot X}\partial_{\nu_A}u\). The same reduction works for any outgoing partner whose shifted conormal is an actual twisted shell pressure.

Only tests with poles in \(A\) are automatic for a one-bank adjoint condition. The exterior vanishing of that layer does not follow, and (7) cannot be applied from the one-bank hypothesis alone. Also the existence of a match gives \(s\) in the physical right kernels, not the adjoint left kernels.

### Why the axial dilation does not eliminate the logarithm

The test \(z\partial_z G\) vanishes in both complementary components. It yields
\[
           0=2\|\nabla g\|_2^2-2k^2(\|h\|_2^2+\|g\|_2^2).
\]
But testing the two second-order identities above with \(h,g\), using zero traces and taking real parts, gives \(\|\nabla h\|^2=\|\nabla g\|^2\). Each of \(a,b\) is a unit-plane modulation of a shell eigenfunction, so its gradient squared norm is \(2k^2\) times its squared norm by the eigenvalue identity and vanishing integrated axial current. The latter follows by testing the conserved current with \(z\) and using the two zero traces. The axial dilation identity is exactly the combination of these facts, with no restriction on \(C\).

Finally (5) gives no automatic new condition on a mixed double wall either. Its right-null interpretation relies on \(s/p=-1\) on the full walls and on \(s\) outgoing after subtracting precisely the unit plane. With a smooth added incident field one cannot keep both properties.

## NTW-05. The exceptional physical pressure must have the opposite plane phase on both full walls

The rank assertion in NTW-04 gives an additional strong restriction for the remaining topology. If the two-bank adjoint test there holds with \(\phi=u\), then there is a single unit-modulus constant \(\gamma\) such that
\[
           p\,q_D=\gamma a_D,\qquad a_D\ \text{real on }\Gamma_D,
                      \qquad D=A,B.                                   \tag{8}
\]
Indeed the involution \((\phi,\chi)\mapsto(\bar\chi,\bar\phi)\) preserves (5) and the entire axial shell space. If the pair is nonzero, the space has dimension one by (7). The involution therefore takes it to a unit multiple of itself, so \(\chi=\eta\bar\phi\) with \(|\eta|=1\). The equation \(p^2q_D=\eta\bar q_D\) gives (8) with \(\gamma^2=\eta\). No division by pressure values occurs. Conversely (8) implies (5) by taking \(\chi=\gamma^2\bar u\), and thus gives precisely the full test in NTW-04.

In particular the one-bank adjoint test in the unperturbed phase-twisted form at the special candidate \(r=s\) has no reason to carry through to the full test from an abstract kernel count. The latter would require (8), with the **same** constant on both banks, as well as a nonzero back amplitude and a toroidal inner body. For clarity the pressure moment of the genuine outgoing transverse derivative adds the necessary condition
\[
       \int_{\Gamma_D}\nu_z(1-\nu_z^2)|q_D|^2\,dS
            =k^2\int_{S^2}(1-\omega_z^2)|f_D(\omega)|^2\,d\omega>0,
                    \qquad f_D=F_D/(4\pi).                            \tag{9}
\]
To verify it, each horizontal derivative \(Y_j=\partial_{x_j}U_D\), \(j=1,2\), is outgoing because the incident coefficient-one plane is annihilated. Its wall value is \(\nu_j q_D\). The Hessian formula at a zero Dirichlet wall gives \(\partial_\nu Y_j=(e_j-\nu_j\nu)\cdot\nabla_\Gamma q_D-H\nu_j q_D\), with \(H=\operatorname{div}\nu\). Formula (8) makes \(\Im(\bar Y_j\partial_\nu Y_j)=k\nu_z\nu_j^2|q_D|^2\). Apply the Helmholtz flux law and sum, using the amplitudes \(ik\omega_j f_D\). Nontransparency implies strictness. In contrast the complete axial force obeys \(\int_{\Gamma_D}\nu_z|q_D|^2=-2k^2\int_{S^2}(1-\omega_z)|f_D|^2<0\) for this pure incidence. This last relation follows also from the stress in NPN-05. The two signs are compatible for a general signed distribution of weighted normals. No pointwise sign of \(\nu_z\) is assumed.

The actual unresolved issue is the original pair of one-bank conditions with a possibly different left solution, and ultimately whether the genuine right member exists. Nothing here supplies an independent incoming test from the restriction to outgoing test fields.
