# An exact algebraic obstruction for noncircular analytic rotational walls

Use the coordinates of **sp6-angular.md**. The mirror is \(x=0\). Let a meridian wall arc through \((x,\rho)=(0,b)\), \(b>0\), and its mirror be real analytic, meeting there with distinct tangents. Rotate them about the \(x\)-axis. We consider a Helmholtz field zero on both resulting sheets in a circular tube. It suffices to have one zero sheet and mirror evenness of the analytic field. We give a necessary shape constraint for such a germ to be a true plane-wave total, or a fixed nontrivial real projection thereof, on an open exterior subset. The incident vector must have nonzero transverse component. As in **sp6-angular.md**, only the actual exterior is required connected.

In a normalized meridian chart the first resonant deviation of the wall angle will be \(\kappa r^q\). When \(\kappa\ne0\), the necessary constraint is a **rational line factor** in a polynomial computed from a finite jet of the wall. This is stronger than requiring infinitely many integral zeros: even a Pell equation with infinitely many lattice points, without a line factor, is excluded. No condition of simple roots or positive definiteness of the highest form is imposed.

## 1. A finite conformal normalization

Use the local complex coordinate \(\zeta=\rho-b+i x\); the mirror is complex conjugation. The two unoriented tangent lines have angles \(\pm\alpha\) with the real axis, \(0<\alpha<\pi/2\). At a nonzero analytic parity germ of a solution vanishing on both arcs, the first meridian homogeneous term is harmonic and is a nonzero multiple of \(\cos(n\phi)\) in the even case or \(\sin(n\phi)\) in the odd one, times \(r^n\). This follows exactly as in **sp5-circle.md** §2 from the leading part of the meridian equation, with the azimuthal variable treated as a parameter. Therefore a nonzero solution requires \(\alpha/\pi=p/q\) in lowest terms, \(q\ge3\). The possible positive first degrees \(n\) are
\[
       n\equiv q/2\pmod q\quad\text{in the even case }(q\text{ even}),
       \qquad n\equiv0\pmod q\quad\text{in the odd case}.         \tag{B1}
\]
One can split a general solution into the two parities since both sheets are zero.

