# Two complete near-spherical zero walls at an angularly controlled dipole resonance

Use one unit incident plane and one spherical reaction \(\eta\rho(\omega)\), at fixed \(k,R\) and with \(0<c\leq\rho\leq C<\infty\). Assume \(j_1(kR)=0\). There is no sequence of scales and profiles with two compact zero sets converging in Hausdorff distance respectively to two distinct concentric spheres in \(0<r<R\). In particular independently changing both shapes of two proposed complete zero walls does not achieve that limit. This deals with two inner dipole radii at which the single near-wall test leaves a possibility. The conclusion transfers to genuine connected perforated obstacles with interior approximation error \(o((1+\eta)^{-1})\).

More generally, for a single inner sphere sharing the outer resonant order \(L>0\), even a single approximating zero wall is impossible if it remains wholly on one fixed radial side of the limiting sphere. For any single near-wall sequence the limiting normalized cavity harmonic must have genuinely independent real and imaginary parts. Thus the unresolved single-wall case requires both signs of radial displacement and a nonconstant-phase resonant coefficient.

## What one nearly spherical complete set implies

For bounded scales the finite-layer theorem excludes a limiting zero sphere. For divergent scales we use the boundary reduction of the high-strength theorem. Write \(E=\mathcal H_L\), \(\Phi(r)=j_L(kr)/(k j_L'(kR))\), and \(q(\omega)=q(d\cdot\omega)\) for the hard-sphere physical conormal. Along a subsequence the interior fields are
\[
  u_n=\Phi Z_n+\eta_n^{-1}P v_n,\qquad
  Z_n\longrightarrow Z\in E,\qquad
  v_n\rightharpoonup v=\tau(q-Z)\perp E,\qquad C^{-1}\leq\tau\leq c^{-1}.
  \tag{1}
\]
Here \(P\) propagates regular interior traces on \(E^\perp\); \(P v_n\to P v\) smoothly on compact inner annuli. For brevity put \(K_a v=(Pv)(a,\cdot)\). Its degree-\(s\) multiplier is \(j_s(ka)/j_s(kR)\) on \(E^\perp\). All statements use fixed distinct positive inner radii. [Boundary reduction and weak limit](./resume-high-strength-angular-shell-clearance-13.md)

If a zero set approaches an inner sphere \(r=a\), the preceding theorem requires \(j_L(ka)=0\). Also \(t_n=\eta_n\|Z_n\|_2\to\infty\) along each such sequence: otherwise pass to a bounded subsequence, on which \(Z=0\), and take the limit in \(\eta_nu_n\). Its boundary trace is \(\tau q\). Vanishing on an inner sphere would make this trace a spherical harmonic of only one degree or zero. The positive azimuthal mean of \(\tau\) and the genuine phase variation of \(q\) exclude this, as in the preceding theorem. After extraction put
\[
 Y_n=Z_n/\|Z_n\|_2\longrightarrow Y\in E,\quad \|Y\|_2=1,\qquad
             Z=zY,\quad z\geq0 .
\]
For any \(\omega\) with \(Y(\omega)\ne0\), choose actual zero points \((r_n,\omega_n)\to(a,\omega)\) using Hausdorff convergence. Equation (1) gives \(t_n\Phi(r_n)Y_n(\omega_n)=-(P v_n)(r_n,\omega_n)\). The multipliers \(t_n\Phi(r_n)\) are real, and stay bounded since \(Y(\omega)\ne0\). It follows at every such direction, and then everywhere by continuity, that
\[
                  {\rm Im}\big(\overline Y K_a v\big)=0.              \tag{2}
\]
If the zero sets are on one side of \(a\), the multipliers also have a fixed sign for large \(n\), since \(\Phi\) has a simple zero at \(a\). Consequently the real continuous function \(\overline Y K_a v\) has one sign. Its integral vanishes by \(K_a v\perp E\), so \(K_a v=0\). This operator is injective on \(E^\perp\) at this radius by the absence of shared spherical Bessel zeros at different orders. Hence \(v=0\), which would make the physical \(q=Z\) a single harmonic. This proves the one-sided claim. Similarly if \(Y\) is a real harmonic up to a phase, (2) makes \(K_av\) real up to the same phase; by injectivity and the real angular multipliers so is \(v\). From \(Z=zY\), (1) and \(\tau>0\), this would require the same phase for \(q\). The high even and odd coefficients of \(q\) exclude it.

## Two distinct radii when \(L=1\)

It remains to treat two different roots \(j_1(ka_i)=0\). Apply (2) at both radii with the same \(Y,v\), obtained from the common field sequence. Let \(v_s\) denote its projection onto degree \(s\). Multiplication on the sphere by a linear harmonic takes a single spherical degree \(s\) into the sum of degrees \(s-1,s+1\); this follows by splitting a linear polynomial times a solid harmonic into its harmonic part plus \(|x|^2\) times a harmonic of degree \(s-1\). Since the projections are real, the degree-\(n\) projection of (2) at the two radii gives two homogeneous equations for
\[
 \Pi_n{\rm Im}(\overline Y v_{n-1}),\qquad
 \Pi_n{\rm Im}(\overline Y v_{n+1}) .
\]
Their two rows are
\[
 \left(\frac{j_{n-1}(ka_i)}{j_{n-1}(kR)},
       \frac{j_{n+1}(ka_i)}{j_{n+1}(kR)}\right),\qquad i=1,2.
\]
For all sufficiently large \(n\) these are independent, since
\[
 \frac{j_{n+1}(x)}{j_{n-1}(x)}
    =\frac{x^2}{(2n+1)(2n+3)}(1+O_x(1/n))
\]
and \(a_1^2\ne a_2^2\). Thus both projections vanish for each large \(n\). Taking both possible output degrees for each sufficiently large \(s\) gives
\[
              {\rm Im}(\overline Y v_s)=0
       \quad\hbox{for every sufficiently large }s.                    \tag{3}
\]
In particular \(H={\rm Im}(\overline Y v)\) is a finite spherical polynomial.

Write \(Y=L_1+iL_2\), with independent real linear forms on \(\mathbb R^3\) by the first part. Let \(e\) be the direction \(\nabla L_1\times\nabla L_2\). For each large \(s\), let \(V_s\) be the solid homogeneous harmonic polynomial restricting to \(v_s\). Equation (3), by homogeneity, gives the polynomial identity \(L_1{\rm Im}V_s=L_2{\rm Re}V_s\). The two independent linear forms are relatively prime, so \(V_s=(L_1+iL_2)A_s\) for a real homogeneous polynomial \(A_s\). Harmonicity of each real component gives \(L_j\Delta A_s+2\nabla L_j\cdot\nabla A_s=0\). Eliminate the Laplacian to see
\[
       (L_1\nabla L_2-L_2\nabla L_1)\cdot\nabla A_s=0 .
\]
This vector field generates rotations about \(e\). Thus \(A_s\) is axially invariant and the azimuthal orders of \(v_s\) about \(e\) are contained in \(\{-1,1\}\). Adding the finitely many lower degrees shows that \(v\in L^2(S^2)\) has finite azimuthal bandwidth about \(e\).

Here are the two possibilities for the prescribed incidence.

* Suppose \(d\) is not parallel to \(e\). From \(v=\tau(q-zY)\) we have \({\rm Im}(\overline v(q-zY))=0\) almost everywhere. On almost every interior latitude \(\omega\cdot e=t\), \(v\) is a finite Laurent polynomial in the azimuth \(\phi\), and \(\omega\cdot d=A+B\cos\phi\) with \(B>0\) after choosing the azimuth origin. The relation is therefore
  \[
  C_1(\phi)q(A+B\cos\phi)+C_2(\phi)q^\#(A+B\cos\phi)=C_3(\phi),
  \]
  with trigonometric polynomials \(C_i\), of which \(C_1\) is \(\overline v\) up to a nonzero constant, and \(q^\#(s)=\overline{q(\bar s)}\). Take separately the parts even and odd under \(\phi\mapsto-\phi\). The even parts are polynomials in \(\cos\phi\); the odd parts are \(\sin\phi\) times such polynomials. On an open interval this gives ordinary polynomial relations over the variable \(\mu=A+B\cos\phi\). The independence of \(1,q,q^\#\) over \(\mathbb C[\mu]\) forces both parts of \(C_1\) to vanish. Thus \(v=0\) on almost every latitude, impossible in (1). [Polynomial independence of the sphere conormal and its conjugate](./resume-angular-reactive-shell-inverse-design-13.md)
* Suppose \(d\) is parallel to \(e\), choosing the sign so \(d=e\). Then \(Y=\sqrt{1-\mu^2}(\alpha w+\beta w^{-1})\) with \(w=e^{i\phi}\) and \(|\alpha|\ne|\beta|\), because the real-linear map from the plane perpendicular to \(e\) into \(\mathbb C\) defined by \(Y\) has rank two. The finite spherical polynomial found in (3) satisfies
  \[
              H={\rm Im}(\overline Y v)=\tau\,{\rm Im}(\overline Y q).
  \]
  In particular \(|H|\) is bounded above and below by positive constants times \(|{\rm Im}(\overline Y q)|\). The inequalities hold everywhere by continuity of these two expressions, regardless of the representative of \(\tau\). The polynomial \(H\) is nonzero because each nonpolar latitude with \(q(\mu)\ne0\) traces a nondegenerate ellipse under \(Y\). The two azimuths on such a latitude where \(H=0\) are precisely the unit solutions of
  \[
       w^2=\frac{\beta q^\#-\overline\alpha q}
                   {\overline\beta q-\alpha q^\#}.                    \tag{4}
  \]
  The denominator is nonzero on the real interval where \(q\ne0\), since \(|\alpha|\ne|\beta|\). Choose a small real interval with this property and an analytic local root \(w(\mu)\). The finite polynomial \(H\), written in \((\mu,\sqrt{1-\mu^2},w,w^{-1})\), yields a nonzero polynomial equation for this root over \(\mathbb C(\mu,\sqrt{1-\mu^2})\). The polynomial equation is nonzero because \(H\) does not vanish identically on the real sphere. Thus \(w^2\) is algebraic over \(\mathbb C(\mu)\). The right side of (4) is an invertible fractional linear function of \(q/q^\#\), again by \(|\alpha|\ne|\beta|\). Hence \(q/q^\#\) would be algebraic. Both conormals are entire in complex \(\mu\), by the factorial decay of their Legendre coefficients. A single-valued meromorphic function on \(\mathbb C\) algebraic over \(\mathbb C(\mu)\) is rational: a polynomial root bound outside the finitely many zeros of its leading coefficient gives polynomial growth at infinity and no poles there except possibly at infinity itself. This contradicts the polynomial independence already proved.

This exhausts the orientations. The argument uses the scaled relation (1); adding an error \(o(\eta_n^{-1})\) uniformly on compact inner annuli changes none of the zero-point limits. It therefore gives the asserted transfer to those actual connected perforated sequences constructed with that accuracy. It leaves open possible individual two-sided displaced walls at a single shared dipole radius, and does not treat arbitrary-scale pairs of independently varying reaction layers.
