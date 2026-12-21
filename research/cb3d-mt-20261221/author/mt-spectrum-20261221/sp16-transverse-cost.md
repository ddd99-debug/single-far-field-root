# Which transverse orders must be paid on the entire circle?

Use the physical hypotheses and notation of **sp16-transverse** (TR1)–(TR4). All additional bounds on the true wall in this chapter involve only a fixed \(C^8\) norm on the tube. Define
\[
 E_n(s)=\inf_P \frac1{2s}\int_{-s}^s
             \operatorname{avg}_{\theta}|H(u,\theta)-P(u,\theta)|\,du,
 \qquad P(u,\theta)=\sum_{d=0}^n p_d(\theta)u^d .                  \tag{TC1}
\]
The \(p_d\) may be arbitrary real integrable functions of the circle. There is no charge for their variation, no prescription of Taylor coefficients, and no agreement condition among different \(P\)'s. The measure in (TC1) is equivalent up to bounded factors to normalized wall area in the local band.

Here is a sufficient condition for equality of the true complete complex far fields. Start with a sufficiently large integer \(n_1\), let \(j_0\) be a fixed large constant, and use
\[
 \begin{split}
    n_j&=\lceil(\log(j+j_0))^{1/3} n_{j-1}\rceil,\quad j\ge2,\\
    s_j&=\frac{\delta}{\sqrt{n_j\log(e+n_j)}} ,\\
    E_{n_j}(s_j)&\le C s_j^2 e^{-\lambda n_j}
                           \quad\text{for all sufficiently large }j .
 \end{split}                                                      \tag{TC2}
\]
Here \(\lambda,\delta>0\) can be arbitrarily small constants. The adjacent ratios of tested **degrees** tend to infinity and the successive relative widths tend to zero. There are no intermediate radial tests. In particular on any such material with the strict exposed reflection mismatch, for each \(\delta>0\),
\[
    \liminf_{j\to\infty}
      \frac1{n_j}\log^+\frac{s_j^2}{E_{n_j}(s_j)}=0 .              \tag{TC3}
\]
This follows from the result just stated, using \(+\infty\) at zero and the fixed positive far-field discrepancy. A positive discrepancy also follows directly if a reflected boundary point accessible from the common exterior belongs to the original fluid and the original field is nonzero there. Indeed full equality implies equality throughout that exterior by the exterior spherical expansion and unique continuation, incompatible with those boundary values.

We prove (TC2) and also give a running cost inequality. The argument first allows averaged analytic approximants and then constructs them from sparse polynomial data.

## 1. From averaged caps to low angular regularity

Suppose for some \(0<s\ll1\) there is a family \(Q(u,\theta)\) holomorphic in \(u\) on \(|u|<8s\) with values in \(L^1(S^1)\), real on the real interval, such that
\[
  \sup_{|u|<8s}\|Q(u,\cdot)\|_{L^1_{\rm avg}}\le B s^2,\qquad
  \frac1{2s}\int_{-s}^s
       \|H(u,\cdot)-Q(u,\cdot)\|_{L^1_{\rm avg}}\,du
                                          \le B s^2 e^{-N}.     \tag{TC4}
\]
Then for \(N\) sufficiently large there is a cap (TR2) of width \(c_0s\) and index \(c_1N\) with uniform constants. In fact the same conclusion holds if only the angular Fourier coefficients up to \(\exp(\epsilon N)\) are supplied separately, with both inequalities in (TC4) imposed on each scalar coefficient and fixed sufficiently small \(\epsilon>0\). We may pair the positive and negative modes by conjugate reflection of the analytic approximants.

