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



# Appendix. Free-kernel time reversal in the original FF4 normalization

# Angular bandwidth required by passive infinitesimal scatterers in a bounded housing

## Statement

Let \(A\) be any original three-dimensional smooth CB obstacle and \(U(x;\omega)\) its total wave for the coefficient-one plane of incidence \(\omega\) at prescribed \(k>0\). Fix the actual incidence \(d\), put \(u=U(\cdot;d)\), and use FF4 normalization \(u-p=e^{ikr}F(\hat x)/(4\pi r)+O(r^{-2})\). For a finite nonnegative Borel measure \(\mu\) in the closed own fluid put
\[
  J_\mu(\theta)=-\int u(y) U(y;-\theta)\,d\mu(y).
\]
For fixed separated small Dirichlet balls with radius speeds \(r_j>0\), this is their true first far-field variation with \(\mu=4\pi\sum_j r_j\delta_{y_j}\). For every \(0<a<1\) there are constants \(C,c>0\), depending only on \(A,k,d,a\), and real-linear functionals \(\Lambda_n\) of the complex spherical harmonics of degrees at most \(n\), uniformly bounded in the sup norm on angular functions, for which
\[
 \left|\Lambda_n(J_\mu)+\int |u|^2\,d\mu\right|
 \le C e^{-cn}\int_{k|y|\le an}|u|\,d\mu+
                  C\int_{k|y|>an}|u|\,d\mu .                         \tag{1}
\]
The origin for these radii is any one fixed origin. In particular, if the first \(n\) harmonics (all degrees through \(n\)) vanish and \(|u|\ge\gamma>0\) on the measure, then a fraction bounded below by a positive constant depending only on the fixed data and \(\gamma\) must lie at \(k|y|>an\) for all sufficiently large \(n\). If the whole measure is in \(k|y|\le an\) and those harmonics vanish, then
\[
     \mu\{|u|\ge s\}\le C^2 e^{-2cn}s^{-2}\mu(\mathbb R^3)
              \qquad(s>0).                                           \tag{2}
\]
For each fixed finite separated family of distinct centers in the own fluid and away from \(u=0\), large enough \(n\) detects every sufficiently small nontrivial addition of balls at those centers using the same scalar \(\Lambda_n\), even with arbitrary positive relative radii. If a particular such family of added balls is joined to \(A\) by a fixed set of shrinking smooth tubes along disjoint arcs, that strict detection persists at sufficiently small positive tube width. The constants describing sufficiently small radii or widths in this nonlinear corollary are allowed to depend on the fixed design.

## Proof

With \(c_0=k/(8\pi^2)\) the exact time reversal identity in the own exterior is
\[
   \bar u(y)=U(y;-d)-ic_0\int_{S^2}\overline{F(\theta)}U(y;-\theta)\,d\sigma(\theta).
                                                                    \tag{3}
\]
Indeed write the scattered field as the outgoing single layer with signed physical Dirichlet conormal, whose FF4 is its angular Fourier restriction. Conjugation changes its kernel to the incoming one. Subtract the corresponding outgoing kernel using
\(\Phi^+(x)-\Phi^-(x)=ic_0\int_{S^2}e^{ik\omega\cdot x}\,d\sigma(\omega)\).
The extra entire incidence therefore has density \(-ic_0\overline{F(-\omega)}\). The conjugated total field vanishes on the same wall; exterior uniqueness with this incidence proves (3). Fields extend continuously to the wall by standard smooth Dirichlet regularity. All \(U(y;\omega)\) are bounded in the exterior uniformly in the real incidence. This follows from continuous dependence for smooth incident traces on the fixed wall and the uniform exterior outgoing representation.

Fix \(a<b<1\). Use a real \(C^\infty\) cutoff \(h(t)\) equal to one for \(0\le t\le b\) and zero for \(t\ge1\). The angular filter \(P_n\) multiplies each degree \(\ell\) by \(h(\ell/n)\). Its kernel is
\[
 K_n(s)= (4\pi)^{-1}\sum_{\ell\ge0}(2\ell+1)h(\ell/n)P_\ell(s),
 \quad s=\theta\cdot\omega,
\]
where on the right \(P_\ell(s)\) are the Legendre polynomials. The filter has uniformly bounded \(C(S^2)\) operator norm. Here are details of that bound. Multiplication of the zonal sum by \(1-s\) changes its coefficient sequence \(v_\ell\) to
\[
 Dv_\ell=v_\ell-\frac{\ell v_{\ell-1}+(\ell+1)v_{\ell+1}}{2\ell+1},
\]
with the absent first term at zero suppressed. This follows from the three-term Legendre recurrence. The sequence \(D^2 h(\ell/n)\) is supported on \(bn-2\le\ell\le n+2\) and is \(O(n^{-4})\). To see the bound, \(Dv_\ell\) is minus one half of the central second difference and minus \((v_{\ell+1}-v_{\ell-1})/[2(2\ell+1)]\). Each difference of order \(j\) of the sampled smooth cutoff costs \(O(n^{-j})\). On the transition interval the \(j\)-th differences of \((2\ell+1)^{-1}\) are \(O(n^{-1-j})\). The discrete product rule therefore gives bounds \(O(n^{-2-j})\) for \(j=0,1,2\) differences of \(Dv\), yielding the stated second iteration. Fixed small \(n\) can be absorbed into the constants. Since \(|P_\ell(s)|\le1\), the raw and twice-differenced estimates give \(|K_n(s)|\le C n^2(1+n^2(1-s))^{-2}\). Integrating \(2\pi\,ds\) gives the asserted uniform norm.

