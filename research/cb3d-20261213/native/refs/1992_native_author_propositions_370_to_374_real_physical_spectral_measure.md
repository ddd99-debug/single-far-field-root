# Proposition 370. A single Hermitian form from the column, with a test for the complete physical charge on arbitrary supports

## statement

Let \(F\) be one genuine FF4 of the prescribed experiment. Set \(L=-\Delta-k^2\), \(f=-F\), \(b=k/(16\pi^2)\). For a compact set \(C\) use the complex Hilbert space
\[
 X_C=\{\mu\in H^{-1}(\mathbb R^3):\operatorname{supp}\mu\subset C\}.
\]
Use pairings conjugate linear in the first variable. Define, with unnormalized angular area,
\[
 E\mu(\theta)=\widehat\mu(k\theta),\quad E^*w(x)=\int_{S^2} e^{ik\theta\cdot x}w(\theta)\,d\theta,\quad
 R\mu=\frac{\cos(k|x|)}{4\pi |x|}*\mu .
\]
The following functions and Hermitian forms use only the data, the prescribed plane \(p\), and the test support. Here \(a c^*\mu=a\langle c,\mu\rangle\) and the subscript \(\perp\) denotes orthogonal projection off \(\mathbb C f\).
\[
 \begin{split}
 g&=E^*f/\|f\|^2,\qquad h=p-i b E^* f,\qquad c=\Re f(d),\\
 K_t&=R-h g^*-g h^*+c gg^*+tE^*\Pi_{\perp} E,\qquad t\in\mathbb R,\\
 B_t(\lambda,\mu)&=\langle\lambda,K_t\mu\rangle .
 \end{split}                                                     \tag{370.1}
\]
For each fixed compact \(C\) there is a finite threshold above which both the number of negative directions and the null space of \(B_t\) on \(X_C\) are constant. More precisely the maximal dimension of a nonpositive subspace then equals that for \(B_0\) restricted to \(Y_C=\{\mu\in X_C:E\mu\in\mathbb C f\}\), and the radical is exactly \(Y_C\cap\operatorname{rad}(B_0|_{X_C})\).

Let \(D\) be an original test solid. More generally it can be a bounded Lipschitz open material with connected full exterior. On \(X_{\bar D}\) the eventual radical is nonzero **if and only if** the physical FF4 of \(D\) equals \(F\). In this case it is exactly the complex line of the true charge \(q_D=-L U_D^0\), with \(U_D^0\) the total extended by zero into the material. For a smooth solid \(q_D=(\partial_{\nu_D}U_D)\,dS\). Moreover, writing \(N_D\) for the count of Dirichlet eigenvalues of \(-\Delta\) on \(D\) **at most** \(k^2\), with multiplicities, the eventual negative index is \(N_D\) at a match. At any test solid the eventual maximal nonpositive dimension is either \(N_D\) or \(N_D+1\).

## proof

Use the Fourier transform with kernel \(e^{-ix\cdot\xi}\). On compactly supported sources the outgoing resolvent has the explicit form
\[
 S^+\mu=\frac{e^{ik|x|}}{4\pi |x|}*\mu=R\mu+i b E^*E\mu .
\]
This follows by integrating a plane over the sphere. Its FF4 is \(E\mu\), also for \(H^{-1}\) sources by uniform kernel asymptotics with one derivative in the source. The true charge satisfies \(S^+q_D=p-U_D^0\) by the distributional equation and uniqueness of an entire outgoing solution. In particular it is supported on the whole boundary in the sense of containment, and has transform \(-F_D\). For a smooth wall the sign follows by integration by parts with the solid-outward normal. These facts only require the zero trace and local finite energy in the Lipschitz case. For the genuine datum \(f\ne0\), since a zero pattern would make the incident plane vanish on a whole wall. Taking the imaginary part of \(\langle q_D,S^+q_D\rangle=\langle q_D,p\rangle\) at any realizer gives
\[
              -\Im f(d)= b\|f\|^2 .
\]
Here \(U_D^0\) has zero trace, so pairs to zero with the boundary distribution. Equivalently, it is locally the \(H^1\) limit of functions cut off away from the closed material. The latter follows from the Dirichlet trace condition on a Lipschitz exterior.