Indeed work in \(v=u/s\), divide by \(s^2\), and write \(h_l,Q_l\) for the normalized true and approximating Fourier coefficients. For each retained \(l\), the normalized error has bounded first derivative on \([-1,1]\) by the low graph norm and the Cauchy estimate. Its \(L^1\) bound gives
\[
       \sup_{[-1,1]} |h_l-Q_l|\le C e^{-N/2}.
\]
On this interval \(|h_l|\le C(1+|l|)^{-6}\) by integration by parts six times and \(H,\partial_u H\) vanishing at zero, using two more derivatives. For \(|l|\le e^{\epsilon N}\) with \(\epsilon<1/24\) we have the same real bound for \(Q_l\). By interpolation from the real segment to a small fixed complex disk as in (TR12),
\[
        \sup_{|v|\le 4c_0}|Q_l(v)|\le C(1+|l|)^{-9/2}.            \tag{TC5}
\]
To obtain exponent \(3/4\) in that interpolation, truncate at degree \(m\) on the unit disk and use the equally spaced interval \([\gamma,2\gamma]\) with polynomial cost \(C_1^m\) independent of \(\gamma\). Balance \(C_1^m d\) and \((2\gamma C_1)^m\) at \(m=\lfloor\log(1/d)/\log(1/(2\gamma))\rfloor\), where \(d\le1\) is the normalized real bound. Taking \(\gamma\) small makes the resulting exponent \(1-\log C_1/\log(1/(2\gamma))\) at least \(3/4\). Use \(4c_0\le\gamma\). Larger \(d\) is harmless. Thus the sum of the retained modes times \(s^2\) obeys the first part of (TR2), with two angular derivatives. On the real interval the error of the retained modes is at most \(C s^2 e^{-(1/2-\epsilon)N}\), while the discarded true tail is at most \(C s^2e^{-5\epsilon N}\). This proves the assertion. Only finite trigonometric sums are used for the new caps.

An immediate illustration of the scale gaps allowed by (TR3) is one averaged cap (TC4) at each
\[
  s_j=\exp[-j\sqrt{\log(e+j)}],\qquad
  N_j=\lambda/(s_j^2\log(1/s_j)).
                                                                    \tag{TC6}
\]
Indeed use all sufficiently late tails after the fixed change of width and index. The log width gaps are comparable to \(\sqrt{\log(e+j)}\). The quotients \(N_j/(1+\log(s_j/s_{j+1}))\) are comparable to an eventually increasing \(N_j/\sqrt{\log(e+j)}\). In the infimum (TR3) the denominator for \(i\ge j\) costs at most \(C(i-j+1)\sqrt{\log(e+i)}\), whereas \(N_i/\sqrt{\log(e+i)}\) increases at least geometrically from some point on. Consequently \(K_j\ge c N_j/\sqrt{\log(e+j)}\), and \(\sum s_j^2 K_j\) diverges by comparison with \(\sum 1/(j\log(e+j))\). Thus (TC6) suffices for equality. The polynomial assertion (TC2) removes even the complex-disk part of the test.

## 2. Sparse real polynomial tests

For a polynomial \(P\) of degree at most \(n\) in \(u\) with \(L^1_\theta\) coefficients write \(\|P\|_{[s]}\) for its averaged norm as in (TC1). We will use
\[
  \sup_{|u|\le hs}\|P(u,\cdot)\|_{L^1_{\rm avg}}
          \le C(n+1)^3 e^{Cnh}\|P\|_{[s]}\quad(0<h\le1/2) .       \tag{TC7}
\]
To see the real bound on \([-s,s]\), scale to \([-1,1]\) and use the reproducing kernel of the first \(n+1\) Legendre polynomials for normalized measure. Its supremum is at most \(\sum_{j=0}^n(2j+1)=(n+1)^2\) since \(|P_j|\le1\) there in normalization \(P_j(1)=1\). The latter follows from
\(P_j(\cos t)=\operatorname{avg}_{\phi}(\cos t+i\sin t\cos\phi)^j\), by the generating series. Expand next in Chebyshev polynomials. Each coefficient norm is at most twice the preceding real bound. For \(|v|\le h\), \(|\cos(j\arccos v)|\le e^{Cjh}\) by the analytic branch near zero. This proves (TC7).