For any \(y\) with \(k|y|\le an\), the plane \(\omega\mapsto e^{-ik\omega\cdot y}\) has a spherical polynomial approximant of degree at most \(\lfloor bn\rfloor\) with uniform error \(C e^{-cn}\). For \(y\ne0\), put \(s=\omega\cdot\hat y\) and \(t=k|y|\). On the Bernstein ellipse \(s=(z+z^{-1})/2\), \(|z|=e^\eta\), the modulus of \(e^{-its}\) is at most \(e^{t\sinh\eta}\). The Laurent series has equal opposite-order coefficients; pairing opposite powers gives the Chebyshev expansion in \(s\). Cauchy's inequality and the geometric series bound its tail beyond degree \(\lfloor bn\rfloor\) by \(C_\eta e^{t\sinh\eta-bn\eta}\). Choose \(\eta>0\) small so that \(a\sinh\eta<b\eta\). The zero vector is immediate. The filter reproduces all these polynomials and has bounded uniform norm, so its plane error has the same exponential bound. For \(y\) on any fixed compact containing the wall, all spatial derivatives of any fixed order \(m\) satisfy the same conclusion by first using degree \(\lfloor bn\rfloor-m\) and multiplying by the corresponding polynomial \((-ik\omega)^\alpha\).

The scattered part is the linear exterior outgoing Dirichlet response to the negative plane trace on the fixed wall. Filtering in \(\theta\) commutes with this fixed solution map. The input error on the wall tends to zero exponentially in \(C^2\) by the preceding derivative estimate, hence also in \(H^{3/2}(\partial A)\). The map from such traces to bounded continuous outgoing solutions in the whole closed exterior is bounded: local \(H^2\) Dirichlet estimates with the well-posed exterior solution estimate give a fixed-ball bound, and outside a larger sphere the representation using Cauchy data on an intermediate sphere gives a uniform bound. These facts are used only for the fixed smooth obstacle. We have thus proved
\[
 \sup_{\theta}|P_n[U(y;-\cdot)](\theta)-U(y;-\theta)|
 \le \begin{cases}C e^{-cn},& k|y|\le an,\\ C,& k|y|>an.\end{cases} \tag{4}
\]

Define \(\Lambda_n(J)=\Re\{(P_n J)(d)-ic_0\int\bar F P_nJ\,d\sigma\}\). Its input consists just of the stated coefficients and its sup-norm bound is uniform. Apply it to the integral for \(J_\mu\), use (3) for the unfiltered terms and (4) for the error. This proves (1). For vanishing coefficients in the interior case, Cauchy–Schwarz gives \(\int|u|^2d\mu\le C^2e^{-2cn}\mu(\mathbb R^3)\), and Chebyshev gives (2). In the general case divide by the total mass and use the global finite bound \(M=\sup|u|\) in the error terms and the lower bound \(\gamma^2\) on normalized energy. For large \(n\) this gives \(\mu(k|y|>an)/\mu(\mathbb R^3)\ge\gamma^2/(2CM)\) for a nonzero such measure.

For clarity about physical infinitesimal and finite probes, use the outgoing Dirichlet Green function of \(A\) with free singular kernel \(\Phi^+\). Its far field in the first variable is \(U(y;-\theta)\) by symmetry and the plane asymptotics of the free kernel. With finitely many fixed separated centers, place on each added sphere of radius \(r_j\) a Green single layer. In coordinates on the unit sphere use the density \(r_j\rho_j\) if the physical density is \(\rho_j\). The diagonal operators at zero radii are the invertible Laplace unit-sphere single layers, taking constants to themselves, and their analytic dynamic correction and each cross term are \(O(\sum r_j)\) from \(H^{-1/2}\) to \(H^{1/2}\). The rescaled right hand sides are \(-u(y_j)+O(\sum r_j)\). Inverting and taking the continuous far-field pairing gives
\[
       F_{\mathrm{new}}-F_A
        =-4\pi\sum_j r_j u(y_j)U(y_j;-\cdot)+O((\sum_j r_j)^2)
\]
in \(C(S^2)\), uniformly in all relative positive radii of this fixed family. The constants here can depend on the distinct centers. For large fixed \(n\) every center is inside the cutoff radius and \(Ce^{-cn}<\tfrac12\min_j|u(y_j)|\). Thus the scalar applied to the linear term is strictly negative by at least \(2\pi\min_j|u(y_j)|^2\sum_jr_j\). Uniform boundedness of the scalar absorbs the quadratic error for small enough total radius.

For the last assertion fix those positive radii and the arcs. In a fixed ball with outgoing condition on its outer sphere, the \(H^1\) zero-extended Dirichlet spaces for the joined solids converge in the sense of Mosco to those for the disconnected solids. Weak limits vanish in the old solids. For strong recovery start with smooth test functions zero near these solids, dense for a smooth boundary, and cut them off near the arc skeleton. A logarithmic transverse cutoff on a smooth arc between distances \(\epsilon^2,\epsilon\) costs \(O(1/|\log\epsilon|)\) in Dirichlet energy, with vanishing contribution from endpoint balls. Diagonal selection provides the strong recovery for shrinking tube widths and joins contained in the shrinking neighborhoods. The outer variational form has a fixed Gårding estimate, since the exact spherical outgoing DtN has elliptic negative real principal part. Normalized contradiction using compact volume and boundary \(L^2\) convergence and the recovery tests gives uniformly bounded solution norms by limiting exterior uniqueness. The same test passage then gives weak \(H^1\) convergence to the disconnected total wave. The finite angular scalar is a continuous linear observation of the trace on this fixed outer sphere; its strictly negative value persists for small positive widths. This final statement concerns each fixed positive-radius design.