For **any** charge with \(E\mu=f\), we now have \(\langle g,\mu\rangle=1\), \(\langle\mu,h\rangle=\overline{f(d)}-ib\|f\|^2=c\). Consequently
\[
                    K_t\mu=S^+\mu-p .                               \tag{370.2}
\]
This is an identity in the whole space. For any compactly supported \(v\in H^1(\mathbb R^3)\),
\[
                    E Lv=0,\qquad K_t Lv=v .                         \tag{370.3}
\]
The second assertion follows from the fundamental solution identity or outgoing uniqueness. Pairings with local fields always use a cutoff equal to one near the supports.

**Stabilization.** With the Hilbert metric induced by the Yukawa resolvent \((-\Delta+1)^{-1}\), the representing operator of \(B_0\) on \(X_C\) is the identity plus a compact selfadjoint operator. Indeed the difference of the radial kernels of \(R\) and the Yukawa resolvent is bounded near zero with bounded first derivatives and second weak derivatives \(O(1+1/|x|)\) on bounded sets. This follows by expanding the two numerators, with no point term since the first derivatives are bounded. With fixed compact cutoffs in both variables it and its first derivatives in each variable including the mixed derivatives are square integrable. Such a kernel gives a compact map \(H^{-1}\to H^1\), by approximation by finite sums of separated smooth functions in that mixed norm, or the Hilbert–Schmidt criterion after applying one Bessel factor in each variable. In particular (370.2) is locally \(H^1\). The entire correction has finite rank and \(E\) is compact on \(X_C\) by smoothness. The same assertions hold on any closed subspace.

Let \(Z\) be the finite-dimensional nonpositive spectral space for \(B_0\) compressed to \(Y_C\). If arbitrarily large positive \(t_j\) have a nonpositive subspace of dimension greater than \(\dim Z\), it contains a unit vector \(\mu_j\) orthogonal to \(Z\). Pass to a weak limit \(\mu\). Since \(B_0\) is bounded and \(t_j\|\Pi_\perp E\mu_j\|^2\) is bounded, \(\mu\in Y_C\). Weak lower semicontinuity of the norm squared and compactness of the remaining term give \(B_0(\mu,\mu)\le0\). But \(\mu\perp Z\), so \(\mu=0\). Then \(B_0(\mu_j,\mu_j)\to1\), impossible. The space \(Z\) itself stays nonpositive. For all sufficiently large \(t\) every radical vector thus belongs to \(Z\), since adjoining a radical vector to \(Z\) would still give a nonpositive subspace. On \(Z\) the positive penalty has zero pairing with every charge. This proves the two stabilization assertions, with negative index obtained by subtracting the radical dimension.

**Full supports.** The silent subspace of \(X_{\bar D}\) is precisely \(L H^1_0(D)\), with functions extended by zero. Indeed the outgoing potential of a silent source vanishes by Rellich and continuation throughout the connected exterior, hence belongs to \(H^1_0(D)\) by the Lipschitz trace property. Conversely use (370.3), which also proves injectivity on these functions. The restricted Hermitian form on this subspace is
\[
 B_t(Lv,Lw)=\int_D(\nabla\bar v\cdot\nabla w-k^2\bar v w).
\]
Its maximal nonpositive dimension is \(N_D\) by the Dirichlet spectral decomposition. The silent space has codimension at most one in \(Y_{\bar D}\).

A silent charge in the radical on \(X_{\bar D}\) is zero, since (370.3) and testing with interior sources force \(v=0\) in \(D\). Thus any eventual nonzero radical can be normalized to \(E\mu=f\). By (370.2), \(p-S^+\mu\) vanishes in \(D\) and has zero exterior trace. It is the total of the original plane throughout the connected own exterior by exterior uniqueness. This yields both \(F_D=F\) and \(\mu=q_D\) globally. Conversely, at equality \(K_t q_D=-U_D^0\) annihilates every charge in \(X_{\bar D}\), by the same exterior cutoff argument used for the optical identity. Then
\(Y_{\bar D}= L H^1_0(D)\oplus\mathbb C q_D\)
as a direct, form-orthogonal sum. This gives the stated counts with every Dirichlet resonance included. In particular no arbitrary interior eigenfunction has been added to the physical source.