Choose \(P_j\) on the \(j\)-th interval within \(2Cs_j^2e^{-\lambda n_j}\) of \(H\) in averaged norm for all late \(j\). Put
\[
     L_j=n_j/n_{j-1},\qquad r_j=\varepsilon s_j/L_j
\]
with a sufficiently small fixed \(\varepsilon>0\). Successive \(P_j\)'s need not be related. Nevertheless
\[
  \|P_j-P_{j-1}\|_{[s_j]}
     \le C s_j^2 \big(e^{-\lambda n_j}
                     +(s_{j-1}/s_j)^3 e^{-\lambda n_{j-1}}\big).
\]
Here \(s_{j-1}/s_j\asymp\sqrt{L_j}\), \(L_j\asymp(\log(j+j_0))^{1/3}\), and \(\log n_j\asymp j\log\log j\) for large \(j\). These follow by taking logs of (TC2) and summing, using the last half of the indices for the lower bound. Apply (TC7) with \(h=16\varepsilon/L_j\). The exponential loss is at most \(e^{16C\varepsilon n_{j-1}}\). The remaining fixed powers of \(n_j,L_j\) are \(e^{o(n_{j-1})}\). Thus for some \(c>0\)
\[
    \sup_{|u|\le16r_j}\|(P_j-P_{j-1})(u,\cdot)\|_{L^1_{\rm avg}}
                          \le C r_j^2 e^{-c n_{j-1}} .           \tag{TC8}
\]
The radii eventually decrease by factors at least two. Cauchy and summation of (TC8) show
\[
             \sup_{|u|\le8r_j}\|P_j''(u,\cdot)\|_{L^1_{\rm avg}}
                                                       \le C .
\]
The first fixed polynomial has a finite contribution, bounded by (TC7) and its averaged real bound for that fixed start.

