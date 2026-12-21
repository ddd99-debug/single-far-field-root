# A finite Taylor test for the complete complex far field

Adopt the configuration, phase and priors of **sp13-finite-signs** §1, including the choice of \(D_1\) and the chain parameters for this choice. No sign conditions are needed. No real jet is assumed to vanish and no nonzero arc or positive far-field lower bound is assumed. Let
\[
       T(X)=\partial_x\Re(\eta U_A)(X),\qquad
       J_{ij}=\partial_t^i\partial_s^j T(P) .
\]
We give two certificates. The first uses a finite list of true fluid derivative bounds and has fully displayed constants. The second uses only low-order bounds on the field, with variable finite-order geometric remainders at \(P\), and gives the cumulative critical rate. In both, the real measured rows may have errors.

## 1. Explicit bound with finite physical derivative data

Take a positive integer \(N\). For each \(1\le n\le N\) let \(M_n\) bound the operator norm of the real tensor \(D^n T\) in the own fluid in the chart ball of radius \(r_0\). One can use a smaller ball of radius \(8/D_1\), and can omit any orders for which the bounds are unavailable. For \(0\le l<N\) put
\[
   A_l=
       \sum_{2h+i+j=l}
       \frac1{(2h)!\,i!\,j!}
       \sum_{\alpha+\beta+\gamma=h}
        \frac{h!}{\alpha!\beta!\gamma!}
          |J_{i+2\alpha,j+2\beta}| .                              \tag{FJ1}
\]
Any certified upper bounds on the absolute readings can replace them. For real \(v\) define
\[
 \begin{split}
    p(v)&=(D_1^2+|v|)^{-1/2},\\
    L_n(v)&=10\left[
       \sum_{l<n}(1+l) A_l(4p(v))^l
               +(1+n) M_n\,\frac{(16p(v))^n}{n!}\right],\\
    I_{\rm phys}
      &=\frac1{8\pi}\int_{\mathbb R}
         \log^+\frac{10B}{\min_{1\le n\le N}L_n(v)}\,
                                        \frac{dv}{1+v^2}.
 \end{split}                                                        \tag{FJ2}
\]
Use the available orders in the minimum and the usual convention of \(+\infty\) at a zero denominator. Any lower bound for the integral, for instance from finitely many disjoint intervals and the monotonicity of each \(L_n\) in \(|v|\), suffices. Then
\[
                  \mathcal E^2\le
                       \mathcal C\exp[-2^{-J} I_{\rm phys}] .      \tag{FJ3}
\]
In particular one may aim directly at
\(I_{\rm phys}\ge 2^J\log(\mathcal C/\varepsilon^2)\)
for a given tolerance \(\varepsilon\). If there is an independent test (FS4), the stronger of its exponent and \(I_{\rm phys}\) is valid.

### Proof of the disk bound

Use \(F(\theta,w)\), \(\tau=(D_1+\sqrt w)^{-1}\) as in (FS7), with \(|\theta|\le|\tau|/4\). In particular \(|\tau|\le p(v)\) at \(w=iv\), and (FS7) gives the a priori bound \(10B\) in the entire half-plane on these angular disks. Write \(\tau e(\theta)=U+iY\) with \(U,Y\) real vectors in the mirror plane. In the formula (AC4) center the real disk at \(P+U\), take time \(|Y|\le2|\tau|\), and take initial velocity \(i\partial_{Y/|Y|}\) applied to the initial value. The case \(Y=0\) is direct evaluation. For any smooth data \(Q\) substituted in place of \(T\), this linear functional has modulus at most
\[
 e^{|Y|}
   \big[(1+|Y|)\sup |Q|+2|Y|\sup|\nabla Q|\big]                    \tag{FJ4}
\]
over the real disk. The real points used have distance at most \(4|\tau|\) from \(P\), and belong to the true own fluid by (FS7).