# Proposition 371. A uniform index formula on all interior cuts, including the complete union of any finite family of realizing walls

## statement

Take a nonempty finite family of realizers of \(F\), allowing a single member. Let \(E_\infty\) be their unbounded common fluid, \(H=\mathbb R^3\setminus E_\infty\) the closed filled region, \(O=\operatorname{int} H\), and \(U_*\) the common total on \(E_\infty\) extended by zero elsewhere. Use \(q_*=-L U_*\). Set
\[
 {\cal Z}_H=\{v\in H^1(\mathbb R^3):\operatorname{supp}v\subset H\},\qquad
 Q(v,w)=\int_{\mathbb R^3}\big(\nabla\bar v\cdot\nabla w-k^2\bar v w\big).
\]
Write \(N_H^*\) for the maximal nonpositive dimension of \(Q\) on \({\cal Z}_H\). This is the usual closed-endpoint Dirichlet count \(N_O\) when \(O\) is Lipschitz with \(\bar O=H\). On arbitrary bounded open \(V\) use the ordinary Dirichlet count \(N_V\) and eigenspace \({\cal E}_V=\ker(-\Delta^D_V-k^2)\) in \(H^1_0(V)\), extended by zero.

There is a **single** finite number \(t_0\) such that for every \(t\ge t_0\) and every compact \(C\) with \(\partial H\subset C\subset H\), the form (370.1) satisfies
\[
 \begin{split}
   n_-(B_t|_{X_C})&= N_H^*-N_{O\setminus C},\\
   \operatorname{rad}(B_t|_{X_C})&=\mathbb C q_*\ \oplus\ L{\cal E}_{O\setminus C}.
 \end{split}                                                       \tag{371.1}
\]
In particular the form is nonnegative on the boundary alone if \(O\) is Lipschitz. For the union \(C\) of all the complete walls, the subtracted count runs over **all** bounded cells, with the hidden common fluid included. For every realizer \(D\) in the family, its physical charge \(q_D\) belongs to this union's radical exactly when \(U_D^0\) vanishes on all the walls. No branch agreement in a bounded common chamber is used in this test.

## proof

The fields agree on \(E_\infty\) by Rellich and continuation. At its frontier there is a physical wall and the common total tends to zero. The frontier is contained in the union of the complete walls: at a point in the open intersection of all fluids a small ball lies in just one component. On compacts, \(U_*\) is Lipschitz, by the gradient bound on the common fluid and the zero boundary values. To bound the difference on a segment leaving the fluid, use the two end intervals up to the first exits. Local truncation away from the zero value gives approximation in \(H^1\) by functions supported away from \(H\), after a compact cutoff. Indeed truncate each real and imaginary part toward zero by a positive number and use vanishing of the gradient almost everywhere on a constant level. Thus \(U_*\) annihilates \(X_H\). Also \(q_*\in X_{\partial H}\), \(S^+q_*=p-U_*\) and \(E q_*=f\), with the notation of Proposition 370. In particular \(q_*\) belongs to the radical on \(X_H\) for all \(t\).

The silent space in \(X_H\) is \(L{\cal Z}_H\) by exactly the exterior argument of Proposition 370. The form on it is \(Q\) and the space with emission in \(\mathbb C f\) adds just \(\mathbb C q_*\). A silent vector \(Lv\) in the radical on \(X_H\) has \(v=0\) in \(O\) by interior tests, and \(v=0\) almost everywhere outside \(O\) since \(\partial H\) has zero volume. Stabilization on \(X_H\) therefore gives negative index \(N_H^*\) and radical \(\mathbb C q_*\) for \(t\ge t_0\). Finiteness of the count and the gap off the nonpositive spectrum of \(Q\) follow from compact embedding on a containing ball.