For the two lower coefficients we need no data at the center. Use the real interval \([-r_j,r_j]\) and its normalized measure. The polynomial \(P_j(0)+uP_j'(0)\) has averaged norm at most
\[
    C r_j^2+C(s_j/r_j)s_j^2 e^{-\lambda n_j}\le C' r_j^2
\]
by the bound on \(P_j''\) and \(H=O(u^2)\). Taking zeroth and first moments bounds \(\|P_j(0)\|_1+r_j\|P_j'(0)\|_1\) by \(C r_j^2\). This gives the first inequality of (TC4) on width \(r_j\). The error on that interval is at most \(C r_j^2 e^{-\lambda n_j/2}\) by restriction. Apply §1 with \(N=\lambda n_j/2\).

For these new widths \(c_0 r_j\) the log gaps are \(O(1+\log\log j)\). For \(i\ge j\) the denominator of (TR3) on the \(j\)-th tail is at most \(C(i-j+1)(1+\log\log i)\). The sequence \(n_i/(1+\log\log i)\) grows at least geometrically eventually. Thus the effective index \(K_j\) is at least \(c n_j/(1+\log\log j)\), and
\[
   \mathscr B\ge c\sum_{j\ {\rm large}}
        \frac{1}{j(\log j)^{2/3}(\log\log j)^2}=\infty .          \tag{TC9}
\]
This proves (TC2) by (TR4). The same argument even permits \(L_j\) defined by the ceiling rule in (TC2) with factor \(\sqrt{\log(j+j_0)/\log\log(j+j_0)}\). The log gaps and \(\log n_j\) are still of the indicated orders. The last sum then has terms comparable to \(1/(j\log j\log\log j)\). We make no optimality assertion about the largest permissible gaps.

## 3. A running cost using averaged transverse errors

For the true wall, let \(C_n\ge2\) be nondecreasing numbers sufficient for
\[
  E_{l-1}(s)
     \le C_n^{l+1}[l!\log^l(e+l)]^{1/2}s^l
                 \quad (3\le l\le n,\ 0<s\le s_*).              \tag{TC10}
\]
Use a fixed sufficiently small \(s_*>0\) in the chart. The least running values are finite for every finite \(n\) by smoothness. We claim
\[
       \mathcal E^2\le C\exp\left(-c
                \sum_{j\ge2}\frac1{j\,C_{2^j}^2}\right) .        \tag{TC11}
\]
This applies to any finite initial sum with just the corresponding costs supplied, still under (TR1) at all orders. Constants are uniform with the low graph, field and path priors. In particular no prescribed cost is needed for derivatives in the angular direction above the fixed low-order norm. The running estimate does not replace (TR1) by a finite Taylor test.

Take a dyadic \(n=2^j\) sufficiently large and good in the sense \(n\ge C_n^8\). For that fixed order and every \(i\ge0\), put
\[
        s=s(i)=\frac{\delta\,2^{-i}}{C_n\sqrt{n\log(e+n)}} .
\]
At the chosen width let \(Q_l\) be the Legendre projection of \(H\) onto polynomials of degree less than \(l\), acting in \(u\) alone. On \(|u|\le8s\) the operator norm from the averaged real \(L^1\) norm to \(L^1_\theta\) is at most \(C_*^l\). This follows by the real kernel bound of §2 and the Chebyshev recurrence on the fixed complex disk. The \(Q_3\) contribution is at most \(C s^2\). By cancellation on degree less than \(l\),
\[
 \sup_{|u|\le8s}\|(Q_{l+1}-Q_l)(u,\cdot)\|_1
                                    \le 2C_*^{l+1} E_{l-1}(s).
\]
For \(3\le l\le n\), (TC10) gives
\[
  \frac{E_{l-1}(s)}{s^2}
  \le C_n^3\, l\log(e+l)
       \left(\delta\,2^{-i}
                 \sqrt{\frac{l\log(e+l)}{n\log(e+n)}}\right)^{l-2}
  \le [l\log(e+l)]^{3/2}(\delta\,2^{-i})^{l-2}.                   \tag{TC12}
\]
The last inequality uses one factor of the square root to absorb \(C_n^3\). Choose \(\delta\) sufficiently small. Summation bounds \(Q_n\) as in the first part of (TC4). The real error of \(Q_n\) is bounded by \((1+n^2) E_{n-1}(s)\) by the projection estimate. Hence the second inequality of (TC4) holds with \(N=c(1+i)n\).

By §1 these give a chain at each good \(n\) with effective index at least \(c'n\). Use the even and odd \(j\)'s separately to ensure the required start separation, which follows from monotonicity of \(C_n\). One of the two costs pays at least half the desired good sum. The discarded bad orders have \(\sum_{n=2^j<C_n^8}1/(j C_n^2)\le\sum_j 2^{-j/4}/j<\infty\). The bounded initial cutoff also costs a fixed constant. This proves (TC11).

## 4. A strict distinction between regularity tests

The distinction here concerns the function classes only. Consider in the tube the smooth graph
\[
  h(\theta)=\sum_{j\ge1} M_j^{-10j}\cos(M_j\theta),\quad
  M_j=2^{10^j},\qquad
  H(u,\theta)=u^2\sum_{j\ge1} M_j^{-10j}
          e^{-M_j^2 e^{-1/u^2}}\cos(M_j\theta),                  \tag{TC13}
\]
with \(e^{-1/u^2}=0\) at zero. The series in the heat parameter \(v=e^{-1/u^2}\) is smooth up to \(v=0\) since every fixed number of \(\theta,v\) derivatives has an absolutely summable majorant on \(v\ge0\). On both open sides it is analytic by normal convergence in complex neighborhoods where \(\Re v>0\). We have
\[
           |H(u,\theta)-u^2 h(\theta)|\le C |u|^2 e^{-1/u^2}.
\]
This yields (TC2) and bounded running costs (TC10). For the latter, maximize \(s^{-(l-2)}e^{-1/s^2}\) over \(s>0\) to get \(((l-2)/(2e))^{(l-2)/2}\), absorbed by \(C^l\sqrt{l!}\).

In contrast a joint two-variable Taylor remainder bound of type (10) fails at **every** angular base point in these local variables. At the adjacent derivative orders \(k=10j+4,10j+5\), the \(j\)-th harmonic in \(h^{(k)}\) has amplitude \(M_j^4,M_j^5\), respectively. One of the corresponding sine and cosine values has modulus at least \(1/\sqrt2\) at each point. Earlier harmonics have total amplitude \(O(jM_j^{3/2})\), since \((10(j-i)+5)10^{i-j}\le3/2\) for \(i<j\). Later harmonics have vanishing total amplitude since \(k-10i\le-5\) there. The Taylor coefficient of \(u^2(\theta-\theta_0)^k\) is \(h^{(k)}(\theta_0)/k!\). A joint bound of type (10) at degree \(k+2\) bounds this coefficient by
\(C_0^{k+3}[(k+2)!\log^{k+2}(e+k+2)]^{1/2}\), contradicting the indicated growth. Indeed take the limit on real rays in the remainder estimate to bound the homogeneous Taylor part on a real unit disk, then bound its coefficients with an exponential loss by real polynomial interpolation on a contained square. This comparison is also unchanged by analytic local chart changes with invertible linearization. For a graph transformation one may check at the level of formal coefficients as follows.

Put \(m_n=[n!\log^n(e+n)]^{1/2}\) for \(n\ge1\), \(m_0=1\). It is log convex by convexity of \(x\log\log(e+x)\) on \(x\ge0\) and log convexity of factorials. For positive \(d_i\) with sum \(n\),
\[
                m_k\prod_{i=1}^k m_{d_i}\le m_n m_1^k .
\]
In fact by log convexity the product is at most \(m_{n-k+1}m_1^{k-1}\), and \(m_km_{n-k+1}\le m_1m_n\). Normalize instead by \(m_n/m_1^n\). For the normalized weights the factor \(m_1^k\) disappears. Thus substitution of zero-constant formal series with coefficients bounded in each degree by \(C^{n+1}m_n\) is controlled, after division by normalized weights, by composition of convergent scalar majorants. The local formal inverse has the same coefficient class. Indeed write the inverse equation as its linear part plus higher terms composed with the inverse and apply the same inequality at each degree. A scalar majorant for the weighted coefficient sums solves \(Y=Cz+\sum_{k\ge2}C^{k+1}Y^k\), convergent at zero by the analytic implicit function theorem. Fixed linear maps only change the constants. Applying these facts to parametrization and inversion of the tangent projection proves the stated obstruction in other analytic graph coordinates as well. Thus the example separates the regularity hypotheses even with analytic open faces. It is not asserted to carry any physical mirror data.

The same strict regularity comparison occurs on globally legal radial geometries. For \(\omega\in S^2\) put \(v=\omega_x\), \(D(v)=1-v^2+e^{-1/v^2}\) with the same convention at zero, and take the positive radial function
\[
 \begin{split}
    r(\omega)&=b\exp\left(v+\epsilon v^2 g(\omega)\right),\\
    g(\omega)&=\sum_j M_j^{-10j}
                 \Re\!\left[\left(\frac{\omega_z+i\omega_y}
                              {\sqrt{D(v)}}\right)^{M_j}\right].       \tag{TC14}
 \end{split}
\]
Here the real part is taken **after** raising to the power \(M_j\). Take \(0<\epsilon\ll1\). Away from \(v=0\) this is real analytic, including at the poles. Indeed the modulus of the base is strictly less than one locally and the series of the two conjugate powers extends normally. Near \(v=0\) the factor multiplying each cosine is
\[
 \exp\left[-\tfrac12 M_j\log(1+e^{-1/v^2}/(1-v^2))\right].
\]
The argument of §4 gives smoothness, with \(g-h=O(e^{-1/v^2})\) flat along the entire circle. The radial material has connected interior and exterior and smooth connected one-sided embedded boundary. The ratio of the two radii at reflected directions is \(e^{2v}\). Thus their symmetric difference has positive volume. Their boundaries intersect transversely on the common circle, with an exposed common radial opening there.

In the actual meridian coordinates put \(x=v r,\ t=\sqrt{1-v^2}\,r-b\). Then \(u_v(0,\theta)=\sqrt2 b\), \(a_v(0,\theta)=0\). The upper fluid is \(a>H(u,\theta)\), with \(H=O(u^2)\). Replacing \(g\) by \(h\) produces a graph \(\widetilde H\) holomorphic in a fixed \(u\)-disk uniformly in real \(\theta\), by inversion of a uniformly analytic one-variable map with derivative \(\sqrt2 b\). This graph differs from the actual one by at most \(C u^2 e^{-c/u^2}\) near zero. In fact the two \((a,u)\) parametrizations at fixed \(v\) differ by \(O(v^2e^{-1/v^2})\), and their inverse \(u\) parameters differ by the same bound by the uniform real lower derivative bound. Taylor approximation of \(\widetilde H\) gives (TC2) and bounded costs (TC10). Yet (10) at any point of the circle would bound the coefficients of \(\log(r/b)-v\) in \(v,\theta-\theta_0\) by the composition and inversion result just proved. Its \(v^2\) coefficient is \(\epsilon h(\theta)\), already excluded. These are geometric comparisons only. No actual jet condition (TR1) is inferred for (TC14), and no nonuniqueness example follows from the geometry.
