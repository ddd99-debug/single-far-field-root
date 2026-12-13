# Angular control of a finite spherical reaction layer and complete inner zero walls

Let \(k>0\), and illuminate a spherical transmission layer of radius \(R\) by the unit plane \(p(x)=e^{ikd\cdot x}\). Center the spheres at the origin, absorbing the constant plane phase on translation. The total field has a continuous trace and satisfies
\[
  \partial_ru^+-\partial_ru^-=\lambda(\omega)u,\qquad
    \lambda\in L^\infty(S^2;\mathbb R),
\]
with an outgoing scattered wave. Then **no concentric sphere of any radius \(0<a<R\) is a complete zero wall**. The coefficient can vary independently at every angle and need not have a sign. The exclusion is uniform over any fixed \(L^\infty\) bound on the coefficient, a compact positive frequency range, every incidence direction, and inner radii in a compact subinterval of \((0,R)\).

Further exclusions cover multiple shells. Among any finitely many concentric real reaction layers, one arbitrarily angular layer together with any number of radial layers cannot produce an inner zero sphere in the central free ball. The same conclusion holds for arbitrary finitely many angular **spherical-polynomial** layers, and for arbitrary axisymmetric real layers about the incident axis. These classes do not require that individual actual smooth approximating obstacles possess the symmetry of their limit.

## Finite angular degree in the innermost ball

In the regular spherical-wave expansion of a Helmholtz solution on a ball, vanishing at \(r=a\) permits only degrees \(l\) with \(j_l(ka)=0\). No two nonnegative integer orders of the spherical Bessel function share a positive zero. One argument uses the adjacent-order recurrence. At a common positive zero \(s\) of \(j_l,j_{l+n}\) with \(n\ge2\), express \(j_{l+n}\) in terms of \(j_l,j_{l+1}\). The coefficient of \(j_{l+1}\) is a nonzero rational polynomial in \(1/s\) of degree \(n-1\), by its leading term in the recurrence. Adjacent orders have no common positive zero by ODE uniqueness and the derivative recurrence. Hence \(s\) would be algebraic. On the other hand \(j_l(s)\) is a rational-polynomial combination of \(\sin s,\cos s\) in \(1/s\), with the coefficients not both zero at a real positive point since \(h_l^{(1)}(s)\ne0\). If \(s\) were algebraic, its vanishing would make \(e^{2is}\) algebraic, contrary to the Hermite–Lindemann theorem. This proves the assertion. The possibility that the whole interior field is zero is excluded by continuity of both Cauchy data through each finite reaction and the exterior incident wave.

Consequently a putative complete inner zero requires
\[
 u(r,\omega)=j_l(kr)Y(\omega)
\]
in the central free ball, for one nonzero complex spherical harmonic \(Y\) of degree \(l\). A constant-phase \(Y\) is already impossible with **any number and any shape of intervening finite real reaction interfaces** bounding smooth successive regions. After rotation by that phase, the imaginary part has zero Cauchy data on the first interface, since the reaction is real. Zero Cauchy data and uniqueness then propagate through every region and interface. A constant-phase total in the far exterior contradicts \(p+O(1/r)\) on the incident ray. In particular a simple Dirichlet eigenspace in a wholly free candidate chamber of any shape likewise cannot furnish its complete zero wall in this setting.

## One arbitrary angular layer