For the cut put \(V=O\setminus C\), \(M=L H^1_0(V)\subset X_H\). The fundamental identity (370.3) shows that
\[
                      X_C=M^{\perp_{B_t}}\quad\text{inside } X_H .
\]
Indeed annihilating those tests is exactly distributional vanishing in \(V\). The subspace \(M\) is closed and \(L\) is bounded below on \({\cal Z}_H\) with the indicated norms, since \(R Lv=v\) and \(R:H^{-1}_H\to H^1\) locally is bounded, with the entire support of \(v\) in a fixed ball. The form on \(M\) is \(Q\) on \(H^1_0(V)\), with radical \(L{\cal E}_V\), and \(M\) misses the ambient radical except at zero because its sources are silent.

For clarity quotient \(X_H\) by its one-dimensional radical, which does not change its negative index. The image of \(M\) is closed since the removed space was finite dimensional. On this quotient the ambient form is boundedly invertible by the compact perturbation property. Split off from \(M\) a nondegenerate complement to its finite-dimensional radical \(Z=L{\cal E}_V\), using the spectral splitting of the Dirichlet form. The complement's form has bounded inverse by compact embedding and norm equivalence. Hence the ambient space splits into this complement and its form-orthogonal space. The first part accounts for \(N_V-\dim Z\) negative directions. In the second nondegenerate space choose vectors dual under the form to a basis of \(Z\), possible by independence of the corresponding functionals. By subtracting linear combinations of the basis with half the dual vectors' Hermitian Gram matrix as coefficients, make their mutual Gram matrix zero. Together with \(Z\) these vectors give a nondegenerate block with matrix \(\left(\begin{smallmatrix}0&I\\ I&0\end{smallmatrix}\right)\), costing \(\dim Z\) negative directions. In its orthogonal sum with the remaining nondegenerate space, orthogonality to \(Z\) retains just \(Z\) from the block. Thus \(M^\perp\) has negative index \(N_H^*-N_V\) and radical \(Z\) in the quotient. Lifting proves (371.1), with no dependence of \(t_0\) on \(C\).

For the wall union, the open cells of \(V\) have the direct-sum Dirichlet form by the definition using compactly supported smooth functions. Its count is finite even for infinitely many cells. The charge \(q_D\) lies in \(X_C\) and \(K_t q_D=-U_D^0\). Necessity of zero on the other walls follows by testing smooth surface densities. Sufficiency follows by Lipschitz truncation away from zero as above, now away from \(C\). This also accounts for all tangencies and coincident patches.

# Proposition 372. A scalar response at the prescribed direction and its exact positive spectral measure

## statement

Take a fixed original test solid \(D\), a genuine target \(F\), and \(f,b,R,E\) as in Proposition 370. Write \(a=f(d)\ne0\), \(a_D=f_D(d)\) for \(f_D=-F_D\), and
\[
 \ell(\mu)=E\mu(d)/a,\quad g=p/\bar a,\quad E_0=E-f\ell,\quad
 K(z)= R-hg^*-gh^*+cgg^*+z E_0^*E_0,
 \qquad h=p-i b E^* f,\quad c=\Re a .
\]
Thus \(g^*=\ell\). This changes the normalization and the penalty of (370.1), keeping identities (370.2) and (370.3). For \(z\) off a discrete real set solve the following equations for \(\mu_z\in X_{\bar D}\) and \(\lambda_D(z)\in\mathbb C\):
\[
 \ell(\mu_z)=1,\qquad
             K(z)\mu_z=\lambda_D(z)g\quad\text{on }\bar D.              \tag{372.1}
\]
Equality on \(\bar D\) means pairing against every source in \(X_{\bar D}\), equivalently equality of these \(H^1_{\rm loc}\) fields in \(D\) by the zero-trace extension property. Write \(r_z=E\mu_z-f\).