Consider the Taylor polynomial of \(T\) through degree \(n-1\) at \(P\). All of its terms odd in \(x\) contribute zero to the functional by reflection of the real disk and the tangential velocity direction. In detail the averages for the initial data vanish for all nearby times before differentiation, since the disk center is in \(x=0\) and its transverse directions include \(e_x\). The data on a point at time zero satisfy the same cancellation. For an even power \(x^{2h}\) the equation up to the wall gives
\[
       \partial_x^{2h}\partial_t^i\partial_s^j T(P)
           =(-1)^h\partial_t^i\partial_s^j
                     (1+\partial_t^2+\partial_s^2)^h T(P).
\]
Thus the sum of absolute coefficients at degree \(l\) of the even polynomial is bounded by (FJ1). Its value is bounded on the disk by \(A_l(4|\tau|)^l\), its gradient by \(l A_l(4|\tau|)^{l-1}\), with the latter taken as zero at \(l=0\).

The Taylor remainder estimate does not presume a convex chart or high-order extension. For a disk point \(P+X\), write \(X=a e_a+Z\), \(Z\) tangential to the wall at \(P\), \(d=|X|\le4/D_1\). From \(P\) go first to \(P+d e_a\), then to \(P+d e_a+Z\), then to \(P+X\). The graph bound \(B_H d^2<d\) for \(d>0\) places this path in the own fluid apart from \(P\). The last segment uses \(a>H(Z)\). Its total length is at most \(4d\), and every point has distance at most \(2d\le8/D_1\) from \(P\). With \(Q\) the Taylor remainder, \(D^jQ(P)=0\) for \(0\le j<n\). Repeated integration along this same path, in arclength, bounds \(Q\) and its gradient at the endpoint by
\[
          M_n(16|\tau|)^n/n!,\qquad
          M_n(16|\tau|)^{n-1}/(n-1)! .
\]
For \(n=1\) the gradient bound is just \(M_1\). Combining these bounds with (FJ4) gives
\[
          |F(\theta,iv)|\le \min(10B,L_n(v))
                     \quad\text{on }|\theta|\le|\tau|/4 .          \tag{FJ5}
\]

## 2. Propagation of a general boundary estimate

More generally assume a measurable \(L(v)\) is an upper bound in (FJ5) on that same angular disk, replacing \(L_n\). For every \(k\ge0\) define
\[
     g_k(w)=
       \frac{\partial_\theta^k F(0,w)/k!}
       {10B\,[4(D_1+1)]^k(1+w)^{k/2}}
\]
using the principal power. Cauchy on the angular circle, (FS7), and
\(|D_1+\sqrt w|\le(D_1+1)|1+w|^{1/2}\)
show that \(|g_k|\le1\) on the right half-plane and
\(|g_k(iv)|\le\min(1,L(v)/(10B))\). The angular normalization costs nothing on this boundary estimate at any order. For \(|w-1|\le1/4\), Poisson's inequality gives
\[
  -\log|g_k(w)|\ge
     \frac1\pi\int_{\mathbb R}\log^+\frac{10B}{L(v)}
                          \frac{\Re w}{|w-iv|^2}\,dv
      \ge \frac1{8\pi}\int_{\mathbb R}\log^+\frac{10B}{L(v)}
                                          \frac{dv}{1+v^2}
      =: I(L).                                                     \tag{FJ6}
\]
Indeed map the unit disk to the half-plane taking zero to \(w\), then use the submean inequality for \(\log|g_k|\) and Fatou on its nonnegative negative. The finite boundary values are continuous and the point at infinity has measure zero. The inequality also holds at zeros. For the last estimate use \(\Re w\ge3/4\), \(|w-iv|^2\le 2(25/16+v^2)\). This argument needs no singular factorization and no nonzero coefficient.

Summing the angular series on \(|\theta|\le t_*/16\) gives
\(|F|\le 20B e^{-I(L)}\), since the ratio in the bounds is at most \(3/8\). The mirror-plane polydisk, spherical Cauchy reconstruction and outgoing flux proof in §§2–3 of **sp12-farfield** now apply with \(e^{-I(L)}\) in place of \(e^{-3b_*/4}\). These steps use only the bound on this patch. In particular the actual difference satisfies
\(\sup_{B_r(Y_0)}|\Re\mathcal W|\le M_{\rm path} e^{-I(L)}\).
Hence \(\mathcal E^2\le\mathcal C e^{-2^{-J} I(L)}\), proving (FJ3) with \(L=\min_n L_n\). If the integral is infinite, every normalized coefficient vanishes on the patch and the same conclusion holds with right side zero.

## 3. A cumulative inequality using finite geometric remainders

