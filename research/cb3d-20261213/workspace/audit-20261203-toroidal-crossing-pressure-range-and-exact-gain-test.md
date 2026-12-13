# Radiation of the second toroidal state and an exact real-gain test

## Statement

The [toroidal Mathieu crossing](./audit-20261203-mathieu-spectral-flow-physical-two-phase-toroidal-seed.md) can be chosen with its real quadrature \(W=\cos(kz)-(cM/2)Hh\) strictly of one sign inside the innermost solid torus \(C\); \(c=k/(8\pi^2)\). Here \(h\) is the far field of a compact real source in \(C\), \(M>0\), and \(D\) is the outer solid torus. The wavenumber \(k^2\) is then the simple **first** Dirichlet eigenvalue of the true three-dimensional \(C\). Write \(E\) for the real axisymmetric shell Dirichlet eigenspace at \(k^2\), with \(\dim E\ge2\).

For \(v\in E\) use the outward normals of the two solids to take the shell conormals \(q_C(v),q_D(v)\). The compact radiation map and real interior field are
\[
 \begin{split}
 h_v(\omega)&=-\int_{\partial C}e^{-ik\omega\cdot y}q_C(v)(y)\,dS_y
             =-\int_{\partial D}e^{-ik\omega\cdot y}q_D(v)(y)\,dS_y,\\
 A(v)(x)&=\int_{\partial D}\frac{\cos(k|x-y|)}{4\pi|x-y|}
                               q_D(v)(y)\,dS_y,\qquad x\in D .
 \end{split}                                                       \tag{1}
\]
The kernel of \(v\mapsto h_v\) on \(E\) is precisely the span of \(W|_{D\setminus\bar C}\). Thus its rank is \(\dim E-1\) and every independent second state has a nonzero physical compact-source far field.

For these walls let \(s_h\) be the true outgoing wave emitted by the specified compact source of pattern \(h\). For a prescribed real gain \(\lambda\), the candidate \(e^{ikz}+iM(s_h+\lambda Hh)\) vanishes on **both complete walls** exactly when some \(v\in E\) satisfies
\[
         h_v=Mh,\qquad A(v)=\sin(kz)+(2\lambda/c)\cos(kz)
                                      \quad\text{in }D .             \tag{2}
\]
The first test is membership in a finite-dimensional real angular subspace. If it holds, it gives a unique \(v_0\) orthogonal to \(W\) in \(L^2(D\setminus\bar C)\) with the requested pattern. For an unspecified real gain, the second test is then
\[
           A(v_0)-\sin(kz)\ \in\operatorname{span}_{\mathbb R}
                                     \{W,\cos(kz)\}\quad\text{in }D. \tag{3}
\]
The cosine coefficient equals \(2\lambda/c\), and determines it uniquely. At the original gain zero only the \(W\) term is allowed in (3). Both membership tests can be computed as squared orthogonal projection residuals involving finitely many whole-domain inner products, using an actual shell eigenbasis. Their exact vanishing gives the true physical match.

## Proof

For the original finite path of elliptic coordinates the zeroth angular Mathieu function is positive and its even radial factor is positive before the first radial zero after fixing its sign at the origin. On the closed part of the enclosed planar disks bounded away from that simple zero the minimum is uniformly positive, by compactness in the focal parameter and spatial position. In the thin collar the radial derivative has a fixed nonzero sign until the moved simple zero. Choose the local lift, Herglotz approximation and real-source interpolation errors small enough throughout the **whole enclosed disks**, which were inside the smaller Runge tube in the crossing proof. This gives the claimed strict sign in each perturbed inner solid. A one-sign Dirichlet eigenfunction of a connected smooth bounded solid is its simple first eigenfunction by the strong maximum principle and orthogonality to the positive ground state. This argument applies in the full three-dimensional solid.

Put \(\Omega=D\setminus\bar C\) and \(S_X^\pm q(x)=\int_{\partial X}e^{\pm ik|x-y|}q(y)/(4\pi|x-y|)\,dS_y\). Green's identity for the compact zero extension gives
\[
          {\bf1}_{\Omega}v=S_D^+q_D(v)-S_C^+q_C(v).
                                                                    \tag{4}
\]
The signs in (4) account for the reversed inner normal of the shell. The two far fields therefore coincide, giving (1). For real \(v\), \(h_v(-\omega)=\overline{h_v(\omega)}\).

If \(h_v=0\), Rellich makes \(S_C^+q_C(v)\) zero outside \(C\). Its interior solution has zero Dirichlet trace. Its inner conormal equals \(q_C(v)\): the exterior conormal is zero and the outer-minus-inner conormal jump of the outgoing single layer is \(-q_C(v)\). The interior solution is a multiple of \(W\), since the inner eigenspace is simple. On the inner wall this gives the shell \(v\) the same Dirichlet and shell-side conormal data as that multiple of \(W\). Unique continuation across the wall with equality of these data makes them identical on the connected shell. Conversely \(S_C^+q_C(W)=W\) inside \(C\) and vanishes outside by the interior Green formula, so \(h_W=0\). The same formula on \(D\) gives \(A(W)=W\) in \(D\).

The real part of the proposed total is the given \(W\). Its imaginary part is
\[
                  E_{\rm phys}=\sin(kz)+M\Re s_h+M\lambda Hh .
\]
Suppose the full traces vanish. Then \(E_{\rm phys}|_\Omega\in E\), and on the inner wall the actual scattered wave has its sound-soft single-layer representation with full total conormal \(q_C(W)+i q_C(E_{\rm phys})\) and a minus sign. The \(W\) layer vanishes in the connected exterior, giving \(M s_h=-S_C^+q_C(E_{\rm phys})\) there. Thus \(h_{E_{\rm phys}}=Mh\). Taking real parts in (4) now gives \(A(E_{\rm phys})=\sin(kz)+M\lambda Hh\) in the shell and hence by analyticity throughout \(D\). Since \((cM/2)Hh=\cos(kz)-W\), the eigenfunction \(v=E_{\rm phys}+(2\lambda/c)W\) satisfies (2).

Conversely (2) identifies \(M s_h=-S_C^+q_C(v)\) outside the inner solid by Rellich, since both outgoing fields have the same far field and their sources are contained in \(\bar C\). In (4) it follows that \(v=\sin(kz)+(2\lambda/c)\cos(kz)+M\Re s_h\) throughout the shell. Subtracting \((2\lambda/c)W\) gives exactly \(E_{\rm phys}\). Its two Dirichlet traces are zero. Thus the linked wave in (2) is indeed the common physical scattered wave at that gain.

The proved kernel description reduces (2) to (3), with the scalar multiple of \(W\) absorbed into the choice of \(v\). The real functions \(W,\cos(kz)\) are independent in \(D\): otherwise real analytic continuation makes them proportional everywhere, and their two plane atoms first give proportionality constant one, then \(Hh=0\), contradicting the nonzero seed pattern. For any \(v\in E\) the trace \(W|_{\partial C}=0\) also gives the identity
\[
                 \Re h_v(e_3)=(cM/2)\Re\langle h,h_v\rangle_{L^2(S^2)} .
\]
It follows simply by integrating \(W\) against the real \(q_C(v)\) and using (1). For \(h_v=Mh\) this recovers the scalar optical condition. It does not establish the two function-space equalities in (2) for the constructed crossing.