For each sufficiently large real \(T\), a positive compact selfadjoint operator \(M_T\) on angular \(L^2(S^2)\), depending only on \(D,k,d,T\), gives
\[
 \begin{split}
 r_z&=(I+(z-T)M_T)^{-1}r_T,\\
 \lambda_D(z)&=\lambda_D(T)+(z-T)
              \langle r_T,(I+(z-T)M_T)^{-1}r_T\rangle,\\
 \Im\lambda_D(z)&=(\Im z)\|r_z\|^2,\qquad
 \lambda'_D(t)=\|r_t\|^2\quad(t\text{ real and regular}).
 \end{split}                                                         \tag{372.2}
\]
At \(z=ib\) the charge is exactly \((a/a_D)q_D\), and
\[
 \lambda_D(ib)=(a/a_D-1)\bar a-2ib\langle f,(a/a_D)f_D-f\rangle .       \tag{372.3}
\]
Thus \(\lambda_D\) is constant exactly for proportional columns \(f_D/a_D=f/a\), and identically zero exactly for a physical match. Equivalently the unrestricted target requires ruling out two distinct solids with identically zero response for one genuine datum, or realizing such solids. All tests here are mathematical transformations at the fixed frequency.

## proof

Write \(X=X_{\bar D}\), \(X_0=\ker\ell\subset X\) and \(E_X=E|_{X_0}\). The compression to \(X_0\) is represented by
\[
             A_z=R|_{X_0}+z E_X^*E_X ,
\]
where the first term denotes the representing operator of the restricted form in the Hilbert metric of Proposition 370. Use the same meaning of adjoints for maps into the dual of \(X_0\). This is independent of the target. On \(X_0\) the silent space is \(S=LH^1_0(D)\). Its restriction has nonpositive dimension \(N_D\) by (370.3). The stabilization proof of Proposition 370 applies on \(X_0\) with penalty \(\|E_X\mu\|^2\). A silent vector \(Lv\) in its eventual radical would give \(v=\gamma g\) on \(D\), since the annihilator of \(X_0\) on \(X\) is the line of \(g\). The zero trace of \(v\) and nonvanishing of \(p\) give \(\gamma=0\). Hence \(A_T\) has bounded inverse and negative index \(N_D\) for large \(T\). The compact perturbation property ensures a positive spectral gap from zero on its positive subspace. For nonreal \(z\) the same invertibility follows directly from the imaginary part and the silent-vector argument.

An affine trial charge with \(\ell=1\) exists, for example a multiple of a smooth compactly supported density in \(D\) pairing nontrivially with \(p\). Subtract the trial charge and invert \(A_z\) on \(X_0\) to obtain (372.1). The remaining functional on \(X\) has to be proportional to \(g\). Put
\[
                         M_T=E_X A_T^{-1}E_X^* .
\]
To prove positivity, the vectors \(A_T^{-1}E_X^*w\) are \(A_T\)-orthogonal to \(S\). A strictly negative one would enlarge the \(N_D\)-dimensional nonpositive spectral subspace of the silent restriction, contradicting the index and invertibility on \(X_0\). Thus \(M_T\ge0\), with compactness from \(E_X\). The factorization \(A_z=A_T(I+(z-T)A_T^{-1}E_X^*E_X)\) and the identity for inverting \(I+BC\) via \(I+CB\) show that the only exceptional parameters are \(T-1/m\) for positive eigenvalues \(m\) of \(M_T\). This is a discrete real set.

Subtracting (372.1) at \(T\) on \(X_0\) gives
\[
       \mu_z-\mu_T=-(z-T)A_T^{-1}E_X^* r_z .
\]
Apply \(E\). Pair the difference of the forms at \(z,T\) with \(\mu_T,\mu_z\) using Hermitian symmetry at \(T\). These give the first two formulas in (372.2). Taking the imaginary part on \(\mu_z\) gives the third, and the same mixed pairing about any real regular parameter gives the derivative.