For this variant no \(M_n\) with \(n\ge2\) is needed. Use a fixed \(C^2\) bound on the wall graph in the local box, and a fixed \(C^3\) bound on \(V=\Re(\eta U_A)\) there on the true side. All objects are smooth to the wall. For an integer \(N\ge2\), prescribe nondecreasing numbers \(C_n\ge2\) through \(N\), so that on a fixed real disk
\[
    |H(Y)-T_{l-1}H(Y)|
      \le C_n^{\,l+1}[l!\log^l(e+l)]^{1/2}|Y|^l
                  \quad(1\le l\le n\le N).                        \tag{FJ7}
\]
Here \(T_{l-1}\) takes the Taylor polynomial at zero. One may use the least possible running constants. Only the dyadic budgets through \(N\) will be used. Set
\[
 \begin{split}
   Q_n&=C_n\sqrt{n\log(e+n)},\qquad
   \epsilon_n=\max_{i+j<n}
           \frac{|J_{ij}|}{(i+j)!\,Q_n^{i+j}},\\
   \mathcal J_N&=
        \sum_{1\le j\le\lfloor\log_2 N\rfloor}
        \frac{\min(1,\ 2^{-j}\log^+(1/\epsilon_{2^j}))}
             {j C_{2^j}^{\,2}} .
 \end{split}                                                        \tag{FJ8}
\]
The convention at zero is as in (FJ2). A certified upper bound on the normalized error may again be used. Choose \(D_1\) sufficiently large once for the enlarged low-order chart bounds and take the chain priors for that choice. There exist positive \(c,C\) uniform in \(N\), in the running budgets, and in the row errors, with
\[
                       \mathcal E^2\le C e^{-c\mathcal J_N}.       \tag{FJ9}
\]
The constants depend on the stated low-order bounds, the chart radii, and the choices of \(D_1\) and chain data. If finite sign observations are also available, then
\[
         \mathcal E^2\le C'
             \exp[-(c/2)\mathcal J_N-
                      2^{-J-1}\log(1/d_*)]                        \tag{FJ10}
\]
by taking the geometric mean with (FS4). The geometric mean avoids any assumption of independence between the two estimates.

### A single polynomial cap at each good dyadic order

Here are details relating the finite residuals to the cap argument of **cost7-rate** (R4)–(R6). Its needed analytic cap bounds are proved in **A real projected jet at the exact sector threshold**, §§2–3, equations (A3)–(A6) in the assembled **review-budget** text. Neither the construction of the caps nor the comparison on a positive real box uses vanishing of the mirror rows. Only the fixed final polynomial and its shrinking disks are needed here.

Take a good order \(n=2^j\ge B_0 C_n^8\), with \(B_0\) a sufficiently large fixed constant. Let \(H_*=T_{n-1}H\), \(r_*=\delta_0/Q_n\) with fixed small \(\delta_0>0\), and \(\ell_b=2^{-b}r_*\), \(b\ge0\). On real \(|Y|\le\ell_b\), (FJ7) bounds
\[
             |H-H_*|\le C_n\delta_0^n 2^{-bn}
                         \le C e^{-c(1+b)n}.
\]
On complex \(|Y|\le4r_*\) one has the uniform estimate \(|H_*(Y)|\le C|Y|^2\). Indeed the quadratic term uses the fixed \(C^2\) bound. From (FJ7) by real ray limits and polarization the degree-\(k\) term, \(3\le k<n\), has unit complex ball norm at most
\(C_*^k C_n^{k+1}(k\log(e+k))^{k/2}\). After extracting two powers of \(|Y|\), the sum of these bounds on the indicated ball is at most
\[
    C C_n^3\sum_{k=3}^{n-1} k\log(e+k)
        \left(C_*'\delta_0
           \sqrt{\frac{k\log(e+k)}{n\log(e+n)}}\right)^{k-2}
                  \le C' C_n^3/\sqrt n .
\]
For the last bound take out one factor \(n^{-1/2}\) and sum polynomial losses against a geometric series. The good-order condition makes the result uniform.

