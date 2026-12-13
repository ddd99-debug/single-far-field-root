# A full scattering phase turn and a signed area required by a nested one-plane collision

## Statement

Let \(A,B\) be the two original bounded smooth sound-soft CB solids with \(\bar A\subset B\), fix \(k>0,d\in S^2\), and write \(W=B\setminus\bar A\). Use the coefficient-one plane and the \(e^{ikr}/(4\pi r)\) convention. No isotopy between \(A\) and \(B\) is assumed. In the connected true exterior of \(A\) introduce the real comparison potential \(t{\bf1}_W\), \(0\le t<\infty\), for the operator \(-\Delta-k^2+t{\bf1}_W\) with zero trace on \(\partial A\). Write \(U_t(x;\omega)\) for its plane total, \(f_t=F_t(\cdot;d)\) for the column at the one fixed direction and \(\mathcal F_t\) for the integral operator of all auxiliary comparison columns on \(L^2(S^2,d\sigma)\). At \(t=0\) one has the original obstacle \(A\); \(f_t\) tends to the original column of \(B\) as \(t\to\infty\). Define
\[
 c_k=\frac{k}{8\pi^2},\quad
 m(t)=\int_W |U_t(x;d)|^2\,dx,\quad
 a(t)=\int_{S^2}\int_W|U_t(x;\omega)|^2\,dx\,d\sigma(\omega),\quad
 M=\int_0^\infty m(t)\,dt,\quad T=\int_0^\infty a(t)\,dt .
\]
These quantities are positive and finite. The lengths use the \(L^2(S^2)\) norm and its inner product \(\langle f,g\rangle=\int\bar f g\). Set \(L=\int_0^\infty\|\dot f_t\|\,dt\).

If the two original obstacles have equal complete data for the prescribed plane, the filling columns form a nonconstant closed rectifiable curve and satisfy
\[
 M=-c_k\Im\int_0^\infty \langle f_t-f_0,\dot f_t\rangle\,dt,\qquad
       \frac{2\pi}{c_k}M\ \le L^2< M T .                                   \tag{1}
\]
In particular \(c_k T>2\pi\), and some intermediate column has
\[
  \sup_{t\ge0}\|f_t-f_0\|\ \ge \frac1{c_k}\sqrt{\frac{M}{T}} .
\]
More precisely \(c_k T\) is the decrease of a continuous argument of \(\det(I+ic_k\mathcal F_t)\) from the smaller to the larger object along this monotone filling. This gives a global exclusion for the two original endpoints whenever that phase decrease is at most one full turn. All intermediate media and other columns used in \(T\) are comparison objects computed from the proposed solids; equality at the endpoints is required for only the one given plane.

For arbitrary endpoints, putting \(\delta=f_\infty-f_0\), one has the quantitative inequality
\[
 \left|M+\Re\{\delta(d)-ic_k\langle f_0,\delta\rangle\}\right|
                       \le \frac{c_k}{2\pi}\,(\sqrt{M T}+\|\delta\|)^2 .       \tag{2}
\]
This statement does not require the undeformed large or small body to be moved locally.

## Proof

**The filling and its limit.** At finite \(t\) the exterior problem with real bounded compact potential is Fredholm on a housing with the outgoing sphere DtN map. Uniqueness follows from the exterior flux identity, Rellich, and unique continuation across \(\partial B\) and in the own exterior. Equivalently use the compactly supported volume resolvent perturbation of the usual obstacle problem. Local analytic inversion gives differentiability at every finite \(t\); the angle families are smooth, including in the integrated norm. The restriction to \(W\) never vanishes identically for any unit plane, by unique continuation and the incident asymptotics.

For large \(t\) put \(\eta=(t-k^2)^{1/2}\), let \(u=U_t|_W\), \(g=u|_{\partial B}\), and \(q_B=\partial_{\nu_B}U_B(\cdot;\omega)\) for the limiting sound-soft exterior. Write \(\Lambda^+_B\) for the exterior outgoing Dirichlet-to-Neumann map with the normal pointing from \(B\) into \(G_B\). The exterior total is \(U_B\) plus the outgoing Dirichlet solution of trace \(g\). Transmission and integration by parts in \(W\) give
\[
 E_\eta=\|\nabla u\|_2^2+\eta^2\|u\|_2^2
          =\Re\langle g,\Lambda^+_B g\rangle+\Re\langle g,q_B\rangle .
\]
The inner wall term vanishes. The real part of \(\Lambda^+_B\) is bounded above in quadratic form by \(C\|g\|_{L^2(\partial B)}^2\): on the compact smooth outer wall its order-one principal symbol with this orientation is \(-|\xi|\). Subtracting a negative positive-elliptic square root with that principal symbol leaves order zero. The multiplicative trace inequality on the fixed smooth shell gives \(\|g\|_2^2\le C\|u\|_2(\|\nabla u\|_2+\|u\|_2)\le C E_\eta/\eta\) for \(\eta\ge1\). Consequently \(E_\eta\le C\|q_B\|_2^2/\eta\) after absorption. In particular
\[
  \|U_t\|_{L^2(W)}^2\le C\|q_B\|_2^2\eta^{-3},\qquad
  \|g\|_{L^2(\partial B)}\le C\|q_B\|_2/\eta .
\]
Both estimates are uniform in real incidence by smooth dependence on \(\omega\). The outgoing field for boundary trace \(g\) has FF4 \(\int_{\partial B}g\,q_{B,k,-\theta}\,dS\), so its full far field tends to zero uniformly in the two real angles. This proves the asserted hard endpoint and integrability of \(m,a\), also allowing arbitrary handles. At finite \(t\) all angle norms involved are continuous.