At \(ib\), on the entire affine constraint \(\ell=1\), direct expansion gives
\[
 K(ib)\mu=S^+\mu-p-2ib g\langle f,E\mu-f\rangle .
\]
Here \(\langle h,\mu\rangle=a+ib\langle f,E\mu\rangle\), and \(a+ib\|f\|^2=c\). By the interior physical cancellation \(S^+q_D=p\) in \(D\), the proposed charge solves (372.1) with precisely (372.3). Uniqueness has just been shown. A constant response is real on regular real parameters, so \(r_{ib}=0\). Conversely this vanishing implies \(r_T=0\), hence constancy. Its value then is \((a/a_D-1)\bar a\), giving both equivalences. In particular on \([T,\infty)\) two different zeros suffice for an exact match, whereas a single zero would not yield \(r_T=0\) by this argument.

# Proposition 373. Three distinct levels of the same scalar test, including the least regular correction to the incident atom

## statement

In Proposition 372 set \(\lambda_\infty=\lim_{t\to+\infty}\lambda_D(t)\). This is real or \(+\infty\). The following alternatives and identities hold without a nonresonance condition.

1. The limit is finite precisely when some \(\sigma\in X_{\partial D}\) emits \(E\sigma=f\). For every such surface representative,
\[
                   \lambda_\infty=\langle\sigma,R\sigma\rangle-c .
\]
2. When it is finite,
\[
 \lim_{t\to+\infty} t(\lambda_\infty-\lambda_D(t))
 =\inf\{\|y\|_2^2:\ y\in L^2(S^2),\ \alpha\in\mathbb C,\
             S^+\sigma=\alpha p-E^*y\ \text{in }D,\
             \sigma\in X_{\partial D},\ E\sigma=f\}.                   \tag{373.1}
\]
The empty infimum is infinite. A finite value is attained, and the least-norm \(y\) equals \(\lim_{t\to+\infty}t r_t\) in \(L^2\). The surface and interior equations in (373.1) say exactly that illuminating the same hard wall mathematically by \(\alpha p-E^*y\) would give scattered FF4 \(F\).
3. A zero on the right in (373.1) gives a proportional column, and gives the original unit-plane match exactly when \(\lambda_\infty=0\) also. In this last case both scalar conditions are necessary.

## proof

Keep \(X_0,S,A_T,E_X\) from Proposition 372, and use \([u,v]=\langle u,A_T v\rangle\) on \(X_0\). The orthogonal \(S^{\perp_{[\,]}}\) consists precisely of charges in \(X_0\) supported on \(\partial D\): the tests against \(L H^1_0(D)\) evaluate the charge on \(H^1_0(D)\) by (370.3). Its radical is \(Z=S\cap S^{\perp_{[\,]}}\), and is finite dimensional. Modulo \(Z\) this orthogonal is a Hilbert space \(\mathcal W\) in the induced positive metric. Indeed the silent form has the Dirichlet splitting used in Proposition 371. Splitting off its nondegenerate part and the dual block for its radical exactly as there uses all \(N_D\) negative directions. The remaining nondegenerate space is positive with boundedly invertible form, isomorphic to the indicated quotient. Thus no completion adds further generalized charges.

The compact map \(J:\mathcal W\to L^2(S^2)\) given by \(J[w]=Ew\) is injective. Its Hilbert adjoint sends \(y\) to the class of \(A_T^{-1}E_X^*y\), by the orthogonality to \(S\) and the definition of the metric. Hence \(M_T=JJ^*\). Independently, the affine stationary charge \(\mu_T\) in (372.1) is supported on \(\partial D\) since \(K(T)\mu_T=\lambda_D(T)g\) in \(D\) and applying \(L\) annihilates all the entire corrections. It follows that
\[
         r_T\in\operatorname{Ran}J
     \quad\Longleftrightarrow\quad
              E\sigma=f\text{ for some }\sigma\in X_{\partial D}.
\]
In fact one uses \(w=\mu_T-\sigma\), with \(\ell(w)=0\).