In \(B_{\ell_b}(P)\cap\{a>H_*(Y)\}\) take the Dirichlet cap solution \(V_b\) with boundary data \(\widetilde V(a,Y)-\widetilde V(H_*(Y),Y)\), where \(\widetilde V\) is the finite reflection extension of **cost7-rate** §2. To recall why only the stated low-order bounds enter, on \(a<H(Y)\) take the three values at \(H+i(H-a)\), \(i=1,2,3\), with coefficients \(b_i\) solving \(\sum_i b_i(-i)^j=1\) for \(0\le j\le2\). This gives matching second jets in flattened coordinates, and the \(a\)-derivative of its Helmholtz residual on the lower side is bounded using only two derivatives of \(H\) and three of \(V\). The residual vanishes on the wall. The boundary data for \(V_b-\widetilde V\) and its equation right-hand side are therefore \(O(e^{-c(1+b)n})\). Small-ball coercivity and the barrier \(2-|X-P|^2/\ell_b^2\) give the same real supremum error on the cap.

After scaling by \(\ell_b\), the analytic graphs \(H_*(\ell_b Y')/\ell_b\) are uniformly small on a fixed complex ball, with Cauchy derivative bounds independent of \(b,n,C_n\). Thus the flat-face analytic estimate (A5) and the real-box interpolation in (A6) give for fixed \(c_0>0\) on \(|X-P|\le c_0\ell_b\) in \(\mathbb C^3\)
\[
         |V_b|\le C,\qquad |V_{b+1}-V_b|\le C e^{-c(1+b)n}.      \tag{FJ11}
\]
In the interpolation, the real box is fixed in the rescaled coordinates and strictly on the positive side of the common analytic graph, inside both real cap domains. The exponentially small real errors there and the bounded analytic extensions on the two comparable balls are exactly the hypotheses for (A6). No bound on the derivatives of the true graph at orders above \(n\) enters.

For completeness, the homogeneous coefficients of \(V_b\) through degree \(c_1 n\) converge as \(b\to\infty\) to the true jet at \(P\) for sufficiently small fixed \(c_1>0\). By Cauchy an order \(k\) difference on unit directions is at most \(C e^{-c(1+b)n}(C'/\ell_b)^k\). Choose \(c_1\) with \((c_1 n+2)\log 2\le c n/2\), increasing \(B_0\) first. For each fixed \(n\), all derivative differences through \(k+1\) for \(k\le c_1n\) are summable on the corresponding successively smaller balls, hence the derivatives of \(V_b\) through \(k+1\) are bounded there independently of \(b\), with constants allowed to depend on \(n\). Test the real Taylor polynomials of \(V_b,V\) at \(P+\ell_b X_*\) on a small fixed open box on the strictly positive side. The radial segments to this box are in the true fluid except at \(P\) by quadratic graph control. The real difference and the coefficient tails of degrees \(j\le k\) multiplied by \(\ell_b^j\) are \(o(\ell_b^k)\), by the chosen summability margin. Taylor remainders are also \(o(\ell_b^k)\). Comparing degrees successively gives equality on that open box, hence equality of homogeneous polynomials in all complex directions.

### Residuals and the boundary windows

Restrict \(\partial_x V_b\) to the complex mirror plane through \(P\). On a unit complex direction and a radius \(|z|\le c_2 r_*\), with \(c_2\) small, compare the Taylor coefficients of \(\partial_x V_0\) through degrees \(k<c_3 n\) with the true limiting ones, \(0<c_3<c_1/2\). The sum of absolute differences evaluated there is at most
\[
       C\sum_{k<c_3 n}\sum_{b\ge0}e^{-c'(1+b)n}
                                    (C''c_2 2^b)^k
                         \le C e^{-c'' n}.
\]
Indeed the extra Cauchy factor \(C/\ell_b\) from \(\partial_x\) is absorbed by reducing \(c\), since \(C_n\le (n/B_0)^{1/8}\). Take \(c_3\) small and then \(c_2\) small. The remaining high degrees of \(\partial_x V_0\) are bounded by the geometric tail using (FJ11) and \(C/r_*\). For a unit complex direction \((v_t,v_s)\) in the plane the true degree-\(k\) contribution is bounded by
\[
          \epsilon_n Q_n^k |z|^k
              (|v_t|+|v_s|)^k
                   \le\epsilon_n(\sqrt2\,c_2\delta_0)^k .
\]
Thus the bound on the entire indicated complex mirror disk is \(C(\epsilon_n+e^{-c n})\).

Take the positive boundary intervals
\[
           v\in [V_n,2 V_n],\qquad V_n=A_* Q_n^2,                 \tag{FJ12}
\]
with \(A_*\) a fixed sufficiently large constant. On them \(|\tau|\asymp r_*\) and \(|\tau|\le 1/(\sqrt{A_*}Q_n)\). Thus \(\tau e(\theta)\) lies in the last complex mirror disk for all \(|\theta|\le|\tau|/4\). By increasing \(D_1\) once for the quadratic bound on \(H_*\), the real wave disk with collar of width \(c'|\tau|^2\) is in the common fluid of the true chart and the cap, using (FS7). Choose \(A_*\) also to keep it inside the analytic ball and away from the outer rim. The real cap error in the collar is \(O(e^{-c n})\), since the extension equals the true solution there. Interior derivative estimates through order two lose only a fixed power of \(1/|\tau|\), absorbed by reducing \(c\) at good orders. The wave formula (FJ4) thus compares the actual continuation to that of the cap with exponentially small error. For the cap the analytic value in its complex ball agrees with the wave formula by continuation along the segment in the imaginary direction within that ball. Consequently
\[
           |F(\theta,iv)|\le C(\epsilon_n+e^{-c n})
                                 \qquad(|\theta|\le|\tau|/4).     \tag{FJ13}
\]
All estimates are uniform in angular order because the radius here is exactly that used in (FJ6).

Use the least of the available bounds in (FJ13) and \(10B\) as \(L(v)\) in (FJ6). On the \(n\)-th interval,
\[
              \log^+(10B/L(v))\ge
               c'\min(n,\log^+(1/\epsilon_n))-C' .
\]
Within each parity of the dyadic index \(j\) the intervals are disjoint by monotonicity of \(C_n\). Summing separately and taking half the sum gives
\[
            I(L)\ge c'' \mathcal J_N-C'' .
\]
Indeed the measure \(dv/(1+v^2)\) of a window is comparable to \(1/V_n\), \(\sum_j 1/V_{2^j}<\infty\) uniformly, and the bad orders omitted from (FJ8) cost at most
\(\sum_j B_0^{1/4}2^{-j/4}/j\) by \(2^j<B_0 C_{2^j}^8\). Applying §2 proves (FJ9).

## 4. Consequences and limits

If all prescribed rows vanish through order \(N-1\), the cost in (FJ8) is the full sum through \(\lfloor\log_2N\rfloor\). If \(\epsilon_{2^j}\le e^{-H}\) for all those orders with \(H\ge2\), it is at least the full sum through \(\lfloor\log_2\min(H,N)\rfloor\). In particular, with \(N'=\min(H,N)\), taking \(H=\infty\) for exact rows,
\[
           \mathcal E^2
              \le C'\exp\left[-\frac{c'}{C_N^2}
                                    \log\log(e^e+N')\right].       \tag{FJ14}
\]
Conversely a uniform positive discrepancy \(\mathcal E\ge e_*>0\) forces
\[
       \mathcal J_N\le c^{-1}\log(C/e_*^2),\qquad
       C_N\ge
        \sqrt{\frac{c'\log\log(e^e+N')}{\log(C'/e_*^2)}} .
\]
Increase \(C,C'\) for harmless bounded ranges. The entire sequence constraint can be substantially stronger. For instance a common upper envelope
\(C_n^2\le C_0 y(n)\log(e+y(n))\) with \(y(n)=\log\log(e^e+n)\) still forces \(\mathcal E\to0\) for \(N'\to\infty\), since the sum is bounded below, up to constants and an additive constant, by \(\sum_{j=3}^{\lfloor\log_2 N'\rfloor}1/(j\log j\log\log j)\), which diverges.

These conclusions allow the entire jet of the graph to vary. If both sign and Taylor tests are given, the larger of the two exponents can be retained, or their half sum as in (FJ10). A reflected-wall witness with the extra clearance and field data of (AF6) supplies a uniform lower discrepancy. Without that witness or any other lower bound one still obtains the stated upper estimates. A sequence with vanishing discrepancy need not be compact with any prescribed positive difference in materials. None of these bounds by themselves exclude a genuine exact match.