**An exact scalar identity for the one column.** The outgoing derivative for incidence \(d\) has volume forcing \(-{\bf1}_W U_t(\cdot;d)\) for the same operator. Green's bilinear identity gives
\[
                \dot f_t(\theta)=-\int_W U_t(x;d)U_t(x;-\theta)\,dx .         \tag{3}
\]
Indeed for any compactly supported forcing \(g\) its outgoing field with zero obstacle trace has far-field coefficient \(\int g(x)U_t(x;-\theta)\,dx\). This follows by the symmetric Dirichlet Green kernel and its large-distance plane asymptotic, or by Green's identity with the total for \(-\theta\) on expanding spheres. Conjugation of a physical total uses the same real potential. Its expansion as a free outgoing layer of the compact wall and volume sources gives
\[
 \overline{U_t(x;d)}=U_t(x;-d)
       -ic_k\int_{S^2}\overline{f_t(\theta)}\,U_t(x;-\theta)\,d\sigma(\theta).
\]
For clarity, the incoming kernel in the conjugate is replaced by the outgoing one. The difference uses \(\Phi^+-\Phi^-=ic_k\int_{S^2}e^{ik\theta\cdot(x-y)}\,d\sigma(\theta)\). Hence the incident part for the conjugated total is \(p_{-d}-ic_k\int\bar f_t(\theta)p_{-\theta}\,d\sigma(\theta)\); the remaining correction is outgoing. Linearity and uniqueness give the identity on the whole own fluid. This is the usual time-reversal identity with the same compact real volume potential included.

Substituting in (3) yields the complex equality
\[
                \dot f_t(d)-ic_k\langle f_t,\dot f_t\rangle=-m(t).           \tag{4}
\]
There are no mixed-frequency or varied-direction derivatives in (4). Cauchy–Schwarz in \(W\) gives \(\|\dot f_t\|^2\le m(t)a(t)\), with strict inequality. Equality would make \(U_t(\cdot;-\theta)\) proportional to \(\overline{U_t(\cdot;d)}\) on \(W\) for almost every \(\theta\). Both solve the same real equation; continuation propagates proportionality to infinity. The plane parts there would have distinct directions for every \(\theta\ne d\), whereas the spherical remainders are \(O(r^{-1})\), incoming or outgoing. The mean-square test on a ray with distinct projected directions rules this out. Thus \(L<\sqrt{M T}\) after integration and a second Cauchy–Schwarz inequality; strictness follows already on a compact interval because the pointwise deficit is positive and continuous. Equation (4) also implies \(\dot f_t\) cannot vanish identically as a function of angle at any finite \(t\).

**Area, length and determinant.** When the endpoint columns coincide, integrate the real part of (4). The forward endpoint term and the term with constant \(f_0\) vanish, giving the first identity of (1). Every rectifiable closed curve \(w\) in a complex Hilbert space of length \(L\) satisfies
\[
 \left|\Im\oint\langle w,dw\rangle\right|\le L^2/(2\pi).
\]
For nonzero length reparameterize by arclength, subtract its mean and apply the periodic Wirtinger inequality and Cauchy–Schwarz; the constant-speed curve has squared derivative integral \(L\) on the interval of length \(L\). This proves (1). Bounding the same integral by \(\sup\|f_t-f_0\| L\) proves the lower excursion. For open endpoints append the straight chord back to zero to \(w=f_t-f_0\). Its chord contributes no imaginary integral, and the closed length is at most \(L+\|\delta\|\). Integrating (4) now proves (2).

At real finite \(t\), \(S_t=I+ic_k\mathcal F_t\) is the unitary scattering operator with angular normalization used here. Unitarity follows from the outgoing flux identity for finite Herglotz superpositions, first on smooth angular densities and then on \(L^2(S^2)\); realness, time reversal and reciprocity give the inverse (equivalently an isometry of the form identity plus compact is onto). The integral operator is trace class by smoothness of its kernel on the compact sphere. Differentiating with (3) gives a product of two Hilbert–Schmidt operators, each with squared Hilbert–Schmidt norm \(a(t)\); thus \(\|\dot{\mathcal F}_t\|_1\le a(t)\), with local trace-norm differentiability, and the hard endpoint is attained in trace norm by integrability and the identified pointwise limit. Now integrate (4) over true real incident directions in place of \(d\). Diagonal evaluation of the smooth differentiated kernel and the Hilbert–Schmidt product formula give
\[
      \operatorname{tr}(S_t^*\dot S_t)
           =ic_k\operatorname{tr}\dot{\mathcal F}_t
                   +c_k^2\operatorname{tr}(\mathcal F_t^*\dot{\mathcal F}_t)
           =-ic_k a(t).
\]
The usual trace derivative of the Fredholm determinant of an invertible identity-plus-trace-class operator gives the claimed continuous phase decrease. This uses all-angle auxiliary operators to express \(T\), while the closed curve and its signed area in (1) are for the original unit plane alone.

## Relation to the unproved implication

The known passive point-addition argument uses the time-reversed column to recognize the first variation against \(|U|^2\). Here a real volume potential fills the entire nested comparison shell to infinite strength, through possible changes in the topology of the fluid in the limiting hard problem. A closed one-plane column would have a strictly signed Hilbert-space area and would require more than one full turn of the full scattering determinant. This argument does not exclude a closed trajectory with a larger total phase decrease.