Let \(m_j>0\) and \(u_j\) be the nonzero eigenvalues and corresponding orthonormal eigenvectors of \(M_T\), including multiplicity, and \(r_j=\langle u_j,r_T\rangle\). By (372.2) the limit is finite just when \(r_T\perp\ker M_T\) and \(\sum |r_j|^2/m_j<\infty\), in which case the sum is \(\lambda_\infty-\lambda_D(T)\). Indeed each eigencomponent contributes \((t-T)|r_j|^2/(1+(t-T)m_j)\) and a kernel component grows linearly. Now \(J^*u_j/\sqrt{m_j}\) form an orthonormal basis of \(\mathcal W\), by injectivity of \(J\) and \(\ker JJ^*=\ker J^*\). Thus the finite-limit condition is exactly membership in \(\operatorname{Ran}J\), and the sum equals \([w,w]\). Stationarity annihilates the mixed terms with \(w\). Hence
\[
              \lambda_\infty=B_T^{\rm norm}(\sigma,\sigma)
                    =\langle\sigma,R\sigma\rangle-c,
\]
where \(B_T^{\rm norm}\) denotes the form of \(K(T)\) in (372.1). Here \(E\sigma=f\) makes the penalty zero and the two rank-one cross terms have sum \(-2c\).

For this finite limit,
\[
  \lambda_\infty-\lambda_D(t)=
                 \sum_j\frac{|r_j|^2}{m_j(1+(t-T)m_j)} .
\]
Multiply first by \(t-T\) and use monotone convergence. The limit after multiplication by \(t\) is the same and is \(\sum_j |r_j|^2/m_j^2\), the least squared norm of \(y\) satisfying \(M_T y=r_T\) with the stated convention. If finite the orthogonal solution to this equation is the strong limit of \(t r_t\) by the same spectral expansion.

Finally for any such \(y\), put \(\sigma=\mu_T-A_T^{-1}E_X^*y\). This has \(E\sigma=f\), is supported on the wall, and (370.2) gives
\[
           S^+\sigma-p=-E^*y+\gamma g\quad\text{in }D
\]
for some \(\gamma\), by testing against \(X_0\). Conversely the interior equation in (373.1) gives exactly this equation since \(g=p/\bar a\). Testing against \(X_0\) and subtracting (372.1) yields \(\mu_T-\sigma=A_T^{-1}E_X^*y\). The exterior interpretation follows by taking the zero-trace total \(\alpha p-E^*y-S^+\sigma\) and applying outgoing uniqueness, or conversely by zero extension of that physical total. This proves (373.1). Its value is zero exactly for \(r_T=0\), so part 3 follows from (372.3).

# Proposition 374. Exact count of negative angular directions when passing to the filled exterior, with or without the forward constraint

## statement

In Proposition 371 choose one realizer \(A\) in the family. Write
\[
 {\cal V}=\{v\in{\cal Z}_H:v=0\text{ in }A\},\qquad
 N_{\cal V}=\max\{\dim V:V\subset{\cal V},\ Q|_V\le0\}.
\]
For a strict nesting with \(H=\bar B\) this is exactly \(N_{B\setminus\bar A}\). For either \(C=\bar A,H\) choose \(X=X_C\), or choose \(X=\{\mu\in X_C:E\mu(d)=0\}\) on both sides. Denote by \(A_{C,T}\) the operator of \(R+T E^*E\) compressed to the chosen \(X\), with \(E_C=E|_X\). Put
\[
                         P_C(T)=E_C A_{C,T}^{-1}E_C^* .
\]
For all sufficiently large real \(T\) the inverses exist and the angular operators are compact positive semidefinite. In **both** choices the negative index is
\[
                   n_-\big(P_H(T)-P_{\bar A}(T)\big)
                           =N_H^*-N_A-N_{\cal V}.                    \tag{374.1}
\]
The forward constraint can also be replaced by \(\langle I,\mu\rangle=0\) for any one entire Helmholtz test \(I\) with \(\langle I,q_A\rangle\ne0\). For the uncompressed choice,
\[
   P_H(T)\big(\delta_d+(T-ib)f\big)
    =P_{\bar A}(T)\big(\delta_d+(T-ib)f\big)=f .                      \tag{374.2}
\]
Here application to an angular distribution means testing its smooth entire wave on compact supports. The count in (374.1) retains any hidden fluid in \({\cal V}\), without continuing the unbounded common field into it.