There is a chart \(\zeta=f(w)\) with real Taylor coefficients, \(f(0)=0,\ f'(0)=1\), in which the arcs in polar coordinates \(w=r e^{i\phi}\) satisfy
\[
                  \phi=\pm(\alpha+\kappa r^q+O(r^{q+1})).        \tag{B2}
\]
Use the positive-radius portions directed at \(\pm\alpha\). To see this, the radius is a smooth analytic local parameter on each directed arc by nonzero speed at zero. In any current chart, replace the old coordinate by \(w+\beta w^{l+1}\) with \(\beta\) real. On the ray the argument increment is \(\beta\sin(l\alpha) r^l+O(r^{l+1})\), and the radius changes by \(O(r^{l+1})\). If all earlier angular coefficients have been killed, the old order-\(l\) coefficient on the arc in the new chart decreases by \(\beta\sin(l\alpha)\). Use this successively for \(1\le l<q\) and reflect. At \(l=q\) the increment is zero at the relevant order. The resulting \(\kappa\) is independent of a remaining tangent-to-identity real analytic change preserving the earlier zero coefficients: by the same calculation such a change cannot have terms of degrees \(2,\ldots,q\). All constructions are local diffeomorphisms with the stated orientation. In particular only a finite meridian jet is used; there is no assumption of exact analytic straightening of both arcs.

Put \(z=\bar w\), using independent variables in analytic power series. After multiplication of the field by \(\sqrt\rho\), take a Fourier mode \(j\) in the azimuth or use \(D\) as the indeterminate corresponding to \(1/4+\partial_y^2\). The scalar meridian equation is
\[
 \partial_w\partial_z V+(T_0+D T_1)V=0,\quad
 T_0=\frac{K^2}{4}f'(w)f'(z),\qquad
 T_1=\frac{f'(w)f'(z)}{(2b+f(w)+f(z))^2}.                        \tag{B3}
\]
Here we used \(\rho=b+(f(w)+f(z))/2\) and the conformal change of the two-dimensional Laplacian. Both potentials are symmetric in \(w,z\). For genuine integer mode \(j\), \(D=1/4-j^2\).

## 2. The univariate shifted recurrence

Write \(T=T_0+D T_1=\sum t_{ab}(D)w^a z^b\). For a first degree \(n\) satisfying (B1), use a branch \(w^n H\) with \(H=\sum h_{il}w^i z^l\), \(h_{00}=1,\ h_{0l}=0\) for \(l>0\). Symmetrize by adding its interchange and dividing by two for even parity, or by subtracting and dividing by \(2i\) for odd parity. As in (Sph4), the shifted coefficients satisfy
\[
 (n+i) l h_{il}
   =-\sum_{a=0}^{i-1}\sum_{b'=0}^{l-1}
                   t_{i-a-1,l-b'-1}(D) h_{a b'}\qquad(i,l\ge1).
                                                                    \tag{B4}
\]
In each shifted degree \(1\le r<q\) determine \(h_{r0}\) by
\[
                       \sum_{i+l=r}\sin((i-l)\alpha)h_{il}=0 .
\]
The pure multiplier \(\sin(r\alpha)\ne0\) there. At \(r=q\) the pure multiplier is zero. The wall angle in (B2) contributes to this order only from the original leading term. The resulting normalized residual is
\[
       P_n(D)= n\kappa+\sum_{i+l=q}\sin((i-l)\alpha)h_{il},
                      \qquad R_n(D)=P_n(D)/n .                   \tag{B5}
\]
In contrast to (Sph5), **no division by \(\sin\alpha\)** is used in (B4)–(B5). The removed angular factor is \(v_n=-\sin(n\alpha)\) in the even case, \(v_n=\cos(n\alpha)\) in the odd case. In either case \(v_n=\pm1\). The trace in degree \(n+q\) is \(v_n P_n\). Hence a nonzero first coefficient of a scalar Fourier mode requires \(P_n(1/4-j^2)=0\). In an arc calculation the same operator \(P_n(1/4+\partial_y^2)\) annihilates the leading amplitude.

For the rest of the calculation view (B4)–(B5) as rational functions of a formal index \(n\), also outside its admissible congruence class. Define
\[
             \Delta_q(n)=\prod_{a=1}^{q-1}(n+a).
\]
Then \(\Delta_q(n) R_n(D)\) is polynomial in \(n,D\). Indeed each mixed step increases the first index strictly and divides by \(n+i\), and a boundary solve passing from \((i,l)\) to \((i+l,0)\) increases that index without another \(n\)-denominator. The last mixed index in (B5) is at most \(q-1\). Every path thus uses each denominator at most once. At \(n=0\), the residual \(P_0\) in this formal definition vanishes: starting from \(h_{00}=1\), the mixed terms are symmetric in \(i,l\) by (B4) at \(n=0\), and no lower pure corrections are needed. The divided polynomial therefore has the claimed cancellation of the factor \(n\).

## 3. Exact symmetry of the divided residual

The identity
\[
                         R_n(D)=R_{-n-q}(D)                       \tag{B6}
\]
holds rationally. It suffices to verify it at all positive multiples of \(q\), since the recurrence is the same for both parities. Use the odd interval functions \(f_k(\phi)=\sin(k\phi)\) on \([0,\alpha]\), also for negative integral \(k\), and \(v_k=\cos(k\alpha)\) at resonant \(k\). The shifted homogeneous angular coefficients \(u_r(\phi)\) of degree \(n+r\) determined by (B4) have \(u_0=f_n\). Let \(T_h(\phi)=\sum_{a+b'=h} t_{a b'}e^{i(a-b')\phi}\). For \(1\le r\le q\),
\[
   (\partial_\phi^2+(n+r)^2)u_r
                   =-4\sum_{l=2}^r T_{l-2}(\phi)u_{r-l}.        \tag{B7}
\]
For \(r<q\) the boundary values are zero at both \(0,\alpha\) and the interval Dirichlet inverse is unique. At \(r=q\) the value at zero remains zero, and the value at \(\alpha\) is \(v_n(P_n-n\kappa)\), since (B7) uses the straight angle before adding the last shift. These facts follow also just by differentiating the polar powers in (B4). They hold algebraically for \(n'=-n-q\), since then all the mixed denominators up to the last row are still nonzero and the intermediate interval frequencies are nonresonant.

Set \(M_n=\sum_{l=2}^q T_{l-2}u_{q-l}\). The bilinear interval Green identity with \(f_{n+q}\) gives
\[
             R_n=\kappa+
             \frac{4(-1)^p}{n(n+q)}
                     \int_0^\alpha f_{n+q}(\phi) M_n(\phi)\,d\phi .
\]
Indeed the boundary term in integrating the left-hand side of (B7) is
\(-(n+q)v_{n+q}u_q(\alpha)\), and \(v_{n+q}v_n=(-1)^p\). Expanding the intermediate solutions in this integral gives a finite sum over ordered compositions of \(q\) with parts \(l\ge2\). Each part inserts multiplication by \(T_{l-2}\); each proper partial sum \(r\) inserts the Dirichlet inverse of \(\partial_\phi^2+(n+r)^2\) and the factor \(-4\). The outer functions are \(f_n\) and \(f_{n+q}\). Each multiplication and inverse is its own transpose for the complex-bilinear interval pairing, the latter by integration by parts with zero endpoints. Reverse the order of the parts and substitute \(n'=-n-q\); a partial sum \(r\) corresponds to \(q-r\), giving exactly the same squared frequency. The outer functions are interchanged and both negated. The signs cancel and \(n'(n'+q)=n(n+q)\). This proves (B6) for the designated infinite set of \(n\), hence identically.

## 4. The joint polynomial

Set
\[
  M=\lfloor(q-1)/2\rfloor,\quad N=n+q/2,\quad X=N^2,\qquad
  A_q(X)=\prod_{a=1}^M\big[X-(q/2-a)^2\big].
\]
Then there is a real polynomial \(B(X,D)\), of **total** degree at most \(M\), such that
\[
       R_n(D)=\frac{B((n+q/2)^2,D)}{A_q((n+q/2)^2)},\qquad
                         [X^M]B=\kappa .                         \tag{B8}
\]
The denominator is nonzero for all positive \(n\).

To start, the polynomial \(\Delta_q(n) R_n(D)\) from §2 is even in \(N\) for odd \(q\), odd in \(N\) for even \(q\), by (B6). In the latter case cancel the factor \(N\) also present in \(\Delta_q(n)\). This proves the representation by a polynomial in \(X,D\) with the stated denominator. For fixed \(D\), the finitely many mixed coefficients in (B4) are \(O(1/n)\) as \(n\to\infty\), and so are all intervening pure corrections, by induction. Hence \(R_n=\kappa+O(n^{-2})\).

For the joint degree bound put \(D=-\gamma n^2\), and use the formal logarithm \(H=\exp(n F)\), with \(F(0,0)=0\), only through shifted degree \(q\). Write \(E_w=w\partial_w,\ E_z=z\partial_z\). The exact equation through that degree is
\[
   (1+E_w F)E_z F + n^{-1}E_w E_z F
                          = \gamma w z T_1 - n^{-2} w z T_0 .    \tag{B9}
\]
The coefficient of \(F_{il}\) with \(l>0\) in its linear part is \(l(1+i/n)\); the quadratic part uses lower degrees. Also \(F_{0l}=0\) for \(l>0\). For a series \(C\), the coefficient of \(r^a\) in
\[
        \big(C(re^{i\alpha},re^{-i\alpha})
                    -C(re^{-i\alpha},re^{i\alpha})\big)/(2i)
\]
is its sine row of degree \(a\). Thus vanishing of the sine rows of \(H\) below degree \(q\) is equivalent to vanishing of the corresponding rows of \(F\). In degree \(q\) the row of \(H\) equals \(n\) times that of \(F\), since the common constant term in the exponential is one. Therefore
\[
            R_n(-\gamma n^2)=\kappa+
                   \sum_{i+l=q}\sin((i-l)\alpha) F_{il}.          \tag{B10}
\]
One can set the free top pure coefficient in \(F\) to zero. Recursing in (B9), with the same nonzero sine divisors for the lower pure coefficients, gives \(F_{il}=O(1)\) for fixed \(\gamma\), uniformly for large positive \(n\). This controls the possible growth of **all** intermediate lower-degree feedback after the logarithm. If \(B\) had total degree \(d>M\), choose a real \(\gamma\) with nonzero top homogeneous part \(B_d(1,-\gamma)\). The quotient in (B8) would grow like a nonzero constant times \(n^{2(d-M)}\), contrary to (B10). This proves (B8).

In particular the joint top form in (B8) can be calculated from (B9)–(B10) by setting \(1/n=0\), and its value at \(\gamma=0\) is exactly \(\kappa\). A scalar angle constraint constant in \(D\) is allowed; no division by a highest \(D\) coefficient has been made. Only the conformal arc data through (B2) and the potential terms of degrees at most \(q-2\) enter (B8).

## 5. A lattice count with no arithmetic hypotheses on the coefficients

Suppose \(\kappa\ne0\). Consider the real polynomial
\[
                    F(n,j)=B((n+q/2)^2,1/4-j^2).                 \tag{B11}
\]
By (B8), it has term \(\kappa n^{2M}\) and total degree \(2M\). Its roots for \(n\ge1\) satisfy
\[
                              n\le C(1+|j|).                    \tag{B12}
\]
Otherwise along a sequence with \(n/(1+|j|)\to\infty\), division by \(n^{2M}\) gives the nonzero limit \(\kappa\). In particular fixing \(j\) never leaves infinitely many \(n\).

Here is the elementary lattice bound used for this polynomial. For any fixed real polynomial, its zero set excluding its straight line components contains \(O((1+T)^{2/3})\) lattice points in a square of side \(O(1+T)\). To see it, factor over the reals and consider a nonlinear irreducible factor \(f(u,v)\). A one-variable irreducible factor has either no real roots or is linear. Otherwise both partials are nonzero polynomials of lower degree than \(f\). The sets where \(f=0\) and one partial vanishes are finite. This uses the elementary common-factor criterion: relatively prime plane polynomials have only finitely many common points unless a common component is present. For example elimination in \(v\) over the rational function field in \(u\), followed by clearing denominators, confines common points to finitely many vertical fibers; a whole such fiber would give a common linear factor. One may take out any vertical factors before this argument.

For the curvature test on a regular graph \(v=v(u)\) use
\[
            C_f=f_{uu} f_v^2-2 f_{uv} f_u f_v+f_{vv} f_u^2 .
\]
If \(f\) divides \(C_f\), then any real regular graph with \(f_v\ne0\) is a straight interval, since \(v''=-C_f/f_v^3\). Such an interval would imply a linear factor by restricting \(f\) to the line, impossible here. In this case only the already finite exceptional set can remain. Otherwise \(f=0,\ C_f=0\) also gives just a finite set. Cut the \(u\)-axis at the projections of these exceptional points and at the zeros of the leading coefficient of \(f\) as a polynomial in \(v\). On each remaining open interval the real roots in \(v\) are simple, continue as a bounded number of analytic graphs, and cannot disappear except by colliding or going to infinity. Neither happens on any compact subinterval by simplicity and nonzero leading coefficient. Each graph is strictly monotone and strictly convex or concave. The discarded finitely many vertical fibers contain only finitely many points of the factor.

Intersect each graph with the square. Its portion there has length at most twice the side length by monotonicity. The adjacent differences of its lattice points ordered by increasing \(u\) are distinct nonzero integer vectors, since the secant slopes strictly increase or strictly decrease. At most \(O(H^2)\) vectors have length at most \(H\), and those longer than \(H\) number \(O((1+T)/H)\) by the length bound. Choose \(H=(1+T)^{1/3}\). This proves the count, also when a factor occurs with multiplicity. A line containing at least two distinct lattice points has an equation with rational coefficients. No result on Diophantine approximation or finiteness of integral points is needed here.

## 6. A necessary condition for a true exterior field

Assume the physical agreement and the whole circular germ at the beginning of this note. Take the Fourier coefficients of the analytic solution multiplied by \(\sqrt\rho\), and split into parities. Every nonzero mode of either parity has a first finite meridian degree \(n\) in (B1), and forces (B11) to vanish. The common analytic tube and the Fourier projection argument are the same as in **sp5-circle.md** §6. If only a mirror-even germ is considered, keep just the even congruence. If a parity is known to vanish identically, omit that congruence as well. When \(\kappa\ne0\), the following is necessary:

**The polynomial (B11) has a line component containing infinitely many integer pairs \((n,j)\) with positive \(n\) in an allowed congruence class and infinitely many distinct \(j\).**

Indeed if there is no such line, the contributions of all the line factors to the allowed azimuthal set are finite. All nonlinear factors together give at most \(C(1+T)^{2/3}\) indices with \(|j|\le T\), by (B12) and §5. The full azimuthal support would then satisfy (A1) of **sp6-angular.md**, contradicting the genuine incident field there. The proof also shows that the actual support must obtain a nonsparse contribution from at least one line factor. The argument works when the scattered field is only known to have the genuine outgoing \(O(1/|X|)\) bound. No extra angular observation is inserted in the physical problem.

For clarity, the possible line components have the following explicit polynomial tests:

* A constant-\(n\) line is possible only if \(B((n_0+q/2)^2,D)\) vanishes identically as a polynomial in \(D\), for some positive admissible \(n_0\). It is the factor \(X-(n_0+q/2)^2\) of \(B\). The entire first resonance equation then vanishes at that one order, so an argument counting finitely many roots of an ODE in that order would fail.
* A constant-\(j\) line cannot occur by (B12). Even a constraint specifying only a finite set of azimuthal indices would be harmless for the sparse count. The issue is a line supplying infinitely many **different** indices.
* For an oblique line write \(j=a(n+q/2)+b_0\), \(a,b_0\in\mathbb Q,\ a\ne0\). It must meet the prescribed congruence and integer conditions. If \(b_0=0\), its presence is equivalent to the factor \(D+a^2 X-1/4\) of \(B\). If \(b_0\ne0\), the required factor is
\[
          (D+a^2 X+b_0^2-1/4)^2-4a^2 b_0^2 X .                 \tag{B13}
\]
For the first assertion substitute the line and divide the polynomial in \(D\). For the second, at \(X=N^2\) the identity gives both roots \(1/4-(aN\pm b_0)^2\), by replacing \(N\) by \(-N\). Divide by the monic quadratic in (B13); for every \(N\ne0\) the linear remainder vanishes at the two distinct values, so its coefficients vanish identically. Conversely either stated factor produces the corresponding line. The noncentered possibility requires a repeated direction of the highest joint form.

One immediate geometric consequence holds if all lower data are fixed and the first angular deviation \(\kappa\) can be varied. The recurrence gives \(B=\kappa A_q+B_0\), with \(B_0\) independent of that deviation. This follows also by varying the normalized arc in (B2) at order \(q\) with its earlier jet fixed, so that \(f\) through the order needed in (B3) is unchanged. On each candidate line with allowable integer points the scalar \(\kappa\) is then fixed by a single such point, since \(A_q((n+q/2)^2)\ne0\). Thus at most a countable set of nonzero first deviations passes the necessary test. The line condition is stronger, as it requires an identity on that line.

For example at \(q=4\), \(\alpha=\pi/4\), put \(\tau_0=[w^2 z^0]T_0,\ \tau_1=[w^2 z^0]T_1\). Then
\[
          B(X,D)=\kappa(X-1)-\tfrac23(\tau_0+D\tau_1).           \tag{B14}
\]
Indeed at shifted degree four the symmetric diagonal terms give zero and the degree-three pure correction does not feed degree four. The difference of the two nonradial mixed terms is
\((\tau_0+D\tau_1)(-1/(n+3)+1/(3(n+1)))\).
Here an oblique line requires \(\tau_1\ne0\),
\[
            a^2=-\frac{3\kappa}{2\tau_1}>0,\qquad
                        \kappa+\tfrac23(\tau_0+\tau_1/4)=0,
\]
with rational \(a\) and the required congruence. If \(\tau_1=0\), the only possible exceptional case is \(\kappa((n_0+2)^2-1)=2\tau_0/3\) for an allowed \(n_0\). All other nonzero-\(\kappa\) configurations of this angle are excluded for actual fields under the stated circular-germ hypothesis.

These conditions do not prove realizability of the listed exceptions. For \(\kappa=0\), (B4)–(B10) still hold, but (B12) need not follow from the top coefficient, and the polynomial can even be zero. Exact spheres are a separate case of **sp5-circle.md**. The present whole-circle conclusion is not a claim that an arbitrary smooth rotational patch on a shorter arc automatically permits single-valued continuation around the circle.