Take \(d=e_3\) and \(\mu=\omega\cdot d\). Write \(w=u|_{r=R}\), and denote the conormal of the true sound-soft sphere for incidence \(p\) by \(q(\mu)\). The spherical exterior outgoing Dirichlet-to-Neumann operator acts on degree \(l\) by
\[
 t_l=k\frac{h_l^{(1)\prime}(kR)}{h_l^{(1)}(kR)},\qquad 
 {\rm Im}\,t_l=\frac{k}{(kR)^2|h_l^{(1)}(kR)|^2}>0.
\]
Every Legendre coefficient of \(q\) is nonzero. Indeed its degree-\(n\) coefficient equals
\[
 (2n+1)i^n k\left[j_n'(kR)-j_n(kR)\frac{h_n^{(1)\prime}(kR)}{h_n^{(1)}(kR)}\right]
     =-\frac{(2n+1)i^{n+1}k}{(kR)^2h_n^{(1)}(kR)} .
\]
In particular \(q\) is a nonpolynomial real-analytic function of \(\mu\) on \((-1,1)\). If \(j_l(kR)=0\), the wall trace \(w=0\) forces the exterior conormal \(q\) to equal the interior conormal of single degree, which is impossible. Otherwise the interior conormal is \(b_lw\), where \(b_l=kj_l'(kR)/j_l(kR)\in\mathbb R\). The jump equation is
\[
  q+(t_l-b_l)w=\lambda w .
\]
Its imaginary part after multiplication by \(\overline w\) gives
\[
 \operatorname{Im}(\overline w q)+c|w|^2=0,\qquad c=\operatorname{Im}t_l>0.       \tag{1}
\]
This holds at every angular point by continuity of the other terms, even for a merely measurable \(\lambda\).

On a fixed latitude, \(w(\mu,\phi)\) is a finite trigonometric polynomial in \(\phi\). Equation (1) puts it on the circle \(|w-iq/(2c)|=|q|/(2c)\). Subtract its center. Any complex Laurent polynomial which has constant modulus on the unit circle is a monomial or zero: multiplication by a power of the variable makes it a polynomial, and the lowest and highest nonzero exponents would give a nonzero extreme Fourier coefficient in its squared modulus if they differed.

If \(w\) has a nonzero azimuthal Fourier order, it is nonconstant on every latitude in some nonempty open interval. Its constant coefficient there must equal the circle center, since the nonconstant Laurent monomial has zero mean. The spherical harmonic addition formula, or separation in azimuth, says its order-zero coefficient is a fixed constant multiple of \(P_l(\mu)\). Thus \(q\) is a multiple of \(P_l\) on an interval, and then everywhere by analyticity, contradicting the infinitely many nonzero coefficients above. It follows that \(w\) is purely zonal. Hence \(Y\) is a constant multiple of the real \(P_l(\mu)\); constant-phase continuation excludes it. This proves the first theorem.

## Additional layers

Suppose exactly one layer can be nonconstant, at \(R_*\). The interior radial layers preserve the degree \(l\) and propagate its radial amplitude by real ODEs and jumps. At \(R_*\) its derivative is a real multiple of its trace unless that trace is zero, in which case the derivative still has only degree \(l\).

On the outer side include the remaining radial layers in the exterior outgoing Dirichlet-to-Neumann operator at \(R_*\). In degree \(l\) propagate a nonzero outgoing Hankel mode inwards through the real jumps and normalize the radial solution \(h_l^*(R_*)=1\). This normalization is possible because the outgoing conserved radial flux \(r^2{\rm Im}(\overline{h_l^*}\,\partial_rh_l^*)\) is strictly positive and cannot cross zero. Its derivative eigenvalue \(t_l^*\) has positive imaginary part. The physical exterior conormal \(q^*(\mu)\) for a Dirichlet sphere at \(R_*\), including the fixed radial layers beyond it, is zonal with every degree excited. A degree with zero conormal at \(R_*\) would have zero radial Cauchy data, propagate to zero beyond the last layer, and contradict the nonzero incoming spherical component of the prescribed plane in that degree. The conormal is real analytic on the sphere by analytic boundary regularity for the constant-coefficient Dirichlet problem in the free collar next to \(R_*\). The proof of (1), including the zero trace case and Laurent-polynomial step, now applies exactly with \(t_l^*,q^*\). The resulting constant phase propagates through all real layers.

If each angular coefficient is the restriction of a finite spherical polynomial, multiplication by the jump coefficient takes finite angular expansions to finite angular expansions. Starting with the single interior degree, radial Helmholtz propagation preserves finiteness of both Cauchy traces in each annulus, so the exterior beyond the last layer has finite angular content. Its prescribed plane has nonzero incoming component at every order, whereas the scattered wave has only outgoing spherical coefficients. This is impossible. The same argument allows finitely many arbitrarily large degrees on the different shells. Finally if all coefficients are axisymmetric about the incident axis, uniqueness makes the whole total field zonal. The single interior degree is automatically real up to a phase and the earlier propagation applies at arbitrary angular bandwidth.

The last of the spherical-polynomial layers may in fact have **arbitrary bounded real angular dependence**. To prove this extension, write \(w\) and \(g\) for the trace and normal derivative on the inner side of that last sphere. Both are finite sums of spherical harmonics. On the outer side the true conormal equals \(q+T_{\rm out}w\). Taking the imaginary part of the real jump gives
\[
        q\,\overline w-\overline q\, w
            = (g-T_{\rm out}w)\overline w
                -(\overline g-\overline{T_{\rm out}w})w .
\]
The right side is a finite sum of spherical harmonics. Each azimuthal order \(m\) of such a sum is \((1-\mu^2)^{|m|/2}\) times a polynomial in \(\mu\). Consequently, after that common factor is removed, the order-\(m\) equation has the form \(Aq+B\overline q=P\), where \(A,B,P\) are complex polynomials and \(B\) is minus the polynomial part of the order-\(m\) coefficient of \(w\).

In fact \(1,q,\overline q\) are linearly independent over \(\mathbb C[\mu]\). To check this statement, let \(q_n\) denote the Legendre coefficients displayed above. At fixed \(s=kR\), \(h_n^{(1)}(s)=-i(2n-1)!!\,s^{-n-1}(1+O(1/n))\); the relative correction tends to zero. Hence for every fixed \(j\ge1\), \(|q_{n+j}/q_n|=O(n^{-j})\), and \(\overline q_n/q_n=(-1)^n+o(1)\). If \(A\) or \(B\) is nonzero, let \(s_0=\max(\deg A,\deg B)\), and use zero as top coefficient for the polynomial of smaller degree. The degree-\(n\) coefficient of \(\mu^{s_0}q\) equals the contribution of \(q_{n-s_0}\) along \(s_0\) consecutive upward steps, plus \(o(|q_{n-s_0}|)\), by the Legendre three-term recurrence. The upward coefficient tends to \(2^{-s_0}\), and every other path involves some \(q_{n-s_0+j}\), \(j\ge1\), with bounded recurrence coefficients. Lower powers also give \(o(|q_{n-s_0}|)\). The identical recurrence holds for \(\overline q\). Divide the degree-\(n\) row of \(Aq+B\overline q=P\) by \(q_{n-s_0}\) and take the two parity subsequences. The top coefficients of \(A,B\) must have both their sum and difference zero, a contradiction. Thus \(w=0\) in every order \(m\). The jump would then say \(q=g\), impossible because \(g\) is finite. This proves the extension.

For two unconstrained nominal angular profiles, the preceding result has a useful exact consequence if the inner profile agrees with one fixed spherical polynomial on any nonempty relatively open patch, including a genuine open window with coefficient zero. Under a putative inner zero sphere, the inner-side trace at the first layer is \(w_1=j_l(kR_1)Y\). If it is zero, the jump at the first layer vanishes and finite Cauchy data propagate directly outwards. Otherwise the exterior-side conormal on that first sphere is real analytic by analytic Dirichlet boundary regularity in the annulus, since its trace \(w_1\) and the boundary are analytic. The jump \(\lambda_1w_1\) is therefore real analytic on the whole sphere. Its agreement with the polynomial times \(w_1\) on an open patch gives global equality by analytic continuation, and the zero set of \(Y\) has surface measure zero. The inner coefficient must equal that polynomial almost everywhere. Its Cauchy data consequently remain finite at the second layer, where arbitrary real reaction has just been excluded. The same continuation argument applies successively to preceding layers whenever the field entering each has finite Cauchy data and its trace is nonzero. If its trace is identically zero, the finite-layer jump vanishes automatically.

## Uniformity and original perforated obstacles

For one spherical layer let \(\|\lambda\|_\infty\le M\), with \(R\) fixed, \(k\) in a compact subset of \((0,\infty)\), \(d\in S^2\), and \(a\) in any compact subinterval of \((0,R)\). There is \(\epsilon>0\) for which
\[
   \max_{\omega\in S^2}|u(a\omega)|\ge\epsilon
\]
for every such choice. Otherwise take a sequence, pass to weak-star convergence \(\lambda_n\to\lambda\) in \(L^\infty\) and ordinary convergence of the other parameters. On \(L^2\) of the fixed sphere the boundary equation is \(w+S_k(\lambda w)=p\), with \(S_k\) the outgoing single layer. It is compact and norm continuous in \(k\) on this compact range. The homogeneous equation has zero solution: real reaction permits the exterior flux argument, Rellich gives zero exterior, and the two interior Cauchy data are then zero. Normalization by an unbounded trace norm, compactness of the single layers, and weak convergence of \(\lambda_n w_n\) when \(w_n\) converges strongly give a contradiction to homogeneous uniqueness. Thus the traces are bounded and converge strongly along a subsequence to the unique limiting trace. The fields \(p-S_k(\lambda w)\) converge smoothly on compact interior annuli. The hypothetical vanishing maxima would produce an exactly zero sphere in the limit, already excluded.

In particular, for any sequence of actual one-component smooth hard obstacles in shrinking neighborhoods of the reaction sphere whose fields converge to such a *finite bounded* angular reaction, no extra complete zero walls in their fluid can converge in Hausdorff distance to an interior concentric sphere with radii in the indicated compact range. Hausdorff convergence and uniform interior field convergence would make the limiting field zero on the whole sphere. No graph, curvature, genus or thickness bound on the putative zero walls is used in this conclusion. Each bounded nonnegative surface density on the sphere is realizable by actual perforated ball arrays joined by thin smooth trees, with smooth field convergence on every compact inner region, by the finite-reaction argument of the preceding note. Sign-changing reactions were included only in the exclusion theorem. [Physical realization and transfer](./resume-closed-vortices-of-one-physical-soft-body-12.md)

For increasing constant positive strength at \(kR=m\pi\), the original fields can become arbitrarily small on \(m-1\) complete interior spheres as shown in the same preceding note. The corresponding geometric Hausdorff gap at diverging strength has a separate proof, with a remaining doubly resonant case of positive angular order. [Uniform high-strength result](./resume-high-strength-angular-shell-clearance-13.md) The exact finite-strength results here concern concentric inner spheres. Two independently varying fully supported angular layers with unrestricted bandwidth and arbitrary inner zero-wall shapes require additional arguments.