## proof

The stabilization proof of Proposition 370 with penalty \(\|E\mu\|^2\) gives on the full spaces eventual nonpositive counts \(N_A,N_H^*\). Every silent radical is zero since \(Lv\) acts under the form as \(v\), which would vanish in the material interior of the respective support. The same proof applies with \(\langle I,\mu\rangle=0\), since all silent charges satisfy this constraint. An eventual radical \(Lv\) in the constrained case would give \(v=\gamma I\) in the respective interior and equality of the pairings against all of \(X_C\). On \(\bar A\) the zero trace implies \(0=\langle v,q_A\rangle=\bar\gamma\langle I,q_A\rangle\). On \(H\) use \(\langle v,q_*\rangle=0\) since \(q_*=-L U_*\) and the \(H^1\) functions \(v,U_*\) and their gradients have disjoint supports up to a volume-null set locally. Also \(\langle I,q_*\rangle=\langle I,q_A\rangle\), since \(q_*-q_A=L(U_A^0-U_*)\) with compactly supported field. Thus \(\gamma=0\) on either side. In particular \(I=p\) qualifies by the nonzero forward value. Invertibility follows by the compact perturbation property. Positivity of each \(P_C(T)\) follows as for \(M_T\) in Proposition 372. For (374.2), on the respective full supports use
\[
                 (R+T E^*E)q=p+(T-ib)E^*f
\]
in duality, for \(q_*,q_A\) respectively, and invert.

Use brackets for the form of \(R+T E^*E\) on the chosen larger space. Split off the smaller space, which has boundedly invertible form. The remaining orthogonal complement \(\mathcal Y\) has boundedly invertible form and negative index \(N_H^*-N_A\). For angular tests \(w\), the difference of the two inverse images of the functional \(\mu\mapsto\langle E\mu,w\rangle\) is its representing vector in \(\mathcal Y\) for the bracket form. Denote this vector by \(j(w)\). Thus the angular difference is represented by \([j(w_1),j(w_2)]\). The closed span of these vectors is the bracket-orthogonal of the silent space \(S\) in \(\mathcal Y\): orthogonality to all such vectors is exactly \(E\mu=0\), and taking a double orthogonal returns the closure by bounded invertibility. The negative index is unchanged on passing to this closure, by approximating any finite strictly negative Gram matrix.

Without the constraint the silent space \(S\) is \(L{\cal V}\), by (370.3) and the fact that a global \(H^1\) function zero in \(A\) annihilates all charges in \(X_{\bar A}\). With the constraint it is \(L\widehat{\cal V}\) for
\[
           \widehat{\cal V}=\{v\in{\cal Z}_H:v=\gamma I\text{ on }A
                                      \text{ for some }\gamma\in\mathbb C\}.
\]
The latter space may equal \(\mathcal V\). Otherwise it adds exactly one direction \(v\) with \(\gamma=1\). In that case the true missing field \(w_A=U_A^0-U_*\) belongs to \({\cal V}\) and satisfies
\[
           Q(w_A,u)=0\ (u\in{\cal V}),\qquad
           Q(w_A,v)=-\langle q_A,I\rangle\ne0 .
\]
Indeed \(Lw_A=q_*-q_A\), and \(q_*\) annihilates all of \({\cal Z}_H\). This uses the field on the full own fluid of \(A\). The extra direction pairs nontrivially with the old radical. Splitting off the nondegenerate part of \(Q|_{\mathcal V}\), its remaining matrix on the old radical and this direction has precisely one positive, one negative and \(\dim\operatorname{rad}(Q|_{\mathcal V})-1\) zero eigenvalues, by the nonzero pairing. The maximal nonpositive dimension therefore stays \(N_{\cal V}\).

In either case the form on \(S\) is equivalent under \(L\) to the indicated restriction of \(Q\), with the gap property by compact embedding on a ball. The dual-block splitting of Proposition 371 subtracts its maximal nonpositive dimension from the ambient negative index to obtain the negative index on \(S^{\perp_{[\,]}}\). This gives (374.1).
